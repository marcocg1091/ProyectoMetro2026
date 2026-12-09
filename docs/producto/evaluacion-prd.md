# Evaluación del PRD · MetroNow (borrador 1, 9-dic-2026)

- **Documento evaluado:** `docs/producto/prd.md`, borrador 1.
- **Rúbrica:** skill `evaluate-spec` (lentes de producto, TDD y diseño; una nota por ola).
- **Contexto leído:** `CLAUDE.md`, `docs/producto/vision.md` (borrador 2), `data/gtfs/reporte_integracion_atu_qr.md` y los datos del feed (`ventanas_operacion.txt`, `frequencies.txt`, `trips.txt`, `stop_times.txt`, `stops.txt`), además de `docs/investigacion/04-fuente-portal-atu-qr.md`.
- **Fuera del alcance de esta evaluación:** la promesa del MVP (opción a) y que existan decisiones pendientes del usuario (secciones 12 y 13 del PRD). Solo se evalúa si el documento es coherente, verificable y suficiente.
- **Fecha:** 9-dic-2026. Revisor independiente; el PRD no se modificó.

## 1. Nota

La skill no permite una sola nota para un alcance con partes en distinto estado. Por eso la nota va por ola.

| Ola | Alcance | Nota | Justificación en una frase |
|---|---|---|---|
| **O1. Motor determinista** | BR-01, BR-04 mínima, BR-05, BR-07; CU-01, CU-02 (versión mínima), CU-05; semana 2 | **B** | Las reglas existen y se prueban con datos reales, pero hay que cerrar con supuestos escritos qué servicios paran en Naranjal, qué significa la ventana y cómo se tratan los bordes. |
| **O2. Redacción y barrera** | Textos exactos, BR-02, BR-06, BR-08; AC-01.3, AC-02.2 a 02.4, AC-03.1 y 03.3; semana 4 sin rango | **B** | Los textos exactos ya están escritos; falta una definición operativa de "tiempo estimado" que se pueda revisar de forma automática. |
| **O3. Canal WhatsApp e interpretación** | CU-04, CU-07, BR-09, BR-10; semanas 1 y 3 | **C** | No hay arquitectura mínima ni un contrato entre interpretación, motor y redacción, y BR-10 y CU-07 necesitan un estado por número que el PRD no reconoce. |
| **O4. Registro de llegadas** | CU-06, H-06; semana 1 | **C** | Aparte de la herramienta (pregunta 6, del usuario), el registro no permite calcular esperas fiables: falta el concepto de sesión de conteo. |
| **O5. Rango de espera** | BR-03, DP-3; semana 4, condicional | **C** | No están definidos el estadístico, la franja ni qué es "espera". No bloquea la V1, que puede salir siempre con "sin dato de espera". |
| **O6. Piloto y medición** | Semanas 0, 5 y 6; sección 9 | **B** (fuera del plan de software) | La métrica principal y su método están escritos; el tamaño de la muestra es una decisión del usuario. Corresponde a un plan de piloto, no a tareas de código. |

**Lectura de conjunto:** el PRD puede pasar a `create-implementation-plan` **solo para O1 y O2**, registrando los supuestos de la sección 7. O3 y O4 necesitan una corrección corta, de media página cada una, antes de planificarse. O5 puede esperar hasta la semana 4 sin bloquear nada.

## 2. Recomendación

1. **Planificar primero O1 (motor determinista).** Es una función pura: recibe la consulta interpretada, la hora de Lima y `ventanas_operacion.txt`, y devuelve campos. Se puede construir con pruebas sin WhatsApp ni modelo.
2. **Luego, O2 (redacción y barrera)** sobre los campos de O1.
3. **Vuelven a diseño antes de planificarse:** O3 (agregar la arquitectura mínima y el estado por número) y O4 (agregar el esquema de la sesión de conteo). Las dos son correcciones chicas, pero O4 es urgente porque el PRD la pone en la semana 1.
4. **O5 queda en diseño hasta la semana 4**, junto con DP-3.

## 3. Tabla por lente

### Producto

