"""Experimento 2: minimax contra minimax.

La persona escoge la acción de menor valor y el PNJ la de mayor valor (ambos
con ia.mejor_accion). Se juegan N partidas y se compara el promedio de los
resultados (+1, 0, -1) con el valor del estado inicial.

Uso:  python experimento2.py [variante] [partidas] [semilla]
      python experimento2.py base 10000 1
"""
import sys
import math
from collections import Counter

import ia
from modelos import Contador
from reglas import estado_inicial
from pesca import resultados
from dado import Dados

# Mientras no exista la parte de la Persona 3, se usa el reemplazo provisional.
if not hasattr(ia, "valor_azar"):
    import provisional_p3  # noqa: F401


def jugar_partida(variante, dados, cache):
    """Juega una partida completa y devuelve la utilidad (+1, 0, -1)."""
    estado = estado_inicial(variante)
    while not ia.es_final(estado):
        # Decidir es determinista (desempate fijo), así que se guarda por estado:
        # el mismo estado siempre da la misma decisión y no se recalcula.
        if estado not in cache:
            cache[estado] = ia.mejor_accion(estado, Contador())[1]
        accion = cache[estado]
        estado = dados.elegir(resultados(estado, accion))  # el dado, con sus probabilidades
    return ia.utilidad(estado)


def main():
    variante = sys.argv[1] if len(sys.argv) > 1 else "base"
    partidas = int(sys.argv[2]) if len(sys.argv) > 2 else 10000
    semilla = int(sys.argv[3]) if len(sys.argv) > 3 else 1

    pares, _ = ia.mejor_accion(estado_inicial(variante), Contador())
    valor_inicial = min(v for v, _ in pares)  # empieza la persona: valor de MIN

    dados = Dados(semilla)
    cache = {}
    conteo = Counter()
    for _ in range(partidas):
        conteo[jugar_partida(variante, dados, cache)] += 1

    promedio = (conteo[1] - conteo[-1]) / partidas
    # Error estándar del promedio: desviación de los resultados / raíz de N
    varianza = (conteo[1] + conteo[-1]) / partidas - promedio ** 2
    error = math.sqrt(varianza / partidas)

    print(f"Variante: {variante} | Partidas: {partidas} | Semilla: {semilla}")
    print(f"Victorias PNJ: {conteo[1]} | Empates: {conteo[0]} | Derrotas PNJ: {conteo[-1]}")
    print(f"Valor del estado inicial: {valor_inicial} = {float(valor_inicial):.4f}")
    print(f"Promedio simulado:        {promedio:.4f} (error estándar {error:.4f})")
    print(f"Diferencia: {abs(promedio - float(valor_inicial)):.4f}")


if __name__ == "__main__":
    main()
