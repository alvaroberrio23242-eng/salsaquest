# ARQUITECTURA - RUTA SALSERA

## Estructura

```
ruta-salsera/
  app/
    __init__.py        Factory, registra blueprints
    models/            Modelos SQLAlchemy
    routes/
      auth.py          272 lineas
      content.py       121 lineas
      main.py           98 lineas
      timeline.py      108 lineas
    services/
      datos_curiosos.py     32 lineas - STUB offline
    errors/            NUEVO - handlers
    schemas/           NUEVO - validacion
    health/            NUEVO - health check
    templates/
    static/
  tests/
  .github/workflows/ci.yml  NUEVO
  requirements.txt
  pytest.ini               NUEVO
  run.py
```

## Blueprints

| Blueprint | Archivo | Prefijo |
|---|---|---|
| main_bp | main.py | (raiz) |
| auth_bp | auth.py | /auth |
| timeline_bp | timeline.py | /api/timeline |
| content_bp | content.py | /api |
| health_bp | health/ | /health |

## Servicio IA actual

datos_curiosos.py -> generar_dato_curioso() -> random.choice(DATOS_POR_NODO)

NO llama a Anthropic. Sin consumidores. Stub offline.

## Deuda tecnica

1. datos_curiosos.py es stub (decidir: activar o archivar)
2. Sin Flask-Migrate
3. Sin tests de IA (no aplica)
