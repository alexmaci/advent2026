# Advent of Code 2026

Este repositorio contiene mis soluciones para los retos de **Advent of Code
2026**. Cada día se divide en dos partes y tiene asociado:

- el enunciado del reto;
- un programa con la solución de la primera parte;
- un programa con la solución de la segunda parte;
- el fichero de entrada utilizado para obtener la respuesta.

Las soluciones están escritas en **Python** y se organizan por días.

## Índice

- [Día 1: Dusty Shed](#día-1)
  - [Parte 1](#día-1-parte-1)
  - [Parte 2](#día-1-parte-2)
- [Día 2: Fulminating Farmland](#día-2)
  - [Parte 1](#día-2-parte-1)
  - [Parte 2](#día-2-parte-2)
- [Día 3: Foggy Forest](#día-3)
  - [Parte 1](#día-3-parte-1)
  - [Parte 2](#día-3-parte-2)

## Estructura del proyecto

```text
.
├── inputs/
│   ├── D1.txt          # Entrada del día 1
│   ├── D2.txt          # Entrada del día 2
│   └── D3.txt          # Entrada del día 3
├── src/
│   ├── D1/
│   │   ├── P1.py       # Solución de la parte 1 del día 1
│   │   └── P2.py       # Solución de la parte 2 del día 1
│   ├── D2/
│       ├── P1.py       # Solución de la parte 1 del día 2
│       └── P2.py       # Solución de la parte 2 del día 2
│   └── D3/
│       ├── P1.py       # Solución de la parte 1 del día 3
│       └── P2.py       # Solución de la parte 2 del día 3
└── README.md
```

Los programas localizan automáticamente el fichero de entrada correspondiente
a partir de su ubicación, por lo que pueden ejecutarse desde la raíz del
repositorio:

```bash
python src/D1/P1.py
python src/D1/P2.py
python src/D2/P1.py
python src/D2/P2.py
python src/D3/P1.py
python src/D3/P2.py
```

## Días

### Día 1

#### Dusty Shed

Los Elfos necesitan encontrar seis tipos de objetos para cargar un tren que
llevará suministros por la red ferroviaria del Polo Norte. Cada contenedor
está etiquetado con el ID del tipo de objeto que contiene, pero se ha perdido
la información que relaciona cada ID con su objeto.

##### Parte 1

<a id="día-1-parte-1"></a>

Hay que analizar la lista de IDs (`inputs/D1.txt`) e identificar los tres IDs
que aparecen con mayor frecuencia. La respuesta es el producto de esos tres
IDs.

Por ejemplo, en esta lista:

```text
57 57 55 57 76 78 57 45 43 78 43 76 43 78 57 45 57 76 43 43 76
```

Los tres IDs más frecuentes son `76`, `57` y `43`, cuyo producto es `186276`.

**Respuesta:** `558775350`.

##### Parte 2

<a id="día-1-parte-2"></a>

Hay que repetir el análisis buscando ahora los tres IDs que aparecen con menor
frecuencia. En el ejemplo anterior son `45`, `78` y `55`, cuyo producto es
`193050`.

**Respuesta:** `85599756`.

#### Soluciones

- `src/D1/P1.py`: solución de la primera parte.
- `src/D1/P2.py`: solución de la segunda parte.
- Entrada: `inputs/D1.txt`.

### Día 2

#### Fulminating Farmland

El robot de una granja sigue una secuencia de waypoints de seis colores que se
repiten continuamente:

```text
roygbvroygbvroygbvroygbv...
```

Los colores son rojo (`r`), naranja (`o`), amarillo (`y`), verde (`g`), azul
(`b`) y violeta (`v`). El robot empieza en un waypoint rojo. Su programa
(`inputs/D2.txt`) indica el color del siguiente waypoint al que debe ir; el
robot siempre se desplaza hasta la siguiente aparición de ese color.

##### Parte 1

<a id="día-2-parte-1"></a>

La distancia entre dos waypoints consecutivos del patrón es una unidad. Por
ejemplo, desde un waypoint rojo, una instrucción `o` implica recorrer una
distancia de `1`, mientras que una instrucción `r` implica recorrer `6` para
llegar al siguiente waypoint rojo.

Para el programa `obbvb`, las distancias recorridas son `1`, `3`, `6`, `1` y
`5`, con una distancia total de `16`.

Otros ejemplos:

- `roygbv` produce una distancia total de `11`.
- `vbgyor` produce una distancia total de `30`.
- `vvvvvv` produce una distancia total de `35`.

Hay que calcular la distancia total recorrida por el programa completo,
comenzando desde un waypoint rojo.

**Respuesta:** `3527`.

##### Parte 2

<a id="día-2-parte-2"></a>

Las teclas necesarias para escribir un programa más largo están averiadas,
pero se pueden reorganizar las instrucciones existentes. Hay que ordenar los
colores para maximizar la distancia recorrida: en cada movimiento se debe usar,
entre las instrucciones restantes, la que permita avanzar más desde la
posición actual.

Por ejemplo, el programa `rybryb` se puede reorganizar como `rrbbyy`, con
distancias `6`, `6`, `4`, `6`, `4` y `6`, para un total de `32`.

Otros ejemplos:

- `vrvbvg` se puede reorganizar como `rvvvbg`, con una distancia total de
  `33`.
- `groovyyoyo` produce una distancia total de `55` tras reorganizarse.
- `roygbvroygbvroygbv` produce una distancia total de `103`.

Hay que calcular la distancia total máxima que se puede obtener reorganizando
el programa.

**Respuesta:** `5851`.

#### Soluciones

- `src/D2/P1.py`: solución de la primera parte.
- `src/D2/P2.py`: solución de la segunda parte.
- Entrada: `inputs/D2.txt`.

## Día 3

### Foggy Forest

El tren se detiene en un bosque grande y cubierto de niebla. Los Elfos buscan
el mejor petrichor posible y necesitan analizar si el bosque es natural o
artificial.

El mapa de entrada representa una cuadrícula en la que cada posición contiene
un árbol (`#`) o suelo (`.`). Hay que contar cuántas veces aparecen cuatro
árboles exactamente en las cuatro esquinas de un cuadrado cuyos lados están
alineados con la cuadrícula.

Por ejemplo, cada uno de estos mapas contiene un cuadrado:

```text
#...#
.....
.....
.....
#...#
.#..#
.....
.....
.#..#
.....
.....
.....
.##..
.##..
.....
#.###
.##.#
##.##
.#.#.
.##.#
```

Estos mapas contienen dos cuadrados:

```text
#..#
.##.
.##.
#..#
#...#
.....
..#.#
.....
#.#.#
#...#..
.......
..#...#
.......
#...#..
.......
..#...#
.##..
.##.#
.....
#.##.
..##.
```

Este mapa contiene cinco cuadrados: cuatro pequeños y uno grande:

```text
#.#.#
.....
#.#.#
.....
#.#.#
```

Este mapa contiene 30 cuadrados:

```text
#####
#####
#####
#####
#####
```

#### Parte 1

<a id="día-3-parte-1"></a>

Hay que analizar el mapa (`inputs/D3.txt`) y contar todos los cuadrados
alineados con la cuadrícula.

**Respuesta:** `357`.

#### Parte 2

<a id="día-3-parte-2"></a>

Los protocolos de forestación no requieren que los árboles estén colocados
siguiendo la cuadrícula. Por tanto, también hay que contar los cuadrados
girados.

Cada uno de estos mapas contiene un cuadrado:

```text
#...#
.....
.....
.....
#...#
.#...
....#
.....
#....
...#.
..#..
.....
#...#
.....
..#..
....#..
.......
#......
.......
......#
.......
..#....
```

Estos mapas contienen seis cuadrados: cuatro pequeños, uno mediano y uno
grande:

```text
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
```

Este mapa contiene cinco cuadrados:

```text
#.###
.##.#
##.##
.#.#.
.##.#
```

Este mapa contiene 196 cuadrados:

```text
#######
#######
#######
#######
#######
#######
#######
```

Hay que volver a analizar el mapa permitiendo cuadrados con cualquier
orientación.

**Respuesta:** `1588`.

#### Soluciones

- `src/D3/P1.py`: solución de la primera parte.
- `src/D3/P2.py`: solución de la segunda parte.
- Entrada: `inputs/D3.txt`.

## Convenciones

- `D<n>` identifica el día del reto.
- `P1.py` y `P2.py` identifican la primera y la segunda parte,
  respectivamente.
- Cada solución utiliza el fichero `inputs/D<n>.txt` del mismo día.
- Las respuestas se muestran en la salida estándar al ejecutar cada programa.

Los nuevos días seguirán esta misma estructura, añadiendo sus soluciones en
`src/` y su entrada en `inputs/`, junto con una nueva sección en este
documento.
