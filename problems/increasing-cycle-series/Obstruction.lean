import Std

namespace IncreasingCycle

def Avoids (f : Nat → Nat) : Prop :=
  ∀ i j k, i < j → j < k → f i < f j → f j < f k → False

structure Triple (f : Nat → Nat) where
  a : Nat
  b : Nat
  c : Nat
  ab : a < b
  bc : b < c
  first : f a = b
  second : f b = c
  last : f c = a

theorem interlace {f : Nat → Nat} (ok : Avoids f)
    (u v : Triple f) (ord : u.a < v.a) :
    v.b < u.b ∧ u.c < v.c := by
  have h : v.b < u.b := by
    apply Decidable.byContradiction
    intro hn
    have he : u.b ≠ v.b := by
      intro e
      have e' : u.c = v.c := by rw [← u.second, ← v.second, e]
      exact (Nat.ne_of_lt ord) (by rw [← u.last, ← v.last, e'])
    exact ok u.a v.a v.b ord v.ab (by rw [u.first, v.first]; omega)
      (by rw [v.first,v.second]; exact v.bc)
  refine ⟨h, ?_⟩
  apply Decidable.byContradiction
  intro hn
  have he : u.c ≠ v.c := by
    intro e
    exact (Nat.ne_of_lt ord) (by rw [← u.last, ← v.last, e])
  exact ok v.a v.b u.b v.ab h (by rw [v.first,v.second]; exact v.bc)
    (by rw [v.second, u.second]; omega)

theorem noThree {f : Nat → Nat} (ok : Avoids f)
    (u v w : Triple f) (h₁ : u.a < v.a) (h₂ : v.a < w.a) : False :=
  ok u.c v.c w.c (interlace ok u v h₁).2 (interlace ok v w h₂).2
    (by rw [u.last, v.last]; exact h₁) (by rw [v.last, w.last]; exact h₂)

#print axioms interlace
#print axioms noThree
end IncreasingCycle
