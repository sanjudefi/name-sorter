"""Command-line entry point: name-sorter ./unsorted-names-list.txt"""

import argparse
import sys
from collections.abc import Sequence
from pathlib import Path

from .app import NameSorterApp
from .name_parser import NameParser
from .name_sources import TextFileNameSource
from .name_writers import ConsoleNameWriter, TextFileNameWriter
from .person_name import InvalidNameError
from .sorting import LastNameThenGivenNamesSorter

OUTPUT_FILE_NAME = "sorted-names-list.txt"

EXIT_OK = 0
EXIT_ERROR = 1


def build_app(input_path: Path, output_path: Path) -> NameSorterApp:
    """Composition root: the one place that picks the concrete classes."""
    return NameSorterApp(
        source=TextFileNameSource(input_path, NameParser()),
        sorter=LastNameThenGivenNamesSorter(),
        writers=[ConsoleNameWriter(), TextFileNameWriter(output_path)],
    )


def main(argv: Sequence[str] | None = None) -> int:
    arg_parser = argparse.ArgumentParser(
        prog="name-sorter",
        description="Sort names by last name, then by given names.",
    )
    arg_parser.add_argument("input_file", type=Path, help="text file with one name per line")
    args = arg_parser.parse_args(argv)

    output_path = Path.cwd() / OUTPUT_FILE_NAME
    try:
        build_app(args.input_file, output_path).run()
    except FileNotFoundError:
        print(f"error: file not found: {args.input_file}", file=sys.stderr)
        return EXIT_ERROR
    except InvalidNameError as error:
        print(f"error: {error}", file=sys.stderr)
        return EXIT_ERROR
    return EXIT_OK
