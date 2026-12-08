"""Comparación de la Variante A: ¿en qué zonas y turnos se usa la carnada?

Se juegan N partidas de minimax contra minimax en la Variante A y, cada vez
que un jugador elige una acción con carnada, se anota el turno (1 a 6) y la
zona donde pesca. Los turnos pares (2, 4, 6) son del PNJ y los impares de la
persona.

Uso:  python experimento_carnada.py [partidas] [semilla]
      python experimento_carnada.py 10000 1
"""
import sys
from collections import Counter

import ia
from modelos import Contador, NOMBRES, PNJ
from reglas import estado_inicial, jugador_en_turno
from pesca import resultados
from dado import Dados

# Mientras no exista la parte de la Persona 3, se usa el reemplazo provisional.
if not hasattr(ia, "valor_azar"):
    import provisional_p3  # noqa: F401


def jugar_partida(dados, cache, usos, partidas_con_carnada):
    """Juega una partida de la Variante A y anota cada uso de la carnada."""
    estado = estado_inicial("A")
    uso_pnj = False
    while not ia.es_final(estado):
        if estado not in cache:
            cache[estado] = ia.mejor_accion(estado, Contador())[1]
        accion = cache[estado]
        if accion.pesca == "carnada":
            quien = "PNJ" if jugador_en_turno(estado) == PNJ else "Persona"
            usos[(quien, estado.turno + 1, accion.zona_destino)] += 1
            if quien == "PNJ":
                uso_pnj = True
        estado = dados.elegir(resultados(estado, accion))
    if uso_pnj:
        partidas_con_carnada[0] += 1


def imprimir(quien, usos, partidas):
    total = sum(n for (q, _, _), n in usos.items() if q == quien)
    print(f"\nUso de la carnada por el {quien} (total: {total} usos en {partidas} partidas)")
    print(f"{'Turno':<7}{'Zona':<14}{'Veces':>8}{'% de partidas':>16}")
    for (q, turno, zona), n in sorted(usos.items(), key=lambda x: (x[0][1], x[0][2])):
        if q == quien:
            print(f"{turno:<7}{NOMBRES[zona]:<14}{n:>8}{100 * n / partidas:>15.1f}%")


def main():
    partidas = int(sys.argv[1]) if len(sys.argv) > 1 else 10000
    semilla = int(sys.argv[2]) if len(sys.argv) > 2 else 1

    dados = Dados(semilla)
    cache = {}
    usos = Counter()
    partidas_con_carnada = [0]
    for _ in range(partidas):
        jugar_partida(dados, cache, usos, partidas_con_carnada)

    print(f"Variante A | Partidas: {partidas} | Semilla: {semilla}")
    imprimir("PNJ", usos, partidas)
    imprimir("Persona", usos, partidas)
    print(f"\nPartidas en las que el PNJ usó la carnada: "
          f"{partidas_con_carnada[0]} de {partidas} "
          f"({100 * partidas_con_carnada[0] / partidas:.1f}%)")


if __name__ == "__main__":
    main()
