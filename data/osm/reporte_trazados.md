# Reporte de trazados OSM

Generado por `scripts/osm_2_trazados.mjs`. Datos © colaboradores de OpenStreetMap (ODbL).

## Resumen por recorrido

Tramos = pares de paradas consecutivas ubicadas.

| Recorrido | Relación OSM | Longitud | Tramos | Propia | Otra relación | Invertida | Recta | Paradas sin ubicar |
|---|---|---|---|---|---|---|---|---|
| SX_0 | 19947782 | 17.8 km | 5 | 5 | 0 | 0 | 0 | 0 |
| SX_1 | 19948013 | 15.1 km | 2 | 2 | 0 | 0 | 0 | 0 |
| SXN_0 | 9110133 | 9.4 km | 4 | 4 | 0 | 0 | 0 | 0 |
| SXN_1 | 9110168 | 9.4 km | 4 | 4 | 0 | 0 | 0 | 0 |
| SXN-22A_0 | 19948156 | 13.5 km | 7 | 7 | 0 | 0 | 0 | 0 |
| EX7_0 | 19931024 | 13.3 km | 4 | 4 | 0 | 0 | 0 | 0 |
| EX8_0 | 19931265 | 17.9 km | 9 | 9 | 0 | 0 | 0 | 0 |
| EX8_1 | 19931266 | 18.2 km | 9 | 9 | 0 | 0 | 0 | 0 |
| EX9_1 | 19935611 | 14.2 km | 8 | 8 | 0 | 0 | 0 | 0 |
| EX9_0 | 19934889 | 13.9 km | 8 | 8 | 0 | 0 | 0 | 0 |
| EX13_0 | 19947387 | 19.7 km | 3 | 3 | 0 | 0 | 0 | 0 |
| EX13_1 | 19947410 | 19.7 km | 2 | 2 | 0 | 0 | 0 | 0 |
| EX10_0 | 19935795 | 9.7 km | 6 | 6 | 0 | 0 | 0 | 0 |
| EX11_0 | 19938589 | 17.3 km | 6 | 6 | 0 | 0 | 0 | 0 |
| EX11_1 | 19938633 | 17.3 km | 6 | 6 | 0 | 0 | 0 | 0 |
| A_0 | 9107317 | 27.0 km | 7 | 1 | 6 | 0 | 0 | 0 |
| A_1 | 2051510 | 26.8 km | 7 | 1 | 6 | 0 | 0 | 0 |
| B_0 | 9109138 | 19.7 km | 20 | 20 | 0 | 0 | 0 | 0 |
| B_1 | 2113936 | 19.7 km | 20 | 20 | 0 | 0 | 0 | 0 |
| C_0 | 9107684 | 17.0 km | 23 | 23 | 0 | 0 | 0 | 0 |
| C_1 | 1963019 | 17.0 km | 23 | 23 | 0 | 0 | 0 | 0 |
| CR201_0 | 13707077 | 23.4 km | 34 | 34 | 0 | 0 | 0 | 10 |
| CR201_1 | — | 22.7 km | 32 | 0 | 0 | 32 | 0 | 11 |
| AL-ANTUNEZ_0 | 3708327 | 5.8 km | 11 | 11 | 0 | 0 | 0 | 2 |
| AL-ANTUNEZ_1 | 3708327 | 6.1 km | 11 | 11 | 0 | 0 | 0 | 2 |

## Relaciones OSM con problemas de datos

Se corrigen al procesar; conviene arreglarlas también en OpenStreetMap.

- 2113936 Regular B Estación Central - Chimpu Ocllo: ways ordenados al revés respecto de sus paradas (se invirtió); 1 discontinuidad(es) > 50 m (máx. 8914 m); ningún tramo cruza esos huecos
- 9107317 Regular A Naranjal - Estación Central: ways ordenados al revés respecto de sus paradas (se invirtió)
- 9109138 Regular B Chimpu Ocllo - Estación Central: ways ordenados al revés respecto de sus paradas (se invirtió)
- 19947782 Súper Expreso Naranjal - Estación 28 de Julio: ways ordenados al revés respecto de sus paradas (se invirtió); 1 discontinuidad(es) > 50 m (máx. 184 m); ningún tramo cruza esos huecos
- 19950877 Lechucero Naranjal - Matellini: ways ordenados al revés respecto de sus paradas (se invirtió)

