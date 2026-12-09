# Reporte de migración a GTFS

Generado por `scripts/migrar_csv_a_gtfs.mjs`. Base: `data/legacy/servicio_estaciones_filled.csv`.

## Resumen

| Tabla | Filas |
|---|---|
| stops | 118 |
| routes | 14 |
| trips (ruta × sentido × día) | 46 |
| stop_times | 773 |
| frequencies | 128 |
| shape_meta (recorridos por llenar) | 25 |

Rutas con sentido en el CSV: **25**. Paraderos físicos únicos: **118** (el CSV de extras tenía 116 nombres sin distrito).

## Paraderos homónimos (ahora separados por sistema + distrito)

| Nombre | stop_id distintos |
|---|---|
| Javier Prado | `MET:LA-VICTORIA:JAVIER-PRADO`<br>`COR:SAN-ISIDRO:JAVIER-PRADO` |
| Las Palmeras | `COR:SAN-ISIDRO:LAS-PALMERAS`<br>`ALI:LOS-OLIVOS:LAS-PALMERAS` |
| Universitaria | `COR:SAN-MIGUEL:UNIVERSITARIA`<br>`ALI:LOS-OLIVOS:UNIVERSITARIA` |

## Nombres normalizados

| CSV → canónico | Veces |
|---|---|
| Escuela Miliar → Escuela Militar | 2 |
| José Marti → José Martí | 1 |
| Lopez Albujar → López Albújar | 1 |
| Ovalo Huarochirí → Óvalo Huarochirí | 1 |
| P. de las Leyendas → Parque de las Leyendas | 2 |
| Rafael Escardo → Rafael Escardó | 2 |
| Tomas Valle → Tomás Valle | 4 |
| U. de Lima → Universidad de Lima | 1 |
| Óvalo la Perla → Óvalo La Perla | 2 |

## Ubicación en OpenStreetMap

| Método | Paraderos |
|---|---|
| Nodo de estación del Metropolitano en OSM | 44 |
| Paradero miembro de la relación OSM de la ruta | 49 |
| Búsqueda por nombre, cerca del trazado y coherente con la secuencia (verificar) | 7 |
| **No ubicado** | 18 |

### Paraderos que no se pudieron ubicar (18)

No están en las relaciones de ruta de OSM y la búsqueda por nombre no encontró un paradero coherente con la secuencia. Quedan sin coordenadas (no se inventan); el simulador los ubicará interpolando sobre el trazado entre sus vecinos.

| Paradero | Distrito asignado | Rutas/sentidos |
|---|---|---|
| Calle 66 (corredor) | Callao | CR201-I |
| Venezuela (corredor) | Callao | CR201-I, CR201-V |
| Óvalo La Perla (corredor) | Callao | CR201-I, CR201-V |
| Bomberos (corredor) | Callao | CR201-I, CR201-V |
| Haya de la Torre (corredor) | Callao | CR201-I, CR201-V |
| Base Naval (corredor) | Callao | CR201-I |
| Faucett (corredor) | Callao | CR201-V |
| José Martí (corredor) | Callao | CR201-V |
| López Albújar (corredor) | Callao | CR201-V |
| Los Insurgentes (corredor) | San Miguel | CR201-I, CR201-V |
| Canamelares (corredor) | San Miguel | CR201-I |
| Basadre (corredor) | San Borja | CR201-I |
| J. Borja (corredor) | Santiago de Surco | CR201-V |
| Clínica (corredor) | La Molina | CR201-V |
| Monumental (corredor) | Ate | CR201-I, CR201-V |
| Amarantos (alimentador) | Comas | AL-Antunez-I, AL-Antunez-V |
| Telefónica (alimentador) | Comas | AL-Antunez-I |
| Acacias (alimentador) | Comas | AL-Antunez-V |

### Distritos corregidos con los límites de OSM (43)

Muchos paraderos están sobre avenidas que son límite entre distritos; OSM decide según el lado de la vía donde está el paradero.

