from reglas import acciones_legales, jugador_en_turno
from modelos import PNJ, Contador

def valor(estado, contador):
    """Valor del estado desde el punto de vista del PNJ (de -1 a +1).

    Cuenta cada llamada como un nodo recorrido (MAX, MIN o final).
    """
    contador.nodos += 1  #nodo recorrido

    if es_final(estado):
        return utilidad(estado)

    acciones = acciones_legales(estado)
    valores = [valor_azar(estado, accion, contador) for accion in acciones]

    if jugador_en_turno(estado) == PNJ:
        return max(valores) # nodo max, decide PNJ
    else:
        return min(valores) # nodo min, decide persona

def mejor_accion(estado, contador):
    """Elige la mejor acción legal para el jugador en turno.

    Devuelve (pares, elegida):
      - pares: lista de (valor, accion), una por cada acción legal
      - elegida: acción con el mejor valor (el mayor si juega el PNJ,
        el menor si juega la persona)

    Desempate: si varias acciones tienen el mismo mejor valor, se escoge
    la primera en el orden de acciones_legales (regla fija, sin azar,
    para que la partida sea reproducible con la semilla).
    """
    acciones = acciones_legales(estado)
    valores = [valor_azar(estado, accion, contador) for accion in acciones]
    if jugador_en_turno(estado) == PNJ:
        mejor_valor = max(valores)
    else:
        mejor_valor = min(valores)

    indice_mejor = valores.index(mejor_valor)  # index devuelve la primera
    return list(zip(valores, acciones)), acciones[indice_mejor]
    