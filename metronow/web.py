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

PAGINA = """<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>MetroNow · Terminal Naranjal</title>
<style>
:root{--verde:#075e54;--fondo:#ece5dd;--yo:#dcf8c6}
*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:#d9dbd5;display:flex;justify-content:center}
.app{width:100%;max-width:460px;height:100dvh;display:flex;flex-direction:column;background:var(--fondo)}
header{background:var(--verde);color:#fff;padding:10px 14px}header b{font-size:17px}header small{display:block;opacity:.85}
.hora{background:#fff8d6;font-size:13px;padding:6px 12px;display:flex;gap:6px;align-items:center;flex-wrap:wrap;border-bottom:1px solid #e3d9a5}
.hora input{font-size:13px}.hora label{white-space:nowrap}
#chat{flex:1;overflow-y:auto;padding:12px;display:flex;flex-direction:column;gap:8px}
.m{max-width:85%;padding:8px 10px;border-radius:8px;white-space:pre-wrap;line-height:1.35;font-size:15px;box-shadow:0 1px 1px #0002}
.bot{background:#fff;align-self:flex-start}.yo{background:var(--yo);align-self:flex-end}
.sug{display:flex;gap:6px;flex-wrap:wrap;padding:0 12px 8px}.sug button{border:1px solid #bbb;background:#fff;border-radius:16px;padding:5px 10px;font-size:13px;cursor:pointer}
form{display:flex;gap:6px;padding:8px;background:#f0f0f0}form input{flex:1;padding:10px;border-radius:20px;border:1px solid #ccc;font-size:15px}
form button{background:var(--verde);color:#fff;border:0;border-radius:20px;padding:0 16px;font-size:15px}
footer{font-size:11px;color:#555;text-align:center;padding:4px 8px 8px;background:#f0f0f0}
</style></head><body><div class="app">
<header><b>MetroNow</b><small>Terminal Naranjal · horario oficial de la ATU · sin horas de llegada inventadas</small></header>
<div class="hora"><label><input type="radio" name="modo" value="demo" checked> Hora simulada</label>
<input type="datetime-local" id="hdemo" value="__HORA_DEMO__"><label><input type="radio" name="modo" value="ahora"> Hora real</label></div>
<div id="chat"></div>
<div class="sug" id="sug"></div>
<form id="f"><input id="t" autocomplete="off" placeholder="Escribe tu consulta, ej. ¿pasa el SX?" maxlength="300"><button>Enviar</button></form>
<footer>Demo académica (AI for Developers · 30X). Datos: portal QR de la ATU, leído el 09-12-2026; © colaboradores de OpenStreetMap.</footer>
</div><script>
const chat=document.getElementById('chat'),f=document.getElementById('f'),t=document.getElementById('t');
let sesion=localStorage.getItem('mn_sesion');if(!sesion){sesion=crypto.randomUUID();localStorage.setItem('mn_sesion',sesion)}
const esc=s=>s.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
function burbuja(txt,quien){const d=document.createElement('div');d.className='m '+quien;d.innerHTML=esc(txt).replace(/\\*\\*(.+?)\\*\\*/g,'<b>$1</b>');chat.appendChild(d);chat.scrollTop=chat.scrollHeight}
async function enviar(txt){burbuja(txt,'yo');const modo=document.querySelector('input[name=modo]:checked').value;
const r=await fetch('/api/mensaje',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({texto:txt,sesion,hora:modo==='demo'?document.getElementById('hdemo').value:null})});
const j=await r.json();burbuja(j.respuesta||j.error,'bot')}
f.onsubmit=e=>{e.preventDefault();const v=t.value.trim();if(v){t.value='';enviar(v)}};
for(const s of['¿pasa el B?','¿me conviene esperar el SX?','¿en cuánto llega el SXN?','¿pasa el EX11?','me conviene esperar?','cuéntame un chiste']){const b=document.createElement('button');b.textContent=s;b.onclick=()=>enviar(s);document.getElementById('sug').appendChild(b)}
</script></body></html>"""


def crear_manejador(bot):
    pagina = PAGINA.replace("__HORA_DEMO__", HORA_DEMO).encode("utf-8")

    class Manejador(BaseHTTPRequestHandler):
        def _responder(self, codigo, cuerpo: bytes, tipo="application/json; charset=utf-8"):
            self.send_response(codigo)
            self.send_header("Content-Type", tipo)
            self.send_header("Content-Length", str(len(cuerpo)))
            self.send_header("X-Content-Type-Options", "nosniff")
            self.end_headers()
            self.wfile.write(cuerpo)

        def do_GET(self):
            if self.path in ("/", "/index.html"):
                self._responder(200, pagina, "text/html; charset=utf-8")
            elif self.path == "/salud":
                self._responder(200, b'{"ok":true}')
            else:
                self._responder(404, b'{"error":"no encontrado"}')

        def do_POST(self):
            if self.path != "/api/mensaje":
                return self._responder(404, b'{"error":"no encontrado"}')
            largo = int(self.headers.get("Content-Length", 0))
            if largo > MAX_CUERPO:
                return self._responder(413, b'{"error":"mensaje muy largo"}')
            try:
                datos = json.loads(self.rfile.read(largo) or b"{}")
                texto = str(datos.get("texto", "")).strip()[:300]
                sesion = str(datos.get("sesion") or secrets.token_hex(8))[:64]
                hora = (
                    datetime.fromisoformat(datos["hora"]).replace(tzinfo=config.ZONA_LIMA)
                    if datos.get("hora") else datetime.now(config.ZONA_LIMA)
                )
            except (ValueError, TypeError, KeyError):
                return self._responder(400, b'{"error":"solicitud invalida"}')
            if not texto:
                return self._responder(400, b'{"error":"mensaje vacio"}')
            respuesta = bot.atender("web:" + sesion, texto, hora)
            self._responder(200, json.dumps({"respuesta": respuesta, "hora": hora.isoformat()}, ensure_ascii=False).encode("utf-8"))

        def log_message(self, *args):  # sin registro de consultas en la consola
            pass

    return Manejador


def main() -> int:
    from .simulador import construir_bot

    sys.stdout.reconfigure(encoding="utf-8")
    puerto = int(os.environ.get("PORT", "8000"))
    ruta_estado = os.environ.get("METRONOW_ESTADO") or tempfile.mkdtemp(prefix="metronow-web-")
    bot = construir_bot(ruta_estado)
    print(f"MetroNow web en http://localhost:{puerto}", flush=True)
    HTTPServer(("0.0.0.0", puerto), crear_manejador(bot)).serve_forever()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
