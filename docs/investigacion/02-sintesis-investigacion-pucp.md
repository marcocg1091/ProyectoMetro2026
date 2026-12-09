# Síntesis de la investigación previa · MetroNow (PUCP, 2025)

Fuentes leídas el 8-dic-2026 en `investigación/`:

| Archivo | Qué es | Lectura |
|---|---|---|
| `Aula 3_Grupo 4 - Informe 1_Fase1_Empatizar_Comprender (2).docx` | Informe de la fase Empatizar (set-2025): desafío, marco de políticas, árbol de problemas, mapa de empatía, hallazgos | Texto y tablas completos. Las 9 imágenes (gráficos, mapa de empatía) no se pudieron extraer; el mapa de empatía original está en Mural (requiere login) |
| `Grupo 04 - Aula 03 - BRIEF.docx` | Brief del proyecto (oct-2025): equipo, problemática, solución, objetivos, KPIs, cronograma de 24 meses, presupuesto | Texto y tablas completos. Las imágenes del prototipo no se extrajeron |
| `MetroNow - Marco Cuba.pdf` | Pitch al jurado (nov-2025), 9 láminas | Texto de las 9 láminas; vistas como imagen las láminas 4 (app), 5 (chatbot) y 8 (llamada a la acción). Las láminas 1-3, 6, 7 y 9 son imágenes pesadas; su texto sí se extrajo |

No hay archivo `.pptx` en la carpeta: el pitch está como PDF.

**Contexto:** proyecto grupal del Programa de Gobernabilidad e Innovación Pública (Escuela de Gobierno PUCP). Equipo de 6 personas; Marco Cuba era el líder de Producto, Datos e Integraciones.

## 1. El caso en una página

- **Problema público:** quienes usan el Metropolitano, los alimentadores y los corredores tienen viajes impredecibles y estresantes, sobre todo en hora punta. La causa es que no hay información clara y en tiempo real sobre frecuencias y llegadas, y los sistemas no están integrados.
- **Pregunta de diseño:** "¿Cómo podríamos transformar la experiencia de los usuarios del Metropolitano, de una llena de frustración e incertidumbre, a una fluida, segura y con información confiable en tiempo real?"
- **Solución propuesta:** MetroNow, una solución multicanal (app, pantallas en estación y chatbot de WhatsApp vía Evolution API). Entrega ETA, aforo, rutas y alertas, y le da a la ATU un panel con puntualidad, ocupación y desvíos.
- **Piloto propuesto:** 90 días en Naranjal, Estación Central y Matellini.
- **Plazo y costo:** cronograma de 24 meses, inversión semilla estimada en **USD 260 000**.
- **Stack declarado:** GTFS y GTFS-RT, GPS de flota, Supabase, APIs abiertas, ETA con modelos supervisados, aforo híbrido (telemetría, heurísticas y señales ciudadanas).
- **Metas:** −15 % de espera percibida, +10 a 30 % de uso del sistema formal, −20 % de quejas por falta de información, NPS ≥ +30, ETA con error medio ≤ 1,5 min en hora punta, disponibilidad ≥ 99,5 %.

## 2. Lo que está sólido (y se reutiliza)

1. **Un problema real con evidencia de campo:** 27 o 28 entrevistas en estaciones, tabuladas en la encuesta de Forms (ver `01-encuesta-usuarios-resumen.md`).
2. **Un árbol de problemas con 5 causas:**
   - C1 información y señalización deficientes.
   - C2 falta de capacidad en hora punta.
   - C3 comunicación ineficaz del personal.
   - C4 fallas en el pago y en la atención.
   - C5 falta de integración tecnológica.
   C1, C3 y C5 son atacables con software. C2 no (es flota), y el propio informe la marca como condición del entorno.
3. **Una métrica de negocio potente:** cerca de la mitad de los pasajeros se fue al transporte informal la última vez que el bus demoró.
4. **El actor que puede vetar o adoptar está claro:** la ATU. Tiene la competencia legal sobre el Sistema Integrado de Transporte, el recaudo y la integración de datos (Ley 30900, DS 005-2019-MTC, DS 010-2025-MTC).
5. **Un marco normativo habilitante:** Norma Técnica de Innovación Pública (RSGP 007-2025-PCM/SGP), Ley 29733 de protección de datos y RPE 130-2024-ATU/PE.
6. **Un prototipo navegable** de la app y del chatbot: la app muestra el paradero cercano, las próximas llegadas en minutos, la frecuencia y el aforo bajo, medio o alto; el chatbot responde "¿En cuánto llega el B con destino Matellini?".
7. **Un perfil de equipo creíble:** producto, datos e integración con experiencia en el sector público.

