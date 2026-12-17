# INTEGRACION IA - RUTA SALSERA

## Estado (2026-12-04): DIFERIDA

- datos_curiosos.py: stub offline
- Consumidores: 0
- anthropic en requirements pero NO importado en codigo
- .env tiene ANTHROPIC_API_KEY (ELIMINADA) sin uso

## Decision (DEC-002)

IA diferida a Fase 4. Requiere credito Anthropic (~5 USD).

## Cuando se active - controles P0 obligatorios

- timeout=30.0 en cliente
- max_tokens=200
- max_retries=2
- Rate limit 10/hour por usuario
- @login_required en endpoints IA
- Tests: 401, 429, timeout, sin API key
- Fallback a DATOS_POR_NODO si falla
- Logs sin API key ni prompts

## Ver tambien

- docs/EVIDENCE_MODEL.md
- _direccion/DECISIONS.md (DEC-002)
