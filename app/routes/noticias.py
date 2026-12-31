import re
import time
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from html import unescape
from urllib.parse import parse_qs, urlencode, urlparse
from urllib.request import Request, urlopen

from flask import Blueprint, current_app, render_template, request

noticias_bp = Blueprint("noticias", __name__)

BUSQUEDAS = {"medellin": ("Medellín", "salsa música Medellín"), "colombia": ("Colombia", "salsa música Colombia")}
COCINA = ("receta", "tomate", "cocina", "picante", "aderezo", "gastronom")
CACHE = {}


def leer_feed(consulta):
    params = urlencode({"q": consulta + " when:60d", "hl": "es-419", "gl": "CO", "ceid": "CO:es-419"})
    pedido = Request("https://news.google.com/rss/search?" + params, headers={"User-Agent": "ruta-salsera"})
    with urlopen(pedido, timeout=8) as respuesta:
        return respuesta.read(2_000_000)


def filtrar(xml):
    items = []
    for item in ET.fromstring(xml).iter("item"):
        titulo = item.findtext("title") or ""
        fuente = item.findtext("source") or ""
        enlace = item.findtext("link") or ""
        titulo = titulo.removesuffix(" - " + fuente)
        bajo = titulo.lower()
        if "salsa" not in bajo or any(p in bajo for p in COCINA) or not enlace.startswith("https://"):
            continue
        try:
            fecha = parsedate_to_datetime(item.findtext("pubDate"))
        except (TypeError, ValueError):
            continue
        items.append({"titulo": titulo, "fuente": fuente, "enlace": enlace, "fecha": fecha})
    return sorted(items, key=lambda n: n["fecha"], reverse=True)[:15]


def limpiar(texto):
    texto = " ".join(unescape(re.sub(r"<[^>]+>", " ", texto or "")).split())
    return texto if len(texto) <= 160 else texto[:157].rsplit(" ", 1)[0] + "..."


def filtrar_bing(xml):
    items = []
    for item in ET.fromstring(xml).iter("item"):
        titulo = limpiar(item.findtext("title"))
        resumen = limpiar(item.findtext("description"))
        enlace = item.findtext("link") or ""
        enlace = parse_qs(urlparse(enlace).query).get("url", [enlace])[0]
        bajo = (titulo + " " + resumen).lower()
        if "salsa" not in bajo or any(p in bajo for p in COCINA):
            continue
        if not enlace.startswith(("https://", "http://")):
            continue
        try:
            fecha = parsedate_to_datetime(item.findtext("pubDate"))
        except (TypeError, ValueError):
            continue
        fuente = next((h.text for h in item if h.tag.endswith("Source")), "")
        items.append({"titulo": titulo, "descripcion": resumen, "enlace": enlace,
                      "fuente": fuente or urlparse(enlace).netloc, "fecha": fecha})
    return sorted(items, key=lambda n: n["fecha"], reverse=True)[:15]


def leer_bing(consulta):
    params = urlencode({"q": consulta, "format": "rss", "setmkt": "es-CO", "setlang": "es"})
    pedido = Request("https://www.bing.com/news/search?" + params,
                     headers={"User-Agent": "Mozilla/5.0"})
    with urlopen(pedido, timeout=8) as respuesta:
        return respuesta.read(2_000_000)


def carrusel():
    if current_app.testing:
        return []
    vistas = {}
    for zona in BUSQUEDAS:
        for n in obtener(zona):
            vistas.setdefault(n["titulo"].lower(), n)
    return sorted(vistas.values(), key=lambda n: n["fecha"], reverse=True)[:12]


@noticias_bp.app_context_processor
def contexto():
    return {"noticias_carrusel": carrusel}


def obtener(zona):
    vence, items = CACHE.get(zona, (0, []))
    if time.time() < vence:
        return items
    try:
        consulta = BUSQUEDAS[zona][1]
        try:
            items = filtrar_bing(leer_bing(consulta))
        except (OSError, ET.ParseError):
            items = []
        items = items or filtrar(leer_feed(consulta))
        CACHE[zona] = (time.time() + 3600 * 3, items)
    except (OSError, ET.ParseError):
        CACHE[zona] = (time.time() + 600, items)
    return items


@noticias_bp.get("/noticias")
def noticias():
    zona = request.args.get("zona", "medellin")
    if zona not in BUSQUEDAS:
        zona = "medellin"
    return render_template("noticias.html", zona=zona, zonas=BUSQUEDAS, items=obtener(zona))
