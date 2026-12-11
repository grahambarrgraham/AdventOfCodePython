from collections import defaultdict
from functools import reduce
from pathlib import Path
from time import time

TEST_MODE = False


def phase1(ids):
    return calc(ids, False)


def phase2(ids):
    return calc(ids, True)


def calc(ids, least=True):
    dict_ = defaultdict(int)
    for _id in ids:
        dict_[_id] += 1
    ids_sorted_by_frequency = sorted(dict_.items(), key=lambda x: x[1], reverse=not least)
    top_3 = [x for x, y in ids_sorted_by_frequency[0:3]]
    return reduce(lambda a, b: a * b, top_3, 1)


if __name__ == "__main__":
    with Path(__file__).parent.joinpath("input/day1_sample" if TEST_MODE else "input/day1").open() as f:
        values = [int(i) for i in f]
        now = time()
        print(f'Phase 1: {phase1(values)} {round(time() - now, 3)}s')
        now = time()
        print(f'Phase 2: {phase2(values)} {round(time() - now, 3)}s')
