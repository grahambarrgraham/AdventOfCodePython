from pathlib import Path

TEST_MODE = False


def neighbors(v, x, y):
    for dx in [-1, 0, 1]:
        for dy in [-1, 0, 1]:
            if dx == 0 and dy == 0:
                continue
            if 0 <= x + dx < len(v) and 0 <= y + dy < len(v[0]):
                yield x + dx, y + dy


def adjacent_rolls(v, x, y):
    return [(x_1, y_1) for (x_1, y_1) in neighbors(v, x, y) if v[y_1][x_1] == '@']


def rolls_to_remove(v):
    adjacent = [(x, y, adjacent_rolls(v, x, y)) for x in range(len(v)) for y in range(len(v[0])) if v[y][x] == '@']
    return [(x, y) for x, y, l in adjacent if len(l) < 4]


def phase1(v):
    return len(rolls_to_remove(v))


def phase2(v):
    count = 0
    v = [list(i) for i in v]
    r = rolls_to_remove(v)
    while len(r) > 0:
        count += len(r)
        for (x, y) in r:
            v[y][x] = '.'
        r = rolls_to_remove(v)
    return count


if __name__ == "__main__":
    with Path(__file__).parent.joinpath("input/day4_sample" if TEST_MODE else "input/day4").open() as f:
        values = [i.strip() for i in f]
        print(f'Phase 1: {phase1(values)}')
        print(f'Phase 2: {phase2(values)}')


