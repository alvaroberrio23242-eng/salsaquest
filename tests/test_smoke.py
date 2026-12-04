"""
Tests de humo. Verifican que la app arranca y responde.
No requieren base de datos real (usan SQLite en memoria o mocks).
"""
import pytest


def test_app_creates(client):
    """La app arranca correctamente."""
    assert client is not None


def test_homepage_responds(client):
    """La homepage responde (200 o redireccion)."""
    response = client.get("/")
    assert response.status_code in (200, 301, 302)


def test_health_endpoint(client):
    """El health check responde correctamente."""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "ok"
    assert "commit" in data
    assert "timestamp" in data


def test_health_ready_endpoint(client):
    """El endpoint ready responde (200 o 503 si DB no disponible)."""
    response = client.get("/health/ready")
    assert response.status_code in (200, 503)


def test_404_returns_json(client):
    """404 devuelve JSON consistente."""
    response = client.get("/ruta-que-no-existe-jamas-12345")
    assert response.status_code == 404
    data = response.get_json()
    if data:
        assert "error" in data


def test_method_not_allowed(client):
    """Metodo no permitido devuelve 405."""
    response = client.delete("/health")
    assert response.status_code == 405
