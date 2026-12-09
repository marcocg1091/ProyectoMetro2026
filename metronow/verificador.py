"""Verificador de cifras (TASK-006, BR-13): la barrera contra el tiempo estimado.

Toda cifra de la respuesta, en dígitos o en palabras, tiene que estar en cifras_permitidas.
Además falla cualquier "llega en", "en N min" o "próximo bus" seguido de una cifra.
"""
from __future__ import annotations

import re
import unicodedata

_PALABRAS = {
    "cero": 0, "uno": 1, "dos": 2, "tres": 3, "cuatro": 4, "cinco": 5, "seis": 6, "siete": 7, "ocho": 8,
    "nueve": 9, "diez": 10, "once": 11, "doce": 12, "trece": 13, "catorce": 14, "quince": 15,
    "dieciseis": 16, "diecisiete": 17, "dieciocho": 18, "diecinueve": 19, "veinte": 20, "veinticinco": 25,
    "treinta": 30, "cuarenta": 40, "cincuenta": 50, "sesenta": 60, "noventa": 90, "cien": 100,
}
_FRASES = {"media hora": 30, "cuarto de hora": 15, "un par de minutos": 2, "unos minutos": -1, "pocos minutos": -1}
# Se aplican sobre el texto con las cifras en palabras ya convertidas a dígitos. Una cifra permitida
# (por ejemplo el 3 de "EX3") no basta para pasar: lo que delata un tiempo estimado es la construcción.
_PATRONES_ETA = [
    r"\d+\s*(?:min|minutos|mins)\b",       # cualquier cantidad de minutos (salvo el rango, que se quita antes)
    r"\b(?:llega|llegan|llegara|pasa|pasara|sale|viene)\b[^.\n]{0,25}?\ben\b[^.\n]{0,15}?\d",
    r"proximo\s+bus\D{0,20}\d",
    r"dentro\s+de\D{0,10}\d",
    r"\bmedia hora\b|\bcuarto de hora\b|\bunos minutos\b|\bpocos minutos\b",
]
_RANGO_PROPIO = r"entre \d+ y \d+ min\b|una cada \d+ minutos"  # rango medido (BR-03) e intervalo del horario oficial


def _normalizar(texto: str) -> str:
    t = unicodedata.normalize("NFD", texto.lower())
    return "".join(c for c in t if unicodedata.category(c) != "Mn")


def cifras_en(texto: str) -> list[str]:
    t = _normalizar(texto)
    encontradas = [str(int(n)) for n in re.findall(r"\d+", t)]
    for frase, valor in _FRASES.items():
        if frase in t:
            encontradas.append(str(valor))
            t = t.replace(frase, " ")
    for palabra in re.findall(r"[a-z]+", t):
        if palabra in _PALABRAS:
            encontradas.append(str(_PALABRAS[palabra]))
    return encontradas


def verificar_cifras(texto: str, cifras_permitidas: set[str]) -> tuple[bool, list[str]]:
    """Devuelve (ok, problemas). Si no es ok, la respuesta no se envía y se usa la plantilla."""
    problemas = [f"cifra no permitida: {c}" for c in cifras_en(texto) if c not in cifras_permitidas]
    t = _normalizar(texto)
    t = re.sub(r"[a-z]+", lambda m: str(_PALABRAS[m.group(0)]) if m.group(0) in _PALABRAS else m.group(0), t)
    t = re.sub(_RANGO_PROPIO, " ", t)
    problemas += [f"frase de tiempo estimado: {p}" for p in _PATRONES_ETA if re.search(p, t)]
    return (not problemas, problemas)
