"""Extrae el texto de las páginas descargadas del portal QR de la ATU.

Lee <carpeta>/manifiesto.json y <carpeta>/html/, y escribe en <carpeta>/:
  texto/<pagina>.txt         texto limpio de cada página (sin menú ni pie)
  paginas.csv                página, sistema, título, n.º de paradas, n.º de horarios, imágenes de contenido
  paradas.csv                listas numeradas de paradas (una lista por sentido)
  horarios.csv               ventanas de horario por tramo y tipo de día
  servicios_estacion.csv     servicios que paran en cada estación del Metropolitano
Uso: python -I scripts/atu_qr/02_extraer_texto.py <carpeta>
"""
import csv, html as H, json, re, sys
from pathlib import Path

base = Path(sys.argv[1])
man = json.loads((base / "manifiesto.json").read_text(encoding="utf-8"))
LEIDO = man["leido"][:10]

def leer(p):  # el sitio mezcla UTF-8 y Latin-1 en un mismo archivo
    out = []
    for ln in p.read_bytes().split(b"\n"):
        try: out.append(ln.decode("utf-8"))
        except UnicodeDecodeError: out.append(ln.decode("latin-1"))
    return "\n".join(out)

def a_texto(h):
    h = re.sub(r"(?s)<!--.*?-->", "", h)
    h = re.sub(r"(?is)<(script|style|head)[^>]*>.*?</\1>", "", h)
    h = re.sub(r"(?is)<nav\b.*?</nav>", "", h)
    h = re.sub(r"(?i)<img[^>]+src=[\"']([^\"']+)[\"'][^>]*>", r"\n[IMG \1]\n", h)
    h = re.sub(r"(?i)<br\s*/?>|</(p|div|tr|li|h\d|th|td|table|label|span)>", "\n", h)
    h = re.sub(r"<[^>]+>", "", h)
    h = H.unescape(h).replace("\xad", "").replace("\xa0", " ")
    return [re.sub(r"\s+", " ", l).strip() for l in h.splitlines() if l.strip()]

RUIDO_IMG = re.compile(r"(icono-|FOOTER|footer|banda\.png|logo)", re.I)
PIE = ("+511 203 9000", "José Gálvez 550")

def sistema(rel):
    for k, v in (("MetroLima/", "metro"), ("Metropolitano/Servicios/", "metropolitano_servicio"),
                 ("Metropolitano/", "metropolitano_estacion"), ("Alimentadores/", "alimentador"),
                 ("Corredor", "corredor"), ("ColeBus/", "colebus"), ("Tarifarios/", "tarifario"),
                 ("Buses/", "alimentador_plataforma"), ("Playero/", "playero")):
        if rel.startswith(k): return v
    return "otro"

DIA = re.compile(r"^(lunes|martes|mi[eé]rcoles|jueves|viernes|s[aá]bados?|domingos?( y feriados)?|feriados?|todos los d[ií]as)\b.*:?$", re.I)
HORA = r"(\d{1,2}:\d{2})\s*(a\.?\s?m\.?|p\.?\s?m\.?)?"
RANGO = re.compile(HORA + r"\s*(?:-|a|–|hasta)\s*" + HORA, re.I)
NUM = re.compile(r"^(\d{1,3})\.\s+(.+)$")

def h24(hh, ap):
    h, m = map(int, hh.split(":"))
    ap = (ap or "").replace(" ", "").replace(".", "").lower()
    if ap == "pm" and h != 12: h += 12
    if ap == "am" and h == 12: h = 0  # 12:00 a. m. = medianoche
    return f"{h:02d}:{m:02d}"

