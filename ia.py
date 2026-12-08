from reglas import acciones_legales, jugador_en_turno
from modelos import PNJ, PERSONA, Contador
from pesca import resultados

_VALORES_CALCULADOS = {}


def es_final(estado):
    """
    Contrato:
    PRE: estado es válido y turno está entre 0 y 6.
    POST: devuelve True si turno >= 6; no usa evaluación parcial.
    """
    return estado.turno >= 6


def utilidad(estado):
    """
    Contrato:
    PRE: estado es terminal.
    POST: devuelve +1 si gana PNJ, -1 si gana persona y 0 si empatan.
    """
    """Resultado desde el punto de vista del PNJ."""
    if estado.puntos[PNJ] > estado.puntos[PERSONA]:
        return 1
    if estado.puntos[PNJ] < estado.puntos[PERSONA]:
        return -1
    return 0


def valor_azar(estado, accion, contador):
    """Suma ponderada de las posibles consecuencias exactas de una acción."""
    """Contrato:
    PRE: accion es legal y contador pertenece a esta búsqueda.
    POST: devuelve suma exacta probabilidad * valor_hijo.
    """
    total = 0
    for probabilidad, estado_nuevo in resultados(estado, accion):
        total += probabilidad * valor(estado_nuevo, contador)
    return total

def valor(estado, contador):
    """Valor del estado desde el punto de vista del PNJ (de -1 a +1).

    Cuenta cada llamada como un nodo recorrido (MAX, MIN o final).
    """
    """Contrato:
    PRE: estado es válido y contador fue creado para esta decisión.
    POST: devuelve el valor exacto hasta el final; aplica caché sin aproximar.
    """
    contador.nodos += 1  #nodo recorrido

    if estado in _VALORES_CALCULADOS:
        contador.cache[estado] = _VALORES_CALCULADOS[estado]
        return _VALORES_CALCULADOS[estado]

    if es_final(estado):
        resultado = utilidad(estado)
        contador.cache[estado] = resultado
        _VALORES_CALCULADOS[estado] = resultado
        return resultado

    acciones = acciones_legales(estado)
    valores = [valor_azar(estado, accion, contador) for accion in acciones]

    if jugador_en_turno(estado) == PNJ:
        resultado = max(valores) # nodo max, decide PNJ
    else:
        resultado = min(valores) # nodo min, decide persona

    contador.cache[estado] = resultado
    _VALORES_CALCULADOS[estado] = resultado
    return resultado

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
    """Contrato:
    PRE: estado no terminal y tiene al menos una acción legal.
    POST: devuelve (pares valor-acción, acción elegida) siguiendo MAX/MIN y
          desempate por primera acción en el orden legal.
    """
    acciones = acciones_legales(estado)
    valores = [valor_azar(estado, accion, contador) for accion in acciones]
    if jugador_en_turno(estado) == PNJ:
        mejor_valor = max(valores)
    else:
        mejor_valor = min(valores)

    indice_mejor = valores.index(mejor_valor)  # index devuelve la primera
    return list(zip(valores, acciones)), acciones[indice_mejor]
    