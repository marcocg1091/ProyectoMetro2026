# Product Vision Board · MetroNow

- **Versión:** borrador 2, 9-dic-2026. **Estado:** promesa del MVP confirmada por el usuario el 9-dic-2026; corregido con `auditoria-vision.md` y `evaluacion-vision.md` (nota C del borrador 1).
- **Fuentes:**
  - `docs/investigacion/01` a `04`.
  - `deep-research/01-validacion.md` (V) y `deep-research/02-critica.md` (C).
  - `data/gtfs/reporte_integracion_atu_qr.md` (G).
  - Cifras de la encuesta: solo las corregidas en `02-sintesis-investigacion-pucp.md`, sección 3. Encuesta PUCP en Microsoft Forms, n = 28, levantada en 2025 (fecha exacta no registrada), leída el 8-dic-2026 (01).
- **Decisión confirmada (9-dic-2026):** la promesa del MVP es la **opción (a), información de servicio con datos oficiales**. Ver la sección 0.

## 0. La visión en una frase

**MetroNow le dice al pasajero que espera en Naranjal, por WhatsApp y sin instalar nada, si su servicio está operando, qué tan seguido sale y si le conviene esperar o cambiar de ruta. Siempre dice de dónde sale cada dato y cuánta certeza tiene, y nunca inventa una hora de llegada.**

Qué parte del dato es oficial y qué parte no:

| Dato | Origen | Estado |
|---|---|---|
| Servicios que paran en Naranjal, paradas y ventana de horario por día | Portal QR de la ATU (G; 04) | Oficial, sin fecha de vigencia publicada |
| Intervalo entre buses de los expresos ("cada N min") | CSV del prototipo anterior, recortado a las ventanas del portal (G; C 2.2) | **No oficial.** El portal no publica frecuencias |
| Programación semanal de 22 alimentadores con plataforma | Portal QR, válida del 7 al 13-dic-2026 (04) | Oficial pero vence pronto; no se llevó al feed (G) |

La fuente del intervalo de los expresos es la **decisión pendiente n.º 1 del PRD**: pedido a la ATU, medición propia en Naranjal, o no mostrar intervalo.

### Términos de la promesa

- **Operando:** la hora de la consulta cae dentro de la ventana de horario oficial del servicio para ese día.
- **Rango:** un intervalo de espera ("entre X e Y min") calculado a partir de esperas medidas, con su fuente y su fecha. Si no hay medición, no se da rango: se dice "sin dato de espera".
- **Le conviene:** una sugerencia, no una orden. Compara el servicio consultado con las alternativas que paran en Naranjal según la ventana y, si existe, el rango. Siempre dice en qué se basa.
- **Tiempo estimado:** cualquier cifra de minutos hasta el próximo bus. **MetroNow no lo da en el MVP**, porque no hay dato en vivo.

Por qué no "cuándo llega":
- Ninguna fuente abierta tiene llegadas del Metropolitano (G; V P1).
- La ATU recibe el GPS de la flota en su sistema SICM, pero no lo publica (V P1; C 2.2).
- La única llegada oficial al pasajero está en un paradero del Corredor Rojo (V P1).

Por eso la promesa es **"decidir mejor", no "esperar menos"** (V, sección 3; C, sección 3).

## 1. Problema y durabilidad

**Problema.** El pasajero decide sin información útil si esperar el bus o irse. Que esto ocurra sobre todo en hora punta es una **inferencia**: la encuesta solo menciona la hora punta en P10.
- **75 % (21 de 28)** ve las pantallas y letreros poco o nada claros (encuesta P8).
- **61 % (17 de 28)** considera poco o nada útiles los anuncios (P13).
- **Casi 1 de cada 2 (13 de 28, 46 %)** usó transporte informal la última vez que el bus demoró (P22).
- La espera real es larga e irregular. Mediciones de la ATU en Naranjal y estaciones del norte, obtenidas por RPP (26-jun-2026; C 2.3):
  - Promedio de todos los expresos: unos 21 min en 2025 y cerca de 29 min en los días medidos de 2026 (abril y mayo).
  - Súper Expreso Norte: 10 min de promedio en 10 mediciones de 2025 (de 3 a 17 min); 28 y 31 min en las dos mediciones de 2026.
  - Expreso 11: de 10 a 40 min en 2025.
  - Son pocas mediciones por servicio y pueden no ser representativas.

