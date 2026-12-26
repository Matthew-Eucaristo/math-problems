"""Exact stability thresholds by color partitions, checked by labeled BFS."""
from collections import Counter
from functools import cache
from itertools import combinations, permutations, product


def matching(edges):
    if not edges:
        return 0
    x, y = edges[0]
    return max(matching(edges[1:]),
               1 + matching([e for e in edges if x not in e and y not in e]))


def canonical(pair):
    labels = {}
    return tuple(labels.setdefault(v, len(labels)) for v in pair)


def partitions(n, adj):
    # Each block is named by its order of first occurrence on the two copies.
    def visit(p, r):
        if len(p) == 2*n:
            yield p
            return
        i = len(p) % n
        offset = len(p) - i
        forbidden = {p[offset+j] for j in adj[i] if j < i}
        for c in range(min(n, r+1)):
            if c not in forbidden:
                yield from visit(p+(c,), max(r, c+1))
    yield from visit((), 0)


def budgets(n, edges):
    """Return for each k=1..n whether diam <= L-1 and whether diam <= L.

    Both booleans are False for empty or disconnected reconfiguration graphs.
    """
    adj = [set() for _ in range(n)]
    for x, y in edges:
        adj[x].add(y)
        adj[y].add(x)
    limit = n + matching(edges)
    need, moves, sizes = {}, {}, {}
    for p in partitions(n, adj):
        r = 1+max(p)
        sizes[p] = r
        need[p] = r if p[:n] == p[n:] else n+1
        moves[p] = []
        for i in range(n):
            forbidden = {p[j] for j in adj[i]} | {p[i]}
            for c in range(min(n, r+1)):
                if c not in forbidden:
                    nxt = canonical(p[:i]+(c,)+p[i+1:])
                    moves[p].append((max(r, c+1), nxt))

    def all_reachable():
        return [bool(active := [need[p] for p in need if sizes[p] <= k])
                and max(active) <= k for k in range(1, n+1)]

    short = all_reachable()
    for length in range(1, limit+1):
        before = need.copy()
        for p in moves:
            for step, q in moves[p]:
                need[p] = min(need[p], max(step, before[q]))
        if length == limit-1:
            short = all_reachable()
    return list(zip(short, all_reachable()))


def threshold(n, edges):
    flags = budgets(n, edges)
    return 1+max([0]+[k for k, state in enumerate(flags, 1) if state != (False, True)])


@cache
def feedback(out):
    """Minimum number of vertices deleted to leave a directed acyclic graph."""
    n = len(out)
    for size in range(n+1):
        for s in combinations(range(n), size):
            left = set(range(n)).difference(s)
            while left:
                sinks = {i for i in left if not left.intersection(out[i])}
                if not sinks:
                    break
                left -= sinks
            if not left:
                return size


def distance_formula(n, edges, a, b):
    out = [[] for _ in range(n)]
    for i, j in edges:
        if b[i] == a[j]:
            out[i].append(j)
        if b[j] == a[i]:
            out[j].append(i)
    return sum(x != y for x, y in zip(a, b)) + feedback(tuple(map(tuple, out)))


def direct(n, edges, k):
    # Construct the full labeled graph. Use one BFS root per color symmetry
    # class, retaining every target, including differently named colors.
    states = {p for p in product(range(k), repeat=n) if all(p[i] != p[j] for i, j in edges)}
    if not states:
        return None, 0
    neighbors = {}
    for p in states:
        row = []
        for i in range(n):
            for c in range(k):
                if c != p[i] and (q := p[:i]+(c,)+p[i+1:]) in states:
                    row.append(q)
        neighbors[p] = row
    diameter = pairs = 0
    for a in states:
        if canonical(a) != a:
            continue
        dist, queue = {a: 0}, [a]
        for p in queue:
            for b in neighbors[p]:
                if b not in dist:
                    dist[b] = dist[p]+1
                    queue.append(b)
        if len(dist) != len(states):
            assert k <= n
            return None, 0
        if k == n+1:
            for b in states:
                assert dist[b] == distance_formula(n, edges, a, b)
            pairs += len(states)
        diameter = max(diameter, max(dist.values()))
    return diameter, pairs


