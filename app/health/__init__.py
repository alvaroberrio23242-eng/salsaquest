"""
Health check endpoint. No requiere autenticacion.
Verifica que la app responde y muestra el commit desplegado.
"""
import os
from datetime import UTC, datetime

from flask import Blueprint, jsonify

health_bp = Blueprint("health", __name__)


@health_bp.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "ok",
        "commit": os.environ.get("RENDER_GIT_COMMIT", "local")[:7],
        "timestamp": datetime.now(UTC).isoformat() + "Z",
        "service": "ruta-salsera",
    }), 200


@health_bp.route("/health/ready", methods=["GET"])
def ready():
    """Verifica que la base de datos responde."""
    try:
        from sqlalchemy import text

        from app import db
        db.session.execute(text("SELECT 1"))
        return jsonify({"status": "ready", "db": "ok"}), 200
    except Exception as e:
        return jsonify({
            "status": "not_ready",
            "db": "error",
            "error_type": type(e).__name__,
        }), 503

