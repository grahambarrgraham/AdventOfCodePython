from pathlib import Path

TEST_MODE = False


def repeats(_from, _to, _repeated_seq_length):
    for i in range(_from, _to + 1):
        _divisions = divide(str(i), _repeated_seq_length)
        if _divisions is None:
            continue
        if len(_divisions) == 1:
            yield int(i)


def repeats_n(_from, _to):
    response_ = set()
    for rep in range(2, len(str(_to)) + 1):
        g = repeats(_from, _to, rep)
        response_.update(g)
    return response_


def divide(s, _divisions):
    if len(s) % _divisions != 0:
        return None
    _chunks = len(s) // _divisions
    return {s[i:i + _chunks] for i in range(0, len(s), _chunks)}


def phase1(v):
    return sum([sum(repeats(a, b, 2)) for a, b in v])


def phase2(v):
    return sum([sum(repeats_n(a, b)) for a, b in v])


if __name__ == "__main__":
    with Path(__file__).parent.joinpath("input/day2_sample" if TEST_MODE else "input/day2").open() as f:
        values = [(int(i[0]), int(i[1])) for i in [i.strip().split('-') for i in f.read().split(',')]]
        print(f'Phase 1: {phase1(values)}')
        print(f'Phase 2: {phase2(values)}')
