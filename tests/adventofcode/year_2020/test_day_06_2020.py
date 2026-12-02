from adventofcode.year_2020.day_06_2020 import part_one, part_two


def test_part_one():
    assert (
        part_one(
            [
                "abc",
                "",
                "a",
                "b",
                "c",
                "",
                "ab",
                "ac",
                "",
                "a",
                "a",
                "a",
                "a",
                "",
                "b",
            ]
        )
        == 11
    )


def test_part_two():
    assert (
        part_two(
            [
                "abc",
                "",
                "a",
                "b",
                "c",
                "",
                "ab",
                "ac",
                "",
                "a",
                "a",
                "a",
                "a",
                "",
                "b",
            ]
        )
        == 6
    )