## Detalle de tramos que no salen de la relación propia

### SX_0

- La relación OSM 19947782 tiene 1 discontinuidad(es) entre ways (máx. 184 m)

### SXN_0

- Paradas a más de 40 m de la vía: Estación Central (41 m)

### SXN-22A_0

- Paradas a más de 40 m de la vía: Estación Central (41 m)

### EX7_0

- Paradas a más de 40 m de la vía: Estación Central (41 m)

### EX8_0

- Paradas a más de 40 m de la vía: Estación Central (41 m)

### EX9_0

- Paradas a más de 40 m de la vía: Estación Central (41 m)

### EX13_0

- Paradas a más de 40 m de la vía: Estación Central (41 m)

### EX10_0

- Paradas a más de 40 m de la vía: Ramón Castilla (136 m)

### EX11_0

- Paradas a más de 40 m de la vía: Estación Central (41 m)

### A_0

- Los Incas → Naranjal: relación 19938589 (Expreso 11 Estación Los Incas - Estación Central)
- Estación Central → Javier Prado: relación 19943426 (Expreso 12 Estación Central - Estación Benavides)
- Javier Prado → Ricardo Palma: relación 19922759 (Expreso 2 Naranjal - Estación 28 de Julio)
- Ricardo Palma → Benavides: relación 19922540 (Expreso 1 Estación Central - Matelini)
- Benavides → 28 de Julio: relación 9107684 (Regular C Castilla - Matellini)
- 28 de Julio → Plaza de Flores: relación 9107684 (Regular C Castilla - Matellini)

### A_1

- Plaza de Flores → 28 de Julio: relación 1963019 (Regular C Matellini - Castilla)
- 28 de Julio → Benavides: relación 1963019 (Regular C Matellini - Castilla)
- Benavides → Ricardo Palma: relación 1963019 (Regular C Matellini - Castilla)
- Ricardo Palma → Javier Prado: relación 19931266 (Expreso 8 Estación Plaza de Flores - Estación Izaguirre)
- Javier Prado → Estación Central: relación 1963019 (Regular C Matellini - Castilla)
- Naranjal → Los Incas: relación 19938633 (Expreso 11 Estación Central - Estación Los Incas)

### B_0

- Paradas a más de 40 m de la vía: Estación Central (41 m)

### B_1

- La relación OSM 2113936 tiene 1 discontinuidad(es) entre ways (máx. 8914 m)

### CR201_0

- Paradas sin coordenadas (el tramo pasa de largo; el simulador las interpola): Calle 66, Venezuela, Óvalo La Perla, Bomberos, Haya de la Torre, Base Naval, Los Insurgentes, Canamelares, Basadre, Monumental

### CR201_1

