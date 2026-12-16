import unittest
import networkx as nx

import verify


class TestOrientedWeakColoringGap(unittest.TestCase):
    def test_p4_k2_refutation(self):
        wp, w = verify.wcol_exact(4, [(0, 1), (1, 2), (2, 3)], 2)
        self.assertEqual(wp, 1)
        self.assertEqual(w, 3)

    def test_p2m_unbounded(self):
        for m in range(1, 7):
            self.assertEqual(verify.treedepth_path_dp(2**m), m + 1)

    def test_k1_balanced_orientation(self):
        for G in [nx.complete_graph(5), nx.petersen_graph(), nx.complete_bipartite_graph(3, 4)]:
            verify.eulerian_balanced_orientation(G)


if __name__ == "__main__":
    unittest.main()
