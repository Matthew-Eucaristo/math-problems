import Std

namespace Span

-- If neither single move is allowed, both cross distances are exactly D-1.
theorem tight (D a b u v : Nat) (ha : D ≤ a) (hb : D ≤ b)
    (hu : u < D) (hv : v < D) (au : a ≤ u+1) (av : a ≤ v+1)
    (bu : b ≤ u+1) :
    a = D ∧ b = D ∧ u+1 = D ∧ v+1 = D := by omega

-- A wrong-parity state has a spare unit of distance.
theorem slack (D d e : Nat) (safe : D ≤ d) (wrong : d % 2 ≠ D % 2)
    (move : d ≤ e+1) : D ≤ e := by omega

-- Every edge reverses the interpretation of the anchored coordinate.
def follow (side : Bool) : Nat → Bool
  | 0 => side
  | n+1 => !(follow side n)

theorem parity (side : Bool) (n : Nat) :
    follow side n = if n % 2 = 0 then side else !side := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [follow, ih]
    by_cases h : n % 2 = 0
    · simp [h, show (n+1)%2 ≠ 0 by omega]
    · simp [h, show (n+1)%2 = 0 by omega]

#print axioms tight
#print axioms slack
#print axioms parity
end Span
