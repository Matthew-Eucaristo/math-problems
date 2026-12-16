/-
Soulé's definition of `b(n)` for `n = 3 ^ 14 + 6`.

The paper (arXiv:2612.11603) defines `b(n)` as the least `b ≥ 0` such that the binomial
coefficients `C(n, k)` with `b < k < n - b` have a nontrivial common divisor, and then quotes
Granville's theorem `b(n) = n - p ^ e`. This file proves directly, for `n₀ = 4782975`, that
Soulé's `b(n₀)` equals `4 = n₀ - p₀`, so that the main theorem does not depend on Granville's
theorem.
-/
import ConjOdd.Counterexample
import Mathlib.Tactic

namespace ConjOdd

/-- The gcd of the binomial coefficients `C(n, k)` with `b < k < n - b`. -/
def gcdBand (n b : ℕ) : ℕ := (Finset.Ioo b (n - b)).gcd fun k => n.choose k

/-- `b` is Soulé's `b(n)`: the least `b` for which the `C(n, k)` with `b < k < n - b` have a
nontrivial common divisor, i.e. their gcd is not `1`. -/
def IsSouleB (n b : ℕ) : Prop := gcdBand n b ≠ 1 ∧ ∀ b' < b, gcdBand n b' = 1

/-- Lucas: `C(n, q) ≡ ⌊n / q⌋ (mod q)` for a prime `q`. -/
theorem choose_prime_modEq {q : ℕ} (hq : q.Prime) (n : ℕ) : n.choose q ≡ n / q [MOD q] := by
  have : Fact q.Prime := ⟨hq⟩
  have h : n.choose q ≡ (n % q).choose (q % q) * (n / q).choose (q / q) [MOD q] :=
    Choose.choose_modEq_choose_mod_mul_choose_div_nat
  rwa [Nat.mod_self, Nat.div_self hq.pos, Nat.choose_zero_right, Nat.choose_one_right,
    one_mul] at h

theorem not_dvd_choose_prime {q : ℕ} (hq : q.Prime) {n : ℕ} (h : ¬ q ∣ n / q) :
    ¬ q ∣ n.choose q := fun hd =>
  h ((choose_prime_modEq hq n).dvd_iff (dvd_refl q) |>.mp hd)

/-- `p₀` divides every `C(n₀, k)` with `4 < k < n₀ - 4`. -/
theorem p₀_dvd_choose (k : ℕ) (hlo : 4 < k) (hhi : k < n₀ - 4) : p₀ ∣ n₀.choose k := by
  have : Fact p₀.Prime := ⟨p₀_prime⟩
  have h : n₀.choose k ≡ (n₀ % p₀).choose (k % p₀) * (n₀ / p₀).choose (k / p₀) [MOD p₀] :=
    Choose.choose_modEq_choose_mod_mul_choose_div_nat
  have hk : k < p₀ := by simp only [n₀, p₀] at hhi ⊢; omega
  have e : n₀ % p₀ = 4 := by norm_num [n₀, p₀]
  rw [e, Nat.mod_eq_of_lt hk, Nat.choose_eq_zero_of_lt hlo, zero_mul] at h
  exact Nat.modEq_zero_iff_dvd.mp h

theorem p₀_dvd_gcdBand : p₀ ∣ gcdBand n₀ 4 := by
  refine Finset.dvd_gcd fun k hk => ?_
  rw [Finset.mem_Ioo] at hk
  exact p₀_dvd_choose k hk.1 hk.2

theorem choose_n₀_four :
    n₀.choose 4 = 3 * 5 ^ 2 * 7 * 13 * 97 * 3793 * 63773 * 341641 * 398581 := by
  unfold n₀
  rw [Nat.choose_eq_descFactorial_div_factorial]
  norm_num [Nat.descFactorial_eq_div]

/-- One step of Lucas' theorem when the last base-`q` digits of `n` and `k` are both `0`. -/
theorem lucas_zero {q n k c d : ℕ} (hq : q.Prime) (h1 : n % q = 0) (h2 : k % q = 0)
    (h3 : n / q = c) (h4 : k / q = d) : n.choose k ≡ c.choose d [MOD q] := by
  have : Fact q.Prime := ⟨hq⟩
  have h : n.choose k ≡ (n % q).choose (k % q) * (n / q).choose (k / q) [MOD q] :=
    Choose.choose_modEq_choose_mod_mul_choose_div_nat
  rwa [h1, h2, h3, h4, Nat.choose_self, one_mul] at h

/-- Lucas' theorem for `k < q` equal to the last base-`q` digit of `n`. -/
theorem lucas_top {q n k : ℕ} (hq : q.Prime) (hk : k < q) (h1 : n % q = k) :
    n.choose k ≡ 1 [MOD q] := by
  have : Fact q.Prime := ⟨hq⟩
  have h : n.choose k ≡ (n % q).choose (k % q) * (n / q).choose (k / q) [MOD q] :=
    Choose.choose_modEq_choose_mod_mul_choose_div_nat
  rwa [h1, Nat.mod_eq_of_lt hk, Nat.div_eq_of_lt hk, Nat.choose_self, Nat.choose_zero_right,
    one_mul] at h

/-- `3 ∤ C(n₀, 6)`, by Lucas' theorem applied twice. -/
theorem three_not_dvd : ¬ 3 ∣ n₀.choose 6 := by
  have h1 : n₀.choose 6 ≡ Nat.choose 1594325 2 [MOD 3] :=
    lucas_zero Nat.prime_three (by norm_num [n₀]) (by norm_num) (by norm_num [n₀]) (by norm_num)
  have h2 : Nat.choose 1594325 2 ≡ 1 [MOD 3] :=
    lucas_top Nat.prime_three (by norm_num) (by norm_num)
  intro hd
  have h3 : 3 ∣ 1 := ((h1.trans h2).dvd_iff (dvd_refl 3)).mp hd
  omega

