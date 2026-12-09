"""Otros sistemas de la ATU (decisión del 9-dic-2026): Línea 1 y 2 del Metro, corredores y alimentadores.

Responde si la ruta opera ahora según su ventana oficial (primera y última salida, cualquier sentido)
y su horario del día. Igual que para el Metropolitano: nunca da minutos ni horas de llegada (BR-02),
y en feriado rige el horario de domingo.
"""
from __future__ import annotations

import csv
import re
from datetime import datetime
from functools import lru_cache

from . import calendario, config
from .feed import Feed, es_metropolitano
from .interprete import normalizar
from .motor import _ventana_activa, _ventanas_de_hoy, formato_fecha, formato_hora

COLORES = {"rojo": "CR", "azul": "CA", "morado": "CM", "amarillo": "CY"}


@lru_cache(maxsize=1)
def _rutas() -> dict[str, dict]:
    with open(config.RUTA_FEED / "routes.txt", encoding="utf-8", newline="") as f:
        return {r["route_id"]: r for r in csv.DictReader(f) if not es_metropolitano(r["route_id"])}


def detectar(texto: str) -> list[str]:
    """route_id de otros sistemas mencionados en el texto (vacío si no hay ninguno)."""
    t = normalizar(texto)
    rutas = _rutas()
    if re.search(r"\blinea\s*-?\s*1\b|\bl1\b|\bmetro de lima\b|\bel metro\b|\btren\b", t):
        return ["L1"]
    if re.search(r"\blinea\s*-?\s*2\b|\bl2\b", t):
        return ["L2"]
    hallados = []
    for m in re.finditer(r"\b(\d{3})\b|\bse\s*-?\s*0?(8|9)\b", t):
        corto = m.group(1) or f"SE-0{m.group(2)}"
        hallados += [rid for rid, r in rutas.items() if r["route_short_name"].upper() == corto.upper()]
    if hallados:
        return list(dict.fromkeys(hallados))
    m = re.search(r"corredor\s+(rojo|azul|morado|amarillo)", t)
    if m:
        pref = COLORES[m.group(1)]
        return [rid for rid in rutas if rid.startswith(pref)]
    m = re.search(r"\ban\s*-?\s*(\d{1,2})\b|\bas\s*-?\s*(\d{1,2})\b", t)
    if m:
        corto = f"AN-{int(m.group(1)):02d}" if m.group(1) else f"AS-{int(m.group(2)):02d}"
        hallados = [rid for rid, r in rutas.items() if r["route_short_name"].upper() == corto]
        if hallados:
            return hallados
    if "alimentador" in t:
        for rid, r in rutas.items():
            if not rid.startswith("AL-"):
                continue
            nombre = normalizar(re.sub(r"\(.*?\)", "", r["route_long_name"]).replace("Alimentador", ""))
            if nombre and re.search(rf"\b{re.escape(nombre)}\b", t):
                hallados.append(rid)
        return hallados
    return []


def _nombre(rid: str) -> tuple[str, str]:
    """(artículo, nombre): 'la Línea 1 del Metro', 'el Corredor Rojo 201'."""
    if rid in ("L1", "L2"):
        return "la", f"Línea {rid[1]} del Metro"
    return "el", _rutas()[rid]["route_long_name"]


def responder(rutas: list[str], momento: datetime, feed: Feed, pide_minutos: bool = False) -> str:
    momento = calendario.a_hora_lima(momento)
    lectura = feed.fecha_lectura
    if lectura and (momento.date() - lectura).days > config.CADUCIDAD_DIAS:
        from . import textos
        return textos.NO_SE_VENCIDO.format(fecha=formato_fecha(lectura), dias=config.CADUCIDAD_DIAS)
    partes = []
    if pide_minutos:
        partes.append("No tengo la hora de llegada: la ATU no publica la ubicación de los vehículos. Te digo lo que sí sé:")
    feriado = calendario.nombre_feriado(momento.date())
    if feriado:
        partes.append(f"Hoy es feriado ({feriado}), así que rige el horario de domingo y feriados.")
    operan, no_operan = [], []
    for rid in rutas[:8]:
        ventanas = [v for v in feed.ventanas if v.servicio == rid]
        activa = _ventana_activa(ventanas, momento)
        hoy = activa[1] if activa else momento.date()
        tramos = sorted({(v.inicio, v.fin) for v in _ventanas_de_hoy(ventanas, hoy)})
        horario = (
            "Hoy funciona " + " y ".join(f"de {formato_hora(i)} a {formato_hora(f)}" for i, f in tramos[:4]) + "."
            if tramos else "Hoy no tiene salidas programadas."
        )
        destinos = sorted({feed.destino[k] for k in feed.destino if k[0] == rid})
        hacia = f" (entre {' y '.join(destinos[:2])})" if len(destinos) >= 2 else ""
        if activa:
            art, nom = _nombre(rid)
            operan.append(f"✅ {art.capitalize()} **{nom}**{hacia} **está operando** ahora. {horario}")
        else:
            art, nom = _nombre(rid)
            no_operan.append(f"Lo siento, {art} **{nom}** no está operando ahora. {horario}")
    partes += operan + no_operan
    if no_operan and operan:
        partes.append("Te conviene tomar una de las rutas que sí están operando.")
    partes.append(
        f"Fuente: horarios del {config.FUENTE_PORTAL}, leídos el {formato_fecha(lectura)}. "
        "No doy horas de llegada para no inventarlas. Tú decides."
    )
    return "\n".join(partes)
