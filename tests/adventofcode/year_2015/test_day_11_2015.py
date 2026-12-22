import pytest

from adventofcode.year_2015.day_11_2015 import check_characters, check_pairs, check_sequential, is_valid, part_one


@pytest.mark.parametrize(
    ["line", "expected"],
    [("hijklmmn", False), ("abbceffg", False), ("abbcegjk", False), ("abcdffaa", True), ("ghjaabcc", True)],
)
def test_is_valid(line, expected):
    assert expected == is_valid(line)


@pytest.mark.parametrize(["line", "expected"], [("hijklmmn", True), ("abbceffg", False)])
def test_check_sequential(line, expected):
    assert expected == check_sequential(line)


def test_check_characters():
    assert not check_characters("hijklmmn")


@pytest.mark.parametrize(["line", "expected"], [("abbceffg", True), ("abbcegjk", False)])
def test_check_pairs(line, expected):
    assert expected == check_pairs(line)


@pytest.mark.parametrize(["line", "expected"], [("abcdefgh", "abcdffaa"), ("ghijklmn", "ghjaabcc")])
def test_part_one(line, expected):
    assert expected == part_one([line])
