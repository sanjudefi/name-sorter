import pytest

from name_sorter.name_parser import NameParser
from name_sorter.name_sources import TextFileNameSource
from name_sorter.person_name import InvalidNameError

from .conftest import full_names


def test_reads_one_name_per_line_and_skips_blank_lines(tmp_path):
    file = tmp_path / "names.txt"
    file.write_text("Janet Parsons\n\n   \nLeo Gardner\n", encoding="utf-8")

    names = TextFileNameSource(file, NameParser()).read_names()

    assert full_names(names) == ["Janet Parsons", "Leo Gardner"]


def test_handles_windows_line_endings_and_bom(tmp_path):
    file = tmp_path / "names.txt"
    file.write_bytes("\ufeffJanet Parsons\r\nLeo Gardner\r\n".encode("utf-8"))

    names = TextFileNameSource(file, NameParser()).read_names()

    assert full_names(names) == ["Janet Parsons", "Leo Gardner"]


def test_bad_line_error_says_which_line(tmp_path):
    file = tmp_path / "names.txt"
    file.write_text("Janet Parsons\nMadonna\n", encoding="utf-8")

    with pytest.raises(InvalidNameError, match="line 2"):
        TextFileNameSource(file, NameParser()).read_names()


def test_missing_file_raises_file_not_found(tmp_path):
    with pytest.raises(FileNotFoundError):
        TextFileNameSource(tmp_path / "missing.txt", NameParser()).read_names()
