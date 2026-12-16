"""The PersonName value object: one person's name, split into its parts."""

from dataclasses import dataclass

MIN_GIVEN_NAMES = 1
MAX_GIVEN_NAMES = 3


class InvalidNameError(ValueError):
    """Raised when a name does not follow the rules of the brief."""


@dataclass(frozen=True)
class PersonName:
    """A person's name: one to three given names followed by one last name.

    The object is immutable (frozen), so once it is built it is always valid.
    """

    given_names: tuple[str, ...]
    last_name: str

    def __post_init__(self) -> None:
        given_count = len(self.given_names)
        if not MIN_GIVEN_NAMES <= given_count <= MAX_GIVEN_NAMES:
            raise InvalidNameError(
                f"a name needs {MIN_GIVEN_NAMES} to {MAX_GIVEN_NAMES} given names, "
                f"but {given_count} were found"
            )
        if not self.last_name:
            raise InvalidNameError("a name needs a last name")

    @property
    def full_name(self) -> str:
        """The name as a person would write it: given names, then last name."""
        return " ".join((*self.given_names, self.last_name))

    def __str__(self) -> str:
        return self.full_name
