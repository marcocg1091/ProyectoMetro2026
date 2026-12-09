import unittest
from datetime import date

from metronow import config
from tests.apoyo import feed_real

N = config.ESTACION_NARANJAL


class TestFeed(unittest.TestCase):
    def test_sxn22a_para_en_naranjal_al_sur(self):
        self.assertTrue(feed_real().para_en("SXN-22A", 0, N))

    def test_ex11_solo_para_al_norte(self):
        self.assertFalse(feed_real().para_en("EX11", 0, N))
        self.assertTrue(feed_real().para_en("EX11", 1, N))

    def test_servicios_al_sur(self):
        esperados = ["A", "B", "D", "EX10", "EX2", "EX3", "EX5", "LECHUCERO", "SX", "SXN", "SXN-22A"]
        self.assertEqual(feed_real().servicios_que_paran(N, 0), esperados)

    def test_duplicados_unificados(self):
        ex2 = [v for v in feed_real().ventanas_de("EX2", 0) if v.tipo_dia == "LV"]
        self.assertEqual(len(ex2), 1)

    def test_ventana_sin_sentido_aplica_a_ambos(self):
        self.assertTrue(feed_real().ventanas_de("B", 0))
        self.assertTrue(feed_real().ventanas_de("B", 1))

    def test_origen_y_fecha(self):
        f = feed_real()
        self.assertEqual(f.estacion_origen[("B", 0)], "Chimpu Ocllo")
        self.assertEqual(f.estacion_origen[("A", 0)], "Naranjal")
        self.assertEqual(f.fecha_lectura, date(2026, 12, 9))

    def test_sin_programacion_semanal(self):
        self.assertFalse(any(v.origen_ventana == "programacion_semanal_plataforma" for v in feed_real().ventanas))


if __name__ == "__main__":
    unittest.main()
