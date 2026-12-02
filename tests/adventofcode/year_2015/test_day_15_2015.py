from adventofcode.year_2015.day_15_2015 import part_one, part_two


def test_part_one():
    assert (
        part_one(
            [
                "Butterscotch: capacity -1, durability -2, flavor 6, texture 3, calories 8",
                "Cinnamon: capacity 2, durability 3, flavor -2, texture -1, calories 3",
            ]
        )
        == 62842880
    )


def test_part_two():
    assert (
        part_two(
            [
                "Butterscotch: capacity -1, durability -2, flavor 6, texture 3, calories 8",
                "Cinnamon: capacity 2, durability 3, flavor -2, texture -1, calories 3",
            ]
        )
        == 57600000
    )
