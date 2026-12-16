"""End-to-end tests: run the real command against real files."""

import random

from name_sorter.cli import OUTPUT_FILE_NAME, main

UNSORTED = """Janet Parsons
Vaughn Lewis
Adonis Julius Archer
Shelby Nathan Yoder
Marin Alvarez
London Lindsey
Beau Tristan Bentley
Leo Gardner
Hunter Uriah Mathew Clarke
Mikayla Lopez
Frankie Conner Ritter
"""

SORTED = """Marin Alvarez
Adonis Julius Archer
Beau Tristan Bentley
Hunter Uriah Mathew Clarke
Leo Gardner
Vaughn Lewis
London Lindsey
Mikayla Lopez
Janet Parsons
Frankie Conner Ritter
Shelby Nathan Yoder
"""


def test_prints_sorted_names_and_writes_the_output_file(tmp_path, monkeypatch, capsys):
    input_file = tmp_path / "unsorted-names-list.txt"
    input_file.write_text(UNSORTED, encoding="utf-8")
    monkeypatch.chdir(tmp_path)

    exit_code = main([str(input_file)])

    assert exit_code == 0
    assert capsys.readouterr().out == SORTED
    assert (tmp_path / OUTPUT_FILE_NAME).read_text(encoding="utf-8") == SORTED


def test_missing_input_file_gives_a_clear_error(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)

    exit_code = main([str(tmp_path / "missing.txt")])

    assert exit_code == 1
    assert "file not found" in capsys.readouterr().err
    assert not (tmp_path / OUTPUT_FILE_NAME).exists()


def test_invalid_name_gives_a_clear_error_and_no_output_file(tmp_path, monkeypatch, capsys):
    input_file = tmp_path / "names.txt"
    input_file.write_text("Janet Parsons\nMadonna\n", encoding="utf-8")
    monkeypatch.chdir(tmp_path)

    exit_code = main([str(input_file)])

    assert exit_code == 1
    assert "line 2" in capsys.readouterr().err
    assert not (tmp_path / OUTPUT_FILE_NAME).exists()


def test_a_thousand_names_come_out_in_order(tmp_path, monkeypatch, capsys):
    rng = random.Random(42)  # fixed seed: the test gives the same result every run
    given_pool = ["Ava", "Ben", "Cara", "Dev", "Eli", "Faye", "Gus", "Hana", "Ivan", "Jo"]
    last_pool = ["Smith", "Lee", "Patel", "Nguyen", "Brown", "Singh", "Garcia", "Khan"]
    lines = [
        " ".join(rng.sample(given_pool, rng.randint(1, 3)) + [rng.choice(last_pool)])
        for _ in range(1000)
    ]
    input_file = tmp_path / "names.txt"
    input_file.write_text("\n".join(lines), encoding="utf-8")
    monkeypatch.chdir(tmp_path)

    assert main([str(input_file)]) == 0

    output = (tmp_path / OUTPUT_FILE_NAME).read_text(encoding="utf-8").splitlines()
    keys = [(name.split()[-1].casefold(), [g.casefold() for g in name.split()[:-1]]) for name in output]
    assert len(output) == 1000
    assert keys == sorted(keys)
    assert sorted(output) == sorted(lines)  # nothing lost, nothing added
