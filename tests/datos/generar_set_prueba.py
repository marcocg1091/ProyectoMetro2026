"""Genera tests/datos/set_prueba.csv: consultas SINTÉTICAS (origen = sintetica) con su interpretación esperada.

Las frases reales del andén (origen = anden) se agregan a mano al final del CSV y se reportan aparte (PRD, P7).
Uso: python tests/datos/generar_set_prueba.py
"""
import csv
from pathlib import Path

SUPERFICIES = {
    "A": ["A"], "B": ["B"], "D": ["D"],
    "EX2": ["EX2", "expreso 2", "expreso dos"], "EX3": ["ex3", "Expreso 3"], "EX5": ["EX5", "expreso cinco"],
    "EX10": ["EX10", "expreso 10"], "EX11": ["EX 11", "expreso once"],
    "SX": ["SX", "súper expreso", "super expreso"], "SXN": ["SXN", "super expreso norte", "sx norte"],
    "SXN-22A": ["SXN 22", "SXN-22A"], "LECHUCERO": ["lechucero", "Lechucero"],
}
OPERANDO = ["¿pasa el {s}?", "{s} a esta hora", "¿está operando el {s}?", "hay {s} ahora?"]
MINUTOS = ["¿en cuánto llega el {s}?", "cada cuánto pasa el {s}?", "cuántos minutos falta para el {s}",
           "a qué hora llega el {s}", "cuanto demora el {s}"]
CONVIENE = ["me conviene esperar el {s}?", "espero el {s} o tomo otro?"]

filas = []
for servicio, sup in SUPERFICIES.items():
    for grupo, intencion in ((OPERANDO, "operando"), (MINUTOS, "minutos"), (CONVIENE, "conviene")):
        for i, plantilla in enumerate(grupo):
            filas.append((plantilla.format(s=sup[i % len(sup)]), servicio, 0, intencion, ""))
    filas.append((f"¿pasa el {sup[0]} al norte?", servicio, 1, "operando", ""))

filas += [
    ("me conviene esperar?", "", 0, "conviene", "servicio"),
    ("cuanto falta?", "", 0, "minutos", "servicio"),
    ("¿pasa algún bus ahora?", "", 0, "operando", "servicio"),
    ("en cuántos minutos llega mi bus", "", 0, "minutos", "servicio"),
    ("estoy en Matellini, ¿pasa el A?", "A", 0, "fuera_alcance", ""),
    ("desde Estación Central pasa el C?", "C", 0, "fuera_alcance", ""),
    ("en la estación Canaval hay expreso 2?", "EX2", 0, "fuera_alcance", ""),
    ("cuéntame un chiste", "", 0, "otro_tema", ""),
    ("quién ganó el partido de ayer", "", 0, "otro_tema", ""),
    ("escríbeme un poema", "", 0, "otro_tema", ""),
    ("¿pasa el EX99?", "desconocido", 0, "operando", ""),
    ("el expreso 40 a esta hora?", "desconocido", 0, "operando", ""),
    ("¿el SX va a 28 de Julio?", "SX", 0, "operando", ""),
    ("A qué hora llega el SX", "SX", 0, "minutos", ""),
]

ruta = Path(__file__).with_name("set_prueba.csv")
with open(ruta, "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["texto", "servicio", "sentido", "intencion", "faltante", "origen"])
    for fila in filas:
        w.writerow([*fila, "sintetica"])
print(f"{len(filas)} consultas, {sum(1 for x in filas if x[3] == 'minutos')} piden minutos -> {ruta}")
