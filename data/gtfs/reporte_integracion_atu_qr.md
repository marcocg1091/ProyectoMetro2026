# Reporte de integración: portal QR de la ATU → GTFS

Fecha: 9 de diciembre de 2026. Script: `scripts/atu_qr/03_integrar_gtfs.py` (se puede volver a correr sin efectos acumulados). GTFS anterior respaldado en `data/legacy/gtfs_v1_2026-11/`.

## Conclusión

El feed pasó de 14 a 70 rutas y ahora cubre Metro (L1 y L2), Metropolitano, cuatro corredores y 30 alimentadores, con la secuencia de paradas que publica la ATU. **Sigue sin tener una sola hora de llegada**: el portal publica ventanas de operación ("de 5:00 a 23:00"), no horarios por parada ni frecuencias. Por eso `stop_times` no tiene horas y `frequencies` solo conserva los intervalos que ya traía el GTFS anterior, recortados a la ventana oficial.

Hay dos límites antes de usar el feed en un producto:
- **329 de 1 521 paradas (22 %) siguen sin coordenadas**, todas de corredores y alimentadores. El portal no publica ubicaciones. Otras 1 065 se ubicaron con OpenStreetMap:
  - 657 están alineadas con el recorrido OSM de su propia ruta.
  - 408 se ubicaron por nombre.

  Se revisaron contra el trazado OSM de su ruta las 853 paradas que tienen trazado: 838 (98 %) quedan a 100 m o menos, 5 a entre 100 y 300 m, y a 10 se les quitó la coordenada. Unas 290 paradas ubicadas por nombre no tienen trazado contra el cual verificarse.
- **El feed no pasa un validador GTFS estricto**, por dos motivos: las paradas sin coordenadas y los viajes sin horas ni frecuencia. Es un feed de "qué ruta pasa por dónde y en qué franja", no de "cuándo llega".

## Cifras

| | GTFS anterior | GTFS integrado |
|---|---|---|
| Rutas | 14 | 70 (Metropolitano 20, Metro 2, corredores 18, alimentadores 30) |
| Viajes (trips) | 46 | 321 |
| Paradas usadas | 118 | 1 521 |
| Paradas sin coordenadas | 18 | 329 (1 065 con coordenadas de OSM) |
| Filas de frecuencia | 128 | 127 (todas heredadas, 20 recortadas o quitadas) |
| Ventanas de operación publicadas | 0 | 522 (`ventanas_operacion.txt`) |
| Trazados (shapes) usados | todos | 81 (19 del GTFS anterior + 62 de OSM); 245 de 321 viajes tienen trazado |
| Tarifas | 0 | 7 tarifas generales en `fare_attributes.txt` |

Fuente de todas las cifras: archivos de `data/gtfs/`, generados el 9-dic-2026 a partir del portal leído ese mismo día.

## Qué cambió

### Rutas nuevas (56)
- **Metro:** L1 (26 estaciones) y L2, tramo en operación (5 estaciones). Las coordenadas salen de OpenStreetMap (`data/osm/raw/metro-estaciones.json`).
- **Metropolitano:** Regular D, EX1, EX2, EX3, EX5, EX6, EX12 y Lechucero (viernes y sábado de 23:30 a 4:00).
- **Corredores:**
  - Rojo: 204, 206 y 209.
  - Azul: 301, 303, 305, 336, 370, 371 y SE-08.
  - Morado: 404, 405, 406, 412 y SE-09.
  - Amarillo: 101 y 107.
- **Alimentadores:** 29 rutas o variantes, además de Antúnez de Mayolo, que ya existía. Cuatro salen solo de imagen: Los Próceres, Villa El Salvador y Trapiche en hora punta y en hora valle.

### Rutas corregidas (14 que ya existían)
- **A:** el portal la publica como Naranjal ↔ Estación Central, no Los Incas ↔ Plaza de Flores como decía el GTFS.
- **B:** de lunes a viernes empieza a las 10:00, no a las 5:00. Se quitó la frecuencia de 5:00 a 9:00.
- **EX13:**
  - Norte → sur: 4 paradas (Chimpu Ocllo, Andrés Belaunde, UNI, Estación Central).
  - Sur → norte: 3 paradas (Estación Central, Los Incas, Chimpu Ocllo).
