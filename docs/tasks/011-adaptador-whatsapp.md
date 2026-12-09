---
id: TASK-011
title: Adaptador de WhatsApp Cloud API
milestone: "M3: Canal, medición y modelo"
priority: 3
estimate: 3
blockedBy: [TASK-008]
blocks: []
areas:
  - canal
parent: null
---

## Summary

Webhook con `http.server` para la Cloud API oficial: verificación GET, recepción POST, respuesta en un mensaje.

## Scope

### In scope

- `metronow/whatsapp.py`: verificación del token, extracción de número, texto y hora, envío por Graph API con `urllib`
- Credenciales por variables de entorno (`WA_TOKEN`, `WA_PHONE_ID`, `WA_VERIFY_TOKEN`)
- Firma `X-Hub-Signature-256` validada con `WA_APP_SECRET`

### Out of scope

- Alta del número y token (lo hace el usuario)

## Deliverables

- `metronow/whatsapp.py`
- `tests/test_whatsapp.py`

## Acceptance Criteria

- [ ] Pruebas con cargas de ejemplo de Meta, sin red
- [ ] Mensajes no de texto reciben el texto de "no sé, por no entender"

## Test Plan

- `python -m unittest tests.test_whatsapp -v`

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