La encuesta tiene un sesgo: 71 % mujeres, 61 % de 25 a 34 años, y solo 43 % usa el sistema cada semana. Sirve para entender por qué la gente **evita** el sistema más que la experiencia del usuario diario (01).

**Durability Score: 3 de 5.**
- **A favor:** es un problema de **integración de datos y de canal**, no de generar texto. Un modelo mejor no hace aparecer el dato del bus (02, sección 7).
- **En contra (la crítica):**
  - El dato estático ya lo tienen Google (vía Ualabee) y Moovit (V P2).
  - Un bot de horarios por WhatsApp ya existe en otra ciudad (C 2.4).
  - Si la ATU abre su GPS, cualquiera lo muestra (C 2.4).

  La durabilidad depende de acumular un activo propio (sección 3).

## 2. Segmento y veto de confianza

**Segmento (propuesta).** Pasajeros que esperan un expreso o súper expreso en el **Terminal Naranjal** en la hora punta de la mañana (5 a 9 a. m.), rumbo al centro o al sur.
- **Por qué Naranjal:**
  - Es la estación con evidencia pública de esperas largas y variables (C 2.3).
  - Es terminal de alimentadores del norte, lo que permite ofrecer alternativas de ruta (G).
  - Está entre las estaciones del piloto PUCP (02).
- **Por qué la mañana:** es el horario más marcado en la encuesta, aunque casi empata con la noche: 11 y 10 menciones de 35 en una pregunta de respuesta múltiple (01). La elección es de alcance, no de evidencia.
- **Supuesto:** que este segmento coincida con la muestra de la encuesta. Esa muestra no registró estación, y solo 3 distritos son visibles (01).

**Veto de confianza:**
1. **ATU** (Autoridad de Transporte Urbano para Lima y Callao). Es dueña del dato, publica el portal sin términos de reutilización y tiene sus propias apps, ATU Destino y UbicATUbus (V P1; C 2.2). Puede ser adoptante o competidor.
2. **Meta**, por la política de WhatsApp Business. Prohíbe a proveedores cuya función principal sea la IA y decide a su criterio (V, WhatsApp; C 2.5).

## 3. Moat primario: Data

**El activo es un histórico propio de esperas reales medidas en Naranjal.** Se construye midiendo llegadas desde la semana 1 con conteo en estación (meta tentativa: 100 llegadas o más, C riesgo 2) y con pedidos de información pública a la ATU, el camino que usó RPP (C, secciones 3 y 2.2). **Los reportes de pasajeros no entran en el MVP** (C, riesgo 9).

La relación con la ATU no es un segundo moat: es un habilitador del histórico.

**Por qué Data y no Trust:** la honestidad sobre la incertidumbre se copia en semanas. Un histórico medido, no (C 2.4).

**Riesgo:** en las 6 semanas el histórico va a ser chico. El moat es una apuesta, no un hecho.

## 4. Arena: Enhancer

Mejora un servicio público que ya existe: no crea un mercado nuevo ni reemplaza a la ATU. Tampoco es Disruptor, porque sin llegadas reales no es 10 veces mejor que Google o Moovit en el dato (V P2).

## 5. UX paradigm: Assistant

El pasajero pregunta en lenguaje libre por WhatsApp ("¿pasa el B a esta hora?", "¿me conviene esperar el expreso?"). MetroNow responde y sugiere, y **el pasajero decide**.

- **Por qué no Agent:** no hay ninguna acción que el sistema pueda ejecutar por él.
- **Dónde está la IA:** interpretar la consulta libre (estación, ruta, sentido, errores de escritura) y convertirla en una consulta determinista sobre el GTFS. Después, redactar la respuesta con su nivel de certeza.
- **El cálculo va en código, no en el modelo** ("software grueso, modelo delgado"; 02, sección 6).

