---
id: TASK-003
title: Calendario de servicio y feriados
milestone: "M1: Motor determinista"
priority: 2
estimate: 2
blockedBy: [TASK-001]
blocks: [TASK-004]
areas:
  - motor
parent: null
---

## Summary

Resolver el día de servicio y el tipo de día para una hora de Lima (S-A3 a S-A5).

## Scope

### In scope

- `metronow/calendario.py`: `dia_servicio(hora)` y `tipos_dia_aplicables(fecha)` (LV, SAB, DOM y combinados VIE-SAB, MIE-VIE, SAB-MAR)
- Horas mayores a 24:00 cuentan para el día anterior
- `es_feriado(fecha)` con la lista de `data/referencia/feriados_pe.csv` (2026-2027)
- Límites inclusivos (S-A3)

### Out of scope

- Cargar feriados desde internet

## Deliverables

- `metronow/calendario.py`
- `data/referencia/feriados_pe.csv`
- `tests/test_calendario.py`

## Acceptance Criteria

- [ ] Sábado 01:00 cae en el día de servicio del viernes (Lechucero VIE-SAB 23:30-28:00 opera)
- [ ] 25-dic-2026 es feriado
- [ ] 09:00:00 está dentro de una ventana que termina a las 09:00

## Test Plan

- `python -m unittest tests.test_calendario -v`

## Context

- PRD: `docs/producto/prd.md` (decisiones en la sección 0; contratos en 4.2; reglas en 7; textos en 7.1; supuestos en 7.2).
- Glosario: `docs/spec/glosario.md` — usar sus identificadores.
- Arquitectura: `docs/architecture.md`. Convenciones: `AGENTS.md`.
- Bloqueada por: TASK-001.

## Definition of Ready

- [x] Hidden assumptions from prior discussion are written down.
- [x] Required files, docs, and dependencies are explicitly referenced.
- [x] A coding agent could begin execution without additional planning context.

## Notes

Nunca se calcula ni se muestra un tiempo estimado (BR-02). Los datos de `data/crudo/` no se leen.
