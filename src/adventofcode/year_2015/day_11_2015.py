import re

from adventofcode.util.exceptions import SolutionNotFoundException
from adventofcode.util.helpers import solution_timer
from adventofcode.util.input_helpers import get_input_for_day

alp = "abcdefghijklmnopqrstuvwxyz"
consecutive = [alp[i : i + 3] for i in range(24)]
inc = {"z": "a"}
for i in range(25):
    inc[alp[i]] = alp[i + 1]


FORBIDDEN = "iol"
PAIR_PATTERN = re.compile(r"([a-z])\1")


def check_characters(password: str) -> bool:
    for char in FORBIDDEN:
        if char in password:
            return False

    return True


def check_length(password: str) -> bool:
    return len(password) == 8


def check_lowercase(password: str) -> bool:
    return password == password.lower()


def check_pairs(password: str) -> bool:
    return len(set(PAIR_PATTERN.findall(password))) >= 2


def check_sequential(password: str) -> bool:
    int_password = [ord(char) for char in password]

    for i, value in enumerate(int_password):
        try:
            second = int_password[i + 1]
            third = int_password[i + 2]

            if (value + 1) == second and (value + 2) == third:
                return True
        except IndexError:
            return False

    return False


def is_valid(password: str) -> bool:
    if not check_characters(password):
        return False

    if not check_length(password):
        return False

    if not check_lowercase(password):
        return False

    if not check_pairs(password):
        return False

    if not check_sequential(password):
        return False

    return True


def next_password(password: str) -> str:
    # Anything keeping a forbidden letter is invalid, so jump straight past it
    for i, char in enumerate(password):
        if char in FORBIDDEN:
            return password[:i] + inc[char] + "a" * (len(password) - i - 1)

    stem = password.rstrip("z")
    if not stem:
        return "a" * len(password)

    return stem[:-1] + inc[stem[-1]] + "a" * (len(password) - len(stem))


def increment_password(password: str) -> str:
    password = next_password(password)
    while not is_valid(password):
        password = next_password(password)

    return password


@solution_timer(2015, 11, 1)
def part_one(input_data: list[str]):
    answer = increment_password(input_data[0])

    if not answer:
        raise SolutionNotFoundException(2015, 11, 1)

    return answer


@solution_timer(2015, 11, 2)
def part_two(input_data: list[str]):
    answer = increment_password(increment_password(input_data[0]))

    if not answer:
        raise SolutionNotFoundException(2015, 11, 2)

    return answer


if __name__ == "__main__":
    data = get_input_for_day(2015, 11)
    part_one(data)
    part_two(data)
