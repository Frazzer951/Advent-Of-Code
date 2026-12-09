import pytest

from adventofcode.year_2026.day_02_2026 import part_one, part_two


@pytest.mark.parametrize(["line", "expected"], [("obbvb", 16), ("roygbv", 11), ("vbgyor", 30), ("vvvvvv", 35)])
def test_part_one(line, expected):
    assert expected == part_one(line)


@pytest.mark.parametrize(
    ["line", "expected"],
    [("rybryb", 32), ("vrvbvg", 33), ("groovyyoyo", 55), ("roygbvroygbvroygbv", 103)],
)
def test_part_two(line, expected):
    assert expected == part_two(line)
