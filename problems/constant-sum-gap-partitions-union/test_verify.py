import unittest

import verify


class TestConstantSumGapPartitions(unittest.TestCase):
    def test_union_matches_brute_force_up_to_18(self):
        formula = verify.union_gf_formula(18)
        for n in range(1, 19):
            cnt = 0
            for lam in verify.gen_partitions(n):
                k = len(lam)
                if k == 1:
                    cnt += 1
                    continue
                gaps = [lam[i + 1] - lam[i] for i in range(k - 1)]
                c = gaps[0] + gaps[-1]
                if all(gaps[i] + gaps[k - 2 - i] == c for i in range(k - 1)):
                    cnt += 1
            self.assertEqual(cnt, formula[n])

    def test_relaxed_odd_C_nonempty(self):
        for C in [1, 3]:
            f = verify.relaxed_even_gf_formula(C, 16)
            self.assertGreater(sum(f), 0)


if __name__ == "__main__":
    unittest.main()
