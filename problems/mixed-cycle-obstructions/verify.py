"""Exact local test and independent cross-checks of the graph arguments."""
from collections import Counter, deque
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, combinations_with_replacement
from math import lcm


def cycle(n):
    k = n//2
    return 1+F(n*n, k*(k+1))+(0 if n%2 else F(n, (n-2)*(n-1)))


def coefficients(types):
    # Rows are the six tests. A column records which tests this draw hits.
    tests = [tuple(i for i,w in enumerate(types)
                   if bool(u & w) != bool(v & w))
             for u,v in combinations((0,1,2,4),2)]
    total = Counter()
    for size in range(1,7):
        for chosen in combinations(tests,size):
            total[tuple(sorted(set().union(*chosen)))] += (-1)**(size+1)
    return [(ids,c) for ids,c in total.items() if c]


def wait(observations):
    """Independent recurrence on the partition into still-equal objects."""
    population = sum(observations.values())

    @lru_cache(None)
    def recur(state):
        if all(len(block)==1 for block in state):
            return F(0)
        numerator, change = F(population), 0
        for obs,freq in observations.items():
            if not freq:
                continue
            groups = []
            for block in state:
                buckets = {}
                for i in block:
                    buckets.setdefault(obs[i],[]).append(i)
                groups.extend(tuple(b) for b in buckets.values())
            refined = tuple(groups)
            if refined != state:
                numerator += freq * recur(refined)
                change += freq
        assert change
        return numerator/change

    return recur((tuple(range(len(next(iter(observations))))),))


def small_stars():
    unit = lcm(*range(1,50))
    for extra in [(), (3,), (7,), (3,3), (3,5)]:
        types = (1,2,4)+extra
        terms = coefficients(types)
        count = 0
        nearest = None
        for n in range(4,50):
            wanted = cycle(n)
            for a in range(1,n):
                for b in range(1,n-a):
                    c = n-1-len(extra)-a-b
                    if c < 1:
                        continue
                    weights = (a,b,c)+(1,)*len(extra)
                    # Integer multiples of a common denominator. Each extra
                    # vertex gets its own column even if two masks coincide.
                    scaled = n*sum(sign*(unit//sum(weights[i] for i in ids))
                                   for ids,sign in terms)
                    gap = F(scaled,unit)-wanted
                    assert gap > 0, (types, weights, gap)
                    key = gap,n,weights
                    if nearest is None or key < nearest:
                        nearest = key
                    count += 1
                    if n <= 12:
                        cross_check(n,types,weights,F(scaled,unit))
        diff,n,weights = nearest
        cross_check(n,types,weights,diff+cycle(n))
        print("Extra masks",extra,"profiles",count,"minimum gap",diff,"at",n,weights)


def cross_check(n,types,weights,target):
    masks = Counter({(0,0,0,0):1})
    for w,z in zip(types,weights):
        masks[(0,w&1,(w>>1)&1,w>>2)] += z
    assert sum(masks.values()) == n and wait(masks) == target


def graph_test(lengths):
    edges = []
    n = 2
    for size in lengths:
        path = [0,*range(n,n+size-1),1]
        n += size-1
        edges.extend(zip(path,path[1:]))
    adj = [[] for _ in range(n)]
    for x,y in edges:
        adj[x].append(y)
        adj[y].append(x)
    observations = Counter()
    masks = Counter()
    for v in range(n):
        dist = [n]*n
        dist[v] = 0
        queue = deque([v])
        while queue:
            x = queue.popleft()
            for y in adj[x]:
                if dist[y] == n:
                    dist[y] = dist[x]+1
                    queue.append(y)
        observations[tuple(dist+[min(dist[x],dist[y]) for x,y in edges])] += 1
        masks[tuple([0]+[int(dist[y]<dist[0]) for y in adj[0][:3]])] += 1
    if lengths[0] != lengths[1]:
        assert sum(z*max(0,sum(w)-1) for w,z in masks.items()) <= 2
    value = wait(observations)
    assert value > cycle(n)
    return value,wait(masks)


def main():
    if not __debug__:
        raise SystemExit("Run without optimization")
    q = F(24,25)
    bound = 3 + 3*(2*q/3)**3/(1-2*q/3)-3*(q/3)**3/(1-q/3)
    assert bound == F(160649,31875) > cycle(25)
    small_stars()
    for k in range(3,101):
        for i in range(1,k//3+1):
            s = F(i,k)
            d = (1-3*s)/2
            value = (1/(2*s)+2*(2/(s+d)-1/(s+2*d)-2/(2*s+d)+1/(2*s+2*d))
                     +1/(1-2*s)-2/(1-s)+1)
            assert value-F(31,6) == (5*s-1)**2*(3-7*s-2*s*s)/(6*s*(1-s*s)*(1-2*s))
    checked = 0
    for r in (3,4):
        for lengths in combinations_with_replacement(range(1,9),r):
            if lengths[1] == 1 or 2+sum(lengths)-r > 10:
                continue
            graph_test(lengths)
            checked += 1
    print(checked,"small parallel-path graphs, full mixed stopping times by distance partitions")
    full,local = graph_test((4,4,6))
    print("Lengths 4,4,6. One end",local,"cycle",cycle(13),"whole graph",full)
    assert local < cycle(13) < full


if __name__ == "__main__":
    main()
