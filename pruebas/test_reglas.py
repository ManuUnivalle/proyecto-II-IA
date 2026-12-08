import os
import sys
import unittest
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from ia import mejor_accion, utilidad
from modelos import ARRECIFE, MANGLAR, MAR, PNJ, PERSONA, Accion, Estado, Contador
from pesca import resultados, umbral_anzuelo


class ReglasTests(unittest.TestCase):
    def test_pdf_last_turn_manglar(self):
        """Contrato de prueba: verifica el desempate del ejemplo oficial."""
        estado = Estado((MAR, MANGLAR), (0, 1, 0, 4, 0),
                        (2, 2), (False, True), 5)
        _, elegida = mejor_accion(estado, Contador())
        self.assertEqual(elegida, Accion(MANGLAR, "anzuelo"))

    def test_weather_moves_to_port_and_loses_one_only_on_one(self):
        """Contrato de prueba: verifica traslado y tormenta en variante B."""
        estado = Estado((MANGLAR, ARRECIFE), (0, 3, 3, 4, 1),
                        (2, 4), (False, False), 4,
                        variante="B")
        accion = Accion(ARRECIFE, "anzuelo")

        consecuencias = resultados(estado, accion)

        self.assertEqual(sum(prob for prob, _ in consecuencias), Fraction(1))
        tormentas = [nuevo for prob, nuevo in consecuencias
                     if nuevo.pos[PERSONA] == 0 and prob > 0]
        self.assertTrue(tormentas)
        self.assertTrue(all(nuevo.puntos[PERSONA] in (1, 4)
                            for nuevo in tormentas))

    def test_weather_cannot_reduce_points_below_zero(self):
        """Contrato de prueba: verifica mínimo cero en tormenta."""
        estado = Estado((MANGLAR, ARRECIFE), (0, 3, 3, 4, 1),
                        (0, 0), (False, False), 4,
                        variante="B")
        consecuencias = resultados(estado, Accion(ARRECIFE, "anzuelo"))
        tormentas = [nuevo for _, nuevo in consecuencias
                     if nuevo.pos[PERSONA] == 0]
        self.assertTrue(tormentas)
        self.assertTrue(all(nuevo.puntos[PERSONA] >= 0
                            for nuevo in tormentas))

    def test_carnada_changes_manglar_threshold(self):
        self.assertEqual(umbral_anzuelo(MANGLAR, False, True), 1)
        self.assertEqual(umbral_anzuelo(MANGLAR, True, True), 2)


if __name__ == "__main__":
    unittest.main()
