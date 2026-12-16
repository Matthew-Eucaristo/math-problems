import unittest

import verify


class TestAlmostSymmetricSymmetrization(unittest.TestCase):
    def test_ordinary_semigroups_map_to_0_2(self):
        for m in range(2, 15):
            small = [0, m]
            pf, gaps = verify.pseudo_frobenius(small, m - 1)
            self.assertEqual(2 * len(gaps), (m - 1) + len(pf))
            self.assertEqual(verify.phi(small, pf), (0, 2))

    def test_fiber_at_Fprime_3(self):
        for m in range(3, 15):
            small = [0, m, m + 2]
            F = m + 1
            pf, gaps = verify.pseudo_frobenius(small, F)
            self.assertEqual(2 * len(gaps), F + len(pf))
            self.assertEqual(verify.phi(small, pf), (0, 2, 4))

    def test_exhaustive_small_F(self):
        for F in range(1, 14):
            for small in verify.gen_semigroups(F):
                pf, gaps = verify.pseudo_frobenius(small, F)
                if 2 * len(gaps) == F + len(pf):
                    Sp = verify.phi(small, pf)
                    self.assertNotIn(1, Sp)
                    if 2 in Sp:
                        Fp = Sp[-1] - 1
                        self.assertEqual(Sp, tuple(range(0, Fp + 2, 2)))


if __name__ == "__main__":
    unittest.main()
