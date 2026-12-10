#!/usr/bin/env python3

"""Provide maze rendering and generation animation in the terminal."""
import time
from app.style import StyleColor
from mazegen import MazeGenerator


def maze_render(
    maze: MazeGenerator,
    pos42: list[tuple[int, int]],
    solve: str,
    show_solution: bool = True,
) -> None:
    """Render the maze and optionally its solution in the terminal.

    Args:
        maze: MazeGenerator instance containing the maze structure.
        pos42: Coordinates of the cells forming the 42 pattern.
        solve: String containing the solution directions (N, S, E, W).
        show_solution: Whether to display the solution. Defaults to True.
    """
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
                print(
                    f"{StyleColor.number_42}{"██"}{StyleColor.reset}", end="")
            else:
                print(
                    f"{StyleColor.wall}{"██"}{StyleColor.reset}", end="")

            if (row, column) in pos42:
                print(
                    f"{StyleColor.number_42}{"██" * 1}{StyleColor.reset}",
                    end="")
            elif grid[row][column] & 1:
                print(
                    f"{StyleColor.wall}{"██" * 1}{StyleColor.reset}", end="")
            elif (row, column) in draw_north:
                print(
                    f"{StyleColor.solve}{"██"}{StyleColor.reset}", end="")
            else:
                print(
                    f"{StyleColor.background}{"  " * 1}{StyleColor.reset}",
                    end="")
        print(
            f"{StyleColor.wall}{"██"}{StyleColor.reset}", end="")
        print()

        for column in range(width):
            if (row, column) in pos42:
                print(
                    f"{StyleColor.number_42}{"██"}{StyleColor.reset}", end="")
            elif grid[row][column] & 8:
                print(
                    f"{StyleColor.wall}{"██"}{StyleColor.reset}", end="")
            elif (row, column) in draw_west:
                print(
                    f"{StyleColor.solve}{"██"}{StyleColor.reset}", end="")
            else:
                print(
                    f"{StyleColor.background}{"  "}{StyleColor.reset}", end="")

            if (column, row) == exit:
                print(
                    f"{StyleColor.red}{"██" * 1}{StyleColor.reset}", end="")
            elif (column, row) == entry:
                print(
                    f"{StyleColor.green}{"██" * 1}{StyleColor.reset}", end="")
            elif (row, column) in pos42:
                print(
                    f"{StyleColor.number_42}{"██" * 1}{StyleColor.reset}",
                    end="")
            elif (row, column) in draw_line:
                print(
                    f"{StyleColor.solve}{"██"}{StyleColor.reset}", end="")
            else:
                print(
                    f"{StyleColor.background}{"  " * 1}{StyleColor.reset}",
                    end="")

        if grid[row][width - 1] & 2:
            print(
                f"{StyleColor.wall}{"██"}{StyleColor.reset}", end="")
        else:
            print(
                f"{StyleColor.background}{"  "}{StyleColor.reset}", end="")
        print()

    for column in range(width):
        if grid[height - 1][column] & 4:
            print(
                f"{StyleColor.wall}{"██" * 2}{StyleColor.reset}", end="")
        else:
            print(
                f"{StyleColor.background}{"  " * 2}{StyleColor.reset}", end="")
    print(
        f"{StyleColor.wall}{"██"}{StyleColor.reset}", end="")
    print()
    print(flush=True)


def animate_step(maze: MazeGenerator) -> None:
    """Render a single frame of the maze generation animation.

    Args:
        maze: MazeGenerator instance containing the current maze state.
    """
    print("\033[H\033[J", end="")
    maze_render(maze, maze.pos42, "", False)
    time.sleep(0.05)