def graphs(n):
    pairs = list(combinations(range(n), 2))
    seen = set()
    for mask in range(1 << len(pairs)):
        edges = [e for i, e in enumerate(pairs) if mask >> i & 1]
        if tuple(edges) in seen:
            continue
        for p in permutations(range(n)):
            seen.add(tuple(sorted(tuple(sorted((p[i], p[j]))) for i, j in edges)))
        yield edges


def rotate(b, missing):
    """Tours for bijective endpoints, with initial color i at vertex i."""
    n = len(b)
    a, tour, cycles = list(range(n)), [], []
    todo = set(a)
    while todo:
        i = min(todo)
        cyc = []
        while i in todo:
            todo.remove(i)
            cyc.append(i)
            i = b[i]
        if len(cyc) > 1:
            cycles.append(cyc)

    def put(i, color):
        assert color != a[i]
        a[i] = color
        assert all(a[x] != a[y] or (x, y) in missing for x, y in combinations(range(n), 2))
        tour.append(i)

    def free_pass(c, spare):
        put(c[0], spare)
        for t in reversed(c[1:]):
            put(t, b[t])
        put(c[0], b[c[0]])

    def start(c, i):
        return c[c.index(i):]+c[:c.index(i)]

    broken, intact = [], []
    for c in cycles:
        gap = next((i for i in c if tuple(sorted((i, b[i]))) in missing), None)
        if gap is None:
            intact.append(c)
        else:
            broken.append(start(c, gap))
    if broken:
        for c in broken:
            put(c[0], b[c[0]])
            while intact:
                free_pass(intact.pop(), c[0])
            for i in reversed(c[1:]):
                put(i, b[i])
    elif intact:
        x, y = min(missing)
        hits = [c for c in intact if x in c or y in c]
        if not hits:
            put(x, a[y])
            for c in intact:
                free_pass(c, x)
            put(x, x)
        else:
            for j, c in enumerate(hits):
                i, h = (x, y) if x in c else (y, x)
                put(i, a[h])
                if not j:
                    for d in intact:
                        if d not in hits:
                            free_pass(d, i)
                for v in reversed(start(c, i)[1:]):
                    put(v, b[v])
                    if v == h:
                        put(i, a[h])
                put(i, b[i])
    assert tuple(a) == tuple(b)
    return len(tour)


if __name__ == "__main__":
    assert __debug__
    tests = pairs = tours = 0
    for n in range(1, 6):
        every = set(combinations(range(n), 2))
        histogram = Counter()
        for edges in graphs(n):
            target = n+matching(edges)
            complete = len(edges) == len(every)
            if n <= 4:
                flags = budgets(n, edges)
                histogram[threshold(n, edges)] += 1
            for k in range(1 if n <= 4 else n, n+2):
                d, checked = direct(n, edges, k)
                pairs += checked
                tests += 1
                if n <= 4 and k <= n:
                    assert flags[k-1] == (d is not None and d < target,
                                          d is not None and d <= target)
                if k > n or (k == n and not complete):
                    assert d == target, (n, edges, k, d, target)
            if not complete:
                missing = every.difference(edges)
                for b in permutations(range(n)):
                    assert rotate(b, missing) <= target
                    tours += 1
        print(n, 'vertices. Threshold histogram' if histogram else 'vertices.',
              sorted(histogram.items()) if histogram else 'Boundary palettes checked.')
    # Force the long unbroken-cycle case with a single missing edge.
    for n in (6, 7, 8):
        for b in permutations(range(n)):
            assert rotate(b, {(0, 1)}) <= n+n//2
            tours += 1
    assert threshold(4, [(0, 1), (1, 2), (2, 3)]) == 3
    assert threshold(4, [(0, 1), (0, 2), (0, 3)]) == 4
    print(tests, 'graph/palette tests,', pairs, 'ordered distances,', tours, 'permutation tours.')
