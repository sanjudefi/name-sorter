"""The application: read, sort, write. It only talks to interfaces."""

from collections.abc import Sequence

from .name_sources import NameSource
from .name_writers import NameWriter
from .person_name import PersonName
from .sorting import NameSorter


class NameSorterApp:
    """Runs the three steps. Each step is handed in, so any of them can be swapped."""

    def __init__(
        self,
        source: NameSource,
        sorter: NameSorter,
        writers: Sequence[NameWriter],
    ) -> None:
        self._source = source
        self._sorter = sorter
        self._writers = writers

    def run(self) -> list[PersonName]:
        names = self._source.read_names()
        sorted_names = self._sorter.sort(names)
        for writer in self._writers:
            writer.write(sorted_names)
        return sorted_names
