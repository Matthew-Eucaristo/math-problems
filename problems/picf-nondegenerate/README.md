# Non-degenerate periodic integer continued fractions of √m exist for every period length

This directory addresses the Question at the end of Section 4 of

> H. Yoshizaki, *Pre-period independence of periodic integer continued fraction expansions of √m*,
> arXiv:2612.09467.
>
> **Question.** Does the conclusion of Theorem 2 hold for every `ℓ`? That is, if `√m` has an
> `(N, ℓ)`-type PICF expansion, does it also have a non-degenerate `(1, ℓ)`-type PICF expansion?
> Equivalently, do we have `M_{1,ℓ} = M*_{1,ℓ}` for every `ℓ`?

The paper proves this for `ℓ ≤ 3`.

**Answer: yes, for every `ℓ`, assuming Theorem 1 of the same paper** (and the Brock–Elkies–Jordan
convergence criterion that the paper also relies on). In particular there is no counterexample for
`ℓ = 4` or `ℓ = 5`. The proof is short and elementary; see [PROOF.md](PROOF.md).

## Statement

Definitions as in the paper (recalled in PROOF.md). `m` is a positive non-square integer; a
`(1, ℓ)`-type expansion `√m = [b; \overline{a_1, …, a_ℓ}]` with integer partial quotients is
non-degenerate if `a_1 ⋯ a_ℓ ≠ 0`.

**Theorem.** If `√m` has a `(1, ℓ)`-type PICF expansion, then it has a non-degenerate one. Hence
`M_{1,ℓ} = M*_{1,ℓ}` and `M*_{1,ℓ} = M*_{N,ℓ}` for all `N, ℓ ≥ 1`.

**Idea.** Two local rewritings of the period, both preserving the matrix `M(a_1) ⋯ M(a_ℓ)` up to sign:

* a zero can be removed, shortening the period by two: `M(x) M(0) M(y) = M(x + y)`;
* a period without zeros can be lengthened by two without creating zeros:
  `M(x − 1) M(2) M(−1) M(y + 2) = −M(x) M(y)` and three variants, one of which always applies.

Induction on `ℓ` finishes. Theorem 1 of the paper is needed in exactly one case (a zero in the last
position of the period turns a `(1, ℓ)`-type expansion into a `(2, ℓ−2)`-type one).

## What is verified, and how

| Claim | Evidence |
|---|---|
| The five matrix identities; Lemma A (all cases, up to the appeal to Theorem 1); Lemma B; the induction | Lean 4 + Mathlib, `lean/PICF/Basic.lean`; final statement `PICF.exists_nonDeg`, with Theorem 1 of the paper (case `N = 2`) as an explicit hypothesis `PaperTheorem1 m`. Axioms: `propext, Classical.choice, Quot.sound` only |
| Explicit non-degenerate `(1,4)`- and `(1,5)`-type expansions for every `m ≤ 300` found in `M_{1,4}` (162 values) and `M_{1,5}` (38 values) | Lean kernel (`decide`), `lean/PICF/Certificates.lean`, theorems `table4_spec`, `table5_spec`; same three axioms |
| No counterexample with `m ≤ 3000`, `ℓ ≤ 10`: every `m` found in `M_{1,ℓ}` has an explicit non-degenerate `(1, ℓ)`-type expansion (6493 certificates) | `verify.py 3000`, search S2 (Pell equation + Farey-graph distance, then the constructive proof), each certificate re-checked in exact integer arithmetic; output in `verify_3000.log`, certificates in `certificates.json` |
| The sets `M_{1,ℓ} ∩ [2, 3000]` used above are the right ones for `ℓ ≤ 5` | `verify.py 3000`, search S1 (`search_box.c`): a theory-free box search on the defining equations finds exactly the same sets (54, 556, 83, 838, 148 values for `ℓ = 1, …, 5`), and itself finds a non-degenerate expansion for each of them |
| The checker rejects wrong data; the moves never create zeros; the Farey-distance routine is correct on small cases | `test_verify.py` (10 tests) |

### What is *not* verified here

* **Theorem 1 of the paper** is used as a black box. It is a recent preprint result. I read its proof
  and found no gap, and none of the 6493 computed cases contradicts it, but it is neither re-proved
  nor formalized here.
* **The analytic dictionary** (Proposition D in PROOF.md: an expansion converges to `√m` iff
  `B A B^{-1} = [[u, mv],[v, u]]` with `v ≠ 0`, `uv > 0`) rests on the Brock–Elkies–Jordan criterion as
  quoted in the paper. The Lean development works with the matrix condition only (`IsExp`); the
  link to convergence of continued fractions is not formalized.
* **Completeness of the computed sets `M_{1,ℓ}`.** For `ℓ ≥ 6` they are computed only by S2, which
  examines the first 12 powers of the fundamental unit; this is not a proof that no further `m ≤ 3000`
  belongs to `M_{1,ℓ}`. This affects only the experimental table, not the theorem.
* **Novelty.** No literature search beyond the paper itself was made; the question may have been
  settled elsewhere (for instance in a later version of the paper).

## Files

| File | Content |
|---|---|
| `PROOF.md` | complete proof |
| `picf.py` | exact arithmetic: certificate checker, Pell solutions, Farey distance, the constructive proof |
| `search_box.c` | independent definitional box search |
| `verify.py` | runs both searches and compares them; writes `certificates.json` |
| `test_verify.py` | pytest suite |
| `gen_lean_certs.py` | regenerates `lean/PICF/Certificates.lean` |
| `lean/` | Lean 4 project (`PICF/Basic.lean`, `PICF/Certificates.lean`) |
| `verify_3000.log`, `certificates.json`, `lean_build.log` | outputs of the runs reported above |

## Reproduce

Python 3.10+ and gcc (`pip install pytest`):

```
python3 verify.py            # m <= 1000, about 1 minute
python3 verify.py 3000       # the run reported above, about 3 minutes
python3 -m pytest -q test_verify.py
```

Lean (Lean 4.33.1, Mathlib v4.33.1):

```
cd lean
lake exe cache get
lake build
```

`lake build` prints the `#print axioms` output for `lengthen_by_two`, `shorten`, `exists_nonDeg`,
`table4_spec`, `table5_spec`. The sources contain no `sorry`, `admit`, `native_decide`, `unsafe` or
custom axiom.

## Scope

The claim is exactly the Theorem above, conditional on the two cited inputs. No claim is made about
`(N, ℓ)`-type expansions with `N ≥ 2` beyond the stated corollary, about minimal period lengths, or
about fields other than `ℚ(√m)` with `m` a positive non-square integer.
