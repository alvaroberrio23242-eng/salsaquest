from datetime import datetime

from app import db


class EvidenceSource(db.Model):
    __tablename__ = "evidence_source"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    url = db.Column(db.String(500), nullable=True)
    source_type = db.Column(db.String(50), nullable=False)
    consulted_at = db.Column(db.DateTime, default=datetime.utcnow)
    notes = db.Column(db.Text, nullable=True)
    evidences = db.relationship("Evidence", backref="source", lazy=True)
