import unittest
import verify


class TestAlonTarsiOhbaResults(unittest.TestCase):
    def test_theorem_1_partitions(self):
        verify.verify_theorem_1(30)

    def test_theorem_2_extremal_classification(self):
        verify.verify_theorem_2()

    def test_theorem_3_multigraph_gap(self):
        verify.verify_theorem_3()

    def test_small_exact_polynomials(self):
        verify.verify_small_exact_f()


if __name__ == "__main__":
    unittest.main()
