"""Próximas salidas según el horario oficial (frequencies.txt del feed).

Solo usa intervalos que el feed publica: no estima tiempos de viaje ni llegadas. Las salidas son las del
punto de origen del servicio; si ese origen no es la estación consultada, la redacción lo dice.
"""
from __future__ import annotations

import csv
from datetime import datetime
from functools import lru_cache

from . import config


@lru_cache(maxsize=1)
def _frecuencias() -> dict[str, list[tuple[int, int, int]]]:
    def seg(h: str) -> int:
        a, b, c = (int(x) for x in h.split(":"))
        return a * 3600 + b * 60 + c

    out: dict[str, list[tuple[int, int, int]]] = {}
    try:
        with open(config.RUTA_FEED / "frequencies.txt", encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f):
                out.setdefault(r["trip_id"], []).append((seg(r["start_time"]), seg(r["end_time"]), int(r["headway_secs"])))
    except FileNotFoundError:
        return {}
    for v in out.values():
        v.sort()
    return out


def proximas(servicio: str, sentido: int, tipo_dia: str | None, momento: datetime, cuantas: int = 3) -> tuple[list[str], int | None]:
    """(["07:12", "07:16", "07:20"], 4) o ([], None) si el feed no publica el intervalo de ese servicio ese día."""
    ventanas = _frecuencias().get(f"{servicio}_{sentido}_{tipo_dia}")
    if not ventanas:
        return [], None
    ahora = momento.hour * 3600 + momento.minute * 60 + momento.second
    salidas: list[int] = []
    intervalo = None
    for ini, fin, paso in ventanas:
        if fin < ahora:
            continue
        k = max(0, -(-(ahora - ini) // paso))  # primera salida >= ahora
        t = ini + k * paso
        while t <= fin and len(salidas) < cuantas:
            if intervalo is None:
                intervalo = paso // 60
            salidas.append(t)
            t += paso
        if len(salidas) >= cuantas:
            break
    return [f"{(s // 3600) % 24}:{(s % 3600) // 60:02d}" for s in salidas], intervalo
