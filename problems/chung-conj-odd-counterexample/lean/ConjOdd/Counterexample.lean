/-
A counterexample to Conjecture 5.2 (`conj-odd`) of
C.-L. Chung, "On the greatest common divisor of central binomial coefficients
with coprime lower and upper indices", arXiv:2612.11603.

Conjecture. For every odd integer `n > 2` that is not a prime power,
`gcd B₁(n) = n * p`, where `p ^ e` is the largest prime power not exceeding `n`,
`b(n) = n - p ^ e`, and
`B₁(n) = { C(n, k) : b(n) < k < n - b(n), gcd(n, k) = 1 }`.

This file proves that `n = 3 ^ 14 + 6 = 4782975` violates the conjecture:
`9 ∣ gcd B₁(n)` while `9 ∤ n * p`.
-/
import Mathlib.Algebra.GCDMonoid.Finset
import Mathlib.Algebra.IsPrimePow
import Mathlib.Data.Nat.Choose.Lucas
import Mathlib.Data.Nat.Factorization.PrimePow
import Mathlib.Data.Nat.Multiplicity
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.NormNum.Prime

namespace ConjOdd

/-- `gcd B₁(n)` for a band parameter `b`: the gcd of the binomial coefficients `C(n, k)`
with `b < k < n - b` and `gcd(n, k) = 1`. (The gcd of the empty family is `0`.) -/
def gcdB1 (n b : ℕ) : ℕ :=
  ((Finset.Ioo b (n - b)).filter fun k => Nat.Coprime n k).gcd fun k => n.choose k

/-- `q` is the largest prime power not exceeding `n`. -/
def IsLargestPrimePowLE (q n : ℕ) : Prop :=
  IsPrimePow q ∧ q ≤ n ∧ ∀ m, q < m → m ≤ n → ¬ IsPrimePow m

/-- Conjecture 5.2 of arXiv:2612.11603, with `b(n) = n - p ^ e` (Granville's formula, which
the paper uses as its working description of the Soulé threshold). -/
def ConjectureOdd : Prop :=
  ∀ n p e : ℕ, Odd n → 2 < n → ¬ IsPrimePow n → p.Prime → 0 < e →
    IsLargestPrimePowLE (p ^ e) n → gcdB1 n (n - p ^ e) = n * p

/-- The counterexample `n = 3 ^ 14 + 6`. -/
def n₀ : ℕ := 4782975

/-- The prime `p(n₀)`. -/
def p₀ : ℕ := 4782971

theorem n₀_eq : n₀ = 3 ^ 14 + 6 := by norm_num [n₀]

theorem n₀_factorization : n₀ = 3 * 5 ^ 2 * 63773 := by norm_num [n₀]

theorem p₀_prime : p₀.Prime := by norm_num [p₀]

theorem n₀_odd : Odd n₀ := ⟨2391487, by norm_num [n₀]⟩

/-- A number with two distinct prime divisors is not a prime power. -/
theorem not_isPrimePow_of_two_primes {m a b : ℕ} (ha : a.Prime) (hb : b.Prime) (hab : a ≠ b)
    (ham : a ∣ m) (hbm : b ∣ m) : ¬ IsPrimePow m := by
  intro h
  obtain ⟨q, -, hq⟩ := isPrimePow_iff_unique_prime_dvd.mp h
  exact hab ((hq a ⟨ha, ham⟩).trans (hq b ⟨hb, hbm⟩).symm)

theorem n₀_not_isPrimePow : ¬ IsPrimePow n₀ :=
  not_isPrimePow_of_two_primes (a := 3) (b := 5) (by norm_num) (by norm_num) (by norm_num)
    (by norm_num [n₀]) (by norm_num [n₀])

