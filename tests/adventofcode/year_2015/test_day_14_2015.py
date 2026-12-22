import pytest

from adventofcode.year_2015.day_14_2015 import get_distance, get_distances, part_one, part_two

REINDEER = [
    "Comet can fly 14 km/s for 10 seconds, but then must rest for 127 seconds.",
    "Dancer can fly 16 km/s for 11 seconds, but then must rest for 162 seconds.",
]

DISTANCES = [
    (14, 10, 127, 1, 14),
    (16, 11, 162, 1, 16),
    (14, 10, 127, 10, 140),
    (16, 11, 162, 10, 160),
    (14, 10, 127, 11, 140),
    (16, 11, 162, 11, 176),
    (14, 10, 127, 1000, 1120),
    (16, 11, 162, 1000, 1056),
]


@pytest.mark.parametrize(["speed", "time", "rest", "seconds", "expected"], DISTANCES)
def test_get_distance(speed, time, rest, seconds, expected):
    assert expected == get_distance(speed, time, rest, seconds)


@pytest.mark.parametrize(["speed", "time", "rest", "seconds", "expected"], DISTANCES)
def test_get_distances(speed, time, rest, seconds, expected):
    assert expected == get_distances(speed, time, rest, seconds)[-1]


def test_part_one():
    assert part_one(REINDEER, seconds=1000) == 1120


@pytest.mark.parametrize(["seconds", "expected"], [(1, 1), (140, 139), (1000, 689)])
def test_part_two(seconds, expected):
    assert expected == part_two(REINDEER, seconds=seconds)
