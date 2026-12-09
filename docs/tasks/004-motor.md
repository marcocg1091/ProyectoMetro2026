---
id: TASK-004
title: Motor determinista (ResultadoMotor)
milestone: "M1: Motor determinista"
priority: 1
estimate: 3
blockedBy: [TASK-002, TASK-003]
blocks: [TASK-005, TASK-007, TASK-009]
areas:
  - motor
parent: null
---

## Summary

Función pura `resolver(consulta, hora, feed, rangos)` que devuelve un `ResultadoMotor` según BR-01, BR-04 mínima, BR-05 y BR-07.

## Scope

### In scope

- `metronow/modelos.py` con `Consulta` y `ResultadoMotor` (PRD 4.2)
- `metronow/motor.py`: estado (`operando`, `no_operando`, `no_para_en_estacion`, `vencido`, `feriado`, `no_entendido`), ventanas del día, origen, alternativas, `cifras_permitidas`
- Ventana con `trip_id` vacío aplica a los dos sentidos (S-A5)

### Out of scope

- Redacción del texto (TASK-005)

## Deliverables

- `metronow/modelos.py`
- `metronow/motor.py`
- `tests/test_motor.py`

## Acceptance Criteria

- [ ] Pasan AC-01.1, 01.2, 01.4, 01.5, 01.6, 02.1 y 05.1 sobre los campos del resultado, con el feed real
- [ ] AC-01.3 sobre `fuente` y `fecha_lectura`
- [ ] El motor nunca calcula hora de paso por Naranjal ni minutos de espera

## Test Plan

- `python -m unittest tests.test_motor -v`

## Context

- PRD: `docs/producto/prd.md` (decisiones en la sección 0; contratos en 4.2; reglas en 7; textos en 7.1; supuestos en 7.2).
- Glosario: `docs/spec/glosario.md` — usar sus identificadores.
- Arquitectura: `docs/architecture.md`. Convenciones: `AGENTS.md`.
- Bloqueada por: TASK-002, TASK-003.

## Definition of Ready

- [x] Hidden assumptions from prior discussion are written down.
- [x] Required files, docs, and dependencies are explicitly referenced.
- [x] A coding agent could begin execution without additional planning context.

## Notes

Nunca se calcula ni se muestra un tiempo estimado (BR-02). Los datos de `data/crudo/` no se leen.
