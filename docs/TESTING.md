# TESTING - RUTA SALSERA

## Archivos

| Archivo | Lineas | Contenido |
|---|---|---|
| tests/conftest.py | 49 | Fixtures |
| tests/test_ruta_salsera.py | 526 | Flujos existentes |
| tests/test_smoke.py | NUEVO | Humo app |
| tests/test_schemas.py | NUEVO | Validacion |
| tests/test_errors.py | NUEVO | Handlers error |

## Ejecutar

```powershell
pytest -v
```

## Cobertura objetivo

pytest --cov=app --cov-report=term-missing
