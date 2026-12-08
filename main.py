import time

from dado import Dados
from ia import mejor_accion
from interfaz import pedir_accion, pedir_semilla, pedir_variante
from modelos import NOMBRES, PERSONA, PNJ, TOTAL_TURNOS, Contador
from pnj_comparacion import elegir_aleatorio, elegir_voraz
from pesca import resultados
from reglas import acciones_legales, estado_inicial, jugador_en_turno
from salida_pnj import imprimir_estado, imprimir_turno_pnj


def describir_resolucion(estado_antes, accion, estado_resultante):
    """
    Contrato:
    PRE: los estados representan antes y después de una acción.
    POST: devuelve texto de captura, movimiento o tormenta observada.
    """
    jugador = estado_antes.turno % 2
    zona = accion.zona_destino

    if accion.pesca is None:
        return "Resultado del turno: movimiento sin dado de pesca"

    peces_capturados = (
        estado_antes.peces[zona] - estado_resultante.peces[zona]
    )

    if accion.pesca in ("anzuelo", "carnada"):
        dado = "d6"
        resultado = ("captura 1 pez" if peces_capturados == 1
                     else "no captura")
    else:
        dado = "d4"
        resultado = f"captura {peces_capturados} pez/peces"

    descripcion = f"Resultado del dado {dado}: {resultado}"

    if (estado_antes.variante == "B"
            and zona in (3, 4)
            and estado_resultante.pos[jugador] == 0):
        descripcion += "; tormenta d4: pierde 1 punto y vuelve al Puerto"
    elif estado_antes.variante == "B" and zona in (3, 4):
        descripcion += "; d4 de mal tiempo: no hay tormenta"

    return descripcion


def ejecutar_partida(variante, dados, contra="humano"):
    """
    Contrato:
    PRE: variante válida, dados inicializado y contra conocido.
    POST: ejecuta exactamente 6 turnos y devuelve el estado terminal.
    """
    estado = estado_inicial(variante)

    while estado.turno < TOTAL_TURNOS:
        imprimir_estado(estado)
        jugador = jugador_en_turno(estado)

        if jugador == PERSONA:
            if contra == "humano":
                accion = pedir_accion(estado)
            elif contra == "voraz":
                accion = elegir_voraz(estado, acciones_legales(estado))
            elif contra == "aleatorio":
                accion = elegir_aleatorio(acciones_legales(estado), dados.rng)
            else:
                raise ValueError("Tipo de persona simulada no reconocido")
        else:
            contador = Contador()
            inicio = time.perf_counter()
            pares, accion = mejor_accion(estado, contador)
            tiempo = time.perf_counter() - inicio
            imprimir_turno_pnj(pares, accion, contador.nodos, tiempo)

        consecuencias = resultados(estado, accion)
        estado_anterior = estado
        estado = dados.elegir(consecuencias)
        print("Acción ejecutada:", accion)
        print(describir_resolucion(estado_anterior, accion, estado))

    imprimir_estado(estado)
    if estado.puntos[PNJ] > estado.puntos[PERSONA]:
        print("Resultado: gana el PNJ.")
    elif estado.puntos[PNJ] < estado.puntos[PERSONA]:
        print("Resultado: gana la persona.")
    else:
        print("Resultado: empate.")
    return estado


def main():
    """
    Contrato:
    PRE: entrada por consola disponible.
    POST: solicita variante/semilla y ejecuta una partida completa.
    """
    variante = pedir_variante()
    semilla = pedir_semilla()
    dados = Dados(semilla)
    ejecutar_partida(variante, dados)


if __name__ == "__main__":
    main()
