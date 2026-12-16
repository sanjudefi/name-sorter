# Name Sorter

A small command-line tool that sorts a list of names by **last name**, then by
**given names**. Built for the Dye & Durham coding assessment.

```
$ name-sorter ./unsorted-names-list.txt
Marin Alvarez
Adonis Julius Archer
Beau Tristan Bentley
...
```

The sorted list is printed to the screen **and** written to
`sorted-names-list.txt` in the current working directory (the file is
overwritten every run).

## Requirements

- Python 3.10 or newer
- No runtime dependencies (standard library only). `pytest` is used for tests.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install ".[test]"              # installs the name-sorter command and pytest
```

## Run

```bash
name-sorter ./unsorted-names-list.txt
# or, without installing:
python -m name_sorter ./unsorted-names-list.txt
```

Exit code is `0` on success and `1` on a problem (missing file or a line that
is not a valid name). Error messages go to stderr and name the bad line, e.g.
`error: names.txt, line 2: a name needs 1 to 3 given names, but 0 were found`.

## Test

```bash
pytest -v
```

32 tests cover the name rules, parsing, sorting, file reading, both writers, the
app (with fakes) and the full command end to end, including a 1,000-name file.
A GitHub Actions pipeline (`.github/workflows/ci.yml`) installs the package,
runs the tests on Python 3.10–3.13 and runs the example from the brief on every
push and pull request.

## How the code is organised

```
name_sorter/
  person_name.py   PersonName value object + the 1-3 given names rule
  name_parser.py   "Hunter Uriah Mathew Clarke" -> PersonName
  sorting.py       NameSorter interface + LastNameThenGivenNamesSorter
  name_sources.py  NameSource interface + TextFileNameSource
  name_writers.py  NameWriter interface + ConsoleNameWriter, TextFileNameWriter
  app.py           NameSorterApp: read -> sort -> write (knows only interfaces)
  cli.py           Command-line entry point and composition root
tests/             One test file per module, plus end-to-end CLI tests
```

The flow is a simple pipeline: **source -> sorter -> writers**.

## Design decisions (SOLID)

- **Single responsibility** – each class does one job: parse, sort, read, or
  write. `NameSorterApp` only coordinates.
- **Open/closed** – a new output (JSON, database) or a new sort rule is a new
  class; existing classes do not change.
- **Liskov substitution** – any object that matches the `NameSource`,
  `NameSorter` or `NameWriter` interface can be dropped in. The app tests do
  exactly that with fakes.
- **Interface segregation** – each interface has a single method
  (`read_names`, `sort`, `write`).
- **Dependency inversion** – `NameSorterApp` depends on interfaces
  (`typing.Protocol`), not on files or the console. Concrete classes are chosen
  in one place: `cli.build_app` (the composition root).
- **Value object** – `PersonName` is an immutable dataclass that checks its
  own rule (1–3 given names, one last name), so an invalid name can never exist
  inside the program.
- **Validate before writing** – all names are read and checked before anything
  is written, so a bad input file never leaves a half-written output file.

## Assumptions

- One name per line. Words are separated by whitespace. The **last word is the
  last name**; the words before it are given names.
- A valid name has 1 to 3 given names. Any other line is treated as an error
  (fail fast with the line number) rather than silently skipped, because quietly
  dropping a person from a list is worse than a clear error.
- Blank lines are ignored. Windows line endings and a UTF-8 BOM are handled.
- Sorting ignores upper/lower case (`casefold`). Names are printed exactly as
  written in the input.
- Given names are compared in order (first given name, then second, ...). If one
  name's given names are the start of another's, the shorter one comes first
  (`Adam Smith` before `Adam Bob Smith`).
- Duplicate names are kept; the sort is stable.
- The brief's input shows `Vaugh Lewis` but its output shows `Vaughn Lewis`.
  I treated this as a typo; the program never changes spelling, so the sample
  file here uses `Vaughn Lewis`.

## Trade-offs

- The whole list is loaded into memory. For a thousand (or a million) names this
  is simple and fast; streaming would add complexity with no benefit here.
- Interfaces add a few small classes for a simple problem. I kept them because
  the brief asks for SOLID and code that is easy for the next engineer to extend
  and test, but each class stays short.
- Surnames with spaces (e.g. "van der Berg") can't be told apart from given
  names in plain text, so the last word is always taken as the last name.

## What I would do with more time

- Add linting/formatting and type checking (ruff, mypy) to the pipeline.
- Optional flags: `--output` path, `--skip-invalid` mode that logs and skips bad
  lines, and locale-aware sorting for accented names.
- Property-based tests (Hypothesis) for the sorting rules.
- Package and publish a Docker image or wheel for easy distribution.
