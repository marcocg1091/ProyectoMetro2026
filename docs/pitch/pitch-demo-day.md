# Pitch Demo Day · TransportPublic (3 minutos)

Estructura de 30X: gancho 20 s · promesa 15 s · demo 70 s · rápido y fácil 15 s · por qué creerte 20 s · negocio 25 s · pedido 15 s. Cada cifra lleva su fuente en la columna derecha; si te preguntan, la tienes.

| # | Tiempo | Qué dices | Fuente |
|---|---|---|---|
| 1 · Gancho | 0:00-0:20 | "Son las 7 de la mañana en el Terminal Naranjal. Llevas 20 minutos esperando el expreso. ¿Esperas o te vas en una combi? **Casi 1 de cada 2 pasajeros que encuestamos se fue al transporte informal la última vez que su bus demoró.** Y la propia ATU midió esperas de hasta **31 minutos** en los expresos de Naranjal este año." | Encuesta PUCP, 13 de 28, leída el 8-dic-2026. Mediciones de la ATU publicadas por RPP el 26-jun-2026 (n = 2 en 2026) |
| 2 · Promesa | 0:20-0:35 | "TransportPublic le dice al pasajero, por WhatsApp y sin instalar nada, si su servicio está operando, qué alternativas tiene en esa estación y si le conviene esperar. **Y nunca le inventa una hora de llegada.**" | PRD, sección 1 |
| 3 · Demo | 0:35-1:45 | Ver el guion de la demo abajo | App en vivo + video de respaldo |
| 4 · Rápido y fácil | 1:45-2:00 | "Escribes como hablas: '¿pasa el B?'. Una respuesta, un mensaje, con la fuente y la fecha del dato. Sin descargar nada." | — |
| 5 · Por qué creerte | 2:00-2:20 | "Hoy ninguna fuente abierta publica llegadas del Metropolitano; por eso no las inventamos. Armamos el horario oficial de **70 rutas** desde el portal de la ATU y OpenStreetMap, y un verificador bloquea cualquier minuto inventado: **0 tiempos estimados en 1 264 respuestas de prueba**. Lideré producto y datos de TransportPublic, que nació como proyecto en la Escuela de Gobierno de la PUCP." | Reporte de integración del GTFS (9-dic-2026); prueba de barrera (`tests/test_barrera.py`) |
| 6 · Negocio | 2:20-2:45 | "Para el pasajero es gratis. Quien paga es la innovación pública: un piloto con la ATU, y después analítica de esperas medidas, porque nuestro activo es **el histórico de esperas reales que medimos en la estación**, el que nadie publica. El costo por consulta es bajo: un modelo pequeño y una sola respuesta por consulta." | PVB, secciones 3 y 7. El costo exacto por consulta todavía no está medido: no des un número |
| 7 · Pedido | 2:45-3:00 | "Les pido dos cosas para esta semana: **un contacto en la ATU** para pedir los datos de espera, y **10 personas que viajen desde Naranjal** para probarlo en hora punta. Escaneen el QR." | — |

## Guion de la demo (70 s)

Abre la app en el celular o en el proyector, con **hora simulada: martes 15-dic-2026, 7:10**. Dilo en voz alta: "simulo el martes a las 7:10, hora punta".

1. **"¿pasa el B?"** (20 s). "El B no está operando: de lunes a viernes sale a las 10 de Chimpu Ocllo. Y me da las alternativas que sí operan ahora desde Naranjal, rumbo al sur." Señala la fuente y la fecha al final.
2. **"¿en cuánto llega el SXN?"** (25 s). **Aquí el modelo duda, y lo muestra:** "No tengo la hora de llegada: la ATU no publica la ubicación de los buses. Sin dato de espera." Di: "Esto es lo que no hace Google ni nadie: decir 'no sé' en lugar de inventar."
3. **Cambia a "Hora real"** y pregunta **"¿pasa el SX?"** (15 s). Hoy, 9 de diciembre, es feriado: "No sé. Hoy es feriado y el portal no publica horarios de feriado." Di: "Ni siquiera hoy inventa."
4. **"cuéntame un chiste"** (10 s). "Solo responde de transporte: así cumple la política de WhatsApp."

**Respaldo:** graba la demo antes (pantalla del celular, 70 s). Si falla internet, pones el video.

## Preguntas difíciles: responde con lo que ganas

| Pregunta | Respuesta |
|---|---|
| "¿Y si la ATU publica el GPS?" | "Ganamos: lo conectamos y lo medimos contra nuestro histórico; solo mostramos minutos si el error mediano es de 5 minutos o menos." |
| "¿Google Maps no hace esto?" | "Google muestra horarios mapeados; no dice cuándo no sabe ni compara alternativas en tu estación. Además, en Naranjal no hay dato en vivo para nadie." |
| "¿Tienen usuarios?" | "Todavía no: la prueba de campo con 8 pasajeros es esta semana. Por eso el pedido de hoy." (Es la verdad: no la maquilles) |
| "¿Cuánto cuesta por consulta?" | "Lo estamos midiendo esta semana: una sola respuesta por consulta y un modelo pequeño; WhatsApp da 1 000 mensajes gratis al mes por número." |
| "¿Y si el problema es que faltan buses?" | "Puede ser. Por eso no prometemos esperar menos sino decidir mejor, y lo medimos con decisiones observadas en el andén." |

## Lista de verificación antes de subir

- [ ] App desplegada abre en el celular (URL pública) y el QR apunta a ella.
- [ ] Hora simulada en martes 15-dic-2026, 7:10.
- [ ] Video de respaldo de 70 s grabado.
- [ ] Ensayado con cronómetro: 3:00 o menos.
