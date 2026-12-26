import Std

namespace Tape

-- Counts along an arbitrary strict run. The tape positions are p and q.
-- The current state c is the last emitted bit, or the initial state at time 0.
inductive Run (b : Int) : Int → Int → Int → Int → Int → Prop where
  | start : Run b b 0 0 0 0
  | read {c z o p q v : Int} :
      Run b c z o p q → 0 ≤ v → v ≤ 1 →
      Run b v (z + (1-v)) (o+v) (p+(1-c)) (q+c)

theorem heads {b c z o p q : Int} (hb : 0 ≤ b ∧ b ≤ 1) (run : Run b c z o p q) :
    (0 ≤ c ∧ c ≤ 1) ∧ p = z+c-b ∧ q = o+b-c := by
  induction run <;> omega

-- The unsurgered time is t+d. The edited height is y.
-- h₀,h₁ are the two tape prefix heights. Their sum is the output
-- height because every emitted bit is consumed on exactly one tape.
theorem grid {b c z o p q t d y r h₀ h₁ : Int} (hb : 0 ≤ b ∧ b ≤ 1)
    (run : Run b c z o p q) (hd : -2 ≤ d ∧ d ≤ 2) (hr : 0 ≤ r ∧ r ≤ 1)
    (ht : z+o = t+d) (hy : y = z-o+r) (hs : h₀+h₁ = z-o) :
    y = h₀+h₁+r ∧
    -6 ≤ 2*p-(t+y) ∧ 2*p-(t+y) ≤ 6 ∧
    -6 ≤ 2*q-(t-y) ∧ 2*q-(t-y) ≤ 6 := by
  have := heads hb run
  omega

-- The units for the clock corrections below are thirds.
theorem clocks (n : Int) :
    (2*(3*n-2) = 3*(2*n-2)+2 ∧ 4*(3*n-2) = 3*(4*n-2)-2) ∧
    (2*(3*n+4) = 3*(2*n+2)+2 ∧ 4*(3*n+4) = 3*(4*n+4)+4) ∧
    (2*(3*n+2) = 3*(2*n)+4 ∧ 4*(3*n+2) = 3*(4*n+2)+2) := by
  omega

#print axioms heads
#print axioms grid
#print axioms clocks
end Tape