| Criterio | Estado | Evidencia | Corrección mínima |
|---|---|---|---|
| P1 (*) Problema y usuario | **Cumple** | `prd.md`, secciones 2 y 3: problema con cifras, fuente, n y fecha; usuario, franja, usuario interno y quién puede vetar. | — |
| P2 (*) Alcance | **Cumple** | `prd.md`, sección 4 (flujo de 8 pasos), sección 5 (CU-01 a CU-07) y sección 8 (columna V1). | — |
| P3 (*) Fuera de alcance | **Cumple** | `prd.md`, sección 8, columnas Después y Nunca, cada una con su razón; sección 1, punto 4. | — |
| P4 (*) Reglas de negocio | **Parcial**. O1: cerrable con supuestos. O5: Falta | `prd.md`, sección 7, BR-01 a BR-11 con ID. Vacíos: (a) BR-07 lista los servicios según la página de la estación y no coincide con el feed (ver la sección 4, hallazgo C1); (b) BR-01 trata la ventana como si fuera el horario de paso por Naranjal, pero es la primera y la última salida desde el origen (`reporte_integracion_atu_qr.md`, sección "Archivos y extensiones"); (c) BR-01 solo contempla LV, SAB y DOM, pero el feed tiene `VIE-SAB` (Lechucero, que está en BR-07), `MIE-VIE` y `SAB-MAR`, y nada sobre feriados; (d) no hay regla para el sentido por defecto en Naranjal; (e) BR-03 no define el estadístico del rango. | Agregar a BR-01 y BR-07 los supuestos S-A1 a S-A6 (sección 7 de esta evaluación). Para O5, ver el vacío 7. |
| P5 Criterio de éxito | **Cumple** | `prd.md`, sección 9: métrica principal con su método y su meta (3 decisiones distintas) y barrera del 0 %. | — |
| P6 Decisiones pendientes | **Cumple** | `prd.md`, secciones 12 (DP-1 a DP-7, con plazo) y 13 (8 preguntas). Sección 1, punto 5, con la cuenta correcta. | — |

### TDD

| Criterio | Estado | Evidencia | Corrección mínima |
|---|---|---|---|
| T1 (*) Aceptación observable | **Cumple** en O1 y O2; **Parcial** en O3 | `prd.md`, sección 5 (columna "Resultado observable") y sección 6 (AC en formato Dado / Cuando / Entonces). En O3, AC-04.3 no tiene texto exacto ("recuerda para qué sirve") y la meta de "% de consultas bien interpretadas" está "por fijar" (sección 9), así que la semana 1 no tiene criterio de salida verificable. | Agregar el texto exacto para un tema que no es de transporte. Fijar un umbral provisional de interpretación (supuesto S-C3). |
| T2 (*) Casos de prueba | **Parcial** (cerrable con supuestos) | `prd.md`, sección 6: los AC usan datos reales del feed y los verifiqué (SX_0_LV de 05:30 a 09:00; EX2_0_LV termina a las 09:00; B LV desde las 10:00, en `ventanas_operacion.txt`, líneas 15, 31 y 61). Faltan bordes: la consulta exactamente a las 9:00; un feriado; el sábado y el domingo; un servicio inexistente ("EX99"); un servicio con varias ventanas el mismo día (SXN_0_LV, líneas 64 y 65); filas duplicadas (EX2_0_LV, líneas 31 a 33); un `trip_id` vacío (B, líneas 14 a 16); el Lechucero después de medianoche (`28:00:00`, línea 69). | Agregar una tabla de casos borde para O1 con su resultado esperado, a partir de los supuestos S-A1 a S-A6. |
| T3 Runner y comando | **Falta** | En el repo solo hay `scripts/atu_qr/01` a `04`. No hay pruebas, runner, `README.md` ni `AGENTS.md`. | Declarar el lenguaje, el runner y el comando (por ejemplo, en `CLAUDE.md`) antes de planificar O1. |
| T4 Declaración TDD | **N/A** | No hay ninguna decisión sobre TDD en `CLAUDE.md` ni en el PRD. No se impone. | — |

### Diseño

