import Std
namespace MissingPair
-- A and B are the split and inert exponent choices, each with complement.
variable {A B : Type} (f : A → A) (g : B → B)
def same (p q : A × B) : Prop := p = q ∨ (f p.1, g p.2) = q
def flip (p : A × B) := (p.1, g p.2)

theorem well_defined {p q : A × B} (h : same f g p q) :
    same f g (flip g p) (flip g q) := by
  rcases h with e | e
  · exact Or.inl (congrArg (flip g) e)
  · subst q; exact Or.inr rfl

theorem twice (gg : ∀ y, g (g y) = y) (p : A × B) :
    flip g (flip g p) = p := by simp [flip,gg]

theorem fixed (ff : ∀ x, f x ≠ x) (p : A × B) :
    same f g (flip g p) p ↔ g p.2 = p.2 := by
  constructor
  · intro h
    rcases h with h | h
    · exact congrArg Prod.snd h
    · exact False.elim (ff p.1 (congrArg Prod.fst h))
  · intro h
    exact Or.inl (by simp [flip,h])

-- If removing the two-packets leaves t matched objects on either side,
-- odd multiplicities on the two sides force an even combined answer.
theorem cancel (u v a b t : Int) :
    16 ∣ (2*u+1)*(16*a+8*t) + 8*(2*v+1)*(2*b+t) := by
  refine ⟨(2*u+1)*a+(2*v+1)*b+(u+v+1)*t, ?_⟩
  grind

theorem square_obstruction (x y : Nat) :
    (x*x + y*y) % 4 ≠ 3 := by
  have sq (a : Nat) : a*a%4 = 0 ∨ a*a%4 = 1 := by
    rw [Nat.mul_mod]
    have : a%4 = 0 ∨ a%4 = 1 ∨ a%4 = 2 ∨ a%4 = 3 := by omega
    rcases this with h|h|h|h <;> rw [h] <;> decide
  have := sq x
  have := sq y
  omega

#print axioms well_defined
#print axioms twice
#print axioms fixed
#print axioms cancel
#print axioms square_obstruction
end MissingPair
