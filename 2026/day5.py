import re
from pathlib import Path
from time import time

TEST_MODE = False


class Functor:

    def __init__(self, regex, func):
        self.regex = regex
        self.func = func

    def build_closure(self, rule_name):
        m = re.match(self.regex, rule_name)
        if m:
            a = None if len(m.groups()) < 1 else m.group(1)
            b = None if len(m.groups()) < 2 else m.group(2)

            def closure(display_digits):
                result = self.func(display_digits, a, b)
                return result if len(result) < 5 else display_digits

            return m.group(0), closure
        return None


def phase1(rule_definitions):
    rule_map = build_rules(rule_definitions)
    return calc(rule_map, 3, 3)


def phase2(rule_definitions):
    rule_map = build_rules(rule_definitions)
    return calc(rule_map, 10, 20)


def calc(rule_map, iterations, max_digits):
    results = {0: []}

    def int_(a):
        return int(a) if len(a) > 0 else 0

    for i in range(iterations):
        for rule_name, func in rule_map.items():
            next_results = results.copy()
            for value, rule_list in results.items():
                next_value = int_(func(str(value)))
                if len(rule_list) < max_digits and (
                        next_value not in next_results or len(next_results[next_value]) > len(rule_list) + 1):
                    next_results[next_value] = rule_list + [rule_name]
            results = next_results

    return sum(a for a, _ in results.items())


def build_rules(rule_definitions):
    append = Functor(r"\[(\d)]", lambda a, b, _: a + b)
    multiply = Functor(r"\[\*(\d)]", lambda a, b, _: str(int(a) * int(b)))
    divide = Functor(r"\[/(\d)]", lambda a, b, _: str(int(a) // int(b)))
    replace = Functor(r"\[(\d)->(\d)]", lambda a, b, c: a.replace(b, c))
    octal = Functor(r"\[oct]", lambda a, _, __: str(oct(int(a)))[2:])
    truncate = Functor(r"\[bksp]", lambda a, _, __: '0' if len(a) == 1 else a[:-1])

    rule_map = {}
    for rule in rule_definitions:
        for func in append, multiply, divide, replace, octal, truncate:
            result = func.build_closure(rule)
            if result:
                name, lambda_ = result
                rule_map[name] = lambda_

    return rule_map


if __name__ == "__main__":
    with Path(__file__).parent.joinpath("input/day5_sample" if TEST_MODE else "input/day5").open() as f:
        values = f.readline().split(' ')
        now = time()
        print(f'Phase 1: {phase1(values)} {round(time() - now, 3)}s')
        now = time()
        print(f'Phase 2: {phase2(values)} {round(time() - now, 3)}s')
