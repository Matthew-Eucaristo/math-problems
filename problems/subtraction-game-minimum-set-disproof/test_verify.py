import unittest
import verify


class TestSubtractionGameDisproof(unittest.TestCase):
    def test_verify_family(self):
        verify.verify_family()

    def test_paper_example_5_3(self):
        W = {x for x in range(51) if x % 5 <= 1}
        self.assertEqual(verify.p_positions({2, 3}, 50), W)
        self.assertNotEqual(verify.p_positions({2}, 50), W)
        self.assertNotEqual(verify.p_positions({3}, 50), W)


if __name__ == "__main__":
    unittest.main()
