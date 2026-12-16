import unittest
import verify


class TestWeightedSpinalTreeFiedler(unittest.TestCase):
    def test_theorem_1(self):
        verify.verify_theorem_1()

    def test_theorem_2(self):
        verify.verify_theorem_2()


if __name__ == "__main__":
    unittest.main()
