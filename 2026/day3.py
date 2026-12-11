from itertools import combinations
from pathlib import Path
from time import time

TEST_MODE = False


def phase1(v):
    horizontal_pairs = get_horizontal_pairs(v)
    vertical_pairs = swap_x_y(get_horizontal_pairs(transpose(v)))

    squares = []
    used = set()
    for horizontal_1 in horizontal_pairs:
        if horizontal_1 in used:
            continue
        ((x1, y), (x2, y)) = horizontal_1
        diff = x2 - x1
        horizontal_2 = ((x1, y + diff), (x2, y + diff))
        vertical_1 = ((x1, y), (x1, y + diff))
        vertical_2 = ((x2, y), (x2, y + diff))
        if horizontal_2 in horizontal_pairs and vertical_1 in vertical_pairs and vertical_2 in vertical_pairs:
            used.update([horizontal_1])
            squares.append((horizontal_1, vertical_2, horizontal_2, vertical_1))

    return len(squares)


def phase2(v):
    pairs = get_all_pairs(v)

    squares = set()
    for pair in pairs:
        ((x1, y1), (x2, y2)) = pair
        diff_x = x1 - x2
        diff_y = y1 - y2

        opposites = [((x1 + diff_y, y1 - diff_x), (x2 + diff_y, y2 - diff_x)),
                     ((x1 - diff_y, y1 + diff_x), (x2 - diff_y, y2 + diff_x))]
        opposites = [pair for pair in opposites if pair in pairs]
        for ((o_x1, o_y1), (o_x2, o_y2)) in opposites:
            square = tuple(sorted([(x1, y1), (x2, y2), (o_x1, o_y1), (o_x2, o_y2)]))
            squares.add(square)

    return len(squares)


def get_horizontal_pairs(v):
    pairs = set()
    for y in range(len(v)):
        trees = [x for x in range(len(v[0])) if v[y][x] == '#']
        next_ = (((x1, y), (x2, y)) for x1, x2 in combinations(trees, 2))
        pairs.update(next_)
    return pairs


def get_all_pairs(v):
    trees = set()
    for y in range(len(v)):
        trees.update((x, y) for x in range(len(v[0])) if v[y][x] == '#')
    return set([tuple(sorted(c)) for c in combinations(trees, 2)])


def pretty_print(x, y, square):
    for y_ in range(y):
        for x_ in range(x):
            print('#' if (x_, y_) in square else '.', end='')
        print()


def transpose(v):
    return [list(x) for x in zip(*v)]


def swap_x_y(edge):
    return [((y1, x1), (y2, x2)) for ((x1, y1), (x2, y2)) in edge]


if __name__ == "__main__":
    with Path(__file__).parent.joinpath("input/day3_sample" if TEST_MODE else "input/day3").open() as f:
        values = [i.strip() for i in f]
        now = time()
        print(f'Phase 1: {phase1(values)} {round(time() - now, 3)}s')
        now = time()
        print(f'Phase 2: {phase2(values)} {round(time() - now, 3)}s')
