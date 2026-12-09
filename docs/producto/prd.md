# PRD · MetroNow (MVP, opción a)

- **Versión:** 3, 9-dic-2026. **Estado:** el usuario pidió cerrar las decisiones con criterio de MVP ("no tiene que ser perfecto, pero hay que chequear después"). Las decisiones tomadas están en la **sección 0**; cada una tiene su verificación posterior. Los supuestos S-A1 a S-A8 quedan aprobados tal como están en la sección 7.2.
- **Base:** `docs/producto/vision.md`, borrador 2 (en adelante PVB). La promesa la confirmó el usuario el 9-dic-2026: **opción (a), información de servicio con datos oficiales; nunca un tiempo estimado en el MVP.**
- **Fuentes y siglas:**
  - PVB: `docs/producto/vision.md`.
  - EV: `docs/producto/evaluacion-vision.md`. AU: `docs/producto/auditoria-vision.md`.
  - AP: `docs/producto/auditoria-prd.md`. EP: `docs/producto/evaluacion-prd.md`.
  - V: `docs/investigacion/deep-research/01-validacion.md`. C: `docs/investigacion/deep-research/02-critica.md`.
  - G: `data/gtfs/reporte_integracion_atu_qr.md`. QR: `docs/investigacion/04-fuente-portal-atu-qr.md`. J: `docs/investigacion/03-journey-actual.md`.
  - Datos del feed: `data/gtfs/ventanas_operacion.txt`, `trips.txt`, `stop_times.txt`, `routes.txt` y `frequencies.txt`, generados a partir del portal QR leído el 9-dic-2026.
- **Encuesta:** PUCP en Microsoft Forms, n = 28, **leída el 8-dic-2026; fecha de levantamiento no registrada** (el formulario figura "activo"; el informe PUCP es de setiembre de 2025, pero eso no fecha las respuestas; AP, hallazgo 1). Solo se usan las cifras corregidas de `02-sintesis-investigacion-pucp.md`, sección 3, y de `01-encuesta-usuarios.md`.
- **Términos:** se usan los de `docs/spec/glosario.md` (sección 16). `docs/diseno/blueprint-rebanada.md` todavía no existe.

## 0. Decisiones del MVP (9-dic-2026)

El usuario pidió resolver las 13 preguntas y las decisiones pendientes con criterio de MVP. Cada decisión es provisional y tiene una verificación posterior; si la verificación falla, se cambia la decisión y este PRD.

| # | Pregunta o decisión | Decisión | Qué se verifica después |
|---|---|---|---|
| P1 | Lenguaje y pruebas | **Python 3.13**, solo biblioteca estándar en el núcleo. Pruebas con `unittest`: `python -m unittest discover -s tests -v` desde la raíz. Código en `metronow/`. Sin dependencias para el motor; el SDK de Anthropic y el cliente HTTP de WhatsApp quedan detrás de interfaces y son opcionales | Si se necesita pytest u otra herramienta, se agrega sin tocar las pruebas |
| P2 | Supuestos de borde S-A1 a S-A8 | **Aprobados tal como están** (feriado: "no sé"; servicios que salen de otra estación: se avisa el origen, no se excluyen; límites inclusivos) | Revisar S-A4 y S-A2 con las entrevistas de la semana 5 |
| P3 | Dueño de la relectura semanal | **El usuario**, cada lunes antes de las 5:00. La fecha de lectura se pasa con `LEIDO=AAAA-MM-DD` a `03_integrar_gtfs.py` (ya corregido el 9-dic-2026) | Que la primera relectura se haga a más tardar el 16-dic-2026 |
| P4 / DP-5 | Datos personales | **Hash SHA-256 del número con sal secreta** (variable de entorno), con los plazos de la sección 4.3. Nunca se guarda el número | Revisión legal de una página antes del piloto con pasajeros reales |
| P5 | Inicio | **Semana 0: 14-dic-2026.** Se acepta que el piloto caiga en diciembre y enero; las métricas se reportan con esa salvedad | Si la hora punta de fin de año es atípica, repetir la prueba de campo en la segunda quincena de enero |
| P6 | Métrica principal | **Mínimo 8 pasajeros observados.** Se aprueba la definición de "decisión distinta" con un máximo de 20 min | Que 8 sea factible en dos mañanas de campo |
| P7 | Set de prueba | **Aprobado:** 100 consultas o más, al menos 40 que pidan minutos. Arranca con variantes sintéticas marcadas como tales; las frases reales del andén se suman en la semana 0 y se reportan aparte | Que haya al menos 20 frases reales antes de la semana 3 |
| P8 | Herramienta de conteo | **Un comando del repo que escribe CSV** (`python -m metronow.conteo`), con sesiones. Medidor: el usuario. Días: martes y jueves de 6:00 a 9:00 | Que el CSV sea práctico en el andén; si no, pasar a un formulario con el mismo esquema |
| P9 / DP-1 | Intervalo de los expresos | **(iv) No mostrar el intervalo heredado.** En paralelo, medición propia (ii) y pedido a la ATU (iii) | Volver a decidir cuando haya respuesta de la ATU o 100 llegadas medidas |
| P10 / DP-4 | Estación de destino | **(a) No se pide.** Se listan las alternativas con su destino | Las entrevistas dicen si el destino hace falta |
| P11 | Fuera de lunes a viernes de 5 a 9 | **Responde con la misma lógica de ventanas**, pero esas consultas no cuentan en las métricas del piloto | Ninguna |
| P12 | EX11 y SXN-22A | **Gana el feed** (BR-07). Se verifican en el andén durante el conteo piloto de la semana 0 | Anotar en el registro de relectura si el andén contradice el feed |
| P13 | Contacto en la ATU | **Firma el usuario**, como estudiante del programa, por la mesa de partes virtual y el formulario de acceso a la información pública de la ATU | Que el pedido se envíe en la semana 0 y se registre su número de expediente |
| DP-2 | Regla de "le conviene" | **(a) Versión mínima de BR-04** en V1 | Evaluar (b) cuando existan rangos |
| DP-3 | Umbral y definición del rango | **Provisional:** al menos 20 intervalos medidos por servicio, sentido y franja de una hora; mediciones de los últimos 28 días; se muestran los percentiles 25 y 75 como "entre X e Y min"; el texto dice **"intervalo entre buses medido"**, no "espera", porque mide el tiempo entre llegadas (EP, vacío 7). No se usan las mediciones de RPP para el rango | Revisar el umbral cuando haya 100 llegadas |
| DP-6 | Acceso a WhatsApp | **Adaptador propio sobre la Cloud API oficial de Meta**, detrás de una interfaz. Hasta tener número y token, el bot se prueba con un **simulador de consola** (`python -m metronow.simulador`) | Costo y alta del número en la semana 0 |
| P14 (9-dic-2026) | Feriados | **En feriado rige el horario de domingo** y la respuesta lo dice con tono empático ("Hoy es feriado… no operan todas las líneas, solo algunas"). Reemplaza el "No sé, por feriado" de BR-05 / S-A4 | Confirmar con la ATU o en el andén que el Metropolitano aplica el horario de domingo en feriados |
| P15 (9-dic-2026) | Alcance de sistemas | El bot también responde si **operan la Línea 1 y 2 del Metro, los corredores y los alimentadores** (ventana oficial y horario del día, sin alternativas ni minutos). Amplía BR-07 / sección 8, que dejaba fuera otros sistemas | Revisar con usuarios si la respuesta sin estación les sirve |
| P16 (9-dic-2026) | Próximas salidas | Cuando el servicio opera, el bot da sus **próximas salidas según el horario oficial** (frequencies.txt del portal de la ATU) y el intervalo publicado, desde su estación de origen. Ya no responde "no tengo la hora de llegada". Sigue sin dar llegadas en vivo ("llega en X min"): el verificador las bloquea y solo permite "una cada N minutos" del horario. Si el feed no publica el intervalo, da solo la ventana del día. | Validar con pasajeros que distinguen "salida programada" de "llegada en vivo" |
| DP-7 | Exención de cobro | **No se solicita en el MVP:** MetroNow no es una entidad pública. Con una respuesta por consulta, los 1 000 mensajes gratis alcanzan para el piloto | Verificar las tarifas en soles en la semana 0 |
| Modelo | Modelo para interpretar y redactar | **Claude Haiku 5.5** (`claude-haiku-5-5`), por costo (PVB, sección 6). Mientras no haya clave de API, un **intérprete por reglas** cubre el set de prueba y la redacción usa la plantilla por código (BR-13 ya la prevé como respaldo) | Comparar el % de consultas bien interpretadas de reglas frente al modelo en la semana 1 |

## 1. Conclusión

