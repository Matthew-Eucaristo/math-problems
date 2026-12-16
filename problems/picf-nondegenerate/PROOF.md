# Proof

Notation and definitions are those of H. Yoshizaki, *Pre-period independence of periodic integer
continued fraction expansions of √m*, arXiv:2612.09467 (below: "the paper"). Throughout, `m` is a
positive non-square integer,

    M(c) = [[c, 1], [1, 0]],      M(c_1, …, c_n) = M(c_1) ⋯ M(c_n),

`[b_1, …, b_N, \overline{a_1, …, a_ℓ}]` is a PICF of `(N, ℓ)`-type (`N, ℓ ≥ 1`, integer partial
quotients, zeros allowed), it is *non-degenerate* if `b_2 ⋯ b_N a_1 ⋯ a_ℓ ≠ 0`, and

    M_{N,ℓ}  = { m : √m has an (N, ℓ)-type PICF expansion },
    M*_{N,ℓ} = { m : √m has a non-degenerate (N, ℓ)-type PICF expansion }.

For `N = 1` non-degeneracy means `a_1 ⋯ a_ℓ ≠ 0`; the pre-period `b_1` is unrestricted.

## 0. Statement

**Theorem.** For every `ℓ ≥ 1`, `M_{1,ℓ} = M*_{1,ℓ}`.

Consequently (as noted in the paper after its Question), `M*_{1,ℓ} = M*_{N,ℓ}` for all `N, ℓ ≥ 1`:
`M*_{N,ℓ} ⊆ M_{N,ℓ} = M_{1,ℓ} = M*_{1,ℓ} ⊆ M*_{N,ℓ}`, where the middle equality is Theorem 1 of the
paper and the last inclusion is obtained by rotating the period `N − 1` times.

This answers the Question at the end of Section 4 of the paper affirmatively, for every `ℓ`.

**What the proof depends on.**

1. Theorem 1 of the paper (`M_{1,ℓ} = M_{N,ℓ}`), used only for `N = 2`, and only in one case of Lemma A.
2. The Brock–Elkies–Jordan convergence criterion and value formula, as quoted in Propositions 2.1
   and 2.2 of the paper. They are used only through the dictionary in Section 1.

Neither is re-proved here.

## 1. Dictionary between expansions and matrix equations

Let `B = M(b_1, …, b_N)`, `A = M(a_1, …, a_ℓ)`, `E = B A B^{-1}`.

**Proposition D.** `[b_1, …, b_N, \overline{a_1, …, a_ℓ}]` converges to `√m` if and only if there are
integers `u, v` with

    E = [[u, m v], [v, u]],    v ≠ 0,    u v > 0.                                   (★)

In that case `u² − m v² = det E = (−1)^ℓ`.

*Proof.* (⇐) Check the three conditions of Proposition 2.2 of the paper. (i) `E` is not a scalar
matrix because `v ≠ 0`. (ii) For a cyclic rotation `R` of the period, `R` is an integer matrix of
determinant `±1`, so `R_21 = 0` forces `R_11 R_22 = ±1` and `|R_22| = 1`. (iii) `Tr(E)² = 4u²` is
real, and `u ≠ 0`; so `(−1)^ℓ Tr(E)²` is either negative (`ℓ` odd) or `≥ 4` (`ℓ` even). Hence the
PICF converges. The eigenvalues of `E` are `u ± v√m`, and since `u v > 0` the one of absolute value
`≥ 1` is `λ = u + v√m`. By the value formula of Proposition 2.2 the limit is `(λ − E_22)/E_21 = √m`.

(⇒) If the PICF converges to `√m`, then `√m` is fixed by the Möbius action of `E` (shift the
expansion by one period), i.e. `E_21 x² + (E_22 − E_11) x − E_12 = 0` at `x = √m`. As `√m` is
irrational, `E_22 = E_11 =: u` and `E_12 = m E_21`, `E_21 =: v`. If `v = 0`, `E = u I` is scalar with
`u = ±1`, contradicting condition (i) of Proposition 2.2 when `ℓ` is even and `det E = −1` when `ℓ` is
odd. So `v ≠ 0`, the eigenvalues are `u ± v√m`, and `u ≠ 0` by condition (iii) (if `u = 0` then
`Tr(E)² = 0`, which satisfies none of the three alternatives). The eigenvalue of absolute value
`≥ 1` is `u + sgn(uv) v√m`, so the value formula gives the limit `sgn(uv) √m`; hence `uv > 0`. ∎

