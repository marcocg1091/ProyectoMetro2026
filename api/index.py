"""Entrada para Vercel (runtime de Python): el chat web de metronow/web.py como aplicación WSGI.

El bot se arma una vez por arranque en frío. El disco de Vercel es de solo lectura salvo /tmp:
ahí va el estado (efímero, solo para la demo).
"""
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from metronow import config  # noqa: E402
from metronow.bot import Bot  # noqa: E402
from metronow.estado import Almacen  # noqa: E402
from metronow.feed import cargar_feed  # noqa: E402
from metronow.web import MAX_CUERPO, atender_http  # noqa: E402

_ESTADO = os.environ.get("METRONOW_ESTADO", "/tmp/metronow-estado")
_bot = None
_RAZONES = {200: "OK", 400: "Bad Request", 404: "Not Found", 413: "Payload Too Large", 500: "Internal Server Error"}


def app(environ, start_response):
    global _bot
    if _bot is None:
        _bot = Bot(feed=cargar_feed(config.RUTA_FEED), almacen=Almacen(_ESTADO))
    try:
        largo = int(environ.get("CONTENT_LENGTH") or 0)
    except ValueError:
        largo = 0
    cuerpo = environ["wsgi.input"].read(min(largo, MAX_CUERPO + 1)) if largo else b""
    codigo, tipo, datos = atender_http(_bot, environ.get("REQUEST_METHOD", "GET"), environ.get("PATH_INFO", "/"), cuerpo)
    start_response(f"{codigo} {_RAZONES.get(codigo, '')}", [
        ("Content-Type", tipo), ("Content-Length", str(len(datos))), ("X-Content-Type-Options", "nosniff"), ("Cache-Control", "no-store"),
    ])
    return [datos]
