# Arquitectura · MetroNow MVP

Conclusión: un núcleo determinista en Python puro, rodeado de adaptadores reemplazables (modelo, canal). Todo lo que el pasajero lee sale de campos calculados por código y pasa por un verificador de cifras.

## Flujo

```
WhatsApp Cloud API ─┐
Simulador consola ──┴─> bot.atender(numero, texto, hora)
                          │ estado.py (hash, aviso, aclaración)
                          │ interprete.py | llm.py  → Consulta
                          │ motor.py (feed.py, calendario.py, rango.py) → ResultadoMotor
                          │ redaccion.py | llm.py  → texto
                          │ verificador.py → texto o plantilla de respaldo
                          └─> respuesta (un mensaje)
```

## Componentes

| Módulo | Responsabilidad | Depende de |
|---|---|---|
| `feed.py` | Carga `data/gtfs/`: ventanas, paradas por sentido, origen, fecha de lectura | stdlib |
| `calendario.py` | Día de servicio, tipos de día, horas > 24:00, feriados | `data/referencia/feriados_pe.csv` |
| `motor.py` | `resolver()` puro → `ResultadoMotor` (BR-01, 04, 05, 07) | feed, calendario, rango |
| `rango.py` / `conteo.py` | Sesiones y llegadas en CSV; rango DP-3 | `data/conteos/` |
| `interprete.py` | Texto → `Consulta` por reglas | glosario de servicios |
| `redaccion.py` / `textos.py` | Plantillas de la sección 7.1 | `ResultadoMotor` |
| `verificador.py` | BR-13: cifras solo de `cifras_permitidas` | — |
| `estado.py` | `EstadoPasajero` por hash en JSON | `METRONOW_SAL` |
| `llm.py` | Claude Haiku 5.5 opcional | `anthropic`, clave |
| `whatsapp.py` | Webhook y envío por Cloud API | `urllib`, `http.server` |

## Decisiones

- Biblioteca estándar y `unittest`: cero instalación para correr y probar (PRD, P1).
- Reglas antes que modelo: el set de prueba funciona sin clave; el modelo se compara después (PRD, sección 0, "Modelo").
- Hora de Lima fija UTC-5 (Perú no usa horario de verano).
