"""Literal misère game trees. No imported game tables or theorem code."""
from functools import cache
from itertools import combinations, product

ZERO = ((), ())
ONE = ((ZERO,), ())
NEG_ONE = ((), (ZERO,))


@cache
def starter_wins(g, side):
    return not g[side] or any(not starter_wins(h, 1 - side) for h in g[side])


@cache
def p_free(g):
    if not any(starter_wins(g, side) for side in range(2)):
        return False
    return all(p_free(h) for choices in g for h in choices)


@cache
def sum_wins(g, x, side):
    if not g[side] and not x[side]:
        return True
    return (any(not sum_wins(h, x, 1 - side) for h in g[side]) or
            any(not sum_wins(g, y, 1 - side) for y in x[side]))


def forms(options, limit):
    sets = [subset for k in range(min(limit, len(options)) + 1)
            for subset in combinations(options, k)]
    yield from product(sets, repeat=2)


def check():
    allowed = [ZERO]
    for _ in range(2):
        allowed = [g for g in forms(allowed, len(allowed)) if g not in (ONE, NEG_ONE)]
    tests = []
    count = 0
    for g in forms(allowed, 3):
        if g in (ONE, NEG_ONE):
            continue
        count += 1
        if p_free(g):
            tests.append(g)
    assert tests == [ZERO]
    # Comparison also applies to games outside the test universe.
    arbitrary = list(forms(list(forms([ZERO], 1)), 4))
    assert len(arbitrary) == 256

    def outcome(g, x=None):
        f = (lambda p: starter_wins(g, p)) if x is None else (lambda p: sum_wins(g, x, p))
        return (f(0), not f(1))  # Left victories when Left or Right starts

    def better(g, h, x=None):
        return all(a >= b for a, b in zip(outcome(g, x), outcome(h, x)))

    for g, h in product(arbitrary, repeat=2):
        assert better(g, h) == all(better(g, h, x) for x in tests)
    print(f"Checked {count:,} no-unit forms and {len(arbitrary)**2:,} comparisons.")


if __name__ == "__main__":
    check()
