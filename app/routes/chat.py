"""Ruta del chatbot: POST /api/chat."""

from flask import Blueprint, jsonify, request

from app.services import chat_service

chat_bp = Blueprint("chat", __name__)


def _error(mensaje, codigo):
    return jsonify({"success": False, "message": mensaje}), codigo


@chat_bp.route("/api/chat", methods=["POST"])
def chat():
    datos = request.get_json(silent=True) or {}
    mensaje = datos.get("mensaje")
    if not isinstance(mensaje, str) or not mensaje.strip():
        return _error("Escribe una pregunta.", 400)
    mensaje = mensaje.strip()
    if len(mensaje) > chat_service.MAX_PREGUNTA:
        return _error(f"Máximo {chat_service.MAX_PREGUNTA} caracteres.", 400)
    if not chat_service.permitir(request.headers.get("CF-Connecting-IP", request.remote_addr or "anon")):
        return _error("Demasiadas preguntas. Intenta en un momento.", 429)
    return jsonify({"success": True, **chat_service.responder(mensaje)})
