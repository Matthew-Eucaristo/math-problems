"""Construct prescribed subcubic trees under the nonedge condition.

Use solve(G, S) with an adjacency dictionary of integer sets on range(n).
The result is an adjacency dictionary. Run this file with assertions enabled.
"""
from collections import Counter
from itertools import combinations, permutations, product
from random import Random


def edge(T, a, b):
    assert a != b and b not in T.get(a, ())
    T.setdefault(a, set()).add(b)
    T.setdefault(b, set()).add(a)


def cut(T, a, b):
    T[a].remove(b)
    T[b].remove(a)


def chain(T, path):
    for a, b in zip(path, path[1:]):
        edge(T, a, b)


def unique_pair(G, a, b, S):
    return next(((x, y) for x in sorted(G[a] & S)
                 for y in sorted(G[b] & S) if x != y), None)


def close(G, path):
    """Close a Hamilton path given adjacent ends or sufficient degree sum."""
    if path[0] in G[path[-1]]:
        return path
    for i in range(1, len(path)):
        if path[i] in G[path[0]] and path[i-1] in G[path[-1]]:
            return path[:i] + path[i:][::-1]
    raise AssertionError("cycle closure")


def one_path(G, S, path):
    """Wang and Wu, Lemma 2.3. A path through every unmarked vertex."""
    if not path:
        return [0, min(G[0])]
    a, b = path[0], path[-1]
    ends = unique_pair(G, a, b, S)
    if ends:
        return [ends[0], *path, ends[1]]
    if len(path) >= 3:
        path = close(G, path)
        for i, v in enumerate(path):
            ends = unique_pair(G, v, path[i-1], S)
            if ends:
                return [ends[0], *path[i:], *path[:i], ends[1]]
    i, j, ends = next((i, j, e) for i, j in combinations(range(len(path)), 2)
                      if (e := unique_pair(G, path[i], path[j], S)))
    if len(path) == 2:
        return [ends[0], *path, ends[1]]
    # Break the edges to the two successors and pass through an auxiliary vertex.
    H = {v: adj.copy() for v, adj in G.items()}
    edge(H, path[i], -1)
    edge(H, path[j], -1)
    P = path[i+1:j+1] + [-1] + path[:i+1][::-1] + path[j+1:][::-1]
    C = close(H, P)
    m = C.index(-1)
    W = C[m+1:] + C[:m]
    if W[0] != path[i]:
        W.reverse()
    assert (W[0], W[-1]) == (path[i], path[j])
    return [ends[0], *W, ends[1]]


def reduce_cover(G, paths):
    """One improvement from Lemma 2.2. Return None at a stable cover."""
    for i, j in permutations(range(len(paths)), 2):
        for A in (paths[i], paths[i][::-1]):
            for B in (paths[j], paths[j][::-1]):
                u, v = A[0], B[0]
                rest = [p for k, p in enumerate(paths) if k not in (i, j)]
                if u in G[v]:
                    return rest + [A[::-1] + B]
                for k in range(1, len(A)-1):
                    if A[k+1] in G[u] and A[k] in G[v]:
                        return rest + [A[k+1:][::-1] + A[:k+1] + B]
                for m, C in enumerate(rest):
                    for P in (C, C[::-1]):
                        for k in range(len(P)-1):
                            if P[k] in G[u] and P[k+1] in G[v]:
                                return rest[:m] + rest[m+1:] + [
                                    P[:k+1] + A, B[::-1] + P[k+1:]]
    return None


def children(T, root):
    order = [root]
    parent = {root: None}
    sons = {v: [] for v in T}
    for v in order:
        for w in sorted(T[v]):
            if w != parent[v]:
                assert w not in parent
                parent[w] = v
                sons[v].append(w)
                order.append(w)
    assert len(order) == len(T)
    return sons


def insert(G, T, p, y):
    """Try to add y as a leaf and increase only p's old degree by one."""
    assert y not in T
    if p in G[y]:
        edge(T, p, y)
        return True
    sons = children(T, p)
    for v in sorted(G[y] & T.keys()):
        for q in sons[v]:
            if q in G[p]:
                cut(T, v, q)
                edge(T, p, q)
                edge(T, v, y)
                return True
    return False


