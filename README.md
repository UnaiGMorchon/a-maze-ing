*This project has been created as part of the 42 curriculum by ugarcia-, davcasti*

# A-Maze-ing

## Descripción

A-Maze-ing es un proyecto desarrollado en Python cuyo objetivo es generar, resolver y visualizar laberintos de forma automática a partir de un archivo de configuración.

El programa permite personalizar las dimensiones del laberinto, los puntos de entrada y salida, la semilla de generación y el tipo de laberinto.

Además, incorpora una interfaz interactiva que permite modificar la visualización, regenerar el laberinto y mostrar su solución.

El proyecto también tiene como objetivo desarrollar un generador reutilizable que pueda instalarse como una librería Python independiente.

## Funcionalidades

- Generación de laberintos mediante un algoritmo DFS.
- Generación de laberintos perfectos y no perfectos.
- Configuración mediante un archivo externo.
- Validación de parámetros y gestión de errores.
- Incorporación del patrón 42.
- Resolución del camino mediante un algoritmo BFS.
- Visualización interactiva del laberinto.
- Cambio de colores.
- Animación del proceso de generación.
- Animación del proceso de resolución.
- Exportación del laberinto en formato hexadecimal.
- Generación reproducible mediante una semilla.
- Generador reutilizable como paquete Python (`mazegen`).

## Instrucciones

### Requisitos

- Python 3.10 o superior.
- pip.
- Make.

El entorno de desarrollo y las comprobaciones realizadas hasta el momento utilizan Python 3.13.

### Instalación

Crear el entorno virtual e instalar las dependencias:

```bash
make install
```

### Ejecución

Ejecutar el programa:

```bash
make run
```

También es posible ejecutar directamente el programa indicando el archivo de configuración:

```bash
python3 a_maze_ing.py config.txt
```

Para utilizar el intérprete del entorno virtual:

```bash
venv/bin/python a_maze_ing.py config.txt
```

### Depuración

Ejecutar el programa utilizando el depurador de Python:

```bash
make debug
```

### Comprobación del código

Ejecutar las comprobaciones de Flake8 y Mypy:

```bash
make lint
```

### Comprobación estricta

Ejecutar las comprobaciones de Flake8 y Mypy en modo estricto:

```bash
make lint-strict
```

### Limpieza

Eliminar archivos temporales y cachés generados durante el desarrollo:

```bash
make clean
```

## Archivo de configuración

El programa utiliza un archivo de configuración externo que contiene los parámetros necesarios para generar el laberinto.

Cada línea debe contener un parámetro con el formato `KEY=VALUE`.

Las líneas vacías y los comentarios que comienzan con `#` se ignoran.

### Parámetros disponibles

| Parámetro | Descripción | Obligatorio |
|---|---|---|
| `WIDTH` | Anchura del laberinto. | Sí |
| `HEIGHT` | Altura del laberinto. | Sí |
| `ENTRY` | Coordenadas de entrada en formato x,y. | Sí |
| `EXIT` | Coordenadas de salida en formato x,y. | Sí |
| `OUTPUT_FILE` | Ruta del archivo de salida. | Sí |
| `PERFECT` | Indica si el laberinto debe ser perfecto. | Sí |
| `SEED` | Semilla utilizada para la generación reproducible. | No |

### Ejemplo de configuración

```ini
# Configuration file must contain one KEY=VALUE pair per line.

WIDTH=25
HEIGHT=20
ENTRY=0,0
EXIT=24,19
OUTPUT_FILE=maze.txt
PERFECT=False
# SEED=42
```
### Validaciones

El programa comprueba que:

- Los parámetros obligatorios estén presentes.
- Las dimensiones sean números enteros positivos.
- La anchura no supere el límite de 50 celdas establecido por la aplicación.
- El laberinto tenga al menos dos celdas.
- Las coordenadas de entrada y salida sean válidas.
- Las coordenadas estén dentro de los límites del laberinto.
- La entrada y la salida sean diferentes.
- La entrada y la salida no coincidan con las celdas del patrón 42.
- El valor de `PERFECT` sea `True` o `False`.
- La semilla, si se proporciona, sea un número entero.

Si se detecta un error en la configuración, el programa muestra un mensaje informativo.

### Semilla de generación

El parámetro `SEED` permite reproducir un laberinto utilizando los mismos parámetros de generación.

Si no se proporciona una semilla, la generación es aleatoria.

## Menú interactivo

Una vez generado el laberinto, el programa muestra un menú que permite realizar diferentes acciones.

| Opción | Acción |
|---|---|
| 1 | Regenerar el laberinto. |
| 2 | Mostrar u ocultar la solución. |
| 3 | Cambiar los colores del laberinto. |
| 4 | Regenerar el laberinto mostrando una animación. |
| 5 | Mostrar una animación de la resolución. |
| 6 | Salir del programa. |

