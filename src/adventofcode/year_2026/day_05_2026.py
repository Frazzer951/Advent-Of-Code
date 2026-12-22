from collections import deque

from adventofcode.util.helpers import solution_timer
from adventofcode.util.input_helpers import get_input_for_day


def parse_instruction(cur_value: str, instruction: str) -> str:
    if instruction.isnumeric():
        return instruction if cur_value == "0" else cur_value + str(instruction)
    elif instruction.startswith("*"):
        return str(int(cur_value) * int(instruction[1:]))
    elif instruction.startswith("/"):
        return str(int(cur_value) // int(instruction[1:]))
    elif "->" in instruction:
        left, right = instruction.split("->")
        return cur_value.replace(left.strip(), right.strip())
    elif instruction == "oct":
        return str(oct(int(cur_value)))[2:]
    elif instruction == "bksp":
        return cur_value[:-1] if len(cur_value) > 1 else "0"
    return "-1"


def check_ins(instructions: list[str], max_steps: int, cur_depth: int = 1, value: str = "0") -> set[str]:
    if max_steps > 0 and cur_depth > max_steps:
        return set()

    seen = set()

    for ins in instructions:
        cur_value = parse_instruction(value, ins)
        if cur_value not in seen:
            seen.add(cur_value)
        seen.update(check_ins(instructions, max_steps, cur_depth + 1, cur_value))

    return seen


def bfs_check_instructions(instructions: list[str], max_steps: int) -> set[str]:
    seen = {"0"}
    queue = deque([("0", 0)])

    while queue:
        value, depth = queue.popleft()

        if max_steps > 0 and depth >= max_steps:
            continue

        for ins in instructions:
            cur_value = parse_instruction(value, ins)

            if len(cur_value) > 4:
                cur_value = value

            if cur_value not in seen:
                seen.add(cur_value)
                queue.append((cur_value, depth + 1))

    return seen


@solution_timer(2026, 5, 1)
def part_one(input_data: list[str]):
    insturctions = [ins[1:-1] for ins in input_data[0].strip().split(" ")]
    seen = bfs_check_instructions(insturctions, max_steps=3)
    return sum([int(x) for x in seen])


@solution_timer(2026, 5, 2)
def part_two(input_data: list[str]):
    insturctions = [ins[1:-1] for ins in input_data[0].strip().split(" ")]
    seen = bfs_check_instructions(insturctions, -1)
    return sum([int(x) for x in seen])


if __name__ == "__main__":
    data = get_input_for_day(2026, 5)
    part_one(data)
    part_two(data)
