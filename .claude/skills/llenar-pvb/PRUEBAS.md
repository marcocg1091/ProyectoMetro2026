# Pruebas · llenar-pvb

| Tipo | Prompt | Esperado | v1 |
|---|---|---|---|
| Debe activar | "Completa el Product Vision Board" | Se activa | — |
| Debe activar | "¿Cuál es nuestro moat y nuestro durability score?" | Se activa | — |
| Debe activar | "Actualiza la visión con el deep research nuevo" | Se activa | — |
| No debe | "Escribe el PRD con V1, Después y Nunca" | No se activa (es del `product-manager`) | — |
| No debe | "Evalúa el PVB con nota A-D" | No se activa (es `evaluate-spec` / `evaluador-spec`) | — |
| Borde | Sin deep research de crítica todavía | Llena lo posible y marca los riesgos como pendientes, sin inventar | — |
