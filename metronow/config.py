"""Constantes compartidas. Los nombres siguen docs/spec/glosario.md."""
import os
from datetime import timedelta, timezone
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
RUTA_FEED = Path(os.environ.get("METRONOW_FEED", RAIZ / "data" / "gtfs"))
RUTA_FERIADOS = RAIZ / "data" / "referencia" / "feriados_pe.csv"
RUTA_CONTEOS = Path(os.environ.get("METRONOW_CONTEOS", RAIZ / "data" / "conteos"))
RUTA_ESTADO = Path(os.environ.get("METRONOW_ESTADO", RAIZ / "data" / "estado"))

ZONA_LIMA = timezone(timedelta(hours=-5), "America/Lima")  # Perú no usa horario de verano
CADUCIDAD_DIAS = 7
ESTACION_NARANJAL = "MET:INDEPENDENCIA:NARANJAL"
NOMBRE_ESTACION = {ESTACION_NARANJAL: "Naranjal"}
SENTIDO_TEXTO = {0: "al sur", 1: "al norte"}
SENTIDO_POR_DEFECTO = 0
FUENTE_PORTAL = "portal de la ATU"
FUENTE_MEDICION = "esperas medidas por TransportPublic"
# Servicios del Metropolitano (BR-07). Alimentadores, corredores y metro están fuera de alcance.
PATRON_METROPOLITANO = r"(A|B|C|D|EX\d+|SX|SXN(-22A)?|LECHUCERO)"
