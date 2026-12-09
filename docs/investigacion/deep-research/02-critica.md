# Deep research · Crítica de MetroNow (abogado del diablo)

- **Fecha:** 9-dic-2026 · **Modo:** crítica · **Cifras del repo:** solo la sección 3 de `02-sintesis-investigacion-pucp.md`.
- **Convención:** [V] verificado en fuente abierta por mí; [S] visto solo en resumen de buscador o en una fuente secundaria (la página no se pudo abrir o es de fabricante); [I] inferencia mía; [H] hipótesis sin fuente.

## 1. Respuesta en 3 líneas

1. **Hoy MetroNow no puede cumplir su promesa.** Ninguna fuente abierta publica llegadas del Metropolitano, corredores azul y morado ni alimentadores. Sin ellas, "cuándo llega" sería un horario o una frecuencia, y en Lima esa cifra falla por márgenes de 10 a 20 minutos (medición de la propia ATU) [2].
2. **El diferencial que queda es la honestidad sobre la incertidumbre, y es copiable en semanas.** El dato estático ya lo tienen Google (vía Ualabee) y Moovit [5][6]; un bot de horarios por WhatsApp ya existe en otra ciudad [23]; nuestro propio GTFS se armó en un día desde HTML público y OpenStreetMap [27].
3. **Los tres riesgos más graves:** (a) no hay fuente de llegadas; (b) un ETA por horario destruye la confianza en un sistema irregular; (c) el cuello de botella puede ser de flota y no de información, de modo que el producto reduce incertidumbre pero no espera.

## 2. Hallazgos

### 2.1 Por qué fracasan las apps de información y los proyectos GovTech de transporte (confianza: media)

- **Guayaquil, Metro Arribo [V][18]:** app oficial lanzada en 2017, calificación 2,4/5, más de 10 000 descargas, última actualización en septiembre de 2018, dejó de funcionar en febrero de 2023 y fue reemplazada por Moovit (contratado en 2018). Causas citadas en la nota: falta de mantenimiento, arquitectura deficiente y poca difusión. Un experto estimó el costo en unos USD 30 000 y 6 meses (opinión, no dato contable).
- **La Habana, MovilWeb Urbanos [V][19]:** solo la mitad de las 135 rutas beta tenía seguimiento; los despachadores debían ingresar salidas a mano y a veces no lo hacían; algunos choferes apagan el GPS; "muchos usuarios han perdido la confianza". Contexto: solo el 30 % de la flota operable. Es un caso extremo, no extrapolable a Lima, pero muestra el mecanismo: dato no confiable, confianza perdida, app borrada.
- **Apps cívicas en general [S][20]:** en 11 889 proyectos de hackatones de EE. UU. (2018-2019), solo el 7 % tenía actividad 6 meses después. De las 47 apps de Apps for Democracy (Washington D. C.), la ciudad no adoptó ninguna. Una cifra de "35 % de apps funcionando tras un año" circula de segunda mano y no pude localizar el estudio original. No son datos de transporte ni de Latinoamérica: sirven como base de referencia, no como predicción.
- **Lo que sí se sostiene:** los casos que duran tienen un dato oficial estable detrás (Santiago ofrece llegadas por app, QR o SMS [24]; la app de CDMX agregó llegadas del Metrobús en nov-2024 [25]). El hecho de que existan indica que el dato es condición, no la app.
- **En Lima:** la propia app oficial de la ATU, ATU Destino, tiene una reseña de usuario que dice que los buses "se quedan parados" hasta reabrir la app [S][30]. Es una reseña, no una medición.

### 2.2 Dependencia de datos de la ATU y operadores (confianza: media)

