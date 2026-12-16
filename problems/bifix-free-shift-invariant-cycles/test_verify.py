import unittest
import verify


class TestBifixFreeCycles(unittest.TestCase):
    def test_m3_m4_invariance(self) -> None:
        for m in (3, 4):
            bfs = [
                tuple((x >> i) & 1 for i in range(m))
                for x in range(1 << m)
                if verify.is_bifix_free(tuple((x >> i) & 1 for i in range(m)))
            ]
            chi_a = (0,) * (m - 1) + (1,)
            for n in range(1, 10):
                if n % m == 0:
                    continue
                ref = verify.cycle_structure(chi_a, n)
                for a in bfs:
                    self.assertEqual(verify.cycle_structure(a, n), ref)

    def test_z_count_matches_fixed_points(self) -> None:
        for a in [(0, 0, 1, 1), (0, 0, 0, 1)]:
            cs = verify.cycle_structure(a, 7)
            for r in (0, 1, 2):
                j = 1 << r
                expected = sum(L * c for L, c in cs.items() if j % L == 0)
                self.assertEqual(verify.z_count(a, j, 7), expected)


if __name__ == "__main__":
    unittest.main()
