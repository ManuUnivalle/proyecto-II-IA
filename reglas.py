from modelos import PUERTO, MANGLAR, BAHIA, ARRECIFE, MAR, PECES_INICIALES, PERSONA, PNJ, Accion, Estado

# Vecindades (las líneas del mapa)
VECINOS = {
    PUERTO:   (MANGLAR, BAHIA),
    MANGLAR:  (PUERTO, ARRECIFE),
    BAHIA:    (PUERTO, ARRECIFE),
    ARRECIFE: (MANGLAR, BAHIA, MAR),
    MAR:      (ARRECIFE,),
}


def destinos(zona):
    """Zonas a las que se puede ir desde `zona`: quedarse o un vecino."""
    return (zona,) + VECINOS[zona]

def estado_inicial(variante="base"):
    carnada = (1, 1) if variante == "A" else (0, 0)
    return Estado(
        pos=(PUERTO, PUERTO),
        peces=PECES_INICIALES,
        puntos=(0, 0),
        red_usada=(False, False),
        turno=0,
        carnada=carnada,
        variante=variante,
    )

def jugador_en_turno(estado):
    """Empieza la persona: turnos pares = persona, impares = PNJ."""
    return PERSONA if estado.turno % 2 == 0 else PNJ

def acciones_legales(estado):
    """Lista de acciones legales del jugador que tiene el turno."""
    acciones = []
    jugador = jugador_en_turno(estado)
    zona_actual = estado.pos[jugador]
    for zona_destino in destinos(zona_actual):
        if zona_destino == PUERTO or estado.peces[zona_destino] == 0:
            # No se puede pescar
            acciones.append(Accion(zona_destino, None))
        else:
            # Se puede pescar con anzuelo, red o carnada (si hay)
            acciones.append(Accion(zona_destino, "anzuelo"))

            if not estado.red_usada[jugador]:
                acciones.append(Accion(zona_destino, "red"))

            if estado.variante == "A" and estado.carnada[jugador] > 0:
                acciones.append(Accion(zona_destino, "carnada"))

    return acciones

def mover(estado, accion):
    """Mueve al jugador de la posición actual a la posición destino."""
    jugador = jugador_en_turno(estado)
    if jugador == PERSONA:
        pos = (accion.zona_destino, estado.pos[PNJ])
    else:
        pos = (estado.pos[PERSONA], accion.zona_destino)
    return estado._replace(pos=pos)