- **Qué publica la ATU hoy [V][27]:** portal QR con HTML e imágenes, sin fecha de vigencia, sin API, sin frecuencias, sin términos de reutilización (04-fuente-portal-atu-qr.md, secciones 1 y 5).
- **La ATU sí recibe GPS, pero no lo publica.** Desde la Resolución Directoral D-000001-2026-ATU/DIR (17-ene-2026) todos los vehículos deben transmitir su ubicación al SICM por WebSocket; la nota no dice que se publique algo [V][1]. Una nota de la ATU cifra 21 700 vehículos habilitados, unos 13 500 con GPS instalado y unos 440 transmitiendo (sin fecha clara, solo vi el resumen del buscador; la página dio HTTP 418) [S][7]. Si es cierto, la cobertura de transmisión era del 2 % de la flota.
- **Único tiempo real oficial que encontré:** el Corredor Rojo, con la app UbicATUbus y un tótem en La Cultura (San Borja), sobre la plataforma alemana IVU (nota del 17-dic-2025) [V][3]. Moovit lo tiene por convenio con la ACTU; la ATU dijo en 2023 que para Azul, Morado, Metropolitano y Metro Moovit "solo incluye la ubicación de los paraderos" [V][4]. Las páginas de Moovit afirman tiempo real en el Metropolitano [S]; no pude abrirlas ni contrastarlas con la ATU. **Contradicción sin resolver**; se zanja con una prueba en estación.
- **Los datos existen dentro de la ATU y salen por solicitud:** RPP obtuvo las mediciones de espera de la ATU con un pedido de información pública (jun-2026) [V][2]. No hay catálogo ni licencia abierta de la ATU que yo haya podido encontrar [S][29]. [I] El camino realista es un pedido formal o un convenio, no un feed.
- **Cambios de rutas y horarios:** en nuestro propio repo, la integración del 9-dic-2026 corrigió 14 rutas existentes (la A figuraba Los Incas–Plaza de Flores y el portal la publica Naranjal–Estación Central; la B empieza a las 10:00 de lunes a viernes, no a las 5:00), quitó 5 paradas y agregó 56 rutas [V][27]. En prensa: fusión de Súper Expreso con Expreso 3 en hora punta (2024) [S][26]; cambio temporal de 4 alimentadores por obras en Túpac Amaru (2025) [S][26]. [I] Cada cambio sin aviso vuelve falsa una respuesta ya entregada.
- **Calidad del dato propio [V][27]:** 329 de 1 521 paradas (22 %) sin coordenadas; 16 rutas sin trazado; de las 120 paradas ubicadas por nombre y verificables, 10 (8 %) fallaron la revisión; unas 290 no se pueden verificar. El feed no pasa un validador GTFS estricto. Las frecuencias son heredadas de un CSV del prototipo anterior; la única "frecuencia" oficial es la programación semanal de 22 alimentadores válida solo del 7 al 13 de diciembre.
- **Riesgo legal [I]:** sin términos de uso del portal, la reutilización no está autorizada ni prohibida. Las coordenadas de OpenStreetMap vienen con licencia ODbL, que exige atribución y, por lo general, compartir bajo la misma licencia las bases derivadas; conviene que un abogado lo revise antes de publicar el GTFS.

### 2.3 Riesgo de ETA equivocado (confianza: media)

- **Qué tan irregular es Lima [V][2]:** mediciones de la ATU en Naranjal y estaciones del norte. Súper Expreso Norte: promedio de 10 min en 10 mediciones de 2025 (de 3 a 17 min); 28 y 31 min en dos mediciones de abril y mayo de 2026. Expreso 11: de 10 a 40 min en 2025. Promedio de todos los expresos: de unos 21 min (2025) a casi 29 min (días medidos de 2026). **Una "frecuencia programada" de un servicio cuya espera real va de 3 a 31 minutos es un ETA que falla casi siempre.** Ojo: son pocas mediciones por servicio (n=2 en 2026 para la mayoría) y pueden no ser representativas.
- **Qué tolera el pasajero:** en una tesis sobre usuarios de OneBusAway (Georgia Tech, 2013), el margen aceptado antes de llamar "incorrecta" a la información era de unos 4 a 5 minutos, y los usuarios que sufrieron errores viajaban menos [S][14]. No pude abrir el PDF; la cifra viene de un resumen. Un informe de Arlington (2019) dice que la información inexacta frustró a los usuarios y que algunos cambiaron de modo o dejaron de consultarla; el nexo con la confianza es inferencia del autor de la nota, no resultado medido [V][15].
- **Sin predicción vs. predicción errónea:** no encontré un estudio que compare directamente ambos casos. TfL Countdown muestra errores en foros de usuarios (autobuses que desaparecen de la predicción, uno que aparece a "10-15 min" y llega en 1 a 8) [S][17], pero son anécdotas. Conclusión prudente: **el daño de un ETA falso está documentado de forma indirecta; la superioridad de "no dar ETA" no lo está.** Lo que sí está medido es el beneficio del dato real: con tiempo real en Seattle, la espera percibida bajó cerca de 0,7 min (13 %) y la espera real casi 2 min [S][13], pero con dato en vivo, no con horario.
- **El MVP solo con horario/frecuencia:** [I] en un sistema con espera de 3 a 31 min y 500 000 pasajeros diarios, una respuesta "llega cada 5 min" o es trivial (el pasajero ya lo sabe) o es engañosa.

