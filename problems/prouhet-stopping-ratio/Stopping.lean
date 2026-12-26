import Std

namespace Stopping

/-- Both compared players add n to every earlier distance at the
    next stopping length. Their last new distances are 2 and 1. -/
def squares (xs : List Int) := (xs.map (fun x => x*x)).sum

theorem shift (xs : List Int) (n : Int) :
    squares (xs.map (· + n)) =
    squares xs + 2*n*xs.sum + xs.length * n*n := by
  induction xs with
  | nil => simp [squares]
  | cons x xs ih =>
    simp only [squares, List.map_cons, List.sum_cons, List.length_cons,
      Int.natCast_add, Int.natCast_one] at *
    grind

theorem adjacent_squares (xs ys : List Int) (n : Int)
    (rounds : xs.length = ys.length) :
    squares xs ≠ squares ys ∨
    squares (2 :: xs.map (· + n)) ≠ squares (1 :: ys.map (· + n)) := by
  have hx := shift xs n
  have hy := shift ys n
  rw [rounds] at hx
  have eq : squares (2 :: xs.map (· + n)) - squares (1 :: ys.map (· + n)) =
      squares xs - squares ys + 2*(n*(xs.sum-ys.sum)) + 3 := by
    change 2*2 + squares (xs.map (· + n)) - (1*1 + squares (ys.map (· + n))) = _
    grind
  omega

open Std Lean.Grind
variable {K : Type} [Field K] [LE K] [LT K] [LawfulOrderLT K] [IsLinearOrder K] [OrderedRing K]

/-- Drift of the old picks, with the number of rounds represented
    in the field. Early rounds cost at most b/r and later rounds a/r. -/
theorem drift (a b r early late old : K) (pos : 0 < r)
    (partition : early+late = r) (count : r ≤ 3*early) (small : b < a)
    (bound : -(early*b+late*a) ≤ r*old) :
    -(2*a+b) ≤ 3*old := by
  have t := OrderedRing.mul_nonneg (show 0 ≤ 3*early-r by grind) (show 0 ≤ a-b by grind)
  have p : (early+late-r)*a = 0 := by rw [partition]; grind
  apply Classical.byContradiction
  intro h
  have strict := OrderedRing.mul_lt_mul_of_pos_left (show 3*old < -(2*a+b) by grind) pos
  grind

/-- The chosen pair gains a fresh contribution at least a, so the
    absolute scaled gain difference at one of the stops is ≥ (a-b)/6. -/
theorem adjacent_exp (a b prev old fresh now : K)
    (change : now = prev + old + fresh)
    (bound : -(2*a+b) ≤ 3*old) (last : a ≤ fresh) :
    6*prev ≤ -(a-b) ∨ a-b ≤ 6*now := by grind

#print axioms adjacent_squares
#print axioms drift
#print axioms adjacent_exp
end Stopping
