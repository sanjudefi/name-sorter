"""The app is tested with simple fakes, so no files or screen are involved."""

from name_sorter.app import NameSorterApp
from name_sorter.sorting import LastNameThenGivenNamesSorter

from .conftest import full_names, names_from


class FakeSource:
    def __init__(self, *names: str) -> None:
        self._names = names_from(*names)

    def read_names(self):
        return self._names


class RecordingWriter:
    def __init__(self) -> None:
        self.written = None

    def write(self, names):
        self.written = full_names(list(names))


def test_reads_sorts_and_sends_the_result_to_every_writer():
    screen, file = RecordingWriter(), RecordingWriter()
    app = NameSorterApp(
        source=FakeSource("Janet Parsons", "Marin Alvarez"),
        sorter=LastNameThenGivenNamesSorter(),
        writers=[screen, file],
    )

    result = app.run()

    assert full_names(result) == ["Marin Alvarez", "Janet Parsons"]
    assert screen.written == ["Marin Alvarez", "Janet Parsons"]
    assert file.written == ["Marin Alvarez", "Janet Parsons"]