| Criterio | Estado | Evidencia | Corrección mínima |
|---|---|---|---|
| D1 (*) Arquitectura | **Parcial** en O1 (alcanza); **Falta** en O3 y O4 | `prd.md`, sección 4, columna "Dónde está el cálculo", y BR-08: separa código y modelo, y nombra la Cloud API y `ventanas_operacion.txt`. No hay componentes, despliegue ni persistencia. Tampoco hay un proceso de relectura del portal (ver el vacío 2). BR-10 ("una aclaración como máximo") y CU-07 ("una sola vez por número") exigen recordar algo por número entre mensajes, y el PRD no lo menciona. | Agregar media página de "Arquitectura mínima": webhook de la Cloud API → interpretación (modelo) → motor (código) → redacción (modelo, sobre una plantilla) → envío; dónde viven el feed y el registro de llegadas; un estado efímero por número. |
| D2 Contratos | **Falta** | BR-08 habla de "campos ya calculados", pero nunca los enumera. La consulta interpretada se describe solo como "estación, servicio y sentido" (sección 4, paso 2). El registro de llegadas tiene campos (AC-06.1), pero le falta la sesión. | Enumerar dos esquemas: `Consulta` (estación, servicio, sentido, hora, faltante) y el resultado del motor (estado, ventana, origen de la ventana, alternativas, rango o sin dato, fuente, fecha de lectura, vencido). Usar los términos de la sección 16. |
| D3 design.md | **Parcial** | No hay interfaz visual: el canal es texto de WhatsApp. Los textos exactos de la sección 7 y la regla de "un solo mensaje" (sección 4, paso 6) cumplen el papel del diseño. Faltan el largo máximo, el formato de las listas y el uso de negritas. | Agregar 3 reglas de formato del mensaje, o declarar que D3 no aplica. |
| D4 Restricciones | **Parcial** | Datos personales: BR-09, DP-5 y la sección 15. Plataforma: sección 15. Falta la latencia: el PVB fija "menos de 10 s en el andén" (`vision.md`, sección 6) y el PRD no la recoge. No hay nada sobre despliegue ni disponibilidad en la franja de 5 a 9 a. m. | Llevar al PRD la meta de 10 s como supuesto, más una línea de despliegue. |

## 4. Coherencia entre artefactos

| # | Hallazgo | Evidencia | Impacto |
|---|---|---|---|
| C1 | **La lista de servicios de Naranjal no coincide con el feed.** BR-07 toma la lista de la página de la estación. Según el feed: **SXN-22A para en Naranjal** rumbo a Estación Central y opera de lunes a viernes de 6:00 a 8:30, pero no está en BR-07 ni en el ejemplo de las 7:10. **EX11 no para en Naranjal rumbo al sur**: solo el sentido 1 tiene esa parada. | BR-07 y el ejemplo de la sección 4 (`prd.md`); `04-fuente-portal-atu-qr.md`, línea 23; `trips.txt`, línea 69; `stop_times.txt`, líneas 787 y 834; `ventanas_operacion.txt`, línea 68. | Alto. El ejemplo y AC-02.1 omitirían una alternativa real a las 7:10. Sobre la pregunta 7 de la sección 13, el feed ya da una respuesta parcial: hoy EX11 no para en Naranjal rumbo al sur. |
| C2 | **La ventana es la salida desde el origen, no el paso por Naranjal.** B_0 pasa por Naranjal como 7.ª parada y SXN-22A como 4.ª. Para esos servicios, "de lunes a viernes empieza a las 10:00" (AC-01.1) es la hora de salida del origen, no la hora en que el bus pasa por Naranjal. | `reporte_integracion_atu_qr.md`, sección "Archivos y extensiones" ("Primera y última salida por ruta, sentido y servicio"); `stop_times.txt`, líneas 311 y 834. | Medio. No da un tiempo estimado, pero puede afirmar "operando" unos minutos antes de que el primer bus llegue a Naranjal. |
| C3 | **BR-01 solo contempla LV, SAB y DOM**, pero el feed usa además `VIE-SAB`, `MIE-VIE` y `SAB-MAR`, y horas mayores a 24 (Lechucero, de 23:30 a 28:00). | `ventanas_operacion.txt`, líneas 69, 119 y 120; `reporte_integracion_atu_qr.md`, sección "Archivos y extensiones". | Medio en O1. |
| C4 | **La caducidad de 7 días no tiene un proceso de relectura que la respalde.** Todos los datos se leyeron el 9-dic-2026, así que desde el 17-dic, según BR-05, todas las respuestas serían "no sé". S-11 pide volver a leer el portal cada 7 días, pero no hay dueño, tarea ni semana en el recorte. Además, las ventanas de B y SXN salen de transcribir imágenes (`origen = imagen`). | `prd.md`, BR-05, S-11 y sección 10; `ventanas_operacion.txt`, líneas 14 a 16 y 64 a 67; `scripts/atu_qr/01_descargar.py` a `03_integrar_gtfs.py`. **Verificar:** si el pipeline se puede volver a correr sin transcribir imágenes a mano y si actualiza la columna `leido` aunque no haya cambios. | Alto. El producto deja de responder a la semana de cada lectura. |
| C5 | **DP-5 incluye "no guardar nada"**, lo que impide cumplir CU-07 (avisar una sola vez por número), BR-10 (saber que ya se hizo una aclaración) y la métrica de retorno. | `prd.md`, sección 12 (DP-5), CU-07, BR-10 y sección 9. | Medio. La decisión es del usuario, pero el documento debería decir qué se pierde con cada opción. |
| C6 | **La frase de la promesa en el PVB y en `CLAUDE.md` dice "qué tan seguido sale".** La recomendación de DP-1 en el PRD es no mostrar intervalo hasta tener mediciones. Si el usuario la acepta, esa frase queda desalineada con la V1. No se reabre la promesa: es una alineación de texto. | `vision.md`, sección 0 (línea 13) y supuesto 1; `CLAUDE.md`, línea 3; `prd.md`, sección 12 (DP-1) y S-01. | Bajo. Hay que actualizarlo cuando se cierre DP-1. |
| C7 | **Una referencia interna está mal.** El encabezado dice que los términos del glosario están en la "sección 14"; en realidad están en la sección 16 (la 14 son los supuestos). | `prd.md`, línea 16. | Bajo. |
| C8 | **La meta de latencia del PVB no pasó al PRD.** | `vision.md`, sección 6 ("menos de 10 s"); `prd.md` no la menciona. | Bajo. |
| C9 | **El orden del recorte tiene dependencias cruzadas.** El criterio de salida de la semana 2 incluye AC-01.3 ("portal de la ATU" y la fecha), que depende de la redacción. Los textos y la fuente están en la semana 4. | `prd.md`, sección 10 (semanas 2 y 4) y sección 6 (AC-01.3). | Bajo. Se resuelve probando en el motor el campo de fuente y fecha, no el texto. |
| C10 | **El set de prueba "de consultas reales" no tiene origen.** Se arma en la semana 0, antes de que exista el bot, y no dice de dónde salen esas consultas. | `prd.md`, sección 9 (métrica de IA) y sección 10 (semana 0). | Medio en O3. |
| C11 | **Dependencias que hay que verificar.** La exención de cobro hasta el 31-dic-2027, los 1 000 mensajes de servicio gratis por mes y los términos de WhatsApp del 23-sep-2026 (sección 4.7) vienen de C 2.5, que el propio PRD califica de "lectura parcial y sin montos". | `prd.md`, sección 15 y DP-7. | No bloquea el plan, sí el costo. |
| C12 | **El estado del proceso está al día.** El PRD declara que está pendiente de `evaluador-spec` (línea 3), y esta evaluación lo atiende. No existen `docs/spec/glosario.md` ni `docs/diseno/blueprint-rebanada.md`, como reconoce la línea 16. | `prd.md`, líneas 3 y 16. | El glosario debe existir antes de nombrar código (`CLAUDE.md`, sección Datos). |

