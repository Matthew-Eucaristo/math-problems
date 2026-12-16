import unittest
from itertools import combinations

import verify


class TestUnipolarCoverComplexity(unittest.TestCase):
    def test_theorem1_soundness_and_completeness(self):
        # chi <= 3 => c_UNIP <= 2
        for n_h, e_h in [
            (3, [(0, 1), (1, 2), (0, 2)]),
            (5, [(0, 1), (1, 2), (2, 3), (3, 4), (0, 4)]),
        ]:
            n_g, e_g = verify.build_theorem1_graph(n_h, e_h)
            self.assertTrue(verify.exact_c_unip_le_2(n_g, e_g))
        # chi >= 5 => c_UNIP > 2
        n_g, e_g = verify.build_theorem1_graph(5, list(combinations(range(5), 2)))
        self.assertFalse(verify.exact_c_unip_le_2(n_g, e_g))

    def test_theorem2_bipartite_set_cover_reduction(self):
        n1, e1, t1 = verify.build_set_cover_bipartite(3, [{0, 1}, {1, 2}, {0, 2}], 2)
        self.assertLessEqual(verify.exact_c_unip_bipartite(n1, e1), t1)

        n2, e2, t2 = verify.build_set_cover_bipartite(3, [{0, 1}, {1, 2}, {0, 2}], 1)
        self.assertGreater(verify.exact_c_unip_bipartite(n2, e2), t2)

        n3, e3, t3 = verify.build_set_cover_bipartite(3, [{0}, {1}, {2}], 2)
        self.assertGreater(verify.exact_c_unip_bipartite(n3, e3), t3)

    def test_theorem3_random_bounds(self):
        self.assertTrue(verify.check_random_theorem3(trials=40, seed=123))

    def test_theorem4_g22_grotzsch(self):
        n22, e22, p22 = verify.build_g_r_2_grotzsch(2)
        self.assertEqual(verify.exact_clique_number(n22, e22), 4)
        self.assertFalse(verify.is_k_colorable(n22, e22, 6)[0])
        self.assertTrue(verify.is_k_colorable(n22, e22, 7)[0])
        self.assertTrue(verify.verify_admissible_counip_cover(n22, e22, p22))

    def test_lemma1_eq2_forbidden_octahedron(self):
        # K_{2,2,2} (octahedron) is L(K_4), not the line graph of a bipartite multigraph -> eq > 2
        edges = [
            (u, v)
            for u in range(6)
            for v in range(u + 1, 6)
            if (u // 2) != (v // 2)
        ]
        self.assertFalse(verify.exact_eq_le_2(6, edges))


if __name__ == "__main__":
    unittest.main()
