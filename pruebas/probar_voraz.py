import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import random
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from modelos import Accion
from reglas import estado_inicial, acciones_legales
from pnj_comparacion import puntos_esperados, elegir_voraz, elegir_aleatorio

# Estado inicial, pero con el turno en 1 para que juegue el PNJ
estado = estado_inicial("base")._replace(turno=1)
acciones = acciones_legales(estado)

for a in acciones:
    print(a, puntos_esperados(estado, a))

print("Voraz elige:", elegir_voraz(estado, acciones))
print("Aleatorio elige:", elegir_aleatorio(acciones, random.Random(7)))