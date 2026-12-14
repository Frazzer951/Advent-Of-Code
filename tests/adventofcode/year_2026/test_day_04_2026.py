import pytest

from adventofcode.year_2026.day_04_2026 import part_one, part_two


@pytest.mark.parametrize(
    ["line", "expected"],
    [
        (["rgbrgbrgbr"], 3),
        (["?rv"], 2),
        (["o??v???y"], 5),
        (["??bg?v??"], 4),
        (["??b?????"], 1),
        (["???"], 1),
        (["rgbrgbrgbr", "?rv", "o??v???y", "??bg?v??", "??b?????", "???"], 16),
    ],
)
def test_part_one(line, expected):
    assert expected == part_one(line)


@pytest.mark.parametrize(["line", "expected"], [("", "")])
def test_part_two(line, expected):
    assert expected == part_two(line)
