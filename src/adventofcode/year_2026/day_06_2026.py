from collections import defaultdict, deque
from math import sqrt

from adventofcode.util.exceptions import SolutionNotFoundException
from adventofcode.util.helpers import solution_timer
from adventofcode.util.input_helpers import get_input_for_day


def bfs_mid_distance(adjacency_list: dict[str, list[str]], corners: list[str], corner_index: int, size: int) -> set[str]:
    seen = {corners[corner_index]}
    queue = deque([(corners[corner_index], 0)])

    correct_distance_nodes = set()

    while queue:
        node, depth = queue.popleft()
        for adj in adjacency_list[node]:
            if adj not in seen:
                if depth + 1 == size - 1 and adj not in corners:
                    correct_distance_nodes.add(adj)
                elif depth + 1 < size - 1:
                    seen.add(adj)
                    queue.append((adj, depth + 1))

    return correct_distance_nodes


@solution_timer(2026, 6, 1)
def part_one(input_data: set[str]):
    adjacency_list: dict[str, list[str]] = defaultdict(list)

    for line in input_data:
        node, neighbors = line.split("-")
        for neighbor in neighbors.split(","):
            adjacency_list[node].append(neighbor)
            adjacency_list[neighbor].append(node)

    size = int(sqrt(len(adjacency_list)))
    corners = [node for node, neighbors in adjacency_list.items() if len(neighbors) == 2]

    correct_distance_sets = [bfs_mid_distance(adjacency_list, corners, i, size) for i in range(len(corners))]

    (center,) = set.intersection(*correct_distance_sets)

    return center


@solution_timer(2026, 6, 2)
def part_two(input_data: list[str]):
    answer = ""

    if not answer:  # ty: ignore[redundant-condition]
        raise SolutionNotFoundException(2026, 6, 2)

    return answer


if __name__ == "__main__":
    data = get_input_for_day(2026, 6)
    part_one(data)
    part_two(data)