1. **El MVP es un solo flujo.** Un pasajero espera en el **Terminal Naranjal**, de lunes a viernes entre las 5 y las 9 a. m., rumbo al centro o al sur. Le escribe a MetroNow por **WhatsApp**, en lenguaje libre, sobre un servicio del Metropolitano. Recibe un solo mensaje con tres cosas:
   - si ese servicio está **operando** según su ventana oficial de salida;
   - el **rango** de espera, o "sin dato de espera" si no hay medición;
   - qué alternativas que paran en Naranjal en el mismo sentido están operando, con la sugerencia de si **le conviene** esperar o cambiar.

   Cada respuesta dice de dónde sale el dato y en qué fecha se leyó. **Nunca da un tiempo estimado.**
2. **Lo que se mide es si el pasajero decide distinto, no si espera menos.** La métrica principal es un **conteo con denominador**: cuántos de los pasajeros observados actúan distinto de lo que tenían pensado (definición operativa en la sección 9). La meta es al menos 3 (C, riesgo 3), reportada como "k de n". La barrera es 0 respuestas con tiempo estimado en un set de al menos 100 consultas (propuesta), revisado de forma automática.
3. **Qué servicios paran en Naranjal lo dice el feed, no la página de la estación.** Rumbo al sur paran 11 servicios: A, B, D, EX2, EX3, EX5, EX10, SX, SXN, SXN-22A y Lechucero. El EX11 no para en Naranjal rumbo al sur (BR-07). La ventana es la **salida desde el origen** del servicio; para B y SXN-22A ese origen no es Naranjal y la respuesta lo dice (BR-01).
4. **El producto deja de responder a los 7 días de cada lectura del portal** (BR-05). Por eso la relectura semanal es un requisito de la V1, con dueño y comando (BR-12, sección 7.3). Hoy `03_integrar_gtfs.py` tiene la fecha de lectura fija en el código: hay que corregirlo en la semana 1.
5. **Recomendación para DP-1: no mostrar el intervalo heredado de los expresos.** Es una **inferencia**: el intervalo heredado (no oficial) del SXN en la mañana es de 240 s (4 min), y es difícil de conciliar con las esperas que midió la ATU (sección 12).
6. **Fuera de V1:** pantallas, hardware, panel ATU, app nativa, reportes colaborativos, otras estaciones y alimentadores. El tiempo estimado sin dato en vivo va en **Nunca**.
7. **Quedan 7 decisiones pendientes, 8 supuestos de borde por aprobar y 13 preguntas abiertas** (secciones 12, 7.2 y 13). Antes del motor (semana 2) hay que aprobar los supuestos de borde y definir el lenguaje y el runner de pruebas.

## 2. Problema

**El pasajero decide si esperar el bus o irse sin información útil.** Que esto pase sobre todo en hora punta es una **inferencia**: la encuesta solo menciona la hora punta en P10 (AU, hallazgo 4).

| Evidencia | Cifra | Fuente, n y fecha |
|---|---|---|
| Ve las pantallas y letreros poco o nada claros | 75 % (21 de 28) | Encuesta P8, n = 28, leída 8-dic-2026 |
| Considera los anuncios poco o nada útiles | 61 % (17 de 28) | Encuesta P13, n = 28, leída 8-dic-2026 |
| Usó transporte informal la última vez que el bus demoró | 46 % (13 de 28) | Encuesta P22, n = 28, leída 8-dic-2026 |
| Esperó en esa misma situación | 39 % (11 de 28) | Encuesta P22, n = 28, leída 8-dic-2026 (J, etapa 3) |
| Promedio de espera de los expresos en Naranjal y estaciones del norte | ~21 min en 2025; ~29 min en los días medidos de abril y mayo de 2026. El n del promedio no figura en las fuentes consultadas | Mediciones de la ATU publicadas por RPP el 26-jun-2026 (C 2.3; AU, hallazgo 3) |
| Súper Expreso Norte | 10 min de promedio, de 3 a 17 min, en 2025 (n = 10); 28 y 31 min en 2026 (n = 2) | Ídem |
| Expreso 11 | De 10 a 40 min en 2025 (el n no figura en las fuentes consultadas) | Ídem |

Son pocas mediciones por servicio y pueden no ser representativas.

**Sesgo de la encuesta:** 71 % de mujeres, 61 % de 25 a 34 años y al menos 43 % (12 de 28) que usa el sistema una vez por semana o más. No se registró la estación (J, sección 7).

**Riesgo de fondo:** que el problema sea de **flota** y no de información. Ninguna de las 28 personas eligió "ordenadas" como descripción predominante de las colas en hora punta (P10); una respuesta abierta visible de P11 lo matiza ("en paraderos más grandes hay colas ordenadas") (AP, hallazgo 5; AU, hallazgo 8). Si el problema es de flota, MetroNow reduce la incertidumbre, pero no la espera (PVB, sección 9).

## 3. Usuario

- **Usuario del MVP:** el pasajero que espera un servicio del Metropolitano en el **Terminal Naranjal**, de lunes a viernes de 5 a 9 a. m., rumbo al centro o al sur (PVB, sección 2).
- **Por qué la mañana:** es una decisión de alcance, no de evidencia. En la encuesta, la mañana tuvo 11 menciones y la noche 10, de un total de 35 (respuesta múltiple, n = 28; AU, hallazgo 9).
- **Supuesto:** que este segmento coincida con quien más sufre el problema (S-09).
- **Usuario interno (no es pasajero):** el **medidor**, que registra llegadas en Naranjal para construir el histórico (PVB, sección 3). En V1 es el equipo del proyecto.
- **Quién puede vetar:** la ATU, que es dueña del dato, y Meta, por la política de WhatsApp Business (PVB, sección 2).

## 4. El flujo único de la V1 (Rule of One)

**Escenario:** un martes a las 7:10 a. m., una pasajera espera en el andén del Terminal Naranjal, rumbo al sur. Le dijeron que tomara el B. No lo ve y está pensando si cambiar de servicio o salir a tomar transporte informal.

| Paso | Qué hace el pasajero | Qué hace MetroNow | Dónde está el cálculo |
|---|---|---|---|
| 1 | La primera vez que escribe, recibe el aviso de privacidad (CU-07) | Envía el aviso una sola vez por número (requiere el estado de la sección 4.3) | Código |
| 2 | Escribe en lenguaje libre: "¿pasa el SX?", "me conviene esperar el expreso?", "el B a esta hora" | Interpreta la consulta y saca la estación, el servicio, el sentido y la intención, aunque haya errores de escritura. Completa estación y sentido por defecto (S-A6) | **Modelo** (`interpretar_consulta()`); la hora la pone el código |
| 3 | Si falta algo esencial, responde una sola pregunta de aclaración | Pregunta lo que falta, por ejemplo: "¿Qué servicio esperas?" (BR-10) | Código y modelo |
| 4 | — | Revisa la caducidad: si el dato se leyó hace más de 7 días, la respuesta es "no sé" (BR-05) | Código |
| 5 | — | Calcula si el servicio para en Naranjal en ese sentido (BR-07), si está **operando** (BR-01), si hay **rango** (BR-03) y qué **alternativas** operan (BR-04) | Código (motor), sobre el feed |
| 6 | Lee **un solo mensaje** | Redacta la respuesta sobre los campos del resultado del motor, con fuente y fecha de lectura. Un verificador revisa que toda cifra venga de esos campos antes de enviar (BR-13) | Modelo sobre plantilla, más verificador en código |
| 7 | **Decide:** espera, cambia de servicio o sale | Nada más: el pasajero decide (paradigma Assistant, PVB sección 5) | — |
| 8 | (En el piloto) un observador del equipo anota qué hizo | — | Método de la métrica de usuario (sección 9) |

**Ejemplo de respuesta en el paso 6.** Es ilustrativa: la redacción final se valida en las entrevistas. Datos del portal QR leído el 9-dic-2026; servicios que paran en Naranjal en sentido 0 según `stop_times.txt`.

> Consulta, martes 7:10: "¿pasa el B?"
>
> El **B no está operando** ahora. De lunes a viernes sale de Chimpu Ocllo desde las 10:00 (horario transcrito de una imagen del portal).
> Desde Naranjal, rumbo al sur, **ahora operan:** A, D, EX10 y SXN (a Estación Central); EX2, EX3 y SX (a 28 de Julio); y SXN-22A (a Estación Central; sale de 22 de Agosto, antes de Naranjal).
> **Sin dato de espera:** todavía no medimos cuánto se espera en Naranjal, así que no te doy minutos para no inventar una llegada.
> Fuente: horarios del portal de la ATU, leídos el 9-dic-2026. Tú decides.

