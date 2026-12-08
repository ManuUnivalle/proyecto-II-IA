import time

from modelos import Contador
from ia import mejor_accion
from salida_pnj import imprimir_turno_pnj


def turno_del_pnj(estado):
    # TODO 1: crea un contador nuevo.
    #   Pista: Contador() sin nada adentro, igual que cualquier clase.
    contador = Contador()

    # TODO 2: anota la hora antes de decidir.
    #   Pista: time.perf_counter() devuelve segundos. Lo que sirve es la
    #   diferencia entre dos llamadas.
    inicio = time.perf_counter()

    # TODO 3: llama a mejor_accion con el estado y el contador.
    #   Pista: devuelve DOS cosas, así que se guardan en dos variables:
    #   pares, elegida = ...
    pares, elegida = mejor_accion(estado,contador)

    # TODO 4: calcula cuántos segundos pasaron.
    #   Pista: el tiempo de ahora (otra llamada a perf_counter) menos `inicio`.
    tiempo = time.perf_counter() - inicio
 

    # TODO 5: imprime el turno con tu función.
    #   Pista: los cuatro datos que pide son pares, elegida, los nodos que
    #   quedaron anotados en el contador (contador.nodos) y el tiempo.
    imprimir_turno_pnj(pares, elegida, contador.nodos, tiempo)

    return elegida