import Std

namespace Marked

/-- Work in units of four columns. Fix 0, 1, n-1 and negate the rest. -/
def flip (n j : Nat) := if j ≤ 1 ∨ j+1 = n then j else n-j

theorem inRange (n j : Nat) (h : j < n) : flip n j < n := by
  unfold flip
  split <;> omega

theorem involution (n j : Nat) (h : j < n) : flip n (flip n j) = j := by
  unfold flip
  split
  · rfl
  · split <;> omega

theorem distinctHeads (n a b : Nat) (ha : a < n) (hb : b < n)
    (he : flip n a = flip n b) : a = b := by
  have hh := congrArg (flip n) he
  rw [involution n a ha, involution n b hb] at hh
  exact hh

/-- s is in {3,...,n-1}. In units of four, j = 1-s modulo n.
Adding the actual shift 2s yields 2 + flip j, modulo n. -/
theorem singleMark (n s : Nat) (lo : 3 ≤ s) (hi : s < n) :
    let j := n+1-s
    2 ≤ j ∧ j+2 ≤ n ∧ j + 2*s = n + (2 + flip n j) := by
  dsimp [flip]
  split <;> omega

theorem tripleMark (n j : Nat) (h : j ≤ 1 ∨ j+1 = n) :
    j + 2 = 2 + flip n j := by
  simp [flip, h, Nat.add_comm]

theorem lapShift (s : Int) : 8*s + (-8*s) + s + s + (4-2*s) = 4 := by
  omega

theorem oddGap (a b : Nat) :
    ((2*a+1)*(2*b+1)-1) % 2 = 0 := by
  simp [Nat.mul_add, Nat.add_mul, Nat.mul_assoc]

#print axioms inRange
#print axioms involution
#print axioms distinctHeads
#print axioms singleMark
#print axioms tripleMark
#print axioms lapShift
#print axioms oddGap

end Marked
