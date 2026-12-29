"""Validación de la consulta real, con datos de ejemplo y casos límite."""
import sqlite3
import unittest
from contextlib import closing
from pathlib import Path


SQL = Path(__file__).with_name("evaluacion.sql").read_text(encoding="utf-8")


def evaluar(sustituciones=()):
    consulta = SQL
    for original, cambio in sustituciones:
        if consulta.count(original) != 1:
            raise ValueError(f"Revisa el dato de prueba {original}")
        consulta = consulta.replace(original, cambio)
    with closing(sqlite3.connect(":memory:")) as db:
        return db.execute(consulta).fetchall()


class Evaluacion(unittest.TestCase):
    def test_resultado_y_orden(self):
        self.assertEqual(evaluar(), [
            ("B", 2, 1, 1.0, 0.0),
            ("A", 3, 0, 2.67, 0.0),
            ("C", 2, 1, 3.5, -2.5),
        ])

    def test_cero_frente_a_nulo(self):
        filas = evaluar([("6.0,  0.0", "6.0, NULL")])
        self.assertIn(("C", 1, 2, 1.0, 1.0), filas)

    def test_sin_resultados(self):
        filas = evaluar([("24.0, 23.0", "24.0, NULL"), ("28.0, 29.0", "28.0, NULL")])
        self.assertEqual(filas[-1], ("B", 0, 3, None, None))

    def test_sesgo_cero_no_implica_acierto(self):
        a = next(f for f in evaluar() if f[0] == "A")
        self.assertEqual(a[4], 0)
        self.assertGreater(a[3], 0)


if __name__ == "__main__":
    unittest.main()