### 2.4 Competencia y commoditización (confianza: media-baja)

- **Google Maps [V][5]:** desde julio de 2024 muestra rutas del Metropolitano, corredores y otras líneas (521 líneas, unas 965 rutas, 11 580 paradas), con datos de Ualabee; la nota no confirma llegadas en vivo ni convenio con la ATU. El caso Plaza Cívica afirma que el trabajo de digitalización GTFS fue adoptado por Google Maps, sin fecha ni licencia [S][6]. Google solo muestra llegadas en vivo si la agencia publica tiempo real; no encontré que la ATU lo haga.
- **Moovit:** ver 2.2. Tiene el Corredor Rojo en vivo desde 2023 [V][4] y fue la sustitución elegida en Guayaquil [18].
- **App oficial:** UbicATUbus (solo Corredor Rojo) y ATU Destino [V][3][S][30]. No encontré app oficial con llegadas del Metropolitano.
- **Si alguien publica tiempo real [I]:** si la ATU abre un GTFS-RT, Google y Moovit lo muestran sin esfuerzo y MetroNow pierde su único diferencial de datos. Si lo cierra, MetroNow tampoco lo tiene. En ambos escenarios el diferencial real es el canal y la redacción.
- **Réplica en 6 semanas [I con evidencia parcial]:** un bot de WhatsApp con horarios de 101 líneas ya funciona en São José dos Campos (oct-2026), con horarios programados, texto o audio [V][23]. Nuestro GTFS pasó de 14 a 70 rutas en una jornada con scripts sobre HTML público y OSM [V][27]. Lo que no se replica en 6 semanas: un histórico propio de llegadas medidas y una relación con la ATU.

### 2.5 Canal WhatsApp (confianza: media; no obtuve las tarifas en soles)

- **Cobro [V, resumen del modelo de lectura sobre la página oficial][9]:** desde el 1-oct-2026 los mensajes de servicio dejan de ser gratis: hay una franja gratuita de 1 000 mensajes por número y mes, sin acumulación; luego se cobran a la tarifa de cada mercado. Los mensajes "utility" dentro de la ventana de servicio, gratis desde jul-2025, se cobran desde esa fecha. Perú tiene tarifa propia en PEN desde el 1-abr-2026 y sus tarifas de utility y autenticación subieron el 1-oct-2026. Los gobiernos y entidades sin fines de lucro elegibles siguen sin pagar servicio hasta el 31-dic-2027. **No pude leer los montos**; las tablas de terceros se contradicen [S]. [I] 1 000 mensajes al mes son unos 33 al día: con 4 respuestas por consulta, cerca de 8 consultas diarias antes de empezar a pagar.
- **Política de IA [V][10]:** la sección 4.7 de los términos (actualizados el 23-sep-2026) prohíbe usar la plataforma a proveedores de IA cuando la IA es la "funcionalidad principal". Un bot de llegadas no es eso, pero [I] si se vende como "asistente de IA" y no como servicio de transporte, la clasificación queda en manos de Meta. La sección 4.1(a) impide perfilar usuarios individuales con datos de la plataforma, lo que limita un "histórico por usuario".
- **El conector del brief [S][12]:** el brief PUCP planteó Evolution API. En modo Baileys (no oficial) es una infracción de los términos de WhatsApp con riesgo real de bloqueo del número; el riesgo de producción exige la Cloud API oficial. Las fuentes son blogs y proveedores.

### 2.6 Modelo colaborativo (confianza: baja-media)

- **Arranque en frío [V][21]:** en la prueba de campo de Tiramisu (Pittsburgh, 2011, n=28) los usuarios tenían muy poco interés en reportar y querían saber cuándo llegaba su bus. Tiramisu llegó a 75 000 usuarios en 10 años, con contribuciones acumuladas (100 000 a 200 000, las dos páginas del proyecto no coinciden): sobrevivió con una universidad detrás.
- **Datos falsos [V][22]:** un solo atacante con scripts puede fabricar reportes falsos de congestión en Waze y alterar rutas (Wang et al., arXiv 2015-2016). Es un caso de tráfico vehicular, pero muestra que un canal abierto de reportes necesita defensa desde el día uno.
- **En Lima [I]:** el piloto previsto es de 3 estaciones; con un 43 % de la muestra PUCP usando el sistema semanalmente (12 de 28), la masa crítica de reporteros por estación y hora punta es muy baja. Moovit ya recoge GPS anónimo de sus usuarios [S][4].

