from collections import Counter, deque
from fractions import Fraction as F
from itertools import combinations


def geodesics(a, b):
    todo = deque([(a,)])
    answer = []
    while todo:
        p = todo.popleft()
        if answer and len(p) > len(answer[0]):
            break
        if p[-1] == b:
            answer.append(p)
        else:
            todo.extend(p + (w,) for w in g[p[-1]] if w not in p)
    assert answer
    return answer


def centered_ranks(d):
    data = list(d.values())
    return {v: F(sum((q < d[v]) - (q > d[v]) for q in data), 2) for v in d}


g = {i: set() for i in range(10)}
for i in range(3):
    g[i].add(i+3)
    g[i+3].add(i)
for side in range(2):
    hubs = {6+side, 8+side}
    for h in hubs:
        g[h].update(hubs - {h})
        for i in range(side, 6, 2):
            g[i].add(h)
            g[h].add(i)
deg = {v: len(g[v]) for v in g}
cb = dict.fromkeys(g, F())
census = Counter()
pairs = list(combinations(g, 2))
for a, b in pairs:
    paths = geodesics(a, b)
    census[len(paths[0])-1, len(paths)] += 1
    for p in paths:
        for x in p[1:-1]:
            cb[x] += F(1, len(paths))
assert [(deg[i], cb[i]) for i in g] == [(3, F(13, 3))]*6 + [(4, F(3))]*4
c = sum((deg[a]-deg[b])*(cb[a]-cb[b]) > 0 for a, b in pairs)
d = sum((deg[a]-deg[b])*(cb[a]-cb[b]) < 0 for a, b in pairs)
assert (c, d) == (0, 24)
assert sum(deg[a] != deg[b] for a, b in pairs) == d
assert sum(cb[a] != cb[b] for a, b in pairs) == d
x, y = centered_ranks(deg), centered_ranks(cb)
assert all(x[v] == -y[v] for v in g) and sum(x[v]**2 for v in g) == 60
print("degree and betweenness", Counter(zip(deg.values(), cb.values())))
print("distance and multiplicity", census)
print("gamma = Kendall tau-b = Spearman rho = -1")
