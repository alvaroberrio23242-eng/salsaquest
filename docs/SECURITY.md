# SEGURIDAD - RUTA SALSERA

## Estado actual (2026-12-04)

### Clasificacion de detecciones auth.py

| Linea | Codigo | Clasificacion | Motivo |
|---|---|---|---|
| 24 | `password = data.get('password')` | FALSO POSITIVO | Lectura de input del request |
| 61 | `password = data.get('password')` | FALSO POSITIVO | Lectura de input del request |
| 238 | `password = request.form.get('password', '')` | FALSO POSITIVO | Lectura de formulario |

**Conclusion:** No hay secretos reales hardcodeados en `auth.py`.

### Gestion de secretos

| Archivo | Estado | Accion |
|---|---|---|
| `.env` | Contiene ANTHROPIC_API_KEY (ELIMINADA) | Verificar que esta en `.gitignore` |
| `.env.example` | NO documenta ANTHROPIC_API_KEY (ELIMINADA) | **AGREGAR** |
| Codigo Python | Sin secretos hardcodeados | OK |

### Integracion Anthropic

- **Import en codigo:** NO existe
- **Cliente instanciado:** NO existe
- **Endpoints consumidores:** NINGUNO
- **Riesgo de consumo:** NULO
- **Riesgo de filtrado de key:** NULO (no se usa)

## Checklist de seguridad (si se activa IA en el futuro)

### Antes de activar
- [ ] Verificar que `.env` esta en `.gitignore`
- [ ] Confirmar que `.env` NO esta en `git ls-files`
- [ ] Agregar `ANTHROPIC_API_KEY (ELIMINADA)` a `.env.example` con valor placeholder
- [ ] Documentar proceso de rotacion de credenciales

### Al activar
- [ ] Importar `anthropic` solo en `datos_curiosos.py`
- [ ] Instanciar cliente leyendo de `os.environ['ANTHROPIC_API_KEY (ELIMINADA)']`
- [ ] Configurar `timeout` (conexion y lectura)
- [ ] Configurar `max_tokens` por operacion
- [ ] Nunca exponer API key en respuestas HTTP
- [ ] Nunca loggear API key ni prompts internos
- [ ] Manejar errores de Anthropic sin filtrar detalles

### Al exponer endpoints
- [ ] `@login_required` en todos los endpoints de IA
- [ ] Verificar `current_user.is_authenticated`
- [ ] Rate limiting por usuario (flask-limiter)
- [ ] Rate limiting por IP (para anonimos)
- [ ] Cuota diaria por usuario
- [ ] Validacion de input (longitud maxima, tipos)
- [ ] Prevencion de inyeccion de prompts

### Tests obligatorios
- [ ] Usuario no autenticado recibe 401/403
- [ ] Usuario autenticado accede correctamente
- [ ] Rate limit devuelve 429
- [ ] Timeout devuelve error controlado
- [ ] API key invalida devuelve error controlado
- [ ] Respuesta excede max_tokens → truncada o error
- [ ] Sin API key configurada → falla gracefully

## Politica de logs

**NUNCA loggear:**
- API keys
- Passwords
- Tokens de sesion
- Contenido completo de prompts de usuario
- Respuestas completas de Anthropic

**SIEMPRE loggear:**
- Timestamp
- Endpoint
- Codigo HTTP
- Duracion
- User ID (cuando aplique)
- Tipo de error (sin detalles sensibles)