(base / "texto").mkdir(exist_ok=True)
f_pag, f_par, f_hor, f_ser = [], [], [], []
for p in man["paginas"]:
    rel = p["archivo"][len("html/"):-len(".html")]
    L = [l for l in a_texto(leer(base / p["archivo"])) if not l.startswith(PIE)]
    L = [l for l in L if not (l.startswith("[IMG") and RUIDO_IMG.search(l))]
    (base / "texto" / (rel.replace("/", "__") + ".txt")).write_text("\n".join(L), encoding="utf-8")
    sis = sistema(rel)
    if "portal.atu.gob.pe/QR/" not in p["url_final"] or any("Saltar a contenido principal" in l for l in L[:3]):
        estado = "redirigida_fuera_del_portal"
    elif rel.endswith(".html") or (sis == "corredor" and p["url_final"].endswith(".html")):
        estado = "version_html_antigua"
    else:
        estado = "vigente"
    nombre_arch = rel.split("/")[-1]
    codigo = re.sub(r"\.(php|html)$", "", nombre_arch).split("__")[0]
    if codigo == "index": codigo = rel.split("/")[-2] if "/" in rel else "portada"
    titulo = next((l for l in L if not l.startswith("[IMG")), "")
    imgs = [l[5:-1] for l in L if l.startswith("[IMG")]
    # paradas: listas numeradas que reinician en 1
    lista, n_listas, n_par = 0, 0, 0
    previo = 0
    for l in L:
        m = NUM.match(l)
        if not m: continue
        k = int(m.group(1))
        if k == 1 or k <= previo: lista += 1
        previo = k
        f_par.append({"pagina": rel, "estado": estado, "codigo": codigo, "sistema": sis, "titulo": titulo, "lista": lista, "orden": k,
                      "parada": m.group(2).strip(), "url": p["url_final"], "leido": LEIDO})
        n_par += 1
    # horarios: el tramo es la línea que va justo antes del primer tipo de día ("X a Y" o "X a Y:")
    tramo, dia, encabezado, n_hor = "", "", "", 0
    for i, l in enumerate(L):
        sig = L[i + 1] if i + 1 < len(L) else ""
        if l.upper().startswith("HORARIO"): encabezado, tramo, dia = l, "", ""; continue
        if DIA.match(l) and not RANGO.search(l): dia = l.rstrip(":").strip(); continue
        r = RANGO.search(l)
        if r:
            pre = l[:r.start()].strip(" :")
            d = pre if pre and DIA.match(pre + ":") else dia
            ini, fin = h24(r.group(1), r.group(2)), h24(r.group(3), r.group(4))
            if fin <= ini: fin = f"{int(fin[:2]) + 24:02d}{fin[2:]}"  # pasa la medianoche (GTFS admite >24:00)
            f_hor.append({"pagina": rel, "estado": estado, "codigo": codigo, "sistema": sis, "encabezado": encabezado, "tramo": tramo, "dias": d,
                          "inicio": ini, "fin": fin, "texto_original": l, "url": p["url_final"], "leido": LEIDO})
            n_hor += 1; continue
        if not l.startswith("[IMG") and not NUM.match(l) and DIA.match(sig): tramo, dia = l.rstrip(":").strip(), ""
    # servicios por estación (líneas cortas con código de servicio, antes del primer horario)
    if sis == "metropolitano_estacion":
        for l in L:
            if l.upper().startswith("HORARIO"): break
            if re.fullmatch(r"(A|B|C|D|EX?\d{1,2}(-[A-Z]{1,2})?|X\d{1,2}(-[A-Z]{1,2})?|SXN?(-[A-Z0-9]{1,3})?|Lechucero|Playero)", l, re.I):
                f_ser.append({"pagina": rel, "estacion": titulo, "servicio": l, "url": p["url_final"], "leido": LEIDO})
    f_pag.append({"pagina": rel, "estado": estado, "codigo": codigo, "sistema": sis, "titulo": titulo, "paradas": n_par, "listas": lista,
                  "horarios": n_hor, "imagenes": " | ".join(imgs), "url": p["url_final"], "leido": LEIDO})

def guardar(nombre, filas):
    with open(base / nombre, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(filas[0].keys())); w.writeheader(); w.writerows(filas)
for n, fl in (("paginas.csv", f_pag), ("paradas.csv", f_par), ("horarios.csv", f_hor), ("servicios_estacion.csv", f_ser)):
    guardar(n, fl); print(n, len(fl))
