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
        # Abrir el archivo en modo escritura.
        with open(output_file, "w", encoding="utf-8") as file:
            # Guardar cada fila del laberinto en hexadecimal.
            for row in maze.grid:
                for i in row:
                    file.write(f"{i:X}")  # :X convierte en hexadecimal
                file.write("\n")
            # Separar la matriz de las coordenadas.
            file.write("\n")
            # Guardar la entrada y la salida.
            file.write(f"{maze.entry[0]},{maze.entry[1]}\n")
            file.write(f"{maze.exit[0]},{maze.exit[1]}\n")
            # Guardar los movimientos de la solución.
            file.write(f"{maze.solution}\n")
    except OSError as error:
        raise MazeConfigError(
            f"no se puede escribir el archivo de salida "
            f"'{output_file}': {error}"
        ) from error
