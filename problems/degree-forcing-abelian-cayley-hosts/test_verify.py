import unittest

import verify


class TestDegreeForcingHosts(unittest.TestCase):
    def test_thm1_obstruction(self):
        verify.verify_thm1_Kdp1_minus_e(20)

    def test_thm2_projective_planes(self):
        verify.verify_thm2_projective_planes()

    def test_thm3_embeddings_and_uniqueness(self):
        verify.verify_thm3_embeddings_and_uniqueness()


if __name__ == "__main__":
    unittest.main()
