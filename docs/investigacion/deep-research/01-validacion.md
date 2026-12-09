# Deep research de validación · MetroNow

- **Modo:** validación. **Consulta:** 9-dic-2026. **Cifras PUCP:** solo las corregidas (02, sección 3).
- **Marcas:** [V] verificado en fuente consultada · [I] inferido · [H] hipótesis sin fuente.
- **Límite de método:** gob.pe devolvió HTTP 418 a las lecturas directas; esas páginas se citan solo por los extractos del buscador. WhatsApp y Meta se leyeron directo. Los papers de Tampa y Seattle se leyeron por resúmenes (IDEAS), no a texto completo.

## 1. Respuesta en 3 líneas

1. **Existe GPS de flota en la ATU, pero no un feed público.** El SICM de la ATU centraliza el GPS de 10 116 vehículos [1][2], solo con acceso para operadores. No encontré GTFS ni GTFS-RT público, ni datos abiertos de la ATU. Llegadas al pasajero hay solo en el Corredor Rojo: un tótem en un paradero y la app UbicATUbus (dic-2025) [5][6]. Del Metropolitano no hay nada confirmado.
2. **Los casos comparables (Seattle, Tampa, Nueva York, Minneapolis) muestran efectos moderados con llegadas reales.** Se midieron con GPS oficial de flota. Para información de solo horario o colaborativa no hay evidencia cuantificada de que reduzca la espera percibida.
3. **Recomendación:** la opción (a), información de servicio con datos oficiales, es la única viable hoy y no depende de la ATU. La (b) es plausible pero sin evidencia de efecto. La (c) depende de un convenio que hoy no existe para el Metropolitano. Ninguna debe prometer "cuándo llega" salvo el Corredor Rojo.

**Corrección al hallazgo de partida:** "no hay tiempo real en fuentes abiertas" sigue en pie. Pero existe tiempo real oficial no abierto, en el Corredor Rojo y dentro del SICM. El diferencial de MetroNow no puede basarse en que "nadie lo tiene".

## 2. Hallazgos

### P1. ¿GPS, AVL, API, GTFS o datos abiertos de la ATU, operadores o corredores? Confianza: media-alta

- **GPS obligatorio y centralizado [V].** La RD D-000001-2026-ATU/DIR (17-ene-2026) exige que toda la flota autorizada transmita su ubicación a la ATU por un protocolo WebSocket desarrollado por la ATU. La nota de El Peruano (29-ene-2026) no menciona acceso para terceros ni plazos concretos [3].
- **Escala [V].** 10 116 vehículos transmitían en setiembre, frente a 3 345 en junio; las empresas pasaron de 109 a 242. Es nota de Andina del "15 de octubre" (el año no figura; por el DU 006-2026 que cita, es 2026). El texto no menciona Metropolitano ni corredores y no dice que el pasajero pueda ver la señal. El crecimiento se atribuye a subsidios que exigen GPS [2].
- **Acceso [V, extracto].** El SICM es un portal para operadores con cuenta de la PVT [1][2]. La ATU lanzó en jul-2024 una plataforma "en pruebas" para ubicar transporte en tiempo real. La nota no menciona llegadas, Metropolitano ni URL [4].
- **Llegadas al pasajero, solo Corredor Rojo [V].** El 16-17-dic-2025, el MTC y la ATU pusieron un tótem con frecuencia, ubicación y tiempo estimado en el paradero La Cultura (San Borja), más la app UbicATUbus. Usa el sistema IVU del Centro de Gestión y Control. Infobae titula "solo en un paradero", sin fecha de expansión [5][6][7]. No hallé confirmación de expansión en 2026 ni de UbicATUbus para el Metropolitano. El sitio ubicatubus.pe tiene nombre parecido y no está claro que sea oficial [I].
- **Datos abiertos [V, parcial].** No hallé conjunto de la ATU en datosabiertos.gob.pe. Lo más cercano, "Rutas de las empresas de transporte público", es de la Municipalidad de Miraflores (ODbL, última actualización 13-nov-2018) y no es feed de la ATU [8]. El portal de datos abiertos de la Municipalidad de Lima tiene una API con clave. No vi ahí posiciones de buses [9].
- **Anuncios, licitaciones y convenios.** No hallé ninguno entre la ATU y Google, ni entre la ATU y Moovit. Sí hay un convenio de la ACTU (concesionarios) con Moovit, citado por El Popular (ago-2023) [10]. El Metropolitano está en plan de renovación con el Banco Mundial (2026). Las notas que vi no describen seguimiento en tiempo real [11].
- **Paneles en estaciones del Metropolitano.** No hallé fuente que confirme que muestren llegadas. Los datos propios son poco concluyentes: 75 % (21/28) ve las pantallas poco o nada claras [12].
- **Límite sobre el SICM [I].** La ATU recibe GPS, pero la nota de El Peruano no describe predicción de llegadas ni intercambio con terceros. No hay constancia de que sepa o publique ETA para el Metropolitano.

