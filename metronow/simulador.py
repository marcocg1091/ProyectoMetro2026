"""Simulador de consola: conversa con el bot sin WhatsApp (DP-6).

Uso:
  python -m metronow.simulador
  python -m metronow.simulador --hora 2026-12-15T07:10
  python -m metronow.simulador --hora 2026-12-15T07:10 --mensaje "¿pasa el B?"
"""
from __future__ import annotations

import argparse
import os
import sys
import tempfile
from datetime import datetime

from . import config
from .bot import Bot
from .estado import Almacen
from .feed import cargar_feed


def construir_bot(ruta_estado) -> Bot:
    bot = Bot(feed=cargar_feed(config.RUTA_FEED), almacen=Almacen(ruta_estado))
    if os.environ.get("METRONOW_LLM") == "claude":
        from . import llm

        llm.conectar(bot)
    try:
        from .rango import buscador_desde_conteos

        bot.buscar_rango = buscador_desde_conteos()
    except ImportError:
        pass
    return bot


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Simulador de TransportPublic")
    p.add_argument("--hora", help="Hora fija de Lima, ISO (por defecto, el reloj)")
    p.add_argument("--numero", default="+51999000000", help="Número simulado (solo se guarda su hash)")
    p.add_argument("--mensaje", action="append", help="Mensajes a enviar sin modo interactivo")
    p.add_argument("--guardar", action="store_true", help="Guardar estado en data/estado/ (por defecto, temporal)")
    a = p.parse_args(argv)
    sys.stdout.reconfigure(encoding="utf-8")

    ruta = config.RUTA_ESTADO if a.guardar else tempfile.mkdtemp(prefix="metronow-")
    bot = construir_bot(ruta)

    def hora():
        return datetime.fromisoformat(a.hora).replace(tzinfo=config.ZONA_LIMA) if a.hora else datetime.now(config.ZONA_LIMA)

    if a.mensaje:
        for m in a.mensaje:
            print(f"> {m}\n{bot.atender(a.numero, m, hora())}\n")
        return 0
    print("TransportPublic (simulador). Escribe tu consulta; 'salir' para terminar.\n")
    while True:
        try:
            m = input("> ").strip()
        except EOFError:
            break
        if m.lower() in ("salir", "exit", "q"):
            break
        if m:
            print(bot.atender(a.numero, m, hora()) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
