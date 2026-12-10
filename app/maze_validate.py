#!/usr/bin/env python3

"""Handle maze configuration parsing and validation."""

from typing import Any

REQUIRED_KEYS = ("WIDTH", "HEIGHT", "ENTRY", "EXIT", "OUTPUT_FILE", "PERFECT")
MAX_WIDTH = 50
MAX_HEIGTH = 20


class MazeConfigError(Exception):
    """Represent invalid maze configuration or command-line arguments."""


def validate_args(argv: list[str]) -> str:
    """Validate that exactly one command-line argument is provided.

    Args:
        argv: List of command-line arguments.

    Returns:
        Path to the configuration file.

    Raises:
        MazeConfigError: If the number of arguments is incorrect.
    """
    program = argv[0] if argv else "a_maze_ing.py"

    if len(argv) != 2:
        raise MazeConfigError(
            f"Usage: python3 {program} <config.txt> "
            f"(received {len(argv) - 1} argument(s), expected 1)"
        )
    return argv[1]


def parse_config_lines(lines: list[str]) -> dict[str, str]:
    """Convert configuration lines into a dictionary of key-value pairs.
        Ignore empty lines and comments starting with '#'.

    Args:
        lines: List of lines from the configuration file.

    Returns:
        Dictionary containing uppercase keys and string values.

    Raises:
        MazeConfigError: If a line has an invalid format or
            contains an empty key or value.
    """
    raw: dict[str, str] = {}

    for number, raw_line in enumerate(lines, start=1):
        line = raw_line.split("#", 1)[0].strip()

        if line == "":
            continue

        if line.count("=") != 1:
            raise MazeConfigError(
                f"line {number} of the config is malformed: {line!r} "
                "(expected KEY=VALUE)"
            )

        key, value = (part.strip() for part in line.split("=", 1))
        if key == "" or value == "":
            raise MazeConfigError(
                f"line {number} of the config is malformed: "
                "key or value is empty"
            )
        raw[key.upper()] = value

    return raw


def validate_config(raw: dict[str, str]) -> dict[str, Any]:
    """Validate configuration values and convert them to the required types.

    Only the file format, the types and the display limits of the
    application are checked here. Whether the values describe a valid
    maze (positive size, ENTRY/EXIT inside the maze, different and
    outside the 42 pattern) is checked by MazeGenerator itself, which
    raises ValueError.

    Args:
        raw: Dictionary containing unvalidated configuration values.

    Returns:
        Dictionary containing validated and converted configuration values.

    Raises:
        MazeConfigError: If required keys are missing or
        configuration values are invalid.
    """
    missing = [key for key in REQUIRED_KEYS if key not in raw]
    if missing:
        raise MazeConfigError(
            f"missing required keys in the config: {', '.join(missing)}"
        )

    config: dict[str, Any] = {}

    config["WIDTH"] = validate_int(raw["WIDTH"], "WIDTH")
    config["HEIGHT"] = validate_int(raw["HEIGHT"], "HEIGHT")

    if raw["PERFECT"] not in ("True", "False"):
        raise MazeConfigError(
            f"PERFECT should be 'True' or 'False' "
            f"(received {raw['PERFECT']!r})"
        )
    config["PERFECT"] = raw["PERFECT"] == "True"
    width, height = config["WIDTH"], config["HEIGHT"]
    if width > MAX_WIDTH:
        raise ValueError(
            f"the width of the maze exceeds the maximum of {MAX_WIDTH} "
            f"(received {width})"
        )

    if height > MAX_HEIGTH:
        raise ValueError(
            f"the height of the maze exceeds the maximum of {MAX_HEIGTH} "
            f"(received {height})"
        )
    config["ENTRY"] = validate_coordinate(raw["ENTRY"], "ENTRY")
    config["EXIT"] = validate_coordinate(raw["EXIT"], "EXIT")

    config["OUTPUT_FILE"] = raw["OUTPUT_FILE"]

    if "SEED" in raw:
        try:
            config["SEED"] = int(raw["SEED"])
        except ValueError:
            raise MazeConfigError(
                f"SEED must be an integer (received {raw['SEED']!r})"
            )

    for key, value in raw.items():
        if key not in config:
            config[key] = value

    return config


def validate_int(value: str, key: str) -> int:
    """Convert a string to an integer.

    Args:
        value: String to convert to an integer.
        key: Configuration key used in error messages.

    Returns:
        The converted integer.

    Raises:
        MazeConfigError: If the value is not an integer.
    """
    try:
        return int(value)
    except ValueError:
        raise MazeConfigError(
            f"{key} must be an integer (received {value!r})"
        )


def validate_coordinate(value: str, key: str) -> tuple[int, int]:
    """Convert a coordinate string in x,y format into a tuple.

    Args:
        value: String containing coordinates in x,y format.
        key: Configuration key used in error messages.

    Returns:
        Tuple containing the x and y coordinates.

    Raises:
        MazeConfigError: If the coordinate format is invalid
            or the values are not integers.
    """
    parts = value.split(",")
    if len(parts) != 2:
        raise MazeConfigError(
            f"{key} should have the format x,y (received {value!r})"
        )

    try:
        x_coordinate, y_coordinate = int(parts[0]), int(parts[1])
    except ValueError:
        raise MazeConfigError(
            f"{key} must contain integers (received {value!r})"
        )
    return (x_coordinate, y_coordinate)
