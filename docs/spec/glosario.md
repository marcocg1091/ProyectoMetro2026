# Glosario · MetroNow

- **Versión:** 2, 9-dic-2026. Sale de `docs/producto/vision.md` (sección 0) y `docs/producto/prd.md`, versión 2 (secciones 4.2, 4.3, 7 y 9). La versión 2 agrega los términos del motor, del estado por número, de la sesión de conteo y de la relectura, y precisa "ventana de operación" y "llegada medida".
- **Regla:** antes de nombrar una clase, tabla, función o variable, busca el término aquí y usa el identificador de la columna "En código". Si el término no está, agrégalo antes de usarlo.
- **Convención de código:** identificadores en español, sin tildes, en `snake_case` (funciones, variables y columnas) y `PascalCase` (clases). Los campos del GTFS conservan su nombre estándar en inglés.

## 1. Términos de la promesa

Son los que el pasajero ve. Su definición es parte del producto: cambiar una definición es cambiar el PRD.

| Término | Definición | En código | Nota |
|---|---|---|---|
| Operando | La hora de la consulta cae dentro de la ventana de operación oficial del servicio, para ese sentido y ese tipo de día | `esta_operando()` | Solo usa datos del portal de la ATU |
| Rango | Intervalo de espera "entre X e Y min" calculado a partir de esperas medidas, con fuente, n y fecha | `Rango` / `rango_espera` | Si no hay mediciones suficientes, no hay rango (DP-3) |
| Sin dato de espera | Texto que reemplaza al rango cuando no hay mediciones suficientes | `SIN_DATO_ESPERA` | Texto exacto en el PRD, BR-03 |
| Le conviene | Sugerencia, no orden: compara el servicio consultado con sus alternativas y dice en qué se basa | `sugerencia` / `Sugerencia` | Regla exacta pendiente (DP-2). Evitar `recomendacion` |
| Tiempo estimado | Cualquier cifra de minutos hasta el próximo bus. **No se da en el MVP** | (no existe) | No crear funciones ni campos `eta`, `tiempo_llegada` ni `proxima_llegada` |
| No sé | Respuesta cuando el dato está vencido o la consulta no se entiende | `NO_SE` | PRD, BR-05 y BR-10 |

## 2. Términos del dato

| Término | Definición | En código | Campo GTFS / archivo |
|---|---|---|---|
| Servicio | Una ruta del Metropolitano, corredor o alimentador (A, B, EX2, SXN…) | `servicio` / `Servicio` | `route_id` en `routes.txt` |
| Sentido | Dirección del viaje | `sentido` | `direction_id` (0 o 1) en `trips.txt` |
| Tipo de día | Días en que aplica un horario: LV, SAB, DOM y combinaciones (MIE-VIE, SAB-MAR, VIE-SAB) | `tipo_dia` | `service_id` en `calendar.txt` |
| Ventana de operación | Primera y última salida de un servicio **desde su origen**, por sentido y tipo de día. No es la hora de paso por la estación (PRD, BR-01) | `ventana` / `Ventana` | `start_time`, `end_time` en `ventanas_operacion.txt` |
| Estación de origen | Primera parada del viaje de un servicio en un sentido. Si no es la estación consultada, la respuesta lo dice | `estacion_origen` | `stop_sequence` = 1 en `stop_times.txt` |
| Origen de la ventana | Cómo se obtuvo la ventana del portal: de texto o de una imagen transcrita a mano | `origen_ventana` (`texto`, `imagen`) | `origen` en `ventanas_operacion.txt` |
| Día de servicio | Día al que pertenece una hora: las horas mayores a 24:00 cuentan para el día anterior (propuesta S-A5) | `dia_servicio` | `service_id`; horas > 24:00 |
| Feriado | Día feriado nacional. El portal no publica horarios de feriado; el trato es la propuesta S-A4 | `es_feriado` | Lista cargada en la semana 0 (no está en el feed) |
| Relectura del portal | Volver a leer el portal de la ATU y regenerar el feed, como máximo cada 7 días, actualizando la fecha de lectura (PRD, BR-12) | `relectura_portal` | `scripts/atu_qr/01` a `03` |
| Estación | Parada de la troncal. En el MVP, solo el Terminal Naranjal | `estacion` / `Estacion` | `stop_id` en `stops.txt` |
| Paradero | Parada de un alimentador o corredor (fuera del MVP) | `paradero` | `stop_id` en `stops.txt` |
| Alternativa | Otro servicio que para en la misma estación, en el mismo sentido, y está operando | `alternativas` | Se calcula; no se guarda |
| Intervalo heredado | Valor de `headway_secs` que viene del GTFS del prototipo anterior. **No es oficial y no se muestra** (DP-1) | `intervalo_heredado` | `frequencies.txt` |
| Fuente | Origen declarado de un dato en la respuesta: "portal de la ATU" o "esperas medidas por MetroNow" | `fuente` | `fuente` en `ventanas_operacion.txt` y `procedencia.txt` |
| Fecha de lectura | Día en que se leyó el portal | `fecha_lectura` | `leido` en `ventanas_operacion.txt` y `procedencia.txt` |
| Caducidad | Antigüedad máxima del dato (7 días) antes de responder "no sé" | `CADUCIDAD_DIAS = 7`, `esta_vencido()` | PRD, BR-05 |

