import Std

namespace TriangleShift

def entry (p q : Int) : Nat → Nat → Int
  | 0, k => if k = 0 then p else 0
  | 1, k => if k = 0 then q else 0
  | n+2, k => entry p q (n+1) k - if 2 ≤ k then entry p q n (k-2) else 0

theorem shift (p q : Int) (n k : Nat) :
    entry (p+1) (q+1) n k - entry p q n k = entry 1 1 n k := by
  induction n using Nat.strongRecOn generalizing k with
  | ind n h =>
  match n with
  | 0 => simp [entry]; split <;> omega
  | 1 => simp [entry]; split <;> omega
  | n+2 =>
    simp only [entry]
    have := h n (by omega) (k-2)
    have := h (n+1) (by omega) k
    split <;> omega

#print axioms shift
end TriangleShift
