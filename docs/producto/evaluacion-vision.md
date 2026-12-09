# Evaluación del Product Vision Board · MetroNow

- **Documento evaluado:** `docs/producto/vision.md` (borrador 1, 9-dic-2026).
- **Rúbrica:** skill `evaluate-spec` (lentes de producto, TDD y diseño, nota por ola) y plantilla PVB de `docs/referencias/programa-30x.md`, sección 4.
- **Contexto contrastado:** `docs/investigacion/01` a `04`, `deep-research/01-validacion.md` (V), `deep-research/02-critica.md` (C), `data/gtfs/reporte_integracion_atu_qr.md` (G), `data/gtfs/frequencies.txt` y `CLAUDE.md`.
- **Fecha:** 9-dic-2026. **Evaluador:** revisor independiente. No se modificó `vision.md`.
- **Fuera de discusión:** la promesa del MVP, opción (a), ya confirmada por el usuario. Se evalúa si el documento la expresa y la sostiene bien, no si es la opción correcta.

## 1. Nota: C hoy; pasa a B con tres correcciones de redacción

**El PVB todavía no está listo para el PRD, pero le falta poco.** La estrategia (durabilidad, veto, moat, arena, UX, triángulo y riesgos) está bien argumentada y casi todo tiene fuente. El problema está en el centro: la frase de la sección 0 promete "datos oficiales" sobre "qué tan seguido sale", y para el segmento elegido (expresos en Naranjal) **no existe ninguna frecuencia oficial**. Las frecuencias del feed son heredadas de un prototipo anterior. Si el PRD hereda esa frase tal como está, va a especificar una respuesta del bot que no tiene fuente.

Ninguna de las tres correcciones obligatorias exige investigación nueva. Son cambios de redacción y una decisión pendiente que hay que declarar de forma explícita. Hechas las tres, el documento queda en **B (listo para el PRD con supuestos)**.

| Ola | Secciones del PVB | Nota | Por qué |
|---|---|---|---|
| 1. Promesa y su dato | 0, 2 y supuestos 1, 3, 4 y 8 | **C** | La promesa ("datos oficiales", "qué tan seguido sale", "si está operando", "rango") no corresponde con lo que hay en los datos del segmento elegido. |
| 2. Estrategia | 1, 3, 4, 5, 6 y 9 | **B** | Cada decisión es una sola y está justificada con fuente. Quedan parciales que se cierran con texto (fecha de la encuesta, una contradicción en el moat). |
| 3. Economía y métricas | 7 y 8 | **B** | La fórmula del costo y las métricas están bien planteadas. Las cifras quedan para la semana 0, como supuesto escrito. Hay una métrica que se contradice a sí misma. |

**Recomendación:** corregir la ola 1 antes de abrir el PRD. Las olas 2 y 3 pueden pasar al PRD tal como están, con los supuestos de la sección 6 registrados.

## 2. Vacíos ordenados por gravedad

### Vacío 1 (crítico). La frecuencia del segmento no es oficial, y la promesa dice que sí

- **Evidencia en el PVB:**
  - Línea 9 y sección 0, línea 13: "información de servicio con **datos oficiales**", "qué tan seguido sale".
  - Sección 2, línea 43: el segmento son pasajeros de **expreso o súper expreso** en Naranjal.
  - Sección 2, línea 46: Naranjal se justifica porque "concentra los alimentadores del norte, **los únicos con frecuencia publicada** (G)".
- **Lo que dicen las fuentes:**
  - G, línea 7: el portal "publica ventanas de operación [...], no horarios por parada ni frecuencias", y `frequencies` "solo conserva los intervalos que ya traía el GTFS anterior".
  - `04-fuente-portal-atu-qr.md`, línea 10: "No publica [...] frecuencias". Línea 73: la única frecuencia explícita es la de **22 alimentadores con plataforma**, válida **solo del 7 al 13 de diciembre**.
  - G, línea 146: esa programación "no se llevó a `frequencies.txt`".
  - C 2.2: "las frecuencias son heredadas de un CSV del prototipo anterior".
  - En `data/gtfs/frequencies.txt` sí hay intervalos de expresos (27 filas), pero son esos heredados.
