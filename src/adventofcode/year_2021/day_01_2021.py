from adventofcode.util.helpers import solution_timer
from adventofcode.util.input_helpers import get_input_for_day


@solution_timer(2021, 1, 1)
def part_one(input_data: list[str]):
    increasing_count = 0
    for i in range(1, len(input_data)):
        if int(input_data[i - 1]) < int(input_data[i]):
            increasing_count += 1
    return increasing_count


@solution_timer(2021, 1, 2)
def part_two(input_data: list[str]):
    depths = [int(x) for x in input_data]
    increasing_count = 0
    for i in range(1, len(depths) - 2):
        if sum(depths[i - 1 : i + 2]) < sum(depths[i : i + 3]):
            increasing_count += 1
    return increasing_count


if __name__ == "__main__":
    data = get_input_for_day(2021, 1)
    part_one(data)
    part_two(data)
