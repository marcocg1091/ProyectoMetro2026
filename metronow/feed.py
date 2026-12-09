"""Carga del feed GTFS de data/gtfs/ (TASK-002).

Fuente de verdad de qué servicios paran en qué estación y sentido: trips.txt + stop_times.txt (S-A1, BR-07).
Las ventanas de operación vienen de ventanas_operacion.txt y son la salida desde el origen (BR-01).
"""
from __future__ import annotations

import csv
import re
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

from . import config


def hora_a_segundos(texto: str) -> int:
    h, m, s = (int(x) for x in texto.split(":"))
    return h * 3600 + m * 60 + s


def es_metropolitano(servicio: str) -> bool:
    return re.fullmatch(config.PATRON_METROPOLITANO, servicio) is not None


@dataclass(frozen=True)
class Ventana:
    servicio: str
    sentido: int | None  # None: el portal no dice a qué sentido aplica (S-A5: aplica a los dos)
    tipo_dia: str
    inicio: int  # segundos desde la medianoche del día de servicio; puede pasar de 24 h
    fin: int
    origen_ventana: str  # texto | imagen | imagen_interpretada
    fecha_lectura: date


@dataclass
class Feed:
    nombres_servicio: dict[str, str] = field(default_factory=dict)
    nombres_parada: dict[str, str] = field(default_factory=dict)
    paradas: dict[tuple[str, int], set[str]] = field(default_factory=dict)
    estacion_origen: dict[tuple[str, int], str] = field(default_factory=dict)
    destino: dict[tuple[str, int], str] = field(default_factory=dict)
    ventanas: list[Ventana] = field(default_factory=list)

    def servicios_que_paran(self, estacion: str, sentido: int) -> list[str]:
        """Servicios con ventana que paran en la estación en ese sentido, según el feed."""
        con_ventana = {v.servicio for v in self.ventanas}
        return sorted(
            s
            for (s, d), ps in self.paradas.items()
            if d == sentido and estacion in ps and s in con_ventana and es_metropolitano(s)
        )

    def ventanas_de(self, servicio: str, sentido: int) -> list[Ventana]:
        return [v for v in self.ventanas if v.servicio == servicio and v.sentido in (sentido, None)]

    def para_en(self, servicio: str, sentido: int, estacion: str) -> bool:
        return estacion in self.paradas.get((servicio, sentido), set())

    def existe(self, servicio: str) -> bool:
        """Solo servicios del Metropolitano: el resto está fuera de alcance (BR-07)."""
        return servicio in self.nombres_servicio and es_metropolitano(servicio)

    @property
    def fecha_lectura(self) -> date | None:
        """La lectura más antigua de las ventanas: es la que manda para la caducidad (BR-05)."""
        return min((v.fecha_lectura for v in self.ventanas), default=None)


def _leer(ruta: Path) -> list[dict[str, str]]:
    with open(ruta, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def cargar_feed(ruta: Path | str = config.RUTA_FEED) -> Feed:
    ruta = Path(ruta)
    feed = Feed()
    for r in _leer(ruta / "routes.txt"):
        feed.nombres_servicio[r["route_id"]] = r["route_short_name"] or r["route_id"]
    for r in _leer(ruta / "stops.txt"):
        feed.nombres_parada[r["stop_id"]] = r["stop_name"]

    viajes: dict[str, tuple[str, int, str]] = {}
    for r in _leer(ruta / "trips.txt"):
        viajes[r["trip_id"]] = (r["route_id"], int(r["direction_id"]), r["trip_headsign"])

    secuencias: dict[str, list[tuple[int, str]]] = {}
    for r in _leer(ruta / "stop_times.txt"):
        secuencias.setdefault(r["trip_id"], []).append((int(r["stop_sequence"]), r["stop_id"]))

    for trip_id, (servicio, sentido, destino) in viajes.items():
        seq = [p for _, p in sorted(secuencias.get(trip_id, []))]
        if not seq:
            continue
        clave = (servicio, sentido)
        feed.paradas.setdefault(clave, set()).update(seq)
        feed.estacion_origen.setdefault(clave, feed.nombres_parada.get(seq[0], seq[0]))
        feed.destino.setdefault(clave, destino)

    vistas = set()
    for r in _leer(ruta / "ventanas_operacion.txt"):
        if r["origen"] == "programacion_semanal_plataforma":
            continue  # S-A5: fuera de la V1
        sentido = viajes[r["trip_id"]][1] if r["trip_id"] in viajes else None
        v = Ventana(
            servicio=r["route_id"],
            sentido=sentido,
            tipo_dia=r["service_id"],
            inicio=hora_a_segundos(r["start_time"]),
            fin=hora_a_segundos(r["end_time"]),
            origen_ventana=r["origen"],
            fecha_lectura=date.fromisoformat(r["leido"]),
        )
        clave = (v.servicio, v.sentido, v.tipo_dia, v.inicio, v.fin)
        if clave in vistas:  # filas duplicadas (EX2_0_LV) se unifican
            continue
        vistas.add(clave)
        feed.ventanas.append(v)
    return feed
