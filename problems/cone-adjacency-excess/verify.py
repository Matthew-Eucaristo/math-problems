from itertools import combinations



def bases(n):
    """Generate labelled induced graphs on a possible basis, sorted by degree."""
    adj = [0] * n

    def extend(i):
        if i == n:
            yield tuple(adj)
            return
        for tail in range(1 << (n-i-1)):
            if i and adj[i].bit_count() + tail.bit_count() < adj[i-1].bit_count():
                continue
            adj[i] |= tail << (i+1)
            if all(((adj[i]^adj[j]) | (1<<i) | (1<<j)).bit_count() >= 4 for j in range(i)):
                for j in range(i+1,n):
                    if adj[i] >> j & 1:
                        adj[j] |= 1 << i
                yield from extend(i+1)
                for j in range(i+1,n):
                    adj[j] &= ~(1 << i)
            adj[i] &= (1 << i)-1

    yield from extend(0)


def words(adj):
    return [x for x in range(1 << len(adj))
            if all(((x^row) | (1<<i)).bit_count() >= 4 for i,row in enumerate(adj))]


def codes(pool):
    yield ()
    for j,x in enumerate(pool):
        for rest in codes([y for y in pool[j+1:] if (x^y).bit_count()>=4]):
            yield (x,) + rest

def extend_graph(adj, code):
    n = len(adj)
    rows = list(adj) + list(code)
    for i, x in enumerate(code, n):
        for j in range(n):
            if x >> j & 1:
                rows[j] |= 1 << i
    pairs = list(combinations(range(n, len(rows)), 2))
    for mask in range(1 << len(pairs)):
        out = rows[:]
        for i, (a,b) in enumerate(pairs):
            if mask >> i & 1:
                out[a] |= 1 << b
                out[b] |= 1 << a
        yield out


def cone_dimension(adj):
    n = len(adj)
    full = (1<<n)-1
    if any((full^x).bit_count()<3 for x in adj):
        return None
    graph = [x | 1<<n for x in adj]+[full]
    cuts = [(graph[i]^graph[j]) | (1<<i) | (1<<j) for i,j in combinations(range(n+1),2)]
    cuts.sort(key=int.bit_count)
    forced = 0
    for c in cuts:
        if c.bit_count()==4:
            forced |= c
    rest = [1<<j for j in range(n+1) if not forced >> j & 1]
    for r in range(len(rest)+1):
        for extra in combinations(rest,r):
            s = forced + sum(extra)
            if all((s&c).bit_count()>=4 for c in cuts):
                return s.bit_count()
    raise AssertionError


def check():
    for n, expected in [(4,-1),(5,1),(6,2),(7,3)]:
        best = -1
        witness = None
        for adj in bases(n):
            pool = words(adj)
            if n==7 and best==3 and (1 << n)-1 not in pool:
                continue
            for c in codes(pool):
                if len(c)+1 <= best:
                    continue
                if n==7 and best==3 and (1 << n)-1 not in c:
                    continue
                for g in extend_graph(adj,c):
                    size = cone_dimension(g)
                    if size is not None and size - n > best:
                        best, witness = size-n, g
        assert best == expected
        print(n,best,witness,flush=True)


if __name__ == "__main__":
    check()
