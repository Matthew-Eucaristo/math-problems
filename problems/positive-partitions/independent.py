"""Compare the formulas with direct tests of the order on partitions."""
from functools import lru_cache
from itertools import product
from pathlib import Path
import runpy


@lru_cache(None)
def partitions(n):
    if n == 0:
        return ((),)
    family = []
    for old in partitions(n-1):
        new = frozenset([n-1])
        family.append(old+(new,))
        for j in range(len(old)):
            family.append(old[:j]+(old[j] | new,)+old[j+1:])
    return tuple(family)


def finer(delta, other):
    return all(any(a <= b for b in other) for a in delta)


def census(m, columns):
    matrix = [[(c >> i) & 1 for c in columns] for i in range(m)]
    for sigma in partitions(len(columns)):
        def works(delta):
            return all(any(all(sum(matrix[i][j] for j in v) > 0 for i in u)
                           for u in delta) for v in sigma)
        good = [a for a in partitions(m) if works(a)]
        greatest = [a for a in good if all(finer(b, a) for b in good)]
        maximal = [a for a in good if all(a == b or not finer(a, b) for b in good)]
        fewest = [a for a in good if all(len(a) <= len(b) for b in good)]
        yield len(good), len(greatest), len(maximal), len(fewest)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled.')
    formula = runpy.run_path(str(Path(__file__).with_name('verify.py')))['counts']
    assert list(census(4, (3, 5))) == [(8, 0, 4, 1), (14, 0, 7, 7)]
    checks = 0
    for m, n in [(1, 3), (2, 3), (3, 3), (4, 2), (4, 3)]:
        for columns in product(range(1 << m), repeat=n):
            exact = tuple(map(sum, zip(*census(m, columns))))
            assert formula(m, columns) == exact
            checks += 1
    print(checks, 'matrices checked against the literal order, all four totals agree.')
