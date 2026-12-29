"""Check the counting construction at the level of the base graph.
All comparisons are made on distance frequencies from radius five on.
The local forcing test for the three blocks is in all-landmarks/verify.py.
"""
from itertools import combinations


def setup(k, m, remainder):
    # Distinct non-singleton tags for the arbitrary vertices.
    assert k >= 2 and 0 <= remainder <= 10
    tags = [mask for mask in range(1 << k) if mask.bit_count() >= 2][:m]
    assert len(tags) == m
    M = 4*k+1
    R = 2*M+8
    g = [set()]  # hub
    sizes = [11]

    def attach(i, w=11):
        j = len(g)
        g.append({i})
        g[i].add(j)
        sizes.append(w)
        return j

    a = [attach(0) for _ in tags]
    for i in range(k):
        b = attach(0)
        for x, tag in zip(a, tags):
            if tag >> i & 1:
                g[x].add(b)
                g[b].add(x)
        for _ in range(4*(i+1)):
            b = attach(b)
    v = 0
    for r in range(1, R+1):
        v = attach(v, 13 if r == R else 11 + int(r <= remainder))
    assert len(g) == m+1+R+k+2*k*(k+1)
    assert sum(sizes) == 11*len(g)+2+remainder
    return g, sizes, a


def tail_profiles(g, sizes):
    """Map each base vertex to its port and private tail fingerprints."""
    profiles = []
    for x in range(len(g)):
        queue = [x]
        d = [-1]*len(g)
        d[x] = 0
        for y in queue:
            for z in g[y]:
                if d[z] == -1:
                    d[z] = d[y]+1
                    queue.append(z)
        assert min(d) == 0
        roles = []
        for delay in (0, 1):
            counts = [0]*(max(d)+delay+2)
            for y, distance in enumerate(d):
                if y != x:
                    counts[distance+delay] += sizes[y]-1
                    counts[distance+delay+1] += 1
            roles.append(tuple(counts[5:]))
        profiles.append(tuple(roles))
    for role in (0, 1):
        assert len({p[role] for p in profiles}) == len(g)
    return profiles


def sample(k, m, remainder, choices):
    g, sizes, a = setup(k, m, remainder)
    edges = list(combinations(a, 2))
    first = tail_profiles(g, sizes)
    seen = set()
    for mask in choices:
        assert 0 <= mask < (1 << len(edges)) and mask not in seen
        seen.add(mask)
        graph = [row.copy() for row in g]
        for i, (x, y) in enumerate(edges):
            if mask >> i & 1:
                graph[x].add(y)
                graph[y].add(x)
        assert first == tail_profiles(graph, sizes)
    return len(seen)


def main():
    # Up through k=3, all possible edge sets on the largest free part.
    total = sum(sample(3, 4, r, range(64)) for r in range(11))
    assert total == 704
    print("All 64 free graphs at each of 11 remainders:", total)
    more = 0
    for k in (4, 5, 6):
        m = 2**k-k-1
        full = (1 << (m*(m-1)//2))-1
        more += sample(k, m, 5, (0, full, full//3, full//5, full//7))
    print("Further comparisons through 57 free positions:", more)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled')
    main()
