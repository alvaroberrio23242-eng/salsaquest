"""Tests para el rate limit de /admin/login (Opcion B)."""


def _post(client, ip='1.2.3.4', username='x', password='y'):
    return client.post(
        '/admin/login',
        data={'username': username, 'password': password},
        headers={'X-Forwarded-For': ip},
    )


def test_login_bloquea_tras_5_intentos(client, monkeypatch):
    t = [1000.0]
    monkeypatch.setattr('app.routes.auth.time.time', lambda: t[0])

    for _ in range(5):
        r = _post(client, ip='9.9.9.9')
        assert r.status_code == 200

    r = _post(client, ip='9.9.9.9')
    assert r.status_code == 429
    assert 'Demasiados intentos' in r.get_data(as_text=True)

    # Avanzar 6 minutos -> ventana limpia
    t[0] += 301
    r = _post(client, ip='9.9.9.9')
    assert r.status_code == 200


def test_login_429_no_afecta_otra_ip(client, monkeypatch):
    t = [2000.0]
    monkeypatch.setattr('app.routes.auth.time.time', lambda: t[0])

    for _ in range(5):
        _post(client, ip='1.1.1.1')
    assert _post(client, ip='1.1.1.1').status_code == 429

    # Otra IP distinta no esta bloqueada
    assert _post(client, ip='2.2.2.2').status_code == 200


def test_login_429_devuelve_mensaje(client, monkeypatch):
    t = [3000.0]
    monkeypatch.setattr('app.routes.auth.time.time', lambda: t[0])

    for _ in range(5):
        _post(client, ip='3.3.3.3')
    r = _post(client, ip='3.3.3.3')
    assert r.status_code == 429
    body = r.get_data(as_text=True)
    assert 'Demasiados intentos' in body
    assert 'Espera 5 minutos' in body