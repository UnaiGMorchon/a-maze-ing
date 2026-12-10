*This project has been created as part of the 42 curriculum by ugarcia-, davcasti.*

# A-Maze-ing

## Descripción

A-Maze-ing es un proyecto desarrollado en Python cuyo objetivo es generar, resolver y visualizar laberintos de forma automática a partir de un archivo de configuración.

El programa lee un archivo de configuración, genera un laberinto perfecto o no perfecto, calcula el camino más corto entre la entrada y la salida, lo guarda en un archivo con una representación hexadecimal de las paredes y lo muestra en la terminal.

Además, incorpora un menú interactivo que permite regenerar el laberinto, mostrar u ocultar su solución, cambiar los colores y animar tanto la generación como la resolución.

El proyecto también tiene como objetivo desarrollar un generador reutilizable que pueda instalarse como una librería Python independiente (`mazegen`).

## Índice

- [Descripción](#descripción)
- [Inicio rápido](#inicio-rápido)
  - [Ejecutar la aplicación](#ejecutar-la-aplicación)
  - [Utilizar la librería](#utilizar-la-librería)
  - [Construir el paquete](#construir-el-paquete)
- [Funcionalidades](#funcionalidades)
- [Instrucciones](#instrucciones)
  - [Requisitos](#requisitos)
  - [Instalación](#instalación)
  - [Ejecución](#ejecución)
  - [Depuración](#depuración)
  - [Comprobación del código](#comprobación-del-código)
  - [Comprobación estricta](#comprobación-estricta)
  - [Limpieza](#limpieza)
  - [Comprobación del laberinto generado](#comprobación-del-laberinto-generado)
- [Archivo de configuración](#archivo-de-configuración)
- [Menú interactivo](#menú-interactivo)
- [Patrón 42](#patrón-42)
- [Formato del archivo de salida](#formato-del-archivo-de-salida)
- [Algoritmos utilizados](#algoritmos-utilizados)
- [Funcionalidades avanzadas](#funcionalidades-avanzadas-bonus)
- [Librería mazegen](#librería-mazegen)
  - [Instalación](#instalación-de-la-librería)
  - [Ejemplo básico](#ejemplo-básico-de-utilización)
  - [Parámetros](#parámetros-del-constructor)
  - [Métodos](#métodos-principales)
  - [Acceso a la estructura y a la solución](#acceso-a-la-estructura-y-a-la-solución)
  - [Construcción del paquete](#construcción-del-paquete)
- [Equipo y gestión del proyecto](#equipo-y-gestión-del-proyecto)
- [Recursos](#recursos)
- [Licencia](#license)

## Inicio rápido

Selecciona qué quieres hacer:

| Objetivo | Pasos principales | Instrucciones |
|---|---|---|
| Ejecutar A-Maze-ing | 1. Instalar → 2. Configurar → 3. Ejecutar| [Ver instrucciones](#instrucciones) |
| Configurar un laberinto | 1. Editar config.txt | [Ver configuración](#archivo-de-configuración) |
| Utilizar mazegen como librería | 1. Copiar wheel → 2. Crear entorno → 3. Instalar → 4. Utilizar | [Ver instalación](#instalación-de-la-librería) |
| Construir el paquete | 1. Instalar herramientas → 2. Construir → 3. Verificar | [Ver empaquetado](#construcción-del-paquete) |
| Comprobar el código | 1. Flake8 → 2. Mypy | [Ver comprobaciones](#comprobación-del-código) |

### Ejecutar la aplicación

Desde la raíz del repositorio:

1. Instalar las dependencias:

   ```bash
   make install
   ```

2. Revisar o modificar el archivo [config.txt](config.txt).

3. Ejecutar la aplicación:

   ```bash
   make run
   ```

[Consultar instrucciones completas](#instrucciones)

### Utilizar la librería

1. Copiar el archivo `mazegen-1.0.0-py3-none-any.whl`
   desde la raíz del repositorio a un directorio independiente.

2. Crear y activar un entorno virtual:

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Instalar la librería:

   ```bash
   python -m pip install ./mazegen-1.0.0-py3-none-any.whl
   ```

4. Utilizar la clase `MazeGenerator` desde un programa Python.

No es necesario descomprimir manualmente el paquete.

[Consultar instalación detallada](#instalación-de-la-librería) |
[Ver ejemplo de utilización](#ejemplo-básico-de-utilización)

### Construir el paquete

Desde la raíz del repositorio:

1. Instalar las herramientas necesarias:

   ```bash
   make install
   ```

2. Construir el paquete:

   ```bash
   venv/bin/python -m build
   ```

3. Copiar el wheel a la raíz del repositorio:

   ```bash
   cp dist/mazegen-1.0.0-py3-none-any.whl .
   ```

4. Verificar el contenido del paquete:

   ```bash
   python3 -m zipfile -l mazegen-1.0.0-py3-none-any.whl
   ```

Este procedimiento solo es necesario para construir
o actualizar el paquete distribuible.

[Ver instrucciones completas de empaquetado](#construcción-del-paquete)


[↑ Volver al índice](#índice)

## Funcionalidades

- Generación de laberintos mediante un algoritmo DFS (recursive backtracker).
- Generación de laberintos perfectos y no perfectos (tablero tipo Pac-Man).
- Configuración mediante un archivo externo.
- Validación de parámetros y gestión de errores.
- Incorporación del patrón 42.
- Resolución del camino más corto mediante un algoritmo BFS.
- Visualización interactiva del laberinto en la terminal.
- Cambio de colores.
- Animación del proceso de generación.
- Animación del proceso de resolución.
- Exportación del laberinto en formato hexadecimal.
- Generación reproducible mediante una semilla.
- Generador reutilizable como paquete Python (`mazegen`).

[↑ Volver al índice](#índice)

## Instrucciones

### Requisitos

- Python 3.10 o superior.
- pip.
- Make.

El entorno de desarrollo y las comprobaciones se han realizado con Python 3.13.

### Instalación

Crear el entorno virtual e instalar las dependencias (`flake8`, `mypy`, `pytest` y `build`):

```bash
make install
```

### Ejecución

Ejecutar el programa con el archivo de configuración por defecto (`config.txt`):

```bash
make run
```

También es posible ejecutar directamente el programa indicando el archivo de configuración, que es su único argumento:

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

Ejecutar las comprobaciones de Flake8 y Mypy con las opciones exigidas:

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

### Comprobación del laberinto generado

El script de evaluación `maze_analyzer.py` analiza un archivo de salida: coherencia de las paredes, conectividad, número de bucles y callejones sin salida.

Para realizar esta comprobación es necesario disponer de dicho script.

```bash
python3 maze_analyzer.py maze.txt
```

[↑ Volver al índice](#índice)

## Archivo de configuración

El programa recibe como único argumento un archivo de texto con los parámetros necesarios para generar el laberinto.

### Formato

- Cada línea contiene un único parámetro con el formato `KEY=VALUE` (exactamente un signo `=`).
- Las líneas vacías se ignoran.
- Todo lo que aparece a partir de un `#` es un comentario y se ignora, tanto si ocupa la línea completa como si va al final de un valor.
- Los espacios alrededor de la clave y del valor se ignoran, y las claves no distinguen mayúsculas de minúsculas.
- Se aceptan claves adicionales, que el programa ignora.

### Parámetros disponibles

| Parámetro | Formato | Descripción | Obligatorio |
|---|---|---|---|
| `WIDTH` | Entero entre 1 y 50 | Anchura del laberinto, en celdas. | Sí |
| `HEIGHT` | Entero entre 1 y 20 | Altura del laberinto, en celdas. | Sí |
| `ENTRY` | `x,y` | Coordenadas de la entrada. | Sí |
| `EXIT` | `x,y` | Coordenadas de la salida. | Sí |
| `OUTPUT_FILE` | Ruta | Archivo en el que se guarda el laberinto. | Sí |
| `PERFECT` | `True` o `False` | Indica si el laberinto debe ser perfecto. | Sí |
| `SEED` | Entero | Semilla para reproducir la generación. | No |

Las coordenadas comienzan en `0`: `x` es la columna (de `0` a `WIDTH - 1`) e `y` es la fila (de `0` a `HEIGHT - 1`).

Los límites de 50 × 20 celdas permiten que el laberinto se visualice correctamente en una terminal.

### Ejemplo de configuración (`config.txt`)

```ini
# Configuration file must contain one KEY=VALUE pair per line

WIDTH=25
HEIGHT=20
ENTRY=0,0
EXIT=9,10
OUTPUT_FILE=maze.txt
PERFECT=False
# SEED=42
```

### Validaciones

La aplicación (`app/maze_validate.py`) comprueba el archivo de configuración:

- Que se reciba exactamente un argumento y que el archivo pueda leerse.
- Que cada línea tenga el formato `KEY=VALUE`, sin clave ni valor vacíos.
- Que estén presentes todos los parámetros obligatorios.
- Que `WIDTH`, `HEIGHT` y `SEED` sean números enteros.
- Que `ENTRY` y `EXIT` tengan el formato `x,y` con números enteros.
- Que `PERFECT` sea `True` o `False`.

La clase `MazeGenerator` comprueba que los valores describan un laberinto válido:

- Que las dimensiones sean positivas y no superen 50 × 20.
- Que la entrada y la salida estén dentro del laberinto.
- Que la entrada y la salida sean diferentes.
- Que la entrada y la salida no coincidan con las celdas del patrón 42.

Si se detecta un error, el programa muestra un mensaje claro (`Error: ...`) y termina con el código de salida `1`, sin cierres inesperados.

### Semilla de generación

El parámetro `SEED` permite reproducir un laberinto utilizando los mismos parámetros de generación.

Si no se proporciona una semilla, la generación es aleatoria.

[↑ Volver al índice](#índice)

## Menú interactivo

Una vez generado el laberinto, el programa lo muestra (con la solución oculta) junto con un menú que permite realizar diferentes acciones.

| Opción | Acción |
|---|---|
| 1 | Regenerar el laberinto. |
| 2 | Mostrar u ocultar la solución. |
| 3 | Cambiar los colores del laberinto. |
| 4 | Regenerar el laberinto mostrando una animación de la generación. |
| 5 | Mostrar una animación de la resolución. |
| 6 | Salir del programa. |

La visualización utiliza caracteres de terminal y códigos de color ANSI para diferenciar las paredes, la entrada, la salida, el patrón 42 y el camino de resolución.

[↑ Volver al índice](#índice)

## Patrón 42

El generador incorpora un patrón que representa el número 42 dentro del laberinto.

Las celdas que forman este patrón mantienen sus cuatro paredes cerradas y no participan en la generación de los caminos.

El patrón ocupa 7 × 5 celdas y se sitúa en la zona central del laberinto.

El patrón solo se dibuja si el laberinto tiene al menos 9 columnas y 7 filas, de forma que quede al menos un pasillo a cada lado. En caso contrario, el programa muestra un mensaje informativo y genera el laberinto sin él.

[↑ Volver al índice](#índice)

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

El camino se representa mediante una cadena de caracteres `N`, `E`, `S` y `W`, correspondientes a las direcciones norte, este, sur y oeste. Todas las líneas terminan con un salto de línea.

[↑ Volver al índice](#índice)

## Algoritmos utilizados

### Generación: DFS (recursive backtracker)

El laberinto se genera mediante una búsqueda en profundidad aleatoria (*recursive backtracker*), implementada de forma iterativa con una pila.

Partiendo de la entrada, el algoritmo elige al azar una celda vecina no visitada, elimina la pared que las separa y avanza a ella. Cuando una celda no tiene vecinos disponibles, retrocede por la pila hasta encontrar una nueva posibilidad de continuar.

Se ha elegido este algoritmo porque:

- Es sencillo de implementar y de entender.
- Genera directamente un laberinto perfecto: visita todas las celdas (salvo las del patrón 42) y crea un único camino entre cada pareja de celdas, sin ciclos.
- Produce pasillos largos y con pocas bifurcaciones, que resultan más interesantes visualmente.
- Al ser iterativo, no tiene problemas de profundidad de recursión con laberintos grandes.

La selección aleatoria de las celdas vecinas, controlada por la semilla, permite obtener diferentes laberintos y reproducirlos.

### Laberintos no perfectos

Con `PERFECT=False`, se parte de un laberinto perfecto generado mediante DFS y se recorren todos los callejones sin salida (celdas con una sola pared abierta). En cada uno se abre una pared adicional hacia una celda vecina elegida al azar, sin tocar el borde exterior ni el patrón 42.

Cada pared abierta crea un nuevo ciclo, por lo que el resultado es un tablero totalmente conectado, con muchas rutas independientes y sin callejones sin salida, apto para un juego de tipo Pac-Man.

### Resolución: BFS (Breadth-First Search)

Algoritmo de búsqueda en anchura utilizado para encontrar el camino más corto entre la entrada y la salida del laberinto.

El algoritmo explora las celdas por niveles, utilizando una cola para almacenar las posiciones pendientes de visitar.

Se ha elegido BFS porque garantiza el camino más corto en un laberinto donde todos los movimientos tienen el mismo coste, lo que es necesario en los laberintos no perfectos, donde existen varios caminos posibles.

[↑ Volver al índice](#índice)

## Funcionalidades avanzadas (bonus)

- **Laberinto no perfecto sin callejones sin salida**: con `PERFECT=False` el tablero queda totalmente "trenzado". Puede comprobarse con:

  ```bash
  python3 maze_analyzer.py maze.txt --max-dead-ends 0
  ```

- **Animación de la generación**: la opción 4 del menú regenera el laberinto mostrando cómo se abren las paredes paso a paso.

Además, se incluyen una animación de la resolución (opción 5) y el cambio de colores (opción 3).

[↑ Volver al índice](#índice)

## Librería mazegen

El generador de laberintos es la parte reutilizable del proyecto. Está en el paquete `mazegen`, que puede instalarse mediante pip y utilizarse desde otros proyectos sin necesidad de la aplicación completa.

La clase `MazeGenerator` concentra la generación, la resolución y la validación de los parámetros del laberinto. La lectura del archivo de configuración, la visualización en terminal y la exportación al archivo de salida pertenecen a la aplicación (`a_maze_ing.py` y el paquete `app`).

### Instalación de la librería

La librería se distribuye mediante el archivo
`mazegen-1.0.0-py3-none-any.whl`, situado en la raíz
del repositorio.

Para utilizarla se requiere Python 3.10 o superior y pip.
No es necesario descargar el código fuente completo,
ejecutar A-Maze-ing ni descomprimir manualmente el paquete.

#### Paso 1. Preparar un entorno independiente

Crear un directorio de trabajo y copiar en él el archivo `.whl`.

Desde ese directorio, crear y activar un entorno virtual:

```bash
python3 -m venv venv
source venv/bin/activate
```

#### Paso 2. Instalar la librería

```bash
python -m pip install ./mazegen-1.0.0-py3-none-any.whl
```

Pip extrae e instala automáticamente los archivos del paquete.
La librería no requiere dependencias externas.

#### Paso 3. Comprobar la instalación

```bash
python -m pip show mazegen
```

Comprobar que la clase puede importarse correctamente:

```bash
python -c "from mazegen import MazeGenerator"
```

Si no aparece ningún error, la librería está preparada
para utilizarse.

#### Paso 4. Consultar la documentación

La documentación completa está disponible en
[mazegen/README.md](mazegen/README.md) dentro del repositorio.

También se incluye dentro del paquete instalado y puede
consultarse desde la terminal mediante:

```bash
python -c "from importlib.resources import files; print(files('mazegen').joinpath('README.md').read_text(encoding='utf-8'))"
```

#### Paso 5. Utilizar la librería

Continuar con el siguiente
[ejemplo básico de utilización](#ejemplo-básico-de-utilización).

Si no se dispone del archivo `.whl`, consultar el apartado
[Construcción del paquete](#construcción-del-paquete).

### Ejemplo básico de utilización

Crear un archivo llamado `example.py` en el directorio
de trabajo independiente con el siguiente contenido:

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

Ejecutar el ejemplo con el entorno virtual activado:

```bash
python example.py
```

El programa mostrará la estructura del laberinto
y el camino más corto entre la entrada y la salida.

Este ejemplo genera un laberinto perfecto de 25 columnas y 20 filas, utilizando una semilla fija para reproducir su generación.

### Parámetros del constructor

| Parámetro | Tipo | Valor por defecto | Descripción |
|---|---|---|---|
| `width` | `int` | Obligatorio | Anchura del laberinto (de 1 a 50). |
| `height` | `int` | Obligatorio | Altura del laberinto (de 1 a 20). |
| `entry` | `tuple[int, int]` | Obligatorio | Coordenadas de entrada en formato (x, y). |
| `exit` | `tuple[int, int]` | Obligatorio | Coordenadas de salida en formato (x, y). |
| `is_perfect` | `bool` | `True` | Generación perfecta o no perfecta. |
| `seed` | `int` o `None` | `None` | Semilla opcional de generación. |

El constructor comprueba que los parámetros describan un laberinto válido: lanza `ValueError` si las dimensiones no son positivas o superan 50 × 20, o si la entrada o la salida están fuera del laberinto, coinciden entre sí o caen en el patrón 42, y `TypeError` si algún parámetro no tiene el tipo esperado.

### Métodos principales

| Método | Descripción |
|---|---|
| `maze_create()` | Inicializa la matriz con todas las paredes cerradas. |
| `maze_paths(on_step=None)` | Genera los caminos mediante DFS y devuelve las coordenadas del patrón 42. |
| `make_imperfect(pos_42, on_step=None)` | Abre paredes adicionales para generar ciclos. Se invoca desde `maze_paths()` cuando `is_perfect=False`. |
| `maze_solve()` | Encuentra, almacena y devuelve el camino más corto mediante BFS. |
| `maze_clean()` | Limpia la estructura, el patrón 42 y la solución almacenada. |
| `validate_params(...)` | Método estático que valida los parámetros. El constructor lo invoca automáticamente. |

El parámetro opcional `on_step` permite indicar una función sin argumentos que se ejecuta después de cada apertura de una pared; la aplicación lo utiliza para la animación de la generación.

### Acceso a la estructura y a la solución

La clase permite acceder directamente a los siguientes atributos:

- `maze.grid`: matriz de enteros con las celdas y sus paredes, accesible mediante `maze.grid[y][x]` (misma codificación de bits que el archivo de salida).
- `maze.pos42`: lista de coordenadas del patrón 42 en formato (fila, columna).
- `maze.solution`: cadena con el camino más corto entre la entrada y la salida (`N`, `E`, `S`, `W`), o `None` antes de resolver el laberinto.

### Construcción del paquete

Este procedimiento permite reconstruir la librería a partir
del código fuente. No es necesario realizarlo si ya se dispone
del archivo `.whl`.

Todos los comandos deben ejecutarse desde la raíz del repositorio.

#### Paso 1. Instalar las herramientas necesarias

```bash
make install
```

#### Paso 2. Limpiar construcciones anteriores

```bash
rm -rf dist/ build/ mazegen.egg-info/
```

#### Paso 3. Construir el paquete

```bash
venv/bin/python -m build
```

Los archivos generados se almacenan en el directorio `dist/`:

- `mazegen-1.0.0-py3-none-any.whl`: paquete instalable.
- `mazegen-1.0.0.tar.gz`: distribución del código fuente.

#### Paso 4. Preparar el paquete para la entrega

Copiar el archivo `.whl` a la raíz del repositorio:

```bash
cp dist/mazegen-1.0.0-py3-none-any.whl .
```

#### Paso 5. Verificar el contenido del paquete

```bash
python3 -m zipfile -l mazegen-1.0.0-py3-none-any.whl
```

El paquete debe incluir:

- El código fuente de la librería.
- El archivo `README.md` de mazegen.
- La licencia.
- Los metadatos necesarios para la instalación.

#### Paso 6. Comprobar el funcionamiento

Instalar el wheel en un entorno virtual independiente y ejecutar
el [ejemplo básico de utilización](#ejemplo-básico-de-utilización),
siguiendo las [instrucciones de instalación](#instalación-de-la-librería).

Si se modifica el código fuente o la documentación de la
librería, será necesario reconstruir el paquete.

La documentación completa de la librería y de su empaquetado
se encuentra en [mazegen/README.md](mazegen/README.md).

[↑ Volver al índice](#índice)

## Equipo y gestión del proyecto

### Roles

El proyecto se ha desarrollado de forma colaborativa, distribuyendo las diferentes responsabilidades entre los integrantes del equipo.

#### ugarcia- — Unai Garcia

- Validación del archivo de configuración.
- Gestión de errores y excepciones.
- Desarrollo y revisión del patrón 42.
- Revisión de la generación y resolución del laberinto.
- Desarrollo de funcionalidades interactivas.
- Animaciones de generación y resolución.
- Preparación del sistema de empaquetado de `mazegen`.
- Configuración del Makefile.
- Pruebas y corrección de errores.

#### davcasti — David Castillo

- Desarrollo de la generación de laberintos no perfectos.
- Reestructuración del código mediante clases.
- Organización de los componentes del generador.
- Adaptación del generador para su reutilización.
- Integración de funcionalidades.
- Pruebas y corrección de errores.

#### Trabajo conjunto

- Diseño y organización de la arquitectura del proyecto.
- Integración de los diferentes componentes.
- Revisión del cumplimiento de los requisitos del subject.
- Pruebas de funcionamiento.
- Elaboración de la documentación.

### Planificación prevista y evolución

Al comienzo se dividieron los requisitos del subject en bloques (estructura, configuración, errores y validaciones, generación, modo perfecto, modo no perfecto, solución, exportación, visualización, paquete reutilizable, Makefile, calidad, README y bonus) en una lista de tareas compartida, asignando cada tarea a un integrante y marcándola como terminada una vez comprobada.

El plan inicial era construir primero un programa funcional y, después, adaptarlo a los requisitos de reutilización. El proyecto evolucionó en varias fases:

1. Primera versión con funciones independientes: lectura de la configuración, generación DFS, patrón 42, resolución BFS, exportación y visualización.
2. Incorporación de la validación de la configuración, la gestión de errores y el modo no perfecto.
3. Menú interactivo, cambio de colores y animaciones.
4. Reestructuración del generador en la clase `MazeGenerator` dentro del paquete `mazegen`.
5. Separación entre la librería reutilizable (`mazegen`: generación, resolución y validación de los parámetros) y la aplicación (`app`: configuración, visualización y exportación).
6. Revisión final: comprobación con `maze_analyzer.py`, Flake8 y Mypy, docstrings, mensajes en inglés y documentación.

### Qué ha funcionado bien y qué se podría mejorar

Ha funcionado bien:

- La lista de tareas por bloques del subject, que permitió repartir el trabajo y conocer el estado del proyecto en cada momento.
- Comprobar los laberintos con `maze_analyzer.py`, que permitió verificar de forma objetiva ambos modos de generación.
- Separar la librería de la aplicación, lo que simplificó el empaquetado y permite reutilizar el generador sin arrastrar código específico del proyecto.
- El tipado y Mypy, que detectaron errores reales durante la reestructuración.

Se podría mejorar:

- Incorporar pruebas automatizadas con pytest para los casos extremos de configuración y generación.
- Decidir antes la separación entre librería y aplicación, para evitar reescribir partes del código durante la reestructuración.
- Coordinar mejor las ramas de Git para reducir el trabajo de integración.
- Añadir otros algoritmos de generación o una visualización gráfica con MLX.

### Herramientas utilizadas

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
| `maze_analyzer.py` | Verificación de los laberintos generados. |

[↑ Volver al índice](#índice)

## Recursos

### Referencias

- [Documentación oficial de Python](https://docs.python.org/3/)
- [PEP 257 – Docstring Conventions](https://peps.python.org/pep-0257/)
- [Python Packaging User Guide](https://packaging.python.org/)
- [Setuptools](https://setuptools.pypa.io/)
- [Flake8](https://flake8.pycqa.org/)
- [Mypy](https://mypy.readthedocs.io/)
- [Maze generation algorithm (Wikipedia)](https://en.wikipedia.org/wiki/Maze_generation_algorithm)
- [Maze Generation: Recursive Backtracking (Jamis Buck)](https://weblog.jamisbuck.org/2010/12/27/maze-generation-recursive-backtracking)
- [Depth-First Search](https://en.wikipedia.org/wiki/Depth-first_search)
- [Breadth-First Search](https://en.wikipedia.org/wiki/Breadth-first_search)
- [ANSI escape code (Wikipedia)](https://en.wikipedia.org/wiki/ANSI_escape_code)

### Uso de inteligencia artificial

Durante el desarrollo se han utilizado ChatGPT y Claude Code como herramientas de apoyo. El código propuesto se ha revisado, probado y adaptado antes de integrarlo.

ChatGPT se ha utilizado para:

- Comprensión de conceptos y algoritmos.
- Resolución de dudas relacionadas con Python.
- Identificación de posibles errores y casos extremos.
- Comprensión del proceso de empaquetado de librerías Python.
- Organización y planificación de las tareas.

Claude Code se ha utilizado para:

- Resumir el estado del código existente cuando uno de los integrantes se incorporó al proyecto.
- Proponer una primera versión de la validación del archivo de configuración y de la gestión de errores (`app/maze_validate.py`, `a_maze_ing.py`).
- Revisar el proyecto frente a los requisitos del subject, en particular los de reutilización del capítulo VI.
- Separar la librería (`mazegen`) de la aplicación (`app`) y corregir los errores detectados por Mypy.
- Trasladar la validación de los parámetros del laberinto a la clase `MazeGenerator`.
- Revisar y completar los README según los requisitos del subject.

[↑ Volver al índice](#índice)

## License

Copyright (C) 2026 Unai Garcia and David Castillo.

This project is licensed under the GNU General Public License v3.0 or later (GPL-3.0-or-later).

See [LICENSE.md](LICENSE.md) for more information.

[↑ Volver al índice](#índice)