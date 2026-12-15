# CONTEXTO TECNICO - RUTA SALSERA

**Fecha:** 2026-12-04
**Repo:** D:\Proyectos\ruta-salsera
**Commit:** 596971b (arbol limpio)
**Stack:** Python 3.11+ / Flask 3.1 / SQLAlchemy 2.0 / PostgreSQL / Anthropic SDK

## Hechos CONFIRMADOS por diagnostico

| Elemento | Estado | Evidencia |
|---|---|---|
| auth.py L24, L61, L238 | FALSOS POSITIVOS | `data.get('password')` = input de request |
| datos_curiosos.py | STUB OFFLINE | 32 lineas, solo `random.choice()` |
| `generar_dato_curioso()` | CODIGO MUERTO | Sin consumidores en `app/` |
| `import anthropic` en codigo | NO EXISTE | Solo en requirements.txt |
| Cliente `Anthropic()` | NO EXISTE | Ninguna instancia |
| `.env` tiene `ANTHROPIC_API_KEY (ELIMINADA)` | SI | Pero nadie la lee |
| `.env.example` documenta key | NO | Inconsistencia |
| `anthropic==0.119.0` en requirements | SI | Dependencia declarada |
| Timeout / max_tokens / rate limit | NO EXISTEN | 0 controles |
| Tests existentes | SI | conftest.py (49L) + test_ruta_salsera.py (526L) |
| app/__init__.py lee SECRET_KEY de env | SI | Correcto |
| app/__init__.py lee DATABASE_URL de env | SI | Correcto |
| Blueprints registrados | 4 | main, auth, timeline, content |

## Veredicto de seguridad

- **Riesgo de consumo Anthropic hoy:** NULO (no hay llamada)
- **`.env` en git:** Verificar con `git ls-files .env` (debe estar vacio)
- **Secretos reales hardcodeados:** Ninguno detectado en codigo

## Deuda tecnica priorizada

1. `datos_curiosos.py` es stub sin consumidores (decidir: activar o archivar)
2. `.env.example` no documenta `ANTHROPIC_API_KEY (ELIMINADA)`
3. `anthropic` instalado pero no usado
4. Sin timeout/max_tokens/rate limit (solo importa si se activa IA)
5. Sin CI configurado
6. Sin tests especificos de seguridad IA

## Reglas de trabajo

1. No pegar prompts en consola. Usar archivos `.ps1`.
2. Diagnostico antes de modificar.
3. Evidencia antes de conclusiones.
4. Una tarea ejecutable por respuesta.
5. Etiquetar: CONFIRMADO / PARCIAL / PENDIENTE.
6. No mezclar Ruta Salsera con Berrio AI.
7. No modificar `/medellin` al trabajar en `/ruta-salsera`.
8. Ningun secreto real en chat, repo o docs.
9. Commit/push/deploy solo con autorizacion explicita.
10. Registrar decisiones importantes en `_direccion/DECISIONS.md`.
