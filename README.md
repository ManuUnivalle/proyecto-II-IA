# Proyecto II - Pesca en el Pacifico

Implementacion en Python del juego base y de las variantes A (carnada) y B (mal tiempo).
El PNJ usa minimax con nodos de azar y probabilidades exactas con `Fraction`.

## Ejecucion

```powershell
python main.py
```

Al iniciar se elige una variante y una semilla opcional. El usuario introduce el numero
de la accion mostrada. Las acciones tambien pueden ser ejecutadas por scripts de experimentos.

## Pruebas rapidas

```powershell
python pruebas/probar_pesca.py
python pruebas/probar_voraz.py
python pruebas/probar_salida.py
python -m unittest discover -s pruebas -p "test_*.py" -v
```

## Experimentos

```powershell
# Valor inicial y primera accion en las tres modalidades
python experimentos.py 1

# Minimax contra minimax; por defecto usa 10 000 partidas
python experimentos.py 2 --n 10000

# Seis combinaciones de PNJ/persona simulada
python experimentos.py 3
```

Los datos finales consolidados aparecen en `informe_resultados.md`.

En la rama de Sáenz también están disponibles estos ejecutables específicos:

```powershell
python experimento2.py base 10000 1
python experimento_carnada.py 10000 1
python pruebas/probar_turno_pnj.py
```

`experimento2.py` acepta `base`, `A` o `B`; el segundo argumento es el número de
partidas y el tercero la semilla. `experimento_carnada.py` recibe número de partidas
y semilla.