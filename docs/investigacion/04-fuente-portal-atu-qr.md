# Fuente: portal "Mapas QR" de la ATU

- **URL:** https://portal.atu.gob.pe/QR/
- **Leído:** 9-dic-2026, en dos pasadas. Se abrieron 16 URLs y todas respondieron HTTP 200.
- **Fecha de actualización publicada:** ninguna. La única pista es el nombre del archivo `Tarifa-Metropolitano JULIO.png`, que no dice el año.

## 1. Conclusión

1. **Es la fuente oficial más completa que tenemos para datos estáticos.** Cubre la Línea 1 y la Línea 2 del Metro, el Metropolitano y sus alimentadores, los corredores Azul, Rojo y Morado, el Cole bus y los tarifarios.
2. **No publica llegadas en tiempo real, ni ETA, ni frecuencias.** Solo publica **ventanas de horario** por día y sentido ("Lunes a sábado: 5:00 a. m. - 11:00 p. m."). En ninguna página leída apareció un "cada X min".
3. **Es HTML estático con imágenes.** No hay API, JSON ni archivos descargables. Una parte está en texto y se puede extraer con un script; otra parte (tarifas, mapas, secuencias del Metropolitano, horarios de alimentadores) está **solo en PNG** y hay que transcribirla. Las imágenes se pueden leer: el tarifario de la Línea 1 se leyó sin problema (sección 3).
4. **Completa los vacíos de `data/gtfs/`:** la Línea 1 y la Línea 2, las paradas de los corredores Rojo y Morado, horarios oficiales del CR201 (en el GTFS son una propuesta) y alimentadores que no están en el GTFS.
5. **No resuelve el riesgo número 1.** Sigue sin existir una fuente de llegadas reales. El portal sirve para la respuesta de "confianza baja" (horario programado), no para un ETA verificado.

## 2. Inventario por sistema

"Texto" significa que se puede extraer del HTML. "Imagen" significa que hay que transcribirlo del PNG.

| Sistema | Página | Paradas o estaciones | Horario por día | Frecuencia | Tarifa |
|---|---|---|---|---|---|
| **Metro Línea 1** | `MetroLima/L1/` | Imagen (`Mapa-LInea-1.png`) | **Texto:** "Lunes a sábado: 05:00 a. m. - 10:00 p. m." · "Domingo: 05:30 a. m. - 10:00 p. m." | No | Imagen, ya leída (sección 3) |
| **Metro Línea 2** | `MetroLima/L2/` | Imagen (`Mapa-Linea-2.png`) | No en texto | No | Mismo tarifario del Metro (por confirmar) |
| **Metropolitano, por estación** | `Metropolitano/<Estacion>/` (p. ej. `Naranjal/`, `Matellini/`) | **Texto:** servicios que paran ahí (Naranjal: A, B, D, EX2, EX3, EX5, EX10, EX11, SXN, SX, Lechucero) | **Texto:** horario de la ruta regular (p. ej. Regular A, Naranjal → Central: L-S 5:00-23:00, D 5:00-22:00) | No | Imagen (`Tarifarios/Metropolitano.php`) |
| **Metropolitano, por servicio** | `Metropolitano/Servicios/<Servicio>.php` | Imagen (p. ej. `EX13-NS.png`) | En las regulares, texto (Regular A, vuelta: L-S 5:35-23:00); en el EX13, nada | No | — |
| **Alimentadores del Metropolitano** | `Alimentadores/AlimentadoresSur/...`, `...Norte/`, `...LosIncas/`, `...ChimpuOcllo/`, `...Universidad/` | **Texto:** p. ej. América (AS-07), 24 paradas | **Texto:** "Terminal Matellini a Panamericana: Lunes a sábado: 05:30 a. m. - 12:00 a. m." | No | — |
| **Alimentadores con plataforma** | `Buses/index.php` | — | Imagen (`IMAGENESNUMERO1-3.png`) | Quizá en la imagen (sin revisar) | — |
| **Corredor Rojo** | `CorredorRojo/` (+ 204, 206, 209) | **Texto:** 201, 46 paradas por sentido (Calle 66 ↔ Ceres) | **Texto:** Ceres → Calle 66: L-V 4:45-22:41, S 4:50-22:30, D 5:00-22:11 | No | Tarifas integradas (sin abrir) |
| **Corredor Morado** | `CorredorMorado/` (+ 405, 406, 412, SE-09) | **Texto:** 404, 45 y 44 paradas (La Capilla ↔ La Virgen / Venus) | **Texto:** L-V 4:30-22:06, S 4:30-22:02, D 5:00-21:30 | No | Tarifas integradas (sin abrir) |
| **Corredor Azul** | `CorredorAzul/` (+ 303, 305, 336, 370, 371, SE-08) | **Texto:** 301, 46 y 41 paradas (24 de Junio ↔ Plaza Butters / El Sol) | **Texto:** 24 de Junio → Plaza Butters: L-V 4:30-10:56 (franja parcial; revisar) | No | Imagen (`Tarifarios/Corredor-Azul.php`) |
| **Cole bus** | `ColeBus/...` (3 páginas) | Sin abrir | Sin abrir | — | — |

