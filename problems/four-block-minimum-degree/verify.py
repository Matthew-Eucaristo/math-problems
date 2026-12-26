"""Direct finite checks of 4-inseparability in the ambient graph."""
from itertools import combinations


def graphs(n):
    """Enumerate labelled simple graphs of minimum degree four on n vertices."""
    adj = [(1 << n) - 1 - (1 << v) for v in range(n)]
    edges = list(combinations(range(n), 2))

    def prune(start):
        yield tuple(adj)
        for i in range(start, len(edges)):
            a, b = edges[i]
            if min(adj[a].bit_count(), adj[b].bit_count()) == 4:
                continue
            adj[a] ^= 1 << b
            adj[b] ^= 1 << a
            yield from prune(i + 1)
            adj[a] ^= 1 << b
            adj[b] ^= 1 << a

    yield from prune(0)


def component(adj, vertices):
    seen = frontier = vertices & -vertices
    while frontier:
        one = frontier & -frontier
        found = adj[one.bit_length() - 1] & vertices & ~seen
        seen |= found
        frontier = (frontier ^ one) | found
    return seen


def find_four(adj):
    n = len(adj)
    all_vertices = (1 << n) - 1
    choices = [mask for mask in range(1, 1 << n)
               if mask.bit_count() == 4 and component(adj, mask) == mask]
    for cut in range(1 << n):
        if cut.bit_count() > 3:
            continue
        vertices = all_vertices ^ cut
        while vertices:
            block = component(adj, vertices)
            vertices ^= block
            if vertices:
                choices = [z for z in choices if not (z & block and z & vertices)]
    return bool(choices)


def check():
    assert not find_four((56,) * 3 + (7,) * 3)  # K3,3
    for n in (5, 6, 7):
        total = 0
        for adj in graphs(n):
            assert min(map(int.bit_count, adj)) >= 4
            assert find_four(adj)
            total += 1
        print(f"n={n}, {total} labelled graphs passed")


if __name__ == "__main__":
    check()
