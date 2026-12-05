# Game of Life

Implementación en Python del **Juego de la Vida de Conway**, un autómata celular:
una grilla de celdas que viven o mueren según reglas locales simples, de las que
emergen patrones complejos (osciladores, naves, vidas quietas) que nadie programó
explícitamente.

Corre en la terminal, animado, y lleva estadísticas de cada generación.

## Las reglas

En cada generación, para cada celda se cuentan sus **8 vecinas** (incluidas las
diagonales). Reglas **B3/S23**:

| Estado actual | Vecinas vivas | Pasa a |
|---|---|---|
| Viva | menos de 2 | muere (soledad) |
| Viva | 2 o 3 | sobrevive |
| Viva | más de 3 | muere (sobrepoblación) |
| Muerta | exactamente 3 | nace |
| Muerta | cualquier otro | sigue muerta |

- Celda viva: `█` · celda muerta: `.`
- **Bordes muertos:** todo lo que cae fuera de la grilla cuenta como muerto.

## Cómo correrlo

```bash
python3 main.py
```

Se frena con **Ctrl+C**, y al salir muestra el mapa inicial contra el final.

## Parámetros

Al principio del archivo:

```python
FILAS = 5
COLUMNAS = 15
```

Cambialos para agrandar o achicar el tablero. El estado inicial se genera al azar
(aproximadamente la mitad de las celdas vivas).

## Qué muestra

En cada generación se imprime la grilla y un panel de estadísticas:

- `start` — celdas vivas en el estado inicial.
- `alive` — vivas en la generación actual.
- `iterations` — generaciones transcurridas.
- `born` — nacidas en esta generación.
- `killed` — vivas que murieron en esta generación.

Cuando el tablero se **estabiliza** (una generación idéntica a la anterior, p. ej.
una vida quieta), avisa en qué iteración dejó de cambiar.

## Detalle de implementación

- **Doble buffer:** cada generación se calcula sobre una grilla nueva y separada;
  el tablero viejo no se toca hasta terminar la pasada. Esto evita que una celda
  ya actualizada contamine el conteo de vecinas de las celdas que faltan.
- **Vecindad por desplazamientos:** las 8 vecinas se recorren con una lista de
  pares `(Δfila, Δcolumna)`; la posición `(0, 0)` (la celda misma) queda excluida.
