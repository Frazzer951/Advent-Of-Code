from adventofcode.util.exceptions import SolutionNotFoundException
from adventofcode.util.helpers import solution_timer
from adventofcode.util.input_helpers import get_input_for_day


@solution_timer(2026, 2, 1)
def part_one(input_data: list[str]):
    answer = ""

    if not answer:  # ty: ignore[redundant-condition]
        raise SolutionNotFoundException(2026, 2, 1)

    return answer


@solution_timer(2026, 2, 2)
def part_two(input_data: list[str]):
    answer = ""

    if not answer:  # ty: ignore[redundant-condition]
        raise SolutionNotFoundException(2026, 2, 2)

    return answer


if __name__ == "__main__":
    data = get_input_for_day(2026, 2)
    part_one(data)
    part_two(data)
