from adventofcode.util.exceptions import SolutionNotFoundException
from adventofcode.util.helpers import solution_timer
from adventofcode.util.input_helpers import get_input_for_day


@solution_timer(2026, 3, 1)
def part_one(input_data: list[str]):
    h = len(input_data)
    w = len(input_data[0]) if h > 0 else 0

    squares = 0

    tree_coords: list[tuple[int, int]] = []
    coords_in_row: dict[int, list[tuple[int, int]]] = {}
    coords_in_col: dict[int, list[tuple[int, int]]] = {}

    for i in range(w):
        for j in range(h):
            if input_data[j][i] == "#":
                coord = (int(i), int(j))
                tree_coords.append(coord)
                coords_in_row[j] = [*coords_in_row.get(j, []), coord]
                coords_in_col[i] = [*coords_in_col.get(i, []), coord]

    for coord in tree_coords:
        x, y = coord
        cols_to_right = [c for c in coords_in_row.get(y, []) if c[0] > x]
        rows_below = [c for c in coords_in_col.get(x, []) if c[1] > y]

        cols_distances = [c[0] - x for c in cols_to_right]
        rows_distances = [c[1] - y for c in rows_below]

        square_distances = [d for d in cols_distances if d in rows_distances]

        for distance in square_distances:
            if (x + distance, y + distance) in coords_in_row.get(y + distance, []):
                squares += 1

    return squares


@solution_timer(2026, 3, 2)
def part_two(input_data: list[str]):
    answer = ""

    if not answer:  # ty: ignore[redundant-condition]
        raise SolutionNotFoundException(2026, 3, 2)

    return answer


if __name__ == "__main__":
    data = get_input_for_day(2026, 3)
    part_one(data)
    part_two(data)
