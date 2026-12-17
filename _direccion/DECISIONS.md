# REGISTRO DE DECISIONES - RUTA SALSERA

## Formato

- **Fecha:** YYYY-MM-DD
- **Decision:** Que se decidio
- **Contexto:** Por que surgio
- **Alternativas:** Que se considero
- **Consecuencias:** Que implica
- **Estado:** ACEPTADA / RECHAZADA / REVISAR

---

## DEC-001 - Tratar auth.py como falsos positivos

- **Fecha:** 2026-12-04
- **Decision:** Las lineas 24, 61 y 238 de `app/routes/auth.py` NO son secretos. Son `data.get('password')` (lectura de input del usuario).
- **Contexto:** El regex `asignacion sensible` del escaner genero falsos positivos.
- **Alternativas:** (a) Ignorar. (b) Revisar manualmente. (c) Rotar por precaucion.
- **Consecuencias:** Se elimina el bloqueo de Tarea 2. No se requiere rotacion.
- **Estado:** ACEPTADA

---

## DEC-002 - datos_curiosos.py se mantiene como stub offline

- **Fecha:** 2026-12-04
- **Decision:** NO activar integracion Anthropic en esta fase. El archivo `app/services/datos_curiosos.py` es un stub funcional que devuelve datos hardcodeados de salsa.
- **Contexto:** Diagnostico confirmo que no hay `import anthropic`, no hay cliente, no hay consumidores.
- **Alternativas:** (a) Activar IA con controles P0. (b) Archivar stub. (c) Mantener como esta.
- **Consecuencias:** Riesgo de consumo = 0. Se difiere la integracion IA a Fase 4.
- **Estado:** ACEPTADA

---

## DEC-003 - Documentar deuda tecnica antes de codigo

- **Fecha:** 2026-12-04
- **Decision:** Antes de tocar codigo Python, se crea documentacion profesional completa (CONTEXTO, DECISIONS, ROADMAP, SECURITY, etc.).
- **Contexto:** Auditorias repetidas generaron perdida de contexto.
- **Alternativas:** (a) Ir directo a parches. (b) Documentar primero.
- **Consecuencias:** Base solida para futuras fases. Fuente unica de verdad.
- **Estado:** ACEPTADA

---

## DEC-004 - Ruta Salsera NO se mezcla con Berrio AI

- **Fecha:** 2026-12-04
- **Decision:** Ambos proyectos mantienen repos, docs y credenciales independientes.
- **Contexto:** Riesgo de confusion tecnica y de portafolio.
- **Alternativas:** (a) Monorepo. (b) Independientes.
- **Consecuencias:** Cada proyecto es autocontenido y presentable por separado.
- **Estado:** ACEPTADA

---

## DEC-005 - No modificar /medellin al trabajar en /ruta-salsera

- **Fecha:** 2026-12-04
- **Decision:** La seccion `/medellin` se considera congelada hasta autorizacion especifica.
- **Contexto:** Evitar regresiones en seccion estable.
- **Alternativas:** (a) Refactor libre. (b) Congelar.
- **Consecuencias:** Cambios en `/medellin` requieren decision explicita nueva.
- **Estado:** ACEPTADA
