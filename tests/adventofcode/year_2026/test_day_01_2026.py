import pytest

from adventofcode.year_2026.day_01_2026 import part_one, part_two


@pytest.mark.parametrize(
    ["line", "expected"],
    [
        (
            [
                "57",
                "57",
                "55",
                "57",
                "76",
                "78",
                "57",
                "45",
                "43",
                "78",
                "43",
                "76",
                "43",
                "78",
                "57",
                "45",
                "57",
                "76",
                "43",
                "43",
                "76",
            ],
            186276,
        )
    ],
)
def test_part_one(line, expected):
    assert expected == part_one(line)


@pytest.mark.parametrize(
    ["line", "expected"],
    [
        (
            [
                "57",
                "57",
                "55",
                "57",
                "76",
                "78",
                "57",
                "45",
                "43",
                "78",
                "43",
                "76",
                "43",
                "78",
                "57",
                "45",
                "57",
                "76",
                "43",
                "43",
                "76",
            ],
            193050,
        )
    ],
)
def test_part_two(line, expected):
    assert expected == part_two(line)