- **Por qué es grave:**
  1. El segmento son expresos, y los expresos no tienen frecuencia oficial.
  2. La frecuencia oficial que sí existe es de alimentadores (otro servicio) y vence el 13-dic.
  3. G no dice que esos 22 alimentadores sean "del norte" ni de Naranjal: la afirmación de la línea 46 no tiene respaldo en la fuente que cita.
  4. Un agente que redacte el PRD a partir de la línea 13 especificaría "sale cada N min (dato oficial)", es decir, justo la clase de respuesta sin fuente que la métrica barrera de la línea 104 prohíbe.
- **Corrección mínima:**
  - En la sección 0, decir qué es oficial (ventana de operación y servicios que paran en Naranjal) y qué no lo es (el intervalo de los expresos, heredado del GTFS anterior).
  - En la sección 2, quitar o corregir el argumento de los "alimentadores del norte".
  - Agregar a "Siguiente paso" una **decisión pendiente n.º 1 para el PRD**: de dónde sale la frecuencia de los expresos. Las opciones salen de C, sección 3: (i) intervalo heredado etiquetado "no oficial", (ii) medición propia en estación, (iii) pedido de información a la ATU. No hace falta elegir en el PVB.

### Vacío 2 (crítico). Los términos centrales de la promesa no están definidos: "está operando", "rango" y "le conviene"

- **Evidencia en el PVB:**
  - Línea 13: "si su servicio **está operando**" y "si le **conviene** esperar o cambiar de ruta".
  - Línea 118: "No dar minutos sin dato en vivo: dar un **rango**".
  - Línea 104: "si el error mediano supera 5 min, no se muestra **ningún tiempo estimado**".
- **El problema:**
  - **"Está operando"** se lee como estado en vivo (suspensiones, desvíos). El dato disponible es solo la ventana horaria del portal (`04`, línea 10). Lo único que el bot puede afirmar es que la ruta está dentro de su horario.
  - **"Rango"** de espera en minutos es un tiempo estimado. La línea 118 dice "no dar minutos" y a la vez "dar un rango", y no indica de dónde sale ese rango. C, sección 3, habla de "rango de espera observado", pero las observaciones disponibles son las de RPP (n = 2 en 2026) o el conteo propio, que todavía no existe.
  - La línea 104 implica que **a veces** se mostraría un tiempo estimado (cuando el error es de 5 min o menos). Eso choca con "nunca inventa una hora de llegada" (línea 13), salvo que se defina qué cuenta como estimación con fuente.
  - **"Le conviene"** necesita una regla de decisión que no aparece en ninguna sección. La sección 5 deja la decisión al pasajero (línea 69), pero la promesa dice que el bot se lo dice.
- **Corrección mínima:** agregar debajo de la sección 0 un glosario de 4 líneas (y llevarlo a `docs/spec/glosario.md`):
  - "operando" significa dentro de la ventana oficial;
  - "rango" significa el intervalo observado, con su fuente y su n, o "sin dato";
  - "conviene" significa una regla de decisión que fija el PRD;
  - "tiempo estimado" significa cualquier cifra en minutos que no viene de un dato en vivo.

  Además, reescribir la línea 104 para que sea coherente con esa definición.

### Vacío 3 (crítico, se cierra con texto). El moat contradice la tabla de riesgos de la crítica y deja entrar un segundo moat

