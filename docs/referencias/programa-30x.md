# Extracción del material · AI for Developers (30X)

Lectura completa de los archivos de la carpeta `Poryecto-30x`, al 8-dic-2026. Sirve como base para elegir y diseñar la solución propia del programa.

## 1. Inventario leído

| Archivo | Qué es |
|---|---|
| `...AFD-E01-Introduccion.pdf` | Guía de la Estación 1: la tarea, los templates PVB e ISB, un ejemplo resuelto y el banco de 4 productos |
| `...product-vision-board.pdf` | Template del Product Vision Board (impresión del .md del Hub) |
| `...internal-solution-brief.md` | Template del Internal Solution Brief (para un problema interno de una empresa) |
| `...261112_deck_E1_cambio_industria.pdf` | Deck de la E1 (Tatiana León, KAMAI): "El código ya no es el cuello de botella" |
| `...Pitch-Demo-Day-AI-for-Developers.pdf` | Clase de pitch para el Demo Day (Daniel Tovar) |
| `...AFD-Comparativo-Project-Management.pdf` | Comparativo de 8 herramientas de backlog para trabajar con agentes |
| `...AFD-N1/N2/E1-Lo-que-dejo-el-chat.pdf` | Resúmenes del chat de cada sesión: enlaces, tips y preguntas |
| `...AFD-Taller-Instalar-Claude-Code.pdf` | Cómo instalar Claude Code |
| `Slides de la sesión (HTML) (1).htm` | N1 · Fundamentos de IA (45 láminas) |
| `Slides de la sesión (HTML).htm` | N2 · Claude Code, Skills y MCP (45 láminas) |
| `Slides de la nivelación (HTML).htm` (×3, idénticos) | Nivelación E3 · Tu harness funcionando |
| `Slides de la estación (HTML).htm` (×2, idénticos) | E4 · Diseñar el QUÉ (DDD + BDD) |
| `AI for Developers · T2 · Tu primer skill.html` | Taller 2 · Un skill que trabaja en tu repo |
| `taller-t1/` y `taller-t1-main/` (idénticos) | Repo de inicio del Taller T1: quiz web + validador + servidor local |
| `BAO 2.pdf`, `BAO DENUNCIADO.pdf`, `BAO DISPOSICION 6...pdf` | Documentos fiscales escaneados de un caso penal real (ver sección 8) |
| `AFD Guia del programa.pdf` | Cómo funciona el programa: income y outcome de cada estación (ver sección 10) |
| `AFD Lectura Playbook builder AI native.pdf` | Lectura base 1: cómo construir producto con IA (ver sección 11) |
| `AFD Lectura Panorama agentes de codigo.pdf` | Lectura base 2: estado del arte a nov-2026 (ver sección 11) |
| `AFD Caja de herramientas.pdf` + carpeta | 2 plantillas (`spec-minima.md`, `design.md`), 7 skills en .zip y 2 lecturas (`meta-arnes.pdf`, `principio-piramide.pdf`) (ver sección 12) |

**Estado de acceso a cada fuente**

- **PDF con texto:** leídos completos.
- **PDF escaneados (BAO):** leídos completos como imagen (28 páginas).
- **HTML de slides:** se leyó todo el texto (láminas, notas del presentador, FAQ y enlaces). Las páginas se guardaron sin sus scripts, estilos ni imágenes (`./n1/demos/*.js`, `deck.css`, `engine.js`), así que al abrirlas en el navegador **no se ven las demos interactivas** (44 en N2, 33 en N1) ni los diagramas. El contenido conceptual está completo en el texto.
- **Enlaces externos:** el repo público `github.com/30x-llc/taller-t1` sí se pudo leer, incluidas sus ramas y archivos. La guía del Taller T1 (storage.googleapis.com) devuelve **403**: hay que abrirla desde el Hub con tu sesión. Todo lo que vive en `hub.30x.com` (grabaciones, material de la E2, E3, E5 a E11) requiere login y no está en esta carpeta.
- **Skills en .zip:** se leyeron el frontmatter y la estructura de las 7, y completa la rúbrica de `evaluate-spec`.

## 2. El programa en una página