## 3. Lo que no cuadra con la evidencia (corregir antes de reutilizarlo)

Esto es lo que un jurado de founders o la skill `evaluate-spec` van a detectar primero.

| Afirmación en el Brief o el pitch | Lo que muestran los datos | Corrección propuesta |
|---|---|---|
| "**90 %** reporta frustración por falta de información" | En el Informe, el 90 % es otra cosa: "más del 90 % ha escuchado quejas" de otros. En la encuesta, la frustración como emoción predominante es 9 de 28 (**32 %**) y la resignación 13 de 28 (46 %) | Usar "75 % ve las pantallas poco o nada claras" (21 de 28) y "46 % siente resignación". Son datos reales y más fuertes |
| "**63 %** experimenta ansiedad" | El 63-64 % corresponde a "colas **sobrecargadas**" (18 de 28). La encuesta no preguntó por ansiedad | Reetiquetar: "64 % ve las colas sobrecargadas en hora punta y nadie las ve ordenadas" |
| "48 % se va al transporte informal" | 13 de 28 = 46 % (13 de 27 = 48 %) | Usar "casi 1 de cada 2" y dejar claro sobre cuántos se calcula |
| "**85 %** usaría una app simple y confiable" | Ninguna pregunta de la encuesta mide intención de uso | Quitarlo o medirlo de verdad, idealmente con comportamiento y no con intención |
| "Prototipo validado por **más de 50 personas**" | No hay registro de esa validación en los documentos | Documentar la prueba (guion, n, resultados) o quitarlo |
| "Los pagos dobles aumentan la presión económica" (causa C4) | Las respuestas visibles de la pregunta 23 dicen "no" | Mantenerlo como hipótesis hasta revisar el Excel completo |
| Usuarios directos "25-44 años" (Informe) y "25-60 años" (pitch) | La muestra es 61 % de 25-34 años y 71 % mujeres, y solo el 43 % usa el sistema cada semana | Unificar el segmento y declarar el sesgo de la muestra |
| Competencia: MetroNow es "Directo/Verificado" y Google Maps solo "estimado" | Depende de un dato que hoy **no está confirmado**: que la ATU u operadores publiquen GPS o GTFS-RT accesible | Marcarlo como **dependencia crítica por verificar** (ver sección 5) |

## 4. Brecha con lo que pide 30X

| 30X pide | MetroNow hoy | Implicancia |
|---|---|---|
| **Una rebanada** de punta a punta en 6 semanas (Rule of One) | 3 canales, 4 módulos, hardware, panel ATU y 24 meses | Hay que **recortar** a un solo flujo |
| Que la IA sea parte esencial del flujo | ML para ETA y un chatbot descrito como menú de opciones | Reformular dónde aporta la IA (ver sección 6) |
| Un usuario real para validar cada semana | Pasajeros: accesibles. ATU: no confirmada | Construir la rebanada que se valide **con pasajeros sin depender de la ATU** |
| Template PVB o ISB con durabilidad, moat, triángulo y economía | Un brief de política pública con ODS y presupuesto | Traducir al PVB (ver sección 7) |
| Pitch de 3 minutos: resultado con número, demo y un pedido concreto | Pitch de 9 láminas orientado a financiamiento (USD 260 000, BID y CAF) | Rehacer en 7 pasos; el pedido debe ser algo que se pueda dar esa noche |

## 5. Dependencias y riesgos críticos (para el deep research de crítica)

1. **Disponibilidad de datos en tiempo real.** Hay que confirmar si existe un feed GTFS estático y GTFS-RT público de la ATU o de los operadores, o un acceso a GPS. Sin eso, el ETA "verificado" no existe y la propuesta cae al nivel de Google Maps o Moovit. **Es la primera pregunta a resolver.**
2. **La ATU como veto de confianza:** convenios de datos, publicación oficial y riesgo de que la ATU haga o contrate su propia app.
3. **El problema puede ser de oferta, no de información:** si el bus no llega porque no hay flota (C2), informar mejor reduce la incertidumbre pero no la espera. La promesa tiene que ser "decidir mejor", no "esperar menos".
4. **Política de WhatsApp Business:** desde el 15-ene-2026 están prohibidos los asistentes de propósito general y se permiten bots orientados a un servicio. Un bot de llegadas de buses entra en lo permitido, pero hay que confirmar el texto vigente.
5. **Un ETA equivocado destruye la confianza más rápido que no dar ETA.** Hay que mostrar la confianza del dato y caer en la frecuencia programada cuando no hay señal.

