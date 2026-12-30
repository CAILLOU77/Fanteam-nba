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
            ("B", 2, 1, 66.7, 1.0, 0.0),
            ("A", 3, 0, 100.0, 2.67, 0.0),
            ("C", 2, 1, 66.7, 3.5, -2.5),
        ])

    def test_cero_frente_a_nulo(self):
        # Una previsión exacta de cero es una observación, no un dato pendiente.
        exacto = evaluar([("6.0,  0.0", "0.0,  0.0")])
        self.assertIn(("C", 2, 1, 66.7, 0.5, 0.5), exacto)
        filas = evaluar([("6.0,  0.0", "6.0, NULL")])
        self.assertIn(("C", 1, 2, 33.3, 1.0, 1.0), filas)

    def test_sin_resultados(self):
        filas = evaluar([("24.0, 23.0", "24.0, NULL"), ("28.0, 29.0", "28.0, NULL")])
        self.assertEqual(filas[-1], ("B", 0, 3, 0.0, None, None))
        # Si no llega ningún resultado, no se fabrica un ranking de ceros.
        sin_datos = evaluar([(par, par.split(",")[0] + ", NULL") for par in (
            "30.0, 34.0", "24.0, 23.0", "6.0,  0.0", "28.0, 24.0",
            "12.0, 13.0", "31.0, 31.0", "28.0, 29.0",
        )])
        self.assertEqual(sin_datos, [(j, 0, 3, 0.0, None, None) for j in "ABC"])

    def test_sesgo_cero_no_implica_acierto(self):
        a = next(f for f in evaluar() if f[0] == "A")
        self.assertEqual(a[5], 0)
        self.assertGreater(a[4], 0)


if __name__ == "__main__":
    unittest.main()
