"""Check all root answers against independent tick simulation."""
from itertools import product

def graph(n, edges):
    g = [[] for _ in range(n)]
    for a,b in edges:
        g[a].append(b)
        g[b].append(a)
    return g

def trees(n):
    if n == 1:
        yield [[]]
        return
    for word in product(range(n),repeat=n-2):
        live = set(range(n))
        edges = []
        for i,v in enumerate(word):
            leaf = min(live - set(word[i:]))
            edges.append((leaf,v))
            live.remove(leaf)
        edges.append(tuple(live))
        yield graph(n,edges)

def naive(g,f,s):
    f = f.copy()
    active = {s}
    time = 0
    while len(active) < len(g):
        batch = []
        for v,adj in enumerate(g):
            if v not in active:
                b = sum(u in active for u in adj)
                if 20*b >= len(adj)*(20-f[v]):
                    batch.append(v)
                else:
                    f[v] += b
        active.update(batch)
        time += 1
    return time

def reroot(g,f):
    n = len(g)
    order = [0]
    parent = [-1]*n
    cost = [0]*n
    for v in order:
        d = len(g[v])
        if d:
            cost[v] = 1 + max(0,(d*(20-f[v])-20+d-1)//d)
        for u in g[v]:
            if u != parent[v]:
                order.append(u)
                parent[u] = v
    msg = {}
    for v in reversed(order[1:]):
        msg[v,parent[v]] = cost[v]+max((msg[u,v] for u in g[v] if u!=parent[v]),default=0)
    answers = [0]*n
    for v in order:
        best = second = 0
        for u in g[v]:
            z = msg[u,v]
            if z >= best:
                second,best = best,z
            elif z > second:
                second = z
        answers[v] = best
        for u in g[v]:
            if u != parent[v]:
                msg[v,u] = cost[v]+(second if msg[u,v] == best else best)
    return answers

def arms(m,left):
    k = 2*m+1
    edges = []
    for i,count in enumerate((left,2*m-left)):
        arm = [0]+list(range(1+i*k,1+(i+1)*k))
        edges.extend(zip(arm,arm[1:]))
        for j in range(count):
            edges.append((arm[j+1],len(edges)+1 if i else 2*k+j+1))
    return graph(6*m+3,edges)

def check():
    for n in range(1,7):
        best = 0
        for g in trees(n):
            for f in ([0]*n, [(9*i+3)%20 for i in range(n)]):
                dates = reroot(g,f)
                assert dates == [naive(g,f,s) for s in range(n)]
                best = max(best,max(dates))
        assert best == max(0,(n-2)*11+1)
    for m in range(1,21):
        a,b = arms(m,2*m), arms(m,m)
        assert sorted(map(len,a)) == sorted(map(len,b))
        f = [1]+[0]*(6*m+2)
        assert [naive(g,f,0) for g in (a,b)] == [30*m+1,26*m+1]
    print("All root answers through order six, extremal times and two-arm gaps checked.")

if __name__ == "__main__":
    check()