- **Duración:** 6 semanas de construcción, 12 estaciones, cierre en el **Demo Day** ante founders de la red 30X.
- **Dos tracks:** Producto (qué construir, para quién y cómo sabes que funciona) e Ingeniería (el sistema que lo construye, despliega y opera).
- **Ciclo (AI-augmented Development Life Cycle):** Descubrimiento (E1-E2) → Especificación (E4) → Diseño (E5) → Implementación (E6-E7) → QA (E8) → Despliegue y operación (T3, E9-E11). La IA participa en todo; el humano aprueba cada etapa.
- **Proyecto:** individual o en equipo. La propiedad intelectual es tuya; en los puntos de control solo muestras el avance.
- **Tres caminos:** idea propia (→ PVB), problema interno de tu empresa (→ ISB) o un producto del banco (→ PVB).

### Calendario y entregables

| Fecha | Sesión | Entregable en el repo |
|---|---|---|
| mar 10 nov | N1 · Fundamentos de IA | — |
| mié 11 nov | N2 · Claude Code, Skills y MCP | Análisis adversarial de una skill tuya |
| jue 12 nov | E1 · Introducción y demostración | **PVB o ISB** + 2 deep research (validación y crítica) en Markdown |
| sáb 14 nov | Taller T1 · Claude Code | Quiz: CLAUDE.md, skill, MCP y hook |
| mar 17 nov | E2 · PRD | `docs/prd.md` (co-creado con un prompt de entrevista) |
| mié 18 nov | E3 · Repo y harness | `CLAUDE.md`, `.claude/settings.json`, `.mcp.json`, una skill (tag `etapa-02-harness`) |
| jue 19 nov | E4 · Diseñar el QUÉ | `docs/spec/`: glosario, contextos, escenarios Gherkin (tag `etapa-03-spec`) |
| sáb 21 nov | T2 · Tu primer skill · **PC2** | Skill en `.claude/skills/` + `PRUEBAS.md`; PRD y spec revisados |
| mar 24 nov | E5 · Diseñar el CÓMO | ADR y plan (`docs/decisiones-pendientes.md` → primer ADR) |
| sáb 28 nov | T3 · **PC3** | URL pública |
| E6 · Del spec al harness | Spec mínima evaluada (nota A o B) + plan de tareas + `design.md` | `evaluate-spec`, `create-implementation-plan` |
| E7 · Del backlog al merge | Primera tarea de la rebanada mergeada | `implementar-spec` (TDD) |
| E8 · Calidad | Un flujo E2E y un test de API | `qa-testing`, `focused-testing` |
| E9 · Despliegue | La rebanada corriendo fuera de tu máquina | `iac` (Terraform) |
| E10 · Seguridad | Secretos y dependencias revisados | — |
| E11 · Observabilidad y pitch | Dashboard + video de 3 min | `observabilidad` (OpenTelemetry) |
| final | **Demo Day** | Pitch en vivo ante el jurado |

## 3. El producto de referencia: "Atiende"

El curso construye en paralelo **Atiende**, una contestadora automática para *Ruedas del Parque* (taller de bicicletas ficticio) por chat web, correo, WhatsApp y voz. Sirve de molde para tu repo. Cada etapa queda en una etiqueta de git:

`00 Visión · 01 PRD · 02 Harness · 03 Spec · 04 Skills · 05 ADR y plan · 06 Responde en chat · 07 Correo · 08 WhatsApp y URL · 09 Voz · 10 Calidad · 11 IaC · 12 Seguridad y métricas · v1.0 Demo Day`

Estructura que tu repo debe imitar:

```
mi-producto/
├── CLAUDE.md                 # < 30 líneas: Producto (→ docs/prd.md), Stack, Comandos, Convenciones
├── .claude/
│   ├── settings.json         # permisos allow / ask / deny (bloquear .env)
│   └── skills/
│       ├── revisar-contra-prd/SKILL.md
│       └── <tu-skill>/SKILL.md + PRUEBAS.md
├── .mcp.json                 # un MCP a nivel de proyecto (Linear o Playwright)
├── .env.example · .gitignore # .env.local nunca se sube
└── docs/
    ├── vision.md             # PVB o ISB
    ├── prd.md                # con columnas tipo V1 / Después / Nunca
    ├── decisiones-pendientes.md
    └── spec/
        ├── glosario.md       # ≥ 10 términos del lenguaje ubicuo
        ├── contextos.md      # 2-4 contextos delimitados
        └── escenarios/*.feature  # ≥ 5 escenarios, cada uno con # CU-XX
```

## 4. Marcos de producto que te van a evaluar

