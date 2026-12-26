import Std

open Std Lean.Grind
namespace Draft

variable {K : Type} [Field K] [LE K] [LT K] [LawfulOrderLT K] [IsLinearOrder K] [OrderedRing K]

/-- hi and lo are round extrema. gap r is the signed cumulative gain
    difference after round r (zero-based) of the round-zero first
    player minus the round-zero last player. -/
structure Play (hi lo gap : Nat → K) : Prop where
  first : gap 0 = hi 0 - lo 0
  ordered : ∀ r, hi (r+1) ≤ lo r
  loss : ∀ r, gap (r+1) ≥ gap r - (hi (r+1) - lo (r+1))

/-- One pick each within the same round implies the loss inequality. -/
theorem one_round (a b c d top bottom : K) (pickA : bottom ≤ c) (pickB : d ≤ top) :
    (a+c) - (b+d) ≥ (a-b) - (top - bottom) := by grind

/-- Charge every future correction to a different part of the tail drop. -/
theorem budget {hi lo gap : Nat → K} (game : Play hi lo gap) (r : Nat) :
    hi 0 - lo 0 - (hi 1 - lo (r+1)) ≤ gap (r+1) := by
  induction r with
  | zero =>
    have := game.first
    have := game.loss 0
    grind
  | succ r ih =>
    have := game.ordered (r+1)
    have := game.loss (r+1)
    grind

/-- Opening gap at least 1/2. First remaining pick at most 2+2/5.
    Last value at least 2−1/20. This forces a margin of 1/20. -/
theorem margin {hi lo gap : Nat → K} (game : Play hi lo gap) (r : Nat)
    (opening : 1 ≤ 2*(hi 0 - lo 0)) (tail : 5*hi 1 ≤ 12)
    (floorVal : 39 ≤ 20*lo (r+1)) : 1 ≤ 20*gap (r+1) := by
  have := budget game r
  grind

/-- The next two hypotheses are on the family indexed by its total
    length in rounds. The amount R=0 or 1 is never used. -/
theorem no_constant (D δ : Nat → K)
    (lower : ∀ R, 2 ≤ R → 1 ≤ 20*D R)
    (vanish : ∀ ε : K, 0 < ε → ∃ N : Nat, ∀ R ≥ N, δ R < ε)
    (C : K) (pos : 0 < C) (start : Nat) :
    ∃ R ≥ start, C * δ R < D R := by
  have p : 0 < 20*C := by grind
  obtain ⟨N,h⟩ := vanish _ (Field.IsOrdered.inv_pos_iff.mpr p)
  let R := start + N + 2
  have small := h R (by unfold R; omega)
  have scale := OrderedRing.mul_lt_mul_of_pos_left small p
  rw [Field.mul_inv_cancel (Preorder.ne_of_gt p)] at scale
  have large := lower R (by unfold R; omega)
  exact ⟨R,by unfold R; omega,by grind⟩

#print axioms one_round
#print axioms budget
#print axioms margin
#print axioms no_constant
end Draft
