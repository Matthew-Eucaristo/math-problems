"""Build the two graphs, their swap matchings, and width certificates.

Only the Python standard library is needed. The number of leaves is k!.
"""
from math import factorial


def consecutive(word):
    return tuple(zip(word, word[1:]))


def depth(k):
    return sum((n-1).bit_length() for n in range(2, k+1))


class Graph:
    def __init__(self, k):
        assert k >= 6 and k % 2 == 0
        self.k = k
        self.labels = []
        self.adj = []
        self.bags = []
        self.order = []
        self.leaves = []

    def join(self, x, y):
        assert x != y and y not in self.adj[x]
        self.adj[x].add(y)
        self.adj[y].add(x)

    def pair(self, a, b):
        i = len(self.labels)
        self.labels.extend([(a, b), (b, a)])
        self.adj.extend([set(), set()])
        self.join(i, i+1)
        return i, i+1

    def bag(self, vertices, parent):
        self.bags.append((frozenset(vertices), parent))
        return len(self.bags)-1

    def block(self, word):
        xs = tuple(self.pair(a, b)[0] for a, b in consecutive(word))
        w, _ = self.pair(word[-1], word[0])
        for a, b in consecutive(xs):
            self.join(a, b)
        for x in xs[::2]:
            self.join(w, x)
        self.leaves.append(word)
        return xs+(w,)


def tree_graph(k):
    """Scan insertion positions linearly. Copy the needed signals at each fork."""
    g = Graph(k)

    def transfer(sources, bag):
        labels = {}
        live = set(sources.values())
        for key, old in sources.items():
            new, mate = g.pair(*key)
            g.join(old, mate)
            bag = g.bag(live | {mate}, bag)
            live.remove(old)
            live.add(new)
            bag = g.bag(live | {mate}, bag)
            labels[key] = new
        return labels, bag

    def enter(word, signals, bag):
        if len(word) < k:
            return scan(word, 0, signals, bag)
        xs = g.block(word)
        live = set(signals.values())
        for x in xs[:-1]:
            old = signals[g.labels[x]]
            g.join(old, x ^ 1)
            bag = g.bag(live | {x ^ 1}, bag)
            live.remove(old)
            live.add(x)
            bag = g.bag(live | {x ^ 1}, bag)
        w = xs[-1]
        bag = g.bag(live | {w}, bag)
        g.bag({w, w ^ 1}, bag)
        return xs

    def scan(word, j, signals, bag):
        c = len(word)
        a, b = g.pair(c, word[j])
        first = g.bag(set(signals.values()) | {a}, bag)
        new_word = word[:j]+(c,)+word[j:]
        choices = {**signals, g.labels[a]: a}
        take = {edge: choices[edge] for edge in consecutive(new_word)}
        left = enter(new_word, *transfer(take, first))
        passed = {edge: signals[edge] for edge in consecutive(word)}
        second = g.bag(set(passed.values()) | {a, b}, first)
        passed[g.labels[b]] = b
        nxt = transfer(passed, second)
        if j+1 < c:
            right = scan(word, j+1, *nxt)
        else:
            right = enter(word+(c,), *nxt)
        return (a, b), left, right

    g.proof = enter((0,), {}, None)
    return g


def path_graph(k):
    """Binary insertion. Chain the uses of each outcome in depth-first order."""
    g = Graph(k)
    events, uses = [], {}

    def enter(word, signals):
        if len(word) < k:
            return search(word, 0, len(word), signals)
        block = g.block(word)
        events.append(block)
        for x in block[:-1]:
            uses[signals[g.labels[x]]].append(x)
        return block

    def search(word, lo, hi, signals):
        c = len(word)
        if lo == hi:
            return enter(word[:lo]+(c,)+word[lo:], signals)
        j = (lo+hi)//2
        a, b = g.pair(c, word[j])
        uses[a], uses[b] = [], []
        left = search(word, lo, j, {**signals, g.labels[a]: a})
        events.append((a, b))
        right = search(word, j+1, hi, {**signals, g.labels[b]: b})
        return (a, b), left, right

    g.proof = enter((0,), {})
    chains = {}
    for source, occurrences in uses.items():
        tip = source
        reverse = source % 2 == 0
        for x in reversed(occurrences) if reverse else occurrences:
            s, t = g.pair(*g.labels[source])
            g.join(tip, t)
            g.join(s, x ^ 1)
            chains[x] = (s, t) if reverse else (t, s)
            tip = s
    for event in events:
        if len(event) == 2:
            g.order.extend(event)
        else:
            w = event[-1]
            g.order.extend([w, w ^ 1])
            for x in event[:-1]:
                g.order.extend([*chains[x], x, x ^ 1])
    return g


def tree_width(g):
    """Largest exhibited bag size minus one. Check the bag subtrees and edges."""
    adj = g.adj
    roots = [0]*len(adj)
    pending = {tuple(sorted((v, w))) for v, ns in enumerate(adj) for w in ns}
    for i, (bag, parent) in enumerate(g.bags):
        assert (i == 0) == (parent is None)
        assert parent is None or 0 <= parent < i
        for x in bag:
            if parent is None or x not in g.bags[parent][0]:
                roots[x] += 1
            for y in adj[x] & bag:
                if x < y:
                    pending.discard((x, y))
    assert not pending and set(roots) == {1}
    return max(len(b) for b, _ in g.bags)-1


def path_width(g):
    """Vertex separation for the proposed order."""
    assert sorted(g.order) == list(range(len(g.adj)))
    remaining = set(g.order)
    boundary = set()
    peak = 0
    for v in g.order:
        remaining.remove(v)
        for x in g.adj[v] | {v}:
            if x not in remaining:
                if not g.adj[x].isdisjoint(remaining):
                    boundary.add(x)
                else:
                    boundary.discard(x)
        peak = max(peak, len(boundary))
    return peak


def structure(g):
    n = len(g.adj)
    assert len(set(g.leaves)) == len(g.leaves) == factorial(g.k)
    assert all(sorted(word) == list(range(g.k)) for word in g.leaves)
    assert max(map(len, g.adj)) == g.k//2+1
    for v, neighbors in enumerate(g.adj):
        a, b = g.labels[v]
        assert a != b and 0 <= min(a, b) < max(a, b) < g.k
        assert v ^ 1 in neighbors and g.labels[v ^ 1] == (b, a)
        for w in neighbors:
            c, d = g.labels[w]
            assert a != c and b != d and v in g.adj[w]
            assert neighbors.isdisjoint(g.adj[w])
    reached, todo = {0}, [0]
    while todo:
        more = g.adj[todo.pop()]-reached
        todo.extend(more)
        reached.update(more)
    assert len(reached) == n
    counts = list(map(len, g.adj))
    todo = [i for i, c in enumerate(counts) if c <= 2]
    removed = set()
    while todo:
        v = todo.pop()
        removed.add(v)
        for u in g.adj[v]-removed:
            counts[u] -= 1
            if counts[u] == 2:
                todo.append(u)
    assert len(removed) == n
    print(n, 'vertices,', sum(map(len, g.adj))//2, 'edges,', len(g.leaves), 'blocks')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled.')
    k = 6
    a = tree_graph(k)
    structure(a)
    t = tree_width(a)
    print('Tree decomposition width', t)
    assert t <= k-1
    b = path_graph(k)
    structure(b)
    p = path_width(b)
    print('Path decomposition width', p)
    assert p <= depth(k)+3
