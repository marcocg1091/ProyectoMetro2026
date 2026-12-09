---
id: TASK-005
title: Redacción por plantilla con los textos exactos
milestone: "M2: Respuesta segura y simulador"
priority: 2
estimate: 2
blockedBy: [TASK-004]
blocks: [TASK-006]
areas:
  - respuesta
parent: null
---

## Summary

Construir el mensaje único a partir del `ResultadoMotor` con los textos de la sección 7.1 del PRD, sin modelo.

## Scope

### In scope

- `metronow/redaccion.py`: `redactar(resultado, consulta)`
- Textos de 7.1 en `metronow/textos.py`
- Fuente y fecha día-mes-año en toda respuesta con dato (BR-06); "Tú decides" al final de la sugerencia (AC-02.4)
- Marca "(horario transcrito de una imagen del portal)" (S-A7)

### Out of scope

- Redacción con modelo (TASK-010)

## Deliverables

- `metronow/textos.py`
- `metronow/redaccion.py`
- `tests/test_redaccion.py`

## Acceptance Criteria

- [ ] AC-01.3 sobre el texto
- [ ] AC-02.2, 02.3, 02.4 y AC-03.1
- [ ] Pide minutos → antepone el texto de BR-02

## Test Plan

- `python -m unittest tests.test_redaccion -v`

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
