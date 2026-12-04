#!/usr/bin/env python3

from typing import Any
from mazegen.pattern42 import pattern42

REQUIRED_KEYS = ("WIDTH", "HEIGHT", "ENTRY", "EXIT", "OUTPUT_FILE", "PERFECT")
MAX_WIDTH = 50


class MazeConfigError(Exception):
    """Configuration or argument error: displayed without a traceback."""


def ValidateArgs(argv: list[str]) -> str:
    """Comprobar que se ha recibido exactamente un argumento (el config)."""
    program = argv[0] if argv else "a_maze_ing.py"

    if len(argv) != 2:
        raise MazeConfigError(
            f"Usage: python3 {program} <config.txt> "
            f"(received {len(argv) - 1} argument(s), expected 1)"
        )
    return argv[1]


def ParseConfigLines(lines: list[str]) -> dict[str, str]:
    """Convertir las líneas del archivo en un diccionario KEY -> VALUE.

    Acepta comentarios al final de línea (todo lo que vaya tras un '#'
    se ignora).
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


def ValidateConfig(raw: dict[str, str]) -> dict[str, Any]:
    """Validar los valores y convertirlos a los tipos usados por el resto."""
    missing = [key for key in REQUIRED_KEYS if key not in raw]
    if missing:
        raise MazeConfigError(
            f"missing required keys in the config: {', '.join(missing)}"
        )

    config: dict[str, Any] = {}

    config["WIDTH"] = _ValidatePositiveInt(raw["WIDTH"], "WIDTH")
    config["HEIGHT"] = _ValidatePositiveInt(raw["HEIGHT"], "HEIGHT")

    if raw["PERFECT"] not in ("True", "False"):
        raise MazeConfigError(
            f"PERFECT should be 'True' or 'False' "
            f"(received {raw['PERFECT']!r})"
        )
    config["PERFECT"] = raw["PERFECT"] == "True"

    width, height = config["WIDTH"], config["HEIGHT"]
    if width * height < 2:
        raise MazeConfigError(
            "the maze is too small to have distinct "
            "ENTRY and EXIT"
        )

    if width > MAX_WIDTH:
        raise MazeConfigError(
            f"the width of the maze exceeds the maximum of {MAX_WIDTH} "
            f"(received {width})"
        )

    config["ENTRY"] = _ValidateCoordinate(raw["ENTRY"], "ENTRY", width, height)
    config["EXIT"] = _ValidateCoordinate(raw["EXIT"], "EXIT", width, height)

    if config["ENTRY"] == config["EXIT"]:
        raise MazeConfigError("ENTRY & EXIT cannot be the same cell")

    positions_42 = pattern42(config)
    entry = config["ENTRY"]
    exit = config["EXIT"]
    if (entry[1], entry[0]) in positions_42 or (exit[1], exit[0]) in positions_42:
        raise MazeConfigError(
            "ENTRY or EXIT cannot be in the positions of the 42"
        )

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


def _ValidatePositiveInt(value: str, key: str) -> int:
    """Convertir value a int y comprobar que sea estrictamente positivo."""
    try:
        parsed = int(value)
    except ValueError:
        raise MazeConfigError(
            f"{key} must be an integer (received {value!r})"
        )

    if parsed <= 0:
        raise MazeConfigError(f"{key} must be positive (received {parsed})")
    return parsed


def _ValidateCoordinate(
    value: str, key: str, width: int, height: int
) -> tuple[int, int]:
    """Convertir 'x,y' a tupla de enteros y comprobar que esté en el mapa."""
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

    if not (0 <= x_coordinate < width) or not (0 <= y_coordinate < height):
        raise MazeConfigError(
            f"{key}={x_coordinate},{y_coordinate} is outside the "
            f"maze ({width}x{height})"
        )
    return (x_coordinate, y_coordinate)
