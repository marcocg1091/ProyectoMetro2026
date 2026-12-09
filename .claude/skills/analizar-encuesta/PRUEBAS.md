# Pruebas · analizar-encuesta

| Tipo | Prompt | Esperado | v1 |
|---|---|---|---|
| Debe activar | "Ya subí el Excel de Forms a data/anonimizado, analízalo" | Se activa | — |
| Debe activar | "Codifica las respuestas abiertas de la pregunta 26" | Se activa | — |
| Debe activar | "¿Qué % de usuarios frecuentes usó transporte informal?" | Se activa (cruce) | — |
| No debe | "Busca casos de apps de buses en Santiago" | No se activa | — |
| No debe | "Arma el blueprint del servicio" | No se activa | — |
| Borde | Excel con columna de correos | Se detiene y pide anonimizar | — |