## 6. AI Decision Triangle: optimizar **Cost**

- **Prioridad: costo por consulta bajo.**
  - No hay ingresos en el MVP.
  - WhatsApp cobra los mensajes de servicio después de 1 000 gratis por número al mes, desde el 1-oct-2026 (C 2.5).
  - La tarea del modelo es acotada (extraer estación, ruta y sentido). **Hipótesis:** un modelo chico basta; se comprueba con el set de prueba de la sección 8.
- **Trade-offs aceptados:**
  - **Capability:** no se usa el modelo más capaz. La exactitud viene del código y del dato, no del modelo.
  - **Speed:** basta con responder en menos de 10 s en el andén. Es una meta de diseño sin medir.

## 7. Modelo económico

- **Quién paga:**
  - En el MVP, nadie: es un proyecto académico.
  - A futuro (hipótesis), dos caminos: (1) B2G, un piloto financiado por innovación pública (ATU, ProInnóvate, BID o CAF; 02); (2) analítica de esperas medidas para la ATU o los operadores.
  - El pasajero no paga. Nada indica disposición a pagar.
- **Costo por consulta:** se calcula como **mensajes por consulta × tarifa de WhatsApp en soles + tokens × precio del modelo**. **Todavía no se puede poner un número:**
  - Las tarifas de WhatsApp para Perú existen en soles desde abr-2026, pero los dos deep research no lograron leer los montos (C 2.5; C 4).
  - Falta elegir el modelo y medir los tokens por consulta.
  - **Medir en la semana 0.**
- **Escala a 10x:** los 1 000 mensajes gratis al mes alcanzan para unas 8 consultas diarias si cada una usa 4 mensajes (C 2.5, inferencia). A 10x se paga por cada mensaje. Los gobiernos y las entidades sin fines de lucro elegibles no pagan mensajes de servicio hasta el 31-dic-2027 (C 2.5); habría que revisar si MetroNow califica.

## 8. Métricas

| Tipo | Métrica | Línea base | Meta del piloto |
|---|---|---|---|
| Usuario | % de pasajeros acompañados en Naranjal que **actúan distinto** después de la respuesta (esperan, cambian de ruta o salen), observado en estación | No existe antes del producto: se mide en las primeras pruebas de campo | Al menos 3 decisiones distintas documentadas (C, riesgo 3). Se observa el comportamiento, no lo que el pasajero dice (C, sección 6, pregunta 2) |
| Usuario | Pasajeros que vuelven a consultar en una segunda semana | Medir en la semana 0 | Por fijar |
| IA | % de consultas bien interpretadas (estación, ruta y sentido correctos), en un set de prueba de consultas reales | Medir en la semana 0 | Por fijar |
| IA (barrera) | % de respuestas que dan un **tiempo estimado** (ver términos, sección 0) | No aplica | **0 %** en el MVP. Si algún día hay dato en vivo, solo se mostraría con un error mediano medido de 5 min o menos (C, riesgo 2) |

**No se usan** las metas del brief PUCP: −15 % de espera percibida y error de ETA ≤ 1,5 min. Vienen de ciudades con GPS oficial y no aplican a la opción (a) (V, sección 3).

## 9. Riesgos (las 3 preguntas de 30X)

