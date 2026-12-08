import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import provisional_p3
from reglas import estado_inicial
from turno_pnj import turno_del_pnj

estado = estado_inicial("base")._replace(turno=1)   # le toca al PNJ
print("Devuelve:", turno_del_pnj(estado))