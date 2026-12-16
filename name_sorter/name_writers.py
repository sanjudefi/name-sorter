"""Where sorted names go."""

import sys
from collections.abc import Sequence
from pathlib import Path
from typing import Protocol, TextIO

from .person_name import PersonName


class NameWriter(Protocol):
    """Anything that can output a list of names."""

    def write(self, names: Sequence[PersonName]) -> None: ...


class ConsoleNameWriter:
    """Prints names to the screen, one per line."""

    def __init__(self, stream: TextIO | None = None) -> None:
        # Tests pass in a StringIO; normal runs use the real screen (stdout).
        self._stream = stream if stream is not None else sys.stdout

    def write(self, names: Sequence[PersonName]) -> None:
        for name in names:
            print(name.full_name, file=self._stream)


class TextFileNameWriter:
    """Writes names to a text file, one per line. An existing file is overwritten."""

    def __init__(self, path: Path) -> None:
        self._path = path

    def write(self, names: Sequence[PersonName]) -> None:
        text = "".join(f"{name.full_name}\n" for name in names)
        self._path.write_text(text, encoding="utf-8", newline="\n")
