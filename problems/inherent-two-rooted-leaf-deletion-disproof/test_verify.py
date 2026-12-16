import unittest
from verify import build_windmill_4, check_confinement


class TestLeafDeletionDisproof(unittest.TestCase):
    def test_m2_friendship_graph_confines(self) -> None:
        n, adj = build_windmill_4(2)
        self.assertEqual(n, 9)
        tot, av = check_confinement(n, adj, 2)
        self.assertEqual(tot, 4 * 3 * 2 * 2 * 4)  # 4*3 ordered pairs of blocks * 2*2 orientations * 4 choices for s
        self.assertEqual(av, 0)

    def test_m3_windmill_confines(self) -> None:
        n, adj = build_windmill_4(3)
        self.assertEqual(n, 13)
        tot, av = check_confinement(n, adj, 3)
        self.assertGreater(tot, 0)
        self.assertEqual(av, 0)

    def test_w3_is_not_confining_sharpness(self) -> None:
        # Three triangles sharing center 0 (7 vertices): placing s in the 3rd triangle leaves only 1 vertex outside H',
        # so no distinct (s', t') extension exists -> simplicial (avoidable)!
        adj = [set() for _ in range(7)]
        for a, b, c in [(0, 1, 2), (0, 3, 4), (0, 5, 6)]:
            for u, v in [(a, b), (b, c), (c, a)]:
                adj[u].add(v)
                adj[v].add(u)
        tot, av = check_confinement(7, adj, 2)
        self.assertGreater(tot, 0)
        self.assertEqual(av, tot)


if __name__ == "__main__":
    unittest.main()
