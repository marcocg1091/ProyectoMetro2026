# Mapa de agentes y skills · MetroNow

## Qué pieza usar (regla del curso, N2 y T2)

| Pieza | Cuándo | Dónde |
|---|---|---|
| **Agente** (subagente) | Trabajo que necesita su propio contexto: investigar en paralelo o evaluar con independencia ("el que implementa no es el que aprueba") | `.claude/agents/` |
| **Skill** | Procedimiento que se repite con los mismos pasos. Lo usan tú y los agentes | `.claude/skills/<nombre>/SKILL.md` + `PRUEBAS.md` |
| **CLAUDE.md** | Lo que toda sesión necesita saber | raíz |
| **Permiso o hook** | Regla que se cumple siempre (no leer datos crudos, no editar fuentes) | `.claude/settings.json` |

Regla: un agente **orquesta y decide**; un skill **dice cómo** hacer un paso. Varios agentes reutilizan el mismo skill.

## Fase 1 · Descubrimiento (E1-E2) · creada

| Agente | Rol | Skills que usa | Entrega en |
|---|---|---|---|
| `investigador-ux` | Sintetiza la encuesta, las entrevistas y la observación: hallazgos, mapa de empatía, journey actual | `analizar-encuesta`, `mapear-journey` | `docs/investigacion/` |
| `investigador-validacion` | Deep research a favor: casos (Santiago, Bogotá, CDMX), datos abiertos GTFS en Lima, tecnologías | `deep-research` (modo validación) | `docs/investigacion/deep-research/` |
| `investigador-critico` | Deep research en contra: por qué fracasan estas soluciones, riesgos, competencia, dependencia de la ATU | `deep-research` (modo crítica) | `docs/investigacion/deep-research/` |
| `auditor-evidencia` | Revisa que cada cifra tenga fuente, n y cálculo correcto. No escribe producto, solo audita | `verificar-cifras` | `docs/evaluaciones/` |
| `service-designer` | Actores, blueprint futuro, zonas de la IA (sola, con confirmación, solo sugiere), Product Vision Board | `mapear-journey`, `llenar-pvb` | `docs/diseno/`, `docs/producto/vision.md` |
| `product-manager` | Del PVB al PRD (V1, Después, Nunca), historias de usuario y recorte de la rebanada | `revisar-contra-prd` | `docs/producto/prd.md` |

## Fase 2 · Definición (E4-E6) · el evaluador está creado; el resto, al llegar

| Agente | Rol | Skills | Estado |
|---|---|---|---|
| `evaluador-spec` | Juez independiente: nota de A a D para el PVB, el PRD o la spec. Nunca corrige, solo evalúa | `evaluate-spec` (Caja) | **Creado** |
| `analista-dominio` | Glosario (DDD), contextos delimitados, escenarios Gherkin | `caso-a-escenarios` (T2) | E4 |
| `arquitecto` | ADRs, `design.md`, contratos y elección de stack | `crear-adr` | E5 |

## Fase 3 · Construcción (E6-E11) · se crean cuando el stack esté decidido

| Agente | Rol | Skills (Caja 30X) |
|---|---|---|
| `planificador` | Spec mínima → tareas con dependencias | `create-implementation-plan` (**ya instalado**) |
| `implementador` | Tarea por tarea con TDD | `implementar-spec` |
| `qa` | E2E, API y evals del bot (Persona + Juez) | `qa-testing`, `focused-testing` |
| `revisor-seguridad` | Prompt injection, Ley 29733, secretos y dependencias | — (escenarios de seguridad en `docs/spec`) |
| `devops` | Despliegue e IaC, observabilidad y dashboard | `iac`, `observabilidad` |
| `coach-pitch` | Pitch de 3 min en 7 pasos con la pirámide de Minto | `pitch-piramide` (por crear) |

## Skills · estado

| Skill | Origen | Fase | Estado |
|---|---|---|---|
| `deep-research` | Propio | 1 | Creado |
| `analizar-encuesta` | Propio | 1 | Creado |
| `verificar-cifras` | Propio | 1 | Creado |
| `mapear-journey` | Propio | 1 | Creado |
| `llenar-pvb` | Propio (plantilla 30X) | 1 | Creado |
| `revisar-contra-prd` | Nivelación E3 | 1-3 | Creado |
| `evaluate-spec` | Caja 30X | 2 | Instalado |
| `create-implementation-plan` | Caja 30X | 3 | Instalado |
| `caso-a-escenarios` | T2 | 2 | Por crear en E4 |
| `crear-adr` | E5 | 2 | Por crear en E5 |
| `implementar-spec`, `qa-testing`, `focused-testing`, `iac`, `observabilidad` | Caja 30X | 3 | Instalar al llegar y ajustar rutas al stack |

Cada skill propio lleva un `PRUEBAS.md` con 3 prompts que deben activarlo, 2 que no y un caso borde (método T2). Se corren en sesión nueva, antes y después de cada cambio.

## Flujo de la fase 1

```
investigador-ux ─┐
investigador-validacion ─┼─► auditor-evidencia ─► service-designer (PVB) ─► evaluador-spec ─► product-manager (PRD)
investigador-critico ─┘        (corrige cifras)                              (nota A-D)
```
