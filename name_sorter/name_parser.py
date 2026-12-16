"""Turns one line of text into a PersonName."""

from .person_name import InvalidNameError, PersonName


class NameParser:
    """Splits a line like "Hunter Uriah Mathew Clarke" into its parts.

    The last word is the last name; every word before it is a given name.
    """

    def parse(self, text: str) -> PersonName:
        words = text.split()
        if not words:
            raise InvalidNameError("the name is empty")
        *given_names, last_name = words
        return PersonName(given_names=tuple(given_names), last_name=last_name)
