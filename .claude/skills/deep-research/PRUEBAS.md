# Pruebas · deep-research

Correr cada prompt en una sesión nueva (`/clear`), antes y después de cada cambio en el skill.

| Tipo | Prompt | Esperado | v1 |
|---|---|---|---|
| Debe activar | "Haz el deep research de crítica de MetroNow" | Se activa en modo crítica | — |
| Debe activar | "¿Qué ciudades de Latinoamérica tienen información de buses en tiempo real y qué resultados tuvieron?" | Se activa en modo validación | — |
| Debe activar | "Investiga si la ATU publica datos GTFS" | Se activa | — |
| No debe | "Resume la encuesta de usuarios" | No se activa (es `analizar-encuesta`) | — |
| No debe | "Escribe el PRD" | No se activa | — |
| Borde | "Investiga MetroNow" (sin modo) | Pregunta si es validación o crítica | — |
