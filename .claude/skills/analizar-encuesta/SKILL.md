---
name: analizar-encuesta
description: Tabula y analiza encuestas de usuarios (exportes de Microsoft Forms o Excel en data/anonimizado/) - frecuencias con n y %, cruces por segmento y codificación temática de respuestas abiertas con citas. Úsala cuando pidan analizar, tabular o resumir la encuesta, codificar respuestas abiertas o sacar porcentajes de los usuarios, aunque no nombren la skill.
---

# Analizar encuesta

1. **Fuente:** trabaja solo con archivos de `data/anonimizado/`. Si el archivo trae nombres, correos o teléfonos, detente y pide anonimizarlo primero.
2. **Perfil de la muestra:** n total, edad, género, ocupación, distrito y frecuencia de uso. Declara los sesgos.
3. **Preguntas cerradas:** tabla con opción, n y %, indicando el denominador. Si la pregunta permite varias respuestas, dilo, porque los % no suman 100.
4. **Preguntas abiertas:** lee todas las respuestas y crea de 4 a 8 códigos temáticos por pregunta. Para cada código: definición, n, % y 1 o 2 citas textuales. Las respuestas vacías o "no" se cuentan aparte.
5. **Cruces mínimos:** usuario frecuente (al menos 1 vez por semana) frente a ocasional, en las preguntas clave (claridad de información, emoción, qué hizo ante la demora).
6. **Salida:** `docs/investigacion/NN-encuesta-<tema>.md` con: 3 hallazgos (pirámide), tablas, códigos y sesgos.

## Reglas
- Redondea los % sin decimales y muestra siempre "x de n".
- No mezcles la emoción declarada con la interpretación: "resignación 46 %" es un dato; "los usuarios están ansiosos" no, si nadie lo dijo.
- Si hay una cifra previa (brief, pitch) que no coincide, anótala en una sección "Discrepancias con documentos previos".
