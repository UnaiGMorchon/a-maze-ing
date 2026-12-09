#!/usr/bin/env python3

"""Provide terminal animation for the maze solution."""
import time
from app.maze_render import maze_render
from mazegen import MazeGenerator


def maze_animation(maze: MazeGenerator, pos42: list[tuple[int, int]]) -> None:
    """Progressively animate the maze solution in the terminal.

    Args:
        maze: MazeGenerator instance containing the maze and its solution.
        pos42: Coordinates of the cells forming the 42 pattern.
    """
    solution = maze.solution or ""
    for i in range(len(solution)):
        print("\033[H\033[J", end="")
        maze_render(maze, pos42, solution[:i + 1], True)
        time.sleep(0.05)
