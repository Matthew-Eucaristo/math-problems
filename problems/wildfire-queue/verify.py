"""Exact event queue and independent synchronous reference.
Inputs f, edge rates are numerators on common denominator D.
Return None for vertices which never burn.
"""
from heapq import heappush, heappop
from itertools import combinations

def queue(f, edges, D, source):
    n = len(f)
    graph = [[] for _ in f]
    for i,j,w in edges:
        graph[i].append((j,w))
        graph[j].append((i,w))
    b, rate, stamp, version = ([0]*n for _ in range(4))
    deficit = [D-x for x in f]
    date = [None]*n
    date[source] = 0
    heap = []

    def schedule(v):
        version[v] += 1
        d = len(graph[v])
        gap, step = d*deficit[v] - D*b[v], d*rate[v]
        if gap <= 0 and d:
            wait = 0
        elif step:
            wait = (gap+step-1)//step
        else:
            return
        heappush(heap,(stamp[v]+1+wait,v,version[v]))

    for v,w in graph[source]:
        b[v] += 1
        rate[v] += w
    for v in range(n):
        if v != source:
            schedule(v)
    while heap:
        u = heap[0][0]
        group = []
        while heap and heap[0][0] == u:
            _,v,k = heappop(heap)
            if date[v] is None and version[v] == k:
                date[v] = u
                group.append(v)
        for a in group:
            for v,w in graph[a]:
                if date[v] is None:
                    deficit[v] -= (u-stamp[v])*rate[v]
                    stamp[v] = u
                    b[v] += 1
                    rate[v] += w
                    schedule(v)
    return date

def synchronous(f, edges, D, source):
    f = f.copy()
    n = len(f)
    date = [None]*n
    date[source] = 0
    for tick in range(1, n*(D+1)+1):
        b, d, heat = ([0]*n for _ in range(3))
        for a,c,w in edges:
            for i,j in ((a,c),(c,a)):
                d[i] += 1
                if date[j] is not None:
                    b[i] += 1
                    heat[i] += w
        changed = False
        for i in range(n):
            if date[i] is None:
                if d[i] and b[i]*D >= d[i]*(D-f[i]):
                    date[i] = tick
                    changed = True
                elif heat[i]:
                    f[i] += heat[i]
                    changed = True
        if not changed:
            break
    return date

def check():
    for n in range(1,6):
        pairs = list(combinations(range(n),2))
        for mask in range(1 << len(pairs)):
            for mode in range(4):
                D = 20
                f = [[0]*n,[20]*n,[20]+[3*i for i in range(1,n)],[0]*n][mode]
                edges = [(a,b,[1,0,(a+b)%4,0][mode])
                         for i,(a,b) in enumerate(pairs) if mask >> i & 1]
                assert queue(f,edges,D,0) == synchronous(f,edges,D,0)
    D = 10**32
    assert queue([0]*3,[(0,1,1),(1,2,1)],D,0) == [0,D//2+1,D//2+2]
    print("Every event date agreed through n=5 for four data sets. Huge wait verified.")

if __name__ == "__main__":
    check()
