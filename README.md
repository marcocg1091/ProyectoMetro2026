# MetroNow

Asistente de WhatsApp que le dice al pasajero que espera en el Terminal Naranjal si su servicio del Metropolitano está operando, qué alternativas hay y si le conviene esperar, con datos verificables y sin inventar llegadas.

## Estado

MVP en construcción (ola `mvp-naranjal-semanas-1-3`). Producto: `docs/producto/vision.md` y `docs/producto/prd.md`.

## Uso rápido

```bash
python -m unittest discover -s tests -v      # pruebas
python -m metronow.simulador                 # conversar en la consola
python -m metronow.simulador --hora 2026-12-15T07:10
python -m metronow.web                       # chat web en http://localhost:8000
```

## Despliegue

Render (plan gratuito) con `render.yaml`: New → Blueprint → este repo. Pitch: `docs/pitch/pitch-demo-day.md`.

## Estructura

- `metronow/`: el bot (motor, intérprete, redacción, verificador, estado, canales).
- `data/gtfs/`: feed generado desde el portal QR de la ATU y OpenStreetMap (`scripts/atu_qr/`).
- `docs/`: investigación, producto, glosario, arquitectura y tareas.

## Datos y licencias

Horarios: portal QR de la ATU (sin términos de uso publicados; se atribuye en cada respuesta). Coordenadas: © colaboradores de OpenStreetMap, ODbL.
