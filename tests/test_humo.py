import ast
import pathlib
import sys
import unittest

PAQUETE = pathlib.Path(__file__).resolve().parent.parent / "metronow"
OPCIONALES = {"anthropic"}  # solo en llm.py y dentro de una función


class TestHumo(unittest.TestCase):
    def test_solo_biblioteca_estandar(self):
        for archivo in PAQUETE.glob("*.py"):
            arbol = ast.parse(archivo.read_text(encoding="utf-8"))
            for nodo in arbol.body:  # solo imports de nivel superior
                if isinstance(nodo, ast.Import):
                    modulos = [a.name.split(".")[0] for a in nodo.names]
                elif isinstance(nodo, ast.ImportFrom) and nodo.level == 0:
                    modulos = [nodo.module.split(".")[0]]
                else:
                    continue
                for m in modulos:
                    self.assertTrue(
                        m in sys.stdlib_module_names or m == "metronow",
                        f"{archivo.name} importa {m}, que no es de la biblioteca estándar",
                    )


if __name__ == "__main__":
    unittest.main()