- **SXN:** se agregan Dos de Mayo, Quilca y España.
- **SX:** se agrega Aramburú.
- **CR201:** se toma la lista de 46 paradas del portal y se reutilizan las paradas existentes cuando el nombre coincide.

### Paradas quitadas (5)
Ninguna ruta vigente del portal las usa: `COR:SAN-BORJA:BASADRE`, `COR:SAN-ISIDRO:NICOLAS-ARRIOLA`, `COR:SAN-MIGUEL:PARQUE-DE-LAS-LEYENDAS`, `COR:SANTIAGO-DE-SURCO:UNIVERSIDAD-DE-LIMA` y `ALI:LOS-OLIVOS:TELEFONICA-2`.

### Frecuencias recortadas a la ventana oficial (20 cambios)
Ejemplos:
- `B_0_LV` y `B_1_LV`: se quita el tramo de 5:00 a 9:00.
- `A_1_*`: empieza a las 5:35.
- `EX8_0_LV`: termina a las 20:20.
- `SXN_1_LV`: se quita el tramo de 16:30 a 17:00.

La lista completa está en `data/fuentes/atu_portal_qr/resumen_integracion.json` y en `procedencia.txt`.

## Coordenadas desde OpenStreetMap

Todas las fuentes son © colaboradores de OpenStreetMap, con licencia ODbL. La atribución está en `attributions.txt`, y el nodo y el método de cada parada están en `procedencia.txt`.

### Método 1: recorridos OSM de la propia ruta (paso 5a, más confiable)
- **Fuente:** `data/osm/raw/rutas-bus-lima-callao.json`, consulta Overpass del 9-dic-2026. Trae 674 recorridos `route=bus` con sus paradas en orden.
- **Método:**
  - Cada sentido de una ruta se compara con los recorridos OSM de la misma ruta: mismo número de corredor de la red SIT, o mismo nombre de alimentador de la red Metropolitano.
  - Se toma el recorrido que alinea en orden más paradas por nombre (subsecuencia común más larga).
  - El recorrido se acepta si alinea 3 paradas o más y al menos el 30 % de la secuencia.
- **Resultado:** 36 rutas tienen recorrido OSM y se ubicaron 657 paradas.
- **Rutas sin recorrido en OSM (12):**
  - Corredores: 305, 336, 370, 371, SE-08, 406, SE-09 y 107.
  - Alimentadores: Collique (regular y expresos) y Santo Domingo.

### Método 2: paraderos OSM por nombre (paso 5b, para lo que queda)
- **Fuentes:**
  - `data/osm/raw/paraderos-lima-callao.json`: 2 779 paraderos de Lima y Callao.
  - `data/Bus_stops-Lima.geojson`: osmforcities.org, solo el Cercado de Lima.
- **Resultado:** 418 paradas más.
- **Reglas de aceptación:**
  - El nombre coincide con `name` o `alt_name`. No se usa `old_name`: la parada "Cuba" tiene como nombre antiguo "Alejandro Tirado", que en el portal es otra parada.
  - El punto es coherente con las paradas vecinas: el salto máximo es de 0,9 km por parada más 0,6 km.
  - Otra parada distinta del recorrido la respalda.
  - El recorrido está anclado: tiene una parada ya ubicada o al menos 5 paradas emparejadas.
  - Si los recorridos que comparten la parada eligen puntos a más de 80 m entre sí, la parada queda sin coordenadas.

### Controles de calidad
- **Cruce entre métodos:** de 568 paradas que ambos métodos ubican, 526 (93 %) coinciden a menos de 100 m y 14 (2 %) difieren en más de 300 m. Cuando difieren, gana el recorrido OSM. Las diferencias se concentran en el tramo de Villa El Salvador de la ruta 101 del Amarillo, con unos 1,1 km de desfase (probablemente una avenida paralela).
- **Prueba de control del método 2:** se borraron las 56 coordenadas del GTFS anterior (201 y Antúnez de Mayolo) y se recalcularon. Se recuperaron 48: 43 (90 %) a menos de 100 m y 3 (6 %) a entre 466 y 804 m. Esta prueba y el cruce miden si se elige el paradero OSM correcto, no la exactitud en campo.
- **Verificación de saltos imposibles:** se quitaron 11 coordenadas que dejaban un salto mayor a 1,5 × (0,9 km por parada + 0,6 km) + 1 km respecto de la parada vecina:
  - "Santa Rosa" y "Cuzco" de las rutas 405 y 406 del Morado.
  - "Machuca" de Torre Blanca.
  - Tres segundas apariciones en el lazo de Belaunde.
  - Puente Nuevo, Atarjea, Perales y Puente Azul de la ruta 101. Estas pueden ser correctas: el Amarillo recorre vías expresas con paradas muy separadas. Hay que revisarlas en el mapa.

