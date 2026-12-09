"""Registro de llegadas medidas con sesiones de conteo (TASK-009, CU-06).

Uso en el andén (una llegada = el bus se detiene en el andén de su servicio y abre puertas, S-A8):
  python -m metronow.conteo iniciar --medidor MC --servicios "A:0,D:0,EX2:0,EX3:0,EX10:0,SX:0,SXN:0,SXN-22A:0"
  python -m metronow.conteo llegada SX            # sentido 0 por defecto; --sentido 1 para el norte
  python -m metronow.conteo cerrar
  python -m metronow.conteo resumen
Los archivos quedan en data/conteos/ (sesiones.csv y llegadas.csv).
"""
from __future__ import annotations

import argparse
import csv
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path

from . import config
from .rango import intervalos, leer_llegadas, leer_sesiones, parsear_cubiertos

CAMPOS_SESION = ["sesion_id", "estacion", "inicio", "fin", "medidor", "cubiertos"]
CAMPOS_LLEGADA = ["sesion_id", "servicio", "sentido", "hora", "medidor"]
META_TOTAL = 100  # tentativa, en total (PRD sección 9)


def _ahora(texto: str | None) -> datetime:
    if texto:
        return datetime.fromisoformat(texto).replace(tzinfo=config.ZONA_LIMA, second=0, microsecond=0)
    return datetime.now(config.ZONA_LIMA).replace(second=0, microsecond=0)  # hora al minuto (S-A8)


def _filas(archivo: Path) -> list[dict]:
    if not archivo.exists():
        return []
    with open(archivo, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def _escribir(archivo: Path, campos: list[str], filas: list[dict]) -> None:
    archivo.parent.mkdir(parents=True, exist_ok=True)
    with open(archivo, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos)
        w.writeheader()
        w.writerows(filas)


def sesion_abierta(ruta: Path) -> dict | None:
    abiertas = [s for s in _filas(ruta / "sesiones.csv") if not s["fin"]]
    return abiertas[-1] if abiertas else None


def iniciar(ruta: Path, medidor: str, servicios: str, hora: datetime, estacion=config.ESTACION_NARANJAL) -> str:
    if sesion_abierta(ruta):
        raise SystemExit("Ya hay una sesión abierta: ciérrala con 'cerrar'.")
    cubiertos = parsear_cubiertos(servicios)
    if not cubiertos:
        raise SystemExit("Indica los servicios cubiertos, por ejemplo --servicios \"SX:0,EX2:0\".")
    filas = _filas(ruta / "sesiones.csv")
    sesion_id = f"S{len(filas) + 1:03d}-{hora:%Y%m%d-%H%M}"
    filas.append({
        "sesion_id": sesion_id, "estacion": estacion, "inicio": hora.isoformat(), "fin": "", "medidor": medidor,
        "cubiertos": ",".join(f"{s}:{d}" for s, d in sorted(cubiertos)),
    })
    _escribir(ruta / "sesiones.csv", CAMPOS_SESION, filas)
    return sesion_id


def llegada(ruta: Path, servicio: str, sentido: int, hora: datetime) -> str:
    s = sesion_abierta(ruta)
    if not s:
        raise SystemExit("No hay sesión abierta: empieza con 'iniciar'.")
    servicio = servicio.upper()
    if (servicio, sentido) not in parsear_cubiertos(s["cubiertos"]):
        raise SystemExit(f"{servicio} sentido {sentido} no está cubierto en la sesión {s['sesion_id']}.")
    filas = _filas(ruta / "llegadas.csv")
    filas.append({"sesion_id": s["sesion_id"], "servicio": servicio, "sentido": sentido, "hora": hora.isoformat(), "medidor": s["medidor"]})
    _escribir(ruta / "llegadas.csv", CAMPOS_LLEGADA, filas)
    return s["sesion_id"]


def cerrar(ruta: Path, hora: datetime) -> str:
    filas = _filas(ruta / "sesiones.csv")
    abiertas = [f for f in filas if not f["fin"]]
    if not abiertas:
        raise SystemExit("No hay sesión abierta.")
    abiertas[-1]["fin"] = hora.isoformat()
    _escribir(ruta / "sesiones.csv", CAMPOS_SESION, filas)
    return abiertas[-1]["sesion_id"]


def resumen(ruta: Path) -> str:
    llegadas = leer_llegadas(ruta)
    sesiones = leer_sesiones(ruta)
    por_servicio = Counter((ll.servicio, ll.sentido) for ll in llegadas)
    ints = intervalos(sesiones, llegadas)
    lineas = [f"Sesiones: {len(sesiones)} · Llegadas medidas: {len(llegadas)} de {META_TOTAL} (meta tentativa)"]
    for (servicio, sentido), n in sorted(por_servicio.items()):
        lineas.append(f"  {servicio} sentido {sentido}: {n} llegadas, {len(ints.get((servicio, sentido), []))} intervalos")
    return "\n".join(lineas)


def main(argv=None) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="Conteo de llegadas en Naranjal")
    p.add_argument("--ruta", default=str(config.RUTA_CONTEOS))
    sub = p.add_subparsers(dest="cmd", required=True)
    i = sub.add_parser("iniciar")
    i.add_argument("--medidor", required=True)
    i.add_argument("--servicios", required=True)
    i.add_argument("--hora")
    ll = sub.add_parser("llegada")
    ll.add_argument("servicio")
    ll.add_argument("--sentido", type=int, default=0)
    ll.add_argument("--hora")
    c = sub.add_parser("cerrar")
    c.add_argument("--hora")
    sub.add_parser("resumen")
    a = p.parse_args(argv)
    ruta = Path(a.ruta)
    if a.cmd == "iniciar":
        print("Sesión iniciada:", iniciar(ruta, a.medidor, a.servicios, _ahora(a.hora)))
    elif a.cmd == "llegada":
        h = _ahora(a.hora)
        print(f"Llegada {a.servicio.upper()} {h:%H:%M} en", llegada(ruta, a.servicio, a.sentido, h))
    elif a.cmd == "cerrar":
        print("Sesión cerrada:", cerrar(ruta, _ahora(a.hora)))
    else:
        print(resumen(ruta))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
