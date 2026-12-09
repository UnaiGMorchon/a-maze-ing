#!/usr/bin/env python3

"""Provide a reusable maze generator and solver."""
import random
from typing import Callable, Optional
from .pattern42 import pattern42


class MazeGenerator:
    """Generate and solve mazes using a grid of cells.

    Each cell is represented by a four-bit integer:
    bit 0 = north wall, bit 1 = east wall,
    bit 2 = south wall, bit 3 = west wall.
    A bit set to 1 indicates a closed wall.

    Attributes:
        width: Width of the maze.
        height: Height of the maze.
        entry: Entry coordinates in (x, y) format.
        exit: Exit coordinates in (x, y) format.
        is_perfect: Whether to generate a perfect maze.
        seed: Optional seed for reproducible generation.
        algorithm: Optional algorithm name, currently unused.
        grid: Matrix containing the maze cells and their walls.
        pos42: Coordinates of the cells forming the 42 pattern.
        solution: Shortest solution path, or None if not solved.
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
        """Initialize the maze generator with the given configuration.

        Args:
            width: Width of the maze.
            height: Height of the maze.
            entry: Entry coordinates in (x, y) format.
            exit: Exit coordinates in (x, y) format.
            is_perfect: Whether to generate a perfect maze.
                Defaults to True.
            seed: Seed for reproducible generation.
                Defaults to None.
            algorithm: Optional algorithm name, currently unused.
                Defaults to None.
        """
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
        """Initialize the maze grid with all walls closed."""
        maze: list[list[int]] = []
        for _ in range(self.height):
            row: list[int] = []
            for _ in range(self.width):
                row.append(15)
            maze.append(row)
        self.grid = maze

    def maze_paths(
        self, on_step: Optional[Callable[[], None]] = None
    ) -> list[tuple[int, int]]:
        """Generate maze paths using randomized depth-first search (DFS).

        Remove walls between cells while preserving the 42 pattern.
        Create additional passages if the maze is not perfect.

        Args:
            on_step: Optional callback executed after each wall
                removal step. Defaults to None.

        Returns:
            List of (row, column) coordinates forming the 42 pattern.
        """
        stack: list[tuple[int, int]] = []

        rng = random.Random(self.seed)

        maze_visited: list[list[bool]] = []

        for row in range(self.height):
            maze_bool: list[bool] = []
            for column in range(self.width):
                maze_bool.append(False)
            maze_visited.append(maze_bool)

        initial_cor = self.entry
        maze_visited[initial_cor[1]][initial_cor[0]] = True
        column = initial_cor[0]
        row = initial_cor[1]

        config = {"WIDTH": self.width, "HEIGHT": self.height}
        self.pos42 = pattern42(config)
        if not self.pos42:
            print("42 doesn't fit, generating the maze without the pattern.")

        for cell in self.pos42:
            maze_visited[cell[0]][cell[1]] = True

        while True:
            neighbors: list[str] = []
            if row < self.height - 1 and not maze_visited[row + 1][column]:
                neighbors.append("south")

            if row > 0 and not maze_visited[row - 1][column]:
                neighbors.append("north")

            if column < self.width - 1 and not maze_visited[row][column + 1]:
                neighbors.append("east")

            if column > 0 and not maze_visited[row][column - 1]:
                neighbors.append("west")

            if len(neighbors) > 0:
                direction = rng.choice(neighbors)
                stack.append((row, column))
                if direction == "south":
                    self.grid[row][column] -= 4
                    row += 1
                    self.grid[row][column] -= 1
                    maze_visited[row][column] = True
                elif direction == "north":
                    self.grid[row][column] -= 1
                    row -= 1
                    self.grid[row][column] -= 4
                    maze_visited[row][column] = True
                elif direction == "east":
                    self.grid[row][column] -= 2
                    column += 1
                    self.grid[row][column] -= 8
                    maze_visited[row][column] = True
                elif direction == "west":
                    self.grid[row][column] -= 8
                    column -= 1
                    self.grid[row][column] -= 2
                    maze_visited[row][column] = True
                if on_step is not None:
                    on_step()
            else:
                if len(stack) > 0:
                    row, column = stack.pop()
                else:
                    break

        if not self.is_perfect:
            self.make_imperfect(self.pos42, on_step)

        return self.pos42

    def make_imperfect(
        self,
        pos_42: list[tuple[int, int]],
        on_step: Optional[Callable[[], None]] = None,
    ) -> None:
        """Create additional passages by opening walls at dead ends.

        Preserve the 42 pattern and the outer maze boundaries.

        Args:
            pos_42: Coordinates of the cells forming the 42 pattern.
            on_step: Optional callback executed after each wall
                removal step. Defaults to None.
        """
        rng = random.Random(self.seed)
        width = self.width
        height = self.height
        grid = self.grid
        blocked = set(pos_42)

        dead_ends: list[tuple[int, int]] = []
        for row in range(height):
            for col in range(width):
                if (
                    (row, col) not in blocked
                    and grid[row][col] in (7, 11, 13, 14)
                ):
                    dead_ends.append((row, col))

        for cell in dead_ends:
            row, col = cell
            valid_walls: list[tuple[str, tuple[int, int]]] = []
            if (
                grid[row][col] & 1
                and row - 1 >= 0 and (row - 1, col) not in blocked
            ):
                valid_walls.append(("north", (row - 1, col)))
            if (
                grid[row][col] & 2 and col + 1 < width
                and (row, col + 1) not in blocked
            ):
                valid_walls.append(("east", (row, col + 1)))
            if (
                grid[row][col] & 4 and row + 1 < height
                and (row + 1, col) not in blocked
            ):
                valid_walls.append(("south", (row + 1, col)))
            if (
                grid[row][col] & 8 and col - 1 >= 0
                and (row, col - 1) not in blocked
            ):
                valid_walls.append(("west", (row, col - 1)))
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
        """Find the shortest maze solution using breadth-first search.BFS(FIFO)

        Store the solution path in the solution attribute.

        Returns:
            String containing the shortest path directions
            (N, S, E, W) from entry to exit.

        Raises:
            ValueError: If no path is found from entry to exit.
        """
        start = (self.entry[1], self.entry[0])
        end = (self.exit[1], self.exit[0])

        row, column = start

        queue: list[tuple[tuple[int, int], str]] = [(start, "")]
        visited: list[tuple[int, int]] = []
        visited.append(start)

        while queue:
            neighbours: list[tuple[tuple[int, int], str]] = []
            current = queue.pop(0)
            position, path = current
            row, column = position

            if position == end:
                self.solution = path
                return path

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

            for neighbour, direction in neighbours:
                if neighbour not in visited:
                    visited.append(neighbour)
                    queue.append((neighbour, path + direction))

        raise ValueError("No path found from entry to exit.")

    def maze_clean(self) -> None:
        """Clear the maze grid, 42 pattern and stored solution."""

        self.grid = []
        self.pos42 = []
        self.solution = None
