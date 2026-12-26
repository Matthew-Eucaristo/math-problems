import Std

namespace Probe

def sameBit (s t u : Fin 3) : Prop := (s = t ↔ s = u)

instance (s t u : Fin 3) : Decidable (sameBit s t u) := by
  unfold sameBit
  infer_instance

/-- A full ternary probe retaining the first three proposed pairs
cannot exclude the third early end for either start of the first pair.
a is a first-pair start. b and c are the starts at the first and
second early ends. d is the third early end. z is the terminal. -/
theorem thirdEnd :
    ∀ a b c d z : Fin 3, sameBit a b z → sameBit b c z →
      sameBit c d z → sameBit a d z := by
  decide

/-- Two positions are unavailable as variable starts. -/
theorem componentCap (k n : Nat) (h : 2*k + 2 ≤ n) : k ≤ (n-2)/2 := by
  omega

/-- Losing saturation saves one extra component for even lengths. -/
theorem strictEven (k n : Nat) (h : 2*k + 2 ≤ n) (even : n % 2 = 0)
    (strict : 2*k + 2 ≠ n) : k+1 ≤ (n-2)/2 := by
  omega

#print axioms thirdEnd
#print axioms componentCap
#print axioms strictEven

end Probe