**Cifras del PRD que verifiqué contra los datos:** SXN_0_LV, de 05:00 a 09:00, 240 s (`frequencies.txt`, línea 73); EX2, EX3 y EX5 sin filas en `frequencies.txt`; EX5 de lunes a viernes de 9:00 a 17:00, bien excluido del ejemplo de las 7:10; D_0_LV de 05:00 a 10:30. Coinciden con el PRD.

## 5. Vacíos ordenados por gravedad

| # | Vacío | Evidencia | Corrección mínima | Ola |
|---|---|---|---|---|
| **1** | **No hay una fuente de verdad única para "qué servicios paran en Naranjal y en qué sentido", ni para qué significa la ventana.** El ejemplo y AC-02.1 no coinciden con el feed (falta SXN-22A; EX11 sobra rumbo al sur), y la ventana se presenta como el horario de paso por Naranjal. | C1, C2; `prd.md`, BR-01, BR-04, BR-07 y el ejemplo de la sección 4. | Escribir en BR-07: "servicios = viajes del feed cuyo `stop_times` incluye `MET:INDEPENDENCIA:NARANJAL`; el sentido es `direction_id`". En BR-01: "la ventana es la salida desde el origen del servicio; la respuesta lo dice así cuando el origen no es Naranjal". Corregir el ejemplo y AC-02.1 (incluir SXN-22A o excluirlo con su razón). | O1 |
| **2** | **No hay un proceso de relectura del portal.** Con BR-05, el bot responde "no sé" a todo desde el 17-dic-2026. | C4; `prd.md`, BR-05, S-11 y sección 10. | Agregar un requisito de relectura semanal: quién la hace, con qué comando (`scripts/atu_qr/01` a `03`), qué pasa con las filas de imagen y que `leido` se actualice aunque no haya cambios. Ponerla en el recorte, en la semana 2 o 3. | O1 y operación |
| **3** | **No hay arquitectura mínima, contratos ni estado por número.** BR-10 y CU-07 exigen recordar algo entre mensajes, y el PRD no dice dónde ni por cuánto tiempo. BR-08 depende de unos campos que nunca se enumeran. | D1 y D2; `prd.md`, sección 4, BR-08, BR-10, CU-07 y DP-5; C5. | Media página de arquitectura (componentes y flujo), los esquemas `Consulta` y resultado del motor, y un estado efímero (por ejemplo, un hash del número con la bandera de aviso y la aclaración pendiente con vencimiento), sujeto a DP-5. | O3 |
| 4 | **El registro de llegadas no permite calcular esperas fiables.** Sin la hora de inicio y de fin de cada sesión ni los servicios observados, un bus no anotado se confunde con una espera larga. Tampoco se define qué cuenta como "llegada" (detenerse en el andén, abrir puertas). | `prd.md`, CU-06 y AC-06.1; sección 16 ("Espera medida: tiempo entre llegadas medidas"). | Agregar al esquema la **sesión de conteo** (inicio, fin, observador, servicios y sentido cubiertos) y una definición de "llegada" de una línea. Esto vale para cualquier herramienta que elija el usuario (pregunta 6). | O4 |
| 5 | **Faltan reglas de borde en BR-01:** límites de la ventana, feriados (el PRD mismo advierte que el piloto puede caer en diciembre y enero), tipos de día combinados, horas mayores a 24, `trip_id` vacío y filas duplicadas. | C3; T2; `prd.md`, sección 10 (inferencia sobre las fiestas). | Escribir los supuestos S-A2 a S-A6 y agregar una tabla de casos borde. | O1 |
| 6 | **La barrera del 0 % no se puede revisar de forma automática como está escrita.** El texto del rango contiene minutos ("Entre X e Y min") y las ventanas contienen horas ("10:00"); una revisión ingenua las marcaría como tiempo estimado o las dejaría pasar. | `prd.md`, AC-03.1, AC-03.3, BR-02, BR-08 y sección 9 (barrera). | Definir la revisión como: toda cifra de la respuesta debe venir de un campo del resultado del motor; cualquier otra cifra es una falla. | O2 |
| 7 | **El rango no está definido:** falta el estadístico (mínimo y máximo, o percentiles), qué es una "franja" y si "espera" es el intervalo entre buses o la espera del pasajero. El texto del rango dice "min de espera", pero la sección 16 lo calcula como tiempo entre llegadas. | `prd.md`, BR-03, DP-3 y sección 16 ("Espera medida"); texto exacto del rango (sección 7). | Puede esperar hasta la semana 4. Al cerrar DP-3, definir el estadístico, la franja y si el texto dice "intervalo entre buses" o "espera". | O5 |
| 8 | **No hay runner ni comando de pruebas.** | T3. | Declarar el lenguaje, el runner y el comando. | Todas |
| 9 | **No hay regla para el sentido y la estación por defecto.** AC-04.1 solo pregunta el servicio, lo que implica que la estación y el sentido se completan solos, pero ninguna regla lo dice. | `prd.md`, sección 4 (pasos 2 y 3) y AC-04.1. | Una línea: "la estación por defecto es Naranjal; el sentido por defecto es el que sale de Naranjal rumbo al sur, salvo que el pasajero diga otra cosa". | O1 y O3 |
| 10 | **Hay incoherencias menores:** la referencia a la sección 14, la latencia, AC-04.3 sin texto exacto, el origen del set de prueba y la dependencia entre las semanas 2 y 4. | C7 a C10. | Corregirlas en la misma edición. | — |

