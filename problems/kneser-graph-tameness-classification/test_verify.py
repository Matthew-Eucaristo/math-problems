import unittest
from fractions import Fraction
import verify


class TestKneserTamenessClassification(unittest.TestCase):
    def test_verify_all(self):
        verify.verify_all()

    def test_o6_curvature_matches_paper(self):
        self.assertEqual(
            [verify.odd_graph_formula(5, d) for d in range(1, 6)],
            [Fraction(-4, 3), Fraction(1, 6), Fraction(-2, 9), Fraction(1, 6), Fraction(3, 10)],
        )


if __name__ == "__main__":
    unittest.main()
