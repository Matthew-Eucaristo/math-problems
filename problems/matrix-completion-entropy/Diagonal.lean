import Std

namespace SaturatedMatrix

/-- A rectangle enlarged by one row and one column gains at most
one unit of chain height. At a missing but blocked corner, the
opposite height pins down its height exactly. -/
theorem corner (before after opposite bound : Nat) (present : Bool)
    (mono : before ≤ after) (jump : after ≤ before+1)
    (avoid : after+opposite ≤ bound)
    (occupied : present = true → before+1 ≤ after)
    (blocked : present = false → bound ≤ before + opposite) :
    after = before + (if present then 1 else 0) := by
  cases present <;> simp at * <;> omega

/-- A missing entry on a diagonal with the prefix and suffix
heights given by the corresponding counts forces saturation. -/
theorem full (left right bound : Nat)
    (avoid : left+right ≤ bound) (block : bound ≤ left+right) :
    left+right = bound := Nat.le_antisymm avoid block

#print axioms corner
#print axioms full
end SaturatedMatrix
