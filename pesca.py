from fractions import Fraction
from modelos import (PUERTO, PUNTOS_POR_PEZ, UMBRAL_ANZUELO, Estado, Accion)

def _reemplazar(tupla, indice, valor):
    """Copia de una tupla de 2 elementos con el elemento `indice` cambiado."""
    lista = list(tupla)
    lista[indice] = valor
    return tuple(lista)

# ------------------------------------------------------------
# 1) UMBRAL DEL ANZUELO
# ------------------------------------------------------------
def umbral_anzuelo(zona, estorbo, con_carnada):

    umbral = UMBRAL_ANZUELO[zona]

    if estorbo:
        umbral += 1

    if con_carnada:
        umbral -= 1

    return max(umbral, 1)


# ------------------------------------------------------------
# 2) PROBABILIDAD DE ÉXITO DEL ANZUELO
# ------------------------------------------------------------
def prob_anzuelo(umbral):
    if umbral > 6:
        return Fraction(0)

    caras = 6 - umbral + 1
    return Fraction(caras, 6)


# ------------------------------------------------------------
# 3) PECES CAPTURADOS CON LA RED
# ------------------------------------------------------------
def capturas_red(d4, estorbo, peces_quedan):

    capturados = max(d4 - 2, 0)

    if estorbo:
        capturados -= 1
        capturados = max(capturados, 0)


    return min(capturados, peces_quedan)


# ------------------------------------------------------------
# 4) RESULTADOS DE UNA ACCIÓN (etapa 1)
# ------------------------------------------------------------
def resultados(estado, accion):

    jugador = estado.turno % 2
    rival = 1 - jugador
    zona = accion.zona_destino

    pos = _reemplazar(estado.pos, jugador, zona)

    base = estado._replace(pos=pos, turno=estado.turno + 1)

    if accion.pesca is None or zona == PUERTO or estado.peces[zona] == 0:
        return [(Fraction(1), base)]

    if pos[rival] == zona:
        estorbo = True
    else:
        estorbo = False

    peces_quedan = estado.peces[zona]

    acumulado = {}

    def agregar(prob, capturados, nuevo_estado):
        puntos_nuevos = estado.puntos[jugador] + capturados * PUNTOS_POR_PEZ[zona]

        peces_nuevos = _reemplazar(nuevo_estado.peces, zona, peces_quedan - capturados)

        puntos_pareja = _reemplazar(nuevo_estado.puntos, jugador, puntos_nuevos)

        resultado = nuevo_estado._replace(peces=peces_nuevos, puntos=puntos_pareja)

        acumulado[resultado] = acumulado.get(resultado, Fraction(0)) + prob


    if accion.pesca == "anzuelo" or accion.pesca == "carnada":
        con_carnada = accion.pesca == "carnada"
        asignado = base
        if con_carnada:
            asignado = base._replace(carnada=_reemplazar(base.carnada, jugador, base.carnada[jugador] - 1))

        p = prob_anzuelo(umbral_anzuelo(zona, estorbo, con_carnada))

        if p > 0:  
            agregar(p, 1, asignado)

        if p < 1:
            agregar(1 - p, 0, asignado)
    
    if accion.pesca == "red":
        asignado = base._replace(red_usada=_reemplazar(base.red_usada, jugador, True))

        for d4 in (1, 2, 3, 4):
            agregar(Fraction(1,4), capturas_red(d4, estorbo, peces_quedan),asignado)
        

    return [(prob, e) for e, prob in acumulado.items()]
