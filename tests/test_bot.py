import tempfile
import unittest
from pathlib import Path

from metronow import textos
from metronow.bot import Bot
from metronow.estado import Almacen
from tests.apoyo import feed_real, lima

T = lima("2026-12-15 07:10")
NUM = "+51987654321"


class TestBot(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp()
        self.bot = Bot(feed=feed_real(), almacen=Almacen(self.dir))

    def test_ac_07_1_aviso_una_sola_vez(self):
        r1 = self.bot.atender(NUM, "¿pasa el SX?", T)
        r2 = self.bot.atender(NUM, "¿pasa el SX?", T)
        self.assertTrue(r1.startswith(textos.AVISO_PRIVACIDAD))
        self.assertNotIn(textos.AVISO_PRIVACIDAD, r2)

    def test_ac_04_1_una_aclaracion_y_conserva_intencion(self):
        self.bot.atender(NUM, "hola", T)
        r = self.bot.atender(NUM, "¿me conviene esperar?", T)
        self.assertEqual(r, textos.ACLARACION_SERVICIO)
        r = self.bot.atender(NUM, "el SX", T)
        self.assertIn("SX está operando", r)
        self.assertIn("No tengo datos para saber cuál pasa antes", r)  # intención "conviene" conservada

    def test_br_10_segunda_falla_responde_no_se(self):
        self.bot.atender(NUM, "hola", T)
        self.bot.atender(NUM, "¿me conviene esperar?", T)
        self.assertEqual(self.bot.atender(NUM, "no sé, cualquiera", T), textos.NO_SE_NO_ENTENDIDO)

    def test_aclaracion_vence_a_los_10_min(self):
        self.bot.atender(NUM, "hola", T)
        self.bot.atender(NUM, "¿me conviene esperar?", T)
        r = self.bot.atender(NUM, "¿me conviene esperar?", lima("2026-12-15 07:25"))
        self.assertEqual(r, textos.ACLARACION_SERVICIO)

    def test_numero_nunca_en_disco(self):
        self.bot.atender(NUM, "¿pasa el B?", T)
        for archivo in Path(self.dir).iterdir():
            contenido = archivo.read_text(encoding="utf-8")
            self.assertNotIn("987654321", contenido, archivo.name)

    def test_redactor_con_cifra_inventada_cae_a_plantilla(self):
        self.bot.redactor = lambda res, c: "El SX llega en 4 minutos."
        self.bot.atender(NUM, "hola", T)
        r = self.bot.atender(NUM, "¿pasa el SX?", T)
        self.assertNotIn("4 minutos", r)
        self.assertIn("SX está operando", r)

    def test_redactor_que_falla_cae_a_plantilla(self):
        def roto(res, c):
            raise RuntimeError("sin red")
        self.bot.redactor = roto
        self.bot.atender(NUM, "hola", T)
        self.assertIn("SX está operando", self.bot.atender(NUM, "¿pasa el SX?", T))


if __name__ == "__main__":
    unittest.main()
