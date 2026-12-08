import random
from fractions import Fraction

from modelos import Estado, Accion
from pesca import resultados


# ------------------------------------------------------------
# 1) PUNTOS ESPERADOS DE UNA ACCIÓN
# ------------------------------------------------------------
def puntos_esperados(estado, accion):
    """
    Contrato:
    PRE: accion es legal en estado.
    POST: devuelve Fraction con los puntos esperados inmediatos del jugador del turno.
    """
    #Calcula los puntos esperados de un jugador al ejecutar `accion` en `estado`.
    jugador = estado.turno % 2

    #guarda cuántos puntos tenía el jugador antes de ejecutar la acción.
    puntos_antes = estado.puntos[jugador]

    total = Fraction(0)

    for p, estado_nuevo in resultados(estado, accion):
        
        ganados = estado_nuevo.puntos[jugador] - puntos_antes

        total += p * ganados

    return total


# ------------------------------------------------------------
# 2) PNJ VORAZ
# ------------------------------------------------------------
def elegir_voraz(estado, acciones):
    """
    Contrato:
    PRE: acciones no está vacío y son legales.
    POST: devuelve la acción con mayor puntos esperados; primer empate conserva el orden.
    """
    #`acciones` es la lista de acciones legales que te da la Persona 1.

    valores = [(puntos_esperados(estado, accion), accion) for accion in acciones]

    mejor_valor = max(valores, key=lambda x: x[0])[0]

    mejores = [accion for valor, accion in valores if valor == mejor_valor]

    return mejores[0]  # Elegí la primera acción en la lista de mejores. Esto es simple y consistente, evitando aleatoriedad en el desempate.


# ------------------------------------------------------------
# 3) PNJ ALEATORIO
# ------------------------------------------------------------
def elegir_aleatorio(acciones, rng):
    """
    Contrato:
    PRE: acciones no está vacío y rng tiene choice().
    POST: devuelve una acción elegida uniformemente por rng.
    """
    #`acciones` es la lista de acciones legales que te da la Persona 1.
    return rng.choice(acciones)