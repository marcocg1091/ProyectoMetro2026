"""Chat web de demostración (Demo Day): el mismo bot que WhatsApp, en una página.

Uso local:  python -m metronow.web            → http://localhost:8000
En la nube: el puerto viene de la variable PORT (Render, Railway, etc.).

La hora se puede simular para la demo (el feed se leyó el 9-dic-2026 y caduca a los 7 días;
el 9-dic es feriado). La página siempre muestra qué hora usa.
"""
from __future__ import annotations

import json
import os
import secrets
import sys
import tempfile
from datetime import datetime
from http.server import BaseHTTPRequestHandler, HTTPServer

from . import config

MAX_CUERPO = 2048
HORA_DEMO = "2026-12-15T07:10"  # martes, hora punta de la mañana, dato vigente

from .pagina_chat import PAGINA_CHAT, SERVICIOS  # noqa: E402

PAGINA = PAGINA_CHAT.replace("__HORA_DEMO__", HORA_DEMO).replace("__SERVICIOS__", json.dumps(SERVICIOS))


def _json(obj) -> bytes:
    return json.dumps(obj, ensure_ascii=False).encode("utf-8")


def atender_http(bot, metodo: str, ruta: str, cuerpo: bytes) -> tuple[int, str, bytes]:
    """Lógica HTTP común al servidor local y a la función de Vercel: (código, tipo, cuerpo)."""
    JSON = "application/json; charset=utf-8"
    ruta, _, consulta = ruta.partition("?")
    if metodo == "GET":
        if ruta == "/simulacion":
            from .pagina_simulacion import PAGINA_SIMULACION
            return 200, "text/html; charset=utf-8", PAGINA_SIMULACION.encode("utf-8")
        if ruta == "/api/simulacion/servicios":
            from .simulacion import servicios_disponibles
            return 200, JSON, _json(servicios_disponibles())
        if ruta == "/api/simulacion":
            from urllib.parse import parse_qs
            from .simulacion import datos_simulacion
            datos = datos_simulacion(parse_qs(consulta).get("trip", ["A_0_LV"])[0][:40])
            return (200, JSON, _json(datos)) if datos else (404, JSON, b'{"error":"servicio no encontrado"}')
        if ruta in ("/", "/index.html"):
            return 200, "text/html; charset=utf-8", PAGINA.encode("utf-8")
        if ruta == "/salud":
            return 200, JSON, b'{"ok":true}'
        return 404, JSON, b'{"error":"no encontrado"}'
    if metodo != "POST" or ruta != "/api/mensaje":
        return 404, JSON, b'{"error":"no encontrado"}'
    if len(cuerpo) > MAX_CUERPO:
        return 413, JSON, b'{"error":"mensaje muy largo"}'
    try:
        datos = json.loads(cuerpo or b"{}")
        texto = str(datos.get("texto", "")).strip()[:300]
        sesion = str(datos.get("sesion") or secrets.token_hex(8))[:64]
        hora = (
            datetime.fromisoformat(datos["hora"]).replace(tzinfo=config.ZONA_LIMA)
            if datos.get("hora") else datetime.now(config.ZONA_LIMA)
        )
    except (ValueError, TypeError, KeyError, AttributeError) as e:
        return 400, JSON, _json({"error": "solicitud invalida", "detalle": type(e).__name__, "largo": len(cuerpo)})
    if not texto:
        return 400, JSON, b'{"error":"mensaje vacio"}'
    respuesta = bot.atender("web:" + sesion, texto, hora)
    return 200, JSON, _json({"respuesta": respuesta, "hora": hora.isoformat()})


def crear_manejador(bot):
    class Manejador(BaseHTTPRequestHandler):
        def _atender(self, metodo):
            largo = int(self.headers.get("Content-Length", 0) or 0)
            cuerpo = self.rfile.read(min(largo, MAX_CUERPO + 1)) if largo else b""
            codigo, tipo, datos = atender_http(bot, metodo, self.path, cuerpo)
            self.send_response(codigo)
            self.send_header("Content-Type", tipo)
            self.send_header("Content-Length", str(len(datos)))
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(datos)

        def do_GET(self):
            self._atender("GET")

        def do_POST(self):
            self._atender("POST")

        def log_message(self, *args):  # sin registro de consultas en la consola
            pass

    return Manejador


def main() -> int:
    from .simulador import construir_bot

    sys.stdout.reconfigure(encoding="utf-8")
    puerto = int(os.environ.get("PORT", "8000"))
    ruta_estado = os.environ.get("METRONOW_ESTADO") or tempfile.mkdtemp(prefix="metronow-web-")
    bot = construir_bot(ruta_estado)
    print(f"TransportPublic web en http://localhost:{puerto}", flush=True)
    HTTPServer(("0.0.0.0", puerto), crear_manejador(bot)).serve_forever()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