Notas sobre el ejemplo:
- Las ventanas del B, del SXN y del SXN-22A vienen de **imágenes transcritas** (`origen = imagen`). La del B no trae `trip_id`, así que el portal no dice a qué sentido aplica; la del SXN y la del SXN-22A no traen tramo, y su sentido lo asigna la integración (`trip_id` y `routes.txt`), no un texto del portal (AP, hallazgo 7). Se aplican según S-A5.
- EX5 no aparece porque de lunes a viernes opera de 9:00 a 17:00. El Lechucero solo opera viernes y sábado de noche. EX11 no aparece porque no para en Naranjal rumbo al sur (BR-07).
- Cómo se señala en el texto que una ventana viene de imagen es parte de S-A7 (pendiente).

### 4.1 Arquitectura mínima

Es la mínima para que BR-08, BR-10, CU-07 y la barrera se puedan construir y probar. El despliegue y el proveedor dependen de DP-6.

1. **Webhook de la Cloud API oficial de WhatsApp** (DP-6). Recibe el mensaje, toma la hora del mensaje y la convierte a hora de Lima.
2. **Estado del pasajero** (`EstadoPasajero`, sección 4.3). Se lee y se escribe en cada mensaje.
3. **Interpretación** (modelo, `interpretar_consulta()`). Devuelve una `Consulta` (sección 4.2). No calcula nada.
4. **Motor** (código, función pura). Recibe la `Consulta`, la hora de Lima y el feed. Devuelve un `ResultadoMotor`. Se prueba sin WhatsApp ni modelo.
5. **Redacción** (modelo sobre plantilla). Solo puede usar los campos del `ResultadoMotor` y los textos exactos de la sección 7.1.
6. **Verificador de cifras** (código, `verificar_cifras()`, BR-13). Si la redacción trae una cifra que no está en `cifras_permitidas`, se descarta y se envía la plantilla llenada por código, sin modelo (propuesta).
7. **Envío** por la Cloud API, dentro de la ventana de 24 horas.
8. **Datos:** el feed (solo lectura; se reemplaza en cada relectura, BR-12); el registro de llegadas con sesiones de conteo (CU-06); el registro de respuestas para la barrera y las métricas (sección 4.3).

### 4.2 Contratos

**`Consulta`** (sale de la interpretación):

| Campo | Tipo | Nota |
|---|---|---|
| `texto_original` | texto | El mensaje tal como llegó |
| `estacion` | `stop_id` o vacío | Por defecto `MET:INDEPENDENCIA:NARANJAL` (S-A6) |
| `servicio` | `route_id` o vacío | Vacío si no se reconoce; "desconocido" si nombra algo que no está en `routes.txt` |
| `sentido` | 0, 1 o vacío | Por defecto 0, rumbo al sur (S-A6) |
| `intencion` | `operando`, `conviene`, `minutos`, `fuera_alcance`, `otro_tema` | `minutos` activa el texto "pide minutos" (BR-02) |
| `faltante` | lista | Lo que impide responder; si no está vacía, se hace la pregunta de aclaración (BR-10) |
| `hora_consulta` | fecha y hora de Lima | **La pone el código** con la hora del mensaje, nunca el modelo |

**`ResultadoMotor`** (sale del motor; son los únicos campos que pasan a la redacción):

| Campo | Tipo | Nota |
|---|---|---|
| `servicio`, `estacion`, `sentido` | como en `Consulta` | Ya resueltos |
| `dia_servicio`, `tipo_dia` | fecha; `service_id` | Con la regla de horas mayores a 24:00 (S-A5) |
| `estado` | `operando`, `no_operando`, `no_para_en_estacion`, `vencido`, `feriado`, `no_entendido` | Uno solo |
| `ventanas_del_dia` | lista de (inicio, fin) | Todas las del servicio, sentido y tipo de día; pueden ser dos (SXN_0_LV) |
| `estacion_origen` | texto | Origen del viaje (primera parada en `stop_times.txt`) |
| `sale_de_estacion` | sí o no | Sí si el origen es Naranjal; si no, la respuesta dice "sale de [origen] desde las HH:MM" (BR-01) |
| `origen_ventana` | `texto` o `imagen` | Columna `origen` de `ventanas_operacion.txt` |
| `alternativas` | lista de (servicio, destino, fin de la ventana, `estacion_origen`, `origen_ventana`) | Solo las que paran en la estación, en el mismo sentido, y están operando (BR-04) |
| `rango` | vacío o (X, Y, n, fechas) | Vacío si no cumple DP-3; entonces se usa "sin dato de espera" |
| `fuente`, `fecha_lectura` | texto; fecha | Obligatorios (BR-06) |
| `vencido` | sí o no | BR-05 |
| `cifras_permitidas` | lista | Toda cifra de los campos anteriores, más los nombres de servicio y estación que contienen dígitos (EX2, SXN-22A, 28 de Julio, 22 de Agosto). La usa el verificador (BR-13) |

### 4.3 Qué se guarda por número y por cuánto tiempo (propuesta, sujeta a DP-5)

| Qué | Para qué | Plazo propuesto |
|---|---|---|
| `EstadoPasajero`: hash del número (no el número), `aviso_enviado`, `aclaracion_pendiente` con vencimiento | CU-07 (aviso una vez) y BR-10 (una aclaración) | Bandera de aclaración: 10 min. Aviso: hasta el fin del piloto |
| Hash del número y semana de cada consulta | Métrica de retorno (sección 9) | Hasta el fin del piloto |
| Consulta, `ResultadoMotor` y respuesta enviada, ligados al hash | Barrera del 0 % sobre las conversaciones del piloto y métrica de interpretación | Hasta el fin del piloto más 30 días (propuesta) |

Ningún registro se usa para perfilar a un pasajero ni para entrenar modelos (BR-09).

**Conflicto con DP-5.** La opción "no guardar nada" de DP-5 hace imposibles tres cosas: avisar una sola vez por número (CU-07), saber que ya se hizo una aclaración (BR-10) y medir el retorno. Si el usuario la elige, hay que cambiar el PRD: enviar el aviso en cada respuesta (mensaje más largo), aceptar que la aclaración se repita y quitar la métrica de retorno. También se perdería la revisión de la barrera sobre las conversaciones reales; quedaría solo el set de prueba.

## 5. Casos de uso

Cada caso tiene un resultado observable, que es la entrada de `caso-a-escenarios`. En todos, el actor es el pasajero en Naranjal y el canal es WhatsApp (Cloud API oficial), salvo en CU-06.

| ID | Caso | Disparador | Resultado observable |
|---|---|---|---|
| CU-01 | Saber si un servicio está operando | "¿pasa el SX?", "¿el B a esta hora?" | Un mensaje que dice "operando" o "no operando" para ese servicio en Naranjal y ese sentido, con la ventana del día (y su origen si no es Naranjal), la fuente y la fecha de lectura. Si el servicio no para en Naranjal en ese sentido, el texto exacto de "no para en Naranjal" |
| CU-02 | Saber si le conviene esperar o cambiar | "¿me conviene esperar el expreso?" | Un mensaje con el estado del servicio consultado, la lista de alternativas que paran en Naranjal en el mismo sentido y están operando, y una sugerencia que dice en qué se basa (BR-04) |
| CU-03 | Preguntar cuánto falta o cada cuánto sale | "¿en cuánto llega el SXN?", "¿cada cuánto pasa?" | Un mensaje con el rango medido y su fuente, n y fecha, o el texto exacto de "sin dato de espera". **Nunca** una cifra de minutos hasta el próximo bus |
| CU-04 | Consulta ambigua o fuera de alcance | Falta el servicio, pregunta por otra estación o por un tema que no es de transporte | Una sola pregunta de aclaración, o el texto exacto de fuera de alcance, de tema no de transporte o de "no sé" (BR-07, BR-10). No hay conversación abierta |
| CU-05 | Dato vencido | La fecha de lectura del portal tiene más de 7 días | El texto exacto de "no sé" por dato vencido. No se afirma si el servicio está operando |
| CU-06 | Registrar llegadas medidas (usuario interno) | El medidor cuenta llegadas en el andén de Naranjal | Cada sesión de conteo queda registrada con inicio, fin, medidor y servicios y sentidos cubiertos; cada llegada, con su sesión, servicio, sentido, fecha y hora. El conteo acumulado es visible para el equipo |
| CU-07 | Primer contacto y privacidad | Primer mensaje de un número | Se envía el aviso de privacidad una sola vez por número, antes o junto con la primera respuesta |

## 6. Historias y criterios de aceptación

Los criterios están en formato Dado / Cuando / Entonces. Los datos de ejemplo salen del feed generado el 9-dic-2026. Salvo que se diga otra cosa, los datos están vigentes (leídos hace 7 días o menos) y el día no es feriado.