- Ceres → Berlín: relación invertida 13707077 (Corredor Rojo 201 -> Ceres)
- Berlín → Holanda: relación invertida 13707077 (Corredor Rojo 201 -> Ceres)
- Holanda → Vista Alegre: relación invertida 13707077 (Corredor Rojo 201 -> Ceres)
- Vista Alegre → París: relación invertida 13707077 (Corredor Rojo 201 -> Ceres)
- París → Óvalo Huarochirí: relación invertida 13707077 (Corredor Rojo 201 -> Ceres)
- Óvalo Huarochirí → Flora Tristán: relación invertida 13707077 (Corredor Rojo 201 -> Ceres)
- Flora Tristán → Ingenieros: relación invertida 13707077 (Corredor Rojo 201 -> Ceres)
- Ingenieros → La Molina: relación invertida 13707077 (Corredor Rojo 201 -> Ceres)
- La Molina → Camacho: relación invertida 13707077 (Corredor Rojo 201 -> Ceres)
- Camacho → La Floresta: relación invertida 13707077 (Corredor Rojo 201 -> Ceres)
- La Floresta → Evitamiento: relación invertida 13707077 (Corredor Rojo 201 -> Ceres)
- Evitamiento → Circunvalación: relación invertida 13707077 (Corredor Rojo 201 -> Ceres)
- Circunvalación → Rosa Toro: relación invertida 13707077 (Corredor Rojo 201 -> Ceres)
- Rosa Toro → San Luis: relación invertida 13707077 (Corredor Rojo 201 -> Ceres)
- San Luis → Aviación: relación invertida 13707077 (Corredor Rojo 201 -> Ceres)
- Aviación → Guardia Civil: relación invertida 13707077 (Corredor Rojo 201 -> Ceres)
- Guardia Civil → Quiñones: relación invertida 13707077 (Corredor Rojo 201 -> Ceres)
- Quiñones → Masías: relación invertida 13707077 (Corredor Rojo 201 -> Ceres)
- Masías → Orquídeas: relación invertida 13707077 (Corredor Rojo 201 -> Ceres)
- Orquídeas → Petit Thouars: relación invertida 13707077 (Corredor Rojo 201 -> Ceres)
- Petit Thouars → Arenales: relación invertida 13707077 (Corredor Rojo 201 -> Ceres)
- Arenales → Las Palmeras: relación invertida 13707077 (Corredor Rojo 201 -> Ceres)
- Las Palmeras → Los Nogales: relación invertida 13707077 (Corredor Rojo 201 -> Ceres)
- Los Nogales → Pershing: relación invertida 13707077 (Corredor Rojo 201 -> Ceres)
- Pershing → Salaverry: relación invertida 13707077 (Corredor Rojo 201 -> Ceres)
- Salaverry → Gregorio Escobedo: relación invertida 13707077 (Corredor Rojo 201 -> Ceres)
- Gregorio Escobedo → Hospital Militar: relación invertida 13707077 (Corredor Rojo 201 -> Ceres)
- Hospital Militar → Sucre: relación invertida 13707077 (Corredor Rojo 201 -> Ceres)
- Sucre → Bartolomé Herrera: relación invertida 13707077 (Corredor Rojo 201 -> Ceres)
- Bartolomé Herrera → Universitaria: relación invertida 13707077 (Corredor Rojo 201 -> Ceres)
- Universitaria → Parque de las Leyendas: relación invertida 13707077 (Corredor Rojo 201 -> Ceres)
- Parque de las Leyendas → Rafael Escardó: relación invertida 13707077 (Corredor Rojo 201 -> Ceres)
- Paradas sin coordenadas (el tramo pasa de largo; el simulador las interpola): Monumental, Clínica, J. Borja, Faucett, José Martí, Los Insurgentes, Haya de la Torre, López Albújar, Bomberos, Óvalo La Perla, Venezuela

### AL-ANTUNEZ_0

- Paradas sin coordenadas (el tramo pasa de largo; el simulador las interpola): Amarantos, Telefónica
- Paradas a más de 40 m de la vía: Puente Camote (52 m)

### AL-ANTUNEZ_1

- Paradas sin coordenadas (el tramo pasa de largo; el simulador las interpola): Acacias, Amarantos
- Paradas a más de 40 m de la vía: Río Santa (139 m)

## Secuencia del modelo (CSV) frente a la relación OSM

Sirve para contrastar el CSV con lo mapeado en OSM. `*` = paradero de OSM que no está en el catálogo. No se cambia nada automáticamente.

### SX_0 — Súper Expreso Naranjal - Estación 28 de Julio (relación 19947782)

Coinciden exactamente.

### SX_1 — Súper Expreso Estación Aramburú - Naranjal (relación 19948013)

Coinciden exactamente.

### SXN_0 — Súper Expreso Norte (Original) (relación 9110133)

Coinciden exactamente.

### SXN_1 — Súper Expreso Norte (Reversa) (relación 9110168)

Coinciden exactamente.

### SXN-22A_0 — Súper Expreso Norte (22 de Agosto) (relación 19948156)

Coinciden exactamente.

### EX7_0 — Expreso 7 Estación Tomás Valle - Estación Angamos (relación 19931024)

