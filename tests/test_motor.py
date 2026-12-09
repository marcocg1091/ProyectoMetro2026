"""Criterios de aceptación del PRD evaluados sobre los campos del ResultadoMotor."""
import unittest
from datetime import date

from metronow import config
from metronow.modelos import DESCONOCIDO, Consulta
from metronow.motor import resolver
from tests.apoyo import feed_real, lima

MARTES_710 = lima("2026-12-15 07:10")


def r(servicio, momento=MARTES_710, sentido=None):
    return resolver(Consulta(texto_original="", servicio=servicio, sentido=sentido), momento, feed_real())


class TestMotor(unittest.TestCase):
    def test_ac_01_1_b_no_opera_y_sale_de_otro_origen(self):
        res = r("B")
        self.assertEqual(res.estado, "no_operando")
        self.assertEqual(res.ventanas_del_dia, [("10:00", "23:00")])
        self.assertEqual(res.estacion_origen, "Chimpu Ocllo")
        self.assertFalse(res.sale_de_estacion)
        self.assertEqual(res.origen_ventana, "imagen")

    def test_ac_01_2_sx_opera_hasta_las_9(self):
        res = r("SX")
        self.assertEqual(res.estado, "operando")
        self.assertEqual(res.ventanas_del_dia, [("5:30", "9:00")])
        self.assertEqual(res.destino, "28 de Julio")

    def test_ac_01_3_fuente_y_fecha(self):
        res = r("SX")
        self.assertEqual(res.fuente, "portal de la ATU")
        self.assertEqual(res.fecha_lectura, date(2026, 12, 9))

    def test_ac_01_4_ex2_terminado_a_las_905(self):
        res = r("EX2", lima("2026-12-15 09:05"))
        self.assertEqual(res.estado, "no_operando")
        self.assertEqual(res.ventanas_del_dia, [("5:00", "9:00")])

    def test_s_a3_ex2_opera_a_las_9_en_punto(self):
        self.assertEqual(r("EX2", lima("2026-12-15 09:00")).estado, "operando")

    def test_ac_01_5_ex11_no_para_al_sur(self):
        self.assertEqual(r("EX11").estado, "no_para_en_estacion")

    def test_ac_01_6_sxn22a_opera_y_sale_de_22_de_agosto(self):
        res = r("SXN-22A")
        self.assertEqual(res.estado, "operando")
        self.assertEqual(res.estacion_origen, "22 de Agosto")
        self.assertEqual(res.ventanas_del_dia, [("6:00", "8:30")])

    def test_ac_02_1_alternativas_exactas(self):
        nombres = sorted(a.servicio for a in r("B").alternativas)
        self.assertEqual(nombres, sorted(["A", "D", "EX2", "EX3", "EX10", "SX", "SXN", "SXN-22A"]))

    def test_ac_05_1_dato_vencido(self):
        res = r("SX", lima("2026-12-17 07:10"))
        self.assertEqual(res.estado, "vencido")
        self.assertEqual(res.alternativas, [])

    def test_ultimo_dia_vigente(self):
        self.assertEqual(r("SX", lima("2026-12-16 07:10")).estado, "operando")

    def test_feriado_rige_horario_de_domingo(self):
        feriado = r("A", lima("2026-12-08 07:10"))  # martes feriado
        domingo = r("A", lima("2026-12-13 07:10"))
        self.assertTrue(feriado.feriado)
        self.assertEqual(feriado.estado, domingo.estado)
        self.assertEqual(feriado.ventanas_del_dia, domingo.ventanas_del_dia)
        self.assertEqual([a.servicio for a in feriado.alternativas], [a.servicio for a in domingo.alternativas])
        self.assertEqual(r("SX", lima("2026-12-08 07:10")).estado, "no_operando")

    def test_lechucero_despues_de_medianoche(self):
        self.assertEqual(r("LECHUCERO", lima("2026-12-12 01:00")).estado, "operando")  # sábado 1:00
        self.assertEqual(r("LECHUCERO", lima("2026-12-15 01:00")).estado, "no_operando")  # martes 1:00

    def test_sxn_dos_ventanas(self):
        res = r("SXN", lima("2026-12-15 17:00"))
        self.assertEqual(res.estado, "operando")
        self.assertEqual(len(res.ventanas_del_dia), 2)

    def test_servicio_inexistente(self):
        self.assertEqual(r("EX99").estado, "no_entendido")
        self.assertEqual(r(DESCONOCIDO).estado, "no_entendido")
        self.assertEqual(r(None).estado, "no_entendido")

    def test_sentido_norte(self):
        res = r("A", sentido=1)
        self.assertEqual(res.estado, "operando")
        self.assertFalse(res.sale_de_estacion)

    def test_cifras_permitidas(self):
        res = r("B")
        for c in ("10", "0", "23", "9", "12", "2026", "7", "22", "28"):
            self.assertIn(c, res.cifras_permitidas)
        self.assertNotIn("4", res.cifras_permitidas)

    def test_nunca_campos_de_tiempo_estimado(self):
        campos = set(vars(r("SX")))
        for prohibido in ("eta", "tiempo_llegada", "proxima_llegada", "minutos"):
            self.assertNotIn(prohibido, campos)


if __name__ == "__main__":
    unittest.main()
