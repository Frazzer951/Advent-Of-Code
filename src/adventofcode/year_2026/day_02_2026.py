from adventofcode.util.helpers import solution_timer
from adventofcode.util.input_helpers import get_input_for_day

WP = "roygbv"


def get_distance(cur_pos: int, target_pos: int) -> int:
    if target_pos > cur_pos:
        return target_pos - cur_pos
    elif target_pos < cur_pos:
        return 6 - cur_pos + target_pos
    else:
        return 6


@solution_timer(2026, 2, 1)
def part_one(input_data: str):
    distance = 0
    cur_pos = 0

    for target in input_data:
        target_pos = WP.index(target)

        distance += get_distance(cur_pos, target_pos)

        cur_pos = target_pos

    return distance


@solution_timer(2026, 2, 2)
def part_two(input_data: list[str]):
    distance = 0
    cur_pos = 0
    last_pos = 0

    target_counts = dict.fromkeys(WP, 0)

    for target in input_data:
        target_counts[target] += 1

    while sum(target_counts.values()) > 0:
        target = WP[cur_pos]
        if target_counts[target] > 0:
            target_counts[target] -= 1
            if cur_pos == last_pos:
                distance += 6
            else:
                distance += get_distance(last_pos, cur_pos)
                last_pos = cur_pos
        else:
            cur_pos = (cur_pos - 1) % 6

    return distance


if __name__ == "__main__":
    data = get_input_for_day(2026, 2)[0]
    part_one(data)
    part_two(data)
