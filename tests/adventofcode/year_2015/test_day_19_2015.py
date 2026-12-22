import pytest

from adventofcode.year_2015.day_19_2015 import numReplacements, part_two, replace


@pytest.mark.parametrize(
    ["replacements", "molecule", "expected"],
    [({"H": ["HO", "OH"], "O": ["HH"]}, "HOH", 4), ({"H": ["HO", "OH"], "O": ["HH"]}, "HOHOHO", 7)],
)
def test_part_one(replacements, molecule, expected):
    assert expected == numReplacements(replacements, molecule)


def test_replace():
    assert replace("H2O", 0, 1, "OO") == "OO2O"


@pytest.mark.parametrize(["molecule", "expected"], [("HOH", 3), ("HOHOHO", 6)])
def test_part_two(molecule, expected):
    assert expected == part_two(["e => H", "e => O", "H => HO", "H => OH", "O => HH", "", molecule])
