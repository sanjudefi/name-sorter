"""Sorting rules for names."""

from collections.abc import Iterable
from typing import Protocol

from .person_name import PersonName


class NameSorter(Protocol):
    """Anything that can put a list of names in order."""

    def sort(self, names: Iterable[PersonName]) -> list[PersonName]: ...


class LastNameThenGivenNamesSorter:
    """Orders names by last name first, then by the given names in order.

    The comparison ignores upper/lower case, so "de Souza" sits next to "De Souza".
    """

    def sort(self, names: Iterable[PersonName]) -> list[PersonName]:
        # sorted() returns a new list, so the caller's list is never changed.
        return sorted(names, key=self._sort_key)

    @staticmethod
    def _sort_key(name: PersonName) -> tuple[str, tuple[str, ...]]:
        given_names = tuple(given.casefold() for given in name.given_names)
        return (name.last_name.casefold(), given_names)