## 3. Términos de la medición

| Término | Definición | En código |
|---|---|---|
| Sesión de conteo | Periodo continuo de medición en una estación: inicio, fin, medidor y servicios y sentidos cubiertos. Sin sesión no hay esperas medidas | `SesionConteo` / tabla `sesiones_conteo` |
| Llegada medida | Registro de un bus que llega al andén dentro de una sesión de conteo: sesión, servicio, sentido, estación, fecha, hora y quién la midió. Qué cuenta como llegada es la propuesta S-A8 | `LlegadaMedida` / tabla `llegadas_medidas` |
| Espera medida | Tiempo entre dos llegadas medidas consecutivas del mismo servicio y sentido, dentro de la misma sesión y solo si ese servicio y sentido estaban cubiertos. De ahí sale el rango. Ojo: es el intervalo entre buses, no la espera del pasajero (se define con DP-3) | `espera_medida` |
| Medidor | La persona que registra las llegadas en la estación | `medidor` |
| Decisión distinta | La acción observada del pasajero después de la respuesta no coincide con la intención registrada antes (propuesta, PRD sección 9) | `decision_distinta` |
| Set de prueba | Conjunto de consultas para medir la interpretación y la barrera; cada consulta se marca como recogida en el andén o sintética | `set_prueba` |

## 4. Términos de la conversación

| Término | Definición | En código |
|---|---|---|
| Consulta | Mensaje libre del pasajero, interpretado como estación, servicio y sentido | `Consulta` |
| Interpretación | Lo que el modelo extrae de la consulta (estación, servicio, sentido). Es la única tarea del modelo, junto con redactar la respuesta | `interpretar_consulta()` |
| Pregunta de aclaración | La única pregunta que se hace cuando falta un dato de la consulta | `pregunta_aclaracion` |
| Intención | Lo que el pasajero quiere saber: `operando`, `conviene`, `minutos`, `fuera_alcance` u `otro_tema` | `intencion` |
| Resultado del motor | Campos calculados por código a partir de la consulta, la hora de Lima y el feed. Son lo único que pasa a la redacción (PRD, sección 4.2) | `ResultadoMotor` |
| Cifras permitidas | Lista de toda cifra que puede aparecer en la respuesta porque viene de un campo del resultado del motor | `cifras_permitidas` |
| Verificador de cifras | Revisión en código que rechaza una respuesta con alguna cifra fuera de las cifras permitidas (PRD, BR-13) | `verificar_cifras()` |
| Estado del pasajero | Lo mínimo que se recuerda por número: hash del número, aviso enviado y aclaración pendiente con vencimiento. Sujeto a DP-5 | `EstadoPasajero` |
| Respuesta | El único mensaje que recibe el pasajero, con fuente y fecha de lectura | `Respuesta` |
| Pasajero | La persona que consulta. Se identifica solo por su número de WhatsApp, tratado como dato personal (Ley 29733) | `pasajero` |

## 5. Palabras que no se usan

| No usar | Por qué | Usar en su lugar |
|---|---|---|
| ETA, tiempo de llegada, próxima llegada | El MVP nunca da tiempo estimado | Rango, sin dato de espera |
| Frecuencia (como dato oficial) | El portal no publica frecuencias | Intervalo heredado (interno) o rango (si es medido) |
| Ruta (en la respuesta al pasajero) | Ambiguo entre servicio y recorrido | Servicio |
| Recomendación | Suena a orden; la promesa es sugerir | Sugerencia, le conviene |
| Usuario (en el código del bot) | Ambiguo con usuario de la ATU u operador | Pasajero |
| Tiempo real, en vivo | No hay dato en vivo en el MVP | (no aplica) |