def seed(G, S, stats):
    """Wang and Wu, Proposition 2.4, with a simple exhaustive merger search."""
    paths = [[v] for v in G if v not in S]
    while (new := reduce_cover(G, paths)) is not None:
        paths = new
    T = {}
    if len(paths) < 2:
        stats['path'] += 1
        chain(T, one_path(G, S, paths[0] if paths else []))
        return T
    stats['cover'] += 1
    marks = []
    for P in paths:
        chain(T, P)
        marks.append([P[0], P[-1]])
    free = S.copy()
    while len(marks) >= 3:
        choice = next(((I, triple, min(N))
                       for I in combinations(range(len(marks)), 3)
                       for triple in product(*(marks[i] for i in I))
                       if (N := free.intersection(*(G[v] for v in triple)))), None)
        if not choice:
            break
        I, triple, c = choice
        free.remove(c)
        merged = []
        for i, u in zip(I, triple):
            edge(T, c, u)
            marks[i].remove(u)
            merged.extend(marks[i])
        marks = [M for i, M in enumerate(marks) if i not in I] + [merged]
        stats['triple'] += 1
    assert 1 <= len(marks) <= 3
    pairs = [(marks[0].pop(), M.pop()) for M in marks[1:]]
    while True:
        choice = next(((i, p, min(G[p] & free))
                       for i, (a, b) in enumerate(pairs)
                       for p in sorted(G[a] & G[b] & free) if G[p] & free), None)
        if not choice:
            break
        i, p, x = choice
        a, b = pairs.pop(i)
        chain(T, [a, p, b])
        edge(T, p, x)
        free -= {p, x}
    pending = []
    for a, b in pairs:
        p = min(G[a] & G[b] & free)
        free.remove(p)
        chain(T, [a, p, b])
        pending.append(p)
    for u in sorted(sum(marks, []), key=lambda v: (len(G[v] & S), v)):
        x = min(G[u] & free)
        edge(T, u, x)
        free.remove(x)
    for p in pending:
        z = min(free)
        free.remove(z)
        if not insert(G, T, p, z):
            raise AssertionError("connector insertion")
        stats['connector'] += 1
    return T


def check(G, S, T):
    """Independently peel leaves. Check the vertex set, edges and degrees."""
    assert G.keys() - S <= T.keys() <= G.keys() and len(T) >= 2
    for a, adj in T.items():
        assert adj <= G[a] and all(a in T[b] for b in adj)
        assert len(adj) in ((1, 3) if a in S else (2,))
    H = {v: N.copy() for v, N in T.items()}
    stack = [v for v, N in H.items() if len(N) == 1]
    while len(H) > 1:
        v = stack.pop()
        u, = H.pop(v)
        H[u].remove(v)
        if len(H[u]) == 1:
            stack.append(u)
    assert list(H.values()) == [set()]


def finish(G, S, T, stats):
    """Only the current leaves, branches and omitted vertices are needed."""
    while True:
        check(G, S, T)
        R = G.keys() - T.keys()
        if not R:
            return T
        assert len(R) >= 2 and len(R) % 2 == 0
        L = sorted(a for a in T if len(T[a]) == 1)
        linked = [a for a in L if G[a] & R]
        if not linked:
            y, z = sorted(R)[:2]
            if not (insert(G, T, L[0], y) and insert(G, T, L[0], z)):
                raise AssertionError("two insertions")
            stats['unlinked'] += 1
            continue
        # Try the direct and one-edge insertion at every linked leaf.
        found = False
        for a in linked:
            z = min(R & G[a])
            for y in sorted(R - {z}):
                if insert(G, T, a, y):
                    edge(T, a, z)
                    stats['grow'] += 1
                    found = True
                    break
            if found:
                break
        if found:
            continue
        # Every leaf sees at most one omitted vertex. If an omitted vertex has
        # no leaf neighbor, the preceding insertion scan must have succeeded.
        assert all(len(G[a] & R) == 1 for a in linked)
        assert all(G[y].intersection(L) for y in R)
        a = linked[0]
        sons = children(T, a)
        c = next(v for v in sorted(T) if len(T[v]) == 3 and
                 not G[v] & R and all(w in G[a] for w in sons[v]))
        p, q = sons[c]
        for w in (p, q):
            cut(T, c, w)
            edge(T, a, w)
        assert sum(len(N) == 1 and bool(G[v] & R) for v, N in T.items()) == len(linked)-1
        stats['transfer'] += 1


def ore(G):
    return all(v in G[u] or len(G[u]) + len(G[v]) >= len(G)+1
               for u, v in combinations(G, 2))


