# ROADMAP - RUTA SALSERA

## Estado actual (2026-12-04)

- **Commit:** 596971b
- **Fase activa:** Fase 0 - Diagnostico P0
- **Riesgo Anthropic:** NULO (no hay llamada real)
- **Deuda tecnica:** Documentada en CONTEXTO_TECNICO.md

---

## Fase 0 - Diagnostico P0 (ACTIVA)

**Estado:** CERRADA
**Prioridad:** P0 - Inmediata
**Entregables:**
- [x] Clasificar las 3 detecciones de auth.py → falsos positivos
- [x] Localizar inicializacion Anthropic → no existe
- [x] Mapear endpoints consumidores → ninguno
- [x] Verificar controles actuales → 0 controles
- [x] Documentar hallazgos

**Criterio de cierre:** Mapa real de riesgos con evidencia.

---

## Fase 1 - Proteccion Anthropic (SI SE ACTIVA IA)

**Estado:** DIFERIDA
**Prioridad:** P0 - Critica
**Bloqueador:** No hay integracion IA activa (DEC-002)

**Entregables (solo si se activa):**
- [ ] Gestion de secretos via env vars
- [ ] Autenticacion en endpoints IA
- [ ] Rate limiting por usuario/IP
- [ ] Timeout de conexion y lectura
- [ ] max_tokens por operacion
- [ ] Cuotas de consumo
- [ ] Manejo de errores y logs seguros

---

## Fase 2 - Backend y calidad

**Estado:** PENDIENTE
**Prioridad:** P1 - Alta

**Entregables:**
- [ ] Validacion de datos en rutas
- [ ] Separacion de responsabilidades
- [ ] Revision de consultas SQLAlchemy
- [ ] Manejo de errores consistente
- [ ] Tests de flujos criticos
- [ ] CI con GitHub Actions

---

## Fase 3 - Datos y evidencia

**Estado:** PENDIENTE
**Prioridad:** P1 - Alta

**Entregables:**
- [ ] Revisar modelos actuales
- [ ] Sistema de fuentes y referencias
- [ ] Niveles de evidencia (VERIFIED_PRIMARY, etc.)
- [ ] Actualizacion de eventos

---

## Fase 4 - IA especializada (SI SE DECIDE ACTIVAR)

**Estado:** DIFERIDA
**Prioridad:** P1 - Alta
**Bloqueador:** Decision sobre activacion IA

**Entregables:**
- [ ] Mejorar consultas a Anthropic
- [ ] Contexto de informacion controlado
- [ ] Respuestas con referencias
- [ ] Controles contra alucinaciones
- [ ] Evaluacion de calidad
- [ ] Estudio de RAG especializado

---

## Fase 5 - UX/UI

**Estado:** PENDIENTE
**Prioridad:** P2 - Importante

**Entregables:**
- [ ] Rediseño de inicio
- [ ] Navegacion consistente
- [ ] Mapa interactivo
- [ ] Fichas de lugares
- [ ] Responsive
- [ ] Accesibilidad WCAG AA
- [ ] Identidad visual unificada

---

## Fase 6 - Operacion y despliegue

**Estado:** PENDIENTE
**Prioridad:** P2 - Importante

**Entregables:**
- [ ] Health check endpoint
- [ ] Configuracion dev/prod separada
- [ ] Migraciones verificadas
- [ ] Observabilidad (logs)
- [ ] CI/CD
- [ ] Verificacion de Render

---

## Fase 7 - Portafolio profesional

**Estado:** PENDIENTE
**Prioridad:** P2 - Entrega

**Entregables:**
- [ ] README completo
- [ ] Documentacion tecnica
- [ ] Capturas reales
- [ ] Demo en Render verificada
- [ ] Evidencia de pruebas
- [ ] Tarjeta de proyecto HTML

---

## Metricas de exito

| Indicador | Evidencia esperada |
|---|---|
| Seguridad secretos | Ningun secreto real expuesto |
| Proteccion IA | Controles en todas las rutas (si aplica) |
| Rate limiting | Prueba de limite superado |
| Timeout | Prueba de proveedor lento |
| Tests | Suite reproducible verde |
| Documentacion | Instalacion reproducible |
| Demo | URL funcional verificada |
