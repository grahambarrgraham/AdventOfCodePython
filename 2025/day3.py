from pathlib import Path

TEST_MODE = False


def phase1(v):
    return sum(joltage(v, 1))


def phase2(v):
    return sum(joltage(v, 11))


def joltage(v, limit):
    result = []
    for l_ in v:
        largest = []
        index = 0
        for k in range(limit, -1, -1):
            index = max(range(index, len(l_) - k), key=l_.__getitem__)
            largest.append(l_[index])
            index += 1
        result.append(int(''.join([str(i) for i in largest])))
    return result


if __name__ == "__main__":
    with Path(__file__).parent.joinpath("input/day3_sample" if TEST_MODE else "input/day3").open() as f:
        values = [[int(a) for a in list(i.strip())] for i in f]
        print(f'Phase 1: {phase1(values)}')
        print(f'Phase 2: {phase2(values)}')


