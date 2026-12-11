from collections import defaultdict
from itertools import combinations
from pathlib import Path
from time import time

TEST_MODE = True


def phase1(v):
    pairs = sorted(combinations(v, 2), key=lambda points: area(*points), reverse=True)
    return area(*pairs[0])


def phase2(v):

    print(v)
    # find horizontal and vertical edges
    # find all pairs red tiles, sort by size
    # validate by check no edges of the rectangle intersect with a edge
    # intersect validation: horizontal against verticals, is y within the vertical, and x0 and x1 astrides its x

    pairs = sorted(combinations(v, 2), key=lambda points: area(*points), reverse=True)
    vertical_edges = []
    horizontal_edges = []
    for i in range(len(v) - 1):
        a = v[i]
        b = v[i + 1]
        if a[0] == b[0]:
            vertical_edges.append((a, b))
        else:
            horizontal_edges.append((a, b))

    def valid_area(a, b):
        a_x, a_y = a
        b_x, b_y = b
        c = a_x, b_y
        d = b_x, a_y
        return not(any([intersects(p, q) for p, q in [(a, c), (a, d), (b, c), (b, d)]]))

    def intersects(p, q):
        if p[0] == q[0]:
            return any(h_intersects(p, q, e, f) for e, f in horizontal_edges)
        else:
            return any([y_intersects(p, q, e, f) for e, f in vertical_edges])

    def h_intersects(p, q, e, f):
        px, py = p
        qx, qy = q
        ex, ey = e
        fx, fy = f
        return max(ex, fx) >= px >= min(ex, fx) and min(py, qy) < ey < max(py, qy)

    def y_intersects(p, q, e, f):
        px, py = p
        qx, qy = q
        ex, ey = e
        fx, fy = f
        return max(ey, fy) >= py >= min(ey, fy) and min(px, qx) < ex < max(px, qx)

    valid_pairs = [pair for pair in pairs if valid_area(*pair)]
    return area(*valid_pairs[0])


def area(a, b):
    return (abs(a[0] - b[0]) + 1) * (abs(a[1] - b[1]) + 1)


if __name__ == "__main__":
    with Path(__file__).parent.joinpath("input/day9_sample" if TEST_MODE else "input/day9").open() as f_:
        values = [(int(a), int(b)) for a, b in [i.strip().split(',') for i in f_]]
        now = time()
        # print(f'Phase 1: {phase1(values)} {round(time() - now, 3)}s')
        now = time()
        print(f'Phase 2: {phase2(values)} {round(time() - now, 3)}s')