### Product Vision Board (producto propio o banco)
1. **Problema** y *Durability Score (1-5)*: ¿sobrevive a 2-3 generaciones de modelos? Sí, si es de **workflow/integración**, no de *output* (generar o resumir se commoditiza).
2. **Segmento** específico + quién tiene el **veto de confianza** (compliance, CFO, regulador, CISO, jefe).
3. **Moat primario** (uno solo): Data, Distribution o Trust.
4. **Arena:** Pioneer (AI-native), Disruptor (10x un workflow) o Enhancer.
5. **UX paradigm:** Assistant, Agent, Autonomous o Embedded.
6. **AI Decision Triangle:** optimizas Cost, Capability o Speed (no las tres).
7. **Modelo económico:** pricing, costo y revenue por usuario, margen, escala a 10x.
8. **Métricas** de usuario y métricas de IA.
9. **Riesgos:** commoditización en 12 meses, replicable en 6 semanas, cómo se rompe la confianza a escala.

### Internal Solution Brief (problema de tu empresa)
Problema cuantificado ("toma 5 días y 3 errores por semana", no "es lento") · Sponsor, usuarios y quién bloquea · Estado actual (qué no tocar, qué no funciona) · Estado futuro · 2-3 métricas con valor actual y target · Restricciones técnicas, de datos, organizacionales y de compliance · Capacidad de IA y por qué IA y no automatización clásica · Arquitectura · Riesgos y dependencias · **En alcance / fuera de alcance** del MVP de 6 semanas.

### Reglas que se repiten en todo el material
- **Dos deep research en direcciones opuestas:** validación y crítica. El de crítica es el que más sirve.
- **Rule of One:** el MVP automatiza un solo flujo de punta a punta.
- **Empieza por el dolor, no por la tecnología** (Abridge frente a Babylon). "Quien tiene el problema construye la mejor solución" (Paul Graham).
- Elige el dominio donde puedas **hablar con usuarios reales** durante las 6 semanas.

## 5. Banco de productos (si no traes idea propia)

| # | Producto | Núcleo técnico | Guardrails clave |
|---|---|---|---|
| 1 | Agente de compras en WhatsApp | WhatsApp Flows + chat + link de pago + webhook | Confirm-Before-Pay; solo bot comercial (política de Meta 2026) |
| 2 | Teaching Assistant 24/7 | RAG estricto con citas, modo socrático, quizzes | "Si no está en el material, no respondo" |
| 3 | Procesamiento de documentos y pagos (LegalTech/FinOps) | OCR + extracción + validación contra reglas (RAG) + pago | Verificación determinista; HITL en montos grandes; umbral de confianza → escala a humano |
| 4 | Escrow autónomo entre agentes | Smart contract + x402 + LLM evaluador | Límites de gasto, reembolso automático, KYA |

## 6. Conceptos técnicos (N1, N2, E3, E4, T1, T2)

**Fundamentos (N1).** Un LLM predice el siguiente token. Sabe lo que guardan sus **parámetros** (hasta la fecha de corte) y lo que le pones en el **contexto**. No guarda estado: cada turno reenvía todo, y por eso rinde peor en sesiones largas (una sesión por tarea; `/compact`, `/clear`). Hay tres formas de darle conocimiento: prompt, **RAG** y fine-tuning. Se prueban en ese orden.

**RAG falla en** fragmentos cortados, en "cercano no es relevante", en códigos exactos (usa búsqueda híbrida con BM25) y en conteos (usa SQL). Mídelo con 30 a 50 preguntas reales y exige un "no lo sé".

**Agente = LLM + loop + herramientas + criterio de parada. Harness** = lo que rodea al modelo: contexto, herramientas, permisos, memoria, hooks y tests. "El modelo es el motor; el arnés es lo que tú construyes."

**Qué pieza usar:**

| Necesidad | Pieza |
|---|---|
| Dato que toda sesión necesita (tests, glosario, ruta del PRD) | `CLAUDE.md` (< 200 líneas; idealmente < 30) |
| Procedimiento que se usa a veces | **Skill** (solo pesa la `description` hasta que se usa) |
| Regla que se cumple siempre ("nunca leas .env", "nunca borres") | **Permiso `deny`** o **hook** (0 tokens; lo aplica el harness) |
| Acción en otro sistema sin CLI (Linear, Notion) | **MCP** (empieza con la CLI si existe; el MCP cuesta contexto) |
| Tarea pesada aislada (300 logs) | Subagente |
| Misma configuración en varios repos | Plugin |

**Skills (T2).** La `description` decide si se activa: qué hace, cuándo usarla y las palabras que diría el usuario. Pruébala con `PRUEBAS.md`: 3 prompts que deben activarla, 2 que no y un caso borde, cada uno en sesión nueva, antes y después de cada cambio.

