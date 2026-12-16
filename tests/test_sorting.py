from name_sorter.sorting import LastNameThenGivenNamesSorter

from .conftest import full_names, names_from


def sort(*names: str) -> list[str]:
    return full_names(LastNameThenGivenNamesSorter().sort(names_from(*names)))


def test_sorts_by_last_name_first():
    assert sort("Janet Parsons", "Marin Alvarez", "Leo Gardner") == [
        "Marin Alvarez",
        "Leo Gardner",
        "Janet Parsons",
    ]


def test_same_last_name_is_sorted_by_given_names():
    assert sort("Zoe Smith", "Adam Smith", "Adam Bob Smith") == [
        "Adam Smith",
        "Adam Bob Smith",
        "Zoe Smith",
    ]


def test_compares_second_given_name_when_first_ones_match():
    assert sort("Anna Zed Lee", "Anna Bea Lee") == ["Anna Bea Lee", "Anna Zed Lee"]


def test_ignores_upper_and_lower_case():
    assert sort("amy smith", "Bob Smith", "Carl adams") == [
        "Carl adams",
        "amy smith",
        "Bob Smith",
    ]


def test_does_not_change_the_input_list():
    names = names_from("Janet Parsons", "Marin Alvarez")

    LastNameThenGivenNamesSorter().sort(names)

    assert full_names(names) == ["Janet Parsons", "Marin Alvarez"]


def test_empty_list_gives_empty_list():
    assert LastNameThenGivenNamesSorter().sort([]) == []


def test_example_from_the_brief():
    unsorted = [
        "Janet Parsons", "Vaughn Lewis", "Adonis Julius Archer", "Shelby Nathan Yoder",
        "Marin Alvarez", "London Lindsey", "Beau Tristan Bentley", "Leo Gardner",
        "Hunter Uriah Mathew Clarke", "Mikayla Lopez", "Frankie Conner Ritter",
    ]

    assert sort(*unsorted) == [
        "Marin Alvarez", "Adonis Julius Archer", "Beau Tristan Bentley",
        "Hunter Uriah Mathew Clarke", "Leo Gardner", "Vaughn Lewis", "London Lindsey",
        "Mikayla Lopez", "Janet Parsons", "Frankie Conner Ritter", "Shelby Nathan Yoder",
    ]
