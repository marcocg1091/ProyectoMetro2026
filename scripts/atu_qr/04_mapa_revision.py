"""Genera un mapa HTML para revisar a ojo las coordenadas del GTFS, y una lista de paradas sospechosas.

Entrada: data/gtfs/{stops,routes,trips,stop_times,shapes,procedencia}.txt y data/revision/revision_paradas.csv
Salida:  data/revision/mapa_paradas.html   (abrir en el navegador; usa Leaflet y teselas de OpenStreetMap)
         data/revision/sospechosas.csv      (tramos largos entre paradas consecutivas, ordenados de mayor a menor)
Uso: python -I -X utf8 scripts/atu_qr/04_mapa_revision.py   (desde la raíz del repo)
"""
import csv, json, math, os, collections

G, OUT = "data/gtfs", "data/revision"
os.makedirs(OUT, exist_ok=True)
L = lambda n: list(csv.DictReader(open(os.path.join(G, n), encoding="utf-8")))

def hav(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    x = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 12742000 * math.asin(math.sqrt(x))

# origen de la coordenada de cada parada (última entrada de procedencia que habla de coordenadas)
origen = {}
for p in L("procedencia.txt"):
    if p["entidad"] != "stop":
        continue
    d, f = p["detalle"], p["fuente"]
    if "quitada" in d or "SIN COORDENADAS" in d:
        origen[p["id"]] = "sin"
    elif "recorrido route=bus" in f:
        origen[p["id"]] = "osm_recorrido"
    elif "APROXIMADAS" in d:
        origen[p["id"]] = "osm_nombre"
    elif "OpenStreetMap nodo" in d:
        origen[p["id"]] = "osm_estacion"
    elif "legado" in d:
        origen[p["id"]] = "legado"

stops = {}
for s in L("stops.txt"):
    o = origen.get(s["stop_id"], "legado") if s["stop_lat"] else "sin"
    stops[s["stop_id"]] = {"n": s["stop_name"], "la": float(s["stop_lat"]) if s["stop_lat"] else None,
                           "lo": float(s["stop_lon"]) if s["stop_lon"] else None, "o": o}

veredicto = {}
if os.path.exists(os.path.join(OUT, "revision_paradas.csv")):
    for r in csv.DictReader(open(os.path.join(OUT, "revision_paradas.csv"), encoding="utf-8")):
        veredicto[r["stop_id"]] = f"{r['veredicto']} ({r['metros_al_trazado']} m del trazado OSM de {r['route_id']})"
for sid, v in veredicto.items():
    if sid in stops:
        stops[sid]["v"] = v
shapes = collections.defaultdict(list)
for r in L("shapes.txt"):
    shapes[r["shape_id"]].append((int(r["shape_pt_sequence"]), round(float(r["shape_pt_lat"]), 5), round(float(r["shape_pt_lon"]), 5)))
shape_dir = {}
routes = {r["route_id"]: r for r in L("routes.txt")}
seqs = collections.defaultdict(list)
for r in L("stop_times.txt"):
    seqs[r["trip_id"]].append(r["stop_id"])
recorridos = {}  # route_id -> {dir: [stop_id]}
for t in L("trips.txt"):
    recorridos.setdefault(t["route_id"], {}).setdefault(t["direction_id"], seqs[t["trip_id"]])
    if t["shape_id"]:
        shape_dir.setdefault(t["route_id"], {}).setdefault(t["direction_id"], t["shape_id"])

sosp = []
for rid, dirs in recorridos.items():
    for d, sq in dirs.items():
        con = [(i, s) for i, s in enumerate(sq) if stops[s]["la"] is not None]
        for (i, a), (j, b) in zip(con, con[1:]):
            m = hav((stops[a]["la"], stops[a]["lo"]), (stops[b]["la"], stops[b]["lo"]))
            conf = lambda x: stops[x].get("v", "").startswith(("confirmada", "aceptable")) or stops[x]["o"] in ("legado", "osm_estacion")
            sosp.append({"metros": round(m), "paradas_entre": j - i - 1, "route_id": rid, "direction_id": d,
                         "desde": a, "origen_desde": stops[a]["o"], "hasta": b, "origen_hasta": stops[b]["o"],
                         "veredicto": "tramo real: ambas paradas sobre el trazado OSM de la ruta" if conf(a) and conf(b)
                         else "revisar: al menos una parada sin verificar contra trazado"})
# solo interesan los tramos con al menos una coordenada derivada de OSM (los expresos saltan estaciones a propósito)
sosp = [x for x in sosp if x["origen_desde"].startswith("osm_n") or x["origen_desde"] == "osm_recorrido"
        or x["origen_hasta"].startswith("osm_n") or x["origen_hasta"] == "osm_recorrido"]
sosp.sort(key=lambda x: -x["metros"] / (x["paradas_entre"] + 1))
with open(os.path.join(OUT, "sospechosas.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(sosp[0]), lineterminator="\n")
    w.writeheader()
    w.writerows([s for s in sosp if s["metros"] > 1200])

datos = {"stops": stops,
         "routes": {rid: {"n": f"{routes[rid]['route_short_name']} · {routes[rid]['route_long_name']}",
                          "c": "#" + (routes[rid]["route_color"] or "555555"), "d": recorridos[rid],
                          "s": {d: [[p[1], p[2]] for p in sorted(shapes[sh])] for d, sh in shape_dir.get(rid, {}).items()}}
                    for rid in sorted(recorridos)}}
html = """<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><title>MetroNow · revisión de paradas</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css">
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
<style>
 html,body{margin:0;height:100%;font:14px system-ui,sans-serif}
 #panel{position:absolute;z-index:1000;top:10px;left:50px;background:#fff;padding:10px 12px;border-radius:8px;
        box-shadow:0 1px 6px rgba(0,0,0,.3);max-width:340px}
 #map{height:100%} select{width:100%;margin:6px 0}
 .lg span{display:inline-block;width:10px;height:10px;border-radius:50%;margin:0 4px 0 10px;vertical-align:middle}
 small{color:#555}
</style></head><body>
<div id="panel"><b>Revisión de paradas del GTFS</b><br>
<select id="ruta"></select>
<label><input type="checkbox" id="largos" checked> Marcar en rojo los tramos de más de 1,2 km</label>
<div class="lg"><span style="background:#2e7d32"></span>recorrido OSM<span style="background:#ef6c00"></span>nombre OSM<br>
<span style="background:#1565c0"></span>GTFS anterior / estación<span style="background:#9e9e9e"></span>sin coordenadas (lista)<br>
<small>Franja gris ancha: trazado OSM de la ruta (shapes.txt).</small></div>
<div id="info"><small></small></div></div>
<div id="map"></div>
<script>
const D = __DATOS__;
const COL = {osm_recorrido:"#2e7d32", osm_nombre:"#ef6c00", legado:"#1565c0", osm_estacion:"#1565c0"};
const map = L.map("map").setView([-12.05, -77.04], 11);
L.tileLayer("https://tile.openstreetmap.org/{z}/{x}/{y}.png",
  {maxZoom: 19, attribution: "© colaboradores de OpenStreetMap"}).addTo(map);
const capa = L.layerGroup().addTo(map), sel = document.getElementById("ruta");
for (const [id, r] of Object.entries(D.routes)) sel.add(new Option(r.n, id));
function hav(a, b){const R=6371000,t=Math.PI/180,x=Math.sin((b[0]-a[0])*t/2)**2+
  Math.cos(a[0]*t)*Math.cos(b[0]*t)*Math.sin((b[1]-a[1])*t/2)**2;return 2*R*Math.asin(Math.sqrt(x));}
function dibuja(){
  capa.clearLayers(); const r = D.routes[sel.value], pts = [], sin = [];
  for (const [d, line] of Object.entries(r.s || {}))
    L.polyline(line, {color: "#000", weight: 7, opacity: .12}).bindTooltip("trazado sentido " + d).addTo(capa);
  for (const [d, sq] of Object.entries(r.d)) {
    let prev = null;
    sq.forEach((sid, i) => {
      const s = D.stops[sid];
      if (s.la === null) { if (d === "0") sin.push(s.n); return; }
      const p = [s.la, s.lo]; pts.push(p);
      L.circleMarker(p, {radius: 6, color: "#fff", weight: 1, fillColor: COL[s.o] || "#000", fillOpacity: .95})
        .bindPopup(`<b>${i+1}. ${s.n}</b><br>${sid}<br>origen: ${s.o}<br>sentido ${d}` + (s.v ? `<br>revisión: ${s.v}` : "")).addTo(capa);
      if (prev) { const m = hav(prev, p), largo = document.getElementById("largos").checked && m > 1200;
        L.polyline([prev, p], {color: largo ? "#d50000" : r.c, weight: largo ? 5 : 3, opacity: d === "0" ? .8 : .45,
          dashArray: d === "0" ? null : "6 6"}).bindTooltip(Math.round(m) + " m").addTo(capa); }
      prev = p;
    });
  }
  if (pts.length) map.fitBounds(pts, {padding: [30, 30]});
  document.getElementById("info").innerHTML = "<small>Sentido 0: línea continua; sentido 1: punteada.<br>" +
    (sin.length ? `<b>${sin.length} paradas sin coordenadas (sentido 0):</b> ${sin.join(", ")}` : "Todas las paradas del sentido 0 tienen coordenadas.") + "</small>";
}
sel.onchange = dibuja; document.getElementById("largos").onchange = dibuja; dibuja();
</script></body></html>"""
open(os.path.join(OUT, "mapa_paradas.html"), "w", encoding="utf-8").write(
    html.replace("__DATOS__", json.dumps(datos, ensure_ascii=False, separators=(",", ":"))))
c = collections.Counter(s["o"] for s in stops.values())
print("paradas por origen:", dict(c))
largos = [s for s in sosp if s["metros"] > 1200]
print("tramos de más de 1,2 km:", len(largos), dict(collections.Counter(s["veredicto"][:12] for s in largos)))
for s in [s for s in sosp if s["metros"] > 1200][:15]:
    print(f"  {s['metros']:>5} m ({s['paradas_entre']} sin coord. entre) {s['route_id']} s{s['direction_id']}: "
          f"{s['desde']} [{s['origen_desde']}] -> {s['hasta']} [{s['origen_hasta']}]")
