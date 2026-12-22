from adventofcode.year_2015.day_13_2015 import Person, get_happiness, part_one


def test_part_one():
    assert (
        part_one(
            [
                "Alice would gain 54 happiness units by sitting next to Bob.",
                "Alice would lose 79 happiness units by sitting next to Carol.",
                "Alice would lose 2 happiness units by sitting next to David.",
                "Bob would gain 83 happiness units by sitting next to Alice.",
                "Bob would lose 7 happiness units by sitting next to Carol.",
                "Bob would lose 63 happiness units by sitting next to David.",
                "Carol would lose 62 happiness units by sitting next to Alice.",
                "Carol would gain 60 happiness units by sitting next to Bob.",
                "Carol would gain 55 happiness units by sitting next to David.",
                "David would gain 46 happiness units by sitting next to Alice.",
                "David would lose 7 happiness units by sitting next to Bob.",
                "David would gain 41 happiness units by sitting next to Carol.",
            ]
        )
        == 330
    )


def test_get_happiness():
    alice = Person("Alice")
    alice.add_relation("David", -2)
    david = Person("David")
    david.add_relation("Alice", 46)
    assert get_happiness(alice, david) == 44
