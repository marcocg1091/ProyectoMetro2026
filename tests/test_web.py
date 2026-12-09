import json
import tempfile
import threading
import unittest
import urllib.request
from http.server import HTTPServer

from metronow.bot import Bot
from metronow.estado import Almacen
from metronow.web import crear_manejador
from tests.apoyo import feed_real


class TestWeb(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        bot = Bot(feed=feed_real(), almacen=Almacen(tempfile.mkdtemp()))
        cls.srv = HTTPServer(("127.0.0.1", 0), crear_manejador(bot))
        cls.url = f"http://127.0.0.1:{cls.srv.server_port}"
        threading.Thread(target=cls.srv.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()

    def post(self, datos):
        req = urllib.request.Request(self.url + "/api/mensaje", data=json.dumps(datos).encode(), headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req) as r:
            return json.loads(r.read())

    def test_pagina_y_salud(self):
        with urllib.request.urlopen(self.url + "/") as r:
            self.assertIn("MetroNow", r.read().decode())
        with urllib.request.urlopen(self.url + "/salud") as r:
            self.assertEqual(r.status, 200)

    def test_flujo_con_hora_simulada(self):
        datos = {"texto": "¿pasa el B?", "sesion": "abc", "hora": "2026-12-15T07:10"}
        r = self.post(datos)
        self.assertIn("B no está operando", r["respuesta"])
        self.assertIn("Hola, soy MetroNow", r["respuesta"])
        self.assertNotIn("Hola, soy MetroNow", self.post(datos)["respuesta"])


if __name__ == "__main__":
    unittest.main()


class TestSimulacion(unittest.TestCase):
    def test_datos_ruta_a(self):
        from metronow.simulacion import datos_simulacion, servicios_disponibles
        self.assertIn("A_0_LV", [s["trip_id"] for s in servicios_disponibles()])
        d = datos_simulacion("A_0_LV")
        self.assertEqual(d["estaciones"][0]["nombre"], "Naranjal")
        self.assertGreater(len(d["trazado"]), 100)
        self.assertIsNone(datos_simulacion("NO_EXISTE"))

    def test_pagina_dice_que_es_simulacion(self):
        from metronow.pagina_simulacion import PAGINA_SIMULACION
        self.assertIn("SIMULACIÓN ILUSTRATIVA", PAGINA_SIMULACION)