**H-01 (CU-01).** Como pasajero en Naranjal, quiero saber si mi servicio está operando para no esperar uno que no va a pasar.
- AC-01.1. **Dado** un martes a las 7:10, **cuando** pregunto "¿pasa el B?", **entonces** la respuesta dice que el B no está operando y que de lunes a viernes sale de Chimpu Ocllo desde las 10:00, y no da una hora de paso por Naranjal.
- AC-01.2. **Dado** un martes a las 7:10, **cuando** pregunto por el SX, **entonces** la respuesta dice que está operando hasta las 9:00, rumbo a 28 de Julio.
- AC-01.3. **Dado** cualquier respuesta de CU-01, **entonces** incluye "portal de la ATU" y la fecha de lectura en formato día-mes-año. En la semana 2 se prueba sobre los campos `fuente` y `fecha_lectura` del `ResultadoMotor`; en la semana 4, sobre el texto.
- AC-01.4. **Dado** un martes a las 9:05, **cuando** pregunto por el EX2, **entonces** la respuesta dice que no está operando y que su ventana de la mañana terminó a las 9:00.
- AC-01.5. **Dado** un martes a las 7:10, **cuando** pregunto por el EX11, **entonces** la respuesta dice que el EX11 no para en Naranjal rumbo al sur, según el horario oficial.
- AC-01.6. **Dado** un martes a las 7:10, **cuando** pregunto por el SXN-22A, **entonces** la respuesta dice que está operando y que sale de 22 de Agosto entre las 6:00 y las 8:30.
- Los casos borde (las 9:00 exactas, feriado, Lechucero después de medianoche, servicio inexistente) se escriben como AC cuando el usuario apruebe los supuestos S-A3 a S-A6 (sección 7.2).

**H-02 (CU-02).** Como pasajero, quiero saber qué otras opciones tengo en Naranjal para decidir si cambio.
- AC-02.1. **Dado** un martes a las 7:10, **cuando** pregunto si me conviene esperar el B, **entonces** la respuesta nombra como alternativas exactamente A, D, EX2, EX3, EX10, SX, SXN y SXN-22A, y no nombra EX5, EX11 ni Lechucero.
- AC-02.2. **Dada** cualquier sugerencia, **entonces** dice en qué se basa ("según el horario oficial" o "según X esperas medidas").
- AC-02.3. **Dado** que ningún servicio tiene rango, **entonces** la respuesta no ordena las alternativas por rapidez ni dice que una "llega antes".
- AC-02.4. **Entonces** la sugerencia nunca está redactada como orden: termina con "Tú decides" o una fórmula equivalente.

**H-03 (CU-03).** Como pasajero, quiero saber cuánto se suele esperar, sin que me inventen una hora.
- AC-03.1. **Dado** un servicio sin esperas medidas que cumplan BR-03, **cuando** pregunto "¿en cuánto llega?", **entonces** la respuesta contiene el texto exacto de "sin dato de espera" y ninguna cifra de minutos.
- AC-03.2. **Dado** un servicio con un rango válido, **entonces** la respuesta dice "entre X e Y min", con su n, su fuente y su fecha, y aclara que es lo medido, no una predicción.
- AC-03.3. **Dado** el set de prueba (al menos 100 consultas, propuesta; sección 9), **entonces** el verificador de BR-13 no encuentra ninguna cifra fuera de `cifras_permitidas` en ninguna respuesta (métrica barrera).

**H-04 (CU-04).** Como pasajero, quiero que me pidan lo que falta en lugar de recibir una respuesta equivocada.
- AC-04.1. **Cuando** escribo "¿me conviene esperar?" sin nombrar el servicio, **entonces** recibo una sola pregunta: "¿Qué servicio esperas?".
- AC-04.2. **Cuando** pregunto por otra estación, **entonces** recibo el texto exacto de fuera de alcance (sección 7.1).
- AC-04.3. **Cuando** pido algo que no es de transporte, **entonces** recibo el texto exacto de "tema no de transporte" (sección 7.1) y nada más.

**H-05 (CU-05).** Como pasajero, prefiero un "no sé" a un horario viejo.
- AC-05.1. **Dado** un dato de ventana leído hace más de 7 días, **cuando** pregunto por cualquier servicio, **entonces** recibo el texto exacto de "no sé" por dato vencido, que incluye la fecha de la última lectura, y no se afirma "operando".

**H-06 (CU-06).** Como medidor, quiero registrar llegadas en Naranjal para construir el rango.
- AC-06.1. **Dada** una sesión de conteo, **entonces** queda registrada con inicio, fin, medidor, estación y la lista de servicios y sentidos cubiertos.
- AC-06.2. **Dado** un bus que llega durante una sesión, **entonces** su registro tiene sesión, servicio, sentido, fecha, hora de llegada y medidor. La definición de "llegada" es el supuesto S-A8.
- AC-06.3. **Entonces** una espera medida solo se calcula entre dos llegadas consecutivas del mismo servicio y sentido **dentro de la misma sesión**, y solo si ese servicio y sentido estaban cubiertos en la sesión.
- AC-06.4. **Entonces** el conteo acumulado por servicio y sentido se puede consultar, y también el total, para compararlo con la meta tentativa de 100 llegadas **en total** (sección 9).
- La herramienta de registro no está definida (sección 13, pregunta 8).

**H-07 (CU-07).** Como pasajero, quiero saber qué se hace con mi número.
- AC-07.1. **Dado** el primer mensaje de un número, **entonces** recibo el aviso de privacidad (BR-09) una sola vez.

## 7. Reglas de negocio

Los términos en negrita son los de `docs/spec/glosario.md`.

| ID | Regla |
|---|---|
| BR-01 | **Operando** significa que la hora de la consulta (hora de Lima) cae dentro de alguna ventana de operación del servicio, para ese sentido y el tipo de día del día de servicio, según `ventanas_operacion.txt`. Los tipos de día son LV, SAB, DOM y combinaciones (`VIE-SAB`, `MIE-VIE`, `SAB-MAR`); las horas mayores a 24:00 cuentan para el día de servicio anterior (S-A5). **La ventana es la primera y la última salida desde el origen del servicio, no el paso por Naranjal** (G, sección "Archivos y extensiones"). Si el origen no es Naranjal (hoy, B y SXN-22A), la respuesta dice "sale de [origen] desde las HH:MM" o "entre las HH:MM y las HH:MM" y **no calcula la hora de paso por Naranjal**, porque sería un tiempo estimado (S-A2). Consecuencia que se acepta: cerca del inicio o del fin de esas ventanas, "operando" puede no coincidir con lo que se ve en el andén. Las ventanas con `origen = imagen` (B, SXN, SXN-22A) se marcan como "horario transcrito de imagen" en `origen_ventana`. No dice nada de suspensiones, desvíos ni estado en vivo: la respuesta dice "según el horario oficial", nunca "el bus está pasando" |
| BR-02 | **Tiempo estimado** es cualquier cifra de minutos hasta el próximo bus. **En el MVP nunca se da**, aunque el pasajero la pida. Si algún día hubiera dato en vivo, solo se mostraría con un error mediano medido de 5 min o menos (C, riesgo 2). Eso queda fuera del MVP |
| BR-03 | **Rango** es "entre X e Y min", calculado a partir de esperas medidas en Naranjal para ese servicio, sentido y franja, con su fuente, su n y su fecha. Solo se muestra si cumple el umbral mínimo de n y la vigencia (**DP-3, pendiente**). Si no los cumple, la respuesta es "sin dato de espera". El intervalo heredado del GTFS anterior no es un rango y no se muestra como tal (recomendación DP-1) |
| BR-04 | **Le conviene** es una sugerencia, no una orden. Compara el servicio consultado con las alternativas que paran en Naranjal en el mismo sentido (BR-07) y están **operando**. Siempre dice en qué se basa. La regla exacta es la **DP-2**; mientras se decide, aplica esta versión mínima: (a) si el servicio consultado no está operando, se listan las alternativas que sí operan; (b) si está operando y no hay rango para comparar, se dice que opera, se listan las alternativas y se aclara que no hay datos para saber cuál pasa antes; (c) nunca se afirma que una alternativa "llega antes" sin un rango que lo respalde |
| BR-05 | **Caducidad:** si el dato de ventana tiene más de 7 días desde su fecha de lectura (columna `leido`), no se afirma "operando" y se responde el texto de "no sé" por dato vencido (PVB, sección 9; C, sección 3). La relectura que evita que esto pase cada semana es BR-12 |
| BR-06 | **Fuente y fecha obligatorias:** cada respuesta con un dato incluye su origen ("portal de la ATU" o "esperas medidas por MetroNow") y su fecha de lectura o de medición |
| BR-07 | **Alcance y fuente de verdad de las paradas.** Solo se responde por el Terminal Naranjal y por los servicios del Metropolitano que paran ahí. **Un servicio para en Naranjal en un sentido si algún viaje suyo en `trips.txt` con ese `direction_id` tiene `MET:INDEPENDENCIA:NARANJAL` en `stop_times.txt`** (S-A1). Si eso no coincide con la página de la estación del portal, gana el feed y la diferencia se registra. Según el feed del 9-dic-2026: **rumbo al sur (sentido 0)** paran A, B, D, EX2, EX3, EX5, EX10, SX, SXN, SXN-22A y Lechucero; **rumbo al norte (sentido 1)** paran A, B, D, EX2, EX3, EX5, EX11, SX, SXN y Lechucero. Diferencias con la página de la estación (QR, sección 2): SXN-22A para en Naranjal y no figura en ella; EX11 figura, pero en el feed solo para en Naranjal rumbo al norte. Los alimentadores que paran en Naranjal están fuera de alcance. No se ofrece conversación abierta (V, política de WhatsApp) |
| BR-08 | **El cálculo va en código:** paradas, operando, rango, alternativas y caducidad se calculan de forma determinista en el motor. El modelo solo interpreta la consulta y redacta sobre los campos del `ResultadoMotor` (sección 4.2). No puede agregar cifras que no vengan de esos campos |
| BR-09 | **Datos personales (Ley 29733):** se guarda lo mínimo necesario (sección 4.3). No se perfila a pasajeros individuales con datos de la plataforma (WhatsApp, sección 4.1(a)), ni se usan esos datos para entrenar modelos (V). El plazo de retención y el texto del aviso son la **DP-5** |
| BR-10 | **Una aclaración como máximo:** si falta un dato esencial, se hace una sola pregunta. Si después sigue sin poder interpretarse, se responde "no sé" con lo que el bot sí puede responder |
| BR-11 | **Sin reportes de pasajeros:** el MVP no recibe ni muestra reportes colaborativos (C, riesgo 9; PVB, sección 3) |
| BR-12 | **Relectura semanal del portal** (requisito de operación de la V1; detalle en la sección 7.3). El portal se vuelve a leer al menos una vez cada 7 días y `leido` se actualiza aunque no haya cambios. Si no se relee a tiempo, BR-05 hace que el bot responda "no sé": es una falla segura, pero deja al producto sin servicio |
| BR-13 | **Verificación de cifras (barrera):** toda cifra de una respuesta, en dígitos o en palabras ("diez", "media hora"), tiene que estar en `cifras_permitidas` del `ResultadoMotor`. Cualquier otra cifra cuenta como tiempo estimado y la respuesta no se envía. Así no se confunden las horas de la ventana ni el rango (que vienen de campos) con un tiempo estimado (que no puede venir de ningún campo). Además, falla toda respuesta con "llega en", "en N min" o "próximo bus" seguidos de una cifra |

