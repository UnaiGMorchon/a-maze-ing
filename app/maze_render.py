#!/usr/bin/env python3

import time
from app.style import StyleColor
from mazegen import MazeGenerator


def MazeRender(
    maze: MazeGenerator,
    pos42: list[tuple[int, int]],
    solve: str,
    show_solution: bool = True,
) -> None:
    """Dibuja el laberinto y su solución en la terminal."""
    width = maze.width
    height = maze.height
    entry = maze.entry
    exit = maze.exit
    grid = maze.grid

    draw_line: list[tuple[int, int]] = []
    draw_north: list[tuple[int, int]] = []
    draw_west: list[tuple[int, int]] = []

    if show_solution:
        draw_line.append((entry[1], entry[0]))
        row, column = draw_line[0]
        for i in solve:
            if i == "N":
                row -= 1
                draw_line.append((row, column))
                draw_north.append((row + 1, column))
            if i == "S":
                row += 1
                draw_line.append((row, column))
                draw_north.append((row, column))
            if i == "E":
                column += 1
                draw_line.append((row, column))
                draw_west.append((row, column))
            if i == "W":
                column -= 1
                draw_line.append((row, column))
                draw_west.append((row, column + 1))

    for row in range(height):

        for column in range(width):
            if (row, column) in pos42:
                print(f"{StyleColor.number_42}{"██"}{StyleColor.reset}", end="")
            else:
                print(f"{StyleColor.wall}{"██"}{StyleColor.reset}", end="")

            if (row, column) in pos42:
                print(f"{StyleColor.number_42}{"██" * 1}{StyleColor.reset}", end="")
            elif grid[row][column] & 1:
                print(f"{StyleColor.wall}{"██" * 1}{StyleColor.reset}", end="")
            elif (row, column) in draw_north:
                print(f"{StyleColor.solve}{"██"}{StyleColor.reset}", end="")
            else:
                print(f"{StyleColor.background}{"  " * 1}{StyleColor.reset}", end="")
        print(f"{StyleColor.wall}{"██"}{StyleColor.reset}", end="")
        print()

        for column in range(width):
            if (row, column) in pos42:
                print(f"{StyleColor.number_42}{"██"}{StyleColor.reset}", end="")
            elif grid[row][column] & 8:
                print(f"{StyleColor.wall}{"██"}{StyleColor.reset}", end="")
            elif (row, column) in draw_west:
                print(f"{StyleColor.solve}{"██"}{StyleColor.reset}", end="")
            else:
                print(f"{StyleColor.background}{"  "}{StyleColor.reset}", end="")

            if (column, row) == exit:
                print(f"{StyleColor.red}{"██" * 1}{StyleColor.reset}", end="")
            elif (column, row) == entry:
                print(f"{StyleColor.green}{"██" * 1}{StyleColor.reset}", end="")
            elif (row, column) in pos42:
                print(f"{StyleColor.number_42}{"██" * 1}{StyleColor.reset}", end="")
            elif (row, column) in draw_line:
                print(f"{StyleColor.solve}{"██"}{StyleColor.reset}", end="")
            else:
                print(f"{StyleColor.background}{"  " * 1}{StyleColor.reset}", end="")

        if grid[row][width - 1] & 2:
            print(f"{StyleColor.wall}{"██"}{StyleColor.reset}", end="")
        else:
            print(f"{StyleColor.background}{"  "}{StyleColor.reset}", end="")
        print()

    for column in range(width):
        if grid[height - 1][column] & 4:
            print(f"{StyleColor.wall}{"██" * 2}{StyleColor.reset}", end="")
        else:
            print(f"{StyleColor.background}{"  " * 2}{StyleColor.reset}", end="")
    print(f"{StyleColor.wall}{"██"}{StyleColor.reset}", end="")
    print()


def AnimateStep(maze: MazeGenerator) -> None:
    """Pintar un fotograma de la animación de generación del laberinto."""
    print("\033[H\033[J", end="")
    MazeRender(maze, maze.pos42, "", False)
    time.sleep(0.05)
