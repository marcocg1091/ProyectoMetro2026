---
id: TASK-008
title: Orquestador, estado del pasajero y simulador
milestone: "M2: Respuesta segura y simulador"
priority: 1
estimate: 3
blockedBy: [TASK-006, TASK-007]
blocks: [TASK-010, TASK-011]
areas:
  - conversacion
parent: null
---

## Summary

Unir intérprete, motor, redacción y verificador en `atender(numero, texto, hora)`, con estado por hash y un simulador de consola.

## Scope

### In scope

- `metronow/estado.py`: hash SHA-256 con sal (`METRONOW_SAL`), `aviso_enviado`, `aclaracion_pendiente` (10 min), guardado en JSON local
- `metronow/bot.py`: aviso una vez (CU-07), una aclaración como máximo (BR-10), respaldo a plantilla si el verificador falla, registro de consulta y resultado
- `python -m metronow.simulador` para conversar en la consola

### Out of scope

- WhatsApp real (TASK-011)

## Deliverables

- `metronow/estado.py`
- `metronow/bot.py`
- `metronow/simulador.py`
- `tests/test_bot.py`

## Acceptance Criteria

- [ ] AC-04.1, 04.2, 04.3 y AC-07.1
- [ ] El número nunca se escribe en disco
- [ ] Si el redactor devuelve una cifra no permitida, se envía la plantilla

## Test Plan

- `python -m unittest tests.test_bot -v`
- `python -m metronow.simulador --hora 2026-12-15T07:10`

## Context

- PRD: `docs/producto/prd.md` (decisiones en la sección 0; contratos en 4.2; reglas en 7; textos en 7.1; supuestos en 7.2).
- Glosario: `docs/spec/glosario.md` — usar sus identificadores.
- Arquitectura: `docs/architecture.md`. Convenciones: `AGENTS.md`.
- Bloqueada por: TASK-006, TASK-007.

## Definition of Ready

- [x] Hidden assumptions from prior discussion are written down.
- [x] Required files, docs, and dependencies are explicitly referenced.
- [x] A coding agent could begin execution without additional planning context.

## Notes

Nunca se calcula ni se muestra un tiempo estimado (BR-02). Los datos de `data/crudo/` no se leen.
