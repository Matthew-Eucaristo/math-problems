"""Produce a 1-factorization from the five-by-five table using successive vertex splits."""
from collections import Counter, deque
from pathlib import Path
import struct
import sys


A = (512, 256, 128, 64, 32, 16, 8, 4, 2, 1)
B = (510, 250, 142, 62, 60, 0, 0, 0, 0, 0)
C = (
    (0, 126480, 72420, 31620, 30600),
    (1020, 0, 32480, 15500, 15000),
    (0, 3020, 0, 7476, 7680),
    (0, 0, 1328, 0, 2640),
    (0, 0, 840, 1080, 0),
)


def allocate(a, b, c):
    """One Counter per unordered pair of groups. A diagonal entry stores loops."""
    n = sum(b)
    assert sum(a) == n-1
    colors = [i for i, s in enumerate(b) if s]
    assert colors == list(range(len(c)))
    for i in colors:
        assert sum(c[i]) == a[i]*b[i] and c[i][i] == 0
        for j in colors:
            x = c[i][j]
            assert x >= 0 and x % 2 == 0 and x <= a[i]*b[j]
            if i != j:
                assert x+c[j][i] == b[i]*b[j]
    graph = {(i, j): Counter() for i in colors for j in colors if i <= j}
    # The high bit of old vertex f determines its color. Its factor has label f.
    first = n
    for i, count in enumerate(a):
        first -= count
        cursor = 0
        for j in colors:
            if i == j:
                continue
            half = c[i][j]//2 if b[i] else 0
            for h in range(count):
                t = half//count + int((h-cursor) % count < half % count)
                f = first+h
                if t:
                    graph[min(i, j), max(i, j)][f] = 2*t
                assert 2*t <= b[j]
                if b[j]//2 > t:
                    graph[j, j][f] = b[j]//2-t
            cursor = (cursor+half) % count
        assert cursor == 0
    for i in colors:
        deg = Counter()
        for j in colors:
            edge = graph[min(i, j), max(i, j)]
            assert sum(edge.values()) == (b[i]*(b[i]-1)//2 if i == j else b[i]*b[j])
            deg.update(edge)
            if i == j:
                deg.update(edge)
        assert all(deg[f] == b[i] for f in range(1, n))
    return graph


def select(masks, capacities, n):
    """Assign each factor to a neighboring target using augmenting paths."""
    free = (1 << n)-2  # bits 1 through n-1
    target = [-1]*n
    for start in sorted(capacities, key=lambda v: (masks[v].bit_count(), v)):
        for _ in range(capacities[start]):
            queue = deque([start])
            prev = {start: None}
            visited = 0
            while queue:
                v = queue.popleft()
                available = masks[v] & free
                if available:
                    bit = available & -available
                    free ^= bit
                    f = bit.bit_length()-1
                    while True:
                        target[f] = v
                        if v == start:
                            break
                        v, f = prev[v]
                    break
                choices = masks[v] & ~visited
                visited |= choices
                while choices:
                    bit = choices & -choices
                    choices ^= bit
                    f = bit.bit_length()-1
                    u = target[f]
                    if u not in prev:
                        prev[u] = (v, f)
                        queue.append(u)
            else:
                raise ValueError('No augmenting path')
    assert free == 0 and Counter(target[1:]) == +Counter(capacities)
    return target


def build():
    n = sum(B)
    groups = len(C)
    graph = allocate(A, B, C)
    masks = {pair: sum(1 << f for f in counts) for pair, counts in graph.items()}
    sizes = {i: B[i] for i in range(groups)}
    serial = groups
    for i in range(groups):
        while i in sizes:
            sizes[i] -= 1
            neighbors = {v: masks[i, v] for v in sizes}
            target = select(neighbors, sizes, n)
            # One new singleton. Edges to earlier singletons are now final.
            for v in sizes:
                if sizes[v] and v < groups:
                    graph[v, serial] = Counter()
                    masks[v, serial] = 0
            row = [0]*(serial-groups)
            for f in range(1, n):
                v = target[f]
                pair = (i, v)
                counts = graph[pair]
                assert counts[f] > 0
                counts[f] -= 1
                if not counts[f]:
                    del counts[f]
                    masks[pair] ^= 1 << f
                if v < groups:
                    graph[v, serial][f] = 1
                    masks[v, serial] |= 1 << f
                else:
                    assert not row[v-groups]
                    row[v-groups] = f
            if sizes[i] == 0:
                for v in sizes:
                    assert not graph[i, v] and not masks[i, v]
                    del graph[i, v], masks[i, v]
                del sizes[i]
            sizes[serial] = 1
            serial += 1
            yield struct.pack('<'+'H'*len(row), *row)
    assert not graph and not masks and serial == n+groups


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled')
    path = Path(sys.argv[1] if len(sys.argv) > 1 else 'factors.bin')
    with path.open('xb') as out:
        out.writelines(build())
    print('Wrote', path, path.stat().st_size, 'bytes')
