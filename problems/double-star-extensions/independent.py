"""Construct directions by walking along lines. Check balanced blow-ups."""
from itertools import combinations, product


def check(t, p, a):
    copies = (2*a+1)//(p*p-2)
    n = 2*a+1+2*copies
    assert copies >= 1 and n >= copies*p*p
    pts = list(product(range(p), repeat=2))
    colors = {}
    for x, y in pts:
        for k, (u, v) in enumerate([(1, r) for r in range(p)] + [(0, 1)]):
            for d in range(1, p):
                target = ((x+d*u) % p, (y+d*v) % p)
                edge = ((x, y), target)
                assert edge not in colors
                colors[edge] = k % t
    assert len(colors) == p*p*(p*p-1)
    assert all(c == colors[y, x] for (x, y), c in colors.items())
    labels = [pts[i % len(pts)] for i in range(n)]
    for i in range(t):
        available = [{v for v, y in enumerate(labels) if u != v and colors.get((x, y), t-1) != i}
                     for u, x in enumerate(labels)]
        for u, v in combinations(range(n), 2):
            if v in available[u]:
                assert len(available[u] | available[v]) - 2 < 2*a
    print(t, 'colors on', n, 'points passed for', a, 'leaves per center')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled.')
    for args in [(3, 5, 12), (3, 5, 30), (4, 7, 51), (5, 11, 60)]:
        check(*args)