1. **¿Se commoditiza en 12 meses?** Sí, si la ATU publica su GPS. Entonces Google y Moovit muestran llegadas sin esfuerzo, y Moovit ya lo hace en el Corredor Rojo (C 2.4; V P2). **Mitigación:** que el diferencial sea la decisión (esperar o cambiar) junto con el histórico propio, y revisar cada trimestre si apareció un feed público (C, riesgo 6).
2. **¿Se replica en 6 semanas?** El bot sí: nuestro GTFS pasó de 14 a 70 rutas en una jornada, y hay un bot de horarios en São José dos Campos (C 2.4). Lo que no se replica es el histórico medido ni la relación con la ATU (C 2.4).
3. **¿Cómo se rompe la confianza a escala?**
   - Un tiempo calculado desde el horario fallaría: el Súper Expreso Norte va de 3 a 17 min en 2025 y llega a 31 min en 2026 (C 2.3).
   - Los datos estáticos pueden quedar viejos sin que nos enteremos: el portal no publica fecha de vigencia, y al compararlo con nuestro GTFS anterior corregimos 14 rutas y quitamos 5 paradas (C 2.2). Eso mide errores del GTFS viejo, no la frecuencia de cambios de la ATU.
   - Hay coordenadas faltantes o erróneas: 22 % de paradas sin coordenadas (329 de 1 521) y 8 % de fallos entre las ubicadas por nombre que se pudieron verificar (10 de 120) (G).

   **Mitigación:**
   - No dar tiempo estimado; dar un rango solo si hay esperas medidas, con su fuente y fecha.
   - Fecha de lectura en cada respuesta, y caducidad de 7 días.
   - Piloto solo en paradas verificadas (C, riesgos 2, 4 y 8).

**Riesgo de fondo:** que el problema sea de **flota y no de información**. Ninguna de 28 personas describió las colas en hora punta como ordenadas (P10), y la ATU dice que el sistema mueve unos 500 000 pasajeros diarios, más de lo planeado (C, riesgo 3). Si es así, MetroNow reduce la incertidumbre, pero no la espera.

**Riesgos legales y de privacidad** (para el PRD):
- Ley 29733 de protección de datos personales: el número de WhatsApp y la estación consultada son datos personales.
- Las coordenadas de OpenStreetMap tienen licencia ODbL, que exige atribución (C 2.2).
- Los términos de WhatsApp impiden perfilar usuarios individuales con datos de la plataforma (C 2.5, sección 4.1(a)).

## Supuestos por validar

| # | Supuesto | Cómo se valida | Fuente del vacío |
|---|---|---|---|
| 1 | Saber "opera y sale cada N min, con rango" le sirve al pasajero para decidir, aunque no sea una hora de llegada | 5 a 8 entrevistas en Naranjal en hora punta, con el guion del bot | No hay estudio que lo mida (V P4) |
| 2 | El pasajero cambia su decisión con esa información | Prueba de comportamiento: documentar al menos 3 decisiones distintas (C, riesgo 3) | C 2.3 |
| 3 | Moovit y Google no muestran hoy llegadas en vivo del Metropolitano | Abrir ambas apps en Naranjal en hora punta | Contradicción no resuelta (V P2; C 2.2) |
| 4 | Se pueden reutilizar los datos del portal de la ATU | Carta o pedido formal a la ATU | El portal no tiene términos de uso (G; C 2.2) |
| 5 | La cobertura real del GPS de la ATU | Leer la fuente primaria o pedirla por transparencia | Las cifras se contradicen: 10 116 frente a ~440 vehículos (V y C, verificación cruzada) |
| 6 | Un bot de consultas de transporte cumple la política de WhatsApp | Revisar los términos vigentes; usar la Cloud API oficial, no Evolution en modo no oficial | V y C, WhatsApp |
| 7 | El costo por consulta es aceptable | Leer la tarifa en soles y medir tokens en la semana 0 | C 4 |
| 8 | Se pueden medir llegadas reales en Naranjal para construir el histórico | Una hora de conteo en estación como prueba | C, sección 3 |
| 9 | El segmento de Naranjal en la mañana coincide con quien más sufre el problema | Consolidar los distritos de la encuesta (exportar el Excel) y hacer las entrevistas | 01, sección 5 |
| 10 | Existe una fuente válida para el intervalo de los expresos | Pedido a la ATU o medición propia; si no, no se muestra intervalo | G; C 2.2 |

## Siguiente paso

- Borrador 2 corregido con la auditoría y la evaluación del 9-dic-2026.
- Lo que el PRD tiene que responder sí o sí (C, sección 6):
  1. De dónde sale el intervalo y el rango de espera, y qué dice el bot cuando no hay dato.
  2. Qué decisión cambia el pasajero y cómo se demuestra.
  3. Qué activo queda el día que la ATU, Google o Moovit publiquen llegadas.
