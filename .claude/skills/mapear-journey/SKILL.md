---
name: mapear-journey
description: Construye un customer journey (actual o futuro) y un service blueprint en Markdown - etapas, acciones del pasajero, puntos de contacto, emociones, dolores con evidencia, procesos de soporte y oportunidades. Úsala cuando pidan journey map, mapa de viaje, blueprint, puntos de dolor o momentos de verdad del pasajero, aunque no nombren la skill.
---

# Mapear journey y blueprint

1. Pregunta o confirma: ¿journey **actual** (as-is) o **futuro** (to-be)? ¿Qué escenario (por ejemplo, la ida al trabajo en hora punta desde una estación de la troncal)?
2. **Etapas** sugeridas: planificar → llegar a la estación → esperar → abordar → viajar → transbordar → llegar.
3. Por etapa, una tabla con estas filas:
   - Acción del pasajero
   - Punto de contacto (pantalla, altavoz, orientador, app, WhatsApp)
   - Emoción (−2 a +2) con su evidencia
   - Dolor, con su dato (n, %) o cita
   - Lo que pasa detrás (operador, centro de control, ATU)
   - Soporte (datos, sistemas)
   - Oportunidad
4. Marca el **momento de verdad**: la etapa donde se pierde al pasajero (por ejemplo, la espera sin información → transporte informal).
5. En el journey futuro, agrega por etapa el rol de la IA: actúa sola, pide confirmación o solo sugiere.
6. Salida: `docs/investigacion/journey-actual.md` o `docs/diseno/blueprint-<nombre>.md`.

## Reglas
- Cada dolor necesita evidencia; si no la tiene, va como "Supuesto" y se agrega a las preguntas de entrevista.
- Un solo escenario por documento.
