"""Exact Chevalley–Eilenberg replay. Run with Python 3.10+ and assertions enabled."""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import gcd


def rank(columns):
    """Fraction-free column elimination over Q. Pivot rows are edge masks."""
    pivots = {}
    for v in columns:
        x = v.copy()
        while x:
            i = min(x)
            if i not in pivots:
                pivots[i] = x
                break
            y = pivots[i]
            a, b = x[i], y[i]
            g = gcd(a, b)
            x = {j: z for j in x.keys() | y.keys()
                 if (z := (b // g) * x.get(j, 0) - (a // g) * y.get(j, 0))}
    return len(pivots)


def fibers(n, edges, basic=True, target=None):
    """Group wedges x_X followed by y_F. Here X and F are bit sets."""
    assert all(0 <= u < v < n for u, v in edges)
    assert len(set(edges)) == len(edges)
    incident = [sum(1 << e for e, uv in enumerate(edges) if i in uv) for i in range(n)]
    deg = [mask.bit_count() for mask in incident]
    pairs = [(1 << u, 1 << v, 1 << i) for i, (u, v) in enumerate(edges)]
    data = defaultdict(dict)
    for f in range(1 << len(edges)):
        selected = [(f & mask).bit_count() for mask in incident]
        if target is not None:
            bits = tuple(m - c for m, c in zip(target, selected, strict=True))
            if any(b not in (0, 1) for b in bits):
                continue
            choices = [bits]
        elif basic:
            choices = product(*(range(int(c == 0), 1 + int(c < d))
                                for c, d in zip(selected, deg)))
        else:
            choices = product((0, 1), repeat=n)
        for bits in choices:
            mu = tuple(c + b for c, b in zip(selected, bits))
            x = sum(b << i for i, b in enumerate(bits))
            boundary = {}
            for u, v, e in pairs:
                if f & e or not x & u or not x & v:
                    continue
                # For zero-based wedge positions i,j the CE sign is (-1)^(i+j+1).
                # Move the bracket past the remaining vertices and smaller edges.
                s = ((x & (u-1)).bit_count() + (x & (v-1)).bit_count() + 1
                     + x.bit_count() - 2 + (f & (e-1)).bit_count())
                boundary[f | e] = (-1) ** s
            data[mu][f] = boundary
    for mu, matrix in data.items():
        betti = Counter()
        by_grade = defaultdict(list)
        for f, col in matrix.items():
            j = f.bit_count()
            betti[j] += 1
            if col:
                by_grade[j].append(col)
            square = Counter()
            for h, a in col.items():
                for t, b in matrix[h].items():
                    square[t] += a*b
            assert not any(square.values())
        for j, cols in by_grade.items():
            r = rank(cols)
            betti[j] -= r
            betti[j+1] -= r
        assert min(betti.values()) >= 0
        yield mu, dict(+betti)


def path(t):
    return [(i, i+1) for i in range(t)]


def cycle(n):
    return path(n-1) + [(0, n-1)]


def flowers(lengths, arms):
    edges = []
    last = 0
    for length in lengths:
        word = [0] + list(range(last+1, last+length)) + [0]
        last += length-1
        edges += [tuple(sorted(pair)) for pair in zip(word, word[1:])]
    for length in arms:
        word = [0] + list(range(last+1, last+length+1))
        last += length
        edges += list(zip(word, word[1:]))
    return last + 1, edges


def violations(n, edges, **options):
    return {mu: b for mu, b in fibers(n, edges, **options) if len(b) >= 2}


def cycle_check():
    # Characteristic roots 1 +/- sqrt(5), power sums starting at degrees 0 and 1.
    a, b = 2, 2
    for n in range(2, 9):
        a, b = b, 2*b + 4*a
        if n < 3:
            continue
        expected = b + 2**n - 2*((2**n + 2*(-1)**n)//3)
        total = count = regular = 0
        for mu, betti in fibers(n, cycle(n), basic=False):
            assert len(betti) <= 1
            total += sum(betti.values())
            count += 1
            if min(mu) >= 1 and max(mu) <= 2:
                m = sum(mu)
                assert betti == {(m+1)//3: 1 + int(m % 3 == 0)}
                regular += 1
            else:
                assert sum(betti.values()) <= 1
        assert total == expected and regular == 2**n
        print(f'C{n}: {count} realizable weights, total Betti number {total}')


def theta(lengths):
    n, edges = 2, []
    for d in lengths:
        n, edges = ear((n, edges), 0, 1, d)
    return n, edges


def ear(graph, a, b, length):
    n, edges = graph
    word = [a] + list(range(n, n+length-1)) + [b]
    return n+length-1, edges + [tuple(sorted(uv)) for uv in zip(word, word[1:])]


def leaves(graph, roots):
    n, edges = graph
    return n+len(roots), edges + [(a, n+i) for i, a in enumerate(roots)]


def core(name):
    if name == 'K':
        return 4, list(combinations(range(4), 2))
    if name == 'F':
        return 5, path(3) + [(i, 4) for i in range(4)]
    if name == 'S':
        return 6, cycle(3) + [(v, i+3) for i, pair in enumerate(cycle(3)) for v in pair]
    if name == 'C':
        return 3, cycle(3)
    assert name[0] == 'T'
    return theta((1, 2, int(name[1:])))


def digits(xs):
    return ''.join(map(str, xs))


def trials():
    """(case name, (order, edge list), expected granularity). No isomorphism pruning."""
    from itertools import combinations_with_replacement as repeats

    # A branch off a cycle, two meeting cycles, two disjoint cycles.
    for d in (1, 2):
        yield f'fork{d}', leaves(flowers([3], [d]), [2+d]*2), False
    yield 'meeting', flowers([3, 3], []), False
    for d in (1, 2):
        n, edges = flowers([3], [d])
        edges += [(n-1+i, n-1+j) for i, j in cycle(3)]
        yield f'joined{d}', (n+2, edges), False

    # One cycle. Smaller lists follow by induced deletion.
    for counts, ok in [('300', True), ('400', False), ('210', False),
                       ('111', True), ('1111', True), ('3030', True),
                       ('10100', True), ('20100', False),
                       ('100100', True), ('101010', True)]:
        roots = [i for i, x in enumerate(counts) for _ in range(int(x))]
        n = len(counts)
        yield 'C'+counts, leaves((n, cycle(n)), roots), ok

    for ds in repeats((1, 2, 3), 3):
        if ds[1] >= 2:
            yield 'paths'+digits(ds), theta(ds), ds[:2] == (1, 2)

    # Delete a minimum-degree vertex in a block of minimum degree at least three.
    for name in ('C', 'T2', 'T3', 'K', 'F', 'S'):
        n, edges = core(name)
        for degree in range(3, n+1):
            for adj in combinations(range(n), degree):
                g = n+1, edges + [(i, n) for i in adj]
                if all(sum(i in uv for uv in g[1]) >= degree for i in range(n)):
                    yield 'vertex'+name+'-'+digits(adj), g, name == 'C'

    # Add a path with new interior to a smaller core with multiple cycles.
    for name in ['K', 'F', 'S'] + [f'T{k}' for k in range(2, 10)]:
        n, edges = core(name)
        for a, b in combinations(range(n), 2):
            if name.startswith('T'):
                long_path = [0] + list(range(3, n)) + [1]
                cuts = [j for j, v in enumerate(long_path) if v in (0, 1, a, b)]
                if any(y-x > 3 for x, y in zip(cuts, cuts[1:])):
                    continue
            for d in (2, 3):
                ok = d == 2 and ((name == 'T2' and a < 2 <= b)
                                 or (name == 'F' and (a, b) == (1, 2)))
                yield f'ear{name}-{a}-{b}-{d}', ear((n, edges), a, b, d), ok

    # First a single leaf, then every pair with allowed singletons.
    allowed = {
        'K': ({0, 1, 2, 3}, set()), 'F': ({4}, set()), 'S': (set(), set()),
        'T2': ({0, 1, 2, 3}, {(0, 2), (0, 3), (1, 2), (1, 3)}),
        'T3': ({0, 1, 3, 4}, {(0, 4), (1, 3), (3, 4)}),
        'T4': ({4}, set()), 'T5': (set(), set()), 'T6': (set(), set())
    }
    for name, (singles, pairs) in allowed.items():
        g = core(name)
        for i in range(g[0]):
            yield f'leaf{name}-{i}', leaves(g, [i]), i in singles
        for i, j in repeats(sorted(singles), 2):
            yield f'pair{name}-{i}-{j}', leaves(g, [i, j]), (i, j) in pairs
        for t in repeats(sorted(singles), 3):
            assert not all(p in pairs for p in combinations(t, 2))


def read_witnesses():
    from pathlib import Path
    result = {}
    for line in Path(__file__).with_name('witnesses.txt').read_text().splitlines():
        name, mu, record = line.split()
        assert name not in result
        ranks = dict(tuple(map(int, item.split('='))) for item in record.split(','))
        assert len(ranks) >= 2 and min(ranks.values()) > 0
        result[name] = tuple(map(int, mu)), ranks
    return result


def induced(n, edges):
    """Every nonempty induced subgraph, with duplicates harmlessly identified."""
    for bits in range(1, 1 << n):
        keep = {i: (bits & ((1 << i)-1)).bit_count()
                for i in range(n) if bits >> i & 1}
        sub = tuple(sorted((keep[i], keep[j]) for i, j in edges if i in keep and j in keep))
        yield len(keep), sub


def finite_check():
    from pathlib import Path
    import runpy
    classify = runpy.run_path(str(Path(__file__).with_name("classify.py")))["criterion"]
    cases = list(trials())
    assert len(cases) == len(set(t[0] for t in cases)) == 294
    results = read_witnesses()
    assert len(results) == 258
    subsets = set()
    for name, g, ok in cases:
        assert classify(*g) == ok, name
        if ok:
            subsets.update(induced(*g))
            continue
        mu, want = results.pop(name)
        assert len(mu) == g[0]
        assert list(fibers(*g, target=mu)) == [(mu, want)], name
    assert not results
    count = 0
    for n, edges in sorted(subsets):
        # Isolates have no basic weight and yield a one-term factor in each weight.
        if len({i for uv in edges for i in uv}) < n:
            continue
        for mu, b in fibers(n, edges):
            count += 1
            assert len(b) <= 1, (n, edges, mu, b)
    print('36 positive cases,', count, 'basic fibers on induced graphs. 258 negative witnesses.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled.')
    finite_check()
    cycle_check()