- **Evidencia:**
  - Sección 3, línea 57: el histórico se construye también con "registros de los propios pasajeros validados".
  - C 5, riesgo 9: "**No incluir reportes en el MVP**; si se agregan, solo con mínimo de 3 reportes independientes". C 2.6: Tiramisu tuvo poco interés en reportar (n = 28) y los reportes falsos son un vector conocido.
  - Líneas 59 y 111: lo que no se replica es "un histórico medido **y la relación con la ATU**". La relación con la ATU es un activo de Distribution o Trust, no de Data. La plantilla pide un solo moat (`programa-30x.md`, sección 4, punto 3).
  - Línea 61: "el histórico va a ser chico", sin un tamaño mínimo. C riesgo 2 propone medir "100 o más llegadas".
- **Corrección mínima:**
  - Quitar los registros de pasajeros del MVP, o marcarlos como hipótesis fuera del MVP, citando C riesgo 9.
  - Dejar la relación con la ATU como habilitador del moat Data (fuente de mediciones por transparencia), no como activo aparte.
  - Fijar una meta de tamaño para el histórico en 6 semanas, por ejemplo "100 llegadas medidas" (C riesgo 2), marcada como supuesto.

### Vacío 4 (importante). La métrica principal se contradice y su línea base no se puede medir

- **Evidencia:** sección 8, línea 101. La métrica es "% de consultas tras las que el pasajero **dice** que confirmó o cambió su decisión". En la misma celda se pide "Debe observarse el **comportamiento, no la intención**". Que el pasajero lo diga es un autorreporte. Además, la línea base se pide "en la semana 0", cuando todavía no hay bot y no hay consultas que medir.
- **Corrección mínima:** definir el método de observación, por ejemplo la observación en andén durante las entrevistas del supuesto 2 (meta de C riesgo 3: al menos 3 decisiones distintas documentadas). Para la línea base, usar un grupo sin bot o el P22 de la encuesta (46 % usó informal; 39 % esperó), declarando que no son comparables.

### Vacío 5 (importante). Las cifras de la encuesta no tienen fecha

- **Evidencia:** sección 1, líneas 25 a 27. Las cifras traen n (21 de 28, etc.) y número de pregunta, pero no la fecha de la encuesta. `CLAUDE.md` (sección Evidencia) exige "fuente, n y fecha". `01-encuesta-usuarios.md`, línea 3, solo registra la fecha de lectura (8-dic-2026). La síntesis `02` ubica el trabajo de campo en el proyecto PUCP de 2025 (Informe de set-2025).
- **Corrección mínima:** agregar "encuesta PUCP, Microsoft Forms, n = 28, 2025 (fecha exacta por confirmar en el Excel)". Las cifras ya son las corregidas de `02`, sección 3: ese punto sí cumple.

### Vacío 6 (menor). La cifra de espera mezcla años y estaciones

- **Evidencia:** línea 28. "En un mismo servicio va de 3 a 31 min" combina 2025 (Súper Expreso Norte, de 3 a 17 min, n = 10) con 2026 (28 y 31 min, n = 2), según C 2.3. Además, C 2.3 atribuye las mediciones a "Naranjal y estaciones del norte", no solo a Naranjal.
- **Corrección mínima:** escribir "de 3 a 17 min en 2025 (n = 10) y 28 y 31 min en 2026 (n = 2), Naranjal y estaciones del norte (RPP, 26-jun-2026)".

### Vacío 7 (menor, puede quedar para el PRD). Faltan restricciones de datos personales y de licencia

- **Evidencia:** `vision.md` no menciona la Ley 29733, aunque el canal maneja números de teléfono (citada en `02`, sección 2, punto 5). Tampoco menciona la licencia ODbL de las coordenadas OSM (C riesgo 11) ni la sección 4.1(a) de los términos de WhatsApp, que limita el perfilado por usuario (C 2.5). Esta última importa para la métrica de retorno de la línea 102.
- **Corrección mínima:** agregar dos filas a la tabla de supuestos (datos personales y licencia ODbL), o derivarlas al PRD como restricciones no funcionales.

## 3. Qué resolver antes del PRD y qué puede esperar

