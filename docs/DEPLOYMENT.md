# DESPLIEGUE - RUTA SALSERA

## Hosting: Render

## Variables de entorno

| Variable | Estado |
|---|---|
| SECRET_KEY | Configurada |
| DATABASE_URL | Configurada |
| ANTHROPIC_API_KEY (ELIMINADA) | Configurada (no usada) |

## Comando inicio

```
web: gunicorn run:app --bind 0.0.0.0:$PORT --workers 2 --timeout 60
```

## Health checks

- GET /health -> 200 si app viva
- GET /health/ready -> 200 si DB responde

## Checklist deploy

- [ ] .env NO en git
- [ ] git status limpio
- [ ] pytest pasa
- [ ] /health responde
