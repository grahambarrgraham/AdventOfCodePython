from itertools import permutations
from pathlib import Path
from time import time

TEST_MODE = False


def phase1(input_):
    map_ = build_map()
    current = 'r'
    result = 0
    for colour in input_:
        next_dist = 6 if colour == current else map_[(current, colour)]
        result += next_dist
        current = colour
    return result


def phase2(input_):
    map_ = build_map()
    current = 'r'
    result = 0

    def distance(col):
        return 6 if col == current else map_[(current, col)]

    while len(input_) > 0:
        instr_dist_pairs = sorted([(col, distance(col)) for col in input_], key=lambda a: a[1], reverse=True)
        current, dist = instr_dist_pairs[0]
        result += dist
        input_ = [col for col, dist in instr_dist_pairs][1:]
    return result


def build_map():
    colours = ['r', 'o', 'y', 'g', 'b', 'v']

    def distance_(a, b):
        diff = colours.index(b) - colours.index(a)
        return diff if diff > 0 else len(colours) + diff

    c = permutations(colours, 2)
    dist_map = dict()
    for pair in c:
        dist_map[pair] = distance_(*pair)
    return dist_map


if __name__ == "__main__":
    with Path(__file__).parent.joinpath("input/day2_sample" if TEST_MODE else "input/day2").open() as f:
        values = f.readline().strip()
        now = time()
        print(f'Phase 1: {phase1(values)} {round(time() - now, 3)}s')
        now = time()
        print(f'Phase 2: {phase2(values)} {round(time() - now, 3)}s')
