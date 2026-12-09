"""Descarga el portal "Mapas QR" de la ATU (https://portal.atu.gob.pe/QR/).

Rastrea solo páginas bajo /QR/ que tienen datos de transporte, guarda el HTML crudo,
las imágenes de contenido y un manifiesto con URL, estado, fecha de lectura y sha256.
Uso: python -I scripts/atu_qr/01_descargar.py <carpeta_salida>
"""
import hashlib, json, re, sys, time, urllib.parse, urllib.request
from collections import deque
from datetime import datetime, timezone
from pathlib import Path

BASE = "https://portal.atu.gob.pe/QR/"
EXCLUIR = ("Acoso/", "AeroDirecto/", "CAT/", "RECARGAS_PLIN/", "Taxi", "Cicloparqueaderos/", "css/", "js/")
UA = "Mozilla/5.0 (investigacion-academica; datos-de-transporte)"
PAUSA = 0.6

out = Path(sys.argv[1])
(out / "html").mkdir(parents=True, exist_ok=True)
(out / "imagenes").mkdir(parents=True, exist_ok=True)

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=40) as r:
        return r.status, r.geturl(), r.headers.get("Content-Type", ""), r.read()

def local_name(url):
    p = urllib.parse.urlparse(url)
    rel = p.path[len("/QR/"):] or "index"
    if rel.endswith("/"): rel += "index"
    if p.query: rel += "__" + re.sub(r"[^A-Za-z0-9=]", "_", p.query)
    return rel

def norm(url):
    url, _ = urllib.parse.urldefrag(url)
    p = urllib.parse.urlparse(url)
    path = re.sub(r"/index\.php$", "/", p.path)
    return urllib.parse.urlunparse((p.scheme, p.netloc, path, "", p.query, ""))

def dentro(url):
    if not url.startswith(BASE): return False
    rel = url[len(BASE):]
    return not any(rel.startswith(e) for e in EXCLUIR)

manifiesto = {"fuente": BASE, "leido": datetime.now(timezone.utc).isoformat(timespec="seconds"),
              "paginas": [], "imagenes": [], "errores": []}
vistos, cola = set(), deque([BASE])
imgs = {}
while cola:
    url = cola.popleft()
    if url in vistos: continue
    vistos.add(url)
    try:
        st, final, ct, body = get(url)
    except Exception as e:
        manifiesto["errores"].append({"url": url, "error": str(e)}); continue
    time.sleep(PAUSA)
    final = norm(final)
    if "html" not in ct: continue
    name = local_name(final if final.startswith(BASE) else url) + ".html"
    dest = out / "html" / name
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(body)
    manifiesto["paginas"].append({"url": url, "url_final": final, "estado": st, "archivo": f"html/{name}",
                                  "sha256": hashlib.sha256(body).hexdigest()})
    html = body.decode("utf-8", "replace")
    html_sin_coment = re.sub(r"(?s)<!--.*?-->", "", html)
    for href in re.findall(r'href=["\']([^"\']+)["\']', html_sin_coment):
        u = norm(urllib.parse.urljoin(final, href.strip()))
        if dentro(u) and not re.search(r"\.(css|js|png|jpe?g|pdf|ico)$", u, re.I) and u not in vistos:
            cola.append(u)
    for src in re.findall(r'<img[^>]+src=["\']([^"\']+)["\']', html_sin_coment, re.I):
        u = urllib.parse.urljoin(final, src.strip())
        if u.startswith(BASE):
            imgs.setdefault(u, set()).add(final)

for u, paginas in sorted(imgs.items()):
    rel = urllib.parse.unquote(urllib.parse.urlparse(u).path[len("/QR/"):])
    try:
        st, final, ct, body = get(u.replace(" ", "%20"))
        time.sleep(PAUSA)
    except Exception as e:
        manifiesto["errores"].append({"url": u, "error": str(e)}); continue
    if not ct.startswith("image"):
        manifiesto["errores"].append({"url": u, "error": f"no es imagen: {ct} -> {final}"}); continue
    dest = out / "imagenes" / rel
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(body)
    manifiesto["imagenes"].append({"url": u, "archivo": f"imagenes/{rel}", "bytes": len(body),
                                   "sha256": hashlib.sha256(body).hexdigest(), "paginas": sorted(paginas)})

(out / "manifiesto.json").write_text(json.dumps(manifiesto, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"paginas={len(manifiesto['paginas'])} imagenes={len(manifiesto['imagenes'])} errores={len(manifiesto['errores'])}")