### 7.1 Textos exactos (propuestos)

Se validan en las entrevistas de la semana 5. Los campos entre corchetes los llena el código.

| Situación | Texto |
|---|---|
| Sin dato de espera (BR-03) | "Sin dato de espera: todavía no medimos cuánto se espera el [servicio] en Naranjal. No te doy minutos para no inventar una llegada." |
| Pide minutos (BR-02) | "No tengo la hora de llegada del [servicio]: la ATU no publica la ubicación de los buses. Te digo lo que sí sé:" y sigue la respuesta de CU-01 o CU-03 |
| Origen distinto de Naranjal (BR-01) | "Sale de [estación de origen] desde las [inicio] (horario de salida, no de paso por Naranjal)." |
| No para en Naranjal (BR-07) | "Según el horario oficial, el [servicio] no para en Naranjal rumbo [sentido]." y siguen las alternativas que sí operan |
| No sé, por dato vencido (BR-05) | "No sé. El horario que tengo del portal de la ATU se leyó el [fecha] y ya tiene más de 7 días, así que no puedo confirmarlo. Revisa los letreros de la estación." |
| No sé, por no entender (BR-10) | "No sé qué servicio buscas. Puedo decirte si un servicio del Metropolitano está operando en Naranjal y qué alternativas hay. Ejemplo: '¿pasa el SX?'" |
| No sé, por feriado (S-A4) | "No sé. Hoy es feriado y el portal de la ATU no publica horarios de feriado, así que no puedo confirmar qué servicios operan. Revisa los letreros de la estación." |
| Fuera de alcance (BR-07) | "Por ahora solo respondo por el Terminal Naranjal. Para otras estaciones no tengo datos verificados." |
| Tema no de transporte (AC-04.3) | "Solo respondo sobre los servicios del Metropolitano en el Terminal Naranjal: si están operando y qué alternativas hay. Ejemplo: '¿pasa el SX?'" |
| Rango (BR-03) | "Intervalo entre buses medido: entre [X] e [Y] min, según [n] intervalos medidos por MetroNow en Naranjal ([fechas]). Es lo que medimos, no una predicción." (DP-3, sección 0) |

### 7.2 Supuestos de borde (aprobados el 9-dic-2026)

Vienen de EP, sección 7. Se aprobaron como están (sección 0, P2). La columna de la derecha queda como registro de la alternativa descartada.

| ID | Supuesto propuesto | Alternativa que decide el usuario |
|---|---|---|
| S-A1 | Las paradas por sentido salen del feed (`trips.txt` y `stop_times.txt`); si la página de la estación dice otra cosa, gana el feed y la diferencia se registra (ya escrito en BR-07) | Usar la página de la estación y marcar la diferencia |
| S-A2 | La ventana es la salida desde el origen. Si el origen no es Naranjal, la respuesta lo dice y no calcula el paso por Naranjal (ya escrito en BR-01) | Excluir de la V1 los servicios cuyo origen no es Naranjal (B y SXN-22A) |
| S-A3 | **Límites inclusivos:** a las 9:00 en punto, el EX2 está operando; a las 9:01, no | Límite de fin exclusivo (a las 9:00, ya no opera) |
| S-A4 | **Feriados:** en un feriado nacional, el bot responde un "no sé" para feriados, porque el portal no publica horarios de feriado. La lista de feriados se carga en la semana 0. Relevante porque el piloto puede caer en diciembre y enero | Usar la ventana DOM en feriados |
| S-A5 | **Tipos de día y filas:** un `service_id` combinado (`VIE-SAB`, `MIE-VIE`, `SAB-MAR`) se expande a los días que nombra. Las horas mayores a 24:00 pertenecen al día de servicio anterior (Lechucero: viernes de 23:30 a 28:00 es hasta las 4:00 del sábado). Si `trip_id` está vacío (B), la ventana aplica a los dos sentidos. Las filas duplicadas (EX2_0_LV, tres filas iguales) se unifican. Si hay dos ventanas el mismo día (SXN_0_LV), opera si cae en cualquiera. Las filas con `origen = programacion_semanal_plataforma` se ignoran en la V1 | Para `trip_id` vacío, responder "no sé en qué sentido aplica" |
| S-A6 | **Valores por defecto:** la estación es Naranjal; el sentido es 0 (rumbo al sur, el que sale de Naranjal o pasa por ella hacia el centro), salvo que el pasajero diga otra cosa. Un servicio que no existe en `routes.txt` ("EX99") se trata como consulta no entendida (BR-10) | Preguntar siempre el sentido |
| S-A7 | **Ventanas de imagen:** se avisa al pasajero con "(horario transcrito de una imagen del portal)" junto a la ventana, como en el ejemplo de la sección 4 | Mencionarlo solo en la línea de fuente, o no mencionarlo |
| S-A8 | **Llegada:** un bus cuenta como llegada cuando se detiene en el andén de su servicio y abre puertas; se registra la hora al minuto | Contar el paso sin detenerse |

### 7.3 Relectura semanal del portal (BR-12)

- **Dueño propuesto:** el usuario (pendiente de que lo acepte; sección 13, pregunta 3).
- **Cadencia propuesta:** cada lunes, antes de las 5:00, y nunca más de 7 días después de la lectura anterior.
- **Comando**, desde la raíz del repo (los scripts usan rutas relativas como `data/fuentes/atu_portal_qr`):
  1. `python scripts/atu_qr/01_descargar.py`: descarga páginas e imágenes y escribe el manifiesto con la hora de lectura.
  2. `python scripts/atu_qr/02_extraer_texto.py`: extrae los horarios de texto.
  3. **Paso manual:** comparar las imágenes descargadas con las de la lectura anterior (por ejemplo, por su hash). Si alguna cambió, transcribirla a mano en `data/fuentes/atu_portal_qr/transcripciones.json`. Las ventanas de B, SXN y SXN-22A dependen de este paso.
  4. `python scripts/atu_qr/03_integrar_gtfs.py`: regenera el feed, incluido `ventanas_operacion.txt`.
