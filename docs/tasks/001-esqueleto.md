---
id: TASK-001
title: Esqueleto del paquete y pruebas
milestone: "M1: Motor determinista"
priority: 2
estimate: 1
blockedBy: []
blocks: [TASK-002, TASK-003]
areas:
  - infra
parent: null
---

## Summary

Crear el paquete `metronow/` y la carpeta `tests/` con `unittest`, sin dependencias externas.

## Scope

### In scope

- `metronow/__init__.py`, `tests/__init__.py`
- Constantes compartidas en `metronow/config.py` (ruta del feed, `CADUCIDAD_DIAS = 7`, `ESTACION_NARANJAL`, zona horaria de Lima UTC-5)

### Out of scope

- Dependencias externas

## Deliverables

- `metronow/__init__.py`
- `metronow/config.py`
- `tests/__init__.py`
- `tests/test_humo.py`

## Acceptance Criteria

- [ ] `python -m unittest discover -s tests -v` corre y pasa desde la raíz
- [ ] El paquete no importa nada fuera de la biblioteca estándar

## Test Plan

- `python -m unittest discover -s tests -v`

## Context

- PRD: `docs/producto/prd.md` (decisiones en la sección 0; contratos en 4.2; reglas en 7; textos en 7.1; supuestos en 7.2).
- Glosario: `docs/spec/glosario.md` — usar sus identificadores.
- Arquitectura: `docs/architecture.md`. Convenciones: `AGENTS.md`.
- Bloqueada por: ninguna.

## Definition of Ready

- [x] Hidden assumptions from prior discussion are written down.
- [x] Required files, docs, and dependencies are explicitly referenced.
- [x] A coding agent could begin execution without additional planning context.

## Notes

Nunca se calcula ni se muestra un tiempo estimado (BR-02). Los datos de `data/crudo/` no se leen.
