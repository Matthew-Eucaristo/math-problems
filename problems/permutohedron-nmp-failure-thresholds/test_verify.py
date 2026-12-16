import unittest
import verify


class TestPermutohedronNMP(unittest.TestCase):
    def test_theorem1_thresholds(self) -> None:
        self.assertEqual(verify.N0(2), 36)
        self.assertEqual(verify.N0(3), 44)
        self.assertEqual(verify.N0(4), 56)
        for j in range(2, 12):
            n0 = verify.N0(j)
            self.assertLess(
                verify.balanced_up_degree(n0, j) * verify.level_size(n0, j),
                verify.level_size(n0, j + 1),
            )

    def test_theorem2_exact_ranges(self) -> None:
        for j, start in [(2, 12), (3, 21), (4, 28)]:
            for n in range(start, verify.N0(j) + 1):
                self.assertLess(
                    verify.balanced_up_degree(n, j) * verify.level_size(n, j),
                    verify.level_size(n, j + 1),
                )

    def test_balanced_orbit_20_3(self) -> None:
        size_A, size_NA, L3, L4 = verify.check_balanced_orbit_20_3()
        self.assertLess(size_NA * L3, size_A * L4)


if __name__ == "__main__":
    unittest.main()
