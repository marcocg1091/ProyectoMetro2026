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
<header><b>MetroNow</b><small>Terminal Naranjal · horario oficial de la ATU · sin horas de llegada inventadas</small><a href="/simulacion" style="color:#cfe;font-size:12px">Ver simulación ilustrativa de buses con GPS →</a></header>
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
            return 200, "text/html; charset=utf-8", PAGINA.replace("__HORA_DEMO__", HORA_DEMO).encode("utf-8")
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
    print(f"MetroNow web en http://localhost:{puerto}", flush=True)
    HTTPServer(("0.0.0.0", puerto), crear_manejador(bot)).serve_forever()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
