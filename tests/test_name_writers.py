import io

from name_sorter.name_writers import ConsoleNameWriter, TextFileNameWriter

from .conftest import names_from


def test_console_writer_prints_one_name_per_line():
    screen = io.StringIO()

    ConsoleNameWriter(screen).write(names_from("Marin Alvarez", "Leo Gardner"))

    assert screen.getvalue() == "Marin Alvarez\nLeo Gardner\n"


def test_file_writer_creates_the_file(tmp_path):
    file = tmp_path / "sorted-names-list.txt"

    TextFileNameWriter(file).write(names_from("Marin Alvarez", "Leo Gardner"))

    assert file.read_text(encoding="utf-8") == "Marin Alvarez\nLeo Gardner\n"


def test_file_writer_overwrites_an_existing_file(tmp_path):
    file = tmp_path / "sorted-names-list.txt"
    file.write_text("old content that must disappear\n", encoding="utf-8")

    TextFileNameWriter(file).write(names_from("Leo Gardner"))

    assert file.read_text(encoding="utf-8") == "Leo Gardner\n"
