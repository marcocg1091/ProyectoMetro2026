"""Datos para la SIMULACIÓN ILUSTRATIVA de buses (página /simulacion).

Muestra cómo se vería TransportPublic si la ATU publicara el GPS de los buses. No es dato en vivo y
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


INTERVALO_SUPUESTO = {"metropolitano": 480, "metro": 360, "corredor": 600, "alimentador": 720}  # supuesto si el feed no trae intervalo


def sistema(route_id: str) -> str:
    if route_id in ("L1", "L2"):
        return "metro"
    if route_id[:2] in ("CR", "CA", "CM", "CY"):
        return "corredor"
    if route_id.startswith("AL-"):
        return "alimentador"
    return "metropolitano"


@lru_cache(maxsize=1)
def _base():
    paradas = {r["stop_id"]: r for r in _leer("stops.txt")}
    viajes = {r["trip_id"]: r for r in _leer("trips.txt")}
    rutas = {r["route_id"]: r for r in _leer("routes.txt")}
    secuencias: dict[str, list] = {}
    for r in _leer("stop_times.txt"):
        secuencias.setdefault(r["trip_id"], []).append(r)
    frecuencias: dict[str, list] = {}
    for r in _leer("frequencies.txt"):
        frecuencias.setdefault(r["trip_id"], []).append(r)
    ventanas: dict[str, list] = {}
    for r in _leer("ventanas_operacion.txt"):
        ventanas.setdefault(r["route_id"], []).append(r)
    return paradas, viajes, secuencias, frecuencias, rutas, ventanas


def servicios_disponibles() -> list[dict]:
    """Un viaje por ruta y sentido (de preferencia de lunes a viernes) que tenga trazado y paradas."""
    paradas, viajes, secuencias, frecuencias, rutas, ventanas = _base()
    elegido: dict[tuple, dict] = {}
    for trip_id, v in viajes.items():
        if not v.get("shape_id") or trip_id not in secuencias or v["route_id"] not in ventanas:
            continue
        clave = (v["route_id"], v["direction_id"])
        rank = 0 if v["service_id"] == "LV" else 1
        if clave not in elegido or rank < elegido[clave]["_rank"]:
            elegido[clave] = {"_rank": rank, "trip_id": trip_id, "route_id": v["route_id"], "sentido": int(v["direction_id"]),
                              "servicio": rutas[v["route_id"]]["route_short_name"] or v["route_id"], "destino": v["trip_headsign"],
                              "sistema": sistema(v["route_id"]),
                              "para_naranjal": any(x["stop_id"] == config.ESTACION_NARANJAL for x in secuencias[trip_id]),
                              "ventanas": [[w["desde"], w["hasta"]] for w in _salidas(v | {"trip_id": trip_id}, frecuencias, ventanas)[0]]}
    orden = {"metropolitano": 0, "metro": 1, "corredor": 2, "alimentador": 3}
    salida = [{k: x for k, x in e.items() if k != "_rank"} for e in elegido.values()]
    return sorted(salida, key=lambda x: (orden[x["sistema"]], x["route_id"], x["sentido"]))


def _segundos(hhmmss: str) -> int:
    h, m, s = (int(x) for x in hhmmss.split(":"))
    return h * 3600 + m * 60 + s


def _salidas(trip: dict, frecuencias: dict, ventanas: dict) -> tuple[list[dict], bool]:
    """(salidas, intervalo_supuesto). Usa frequencies.txt; si no hay, la ventana oficial con un intervalo supuesto."""
    if trip["trip_id"] in frecuencias:
        unicas = sorted({(_segundos(f["start_time"]), _segundos(f["end_time"]), int(f["headway_secs"])) for f in frecuencias[trip["trip_id"]]})
        return [{"desde": a, "hasta": b, "intervalo": c} for a, b, c in unicas], False
    filas = [w for w in ventanas.get(trip["route_id"], []) if w["trip_id"] in ("", trip["trip_id"])]
    del_dia = [w for w in filas if w["service_id"] == trip["service_id"]] or filas
    paso = INTERVALO_SUPUESTO[sistema(trip["route_id"])]
    unicas = sorted({(_segundos(w["start_time"]), _segundos(w["end_time"])) for w in del_dia})
    return [{"desde": a, "hasta": b, "intervalo": paso} for a, b in unicas], True


def _dist_estaciones(estaciones: list[dict], puntos: list[tuple]) -> None:
    """Completa solo las distancias que el feed no trae: punto del trazado más cercano entre la anterior y la siguiente conocidas."""
    import math
    if not puntos:
        return
    k = math.cos(math.radians(puntos[0][1]))
    conocidas = [e["dist"] if not e.pop("_falta") else None for e in estaciones]
    for i, e in enumerate(estaciones):
        if conocidas[i] is not None:
            continue
        lo = max([d for d in conocidas[:i] if d is not None], default=0.0)
        hi = min([d for d in conocidas[i + 1:] if d is not None], default=puntos[-1][3])
        cand = [p for p in puntos if lo <= p[3] <= hi] or puntos
        mejor = min(cand, key=lambda p: (p[1] - e["lat"]) ** 2 + ((p[2] - e["lon"]) * k) ** 2)
        e["dist"] = conocidas[i] = max(lo, mejor[3])


def datos_simulacion(trip_id: str) -> dict | None:
    paradas, viajes, secuencias, frecuencias, rutas, ventanas = _base()
    v = viajes.get(trip_id)
    if not v or not v.get("shape_id") or trip_id not in secuencias:
        return None
    shape_id = v["shape_id"]
    puntos = [
        (int(r["shape_pt_sequence"]), float(r["shape_pt_lat"]), float(r["shape_pt_lon"]), float(r["shape_dist_traveled"] or 0))
        for r in _leer("shapes.txt") if r["shape_id"] == shape_id
    ]
    puntos.sort()
    estaciones = []
    for st in sorted(secuencias[trip_id], key=lambda r: int(r["stop_sequence"])):
        p = paradas.get(st["stop_id"], {})
        estaciones.append({
            "id": st["stop_id"], "nombre": p.get("stop_name", st["stop_id"]),
            "lat": float(p.get("stop_lat") or 0), "lon": float(p.get("stop_lon") or 0),
            "dist": float(st["shape_dist_traveled"] or 0), "_falta": not st["shape_dist_traveled"],
        })
    _dist_estaciones(estaciones, puntos)
    salidas, supuesto = _salidas(v, frecuencias, ventanas)
    return {
        "trip_id": trip_id, "route_id": v["route_id"], "sistema": sistema(v["route_id"]),
        "servicio": rutas[v["route_id"]]["route_short_name"] or v["route_id"], "nombre": rutas[v["route_id"]]["route_long_name"],
        "destino": v["trip_headsign"],
        "trazado": [[la, lo, d] for _, la, lo, d in puntos],
        "estaciones": estaciones,
        "salidas": salidas,
        "intervalo_supuesto": supuesto,
        "supuestos": SUPUESTOS,
        "fuente": "Trazado, paradas y ventanas de operación: feed GTFS de TransportPublic (portal QR de la ATU y OpenStreetMap, leído el 09-12-2026).",
    }