| Paradero | Antes | Ahora (OSM) | Origen del dato anterior |
|---|---|---|---|
| Pacífico (metropolitano) | Independencia | San Martín de Porres | migracion_inicial |
| Independencia (metropolitano) | Independencia | San Martín de Porres | conocimiento_previo |
| Los Jazmines (metropolitano) | Independencia | San Martín de Porres | conocimiento_previo |
| Tomás Valle (metropolitano) | Independencia | San Martín de Porres | conocimiento_previo |
| UNI (metropolitano) | Rímac | San Martín de Porres | conocimiento_previo |
| Caquetá (metropolitano) | Rímac | San Martín de Porres | conocimiento_previo |
| Estadio Nacional (metropolitano) | Lima | La Victoria | migracion_20251019102620 |
| México (metropolitano) | La Victoria | Lima | conocimiento_previo |
| Javier Prado (metropolitano) | San Isidro | La Victoria | migracion_20251019102620 |
| Angamos (metropolitano) | Miraflores | Surquillo | migracion_inicial |
| Bartolomé Herrera (corredor) | San Isidro | San Miguel | geocode_paraderos_v1 |
| Sucre (corredor) | Jesús María | Pueblo Libre | geocode_paraderos_v1 |
| Hospital Militar (corredor) | Jesús María | Magdalena del Mar | geocode_paraderos_v1 |
| Gregorio Escobedo (corredor) | Jesús María | Magdalena del Mar | geocode_paraderos_v1 |
| Salaverry (corredor) | Jesús María | San Isidro | geocode_paraderos_v1 |
| Las Palmeras (corredor) | San Borja | San Isidro | geocode_paraderos_v1 |
| Parodi (corredor) | San Borja | San Isidro | geocode_paraderos_v1 |
| Orquídeas (corredor) | San Borja | San Isidro | geocode_paraderos_v1 |
| Masías (corredor) | San Borja | San Isidro | geocode_paraderos_v1 |
| Guardia Civil (corredor) | San Borja | San Isidro | geocode_paraderos_v1 |
| Quiñones (corredor) | San Borja | La Victoria | geocode_paraderos_v1 |
| Petit Thouars (corredor) | San Borja | San Isidro | geocode_paraderos_v1 |
| Arenales (corredor) | San Borja | San Isidro | geocode_paraderos_v1 |
| Los Nogales (corredor) | San Borja | San Isidro | geocode_paraderos_v1 |
| Nicolás Arriola (corredor) | La Victoria | San Isidro | geocode_paraderos_v1 |
| Rosa Toro (corredor) | Surquillo | San Borja | geocode_paraderos_v1 |
| Circunvalación (corredor) | Santiago de Surco | San Borja | geocode_paraderos_v1 |
| Camacho (corredor) | La Molina | Santiago de Surco | geocode_paraderos_v1 |
| Flora Tristán (corredor) | Ate | La Molina | geocode_paraderos_v1 |
| Galeano (alimentador) | Comas | Los Olivos | geocode_paraderos_v1 |
| Las Palmeras (alimentador) | Comas | Los Olivos | geocode_paraderos_v1 |
| Telefónica 2 (alimentador) | Comas | Los Olivos | geocode_paraderos_v1 |
| Plaza Vea (alimentador) | Comas | Los Olivos | geocode_paraderos_v1 |
| Mercado Covida (alimentador) | Comas | Los Olivos | geocode_paraderos_v1 |
| Universitaria (alimentador) | Comas | Los Olivos | geocode_paraderos_v1 |
| San Francisco (alimentador) | Comas | San Martín de Porres | geocode_paraderos_v1 |
| 12 de Octubre (alimentador) | Comas | San Martín de Porres | geocode_paraderos_v1 |
| Puente Camote (alimentador) | Comas | San Martín de Porres | geocode_paraderos_v1 |
| Alcides Vigo (alimentador) | Comas | San Martín de Porres | geocode_paraderos_v1 |
| Coopip (alimentador) | Comas | San Martín de Porres | geocode_paraderos_v1 |
| Nísperos (alimentador) | Comas | San Martín de Porres | geocode_paraderos_v1 |
| Santa Rosa (alimentador) | Comas | San Martín de Porres | inferido_ruta |
| Río Santa (alimentador) | Comas | Los Olivos | inferido_ruta |

