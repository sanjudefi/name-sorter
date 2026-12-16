import pytest

from name_sorter.name_parser import NameParser
from name_sorter.person_name import InvalidNameError


def test_last_word_is_last_name_and_the_rest_are_given_names():
    name = NameParser().parse("Adonis Julius Archer")

    assert name.given_names == ("Adonis", "Julius")
    assert name.last_name == "Archer"


def test_ignores_extra_spaces_and_line_endings():
    name = NameParser().parse("  Marin    Alvarez \n")

    assert name.given_names == ("Marin",)
    assert name.last_name == "Alvarez"


@pytest.mark.parametrize("text", ["", "   ", "Madonna", "One Two Three Four Five"])
def test_rejects_lines_that_break_the_name_rules(text):
    with pytest.raises(InvalidNameError):
        NameParser().parse(text)
