from functools import cache
from itertools import combinations, product
from math import comb


def normalize(w):
    letters = sorted(set(w))
    return tuple(letters.index(a) for a in w)


def transfer(p,k,n,primitive=False):
    if primitive and not n:
        return 0
    alphabet = range(k)
    targets = tuple(tuple(sub[a] for a in p)
                    for sub in combinations(alphabet,max(p)+1))

    @cache
    def visit(left, missing, residuals, prev):
        if left < missing.bit_count() or () in residuals:
            return 0
        if not left:
            return 1
        return sum(visit(left-1, missing & ~(1 << a),
                         tuple(q[1:] if q[0] == a else q for q in residuals),
                         a if primitive else None)
                   for a in alphabet if a != prev)
    return visit(n, (1<<k)-1, targets, None)


def check(n,k):
    ps = {normalize(p) for p in product(range(4), repeat=4)}
    total = runs = 0
    hits = dict.fromkeys(ps,0)
    for w in product(range(k),repeat=n):
        if len(set(w)) != k:
            continue
        total += 1
        seen = {normalize(s) for s in combinations(w,4)}
        for q in seen:
            hits[q] += 1
        if n and all(a != b for a,b in zip(w,w[1:])) and (0,1,0,1) not in seen:
            runs += 1
    for p in ps:
        assert transfer(p,k,n) == total-hits[p], (p,k,n)
    p = (0,1,0,1)
    assert transfer(p,k,n,True) == runs
    if n:
        assert sum(comb(n-1,r-1)*transfer(p,k,r,True) for r in range(1,n+1)) == total-hits[p]


if __name__ == '__main__':
    for n in range(7):
        for k in range(n+1):
            check(n,k)
    print("75 patterns by 28 alphabet/length pairs and 1212 run transform verified")
    for p in ('1122','1221','1212'):
        print(p,[sum(transfer(normalize(p),k,n) for k in range(n+1)) for n in range(7)])
