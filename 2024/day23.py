from collections import defaultdict
from pathlib import Path

TEST_MODE = False


def phase1(v):
    print(v)
    d = defaultdict(set)
    for a, b in v:
        d[a].add(b)
        d[b].add(a)

    print(d)

    triples = set()
    for a in d.keys():
        for b in d[a]:
            i = d[a].intersection(d[b])
            for c in i:
                triples.add(tuple(sorted((a,b,c))))

    # for t in sorted(triples):
    #     print(t)

    return len([(a, b, c) for a,b,c in triples if 't' in a or 't' in b or 't' in c])


def phase2(v):
    return -1


if __name__ == "__main__":
    with Path(__file__).parent.joinpath("input/day23_sample" if TEST_MODE else "input/day23").open() as f:
        values = [i.strip().split('-') for i in f]
        print(f'Phase 1: {phase1(values)}')
        print(f'Phase 2: {phase2(values)}')


