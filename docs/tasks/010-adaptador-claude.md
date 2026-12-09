---
id: TASK-010
title: Adaptador opcional de Claude para interpretar y redactar
milestone: "M3: Canal, medición y modelo"
priority: 3
estimate: 2
blockedBy: [TASK-008]
blocks: []
areas:
  - interpretacion
  - llm
parent: null
---

## Summary

Usar Claude Haiku 5.5 detrás de la misma interfaz, solo si hay `ANTHROPIC_API_KEY` y el SDK instalado; si no, reglas y plantilla.

## Scope

### In scope

- `metronow/llm.py` con interpretación por salida estructurada y redacción restringida a los campos del `ResultadoMotor`
- Selección por variable de entorno `METRONOW_LLM=claude`
- El verificador sigue siendo obligatorio

### Out of scope

- Instalar el SDK o poner la clave (lo hace el usuario)

## Deliverables

- `metronow/llm.py`
- `tests/test_llm.py`

## Acceptance Criteria

- [ ] Sin clave, las pruebas pasan y se usa reglas
- [ ] Con clave, el set de prueba reporta el % bien interpretado de ambos

## Test Plan

- `python -m unittest tests.test_llm -v`

## Context

- PRD: `docs/producto/prd.md` (decisiones en la sección 0; contratos en 4.2; reglas en 7; textos en 7.1; supuestos en 7.2).
- Glosario: `docs/spec/glosario.md` — usar sus identificadores.
- Arquitectura: `docs/architecture.md`. Convenciones: `AGENTS.md`.
- Bloqueada por: TASK-008.

## Definition of Ready

- [x] Hidden assumptions from prior discussion are written down.
- [x] Required files, docs, and dependencies are explicitly referenced.
- [x] A coding agent could begin execution without additional planning context.

## Notes

Nunca se calcula ni se muestra un tiempo estimado (BR-02). Los datos de `data/crudo/` no se leen.