## 3. Implicancias para MetroNow

1. **Cambiar la promesa del PVB de "cuándo llega" a "qué tan seguro estoy y qué te conviene hacer".** Sin dato en vivo, el producto responde con ventana de servicio, última salida y rango de espera observado, y dice "sin dato en vivo".
2. **El moat "Data" empieza midiendo.** Si la ATU no publica, la única forma de tener un histórico es medir llegadas reales en estación desde la semana 1 (conteo manual o app de registro), o pedir las mediciones de la ATU por acceso a la información pública (el camino que usó RPP [2]).
3. **Probar la hipótesis de oferta antes de construir:** entrevistas 4 y 6 de `03-journey-actual.md`. Con 0 de 28 colas ordenadas y 64 % de colas sobrecargadas, el producto puede entregar "decidir mejor", no "esperar menos".
4. **No escalar a más estaciones** hasta tener un chequeo de frescura: si el dato tiene más de 7 días o la ruta cambió, el bot dice que no sabe.
5. **Usar la Cloud API oficial de WhatsApp**, no Evolution en modo no oficial, y presupuestar costo por consulta con la tarifa PEN vigente.

## 4. Lo que no se pudo confirmar

- Montos de WhatsApp en soles para Perú (la página oficial los enlaza a tablas que no leí).
- Si Google Maps o Moovit muestran hoy llegadas en vivo del Metropolitano (las páginas de Moovit no cargaron y la ATU dijo lo contrario en 2023). Prueba pendiente: abrir ambas apps en Naranjal en hora punta.
- La cifra de 440 vehículos transmitiendo, su fecha y su vigencia (nota de gob.pe, HTTP 418).
- Texto original de la tesis de Gooze (PDF ilegible para mi herramienta) y cualquier estudio que compare "ETA erróneo" con "sin ETA".
- Términos de uso de portal.atu.gob.pe, catálogo de datos abiertos de la ATU y estado del convenio Ualabee-Google (la página dio 404).
- Casos latinoamericanos de feeds que "dejaron de publicarse": solo encontré Guayaquil y La Habana; no hay un caso peruano documentado.
- Presentaciones de la ATU al Congreso (2025 y marzo 2026): el PDF es imagen o excede el tamaño; pueden traer datos de GPS y flota.

## 5. Tabla de riesgos (ordenada por impacto × probabilidad)

