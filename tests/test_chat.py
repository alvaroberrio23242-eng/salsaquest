"""Tests del chatbot de Ruta Salsera (sin llamadas reales a Gemini)."""

import httpx
import pytest

from app.services import chat_service as cs


@pytest.fixture(autouse=True)
def _limpio(monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    monkeypatch.delenv("GEMINI_MODEL", raising=False)
    cs.reiniciar_limites()
    yield
    cs.reiniciar_limites()


@pytest.fixture
def client(app):
    return app.test_client()


class Resp:
    def __init__(self, status=200, texto="Respuesta simulada"):
        self.status_code = status
        self._texto = texto

    def raise_for_status(self):
        if self.status_code >= 400:
            raise httpx.HTTPStatusError(
                "error",
                request=httpx.Request("POST", "http://x"),
                response=httpx.Response(self.status_code),
            )

    def json(self):
        return {"candidates": [{"content": {"parts": [{"text": self._texto}]}}]}


def test_tokenizar_ignora_tildes_y_mayusculas():
    assert "medellin" in cs.tokenizar("MEDELLÍN")


def test_buscar_encuentra_son_havana():
    docs = cs.buscar("Son Havana Laureles")
    nombres = [cs.normalizar(cs.nombre_de(d["reg"])) for d in docs]
    assert any("son havana" in n for n in nombres)


def test_contexto_marca_datos_faltantes():
    doc = {
        "tipo": "bar",
        "reg": {
            "nombre": "X",
            "telefono": None,
            "horario": "PENDING_DATA",
            "descripcion": "d",
        },
    }
    ctx = cs.contexto_de([doc])
    assert "telefono: SIN DATO" in ctx
    assert "horario: SIN DATO" in ctx


def test_prompt_prohibe_inventar():
    assert "SIN DATO" in cs.SISTEMA
    assert "No inventes" in cs.SISTEMA


def test_responder_sin_key_devuelve_lista():
    r = cs.responder("bares de salsa en Laureles")
    assert r["modo"] == "lista"
    assert r["fuentes"]


def test_responder_sin_resultados():
    r = cs.responder("xyzqw")
    assert r["modo"] == "sin_resultados"
    assert r["fuentes"] == []


def test_responder_con_gemini_simulado(monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "clave-falsa-test")
    llamadas = []

    def falso(url, json=None, headers=None, timeout=None):
        llamadas.append((url, headers))
        return Resp(200, "Hola desde el mock")

    r = cs.responder("Son Havana", post=falso)
    assert r["modo"] == "ia"
    assert r["respuesta"] == "Hola desde el mock"
    url, headers = llamadas[0]
    assert headers["x-goog-api-key"] == "clave-falsa-test"
    assert "clave-falsa-test" not in url


def test_respaldo_si_el_primer_modelo_da_429(monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "clave-falsa-test")
    urls = []
    respuestas = [Resp(429), Resp(200, "ok")]

    def falso(url, json=None, headers=None, timeout=None):
        urls.append(url)
        return respuestas[len(urls) - 1]

    r = cs.responder("Son Havana", post=falso)
    assert r["modo"] == "ia"
    assert len(urls) == 2
    assert "flash-lite" in urls[0]
    assert "flash-lite" not in urls[1]


def test_si_gemini_falla_cae_a_lista(monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "clave-falsa-test")

    def falso(url, json=None, headers=None, timeout=None):
        raise httpx.ConnectError("sin red")

    r = cs.responder("Son Havana", post=falso)
    assert r["modo"] == "lista"


def test_si_ambos_modelos_dan_429_cae_a_lista(monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "clave-falsa-test")

    def falso(url, json=None, headers=None, timeout=None):
        return Resp(429)

    assert cs.responder("Son Havana", post=falso)["modo"] == "lista"


def test_limite_por_ip():
    for i in range(cs.LIMITE_IP_MIN):
        assert cs.permitir("a", ahora=100.0 + i)
    assert not cs.permitir("a", ahora=106.0)
    assert cs.permitir("b", ahora=106.0)
    assert cs.permitir("a", ahora=200.0)


def test_limite_global_por_hora():
    for i in range(cs.LIMITE_GLOBAL_HORA):
        assert cs.permitir(f"ip{i}", ahora=1000.0)
    assert not cs.permitir("otra", ahora=1001.0)
    assert cs.permitir("otra", ahora=1000.0 + 3601)


def test_endpoint_ok(client):
    r = client.post("/api/chat", json={"mensaje": "salsa en Laureles"})
    assert r.status_code == 200
    d = r.get_json()
    assert d["success"] is True
    assert d["modo"] == "lista"


def test_endpoint_rechaza_vacio_y_largo(client):
    assert client.post("/api/chat", json={"mensaje": "   "}).status_code == 400
    assert client.post("/api/chat", json={}).status_code == 400
    assert client.post("/api/chat", json={"mensaje": 123}).status_code == 400
    largo = "x" * (cs.MAX_PREGUNTA + 1)
    assert client.post("/api/chat", json={"mensaje": largo}).status_code == 400


def test_endpoint_limita_peticiones(client):
    for _ in range(cs.LIMITE_IP_MIN):
        assert client.post("/api/chat", json={"mensaje": "salsa"}).status_code == 200
    assert client.post("/api/chat", json={"mensaje": "salsa"}).status_code == 429


@pytest.mark.parametrize(
    "texto", ["hola", "Hola!", "buenas tardes", "gracias", "ayuda", "¿Quién eres?"]
)
def test_saludo_responde_sin_buscar_ni_llamar_a_gemini(monkeypatch, texto):
    monkeypatch.setenv("GEMINI_API_KEY", "clave-falsa-test")

    def falso(url, json=None, headers=None, timeout=None):
        raise AssertionError("no debe llamar a Gemini en un saludo")

    r = cs.responder(texto, post=falso)
    assert r["modo"] == "saludo"
    assert r["fuentes"] == []
    assert "Laureles" in r["respuesta"]


def test_saludo_con_pregunta_real_sigue_buscando():
    r = cs.responder("hola, donde queda Son Havana")
    assert r["modo"] == "lista"
    assert r["fuentes"]


def test_sin_resultados_sugiere_ejemplos():
    r = cs.responder("xyzqw")
    assert r["modo"] == "sin_resultados"
    assert "Laureles" in r["respuesta"]


def test_endpoint_saludo(client):
    r = client.post("/api/chat", json={"mensaje": "hola"})
    assert r.status_code == 200
    assert r.get_json()["modo"] == "saludo"


def test_limpiar_excluye_contradicted():
    reg = {"name": "X", "evidence_status": "CONTRADICTED"}
    assert cs.limpiar_registro(reg) is cs.EXCLUIDO
    assert (
        cs.limpiar_registro({"name": "Y", "evidence_status": "DO_NOT_USE"})
        is cs.EXCLUIDO
    )


def test_limpiar_descarta_anidados_excluidos():
    lista = [
        {"name": "ok", "evidence_status": "VERIFIED_PRIMARY"},
        {"name": "malo", "evidence_status": "CONTRADICTED"},
    ]
    r = cs.limpiar_registro({"name": "grupo", "items": lista})
    assert [i["name"] for i in r["items"]] == ["ok"]


def test_limpiar_atribuido_agrega_nota_y_quita_claves_internas():
    reg = {
        "name": "A",
        "evidence_status": "ATTRIBUTED",
        "source_ids": ["x"],
        "attribution": "Segun Z.",
    }
    r = cs.limpiar_registro(reg)
    assert r["nota_evidencia"] == cs.NOTA_EVIDENCIA
    assert "evidence_status" not in r
    assert "source_ids" not in r
    assert r["attribution"] == "Segun Z."


def test_limpiar_verificado_no_agrega_nota():
    r = cs.limpiar_registro({"name": "V", "evidence_status": "VERIFIED_PRIMARY"})
    assert "nota_evidencia" not in r
    assert r == {"name": "V"}


def test_nombres_excluidos_con_modulo_falso():
    from types import SimpleNamespace

    mod = SimpleNamespace(
        RUTA_LUGARES=[
            {"name": "El Eslabón Prendido", "evidence_status": "CONTRADICTED"},
            {"name": "Son Havana", "evidence_status": "VERIFIED_PRIMARY"},
        ]
    )
    assert cs.nombres_excluidos(mod) == {"el eslabon prendido"}


def test_indice_filtra_registros_excluidos(monkeypatch):
    monkeypatch.setattr(cs, "nombres_excluidos", lambda: {"el eslabon prendido"})
    fuentes = (("bar", [{"nombre": "El Eslabón Prendido"}, {"nombre": "Otro bar"}]),)
    nombres = [cs.nombre_de(d["reg"]) for d in cs.construir_indice(fuentes)]
    assert nombres == ["Otro bar"]


def test_indice_incluye_datos_auditados():
    tipos = {d["tipo"] for d in cs.obtener_indice()}
    assert {"orquesta", "linea_tiempo", "ruta_lugar"} <= tipos


def test_buscar_fruko_encuentra_orquesta_auditada():
    docs = cs.buscar("Fruko y sus Tesos")
    assert any(d["tipo"] == "orquesta" for d in docs)


def test_nombre_y_descripcion_con_claves_alternativas():
    assert cs.nombre_de({"name": "A"}) == "A"
    assert cs.nombre_de({"title": "B"}) == "B"
    assert cs.descripcion_de({"text": "hola"}) == "hola"
    assert cs.descripcion_de({"description": "d"}) == "d"
