import Std

namespace FourPairs

variable {V : Type} (z : V) (add : V → V → V)
  (A B C D : V → Prop)

-- The only zero sum of three vectors has three zero terms.
def Direct (X Y Z : V → Prop) : Prop :=
  ∀ a b c, X a → Y b → Z c → add (add a b) c = z →
    a = z ∧ b = z ∧ c = z

-- In a zero sum, nonzero entries cannot occupy a single interval.
-- With three positions the only surviving support is {1,3}.
def Gap (X Y Z : V → Prop) : Prop :=
  ∀ a b c, X a → Y b → Z c → add (add a b) c = z → b = z

theorem triple (X Y Z : V → Prop)
    (right : ∀ x, add x z = x) (cancel : ∀ x y, add x y = z ↔ x = y)
    (gap : Gap z add X Y Z) (apart : ∀ x, X x → Z x → x = z) :
    Direct z add X Y Z := by
  intro a b c ha hb hc h
  have hb0 := gap a b c ha hb hc h
  rw [hb0, right] at h
  have hac := (cancel a c).mp h
  subst c
  exact ⟨apart a ha hc, hb0, apart a ha hc⟩

-- For parity vectors the last hypothesis follows by taking all four
-- blocks with vectors x, y, x, y. Each color would occur evenly.
theorem window
    (right : ∀ x, add x z = x) (cancel : ∀ x y, add x y = z ↔ x = y)
    (leftGap : Gap z add A B C) (rightGap : Gap z add B C D)
    (four : ∀ x y, A x → B y → C x → D y → x ≠ z → y ≠ z → False) :
    Direct z add A B C ∨ Direct z add B C D := by
  by_cases h : ∀ x, A x → C x → x = z
  · exact Or.inl (triple z add A B C right cancel leftGap h)
  · apply Or.inr
    apply triple z add B C D right cancel rightGap
    intro y hy hd
    apply Classical.byContradiction
    intro hy0
    apply h
    intro x hx hc
    apply Classical.byContradiction
    intro hx0
    exact four x y hx hy hc hd hx0 hy0

#print axioms triple
#print axioms window

end FourPairs
