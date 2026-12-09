"""Fase 3: integra lo extraído y transcrito del portal QR de la ATU al GTFS.

Entrada (no se modifica):
  data/legacy/gtfs_v1_2026-11/            GTFS anterior (base)
  data/fuentes/atu_portal_qr/transcripciones.json
  data/fuentes/atu_portal_qr/{paginas,paradas,horarios}.csv
  data/osm/raw/metro-estaciones.json      coordenadas de L1 y L2 (OpenStreetMap)
Salida:
  data/gtfs/*.txt                         GTFS reescrito
  data/gtfs/ventanas_operacion.txt        extensión: ventanas de servicio publicadas (sin frecuencia)
  data/gtfs/procedencia.txt               extensión: de dónde sale cada registro
  data/gtfs/reporte_integracion_atu_qr.md

Reglas:
  - No se inventan horas: stop_times queda sin arrival_time; frequencies solo conserva
    intervalos del GTFS anterior, recortados a la ventana que publica el portal.
  - No se inventan coordenadas: una parada sin fuente de coordenadas queda vacía y marcada.
  - Un trazado (shape) se asigna solo si todas las paradas quedan a <= 200 m y en orden.
Uso: python -I -X utf8 scripts/atu_qr/03_integrar_gtfs.py   (desde la raíz del repo)
"""
import csv, json, math, re, unicodedata, collections, os, datetime

BASE = "data/legacy/gtfs_v1_2026-11"
SRC = "data/fuentes/atu_portal_qr"
OUT = "data/gtfs"
PORTAL = "https://portal.atu.gob.pe/QR/"
# Fecha en que se leyó el portal (no la fecha de esta corrida). En la relectura semanal: LEIDO=AAAA-MM-DD.
LEIDO = os.environ.get("LEIDO", "2026-12-09")
datetime.date.fromisoformat(LEIDO)  # falla si el formato es inválido
TOL_M = 200

# ---------------------------------------------------------------- utilidades
def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^A-Z0-9]+", "-", s.upper()).strip("-")

def base_nombre(s):
    s = re.sub(r"\(.*?\)", "", s).strip()
    s = re.sub(r"^(terminal|estaci[oó]n|paradero|av\.?|avenida)\s+", "", s, flags=re.I)
    return s.strip()

def leer(p):
    with open(p, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))

