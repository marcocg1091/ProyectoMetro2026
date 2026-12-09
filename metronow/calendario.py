"""Día de servicio, tipos de día y feriados (TASK-003; supuestos S-A3, S-A4, S-A5)."""
from __future__ import annotations

import csv
from datetime import date, datetime, timedelta
from functools import lru_cache

from . import config

_DIAS = {"LUN": 0, "MAR": 1, "MIE": 2, "JUE": 3, "VIE": 4, "SAB": 5, "DOM": 6}


def dias_de_tipo(tipo_dia: str) -> set[int]:
    """Días de la semana (0 = lunes) que cubre un service_id: LV, SAB, DOM o un rango como VIE-SAB o SAB-MAR."""
    if tipo_dia == "LV":
        return {0, 1, 2, 3, 4}
    partes = tipo_dia.split("-")
    if len(partes) == 1:
        return {_DIAS[partes[0]]}
    a, b = _DIAS[partes[0]], _DIAS[partes[1]]
    dias, d = {a}, a
    while d != b:  # rango con vuelta de semana (SAB-MAR = sáb, dom, lun, mar)
        d = (d + 1) % 7
        dias.add(d)
    return dias


def a_hora_lima(momento: datetime) -> datetime:
    if momento.tzinfo is None:
        return momento.replace(tzinfo=config.ZONA_LIMA)
    return momento.astimezone(config.ZONA_LIMA)


def segundos_desde(dia: date, momento: datetime) -> int:
    """Segundos entre la medianoche del día de servicio y el momento (puede pasar de 24 h)."""
    medianoche = datetime(dia.year, dia.month, dia.day, tzinfo=config.ZONA_LIMA)
    return int((momento - medianoche).total_seconds())


def candidatos_dia_servicio(momento: datetime) -> list[date]:
    """El día calendario y el anterior: las horas mayores a 24:00 pertenecen al día de servicio anterior."""
    hoy = momento.date()
    return [hoy, hoy - timedelta(days=1)]


def dentro(inicio: int, fin: int, segundos: int) -> bool:
    """Límites inclusivos (S-A3): a las 9:00 en punto una ventana que termina a las 9:00 sigue operando."""
    return inicio <= segundos <= fin


@lru_cache(maxsize=1)
def _feriados() -> frozenset[date]:
    with open(config.RUTA_FERIADOS, encoding="utf-8", newline="") as f:
        return frozenset(date.fromisoformat(r["fecha"]) for r in csv.DictReader(f))


def es_feriado(dia: date) -> bool:
    return dia in _feriados()


@lru_cache(maxsize=1)
def _nombres_feriados() -> dict[date, str]:
    with open(config.RUTA_FERIADOS, encoding="utf-8", newline="") as f:
        return {date.fromisoformat(r["fecha"]): r["nombre"] for r in csv.DictReader(f)}


def nombre_feriado(dia: date) -> str:
    return _nombres_feriados().get(dia, "")


def dia_semana(dia: date) -> int:
    """Día de la semana que rige el horario (0 = lunes). En feriado rige el horario de domingo (decisión del 9-dic-2026)."""
    return 6 if es_feriado(dia) else dia.weekday()
