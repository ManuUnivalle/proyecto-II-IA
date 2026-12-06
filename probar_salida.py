from fractions import Fraction
from modelos import Accion, MANGLAR, PUERTO, ARRECIFE
from salida_pnj import imprimir_turno_pnj

valores = [
    (Fraction(5, 6), Accion(MANGLAR, "anzuelo")),
    (Fraction(0), Accion(PUERTO, None)),
    (Fraction(1, 2), Accion(ARRECIFE, "anzuelo")),
]
imprimir_turno_pnj(valores, Accion(MANGLAR, "anzuelo"), 1234, 0.0123)