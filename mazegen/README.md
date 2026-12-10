*This project has been created as part of the 42 curriculum by ugarcia-, davcasti.*

# mazegen

## Descripción

La librería `mazegen` permite utilizar el generador de laberintos como un paquete independiente e instalable mediante `pip`. La clase `MazeGenerator` genera, resuelve y valida laberintos; la lectura del archivo de configuración, la visualización y la exportación pertenecen a la aplicación A-Maze-ing y no forman parte de la librería.

## Índice

- [Descripción](#descripción)
- [Inicio rápido](#inicio-rápido)
  - [Instalación rápida](#instalación-rápida)
- [Instalación y utilización](#instalación-y-utilización)
  - [Requisitos](#requisitos)
  - [Instalación de la librería](#instalación-de-la-librería)
  - [Comprobación de la instalación](#comprobación-de-la-instalación)
  - [Consulta de la documentación](#consulta-de-la-documentación)
  - [Ejemplo básico de utilización](#ejemplo-básico-de-utilización)
  - [Parámetros del constructor](#parámetros-del-constructor)
  - [Métodos principales](#métodos-principales)
  - [Acceso a la estructura y a la solución](#acceso-a-la-estructura-y-a-la-solución)
  - [Personalización del laberinto](#personalización-del-laberinto)
- [Empaquetado de la librería mazegen](#empaquetado-de-la-librería-mazegen)
  - [Requisitos previos](#requisitos-previos)
  - [Limpiar empaquetados anteriores](#1-limpiar-empaquetados-anteriores)
  - [Construir el paquete](#2-construir-el-paquete)
  - [Comprobar los archivos generados](#3-comprobar-los-archivos-generados)
  - [Instalar el paquete](#4-instalar-el-paquete)
  - [Verificar la instalación](#5-verificar-la-instalación)
  - [Comprobar la importación](#6-comprobar-la-importación)
- [Comandos adicionales](#comandos-adicionales)
  - [Desinstalar el paquete](#desinstalar-el-paquete)
  - [Reinstalar el paquete](#reinstalar-el-paquete)
  - [Limpiar los archivos generados](#limpiar-los-archivos-generados)
- [Preparación para la entrega](#preparación-para-la-entrega)
- [Consideraciones importantes](#consideraciones-importantes)
- [Licencia](#license)

---

## Inicio rápido

Selecciona qué quieres hacer:

| Objetivo | Pasos principales | Instrucciones |
|---|---|---|
| Instalar mazegen | 1. Crear entorno → 2. Instalar wheel | [Ver instalación](#instalación-de-la-librería) |
| Generar un laberinto | 1. Importar → 2. Generar → 3. Resolver | [Ver ejemplo](#ejemplo-básico-de-utilización) |
| Personalizar un laberinto | Modificar los parámetros del constructor | [Ver personalización](#personalización-del-laberinto) |
| Consultar los métodos | Revisar los métodos disponibles | [Ver métodos](#métodos-principales) |
| Construir el paquete | 1. Preparar → 2. Construir → 3. Verificar | [Ver empaquetado](#empaquetado-de-la-librería-mazegen) |
| Actualizar la librería | Reconstruir y reinstalar | [Ver reinstalación](#reinstalar-el-paquete) |

### Instalación rápida

Desde un directorio independiente que contenga el archivo
`mazegen-1.0.0-py3-none-any.whl`:

```bash
python3 -m venv venv
source venv/bin/activate
python -m pip install ./mazegen-1.0.0-py3-none-any.whl
```

No es necesario descomprimir manualmente el paquete.

Una vez instalado, puede utilizarse desde cualquier programa
Python ejecutado dentro de ese entorno virtual:

```python
from mazegen import MazeGenerator
```

[Ver ejemplo completo de utilización](#ejemplo-básico-de-utilización)

[↑ Volver al índice](#índice)

---

## Instalación y utilización

### Requisitos

- Python 3.10 o superior.
- pip.
- Entorno virtual recomendado.

No se requieren dependencias externas para utilizar el generador.

### Instalación de la librería

La librería se distribuye mediante el archivo
`mazegen-1.0.0-py3-none-any.whl`.

No es necesario disponer de la aplicación A-Maze-ing,
descargar el código fuente completo ni descomprimir
manualmente el paquete.

#### Paso 1. Preparar un directorio independiente

Crear un directorio de trabajo y copiar en él el archivo `.whl`.

Desde ese directorio, crear y activar un entorno virtual:

```bash
python3 -m venv venv
source venv/bin/activate
```

#### Paso 2. Instalar el paquete

```bash
python -m pip install ./mazegen-1.0.0-py3-none-any.whl
```

Pip extrae e instala automáticamente el contenido del paquete.

Si no se dispone del archivo `.whl`, consultar el apartado
[Empaquetado de la librería](#empaquetado-de-la-librería-mazegen).

### Comprobación de la instalación

Consultar la información del paquete instalado:

```bash
python -m pip show mazegen
```

Comprobar que la clase puede importarse correctamente:

```bash
python -c "from mazegen import MazeGenerator"
```

Si no aparece ningún error, la importación se ha realizado
correctamente.

### Consulta de la documentación

Las instrucciones de instalación están disponibles en el
README principal del repositorio A-Maze-ing antes de instalar
el paquete.

Este README también se incluye dentro del paquete distribuible.

Una vez instalada la librería, se puede consultar su documentación
desde la terminal:

```bash
python -c "from importlib.resources import files; print(files('mazegen').joinpath('README.md').read_text(encoding='utf-8'))"
```

[↑ Volver al índice](#índice)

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

El programa mostrará la matriz que representa el laberinto
y la cadena con el camino más corto entre la entrada y la salida.

Este ejemplo genera un laberinto perfecto de 25 columnas y 20 filas con una semilla fija. Las dimensiones, las coordenadas, el tipo de laberinto y la semilla pueden modificarse mediante el constructor.

[↑ Volver al índice](#índice)

### Parámetros del constructor

| Parámetro | Tipo | Valor por defecto | Descripción |
|---|---|---|---|
| `width` | `int` | Obligatorio | Anchura del laberinto (de 1 a 50). |
| `height` | `int` | Obligatorio | Altura del laberinto (de 1 a 20). |
| `entry` | `tuple[int, int]` | Obligatorio | Entrada en formato (x, y). |
| `exit` | `tuple[int, int]` | Obligatorio | Salida en formato (x, y). |
| `is_perfect` | `bool` | `True` | Generación perfecta o no perfecta. |
| `seed` | `int` o `None` | `None` | Semilla opcional de generación. |

Las coordenadas comienzan en cero. La entrada y la salida deben ser diferentes, estar dentro del laberinto y no coincidir con el patrón 42. El constructor lo comprueba: lanza `ValueError` si las dimensiones no son positivas o superan 50 × 20, o si la entrada o la salida están fuera del laberinto, coinciden entre sí o caen en el patrón 42, y `TypeError` si algún parámetro no tiene el tipo esperado.

[↑ Volver al índice](#índice)

### Métodos principales

| Método | Descripción |
|---|---|
| `maze_create()` | Inicializa la matriz con todas las paredes cerradas. |
| `maze_paths(on_step=None)` | Genera los caminos mediante DFS y devuelve las coordenadas del patrón 42. |
| `make_imperfect(pos_42, on_step=None)` | Abre paredes adicionales para generar ciclos. Se invoca desde `maze_paths()` cuando `is_perfect=False`. |
| `maze_solve()` | Encuentra, almacena y devuelve el camino más corto mediante BFS. Lanza `ValueError` si no encuentra un camino. |
| `maze_clean()` | Limpia la matriz, el patrón 42 y la solución almacenada. |
| `validate_params(...)` | Método estático que valida los parámetros. El constructor lo invoca automáticamente. |

El parámetro opcional `on_step` permite proporcionar una función sin argumentos que se ejecuta después de cada apertura de un paso durante la generación.

[↑ Volver al índice](#índice)

### Acceso a la estructura y a la solución

- `maze.grid`: matriz de enteros que contiene las celdas y sus paredes, accesible mediante `maze.grid[y][x]`.
- `maze.pos42`: lista de coordenadas del patrón 42 en formato (fila, columna).
- `maze.solution`: cadena que contiene el camino más corto entre la entrada y la salida, o `None` antes de resolver el laberinto.

Cada celda utiliza cuatro bits:

| Bit | Valor | Pared |
|---|---|---|
| 0 | 1 | Norte (N) |
| 1 | 2 | Este (E) |
| 2 | 4 | Sur (S) |
| 3 | 8 | Oeste (W) |

Un bit con valor 1 indica una pared cerrada y un bit con valor 0 indica una pared abierta. El valor 15 (`F` en hexadecimal) representa una celda con todas sus paredes cerradas.

La solución utiliza los caracteres `N`, `E`, `S` y `W` para representar las direcciones de movimiento.

[↑ Volver al índice](#índice)

### Personalización del laberinto

```python
from mazegen import MazeGenerator

maze = MazeGenerator(
    width=30,
    height=20,
    entry=(0, 0),
    exit=(29, 19),
    is_perfect=False,
    seed=123
)

maze.maze_create()
maze.maze_paths()
path = maze.maze_solve()
print(path)
```

Con `is_perfect=False`, el generador abre paredes adicionales para crear ciclos y reducir los callejones sin salida. Con `seed=None`, la generación es aleatoria. Una semilla fija permite reproducir la generación con los mismos parámetros.

Para regenerar utilizando la misma instancia, ejecutar `maze_clean()`, `maze_create()`, `maze_paths()` y `maze_solve()` en ese orden.

[↑ Volver al índice](#índice)

## Empaquetado de la librería `mazegen`

Esta sección está destinada a desarrolladores que quieran
construir o actualizar el paquete distribuible a partir
del código fuente.

Si ya se dispone del archivo `.whl`, no es necesario
realizar este procedimiento. Basta con seguir las
[instrucciones de instalación](#instalación-de-la-librería).

Todos los comandos de esta sección deben ejecutarse desde
la raíz del proyecto.

### Requisitos previos

Disponer de un entorno virtual e instalar la herramienta de construcción:

```bash
python3 -m venv venv
venv/bin/pip install build
```

También puede utilizarse `make install`, que instala las herramientas de desarrollo, incluida `build`.

### 1. Limpiar empaquetados anteriores

Eliminar los archivos generados durante construcciones anteriores:

```bash
rm -rf dist/ build/ mazegen.egg-info/
```

### 2. Construir el paquete

Generar el paquete utilizando la configuración de `pyproject.toml`:

```bash
venv/bin/python -m build
```

### 3. Comprobar los archivos generados

```bash
ls -lh dist/
```

Se generarán los siguientes archivos:

- `mazegen-1.0.0-py3-none-any.whl`: paquete instalable.
- `mazegen-1.0.0.tar.gz`: distribución del código fuente.

### 4. Instalar el paquete

Instalar la librería dentro del entorno virtual:

```bash
venv/bin/pip install dist/mazegen-1.0.0-py3-none-any.whl
```

### 5. Verificar la instalación

Comprobar la versión, ubicación e información del paquete instalado:

```bash
venv/bin/pip show mazegen
```

### 6. Comprobar la importación

Verificar que la clase `MazeGenerator` puede importarse desde el paquete instalado:

```bash
venv/bin/python -I -c "from mazegen import MazeGenerator"
```

Si no aparece ningún error, la importación se ha realizado correctamente. El modo aislado evita importar accidentalmente el código fuente del directorio actual. Esta comprobación no sustituye las pruebas de generación y resolución: ejecutar también los ejemplos de utilización fuera del repositorio con el intérprete del entorno virtual.

[↑ Volver al índice](#índice)

---

## Comandos adicionales

### Desinstalar el paquete

```bash
venv/bin/pip uninstall mazegen
```

### Reinstalar el paquete

Actualizar el paquete sin necesidad de desinstalarlo previamente, aunque se mantenga la misma versión:

```bash
venv/bin/pip install --force-reinstall dist/mazegen-1.0.0-py3-none-any.whl
```

### Limpiar los archivos generados

```bash
rm -rf dist/ build/ mazegen.egg-info/
```

[↑ Volver al índice](#índice)

---

## Preparación para la entrega

Copiar el paquete definitivo a la raíz del repositorio, tal y como exige el subject del proyecto A-Maze-ing:

```bash
cp dist/mazegen-1.0.0-py3-none-any.whl .
```

Antes de la entrega, comprobar que el wheel incluye el código fuente del generador, este README y la licencia:

```bash
venv/bin/python -m zipfile -l mazegen-1.0.0-py3-none-any.whl
```


Para comprobar que el paquete funciona de forma independiente,
copiar el wheel a un directorio externo al repositorio,
instalarlo en un nuevo entorno virtual y ejecutar el
[ejemplo básico de utilización](#ejemplo-básico-de-utilización).

De esta forma se evita importar accidentalmente el código
fuente del proyecto en lugar de la librería instalada.

[↑ Volver al índice](#índice)

## Consideraciones importantes

- Desinstalar el paquete no elimina el código fuente.
- Limpiar las carpetas generadas no desinstala el paquete.
- Reinstalar permite actualizar el código manteniendo la misma versión.
- Después de modificar el código fuente o la documentación de la librería, es necesario volver a construir el paquete.
- Para utilizar la versión actualizada, es necesario reinstalar el paquete.
- No eliminar `dist/` antes de copiar el paquete definitivo a la raíz del repositorio.
- No eliminar `pyproject.toml` ni la carpeta `mazegen/`.
- Si se modifica la versión en `pyproject.toml`, se deberán adaptar los nombres de los archivos en los comandos anteriores.

[↑ Volver al índice](#índice)

## License

Copyright (C) 2026 Unai Garcia and David Castillo.

This project is licensed under the GNU General Public License v3.0 or later (GPL-3.0-or-later).

The license is included in the distribution and in the `LICENSE.md` file at the root of the source repository. See https://www.gnu.org/licenses/gpl-3.0.html for more information.

[↑ Volver al índice](#índice)