La visualización utiliza caracteres de terminal y códigos de color ANSI para diferenciar las paredes, la entrada, la salida, el patrón 42 y el camino de resolución.

## Patrón 42

El generador incorpora un patrón que representa el número 42 dentro del laberinto.

Las celdas que forman este patrón mantienen sus cuatro paredes cerradas y no participan en la generación de los caminos.

El patrón se sitúa en la zona central del laberinto.

Cuando las dimensiones son insuficientes para incorporar el patrón, el programa muestra un mensaje informativo y genera el laberinto sin él.

## Formato del archivo de salida

El laberinto se exporta a un archivo de texto cuya ruta se establece mediante el parámetro `OUTPUT_FILE`.

Cada celda se representa mediante un dígito hexadecimal que indica el estado de sus cuatro paredes.

| Bit | Valor decimal | Dirección |
|---|---|---|
| 0 | 1 | Norte (N) |
| 1 | 2 | Este (E) |
| 2 | 4 | Sur (S) |
| 3 | 8 | Oeste (W) |

Un bit con valor 1 representa una pared cerrada, mientras que un bit con valor 0 representa una pared abierta.

Por ejemplo:

- `F`: las cuatro paredes están cerradas.
- `0`: las cuatro paredes están abiertas.
- `E`: la pared norte está abierta.
- `D`: la pared este está abierta.
- `B`: la pared sur está abierta.
- `7`: la pared oeste está abierta.

El archivo contiene:

1. Una línea por cada fila del laberinto.
2. Una línea vacía.
3. Las coordenadas de entrada.
4. Las coordenadas de salida.
5. El camino más corto entre la entrada y la salida.

El camino se representa mediante una cadena de caracteres `N`, `E`, `S` y `W`, correspondientes a las direcciones norte, este, sur y oeste.

## Algoritmos utilizados

### DFS (Depth-First Search)

Algoritmo de búsqueda en profundidad utilizado para generar el laberinto, recorriendo las celdas y eliminando las paredes correspondientes.

El algoritmo utiliza una pila para almacenar las celdas visitadas durante la generación. Cuando una celda no tiene vecinos disponibles, retrocede hasta encontrar una nueva posibilidad de continuar.

Se ha elegido este algoritmo por su sencillez de implementación y porque permite generar laberintos perfectos, sin ciclos y con un único camino entre dos celdas conectadas.

La selección aleatoria de las celdas vecinas permite obtener diferentes laberintos.

### BFS (Breadth-First Search)

Algoritmo de búsqueda en anchura utilizado para encontrar el camino más corto entre la entrada y la salida del laberinto.

El algoritmo explora las celdas por niveles, utilizando una cola para almacenar las posiciones pendientes de visitar.

Se ha elegido BFS porque permite encontrar el camino más corto en un laberinto donde todos los movimientos tienen el mismo coste.

### Laberintos perfectos

Un laberinto perfecto no contiene ciclos y existe un único camino entre cada pareja de celdas accesibles.

La generación mediante DFS permite construir este tipo de laberinto.

### Laberintos no perfectos

Para generar un laberinto no perfecto, se parte de un laberinto generado mediante DFS y posteriormente se abren paredes adicionales.

Este proceso permite crear ciclos, reducir el número de callejones sin salida y ofrecer diferentes posibilidades de recorrido.

## Librería mazegen

El proyecto incluye una librería Python independiente que permite utilizar el generador de laberintos desde otros proyectos.

La librería puede instalarse mediante pip sin necesidad de utilizar la aplicación completa.

La clase `MazeGenerator` concentra las funcionalidades de generación y resolución, separándolas de la validación del archivo de configuración, la visualización en terminal y la exportación específica de la aplicación.

### Instalación de la librería

Una vez construido el paquete definitivo, puede instalarse mediante:

```bash
python3 -m pip install mazegen-1.0.0-py3-none-any.whl
```

Se recomienda realizar la instalación dentro de un entorno virtual.

### Ejemplo básico de utilización

```python
from mazegen import MazeGenerator

maze = MazeGenerator(
    width=25,
    height=20,
    entry=(0, 0),
    exit=(24, 19),
    is_perfect=True,
    seed=42
)

maze.maze_create()
maze.maze_paths()
maze.maze_solve()

print(maze.grid)
print(maze.solution)
```

Este ejemplo permite generar un laberinto perfecto de 25 columnas y 20 filas, utilizando una semilla fija para reproducir su generación.

Las dimensiones, las coordenadas, el tipo de laberinto y la semilla pueden modificarse mediante los parámetros del constructor.

### Parámetros principales

| Parámetro | Descripción |
|---|---|
| `width` | Anchura del laberinto. |
| `height` | Altura del laberinto. |
| `entry` | Coordenadas de entrada en formato x,y. |
| `exit` | Coordenadas de salida en formato x,y. |
| `is_perfect` | Generación perfecta o no perfecta. |Quedan pendientes las pruebas finales de funcionamiento, la comprobación de casos extremos, el empaquetado definitivo del generador y la verificación de su instalación independiente.
| `seed` | Semilla opcional de generación. |

