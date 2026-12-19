from itertools import combinations, permutations, product
from math import lcm


def e(x, y):
    return min(x,y),max(x,y)


def cycle(seq):
    return frozenset(e(x,y) for x,y in zip(seq,seq[1:]+seq[:1]))


def image(edges, f):
    return frozenset(e(f[x],f[y]) for x,y in edges)


def interlace(p, q):
    a,b = p
    c,d = q
    return a < c < b < d or c < a < d < b


def group_type(group):
    def order(f):
        z = 1
        for i in range(len(f)):
            t,j = 1,f[i]
            while i != j:
                j = f[j]
                t += 1
            z = lcm(z,t)
        return z
    def compose(f, g):
        return tuple(f[j] for j in g)
    n = len(group)
    orders = {f:order(f) for f in group}
    if n in orders.values():
        return 'C',n
    for f,k in orders.items():
        if 2*k == n and k >= 3:
            for g,t in orders.items():
                if t == 2 and compose(g,compose(f,g)) == tuple(f.index(i) for i in range(len(f))):
                    return 'D',k
    return None


def autos(n, edges):
    by_degree = {}
    for v in range(n):
        by_degree.setdefault(sum(v in edge for edge in edges),[]).append(v)
    keys = list(by_degree.values())
    for lists in product(*(permutations(part) for part in keys)):
        f = [None]*n
        for src,dst in zip(keys,lists):
            for x,y in zip(src,dst):
                f[x] = y
        if image(edges,f) == edges:
            yield tuple(f)


def connected(n, edges):
    for u,v in combinations(range(n),2):
        vertices = set(range(n))-{u,v}
        seen = {min(vertices)}
        while True:
            more = seen | {y for y in vertices if any(e(x,y) in edges for x in seen)}
            if more == seen:
                break
            seen = more
        if seen != vertices:
            return False
    return True


def answers(n, edges):
    assert connected(n,edges)
    target = group_type(list(autos(n,edges)))
    assert target and target[1] >= 3
    D = [tuple((i+j*k)%n for k in range(n)) for i in range(n) for j in [1,-1]]
    results = set()
    explored = 0
    for v in permutations(range(1,n)):
        if v[0] > v[-1]:
            continue
        order = (0,)+v
        rim = cycle(order)
        if not rim <= edges:
            continue
        pos = tuple(order.index(x) for x in range(n))
        chords = sorted(image(edges-rim,pos))
        for mask in range(1<<len(chords)):
            pages = [{c for j,c in enumerate(chords) if (mask>>j)&1 == i} for i in [0,1]]
            if any(interlace(a,b) for page in pages for a,b in combinations(page,2)):
                continue
            inside,outside = pages
            assert all(any(interlace(a,b) for b in inside) for a in outside)
            explored += 1
            stabilizer = [f for f in D if image(inside,f) == inside]
            original = rim | image(inside,order)
            assert set(autos(n,original)) == {
                tuple(order[f[pos[x]]] for x in range(n)) for f in stabilizer}
            if group_type(stabilizer) == target:
                key = min(tuple(sorted(image(inside,f))) for f in D)
                results.add(key)
    return target,explored,results


def check():
    n = 9
    boundary = cycle(tuple(range(n)))
    graph = boundary | cycle((0,3,6)) | cycle((1,4,7)) | {e(i,i+2) for i in (0,3,6)}
    g,drawings,source = answers(n,graph)
    assert g == ('C',3) and len(source) == 1
    print('M(1)3',g,drawings,len(source))
    wheel = cycle((0,1,2,3)) | {e(i,4) for i in range(4)}
    g,drawings,source = answers(5,wheel)
    assert g == ('D',4) and drawings > 0 and not source
    print('W5',g,drawings,len(source))


if __name__ == '__main__':
    check()