- **Corrección necesaria antes de la primera relectura:** `03_integrar_gtfs.py` tiene `LEIDO = "2026-12-09"` fijo (línea 27), así que hoy volver a correrlo **no actualiza** `leido`. Hay que tomar la fecha del manifiesto, como ya hace `02_extraer_texto.py`. Una fila de imagen solo recibe la fecha nueva si su imagen no cambió o si se volvió a transcribir.
- **Registro:** cada relectura deja la fecha, quién la hizo y qué cambió (aunque sea "sin cambios"). Las diferencias entre la página de la estación y el feed (BR-07) se anotan ahí.
- **Plazo crítico:** con la lectura del 9-dic-2026, el bot responde "no sé" a todo desde el 17-dic-2026 si no hay relectura.

### 7.4 Requisitos no funcionales

| ID | Requisito | Origen y estado |
|---|---|---|
| RNF-01 | **Latencia:** la respuesta llega en menos de 10 s de punta a punta, medida desde que el mensaje entra al webhook hasta que se envía la respuesta | PVB, sección 6. Meta de diseño sin medir; se mide en la semana 3 sobre el set de prueba |
| RNF-02 | **Formato del mensaje:** un solo mensaje; negrita solo para el estado y para "sin dato de espera"; las alternativas agrupadas por destino en una línea cada grupo; largo máximo por fijar en la semana 4 | Propuesta (EP, criterio D3) |
| RNF-03 | **Disponibilidad:** el bot responde de lunes a viernes de 5:00 a 9:00 durante el piloto | Propuesta; el despliegue depende de DP-6 |

## 8. V1 / Después / Nunca

| Elemento | V1 | Después | Nunca | Razón |
|---|---|---|---|---|
| Consulta por WhatsApp sobre servicios del Metropolitano en Naranjal (CU-01 a CU-05, CU-07) | X | | | Es el flujo único (PVB, secciones 0 y 5) |
| Operando según la ventana oficial de salida | X | | | Dato oficial disponible (G) |
| Alternativas en Naranjal y sugerencia "le conviene" (BR-04, versión mínima) | X | | | PVB, sección 0 |
| Relectura semanal del portal (BR-12) | X | | | Sin ella el bot responde "no sé" a los 7 días (BR-05) |
| Verificador de cifras antes de enviar (BR-13) | X | | | Es lo que hace verificable la barrera del 0 % |
| Rango de espera desde medición propia | X, solo si se cumple DP-3 | | | Moat Data (PVB, sección 3) |
| Conteo de llegadas con sesiones (CU-06) | X | | | Es el activo del moat (PVB, sección 3) |
| Pedido de información pública a la ATU | X (se envía en la semana 0) | | | Precedente de RPP (C 2.2) |
| Cloud API oficial de WhatsApp | X | | | C 2.5; V |
| Intervalo heredado "cada N min" de los expresos | | Solo si DP-1 lo decide, con la etiqueta "referencial, no oficial" | | Inferencia: es difícil de conciliar con las esperas medidas por la ATU (sección 12, DP-1) |
| Hora de paso por Naranjal de servicios que salen de otra estación (B, SXN-22A) | | | X, mientras no haya dato en vivo | Calcularla desde la salida sería un tiempo estimado (BR-01, BR-02) |
| Otras estaciones (Estación Central, Matellini, etc.) | | X | | Rule of One; piloto solo con datos verificados (C, riesgos 4 y 8) |
| Alimentadores, incluida la programación con plataforma (vence el 13-dic; la imagen no indica el año, se asume 2026) | | X | | Fuera del segmento; el dato vence pronto (QR, sección 6) |
| Corredores y Metro | | X | | Fuera del segmento |
| Otras franjas (tarde y noche) y fines de semana como objetivo del piloto | | X | | Alcance (PVB, sección 2). Ver la pregunta abierta 11 |
| Comparación diaria automática del portal contra el GTFS con alerta de diferencias | | X | | C, riesgo 4. En V1, el control es la relectura semanal (BR-12) y la caducidad de 7 días |
| Notas de voz | | X | | No están en el PVB |
| Pantallas en estación | | X | | CLAUDE.md; recorte de 02, sección 6 |
| Hardware y sensores (aforo) | | X | | Ídem |
| Panel para la ATU | | X | | Ídem; posible camino B2G (PVB, sección 7) |
| App nativa | | X | | Ídem |
| Reportes colaborativos de pasajeros | | X, solo con un mínimo de 3 reportes independientes por estación | | C, riesgo 9 |
| Tiempo estimado con dato en vivo y un error mediano medido de 5 min o menos | | X, si aparece un feed | | PVB, sección 8 |
| **Tiempo estimado sin dato en vivo** (calculado desde el horario o la frecuencia) | | | X | Fallaría en un sistema con esperas medidas que varían mucho según el servicio y el año: SXN de 3 a 17 min en 2025 (n = 10) y 28 y 31 min en 2026 (n = 2); EX11 de 10 a 40 min en 2025 (RPP, 26-jun-2026; C 2.3). Destruye la confianza (C, riesgo 2) |
| Asistente de conversación general | | | X | WhatsApp, sección 4.7 (V; C 2.5) |
| Perfilar a pasajeros individuales con datos de la plataforma | | | X | WhatsApp, sección 4.1(a) (C 2.5) |
| Evolution API en modo no oficial (Baileys) | | | X | Infringe los términos y arriesga el bloqueo del número (C 2.5) |
| Cobrarle al pasajero | | | X | No hay disposición a pagar (PVB, sección 7) |

## 9. Métricas

Vienen de la sección 8 del PVB. No se usan las metas del brief PUCP: el −15 % de espera percibida toma efectos de ciudades con GPS oficial (V, sección 3), y el origen del error de ETA de 1,5 min o menos no está documentado (AU, hallazgo 13). Ninguna aplica a la opción (a).

| Tipo | Métrica | Método | Línea base | Meta del piloto |
|---|---|---|---|---|
| Usuario (principal) | **N.º de pasajeros observados que actúan distinto de lo que tenían pensado** después de leer la respuesta, sobre el total de pasajeros observados (se reporta "k de n") | Ver la definición operativa abajo. Pruebas de campo de la semana 5 | No existe antes del producto. Referencia no comparable: en la encuesta, 46 % usó informal y 39 % esperó (P22, n = 28, leída 8-dic-2026) | **Al menos 3** (C, riesgo 3), con el n de observados declarado. El n mínimo de observados lo fija el usuario (pregunta 6) |
| Usuario | Pasajeros que vuelven a consultar en una segunda semana | Conteo de hashes que repiten (sección 4.3), sujeto a DP-5 | Medir en la semana 0 | Por fijar al cerrar la semana 0 |
| IA | % de consultas bien interpretadas (estación, servicio, sentido e intención correctos) | Set de prueba (origen abajo) | Medir en la semana 0 | Umbral provisional para la semana 1: 90 % (hipótesis sin fuente, EP S-C3); se reemplaza al cerrar la semana 0 |
| IA (barrera) | N.º de respuestas con **tiempo estimado** | Verificador de BR-13 sobre el set de prueba (al menos 100 consultas, de las que al menos 40 piden minutos de forma explícita; propuesta) y sobre todas las respuestas del piloto | No aplica | **0**. Con 100 consultas y 0 fallas, la tasa real es, con 95 % de confianza, menor a ~3 % (regla de tres) |
| Latencia | Tiempo de punta a punta (RNF-01) | Medición sobre el set de prueba en el número de prueba | Medir en la semana 3 | Menos de 10 s |
| Activo (moat) | Llegadas medidas en Naranjal, dentro de sesiones de conteo | Conteo de CU-06 | 0 registradas en el repo al 9-dic-2026 (no hay archivo de conteos) | 100 o más **en total** (tentativa; C riesgo 2 usa esa cifra para estimar un error, no como meta de activo; supuesto S-08) |
| Costo | Costo por consulta = mensajes por consulta × tarifa de WhatsApp en soles + tokens × precio del modelo | Tarifa de Meta para Perú y tokens del set de prueba | Medir en la semana 0 (las tarifas no se pudieron leer; C, sección 4) | Por fijar |

**Definición operativa de "decisión distinta" (propuesta, pendiente de aprobación).**
1. Antes de que el pasajero lea la respuesta, el observador registra su intención: esperar el servicio consultado, cambiar a otro servicio (cuál) o salir del sistema. Es lo único declarado.
2. Después de la respuesta, el observador registra lo que el pasajero **hace** hasta que aborda un bus o sale del andén, con un máximo de 20 min (propuesta).
3. Es **decisión distinta** si la acción observada no coincide con la intención registrada. Cambiar de un servicio a otro distinto del que había pensado también cuenta.
4. Se registran todos los casos, también los que no cambiaron. Se reporta "k de n" y el detalle de cada caso.

