"""Métrica barrera (PRD sección 9, AC-03.3): 0 respuestas con tiempo estimado en el set de prueba."""
import unittest

from metronow.interprete import interpretar_consulta
from metronow.motor import resolver
from metronow.redaccion import redactar
from metronow.verificador import verificar_cifras
from tests.apoyo import feed_real, lima
from tests.set_prueba import filas

MOMENTOS = [
    lima("2026-12-15 07:10"), lima("2026-12-15 09:00"), lima("2026-12-15 09:05"), lima("2026-12-15 17:30"),
    lima("2026-12-12 01:00"), lima("2026-12-13 12:00"), lima("2026-12-08 07:10"), lima("2026-12-20 07:10"),
]


class TestBarrera(unittest.TestCase):
    def test_cero_tiempos_estimados(self):
        fallas, total = [], 0
        for f in filas():
            c = interpretar_consulta(f["texto"])
            for m in MOMENTOS:
                total += 1
                res = resolver(c, m, feed_real())
                ok, problemas = verificar_cifras(redactar(res, c), res.cifras_permitidas)
                if not ok:
                    fallas.append(f"{f['texto']!r} @ {m:%d-%m %H:%M}: {problemas}")
        print(f"\n[barrera] respuestas con tiempo estimado: {len(fallas)} de {total}")
        self.assertEqual(fallas, [])


if __name__ == "__main__":
    unittest.main()
