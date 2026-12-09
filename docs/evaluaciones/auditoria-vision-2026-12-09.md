# Auditoría de cifras · vision.md (2026-12-09)

Copia de registro. El informe completo, con la tabla de hallazgos y la lista de cifras verificadas, está en `docs/producto/auditoria-vision.md` (ruta pedida por quien encargó la auditoría).

## Veredicto

1. Las cifras de la encuesta y del GTFS son sólidas (22 verificadas), pero hay 18 problemas: 5 mal etiquetadas, 3 sin respaldo y 10 imprecisas.
2. Los tres fallos que más dañan la credibilidad ante el jurado: afirmación de "frecuencia publicada" en alimentadores del norte (contradice G y 04), rango de espera 3 a 31 min que mezcla años y muestras, y "datos cambian sin aviso" apoyado en errores de nuestro GTFS viejo.
3. Todo se corrige reetiquetando (dato, inferencia, hipótesis) y declarando denominadores; no cambia la promesa del MVP.

## Tres correcciones más urgentes

1. Línea 46: los alimentadores del norte no son "los únicos con frecuencia publicada". El portal no publica frecuencias; la única es la de buses con plataforma, vigente del 7 al 13 de diciembre.
2. Líneas 28 y 113: reescribir "21 a 29 min" y "3 a 31 min" con servicio, año, n y fuente (RPP, 26-jun-2026). Los n = 10 y n = 2 son de un solo servicio.
3. Línea 114: "14 rutas corregidas y 5 paradas quitadas" mide errores de nuestro GTFS anterior, no cambios del portal.
