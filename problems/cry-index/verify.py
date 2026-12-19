from collections import defaultdict
from functools import cache
from itertools import accumulate, combinations, permutations
from math import isqrt


def cry(w):
    n = len(w)
    cs = [sum(x > k for x in w[w.index(k)+1:]) for k in range(1, n+1)]
    gamma = [n*(n+1)//2-sum(cs)] + cs
    simple = tuple(accumulate(c-n+i for i, c in enumerate(gamma)))
    assert simple[-1] == 0 and min(simple) >= 0
    return vector_count(simple[:-1], len(intervals(n)))


@cache
def intervals(n):
    return tuple((i, j) for i, j in combinations(range(n+1), 2) if j-i > 1)


@cache
def vector_count(v, remaining):
    if remaining == 0:
        return 1
    i, j = intervals(len(v))[remaining-1]
    return sum(vector_count(v[:i]+tuple(x-t for x in v[i:j])+v[j:], remaining-1)
               for t in range(min(v[i:j])+1))


if __name__ == "__main__":
    total = 0
    for n in range(2, 7):
        groups = defaultdict(dict)
        for w in permutations(range(1, n+1)):
            core = tuple(x for x in w if x > 2)
            j = sum(x > 2 for x in w[:w.index(2)])
            count = cry(w)
            assert groups[core].setdefault(j, count) == count
            total += 1
        for core, row in groups.items():
            assert len(row) == n-1
            if n > 2:
                b = row[1]-row[0]
                assert all(row[x] == row[0]+x*b for x in range(n-1))
                if n < 6:
                    assert isqrt(8*b+1)**2 == 8*b+1
    values = [groups[3, 4, 6, 5][i] for i in range(5)]
    assert values == [16, 28, 40, 52, 64]
    assert 4*5 < 2*(values[1]-values[0]) < 5*6
    print(total, "permutations verified by positive-root enumeration")
    print("3465:", values, "common difference", values[1]-values[0])
