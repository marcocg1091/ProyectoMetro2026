"""Entrada para Vercel (runtime de Python): expone el chat web de metronow/web.py como función.

Vercel crea una instancia de `handler` por solicitud; el bot se arma una vez por arranque en frío.
El disco de Vercel es de solo lectura salvo /tmp: ahí va el estado (efímero, solo para la demo).
"""
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
os.environ.setdefault("METRONOW_ESTADO", "/tmp/metronow-estado")

from metronow import config  # noqa: E402
from metronow.bot import Bot  # noqa: E402
from metronow.estado import Almacen  # noqa: E402
from metronow.feed import cargar_feed  # noqa: E402
from metronow.web import crear_manejador  # noqa: E402

_bot = Bot(feed=cargar_feed(config.RUTA_FEED), almacen=Almacen(os.environ["METRONOW_ESTADO"]))
handler = crear_manejador(_bot)
