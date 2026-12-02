#!/usr/bin/env python3

import random
from typing import Callable, Optional
from .pattern42 import pattern42


class MazeGenerator:
    """Genera y resuelve un laberinto sobre una matriz de celdas.

    Cada celda se representa con un entero de 4 bits: bit 0 = pared
    norte, bit 1 = este, bit 2 = sur, bit 3 = oeste. Un bit a 1 indica
    que esa pared está cerrada.
    """

    def __init__(
        self,
        width: int,
        height: int,
        entry: tuple[int, int],
        exit: tuple[int, int],
        is_perfect: bool = True,
        seed: Optional[int] = None,
        algorithm: Optional[str] = None,
    ) -> None:
        self.width = width
        self.height = height
        self.entry = entry
        self.exit = exit
        self.is_perfect = is_perfect
        self.seed = seed
        self.algorithm = algorithm
        self.grid: list[list[int]] = []
        self.pos42: list[tuple[int, int]] = []
        self.solution: Optional[str] = None

    def maze_create(self) -> None:
        """Crea una matriz con todas las paredes cerradas."""
        maze: list[list[int]] = []  # todas las filas
        # Construye la matriz del laberinto filas.
        for _ in range(self.height):
            row: list[int] = []  # una fila
            # Añadir celdas con las cuatro paredes cerradas.
            for _ in range(self.width):
                row.append(15)  # creación de celdas a valor 15 todas
            # Añadir la fila completa a la matriz.
            maze.append(row)
        self.grid = maze

    def maze_paths(
        self, on_step: Optional[Callable[[], None]] = None
    ) -> list[tuple[int, int]]:
        """Generador: utiliza DFS para crear los caminos, eliminando paredes."""
        stack: list[tuple[int, int]] = []  # posiciones guardadas

        rng = random.Random(self.seed)  # la misma seed siempre da el mismo laberinto

        # Crear una matriz para controlar las celdas visitadas.
        maze_visited: list[list[bool]] = []

        # matiz de visita celda true o false
        for row in range(self.height):
            maze_bool: list[bool] = []  # crea fila vacia
            for column in range(self.width):  # un False por columna
                maze_bool.append(False)
            maze_visited.append(maze_bool)  # añades la fila completa

        # Marcar la entrada como visitada.
        initial_cor = self.entry
        maze_visited[initial_cor[1]][initial_cor[0]] = True
        column = initial_cor[0]
        row = initial_cor[1]

        # Obtener las posiciones del patrón 42.
        config = {"WIDTH": self.width, "HEIGHT": self.height}
        self.pos42 = pattern42(config)

        # Marcar las celdas del 42 como visitadas.
        for cell in self.pos42:
            maze_visited[cell[0]][cell[1]] = True

        # Explorar celdas mediante DFS.
        while True:
            neighbors: list[str] = []  # lista de vecinos
            # verificar si estoy dentro del laberinto y guardo sus direcciones
            if row < self.height - 1 and not maze_visited[row + 1][column]:
                neighbors.append("south")  # guardo el sentido sur

            if row > 0 and not maze_visited[row - 1][column]:
                neighbors.append("north")  # guardo el sentido norte

            if column < self.width - 1 and not maze_visited[row][column + 1]:
                neighbors.append("east")  # guardo el sentido este

            if column > 0 and not maze_visited[row][column - 1]:
                neighbors.append("west")  # guardo el sentido oeste

            # lista de vecinos disponibles neighbors
            if len(neighbors) > 0:  # que tenga al menos 1
                # Elegir un vecino y guardar la posición actual.
                direction = rng.choice(neighbors)  # elige aleatoriamente vecino
                stack.append((row, column))  # guardo posición antes de avanzar
                # Eliminar las paredes entre las dos celdas.
                if direction == "south":
                    self.grid[row][column] -= 4  # quitamos la pared sur
                    row += 1  # Bajar una fila.
                    self.grid[row][column] -= 1  # pared norte de la nueva celda
                    maze_visited[row][column] = True
                elif direction == "north":
                    self.grid[row][column] -= 1  # quitamos la pared norte
                    row -= 1  # Subir una fila.
                    self.grid[row][column] -= 4  # pared sur de la nueva celda
                    maze_visited[row][column] = True
                elif direction == "east":
                    self.grid[row][column] -= 2  # quitamos la pared este
                    column += 1  # Avanzar una columna a la derecha.
                    self.grid[row][column] -= 8  # pared oeste de la nueva celda
                    maze_visited[row][column] = True
                elif direction == "west":
                    self.grid[row][column] -= 8  # quitamos la pared oeste
                    column -= 1  # Avanzar una columna a la izquierda.
                    self.grid[row][column] -= 2  # pared este de la nueva celda
                    maze_visited[row][column] = True
                if on_step is not None:
                    on_step()
            else:
                # Retroceder si no quedan vecinos disponibles.
                if len(stack) > 0:
                    row, column = stack.pop()  # recupero posición de la pila
                else:
                    break  # cuando no quedan vecinos ni posiciones pendientes

        if not self.is_perfect:
            self.make_imperfect(self.pos42, on_step)

        # Devolver las posiciones que forman el 42.
        return self.pos42

    def make_imperfect(
        self,
        pos_42: list[tuple[int, int]],
        on_step: Optional[Callable[[], None]] = None,
    ) -> None:
        """Rompe paredes para eliminar callejones sin salida."""
        rng = random.Random(self.seed)
        width = self.width
        height = self.height
        grid = self.grid
        blocked = set(pos_42)

        # buscamos los dead_ends: celdas con una única pared abierta
        # (el valor de la celda es 15 menos el bit de esa pared).
        dead_ends: list[tuple[int, int]] = []
        for row in range(height):
            for col in range(width):
                if (row, col) not in blocked and grid[row][col] in (7, 11, 13, 14):
                    dead_ends.append((row, col))

        for cell in dead_ends:
            row, col = cell
            # buscamos las paredes que se pueden romper
            valid_walls: list[tuple[str, tuple[int, int]]] = []
            if grid[row][col] & 1 and row - 1 >= 0 and (row - 1, col) not in blocked:
                valid_walls.append(("north", (row - 1, col)))
            if grid[row][col] & 2 and col + 1 < width and (row, col + 1) not in blocked:
                valid_walls.append(("east", (row, col + 1)))
            if grid[row][col] & 4 and row + 1 < height and (row + 1, col) not in blocked:
                valid_walls.append(("south", (row + 1, col)))
            if grid[row][col] & 8 and col - 1 >= 0 and (row, col - 1) not in blocked:
                valid_walls.append(("west", (row, col - 1)))
            # quitamos las paredes
            if valid_walls:
                direction, neighbor = rng.choice(valid_walls)
                n_row, n_col = neighbor
                if direction == "north":
                    grid[row][col] -= 1
                    grid[n_row][n_col] -= 4
                elif direction == "south":
                    grid[row][col] -= 4
                    grid[n_row][n_col] -= 1
                elif direction == "east":
                    grid[row][col] -= 2
                    grid[n_row][n_col] -= 8
                elif direction == "west":
                    grid[row][col] -= 8
                    grid[n_row][n_col] -= 2
                if on_step is not None:
                    on_step()

    def maze_solve(self) -> str:
        """Busca el camino más corto con el algoritmo BFS (FIFO)."""
        # Convertir coordenadas (x, y) a (fila, columna).
        start = (self.entry[1], self.entry[0])
        end = (self.exit[1], self.exit[0])

        row, column = start

        # Cola de posiciones pendientes y caminos recorridos.
        queue: list[tuple[tuple[int, int], str]] = [(start, "")]
        # Celdas ya descubiertas.
        visited: list[tuple[int, int]] = []
        visited.append(start)

        while queue:
            neighbours: list[tuple[tuple[int, int], str]] = []
            # Extraer la primera posición de la cola (FIFO).
            current = queue.pop(0)
            position, path = current
            row, column = position

            # Devolver el camino al llegar a la salida.
            if position == end:
                self.solution = path
                return path

            # Comprobar si una pared está abierta y guardamos vecinos.
            if not (self.grid[row][column] & 2):
                if column < self.width - 1:
                    neighbours.append(((row, column + 1), "E"))

            if not (self.grid[row][column] & 1):
                if row > 0:
                    neighbours.append(((row - 1, column), "N"))

            if not (self.grid[row][column] & 4):
                if row < self.height - 1:
                    neighbours.append(((row + 1, column), "S"))

            if not (self.grid[row][column] & 8):
                if column > 0:
                    neighbours.append(((row, column - 1), "W"))

            # Añadir a la cola los vecinos no visitados.
            for neighbour, direction in neighbours:
                if neighbour not in visited:
                    visited.append(neighbour)
                    queue.append((neighbour, path + direction))

        # No existe un camino hasta la salida.
        raise ValueError("No se ha encontrado un camino hasta la salida")

    def maze_clean(self) -> None:
        """Vaciar la estructura generada para poder regenerarla."""
        self.grid = []
        self.pos42 = []
        self.solution = None
