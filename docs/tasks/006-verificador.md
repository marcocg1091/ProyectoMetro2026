---
id: TASK-006
title: Verificador de cifras y set de prueba
milestone: "M2: Respuesta segura y simulador"
priority: 1
estimate: 3
blockedBy: [TASK-005]
blocks: [TASK-008]
areas:
  - respuesta
  - calidad
parent: null
---

## Summary

Implementar `verificar_cifras()` (BR-13) y el set de prueba de al menos 100 consultas (40 que piden minutos).

## Scope

### In scope

- `metronow/verificador.py`: detecta cifras en dígitos y en palabras ("diez", "media hora") y frases "llega en", "en N min", "próximo bus"
- `tests/datos/set_prueba.csv` con columnas texto, servicio, sentido, intencion, origen (`sintetica`)
- Prueba que corre el pipeline completo sobre el set y exige 0 fallas

### Out of scope

- Frases reales del andén (las agrega el usuario)

## Deliverables

- `metronow/verificador.py`
- `tests/datos/set_prueba.csv`
- `tests/test_verificador.py`
- `tests/test_barrera.py`

## Acceptance Criteria

- [ ] Una respuesta con "llega en 5 min" falla
- [ ] Las horas de la ventana y el nombre "SXN-22A" pasan
- [ ] Barrera: 0 respuestas con tiempo estimado en el set

## Test Plan

- `python -m unittest tests.test_verificador tests.test_barrera -v`

## Context

- PRD: `docs/producto/prd.md` (decisiones en la sección 0; contratos en 4.2; reglas en 7; textos en 7.1; supuestos en 7.2).
- Glosario: `docs/spec/glosario.md` — usar sus identificadores.
- Arquitectura: `docs/architecture.md`. Convenciones: `AGENTS.md`.
- Bloqueada por: TASK-005.

## Definition of Ready

- [x] Hidden assumptions from prior discussion are written down.
- [x] Required files, docs, and dependencies are explicitly referenced.
- [x] A coding agent could begin execution without additional planning context.

## Notes

Nunca se calcula ni se muestra un tiempo estimado (BR-02). Los datos de `data/crudo/` no se leen.
