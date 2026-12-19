from collections import deque
from itertools import combinations, permutations
from random import Random


def longest_shortest(g):
    best = []
    for root in g:
        seen = {root}
        todo = deque([[root]])
        while todo:
            path = todo.popleft()
            if len(path) > len(best):
                best = path
            for w in sorted(g[path[-1]] - seen):
                seen.add(w)
                todo.append(path + [w])
        if len(seen) != len(g):
            return None
    return best


def rank(rows):
    m = [r[:] for r in rows]
    i = 0
    for j in range(len(m[0])):
        p = next((p for p in range(i, len(m)) if m[p][j]), None)
        if p is None:
            continue
        m[i], m[p] = m[p], m[i]
        for l in range(i+1, len(m)):
            if m[l][j]:
                m[l] = [m[i][j]*x - m[l][j]*y for x, y in zip(m[l], m[i])]
        i += 1
    return i


def det(m, rows, cols):
    a = [[m[i][j] for j in cols] for i in rows]
    n, divisor, sign = len(a), 1, 1
    for i in range(n-1):
        pivot = next((j for j in range(i, n) if a[j][i]), None)
        if pivot is None:
            return 0
        if pivot != i:
            a[i], a[pivot] = a[pivot], a[i]
            sign *= -1
        for j in range(i+1, n):
            for k in range(i+1, n):
                x = a[i][i]*a[j][k] - a[j][i]*a[i][k]
                assert x % divisor == 0
                a[j][k] = x // divisor
        divisor = a[i][i]
    return sign*a[-1][-1]


def passes(m, path, k):
    r = len(path)-1+k
    sample = list(range(r+1))
    if det(m, sample, sample):
        return False
    pool = sorted(set(range(len(m))) - set(path[:-1]))
    for additions in combinations(pool, k):
        core = path[:-1]+list(additions)
        if not det(m, core, core):
            continue
        rest = [u for u in pool if u not in additions]
        if all(det(m, core+[u], core+[v]) == 0 for u in rest for v in rest):
            return True
    return False


def check(n, edges):
    g = {i: set() for i in range(n)}
    for i, j in edges:
        g[i].add(j)
        g[j].add(i)
    path = longest_shortest(g)
    if path is None:
        return 0, 0
    d = len(path)-1
    total = hits = 0
    for x in range(n+1):
        m = [[len(g[i])-x if i == j else -int(j in g[i]) for j in g] for i in g]
        r = rank(m)
        for k in (1, 2):
            if d+k+2 <= n:
                assert passes(m, path, k) == (r == d+k), (g, k, x)
                total += 1
                hits += int(r == d+k)
    return total, hits


def cycle_five():
    def minor(rows, cols):
        a = b = 0
        for p in permutations(range(len(rows))):
            x = (-1)**sum(p[i] > p[j] for i, j in combinations(range(len(p)), 2))
            y = 0
            for i, j in zip(rows, p):
                d = (i-cols[j]) % 5
                if d == 0:
                    x, y = 2*x+5*y, -x-3*y
                elif d in (1, 4):
                    x, y = -x, -y
                else:
                    x = y = 0
            a, b = a+x, b+y
        return a, b
    core = [0, 1, 2]
    assert minor(core, core) != (0, 0)
    assert all(minor(core+[i], core+[j]) == (0, 0) for i in (3, 4) for j in (3, 4))
    all_four = list(combinations(range(5), 4))
    assert all(minor(i, j) == (0, 0) for i in all_four for j in all_four)


if __name__ == "__main__":
    cases = []
    for n in (4, 5):
        pairs = list(combinations(range(n), 2))
        cases.extend(check(n, (p for i, p in enumerate(pairs) if s >> i & 1))
                     for s in range(1 << len(pairs)))
    rng = Random(20261214)
    for n in range(6, 12):
        pairs = list(combinations(range(n), 2))
        for cut in range(1, n):
            cases.append(check(n, [(i, j) for i, j in pairs if i < cut <= j]))
        for _ in range(30):
            threshold = rng.random()
            cases.append(check(n, [p for p in pairs if rng.random() < threshold]))
    cycle_five()
    print(sum(x for x, _ in cases), "integer comparisons,", sum(y for _, y in cases),
          "matches and both irrational candidates on C5 verified")