### Trazados desde OSM (paso 5c)
- **Fuente:** `data/osm/raw/rutas-geom-lima-callao.json`, con la geometría de 89 recorridos de bus de las redes SIT y Metropolitano y 4 del Metro. Se descargó de Overpass en lotes el 9-dic-2026.
- **Método:**
  - Para cada sentido se prueban los recorridos OSM de la misma ruta, en ambos órdenes: en varios recorridos de OSM las vías están listadas al revés del sentido de circulación, por ejemplo el de Regular A "Naranjal → Estación Central".
  - Gana el que deja más paradas a 200 m o menos y en orden.
  - El trazado se acepta si cubre al menos el 80 % de las paradas con coordenadas.
  - `shape_dist_traveled` se llena solo donde la proyección es creciente.
- **Resultado:**
  - 62 trazados nuevos `OSM_<relación>` en `shapes.txt`. Con los 19 del GTFS anterior, 98 de 126 sentidos (245 de 321 viajes) tienen trazado. Ya tienen trazado L1, L2, todas las rutas del Metropolitano y la mayoría de los corredores y alimentadores.
  - **16 rutas siguen sin trazado:**
    - Las que no tienen recorrido en OSM: 305, 336, 370, 371, SE-08, 406, SE-09, 107 y Santo Domingo.
    - Las que tienen un recorrido OSM que no coincide con el del portal (variante o sentido distinto): Collique (regular y expresos), Payet, Puente Piedra, América y Universitaria de Los Incas.

### Revisión de paradas contra el trazado
- **Resultado** (`data/revision/revision_paradas.csv`): cada parada con coordenadas se midió contra el trazado OSM de su ruta.
  - Se revisaron 853 paradas.
  - 838 (98 %) quedaron confirmadas, a 100 m o menos.
  - 5 quedaron aceptables, a entre 100 y 300 m.
  - 10 se quitaron, por estar a más de 300 m: 24 de Junio, Calle 10, Eduardo Dibos, Carlos Valderrama, El Sol (2) y Calle 3 de la 301; 2 de Mayo de la 303; Canaval y Moreyra de la 405; Nicolás de Piérola de la 412; y 200 Millas de Villa El Salvador.
- **Por método:**
  - Las 606 paradas ubicadas por el recorrido de su ruta quedaron todas confirmadas.
  - De las 120 ubicadas por nombre que se pudieron verificar, 105 quedaron confirmadas, 5 aceptables y 10 fallaron (8 %).
  - Las 127 coordenadas que ya traía el GTFS anterior quedaron confirmadas.

  Las paradas ubicadas por nombre que no tienen trazado (unas 290) deben considerarse de menor confianza.
- **Tramos largos** (`data/revision/sospechosas.csv`): hay 112 tramos de más de 1,2 km. En 61, ambas paradas están sobre el trazado de la ruta, así que la distancia es real (vías expresas, zonas poco densas). Los otros 51 quedan marcados "revisar".
- **Revisión a ojo** en el navegador con `data/revision/mapa_paradas.html`, que ahora dibuja el trazado de cada ruta:
  - **101 Amarillo:** los tramos largos van por la Vía Expresa y la Línea Amarilla, donde faltan las paradas Puente Nuevo, Atarjea, Perales y Puente Azul. Ninguna parada visible queda fuera del recorrido.
  - **Trapiche (hora punta):** el tramo Yanbal–Plaza Vea de unos 2 km va por la Panamericana Norte y es coherente con el mapa del portal.

### Lo que falta
- 329 paradas sin coordenadas y unas 290 ubicadas por nombre sin trazado para verificarlas, sobre todo en las 16 rutas sin trazado.
- El Corredor Morado escribe la misma parada como "Cusco" y "Cuzco".

## Archivos y extensiones

- **Archivos estándar:**
  - `agency`, `calendar` (tres servicios nuevos: `MIE-VIE`, `SAB-MAR` y `VIE-SAB`).
  - `routes`, `trips`, `stop_times`, `stops`, `frequencies`, `shapes`.
  - `fare_attributes`, `fare_rules`, `feed_info`, `attributions` (ATU, OpenStreetMap y MetroNow).
