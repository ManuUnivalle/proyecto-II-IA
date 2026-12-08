import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from modelos import *
from pesca import resultados

# Ejemplo del PDF: turno 6, PNJ en el Manglar con 2 puntos
estado = Estado((MAR, MANGLAR), (0, 1, 0, 4, 0), (2, 2), (False, True), 5)

for a in [Accion(MANGLAR, "anzuelo"), Accion(ARRECIFE, "anzuelo"), Accion(PUERTO, None)]:
    print(NOMBRES[a.zona_destino], a.pesca)
    for p, e in resultados(estado, a):
        print("   ", p, "puntos:", e.puntos, "turno:", e.turno)