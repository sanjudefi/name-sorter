"""Where names come from."""

from pathlib import Path
from typing import Protocol

from .name_parser import NameParser
from .person_name import InvalidNameError, PersonName


class NameSource(Protocol):
    """Anything that can supply a list of names."""

    def read_names(self) -> list[PersonName]: ...


class TextFileNameSource:
    """Reads names from a text file, one name per line. Blank lines are skipped."""

    def __init__(self, path: Path, parser: NameParser) -> None:
        self._path = path
        self._parser = parser

    def read_names(self) -> list[PersonName]:
        names: list[PersonName] = []
        # "utf-8-sig" also copes with files saved by Windows Notepad (BOM marker).
        with self._path.open(encoding="utf-8-sig") as file:
            for line_number, line in enumerate(file, start=1):
                if not line.strip():
                    continue
                try:
                    names.append(self._parser.parse(line))
                except InvalidNameError as error:
                    raise InvalidNameError(
                        f"{self._path}, line {line_number}: {error}"
                    ) from error
        return names
