import Std

namespace Stability

/-- A monotone transformation whose value changes sign at every step
cannot act on a nonempty bounded support. -/
theorem vanishing (f : Nat → Nat) (a : Nat → Int) (bound : Nat)
    (mono : ∀ i j, i ≤ j → f i ≤ f j)
    (flip : ∀ i, a (f i) = -a i)
    (finite : ∀ i, bound < i → a i = 0) (i : Nat) : a i = 0 := by
  have fixed : ∀ x, f x = x → a x = 0 := by
    intro x h
    have eq := flip x
    rw [h] at eq
    omega
  have down : ∀ k x, x ≤ k → f x ≤ x → a x = 0 := by
    intro k
    induction k with
    | zero => intro x hx h; exact fixed x (by omega)
    | succ k ih =>
      intro x hx h
      by_cases he : f x = x
      · exact fixed x he
      have hz := ih (f x) (by omega) (mono (f x) x h)
      have hf := flip x
      omega
  have up : ∀ k x, bound < x+k → x ≤ f x → a x = 0 := by
    intro k
    induction k with
    | zero => intro x hx _; exact finite x (by omega)
    | succ k ih =>
      intro x hx h
      by_cases he : f x = x
      · exact fixed x he
      have hz := ih (f x) (by omega) (mono x (f x) h)
      have hf := flip x
      omega
  rcases Nat.le_total i (f i) with h | h
  · exact up (bound+1) i (by omega) h
  · exact down i i (by omega) h

#print axioms vanishing
end Stability