Condition (★) depends on `(b, a)` only through the matrix `E`, and is unchanged if `E` is replaced
by `−E` (replace `(u, v)` by `(−u, −v)`). This gives:

**Corollary D'.** Suppose `[b_1, …, b_N, \overline{a_1, …, a_ℓ}]` converges to `√m`, and
`(b'_1, …, b'_{N'}; a'_1, …, a'_{ℓ'})` are integers with
`M(b') M(a') M(b')^{-1} = ± M(b) M(a) M(b)^{-1}`. Then `[b', \overline{a'}]` converges to `√m`.

## 2. Matrix identities

For all integers (indeed, in any commutative ring) one checks by multiplying out:

    (Z)   M(x) M(0) M(y) = M(x + y),
    (P1)  M(x − 1) M(2)  M(−1) M(y + 2) = − M(x) M(y),
    (P1') M(x + 1) M(−2) M(1)  M(y − 2) = − M(x) M(y),
    (P2)  M(x + 2) M(−1) M(2)  M(y − 1) = − M(x) M(y),
    (P2') M(x − 2) M(1)  M(−2) M(y + 1) = − M(x) M(y).

(Geometrically, (P1)–(P2') insert two triangles of the Farey graph next to the edge between two
consecutive convergents; (Z) removes a backtracking step.)

## 3. Lemma A: zeros shorten the period by two

**Lemma A.** Let `√m = [b; \overline{a_1, …, a_ℓ}]` with `a_i = 0` for some `i`. Then `ℓ ≥ 3` and
`m ∈ M_{1,ℓ−2}`.

*Proof.* Let `(u, v)` be as in (★), so `Tr(A) = Tr(E) = 2u` and `u² − m v² = (−1)^ℓ`.

*`ℓ = 1`.* `A = M(0)` has trace `0`, so `u = 0`, contradicting `uv > 0`.

*`ℓ = 2`.* `M(a_1) M(a_2)` has trace `a_1 a_2 + 2 = 2`, so `u = 1` and `m v² = u² − 1 = 0`,
contradicting `v ≠ 0`.

*`ℓ ≥ 3`, `a_ℓ = 0`.* Using (Z) in the form `M(a_{ℓ−1}) M(0) M(a_1) = M(a_{ℓ−1} + a_1)`,

    M(b, a_1) · M(a_2, …, a_{ℓ−2}, a_{ℓ−1} + a_1) = M(b) · A · M(a_1) = E · M(b, a_1),

so by Corollary D', `√m = [b, a_1, \overline{a_2, …, a_{ℓ−2}, a_{ℓ−1} + a_1}]`, of `(2, ℓ−2)`-type.
By Theorem 1 of the paper, `m ∈ M_{2,ℓ−2} = M_{1,ℓ−2}`.

*`ℓ ≥ 3`, `a_ℓ ≠ 0`, `a_1 = 0`.* Using (Z) twice, `M(b + a_2) = M(b) M(0) M(a_2)` and
`M(a_ℓ + a_2) = M(a_ℓ) M(0) M(a_2)`, so

    M(b + a_2) · M(a_3, …, a_{ℓ−1}, a_ℓ + a_2) = M(b) · A · M(0) M(a_2) = E · M(b + a_2),

and `√m = [b + a_2; \overline{a_3, …, a_{ℓ−1}, a_ℓ + a_2}]`, of `(1, ℓ−2)`-type.

*`ℓ ≥ 3`, `a_1 ≠ 0 ≠ a_ℓ`.* Then `a_i = 0` with `1 < i < ℓ`, and by (Z) the period
`(a_1, …, a_{i−2}, a_{i−1} + a_{i+1}, a_{i+2}, …, a_ℓ)` has the same product `A`; so
`√m = [b; \overline{a_1, …, a_{i−1} + a_{i+1}, …, a_ℓ}]`, of `(1, ℓ−2)`-type. ∎

## 4. Lemma B: non-degenerate periods can be lengthened by two

**Lemma B.** `M*_{1,n} ⊆ M*_{1,n+2}` for every `n ≥ 1`. More precisely, if
`√m = [b; \overline{a_1, …, a_n}]` is non-degenerate, then so is

* `[b; \overline{a_1, a_1, a_1}]` if `n = 1`;
* `[b; \overline{c_1, c_2, c_3, c_4, a_3, …, a_n}]` if `n ≥ 2`, where, with `(x, y) = (a_1, a_2)`,

      (c_1, c_2, c_3, c_4) = (x − 1,  2, −1, y + 2)   if x ≠ 1  and y ≠ −2,
                             (x + 1, −2,  1, y − 2)   else if x ≠ −1 and y ≠ 2,
                             (3, −1, 2, 1)            if (x, y) = (1, 2),
                             (−3, 1, −2, −1)          if (x, y) = (−1, −2),

  and both are expansions of `√m`.

*Proof.* `n = 1`: the PICF is literally the same continued fraction. `n ≥ 2`: if the first two
alternatives fail, then (`x = 1` or `y = −2`) and (`x = −1` or `y = 2`); as `x` cannot be both `1`
and `−1`, nor `y` both `−2` and `2`, this leaves `(x, y) = (1, 2)` or `(−1, −2)`. So the four cases
are exhaustive, and in each case `c_1 c_2 c_3 c_4 ≠ 0`. By (P1), (P1'), (P2) with `(x,y) = (1,2)`, and
(P2') with `(x,y) = (−1,−2)` respectively, `M(c_1, c_2, c_3, c_4) = −M(a_1, a_2)`. Hence the new
period has product `−A`, and Corollary D' applies with the same `b`. ∎

## 5. Proof of the Theorem

`M*_{1,ℓ} ⊆ M_{1,ℓ}` is trivial. For the converse we prove, by strong induction on `ℓ`:
*if `m ∈ M_{1,ℓ}` then `m ∈ M*_{1,ℓ}`.*

Let `√m = [b; \overline{a_1, …, a_ℓ}]`. If all `a_i ≠ 0` we are done. Otherwise Lemma A gives
`ℓ ≥ 3` and `m ∈ M_{1,ℓ−2}`; by induction `m ∈ M*_{1,ℓ−2}`; by Lemma B, `m ∈ M*_{1,ℓ}`. ∎

The proof is effective: starting from any `(1, ℓ)`-type expansion it produces a non-degenerate one,
provided the `(2, ℓ−2) → (1, ℓ−2)` step of Theorem 1 of the paper is carried out (its proof is also
effective).

## 6. Remarks

* *Parity.* The period length cannot be changed by one within a fixed `m` in general, because
  `u² − m v² = (−1)^ℓ`; e.g. `3 ∈ M_{1,2}` but `3 ∉ M_{1,ℓ}` for odd `ℓ`. Both lemmas change `ℓ` by two.
* *Where the paper's `ℓ ≤ 3` argument stops.* The paper controls the zero partial quotients produced
  by its Farey-graph construction directly. Here zeros are not avoided in the construction; they are
  removed afterwards (Lemma A) and the lost length is restored without zeros (Lemma B).
* *Examples* (all checked by `verify.py`):
  `√2 = [1; \overline{2}] = [1; \overline{1, 2, −1, 4}]`,
  `√3 = [1; \overline{1, 2}] = [1; \overline{3, −1, 2, 1}]`,
  `√13 = [3; \overline{1, 2, −1, −1, 7}]`,
  `√1025 = [32; \overline{64}] = [32; \overline{63, 2, −1, 66}]`.

## 7. Correspondence with the Lean development

| Text | `lean/PICF/Basic.lean` |
|---|---|
| condition (★) for `(N, ℓ)`-type data | `IsExp m bs as` |
| (Z), (P1), (P1'), (P2), (P2') | `M_zero_M`, `move₁`, `move₁'`, `move₂`, `move₂'` |
| `u² − m v² = (−1)^ℓ`, `Tr A = 2u` | `pell_of_eq`, `trace_of_eq` |
| Lemma A, cases `ℓ ≤ 2` | `nonDeg_of_short` |
| Lemma A, cases `ℓ ≥ 3` (before invoking Theorem 1) | `shorten` |
| Lemma B | `lengthen_by_two` |
| Theorem 1 of the paper for `N = 2`, as a hypothesis | `PaperTheorem1 m` |
| Theorem, in the form "(★)-data of type `(1, ℓ)` ⇒ non-degenerate (★)-data of type `(1, ℓ)`" | `exists_nonDeg` |

Not formalized: Proposition D (the analytic meaning of (★)) and Theorem 1 of the paper.
