"""Orquestador (TASK-008): aviso → interpretación → aclaración → motor → redacción → verificador.

`atender()` es lo único que llaman los canales (simulador, WhatsApp). Devuelve un solo mensaje.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Callable

from . import calendario, otros, textos
from .feed import Feed, es_metropolitano
from .estado import VIGENCIA_ACLARACION, Almacen
from .interprete import interpretar_consulta
from .modelos import DESCONOCIDO, Consulta, ResultadoMotor
from .motor import BuscarRango, resolver
from .redaccion import redactar
from .verificador import verificar_cifras

Interpretador = Callable[[str, set[str]], Consulta]
Redactor = Callable[[ResultadoMotor, Consulta], str]


@dataclass
class Bot:
    feed: Feed
    almacen: Almacen
    buscar_rango: BuscarRango | None = None
    interpretar: Interpretador = interpretar_consulta
    redactor: Redactor | None = None  # None: plantilla por código
    servicios: set[str] = field(init=False)

    def __post_init__(self):
        self.servicios = {s for s in self.feed.nombres_servicio if es_metropolitano(s)}

    def atender(self, numero: str, texto: str, momento: datetime) -> str:
        momento = calendario.a_hora_lima(momento)
        estado = self.almacen.obtener(numero)
        aviso = "" if estado.aviso_enviado else textos.AVISO_PRIVACIDAD + "\n\n"
        estado.aviso_enviado = True

        consulta = self.interpretar(texto, self.servicios)
        consulta.hora_consulta = momento  # la hora la pone el código, nunca el modelo

        if consulta.servicio in (None, DESCONOCIDO) and consulta.intencion != "fuera_alcance":
            rutas = otros.detectar(texto)  # Línea 1 y 2, corredores y alimentadores
            if rutas:
                estado.aclaracion_hasta, estado.intencion_pendiente = None, None
                respuesta = otros.responder(rutas, momento, self.feed, pide_minutos=consulta.intencion == "minutos")
                return self._cerrar(estado, momento, texto, consulta, None, aviso + respuesta, "otros_sistemas")

        if estado.aclaracion_vigente(momento):
            # Respuesta a la única aclaración (BR-10): se conserva la intención original.
            if consulta.intencion == "operando" and estado.intencion_pendiente:
                consulta.intencion = estado.intencion_pendiente
            estado.aclaracion_hasta, estado.intencion_pendiente = None, None
            if consulta.faltante or consulta.servicio is None:
                return self._cerrar(estado, momento, texto, consulta, None, aviso + textos.NO_SE_NO_ENTENDIDO, "aclaracion_fallida")
        elif consulta.faltante:
            estado.aclaracion_hasta = (momento + VIGENCIA_ACLARACION).isoformat()
            estado.intencion_pendiente = consulta.intencion
            return self._cerrar(estado, momento, texto, consulta, None, aviso + textos.ACLARACION_SERVICIO, "aclaracion")

        resultado = resolver(consulta, momento, self.feed, self.buscar_rango)
        respuesta, via = self._redactar(resultado, consulta)
        return self._cerrar(estado, momento, texto, consulta, resultado, aviso + respuesta, via)

    def _redactar(self, resultado: ResultadoMotor, consulta: Consulta) -> tuple[str, str]:
        if self.redactor:
            try:
                propuesta = self.redactor(resultado, consulta)
                ok, _ = verificar_cifras(propuesta, resultado.cifras_permitidas)
                if ok:
                    return propuesta, "modelo"
            except Exception:  # cualquier falla del modelo cae a la plantilla
                pass
        plantilla = redactar(resultado, consulta)
        if verificar_cifras(plantilla, resultado.cifras_permitidas)[0]:
            return plantilla, "plantilla"
        return textos.ERROR_SEGURO, "error_seguro"  # BR-13: una respuesta que no pasa no se envía

    def _cerrar(self, estado, momento, texto, consulta, resultado, respuesta, via) -> str:
        self.almacen.guardar(estado)
        self.almacen.registrar(
            estado,
            momento,
            texto=texto,
            servicio=consulta.servicio,
            sentido=consulta.sentido,
            intencion=consulta.intencion,
            estado_motor=resultado.estado if resultado else None,
            via=via,
            respuesta=respuesta,
        )
        return respuesta
