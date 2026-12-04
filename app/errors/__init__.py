"""
Manejadores centralizados de errores.
Respuestas JSON consistentes. Sin filtrar detalles internos.
"""
from flask import jsonify
from werkzeug.exceptions import HTTPException


def register_error_handlers(app):
    @app.errorhandler(400)
    def bad_request(e):
        return jsonify({"error": "bad_request", "message": "Solicitud invalida"}), 400

    @app.errorhandler(401)
    def unauthorized(e):
        return jsonify({"error": "unauthorized", "message": "Autenticacion requerida"}), 401

    @app.errorhandler(403)
    def forbidden(e):
        return jsonify({"error": "forbidden", "message": "Acceso denegado"}), 403

    @app.errorhandler(404)
    def not_found(e):
        return jsonify({"error": "not_found", "message": "Recurso no encontrado"}), 404

    @app.errorhandler(405)
    def method_not_allowed(e):
        return jsonify({"error": "method_not_allowed", "message": "Metodo no permitido"}), 405

    @app.errorhandler(429)
    def rate_limited(e):
        return jsonify({"error": "rate_limited", "message": "Demasiadas solicitudes"}), 429

    @app.errorhandler(500)
    def internal_error(e):
        app.logger.error(f"Internal error: {type(e).__name__}")
        return jsonify({"error": "internal_error", "message": "Error interno"}), 500

    @app.errorhandler(HTTPException)
    def handle_http(e):
        return jsonify({
            "error": e.name.lower().replace(" ", "_"),
            "message": e.description,
        }), e.code

    @app.errorhandler(Exception)
    def handle_exception(e):
        app.logger.exception(f"Unhandled exception: {type(e).__name__}")
        return jsonify({"error": "internal_error", "message": "Error inesperado"}), 500
