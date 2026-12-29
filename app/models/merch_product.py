from datetime import datetime

from app import db


class MerchProduct(db.Model):
    __tablename__ = 'merch_products'

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(120), nullable=False)
    precio = db.Column(db.Float, nullable=False)
    gen = db.Column(db.String(40), nullable=False)     # damas / caballeros / todos
    cat = db.Column(db.String(40), nullable=False)     # buzos / camisas / instrumentos
    foto = db.Column(db.String(255), nullable=True)    # ruta relativa a static/, ej: img/buzo.jpg
    activo = db.Column(db.Boolean, default=True)
    creado_en = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'nombre': self.nombre,
            'precio': self.precio,
            'gen': self.gen,
            'cat': self.cat,
            'foto': self.foto,
        }