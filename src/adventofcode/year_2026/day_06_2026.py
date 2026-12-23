from collections import defaultdict, deque
from math import sqrt

from adventofcode.util.helpers import solution_timer
from adventofcode.util.input_helpers import get_input_for_day


def adj_list(input_data):
    adjacency_list: dict[str, list[str]] = defaultdict(list)

    for line in input_data:
        node, neighbors = line.split("-")
        for neighbor in neighbors.split(","):
            adjacency_list[node].append(neighbor)
            adjacency_list[neighbor].append(node)
    return adjacency_list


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


def bfs_distances(adjacency: dict[str, set[str]], start: str) -> dict[str, int]:
    distances = {start: 0}
    queue = deque([start])

    while queue:
        node = queue.popleft()
        for neighbor in adjacency[node]:
            if neighbor not in distances:
                distances[neighbor] = distances[node] + 1
                queue.append(neighbor)

    return distances


@solution_timer(2026, 6, 1)
def part_one(input_data: set[str]):
    adjacency_list = adj_list(input_data)

    size = int(sqrt(len(adjacency_list)))
    corners = [node for node, neighbors in adjacency_list.items() if len(neighbors) == 2]
    correct_distance_sets = [bfs_mid_distance(adjacency_list, corners, i, size) for i in range(len(corners))]
    (center,) = set.intersection(*correct_distance_sets)

    return center


DEFINED_COORDS = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}


def coords_at_distance(coord: tuple[int, int], distance: int) -> set[tuple[int, int]]:
    x, y = coord
    coords = set()

    for dx in range(-distance, distance + 1):
        dy = distance - abs(dx)
        coords.add((x + dx, y + dy))
        coords.add((x + dx, y - dy))

    return coords


def get_possible_coords(set_coords: dict[str, tuple[int, int]], distances: dict[str, int]) -> set[tuple[int, int]]:
    cooords = [coords_at_distance(set_coords[node], distances[node]) for node in set_coords]
    return set.intersection(*cooords)


@solution_timer(2026, 6, 2)
def part_two(input_data: list[str], set_coords: dict[str, tuple[int, int]] | None = None, target: str = "2026"):
    if set_coords is None:
        set_coords = DEFINED_COORDS

    adjacency_list = adj_list(input_data)

    possible_coords = get_possible_coords(set_coords, bfs_distances(adjacency_list, target))
    if len(possible_coords) == 1:
        return possible_coords.pop()

    for node in adjacency_list:
        if node not in set_coords:
            new_possible_coords = get_possible_coords(set_coords, bfs_distances(adjacency_list, node))
            if len(new_possible_coords) == 1:
                set_coords[node] = new_possible_coords.pop()
                possible_coords = get_possible_coords(set_coords, bfs_distances(adjacency_list, target))
                if len(possible_coords) == 1:
                    return possible_coords.pop()

    possible_coords = get_possible_coords(set_coords, bfs_distances(adjacency_list, target))
    if len(possible_coords) == 1:
        return possible_coords.pop()
    return ""


if __name__ == "__main__":
    data = get_input_for_day(2026, 6)
    part_one(data)
    part_two(data)
