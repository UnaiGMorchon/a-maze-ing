#!/usr/bin/env python3

"""Generate, solve and display mazes through an interactive menu."""
import sys
from typing import Any

from app.maze_animation import maze_animation
from app.maze_export import maze_save
from app.maze_render import animate_step, maze_render
from app.maze_validate import (
    MazeConfigError,
    parse_config_lines,
    validate_args,
    validate_config,
)
from app.style import StyleColor
from mazegen import MazeGenerator


def read_config(path: str) -> dict[str, Any]:
    """Read and validate the configuration file.

    Args:
        path: Path to the configuration file.

    Returns:
        Dictionary containing the validated configuration values.

    Raises:
        MazeConfigError: If the file cannot be read or the
            configuration is invalid.
    """
    try:
        with open(path, encoding="utf-8") as config_file:
            lines = config_file.readlines()
    except OSError as error:
        raise MazeConfigError(
            f"Error reading the configuration file '{path}': {error}"
        ) from error

    raw = parse_config_lines(lines)
    return validate_config(raw)


if __name__ == "__main__":
    try:
        config_path = validate_args(sys.argv)
        config = read_config(config_path)
        seed = config.get("SEED")

        maze = MazeGenerator(
            config["WIDTH"],
            config["HEIGHT"],
            config["ENTRY"],
            config["EXIT"],
            config["PERFECT"],
            seed,
        )
        maze.maze_create()
        pos42 = maze.maze_paths()
        if not pos42:
            print("42 doesn't fit, generating the maze without the pattern.")
        solve = maze.maze_solve()
        maze_save(maze, config["OUTPUT_FILE"])
        maze_render(maze, pos42, solve, False)
    except (MazeConfigError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        sys.exit(1)
    except Exception as error:
        print(f"Unexpected error: {error}", file=sys.stderr)
        sys.exit(1)

    show_solution = False
    color_index = 1
    while True:
        try:
            print("1. Re-generate a new maze")
            print("2. Show / Hide the shortest path")
            print("3. Rotate the wall colours")
            print("4. Generation animation")
            print("5. Animation solve")
            print("6. Quit")
            choice = input("choice? (1-6): ")
            if choice == "1":
                maze.maze_clean()
                maze.maze_create()
                pos42 = maze.maze_paths()
                solve = maze.maze_solve()
                maze_save(maze, config["OUTPUT_FILE"])
                maze_render(maze, pos42, solve, show_solution)
            elif choice == "2":
                show_solution = not show_solution
                maze_render(maze, pos42, solve, show_solution)
            elif choice == "3":
                if color_index == 0:
                    StyleColor.wall = StyleColor.nautilus
                    StyleColor.background = StyleColor.nautilus_back_half
                    StyleColor.number_42 = StyleColor.nautilus_dark
                    color_index += 1
                elif color_index == 1:
                    StyleColor.wall = StyleColor.magratea
                    StyleColor.background = StyleColor.magratea_back_half
                    StyleColor.number_42 = StyleColor.magratea_dark
                    color_index += 1
                elif color_index == 2:
                    StyleColor.wall = StyleColor.nostromo
                    StyleColor.background = StyleColor.nostromo_back_half
                    StyleColor.number_42 = StyleColor.nostromo_dark
                    color_index = 0
                maze_render(maze, pos42, solve, show_solution)
            elif choice == "4":
                maze.maze_clean()
                maze.maze_create()
                pos42 = maze.maze_paths(lambda: animate_step(maze))
                solve = maze.maze_solve()
                maze_save(maze, config["OUTPUT_FILE"])
                print("\033[H\033[J", end="")
                maze_render(maze, pos42, solve, show_solution)
            elif choice == "5":
                maze_animation(maze, pos42)
                show_solution = True
            elif choice == "6":
                break
        except KeyboardInterrupt:
            print("\nKeyboard interrupt", file=sys.stderr)
            sys.exit(1)
        except Exception as error:
            print(f"Unexpected error: {error}", file=sys.stderr)
            sys.exit(1)
