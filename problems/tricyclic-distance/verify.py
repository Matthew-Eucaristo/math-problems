"""Independent tricyclic enumeration. Python 3.10+, standard library."""
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb, prod
from operator import mul


def kernels(k,leaf):
    # Assign multiplicities to vertex pairs, in descending lexicographic order.
    pairs = list(combinations(range(k),2))
    maps = [tuple(pairs.index(tuple(sorted((p[i],p[j])))) for i,j in pairs)
            for p in permutations(range(k)) if not leaf or p[0]==0]
    def fill(i,total,counts):
        if i==len(pairs):
            if not total:
                yield counts
            return
        for x in range(total,-1,-1):
            yield from fill(i+1,total-x,counts+(x,))
    for counts in fill(0,k+2,()):
        es = [e for e,x in zip(pairs,counts) if x]
        deg = [sum(f for e,f in zip(pairs,counts) if i in e) for i in range(k)]
        if any(deg[i]+(leaf and i==0)<3 for i in range(k)):
            continue
        reached = {0}
        for _ in range(k):
            reached.update(x for e in es if reached.intersection(e) for x in e)
        if len(reached)<k:
            continue
        if any(tuple(counts[i] for i in p)>counts for p in maps):
            continue
        sym = [tuple(es.index(pairs[p[i]]) for i,x in enumerate(counts) if x)
               for p in maps if tuple(counts[i] for i in p)==counts]
        yield es,tuple(x for x in counts if x),sym


def subdivisions(k,leaf,es,freq,sym):
    groups = [[s for s in combinations_with_replacement(range(1,7),f) if s.count(1)<2]
              for f in freq]
    for lengths in product(*groups):
        if any(tuple(lengths[i] for i in p)<lengths for p in sym[1:]):
            continue
        adj = [[] for _ in range(k+leaf)]
        def join(i,j):
            adj[i].append(j)
            adj[j].append(i)
        if leaf:
            join(0,k)
        for (a,b),group in zip(es,lengths):
            for size in group:
                prev = a
                for _ in range(size-1):
                    j = len(adj)
                    adj.append([])
                    join(prev,j)
                    prev = j
                join(prev,b)
        yield adj,lengths


def distances(adj):
    D = []
    for i in range(len(adj)):
        row = [-1]*len(adj)
        row[i] = 0
        todo = [i]
        for j in todo:
            for t in adj[j]:
                if row[t]<0:
                    row[t] = row[j]+1
                    todo.append(t)
        D.append(row)
    return D


def distinct_count_capped(D):
    # Generate rows of the flattened matrices I, D, D^2, D^3, one pair
    # of vertices at a time. Use integer elimination without a modulus.
    bases = {}
    n = len(D)
    for i,row in enumerate(D):
        sq = [sum(map(mul,row,col)) for col in D]
        for j in range(i,n):
            t = [(i==j),row[j],sq[j],sum(map(mul,sq,D[j]))]
            for a in range(4):
                if t[a]==0:
                    continue
                if a not in bases:
                    bases[a] = t
                    if len(bases)==4:
                        return 4
                    break
                b = bases[a]
                t = [b[a]*x-t[a]*y for x,y in zip(t,b)]
    assert 2<=len(bases)<=3
    return len(bases)


def check():
    hits = []
    two = []
    total = distinct = 0
    for leaf in (0,1):
        for k in range(2,5+leaf):
            count = sum_all = tests = 0
            for es,freq,sym in kernels(k,leaf):
                count += 1
                sum_all += prod(comb(4+f,f)+comb(3+f,f-1) for f in freq)
                for adj,L in subdivisions(k,leaf,es,freq,sym):
                    tests += 1
                    num = distinct_count_capped(distances(adj))
                    if num==2:
                        two.append((k,leaf,len(adj)))
                    if num==3:
                        hits.append((k,leaf,L))
            print('leaf',leaf,' k',k,' kernels',count,' assignments',sum_all,
                  ' up to symmetry',tests,flush=True)
            total += sum_all
            distinct += tests
    print('Assignments',total,' up to symmetry',distinct,' hits',hits)
    assert two==[(4,0,4)]
    assert total==801298 and hits==[(2,0,((2,2,2,2),))]


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled.')
    check()
