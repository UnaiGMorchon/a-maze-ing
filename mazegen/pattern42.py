#!/usr/bin/env python3

"""Define and position the 42 pattern within the maze."""
from typing import Any


def pattern42(config: dict[str, Any]) -> list[tuple[int, int]]:
    """Calculate the coordinates of the centered 42 pattern.

    Args:
        config: Configuration dictionary containing the maze
            width and height.

    Returns:
        List of (row, column) coordinates forming the 42 pattern.
        An empty list if the maze is too small to contain the pattern.
    """
    width = config["WIDTH"]
    height = config["HEIGHT"]

    maze_number_42: list[list[int]] = []
    positions_42: list[tuple[int, int]] = []

    maze_number_42.append([1, 0, 0, 0, 1, 1, 1])
    maze_number_42.append([1, 0, 0, 0, 0, 0, 1])
    maze_number_42.append([1, 1, 1, 0, 1, 1, 1])
    maze_number_42.append([0, 0, 1, 0, 1, 0, 0])
    maze_number_42.append([0, 0, 1, 0, 1, 1, 1])

    start_row = (height - len(maze_number_42)) // 2
    start_column = (width - len(maze_number_42[0])) // 2

    if height < len(maze_number_42) + 1 or width < 9:
        print("42 doesn't fit, generating the maze without the pattern.")
    else:
        for row1 in range(len(maze_number_42)):
            for column1 in range(len(maze_number_42[0])):
                if maze_number_42[row1][column1] == 1:
                    positions_42.append((start_row + row1,
                                         start_column + column1))
    return positions_42