| Antes del PRD (bloquea) | Puede quedar para el PRD o después |
|---|---|
| Vacío 1: corregir la frase de "datos oficiales" y la justificación de Naranjal, y declarar la decisión pendiente sobre la fuente de la frecuencia de los expresos | Vacío 4: método de observación de la métrica principal (el PRD la tiene que fijar de todos modos; C, sección 6, pregunta 2) |
| Vacío 2: definir "operando", "rango", "conviene" y "tiempo estimado", y alinear la línea 104 | Vacío 7: Ley 29733, ODbL y WhatsApp 4.1(a) como restricciones del PRD |
| Vacío 3: quitar los reportes de pasajeros del MVP y dejar un solo moat | Costo por consulta y metas numéricas: se miden en la semana 0 (líneas 94 y 99 a 104) |
| Vacío 5: fecha de la encuesta (dos minutos de trabajo) | Vacío 6: precisión de la cifra de espera |
| | Ejecutar `auditor-evidencia`, como pide el propio PVB (línea 140) |

## 4. Evaluación por sección de la plantilla PVB

| # | Sección (programa-30x.md, sec. 4) | Estado | Evidencia | Corrección mínima |
|---|---|---|---|---|
| 1 | Problema y Durability Score | **Parcial** | `vision.md` §1, líneas 24 a 39. Problema cuantificado con n y pregunta; sesgo declarado (línea 30); durabilidad 3/5 con argumentos a favor y en contra (V P2, C 2.4). Falta la fecha de la encuesta (vacío 5). La línea 33 se apoya en `02` §7, que es un borrador propio y no evidencia. | Fecha de la encuesta; precisar la cifra RPP (vacío 6). |
| 2 | Segmento y veto | **Parcial** | §2. El segmento es específico (estación, servicio, franja y sentido; línea 43) y el veto (ATU y Meta) tiene fuente (líneas 52 y 53). Pero la justificación de la línea 46 no tiene respaldo en G, y el segmento no tiene frecuencia oficial (vacío 1). El desajuste con la muestra está declarado como supuesto (línea 49 y supuesto 9). | Ver el vacío 1. |
| 3 | Moat primario (uno solo) | **Parcial** | §3. Declara uno solo, Data, y explica por qué no Trust (línea 59). Contradice C riesgo 9 e introduce la "relación con la ATU" (líneas 59 y 111). | Ver el vacío 3. |
| 4 | Arena | **Cumple** | §4, línea 65. Enhancer, descartando Disruptor con V P2. | No requiere. |
| 5 | UX paradigm | **Cumple** | §5, líneas 69 a 73. Assistant; descarta Agent; dice dónde está la IA; el cálculo va en código. | Coordinar con el vacío 2 ("conviene"). |
| 6 | AI Decision Triangle | **Cumple** | §6, líneas 77 a 83. Optimiza solo Cost, con trade-offs explícitos. La meta de 10 s está marcada como "sin medir". | No requiere. |
| 7 | Modelo económico | **Parcial** | §7. Pagador declarado (nadie en el MVP; hipótesis B2G), fórmula del costo (línea 91) y escala a 10x con inferencia marcada (línea 95, C 2.5). Sin montos: la tarifa en PEN no se pudo leer (C 4). Sin revenue ni margen, coherente con un proyecto académico. | Aceptar como supuesto: el costo se mide en la semana 0 (supuesto 7). Opcional: fijar un techo de costo por consulta. |
| 8 | Métricas de usuario y de IA | **Parcial** | §8. Hay métricas de usuario y de IA y una barrera explícita (0 %). Todas las metas están "por fijar"; la métrica principal se contradice (vacío 4); la barrera es ambigua (vacío 2). Descarta bien las metas PUCP (línea 106, V §3). | Vacíos 2 y 4. |
| 9 | Riesgos (las 3 preguntas) | **Cumple** | §9, líneas 110 a 122. Las tres preguntas con evidencia (C 2.3, 2.4 y 2.2; G), mitigaciones verificables y el riesgo de fondo (flota) con fuente (P10; C riesgo 3). | Agregar el riesgo legal (vacío 7), cuando corresponda. |

