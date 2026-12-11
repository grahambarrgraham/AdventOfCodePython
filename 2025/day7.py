from collections import defaultdict
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

TEST_MODE = False


@dataclass(frozen=True)
class Beam:
    node: tuple[int, int]
    start: tuple[int, int]
    end: tuple[int, int]


def phase1(v):
    _, nodes, _ = draw_beams(v)
    return len(nodes) - 1


def phase2(v):
    start, _, beams = draw_beams(v)
    edges = defaultdict(list)

    for beam in beams:
        edges[beam.node].append(beam.end)

    @lru_cache
    def routes_from(node) -> int:
        children = edges[node]
        if len(children) == 0:
            return 1
        else:
            return sum(routes_from(child) for child in children)

    return routes_from(start)


def draw_beams(v) -> (int, list[Beam]):
    v_ = [list(i) for i in v]
    start = next((x, 0) for x in range(len(v_[0])) if v_[0][x] == 'S')
    beam_queue = [Beam(start, (start[0], 1), (start[0], 2))]
    nodes = {start}
    beams = []
    while len(beam_queue) > 0:
        beam = beam_queue.pop(0)
        x, y = beam.end
        if y >= len(v_):
            beams.append(beam)
        elif v_[y][x] == '^':
            beams.append(beam)
            node = (x, y)
            if node in nodes:
                continue
            nodes.add(node)
            beam_queue.append(Beam(node, (x + 1, y), (x + 1, y + 1)))
            beam_queue.append(Beam(node, (x - 1, y), (x - 1, y + 1)))
        else:
            beam_queue.append(Beam(beam.node, beam.start, (x, y + 1)))

    return start, nodes, beams


if __name__ == "__main__":
    with Path(__file__).parent.joinpath("input/day7_sample" if TEST_MODE else "input/day7").open() as f:
        values = [i.strip() for i in f]
        print(f'Phase 1: {phase1(values)}')
        print(f'Phase 2: {phase2(values)}')
