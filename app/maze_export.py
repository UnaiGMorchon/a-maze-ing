#!/usr/bin/env python3

"""Save the maze and its solution to a file."""
from app.maze_validate import MazeConfigError
from mazegen import MazeGenerator


def maze_save(maze: MazeGenerator, output_file: str) -> None:
    """Save the maze and its solution to a file.

    The output contains one hexadecimal digit per cell,
    followed by a blank line, the entry, the exit and
    the solution path.

    This output format is specific to the application
    and is kept separate from the reusable maze generator.

    Args:
        maze: MazeGenerator instance containing the maze
            and its solution.
        output_file: Path to the output file.

    Raises:
        MazeConfigError: If the output file cannot be written.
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
