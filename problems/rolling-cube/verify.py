"""Count roll words by their displacement and final orientation."""

from collections import Counter, defaultdict
from fractions import Fraction


def step(d):
    out = Counter()
    for (x, y, t, n, e), c in d.items():
        out[x + 1, y, -e, n, t] += c
        out[x - 1, y, e, n, -t] += c
        out[x, y + 1, -n, t, e] += c
        out[x, y - 1, n, -t, e] += c
    return out


def minima(d):
    by_point = defaultdict(list)
    for (x, y, *faces), c in d.items():
        by_point[x, y].append(c)
    assert max(map(len, by_point.values())) <= 12
    return sum(min(cs) for cs in by_point.values() if len(cs) == 12)


origin = (0, 0, 1, 2, 3)
d = Counter({origin: 1})
for k in range(1, 15):
    d = step(d)
    assert sum(d.values()) == 4**k
    if k % 2 == 0:
        assert d[origin] == [1, 4, 28, 232, 2108, 20464, 210432, 2286960][k // 2]
    if k == 5:
        assert minima(d) == 4
assert minima(d) == 16400296
rho = 1 - Fraction(12 * minima(d), 4**14)
assert 0 < rho < Fraction(27, 100)
print("14-step uniform packets", minima(d), "residual fraction", rho)
