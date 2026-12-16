import unittest
import networkx as nx

import verify


class TestOneJoinedPathTrees(unittest.TestCase):
    def test_exhaustive_up_to_n10(self):
        for n in range(1, 11):
            for T in nx.nonisomorphic_trees(n):
                c2 = verify.cond2_subcubic_path_branches(T)
                c3 = verify.cond3_forbidden_subdivisions(T)
                self.assertEqual(c2, c3)
                if c2:
                    G = verify.materialize_chain(verify.build_one_join_chain(T))
                    self.assertTrue(nx.is_isomorphic(T, G))

    def test_forbidden_minimal_trees(self):
        # K_{1,4} fails
        self.assertFalse(verify.cond2_subcubic_path_branches(nx.star_graph(4)))
        # K_{1,3} succeeds
        k13 = nx.star_graph(3)
        self.assertTrue(verify.cond2_subcubic_path_branches(k13))
        self.assertTrue(nx.is_isomorphic(k13, verify.materialize_chain(verify.build_one_join_chain(k13))))
        # Y_10 fails
        y10 = nx.Graph([(0, 1), (0, 2), (0, 3), (1, 4), (1, 5), (2, 6), (2, 7), (3, 8), (3, 9)])
        self.assertFalse(verify.cond2_subcubic_path_branches(y10))
        self.assertFalse(verify.cond3_forbidden_subdivisions(y10))


if __name__ == "__main__":
    unittest.main()
