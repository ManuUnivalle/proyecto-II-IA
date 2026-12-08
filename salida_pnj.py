from interfaz import describir_accion
from modelos import NOMBRES


def imprimir_estado(estado):
    """
    Contrato:
    PRE: estado contiene la representación definida en modelos.Estado.
    POST: imprime posiciones, peces, puntos, redes y carnada si corresponde.
    """
    print("\n=== Estado ===")
    print("Turno:", estado.turno + 1 if estado.turno < 6 else "final")
    print("Posiciones: persona =", NOMBRES[estado.pos[0]],
          "| PNJ =", NOMBRES[estado.pos[1]])
    print("Puntos: persona =", estado.puntos[0], "| PNJ =", estado.puntos[1])
    print("Peces:", dict(zip(NOMBRES, estado.peces)))
    print("Red usada: persona =", estado.red_usada[0],
          "| PNJ =", estado.red_usada[1])
    if estado.variante == "A":
        print("Carnada: persona =", estado.carnada[0],
              "| PNJ =", estado.carnada[1])


def imprimir_turno_pnj(valores, elegida, nodos, tiempo):
    """`valores` es una lista de pares (valor, accion)."""
    """
    Contrato:
    PRE: valores contiene pares (valor, Accion), elegida es una de ellas,
         nodos >= 0 y tiempo >= 0.
    POST: imprime todos los valores y la elección, nodos y tiempo.
    """
    print("--- Turno del PNJ ---")

    for valor, accion in valores:
        print(f"  {describir_accion(accion)}: {valor} ({float(valor):.2f})")

    print(f"Acción elegida: {describir_accion(elegida)}")
    print(f"Nodos recorridos: {nodos}")
    print(f"Tiempo: {tiempo:.4f} s")

