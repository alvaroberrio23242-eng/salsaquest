import secrets
from collections import Counter
from datetime import timedelta

from flask import abort, redirect, render_template, request, session
from flask_login import current_user, user_logged_in

from app import db
from app.models.actividad import Actividad
from app.models.merch_product import MerchProduct
from app.models.user import User
from app.routes.auth import _demasiados_clics, admin_required, auth_bp


def _tabla():
    Actividad.__table__.create(db.engine, checkfirst=True)


def _guardar(**datos):
    try:
        _tabla()
        db.session.add(Actividad(**datos))
        db.session.commit()
    except Exception:
        db.session.rollback()


def _al_entrar(sender, user, **extra):
    _guardar(user_id=user.id, tipo='ingreso')


user_logged_in.connect(_al_entrar)


@auth_bp.route('/api/clic', methods=['POST'])
def registrar_clic():
    data = request.get_json(silent=True)
    admin = current_user.is_authenticated and current_user.is_admin
    if isinstance(data, dict) and not admin and not _demasiados_clics():
        detalle = str(data.get('detalle') or '').strip()[:80]
        if detalle:
            _guardar(user_id=current_user.id if current_user.is_authenticated else None,
                     tipo='clic', detalle=detalle, pagina=str(data.get('pagina') or '')[:80])
    return '', 204


@auth_bp.route('/admin/actividad')
@admin_required
def admin_actividad():
    _tabla()
    session.setdefault('tk', secrets.token_hex(16))
    filas = Actividad.query.all()
    clics = [f for f in filas if f.tipo == 'clic']
    ingresos = sorted((f for f in filas if f.tipo == 'ingreso'), key=lambda f: f.fecha, reverse=True)
    usuarios = User.query.order_by(User.fecha_registro.desc()).all()
    personas = []
    for u in usuarios:
        suyos = [f for f in ingresos if f.user_id == u.id]
        gustos = Counter(f.detalle for f in clics if f.user_id == u.id)
        personas.append((u, len(suyos), suyos[0].fecha if suyos else None, gustos.most_common(3)))
    return render_template('actividad.html', personas=personas,
                           top=Counter((f.detalle, f.pagina) for f in clics).most_common(15),
                           ingresos=ingresos[:50], nombres={u.id: u.nombre_jugador or u.username for u in usuarios},
                           ajuste=timedelta(hours=5), tk=session['tk'])


@auth_bp.route('/admin/borrar/<int:uid>', methods=['POST'])
@admin_required
def admin_borrar(uid):
    if not session.get('tk') or request.form.get('tk') != session['tk']:
        abort(400)
    u = db.session.get(User, uid)
    if u and not u.is_admin:
        _tabla()
        Actividad.query.filter_by(user_id=uid).delete()
        db.session.delete(u)
        db.session.commit()
    return redirect('/admin/actividad')


@auth_bp.route('/socios')
def socios():
    if not current_user.is_authenticated:
        return redirect('/entrar')
    return redirect('/merch')


@auth_bp.route('/privacidad')
def privacidad():
    return render_template('privacidad.html')


def _seed_merch_si_vacio():
    """Si no hay productos activos, crea 6 de ejemplo. Idempotente."""
    try:
        if MerchProduct.query.filter_by(activo=True).count() > 0:
            return
        placeholder = 'img/cuba-flag.jpg'
        productos = [
            MerchProduct(nombre='Buzo SalsaQuest', precio=35.0, gen='damas', cat='buzos', foto=placeholder),
            MerchProduct(nombre='Buzo Rumba', precio=38.0, gen='damas', cat='buzos', foto=placeholder),
            MerchProduct(nombre='Camisa Cubanía', precio=28.0, gen='damas', cat='camisas', foto=placeholder),
            MerchProduct(nombre='Buzo Salsero', precio=35.0, gen='caballeros', cat='buzos', foto=placeholder),
            MerchProduct(nombre='Camisa Guayabera', precio=30.0, gen='caballeros', cat='camisas', foto=placeholder),
            MerchProduct(nombre='Instrumento Salsero', precio=50.0, gen='todos', cat='instrumentos', foto=placeholder),
        ]
        db.session.add_all(productos)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        print(f'[seed_merch_si_vacio] AVISO: {e}')


@auth_bp.route('/merch')
def merch():
    _seed_merch_si_vacio()
    productos = MerchProduct.query.filter_by(activo=True).all()
    whatsapp = ''
    ropa = [('buzos', 'Buzos'), ('camisas', 'Camisas personalizadas')]
    areas = [
        ('damas', 'Damas', ropa),
        ('caballeros', 'Caballeros', ropa),
        ('todos', 'Instrumentos', [('instrumentos', 'Instrumentos')]),
    ]
    return render_template(
        'merch.html',
        productos=productos,
        whatsapp=whatsapp,
        areas=areas,
        ropa=ropa,
    )
