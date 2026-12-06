from interfaz import describir_accion


def imprimir_turno_pnj(valores, elegida, nodos, tiempo):
    """`valores` es una lista de pares (valor, accion)."""
    print("--- Turno del PNJ ---")

    for valor, accion in valores:
        print(f"  {describir_accion(accion)}: {valor} ({float(valor):.2f})")

    print(f"Acción elegida: {describir_accion(elegida)}")
    print(f"Nodos recorridos: {nodos}")
    print(f"Tiempo: {tiempo:.4f} s")

