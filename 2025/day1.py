from pathlib import Path

TEST_MODE = False


def phase1(v):
    loc = 50
    zeros = 0
    for direction, distance in v:
        if direction == 'R':
            loc += distance
        elif direction == 'L':
            loc -= distance
        loc = loc % 100
        if loc == 0:
            zeros += 1
    return zeros


def phase2(v):
    loc = 50
    zeros = 0
    for direction, clicks_ in v:
        loc, next_zeros = rotate_phase_2(direction, loc, clicks_)
        zeros += next_zeros
        print(direction, clicks_, loc, zeros)
    return zeros


def rotate_phase_2(direction, loc, clicks):
    zeros = clicks // 100
    clicks = clicks % 100
    next_loc = loc
    if direction == 'R':
        next_loc += clicks
    elif direction == 'L':
        next_loc -= clicks
    next_loc = next_loc % 100
    if clicks == 0:
        return next_loc, zeros
    if next_loc == 0:
        zeros += 1
    elif next_loc < loc != 0 and direction == 'R':
        zeros += 1
    elif next_loc > loc != 0 and direction == 'L':
        zeros += 1
    return next_loc, zeros


if __name__ == "__main__":
    with Path(__file__).parent.joinpath("input/day1_sample" if TEST_MODE else "input/day1").open() as f:
        values = [(i[0], int(i[1:])) for i in f]
        print(f'Phase 1: {phase1(values)}')
        print(f'Phase 2: {phase2(values)}')




