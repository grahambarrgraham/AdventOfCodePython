from functools import reduce
from pathlib import Path

TEST_MODE = False


def phase1(v):
    return sum([reduce_(op, nums) for op, nums in parse_phase_1(v)])


def phase2(v):
    v = [''.join(j) for j in transpose([i for i in v])]
    result, op, nums = 0, None, []
    for i in v:
        if i.strip() == '' and op is not None:
            result += reduce_(op, nums)
            op, nums = None, []
        else:
            op = i[-1] if i[-1] in ['*', '+'] else op
            nums.append(int(i[:-1].strip()))
    result += reduce_(op, nums)
    return result


def parse_phase_1(lines_):
    def to_func(t):
        op = t[-1]
        nums = [int(i) for i in t[:-1]]
        return op, nums

    transposed = transpose([i.strip().split() for i in lines_])
    return [to_func(i) for i in transposed]


def reduce_(op, nums):
    if len(nums) == 0:
        return 0
    return reduce(lambda a, b: a + b if op == '+' else a * b, nums)


def transpose(split_):
    return list(zip(*split_))


if __name__ == "__main__":
    with Path(__file__).parent.joinpath("input/day6_sample" if TEST_MODE else "input/day6").open() as f:
        input_ = [i for i in f]
        print(f'Phase 1: {phase1(input_)}')
        print(f'Phase 2: {phase2(input_)}')


