from collections import deque

from adventofcode.util.exceptions import SolutionNotFoundException
from adventofcode.util.helpers import solution_timer
from adventofcode.util.input_helpers import get_input_for_day

CHARS = "roygbv"


def check_instruction(instruction: str, barcode: str) -> bool:
    build = (instruction * len(barcode))[: len(barcode)]
    return all(b in ("?", c) for b, c in zip(barcode, build))


def bfs_instructions(barcode: str) -> int:
    queue = deque([""])

    while queue:
        instruction = queue.popleft()

        if instruction and check_instruction(instruction, barcode):
            return len(instruction)

        cur_barcode_index = len(instruction)
        if barcode[cur_barcode_index] != "?":
            new_instruction = instruction + barcode[cur_barcode_index]
            queue.append(new_instruction)
        else:
            for char in CHARS:
                new_instruction = instruction + char
                queue.append(new_instruction)

    return -1


def min_period(barcode: str) -> int:
    for p in range(1, len(barcode) + 1):
        if all(len(set(barcode[i::p]) - {"?"}) <= 1 for i in range(p)):
            return p
    return -1


@solution_timer(2026, 4, 1)
def part_one(input_data: list[str]):
    ins_len = 0

    for line in input_data:
        # ins_len += bfs_instructions(line)
        ins_len += min_period(line)

    return ins_len


@solution_timer(2026, 4, 2)
def part_two(input_data: list[str]):
    answer = ""

    if not answer:  # ty: ignore[redundant-condition]
        raise SolutionNotFoundException(2026, 4, 2)

    return answer


if __name__ == "__main__":
    data = get_input_for_day(2026, 4)
    part_one(data)
    part_two(data)
