import unittest

from metronow.verificador import cifras_en, verificar_cifras


class TestVerificador(unittest.TestCase):
    def test_eta_en_digitos_falla(self):
        ok, problemas = verificar_cifras("El SX llega en 5 min.", {"9", "30"})
        self.assertFalse(ok)
        self.assertTrue(problemas)

    def test_eta_en_palabras_falla(self):
        self.assertFalse(verificar_cifras("Pasa en diez minutos.", set())[0])
        self.assertFalse(verificar_cifras("Calcula media hora.", set())[0])

    def test_frase_eta_aunque_la_cifra_este_permitida(self):
        self.assertFalse(verificar_cifras("El próximo bus sale a las 9:00", {"9", "0"})[0])

    def test_horas_y_nombres_permitidos_pasan(self):
        ok, _ = verificar_cifras("El SXN-22A sale de 22 de Agosto de 6:00 a 8:30.", {"22", "6", "0", "8", "30"})
        self.assertTrue(ok)

    def test_cifra_permitida_en_construccion_de_eta_falla(self):
        permitidas = {"3", "10", "9", "0"}  # el 3 viene de "EX3"
        self.assertFalse(verificar_cifras("El SX llega en unos 3 minutos.", permitidas)[0])
        self.assertFalse(verificar_cifras("Pasa en tres minutos.", permitidas)[0])
        self.assertFalse(verificar_cifras("Viene en 10.", permitidas)[0])
        self.assertTrue(verificar_cifras("El EX3 opera de 5:30 a 9:00.", {"3", "5", "30", "9", "0"})[0])

    def test_rango_propio_pasa(self):
        texto = "Intervalo entre buses medido: entre 4 y 7 min, según 25 intervalos."
        self.assertTrue(verificar_cifras(texto, {"4", "7", "25"})[0])

    def test_cifras_en(self):
        self.assertEqual(sorted(cifras_en("de 05:30 a nueve")), ["30", "5", "9"])


if __name__ == "__main__":
    unittest.main()
