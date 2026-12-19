from itertools import combinations, permutations, product
from collections import Counter, defaultdict


def codes(n):
    for c in product(*(range(j+1) for j in range(n))):
        if all(c[j] >= c[k] for k in range(n) for j in range(c[k],k)):
            yield c


def decode(c):
    return tuple(sum(c[i] <= j for j in range(i)) +
                 sum(c[j] > i for j in range(i+1,len(c))) for i in range(len(c)))


def pairs(n,less):
    result = []
    for i,j in combinations(range(n),2):
        occupied = 0
        for k in range(n):
            if k != i and k != j:
                col = (i < k)+(j < k)
                row = less(i,k)+less(j,k)
                occupied |= 1 << (3*col+row)
        result.append((less(i,j),occupied))
    return result


def counts(rows,pattern):
    rising,mask = pattern
    return sum(direction == rising and not (mask & cells) for direction,cells in rows)


def transport(source,target):
    a,b = defaultdict(list),defaultdict(list)
    for i,t in enumerate(source):
        a[t].append(i)
    for i,t in enumerate(target):
        b[t].append(i)
    return {i:j for t in a for i,j in zip(a[t],b[t],strict=True)}


def check(n):
    expected = {w for w in permutations(range(n))
                if not any(w[i]<w[k]<w[j] for i,j,k in combinations(range(n),3))}
    rows = []
    for c in codes(n):
        w = decode(c)
        expected.remove(w)
        code = pairs(n,lambda i,j: c[j]<=i if i<j else c[i]>j)
        assert code == pairs(n,lambda i,j: w[i]<w[j])
        rows.append(code)
    assert not expected
    groups = {}
    for p in product([False,True],range(512)):
        scores = [counts(row,p) for row in rows]
        distribution = tuple(sorted(Counter(scores).items()))
        reference = groups.setdefault(distribution,scores)
        f,g = transport(reference,scores),transport(scores,reference)
        assert all(g[f[i]] == i and scores[f[i]] == t for i,t in enumerate(reference))


if __name__ == '__main__':
    for n in range(7):
        check(n)
    print("All 1024 masks and orientations through size 6 verified")
