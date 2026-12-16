import pytest

from name_sorter.person_name import InvalidNameError, PersonName


def test_full_name_puts_given_names_before_last_name():
    name = PersonName(given_names=("Hunter", "Uriah", "Mathew"), last_name="Clarke")

    assert name.full_name == "Hunter Uriah Mathew Clarke"
    assert str(name) == "Hunter Uriah Mathew Clarke"


@pytest.mark.parametrize("given_names", [("Leo",), ("Beau", "Tristan"), ("A", "B", "C")])
def test_accepts_one_to_three_given_names(given_names):
    PersonName(given_names=given_names, last_name="Smith")


@pytest.mark.parametrize("given_names", [(), ("A", "B", "C", "D")])
def test_rejects_zero_or_more_than_three_given_names(given_names):
    with pytest.raises(InvalidNameError):
        PersonName(given_names=given_names, last_name="Smith")


def test_rejects_empty_last_name():
    with pytest.raises(InvalidNameError):
        PersonName(given_names=("Leo",), last_name="")
