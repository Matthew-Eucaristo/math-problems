"""Agreement and joint displacement counts. Python 3.10+, standard library."""
from collections import Counter
from itertools import product
import sys


def counts(n, m):
    if not 1 <= n <= m:
        raise ValueError("Use 1 <= cars <= spots.")
    by_r = [1]
    for t in range(n):
        nxt = [0]*(t+2)
        for r, value in enumerate(by_r):
            nxt[r] += r*value
            nxt[r+1] += (m-t)*value
        by_r = nxt
    return Counter({n-r: value for r, value in enumerate(by_r) if value})


def joint(n, m):
    rows = Counter({(0,0): 1})
    for t in range(n):
        nxt = Counter()
        for (a,b), value in rows.items():
            r = t-b
            nxt[a,b] += (m-t)*value
            nxt[a+1,b+1] += r*value
            nxt[a+1,b] += (t-r)*value
        rows = nxt
    return rows


def travel(street, prefs):
    return sorted(abs(prefs[c]-j) for j, c in enumerate(street) if c >= 0 and j != prefs[c])


def check(n,m):
    distr, by_size = Counter(), Counter()
    for pref in product(range(m),repeat=n):
        a = [-1]*m
        b = [-1]*m
        used = set()
        ok = True
        for i,x in enumerate(pref):
            if x not in used and a[x] != -1:
                ok = False
            used.add(x)
            a[x if a[x] == -1 else a.index(-1)] = i
            if b[x] != -1:
                b[b.index(-1)] = b[x]
            b[x] = i
        dx,dy = travel(a,pref), travel(b,pref)
        assert (dx == dy) == ok == (len(dx) == len(dy))
        distr[len(dx),len(dy)] += 1
        if ok:
            by_size[len(dx)] += 1
    assert distr == joint(n,m)
    assert by_size == counts(n,m)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled')
    if len(sys.argv) > 1:
        result = counts(*map(int,sys.argv[1:]))
        print(sum(result.values()), 'agreeing lists. By number displaced', dict(result))
    else:
        for m in range(1,8):
            for n in range(1,m+1):
                check(n,m)
        print('Agreement criterion, full distance multisets and both counts passed for 1 <= n <= m <= 7.')
        print('Full streets', [sum(counts(n,n).values()) for n in range(1,11)])
