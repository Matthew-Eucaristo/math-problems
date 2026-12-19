from collections import deque
from functools import lru_cache
from itertools import combinations, permutations
from math import comb


def geodesics(adj, a, b):
    q = deque([(a, 1 << a, 0)])
    best = len(adj)
    ans = set()
    while q:
        v, seen, length = q.popleft()
        if length > best:
            break
        if v == b:
            best = length
            ans.add(seen ^ (1 << a) ^ (1 << b))
        elif length < best:
            for u in adj[v]:
                if not (seen >> u) & 1:
                    q.append((u, seen | (1 << u), length+1))
    return sorted(ans)


def shortest_by_length(adj, a, b):
    candidates = set(range(len(adj))) - {a, b}
    for count in range(len(candidates)+1):
        answer = set()
        for inside in permutations(candidates, count):
            path = (a, *inside, b)
            if all(y in adj[x] for x, y in zip(path, path[1:])):
                answer.add(sum(1 << v for v in inside))
        if answer:
            return sorted(answer)
    return []


def packs(paths, t):
    for group in combinations(paths, t):
        if all(not (a & b) for a, b in combinations(group, 2)):
            yield sum(group)


def bits(mask):
    while mask:
        first = mask & -mask
        yield first
        mask -= first


def polynomial(n, patterns):
    ps = sorted(patterns)
    zero = (0,)*(n+1)

    @lru_cache(None)
    def rec(i, req, out):
        if req & out:
            return zero
        if i == len(ps):
            left = n - (req | out).bit_count()
            return tuple(comb(left, r-req.bit_count()) if r >= req.bit_count() else 0
                         for r in range(n+1))
        yes, no = ps[i]
        full = rec(i+1, req, out)
        forbidden = rec(i+1, req | yes, out | no)
        return tuple(a-b for a, b in zip(full, forbidden))

    return rec(0, 0, 0)


def check(n, edges):
    adj = [set() for _ in range(n)]
    for a, b in edges:
        adj[a].add(b)
        adj[b].add(a)
    routes = {(1 << a) | (1 << b): geodesics(adj, a, b)
              for a, b in combinations(range(n), 2) if b not in adj[a]}
    direct = {(1 << a) | (1 << b): shortest_by_length(adj, a, b)
              for a, b in combinations(range(n), 2) if b not in adj[a]}
    assert routes == direct, (edges, routes, direct)
    if any(not paths for paths in routes.values()):
        return None
    subsets = range(1 << n)
    omega = max(x.bit_count() for x in subsets if all(x & e != e for e in routes))

    @lru_cache(None)
    def paths_left(e, x):
        possible = {0: 0}
        for interior in direct[e]:
            if interior & x:
                continue
            for mask, length in list(possible.items()):
                if not mask & interior:
                    key = mask | interior
                    possible[key] = max(possible.get(key, 0), length+1)
        return max(possible.values())

    peak = max((paths_left(e, 0) for e in routes), default=0)
    threshold = None
    answer = {}
    for k in range(peak+1):
        inside, outside = set(), set()
        for edge, paths in routes.items():
            blockers = {0}
            for support in packs(paths, k+1):
                blockers = {m | bit for m in blockers for bit in bits(support)}
            inside.update((edge | m, 0) for m in blockers)
            outside.update((m, edge) for m in blockers)
        for dual in (False, True):
            expected = [0]*(n+1)
            for x in subsets:
                if all(paths_left(e, x) > k for e in routes
                       if e & x == e or (dual and not e & x)):
                    expected[x.bit_count()] += 1
            actual = polynomial(n, inside | outside if dual else inside)
            assert actual == tuple(expected), (edges, k, dual)
            answer[k, dual] = actual
            if not dual and threshold is None and not any(actual[omega+1:]):
                threshold = k
    assert (peak == threshold) == (peak == 0 or answer[peak-1, False][omega+1] > 0)
    return peak, threshold, answer


def main():
    assert geodesics([{1, 3}, {0, 2}, {1, 4}, {0, 4}, {2, 3}], 0, 4) == [8]
    count = 0
    for n in range(1, 6):
        pairs = list(combinations(range(n), 2))
        for size in range(len(pairs)+1):
            for edges in combinations(pairs, size):
                if check(n, edges) is not None:
                    count += 1
    print(f"matched every size, both variants and every level through the peak on {count} connected graphs")
    peak, threshold, ans = check(5, [(0, 1), (0, 2), (1, 2), (2, 3), (3, 4), (0, 4)])
    assert (peak, threshold, ans[1, True]) == (2, 0, (0, 1, 1, 1, 0, 0))
    print("five-vertex example", peak, threshold, ans[1, True])


if __name__ == "__main__":
    main()
