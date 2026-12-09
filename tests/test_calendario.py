import unittest
from datetime import date

from metronow import calendario
from tests.apoyo import lima


class TestCalendario(unittest.TestCase):
    def test_tipos_de_dia(self):
        self.assertEqual(calendario.dias_de_tipo("LV"), {0, 1, 2, 3, 4})
        self.assertEqual(calendario.dias_de_tipo("VIE-SAB"), {4, 5})
        self.assertEqual(calendario.dias_de_tipo("MIE-VIE"), {2, 3, 4})
        self.assertEqual(calendario.dias_de_tipo("SAB-MAR"), {5, 6, 0, 1})
        self.assertEqual(calendario.dias_de_tipo("DOM"), {6})

    def test_hora_mayor_a_24_cuenta_para_el_dia_anterior(self):
        # Sábado 19-dic-2026 a la 1:00 = viernes 18 a las 25:00
        momento = lima("2026-12-19 01:00")
        viernes = date(2026, 12, 18)
        self.assertIn(viernes, calendario.candidatos_dia_servicio(momento))
        self.assertEqual(calendario.segundos_desde(viernes, momento), 25 * 3600)

    def test_limites_inclusivos(self):
        self.assertTrue(calendario.dentro(5 * 3600, 9 * 3600, 9 * 3600))
        self.assertFalse(calendario.dentro(5 * 3600, 9 * 3600, 9 * 3600 + 60))

    def test_feriados(self):
        self.assertTrue(calendario.es_feriado(date(2026, 12, 25)))
        self.assertFalse(calendario.es_feriado(date(2026, 12, 15)))


if __name__ == "__main__":
    unittest.main()
