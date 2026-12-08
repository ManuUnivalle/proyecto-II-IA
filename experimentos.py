import argparse
import time

from dado import Dados
from ia import mejor_accion, valor
from interfaz import describir_accion
from modelos import ARRECIFE, MAR, PERSONA, PNJ, TOTAL_TURNOS, Contador
from pnj_comparacion import elegir_aleatorio, elegir_voraz
from pesca import resultados
from reglas import acciones_legales, estado_inicial, jugador_en_turno


def elegir_accion_pnj(estado, tipo, dados):
    """
    Contrato:
    PRE: tipo está en {"minimax","voraz","aleatorio"} y estado no es terminal.
    POST: devuelve una acción legal elegida por la estrategia indicada.
    """
    if tipo == "minimax":
        contador = Contador()
        _, accion = mejor_accion(estado, contador)
        return accion
    acciones = acciones_legales(estado)
    if tipo == "voraz":
        return elegir_voraz(estado, acciones)
    if tipo == "aleatorio":
        return elegir_aleatorio(acciones, dados.rng)
    raise ValueError(tipo)


def jugar(partida, variante, persona_tipo, pnj_tipo, semilla=None, metricas=None):
    """
    Contrato:
    PRE: variante válida y tipos conocidos.
    POST: devuelve +1/0/-1 desde el PNJ y, si metricas se proporciona,
          acumula visitas y usos de carnada del PNJ.
    """
    dados = Dados(semilla)
    estado = estado_inicial(variante)

    while estado.turno < TOTAL_TURNOS:
        jugador = jugador_en_turno(estado)
        acciones = acciones_legales(estado)

        if jugador == PNJ:
            accion = elegir_accion_pnj(estado, pnj_tipo, dados)
            if metricas is not None:
                if accion.pesca == "carnada":
                    clave = f"carnada_{accion.zona_destino}"
                    metricas[clave] = metricas.get(clave, 0) + 1
                    clave_turno = f"carnada_turno_{estado.turno}_zona_{accion.zona_destino}"
                    metricas[clave_turno] = metricas.get(clave_turno, 0) + 1
                if accion.zona_destino in (ARRECIFE, MAR):
                    clave = f"visita_{accion.zona_destino}"
                    metricas[clave] = metricas.get(clave, 0) + 1
                    clave_turno = f"visita_turno_{estado.turno}_zona_{accion.zona_destino}"
                    metricas[clave_turno] = metricas.get(clave_turno, 0) + 1
                metricas[f"turno_pnj_{estado.turno}"] = (
                    metricas.get(f"turno_pnj_{estado.turno}", 0) + 1
                )
        elif persona_tipo == "minimax":
            _, accion = mejor_accion(estado, Contador())
        elif persona_tipo == "voraz":
            accion = elegir_voraz(estado, acciones)
        else:
            accion = elegir_aleatorio(acciones, dados.rng)

        estado = dados.elegir(resultados(estado, accion))

    diferencia = estado.puntos[PNJ] - estado.puntos[PERSONA]
    return 1 if diferencia > 0 else (-1 if diferencia < 0 else 0)


def experimento_1():
    """
    Contrato:
    PRE: todas las variantes están registradas.
    POST: imprime valor inicial y valor exacto de cada primera acción.
    """
    for variante in ("base", "A", "B"):
        estado = estado_inicial(variante)
        contador = Contador()
        valor_inicial = valor(estado, contador)
        print(f"\nExperimento 1 - Variante {variante}")
        print("Valor inicial:", valor_inicial, "(", float(valor_inicial), ")")

        for accion in acciones_legales(estado):
            contador_accion = Contador()
            valor_accion = sum(
                probabilidad * valor(resultado, contador_accion)
                for probabilidad, resultado in resultados(estado, accion)
            )
            print(describir_accion(accion), ":", valor_accion,
                  "(", float(valor_accion), ")")


def experimento_2(n=10000):
    """
    Contrato:
    PRE: n es positivo.
    POST: ejecuta n partidas por variante y imprime promedio y conteos.
          En variante A agrega uso de carnada; en variante B agrega visitas.
    """
    for variante in ("base", "A", "B"):
        contador = Contador()
        valor_inicial = valor(estado_inicial(variante), contador)
        metricas = {}
        resultados_partidas = [
            jugar(i, variante, "minimax", "minimax", semilla=i,
                  metricas=metricas)
            for i in range(n)
        ]
        promedio = sum(resultados_partidas) / n
        print(f"\nExperimento 2 - Variante {variante}")
        print("Valor inicial:", valor_inicial)
        print("Promedio partidas:", promedio)
        print("Ganadas empates perdidas:",
              sum(r == 1 for r in resultados_partidas),
              sum(r == 0 for r in resultados_partidas),
              sum(r == -1 for r in resultados_partidas))
        if variante == "A":
            print("Carnada por zona:", {
                clave: valor for clave, valor in metricas.items()
                if clave.startswith("carnada_")
            })
        if variante == "B":
            print("Visitas del PNJ:", {
                clave: valor for clave, valor in metricas.items()
                if clave.startswith("visita_")
            })


def experimento_3(n=1000):
    """
    Contrato:
    PRE: n es positivo.
    POST: imprime victorias, empates y derrotas de 6 combinaciones por variante.
    """
    for variante in ("base", "A", "B"):
        print(f"\nExperimento 3 - Variante {variante}")
        for pnj_tipo in ("minimax", "voraz", "aleatorio"):
            for persona_tipo in ("aleatorio", "voraz"):
                resultados_combos = [
                    jugar(i, variante, persona_tipo, pnj_tipo, semilla=i)
                    for i in range(n)
                ]
                print(pnj_tipo, "vs", persona_tipo,
                      "victorias", sum(r == 1 for r in resultados_combos),
                      "empates", sum(r == 0 for r in resultados_combos),
                      "derrotas", sum(r == -1 for r in resultados_combos))


def main():
    """
    Contrato:
    PRE: argumentos CLI válidos.
    POST: ejecuta el experimento solicitado y muestra el tiempo total.
    """
    parser = argparse.ArgumentParser()
    parser.add_argument("experimento", choices=("1", "2", "3", "todos"), nargs="?", default="todos")
    parser.add_argument("--n", type=int, default=10000)
    args = parser.parse_args()

    inicio = time.perf_counter()
    if args.experimento in ("1", "todos"):
        experimento_1()
    if args.experimento in ("2", "todos"):
        experimento_2(args.n)
    if args.experimento in ("3", "todos"):
        experimento_3(1000)
    print("\nTiempo total:", round(time.perf_counter() - inicio, 3), "s")


if __name__ == "__main__":
    main()
