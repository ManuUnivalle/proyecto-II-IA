import random

class Dados:
    def __init__(self, semilla=None):
        """
        Contrato:
        PRE: semilla es None o un entero compatible con random.Random.
        POST: crea un generador privado reproducible; semilla=None usa aleatoriedad del sistema.
        """
        # La semilla fija la secuencia de "azar": misma semilla = mismos dados.
        self.semilla = semilla
        # Generador propio de esta clase (no usa el generador global de random), así varias partidas no se interfieren entre sí.
        self.rng = random.Random(semilla)

    def d4(self):
        """Tira un dado de 4 caras: devuelve un entero de 1 a 4."""
        """Contrato:
        PRE: el objeto fue inicializado correctamente.
        POST: devuelve 1, 2, 3 o 4 y avanza el generador.
        """
        return self.rng.randint(1, 4)

    def d6(self):
        """Tira un dado de 6 caras: devuelve un entero de 1 a 6."""
        """Contrato:
        PRE: el objeto fue inicializado correctamente.
        POST: devuelve 1, 2, 3, 4, 5 o 6 y avanza el generador.
        """
        return self.rng.randint(1, 6)

    def elegir(self, resultados):
        """Elige un estado de la lista de pares (probabilidad, estado),
        con la probabilidad indicada en cada par."""
        """Contrato:
        PRE: resultados contiene pares (probabilidad >= 0, Estado) cuya suma es 1.
        POST: devuelve exactamente uno de los estados usando las probabilidades pesadas.
        Raises: ValueError si random.choices no puede normalizar entradas inválidas.
        """

        # Se separa cada par en dos listas: los estados y sus probabilidades
        estados = [resultado[1] for resultado in resultados]
        probabilidades = [resultado[0] for resultado in resultados]

        return self.rng.choices(estados, weights=probabilidades, k=1)[0]
        
