import Std
namespace AutomatonTails

def step (r : Nat) (a b c : Bool) : Bool :=
  Nat.testBit r (4*a.toNat + 2*b.toNat + c.toNat)

def row (r : Nat) : Nat → Int → Bool
  | 0, i => decide (i = 0)
  | n+1, i => step r (row r n (i-1)) (row r n i) (row r n (i+1))

theorem background (r n : Nat) (hr : r = 169 ∨ r = 233) (i : Int)
    (h : i < -(↑(n+1 : Nat) : Int) ∨ i > ↑(n+1 : Nat)) : row r (n+1) i = true := by
  induction n generalizing i with
  | zero =>
    simp only [row, decide_eq_false (show i-1 ≠ 0 by omega),
      decide_eq_false (show i ≠ 0 by omega), decide_eq_false (show i+1 ≠ 0 by omega)]
    rcases hr with rfl | rfl <;> decide
  | succ n ih =>
    rw [row, ih (i-1) (by omega), ih i (by omega), ih (i+1) (by omega)]
    rcases hr with rfl | rfl <;> decide

set_option maxRecDepth 8000
set_option maxHeartbeats 2000000

theorem ray (n : Nat) (i : Int) (h : 0 ≤ i) : row 169 (n+5) i = true := by
  induction n generalizing i with
  | zero =>
    by_cases e : 5 < i
    · exact background 169 4 (by decide) i (by omega)
    have : i = 0 ∨ i = 1 ∨ i = 2 ∨ i = 3 ∨ i = 4 ∨ i = 5 := by omega
    rcases this with rfl|rfl|rfl|rfl|rfl|rfl <;> decide
  | succ n ih =>
    rw [show n+1+5 = n+5+1 by omega, row, ih i h, ih (i+1) (by omega)]
    cases row 169 (n+5) (i-1) <;> decide

theorem solid (n : Nat) (i : Int) : row 233 (n+4) i = true := by
  induction n generalizing i with
  | zero =>
    by_cases e : i < -4 ∨ 4 < i
    · exact background 233 3 (by decide) i (by omega)
    have : i = -4 ∨ i = -3 ∨ i = -2 ∨ i = -1 ∨ i = 0 ∨ i = 1 ∨ i = 2 ∨ i = 3 ∨ i = 4 := by omega
    rcases this with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl <;> decide
  | succ n ih =>
    rw [show n+1+4 = n+4+1 by omega, row, ih, ih, ih]
    decide

#print axioms background
#print axioms ray
#print axioms solid
end AutomatonTails
