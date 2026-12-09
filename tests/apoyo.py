"""Utilidades de prueba: el feed real se carga una sola vez."""
from datetime import datetime
from functools import lru_cache

from metronow import config
from metronow.feed import cargar_feed


@lru_cache(maxsize=1)
def feed_real():
    return cargar_feed(config.RUTA_FEED)


def lima(texto: str) -> datetime:
    """'2026-12-15 07:10' en hora de Lima. El 15-dic-2026 es martes y el feed se leyó el 9-dic-2026."""
    return datetime.fromisoformat(texto).replace(tzinfo=config.ZONA_LIMA)
