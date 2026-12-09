"""Adaptador de Claude con un cliente falso: no usa red ni clave."""
import json
import tempfile
import unittest
from types import SimpleNamespace

from metronow import llm
from metronow.bot import Bot
from metronow.estado import Almacen
from metronow.modelos import DESCONOCIDO
from tests.apoyo import feed_real, lima

VALIDOS = {"A", "B", "SX", "SXN", "EX2"}


class ClienteFalso:
    def __init__(self, texto=None, error=None):
        self.texto, self.error = texto, error
        self.messages = self

    def create(self, **kwargs):
        if self.error:
            raise self.error
        return SimpleNamespace(stop_reason="end_turn", content=[SimpleNamespace(type="text", text=self.texto)])


def salida(**datos):
    base = {"servicio": None, "sentido": 0, "intencion": "operando", "otra_estacion": False}
    return json.dumps({**base, **datos})


class TestLLM(unittest.TestCase):
    def test_interpreta_json(self):
        c = llm.crear_interpretador(ClienteFalso(salida(servicio="sx", intencion="minutos")))("cuánto falta el súper", VALIDOS)
        self.assertEqual((c.servicio, c.intencion), ("SX", "minutos"))

    def test_servicio_invalido_y_faltante(self):
        interp = llm.crear_interpretador(ClienteFalso(salida(servicio="EX99")))
        self.assertEqual(interp("x", VALIDOS).servicio, DESCONOCIDO)
        interp = llm.crear_interpretador(ClienteFalso(salida(intencion="conviene")))
        self.assertEqual(interp("me conviene?", VALIDOS).faltante, ["servicio"])

    def test_falla_cae_a_reglas(self):
        c = llm.crear_interpretador(ClienteFalso(error=RuntimeError("sin red")))("¿pasa el SX?", VALIDOS)
        self.assertEqual(c.servicio, "SX")

    def test_redaccion_con_cifra_inventada_no_se_envia(self):
        bot = Bot(feed=feed_real(), almacen=Almacen(tempfile.mkdtemp()))
        bot.redactor = llm.crear_redactor(ClienteFalso("El SX llega en unos 3 minutos. Tú decides."))
        bot.atender("1", "hola", lima("2026-12-15 07:10"))
        r = bot.atender("1", "¿pasa el SX?", lima("2026-12-15 07:10"))
        self.assertNotIn("3 minutos", r)
        self.assertIn("SX está operando", r)

    def test_conectar_sin_sdk_no_rompe(self):
        bot = Bot(feed=feed_real(), almacen=Almacen(tempfile.mkdtemp()))
        llm.conectar(bot)  # sin el paquete anthropic instalado, deja reglas y plantilla
        self.assertIsNotNone(bot.interpretar)


if __name__ == "__main__":
    unittest.main()
