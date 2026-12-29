"""Extract vertex-cover counts from one integer and compare with direct enumeration."""
from itertools import combinations
from pathlib import Path
import runpy

methods = runpy.run_path(str(Path(__file__).with_name('verify.py')))


def graph_test(n, edges, a):
    # The threshold construction adds a mandatory set of a columns.
    width = n if a is None else n+a
    copies = width+1
    family = [set(e) for e in edges]
    if a is not None:
        force = set(range(n, n+a))
        family = [force]+[e | (force-{n}) for e in family]
    matrix = [tuple(int(j in e) for j in range(width)) for e in family for _ in range(copies)]
    value = methods['total'](methods['histogram'](matrix, a))
    full = (value+(1 << width)) >> (copies*len(family))
    covers = sum(all(v & ((1 << i) | (1 << j)) for i, j in edges)
                 for v in range(1 << n))
    assert full == covers
    return full


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled.')
    count = 0
    for n in range(2, 6):
        pairs = list(combinations(range(n), 2))
        for bits in range(1, 1 << len(pairs)):
            edges = [e for i, e in enumerate(pairs) if bits & (1 << i)]
            graph_test(n, edges, None)
            count += 1
            if n <= 4:
                for a in (1, 2, 3):
                    graph_test(n, edges, a)
                    count += 1
    print(count, 'graph and predicate pairs passed.')