### Paraderos en el límite exacto entre distritos

- El Milagro (metropolitano): OSM devuelve Rímac y San Martín de Porres; se mantiene San Martín de Porres (está entre los que devuelve OSM).

## Correcciones de secuencia aplicadas

Automáticas: solo si el CSV es subsecuencia de otra fuente del proyecto **y** el resultado coincide con el número de paradas oficial de ATU. Aprobadas por el usuario: reemplazo por la secuencia de una relación OSM (verificado por osm_2_trazados.mjs).

- **EX10-N-S** (osm_overpass, relación 19935795, aprobado por el usuario el 2026-11-18): El CSV solo traía los extremos (Naranjal → Estación Central). Se adopta la secuencia de la relación OSM 19935795 'Expreso 10 Naranjal - Estación Central' (2025). Reemplaza la versión anterior tomada de simulate-realtime, que OSM contradecía.
  - Antes: Naranjal → Estación Central
  - Después: Naranjal → Caquetá → Ramón Castilla → Tacna → Jirón de la Unión → Colmena → Estación Central
- **EX11-N-S** (osm_overpass, relación 19938589, aprobado por el usuario el 2026-11-18): El CSV solo traía los extremos. Se adopta la secuencia de la relación OSM 19938589 'Expreso 11 Estación Los Incas - Estación Central' (2025).
  - Antes: Los Incas → Estación Central
  - Después: Los Incas → Belaunde → 22 de Agosto → Las Vegas → Universidad → Pacífico → Estación Central
- **EX11-S-N** (osm_overpass, relación 19938633, aprobado por el usuario el 2026-11-18): El CSV solo traía los extremos. Se adopta la secuencia de la relación OSM 19938633 'Expreso 11 Estación Central - Estación Los Incas' (2025). Nota: en OSM la ida para en Pacífico y la vuelta en Naranjal.
  - Antes: Estación Central → Los Incas
  - Después: Estación Central → Naranjal → Universidad → Las Vegas → 22 de Agosto → Belaunde → Los Incas
- **SX-N-S** (osm_overpass, relación 19947782, aprobado por el usuario el 2026-11-18): El CSV decía Naranjal → UNI → Estación Central → Javier Prado → Canaval y Moreyra → 28 de Julio. Se adopta la relación OSM 19947782 'Súper Expreso Naranjal - Estación 28 de Julio' (2025), coherente con el S→N de OSM y del CSV, que empieza en Aramburú.
  - Antes: Naranjal → UNI → Estación Central → Javier Prado → Canaval y Moreyra → 28 de Julio
  - Después: Naranjal → Canaval y Moreyra → Aramburú → Angamos → Benavides → 28 de Julio
- **AL-Antunez-I** (geocode_paraderos_v1): El CSV repetía 'Telefónica' en las posiciones 4 y 7 (dos paraderos distintos). geocode-paraderos los distingue como 'Telefónica' y 'Telefónica 2'.
  - Antes: Galeano → Las Palmeras → Amarantos → Telefónica → Plaza Vea → Mercado Covida → Telefónica → Universitaria → San Francisco → 12 de Octubre → Puente Camote → Alcides Vigo → Coopip → Nísperos
  - Después: Galeano → Las Palmeras → Amarantos → Telefónica → Plaza Vea → Mercado Covida → Telefónica 2 → Universitaria → San Francisco → 12 de Octubre → Puente Camote → Alcides Vigo → Coopip → Nísperos
