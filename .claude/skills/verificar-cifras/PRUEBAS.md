# Pruebas · verificar-cifras

| Tipo | Prompt | Esperado | v1 |
|---|---|---|---|
| Debe activar | "Revisa si las cifras del pitch están bien" | Se activa | — |
| Debe activar | "¿El 63 % de ansiedad tiene fuente?" | Se activa y lo marca como Mal etiquetada | — |
| Debe activar | "Audita docs/producto/vision.md" | Se activa | — |
| No debe | "Corrige la ortografía del PRD" | No se activa | — |
| No debe | "Busca datos de pasajeros diarios del Metropolitano" | No se activa (es `deep-research`) | — |
| Borde | Documento sin ninguna cifra | Lo reporta y no inventa hallazgos | — |