def escribir(nombre, campos, filas):
    with open(os.path.join(OUT, nombre), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for r in filas:
            w.writerow(r)

def hms(t):
    return t if t.count(":") == 2 else t + ":00"

def seg(t):
    h, m, *s = map(int, t.split(":"))
    return h * 3600 + m * 60 + (s[0] if s else 0)

def hav(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    x = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 6371000 * 2 * math.asin(math.sqrt(x))

DIAS = {
    "LUNES-A-VIERNES": ["LV"], "SABADO": ["SAB"], "DOMINGO": ["DOM"], "DOMINGOS": ["DOM"],
    "LUNES-A-SABADO": ["LV", "SAB"], "LUNES-A-DOMINGO": ["LV", "SAB", "DOM"],
    "SABADO-Y-DOMINGO": ["SAB", "DOM"], "MIERCOLES-A-VIERNES": ["MIE-VIE"],
    "SABADO-A-MARTES": ["SAB-MAR"], "VIERNES-Y-SABADO": ["VIE-SAB"],
    "LV": ["LV"], "SAB": ["SAB"], "DOM": ["DOM"],
}
CAL_NUEVOS = {  # service_id: lun..dom
    "MIE-VIE": (0, 0, 1, 1, 1, 0, 0), "SAB-MAR": (1, 1, 0, 0, 0, 1, 1), "VIE-SAB": (0, 0, 0, 0, 1, 1, 0),
}

# ---------------------------------------------------------------- base
stops = {r["stop_id"]: r for r in leer(f"{BASE}/stops.txt")}
routes_old = {r["route_id"]: r for r in leer(f"{BASE}/routes.txt")}
freq_old = leer(f"{BASE}/frequencies.txt")
cal = leer(f"{BASE}/calendar.txt")
shapes = collections.defaultdict(list)
for r in leer(f"{BASE}/shapes.txt"):
    shapes[r["shape_id"]].append((int(r["shape_pt_sequence"]), float(r["shape_pt_lat"]), float(r["shape_pt_lon"]), float(r["shape_dist_traveled"] or 0)))
for k in shapes:
    shapes[k].sort()

trans = json.load(open(f"{SRC}/transcripciones.json", encoding="utf-8"))
T = {x["id"]: x for x in trans["imagenes"]}
paginas = {r["pagina"]: r for r in leer(f"{SRC}/paginas.csv")}
paradas_csv = leer(f"{SRC}/paradas.csv")
horarios_csv = leer(f"{SRC}/horarios.csv")

proc = []  # procedencia
def P(tipo, id_, fuente, detalle=""):
    proc.append({"entidad": tipo, "id": id_, "fuente": fuente, "detalle": detalle, "leido": LEIDO})

for sid in stops:
    s = stops[sid]
    P("stop", sid, "GTFS anterior (data/legacy/gtfs_v1_2026-11)", "coordenadas: " + ("legado" if s["stop_lat"] else "SIN COORDENADAS"))

# ---------------------------------------------------------------- estaciones del Metropolitano
MET = {}
for sid, s in stops.items():
    if sid.startswith("MET:"):
        MET[slug(base_nombre(s["stop_name"]))] = sid
MET.update({"ANDRES-BELAUNDE": MET["BELAUNDE"], "DOS-DE-MAYO": MET["2-DE-MAYO"], "ESTADIO-UNION": MET["UNION"]})

def met(nombre):
    k = slug(base_nombre(nombre))
    if k not in MET:
        raise KeyError(f"Estación del Metropolitano no encontrada: {nombre}")
    return MET[k]

# ---------------------------------------------------------------- L1 y L2 (OSM)
osm = json.load(open("data/osm/raw/metro-estaciones.json", encoding="utf-8"))["elements"]
OSM = {slug(e["tags"]["name"]): e for e in osm}
OSM_ALIAS = {"PIRAMIDES-DEL-SOL": "PIRAMIDE-DEL-SOL", "M-GRAU": "MIGUEL-GRAU", "LA-CULTURA": "ESTACION-LA-CULTURA"}

def estacion_metro(linea, nombre):
    k = slug(nombre)
    sid = f"{linea}:{k}"
    if sid not in stops:
        e = OSM.get(OSM_ALIAS.get(k, k))
        stops[sid] = {"stop_id": sid, "stop_name": nombre, "stop_lat": f"{e['lat']:.7f}" if e else "",
                      "stop_lon": f"{e['lon']:.7f}" if e else "", "location_type": "0", "parent_station": "",
                      "distrito": "", "sistema": "metro"}
        P("stop", sid, f"{PORTAL}MetroLima/{linea}/ (nombre, transcripción de imagen)",
          f"coordenadas: OpenStreetMap nodo {e['id']}" if e else "SIN COORDENADAS")
    return sid

# ---------------------------------------------------------------- estructuras de salida
routes, trips, stop_times, ventanas, freqs = {}, [], [], [], []
viajes = collections.defaultdict(dict)       # route_id -> dir -> [stop_id]
ven = collections.defaultdict(list)          # route_id -> [(dir|None, svc, ini, fin, tramo, fuente, origen, extra)]

def ruta(rid, corto, largo, tipo, color, texto, desc, fuente):
    old = routes_old.get(rid, {})
    routes[rid] = {"route_id": rid, "agency_id": "ATU", "route_short_name": corto, "route_long_name": largo,
                   "route_desc": desc, "route_type": str(tipo), "route_color": old.get("route_color") or color,
                   "route_text_color": old.get("route_text_color") or texto}
    P("route", rid, fuente, "reemplaza a la ruta del GTFS anterior" if old else "ruta nueva")

def ventana(rid, d, dias, ini, fin, tramo, fuente, origen, extra=""):
    k = slug(dias)
    if k not in DIAS:
        print("  ! días no reconocidos:", rid, dias); return
    for svc in DIAS[k]:
        ven[rid].append((d, svc, hms(ini), hms(fin), tramo, fuente, origen, extra))

# ---------------------------------------------------------------- 1. Metro L1 y L2
l1 = T["metro_L1_mapa"]
ruta("L1", "L1", "Línea 1 Villa El Salvador – Bayóvar", 1, "2E7D32", "FFFFFF",
     "Metro de Lima y Callao. 26 estaciones.", PORTAL + l1["pagina"] + " | " + l1["imagen"])
seq = [estacion_metro("L1", n) for n in l1["secuencia"]]
viajes["L1"][0], viajes["L1"][1] = seq, seq[::-1]
for h in horarios_csv:
    if h["pagina"] == "MetroLima/L1/index" and h["inicio"]:
        ventana("L1", None, h["dias"], h["inicio"], h["fin"], "", h["url"], "texto")
l2 = T["metro_L2_mapa"]
ruta("L2", "L2", "Línea 2 Evitamiento – Mercado Santa Anita (tramo en operación)", 1, "F9A825", "000000",
     "Metro de Lima y Callao. Solo el tramo en operación (5 estaciones).", PORTAL + l2["pagina"] + " | " + l2["imagen"])
seq = [estacion_metro("L2", n) for n in l2["secuencia"]]
viajes["L2"][0], viajes["L2"][1] = seq, seq[::-1]
for h in l2["horario"]:
    ventana("L2", None, h["dias"], h["inicio"], h["fin"], "", PORTAL + l2["pagina"] + " | " + l2["imagen"], "imagen")

# ---------------------------------------------------------------- 2. Metropolitano (troncal)
MET_RUTAS = {  # route_id: (ids de transcripción, nombre corto, nombre largo)
    "A": (["met_regular_A"], "A", "Regular A"), "B": (["met_regular_B"], "B", "Regular B"),
    "C": (["met_regular_C"], "C", "Regular C"), "D": (["met_regular_D"], "D", "Regular D"),
    "EX1": (["met_EX1_NS", "met_EX1_SN"], "EX1", "Expreso 1"), "EX2": (["met_EX2_NS", "met_EX2_SN"], "EX2", "Expreso 2"),
    "EX3": (["met_EX3_NS", "met_EX3_SN"], "EX3", "Expreso 3"), "EX5": (["met_EX5"], "EX5", "Expreso 5"),
    "EX6": (["met_EX6"], "EX6", "Expreso 6"), "EX7": (["met_EX7"], "EX7", "Expreso 7"),
    "EX8": (["met_EX8"], "EX8", "Expreso 8"), "EX9": (["met_EX9_NS", "met_EX9_SN"], "EX9", "Expreso 9"),
    "EX10": (["met_EX10"], "EX10", "Expreso 10"), "EX11": (["met_EX11_NS", "met_EX11_SN"], "EX11", "Expreso 11"),
    "EX12": (["met_EX12"], "EX12", "Expreso 12"), "EX13": (["met_EX13_NS", "met_EX13_SN"], "EX13", "Expreso 13"),
    "SX": (["met_SX_NS", "met_SX_SN"], "SX", "Súper Expreso"), "SXN": (["met_SXN_NS", "met_SXN_SN"], "SXN", "Súper Expreso Norte"),
    "SXN-22A": (["met_SXN22"], "SXN 22A", "Súper Expreso Norte (22 de Agosto)"),
    "LECHUCERO": (["met_Lechucero"], "Lechucero", "Lechucero (nocturno)"),
}
COL_MET = "1565C0"
for rid, (ids, corto, largo) in MET_RUTAS.items():
    fuentes = []
    for tid in ids:
        x = T[tid]
        f = PORTAL + x["pagina"] + " | " + x["imagen"]
        fuentes.append(f)
        seqx = [met(n) for n in x["secuencia"]]
        sentido = x.get("sentido", "ambos")
        if sentido in ("NS", "") or (sentido == "ambos"):
            viajes[rid][0] = seqx
            if sentido == "ambos":
                viajes[rid][1] = seqx[::-1]
        else:
            viajes[rid][1] = seqx
        for h in x.get("horario") or []:
            s = h.get("sentido", sentido)
            d = None if s == "ambos" else (0 if s == "NS" else 1)
            ventana(rid, d, h["dias"], h["inicio"], h["fin"], "", f, "imagen")
    a, b = viajes[rid][0][0], viajes[rid][0][-1]
    desc = f"{stops[a]['stop_name']} – {stops[b]['stop_name']}. Paradas según el portal QR de la ATU."
    ruta(rid, corto, largo, 3, COL_MET, "FFFFFF", desc, " ; ".join(fuentes))

def cod_servicio(codigo):
    c = codigo.split(".")[0]
    if c.startswith("Regular"):
        return c[-1]
    if c.startswith("Lechucero"):
        return "LECHUCERO"
    m = re.match(r"E?X(\d+)", c)
    if m:
        return "EX" + m.group(1)
    if c.startswith("SXN"):
        return "SXN"
    if c.startswith("SX"):
        return "SX"
    return None

def casa(texto, sid):
    a, b = slug(base_nombre(texto)), slug(base_nombre(stops[sid]["stop_name"]))
    if not a or not b:
        return False
    return a == b or (min(len(a), len(b)) >= 4 and (a in b or b in a))

def dir_por_tramo(rid, tramo):
    m = re.split(r"\s+al?\s+", tramo, maxsplit=1)
    if len(m) != 2:
        return None
    o, de = m
    for d, seqx in viajes[rid].items():
        if casa(o, seqx[0]) or casa(de, seqx[-1]):
            return d
    return None

for h in horarios_csv:
    pg = h["pagina"]
    if not pg.startswith("Metropolitano/Servicios/") or h["estado"] != "vigente" or not h["inicio"]:
        continue
    rid = cod_servicio(pg.split("/")[-1])
    if rid not in MET_RUTAS:
        continue
    ventana(rid, dir_por_tramo(rid, h["tramo"]), h["dias"], h["inicio"], h["fin"], h["tramo"], h["url"], "texto")

# ---------------------------------------------------------------- 3. Corredores y alimentadores (texto)
CORR = {"CorredorRojo": ("CR", "ROJO", "Corredor Rojo", "C62828", "FFFFFF"),
        "CorredorAzul": ("CA", "AZUL", "Corredor Azul", "1565C0", "FFFFFF"),
        "CorredorMorado": ("CM", "MORADO", "Corredor Morado", "6A1B9A", "FFFFFF"),
        "CorredorAmarillo": ("CY", "AMARILLO", "Corredor Amarillo", "F9A825", "000000")}
GRUPO = {"AlimentadoresNorte": "", "AlimentadoresSur": "", "AlimentadoresLosIncas": "LOS-INCAS",
         "AlimentadoresChimpuOcllo": "CHIMPU-OCLLO"}
EXIST_COR = {slug(s["stop_name"]): sid for sid, s in stops.items() if sid.startswith("COR:")}
EXIST_ALI = {slug(s["stop_name"]): sid for sid, s in stops.items() if sid.startswith("ALI:")}

listas = collections.defaultdict(lambda: collections.defaultdict(list))
for r in paradas_csv:
    listas[r["pagina"]][int(r["lista"])].append(r["parada"])
firmas, omitidas = {}, []

def id_pagina(pg):
    partes = pg.split("/")
    if partes[0] in CORR:
        pre = CORR[partes[0]][0]
        cod = slug(partes[1].split(".")[0])
        if cod == "INDEX":
            cod = slug(paginas[pg]["titulo"])
        return f"{pre}{cod}" if cod[0].isdigit() else f"{pre}-{cod}"
    if partes[0] == "Alimentadores":
        nombre = slug(re.sub(r"\(.*?\)", "", paginas[pg]["titulo"]))
        var = slug(partes[3].split(".")[0]) if len(partes) > 3 else "INDEX"
        rid = "AL-" + nombre + ("" if var in ("INDEX", "REGULAR") else "-" + var)
        if GRUPO[partes[1]]:
            rid += "-" + GRUPO[partes[1]]
        return "AL-ANTUNEZ" if rid == "AL-ANTUNEZ-DE-MAYOLO" else rid
    return None

def parada_texto(rid, sistema, ambito, nombre, extremo, terminales_ok=True):
    b = base_nombre(nombre)
    k = slug(b)
    if extremo and terminales_ok and k in MET:
        return MET[k]
    if rid == "CR201" and k in EXIST_COR:  # las paradas COR del GTFS anterior son del 201
        return EXIST_COR[k]
    if rid == "AL-ANTUNEZ" and k in EXIST_ALI:
        return EXIST_ALI[k]
    pre = "COR" if sistema == "corredor" else "ALI"
    sid = f"{pre}:{ambito}:{k}"
    if sid not in stops:
        stops[sid] = {"stop_id": sid, "stop_name": b, "stop_lat": "", "stop_lon": "", "location_type": "0",
                      "parent_station": "", "distrito": "", "sistema": "corredor" if pre == "COR" else "alimentador"}
        P("stop", sid, "portal QR ATU (texto de la página)", "SIN COORDENADAS; el portal no publica ubicación")
    return sid

def separar_repetidas(seqx):
    """Si un nombre aparece dos veces en el mismo recorrido, la segunda aparición es otra parada."""
    vistos, out = collections.Counter(), []
    for sid in seqx:
        vistos[sid] += 1
        if vistos[sid] > 1 and not sid.startswith(("MET:", "L1:", "L2:")):
            nuevo = f"{sid}-{vistos[sid]}"
            if nuevo not in stops:
                stops[nuevo] = dict(stops[sid], stop_id=nuevo, stop_lat="", stop_lon="")
                P("stop", nuevo, "portal QR ATU (texto de la página)", f"nombre repetido en el mismo recorrido que {sid}; SIN COORDENADAS")
            sid = nuevo
        out.append(sid)
    return out

paginas_ruta = {}
for pg in sorted(listas, key=lambda p: (p.endswith("index"), p)):
    info = paginas.get(pg)
    if not info or info["estado"] != "vigente":
        continue
    top = pg.split("/")[0]
    if top not in CORR and top != "Alimentadores":
        omitidas.append((pg, "fuera de alcance (no es corredor ni alimentador)"))
        continue
    firma = repr(sorted(listas[pg].items()))
    if firma in firmas:
        omitidas.append((pg, f"duplicado de {firmas[firma]}"))
        continue
    rid = id_pagina(pg)
    firmas[firma] = pg
    if rid in routes:
        omitidas.append((pg, f"mismo route_id que otra página ({rid})"))
        continue
    url = info["url"]
    if top in CORR:
        pre, _, nom, col, tcol = CORR[top]
        ambito = rid  # paradas por ruta: el mismo nombre en dos rutas de un corredor puede ser otro lugar
        cod = rid[len(pre):].lstrip("-")
        ruta(rid, cod, f"{nom} {cod}", 3, col, tcol, f"{nom}. Paradas según el portal QR de la ATU.", url)
        sistema = "corredor"
    else:
        titulo = paginas[pg]["titulo"]
        m = re.search(r"\((A[NS]-\d+)\)", titulo)
        largo = re.sub(r"\s*\(.*?\)", "", titulo).title()
        variante = pg.split("/")[3].split(".")[0] if len(pg.split("/")) > 3 else ""
        if variante and variante not in ("index", "Regular"):
            largo += f" ({variante})"
        ruta(rid, m.group(1) if m else largo, f"Alimentador {largo}", 3, "FFA500", "000000",
             "Alimentador del Metropolitano. Paradas según el portal QR de la ATU.", url)
        ambito, sistema = rid[3:], "alimentador"
    for i, (n, lista) in enumerate(sorted(listas[pg].items())[:2]):
        seqx = [parada_texto(rid, sistema, ambito, p, j in (0, len(lista) - 1), sistema == "alimentador")
                for j, p in enumerate(lista)]
        viajes[rid][i] = separar_repetidas(seqx)
    paginas_ruta[pg] = rid

for h in horarios_csv:
    rid = paginas_ruta.get(h["pagina"])
    if rid and h["inicio"]:
        ventana(rid, dir_por_tramo(rid, h["tramo"]), h["dias"], h["inicio"], h["fin"], h["tramo"], h["url"], "texto")

# ---------------------------------------------------------------- 4. Alimentadores que solo están en imagen
IMG_ALI = {"ali_los_proceres": ("AL-LOS-PROCERES", "Los Próceres", "Matellini"),
           "ali_villa_el_salvador": ("AL-VILLA-EL-SALVADOR", "Villa El Salvador", "Matellini"),
           "ali_trapiche_punta": ("AL-TRAPICHE-PUNTA", "Trapiche (hora punta)", None),
           "ali_trapiche_valle": ("AL-TRAPICHE-VALLE", "Trapiche (hora valle y fin de semana)", None)}
for tid, (rid, nom, terminal) in IMG_ALI.items():
    x = T[tid]
    f = PORTAL + x["pagina"] + " | " + x["imagen"]
    ruta(rid, nom, f"Alimentador {nom}", 3, "FFA500", "000000",
         "Alimentador del Metropolitano. Paradas transcritas de la imagen del portal.", f)
    ida, vuelta = list(x["ida"]["paradas"]), list(x["vuelta"]["paradas"])
    if terminal:  # el título de la imagen nombra el terminal, que no lleva número
        ida, vuelta = [terminal] + ida, vuelta + [terminal]
        P("route", rid, f, f"terminal {terminal} agregado al inicio de la ida y al final de la vuelta según el título de la imagen")
    for d, lista in ((0, ida), (1, vuelta)):
        viajes[rid][d] = separar_repetidas([parada_texto(rid, "alimentador", rid[3:], p, j in (0, len(lista) - 1)) for j, p in enumerate(lista)])
    for h in x["horario"]:
        ventana(rid, dir_por_tramo(rid, h["tramo"]), h["dias"], h["inicio"], h["fin"], h["tramo"], f,
                "imagen_interpretada" if h.get("interpretado") else "imagen")
    for h in x.get("horarios_paradero", []):
        P("ventana", rid, f, f"La parada {h['paradero']} solo se atiende {h['dias']} {h['inicio']}-{h['fin']}")

# ---------------------------------------------------------------- 5. Programación semanal de alimentadores con plataforma
sem = T["alimentadores_plataforma_semana"]
fsem = PORTAL + sem["pagina"] + " | " + sem["imagen"]
sin_ruta = []
def tiene(rid, nombre):
    k = slug(base_nombre(nombre))
    return any(k and (k == slug(stops[s]["stop_name"]) or k in slug(stops[s]["stop_name"]))
               for seqx in viajes[rid].values() for s in seqx)
for r in sem["rutas"]:
    cand = []
    for rid in routes:
        if not rid.startswith("AL-"):
            continue
        n = slug(routes[rid]["route_long_name"].replace("Alimentador ", ""))
        k = slug(r["ruta_alimentador"])
        nombre_ok = k == n or k in n or n in k or slug(k.replace("LAS-", "")) == n
        puntos = (2 if nombre_ok else 0) + tiene(rid, r["paradero"]) + tiene(rid, r["terminal"])
        cand.append((puntos, -len(rid), rid))
    cand.sort(reverse=True)
    if not cand or cand[0][0] < 2:  # exige al menos coincidencia de nombre
        sin_ruta.append(r["ruta_alimentador"]); continue
    rid = cand[0][2]
    d_par = next((d for d, s in viajes[rid].items() if casa(r["paradero"], s[0])), None)
    d_ter = next((d for d, s in viajes[rid].items() if d != d_par), None) if d_par is not None else None
    for svc, fr in r["franjas"].items():
        for col, d in (("desde_paradero", d_par), ("desde_terminal", d_ter)):
            for ini, fin in fr[col]:
                ventana(rid, d, svc, ini, fin, f"{r['paradero']} → {r['terminal']} ({col.replace('_', ' ')})", fsem,
                        "programacion_semanal_plataforma",
                        f"buses con plataforma; salida cada {r['salida_cada_min_aprox']} min aprox.; {sem['vigencia_texto']}")
    P("ventana", rid, fsem, f"programación semanal de buses con plataforma ({r['ruta_alimentador']}); columna izquierda = salidas desde el paradero, derecha = desde el terminal (interpretación)")

# ---------------------------------------------------------------- 5a. Coordenadas desde recorridos OSM (route=bus)
# Fuente: data/osm/raw/rutas-bus-lima-callao.json (Overpass, 9-dic-2026), © OpenStreetMap, ODbL.
# Para cada sentido de una ruta se busca, entre los recorridos OSM de la misma ruta (mismo número de corredor o mismo
# nombre de alimentador), el que mejor alinea sus paradas en orden (subsecuencia común más larga por nombre).
# Se acepta el recorrido si alinea >= 3 paradas y >= 30 % de la secuencia. Es más confiable que el paso 5b porque
# la parada se busca solo dentro del recorrido de su propia ruta.
REL = "data/osm/raw/rutas-bus-lima-callao.json"
osm_ruta, osm_ruta_conflicto, rel_usadas = {}, [], collections.defaultdict(set)
rel_viaje = {}  # (route_id, dir) -> id del recorrido OSM elegido en 5a
if os.path.exists(REL) and not os.environ.get("HOLDOUT"):
    els = json.load(open(REL, encoding="utf-8"))["elements"]
    nodos = {e["id"]: e for e in els if e["type"] == "node"}
    rels = [e for e in els if e["type"] == "relation"]
    def plataformas(r):
        miembros = [m for m in r["members"] if m["type"] == "node" and m["ref"] in nodos]
        sel = [m for m in miembros if m["role"].startswith("platform")] or [m for m in miembros if m["role"].startswith("stop")]
        out = []
        for m in sel:
            n_ = nodos[m["ref"]]; nm = n_.get("tags", {}).get("name")
            if nm:
                out.append((slug(base_nombre(nm)), n_["lat"], n_["lon"], f"node/{n_['id']}"))
        return out
    def candidatos_rel(rid):
        out = []
        for r in rels:
            t = r["tags"]; ref = t.get("ref", ""); nom = slug(t.get("name", ""))
            if rid[:2] in ("CR", "CA", "CM", "CY") and t.get("network") == "SIT":
                if ref == rid[2:]:
                    out.append(r)
            elif rid.startswith("AL-") and t.get("network") == "Metropolitano" and ref.startswith(("AN-", "AS-")):
                base = routes[rid]["route_long_name"].replace("Alimentador ", "")
                b = slug(re.sub(r"\(.*?\)", "", base))
                if b and (b in nom or b.replace("MILAGROS", "MILAGRO") in nom or b.replace("BELAUNDE", "BELAUNDE") in nom):
                    out.append(r)
        return out
    def igual(a, b):
        return a == b or (min(len(a), len(b)) >= 5 and (a in b or b in a))
    def lcs(seq_nombres, plats):
        n, m = len(seq_nombres), len(plats)
        L = [[0] * (m + 1) for _ in range(n + 1)]
        for i in range(n - 1, -1, -1):
            for j in range(m - 1, -1, -1):
                L[i][j] = L[i + 1][j + 1] + 1 if igual(seq_nombres[i], plats[j][0]) else max(L[i + 1][j], L[i][j + 1])
        pares, i, j = [], 0, 0
        while i < n and j < m:
            if igual(seq_nombres[i], plats[j][0]) and L[i][j] == L[i + 1][j + 1] + 1:
                pares.append((i, j)); i += 1; j += 1
            elif L[i + 1][j] >= L[i][j + 1]:
                i += 1
            else:
                j += 1
        return pares
    votos_r = collections.defaultdict(list)
    for rid in routes:
        if not rid.startswith(("CR", "CA", "CM", "CY", "AL-")):
            continue
        cand = candidatos_rel(rid)
        for d, seqx in viajes[rid].items():
            nombres = [slug(base_nombre(stops[x]["stop_name"])) for x in seqx]
            mejor = None
            for r in cand:
                pl = plataformas(r)
                pares = lcs(nombres, pl)
                if mejor is None or len(pares) > len(mejor[1]):
                    mejor = (r, pares, pl)
            if not mejor or len(mejor[1]) < 3 or len(mejor[1]) < 0.3 * len(seqx):
                continue
            r, pares, pl = mejor
            rel_usadas[rid].add(f"relation/{r['id']}")
            rel_viaje[(rid, d)] = r["id"]
            for i, j in pares:
                sid = seqx[i]
                if sid.startswith(("COR:", "ALI:")):
                    votos_r[sid].append((pl[j][1], pl[j][2], pl[j][3], r["id"]))
    for sid, vs in votos_r.items():
        c = vs[0]
        if all(hav(c[:2], v[:2]) <= 150 for v in vs):
            if stops[sid]["stop_lat"]:
                continue  # ya tenía coordenadas (GTFS anterior): no se tocan
            stops[sid]["stop_lat"], stops[sid]["stop_lon"] = f"{c[0]:.7f}", f"{c[1]:.7f}"
            osm_ruta[sid] = c[2]
            P("stop", sid, "OpenStreetMap, recorrido route=bus (Overpass 2026-12-09), ODbL",
              f"coordenadas: {c[2]} del recorrido relation/{c[3]}; parada alineada en orden con la secuencia del portal")
        else:
            osm_ruta_conflicto.append(sid)
    print("5a recorridos OSM: rutas con recorrido", len(rel_usadas), "| paradas ubicadas", len(osm_ruta), "| en conflicto", len(osm_ruta_conflicto))

# ---------------------------------------------------------------- 5b. Coordenadas OSM de paradas de corredores y alimentadores
# Fuentes (© colaboradores de OpenStreetMap, ODbL):
#   data/osm/raw/paraderos-lima-callao.json  consulta Overpass (Lima Metropolitana + Callao), 9-dic-2026
#   data/Bus_stops-Lima.geojson              osmforcities.org, área OSM 1944756 (Cercado de Lima)
# Una parada recibe coordenadas solo si:
#   (1) su nombre (name o alt_name; old_name no) coincide con un paradero OSM;
#   (2) la elección es coherente con las paradas vecinas del mismo recorrido (salto <= 0.9 km por parada + 0.6 km);
#   (3) la respalda otra parada distinta del recorrido, y
#   (4) el recorrido está anclado: contiene una parada con coordenadas previas o al menos 5 paradas emparejadas.
#   Si los recorridos que pasan por la parada eligen puntos a más de 80 m entre sí, queda en conflicto (sin coordenadas).
FUENTES_OSM = [("data/osm/raw/paraderos-lima-callao.json", "OpenStreetMap (Overpass, Lima y Callao, 2026-12-09), ODbL"),
               ("data/Bus_stops-Lima.geojson", "OpenStreetMap vía osmforcities.org (Cercado de Lima), ODbL")]
osm_asignadas, osm_conflicto = {}, []
# Prueba de control (HOLDOUT=1): borra las coordenadas previas de paradas COR/ALI para medir el acierto del método.
holdout = {}
if os.environ.get("HOLDOUT"):
    for sid, st_ in stops.items():
        if sid.startswith(("COR:", "ALI:")) and st_["stop_lat"]:
            holdout[sid] = (float(st_["stop_lat"]), float(st_["stop_lon"]))
            st_["stop_lat"] = st_["stop_lon"] = ""
cands, fuente_nodo = collections.defaultdict(list), {}
def _cand(nombre_tags, lat, lon, nid, fuente):
    for k in ("name", "alt_name"):
        v = nombre_tags.get(k)
        if not v:
            continue
        for parte in v.split(";"):
            kk = slug(re.sub(r"\(.*?\)", "", parte))
            if kk and all(c[2] != nid for c in cands[kk]):
                cands[kk].append((lat, lon, nid))
                fuente_nodo.setdefault(nid, fuente)
for ruta_f, desc_f in FUENTES_OSM:
    if not os.path.exists(ruta_f):
        continue
    d_ = json.load(open(ruta_f, encoding="utf-8"))
    if "elements" in d_:
        for e in d_["elements"]:
            lat = e.get("lat", e.get("center", {}).get("lat")); lon = e.get("lon", e.get("center", {}).get("lon"))
            if lat is not None:
                _cand(e.get("tags", {}), lat, lon, f"{e['type']}/{e['id']}", desc_f)
    else:
        for ftr in d_["features"]:
            if ftr["geometry"]["type"] == "Point":
                lon, lat = ftr["geometry"]["coordinates"]
                _cand(ftr["properties"], lat, lon, ftr["properties"]["id"], desc_f)

def opciones(sid):
    st_ = stops[sid]
    if st_["stop_lat"]:
        return [(float(st_["stop_lat"]), float(st_["stop_lon"]), "fijo")]
    if not sid.startswith(("COR:", "ALI:")):
        return []
    return cands.get(slug(st_["stop_name"]), [])

def camino_optimo(seqx, SALTO=1500, ATRAS=8):
    """Programación dinámica: elige un candidato por posición (o la salta) minimizando distancia recorrida."""
    pos = [(i, sid, opciones(sid)) for i, sid in enumerate(seqx)]
    pos = [p_ for p_ in pos if p_[2]]
    if len(pos) < 2:
        return pos, []
    best = {}
    for a, (i, sid, ops) in enumerate(pos):
        for ci, c in enumerate(ops):
            mejor = (SALTO * a, None)
            for b in range(max(0, a - ATRAS), a):
                j, _, opsb = pos[b]
                for cj, cb in enumerate(opsb):
                    if (b, cj) not in best:
                        continue
                    dm = hav(c[:2], cb[:2])
                    if dm > 900 * (i - j) + 600:
                        continue
                    costo = best[(b, cj)][0] + dm + SALTO * (a - b - 1)
                    if costo < mejor[0]:
                        mejor = (costo, (b, cj))
            best[(a, ci)] = mejor
    fin = min(best, key=lambda k: best[k][0] + SALTO * (len(pos) - 1 - k[0]))
    camino, k = [], fin
    while k:
        camino.append(k); k = best[k][1]
    return pos, camino[::-1]

for ronda in (1, 2):  # la 2.ª ronda usa como anclas las paradas ubicadas en la 1.ª
    votos = collections.defaultdict(list)
    for rid in routes:
        if not rid.startswith(("CR", "CA", "CM", "CY", "AL-")):
            continue
        for seqx in viajes[rid].values():
            pos, camino = camino_optimo(seqx)
            if len(camino) < 2:
                continue
            anclado = any(pos[a][2][ci][2] == "fijo" for a, ci in camino)
            emparejadas = {pos[a][1] for a, ci in camino if pos[a][2][ci][2] != "fijo"}
            if not anclado and len(emparejadas) < 5:
                continue
            for n_, (a, ci) in enumerate(camino):
                _, sid, ops = pos[a]
                vecinos = [pos[camino[m][0]][1] for m in (n_ - 1, n_ + 1) if 0 <= m < len(camino)]
                if not any(v != sid for v in vecinos):
                    continue  # su único respaldo es ella misma (mismo stop_id repetido en el recorrido)
                if ops[ci][2] != "fijo":
                    votos[sid].append(ops[ci])
    for sid, vs in votos.items():
        ref = collections.Counter(v[2] for v in vs).most_common(1)[0][0]
        c = next(v for v in vs if v[2] == ref)
        if all(hav(c[:2], v[:2]) <= 80 for v in vs):
            stops[sid]["stop_lat"], stops[sid]["stop_lon"] = f"{c[0]:.7f}", f"{c[1]:.7f}"
            osm_asignadas[sid] = ref
            P("stop", sid, fuente_nodo[ref], f"coordenadas APROXIMADAS: {ref} (ronda {ronda}); emparejadas por nombre y coherencia con paradas vecinas del recorrido")
        elif sid not in osm_conflicto:
            osm_conflicto.append(sid)
    osm_conflicto = [x for x in osm_conflicto if x not in osm_asignadas]
    print(f"ronda {ronda}: coordenadas OSM asignadas acumuladas {len(osm_asignadas)} | en conflicto {len(osm_conflicto)}")

# Red de seguridad: si una coordenada OSM deja un salto imposible frente a la parada vecina con coordenadas
# (más de 1.5 x (0.9 km por parada + 0.6 km) + 1 km), se quita y la parada queda en conflicto.
osm_revertidas = []
cambio = True
while cambio:
    cambio = False
    for rid in routes:
        for seqx in viajes[rid].values():
            con = [(i, sid) for i, sid in enumerate(seqx) if stops[sid]["stop_lat"]]
            for (i, a), (j, b) in zip(con, con[1:]):
                pa = (float(stops[a]["stop_lat"]), float(stops[a]["stop_lon"]))
                pb = (float(stops[b]["stop_lat"]), float(stops[b]["stop_lon"]))
                if hav(pa, pb) <= 1.5 * (900 * (j - i) + 600) + 1000:
                    continue
                culpable = next((x for x in (b, a) if x in osm_asignadas), None) or next((x for x in (b, a) if x in osm_ruta), None)
                if culpable:
                    stops[culpable]["stop_lat"] = stops[culpable]["stop_lon"] = ""
                    origen_c = osm_asignadas.pop(culpable, None) or osm_ruta.pop(culpable, None)
                    osm_revertidas.append((culpable, origen_c, rid, a, b, round(hav(pa, pb))))
                    P("stop", culpable, "-", f"coordenada OSM quitada: salto de {round(hav(pa, pb))} m en {rid}")
                    cambio = True
                    break
            if cambio: break
        if cambio: break
osm_conflicto += [r_[0] for r_ in osm_revertidas]
print("coordenadas OSM revertidas por salto imposible:", len(osm_revertidas))
if holdout:
    errs = sorted(round(hav(holdout[k], (float(stops[k]["stop_lat"]), float(stops[k]["stop_lon"]))))
                  for k in holdout if k in osm_asignadas)
    print(f"HOLDOUT: {len(holdout)} paradas con coordenadas conocidas; recuperadas {len(errs)}; "
          f"error mediana {errs[len(errs)//2] if errs else '-'} m; <=100 m: {sum(e <= 100 for e in errs)}; "
          f">300 m: {[e for e in errs if e > 300]}")
    print([(k, round(hav(holdout[k], (float(stops[k]["stop_lat"]), float(stops[k]["stop_lon"]))))) for k in holdout if k in osm_asignadas and hav(holdout[k], (float(stops[k]["stop_lat"]), float(stops[k]["stop_lon"]))) > 100])
    raise SystemExit("prueba de control: no se escribe el GTFS")

# ---------------------------------------------------------------- 5c. Trazados OSM y revisión de paradas contra el trazado
# Fuente: data/osm/raw/rutas-geom-lima-callao.json (Overpass, 9-dic-2026; recorridos SIT, Metropolitano y Metro), ODbL.
# Para cada sentido se prueba el recorrido OSM elegido en 5a y los de la misma ruta (mismo ref / nombre); se queda el
# que más paradas con coordenadas deja a <= 200 m y en orden. Se acepta si cubre >= 80 % (y >= 3) de esas paradas.
# Revisión: cada parada con coordenada OSM se mide contra el trazado aceptado de su ruta:
#   <= 100 m confirmada | <= 300 m aceptable | > 300 m se quita la coordenada (no está sobre el recorrido de su ruta).
GEOM = "data/osm/raw/rutas-geom-lima-callao.json"
trazado_viaje, trazados, revision, quitadas_trazado = {}, {}, [], []
LAT0 = math.cos(math.radians(-12.05))
def xy(la, lo):
    return (lo * 111320 * LAT0, la * 110540)
if os.path.exists(GEOM):
    GR = {e["id"]: e for e in json.load(open(GEOM, encoding="utf-8"))["elements"]}
    def linea(rel):
        ways = [[(q["lat"], q["lon"]) for q in m["geometry"]] for m in rel["members"]
                if m["type"] == "way" and m.get("geometry") and not m["role"].startswith("platform")]
        if not ways:
            return None
        pts = list(ways[0])
        if len(ways) > 1:
            e1 = (ways[1][0], ways[1][-1])
            if min(hav(pts[0], e) for e in e1) < min(hav(pts[-1], e) for e in e1):
                pts.reverse()
        for w in ways[1:]:
            seg = w if hav(pts[-1], w[0]) <= hav(pts[-1], w[-1]) else w[::-1]
            pts.extend(seg[1:] if hav(pts[-1], seg[0]) < 1 else seg)
        out, acum = [], 0.0
        for k, q in enumerate(pts):
            if k:
                acum += hav(pts[k - 1], q)
            out.append((q[0], q[1], acum))
        return out
    def proyecta(L_, coords):
        """Proyección hacia adelante sobre segmentos: devuelve (distancia a lo largo, metros al trazado) o None."""
        XY = [xy(q[0], q[1]) for q in L_]
        k0, res = 0, []
        for c in coords:
            if c is None:
                res.append(None); continue
            px, py = xy(*c)
            mejor, hallado = None, False
            for k in range(k0, len(XY) - 1):
                (ax, ay), (bx, by) = XY[k], XY[k + 1]
                vx, vy = bx - ax, by - ay
                l2 = vx * vx + vy * vy
                t = 0 if l2 == 0 else max(0, min(1, ((px - ax) * vx + (py - ay) * vy) / l2))
                dm = math.hypot(px - ax - t * vx, py - ay - t * vy)
                if dm <= 200:
                    hallado = True
                    if mejor is None or dm < mejor[1]:
                        mejor = (k, dm, L_[k][2] + t * (L_[k + 1][2] - L_[k][2]))
                elif hallado:
                    break  # salió del entorno de 200 m: primer mínimo local
            if mejor:
                k0 = mejor[0]; res.append((mejor[2], mejor[1]))
            else:
                res.append(None)
        return res
    def candidatos_geom(rid):
        out = []
        for r in GR.values():
            t = r["tags"]; ref = t.get("ref", ""); nom = slug(t.get("name", ""))
            if rid in ("L1", "L2"):
                if t.get("route") == "subway" and (("BAYOVAR" in nom) if rid == "L1" else ("SANTA-ANITA" in nom)):
                    out.append(r)
            elif rid in MET_RUTAS:
                corto = {"SXN-22A": "SXN", "LECHUCERO": "L"}.get(rid, rid)
                if t.get("network") == "Metropolitano" and ref == corto and (rid != "SXN-22A" or "22" in nom) \
                        and not (rid == "SXN" and "22" in nom):
                    out.append(r)
            elif t.get("route") == "bus":
                if any(r["id"] == x["id"] for x in candidatos_rel(rid)):
                    out.append(r)
        return out
    lineas = {}
    for rid in routes:
        cand = candidatos_geom(rid)
        for d, seqx in viajes[rid].items():
            coords = [(float(stops[x]["stop_lat"]), float(stops[x]["stop_lon"])) if stops[x]["stop_lat"] else None for x in seqx]
            n_c = sum(c is not None for c in coords)
            mejor = None
            for r in cand:
                if r["id"] not in lineas:
                    base_l = linea(r)
                    lineas[r["id"]] = base_l
                    if base_l:  # en OSM el orden de las vías a veces va al revés del sentido de circulación
                        inv = base_l[::-1]; tot = base_l[-1][2]
                        lineas[f"{r['id']}_R"] = [(q[0], q[1], tot - q[2]) for q in inv]
                for clave_l in (r["id"], f"{r['id']}_R"):
                    L_ = lineas.get(clave_l)
                    if not L_:
                        continue
                    pr = proyecta(L_, coords)
                    ok = sum(x is not None for x in pr)
                    clave = (ok, r["id"] == rel_viaje.get((rid, d)), clave_l == r["id"])
                    if mejor is None or clave > mejor[0]:
                        mejor = (clave, {"id": clave_l}, pr)
            if os.environ.get("DEBUG_TRAZADO") and not (mejor and n_c and mejor[0][0] >= 3 and mejor[0][0] >= 0.8 * n_c):
                print("  sin trazado", rid, d, "cand", [r_["id"] for r_ in cand], "paradas con coord", n_c,
                      "mejor", mejor[0] if mejor else None, mejor[1]["id"] if mejor else "",
                      "".join("x" if v is None else "." for v in (mejor[2] if mejor else [])))
            if mejor and n_c and mejor[0][0] >= 3 and mejor[0][0] >= 0.8 * n_c:
                trazado_viaje[(rid, d)] = mejor[1]["id"]
                trazados[mejor[1]["id"]] = lineas[mejor[1]["id"]]
    # revisión de cada parada con coordenada OSM contra el trazado de su ruta (distancia mínima a cualquier segmento)
    def dist_min(L_, c):
        px, py = xy(*c); XY = [xy(q[0], q[1]) for q in L_]; best = 1e12
        for (ax, ay), (bx, by) in zip(XY, XY[1:]):
            vx, vy = bx - ax, by - ay; l2 = vx * vx + vy * vy
            t = 0 if l2 == 0 else max(0, min(1, ((px - ax) * vx + (py - ay) * vy) / l2))
            best = min(best, math.hypot(px - ax - t * vx, py - ay - t * vy))
        return best
    medidas = collections.defaultdict(list)
    for (rid, d), relid in trazado_viaje.items():
        for sid in viajes[rid][d]:
            if stops[sid]["stop_lat"]:
                medidas[sid].append((dist_min(trazados[relid], (float(stops[sid]["stop_lat"]), float(stops[sid]["stop_lon"]))), rid, d, relid))
    for sid, ms in medidas.items():
        dm, rid, d, relid = min(ms)
        origen_s = "osm_recorrido" if sid in osm_ruta else "osm_nombre" if sid in osm_asignadas else "previa"
        veredicto = "confirmada" if dm <= 100 else "aceptable" if dm <= 300 else ("quitada" if origen_s != "previa" else "revisar (coordenada previa)")
        revision.append({"stop_id": sid, "stop_name": stops[sid]["stop_name"], "route_id": rid, "direction_id": d,
                         "origen": origen_s, "metros_al_trazado": round(dm), "veredicto": veredicto,
                         "trazado": f"relation/{str(relid).replace('_R', '')}" + (" (invertida)" if str(relid).endswith("_R") else "")})
        if veredicto == "quitada":
            stops[sid]["stop_lat"] = stops[sid]["stop_lon"] = ""
            osm_ruta.pop(sid, None); osm_asignadas.pop(sid, None)
            quitadas_trazado.append(sid)
            P("stop", sid, f"OpenStreetMap relation/{str(relid).replace('_R', '')}", f"coordenada OSM quitada: a {round(dm)} m del trazado de {rid}")
    print("5c trazados OSM:", len(trazado_viaje), "sentidos con trazado |", len(trazados), "recorridos |",
          "paradas revisadas", len(revision), dict(collections.Counter(r_["veredicto"] for r_ in revision)))
    os.makedirs("data/revision", exist_ok=True)
    with open("data/revision/revision_paradas.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(revision[0]), lineterminator="\n")
        w.writeheader(); w.writerows(sorted(revision, key=lambda r_: -r_["metros_al_trazado"]))

# ---------------------------------------------------------------- 6. Viajes, frecuencias, trazados
def asigna_shape(seqx):
    pts = [(float(stops[s]["stop_lat"]), float(stops[s]["stop_lon"])) for s in seqx if stops[s]["stop_lat"]]
    if len(pts) != len(seqx):
        return None, None
    mejor = None
    for sh, P_ in shapes.items():
        dist, ok, prev = [], True, -1
        for p in pts:
            j, dm = min(((i, hav(p, (q[1], q[2]))) for i, q in enumerate(P_)), key=lambda t: t[1])
            if dm > TOL_M or P_[j][3] < prev:
                ok = False; break
            prev = P_[j][3]; dist.append(P_[j][3])
        if ok:
            largo = P_[-1][3]
            if mejor is None or largo < mejor[0]:
                mejor = (largo, sh, dist)
    return (mejor[1], mejor[2]) if mejor else (None, None)

freq_por_trip = collections.defaultdict(list)
for f in freq_old:
    freq_por_trip[f["trip_id"]].append(f)

servicios_usados, cambios_freq = set(), []
for rid in routes:
    vs = ven[rid]
    for d, seqx in sorted(viajes[rid].items()):
        propias = [v for v in vs if v[0] == d]
        generales = [v for v in vs if v[0] is None]
        aplicables = propias + generales
        svcs = sorted({v[1] for v in aplicables})
        if not svcs:
            P("trip", f"{rid}_{d}", "-", "SIN HORARIO PUBLICADO: no se crea viaje")
            continue
        sh, dist = asigna_shape(seqx)
        if not sh and (rid, d) in trazado_viaje:  # trazado OSM verificado en 5c
            relid = trazado_viaje[(rid, d)]
            pr = proyecta(trazados[relid], [(float(stops[x]["stop_lat"]), float(stops[x]["stop_lon"])) if stops[x]["stop_lat"] else None for x in seqx])
            sh = f"OSM_{relid}"
            dist = None
            dd, ultimo = [], -1.0
            for x in pr:  # shape_dist_traveled solo donde la proyección es creciente
                if x is not None and x[0] >= ultimo:
                    dd.append(x[0]); ultimo = x[0]
                else:
                    dd.append(None)
            dist_osm = dd
        else:
            dist_osm = None
        for svc in svcs:
            tid = f"{rid}_{d}_{svc}"
            servicios_usados.add(svc)
            trips.append({"route_id": rid, "service_id": svc, "trip_id": tid,
                          "trip_headsign": stops[seqx[-1]]["stop_name"], "direction_id": str(d), "shape_id": sh or ""})
            for i, s in enumerate(seqx):
                stop_times.append({"trip_id": tid, "arrival_time": "", "departure_time": "", "stop_id": s,
                                   "stop_sequence": str(i + 1), "timepoint": "0",
                                   "shape_dist_traveled": f"{dist[i]:.1f}" if dist else
                                   (f"{dist_osm[i]:.1f}" if dist_osm and dist_osm[i] is not None else "")})
            win = [v for v in aplicables if v[1] == svc]
            for v in win:
                ventanas.append({"route_id": rid, "trip_id": tid if v[0] is not None else "", "service_id": svc,
                                 "start_time": v[2], "end_time": v[3], "tramo_texto": v[4], "origen": v[6],
                                 "nota": v[7], "fuente": v[5], "leido": LEIDO})
            # frecuencias heredadas, recortadas a la ventana del portal
            tramos = [(seg(v[2]), seg(v[3])) for v in win if v[6] != "programacion_semanal_plataforma"] or \
                     [(seg(v[2]), seg(v[3])) for v in win]
            for f in freq_por_trip.get(tid, []):
                a, b = seg(f["start_time"]), seg(f["end_time"])
                cortes = [(max(a, x), min(b, y)) for x, y in tramos if max(a, x) < min(b, y)]
                if not cortes:
                    cambios_freq.append((tid, f["start_time"], f["end_time"], "eliminado: fuera de la ventana publicada")); continue
                for x, y in cortes:
                    nf = dict(f, start_time="%02d:%02d:00" % divmod(x // 60, 60), end_time="%02d:%02d:00" % divmod(y // 60, 60))
                    freqs.append(nf)
                    if (x, y) != (a, b):
                        cambios_freq.append((tid, f["start_time"], f["end_time"], f"recortado a {nf['start_time']}-{nf['end_time']}"))
        P("trip", f"{rid}_{d}_*", routes[rid]["route_id"], f"{len(seqx)} paradas; shape {'asignado: ' + sh if sh else 'no asignado'}")

# viajes del GTFS anterior que ya no existen
trips_old = {r["trip_id"] for r in leer(f"{BASE}/trips.txt")}
trips_new = {t["trip_id"] for t in trips}
for tid in sorted(trips_old - trips_new):
    for f in freq_por_trip.get(tid, []):
        cambios_freq.append((tid, f["start_time"], f["end_time"], "eliminado: el viaje ya no existe con esa dirección o servicio"))
for f in freqs:
    P("frequency", f["trip_id"], "GTFS anterior (headway_secs)", f"{f['start_time']}-{f['end_time']}; recortado a la ventana del portal")

# ---------------------------------------------------------------- 7. Tarifas
fares = [
    ("MET-TRONCAL", "3.20", "tarifa_metropolitano", lambda r: r in MET_RUTAS),
    ("MET-ALIMENTADOR", "3.50", "tarifa_metropolitano", lambda r: r.startswith("AL-")),
    ("L1", "1.50", "tarifa_metro", lambda r: r == "L1"),
    ("CR-DIRECTA", "2.43", "tarifa_corredor_rojo", lambda r: r in ("CR201", "CR204", "CR206", "CR209")),
    ("CA-DIRECTA", "2.45", "tarifa_corredor_azul", lambda r: r in ("CA301", "CA303", "CA305", "CA336")),
    ("CA-ZONAL", "1.00", "tarifa_corredor_azul", lambda r: r in ("CA370", "CA371")),
    ("CM-DIRECTA", "2.80", "tarifa_corredor_morado", lambda r: r in ("CM404", "CM405", "CM406", "CM412")),
]
fare_attr, fare_rules = [], []
for fid, precio, tid, pred in fares:
    fare_attr.append({"fare_id": fid, "price": precio, "currency_type": "PEN", "payment_method": "1",
                      "transfers": "0", "agency_id": "ATU", "transfer_duration": ""})
    x = T[tid]
    P("fare", fid, PORTAL + x["pagina"] + " | " + x["imagen"], "tarifa general adulto; zonal, integrada y estudiante solo en transcripciones.json")
    for rid in routes:
        if pred(rid):
            fare_rules.append({"fare_id": fid, "route_id": rid})

# ---------------------------------------------------------------- 8. Escritura
ventanas = list({tuple(v.items()): v for v in ventanas}.values())  # una fila por ventana (sin repetir por sentido ni por página duplicada)
usadas = {st["stop_id"] for st in stop_times}
stops_out = [s for sid, s in stops.items() if sid in usadas]
huerfanas = sorted(set(stops) - usadas)
for sid in huerfanas:
    P("stop", sid, "-", "quitada del feed: ninguna ruta vigente del portal la usa")
for svc, dias in CAL_NUEVOS.items():
    if svc in servicios_usados:
        cal.append(dict(zip(["service_id", "monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"],
                            [svc, *map(str, dias)]), start_date="20251016", end_date="20271231"))
        P("calendar", svc, "portal QR ATU (texto)", "servicio nuevo por días publicados en el portal")

escribir("stops.txt", ["stop_id", "stop_name", "stop_lat", "stop_lon", "location_type", "parent_station", "distrito", "sistema"], stops_out)
escribir("routes.txt", ["route_id", "agency_id", "route_short_name", "route_long_name", "route_desc", "route_type", "route_color", "route_text_color"], routes.values())
escribir("trips.txt", ["route_id", "service_id", "trip_id", "trip_headsign", "direction_id", "shape_id"], trips)
escribir("stop_times.txt", ["trip_id", "arrival_time", "departure_time", "stop_id", "stop_sequence", "timepoint", "shape_dist_traveled"], stop_times)
escribir("frequencies.txt", ["trip_id", "start_time", "end_time", "headway_secs", "exact_times"], freqs)
escribir("calendar.txt", ["service_id", "monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday", "start_date", "end_date"], cal)
escribir("fare_attributes.txt", ["fare_id", "price", "currency_type", "payment_method", "transfers", "agency_id", "transfer_duration"], fare_attr)
escribir("fare_rules.txt", ["fare_id", "route_id"], fare_rules)
escribir("feed_info.txt", ["feed_publisher_name", "feed_publisher_url", "feed_lang", "feed_version"],
         [{"feed_publisher_name": "MetroNow (proyecto académico, no oficial)", "feed_publisher_url": "https://portal.atu.gob.pe/QR/",
           "feed_lang": "es", "feed_version": f"atu-qr-{LEIDO}"}])
escribir("attributions.txt", ["attribution_id", "organization_name", "is_producer", "is_operator", "is_authority", "attribution_url"], [
    {"attribution_id": "ATU", "organization_name": "Autoridad de Transporte Urbano para Lima y Callao (portal QR: rutas, paradas, horarios, tarifas)",
     "is_producer": "0", "is_operator": "0", "is_authority": "1", "attribution_url": PORTAL},
    {"attribution_id": "OSM", "organization_name": "© Colaboradores de OpenStreetMap (coordenadas de paradas y estaciones), ODbL",
     "is_producer": "1", "is_operator": "0", "is_authority": "0", "attribution_url": "https://www.openstreetmap.org/copyright"},
    {"attribution_id": "METRONOW", "organization_name": "MetroNow (proyecto académico, no oficial): integración y transcripción",
     "is_producer": "1", "is_operator": "0", "is_authority": "0", "attribution_url": ""}])
escribir("ventanas_operacion.txt", ["route_id", "trip_id", "service_id", "start_time", "end_time", "tramo_texto", "origen", "nota", "fuente", "leido"], ventanas)
escribir("procedencia.txt", ["entidad", "id", "fuente", "detalle", "leido"], proc)
usados_shape = {t["shape_id"] for t in trips if t["shape_id"]}
with open(f"{OUT}/shapes.txt", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["shape_id", "shape_pt_lat", "shape_pt_lon", "shape_pt_sequence", "shape_dist_traveled"])
    for r in leer(f"{BASE}/shapes.txt"):
        if r["shape_id"] in usados_shape:
            w.writerow([r["shape_id"], r["shape_pt_lat"], r["shape_pt_lon"], r["shape_pt_sequence"], r["shape_dist_traveled"]])
    for relid, L_ in trazados.items():
        if f"OSM_{relid}" in usados_shape:
            for k, q in enumerate(L_):
                w.writerow([f"OSM_{relid}", f"{q[0]:.7f}", f"{q[1]:.7f}", k + 1, f"{q[2]:.1f}"])
            P("shape", f"OSM_{relid}", f"OpenStreetMap relation/{str(relid).replace('_R', '')} (Overpass 2026-12-09), ODbL",
              f"{len(L_)} puntos" + ("; vías recorridas en orden inverso al listado en OSM" if str(relid).endswith("_R") else ""))
for n in ("agency.txt",):
    open(f"{OUT}/{n}", "w", encoding="utf-8").write(open(f"{BASE}/{n}", encoding="utf-8").read())

# ---------------------------------------------------------------- 9. Resumen para el reporte
res = {
    "rutas": len(routes), "rutas_por_sistema": collections.Counter(
        ("metro" if r in ("L1", "L2") else "metropolitano" if r in MET_RUTAS else "corredor" if r[:2] in ("CR", "CA", "CM", "CY") else "alimentador") for r in routes),
    "viajes": len(trips), "stop_times": len(stop_times), "paradas": len(stops_out),
    "paradas_sin_coord": sum(1 for s in stops_out if not s["stop_lat"]),
    "paradas_quitadas": huerfanas, "frecuencias": len(freqs), "cambios_freq": cambios_freq,
    "ventanas": len(ventanas), "ventanas_por_origen": collections.Counter(v["origen"] for v in ventanas),
    "shapes_usados": sorted(usados_shape), "sin_shape": sorted({t["route_id"] for t in trips if not t["shape_id"]}),
    "osm_ruta": osm_ruta, "osm_ruta_conflicto": osm_ruta_conflicto, "rel_usadas": {k: sorted(v) for k, v in rel_usadas.items()},
    "trazado_viaje": {f"{k[0]}_{k[1]}": v for k, v in trazado_viaje.items()}, "quitadas_trazado": quitadas_trazado,
    "osm_asignadas": osm_asignadas, "osm_conflicto": osm_conflicto, "osm_revertidas": osm_revertidas,
    "omitidas": omitidas, "plataforma_sin_ruta": sin_ruta,
    "sin_horario": [p["id"] for p in proc if p["entidad"] == "trip" and "SIN HORARIO" in p["detalle"]],
    "rutas_nuevas": sorted(set(routes) - set(routes_old)), "rutas_quitadas": sorted(set(routes_old) - set(routes)),
    "servicios": sorted(servicios_usados),
}
json.dump(res, open(os.path.join(os.environ.get("TMP_RES", "."), "resumen_integracion.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1, default=list)
for k, v in res.items():
    print(k, ":", v if not isinstance(v, list) or len(v) < 15 else f"{len(v)} elementos")
