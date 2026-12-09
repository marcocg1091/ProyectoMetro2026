"""Intérprete de consultas por reglas (TASK-007). Texto libre → Consulta, sin modelo.

No calcula nada: la hora la pone el código que llama (bot.py). Valores por defecto de S-A6.
"""
from __future__ import annotations

import re
import unicodedata

from . import config
from .modelos import DESCONOCIDO, Consulta

NUMEROS = {"uno": 1, "dos": 2, "tres": 3, "cinco": 5, "seis": 6, "siete": 7, "ocho": 8, "nueve": 9,
           "diez": 10, "once": 11, "doce": 12, "trece": 13}

# Estaciones del Metropolitano distintas de Naranjal que alguien puede decir que "está en".
OTRAS_ESTACIONES = (
    "estacion central", "central", "matellini", "canaval", "plaza de flores", "28 de julio", "javier prado",
    "angamos", "ricardo palma", "benavides", "aramburu", "independencia", "los incas", "izaguirre",
    "pacifico", "tomas valle", "el milagro", "honorio delgado", "uni", "parque del trabajo", "caqueta",
    "dos de mayo", "quilca", "espana", "colmena", "tacna", "jiron de la union", "chimpu ocllo",
    "22 de agosto", "balta", "chabuca granda", "tupac amaru", "estadio nacional", "mexico", "canada",
)

_MINUTOS = r"cuant[oa]|minutos?|\bmin\b|demora|falta|llega|tarda|cada cuanto|a que hora|hora de llegada|\beta\b"
_CONVIENE = r"convien|espero|esperar|esperarlo|mejor|otra opcion|alternativ|cambio|cambiar|tomo otro|que hago|me voy"
_TRANSPORTE = r"bus|pasa|metropolitano|expreso|servicio|ruta|llega|opera|carro|naranjal|troncal|estacion|paradero"


def normalizar(texto: str) -> str:
    t = unicodedata.normalize("NFD", texto.lower())
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    t = re.sub(r"\b(" + "|".join(NUMEROS) + r")\b", lambda m: str(NUMEROS[m.group(1)]), t)
    return re.sub(r"\s+", " ", t).strip()


def _servicio(original: str, t: str) -> str | None:
    if re.search(r"lechucer", t):
        return "LECHUCERO"
    if re.search(r"\bsxn\s*-?\s*22|22 de agosto|super ?expreso norte 22", t):
        return "SXN-22A"
    if re.search(r"\bsxn\b|super ?expreso norte|\bsx norte\b", t):
        return "SXN"
    if re.search(r"\bsx\b|super ?expreso\b", t):
        return "SX"
    m = re.search(r"\b(?:ex|expreso|x)\s*-?\s*(\d{1,2})\b", t)
    if m:
        return f"EX{int(m.group(1))}"
    m = re.search(r"\b(?:el|la|ruta|regular|servicio|bus|linea)\s+([a-z])\b", t)
    if m:
        return m.group(1).upper()
    m = re.search(r"(?<![\w'])([A-D])(?![\w'])(?!\s+(?:qu[eé]|la|las|el|los)\b)", original)  # letra suelta en mayúscula: "¿pasa el B?", "B a esta hora"
    if m:
        return m.group(1)
    return None


def _otra_estacion(t: str) -> bool:
    for e in OTRAS_ESTACIONES:
        if re.search(rf"\b(?:estoy en|desde|en la estacion|en estacion|en)\s+(?:la\s+)?(?:estacion\s+)?{re.escape(e)}\b", t):
            if not re.search(rf"\b(?:a|hacia|rumbo a|para|hasta)\s+(?:la\s+)?(?:estacion\s+)?{re.escape(e)}\b", t):
                return True
    return False


def interpretar_consulta(texto: str, servicios_validos: set[str] | None = None) -> Consulta:
    t = normalizar(texto)
    c = Consulta(texto_original=texto, estacion=config.ESTACION_NARANJAL)

    sin_nombres = re.sub(r"super ?expreso norte|\bsx norte\b", " ", t)  # "norte" del nombre no es sentido
    if re.search(r"\bnorte\b", sin_nombres):
        c.sentido = 1
    elif re.search(r"\bsur\b", sin_nombres):
        c.sentido = 0
    else:
        c.sentido = config.SENTIDO_POR_DEFECTO

    servicio = _servicio(texto, t)
    if servicio and servicios_validos is not None and servicio not in servicios_validos:
        servicio = DESCONOCIDO
    c.servicio = servicio

    if _otra_estacion(t):
        c.intencion = "fuera_alcance"
        return c
    if re.search(_MINUTOS, t):
        c.intencion = "minutos"
    elif re.search(_CONVIENE, t):
        c.intencion = "conviene"
    elif servicio is None and not re.search(_TRANSPORTE, t):
        c.intencion = "otro_tema"
        return c
    else:
        c.intencion = "operando"

    if servicio is None:
        c.faltante = ["servicio"]
    return c
