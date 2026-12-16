# A counterexample to Conjecture 5.2 of arXiv:2612.11603

**Claim.** The integer

    n = 3^14 + 6 = 4782975 = 3 · 5² · 63773

is a counterexample to Conjecture 5.2 of C.-L. Chung, *On the greatest common divisor of
central binomial coefficients with coprime lower and upper indices*
([arXiv:2612.11603](https://arxiv.org/abs/2612.11603)).

## The conjecture

For an integer n ≥ 2 let p^e be the largest prime power not exceeding n, and b(n) = n − p^e.
Let

    B₁(n) = { C(n,k) : b(n) < k < n − b(n),  gcd(n,k) = 1 }.

> **Conjecture 5.2 (Chung).** For every odd integer n > 2 that is not a prime power,
> gcd B₁(n) = n·p.

## The result

For n = 4782975: p = 4782971 (prime), e = 1, b(n) = 4, and

    9 | gcd B₁(n)    but    9 ∤ n·p,

so gcd B₁(n) ≠ n·p. Computation further gives gcd B₁(n) = 3·n·p = 68630492156175.

**Proof sketch** (full proof: [`proof.tex`](proof.tex) / [`proof.pdf`](proof.pdf)).
For gcd(n,k) = 1, the identity k·C(n,k) = n·C(n−1,k−1) gives
ν₃ C(n,k) = 1 + ν₃ C(n−1,k−1), and by Lucas' theorem 3 ∤ C(n−1,k−1) iff every ternary digit
of k−1 is ≤ the corresponding digit of n−1 (this is Lemma 3.1 of the paper). Here

    n − 1 = 3^14 + 5 = (1,0,0,0,0,0,0,0,0,0,0,0,0,1,2)₃   (most significant digit first),

so only twelve k qualify: k ∈ {1,…,6} ∪ {n−5,…,n}. Of these, only k = 5, 6, n−5 lie in the
band 4 < k < n−4, and gcd(n,5) = 5, gcd(n,6) = 3, gcd(n,n−5) = 5. Hence every element of
B₁(n) is divisible by 9, while ν₃(n·p) = 1.

## What is verified, and how

| Statement | Lean 4 (kernel-checked) | Python (exact integers) |
|---|---|---|
| n = 3·5²·63773, n odd, n not a prime power | yes | yes |
| 4782971 is prime | yes (`norm_num`) | yes (trial division + deterministic Miller–Rabin) |
| 4782971 is the largest prime power ≤ n, so b(n) = n − p^e = 4 | yes | yes |
| b(n) = 4 from Soulé's original definition of b(n) (`souleB_n₀`) | yes | yes |
| 3 ∤ C(n−1,j) ⇒ j ∈ {0..5} ∪ {3^14..3^14+5} | yes (Lucas congruence from Mathlib) | yes |
| 9 divides C(n,k) for every admissible k | yes | yes (3 independent routines) |
| 9 ∤ n·p, hence gcd B₁(n) ≠ n·p | yes | yes |
| Negation of the conjecture with b(n) = n − p^e (`not_conjectureOdd`) | yes | – |
| Negation of the conjecture with Soulé's b(n) (`not_conjectureOddSoule`) | yes | – |
| min ν₃ over B₁(n) is exactly 2 (at k = 3^13 + 1) | **no** | yes |
| gcd B₁(n) = 3·n·p exactly | **no** | yes |
| gcd B₁(n) = n·p for all odd non-prime-power n ≤ 20000, every prime checked | **no** | yes (`scan.py --full 20000`) |
| No other counterexample among odd n ≤ 3·10⁷ | **no** | yes (`scan.py 30000000`, conditional, see below) |

The three Python routines for ν₃ are: (A′) a table of ν₃(m!) built by direct accumulation,
(B) Kummer carry counting for each of the 2 550 874 admissible k, (C) direct enumeration of the
digit-dominated candidates. `test_verify.py` cross-checks these against exact big-integer
binomials for small n, re-derives Granville's formula b(n) = n − p^e from Soulé's definition
for n < 220, reproduces statements from the paper (conjecture true for small odd n; the
examples 249, 519, 2^r+2), and checks C(n, 3^13+1) mod 9 and mod 27 with the exact
4.4-million-bit integer.

### Remaining gaps (please read)

* Granville's theorem b(n) = n − p^e is **not** formalized in general. This does not affect
  the result: `lean/ConjOdd/Soule.lean` proves directly that Soulé's b(n) is 4 for this n, and
  `not_conjectureOddSoule` refutes the conjecture with b(n) quantified by Soulé's definition.
* The exact value gcd B₁(n) = 3np and all search results rest on Python only.
* `scan.py` (default mode) decides two explicit conditions (S1), (S2) on the primes q | n;
  see `proof.tex`, "The search over odd n". A failure of either is an unconditional
  counterexample. That (S1) and (S2) together imply gcd B₁(n) = n·p uses Lemma 3.3 and
  Proposition 4.2(ii) of the paper, whose proofs were read but not formalized or recomputed
  beyond n = 20000. So "only counterexample up to 3·10⁷" and "least counterexample" are
  unconditional up to 20000 (`--full`) and conditional on those two results above that.
* This has not been peer reviewed, and the paper's author has not been contacted by this
  repository at the time of writing.

## Reproducing

Python ≥ 3.9, standard library only:

    python3 verify.py                  # ~25 s; ends with "ALL CHECKS PASSED"
    python3 -m unittest -v test_verify # ~1 min; "Ran 14 tests ... OK"
    python3 scan.py 5000000            # prints exactly one counterexample, n = 4782975
    python3 scan.py --full 20000       # ~5 min; paper-independent; 0 counterexamples

Lean 4 (toolchain `leanprover/lean4:v4.33.1`, Mathlib `v4.33.1`, pinned in
`lean/lake-manifest.json`):

    cd lean
    lake exe cache get      # download prebuilt Mathlib
    lake build              # "Build completed successfully"
    lake env lean Audit.lean

Expected output of the last command:

    'ConjOdd.not_conjectureOdd' depends on axioms: [propext, Classical.choice, Quot.sound]
    'ConjOdd.not_conjectureOddSoule' depends on axioms: [propext, Classical.choice, Quot.sound]
    'ConjOdd.souleB_n₀' depends on axioms: [propext, Classical.choice, Quot.sound]
    'ConjOdd.gcdB1_ne' depends on axioms: [propext, Classical.choice, Quot.sound]
    'ConjOdd.nine_dvd_gcdB1' depends on axioms: [propext, Classical.choice, Quot.sound]
    'ConjOdd.p₀_largest' depends on axioms: [propext, Classical.choice, Quot.sound]

The Lean source contains no `sorry`, `admit`, `native_decide`, `unsafe`, or declared axioms.

## Files

* `proof.tex`, `proof.pdf` – written proof.
* `verify.py` – exact verification for n = 4782975.
* `test_verify.py` – tests of the verifier and of our reading of the paper's definitions.
* `scan.py` – search over odd n.
* `lean/ConjOdd/Counterexample.lean` – Lean 4 formalization; main theorems
  `nine_dvd_gcdB1`, `gcdB1_ne`, `not_conjectureOdd`.
* `lean/ConjOdd/Soule.lean` – Soulé's b(n₀) = 4 without Granville's theorem; `souleB_n₀`,
  `not_conjectureOddSoule`.

## Reference

C.-L. Chung, *On the greatest common divisor of central binomial coefficients with coprime
lower and upper indices*, arXiv:2612.11603.

License: MIT.
