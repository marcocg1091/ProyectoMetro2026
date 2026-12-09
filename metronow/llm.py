"""Adaptador opcional de Claude (TASK-010): interpreta y redacta con Claude Haiku 5.5.

Se activa con METRONOW_LLM=claude, el paquete `anthropic` instalado y credenciales
(`ant auth login` o ANTHROPIC_API_KEY). Si algo falla, el bot sigue con reglas y plantilla.
El modelo nunca calcula: la interpretación pasa al motor y la redacción pasa por verificar_cifras() (BR-13).
"""
from __future__ import annotations

import json
from dataclasses import asdict
from datetime import date

from . import config
from .interprete import interpretar_consulta
from .modelos import DESCONOCIDO, INTENCIONES, Consulta, ResultadoMotor
from .redaccion import redactar

MODELO = "claude-haiku-5-5"

ESQUEMA_CONSULTA = {
    "type": "object",
    "properties": {
        "servicio": {"type": ["string", "null"], "description": "Código del servicio (A, B, D, EX2, SX, SXN, SXN-22A, LECHUCERO...) o null"},
        "sentido": {"type": "integer", "enum": [0, 1], "description": "0 = rumbo al sur (por defecto), 1 = rumbo al norte"},
        "intencion": {"type": "string", "enum": list(INTENCIONES)},
        "otra_estacion": {"type": "boolean", "description": "true si el pasajero dice estar en una estación distinta de Naranjal"},
    },
    "required": ["servicio", "sentido", "intencion", "otra_estacion"],
    "additionalProperties": False,
}

SISTEMA_INTERPRETAR = (
    "Extraes datos de mensajes de pasajeros del Metropolitano de Lima que esperan en el Terminal Naranjal. "
    "No respondes al pasajero. intencion: 'operando' (si pasa u opera), 'conviene' (si le conviene esperar o cambiar), "
    "'minutos' (cuánto falta, cada cuánto pasa, a qué hora llega), 'fuera_alcance' (otra estación), "
    "'otro_tema' (nada que ver con el transporte). 'Súper expreso norte' es SXN; 'súper expreso' es SX; "
    "'expreso N' es EXN. Si no nombra un servicio, servicio es null. El sentido es 0 salvo que diga norte."
)

SISTEMA_REDACTAR = (
    "Reescribes, en español claro y breve para WhatsApp, una respuesta ya calculada sobre el Metropolitano. "
    "Usa solo los datos del JSON y del borrador. No agregues ninguna cifra, hora, minuto ni fecha que no esté en ellos. "
    "Nunca digas cuándo llega un bus ni en cuántos minutos. Mantén la fuente, la fecha de lectura y el cierre 'Tú decides.' "
    "Responde solo con el texto del mensaje."
)


def _cliente():
    import anthropic  # opcional: solo si METRONOW_LLM=claude

    return anthropic.Anthropic()


def _texto(respuesta) -> str:
    if respuesta.stop_reason == "refusal":
        raise RuntimeError("el modelo declinó la solicitud")
    return next(b.text for b in respuesta.content if b.type == "text")


def crear_interpretador(cliente=None):
    cliente = cliente or _cliente()

    def interpretar(texto: str, servicios_validos: set[str]) -> Consulta:
        try:
            r = cliente.messages.create(
                model=MODELO,
                max_tokens=1024,
                system=SISTEMA_INTERPRETAR,
                output_config={"effort": "low", "format": {"type": "json_schema", "schema": ESQUEMA_CONSULTA}},
                messages=[{"role": "user", "content": texto}],
            )
            datos = json.loads(_texto(r))
        except Exception:
            return interpretar_consulta(texto, servicios_validos)  # respaldo por reglas
        servicio = (datos["servicio"] or "").upper().replace(" ", "") or None
        if servicio and servicio not in servicios_validos:
            servicio = DESCONOCIDO
        c = Consulta(
            texto_original=texto,
            estacion=config.ESTACION_NARANJAL,
            servicio=servicio,
            sentido=datos["sentido"],
            intencion="fuera_alcance" if datos["otra_estacion"] else datos["intencion"],
        )
        if servicio is None and c.intencion in ("operando", "conviene", "minutos"):
            c.faltante = ["servicio"]
        return c

    return interpretar


def _json(res: ResultadoMotor) -> str:
    d = asdict(res)
    d.pop("cifras_permitidas")
    return json.dumps(d, ensure_ascii=False, default=lambda x: x.isoformat() if isinstance(x, date) else str(x))


def crear_redactor(cliente=None):
    cliente = cliente or _cliente()

    def redactor(res: ResultadoMotor, consulta: Consulta) -> str:
        borrador = redactar(res, consulta)
        r = cliente.messages.create(
            model=MODELO,
            max_tokens=1024,
            system=SISTEMA_REDACTAR,
            output_config={"effort": "low"},
            messages=[{"role": "user", "content": f"Consulta: {consulta.texto_original}\nDatos: {_json(res)}\nBorrador:\n{borrador}"}],
        )
        return _texto(r)  # bot.py lo verifica; si falla, envía el borrador

    return redactor


def conectar(bot) -> None:
    """Activa el modelo en un Bot. Si el SDK o las credenciales faltan, deja reglas y plantilla."""
    try:
        cliente = _cliente()
    except Exception as e:
        print(f"[llm] Claude no disponible ({type(e).__name__}); sigo con reglas y plantilla.")
        return
    bot.interpretar = crear_interpretador(cliente)
    bot.redactor = crear_redactor(cliente)
