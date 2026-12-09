---
id: TASK-009
title: Conteo de llegadas con sesiones y rango
milestone: "M3: Canal, medición y modelo"
priority: 2
estimate: 3
blockedBy: [TASK-004]
blocks: []
areas:
  - medicion
parent: null
---

## Summary

Registrar sesiones y llegadas en CSV (CU-06) y calcular el rango según DP-3 provisional.

## Scope

### In scope

- `python -m metronow.conteo iniciar|llegada|cerrar|resumen`
- `data/conteos/sesiones.csv` y `data/conteos/llegadas.csv`
- `metronow/rango.py`: intervalos solo dentro de la misma sesión y servicio cubierto; ≥ 20 intervalos por servicio, sentido y franja de una hora, últimos 28 días, percentiles 25 y 75

### Out of scope

- Formulario web

## Deliverables

- `metronow/conteo.py`
- `metronow/rango.py`
- `tests/test_conteo.py`

## Acceptance Criteria

- [ ] AC-06.1 a 06.4
- [ ] Sin datos suficientes, `rango` es vacío y la respuesta dice "sin dato de espera"
- [ ] Con datos suficientes, AC-03.2

## Test Plan

- `python -m unittest tests.test_conteo -v`

## Context

- PRD: `docs/producto/prd.md` (decisiones en la sección 0; contratos en 4.2; reglas en 7; textos en 7.1; supuestos en 7.2).
- Glosario: `docs/spec/glosario.md` — usar sus identificadores.
- Arquitectura: `docs/architecture.md`. Convenciones: `AGENTS.md`.
- Bloqueada por: TASK-004.

## Definition of Ready

- [x] Hidden assumptions from prior discussion are written down.
- [x] Required files, docs, and dependencies are explicitly referenced.
- [x] A coding agent could begin execution without additional planning context.

## Notes

Nunca se calcula ni se muestra un tiempo estimado (BR-02). Los datos de `data/crudo/` no se leen.