def solve(G, S, stats=None):
    S = set(S)
    if stats is None:
        stats = Counter()
    assert G.keys() == set(range(len(G))) and len(G) >= 2
    assert all(u not in N and all(u in G[v] for v in N) for u, N in G.items())
    assert S and S <= G.keys() and len(S) % 2 == 0 and ore(G)
    return finish(G, S, seed(G, S, stats), stats)


def example():
    # Path 4--5--6--7--8--9--10 with two leaves at either end.
    T = {}
    chain(T, list(range(4, 11)))
    for i in range(4):
        edge(T, i, 4 if i < 2 else 10)
    G = {v: set(range(13)) - {v} for v in range(13)}
    for y, A in [(11, {0, 1}), (12, {2, 3})]:
        for v in set(range(11)) - A - {6, 7, 8}:
            cut(G, v, y)
    for u, blocked in [(0, (7, 8, 9)), (1, (7, 8, 9)),
                       (2, (5, 6, 7)), (3, (5, 6, 7))]:
        for v in blocked:
            cut(G, u, v)
    return G, {0, 1, 2, 3, 4, 10, 11, 12}, T


def key(H):
    """Exact isomorphism key. Refine colors, then try all in-class orders."""
    colors = [len(N) for N in H]
    while True:
        labels = [(c, tuple(sorted(colors[w] for w in N))) for c, N in zip(colors, H)]
        ids = {v: i for i, v in enumerate(sorted(set(labels)))}
        refined = list(map(ids.get, labels))
        if refined == colors:
            break
        colors = refined
    blocks = [[v for v, t in enumerate(colors) if t == c] for c in range(len(ids))]
    # A block of twins needs no permutations.
    def twins(B):
        return all(H[u]-{v} == H[v]-{u} for u, v in combinations(B, 2))
    def encode(order):
        return tuple(j in H[i] for i, j in combinations(order, 2))
    return min(encode(sum(groups, ())) for groups in product(
        *[([tuple(B)] if twins(B) else permutations(B)) for B in blocks]))


def representatives(n):
    """Grow complements with endpoint degree sums at most n-3 on edges."""
    level = [[]]
    for i in range(n):
        new = {}
        for H in level:
            for size in range(min(i, max(0, n-4)) + 1):
                for N in combinations(range(i), size):
                    K = [A.copy() for A in H] + [set(N)]
                    for a in N:
                        K[a].add(i)
                    if all(len(K[a])+len(K[b]) <= n-3 for a in N for b in K[a]):
                        new[key(K)] = K
        level = list(new.values())
    for H in level:
        yield {i: set(range(n)) - {i} - N for i, N in enumerate(H)}


def cross_check(G, S, T):
    """Verify independently by stripping and decoding the Prüfer word."""
    # Use a flat edge list. Check each decoded edge against the input graph.
    n = len(G)
    edges = {tuple(sorted((v, w))) for v in T for w in T[v]}
    left = set(range(n))
    word = []
    for _ in range(n-2):
        counts = Counter(v for e in edges for v in e)
        x = min(v for v in left if counts[v] == 1)
        e = next(e for e in edges if x in e)
        word.append(sum(e)-x)
        left.remove(x)
        edges.remove(e)
    assert edges == {tuple(sorted(left))}
    counts = Counter(word)
    assert max(counts.values(), default=0) <= 2
    assert {i for i in range(n) if counts[i] != 1} == S
    left = set(range(n))
    for y in word:
        x = min(v for v in left if not counts[v])
        assert x in G[y] and x in T[y] and y in T[x]
        counts[y] -= 1
        left.remove(x)
    x, y = left
    assert x in G[y] and x in T[y] and y in T[x]



