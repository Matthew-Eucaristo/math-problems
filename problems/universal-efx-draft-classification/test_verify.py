import unittest

import verify


class TestUniversalEfxDrafts(unittest.TestCase):
    def test_exhaustive_n3_and_n4(self):
        self.assertEqual(verify.exhaustive_canonical_count(3, 6), 4)
        self.assertEqual(verify.exhaustive_canonical_count(3, 5), 1)
        self.assertEqual(verify.exhaustive_canonical_count(4, 8), 8)
        self.assertEqual(verify.exhaustive_canonical_count(4, 7), 1)

    def test_paper_example_12323(self):
        # Example ex:12323 of arXiv:2611.41596: W = 12323 has delta_{32} = 1
        self.assertEqual(verify.defect_ij((1, 2, 3, 2, 3), 3, 2), 1)

    def test_family_and_mutations_up_to_n8(self):
        for n in range(3, 9):
            words = verify.generate_prop_many(n)
            self.assertEqual(len(words), 2 ** (n - 1))
            for w in words:
                self.assertTrue(verify.is_universal_Kn(w, n))
            w_odd = (n,) + tuple(range(1, n)) + tuple(range(n - 1, 0, -1))
            self.assertTrue(verify.is_universal_Kn(w_odd, n))


if __name__ == "__main__":
    unittest.main()