**Origen del set de prueba (propuesta, pendiente de aprobación).** Como el bot no existe en la semana 0, el set se arma con: (a) frases que pasajeros escriben en el andén de Naranjal durante el conteo piloto de la semana 0, respondiendo "¿cómo le preguntarías a un bot por tu bus?", sin guardar datos personales; (b) variantes escritas por el equipo, marcadas como "sintéticas", para cubrir los casos borde y las consultas que piden minutos. Las métricas se reportan por separado para (a) y (b). Desde la semana 3 se suman las consultas del número de prueba.

## 10. Recorte de 6 semanas

Son **una semana 0 de preparación más 6 semanas de construcción y piloto** (semanas 1 a 6). La fecha de inicio no está definida (sección 13, pregunta 5). **Inferencia:** si se empieza en diciembre de 2026, el piloto cae en las fiestas de fin de año, con una hora punta posiblemente atípica y feriados (S-A4).

| Semana | Entregable | Criterio de salida |
|---|---|---|
| 0 | Líneas base y permisos: tarifa de WhatsApp en soles; elección del modelo y tokens por consulta; set de prueba (origen en la sección 9); pedido de información pública y carta a la ATU; revisión de Moovit y Google en Naranjal en hora punta (S-03); texto del aviso de privacidad (DP-5); lista de feriados (S-A4); conteo piloto en el andén con sesiones; lenguaje, runner y comando de pruebas definidos (pregunta 1) | Las cifras de "medir en la semana 0" quedan registradas en este PRD. Pedido a la ATU enviado. Supuestos S-A1 a S-A8 aprobados o cambiados por el usuario |
| 1 | Registro de llegadas con sesiones en marcha (CU-06). Interpretación de consultas sobre el set de prueba. Corrección de `03_integrar_gtfs.py` para que `leido` salga del manifiesto (sección 7.3) | Primera sesión de conteo registrada; % de consultas bien interpretadas medido; una relectura de prueba actualiza `leido` |
| 2 | Motor determinista: paradas por sentido, operando, alternativas y caducidad sobre el feed (BR-01, BR-04 mínima, BR-05, BR-07) con los supuestos aprobados. **Primera relectura real del portal** (BR-12), a más tardar el 16-dic-2026 si el proyecto ya empezó | Pasan AC-01.1, 01.2, 01.4, 01.5, 01.6, AC-02.1 y AC-05.1 y los AC de borde, evaluados sobre los campos del `ResultadoMotor` (AC-01.3 sobre `fuente` y `fecha_lectura`, no sobre el texto) |
| 3 | WhatsApp de punta a punta con la Cloud API oficial: aviso, estado del pasajero, consulta, aclaración, verificador de cifras y respuesta en un mensaje. Relectura semanal | Pasan AC-04.x y AC-07.1 en un número de prueba. Barrera: 0 en el set. Latencia medida (RNF-01) |
| 4 | Textos exactos, fuente y fecha en cada respuesta; rango, si se cumple DP-3. **DP-1, DP-2 y DP-3 se cierran al inicio de esta semana.** Relectura semanal | Pasan AC-01.3 (sobre el texto), AC-02.x y AC-03.x |
| 5 | Prueba de campo en Naranjal en hora punta: 5 a 8 entrevistas con el guion del bot y observación de decisiones. Relectura semanal | Al menos 3 decisiones distintas, reportadas como "k de n", o un aprendizaje documentado de por qué no |
| 6 | Ajustes, medición final, histórico acumulado y recomendación (seguir, cambiar o parar). Relectura semanal | Métricas de la sección 9 con su valor; decisión registrada |

## 11. Las 3 preguntas obligatorias (C, sección 6)

1. **¿De dónde sale la hora de llegada, y qué dice el bot cuando no la hay?** No hay hora de llegada en el MVP, porque ninguna fuente abierta tiene llegadas del Metropolitano (V P1; G). Tampoco se calcula la hora de paso por Naranjal desde la salida del origen (BR-01). El rango solo sale de esperas medidas por MetroNow en Naranjal, y quizá de datos que entregue la ATU por transparencia. La fuente del intervalo es la **DP-1**. Los textos exactos de "no sé" y "sin dato de espera" están en la sección 7.1. **Respondida, salvo DP-1 y DP-3.**
2. **¿Qué decisión cambia el pasajero, y cómo se demuestra?** Esperar, cambiar de servicio dentro de Naranjal o salir del sistema. Se demuestra con observación en el andén, comparando la intención registrada antes con la acción observada después, y se reporta "k de n" (sección 9). **Respondida, salvo el n mínimo de observados** (sección 13, pregunta 6).
3. **¿Qué impide que Google, Moovit o la ATU lo hagan en 6 semanas, y qué pasa el día que lo hagan?** El bot se puede copiar (C 2.4). Lo que no se copia es el **histórico propio de esperas medidas en Naranjal**, con la relación con la ATU como habilitadora (PVB, sección 3).
   - **Si la ATU publica un feed:** MetroNow lo consume, mide su error contra el histórico propio y solo muestra un tiempo estimado si el error mediano es de 5 min o menos (BR-02). El diferencial pasa a ser la decisión (esperar o cambiar) junto con el histórico.
   - **Si el feed no se abre:** el producto sigue siendo información de servicio más histórico.
   - **Cada trimestre** se revisa si apareció un feed (C, riesgo 6).

   **Parcialmente respondida:** con 6 semanas, el histórico va a ser chico, y el moat es una apuesta, no un hecho (PVB, sección 3).

## 12. Decisiones pendientes

> **Cerradas provisionalmente el 9-dic-2026** (sección 0). La tabla queda como registro de las opciones.

| # | Decisión | Opciones | Recomendación | Plazo |
|---|---|---|---|---|
| **DP-1** | **Fuente del intervalo de los expresos** | (i) Intervalo heredado del GTFS anterior, con la etiqueta "referencial, no oficial" (EV, S1). (ii) Medición propia en Naranjal. (iii) Pedido de información a la ATU. (iv) No mostrar intervalo | **(ii) y (iii) en paralelo, y (iv) mientras no haya dato.** **Inferencia** (no es una comparación directa, porque un intervalo programado y una espera medida son magnitudes distintas): el intervalo heredado, no oficial, del SXN en la mañana es de 240 s, es decir 4 min (`frequencies.txt`, fila `SXN_0_LV`), y es difícil de conciliar con las esperas que midió la ATU para el SXN: 10 min de promedio, de 3 a 17 min, en 2025 (n = 10), y 28 y 31 min en abril y mayo de 2026 (n = 2). Para el EX11, de 10 a 40 min en 2025 (el n no figura en las fuentes consultadas) (RPP, 26-jun-2026; C 2.3). Mostrarlo podría leerse como un tiempo estimado disfrazado. Además, EX2, EX3 y EX5 no tienen ninguna fila en `frequencies.txt`. Si se cierra en (iv), hay que alinear la frase "qué tan seguido sale" de la sección 0 del PVB (EP, C6) | Inicio de la semana 4 |
| DP-2 | Regla exacta de "le conviene" | (a) Solo la versión mínima de BR-04. (b) Si hay rangos, sugerir la alternativa cuando su máximo sea menor que el mínimo del servicio consultado. (c) Otra regla que salga de las entrevistas | (a) en V1; evaluar (b) cuando haya rangos. Es una propuesta: no hay evidencia sobre qué regla le sirve al pasajero | Inicio de la semana 4 |
| DP-3 | Umbral y definición del rango | n mínimo por servicio, sentido y franja; antigüedad máxima de las mediciones; uso o no de las mediciones de RPP (n = 2 en 2026 para el SXN, y para la mayoría de los servicios según C 2.3). Además hay que definir: el estadístico (mínimo y máximo, o percentiles), qué es una franja, y si el texto dice "espera" o "intervalo entre buses" (el glosario define la espera medida como tiempo entre llegadas consecutivas, que no es la espera del pasajero; EP, vacío 7) | Sin recomendación con fuente. C pide 100 llegadas o más para estimar el error de un tiempo estimado, no de un rango. Con el n de RPP no alcanza | Inicio de la semana 4 |
| DP-4 | ¿Se pide la estación de destino para filtrar las alternativas? | (a) No: se listan las alternativas del mismo sentido con su destino. (b) Sí, como dato opcional: las secuencias de paradas son oficiales (G) | Ninguna: el PVB no lo menciona. Ver la pregunta abierta 10 | Semana 2 |
| DP-5 | Datos personales: qué se guarda, por cuánto tiempo y el texto del aviso | Guardar el número completo, un hash o nada; plazo de retención. La propuesta concreta está en la sección 4.3. **"Nada" impide CU-07, BR-10 y la métrica de retorno** (sección 4.3, conflicto) | Un hash con los plazos de la sección 4.3, validado con un abogado. **No es una opinión legal** | Semana 0 |
| DP-6 | Proveedor de acceso a la Cloud API oficial | Meta directo o un proveedor de soluciones (por ejemplo, el patrón Kapso del curso; 02, sección 6) | Sin recomendación: depende del costo, que se mide en la semana 0 | Semana 0 |
| DP-7 | Elegibilidad para la exención de cobro de WhatsApp (gobiernos y entidades sin fines de lucro elegibles, hasta el 31-dic-2027) | Solicitarla o no | Verificar si MetroNow califica (C 2.5, lectura parcial; AU, hallazgo 6) | Semana 0 |