**Spec (E4).** DDD estratégico: lenguaje ubicuo, subdominios (núcleo / soporte / genérico: lo genérico se conecta, no se programa) y contextos delimitados. BDD: escenarios **Dado / Cuando / Entonces** que describen comportamiento, no pantallas; el "Entonces" tiene que poder verificarse. La seguridad también se escribe como escenario (prompt injection).

**Seguridad.** Tríada letal: datos privados + contenido no confiable + salida al exterior. Si tu agente lee documentos de terceros, trátalos como datos, no como órdenes. Instala skills o MCP solo de dueños confiables.

**Taller T1 (código de ejemplo).** Quiz web sin frameworks; `validar-preguntas.mjs` funciona también como hook `PostToolUse` (sale con 2 y escribe en stderr para que Claude corrija); servidor local en `127.0.0.1:8765` para Playwright. Es el patrón "el sistema evita el error".

## 7. El pitch del Demo Day (3 minutos)

- **Fórmula de valor (Hormozi):** (resultado soñado × probabilidad) ÷ (tiempo de espera × esfuerzo).
- **Pirámide de Minto:** la respuesta primero, después 3 razones (duele / funciona / es fácil), después las pruebas.
- **7 pasos con reloj:** gancho 20 s · promesa 15 s · demo 70 s · rápido y fácil 15 s · por qué creerte 20 s · negocio 25 s · pedido 15 s.
- Vende el **resultado**, no el vehículo; el stack cabe en una frase. Demo: una sola rebanada, desde el momento del valor, con una versión grabada y **mostrando cuándo el modelo duda**.
- Títulos de acción con número. Ante preguntas de riesgo, responde con lo que ganas, no defendiéndote.

## 8. Los documentos "BAO" (caso penal escaneado)

Son 3 PDF escaneados, **sin capa de texto**, del Ministerio Público (Distrito Fiscal de Lima Norte), caso por lesiones graves:

- **Disposición Fiscal Superior (9-set-2026, 13 págs.):** declara fundado en parte el requerimiento de elevación de actuados del denunciante. Confirma el archivo respecto de un investigado, anula en parte el archivo respecto del otro y ordena formalizar la investigación preparatoria.
- **Disposición N.° 06 (9-oct-2026, 13 págs.):** formaliza y continúa la investigación preparatoria. Contiene la identificación de las partes, la imputación, el tipo penal (art. 121 CP), los elementos de convicción, testimoniales programadas para el 9-nov-2026, un oficio a Medicina Legal con plazo de 72 h, el pedido de comparecencia simple y la mención a la terminación anticipada.
- **Providencia N.° 15 (9-oct-2026, 2 págs.):** da cuenta de lo resuelto por la Superior y pone el caso a despacho para formalizar.

Lectura completa: la Disposición Superior analiza 8 testimoniales con versiones **contradictorias** (algunos testigos ubican al denunciante como quien inició la pelea) y separa la conducta de cada investigado. La Disposición N.° 06 lista 27 elementos de convicción con fecha y foja, y fija un **plazo de investigación de 120 días** desde el 9-oct-2026, más diligencias con hora exacta (5 declaraciones ampliatorias el 9-nov-2026 y un oficio a Medicina Legal con plazo de 72 h). El caso, por sí solo, ya tiene más de 400 fojas.

Qué muestran como materia prima de una solución: documentos **escaneados** (hace falta OCR), **lenguaje jurídico denso**, **plazos y diligencias con fecha** escondidos en el texto, referencias a fojas (fs.) y una **línea de tiempo** que la persona afectada tiene que reconstruir a mano. Encaja con el producto 3 del banco (procesamiento de documentos), adaptado a LegalTech.

**Cuidado:** contienen datos personales sensibles de terceros (DNI, domicilios, teléfonos, correos). Si se usan para construir o probar, hay que anonimizarlos antes de enviarlos a un modelo o subirlos a un repo.

## 10. Guía del programa: la meta y el recorrido

**Meta:** llegar al Demo Day con **una rebanada funcionando de punta a punta**: un solo flujo que un usuario completa de principio a fin, especificado, implementado con agentes, probado, desplegado y observable. "Chica y funcionando vale más que grande y a medias."

- No hay repo de la cohorte que clonar: **tu producto vive en tu propio repo** y el Hub es la caja de herramientas.
- Cada sesión termina con algo verificable: un PR, un test, un deploy o un dashboard.
- El outcome de cada estación es el income de la siguiente: idea → PVB/ISB → PRD → entorno agéntico → requisitos e historias → ADRs → spec evaluada y plan → primera tarea mergeada → E2E y test de API → deploy → seguridad → dashboard y video → pitch.

