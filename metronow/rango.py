"""Rango a partir de llegadas medidas (TASK-009; BR-03 y DP-3 provisional).

- Un intervalo es el tiempo entre dos llegadas consecutivas del mismo servicio y sentido, dentro de la
  misma sesión de conteo y solo si ese servicio y sentido estaban cubiertos (AC-06.3).
- Se muestra un rango si hay al menos 20 intervalos en la franja de una hora de la consulta, medidos en los
  últimos 28 días. El rango son los percentiles 25 y 75, redondeados al minuto.
- No es un tiempo estimado: describe lo medido (texto "intervalo entre buses medido").
"""
from __future__ import annotations

import csv
import statistics
from dataclasses import dataclass
from datetime import datetime, timedelta
from pathlib import Path

from . import calendario, config
from .modelos import Rango

MIN_INTERVALOS = 20
VENTANA_DIAS = 28


@dataclass(frozen=True)
class SesionConteo:
    sesion_id: str
    estacion: str
    inicio: datetime
    fin: datetime | None
    medidor: str
    cubiertos: frozenset[tuple[str, int]]


@dataclass(frozen=True)
class LlegadaMedida:
    sesion_id: str
    servicio: str
    sentido: int
    hora: datetime
    medidor: str


def _hora(texto: str) -> datetime:
    return calendario.a_hora_lima(datetime.fromisoformat(texto))


def parsear_cubiertos(texto: str) -> frozenset[tuple[str, int]]:
    """'SX:0,EX2:0' → {('SX', 0), ('EX2', 0)}. Sin ':' se asume sentido 0."""
    pares = set()
    for item in filter(None, (x.strip() for x in texto.replace(";", ",").split(","))):
        servicio, _, sentido = item.partition(":")
        pares.add((servicio.upper(), int(sentido or 0)))
    return frozenset(pares)


def leer_sesiones(ruta: Path) -> list[SesionConteo]:
    archivo = ruta / "sesiones.csv"
    if not archivo.exists():
        return []
    with open(archivo, encoding="utf-8", newline="") as f:
        return [
            SesionConteo(
                r["sesion_id"], r["estacion"], _hora(r["inicio"]), _hora(r["fin"]) if r["fin"] else None,
                r["medidor"], parsear_cubiertos(r["cubiertos"]),
            )
            for r in csv.DictReader(f)
        ]


def leer_llegadas(ruta: Path) -> list[LlegadaMedida]:
    archivo = ruta / "llegadas.csv"
    if not archivo.exists():
        return []
    with open(archivo, encoding="utf-8", newline="") as f:
        return [
            LlegadaMedida(r["sesion_id"], r["servicio"], int(r["sentido"]), _hora(r["hora"]), r["medidor"])
            for r in csv.DictReader(f)
        ]


def intervalos(sesiones: list[SesionConteo], llegadas: list[LlegadaMedida]) -> dict[tuple[str, int], list[tuple[datetime, float]]]:
    """(servicio, sentido) → [(hora de la segunda llegada, minutos desde la anterior)]."""
    por_sesion = {s.sesion_id: s for s in sesiones}
    grupos: dict[tuple[str, str, int], list[datetime]] = {}
    for ll in llegadas:
        s = por_sesion.get(ll.sesion_id)
        if s is None or (ll.servicio, ll.sentido) not in s.cubiertos:
            continue
        grupos.setdefault((ll.sesion_id, ll.servicio, ll.sentido), []).append(ll.hora)
    resultado: dict[tuple[str, int], list[tuple[datetime, float]]] = {}
    for (_, servicio, sentido), horas in grupos.items():
        horas.sort()
        for a, b in zip(horas, horas[1:]):
            resultado.setdefault((servicio, sentido), []).append((b, (b - a).total_seconds() / 60))
    return resultado


def calcular_rango(datos: list[tuple[datetime, float]], momento: datetime) -> Rango | None:
    desde = momento - timedelta(days=VENTANA_DIAS)
    franja = [(h, m) for h, m in datos if desde <= h <= momento and h.hour == momento.hour]
    if len(franja) < MIN_INTERVALOS:
        return None
    q1, _, q3 = statistics.quantiles([m for _, m in franja], n=4, method="inclusive")
    fechas = [h.date() for h, _ in franja]
    return Rango(minimo=round(q1), maximo=round(q3), n=len(franja), desde=min(fechas), hasta=max(fechas))


def buscador_desde_conteos(ruta: Path | str = config.RUTA_CONTEOS):
    ruta = Path(ruta)
    datos = intervalos(leer_sesiones(ruta), leer_llegadas(ruta))

    def buscar(servicio: str, sentido: int, momento: datetime) -> Rango | None:
        return calcular_rango(datos.get((servicio, sentido), []), momento)

    return buscar
