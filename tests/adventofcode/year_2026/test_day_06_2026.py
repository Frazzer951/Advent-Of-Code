import pytest

from adventofcode.year_2026.day_06_2026 import part_one, part_two


@pytest.mark.parametrize(["line", "expected"], [(["7-8", "6-9,8", "1-4,6", "5-7,6,2", "9-2,4", "3-1", "8-3"], "6")])
def test_part_one(line, expected):
    assert expected == part_one(line)


@pytest.mark.parametrize(
    ["line", "coords", "target", "expected"],
    [
        (
            ["7-8", "6-9,8", "1-4,6", "5-7,6,2", "9-2,4", "3-1", "8-3"],
            {"1": (11, 20), "2": (10, 22), "3": (12, 20)},
            "7",
            (12, 22),
        ),
        (
            ["7-8", "6-9,8", "1-4,6", "5-7,6,2", "9-2,4", "3-1", "8-3"],
            {"1": (11, 20), "2": (10, 22), "3": (12, 20)},
            "6",
            (11, 21),
        ),
    ],
)
def test_part_two(line, coords, target, expected):
    assert expected == part_two(line, set_coords=coords, target=target)