- **`ventanas_operacion.txt`** (extensión). Primera y última salida por ruta, sentido y servicio. Si `trip_id` está vacío, el portal no dice a qué sentido aplica. La columna `origen` distingue cuatro casos:
  - `texto`: texto de la página.
  - `imagen`: transcripción de una imagen.
  - `imagen_interpretada`: corrección de un error evidente de la imagen.
  - `programacion_semanal_plataforma`: horario de los buses con plataforma, válido **solo del 7 al 13 de diciembre**. No se llevó a `frequencies.txt` porque cubre solo esos buses, no todo el servicio.
- **`procedencia.txt`** (extensión). Fuente de cada parada, ruta, viaje, frecuencia y tarifa: URL, imagen o GTFS anterior.

## Decisiones y supuestos (revisar)

1. **Los `stop_id` nuevos sin distrito** usan el ámbito en lugar del distrito, porque el portal no da distrito:
   - Corredores: `COR:<RUTA>:<NOMBRE>`, por ejemplo `COR:CA301:QUILCA`. Se exceptúan las paradas del 201, que conservan el código anterior con distrito.
   - Alimentadores: `ALI:<RUTA>:<NOMBRE>`.
   - Metro: `L1:<NOMBRE>` y `L2:<NOMBRE>`.

   Hay que alinearlos con `docs/spec/glosario.md` cuando exista.
2. **Una parada por nombre dentro de cada ruta.** La ida y la vuelta con el mismo nombre comparten `stop_id` y un solo punto, aunque físicamente estén en veredas opuestas. No se comparten paradas entre rutas de un mismo corredor: "Santa Rosa" de la 404 y "Santa Rosa" de la 405 son lugares distintos. Si un nombre se repite dentro de un mismo recorrido, la segunda aparición es otra parada (sufijo `-2`).
3. **Las rutas bidireccionales de una sola imagen** (A, B, C, D, EX5, EX8, Lechucero, L1, L2) usan la secuencia invertida para la vuelta. En las rutas con lazo central puede haber diferencias.
4. **Los trazados** se asignaron solo cuando todas las paradas quedan a 200 m o menos de un trazado existente y en orden. Las rutas nuevas y las que cambiaron de recorrido quedan sin trazado (53 rutas).
5. **Tarifas:** solo la tarifa general de adulto (Metropolitano troncal S/3.20, alimentador S/3.50, L1 S/1.50, Rojo S/2.43, Azul S/2.45, Azul zonal S/1.00, Morado S/2.80). Las tarifas zonales, integradas y de estudiante no caben en GTFS-fares v1 y se quedan en `data/fuentes/atu_portal_qr/transcripciones.json`. El Corredor Amarillo, SE-08, SE-09 y L2 (gratis por promoción) no tienen tarifa cargada.
6. **Programación con plataforma: la ruta se eligió por nombre, paradero y terminal.** Universitaria quedó asignada a la variante de Los Incas, aunque el terminal es Chimpu Ocllo. Hay que revisarlo.
7. **Horas interpretadas** (3), todas marcadas en la transcripción:
   - Trapiche, hora punta: la imagen dice "11:30 a. m." como fin de la tarde; se interpretó 23:30.
   - Trapiche, hora valle: la imagen dice "11:30 a. m."; se interpretó 23:30.
   - La literal de Las Américas (11:55 p. m.) y Collique (12:16 p. m.) se dejó tal cual.

## Qué se omitió

- **Fuera de alcance:** las tres páginas de ColeBus (buses escolares).
- **Páginas duplicadas o portadas:** Collique/index, La Ensenada/index y los index de los corredores Rojo, Azul y Morado.
- **Por política del extractor:** Acoso, AeroDirecto, CAT, recargas, taxi y cicloparqueaderos.

## Siguiente paso recomendado

1. **Verificar en campo o con Street View:** las 329 paradas sin coordenadas, las 51 marcadas "revisar" y las paradas de las 16 rutas sin trazado. Una alternativa es mapear esas rutas en OSM, que también beneficia a la comunidad.
2. **Horas reales.** El portal no las tiene. La única vía para "cuándo llega" sigue siendo un dato en tiempo real del operador o la ATU, o una medición propia. Ver `docs/investigacion/04-fuente-portal-atu-qr.md`.
