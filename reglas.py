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
    """Contrato:
    PRE: zona es 0..4.
    POST: devuelve la zona actual seguida de sus vecinas, sin repetir.
    """
    return (zona,) + VECINOS[zona]

def estado_inicial(variante="base"):
    """
    Contrato:
    PRE: variante pertenece a {"base", "A", "B"}.
    POST: crea el estado inicial válido; variante A inicia 1 carnada por jugador.
    Raises: no valida variante: estados desconocidos conservan carnada cero.
    """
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
    """Contrato:
    PRE: estado.turno es entero entre 0 y 5.
    POST: devuelve PERSONA en turnos pares y PNJ en turnos impares.
    """
    return PERSONA if estado.turno % 2 == 0 else PNJ

def acciones_legales(estado):
    """Lista de acciones legales del jugador que tiene el turno."""
    """Contrato:
    PRE: estado es válido y turno < 6.
    POST: devuelve todas las acciones navegables y legalmente pescables,
          sin incluir pesca en Puerto ni en zonas sin peces.
    """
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
    """Contrato:
    PRE: accion.zona_destino pertenece a destinos(zona_actual).
    POST: devuelve un estado con solo la posición del jugador actual cambiada.
    """
    jugador = jugador_en_turno(estado)
    if jugador == PERSONA:
        pos = (accion.zona_destino, estado.pos[PNJ])
    else:
        pos = (estado.pos[PERSONA], accion.zona_destino)
    return estado._replace(pos=pos)