### P2. Google Maps y Moovit en Lima. Confianza: media

- **Google Maps [V].** Muestra rutas y paradas del Metropolitano y corredores con tiempos estimados que "pueden variar según el tráfico". Los datos vienen de Ualabee, una empresa de mapeo (521 líneas, ~965 rutas, 11 580 paradas según la nota). La nota no describe ubicación de buses en vivo (17/25-jul-2024; la URL y el encabezado difieren) [13]. No hallé convenio con la ATU. Inferencia: son horarios o frecuencias mapeados, no AVL [I].
- **Moovit [V, parcial].** Sus páginas del Metropolitano se presentan como "bus tracker" con ubicaciones y llegadas en tiempo real. No dicen de dónde sale el dato [14]. Para el Corredor Rojo, el convenio con la ACTU habilitó ubicación GPS (ago-2023). La ATU dijo que el resto (Azul, Morado, Metropolitano, Metro) solo muestra paraderos, sin tiempos de llegada [10]. Esa es la mejor evidencia de que el Metropolitano no tiene llegadas reales ahí. No pude cargar la página del Metropolitano de Moovit directamente (llegó vacía).
- **Otras apps.** TuRuta afirma estimar tiempos con GPS de más de 3 000 ómnibus (nota del 13-jun-2019, actualizada 28-may-2020; cifra de los creadores) [15]. Su estado actual no está verificado.

### P3. Casos comparables. Confianza: media (efectos) / baja (tiempos y plazos de implementación)

| Ciudad | Qué hicieron | Efecto medido en pasajeros |
|---|---|---|
| **Bogotá** | GTFS Realtime de TransMilenio en datos abiertos, anunciado el 4-nov-2026, sin cifras [16]. TransMiApp: >2 M instalaciones, 1,6 M usuarios activos al mes, ~423 000 diarios (TransMilenio vía Alcaldía, 29-abr-2026; no explica cómo calcula las llegadas) [17] | **Ninguno atribuible a la información.** La satisfacción general fue 78 % en el 1.er semestre de 2026 según la nota de la Alcaldía, pero mide el sistema entero [18] |
| **Santiago** | GTFS estático de la DTPM. Llegadas por app Red, QR en algunos paraderos y SMS al 1111 con dos mensajes gratis al día (La Tercera, 22-jul-2024) [19]. En ago-2019 la DTPM invitó a operadores a probar localización de buses con 25 a 30 micros por prueba [20] | **Ninguno posterior medido.** Una tesis de la U. de Chile (2017, 6 paraderos) halló sobreestimación de la espera de 2,8 min en promedio y que el acceso a información era factor significativo [21]. Es antes de las llegadas por app |
| **Ciudad de México** | Metrobús abrió tiempo real el 3-abr-2019: GPS de 670 unidades, actualización cada 30 s, registro validado en un día hábil. Antes, ~20 % de la flota de 5 líneas no tenía GPS y las pantallas no eran confiables (Chilango, 2019) [22] | **Ninguno encontrado.** Un desarrollador comunitario notó desfases del dato oficial |

Lo que sí informa sobre Lima:
- **Primero el GPS en la flota, después la información.** Ciudad de México tuvo que completar el GPS antes de publicar [22]. Santiago prueba sistemas con cifras explícitas [20].
- **Tiempos de implementación: no hallé cifras comparables.** No afirmo cuánto tardó cada ciudad [H].
- **Los efectos medidos vienen de EE. UU., no de Latinoamérica.** Ver P4. No se trasladan como promesa para Lima.

### P4. Evidencia sobre información de llegada: tiempo real, colaborativa y horario. Confianza: alta (tiempo real oficial) / baja (colaborativa y horario)

