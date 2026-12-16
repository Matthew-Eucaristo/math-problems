import unittest

import verify


class TestOrnamentationMinChains(unittest.TestCase):
    def test_base_cases_n1_to_n6(self):
        expected = {1: 1, 2: 1, 3: 1, 4: 2, 5: 12, 6: 112}
        for n, val in expected.items():
            mls = sorted(verify.ml_tree(t)[1] for t in verify.gen_rooted_trees(n))
            self.assertEqual(mls[0], val)
            if len(mls) > 1:
                self.assertGreater(mls[1], mls[0])

    def test_growth_lemma_s4_s5(self):
        for s in [4, 5]:
            for tc in verify.gen_rooted_trees(s):
                _, ml_c = verify.ml_tree(tc)
                _, ml_p = verify.ml_tree((tc,))
                self.assertGreaterEqual(ml_p, ((s - 2) * (s + 1) // 2) * ml_c)
                self.assertGreater(ml_p, s * ml_c)

    def test_star_n7_beats_small_height_nonstars(self):
        star7 = tuple(() for _ in range(6))
        self.assertEqual(verify.ml_tree(star7)[1], 720)
        # S_4 + P_3 (6 leaves -> 4 leaves + P_3) gives 7!/6 = 840 > 720
        t1 = ((), (), (), (), ((),))
        self.assertEqual(verify.ml_tree(t1)[1], 840)
        # S_3 + P_4 gives 1008 > 720
        t2 = ((), (), (), (((),),))
        self.assertEqual(verify.ml_tree(t2)[1], 1008)


if __name__ == "__main__":
    unittest.main()
