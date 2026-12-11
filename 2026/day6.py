import collections
from collections import defaultdict
from pathlib import Path
from time import time

TEST_MODE = False


def phase1(v):
    edges = build_graph(v)
    corners = [n for n, nl in edges.items() if len(nl) == 2]
    internals = [n for n, nl in edges.items() if len(nl) == 4]
    corner_distances = [bfs(edges, corners[i]) for i in range(4)]

    for n in internals:
        dists = {d[n] for d in corner_distances}
        if len(dists) == 1:
            return n


def phase2(v):
    graph = build_graph(v)
    corners = [n for n, nl in graph.items() if len(nl) == 2]
    p1 = corners[1]
    p1_distances = bfs(graph, p1)
    corner_distances = sorted([(id_, dist) for id_, dist in p1_distances.items() if id_ in corners],
                              key=lambda a: a[1])
    p2 = corner_distances[1][0]
    p2_distances = bfs(graph, p2)
    w = p1_distances[p2]

    coords = dict()
    for n in graph.keys():
        d_p1, d_p2 = p1_distances[n], p2_distances[n]
        x = (d_p1 - d_p2 + w) // 2
        y = (d_p1 + d_p2 - w) // 2
        coords[n] = (x, y)

    anchors = {'1': (47, 30), '2': (29, 59), '3': (56, 35)}

    for i in range(8):
        ax, ay = orientations(coords['1'])[i]

        dx = anchors['1'][0] - ax
        dy = anchors['1'][1] - ay

        def placed(node):
            x, y = orientations(coords[node])[i]
            return x + dx, y + dy

        if all(
                placed(node) == xy
                for node, xy in anchors.items()
        ):
            return placed('2026')

    return None


def orientations(p):
    x, y = p
    return [
        (x, y), (-x, y), (x, -y), (-x, -y),
        (y, x), (-y, x), (y, -x), (-y, -x)
    ]


def build_graph(v):
    edges = defaultdict(list)
    for n, nl in v:
        for n2 in nl:
            edges[n].append(n2)
            edges[n2].append(n)
    return edges


def bfs(graph, a):
    distances = {a: 0}
    queue = collections.deque()
    queue.append(a)
    visited = {a}
    while queue:
        c = queue.popleft()
        for d in graph[c]:
            nxt = distances[c] + 1
            if d not in visited:
                visited.add(d)
                distances[d] = nxt
                queue.append(d)
    return distances


if __name__ == "__main__":
    with Path(__file__).parent.joinpath("input/day6_sample" if TEST_MODE else "input/day6").open() as f:
        values = [i.strip().split('-') for i in f]
        values = [(f_, t_.split(',')) for f_, t_ in values]
        now = time()
        print(f'Phase 1: {phase1(values)} {round(time() - now, 3)}s')
        now = time()
        print(f'Phase 2: {phase2(values)} {round(time() - now, 3)}s')