**Tiempo real con GPS oficial [V]:**
- **Seattle, Watkins et al., Transp. Res. A 45(8), oct-2011 (OneBusAway).** Esperas autorreportadas de 7,5 min con tiempo real frente a 9,9 min con horario (~30 %). El modelo estima −0,7 min (~13 %) de espera percibida, y quienes usan tiempo real esperan casi 2 min menos. Quienes no lo usan sobreestiman la espera. El n no figura en el resumen que leí [23]. Es un estudio observacional, no experimental.
- **Tampa, Brakewood, Barbeau y Watkins, Transp. Res. A 69, 2014.** Experimento antes-después con grupo de control, ~3 meses, encuestas en línea. No pude ver cifras ni n en el resumen [24]. Un resumen del DOT cita que 64 % de usuarios dijo esperar menos. No lo verifiqué en el paper [I].
- **Nueva York, Brakewood, Macfarlane y Watkins, Transp. Res. C 53, 2015.** Aumento mediano de 1,7 % en viajes diarios por ruta (~118 viajes). Es de ridership, no de espera [25].
- **Minneapolis-St. Paul, Fan, Guthrie y Levinson, 2016 (36 paradas).** Las esperas reportadas son 1,21 veces las observadas. Los letreros de salidas en tiempo real reducen la percepción; con banca y refugio casi la eliminan [26].
- **Sobre pantallas en paradero, Dziekan y Kottenhoff, 2007.** Un marco de efectos. La cifra de −20 % de espera percibida que circula podría ser de otro estudio (Dziekan y Vermeulen, 2006). No la uso como dato [27].

**Colaborativa [V, limitada]:**
- **Tiramisu (CMU, Pittsburgh).** En el piloto de 2011 bastaban "pocos pasajeros por ruta" para información útil, y mejoraba con más. Un resumen posterior reporta 75 000 usuarios y >200 000 contribuciones en 10 años, cifras del propio proyecto. No hallé estudio de satisfacción ni de espera percibida [28][29].
- **Moovit.** Afirma que corrige datos oficiales con datos anónimos de usuarios. Esa precisión es afirmación del fabricante, sin evaluación independiente que haya hallado [30].
- **Transit "GO":** no encontré estudio con cifras.

**Solo horario o frecuencia:**
- No hallé estudio que mida si una frecuencia publicada ("cada N min") reduce espera percibida o ansiedad frente a nada. Un estudio de Calgary reporta que la desutilidad de la frecuencia con tiempo real es cerca de la mitad que con información programada, y que la mayoría prefiere un intervalo a un valor puntual (tesis, año no verificado) [31]. Un indicio débil de que un rango honesto es aceptable [I].
- Hay indicio de que sin información la espera se sobreestima [23][21][26]. De ahí no se deduce que un horario aproximado la corrija [I].
- **Ansiedad:** ningún estudio hallado mide ansiedad. La encuesta propia tampoco (02, sección 3).

### P5. Viabilidad de las tres opciones de MVP

| | (a) Información de servicio con datos oficiales | (b) Reportes colaborativos | (c) Llegadas reales con GPS de ATU u operadores |
|---|---|---|---|
| **Qué respalda** | Los datos existen en el portal QR y el GTFS propio: ventanas, secuencias, tarifas y frecuencia semanal en 22 alimentadores (04, reporte) [V]. El problema es de información: 75 % ve pantallas poco o nada claras (21/28) [12]. | Tiramisu mostró que pocos usuarios dan información útil [28]. Moovit ya mezcla oficial y colaborativo [30]. Sin cifras de efecto. | Efectos medidos con GPS oficial en EE. UU. [23][25][26]. El Corredor Rojo ya tiene el sistema funcionando [5][6]. |
| **Dependencia** | Ninguna de la ATU. Sí: vigencia de datos, y que reutilizarlos esté permitido, porque el portal no publica términos de uso (04) [V]. | Masa crítica de reportantes en la estación piloto; moderación; Ley 29733 si hay ubicación [H]. | Convenio con la ATU u operadores para consumir GPS. No hay API pública [1][2][3]. |
| **Qué faltaría verificar** | (1) Que "si conviene esperar" no engañe sin llegadas. (2) Autorización de reutilización. (3) Si el pasajero valora un "cada N min" (entrevistas). (4) Que el bot cumpla la política de WhatsApp (sección siguiente). | (1) Disposición real a reportar; la encuesta no mide intención. (2) Precisión de reportes sin sensor. (3) Confianza del usuario en datos de otros pasajeros. | (1) Si la ATU comparte el GPS y bajo qué condiciones. (2) Si el SICM calcula llegadas o solo posiciones. (3) Si UbicATUbus abarca más allá del Rojo y quién es el operador de datos. |
| **Veredicto** | **Viable hoy.** Debe prometer "decidir mejor", no "esperar menos", y decir cuándo no hay dato. | **Viable técnicamente; sin evidencia de beneficio.** Úsese como complemento o hipótesis a probar. | **No viable hoy para el Metropolitano.** Sí es la dirección a largo plazo si hay convenio. |

