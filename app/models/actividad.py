from datetime import datetime

from app import db


class Actividad(db.Model):
    __tablename__ = 'actividad'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, index=True, nullable=True)
    tipo = db.Column(db.String(10), nullable=False)
    detalle = db.Column(db.String(80), default='')
    pagina = db.Column(db.String(80), default='')
    fecha = db.Column(db.DateTime, default=datetime.utcnow)