| # | Riesgo | Evidencia | Imp. | Prob. | Puntaje | Mitigación verificable |
|---|---|---|---|---|---|---|
| 1 | No existe fuente de llegadas; el diferencial desaparece | Portal sin horas ni frecuencias [27]; GPS en SICM sin publicación [1]; ~440 vehículos transmitiendo (sin verificar) [7] | 5 | 5 | 25 | Pedido formal a la ATU de GTFS-RT o de las mediciones de espera (hay precedente [2]); criterio: respuesta escrita en 30 días, si no, el MVP se define sin dato en vivo |
| 2 | ETA por horario o frecuencia equivocado destruye la confianza | Espera de 3 a 31 min en el mismo servicio (n=10 y n=2) [2]; tolerancia de unos 4-5 min [14]; errores de Countdown [17] | 5 | 5 | 25 | No dar minutos sin dato en vivo; dar rango y etiqueta de confianza. Medir en estación 100 o más llegadas y publicar el error; regla de salida: si el error mediano supera 5 min, no se muestra ETA |
| 3 | El problema es de flota y no de información | 500 000 pasajeros por día "más de lo planeado" según la ATU [2]; 0 de 28 colas ordenadas; 13 de 28 (46 %) usó informal | 4 | 5 | 20 | Entrevistas 4 y 6 con 5-8 personas; prueba de comportamiento: ¿cambia de decisión quien recibe el aviso? Meta: documentar al menos 3 casos de decisión distinta |
| 4 | Datos estáticos que cambian sin aviso o que ya son viejos | 14 rutas corregidas y 5 paradas quitadas en un solo día de integración [27]; cambios de A y C y fusión de expresos [26] | 4 | 4 | 16 | Fecha de lectura en cada dato; caducidad de 7 días; comparación diaria del portal contra el GTFS con alerta de diferencias |
| 5 | Abandono por falta de mantenimiento | Metro Arribo: sin actualización 2018-2023 [18]; apps cívicas, 7 % activas a 6 meses [20] | 4 | 4 | 16 | Un solo mantenedor con checklist semanal; fecha de última verificación visible; criterio de apagado explícito |
| 6 | Commoditización: la ATU publica GTFS-RT o Google/Moovit lo hacen | Moovit ya tiene el Corredor Rojo [4]; Google con Ualabee [5]; ATU con SICM [1] | 5 | 3 | 15 | Que el diferencial sea decisión (esperar o cambiar) más histórico propio; revisar cada trimestre si apareció un feed público |
| 7 | Veto o desinterés de la ATU y operadores | La ATU ya tiene sus propias apps [3][30]; sin términos de reuso [27] | 4 | 3 | 12 | Carta de intención con la ATU antes del piloto; mostrar atribución y no usar su marca sin permiso |
| 8 | Coordenadas erróneas o faltantes llevan al pasajero a otra parada | 22 % sin coordenadas; 8 % de fallos en las ubicadas por nombre [27] | 3 | 4 | 12 | Piloto solo en paradas con trazado verificado; prueba de campo de 30 paradas; criterio: 0 errores de más de 100 m |
| 9 | Reportes colaborativos sin masa crítica o con datos falsos | Tiramisu n=28 [21]; ataques a Waze [22] | 3 | 4 | 12 | No incluir reportes en el MVP; si se agregan, solo con mínimo de 3 reportes independientes por estación |
| 10 | Costo y política de WhatsApp | Cobro desde 1-oct-2026 tras 1 000 mensajes gratis [9]; prohibición a proveedores de IA [10]; Evolution no oficial [12] | 3 | 3 | 9 | Cloud API oficial; calcular costo por consulta con la tarifa PEN; revisar elegibilidad de exención gubernamental |
| 11 | Riesgo de licencia (ODbL, uso de datos de la ATU) | OSM bajo ODbL [27]; sin términos del portal [27] | 3 | 3 | 9 | Revisión legal de 1 página; publicar atribución; pedir confirmación escrita a la ATU |

## 6. Tres preguntas que el PRD debe responder antes de construir

1. **¿De dónde sale la hora de llegada, y qué dice el bot cuando no la hay?** Debe nombrar la fuente (convenio con la ATU, feed, medición propia) con fecha de corte, y fijar el texto exacto de "no sé" con su rango. Sin esa respuesta no hay ETA.
2. **¿Qué decisión cambia el pasajero, y cómo lo vamos a demostrar?** Si el cuello de botella es la flota, la métrica es "decidió con información" y no "esperó menos"; debe haber un número y un método de medición (comportamiento observado, no intención).
3. **¿Qué impide que Google, Moovit o la ATU lo hagan en 6 semanas, y qué pasa con MetroNow el día que lo hagan?** Debe declarar el activo propio que se acumula (histórico medido, relación con la ATU, canal) y el plan si el feed se abre o se cierra.

## 7. Fuentes

Consulta: 9-dic-2026, salvo indicación. Tipos: P primaria, S secundaria, F fabricante o proveedor.