- **AL-Antunez-V** (osm_overpass): En la relación OSM 3708327 (AN-17 Antúnez de Mayolo) el paradero de la vuelta entre Río Santa y Mercado Covida es 'Telefonica (Covida)', el mismo que la ida llama 'Telefónica 2'.
  - Antes: Nísperos → Coopip → Santa Rosa → Puente Camote → 12 de Octubre → San Francisco → Río Santa → Telefónica → Mercado Covida → Plaza Vea → Acacias → Amarantos → Las Palmeras → Galeano
  - Después: Nísperos → Coopip → Santa Rosa → Puente Camote → 12 de Octubre → San Francisco → Río Santa → Telefónica 2 → Mercado Covida → Plaza Vea → Acacias → Amarantos → Las Palmeras → Galeano

## Diferencias con el número de paradas oficial (NO corregidas)

No se pudieron corregir sin inventar datos: las fuentes del proyecto se contradicen o ninguna coincide con el conteo oficial.

| Ruta/sentido | Paradas en el modelo | Oficial ATU | Nota |
|---|---|---|---|
| SX-S-N | 3 | 6 | La relación OSM 19948013 (2025) confirma el S→N de 3 paradas (Aramburú → Canaval y Moreyra → Naranjal). El conteo oficial de 6 corresponde al N→S. |
| EX13-N-S | 4 | 5 | Ninguna fuente del proyecto tiene 5 paradas. El S→N pasa por Los Incas en vez de Belaunde/UNI: revisar. |
| EX13-S-N | 3 | 5 | Ninguna fuente del proyecto tiene 5 paradas. El S→N pasa por Los Incas en vez de Belaunde/UNI: revisar. |
| EX10-N-S | 7 | 5 |  |
| EX11-N-S | 7 | 5 |  |
| EX11-S-N | 7 | 5 |  |
| A-N-S | 8 | 16 | El CSV (8) y simulate-realtime (16) difieren: el CSV incluye Naranjal, que simulate no tiene. La lista de 16 coincide con el conteo oficial, pero el CSV no es subsecuencia de ella. |
| A-S-N | 8 | 16 | El CSV (8) y simulate-realtime (16) difieren: el CSV incluye Naranjal, que simulate no tiene. La lista de 16 coincide con el conteo oficial, pero el CSV no es subsecuencia de ella. |
| B-N-S | 21 | 20 | Posible diferencia de criterio (¿cuenta Estación Central?). |
| B-S-N | 21 | 20 | Posible diferencia de criterio (¿cuenta Estación Central?). |
| C-N-S | 24 | 26 | Faltan 2 paradas respecto a la descripción oficial. |
| C-S-N | 24 | 26 | Faltan 2 paradas respecto a la descripción oficial. |

## Frecuencias del CSV ajustadas al rango oficial

La información oficial de ATU prevalece: si el CSV sale del rango oficial del día, se recorta al rango oficial (el valor original queda en `frequencies.notas`).

- A_0_LV valle: 6-10 → 6-8 min (oficial 3-8)
- A_0_LV noche: 6-10 → 6-8 min (oficial 3-8)
- A_0_SAB valle: 6-10 → 6-8 min (oficial 3-8)
- A_0_SAB noche: 6-10 → 6-8 min (oficial 3-8)
- A_1_LV valle: 6-10 → 6-8 min (oficial 3-8)
- A_1_LV noche: 6-10 → 6-8 min (oficial 3-8)
- A_1_SAB valle: 6-10 → 6-8 min (oficial 3-8)
- A_1_SAB noche: 6-10 → 6-8 min (oficial 3-8)
- B_0_LV valle: 6-10 → 6-8 min (oficial 3-8)
- B_0_LV noche: 6-10 → 6-8 min (oficial 3-8)
- B_0_SAB valle: 6-10 → 6-8 min (oficial 3-8)
- B_0_SAB noche: 6-10 → 6-8 min (oficial 3-8)
- B_1_LV valle: 6-10 → 6-8 min (oficial 3-8)
- B_1_LV noche: 6-10 → 6-8 min (oficial 3-8)
- B_1_SAB valle: 6-10 → 6-8 min (oficial 3-8)
- B_1_SAB noche: 6-10 → 6-8 min (oficial 3-8)
- C_0_LV valle: 6-10 → 6-8 min (oficial 3-8)
- C_0_LV noche: 6-10 → 6-8 min (oficial 3-8)
- C_0_SAB valle: 6-10 → 6-8 min (oficial 3-8)
- C_0_SAB noche: 6-10 → 6-8 min (oficial 3-8)
- C_1_LV valle: 6-10 → 6-8 min (oficial 3-8)
- C_1_LV noche: 6-10 → 6-8 min (oficial 3-8)
- C_1_SAB valle: 6-10 → 6-8 min (oficial 3-8)
- C_1_SAB noche: 6-10 → 6-8 min (oficial 3-8)

