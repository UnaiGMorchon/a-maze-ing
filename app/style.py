#!/usr/bin/env python3

"""Define the colors used to display the maze in the terminal."""


class StyleColor():
    """Store ANSI color codes and maze display settings.

    Attributes:
        wall: color of the maze walls
        background: Background color of the maze.
        number_42: Color of the 42 pattern.
        start: Color assigned to the entry cell.
        end: Color assigned to the exit cell.
        solve: Color of the solution path.
        reset: ANSI code to reset terminal formatting.
    """
    nautilus: str = "\033[38;2;0;186;188m"
    magratea: str = "\033[38;2;227;170;64m"
    nostromo: str = "\033[38;2;158;40;226m"
    green: str = "\033[32m"
    red: str = "\033[31m"
    black: str = "\033[30m"
    white: str = "\033[37m"

    nautilus_back: str = "\033[48;2;0;186;188m"
    magratea_back: str = "\033[48;2;227;170;64m"
    nostromo_back: str = "\033[48;2;158;40;226m"

    nautilus_back_half: str = "\033[48;2;179;234;235m"
    magratea_back_half: str = "\033[48;2;247;230;198m"
    nostromo_back_half: str = "\033[48;2;226;191;246m"

    coral: str = "\033[38;2;242;107;94m"
    fuchsia: str = "\033[38;2;232;62;140m"
    navy_blue: str = "\033[38;2;23;63;115m"

    nautilus_dark: str = "\033[38;2;0;102;106m"
    nostromo_dark: str = "\033[38;2;101;18;155m"
    magratea_dark: str = "\033[38;2;152;96;0m"

    green_back: str = "\033[42m"
    red_back: str = "\033[41m"
    black_back: str = "\033[40m"
    white_back: str = "\033[47m"

    reset: str = "\033[0m"

    wall: str = nautilus
    background: str = nautilus_back_half
    number_42: str = nautilus_dark
    start: str = green
    end: str = red
    solve: str = coral
