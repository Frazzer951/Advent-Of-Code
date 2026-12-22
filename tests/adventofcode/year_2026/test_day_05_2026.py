from functools import reduce

import pytest

from adventofcode.year_2026.day_05_2026 import parse_instruction, part_one, part_two


@pytest.mark.parametrize(
    ["cur_value", "instruction", "expected"],
    [
        ("0", "3", "3"),
        ("3", "3", "33"),
        ("0", "*11", "0"),
        ("123", "*11", "1353"),
        ("118", "/7", "16"),
        ("16", "/7", "2"),
        ("101", "1->8", "808"),
        ("0", "0->8", "8"),
        ("123", "oct", "173"),
        ("173", "oct", "255"),
        ("26", "bksp", "2"),
        ("2", "bksp", "0"),
        ("0", "bksp", "0"),
    ],
)
def test_parse_instruction(cur_value, instruction, expected):
    assert expected == parse_instruction(cur_value, instruction)


@pytest.mark.parametrize(
    ["instructions", "expected"],
    [
        ([], "0"),
        (["9", "oct", "bksp"], "1"),
        (["9", "/2", "/2"], "2"),
        (["9", "/2"], "4"),
        (["9", "oct", "/2"], "5"),
        (["9", "*9", "bksp"], "8"),
        (["9"], "9"),
        (["9", "oct"], "11"),
        (["9", "oct", "oct"], "13"),
        (["9", "/2", "*9"], "36"),
        (["9", "*9", "/2"], "40"),
        (["9", "9", "/2"], "49"),
        (["9", "*9"], "81"),
        (["9", "*9", "1->9"], "89"),
        (["9", "9"], "99"),
        (["9", "oct", "9"], "119"),
        (["9", "*9", "oct"], "121"),
        (["9", "9", "oct"], "143"),
        (["9", "*9", "*9"], "729"),
        (["9", "*9", "9"], "819"),
        (["9", "9", "*9"], "891"),
        (["9", "9", "9"], "999"),
    ],
)
def test_parse_instruction_sequence(instructions, expected):
    assert expected == reduce(parse_instruction, instructions, "0")


@pytest.mark.parametrize(["line", "expected"], [(["[9] [*9] [/2] [1->9] [oct] [bksp]"], 4268)])
def test_part_one(line, expected):
    assert expected == part_one(line)


@pytest.mark.parametrize(["line", "expected"], [(["[9] [*9] [/2] [1->9] [oct] [bksp]"], 35332647)])
def test_part_two(line, expected):
    assert expected == part_two(line)
