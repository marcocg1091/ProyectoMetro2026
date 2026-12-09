"""Estado del pasajero y registro de respuestas (TASK-008; PRD 4.3, DP-5).

Nunca se guarda el número: solo su hash SHA-256 con sal. La sal viene de METRONOW_SAL; si no existe,
se genera una y se guarda en data/estado/sal.txt (no se sube al repo).
"""
from __future__ import annotations

import hashlib
import json
import os
import secrets
from dataclasses import asdict, dataclass
from datetime import datetime, timedelta
from pathlib import Path

from . import config

VIGENCIA_ACLARACION = timedelta(minutes=10)


@dataclass
class EstadoPasajero:
    hash_numero: str
    aviso_enviado: bool = False
    aclaracion_hasta: str | None = None  # ISO; mientras esté vigente, ya se hizo la única aclaración (BR-10)
    intencion_pendiente: str | None = None

    def aclaracion_vigente(self, ahora: datetime) -> bool:
        return bool(self.aclaracion_hasta) and datetime.fromisoformat(self.aclaracion_hasta) >= ahora


class Almacen:
    """Estado por hash en un JSON y registro de conversaciones en JSONL (hasta el fin del piloto + 30 días)."""

    def __init__(self, ruta: Path | str = config.RUTA_ESTADO):
        self.ruta = Path(ruta)
        self.ruta.mkdir(parents=True, exist_ok=True)
        self._archivo = self.ruta / "pasajeros.json"
        self._registro = self.ruta / "registro.jsonl"
        self._datos: dict[str, dict] = (
            json.loads(self._archivo.read_text(encoding="utf-8")) if self._archivo.exists() else {}
        )
        self._sal = self._obtener_sal()

    def _obtener_sal(self) -> str:
        if os.environ.get("METRONOW_SAL"):
            return os.environ["METRONOW_SAL"]
        archivo = self.ruta / "sal.txt"
        if not archivo.exists():
            archivo.write_text(secrets.token_hex(32), encoding="utf-8")
        return archivo.read_text(encoding="utf-8").strip()

    def hash_numero(self, numero: str) -> str:
        return hashlib.sha256((self._sal + numero.strip()).encode("utf-8")).hexdigest()

    def obtener(self, numero: str) -> EstadoPasajero:
        h = self.hash_numero(numero)
        return EstadoPasajero(**self._datos[h]) if h in self._datos else EstadoPasajero(hash_numero=h)

    def guardar(self, estado: EstadoPasajero) -> None:
        self._datos[estado.hash_numero] = asdict(estado)
        self._archivo.write_text(json.dumps(self._datos, ensure_ascii=False, indent=1), encoding="utf-8")

    def registrar(self, estado: EstadoPasajero, momento: datetime, **campos) -> None:
        fila = {"hash": estado.hash_numero, "hora": momento.isoformat(), "semana": momento.strftime("%G-W%V"), **campos}
        with open(self._registro, "a", encoding="utf-8") as f:
            f.write(json.dumps(fila, ensure_ascii=False, default=str) + "\n")
