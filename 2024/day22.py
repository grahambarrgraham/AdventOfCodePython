from pathlib import Path

TEST_MODE = False


def phase1(v):
    res = []
    for a in v:
        res.append(calc1(a))
    return sum(res)


def calc1(a):
    for i in range(2000):
        a = calc(a)
    return a


def calc(n):
    a_orig = n
    a = a_orig
    a *= 64
    a ^= a_orig
    a %= 16777216
    a_orig = a
    a //= 32
    a ^= a_orig
    a %= 16777216
    a_orig = a
    a *= 2048
    a ^= a_orig
    a %= 16777216
    return a


def phase2(v):
    return -1


if __name__ == "__main__":
    with Path(__file__).parent.joinpath("input/day22_sample" if TEST_MODE else "input/day22").open() as f:
        values = [int(i) for i in f]
        print(f'Phase 1: {phase1(values)}')
        # print(f'Phase 2: {phase2(values)}')