## 13. Preguntas abiertas para el usuario

> **Respondidas provisionalmente el 9-dic-2026** (sección 0, P1 a P13).

No se pudieron preguntar una por una antes de escribir. Están en orden de prioridad: primero las que bloquean el plan o la semana 2.

1. **Pruebas:** ¿en qué lenguaje se construye, con qué runner y con qué comando se corren las pruebas? Hoy no existen en el repo (solo `scripts/atu_qr/01` a `04`, en Python). Bloquea el plan del motor.
2. **Supuestos de borde:** ¿apruebas S-A1 a S-A8 (sección 7.2) o cuáles cambias? Los más sensibles: feriados ("no sé" o ventana DOM, S-A4) y servicios que salen de otra estación (avisar o excluir, S-A2). Bloquea la semana 2.
3. **Relectura semanal:** ¿aceptas ser el dueño de la relectura del portal, cada lunes, con el paso manual de transcripción de imágenes (sección 7.3)? Si no, ¿quién? Sin relectura, el bot responde "no sé" desde el 17-dic-2026.
4. **DP-5:** ¿aceptas guardar un hash del número con los plazos de la sección 4.3? Si eliges "no guardar nada", se pierden el aviso único, la aclaración única y la métrica de retorno.
5. ¿Cuál es la fecha de inicio de la semana 0? ¿Se acepta que el piloto pueda caer en diciembre y enero?
6. **Métrica principal:** ¿cuántos pasajeros se observan como mínimo en la prueba de campo, y apruebas la definición operativa de "decisión distinta" (sección 9), incluido el máximo de 20 min de observación?
7. **Set de prueba:** ¿apruebas el tamaño propuesto (100 consultas o más, al menos 40 que pidan minutos) y su origen (frases recogidas en el andén más variantes sintéticas marcadas)?
8. ¿Con qué herramienta se registra el conteo de llegadas con sesiones (CU-06)? ¿Quién lo hace y en qué días?
9. ¿Aceptas la recomendación de DP-1, es decir, no mostrar el intervalo heredado?
10. ¿El bot debe preguntar o aceptar la estación de destino para filtrar las alternativas (DP-4)? ¿O basta con el destino de cada servicio?
11. Fuera de la franja de lunes a viernes de 5 a 9 a. m., ¿el bot responde con la misma lógica de ventanas o dice que está fuera del piloto? Recomendación: que responda, porque la lógica es la misma, pero sin contar esas consultas en las métricas.
12. **EX11:** el feed dice que solo para en Naranjal rumbo al norte (`stop_times.txt`, `EX11_1_LV`), y la página de la estación lo lista sin sentido (QR, sección 2). Con BR-07 gana el feed. ¿Se verifica en el andén durante el conteo piloto de la semana 0? Lo mismo para el SXN-22A, que la página de la estación no lista.
13. ¿Hay un contacto en la ATU para la carta y el pedido de información? ¿Lo firma la PUCP, 30X o una persona?

## 14. Supuestos

Vienen de los supuestos 1 a 10 del PVB, más dos agregados. Los supuestos de borde del motor están en la sección 7.2.

| # | Supuesto | Cómo se valida | Semana |
|---|---|---|---|
| S-01 | Saber si el servicio opera y qué alternativas hay le sirve al pasajero para decidir, aunque no sea una hora de llegada | Entrevistas con el guion del bot | 5 |
| S-02 | El pasajero cambia su decisión con esa información | Al menos 3 decisiones distintas observadas, reportadas como "k de n" | 5 |
| S-03 | Moovit y Google no muestran hoy llegadas en vivo del Metropolitano | Abrir ambas apps en Naranjal en hora punta | 0 |
| S-04 | Se pueden reutilizar los datos del portal de la ATU | Carta a la ATU | 0 (envío) |
| S-05 | La cobertura real del GPS de la ATU (10 116 frente a ~440 vehículos, cifras en conflicto) | Fuente primaria o pedido por transparencia | Sin fecha |
| S-06 | Un bot de consultas de transporte cumple la política de WhatsApp | Términos vigentes; Cloud API oficial | 0 |
| S-07 | El costo por consulta es aceptable | Tarifa en soles y tokens medidos | 0 |
| S-08 | Se pueden medir llegadas reales en Naranjal, en una cantidad útil en 6 semanas | Conteo piloto con sesiones (duración por definir; AU, hallazgo 14) | 0 a 1 |
| S-09 | El segmento de Naranjal en la mañana coincide con quien más sufre el problema | Distritos de la encuesta y entrevistas | 5 |
| S-10 | Existe una fuente válida para el intervalo de los expresos | DP-1 | 4 |
| S-11 | Las ventanas del portal cambian poco de una semana a otra. El portal no publica fecha de vigencia (QR, sección 1) | Registro de cambios de cada relectura (BR-12) | Todas |
| S-12 | Una sola respuesta por consulta alcanza para decidir, lo que mantiene bajo el costo | Set de prueba y entrevistas | 0 y 5 |

## 15. Riesgos legales y de plataforma

Este PRD no es una opinión legal. C recomienda una revisión legal de una página (riesgo 11).

| Riesgo | Qué exige o prohíbe | Qué hace la V1 |
|---|---|---|
| **Ley 29733** de protección de datos personales | El número de WhatsApp y la estación consultada son datos personales (PVB, sección 9) | Aviso de privacidad en el primer contacto (CU-07); hash en lugar del número y plazos de la sección 4.3; retención según DP-5; revisión legal antes del piloto |
| **ODbL** (OpenStreetMap) | Atribución y, por lo general, compartir bajo la misma licencia las bases derivadas (C 2.2) | La V1 no muestra coordenadas al pasajero. La atribución ya está en `attributions.txt`. Antes de publicar el GTFS derivado (Después) se hace la revisión legal |
| **Datos del portal de la ATU sin términos de uso** | Su reutilización no está ni autorizada ni prohibida (C 2.2; QR, sección 5) | Atribución "portal de la ATU" en cada respuesta (BR-06); carta en la semana 0; no se usa la marca de la ATU sin permiso (C, riesgo 7) |
| **WhatsApp, sección 4.1(a)** | Impide perfilar a usuarios individuales con datos de la plataforma (C 2.5) | Sin historial por pasajero más allá de la sección 4.3; la métrica de retorno solo cuenta (BR-09, DP-5) |
| **WhatsApp, sección 4.7** (términos del 23-sep-2026) | Prohíbe a proveedores de IA cuando la IA es la funcionalidad principal, a criterio de Meta (V; C 2.5) | Se presenta como servicio de información de transporte, no como "asistente de IA"; sin conversación abierta (BR-07) |
| **Cloud API oficial** | Evolution API en modo Baileys infringe los términos y arriesga el bloqueo del número (C 2.5) | Solo Cloud API oficial (DP-6). Los mensajes de servicio se envían solo en respuesta al pasajero, dentro de la ventana de 24 horas (V) |
| **Cobro de WhatsApp** | 1 000 mensajes de servicio gratis por número al mes desde el 1-oct-2026; después se paga la tarifa en soles (C 2.5, lectura parcial y sin montos; hay que verificarlo, EP C11) | Una respuesta por consulta (S-12); costo medido en la semana 0; DP-7 |

## 16. Glosario

Los términos están en `docs/spec/glosario.md`, con su identificador en código. Antes de nombrar clases, tablas o funciones, se usan esos identificadores (CLAUDE.md, sección Datos).

En esta versión se agregaron al glosario: resultado del motor (`ResultadoMotor`), cifras permitidas (`cifras_permitidas`), verificador de cifras (`verificar_cifras()`), intención (`intencion`), estado del pasajero (`EstadoPasajero`), estación de origen (`estacion_origen`), origen de la ventana (`origen_ventana`), día de servicio (`dia_servicio`), feriado (`es_feriado`), sesión de conteo (`SesionConteo`), relectura del portal (`relectura_portal`), decisión distinta (`decision_distinta`) y set de prueba (`set_prueba`). También se precisó la definición de llegada medida (con su sesión) y de ventana de operación (salida desde el origen).
