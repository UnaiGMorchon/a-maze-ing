#!/usr/bin/env python3

from app.maze_validate import MazeConfigError
from mazegen import MazeGenerator


def MazeSave(maze: MazeGenerator, output_file: str) -> None:
    """Guarda el laberinto y su solución en un archivo.

    El formato (un dígito hexadecimal por celda, línea en blanco,
    entrada, salida y camino) es específico de este proyecto: la clase
    ``MazeGenerator`` solo expone la estructura (``grid``) y la
    solución (``solution``); el formato del archivo de salida vive
    aquí, no en el paquete reutilizable.
    """
    try:
        with open(output_file, "w", encoding="utf-8") as file:
            for row in maze.grid:
                for i in row:
                    file.write(f"{i:X}")
                file.write("\n")
            file.write("\n")
            file.write(f"{maze.entry[0]},{maze.entry[1]}\n")
            file.write(f"{maze.exit[0]},{maze.exit[1]}\n")
            file.write(f"{maze.solution}\n")
    except OSError as error:
        raise MazeConfigError(
            f"Output file couldn't be written: "
            f"'{output_file}': {error}"
        ) from error