## 6. Qué resolver antes del plan y qué puede esperar

**Antes de `create-implementation-plan` (bloquea O1 y O2):**
- Vacío 1: la fuente de verdad de los servicios de Naranjal y la semántica de la ventana.
- Vacío 5 y vacío 9: los supuestos de borde y los valores por defecto, aprobados por el usuario (sección 7).
- Vacío 6: la definición operativa de la barrera.
- Vacío 8: el runner y el comando.
- Crear `docs/spec/glosario.md` con la sección 16 del PRD (lo exige `CLAUDE.md`).

**Antes de planificar O3 y O4 (semanas 1 y 3; conviene en la misma edición):**
- Vacío 3: la arquitectura mínima, los contratos y el estado por número.
- Vacío 4: la sesión de conteo en el registro de llegadas. Es urgente, porque el PRD lo pone en la semana 1.
- Vacío 2: el proceso de relectura, que tiene que estar operando antes de la primera semana de uso real.
- C10: el origen del set de prueba de consultas.

**Puede esperar:**
- Vacío 7 (el rango y DP-3): hasta la semana 4. La V1 funciona con "sin dato de espera".
- C6 (alinear la frase de la promesa en el PVB y en `CLAUDE.md`): cuando se cierre DP-1.
- C8 (la latencia), D3 (el formato del mensaje) y C11 (verificar tarifas y exención): en la semana 0.
- Las decisiones y preguntas de las secciones 12 y 13: siguen en manos del usuario y no se evaluaron como vacíos.

