from collections import defaultdict
from itertools import permutations
from pathlib import Path

TEST_MODE = False

arrow_pad = [['', '^', 'A'], ['<', 'v', '>']]
number_pad = [['7', '8', '9'], ['4', '5', '6'], ['1', '2', '3'], ['', '0', 'A']]
arrow_moves = {(0, -1): '^', (-1, 0): '<', (1, 0): '>', (0, 1): 'v'}
arrows = ['^', 'A', '<', 'v', '>']
numbers = ['7', '8', '9', '4', '5', '6', '1', '2', '3', '0', 'A']


def shortest(routes: list):
    return [] if len(routes) == 0 else sorted(routes, key=lambda r: len(r))[0]


def flatten(xss):
    return [x for xs in xss for x in xs]


def expand(seq):
    all_routes = [[]]
    previous = 'A'
    for digit in seq:
        nxt_routes = []
        routes = arrow_routes[(previous, digit)]
        for r1 in all_routes:
            if len(routes) == 0:
                nxt_routes.append(r1 + ['A'])
            else:
                for r2 in routes:
                    nxt_routes.append(r1 + r2 + ['A'])
        all_routes = nxt_routes
        previous = digit
    return [''.join(r) for r in all_routes]


def phase1(v):
    complexities = []
    for seq in v:
        all_routes = [[]]
        previous = 'A'
        for digit in seq:
            routes = number_routes[(previous, digit)]
            nxt_routes = []
            for r1 in all_routes:
                if len(routes) == 0:
                    nxt_routes.append(r1 + ['A'])
                else:
                    for r2 in routes:
                        nxt_routes.append(r1 + r2 + ['A'])
            all_routes = nxt_routes
            previous = digit
        res = [''.join(r) for r in all_routes]
        res1 = flatten([expand(r) for r in res])
        res2 = flatten([expand(r) for r in res1])
        nums = int(''.join([i for i in seq if i != 'A']))
        shortest_ = shortest(res2)
        complexity = len(shortest_) * nums
        print(seq, shortest_, nums, complexity)
        complexities.append(complexity)
    return sum(complexities)


def phase2(v):
    complexities = []
    for seq in v:
        nums = int(''.join([i for i in seq if i != 'A']))
        shortest_ = build_tree(seq, 2)
        complexity = shortest_ * nums
        print(seq, shortest_, nums, complexity)
        complexities.append(complexity)
    return sum(complexities)


def build_tree(number_sequence, target_level) -> int:
    result = 0

    def arrow_sequence(sequence, level=1):
        first_ = 'A'
        result_ = 0
        for arrow in sequence:
            if first_ != arrow:
                routes_ = arrow_routes[(first_, arrow)]
                routes_ = [''.join(route) + 'A' for route in routes_]
                if level == target_level:
                    result_ += len(shortest(routes_))
                else:
                    result_ += min([arrow_sequence(seq, level + 1) for seq in routes_])
            first_ = arrow
        return result_

    first = 'A'
    for digit in number_sequence:
        routes = number_routes[(first, digit)]
        routes = [''.join(route) + 'A' for route in routes]
        result += min([arrow_sequence(seq, 1) for seq in routes])
        first = digit

    return result


def build_number_routes():
    result = {}
    for a, b in permutations(numbers, 2):
        result[(a, b)] = bfs(build_number_pad_moves(), a, b)
    return result


def build_arrow_routes():
    # shortest sequences for each Aa to Ab
    result = defaultdict(list)
    for a, b in permutations(arrows, 2):
        result[(a, b)] = bfs(build_arrow_pad_moves(), a, b)
    return result


def bfs(moves, a, b):
    result = []
    queue = [(a, [], set())]
    while queue:
        c, path, visited = queue.pop(0)
        visited.add(c)
        if c == b:
            result.append(path)
        for move, dest in moves[c]:
            if dest not in visited:
                queue.append((dest, path + [move], visited))
    return result


def build_arrow_pad_moves():
    result = {}
    for y, line in enumerate(arrow_pad):
        for x, arrow in enumerate(line):
            if arrow_pad[y][x] != '':
                moves = [(a, b) for a, b in [(0, -1), (-1, 0), (1, 0), (0, 1)] if
                         0 <= x + a < len(arrow_pad[0]) and 0 <= y + b < len(arrow_pad)]
                moves = [(a, b) for a, b in moves if arrow_pad[y + b][x + a] != '']
                result[arrow_pad[y][x]] = [(arrow_moves[(a, b)], arrow_pad[y + b][x + a]) for a, b in moves]
    return result


def build_number_pad_moves():
    result = {}
    for y, line in enumerate(number_pad):
        for x, number in enumerate(line):
            if number_pad[y][x] != '':
                moves = [(a, b) for a, b in [(0, -1), (-1, 0), (1, 0), (0, 1)] if
                         0 <= x + a < len(number_pad[0]) and 0 <= y + b < len(number_pad)]
                moves = [(a, b) for a, b in moves if number_pad[y + b][x + a] != '']
                result[number_pad[y][x]] = [(arrow_moves[(a, b)], number_pad[y + b][x + a]) for a, b in moves]
    return result


number_routes = build_number_routes()
arrow_routes = build_arrow_routes()

if __name__ == "__main__":
    with Path(__file__).parent.joinpath("input/day21_sample" if TEST_MODE else "input/day21").open() as f:
        values = [i.strip() for i in f]
        print(f'Phase 1: {phase1(values)}')
        # print(f'Phase 2: {phase2(values)}')
