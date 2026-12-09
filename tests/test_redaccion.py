import unittest

from metronow.interprete import interpretar_consulta
from metronow.modelos import Consulta
from metronow.motor import resolver
from metronow.redaccion import redactar
from tests.apoyo import feed_real, lima

MARTES_710 = lima("2026-12-15 07:10")


def texto(consulta_texto, momento=MARTES_710):
    c = interpretar_consulta(consulta_texto)
    return redactar(resolver(c, momento, feed_real()), c)


class TestRedaccion(unittest.TestCase):
    def test_ac_01_1(self):
        t = texto("¿pasa el B?")
        self.assertIn("**B no está operando**", t)
        self.assertIn("Sale de Chimpu Ocllo hoy de 10:00 a 23:00", t)
        self.assertIn("no de paso por Naranjal", t)

    def test_ac_01_3_fuente_y_fecha(self):
        t = texto("¿pasa el SX?")
        self.assertIn("portal de la ATU", t)
        self.assertIn("09-12-2026", t)

    def test_ac_02_2_y_02_4(self):
        t = texto("me conviene esperar el SX?")
        self.assertIn("horario oficial", t)
        self.assertTrue(t.rstrip().endswith("Tú decides."))

    def test_ac_02_3_sin_rango_no_ordena(self):
        t = texto("me conviene esperar el SX?").lower()
        self.assertNotIn("llega antes", t)
        self.assertIn("según el horario oficial", t)

    def test_pide_minutos_da_salidas_del_horario_oficial(self):
        t = texto("¿en cuánto llega el SX?")
        self.assertIn("próximas salidas desde Naranjal", t)
        self.assertIn("7:10, 7:14 y 7:18", t)
        self.assertNotIn("No tengo la hora de llegada", t)
        self.assertNotIn("llega en", t)

    def test_ac_05_1_vencido(self):
        t = texto("¿pasa el SX?", lima("2026-12-20 07:10"))
        self.assertTrue(t.startswith("No sé."))
        self.assertIn("09-12-2026", t)
        self.assertNotIn("operando", t)

    def test_ac_04_2_y_04_3(self):
        self.assertTrue(texto("estoy en Matellini, ¿pasa el A?").startswith("Por ahora solo respondo por el Terminal Naranjal"))
        self.assertTrue(texto("cuéntame un chiste").startswith("Solo respondo sobre transporte público"))

    def test_s_a7_marca_imagen(self):
        self.assertIn("transcrito de una imagen", texto("¿pasa el SXN?"))

    def test_no_para(self):
        self.assertIn("no para en Naranjal rumbo al sur", texto("¿pasa el EX11?"))


if __name__ == "__main__":
    unittest.main()
