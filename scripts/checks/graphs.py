"""Small, exact tests for the open graph questions. Python 3.10+, standard library.

The graph families here are deliberately bounded. Their extrema alone cannot
establish the corresponding unrestricted conjectures.
"""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations, product
from math import comb


def distances(n, edges):
    d = [[n]*n for _ in range(n)]
    for i in range(n):
        d[i][i] = 0
    for i, j in edges:
        d[i][j] = d[j][i] = 1
    for k, row in enumerate(d):
        for i in range(n):
            a = d[i]
            via = a[k]
            for j in range(n):
                a[j] = min(a[j], via + row[j])
    return d


@cache
def rooted(n):
    """A rooted unlabeled tree is the unordered multiset of its child trees."""
    if n == 1:
        return ((),)
    options = [(i, tree) for i in range(1, n) for tree in rooted(i)]

    def choose(start, left):
        if not left:
            yield ()
        for i in range(start, len(options)):
            size, t = options[i]
            if size > left:
                break
            for rest in choose(i, left-size):
                yield (t,) + rest
    return tuple(choose(0, n-1))


def unicyclic(n):
    """Unique cycle, with rooted trees attached modulo rotation and reflection."""
    def words(left, count):
        if count == 0:
            if left == 0:
                yield ()
        else:
            for size in range(1, left-count+2):
                for tail in words(left-size, count-1):
                    for tree in rooted(size):
                        yield (tree,) + tail

    def attach(i, tree):
        nonlocal next_index
        for t in tree:
            j = next_index
            next_index += 1
            edges.append((i, j))
            attach(j, t)

    for m in range(3, n+1):
        for word in words(n, m):
            if word != min(x[i:] + x[:i] for x in (word, word[::-1]) for i in range(m)):
                continue
            edges = [(i, (i+1) % m) for i in range(m)]
            next_index = m
            for i, t in enumerate(word):
                attach(i, t)
            assert next_index == n
            yield edges


def cubic_traversals(n):
    """Cover all connected cubic graphs by numbering in order of discovery.

    For each discovered vertex expose the edges still missing from its degree.
    Already discovered neighbors are chosen explicitly. New neighbors can always
    receive the next consecutive labels. Isomorphic graphs may occur repeatedly.
    """
    degree, edges = [0]*n, []

    def visit(i, available):
        if i == n:
            yield tuple(edges)
            return
        if i == available:
            return
        need = 3-degree[i]
        options = [j for j in range(i+1, available) if degree[j] < 3]
        for used in range(need+1):
            end = available + need-used
            if end > n:
                continue
            for subset in combinations(options, used):
                nxt = subset + tuple(range(available, end))
                for j in nxt:
                    degree[j] += 1
                    edges.append((i, j))
                yield from visit(i+1, end)
                for j in nxt:
                    degree[j] -= 1
                    edges.pop()
    yield from visit(0, 1)


def chord_sets(n):
    """Cycle plus at most three chords, one choice per dihedral orbit."""
    cycle = [(i, (i+1) % n) for i in range(n)]
    chords = [(i, j) for i, j in combinations(range(n), 2) if j-i not in (1, n-1)]
    relabel = [{(i, j): tuple(sorted(((a*i+b) % n, (a*j+b) % n))) for i, j in chords}
               for a in (-1, 1) for b in range(n)]
    for k in range(4):
        for c in combinations(chords, k):
            if all(c <= tuple(sorted(p[e] for e in c)) for p in relabel):
                yield cycle + list(c)


def unresolved(n, rows):
    """A subset fails if it misses the distinguishing set of any object pair."""
    comparisons = {sum(1 << i for i, (x, y) in enumerate(zip(u, v)) if x == y)
                   for u, v in combinations(rows, 2)}
    failed = set()
    minimal = []
    for mask in sorted(comparisons, key=int.bit_count, reverse=True):
        if any(mask | z == z for z in minimal):
            continue
        minimal.append(mask)
        s = mask
        while s:
            failed.add(s)
            s = (s-1) & mask
        failed.add(0)
    tally = Counter(s.bit_count() for s in failed)
    return tuple(tally[k] for k in range(n))


@cache
def moments(counts):
    # Discovery order is uniform and independent of geometric waiting times.
    # Increment the square of total time by 2*elapsed*wait + wait**2.
    n = len(counts)
    mean = second = elapsed = Fraction(0)
    for k, count in enumerate(counts):
        chance = Fraction(count, comb(n, k))
        wait = Fraction(n, n-k)
        mean += chance*wait
        second += chance*(2*elapsed*wait + 2*wait**2 - wait)
        elapsed += wait
    return mean, second-mean**2


def statistics(n, edges, mixed_only=False):
    vertices = distances(n, edges)
    edge_rows = [[min(a, b) for a, b in zip(vertices[i], vertices[j])] for i, j in edges]
    tables = [vertices+edge_rows] if mixed_only else [vertices+edge_rows, vertices, edge_rows]
    return [moments(unresolved(n, rows)) for rows in tables]


