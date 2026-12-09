"""Adaptador de la WhatsApp Cloud API oficial (TASK-011, DP-6). Solo biblioteca estándar.

Variables de entorno: WA_TOKEN, WA_PHONE_ID, WA_VERIFY_TOKEN, WA_APP_SECRET y, opcional, WA_GRAPH_VERSION
(por defecto v21.0; verificar la versión vigente en la documentación de Meta antes del alta).

Uso: python -m metronow.whatsapp --puerto 8080   (detrás de un túnel HTTPS para el webhook de Meta)
Nunca Evolution API ni Baileys (PRD, sección 8: Nunca).
"""
from __future__ import annotations

import argparse
import hashlib
import hmac
import json
import os
import re
import sys
import urllib.request
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

from . import config, textos


def verificar_suscripcion(query: str, verify_token: str) -> str | None:
    """GET de verificación del webhook: devuelve el challenge si el token coincide."""
    q = parse_qs(query)
    if q.get("hub.mode") == ["subscribe"] and q.get("hub.verify_token") == [verify_token]:
        return q.get("hub.challenge", [""])[0]
    return None


def firma_valida(cuerpo: bytes, cabecera: str | None, app_secret: str) -> bool:
    if not cabecera or not cabecera.startswith("sha256="):
        return False
    esperado = hmac.new(app_secret.encode(), cuerpo, hashlib.sha256).hexdigest()
    return hmac.compare_digest(esperado, cabecera.removeprefix("sha256="))


def extraer_mensajes(carga: dict) -> list[dict]:
    """[{numero, texto (None si no es texto), hora (Lima)}] a partir del POST de Meta."""
    mensajes = []
    for entrada in carga.get("entry", []):
        for cambio in entrada.get("changes", []):
            for m in cambio.get("value", {}).get("messages", []):
                hora = datetime.fromtimestamp(int(m["timestamp"]), tz=timezone.utc).astimezone(config.ZONA_LIMA)
                texto = m.get("text", {}).get("body") if m.get("type") == "text" else None
                mensajes.append({"numero": m["from"], "texto": texto, "hora": hora})
    return mensajes


def a_formato_whatsapp(texto: str) -> str:
    """WhatsApp usa *negrita* con un asterisco."""
    return re.sub(r"\*\*(.+?)\*\*", r"*\1*", texto)


def enviar(numero: str, texto: str, token: str, phone_id: str, version: str = "v21.0") -> None:
    cuerpo = json.dumps({
        "messaging_product": "whatsapp", "to": numero, "type": "text",
        "text": {"body": a_formato_whatsapp(texto), "preview_url": False},
    }).encode()
    req = urllib.request.Request(
        f"https://graph.facebook.com/{version}/{phone_id}/messages",
        data=cuerpo,
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=10) as r:
        r.read()


def procesar(carga: dict, bot, enviar_fn) -> int:
    """Atiende cada mensaje con el bot y responde un solo mensaje por consulta. Devuelve cuántos respondió."""
    n = 0
    for m in extraer_mensajes(carga):
        if m["texto"] is None:
            respuesta = textos.NO_SE_NO_ENTENDIDO  # audio, imagen, etc. (notas de voz: Después)
        else:
            respuesta = bot.atender(m["numero"], m["texto"], m["hora"])
        enviar_fn(m["numero"], respuesta)
        n += 1
    return n


def crear_manejador(bot, verify_token: str, app_secret: str, enviar_fn):
    class Manejador(BaseHTTPRequestHandler):
        def do_GET(self):
            challenge = verificar_suscripcion(urlparse(self.path).query, verify_token)
            self.send_response(200 if challenge is not None else 403)
            self.end_headers()
            self.wfile.write((challenge or "").encode())

        def do_POST(self):
            cuerpo = self.rfile.read(int(self.headers.get("Content-Length", 0)))
            if not firma_valida(cuerpo, self.headers.get("X-Hub-Signature-256"), app_secret):
                self.send_response(401)
                self.end_headers()
                return
            self.send_response(200)
            self.end_headers()
            try:
                procesar(json.loads(cuerpo), bot, enviar_fn)
            except Exception as e:  # nunca se cae el servidor por un mensaje
                print("error al procesar:", type(e).__name__, file=sys.stderr)

        def log_message(self, *args):  # no registrar números en la consola
            pass

    return Manejador


def main(argv=None) -> int:
    from .simulador import construir_bot

    p = argparse.ArgumentParser(description="Webhook de WhatsApp Cloud API para TransportPublic")
    p.add_argument("--puerto", type=int, default=8080)
    a = p.parse_args(argv)
    faltan = [v for v in ("WA_TOKEN", "WA_PHONE_ID", "WA_VERIFY_TOKEN", "WA_APP_SECRET") if not os.environ.get(v)]
    if faltan:
        print("Faltan variables de entorno:", ", ".join(faltan), file=sys.stderr)
        return 2
    version = os.environ.get("WA_GRAPH_VERSION", "v21.0")
    bot = construir_bot(config.RUTA_ESTADO)

    def enviar_fn(numero, texto):
        enviar(numero, texto, os.environ["WA_TOKEN"], os.environ["WA_PHONE_ID"], version)

    servidor = HTTPServer(("0.0.0.0", a.puerto), crear_manejador(bot, os.environ["WA_VERIFY_TOKEN"], os.environ["WA_APP_SECRET"], enviar_fn))
    print(f"Webhook escuchando en el puerto {a.puerto}")
    servidor.serve_forever()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