Coinciden exactamente.

### EX8_0 — Expreso 8 Estación Izaguirre - Estación Plaza de Flores (relación 19931265)

Coinciden exactamente.

### EX8_1 — Expreso 8 Estación Plaza de Flores - Estación Izaguirre (relación 19931266)

Coinciden exactamente.

### EX9_1 — Expreso 9 Estación Plaza de Flores - Estación UNI (relación 19935611)

Coinciden exactamente.

### EX9_0 — Expreso 9 Estación UNI - Estación Benavides (relación 19934889)

- **Modelo (9):** UNI → Caquetá → España → Estación Central → Javier Prado → Canaval y Moreyra → Angamos → Benavides → Plaza de Flores
- **OSM (6):** UNI → Caquetá → Canadá → Canaval y Moreyra → Angamos → Benavides
- En el modelo pero no en OSM: España, Estación Central, Javier Prado, Plaza de Flores
- En OSM pero no en el modelo: Canadá

### EX13_0 — Expreso 13 Chimpu Ocllo - Estación Central (relación 19947387)

Coinciden exactamente.

### EX13_1 — Expreso 13 Estación Central - Chimpu Ocllo (relación 19947410)

Coinciden exactamente.

### EX10_0 — Expreso 10 Naranjal - Estación Central (relación 19935795)

Coinciden exactamente.

### EX11_0 — Expreso 11 Estación Los Incas - Estación Central (relación 19938589)

Coinciden exactamente.

### EX11_1 — Expreso 11 Estación Central - Estación Los Incas (relación 19938633)

Coinciden exactamente.

### A_0 — Regular A Naranjal - Estación Central (relación 9107317)

- **Modelo (8):** Los Incas → Naranjal → Estación Central → Javier Prado → Ricardo Palma → Benavides → 28 de Julio → Plaza de Flores
- **OSM (16):** Naranjal → Izaguirre → Pacífico → Independencia → Los Jazmines → Tomás Valle → El Milagro → Honorio Delgado → UNI → Parque del Trabajo → Caquetá → Ramón Castilla → Tacna → Jirón de la Unión → Colmena → Estación Central
- En el modelo pero no en OSM: Los Incas, Javier Prado, Ricardo Palma, Benavides, 28 de Julio, Plaza de Flores
- En OSM pero no en el modelo: Izaguirre, Pacífico, Independencia, Los Jazmines, Tomás Valle, El Milagro, Honorio Delgado, UNI, Parque del Trabajo, Caquetá, Ramón Castilla, Tacna, Jirón de la Unión, Colmena

### A_1 — Regular A Estación Central - Naranjal (relación 2051510)

- **Modelo (8):** Plaza de Flores → 28 de Julio → Benavides → Ricardo Palma → Javier Prado → Estación Central → Naranjal → Los Incas
- **OSM (16):** Estación Central → Colmena → Jirón de la Unión → Tacna → Ramón Castilla → Caquetá → Parque del Trabajo → UNI → Honorio Delgado → El Milagro → Tomás Valle → Los Jazmines → Independencia → Pacífico → Izaguirre → Naranjal
- En el modelo pero no en OSM: Plaza de Flores, 28 de Julio, Benavides, Ricardo Palma, Javier Prado, Los Incas
- En OSM pero no en el modelo: Colmena, Jirón de la Unión, Tacna, Ramón Castilla, Caquetá, Parque del Trabajo, UNI, Honorio Delgado, El Milagro, Tomás Valle, Los Jazmines, Independencia, Pacífico, Izaguirre

### B_0 — Regular B Chimpu Ocllo - Estación Central (relación 9109138)

Coinciden exactamente.

### B_1 — Regular B Estación Central - Chimpu Ocllo (relación 2113936)

Coinciden exactamente.

### C_0 — Regular C Castilla - Matellini (relación 9107684)

Coinciden exactamente.

### C_1 — Regular C Matellini - Castilla (relación 1963019)

Coinciden exactamente.

### CR201_0 — Corredor Rojo 201 -> Ceres (relación 13707077)