## 6. Cómo se reencuadra para 30X (propuesta para discutir)

**La rebanada candidata:** un asistente de WhatsApp para una sola línea o troncal piloto, por ejemplo la Ruta B o la estación Central. Responde en lenguaje natural "¿en cuánto llega el bus X a mi estación?" y "¿me conviene esperar o tomar otra ruta?".

- Contesta con ETA y aforo cuando hay datos, y con la **frecuencia programada más un aviso explícito de confianza baja** cuando no los hay. **Nunca inventa** una llegada.
- **Dónde está la IA:** entender la consulta libre (estación, ruta, destino, errores de escritura, voz) y convertirla en una consulta determinista. El cálculo del ETA va en código, siguiendo la regla "software grueso, modelo delgado". La redacción de la respuesta en lenguaje claro y la decisión "espera o cambia" también la hace el modelo.
- **Por qué WhatsApp primero:** es el canal inclusivo que ya usa la población y no exige instalar nada. Además, el curso tiene el patrón listo: Atiende y la skill de Kapso para WhatsApp.
- **Fuente de datos para el MVP:** GTFS estático si existe y datos simulados o semilla para el tiempo real. Si se consigue un feed real, se enchufa.
- **Fuera de alcance:** pantallas, hardware, panel de la ATU, aforo por sensores, pagos y app nativa.

## 7. Borrador de respuestas al Product Vision Board (para validar)

> **Superado (9-dic-2026):** la versión vigente está en `docs/producto/vision.md` (moat Data, prioridad Cost, durabilidad 3 de 5, promesa sin hora de llegada).

| Sección | Borrador |
|---|---|
| Problema | En hora punta, los pasajeros deciden "a ciegas" si esperar o irse: el 75 % no entiende las pantallas y casi la mitad termina en transporte informal cuando el bus demora |
| Durabilidad | Alta (4/5): es un problema de **integración de datos y de canal**, no de generación de texto. Un modelo mejor no hace que llegue el dato del bus |
| Segmento | Trabajadores de 25 a 34 años que viajan en hora punta por una troncal; el piloto, una estación. Veto de confianza: la **ATU**, y en segundo lugar Meta (política de WhatsApp) |
| Moat primario | **Trust** (dato verificado más honestidad sobre la incertidumbre); a futuro, Data (histórico propio de llegadas reales frente a programadas) |
| Arena | Enhancer o Disruptor: mejora un servicio público existente |
| UX paradigm | **Assistant**: el pasajero decide y la IA informa y sugiere |
| Triángulo | **Speed** (respuesta en menos de 10 s, en la estación) con costo bajo por consulta; la capacidad se pone en la precisión del dato, no del modelo |
| Economía | B2G: piloto financiado por innovación pública (ATU, ProInnóvate, BID o CAF); después, SaaS de analítica para la autoridad. Por calcular: costo por conversación en WhatsApp más el modelo |
| Métricas | Usuario: % que se siente informado para decidir; consultas por usuario por semana. IA: % de consultas bien interpretadas; % de respuestas que **no inventan** cuando falta el dato (meta: 100 %) |
| Riesgos | Sin datos en tiempo real no hay diferencial · la ATU lo hace por su cuenta · una ETA equivocada rompe la confianza a escala |

## 8. Próximos pasos

- [ ] **Verificar los datos:** ¿hay GTFS o GTFS-RT público del Metropolitano y los corredores? ¿qué publica la ATU (portal de datos abiertos, app "Lima Pasa"…)? Es el primer deep research.
- [ ] Exportar el Excel de Forms y recalcular las cifras corregidas de la sección 3.
- [ ] Decidir el template: **PVB** (producto GovTech, recomendado porque el equipo no trabaja en la ATU) o **ISB** (si consigues un sponsor dentro de la ATU).
- [ ] Decidir si el proyecto en 30X es individual o con parte del equipo PUCP.
- [ ] Hacer de 5 a 8 entrevistas cortas en Estación Central en hora punta probando el guion del bot: ¿qué pregunta la gente de verdad?
- [ ] Hacer los dos deep research: validación (casos como Transantiago y Red, TransMilenio, Moovit y Google en Lima) y crítica (por qué fallan las apps de tiempo real en sistemas sin datos abiertos).