## 7. Supuestos propuestos (pendientes de aprobación)

Ninguno está aprobado. Los propone el revisor para cerrar los parciales de O1, O2 y O3.

| ID | Supuesto | Cierra |
|---|---|---|
| S-A1 | Un servicio para en Naranjal en un sentido si su viaje en `trips.txt` tiene `MET:INDEPENDENCIA:NARANJAL` en `stop_times.txt`. Si esto no coincide con la página de la estación, gana el feed y la diferencia se registra. | Vacío 1, C1 |
| S-A2 | La ventana es la primera y la última salida desde el origen. Si el origen no es Naranjal, la respuesta dice "sale de [origen] desde las HH:MM". No se calcula la hora de paso por Naranjal (sería un tiempo estimado). | Vacío 1, C2 |
| S-A3 | Los límites de la ventana son inclusivos: a las 9:00 en punto, EX2 está operando; a las 9:01, no. | Vacío 5 |
| S-A4 | En un feriado nacional, el bot responde con el texto de "no sé" para feriados, porque el portal no publica horarios de feriado. La alternativa es usar la ventana DOM; lo decide el usuario. | Vacío 5 |
| S-A5 | Un `service_id` combinado (`VIE-SAB`, `MIE-VIE`, `SAB-MAR`) se expande a los días que nombra. Las horas mayores a 24 pertenecen al día de servicio anterior. Si `trip_id` está vacío, la ventana aplica a los dos sentidos. Las filas duplicadas se unifican. Las filas con `origen = programacion_semanal_plataforma` se ignoran en la V1. | Vacío 5, C3 |
| S-A6 | La estación por defecto es Naranjal. El sentido por defecto es el que sale de Naranjal (`direction_id` en el que Naranjal no es la última parada), salvo que el pasajero diga otra cosa. | Vacío 9 |
| S-B1 | La barrera se revisa así: cada cifra de la respuesta debe aparecer en un campo del resultado del motor (hora de la ventana, n, X, Y, fecha). Cualquier otra cifra cuenta como tiempo estimado. | Vacío 6 |
| S-C1 | El estado por número es un hash del número con dos banderas: aviso enviado y aclaración pendiente (vence a los 10 min). Se ajusta cuando se cierre DP-5. | Vacío 3, C5 |
| S-C2 | Meta de diseño: responder en menos de 10 s, de punta a punta (viene de `vision.md`, sección 6; no está medida). | C8 |
| S-C3 | El umbral provisional de interpretación para la semana 1 es el 90 % de consultas bien interpretadas en el set. Es una hipótesis sin fuente y se reemplaza al cerrar la semana 0. | T1 en O3 |

## 8. Los tres vacíos más graves

1. **No hay una fuente de verdad para los servicios de Naranjal y la semántica de la ventana** (`prd.md`, BR-01, BR-07 y el ejemplo de la sección 4, frente a `stop_times.txt`, líneas 787 y 834, y `trips.txt`, línea 69). **Corrección mínima:** escribir S-A1 y S-A2 en BR-07 y BR-01, y corregir el ejemplo y AC-02.1 para que incluyan SXN-22A o lo excluyan con su razón.
2. **No hay un proceso de relectura del portal**, así que el bot queda en "no sé" desde el 17-dic-2026 (`prd.md`, BR-05, S-11 y sección 10). **Corrección mínima:** un requisito de relectura semanal con dueño, comando y actualización de `leido`, ubicado en el recorte.
3. **No hay arquitectura mínima, contratos ni estado por número**, que BR-10 y CU-07 necesitan (`prd.md`, sección 4, BR-08, BR-10, CU-07 y DP-5). **Corrección mínima:** media página con los componentes, los esquemas `Consulta` y resultado del motor, y el estado efímero por número (S-C1).
