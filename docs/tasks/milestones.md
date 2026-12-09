# Hitos · MetroNow, ola mvp-naranjal-semanas-1-3

**Estado al 9-dic-2026:** TASK-001 a TASK-011 implementadas (`python -m unittest discover -s tests -v`: 74 pruebas OK). TASK-012 pendiente (manual, `docs/operacion/registro-semana0.md`). Lo que no se pudo probar sin credenciales: llamadas reales a Claude y a la Cloud API de WhatsApp.

Orden de ejecución: 001 → 002 y 003 → 004 → 005, 007 y 009 → 006 → 008 → 010 y 011. La 012 es manual y corre en paralelo.

## M1: Motor determinista

Objetivo: El motor responde operando, alternativas y caducidad sobre el feed real, probado sin WhatsApp ni modelo.

Tareas:

- TASK-001 Esqueleto del paquete y pruebas
- TASK-002 Cargador del feed GTFS y ventanas
- TASK-003 Calendario de servicio y feriados
- TASK-004 Motor determinista (ResultadoMotor)

## M2: Respuesta segura y simulador

Objetivo: Una conversación completa en la consola, con aviso, aclaración y barrera de 0 tiempos estimados.

Tareas:

- TASK-005 Redacción por plantilla con los textos exactos
- TASK-006 Verificador de cifras y set de prueba
- TASK-007 Intérprete de consultas por reglas
- TASK-008 Orquestador, estado del pasajero y simulador

## M3: Canal, medición y modelo

Objetivo: Conteo de llegadas, rango provisional, modelo opcional y webhook de WhatsApp listos para conectar.

Tareas:

- TASK-009 Conteo de llegadas con sesiones y rango
- TASK-010 Adaptador opcional de Claude para interpretar y redactar
- TASK-011 Adaptador de WhatsApp Cloud API
- TASK-012 Tareas de campo y operación de la semana 0 (manual)