1. El Peruano, "ATU impulsa envío obligatorio de datos GPS a operadores", 29-ene-2026 (P/prensa oficial). https://elperuano.pe/noticia/288157-atu-impulsa-envio-obligatorio-de-datos-gps-a-operadores-para-mejorar-la-frecuencia-del-transporte-publico
2. RPP, "ATU registró esperas de hasta 31 minutos para abordar expresos del Metropolitano en Lima Norte", 26-jun-2026 (S, con datos de la ATU). https://rpp.pe/peru/actualidad/atu-registro-esperas-de-hasta-31-minutos-para-abordar-expresos-del-metropolitano-en-lima-norte-noticia-1694204
3. Exitosa, "Corredor Rojo: usuarios ya pueden consultar llegada de buses en tiempo real mediante app y panel", 17-dic-2025 (S). https://www.exitosanoticias.pe/actualidad/corredor-rojo-usuarios-ya-pueden-consultar-llegada-buses-tiempo-real-mediante-app-panel-n164882/amp
4. El Popular, "App Moovit: Ahora podrás conocer paraderos, rutas y la ubicación del Corredor Rojo por GPS", 13-ago-2023 (S). https://elpopular.pe/actualidad/noticias-peru/2023/08/13/app-moovit-ahora-podras-conocer-paraderos-rutas-ubicacion-corredor-rojo-gps-854165
5. La República, "Google Maps ya te indica todas las rutas del Metropolitano, corredores y otros buses en Lima", jul-2024 (la URL dice 17-jul; el texto, 25-jul) (S). https://larepublica.pe/tecnologia/google/2024/07/17/google-maps-ya-te-indica-todas-las-rutas-del-metropolitano-corredores-y-otros-buses-en-lima-asi-funciona-1123615
6. Plaza Cívica, caso "Digitalización de datos de transporte urbano en Lima y Callao", sin fecha (F). https://plazacivica-web.pages.dev/en/casos/digitalizacion-de-datos-de-transporte-urbano-en-lima-y-callao
7. gob.pe/ATU, "Subsidio al transporte público se entregará a vehículos autorizados que transmitan a la ATU sus recorridos por GPS", sin fecha clara (P; solo resumen de buscador, HTTP 418 al abrir). https://www.gob.pe/institucion/atu/noticias/1401791-subsidio-al-transporte-publico-se-entregara-a-vehiculos-autorizados-que-transmitan-a-la-atu-sus-recorridos-por-gps
8. Energiminas, "ATU incorporará nueva inteligencia de datos...", 4-dic-2026 (S): datos de movilidad de 2019, nuevos datos disponibles en el primer trimestre de 2027; la nota no dice si serán públicos. https://energiminas.com/2026/12/04/atu-incorporara-nueva-inteligencia-de-datos-para-mejorar-la-planificacion-del-transporte-en-lima-y-callao/
9. Meta, "Pricing on the WhatsApp Business Platform" y su versión deprecada (P; leída mediante modelo de resumen, sin montos en PEN). https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing · https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing/deprecated/
10. Meta, "Términos de WhatsApp Business Platform", última actualización 23-sep-2026 (P). https://www.facebook.com/legal/Meta-Terms-for-WhatsApp-Business-Platform
11. TechCrunch, "WhatsApp changes its terms to bar general-purpose chatbots", 18-oct-2025 (S). https://techcrunch.com/2025/10/18/whatssapp-changes-its-terms-to-bar-general-purpose-chatbots-from-its-platform
12. Pasquale Pillitteri, "Integrate WhatsApp: Evolution API vs Cloud API" (F/blog, sin fecha). https://pasqualepillitteri.it/en/news/12969/integrate-whatsapp-evolution-api-vs-cloud-api
13. Watkins, Ferris, Borning, Rutherford y Layton, "Where Is My Bus?", Transportation Research Part A 45(8), 839-848, 2011 (P; solo resumen y citas). https://ideas.repec.org/a/eee/transa/v45y2011i8p839-848.html
14. Gooze, tesis de maestría, Georgia Tech, mayo-2013 (P; cifra vía resumen, PDF ilegible para mi herramienta). https://www.utc.gatech.edu/sites/default/files/u60/gooze_aaron_i_201305_mast.pdf
15. Mobility Lab (Arlington), "Is no real-time information better than inaccurate info?", 9-may-2019 (S). https://mobilitylab.org/research/transit/is-no-real-time-information-better-than-inaccurate-info/
16. TCRP Synthesis 48 (S; solo resumen de buscador). https://onlinepubs.trb.org/onlinepubs/tcrp/tcrp_syn_48c5.pdf
17. TfL Tech Forum, "Countdown data on 222 seriously bad" y otros hilos, sin fecha (anecdótico). https://techforum.tfl.gov.uk/t/countdown-data-on-222-seriously-bad/470
18. Expreso (Guayaquil), "Estéril guía de aplicaciones móviles municipales", 15-abr-2023 (S). https://www.expreso.ec/guayaquil/esteril-guia-aplicaciones-moviles-municipales-157421.html
19. 14ymedio vía Translating Cuba, "What use is an app to track buses if there are no buses", 17-ene-2023 (S). https://translatingcuba.com/?p=89470
20. Estudio de proyectos de hackatones, NSF PAR, y Turkel, "Hackathon" (U. de Delaware) (S; cifras vía resumen). https://par.nsf.gov/servlets/purl/10284449 · https://sites.udel.edu/biden-school-journal/files/2019/04/Turkel_Hackathon-2j9uu8g.pdf
21. Zimmerman et al., Tiramisu, CHI 2011, y página del proyecto en HCII (P). https://www.cmu.edu/traffic21/pdfs/zimmermanetalchi2011.pdf · https://www.hcii.cmu.edu/hcii-impacts/tiramisu-transit
22. Wang et al., "Attacks and Defenses in Crowdsourced Mapping Services", arXiv:1508.00837, 2015-2016 (P). https://arxiv.org/abs/1508.00837v1
23. Prefeitura de São José dos Campos, "Horário de ônibus na palma da mão: é só chamar o Seu José", 22-oct-2026 (P). https://www.sjc.sp.gov.br/noticias/2026/outubro/22/horario-de-onibus-na-palma-da-mao-e-so-chamar-o-seu-jose/
24. La Tercera y Meganoticias, "Dónde viene la micro" por app, QR o SMS, 2024-2025 (S; solo resumen). https://www.latercera.com/servicios/noticia/donde-viene-la-micro-recibe-la-respuesta-por-app-qr-o-sms/2KVRSYSFZVGOHHHDVPPMWTRXTU/
25. Expansión, "Metrobús app CDMX tiempo real", 28-nov-2024 (S). https://politica.expansion.mx/cdmx/2024/11/28/metrobus-app-cdmx-tiempo-real
26. Infobae, cambios del Metropolitano, 23-abr-2024; Expreso, cambio de alimentadores por obras en Túpac Amaru, 2025 (S; solo resumen). https://www.infobae.com/peru/2024/04/23/cambios-en-el-metropolitano-adios-a-las-colas-de-sentados-y-bienvenida-la-fusion-de-rutas-para-agilizar-viajes/ · https://www.expreso.com.pe/actualidad/metropolitano-cambios-en-rutas-alimentadoras-por-obras-en-avenida-tupac-amaru-atu-comas-carabayllo-noticia/1185869/
27. Repo MetroNow, leído el 9-dic-2026: `docs/investigacion/02-sintesis-investigacion-pucp.md` (sección 3), `03-journey-actual.md`, `04-fuente-portal-atu-qr.md` y `data/gtfs/reporte_integracion_atu_qr.md`.
28. Caretas, "Más de 500 buses inteligentes ya circulan en Lima", 19-nov-2025 (S): la nota no dice si los datos del GPS son públicos ni si hay app de llegadas. https://caretas.pe/?p=776066
29. gob.pe, "Publicar datos abiertos de tu entidad" y DS 016-2017-PCM (P; solo resumen, no hallé licencia ni catálogo de la ATU). https://www.gob.pe/15656-publicar-datos-abiertos-de-tu-entidad
30. App Store, "ATU Destino", reseña de usuario sin fecha (F/anecdótico; la página dio HTTP 429, solo vi el resumen del buscador). https://apps.apple.com/pe/app/atu-destino/id6462346173?l=en

**Páginas que no se pudieron abrir o leer:** gob.pe/ATU subsidio GPS (HTTP 418) y adenda del Metropolitano (HTTP 418); App Store ATU Destino (HTTP 429); Ualabee-Google (404); ite.ce.gatech.edu (404); páginas de Moovit Lima (llegó vacía); Congreso, presentaciones de la ATU (imagen o demasiado grande); repositorio de Georgia Tech (403); PDF de Gooze (ilegible).

## Verificación cruzada con el deep research de validación (9-dic-2026)

- **Cifras en conflicto sobre el GPS de la ATU.** Este informe cita unos 440 vehículos transmitiendo de 21 700 habilitados [S]. La validación (`01-validacion.md`) cita 10 116 transmitiendo en setiembre (Andina). Una búsqueda independiente no confirmó ninguna de las dos, así que la cobertura real del GPS queda como **hipótesis**.
- **Confirmado en búsqueda independiente** (nota de RPP sobre mediciones de la ATU): la espera promedio de los expresos y súper expresos en Naranjal pasó de unos 21 minutos en 2025 a cerca de 29 en 2026, con picos de 31 minutos. Las mediciones son de expresos del Metropolitano, no de alimentadores.
