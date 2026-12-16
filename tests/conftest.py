"""Shared test helpers."""

from name_sorter.name_parser import NameParser
from name_sorter.person_name import PersonName


def names_from(*full_names: str) -> list[PersonName]:
    """Build PersonName objects from plain strings, to keep tests short."""
    parser = NameParser()
    return [parser.parse(full_name) for full_name in full_names]


def full_names(names: list[PersonName]) -> list[str]:
    return [name.full_name for name in names]
