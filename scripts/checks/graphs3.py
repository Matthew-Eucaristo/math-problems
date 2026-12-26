"""Small exact checks for the graph question collection. Python standard library."""
from collections import deque
from functools import lru_cache
from itertools import combinations, product


def recolor(n, edges, k):
    proper = {a for a in product(range(k), repeat=n)
              if all(a[i] != a[j] for i,j in edges)}
    maximum = 0
    for initial in proper:
        dist = {initial: 0}
        todo = deque([initial])
        while todo:
            a = todo.popleft()
            for i in range(n):
                for c in range(k):
                    b = a[:i] + (c,) + a[i+1:]
                    if b in proper and b not in dist:
                        dist[b] = dist[a]+1
                        todo.append(b)
        if len(dist) < len(proper):
            return None
        maximum = max(maximum, max(dist.values()))
    return maximum


def partitions(n, prefix=()):
    if len(prefix) == n:
        yield prefix
    else:
        for c in range(max(prefix, default=-1)+2):
            yield from partitions(n, prefix+(c,))


def fano():
    # Doubling {1,2,3} with the three perfect matchings on {4,5,6,7}.
    triples = [(a-1,b-1,c-1) for a,b,c in combinations(range(1,8),3) if a^b^c == 0]
    assert len(triples) == 7
    return {len(set(p)) for p in partitions(7)
            if all(len({p[i],p[j],p[k]})==2 for i,j,k in triples)}


def grid(m,n):
    points = list(product(range(m),range(n)))
    adj = [{j for j,(x,y) in enumerate(points) if abs(x-a)+abs(y-b)==1}
           for a,b in points]
    paths = set()

    def walk(v, seen):
        paths.add(seen)
        for w in adj[v]-seen:
            walk(w, seen | {w})

    all_nodes = frozenset(range(m*n))
    for v in all_nodes:
        walk(v,frozenset({v}))

    def good(p):
        for path in paths:
            colors = [p[i] for i in path]
            if not any(colors.count(c)==1 for c in colors):
                return False
        return True

    @lru_cache(None)
    def td(nodes):
        if not nodes:
            return 0
        seen = {min(nodes)}
        while True:
            enlarged = seen | (set().union(*(adj[i] for i in seen)) & nodes)
            if enlarged == seen:
                break
            seen = enlarged
        if seen != nodes:
            return max(td(frozenset(seen)),td(nodes-seen))
        return 1+min(td(nodes-{i}) for i in nodes)

    return min(len(set(p)) for p in partitions(m*n) if good(p)),td(all_nodes)


def imbalance(n, edges):
    adj = [{j if i==v else i for i,j in edges if v in (i,j)} for v in range(n)]
    assert all(len(a)==3 for a in adj)
    return min(abs(2*sum(v)-n) for v in product(range(2),repeat=n)
               if all(sum(v[i]==v[j] for j in adj[i])<=1 for i in range(n)))


def domination():
    n = 8
    edges = [(0,1)] + [(0,i) for i in (2,3,4)] + [(1,i) for i in (5,6,7)]
    closed = [{i} | {x for e in edges if i in e for x in e} for i in range(n)]
    return [sum(all(set(s)&a for a in closed) for s in combinations(range(n),r))
            for r in range(n+1)]


def rook(shape):
    cells = [(i,j) for i,r in enumerate(shape) for j in range(r)]
    full = (1<<len(cells))-1

    def independent(s):
        a = [cells[i] for i in range(len(cells)) if s>>i&1]
        return all(i!=x and j!=y for (i,j),(x,y) in combinations(a,2))

    moves = [s for s in range(1,full+1) if independent(s)]

    @lru_cache(None)
    def cost(s, slow):
        if not s:
            return 0
        best = 0
        marked = s
        while marked:
            gain = marked.bit_count()+min(cost(s^a,slow) for a in moves if a&marked==a)
            best = max(best,gain)
            if not slow:
                break
            marked = (marked-1)&s
        return best
    return cost(full,True), cost(full,False)


def check():
    path = [(0,1),(1,2),(2,3)]
    cycle = path + [(0,3)]
    assert (recolor(4,path,4),recolor(4,cycle,3),recolor(4,cycle,4)) == (6,6,6)
    assert fano()=={3}
    assert grid(2,2)==(3,3) and grid(2,3)==(4,4)
    petersen = [(i,(i+1)%5) for i in range(5)] + [(i,i+5) for i in range(5)] + [(5+i,5+(i+2)%5) for i in range(5)]
    assert imbalance(4,list(combinations(range(4),2)))==0 and imbalance(10,petersen)==2
    assert domination()==[0,0,1,6,17,26,22,8,1]
    assert rook((3,3))==(12,12) and rook((3,2,1))==(10,10)
    print("Recoloring, Fano, grid, cubic, dominance and rook checks passed.")


if __name__ == "__main__":
    check()