def landmark_checks():
    n = 10
    cycle = [(i, (i+1) % n) for i in range(n)]
    baseline = statistics(n, cycle)[0][0]
    print('2612.35538 Conjecture 8.1: C10 mixed mean', baseline)
    unis = [statistics(n, g) for g in unicyclic(n)]
    assert len(unis) == 657
    assert sum(s[0][0] <= baseline for s in unis) == 1
    print('  sole minimizer among', len(unis), 'unlabeled unicyclic graphs')
    for i, model in enumerate(('mixed', 'vertex', 'edge')):
        values = [s[i][1] for s in unis]
        print('2612.35538 Question 8.6:', model, 'variance over unicyclic order 10,',
              'min', min(values), 'max', max(values))
    for label, family in [('chord orbits', chord_sets(n)), ('cubic traversals', cubic_traversals(n))]:
        means = [statistics(n, g, True)[0][0] for g in family]
        assert sum(x <= baseline for x in means) == (1 if label == 'chord orbits' else 0)
        print('2612.35538 Conjecture 8.1:', len(means), label,
              'smallest noncycle mixed mean', min(x for x in means if x > baseline))


def mobile(n, edges, rule, individual=False):
    """Maximize separation by finding covering components of the pair graph."""
    d = distances(n, edges)
    for threshold in reversed(range(n)):
        remaining = {(i, j) for i in range(n) for j in range(n) if d[i][j] >= threshold}
        while remaining:
            component = [remaining.pop()]
            for i, j in component:
                reached = {(u, v) for u, v in remaining
                           if d[i][u] <= 1 and d[j][v] <= 1 and
                           (rule == 'strong' or d[i][u]+d[j][v] == rule)}
                component.extend(reached)
                remaining -= reached
            x, y = ({t[j] for t in component} for j in (0, 1))
            if len((x & y) if individual else (x | y)) == n:
                return threshold
    raise ValueError('no covering walk')


def mobile_checks():
    path = [(i, i+1) for i in range(4)]
    assert mobile(5, path, 'strong') == 2
    assert mobile(5, path, 'strong', True) == 1
    print('2612.33132 Problems 7.1 and 7.2: P5 strong joint 2, individual 1')
    for name, n, edges, expected in [
        ('K3', 3, list(combinations(range(3), 2)), (1, 1, 1)),
        ('C4', 4, [(i, (i+1) % 4) for i in range(4)], (2, 2, 1)),
        ('G9', 9, [(i, (i+1) % 6) for i in range(6)] +
         [(6, 7), (7, 8), (8, 6), (0, 6), (2, 7), (4, 8)], (3, 2, 2))
    ]:
        actual = tuple(mobile(n, edges, x) for x in ('strong', 2, 1))
        assert actual == expected
        print('2612.33132 Problems 7.3 and 7.4:', name, 'strong/direct/Cartesian', actual)


def complement_patterns(n):
    """For n <= 7 every complement edge has degree sum <= n-3 <= 4.

    Thus any degree-three vertex forms a claw component. The remaining
    components are paths (including isolates) and cycles.
    """
    parts = [(size, 'path') for size in range(1, n+1)]
    parts += [(size, 'cycle') for size in range(3, n+1)]
    parts.append((4, 'claw'))

    def assemble(start, index):
        if start == n:
            yield []
        for i in range(index, len(parts)):
            size, shape = parts[i]
            if start+size > n:
                continue
            if shape == 'claw':
                edges = [(start, start+j) for j in (1, 2, 3)]
            else:
                edges = [(v, v+1) for v in range(start, start+size-1)]
                if shape == 'cycle':
                    edges.append((start, start+size-1))
            for tail in assemble(start+size, i):
                yield edges+tail
    for edges in assemble(0, 0):
        degrees = Counter(v for pair in edges for v in pair)
        if all(degrees[u]+degrees[v] <= n-3 for u, v in edges):
            yield set(edges)


def subcubic_trees(n):
    """All labeled subcubic trees by their Prüfer words."""
    for code in product(range(n), repeat=n-2):
        counts = Counter(code)
        if any(v > 2 for v in counts.values()):
            continue
        odd = sum(1 << v for v in range(n) if counts[v] != 1)
        left = set(range(n))
        edges = set()
        for v in code:
            leaf = min(i for i in left if not counts[i])
            edges.add(tuple(sorted((leaf, v))))
            counts[v] -= 1
            left.remove(leaf)
        edges.add(tuple(sorted(left)))
        yield odd, edges


def prescribed_checks():
    total = 0
    for n in range(2, 8):
        required = {s for s in range(1, 1 << n) if s.bit_count() % 2 == 0}
        candidates = list(subcubic_trees(n))
        for missing in complement_patterns(n):
            realizable = {s for s, edges in candidates if not (missing & edges)}
            assert required == realizable
            total += len(required)
    print('2612.41223 Question 4.2: all graphs through 7 vertices,',
          total, 'marked-set checks on complement representatives')


if __name__ == '__main__':
    mobile_checks()
    prescribed_checks()
    landmark_checks()
