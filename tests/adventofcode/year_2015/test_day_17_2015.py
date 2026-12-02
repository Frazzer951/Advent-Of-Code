from adventofcode.year_2015.day_17_2015 import find_combinations, find_different_ways


def test_part_one():
    assert find_combinations(["20", "15", "10", "5", "5"], 25) == 4


def test_part_two():
    assert find_different_ways(["20", "15", "10", "5", "5"], 25) == 3