/-- `p₀ = p₀ ^ 1` is the largest prime power not exceeding `n₀`; hence `p(n₀) = p₀`,
`e(n₀) = 1` and `b(n₀) = n₀ - p₀ = 4`. -/
theorem p₀_largest : IsLargestPrimePowLE (p₀ ^ 1) n₀ := by
  refine ⟨?_, by norm_num [p₀, n₀], ?_⟩
  · rw [pow_one]; exact p₀_prime.isPrimePow
  · intro m hlo hhi
    simp only [p₀, n₀, pow_one] at hlo hhi
    interval_cases m
    · exact not_isPrimePow_of_two_primes (a := 2) (b := 3) (by norm_num) (by norm_num)
        (by norm_num) (by norm_num) (by norm_num)
    · exact not_isPrimePow_of_two_primes (a := 13) (b := 97) (by norm_num) (by norm_num)
        (by norm_num) (by norm_num) (by norm_num)
    · exact not_isPrimePow_of_two_primes (a := 2) (b := 7) (by norm_num) (by norm_num)
        (by norm_num) (by norm_num) (by norm_num)
    · exact not_isPrimePow_of_two_primes (a := 3) (b := 5) (by norm_num) (by norm_num)
        (by norm_num) (by norm_num) (by norm_num)

/-- Lucas' theorem applied to `n₀ - 1 = 3 ^ 14 + 5 = (1,0,0,0,0,0,0,0,0,0,0,0,0,1,2)₃`:
if `3 ∤ C(3 ^ 14 + 5, j)` then `j ∈ {0, …, 5} ∪ {3 ^ 14, …, 3 ^ 14 + 5}`. -/
theorem lucas_exclusion (j : ℕ) (h : ¬ 3 ∣ Nat.choose (3 ^ 14 + 5) j) :
    j ≤ 5 ∨ (3 ^ 14 ≤ j ∧ j ≤ 3 ^ 14 + 5) := by
  have : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩
  have h1 : Nat.choose (3 ^ 14 + 5) j ≡
      Nat.choose ((3 ^ 14 + 5) % 3) (j % 3) * Nat.choose ((3 ^ 14 + 5) / 3) (j / 3) [MOD 3] :=
    Choose.choose_modEq_choose_mod_mul_choose_div_nat
  have h2 : Nat.choose ((3 ^ 14 + 5) / 3) (j / 3) ≡
      Nat.choose ((3 ^ 14 + 5) / 3 % 3) (j / 3 % 3) *
        Nat.choose ((3 ^ 14 + 5) / 3 / 3) (j / 3 / 3) [MOD 3] :=
    Choose.choose_modEq_choose_mod_mul_choose_div_nat
  have e2 : (3 ^ 14 + 5) / 3 % 3 = 1 := by norm_num
  have e3 : (3 ^ 14 + 5) / 3 / 3 = 3 ^ 12 := by norm_num
  rw [e2, e3] at h2
  have hA : ¬ 3 ∣ Nat.choose ((3 ^ 14 + 5) / 3) (j / 3) := fun hd =>
    h (Nat.modEq_zero_iff_dvd.mp
      (h1.trans (Nat.modEq_zero_iff_dvd.mpr (Dvd.dvd.mul_left hd _))))
  have hB : ¬ 3 ∣ Nat.choose (3 ^ 12) (j / 3 / 3) := fun hd =>
    hA (Nat.modEq_zero_iff_dvd.mp
      (h2.trans (Nat.modEq_zero_iff_dvd.mpr (Dvd.dvd.mul_left hd _))))
  have hC : ¬ 3 ∣ Nat.choose 1 (j / 3 % 3) := fun hd =>
    hA (Nat.modEq_zero_iff_dvd.mp
      (h2.trans (Nat.modEq_zero_iff_dvd.mpr (Dvd.dvd.mul_right hd _))))
  have hmid : j / 3 % 3 ≤ 1 := by
    by_contra hlt
    exact hC (by rw [Nat.choose_eq_zero_of_lt (by omega)]; exact dvd_zero 3)
  have htop : j / 3 / 3 = 0 ∨ j / 3 / 3 = 3 ^ 12 := by
    by_contra hne
    rw [not_or] at hne
    exact hB (Nat.Prime.dvd_choose_pow Nat.prime_three hne.1 hne.2)
  norm_num at htop ⊢
  omega