El constructor comprueba que los parámetros describan un laberinto válido: lanza `ValueError` si las dimensiones no son positivas o si la entrada o la salida están fuera del laberinto, coinciden entre sí o caen en el patrón 42, y `TypeError` si algún parámetro no tiene el tipo esperado. La lectura y el formato del archivo de configuración siguen perteneciendo a la aplicación principal.

### Métodos principales

| Método | Descripción |
|---|---|
| `maze_create()` | Inicializa la matriz con todas las paredes cerradas. |
| `maze_paths()` | Genera los caminos del laberinto. |
| `make_imperfect()` | Abre paredes adicionales para generar ciclos. |
| `maze_solve()` | Encuentra el camino más corto. |
| `maze_clean()` | Limpia la estructura y la solución almacenadas. |

### Acceso a la estructura y a la solución

La clase permite acceder directamente a los siguientes atributos:

- `maze.grid`: matriz que contiene las celdas y sus paredes.
- `maze.pos42`: lista de coordenadas del patrón 42 en formato fila, columna.
- `maze.solution`: cadena que contiene el camino más corto entre la entrada y la salida.

### Construcción del paquete

Desde la raíz del proyecto, ejecutar:

```bash
make install
venv/bin/python -m build
```

Los archivos generados se almacenan en el directorio `dist/`.

- `mazegen-1.0.0-py3-none-any.whl`
- `mazegen-1.0.0.tar.gz`

La documentación completa de instalación, configuración, utilización y empaquetado se encuentra en [mazegen/README.md](mazegen/README.md).

## Distribución del trabajo

El proyecto se ha desarrollado de forma colaborativa, distribuyendo las diferentes responsabilidades entre los integrantes del equipo.

### ugarcia- — Unai Garcia

- Validación del archivo de configuración.
- Gestión de errores y excepciones.
- Desarrollo y revisión del patrón 42.
- Revisión de la generación y resolución del laberinto.
- Desarrollo de funcionalidades interactivas.
- Animaciones de generación y resolución.
- Preparación del sistema de empaquetado de `mazegen`.
- Configuración del Makefile.
- Pruebas y corrección de errores.

### davcasti — David Castillo

- Desarrollo de la generación de laberintos no perfectos.
- Reestructuración del código mediante clases.
- Organización de los componentes del generador.
- Adaptación del generador para su reutilización.
- Integración de funcionalidades.
- Pruebas y corrección de errores.

### Trabajo conjunto

- Diseño y organización de la arquitectura del proyecto.
- Integración de los diferentes componentes.
- Revisión del cumplimiento de los requisitos del subject.
- Pruebas de funcionamiento.
- Elaboración de la documentación.

## Herramientas utilizadas

| Herramienta | Finalidad |
|---|---|
| Python | Lenguaje de programación. |
| Git | Control de versiones. |
| GitHub | Gestión del repositorio y trabajo colaborativo. |
| Make | Automatización de tareas. |
| venv | Creación de entornos virtuales. |
| pip | Instalación de dependencias y paquetes. |
| Flake8 | Comprobación del estilo del código. |
| Mypy | Comprobación estática de tipos. |
| Pytest | Herramienta disponible para pruebas automatizadas. |
| Pdb | Depuración del código. |
| Setuptools | Configuración del empaquetado. |
| Build | Construcción del paquete distribuible. |

## Recursos

- [Documentación oficial de Python](https://docs.python.org/3/)
- [Python Packaging User Guide](https://packaging.python.org/)
- [Setuptools](https://setuptools.pypa.io/)
- [Flake8](https://flake8.pycqa.org/)
- [Mypy](https://mypy.readthedocs.io/)
- [Depth-First Search](https://en.wikipedia.org/wiki/Depth-first_search)
- [Breadth-First Search](https://en.wikipedia.org/wiki/Breadth-first_search)


## Uso de inteligencia artificial

Durante el desarrollo del proyecto, se ha utilizado ChatGPT como herramienta de apoyo al aprendizaje y la documentación.

Entre las tareas en las que se ha utilizado se encuentran:

- Comprensión de conceptos y algoritmos.
- Resolución de dudas relacionadas con Python.
- Identificación de posibles errores y casos extremos.
- Comprensión del proceso de empaquetado de librerías Python.
- Organización y planificación de las tareas.


## Estado del proyecto

La estructura principal del proyecto y la integración del generador mediante clases están desarrolladas.

Se han realizado comprobaciones de estilo y tipado mediante Flake8 y Mypy, incluyendo el modo estricto.

## License

Copyright (C) 2026 Unai Garcia and David Castillo.

This project is licensed under the GNU General Public License v3.0 or later (GPL-3.0-or-later).

See [LICENSE.md](LICENSE.md) for more information.







