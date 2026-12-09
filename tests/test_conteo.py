import tempfile
import unittest
from datetime import timedelta
from pathlib import Path

from metronow import conteo
from metronow.interprete import interpretar_consulta
from metronow.motor import resolver
from metronow.rango import buscador_desde_conteos, intervalos, leer_llegadas, leer_sesiones
from metronow.redaccion import redactar
from metronow.verificador import verificar_cifras
from tests.apoyo import feed_real, lima


class TestConteo(unittest.TestCase):
    def setUp(self):
        self.ruta = Path(tempfile.mkdtemp())

    def _sesion(self, inicio, llegadas_sx, servicios="SX:0,EX2:0"):
        conteo.iniciar(self.ruta, "MC", servicios, inicio)
        for minutos in llegadas_sx:
            conteo.llegada(self.ruta, "SX", 0, inicio + timedelta(minutes=minutos))
        conteo.cerrar(self.ruta, inicio + timedelta(hours=1))

    def test_ac_06_1_y_06_2(self):
        self._sesion(lima("2026-12-10 07:00"), [1, 5])
        s = leer_sesiones(self.ruta)[0]
        self.assertEqual(s.medidor, "MC")
        self.assertIn(("SX", 0), s.cubiertos)
        self.assertIsNotNone(s.fin)
        self.assertEqual(len(leer_llegadas(self.ruta)), 2)

    def test_servicio_no_cubierto_se_rechaza(self):
        conteo.iniciar(self.ruta, "MC", "SX:0", lima("2026-12-10 07:00"))
        with self.assertRaises(SystemExit):
            conteo.llegada(self.ruta, "EX2", 0, lima("2026-12-10 07:05"))

    def test_ac_06_3_intervalos_solo_dentro_de_la_sesion(self):
        self._sesion(lima("2026-12-10 07:00"), [10, 20])
        self._sesion(lima("2026-12-11 07:00"), [15])
        ints = intervalos(leer_sesiones(self.ruta), leer_llegadas(self.ruta))
        self.assertEqual([m for _, m in ints[("SX", 0)]], [10.0])

    def test_ac_06_4_resumen(self):
        self._sesion(lima("2026-12-10 07:00"), [1, 5, 9])
        self.assertIn("Llegadas medidas: 3 de 100", conteo.resumen(self.ruta))

    def test_sin_datos_suficientes_no_hay_rango(self):
        self._sesion(lima("2026-12-10 07:00"), [0, 6, 12])
        self.assertIsNone(buscador_desde_conteos(self.ruta)("SX", 0, lima("2026-12-15 07:30")))

    def test_ac_03_2_rango_valido(self):
        for dia in range(10, 15):  # 5 mañanas × 6 intervalos de 4 a 9 min en la franja de las 7
            minutos, t = [0], 0
            for paso in (4, 5, 6, 7, 8, 9):
                t += paso
                minutos.append(t)
            self._sesion(lima(f"2026-12-{dia} 07:00"), minutos)
        buscar = buscador_desde_conteos(self.ruta)
        rango = buscar("SX", 0, lima("2026-12-15 07:59"))
        self.assertIsNotNone(rango)
        self.assertGreaterEqual(rango.n, 20)
        c = interpretar_consulta("¿en cuánto llega el SX?")
        res = resolver(c, lima("2026-12-15 07:59"), feed_real(), buscar)
        texto = redactar(res, c)
        self.assertIn(f"entre {rango.minimo} y {rango.maximo} min", texto)
        self.assertIn("no una predicción", texto)
        self.assertTrue(verificar_cifras(texto, res.cifras_permitidas)[0])


if __name__ == "__main__":
    unittest.main()
