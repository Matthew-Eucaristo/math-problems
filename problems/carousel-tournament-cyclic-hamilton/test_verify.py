import unittest

from verify import (
    build_3q,
    build_5q,
    is_prime,
    verify_full_tournament_direct,
    verify_nonexistence_small,
    verify_orbit_decomposition,
    verify_zigzag_lemma,
    zigzag_base_diffs,
)


class TestCarouselCyclicHamilton(unittest.TestCase):
    def test_zigzag_lemma(self) -> None:
        verify_zigzag_lemma(101)
        # Check q = 5 explicitly
        diffs5 = zigzag_base_diffs(5)
        self.assertEqual(len(diffs5), 5)
        self.assertEqual(sum(diffs5) % 5, 0)

    def test_nonexistence_small(self) -> None:
        verify_nonexistence_small()

    def test_3q_full_direct_small(self) -> None:
        for q in (11, 13, 17, 19, 23):
            orbits = build_3q(q)
            verify_orbit_decomposition(3 * q, orbits)
            verify_full_tournament_direct(3 * q, orbits)

    def test_5q_full_direct_small(self) -> None:
        for q in (7, 11, 13, 17, 19):
            orbits = build_5q(q)
            verify_orbit_decomposition(5 * q, orbits)
            verify_full_tournament_direct(5 * q, orbits)

    def test_semiprime_range(self) -> None:
        for q in range(11, 100):
            if is_prime(q):
                verify_orbit_decomposition(3 * q, build_3q(q))
        for q in range(7, 100):
            if is_prime(q):
                verify_orbit_decomposition(5 * q, build_5q(q))


if __name__ == "__main__":
    unittest.main()
