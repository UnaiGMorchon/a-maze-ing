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

    # Convertir los movimientos de la solución (p.ej. "ESNWSENW") en celdas.
    draw_line: list[tuple[int, int]] = []
    draw_north: list[tuple[int, int]] = []  # Pasos verticales entre celdas.
    draw_west: list[tuple[int, int]] = []  # Pasos horizontales entre celdas.

    if show_solution:
        draw_line.append((entry[1], entry[0]))
        row, column = draw_line[0]  # Obtener las coordenadas iniciales.
        # Recorrer los movimientos de la solución.
        for i in solve:
            # Avanzar hacia el norte.
            if i == "N":
                row -= 1  # Subir una fila.
                draw_line.append((row, column))  # Guardar la nueva posición.
                draw_north.append((row + 1, column))  # Abertura norte anterior.
            # Avanzar hacia el sur.
            if i == "S":
                row += 1  # Bajar una fila.
                draw_line.append((row, column))
                draw_north.append((row, column))  # Abertura norte de la celda.
            # Avanzar hacia el este.
            if i == "E":
                column += 1  # Mover una columna a la derecha.
                draw_line.append((row, column))
                draw_west.append((row, column))  # Abertura oeste de la celda.
            # Avanzar hacia el oeste.
            if i == "W":
                column -= 1  # Mover una columna a la izquierda.
                draw_line.append((row, column))
                draw_west.append((row, column + 1))  # Abertura oeste anterior.

    # Recorrer las filas del laberinto. Dibujo del laberinto.
    for row in range(height):  # indica la fila que esta dibujando

        # Dibujamos las paredes NORTE
        for column in range(width):  # indica la columna
            if (row, column) in pos42:
                print(f"{StyleColor.number_42}{"██"}{StyleColor.reset}", end="")
            else:
                print(f"{StyleColor.wall}{"██"}{StyleColor.reset}", end="")

            # Dibujar la pared o el paso NORTE.
            if (row, column) in pos42:
                print(f"{StyleColor.number_42}{"██" * 1}{StyleColor.reset}", end="")
            elif grid[row][column] & 1:
                print(f"{StyleColor.wall}{"██" * 1}{StyleColor.reset}", end="")
            # Pintar los pasos verticales de la solución.
            elif (row, column) in draw_north:
                print(f"{StyleColor.solve}{"██"}{StyleColor.reset}", end="")
            else:
                print(f"{StyleColor.background}{"  " * 1}{StyleColor.reset}", end="")
        # Cierra el extremo derecho y salta de línea
        print(f"{StyleColor.wall}{"██"}{StyleColor.reset}", end="")
        print()  # Terminamos la línea superior

        # Dibujar paredes oeste e interiores
        for column in range(width):
            # Dibujar la pared o el paso OESTE.
            if (row, column) in pos42:
                print(f"{StyleColor.number_42}{"██"}{StyleColor.reset}", end="")
            elif grid[row][column] & 8:
                print(f"{StyleColor.wall}{"██"}{StyleColor.reset}", end="")
            # Pintar los pasos horizontales de la solución.
            elif (row, column) in draw_west:
                print(f"{StyleColor.solve}{"██"}{StyleColor.reset}", end="")
            else:
                print(f"{StyleColor.background}{"  "}{StyleColor.reset}", end="")

            # Dibujar el interior de cada celda.
            if (column, row) == exit:
                print(f"{StyleColor.red}{"██" * 1}{StyleColor.reset}", end="")
            elif (column, row) == entry:
                print(f"{StyleColor.green}{"██" * 1}{StyleColor.reset}", end="")
            elif (row, column) in pos42:
                print(f"{StyleColor.number_42}{"██" * 1}{StyleColor.reset}", end="")
            # dibujo de la linea
            elif (row, column) in draw_line:
                print(f"{StyleColor.solve}{"██"}{StyleColor.reset}", end="")
            else:
                print(f"{StyleColor.background}{"  " * 1}{StyleColor.reset}", end="")

        # Dibujamos Pared ESTE de la última celda del laberinto.
        if grid[row][width - 1] & 2:
            print(f"{StyleColor.wall}{"██"}{StyleColor.reset}", end="")
        else:
            print(f"{StyleColor.background}{"  "}{StyleColor.reset}", end="")
        print()  # terminamos paredes intermedias y centro

    # Dibujamos las paredes SUR del laberinto
    for column in range(width):
        if grid[height - 1][column] & 4:
            print(f"{StyleColor.wall}{"██" * 2}{StyleColor.reset}", end="")
        else:
            print(f"{StyleColor.background}{"  " * 2}{StyleColor.reset}", end="")
    print(f"{StyleColor.wall}{"██"}{StyleColor.reset}", end="")
    print()


def AnimateStep(maze: MazeGenerator) -> None:
    """Pintar un fotograma de la animación de generación del laberinto."""
    print("\033[H\033[J", end="")  # limpio terminal
    MazeRender(maze, maze.pos42, "", False)
    time.sleep(0.05)  # lapso de tiempo