Otros enlaces del portal que no son de horarios: Playero (temporada de verano), cicloparqueaderos, AeroDirecto, recarga, CAT, protocolos de acoso, reclamos y reglamento de usuario (PDF en SharePoint, sin abrir).

## 3. Tarifa de la Línea 1 (transcrita de la imagen)

Fuente: `https://portal.atu.gob.pe/QR/Tarifarios/imagenes/Tarifario-Metro.png`, leída el 9-dic-2026. La imagen no tiene fecha de vigencia.

| Concepto | Adulto (pasajero general) | Medio (escolares, universitarios y alumnos de institutos superiores) |
|---|---|---|
| Tarjeta | S/ 5.00 | S/ 5.00 |
| Pasaje | S/ 1.50 | S/ 0.75 |

## 4. Qué aporta frente a `data/gtfs/`

| Vacío del GTFS (ver `data/gtfs/reporte_migracion.md`) | Lo que aporta el portal |
|---|---|
| Línea 1 y Línea 2 no existen | Horario de la Línea 1 en texto; las estaciones de las dos líneas están en mapas PNG que hay que transcribir |
| CR201 con horario "propuesta 2026-11" | Horario oficial por día y sentido, en texto |
| 15 paraderos del CR201 sin ubicar | Lista oficial de 46 paradas por sentido, para validar nombres y orden |
| Corredor Azul 301 y Morado 404 solo con ida | Ida y vuelta en texto |
| Alimentador Matellini y otros sin datos | Paradas y horarios en texto (p. ej. AS-07 América) |
| Discrepancias de número de paradas en A, C, EX10, EX11, EX13 | Secuencias oficiales, pero en imagen |
| Frecuencias tomadas del CSV del prototipo anterior | **No aporta:** el portal no publica frecuencias |

## 5. Límites y riesgos de la fuente

- **Sin fecha de vigencia.** Cada dato extraído debe guardar la fecha de lectura y la URL.
- **El sitio tiene inconsistencias:** la página principal y las subpáginas enlazan versiones distintas de algunos servicios (`EX9-NS.php` frente a `X9-NS.php`, `SXN-NS-M.php` frente a `SXN-SN-M.php`), y las listas de alimentadores también difieren.
- **No hay términos de uso explícitos** para reutilizar los datos. Hay que revisar el reglamento o consultar a la ATU antes de redistribuirlos.
- **El tiempo real sigue sin fuente.** Esto se investiga aparte (deep research de validación).

## 6. Siguientes pasos

- [x] Extraer las páginas con texto (9-dic-2026).
  - Scripts: `scripts/atu_qr/01_descargar.py` y `02_extraer_texto.py`.
  - Se descargaron 383 páginas y 215 imágenes, sin errores.
  - Resultado en `data/fuentes/atu_portal_qr/`: `paradas.csv`, `horarios.csv` y `paginas.csv`.
- [x] Transcribir las imágenes clave a `data/fuentes/atu_portal_qr/transcripciones.json` (42 entradas):
  - L1 y L2.
  - Las secuencias de los 20 servicios del Metropolitano.
  - Seis tarifarios.
  - Cuatro alimentadores que solo existen en imagen.
  - La programación semanal de 22 alimentadores con plataforma. Es la única fuente con frecuencia explícita ("cada N minutos") y vale solo del 7 al 13 de diciembre.
- [x] Integrar en el GTFS con `scripts/atu_qr/03_integrar_gtfs.py`.
  - El feed pasó de 14 a 70 rutas.
  - Sigue sin horas de llegada.
  - 1 065 paradas tienen coordenadas de OpenStreetMap. De las 853 que se pudieron revisar contra el trazado de su ruta, el 98 % queda a 100 m o menos.
  - 329 de 1 521 (22 %) siguen sin coordenadas.
  - 245 de 321 viajes tienen trazado (62 trazados nuevos de OSM).
  - Detalle en `data/gtfs/reporte_integracion_atu_qr.md`.
- [x] Coordenadas de paradas desde los paraderos OSM de Lima y Callao (9-dic-2026).
- [x] Coordenadas desde los recorridos `route=bus` de OSM (9-dic-2026).
- [x] Generar `shapes.txt` desde los recorridos OSM y revisar cada parada contra el trazado de su ruta (9-dic-2026).
- [ ] Verificar en campo: 329 paradas sin coordenadas, 51 tramos marcados "revisar" y las 16 rutas sin trazado.
- [ ] Deep research sobre llegadas en tiempo real (GTFS-RT, GPS de flota, la app oficial de la Línea 1, Moovit y Google en Lima).