### Política de WhatsApp Business (pregunta 4 del encargo)

- **Texto vigente [V].** Los Términos de Meta para WhatsApp Business Platform (última actualización 23-sep-2026, leídos el 9-dic-2026) prohíben el acceso a proveedores de IA, incluidos modelos de lenguaje, plataformas de IA generativa y asistentes de propósito general, que Meta designe a su criterio, cuando esa tecnología es la funcionalidad principal y no una accesoria. Hay excepciones para países listados y para contratar a un proveedor de IA como proveedor de soluciones. Los datos de la plataforma no pueden usarse para entrenar modelos de IA, salvo ajuste fino de uso exclusivo [32].
- **Declaración de Meta [V].** La prohibición no cubre a empresas que usan IA para atender a sus propios clientes. "The purpose of the WhatsApp Business API is to help businesses provide customer support and send relevant updates" (TechCrunch, 18-oct-2025) [33]. Vigencia: 15-ene-2026.
- **Los mensajes de servicio** solo pueden enviarse en respuesta al usuario, dentro de una ventana de atención de 24 horas abierta [34].
- **Lectura [I].** Un bot de consultas del Metropolitano encaja en lo permitido. MetroNow no sería un asistente general, pero conviene no ofrecer conversación abierta. Meta decide a su criterio y no hay lista de excepciones en Perú que yo haya verificado. **No tengo constancia de aplicación en la práctica** y no hay consulta formal a Meta [H].

## 3. Implicancias para MetroNow

1. **Rebanada recomendada:** opción (a), un asistente de WhatsApp para una troncal con "¿opera ahora?, ¿cada cuánto sale?, ¿conviene esperar?". Con rango y aviso de confianza baja cuando solo hay ventana o frecuencia. Nunca una hora de llegada. Esto ya estaba en 02, sección 6; la evidencia lo confirma.
2. **Cambiar el pitch.** Quitar que "Google Maps solo estima y MetroNow es verificado" mientras no haya GPS. Google (vía Ualabee) y Moovit cubren rutas y horarios mapeados [13][14].
3. **Elegir piloto con criterio de datos.** El Corredor Rojo es el único con llegadas oficiales [5]. MetroNow no debe competir ahí sin acuerdo con la ATU. El piloto en Naranjal, Estación Central o Matellini (Metropolitano) es donde falta información, pero también donde no se puede dar ETA.
4. **La ATU es adoptante y competidor a la vez.** Ya tiene GPS (SICM) y una app (UbicATUbus) [1][5]. Abre el camino a un convenio de datos y, a la vez, a que la ATU extienda lo suyo.
5. **No prometer −15 % de espera percibida.** Esa meta del Brief usa efectos de ciudades con GPS oficial [23]. Con (a) no hay evidencia de efecto. Medirla en el piloto propio.
6. **Reutilización de datos.** Sin términos de uso en el portal QR. Pedir autorización a la ATU antes de redistribuir.

## 4. Lo que no se pudo confirmar

- **Metropolitano:** si hay AVL que alimente paneles o apps, y quién es dueño del dato (ATU, concesionarios, Protransporte). No hallé fuente que lo confirme ni lo niegue.
- **ATU:** si el SICM calcula llegadas, si existe una API para terceros, y la fecha de la expansión del Corredor Rojo. Las páginas de gob.pe no cargaron; se usaron extractos y prensa.
- **Moovit en Lima:** de dónde viene su "tiempo real" para el Metropolitano. La página no cargó. No hay convenio con la ATU hallado.
- **UbicATUbus:** disponibilidad en tiendas, cobertura y calidad. Es solo una nota de prensa de dic-2025.
- **Santiago y Ciudad de México:** feeds GTFS-RT vigentes, licencias y efectos medidos en pasajeros. Solo hallé el lado del servicio y una tesis anterior.
- **Plazos de implementación** en las tres ciudades: sin cifras.
- **Tampa:** cifras y n del paper. Seattle: n.
- **Información solo por horario o frecuencia:** ningún estudio con cifras. Es la brecha principal para la opción (a).
- **Otros casos latinoamericanos** con resultados medidos: no investigados en profundidad.
- **Política de WhatsApp:** aplicación real a bots de servicio de transporte; no hay consulta a Meta.

