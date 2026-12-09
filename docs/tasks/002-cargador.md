---
id: TASK-002
title: Cargador del feed GTFS y ventanas
milestone: "M1: Motor determinista"
priority: 2
estimate: 2
blockedBy: [TASK-001]
blocks: [TASK-004]
areas:
  - feed
parent: null
---

## Summary

Leer `data/gtfs/` (routes, trips, stop_times, stops, ventanas_operacion) a estructuras en memoria.

## Scope

### In scope

- `metronow/feed.py` con `cargar_feed(ruta)` que devuelve un objeto `Feed`
- Ventanas unificadas (filas duplicadas una sola vez), con `origen_ventana`, `fuente` y `fecha_lectura` (`leido`)
- Paradas por servicio y sentido desde `stop_times.txt` (S-A1); `estacion_origen` = primera parada del viaje
- Ignorar filas `origen = programacion_semanal_plataforma` (S-A5)

### Out of scope

- Cálculo de operando (TASK-004)

## Deliverables

- `metronow/feed.py`
- `tests/test_feed.py`

## Acceptance Criteria

- [ ] Con el feed real: SXN-22A para en Naranjal en sentido 0; EX11 solo en sentido 1
- [ ] Las tres filas iguales de EX2_0_LV quedan como una
- [ ] `fecha_lectura` mínima del feed se expone para la caducidad

## Test Plan

- `python -m unittest tests.test_feed -v`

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
