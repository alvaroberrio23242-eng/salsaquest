# app/routes/content.py
from flask import Blueprint, jsonify

from app.models.content_data import (
    ARTISTAS,
    CARATULAS_ICONICAS,
    ENTREVISTAS,
    FOTOS_VALIDADAS,
    GRAMMY_SALSA,
    GRANDES_EVENTOS,
    INSTRUMENTOS,
    LUGARES_SALSEROS,
    MEDELLIN_BARES,
    MEDELLIN_CALENDARIO_VIVO_URL,
    MEDELLIN_EMISORAS,
    MEDELLIN_EVENTOS,
    MEDELLIN_HISTORIA,
    MEDELLIN_PENDIENTE,
    MEDELLIN_PLAYLIST_URL,
    MUSEOS_SALSA,
    ORQUESTAS,
    RANKING_ALBUMES,
    RANKING_FUENTE_URL,
    RECORDS_SALSA,
    TIMBA,
)
from app.models.ruta_salsera_data import get_ruta_salsera_data
from app.models.son_havana_extra import SON_HAVANA_EXTRA
from app.models.visit_counter import VisitCounter

content_bp = Blueprint('content', __name__)


@content_bp.route('/api/eventos-grandes', methods=['GET'])
def get_eventos_grandes():
    return jsonify(GRANDES_EVENTOS)


@content_bp.route('/api/records-salsa', methods=['GET'])
def get_records_salsa():
    return jsonify(RECORDS_SALSA)


@content_bp.route('/api/artistas', methods=['GET'])
def get_artistas():
    return jsonify(ARTISTAS)


@content_bp.route('/api/artistas/<slug>', methods=['GET'])
def get_artista(slug):
    artista = next((a for a in ARTISTAS if a['slug'] == slug), None)
    if artista is None:
        return jsonify({"error": "No encontrado"}), 404
    return jsonify(artista)


@content_bp.route('/api/timba', methods=['GET'])
def get_timba():
    return jsonify(TIMBA)


@content_bp.route('/api/entrevistas', methods=['GET'])
def get_entrevistas():
    return jsonify(ENTREVISTAS)


@content_bp.route('/api/caratulas', methods=['GET'])
def get_caratulas():
    return jsonify(CARATULAS_ICONICAS)


@content_bp.route('/api/orquestas', methods=['GET'])
def get_orquestas():
    return jsonify(ORQUESTAS)


@content_bp.route('/api/instrumentos', methods=['GET'])
def get_instrumentos():
    return jsonify(INSTRUMENTOS)


@content_bp.route('/api/museos', methods=['GET'])
def get_museos():
    return jsonify(MUSEOS_SALSA)


@content_bp.route('/api/lugares-salseros', methods=['GET'])
def get_lugares_salseros():
    return jsonify(LUGARES_SALSEROS)


@content_bp.route('/api/ranking-albumes', methods=['GET'])
def get_ranking_albumes():
    return jsonify({"fuente_url": RANKING_FUENTE_URL, "albumes": RANKING_ALBUMES})


@content_bp.route('/api/medellin', methods=['GET'])
def get_medellin():
    return jsonify({
        "historia": MEDELLIN_HISTORIA,
        "bares": MEDELLIN_BARES,
        "emisoras": MEDELLIN_EMISORAS,
        "playlist_url": MEDELLIN_PLAYLIST_URL,
        "eventos": MEDELLIN_EVENTOS,
        "calendario_vivo_url": MEDELLIN_CALENDARIO_VIVO_URL,
        "pendiente": MEDELLIN_PENDIENTE,
    })


@content_bp.route('/api/grammy', methods=['GET'])
def get_grammy():
    return jsonify(GRAMMY_SALSA)


@content_bp.route('/api/fotos-artista/<slug>', methods=['GET'])
def get_fotos_artista(slug):
    """Galeria de fotos reales verificadas (Wikimedia Commons) para un
    artista: lista de {url, credito}. La atribucion viaja con la foto
    para que el frontend siempre pueda mostrarla."""
    return jsonify(FOTOS_VALIDADAS.get(slug, []))


@content_bp.route('/api/visitas', methods=['GET'])
def get_visitas():
    try:
        total = VisitCounter.incrementar_y_obtener()
        return jsonify({"total": total})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@content_bp.route('/api/ruta-salsera', methods=['GET'])
def get_ruta_salsera():
    return jsonify(get_ruta_salsera_data())


@content_bp.route('/api/son-havana-extra', methods=['GET'])
def get_son_havana_extra():
    return jsonify(SON_HAVANA_EXTRA)
