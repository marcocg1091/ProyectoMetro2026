"""Contratos entre piezas (PRD, sección 4.2). Nombres de docs/spec/glosario.md."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, datetime

INTENCIONES = ("operando", "conviene", "minutos", "fuera_alcance", "otro_tema")
ESTADOS = ("operando", "no_operando", "no_para_en_estacion", "vencido", "feriado", "no_entendido")
DESCONOCIDO = "desconocido"


@dataclass
class Consulta:
    texto_original: str
    estacion: str | None = None
    servicio: str | None = None  # route_id, None si no se nombró, DESCONOCIDO si no existe
    sentido: int | None = None
    intencion: str = "operando"
    faltante: list[str] = field(default_factory=list)
    hora_consulta: datetime | None = None  # la pone el código, nunca el modelo


@dataclass(frozen=True)
class Rango:
    """Intervalo entre buses medido (DP-3 provisional): percentiles 25 y 75."""
    minimo: int
    maximo: int
    n: int
    desde: date
    hasta: date


@dataclass(frozen=True)
class Alternativa:
    servicio: str
    destino: str
    fin_ventana: str  # HH:MM
    estacion_origen: str
    sale_de_estacion: bool
    origen_ventana: str
    rango: Rango | None = None


@dataclass
class ResultadoMotor:
    servicio: str | None
    estacion: str
    sentido: int
    estado: str
    dia_servicio: date | None = None
    tipo_dia: str | None = None
    ventanas_del_dia: list[tuple[str, str]] = field(default_factory=list)  # (HH:MM, HH:MM)
    estacion_origen: str | None = None
    sale_de_estacion: bool = True
    destino: str | None = None
    origen_ventana: str | None = None
    alternativas: list[Alternativa] = field(default_factory=list)
    rango: Rango | None = None
    fuente: str = ""
    fecha_lectura: date | None = None
    vencido: bool = False
    feriado: str = ""  # nombre del feriado si el día de servicio es feriado (rige horario de domingo)
    proximas: list[str] = field(default_factory=list)  # próximas salidas del horario oficial (H:MM)
    intervalo_min: int | None = None  # intervalo publicado en el horario oficial
    cifras_permitidas: set[str] = field(default_factory=set)