## 5. Fuentes

Tipo: P primaria, S secundaria (prensa o repositorio), F fabricante o del propio operador. Todas consultadas el 9-dic-2026.

1. ATU en X, mensaje sobre el SICM. `https://x.com/ATU_GobPeru/status/2060777346689368144` (fecha no visible). Extracto de búsqueda. P.
2. Andina, "Más de 10 mil buses… monitoreados por la ATU en tiempo real", 15 de octubre (año por inferencia: 2026). `https://andina.pe/agencia/noticia-mas-10-mil-buses-transporte-publico-ya-son-monitoreados-por-atu-tiempo-real-1096130.aspx`. S.
3. El Peruano, "ATU impulsa envío obligatorio de datos GPS…", 29-ene-2026; RD D-000001-2026-ATU/DIR del 17-ene-2026. `https://elperuano.pe/noticia/288157-atu-impulsa-envio-obligatorio-de-datos-gps-a-operadores-para-mejorar-la-frecuencia-del-transporte-publico`. P/S.
4. La República, "ATU lanza plataforma para rastrear en tiempo real…", 4-jul-2024. `https://larepublica.pe/sociedad/2024/07/04/atu-lanza-plataforma-para-rastrear-en-tiempo-real-el-transporte-publico-en-lima-descubre-lo-que-ofrece-112912`. S.
5. Exitosa, "Corredor Rojo: usuarios ya pueden consultar llegada de buses en tiempo real…", 17-dic-2025. `https://www.exitosanoticias.pe/actualidad/corredor-rojo-usuarios-ya-pueden-consultar-llegada-buses-tiempo-real-mediante-app-panel-n164882`. S.
6. Caretas, "Corredor Rojo incorpora tótem digital…", 17-dic-2025. `https://caretas.pe/?p=780025`. S (cifras oficiales MTC y ATU: >170 000 usuarios diarios).
7. Infobae, "Corredor Rojo: …pero solo en un paradero", 16-dic-2025. `https://www.infobae.com/peru/2025/12/17/corredor-rojo-usuarios-pueden-consultar-llegada-de-buses-en-tiempo-real-pero-solo-en-un-paradero/`. S.
8. datosabiertos.gob.pe, "Rutas de las empresas de transporte público" (Municipalidad de Miraflores, ODbL, 13-nov-2018). `https://www.datosabiertos.gob.pe/dataset/rutas-de-las-empresas-de-transporte-publico`. P.
9. Portal de Datos Abiertos de la MML, API. `https://datosabiertos.munlima.gob.pe/developers/`. P (solo vi extracto).
10. El Popular, "App Moovit: ahora podrás conocer paraderos, rutas y la ubicación del Corredor Rojo por GPS", 13-ago-2023. `https://elpopular.pe/actualidad/noticias-peru/2023/08/13/app-moovit-ahora-podras-conocer-paraderos-rutas-ubicacion-corredor-rojo-gps-854165`. S.
11. América TV, renovación del Metropolitano 2026. `https://www.americatv.com.pe/noticias/actualidad/presidente-atu-renovacion-metropolitano-2026-n506534`. S (solo vi extracto).
12. Encuesta propia, n = 28, ver `docs/investigacion/03-journey-actual.md` y `02-sintesis-investigacion-pucp.md`, sección 3. P.
13. La República, "Google Maps ya te indica todas las rutas del Metropolitano…", jul-2024 (URL 17-jul; encabezado 25-jul). `https://larepublica.pe/tecnologia/google/2024/07/17/google-maps-ya-te-indica-todas-las-rutas-del-metropolitano-corredores-y-otros-buses-en-lima-asi-funciona-1123615`. S.
14. Moovit, página del Metropolitano en Lima. `https://moovitapp.com/index/en/public_transit-lines-Lima-1102-10271`. F (leído solo por extracto del buscador).
15. Infomercado, "TuRuta…", 13-jun-2019, act. 28-may-2020. `https://infomercado.pe/turuta-aplicacion-gratuita-que-ofrece-informacion-de-rutas-y-tiempos-de-espera-del-transporte-en-lima/`. S/F.
16. Alcaldía de Bogotá, "TransMilenio conecta la operación del sistema con tecnología", 4-nov-2026. `https://bogota.gov.co/mi-ciudad/movilidad/2026-11/transmilenio-conecta-la-operacion-del-sistema-con-tecnologia-bogota`. P.
17. Alcaldía de Bogotá, "TransMiApp se renueva…", 29-abr-2026. `https://bogota.gov.co/mi-ciudad/movilidad/transmiapp-se-renueva-para-mejores-viajes-en-transmilenio-bogota-2026`. P/F.
18. Alcaldía de Bogotá, satisfacción de TransMilenio (78 %). `https://bogota.gov.co/en/node/305369`. P (solo extracto; fecha exacta no verificada).
19. La Tercera, "¿Dónde viene la micro?", 22-jul-2024. `https://www.latercera.com/servicios/noticia/donde-viene-la-micro-recibe-la-respuesta-por-app-qr-o-sms/2KVRSYSFZVGOHHHDVPPMWTRXTU/`. S.
20. CNN Chile, paraderos con tiempo de llegada, ago-2019 (fecha inferida del texto). `https://www.cnnchile.com/pais/paraderos-del-transantiago-informaran-sobre-el-tiempo-de-llegada-de-las-micros/`. S.
21. Ramos Hernández, T., tesis U. de Chile, 2017. `https://repositorio.uchile.cl/handle/2250/148341`. S.
22. Chilango, "¿Ya viene el Metrobús?…", 3-abr-2019 (lanzamiento). `https://www.chilango.com/noticias/horarios-del-metrobus-en-tiempo-real/`. S.
23. Watkins et al. (2011), Transp. Res. A 45(8):839-848. `https://ideas.repec.org/a/eee/transa/v45y2011i8p839-848.html`. P (resumen).
24. Brakewood, Barbeau, Watkins (2014), Transp. Res. A 69:409-422. `https://ideas.repec.org/a/eee/transa/v69y2014icp409-422.html`. P (resumen).
25. Brakewood, Macfarlane, Watkins (2015), Transp. Res. C 53:59-75. `https://www.itskrs.its.dot.gov/SRC-2015-f4e2702408a2da71852581690048a8ed`. S.
26. Fan, Guthrie, Levinson (2016), Transp. Res. A 88:251-264, CTS 16-01. `https://www.cts.umn.edu/publications/report/perception-of-waiting-time-at-transit-stops-and-stations`. P (extracto).
27. Dziekan y Kottenhoff (2007), Transp. Res. A 41(6):489-501. `https://econpapers.repec.org/RePEc:eee:transa:v:41:y:2007:i:6:p:489-501`. P (resumen).
28. CMU, comunicado de Tiramisu, 27-jul-2011. `https://www.cmu.edu/news/stories/archives/2011/july/july27_patiphoneapp.html`. F.
29. CMU HCII, "Tiramisu Supported Public Transit Riders and Research". `https://www.hcii.cmu.edu/hcii-impacts/tiramisu-transit`. F (extracto).
30. Moovit, blog "Moovit vs Google". `https://moovit.com/blog/moovit-versus-google/?noamp=mobile`. F (extracto).
31. Tesis U. de Calgary sobre información de buses en tiempo real. `https://prism.ucalgary.ca/handle/11023/3888?show=full`. S (extracto; año no verificado).
32. Meta, Términos de WhatsApp Business Platform, última actualización 23-sep-2026. `https://www.facebook.com/legal/Meta-Terms-for-WhatsApp-Business-Platform`. P.
33. TechCrunch, 18-oct-2025. `https://techcrunch.com/2025/10/18/whatssapp-changes-its-terms-to-bar-general-purpose-chatbots-from-its-platform`. S.
34. Meta, política de precios para proveedores de IA. `https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing/ai-providers`. P.

## Verificación cruzada con el deep research de crítica (9-dic-2026)

- **Cifras en conflicto sobre el GPS de la ATU.** Este informe cita 10 116 vehículos transmitiendo al SICM en setiembre (Andina). La crítica (`02-critica.md`) cita unos 440 transmitiendo de 21 700 habilitados, sin fecha clara y leído solo como resumen de buscador. Una búsqueda independiente no confirmó ninguna de las dos cifras. Hasta que se lea la fuente primaria, la cobertura real del GPS es una **hipótesis**, y el PRD no debe apoyarse en ninguna de las dos.
- **Confirmado en búsqueda independiente:** el tótem del paradero La Cultura y la app UbicATUbus del Corredor Rojo existen, en diciembre de 2025 y presentados como piloto (Exitosa, Caretas).
