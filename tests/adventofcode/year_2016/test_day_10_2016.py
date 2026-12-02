from adventofcode.year_2016.day_10_2016 import part_one


def test_part_one():
    assert (
        part_one(
            [
                "value 5 goes to bot 2",
                "bot 2 gives low to bot 1 and high to bot 0",
                "value 3 goes to bot 1",
                "bot 1 gives low to output 1 and high to bot 0",
                "bot 0 gives low to output 2 and high to output 0",
                "value 2 goes to bot 2",
            ],
            3,
            5,
        )
        == 0
    )
