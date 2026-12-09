"""Redacción por plantilla (TASK-005). Solo usa campos del ResultadoMotor y los textos de textos.py.

Es también el respaldo cuando la redacción con modelo no pasa el verificador (BR-13).
"""
from __future__ import annotations

from . import config, textos
from .modelos import Alternativa, Consulta, ResultadoMotor
from .motor import formato_fecha


def _lista(items: list[str]) -> str:
    if len(items) <= 1:
        return "".join(items)
    return ", ".join(items[:-1]) + " y " + items[-1]


def _nombre(servicio: str) -> str:
    return "Lechucero" if servicio == "LECHUCERO" else servicio


def _alternativas(res: ResultadoMotor) -> str:
    if not res.alternativas:
        return f"Desde Naranjal, rumbo {config.SENTIDO_TEXTO[res.sentido]}, ahora no opera ningún otro servicio según el horario oficial."
    grupos: dict[tuple[str, str], list[Alternativa]] = {}
    for a in res.alternativas:
        clave = (a.destino, "" if a.sale_de_estacion else a.estacion_origen)
        grupos.setdefault(clave, []).append(a)
    partes = []
    for (destino, origen), alts in grupos.items():
        nota = f"a {destino}" + (f"; sale de {origen}, antes de Naranjal" if origen else "")
        partes.append(f"{_lista([_nombre(a.servicio) for a in alts])} ({nota})")
    return f"Desde Naranjal, rumbo {config.SENTIDO_TEXTO[res.sentido]}, **ahora operan:** " + "; ".join(partes) + "."


def _horario(res: ResultadoMotor) -> str:
    if not res.ventanas_del_dia:
        return "hoy no tiene horario"
    tramos = [f"de {i} a {f}" for i, f in res.ventanas_del_dia]
    return "hoy " + _lista(tramos)


def _linea_servicio(res: ResultadoMotor) -> str:
    s = _nombre(res.servicio or "")
    imagen = f" {textos.IMAGEN}" if res.origen_ventana and res.origen_ventana.startswith("imagen") else ""
    if res.estado == "operando":
        cab = f"El **{s} está operando** ahora, rumbo a {res.destino}."
    else:
        cab = f"Lo siento, el **{s} no está operando** ahora" + (" porque hoy es feriado." if res.feriado and not res.ventanas_del_dia else ".")
    if not res.ventanas_del_dia:
        return f"{cab} Hoy no tiene salidas programadas."
    if res.sale_de_estacion:
        detalle = f"Su horario de salida desde Naranjal es {_horario(res)}{imagen}."
    else:
        detalle = textos.ORIGEN_DISTINTO.format(origen=res.estacion_origen, horario=_horario(res))
        if imagen:
            detalle = detalle[:-1] + imagen + "."
    return f"{cab} {detalle}"


def _fuente(res: ResultadoMotor) -> str:
    linea = f"Fuente: horarios del {config.FUENTE_PORTAL}, leídos el {formato_fecha(res.fecha_lectura)}"
    if res.rango or any(a.rango for a in res.alternativas):
        linea += f"; intervalos: {config.FUENTE_MEDICION}"
    return linea + f". {textos.CIERRE}"


def _sugerencia(res: ResultadoMotor) -> str:
    """BR-04 versión mínima: nunca afirma que una alternativa llega antes sin un rango que lo respalde."""
    s = _nombre(res.servicio or "")
    if res.estado == "no_para_en_estacion":
        return "Te conviene tomar una de las alternativas de arriba: sí paran en Naranjal y están operando." if res.alternativas else ""
    if res.estado == "no_operando":
        if res.alternativas:
            return f"Para no perder tiempo esperando el {s}, te conviene tomar una de las alternativas de arriba: sí están operando ahora."
        return ""
    if res.alternativas and not (res.rango and all(a.rango for a in res.alternativas)):
        return "No tengo datos para saber cuál pasa antes: el horario oficial no lo dice."
    return ""


def redactar(res: ResultadoMotor, consulta: Consulta) -> str:
    if res.estado == "vencido":
        return textos.NO_SE_VENCIDO.format(fecha=formato_fecha(res.fecha_lectura), dias=config.CADUCIDAD_DIAS)
    if consulta.intencion == "fuera_alcance":
        return textos.FUERA_ALCANCE
    if consulta.intencion == "otro_tema":
        return textos.OTRO_TEMA
    if res.estado == "no_entendido":
        return textos.NO_SE_NO_ENTENDIDO
    s = _nombre(res.servicio or "")
    partes: list[str] = []
    if res.feriado:
        partes.append(textos.FERIADO.format(nombre=res.feriado))
    if consulta.intencion == "minutos":
        partes.append(textos.PIDE_MINUTOS.format(servicio=s))
    if res.estado == "no_para_en_estacion":
        partes.append(textos.NO_PARA.format(servicio=s, sentido=config.SENTIDO_TEXTO[res.sentido]))
    else:
        partes.append(_linea_servicio(res))
        if res.estado == "operando" or consulta.intencion == "minutos":
            if res.rango:
                r = res.rango
                partes.append(
                    textos.RANGO.format(
                        minimo=r.minimo, maximo=r.maximo, n=r.n, desde=formato_fecha(r.desde), hasta=formato_fecha(r.hasta)
                    )
                )
            else:
                partes.append(textos.SIN_DATO_ESPERA.format(servicio=s))
    partes.append(_alternativas(res))
    sug = _sugerencia(res)
    if sug:
        partes.append(sug)
    partes.append(_fuente(res))
    return "\n".join(partes)
