# AGENTS.md · MetroNow

Contexto para agentes de código. Las reglas de producto están en `CLAUDE.md`; esto es lo técnico.

## Misión

Bot de WhatsApp para el Terminal Naranjal: dice si un servicio del Metropolitano está **operando** según el horario oficial, qué **alternativas** hay y si **le conviene** esperar. **Nunca da un tiempo estimado.** Fuente: `docs/producto/prd.md` (decisiones en la sección 0).

## Invariantes (no se negocian)

1. Ninguna función calcula ni devuelve minutos hasta el próximo bus ni hora de paso por Naranjal (BR-02).
2. El cálculo es código determinista (`metronow/motor.py`); el modelo solo interpreta y redacta (BR-08).
3. Toda respuesta pasa por `verificar_cifras()` antes de enviarse (BR-13). Si falla, se envía la plantilla.
4. Toda respuesta con dato lleva fuente y fecha de lectura (BR-06). Dato con más de 7 días → "no sé" (BR-05).
5. Nunca se guarda el número de WhatsApp, solo su hash con sal (DP-5).
6. Nombres: los de `docs/spec/glosario.md`, en español sin tildes.

## Comandos

- Pruebas: `python -m unittest discover -s tests -v` (desde la raíz).
- Simulador: `python -m metronow.simulador [--hora 2026-12-15T07:10]`.
- Conteo: `python -m metronow.conteo --help`.
- Relectura del portal: ver `docs/producto/prd.md`, sección 7.3 (`LEIDO=AAAA-MM-DD`).

## Entorno

- Python 3.13, solo biblioteca estándar en el núcleo.
- Opcionales: `anthropic` + `ANTHROPIC_API_KEY` (modelo `claude-haiku-5-5`); `WA_TOKEN`, `WA_PHONE_ID`, `WA_VERIFY_TOKEN`, `WA_APP_SECRET` (WhatsApp); `METRONOW_SAL` (hash).
- `data/crudo/` no se lee. El feed vive en `data/gtfs/`.

## Plan

`docs/tasks/task-package.yaml` y `docs/tasks/milestones.md`. Arquitectura: `docs/architecture.md`.
