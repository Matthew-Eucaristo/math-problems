import Std

open Std Lean.Grind

namespace SixArm

variable {K : Type} [Field K] [LE K] [LT K] [LawfulOrderLT K] [IsLinearOrder K] [OrderedRing K]

/-- Unit arms. A trap lies on a given arm with probability 9/29.
    Its conditional chance h of hitting an interval of length x
    satisfies 9h ≥ 20x - 11. -/
theorem interval (x h p : K) (length : 0 ≤ x)
    (cover : 20*x - 11 ≤ 9*h) (survival : 29*p = 29 - 9*h) :
    29 * (x*p) ≤ 20 := by
  have bound : 29*p ≤ 40 - 20*x := by grind
  have := OrderedRing.mul_le_mul_of_nonneg_left bound length
  have := OrderedRing.sq_nonneg (a := x-1)
  grind

/-- k saturated arms, u total length of the partial prefixes,
    s actual length, p unconditional survival probability. -/
theorem central (k u s p : K) (saturated : k = 0 ∨ k = 1 ∨ k = 2 ∨ k = 3 ∨ k = 4)
    (partialLength : 0 ≤ u) (length : s ≤ k+u) (prob : 0 ≤ p)
    (firstTrapBound : 7830*p ≤ 25*(5-k)*(9*(6-k)-20*u)) :
    29*(s*p) ≤ 20 := by
  have poly : (k+u)*(5-k)*(9*(6-k)-20*u) ≤ 216 := by
    rcases saturated with rfl|rfl|rfl|rfl|rfl
    · have := OrderedRing.sq_nonneg (a := 20*u-27)
      grind
    · have := OrderedRing.sq_nonneg (a := 8*u-5)
      grind
    all_goals have := OrderedRing.sq_nonneg (a := u); grind
  have nonneg : 0 ≤ k+u := by grind
  have lp := OrderedRing.mul_le_mul_of_nonneg_right length prob
  have bound := OrderedRing.mul_le_mul_of_nonneg_left firstTrapBound nonneg
  grind

/-- Counting the ordered distinct arm choices and ignoring the second
    trap's chance of hitting a partial prefix gives firstTrapBound.
    f is the sum of the conditional hit probabilities on partial arms,
    q is the survival probability conditional on the two-arm defense. -/
theorem first_trap (k u f q p : K) (four : k ≤ 4)
    (partialHit : 9*f = 20*u) (skip : 30*q ≤ (5-k)*(6-k-f)) (mix : 29*p = 25*q) :
    7830*p ≤ 25*(5-k)*(9*(6-k)-20*u) := by
  have h := OrderedRing.mul_le_mul_of_nonneg_left
    (show 20*u ≤ 9*f by grind) (show 0 ≤ 5-k by grind)
  grind

theorem five_or_six (s p : K) (forced : p = 0) : 29*(s*p) ≤ 20 := by grind

/-- Multiply the attack's expected payoff in arm units by 29·15.
    a and b count safe singleton and pair attacks respectively. -/
theorem attack (a b : Nat) (cases : (5 ≤ a ∧ b = 0) ∨ (4 ≤ a ∧ 6 ≤ b)) :
    300 ≤ 60*a + 10*b := by omega

#print axioms interval
#print axioms central
#print axioms first_trap
#print axioms five_or_six
#print axioms attack

end SixArm
