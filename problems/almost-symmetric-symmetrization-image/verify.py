#!/usr/bin/env python3
"""Independent verification for arXiv:2611.14268 open question (non-surjectivity & exact fibers)."""


def gen_semigroups(F: int) -> list[list[int]]:
    """Exhaustively generate all numerical semigroups with Frobenius number F."""
    res: list[list[int]] = []

    def bt(x: int, S_mask: int) -> None:
        if x == F:
            small = [0] + [i for i in range(1, F) if (S_mask >> i) & 1] + [F + 1]
            res.append(small)
            return
        forced_in = False
        for a in range(1, x // 2 + 1):
            if ((S_mask >> a) & 1) and ((S_mask >> (x - a)) & 1):
                forced_in = True
                break
        forced_out = (2 * x == F) or (F - x < x and bool((S_mask >> (F - x)) & 1))
        if forced_in and forced_out:
            return
        if not forced_in:
            bt(x + 1, S_mask)
        if not forced_out:
            bt(x + 1, S_mask | (1 << x))

    bt(1, 0)
    return res


def pseudo_frobenius(small: list[int], F: int) -> tuple[list[int], list[int]]:
    S = set(small)
    gaps = [x for x in range(1, F + 1) if x not in S]
    pos_s = [s for s in small if s > 0]
    pf = [g for g in gaps if all((g + s > F) or ((g + s) in S) for s in pos_s)]
    return pf, gaps


def phi(small: list[int], pf: list[int]) -> tuple[int, ...]:
    pf_small = pf[:-1]
    return tuple(s - sum(1 for f in pf_small if f < s) for s in small)


def is_symmetric_set(Sp: tuple[int, ...]) -> bool:
    Fp = Sp[-1] - 1
    Sset = set(Sp)
    return all((a in Sset) != ((Fp - a) in Sset) for a in range(Fp + 1))


def main() -> None:
    # Paper Table 1 counts |AS_F| for F = 1..15
    table1_as = {
        1: 1, 2: 1, 3: 2, 4: 2, 5: 4, 6: 3, 7: 7, 8: 6,
        9: 11, 10: 9, 11: 20, 12: 15, 13: 32, 14: 24, 15: 47,
    }
    total_as = 0
    fibers_two: dict[int, set[tuple[int, ...]]] = {}

    for F in range(1, 22):
        as_count = 0
        for small in gen_semigroups(F):
            pf, gaps = pseudo_frobenius(small, F)
            if 2 * len(gaps) != F + len(pf):
                continue
            as_count += 1
            total_as += 1
            Sp = phi(small, pf)
            assert is_symmetric_set(Sp)
            # Theorem 1: 1 is NEVER in Phi(S)
            assert 1 not in Sp, f"Theorem 1 violated at S={small}, Phi(S)={Sp}"
            # Theorem 2: if 2 in Phi(S), then Phi(S) = <2, F'+2>
            if 2 in Sp:
                Fp = Sp[-1] - 1
                expected = tuple(range(0, Fp + 2, 2))
                assert Sp == expected, f"Theorem 2 violated: S={small}, Phi(S)={Sp}"
                fibers_two.setdefault(Fp, set()).add(tuple(small))
        if F in table1_as:
            assert as_count == table1_as[F], f"Table 1 mismatch at F={F}: {as_count} vs {table1_as[F]}"

    # Verify exact fiber characterizations (Theorem 2) for F <= 21
    expected_f1 = {(0, m) for m in range(2, 23)}
    assert fibers_two[1] == expected_f1
    expected_f3 = {(0, 2, 4)} | {(0, m, m + 2) for m in range(3, 21)}
    assert fibers_two[3] == expected_f3
    for Fp in range(5, 22, 2):
        assert fibers_two[Fp] == {tuple(range(0, Fp + 2, 2))}

    print(f"[OK] Verified Theorems 1-2 and Table 1 across all {total_as} almost symmetric numerical semigroups for F=1..21.")


if __name__ == "__main__":
    main()