Exigencias específicas del encargo:
- **Especificidad del segmento:** cumple en la forma, falla en el dato (vacío 1).
- **Cuantificación del problema:** cumple con n y fuente; parcial por la fecha que falta.
- **Un solo moat:** parcial (vacío 3).
- **Riesgos con evidencia:** cumple.

## 5. Las tres lentes de `evaluate-spec`, aplicadas al PVB

El PVB no es una spec de implementación. La lente TDD y buena parte de la de diseño se marcan N/A en esta etapa, pero se registran para que el PRD las cubra.

### Producto

| Criterio | Estado | Evidencia | Corrección mínima |
|---|---|---|---|
| P1 (*) Problema y usuario | Cumple | §1 y §2, líneas 24 a 49 | No requiere (los detalles están en los vacíos 5 y 6). |
| P2 (*) Alcance | Parcial | §0, línea 13: tres capacidades (opera, frecuencia, conviene), dos de ellas sin definir | Vacío 2. |
| P3 (*) Fuera de alcance | Parcial | `vision.md` no tiene una sección "Nunca" ni "Fuera de alcance". Solo se infiere de la línea 13 ("nunca inventa una hora") y de `CLAUDE.md`, sección Producto (pantallas, hardware, panel ATU, app nativa) | Aceptable en un PVB; el PRD debe tener la sección "Nunca". Agregar ya "reportes colaborativos" (vacío 3). |
| P4 (*) Reglas de negocio | Parcial | Hay reglas implícitas: nunca hora sin dato en vivo (línea 13), caducidad de 7 días (línea 119), solo paradas verificadas (línea 120), etiqueta de certeza (línea 118). No tienen identificador y una choca con la línea 104 | Numerarlas en el PRD (BR-…); resolver el choque con la línea 104 antes. |
| P5 Criterio de éxito | Parcial | §8, metas "por fijar" | Supuesto: se fijan con la línea base. |
| P6 Decisiones pendientes | Cumple | Tabla de supuestos (líneas 126 a 136) y las 3 preguntas para el PRD (líneas 141 a 144) | Agregar la decisión de la fuente de frecuencia (vacío 1). |

### TDD

| Criterio | Estado | Evidencia |
|---|---|---|
| T1 (*) Aceptación observable | Parcial | Solo la barrera del 0 % (línea 104) es observable; el resto se resuelve en el PRD |
| T2 (*) Casos de prueba | N/A en el PVB | Debe existir en el PRD: por ejemplo, la consulta fuera de la ventana, una ruta que no para en Naranjal o un dato con más de 7 días |
| T3 Runner y comando | N/A | No hay código de producto; no se encontró una declaración |
| T4 Declaración TDD | N/A | El equipo no declaró TDD; no se impone |

### Diseño

| Criterio | Estado | Evidencia |
|---|---|---|
| D1 (*) Arquitectura | Parcial (suficiente para un PVB) | §5, línea 72: WhatsApp, extracción con un modelo chico, consulta determinista sobre el GTFS y redacción |
| D2 Contratos | N/A en el PVB | — |
| D3 design.md | N/A | Solo existe `docs/plantillas/design.md`; la interfaz es conversacional |
| D4 Restricciones | Parcial | Están la política de WhatsApp (líneas 53 y 133), menos de 10 s (línea 83) y la Cloud API (línea 133). Faltan la Ley 29733 y la ODbL (vacío 7) |

## 6. Coherencia entre artefactos