/-- `5 ∤ C(n₀, 25)`, by Lucas' theorem applied twice. -/
theorem five_not_dvd : ¬ 5 ∣ n₀.choose 25 := by
  have h5 : Nat.Prime 5 := by norm_num
  have h1 : n₀.choose 25 ≡ Nat.choose 956595 5 [MOD 5] :=
    lucas_zero h5 (by norm_num [n₀]) (by norm_num) (by norm_num [n₀]) (by norm_num)
  have h2 : Nat.choose 956595 5 ≡ 956595 / 5 [MOD 5] := choose_prime_modEq h5 _
  intro hd
  have h3 : 5 ∣ 956595 / 5 := ((h1.trans h2).dvd_iff (dvd_refl 5)).mp hd
  omega

/-- The `C(n₀, k)` with `3 < k < n₀ - 3` have no common prime divisor. -/
theorem gcdBand_three : gcdBand n₀ 3 = 1 := by
  by_contra hne
  obtain ⟨q, hq, hqg⟩ := Nat.exists_prime_and_dvd hne
  have hmem : ∀ k, 3 < k → k < n₀ - 3 → q ∣ n₀.choose k := fun k h1 h2 =>
    hqg.trans (Finset.gcd_dvd (Finset.mem_Ioo.mpr ⟨h1, h2⟩))
  have h4 := hmem 4 (by norm_num) (by norm_num [n₀])
  rw [choose_n₀_four] at h4
  have key : ∀ r : ℕ, r.Prime → q ∣ r → q = r := fun r hr h =>
    (Nat.prime_dvd_prime_iff_eq hq hr).mp h
  simp only [hq.dvd_mul] at h4
  rcases h4 with (((((((h | h) | h) | h) | h) | h) | h) | h) | h
  · obtain rfl := key 3 (by norm_num) h
    exact three_not_dvd (hmem 6 (by norm_num) (by norm_num [n₀]))
  · obtain rfl := key 5 (by norm_num) (hq.dvd_of_dvd_pow h)
    exact five_not_dvd (hmem 25 (by norm_num) (by norm_num [n₀]))
  · obtain rfl := key 7 (by norm_num) h
    exact not_dvd_choose_prime hq (by norm_num [n₀]) (hmem 7 (by norm_num) (by norm_num [n₀]))
  · obtain rfl := key 13 (by norm_num) h
    exact not_dvd_choose_prime hq (by norm_num [n₀]) (hmem 13 (by norm_num) (by norm_num [n₀]))
  · obtain rfl := key 97 (by norm_num) h
    exact not_dvd_choose_prime hq (by norm_num [n₀]) (hmem 97 (by norm_num) (by norm_num [n₀]))
  · obtain rfl := key 3793 (by norm_num) h
    exact not_dvd_choose_prime hq (by norm_num [n₀])
      (hmem 3793 (by norm_num) (by norm_num [n₀]))
  · obtain rfl := key 63773 (by norm_num) h
    exact not_dvd_choose_prime hq (by norm_num [n₀])
      (hmem 63773 (by norm_num) (by norm_num [n₀]))
  · obtain rfl := key 341641 (by norm_num) h
    exact not_dvd_choose_prime hq (by norm_num [n₀])
      (hmem 341641 (by norm_num) (by norm_num [n₀]))
  · obtain rfl := key 398581 (by norm_num) h
    exact not_dvd_choose_prime hq (by norm_num [n₀])
      (hmem 398581 (by norm_num) (by norm_num [n₀]))

/-- Soulé's `b(n₀)` equals `4`, proved without Granville's theorem. -/
theorem souleB_n₀ : IsSouleB n₀ 4 := by
  refine ⟨fun h => ?_, fun b' hb' => ?_⟩
  · have := p₀_dvd_gcdBand
    rw [h] at this
    exact p₀_prime.one_lt.ne' (Nat.dvd_one.mp this)
  · have hsub : Finset.Ioo 3 (n₀ - 3) ⊆ Finset.Ioo b' (n₀ - b') := by
      intro k hk
      rw [Finset.mem_Ioo] at hk ⊢
      omega
    have hdvd : gcdBand n₀ b' ∣ gcdBand n₀ 3 := Finset.gcd_mono hsub
    rw [gcdBand_three] at hdvd
    exact Nat.dvd_one.mp hdvd

/-- Soulé's `b(n)` is unique when it exists. -/
theorem IsSouleB.unique {n b c : ℕ} (hb : IsSouleB n b) (hc : IsSouleB n c) : b = c := by
  rcases lt_trichotomy b c with h | h | h
  · exact absurd (hc.2 b h) hb.1
  · exact h
  · exact absurd (hb.2 c h) hc.1

/-- Conjecture 5.2 of arXiv:2612.11603 with `b(n)` given by Soulé's definition and `p(n)` the
prime whose power is the largest prime power not exceeding `n`. -/
def ConjectureOddSoule : Prop :=
  ∀ n p e b : ℕ, Odd n → 2 < n → ¬ IsPrimePow n → p.Prime → 0 < e →
    IsLargestPrimePowLE (p ^ e) n → IsSouleB n b → gcdB1 n b = n * p

/-- Conjecture 5.2 is false also when `b(n)` is read with Soulé's definition. -/
theorem not_conjectureOddSoule : ¬ ConjectureOddSoule := fun h =>
  not_nine_dvd_mul
    (h n₀ p₀ 1 4 n₀_odd (by norm_num [n₀]) n₀_not_isPrimePow p₀_prime one_pos p₀_largest
      souleB_n₀ ▸ nine_dvd_gcdB1)

end ConjOdd
