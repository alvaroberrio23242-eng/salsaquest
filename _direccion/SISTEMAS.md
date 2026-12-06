# DIFERENCIACION DE SISTEMAS BERRio

| Sistema | Tipo | Stack | Prioridad | Proposito | NO confundir con |
|---|---|---|---|---|---|
| Ruta Salsera | Web app | Python + Flask + Anthropic | P0 | Cultura salsera Medellin + IA | Berrio AI |
| Berrio AI | RAG / AI | Python + BM25 + Gemini | P1 | Evaluacion RAG reproducible | Ruta Salsera |
| MarketLens AI | Analisis cuant. | Python + backend | P1 | Datos financieros | Berrio AI |
| ReviewTap | Web app | Flask (verificar) | P2 | Reviews + auth | EduPack |
| EduPack | Web app | Flask (verificar) | P2 | Contenido educativo | ReviewTap |
| CodeAudit | CLI | Python | P2 | Analisis de codigo | OSINT Search |
| OSINT Search | Herramienta | Python | P3 | Busqueda OSINT | CodeAudit |

## Colores de identidad

- Ruta Salsera  → #E63946 (rojo salsa)
- Berrio AI     → #457B9D (azul AI)
- MarketLens    → #2A9D8F (verde datos)
- ReviewTap     → #F4A261 (naranja)
- EduPack       → #6A4C93 (violeta)
- CodeAudit     → #264653 (petroleo)
- OSINT Search  → #8D6E63 (marron)

## Regla

Cada sistema tiene:
- Repo Git independiente
- README propio
- Base de datos separada
- Credenciales propias
- Documentacion propia
- Demo independiente