1. **`CLAUDE.md` está desactualizado respecto de la promesa confirmada.** Su primera línea dice que MetroNow le dice al pasajero "**cuándo llega** su bus". `vision.md` (línea 15 y siguientes) descarta "cuándo llega". Un agente que lea primero `CLAUDE.md` va a planear la promesa equivocada. Hay que actualizar esa línea (no lo hace este revisor).
2. **`02-sintesis-investigacion-pucp.md` §7 es un borrador de PVB superado.** Dice Trust, Speed y durabilidad 4/5; `vision.md` dice Data, Cost y 3/5, con justificación. Conviene marcar §7 como "superado por `vision.md`" para que el PRD no lo use.
3. **El moat contra la crítica:** los "registros de pasajeros" de la línea 57 chocan con C riesgo 9 (vacío 3).
4. **El estado del proceso es coherente:** la línea 3 declara que falta la auditoría de evidencia y la evaluación; `docs/evaluaciones/` está vacío. `auditor-evidencia` sigue pendiente.
5. **Dependencias por verificar** (todas ya están en la tabla de supuestos, lo cual es correcto):
   - Si Moovit o Google muestran llegadas en vivo del Metropolitano (supuesto 3; V P2 y C 2.2 se contradicen).
   - La cobertura del GPS de la ATU (supuesto 5; 10 116 contra ~440).
   - Los montos de WhatsApp en PEN (supuesto 7).
   - Que el bot cumpla los términos de Meta (supuesto 6).
   - **Falta una:** la vigencia de la programación de alimentadores (vence el 13-dic, `04` línea 73), si el PRD decide usarla.
6. **Rutas:** la línea 6 cita `deep-research/01-validacion.md` sin el prefijo `docs/investigacion/`. Es ambigua, pero no apunta fuera del repo. No hay referencias a `data/crudo/`.

## 7. Los tres vacíos más graves (impacto en el PRD)

1. **La frecuencia del segmento no es oficial y la promesa dice que sí** (§0, línea 13; §2, línea 46 frente a G línea 7 y `04` línea 73). *Corrección mínima:* separar en §0 lo oficial (ventana y servicios) de lo heredado (intervalo de los expresos), quitar el argumento de los "alimentadores del norte" y listar la fuente de la frecuencia de los expresos como decisión pendiente n.º 1 del PRD.
2. **Los términos centrales de la promesa no están definidos y la barrera es ambigua** (líneas 13, 104 y 118). *Corrección mínima:* glosario de 4 términos ("operando", "rango", "conviene", "tiempo estimado") y reescribir la línea 104 de forma coherente.
3. **El moat incluye reportes de pasajeros que la crítica excluye del MVP y deja entrar un segundo activo** (líneas 57, 59 y 111 frente a C riesgo 9). *Corrección mínima:* sacar los reportes del MVP, dejar la relación con la ATU como habilitador del histórico y fijar la meta de "100 llegadas medidas" como supuesto.

## 8. Supuestos propuestos para los parciales (pendientes de aprobación)

| # | Supuesto propuesto | Cierra |
|---|---|---|
| S1 | Mientras no haya medición propia, el intervalo de los expresos se muestra como "referencial, no oficial", con su fuente (GTFS anterior) y la fecha de lectura | Vacío 1 (si el PRD elige la opción i) |
| S2 | "Operando" significa "dentro de la ventana oficial publicada por la ATU en el portal QR, leída hace 7 días o menos" | Vacío 2 |
| S3 | Ningún número en minutos se muestra sin indicar su fuente, su n y su fecha; si no la hay, el bot dice "sin dato" | Vacío 2 y línea 104 |
| S4 | El MVP no recibe reportes de pasajeros; el histórico sale solo del conteo en estación y de pedidos de información a la ATU | Vacío 3 |
| S5 | Las metas numéricas de la §8 y el costo por consulta se fijan al cerrar la semana 0, y se registran en el PRD | Secciones 7 y 8 |
| S6 | La métrica de decisión se mide con observación en andén (al menos 3 decisiones distintas documentadas, C riesgo 3), no con autorreporte | Vacío 4 |
