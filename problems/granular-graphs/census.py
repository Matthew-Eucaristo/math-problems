"""Optional regression against all one-vertex extensions of the survivors.

Requires pynauty 2.8.8.1 only for graph isomorphism. Run python3 -B census.py.
"""
from collections import defaultdict
from pathlib import Path
import runpy
import pynauty


base = Path(__file__).parent
criterion = runpy.run_path(str(base/'classify.py'))['criterion']
basic = runpy.run_path(str(base/'verify.py'))['fibers']


def key(n, edges):
    neighbors = {i: [] for i in range(n)}
    for u, v in edges:
        neighbors[u].append(v)
        neighbors[v].append(u)
    return pynauty.certificate(pynauty.Graph(n, adjacency_dict=neighbors))


def cards(n, edges):
    # Deleting the last vertex gives the already tested parent.
    for v in range(n-1):
        group = list(range(n))
        rest = [(a, b) for a, b in edges if v not in (a, b)]
        for a, b in rest:
            if group[a] != group[b]:
                group = [group[a] if g == group[b] else g for g in group]
        components = defaultdict(dict)
        for i, label in enumerate(group):
            if v != i:
                renumber = components[label]
                renumber[i] = len(renumber)
        for ids in components.values():
            yield len(ids), [(ids[a], ids[b]) for a, b in rest if a in ids]


def check():
    survivors = {1: {key(1, []): []}}
    count = 0
    for n in range(2, 11):
        passed, failed = {}, set()
        for parent in survivors[n-1].values():
            for mask in range(1, 1 << (n-1)):
                edges = parent + [(i, n-1) for i in range(n-1) if mask >> i & 1]
                code = key(n, edges)
                if code not in passed and code not in failed:
                    if (all(key(k, sub) in survivors[k] for k, sub in cards(n, edges))
                            and all(len(b) <= 1 for mu, b in basic(n, edges))):
                        passed[code] = edges
                    else:
                        failed.add(code)
                assert criterion(n, edges) == (code in passed), (n, edges)
                count += 1
        print(n, 'vertices,', len(passed), 'connected granular graphs', flush=True)
        survivors[n] = passed
    assert [len(g) for g in survivors.values()] == [1, 1, 2, 6, 13, 25, 40, 62, 94, 137]
    assert count == 71010
    print(count, 'extensions compared, including repeated isomorphism types.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled.')
    check()