## 11. Las dos lecturas de base

**Playbook del builder AI-native** ("vibe engineering, no vibe coding"):
- La IA es un **flujo con un resultado medible**, no una feature. Define el trabajo por hacer, el momento wow y cómo se mide.
- Decide en la spec qué **no** hace el modelo: qué pide confirmación humana, qué corre solo y qué es solo sugerencia.
- Arquitectura mínima en 7 capas: UX, orquestación, contexto, modelo, tools, evals y observabilidad, seguridad.
- **Software grueso, modelo delgado:** todo lo determinista va en código; el modelo, solo para lenguaje y ambigüedad.
- Loop: plan → actuar → verificar → corregir. **Sin un oráculo (tests, checks, rúbrica) no hay loop.**
- Evals: un set de 20 a 100 casos que corre en CI con cada cambio de prompt o modelo. Mide plan, elección de tool, argumentos, grounding y salida.
- Checklist de MVP serio: métrica definida · lógica en código · prompt con ejemplos · tools con schema · evals en CI · trazas, costo y latencia · fallbacks.

**Panorama de los agentes de código:** el trabajo escaso es **especificar, restringir y verificar**. Arnés en 3 capas: antes de generar (reglas, linters), mientras ejecuta (errores que dicen cómo corregir) y antes del merge (puertas de CI). Dato útil para el producto: si Claude rechaza una solicitud, la API devuelve HTTP 200 con `stop_reason: "refusal"`, y tu código tiene que revisarlo. En seguridad, ojo con los paquetes alucinados (verifica que cada dependencia exista).

## 12. Caja de herramientas

| Pieza | Para qué | Cuándo |
|---|---|---|
| `spec-minima.md` | La rebanada en una página: problema, **un** usuario, flujo de 3 a 7 pasos, **exactamente 3** criterios de aceptación testeables, qué queda fuera, decisiones técnicas | E6 |
| `design.md` | Tokens visuales en el frontmatter + principios, componentes, estados (carga, vacío, error, éxito), arquitectura y contratos, decisiones, qué no hacer | E6 |
| `evaluate-spec` | Puntúa la spec de A a D con 3 lentes (producto P1-P6, TDD T1-T4, diseño D1-D4) y escribe `docs/spec-review.md`. Solo A o B pasa a planificar | E6 |
| `create-implementation-plan` | Genera `docs/tasks/task-package.yaml` y tareas listas para issues (en inglés; se le puede pedir el plan en español) | E6 |
| `implementar-spec` | `/implementar-spec <spec> <tests\|ninguno> <modelo>`: detecta el stack, genera estándares, divide en tareas trazadas a los criterios y, tras tu aprobación, implementa con TDD | E7 |
| `qa-testing` / `focused-testing` | Pirámide de pruebas, Playwright con Page Objects, BDD y evaluación de agentes (Persona + Juez) / la prueba más barata que cubre el caso (stack JS/TS) | E8 |
| `iac` | Terraform: módulos, tags, seguridad, LocalStack y AWS | E9 |
| `observabilidad` | OpenTelemetry: spans y métricas del LLM, logs con trace_id, dashboards de Grafana como código | E11 |
| `meta-arnes.pdf` | Un arnés que reparte tareas a otros (Claude Code lanzando a Codex). Primero el ciclo completo con uno solo | — |
| `principio-piramide.pdf` | Conclusión primero, SCQA, grupos MECE. Se usa en la spec, los PR, los prompts y el pitch | Siempre |

Instalación: descomprimir y copiar la carpeta en `.claude/skills/` del repo. Las skills de E8 a E11 vienen escritas para los repos de ejemplo: hay que ajustar rutas y nombres.

**Taller T1 (repo público, ramas):** `main` → `tras-paso-1` (quiz: `index.html` + `app.js`) → `tras-paso-2` (skill `.claude/skills/crear-pregunta/`) → `tras-paso-4` (hook `PostToolUse` con matcher `Edit|Write` que corre `node herramientas/validar-preguntas.mjs`). Es el patrón completo en pequeño: contexto (`CLAUDE.md`), procedimiento (skill), control (hook) y verificación en el navegador (MCP de Playwright).

## 13. Lo que falta decidir para armar la solución

1. **Camino:** idea propia (PVB), problema de tu organización (ISB) o banco de productos.
2. **Usuario real** con quien validar durante las 6 semanas.
3. **El flujo único** del MVP (Rule of One) y qué queda fuera.
4. Los 2 deep research: validación y crítica.
