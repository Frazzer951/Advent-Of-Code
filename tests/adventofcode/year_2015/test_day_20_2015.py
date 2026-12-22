import pytest

from adventofcode.year_2015.day_20_2015 import firstHouseOverNum


@pytest.mark.parametrize(["presents", "expected"], [(10, 1), (30, 2), (40, 3), (70, 4), (120, 6), (150, 8)])
def test_part_one(presents, expected):
    assert expected == firstHouseOverNum(presents)