/-- Every binomial coefficient in `B₁(n₀)` is divisible by `9`. -/
theorem nine_dvd_choose (k : ℕ) (hlo : 4 < k) (hhi : k < n₀ - 4) (hcop : Nat.Coprime n₀ k) :
    9 ∣ Nat.choose n₀ k := by
  unfold n₀ at *
  obtain ⟨j, rfl⟩ : ∃ j, k = j + 1 := ⟨k - 1, by omega⟩
  have hk3 : Nat.Coprime 3 (j + 1) := Nat.Coprime.coprime_dvd_left (by norm_num) hcop
  have hk5 : Nat.Coprime 5 (j + 1) := Nat.Coprime.coprime_dvd_left (by norm_num) hcop
  have h3' : ¬ 3 ∣ j + 1 := fun hd => by
    have := Nat.eq_one_of_dvd_coprimes hk3 (dvd_refl 3) hd; omega
  have h5' : ¬ 5 ∣ j + 1 := fun hd => by
    have := Nat.eq_one_of_dvd_coprimes hk5 (dvd_refl 5) hd; omega
  -- `3 ∣ C(n₀ - 1, k - 1)`: otherwise `k - 1` is one of 12 explicit values, each excluded.
  have h3 : 3 ∣ Nat.choose 4782974 j := by
    by_contra hnd
    have hj := lucas_exclusion j (by norm_num; exact hnd)
    norm_num at hj
    omega
  -- `k * C(n₀, k) = n₀ * C(n₀ - 1, k - 1)`
  have hmul : (j + 1) * Nat.choose 4782975 (j + 1) = 4782975 * Nat.choose 4782974 j := by
    have := Nat.add_one_mul_choose_eq 4782974 j
    rw [mul_comm]; exact this.symm
  have h9 : 9 ∣ (j + 1) * Nat.choose 4782975 (j + 1) := by
    rw [hmul]
    obtain ⟨c, hc⟩ := h3
    exact ⟨1594325 * c, by rw [hc]; ring⟩
  have hk9 : Nat.Coprime 9 (j + 1) := by
    have h : (9 : ℕ) = 3 ^ 2 := by norm_num
    rw [h]; exact Nat.Coprime.pow_left 2 hk3
  exact hk9.dvd_of_dvd_mul_left h9

/-- `9 ∣ gcd B₁(n₀)`. -/
theorem nine_dvd_gcdB1 : 9 ∣ gcdB1 n₀ 4 := by
  unfold gcdB1
  refine Finset.dvd_gcd fun k hk => ?_
  rw [Finset.mem_filter, Finset.mem_Ioo] at hk
  exact nine_dvd_choose k hk.1.1 hk.1.2 hk.2

/-- `9 ∤ n₀ * p₀`. -/
theorem not_nine_dvd_mul : ¬ 9 ∣ n₀ * p₀ := by norm_num [n₀, p₀]

/-- `gcd B₁(n₀) ≠ n₀ * p₀`. -/
theorem gcdB1_ne : gcdB1 n₀ (n₀ - p₀ ^ 1) ≠ n₀ * p₀ := by
  intro h
  have h4 : n₀ - p₀ ^ 1 = 4 := by norm_num [n₀, p₀]
  rw [h4] at h
  exact not_nine_dvd_mul (h ▸ nine_dvd_gcdB1)

/-- Conjecture 5.2 of arXiv:2612.11603 is false. -/
theorem not_conjectureOdd : ¬ ConjectureOdd := fun h =>
  gcdB1_ne (h n₀ p₀ 1 n₀_odd (by norm_num [n₀]) n₀_not_isPrimePow p₀_prime one_pos p₀_largest)

end ConjOdd
