---
id: TASK-007
title: Intérprete de consultas por reglas
milestone: "M2: Respuesta segura y simulador"
priority: 2
estimate: 3
blockedBy: [TASK-004]
blocks: [TASK-008]
areas:
  - interpretacion
parent: null
---

## Summary

Convertir texto libre en `Consulta` sin modelo: servicio, sentido, intención y faltantes (S-A6).

## Scope

### In scope

- `metronow/interprete.py`: `interpretar_consulta(texto)` con normalización (tildes, mayúsculas, errores comunes: "super expreso norte", "ex 2", "expreso 10")
- Intenciones `operando`, `conviene`, `minutos`, `fuera_alcance`, `otro_tema`
- Servicio inexistente ("EX99") → `desconocido`
- Otra estación nombrada → `fuera_alcance`

### Out of scope

- Interpretación con modelo (TASK-010)

## Deliverables

- `metronow/interprete.py`
- `tests/test_interprete.py`

## Acceptance Criteria

- [ ] ≥ 90 % de consultas bien interpretadas en el set sintético (umbral provisional del PRD)
- [ ] "¿me conviene esperar?" sin servicio → `faltante = [servicio]`

## Test Plan

- `python -m unittest tests.test_interprete -v`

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
