import unittest

from metronow.feed import es_metropolitano
from metronow.interprete import interpretar_consulta
from metronow.modelos import DESCONOCIDO
from tests.apoyo import feed_real
from tests.set_prueba import filas

UMBRAL = 0.90  # provisional, PRD sección 9


def validos():
    return {s for s in feed_real().nombres_servicio if es_metropolitano(s)}


class TestInterprete(unittest.TestCase):
    def test_precision_en_set_de_prueba(self):
        fallas, total = [], 0
        for f in filas():
            total += 1
            c = interpretar_consulta(f["texto"], validos())
            obtenido = (c.servicio or "", c.sentido, c.intencion, ",".join(c.faltante))
            esperado = (f["servicio"], int(f["sentido"]), f["intencion"], f["faltante"])
            if obtenido != esperado:
                fallas.append(f"{f['texto']!r}: {obtenido} != {esperado}")
        precision = 1 - len(fallas) / total
        print(f"\n[interprete] bien interpretadas: {total - len(fallas)} de {total} ({precision:.1%})")
        for x in fallas:
            print("  -", x)
        self.assertGreaterEqual(precision, UMBRAL)

    def test_ac_04_1_conviene_sin_servicio(self):
        c = interpretar_consulta("¿me conviene esperar?", validos())
        self.assertEqual(c.faltante, ["servicio"])

    def test_letra_inicial_no_es_servicio(self):
        self.assertEqual(interpretar_consulta("A qué hora pasa algo", validos()).servicio, None)

    def test_inexistente(self):
        self.assertEqual(interpretar_consulta("pasa el EX99?", validos()).servicio, DESCONOCIDO)


if __name__ == "__main__":
    unittest.main()
