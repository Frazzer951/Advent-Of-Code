from adventofcode.util.exceptions import SolutionNotFoundException
from adventofcode.util.helpers import solution_timer
from adventofcode.util.input_helpers import get_input_for_day

WP = "roygbv"


@solution_timer(2026, 2, 1)
def part_one(input_data: str):
    distance = 0
    cur_pos = 0

    for target in input_data:
        target_pos = WP.index(target)

        if target_pos > cur_pos:
            distance += target_pos - cur_pos
        elif target_pos < cur_pos:
            distance += 6 - cur_pos + target_pos
        else:
            distance += 6

        cur_pos = target_pos

    return distance


@solution_timer(2026, 2, 2)
def part_two(input_data: list[str]):
    answer = ""

    if not answer:  # ty: ignore[redundant-condition]
        raise SolutionNotFoundException(2026, 2, 2)

    return answer


if __name__ == "__main__":
    data = get_input_for_day(2026, 2)
    part_one(data[0])
    # part_two(data)
