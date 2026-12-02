from itertools import groupby

from adventofcode.util.exceptions import SolutionNotFoundException
from adventofcode.util.helpers import solution_timer
from adventofcode.util.input_helpers import get_input_for_day


def lookAndSay(number):
    return "".join([str(len(list(g))) + k for k, g in groupby(number)])


@solution_timer(2015, 10, 1)
def part_one(input_data: list[str]):
    value = input_data[0]

    for _i in range(40):
        value = lookAndSay(value)

    answer = len(value)

    if not answer:
        raise SolutionNotFoundException(2015, 10, 1)

    return answer


@solution_timer(2015, 10, 2)
def part_two(input_data: list[str], times=40):
    value = input_data[0]

    for _i in range(50):
        value = lookAndSay(value)

    answer = len(value)

    if not answer:
        raise SolutionNotFoundException(2015, 10, 2)

    return answer


if __name__ == "__main__":
    data = get_input_for_day(2015, 10)
    part_one(data)
    part_two(data)
