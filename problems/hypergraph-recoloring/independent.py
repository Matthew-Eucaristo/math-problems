"""Check stable formulas against labeled recoloring graphs, enumerated by BFS."""
from collections import Counter, deque
from itertools import combinations, product
from pathlib import Path
import runpy

theory = runpy.run_path(str(Path(__file__).with_name('verify.py')))


def clutters(n):
    subsets = [e for r in range(2, n+1) for e in combinations(range(n), r)]

    def generate(i, old):
        if i == len(subsets):
            yield tuple(old)
            return
        yield from generate(i+1, old)
        if all(not set(e) <= set(subsets[i]) for e in old):
            yield from generate(i+1, old+[subsets[i]])

    yield from generate(0, [])


def compress(colors):
    labels = []
    for c in colors:
        if c not in labels:
            labels.append(c)
    return tuple(labels.index(c) for c in colors)


def check(n, edges, k, compare=False):
    legal = [p for p in product(range(k), repeat=n)
             if all(len({p[i] for i in e}) > 1 for e in edges)]
    if not legal:
        return None, 0
    graph = {x: [] for x in legal}
    for x in legal:
        for i in range(n):
            for c in range(k):
                y = x[:i]+(c,)+x[i+1:]
                if x != y and y in graph:
                    graph[x].append(y)
    largest = 0
    checked = 0
    for start in legal:
        if compress(start) != start:
            continue
        dist = {start: 0}
        q = deque([start])
        while q:
            x = q.popleft()
            for y in graph[x]:
                if y not in dist:
                    dist[y] = dist[x]+1
                    q.append(y)
        if len(dist) != len(legal):
            return None, 0
        largest = max(largest, max(dist.values()))
        if compare:
            for end, d in dist.items():
                if compress(start+end) != start+end:
                    continue
                path = theory['walk'](start, end, edges, k)
                assert len(path) == d+1
                assert all(y in graph[x] for x, y in zip(path, path[1:]))
                checked += 1
    return largest, checked


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled.')
    pairs = tests = cases = 0
    for n in range(1, 5):
        summary = Counter()
        for h in clutters(n):
            ds = []
            for k in range(1, n+2):
                diam, extra = check(n, h, k, k == n+1)
                ds.append(diam)
                pairs += extra
                tests += 1
            stable = ds[-1]
            assert stable is not None and n <= stable <= n+n//2
            complete = len([e for e in h if len(e) == 2]) == n*(n-1)//2
            assert (ds[n-1] != stable) == complete
            threshold = 1+max([j+1 for j, d in enumerate(ds) if d != stable], default=0)
            assert (stable, threshold) == theory['parameters'](n, h)
            summary[stable, threshold] += 1
            cases += 1
        print(n, 'vertices, counts by diameter and threshold', dict(sorted(summary.items())), flush=True)
    print(cases, 'families,', tests, 'palette tests,', pairs, 'shortest walks', flush=True)
    extra = 0
    for n in range(2, 7):
        for r in range(2, n+1):
            d, t = theory['uniform'](n, r)
            for k in (t-1, t):
                if k**n <= 50000:
                    h = tuple(combinations(range(n), r))
                    found, _ = check(n, h, k)
                    assert (found == d) == (k == t)
                    extra += 1
    print(extra, 'uniform palette tests')
