#!/usr/bin/env python3

import time

from app.maze_render import MazeRender
from mazegen import MazeGenerator


def MazeAnimation(maze: MazeGenerator, pos42: list[tuple[int, int]]) -> None:
    """Anima progresivamente la solución del laberinto en la terminal."""
    solution = maze.solution or ""
    for i in range(len(solution)):
        print("\033[H\033[J", end="")  # limppiar la terminal
        MazeRender(maze, pos42, solution[:i + 1], True)
        time.sleep(0.05)