def stalled():
    """All four-leaf shapes through 11 tree vertices, two omitted vertices.

    Enumerate saturated ambient graphs where every one-edge leaf insertion
    fails, with one omitted neighbor per leaf and balance two on either side.
    Omitted vertices see no branching vertices. Permitting their mutual edge
    only helps the degree condition and does not change the insertion tests.
    """
    possible = passed = exceptional = 0
    for m in range(6):
        # Each edge of a double star gets a chain of subdivision vertices.
        for bars in combinations(range(m+4), 4):
            ends = (-1, *bars, m+4)
            sizes = [b-a-1 for a, b in zip(ends, ends[1:])]
            if sizes[0] > sizes[1] or sizes[2] > sizes[3] or sizes[:2] > sizes[2:4]:
                continue
            T = {}
            start = 6
            for (a, b), length in zip([(0,4), (1,4), (2,5), (3,5), (4,5)], sizes):
                chain(T, [a, *range(start, start+length), b])
                start += length
            y, z = start, start+1
            V = set(range(start+2))
            S = set(range(6)) | {y, z}
            # Independently compute children via unique paths to the four roots.
            parent = {}
            for u in range(4):
                dist = {u: 0}
                for d in range(len(T)):
                    for v in T:
                        if v not in dist and any(dist.get(w) == d for w in T[v]):
                            dist[v] = d+1
                for v in T.keys() - {u}:
                    parent[u, v], = (w for w in T[v] if dist[w] < dist[v])
            for mate in (1, 2, 3):
                A = {0, mate}
                B = set(range(4)) - A
                for pattern in product(range(4), repeat=m):
                    possible += 1
                    Y = A | {i for i, bits in enumerate(pattern, 6) if bits & 1}
                    Z = B | {i for i, bits in enumerate(pattern, 6) if bits & 2}
                    G = {v: V - {v} for v in V}
                    for v in T.keys() - Y:
                        cut(G, y, v)
                    for v in T.keys() - Z:
                        cut(G, z, v)
                    for (u, x), p in parent.items():
                        if p in (Z if u in A else Y) and x in G[u]:
                            cut(G, u, x)
                    if not ore(G) or any(not T[v] <= G[v] for v in T):
                        continue
                    stats = Counter()
                    result = finish(G, S, {v: N.copy() for v, N in T.items()}, stats)
                    cross_check(G, S, result)
                    assert stats['transfer'] and stats['grow'] == 1
                    exceptional += len(Y)+len(Z)+2 < len(V)+1
                    passed += 1
    print(possible, 'assignments,', passed, 'stalled tests passed,',
          exceptional, 'with a deficient omitted pair.')
    assert exceptional > 0


def special_cases():
    G = {i: set(range(10)) - {i} for i in range(10)}
    for a, b in product(range(3), range(3, 6)):
        cut(G, a, b)
    for a, b in combinations(range(6, 10), 2):
        cut(G, a, b)
    S = set(range(6, 10))
    stats = Counter()
    cross_check(G, S, solve(G, S, stats))
    assert stats['connector'] == 1
    G = {i: set(range(9)) - {i} for i in range(9)}
    for a, b in product(range(4), (6, 7)):
        cut(G, a, b)
    T = {}
    for a, b in [(0, 4), (1, 4), (4, 8), (8, 5), (5, 2), (5, 3)]:
        edge(T, a, b)
    assert ore(G)
    S = set(G)-{8}
    cross_check(G, S, finish(G, S, T, stats))
    assert stats['unlinked'] == 1
    print('Connector correction and two insertions at an unlinked leaf passed.')


def run():
    special_cases()
    stalled()
    G, S, T = example()
    assert ore(G) and 12 in G[11] and len(G[11])+len(G[12]) == 12
    data = Counter()
    cross_check(G, S, finish(G, S, T, data))
    assert data == {'transfer': 1, 'grow': 1}
    print('Order 13 example passed. One transfer, then one extension.')
    stats = Counter()
    total = outside = 0
    for n in range(2, 9):
        reps = cases = 0
        for G in representatives(n):
            reps += 1
            for k in range(2, n+1, 2):
                for group in combinations(G, k):
                    S = set(group)
                    cross_check(G, S, solve(G, S, stats))
                    outside += any(len(G[a])+len(G[b]) < n+1
                                   for a, b in combinations(S, 2))
                    cases += 1
        total += cases
        print('order', n, 'graphs', reps, 'sets', cases)
    print(total, 'cases, including', outside, 'outside Theorem 1.2.')
    rng = Random(41223)
    for i in range(360):
        n = rng.randrange(9, 47)
        G = {v: set(range(n)) - {v} for v in range(n)}
        if i % 3:
            E = list(combinations(G, 2))
            rng.shuffle(E)
            if i % 3 == 1:
                E.sort(key=lambda e: min(e))
            for a, b in E:
                cut(G, a, b)
                if any(len(G[v]) + len(G[w]) < n+1
                       for v in (a, b) for w in G.keys() - G[v] - {v}):
                    edge(G, a, b)
        else:
            # An independent set just below half the order stresses the cover.
            for a, b in combinations(range((n-1)//2), 2):
                cut(G, a, b)
        S = (set(range((n-1)//2, n)) if not i % 3 else
             set(rng.sample(range(n), 2*rng.randint(1, n//2))))
        if len(S) % 2:
            S.add(0)
        cross_check(G, S, solve(G, S, stats))
    print('360 seeded cases passed.', sorted(stats.items()))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled')
    run()
