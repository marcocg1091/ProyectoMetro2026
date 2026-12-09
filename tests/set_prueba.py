"""Lectura del set de prueba (tests/datos/set_prueba.csv)."""
import csv
from pathlib import Path

RUTA = Path(__file__).parent / "datos" / "set_prueba.csv"


def filas():
    with open(RUTA, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))
