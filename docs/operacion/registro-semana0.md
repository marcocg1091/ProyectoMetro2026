# Registro de la semana 0 (TASK-012) · lo hace el usuario

Semana 0: desde el 14-dic-2026 (PRD, sección 0, P5). Anotar fecha y resultado en cada fila.

| # | Tarea | Cómo | Fecha | Resultado |
|---|---|---|---|---|
| 1 | **Relectura del portal** (urgente: antes del 16-dic-2026, o el bot dice "no sé" desde el 17-dic) | `python scripts/atu_qr/01_descargar.py`, `02_extraer_texto.py`, revisar imágenes cambiadas y transcribir en `transcripciones.json`, luego `LEIDO=AAAA-MM-DD python scripts/atu_qr/03_integrar_gtfs.py` (ver PRD 7.3) | | |
| 2 | Pedido de acceso a la información pública a la ATU (mediciones de espera, GPS/SICM, términos de reutilización) | Mesa de partes virtual / formulario de transparencia de la ATU; anotar n.º de expediente | | |
| 3 | Moovit y Google Maps en Naranjal en hora punta: ¿muestran llegadas en vivo del Metropolitano? (S-03) | Captura de pantalla de ambas apps, misma hora | | |
| 4 | Conteo piloto con sesiones | `python -m metronow.conteo iniciar --medidor XX --servicios "A:0,D:0,EX2:0,EX3:0,EX10:0,SX:0,SXN:0,SXN-22A:0"`, luego `llegada SX`, …, `cerrar`, `resumen` | | |
| 5 | Verificar en el andén: EX11 no para rumbo al sur; SXN-22A sí para (P12) | Observación durante el conteo | | |
| 6 | Frases reales para el set de prueba (≥ 20 antes de la semana 3) | Preguntar "¿cómo le preguntarías a un bot por tu bus?"; agregarlas al final de `tests/datos/set_prueba.csv` con `origen = anden`, sin datos personales | | |
| 7 | Tarifa de WhatsApp en soles para Perú y alta del número en la Cloud API | Página de precios de Meta; anotar monto por mensaje de servicio | | |
| 8 | Feriados: confirmar `data/referencia/feriados_pe.csv` contra El Peruano | | | |
| 9 | Revisión legal de una página (Ley 29733, ODbL, uso de datos de la ATU) | | | |
| 10 | Probar el simulador con 5 personas antes del campo | `python -m metronow.simulador` | | |
