from collections import defaultdict

from adventofcode.util.helpers import solution_timer
from adventofcode.util.input_helpers import get_input_for_day


@solution_timer(2026, 1, 1)
def part_one(input_data: list[str]):
    id_counts = defaultdict(int)

    for id in input_data:
        id_counts[int(id)] += 1

    top_three_ids = sorted(id_counts.keys(), key=lambda x: id_counts[x], reverse=True)[:3]
    answer = 1

    for id in top_three_ids:
        answer *= id

    return answer


@solution_timer(2026, 1, 2)
def part_two(input_data: list[str]):
    id_counts = defaultdict(int)

    for id in input_data:
        id_counts[int(id)] += 1

    top_three_ids = sorted(id_counts.keys(), key=lambda x: id_counts[x], reverse=False)[:3]
    answer = 1

    for id in top_three_ids:
        answer *= id

    return answer


if __name__ == "__main__":
    data = get_input_for_day(2026, 1)
    part_one(data)
    part_two(data)
