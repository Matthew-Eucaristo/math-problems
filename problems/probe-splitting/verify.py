"""Independent tests. One-based positions throughout. No external packages."""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations, product


@lru_cache(None)
def trees(a, b):
    # Build every ordered full binary tree and read each operation's right end.
    if a == b:
        return ((),)
    return tuple(l + (b,) + r for j in range(a, b)
                 for l in trees(a, j) for r in trees(j+1, b))


def graph(starts, family):
    domains = [set(col) for col in zip(*family)]
    groups = [{s} for s in starts]
    for i, j in combinations(range(len(starts)), 2):
        if any(starts[j] < u < v for u in domains[i] for v in domains[j]):
            a, b = (next(g for g in groups if s in g)
                    for s in (starts[i], starts[j]))
            if a != b:
                groups.remove(b)
                a.update(b)
    return sorted(tuple(sorted(g)) for g in groups if len(g) > 1)


def edge_lists(n, allowed, odd=frozenset()):
    """Search the product of individual allowed sets, testing crossings directly."""
    def visit(t, edges):
        if t == len(starts):
            if all(edges.count(u) % 2 == (u in odd) for u in range(2, n)):
                yield edges
            return
        i = starts[t]
        for v in allowed[i]:
            if not any(i < u < v for u in edges):
                yield from visit(t + 1, edges + (v,))
    starts = sorted(allowed)
    return set(visit(0, ()))


def exhaustive():
    count = 0
    for n in range(2, 8):
        by_sign = defaultdict(list)
        for e in trees(1, n):
            # The sign of leaf t is determined by its containing right subtrees.
            sign = tuple(sum(u >= t for u in e[:t-1]) % 2 for t in range(1, n+1))
            by_sign[sign].append(e)
        seen = set()
        best = 0
        for lists in by_sign.values():
            retained = tuple(i for i in range(1, n-1) if lists[0].count(i+1) % 2 == 0)
            seen.add(retained)
            projected = {tuple(e[i-1] for i in retained) for e in lists}
            assert projected == edge_lists(n, {i: range(i+1, n+1) for i in retained})
            assert len(projected) == len(lists)
            starts = tuple(range(1, n))
            initial = len(graph(starts, lists))
            for word in product(range(3), repeat=n):
                count += 1
                c = (None,) + word
                fibers = defaultdict(list)
                for e in lists:
                    fibers[tuple(c[i] == c[u] for i, u in enumerate(e, 1))].append(e)
                for f in fibers.values():
                    if len(f) >= 2**(best + initial + 1):
                        best = max(best, len(graph(starts, f)) - initial)
        assert len(seen) == 2**(n-2)
        assert best == max(0, n//3-1)
    print(count, "pure sign-class and labeled coloring cases through length 7")


def mixed():
    count = 0
    for n in range(2, 8):
        for ops in product(range(2), repeat=n-1):
            starts = [i for i, op in enumerate(ops, 1) if op]
            classes = defaultdict(set)
            for e in trees(1, n):
                row = tuple(e[i-1] for i in starts)
                signs = tuple(sum(u >= t and i < t for i, u in zip(starts, row)) % 2
                              for t in range(1, n+1))
                classes[signs].add(row)
            for family in classes.values():
                e = next(iter(family))
                retained = [i for i in starts if i < n-1 and e.count(i+1) % 2 == 0]
                projected = {tuple(r[starts.index(i)] for i in retained) for r in family}
                odd = {t for t in range(2, n) if t-1 not in starts and e.count(t) % 2}
                assert projected == edge_lists(n, {i: range(i+1, n+1) for i in retained}, odd)
                assert len(projected) == len(family)
                count += 1
                if len(family) < 4 or len(retained) < 4:
                    continue
                initial = len(graph(starts, family))
                for word in product(range(3), repeat=n):
                    c = (None,) + word
                    fibers = defaultdict(list)
                    for row in family:
                        fibers[tuple(c[i] == c[u] for i, u in zip(starts, row))].append(row)
                    for f in fibers.values():
                        if len(f) >= 4:
                            assert len(graph(starts, f)) - initial <= max(0, n//3-1)
    print(count, "operator and sign classes through length 7")


def assignments(pairs):
    order = sorted(s for p, _ in pairs for s in p)
    return {tuple(dict(row)[s] for s in order) for row in
            ([(i, e) for ((a, b), _), e in zip(pairs, choice) for i in (a, b)]
             for choice in product(*(opts for _, opts in pairs)))}


def nested(k):
    n = 3*k
    c = {1: 0, 2: 0, 3: 1, n-2: 1, n-1: 0, n: 2}
    pairs = [((1, 2), (3, n)), ((3, n-2), (n-1, n))]
    equal = set()
    for i in range(1, k-1):
        a, b = 3+i, n-2-2*i
        c[a] = c[b+1] = i % 2
        c[b] = 1-i % 2
        equal.add(a)
        pairs.append(((a, b), (b+1, b+2)))
    starts = sorted(s for p, _ in pairs for s in p)
    assert set(c) == set(range(1, n+1))
    # Enumerate all consistent stack trajectories, without presuming the pairs.
    def visit(t, stack, edges):
        if t > n:
            if not stack:
                yield tuple(dict(edges)[s] for s in starts)
            return
        for r in range(len(stack), -1, -2):
            if any((c[s] == c[t]) != (s in equal) for s in stack[r:]):
                break
            pending = stack[:r] + ((t,) if t in starts else ())
            yield from visit(t+1, pending, edges + tuple((s, t) for s in stack[r:]))
    lists = set(visit(1, (), ()))
    assert lists == assignments(pairs)
    assert graph(starts, lists) == sorted(p for p, _ in pairs)
    return len(lists)


def history(n):
    k = (n-2)//2
    pairs = [((2*i-1, 2*i), (2*i+1, n)) for i in range(1, k+1)]
    allowed = {s: set(opts) for p, opts in pairs for s in p}
    for i in range(1, k):
        for s in (2*i, 2*i+1):
            allowed[s].add(2*i+2)
    starts = sorted(allowed)
    before = edge_lists(n, allowed)
    assert graph(starts, before) == [tuple(starts)]
    after = {e for e in before if all(u == n or u % 2 for u in e)}
    assert after == assignments(pairs)
    assert graph(starts, after) == [p for p, _ in pairs]
    return len(before)


if __name__ == "__main__":
    exhaustive()
    mixed()
    print(sum(nested(k) for k in range(2, 10)), "nested lists for 2 through 9 pairs")
    print(sum(history(n) for n in range(6, 18)), "pre-probe lists for lengths 6 through 17")
