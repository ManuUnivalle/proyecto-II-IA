from modelos import NOMBRES
from reglas import acciones_legales

def pedir_variante():
    """
    Contrato:
    PRE: consola disponible para input.
    POST: devuelve "base", "A" o "B" después de una selección válida.
    """
    """Pide al usuario que elija una variante de juego."""
    print("Elige una variante de juego:")
    print("1. Base")
    print("2. Variante A (carnada)")
    print("3. Variante B (mal tiempo)")

    while True:
        texto = input("Opción: ").strip()
        if texto == "1":
            return "base"
        elif texto == "2":
            return "A"
        elif texto == "3":
            return "B"
        else:
            print("Opción no válida. Intenta de nuevo.")

def pedir_semilla():
    """Pide al usuario que ingrese una semilla para el generador de dados.
    Devuelve un entero, o None si deja el campo vacío (semilla aleatoria).
    """
    """Contrato:
    PRE: consola disponible.
    POST: devuelve entero o None después de validar la entrada.
    """

    while True:
        texto = input("Ingresa una semilla (un número entero, o Enter para aleatoria): ").strip()
        if texto == "":
            return None
        elif texto.isdigit():
            return int(texto)
        else:
            print("Entrada no válida. Por favor, ingresa un número entero o deja vacío.")

def describir_accion(accion):
    """Devuelve una descripción de la acción."""
    """Contrato:
    PRE: accion es un modelo Accion válido.
    POST: devuelve una descripción legible de navegación y pesca.
    """
    if accion.pesca is None:
        return f"Moverse a {NOMBRES[accion.zona_destino]} sin pescar"
    else:
        return f"Moverse a {NOMBRES[accion.zona_destino]} con {accion.pesca}"


def pedir_accion(estado):
    """Pide al usuario que elija una acción legal."""
    """Contrato:
    PRE: estado tiene al menos una acción legal.
    POST: devuelve la acción indicada por un número válido de la lista mostrada.
    """
    acciones = acciones_legales(estado)

    for numero, accion in enumerate(acciones, start=1):
        print(f"{numero}. {describir_accion(accion)}")

    while True:
        texto = input("Elige una acción: ").strip()
        if texto.isdigit():
            numero = int(texto)
            if numero >= 1 and numero <= len(acciones):
                return acciones[numero - 1]
        print("Opción no válida. Intenta de nuevo.")
   