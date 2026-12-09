"""Datos para la SIMULACIÓN ILUSTRATIVA de buses (página /simulacion).

Muestra cómo se vería MetroNow si la ATU publicara el GPS de los buses. No es dato en vivo y
no la usa el bot: el chat sigue sin dar tiempos estimados (BR-02).

Datos reales (del feed GTFS):  trazado de la ruta (shapes.txt), estaciones y su distancia sobre
el trazado (stop_times.txt), ventana e intervalo entre salidas (frequencies.txt; heredado del GTFS
anterior, por verificar).
Supuestos de la simulación (no medidos): velocidad entre estaciones, tiempo detenido en cada
estación, ocupación y buses fuera de servicio. Se declaran en SUPUESTOS y se muestran en la página.
"""
from __future__ import annotations

import csv
from functools import lru_cache

from . import config
from .feed import es_metropolitano

SUPUESTOS = {
    "velocidad_kmh": 22,  # supuesto: velocidad media entre estaciones en carril exclusivo, no medida
    "detencion_s": 30,  # supuesto: tiempo detenido en cada estación
    "prob_fuera_servicio": 0.06,  # supuesto: 6 % de los buses simulados aparecen fuera de servicio
}


def _leer(nombre: str):
    with open(config.RUTA_FEED / nombre, encoding="utf-8", newline="") as f:
        yield from csv.DictReader(f)


@lru_cache(maxsize=1)
def _base():
    paradas = {r["stop_id"]: r for r in _leer("stops.txt")}
    viajes = {r["trip_id"]: r for r in _leer("trips.txt")}
    secuencias: dict[str, list] = {}
    for r in _leer("stop_times.txt"):
        secuencias.setdefault(r["trip_id"], []).append(r)
    frecuencias: dict[str, list] = {}
    for r in _leer("frequencies.txt"):
        frecuencias.setdefault(r["trip_id"], []).append(r)
    return paradas, viajes, secuencias, frecuencias


def servicios_disponibles() -> list[dict]:
    """Viajes de lunes a viernes que paran en Naranjal y tienen trazado e intervalos."""
    _, viajes, secuencias, frecuencias = _base()
    salida = []
    for trip_id, v in viajes.items():
        if not trip_id.endswith("_LV") or trip_id not in frecuencias or not v.get("shape_id"):
            continue
        if not es_metropolitano(v["route_id"]):
            continue
        if any(s["stop_id"] == config.ESTACION_NARANJAL for s in secuencias.get(trip_id, [])):
            salida.append({"trip_id": trip_id, "servicio": v["route_id"], "destino": v["trip_headsign"]})
    return sorted(salida, key=lambda x: (x["servicio"], x["trip_id"]))


def _segundos(hhmmss: str) -> int:
    h, m, s = (int(x) for x in hhmmss.split(":"))
    return h * 3600 + m * 60 + s


def datos_simulacion(trip_id: str) -> dict | None:
    paradas, viajes, secuencias, frecuencias = _base()
    v = viajes.get(trip_id)
    if not v or trip_id not in frecuencias:
        return None
    shape_id = v["shape_id"]
    puntos = [
        (int(r["shape_pt_sequence"]), float(r["shape_pt_lat"]), float(r["shape_pt_lon"]), float(r["shape_dist_traveled"] or 0))
        for r in _leer("shapes.txt") if r["shape_id"] == shape_id
    ]
    puntos.sort()
    estaciones = []
    for s in sorted(secuencias[trip_id], key=lambda r: int(r["stop_sequence"])):
        p = paradas.get(s["stop_id"], {})
        estaciones.append({
            "id": s["stop_id"], "nombre": p.get("stop_name", s["stop_id"]),
            "lat": float(p.get("stop_lat") or 0), "lon": float(p.get("stop_lon") or 0),
            "dist": float(s["shape_dist_traveled"] or 0),
        })
    return {
        "trip_id": trip_id, "servicio": v["route_id"], "destino": v["trip_headsign"],
        "trazado": [[la, lo, d] for _, la, lo, d in puntos],
        "estaciones": estaciones,
        "salidas": [
            {"desde": _segundos(f["start_time"]), "hasta": _segundos(f["end_time"]), "intervalo": int(f["headway_secs"])}
            for f in frecuencias[trip_id]
        ],
        "supuestos": SUPUESTOS,
        "fuente": "Trazado, estaciones e intervalos: feed GTFS de MetroNow (portal QR de la ATU y OpenStreetMap, leído el 09-12-2026; intervalos heredados del GTFS anterior, por verificar).",
    }
