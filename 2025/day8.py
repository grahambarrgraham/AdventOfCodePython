from functools import lru_cache, reduce
from itertools import combinations
from pathlib import Path

TEST_MODE = False


def phase1(v):
    circuits_map, pairs, point_circuits = prepare(v)

    for _ in range(10 if TEST_MODE else 1000):
        add_pair_to_circuits(circuits_map, pairs, point_circuits)

    circuits = sorted(circuits_map.values(), key=len, reverse=True)
    return reduce(lambda a, b: a * b, [len(c) for c in circuits[:3]])


def phase2(v):
    circuits_map, pairs, point_circuits = prepare(v)
    while len(circuits_map) > 1:
        a, b = add_pair_to_circuits(circuits_map, pairs, point_circuits)
    return a[0] * b[0]


@lru_cache
def straight_line_distance(a, b):
    x, y, z = a
    x1, y1, z1 = b
    return ((x - x1) ** 2 + (y - y1) ** 2 + (z - z1) ** 2) ** 0.5


def prepare(v):
    pairs = iter(sorted(combinations(v, 2), key=lambda points: straight_line_distance(*points)))
    circuits = dict()
    point_circuits = dict()
    for point in v:
        circuit = {point}
        circuits[id(circuit)] = circuit
        point_circuits[point] = id(circuit)
    return circuits, pairs, point_circuits


def add_pair_to_circuits(circuits, pairs, point_circuits):
    last_pair = next(pairs)
    a, b = last_pair
    c_a, c_b = point_circuits[a], point_circuits[b]

    intersection = circuits[c_a].intersection(circuits[c_b])
    if len(intersection) > 0:
        return last_pair
    else:
        circuit = circuits[c_a].union(circuits[c_b])
        del circuits[c_a], circuits[c_b]
        for p in circuit:
            point_circuits[p] = id(circuit)
        circuits[id(circuit)] = circuit
    return last_pair


if __name__ == "__main__":
    with Path(__file__).parent.joinpath("input/day8_sample" if TEST_MODE else "input/day8").open() as f:
        values = [tuple(int(j) for j in i.strip().split(',')) for i in f]
        print(f'Phase 1: {phase1(values)}')
        print(f'Phase 2: {phase2(values)}')
