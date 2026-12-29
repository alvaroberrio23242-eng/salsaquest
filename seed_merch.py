"""Seed de productos Merch. Ejecutar: python seed_merch.py

Dropea la tabla merch_products (si existe) y la recrea con el
esquema nuevo (gen, cat, foto). Crea 6 productos de ejemplo.
Usa 'img/cuba-flag.jpg' como placeholder temporal.
"""
from app import crear_app, db
from app.models.merch_product import MerchProduct

PLACEHOLDER = 'img/cuba-flag.jpg'

app = crear_app()
with app.app_context():
    # Dropear SOLO la tabla merch_products (no tocar users, visitas, etc.)
    with db.engine.begin() as conn:
        conn.exec_driver_sql('DROP TABLE IF EXISTS merch_products')
    db.create_all()

    productos = [
        # DAMAS
        MerchProduct(nombre='Buzo SalsaQuest', precio=35.0, gen='damas', cat='buzos', foto=PLACEHOLDER),
        MerchProduct(nombre='Buzo Rumba', precio=38.0, gen='damas', cat='buzos', foto=PLACEHOLDER),
        MerchProduct(nombre='Camisa Cubanía', precio=28.0, gen='damas', cat='camisas', foto=PLACEHOLDER),
        # CABALLEROS
        MerchProduct(nombre='Buzo Salsero', precio=35.0, gen='caballeros', cat='buzos', foto=PLACEHOLDER),
        MerchProduct(nombre='Camisa Guayabera', precio=30.0, gen='caballeros', cat='camisas', foto=PLACEHOLDER),
        # INSTRUMENTOS (gen=todos)
        MerchProduct(nombre='Instrumento Salsero', precio=50.0, gen='todos', cat='instrumentos', foto=PLACEHOLDER),
    ]
    db.session.add_all(productos)
    db.session.commit()
    print(f'Seed OK: {len(productos)} productos')