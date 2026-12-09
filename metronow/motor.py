"""Motor determinista (TASK-004): BR-01, BR-04 mínima, BR-05 y BR-07.

Función pura: no lee el reloj, no usa red ni modelo. Nunca calcula minutos hasta el próximo bus
ni la hora de paso por Naranjal (BR-02).
"""
from __future__ import annotations

import re
from datetime import date, datetime
from typing import Callable

from . import calendario, config, salidas
from .feed import Feed, Ventana
from .modelos import DESCONOCIDO, Alternativa, Consulta, Rango, ResultadoMotor

BuscarRango = Callable[[str, int, datetime], "Rango | None"]


def formato_hora(segundos: int) -> str:
    h, m = divmod(segundos // 60, 60)
    return f"{h % 24}:{m:02d}"


def formato_fecha(dia: date) -> str:
    return dia.strftime("%d-%m-%Y")


def _ventana_activa(ventanas: list[Ventana], momento: datetime) -> tuple[Ventana, date] | None:
    for dia in calendario.candidatos_dia_servicio(momento):
        seg = calendario.segundos_desde(dia, momento)
        for v in ventanas:
            if calendario.dia_semana(dia) in calendario.dias_de_tipo(v.tipo_dia) and calendario.dentro(v.inicio, v.fin, seg):
                return v, dia
    return None


def _ventanas_de_hoy(ventanas: list[Ventana], hoy: date) -> list[Ventana]:
    return sorted(
        (v for v in ventanas if calendario.dia_semana(hoy) in calendario.dias_de_tipo(v.tipo_dia)), key=lambda v: v.inicio
    )


def _cifras(*textos: object) -> set[str]:
    cifras: set[str] = set()
    for t in textos:
        for n in re.findall(r"\d+", str(t)):
            cifras.add(str(int(n)))
    return cifras


def resolver(
    consulta: Consulta,
    momento: datetime,
    feed: Feed,
    buscar_rango: BuscarRango | None = None,
) -> ResultadoMotor:
    momento = calendario.a_hora_lima(momento)
    estacion = consulta.estacion or config.ESTACION_NARANJAL
    sentido = config.SENTIDO_POR_DEFECTO if consulta.sentido is None else consulta.sentido
    servicio = consulta.servicio
    res = ResultadoMotor(
        servicio=servicio,
        estacion=estacion,
        sentido=sentido,
        estado="no_entendido",
        fuente=config.FUENTE_PORTAL,
        fecha_lectura=feed.fecha_lectura,
    )

    if res.fecha_lectura and (momento.date() - res.fecha_lectura).days > config.CADUCIDAD_DIAS:
        res.estado, res.vencido = "vencido", True
    elif servicio in (None, DESCONOCIDO) or not feed.existe(servicio):
        res.estado = "no_entendido"
    elif not feed.para_en(servicio, sentido, estacion) or not feed.ventanas_de(servicio, sentido):
        res.estado = "no_para_en_estacion"
    else:
        ventanas = feed.ventanas_de(servicio, sentido)
        activa = _ventana_activa(ventanas, momento)
        hoy = activa[1] if activa else momento.date()
        del_dia = _ventanas_de_hoy(ventanas, hoy)
        res.estado = "operando" if activa else "no_operando"
        res.dia_servicio = hoy
        res.feriado = calendario.nombre_feriado(hoy)
        res.tipo_dia = (activa[0] if activa else (del_dia[0] if del_dia else ventanas[0])).tipo_dia
        res.ventanas_del_dia = [(formato_hora(v.inicio), formato_hora(v.fin)) for v in del_dia]
        res.origen_ventana = (activa[0] if activa else (del_dia[0] if del_dia else ventanas[0])).origen_ventana
        res.estacion_origen = feed.estacion_origen.get((servicio, sentido))
        res.sale_de_estacion = res.estacion_origen == config.NOMBRE_ESTACION.get(estacion)
        res.destino = feed.destino.get((servicio, sentido))
        if activa:
            res.proximas, res.intervalo_min = salidas.proximas(servicio, sentido, res.tipo_dia, momento)
        if buscar_rango:
            res.rango = buscar_rango(servicio, sentido, momento)

    # Alternativas: solo si el dato está vigente (BR-04, BR-05). En feriado rige el horario de domingo.
    if res.estado != "vencido":
        for otro in feed.servicios_que_paran(estacion, sentido):
            if otro == servicio:
                continue
            activa = _ventana_activa(feed.ventanas_de(otro, sentido), momento)
            if not activa:
                continue
            origen = feed.estacion_origen.get((otro, sentido), "")
            res.alternativas.append(
                Alternativa(
                    servicio=otro,
                    destino=feed.destino.get((otro, sentido), ""),
                    fin_ventana=formato_hora(activa[0].fin),
                    estacion_origen=origen,
                    sale_de_estacion=origen == config.NOMBRE_ESTACION.get(estacion),
                    origen_ventana=activa[0].origen_ventana,
                    rango=buscar_rango(otro, sentido, momento) if buscar_rango else None,
                )
            )

    rangos = [res.rango] + [a.rango for a in res.alternativas]
    res.cifras_permitidas = _cifras(
        servicio or "",
        res.destino or "",
        res.estacion_origen or "",
        *(h for par in res.ventanas_del_dia for h in par),
        *res.proximas,
        res.intervalo_min or "",
        formato_fecha(res.fecha_lectura) if res.fecha_lectura else "",
        config.CADUCIDAD_DIAS,
        *(f"{a.servicio} {a.destino} {a.fin_ventana} {a.estacion_origen}" for a in res.alternativas),
        *(f"{r.minimo} {r.maximo} {r.n} {formato_fecha(r.desde)} {formato_fecha(r.hasta)}" for r in rangos if r),
    )
    return res
