"""Independent dual calculation with rational Gaussian elimination. Python 3.10+.

The case labels and graphs come from trials(). No homology, weight selection,
deletion or matrix code is reused. Every wedge of each positive graph is tested.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import runpy


def insert(vector, basis):
    while vector:
        top = max(vector)
        c = vector[top]
        if top not in basis:
            if c != 1:
                vector = {i: Fraction(a, c) for i, a in vector.items()}
            basis[top] = vector
            return True
        for i, a in basis[top].items():
            vector[i] = vector.get(i, 0) - c*a
            if not vector[i]:
                del vector[i]
    return False


def calculate(n, edges, wanted):
    # Every coordinate fits into a hex digit. The graph lists arrive unsorted.
    assert n < 16
    edges = sorted(edges, reverse=True)
    atoms = [16**v for v in range(n)]
    vertex = [sum(w for v, w in enumerate(atoms) if x >> v & 1) for x in range(2**n)]
    inverse = {w: i for i, w in enumerate(vertex)}
    edge = [atoms[u]+atoms[v] for u, v in edges]
    target = int(wanted[::-1], 16) if wanted else None
    previous, out = Counter(), {}
    visited = 0
    for j in range(len(edges)+2):
        pivots, current = {}, Counter()
        for js in combinations(range(len(edges)), j):
            y = sum(1 << (n+i) for i in js)
            w = sum(edge[i] for i in js)
            if wanted:
                if target-w not in inverse:
                    continue
                options = [inverse[target-w]]
            else:
                options = range(2**n)
            for x in options:
                weight = w + vertex[x]
                visited += 1
                current[weight] += 1
                vec = {}
                # Edge forms followed by vertex forms. Differentiate one
                # edge to the wedge of its endpoints by the Leibniz rule.
                for pos, i in enumerate(js):
                    u, v = edges[i]
                    pair = (1 << v) | (1 << u)
                    if x & pair:
                        continue
                    swaps = (x & ((1 << u)-1)).bit_count() + (x & ((1 << v)-1)).bit_count()
                    vec[(y ^ (1 << (n+i))) | pair | x] = (-1)**(pos + swaps)
                if insert(vec, pivots):
                    current[weight] -= 1
                    previous[weight] -= 1
        for weight, dimension in previous.items():
            assert dimension >= 0
            if dimension:
                if not wanted:
                    assert weight not in out
                else:
                    assert weight == target
                out.setdefault(weight, {})[j-1] = dimension
        previous = current
    if wanted:
        return out.get(target, {})
    assert visited == 2**(n+len(edges))
    return visited


def check():
    base = Path(__file__).parent
    graphs = runpy.run_path(str(base/'verify.py'))['trials']
    negative = {}
    for row in (base/'witnesses.txt').read_text().splitlines():
        name, weight, values = row.split()
        negative[name] = (weight, values)
    total = rejected = 0
    for name, (n, edges), ok in graphs():
        if ok:
            total += calculate(n, edges, None)
        else:
            target, values = negative.pop(name)
            out = calculate(n, edges, target)
            assert len(out) > 1 and ','.join(f'{j}={d}' for j, d in out.items()) == values, name
            rejected += 1
    assert not negative and (total, rejected) == (1756672, 258)
    print('Dual replay:', total, 'positive-case wedges,', rejected, 'negative weights passed.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled.')
    check()
