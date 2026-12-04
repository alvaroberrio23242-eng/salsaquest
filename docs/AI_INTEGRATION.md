# INTEGRACION IA - RUTA SALSERA

## Estado actual: STUB OFFLINE

- NO importa anthropic
- NO instancia cliente
- NO lee ANTHROPIC_API_KEY
- SI tiene generar_dato_curioso() con datos hardcodeados
- Consumidores: 0

**DEC-002:** NO activar IA en esta fase. Diferida a Fase 4.

## Si se activa en el futuro

Controles P0 obligatorios:
- timeout de conexion y lectura
- max_tokens por operacion
- rate limiting por usuario
- login_required en endpoints
- manejo de errores sin filtrar detalles

## Reglas de negocio IA

1. Priorizar datos de la plataforma
2. NO inventar eventos/precios/horarios
3. Reconocer cuando no hay info suficiente
4. Citar fuente cuando dependa de ella
5. Fallback offline cuando Anthropic falle
