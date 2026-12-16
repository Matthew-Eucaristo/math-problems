import itertools, random
import verify as V


def test_paper_example_triangle_graph():
    # Section 4 example: vertices 1..7 (0-indexed here), colours 1,2,2,2,2,2,2
    edges = [(0, 1), (0, 4), (1, 4), (1, 2), (2, 3), (4, 5), (5, 6)]
    col = (1, 2, 2, 2, 2, 2, 2)
    all2 = V.matrix(7, edges, (2,) * 7, col)
    mixed = V.matrix(7, edges, (1,) + (2,) * 6, col)
    sig = (0, 1, 4, 2, 5, 3, 6)
    assert sig not in V.successful_sequences(all2)
    assert sig in V.successful_sequences(mixed)
    for s in itertools.product((1, 2), repeat=7):
        S = V.successful_sequences(V.matrix(7, edges, s, col))
        assert (0, 1, 2, 3, 4, 5, 6) in S and (0, 4, 5, 6, 1, 2, 3) in S


def test_paths_and_stars():
    for n in range(2, 8):
        assert V.check_graph(n, [(i, i + 1) for i in range(n - 1)]) is None
        assert V.check_graph(n, [(0, i) for i in range(1, n)]) is None


def test_trees_up_to_6():
    for n in range(1, 7):
        ts = list(V.trees(n))
        assert len(ts) == V.TREE_COUNTS[n]
        for e in ts:
            assert V.check_graph(n, e) is None


def test_cycles_fail():
    assert V.check_graph(3, [(0, 1), (1, 2), (0, 2)]) is not None
    assert V.check_graph(4, [(0, 1), (1, 2), (2, 3), (0, 3)]) is not None


def test_switching_commutes_with_pressing():
    rnd = random.Random(0)
    for _ in range(2000):
        n = rnd.randint(1, 6)
        G = [[0] * n for _ in range(n)]
        for i in range(n):
            for j in range(i, n):
                G[i][j] = G[j][i] = rnd.randrange(3)
        d = [rnd.choice((1, 2)) for _ in range(n)]
        sw = lambda H: tuple(tuple(d[x] * d[y] * H[x][y] % 3 for y in range(n)) for x in range(n))
        G = tuple(map(tuple, G))
        for v in range(n):
            if G[v][v] == 1:
                assert V.press(sw(G), v) == sw(V.press(G, v))


def test_random_larger_trees():
    import networkx as nx
    rnd = random.Random(1)
    for _ in range(40):
        n = rnd.randint(9, 11)
        edges = [(rnd.randrange(i), i) for i in range(1, n)]
        col = tuple(rnd.choice((1, 1, 2, 0)) for _ in range(n))
        ref = None
        for _ in range(6):
            s = tuple(rnd.choice((1, 2)) for _ in edges)
            S = V.successful_sequences(V.matrix(n, edges, s, col))
            ref = S if ref is None else ref
            assert S == ref