Además, los **domingos** de las rutas regulares usan directamente la frecuencia oficial (cada 5-10 min, 05:00-22:00), porque el CSV no distingue días.

Los horarios oficiales también recortan las franjas del CSV: por ejemplo, el EX7 solo tiene viajes L-V 05:30-09:00 aunque el CSV le daba frecuencias de valle y tarde.

## Datos que siguen siendo supuestos (propuesta)

- **CR201 y AL-ANTUNEZ** no tienen horario oficial en el proyecto: ventana 05:00-23:00 y operación todos los días (`ventana_source_id = propuesta_2026_11`).
- Límites de las franjas (05-09 / 09-17 / 17-21 / 21-24) y la franja noche con intervalo de valle.
- Vigencia del calendario: 2025-10-16 a 2027-12-31.
- Distritos sin verificar: 18 de 118 (paraderos no ubicados en OSM o en el límite exacto entre distritos).

## Servicios que existen solo en el código o en la fuente oficial (no importados)

| Servicio | Dónde aparece | Nota |
|---|---|---|
| EX1 — Expreso 1 | migración oficial, geocode-paraderos, simulate-realtime | Servicio rápido. 10 paradas. Centro-Sur en <15 min |
| EX2-NS — Expreso 2 | migración oficial, simulate-realtime | Hora punta. 5 paradas. Solo mañanas N→S, tardes S→N |
| EX3 — Expreso 3 | migración oficial, simulate-realtime | Solo Sur→Norte. Ruta de retorno hora punta |
| EX5 — Expreso 5 | migración oficial, geocode-paraderos, simulate-realtime | Bidireccional diurno. 11 paradas |
| EX6 — Expreso 6 | migración oficial, simulate-realtime | Solo mañanas L-V. 7 paradas Norte→Sur |
| EX12 — Expreso 12 | migración oficial, simulate-realtime | Solo mañanas L-V. 5 paradas Centro→Sur |
| LECHUCERO — Lechucero | migración oficial, simulate-realtime | Servicio nocturno. Vie-Sáb 11:30pm-4am. 18 paradas |
| D | simulate-realtime | Servicio eliminado en la migración 20251016070646 |
| CA-301 — Corredor Azul 301 | geocode-paraderos | Solo ida, 40 paraderos con distrito. Sin horario ni frecuencia |
| CM-404 — Corredor Morado 404 | geocode-paraderos | Solo ida, 44 paraderos con distrito. Sin horario ni frecuencia |
| ALI-MATELLINI — Alimentador Matellini | geocode-paraderos | Solo ida, 12 paraderos. Sin horario ni frecuencia |

Su información se conserva en `data/fuentes/horarios_oficiales.json` y en el código original; se pueden agregar al modelo cuando haya secuencias confiables.

## Otros avisos

- El nombre del alimentador difiere: el CSV dice "Antúnez de Mayolo" y geocode-paraderos "Naranjal - Alcides Vigo".
- No se encontró en el proyecto información del **MTC**; `data_sources` está lista para registrarla (`oficial = true`).

## Siguiente paso

- Trazados (`shapes`) y `stop_times.shape_dist_traveled`: los genera `scripts/osm_2_trazados.mjs` (ver `data/osm/reporte_trazados.md`).
- Offsets de tiempo entre paradas: se calculan en el punto 3 a partir de la distancia sobre el trazado. Hasta entonces `stop_times.txt` no tiene horas y el feed no pasa un validador GTFS.