- **Modelo (45):** Calle 66 → Venezuela → Óvalo La Perla → Bomberos → Haya de la Torre → Base Naval → Los Insurgentes → Canamelares → Honda → Rafael Escardó → Parque de las Leyendas → Universitaria → Bartolomé Herrera → Sucre → Hospital Militar → Gregorio Escobedo → Salaverry → Javier Prado → Las Flores → Los Cedros → Las Palmeras → Basadre → Parodi → Orquídeas → Masías → Nicolás Arriola → Guardia Civil → Aviación → San Luis → Rosa Toro → Circunvalación → Jockey → Universidad de Lima → Camacho → Los Frutales → La Molina → Ingenieros → Flora Tristán → Óvalo Huarochirí → Monumental → París → Vista Alegre → Holanda → Berlín → Ceres
- **OSM (37):** La Marina* → Honda → Rafael Escardó → Parque de las Leyendas → Universitaria → Bartolomé Herrera → Sucre → Hospital Militar → Gregorio Escobedo → Salaverry → Javier Prado → Las Flores → Los Cedros → Los Sauces* → Arenales → Petit Thouars → Parodi → Masías → Nicolás Arriola → Guardia Civil → Aviación → San Luis → Rosa Toro → Circunvalación → Jockey → Universidad de Lima → Camacho → Los Frutales → La Molina → Ingenieros → Flora Tristán → Óvalo Huarochirí → París → Vista Alegre → Holanda → Berlín → Ceres
- En el modelo pero no en OSM: Calle 66, Venezuela, Óvalo La Perla, Bomberos, Haya de la Torre, Base Naval, Los Insurgentes, Canamelares, Las Palmeras, Basadre, Orquídeas, Monumental
- En OSM pero no en el modelo: La Marina*, Los Sauces*, Arenales, Petit Thouars

### AL-ANTUNEZ_0 — Alimentadora Norte Antúnez de Mayolo (relación 3708327)

- **Modelo (14):** Galeano → Las Palmeras → Amarantos → Telefónica → Plaza Vea → Mercado Covida → Telefónica 2 → Universitaria → San Francisco → 12 de Octubre → Puente Camote → Alcides Vigo → Coopip → Nísperos
- **OSM (26):** Terminal Naranjal - Antúnez de Mayolo* → Galeano → Las Palmeras → Tritoma* → Plaza Vea → Mercado Covida → Telefónica 2 → Universitaria → San Francisco → 12 de Octubre → Puente Camote → Alcides Vigo → Coopip → Nísperos → Coopip → Santa Rosa → Puente Camote → 12 de Octubre → San Francisco → Río Santa → Telefónica 2 → Mercado Covida → Plaza Vea → Pasionarias* → Las Palmeras → Galeano
- En el modelo pero no en OSM: Amarantos, Telefónica
- En OSM pero no en el modelo: Terminal Naranjal - Antúnez de Mayolo*, Tritoma*, Santa Rosa, Río Santa, Pasionarias*

### AL-ANTUNEZ_1 — Alimentadora Norte Antúnez de Mayolo (relación 3708327)

- **Modelo (14):** Nísperos → Coopip → Santa Rosa → Puente Camote → 12 de Octubre → San Francisco → Río Santa → Telefónica 2 → Mercado Covida → Plaza Vea → Acacias → Amarantos → Las Palmeras → Galeano
- **OSM (26):** Terminal Naranjal - Antúnez de Mayolo* → Galeano → Las Palmeras → Tritoma* → Plaza Vea → Mercado Covida → Telefónica 2 → Universitaria → San Francisco → 12 de Octubre → Puente Camote → Alcides Vigo → Coopip → Nísperos → Coopip → Santa Rosa → Puente Camote → 12 de Octubre → San Francisco → Río Santa → Telefónica 2 → Mercado Covida → Plaza Vea → Pasionarias* → Las Palmeras → Galeano
- En el modelo pero no en OSM: Acacias, Amarantos
- En OSM pero no en el modelo: Terminal Naranjal - Antúnez de Mayolo*, Tritoma*, Universitaria, Alcides Vigo, Pasionarias*

