from typing import NamedTuple, Optional

# ---------- ZONAS ----------
# Cada zona es un número; así se usa como índice en las tuplas.
PUERTO, MANGLAR, BAHIA, ARRECIFE, MAR = 0, 1, 2, 3, 4
NOMBRES = ("Puerto", "Manglar", "Bahía", "Arrecife", "Mar abierto")

# Datos por zona, indexados por zona (el Puerto no tiene pesca)
PUNTOS_POR_PEZ = (0, 1, 2, 3, 4)
PECES_INICIALES = (0, 3, 3, 4, 1)
UMBRAL_ANZUELO = (None, 2, 3, 4, 6)  # d6 mínimo para capturar

# ---------- JUGADORES Y PARTIDA ----------
PERSONA, PNJ = 0, 1   # índices dentro de las parejas del estado
TOTAL_TURNOS = 6


# ---------- ESTADO Y ACCIÓN ----------
class Estado(NamedTuple):
    pos: tuple        # (zona_persona, zona_pnj)
    peces: tuple      # peces que quedan por zona
    puntos: tuple     # (puntos_persona, puntos_pnj)
    red_usada: tuple  # (bool_persona, bool_pnj)
    turno: int        # turnos jugados, de 0 a 6
    carnada: tuple = (0, 0)  # (persona, pnj); solo Variante A
    variante: str = "base"   # "base", "A" (carnada) o "B" (mal tiempo)


class Accion(NamedTuple):
    zona_destino: int
    pesca: Optional[str]  # "anzuelo", "red", "carnada" o None

class Contador:
    """Cuenta los nodos recorridos por minimax en una decisión. 
    Se crea uno nuevo en cada turno del PNJ.
    """
    def __init__(self):
        """
        Contrato:
        PRE: se crea antes de una decisión minimax.
        POST: nodos comienza en 0 y cache comienza vacía.
        """
        self.nodos = 0
        self.cache = {}