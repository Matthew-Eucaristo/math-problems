import unittest
import verify


class TestDowPi2(unittest.TestCase):
    def test_formula_small(self) -> None:
        expected = {3: 12, 4: 54, 5: 140, 6: 284, 7: 500, 8: 802, 9: 1204}
        for n, val in expected.items():
            self.assertEqual(verify.formula_a(n), val)
            self.assertEqual(len(verify.generate_pi2_words(n)), val)

    def test_lemmas_n3_to_n7(self) -> None:
        for n in range(3, 8):
            ws = verify.generate_pi2_words(n)
            n1 = 0
            n2 = 0
            for w in ws:
                mx = verify.maximal_valid_reductions(w)
                self.assertIn(len(mx), (1, 2))
                n1 += len(mx)
                if len(mx) == 2:
                    self.assertTrue(mx[0].isdisjoint(mx[1]))
                    n2 += 1
            self.assertEqual(n1, verify.formula_N1(n))
            self.assertEqual(n2, verify.formula_N2(n))
            self.assertEqual(n1 - n2, verify.formula_a(n))


if __name__ == "__main__":
    unittest.main()
