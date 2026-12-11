from itertools import combinations
from pathlib import Path

TEST_MODE = False


def phase1(ranges, ingredients):
    def in_range(ingredient):
        return any(1 for r_a, r_b in ranges if r_a <= ingredient <= r_b)

    return len([i for i in ingredients if in_range(i)])


def phase2(ranges):
    result = set(ranges)
    while nxt := reduce(result):
        result = nxt
    return sum([j - i + 1 for i, j in result])


def reduce(ranges):
    for a, b in combinations(ranges, 2):
        m = merge(a, b)
        if m is not None:
            ranges.remove(a)
            ranges.remove(b)
            ranges.add(m[0])
            return ranges
    return None


def merge(a, b):
    a_i, a_j = a
    b_i, b_j = b
    if a_j >= b_i and b_j >= a_i:
        return [(min(a_i, b_i), max(a_j, b_j))]
    return None


if __name__ == "__main__":
    with Path(__file__).parent.joinpath("input/day5_sample" if TEST_MODE else "input/day5").open() as f:
        u, v = [a.strip() for a in f.read().split('\n\n')]
        u = [tuple(int(a) for a in i.strip().split('-')) for i in u.split('\n')]
        v = [int(i.strip()) for i in v.split('\n')]
        print(f'Phase 1: {phase1(u, v)}')
        print(f'Phase 2: {phase2(u)}')
