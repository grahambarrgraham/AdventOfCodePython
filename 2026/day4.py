from functools import cmp_to_key
from pathlib import Path
from time import time

TEST_MODE = False


def phase1(v):
    results = [resolve(barcode) for barcode in v]
    return sum(len(resolved_barcode) for resolved_barcode, _ in results)


def phase2(v):
    barcode = ''.join(v)
    resolved_barcode, _ = resolve(barcode)
    return len(resolved_barcode)


def resolve_prefix(prefix, chunk):
    result = ''
    for i, c in enumerate(chunk):
        if c == '?' or prefix[i] == c:
            result += prefix[i]
        elif prefix[i] == '?':
            result += c
        else:
            return None
    return result + prefix[len(result):]


def repeats(prefix, barcode):

    def compare(a, b):
        if len(a) > len(b) or min(a, b) == a:
            return 1
        return -1

    chunks_ = sorted(set(chunks(barcode, len(prefix))), key=cmp_to_key(compare))

    for chunk in chunks_:
        prefix = resolve_prefix(prefix, chunk)
        if prefix is None:
            return None

    return prefix


def chunks(lst, n):
    for i in range(0, len(lst), n):
        yield lst[i:i + n]


def resolve(barcode):
    barcode_prefix = ''
    for c in barcode:
        barcode_prefix = barcode_prefix + c
        resolved_barcode = repeats(barcode_prefix, barcode)
        if resolved_barcode:
            return resolved_barcode, barcode_prefix
    return None


if __name__ == "__main__":
    with Path(__file__).parent.joinpath("input/day4_sample" if TEST_MODE else "input/day4").open() as f:
        values = [i.strip() for i in f]
        now = time()
        print(f'Phase 1: {phase1(values)} {round(time() - now, 3)}s')
        now = time()
        print(f'Phase 2: {phase2(values)} {round(time() - now, 3)}s')
