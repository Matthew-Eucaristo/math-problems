import Std

namespace Apex
variable {X K : Type}
-- Labels allow us to follow a path without ever relabelling a part.
abbrev State (X K : Type) := (X → K) × K
def Step (p q : State X K) : Prop :=
  (p.1 = q.1 ∧ p.2 ≠ q.2) ∨ (p.2 = q.2 ∧ ∃ x, p.1 x ≠ q.1 x ∧
    ∀ y, y ≠ x → p.1 y = q.1 y)
def Full (p : State X K) : Prop := ∀ k, p.2 = k ∨ ∃ x, p.1 x = k
def Valid (ok : (X → K) → Prop) (p : State X K) := ok p.1 ∧ Full p
inductive Walk (ok : (X → K) → Prop) (p : State X K) : State X K → Prop
| here : Walk ok p p
| more {q r} : Walk ok p q → Step q r → Valid ok r → Walk ok p r

variable {ok : (X → K) → Prop} {base : X → K}
def Frozen (ok : (X → K) → Prop) (base : X → K) :=
  ∀ (b : X → K) (x : X), ok b → (∀ y, y ≠ x → base y = b y) → base x = b x

theorem trapped (h : Frozen ok base) (a : K) {q : State X K}
    (w : Walk ok (base,a) q) : q.1 = base := by
  induction w with
  | here => rfl
  | @more q r _ e v ih =>
    rcases e with ⟨eq,_⟩ | ⟨_,x,ne,same⟩
    · exact eq.symm.trans ih
    · rw [ih] at ne same
      exact False.elim (ne (h r.1 x v.1 same))

theorem apex_moves (other : ∀ a : K, ∃ b, a ≠ b) (p : State X K)
    (v : Valid ok p) (hit : ∃ x, p.1 x = p.2) :
    ∃ q, Step p q ∧ Valid ok q := by
  obtain ⟨b,h⟩ := other p.2
  refine ⟨(p.1,b), Or.inl ⟨rfl,h⟩, v.1, fun k => Or.inr ?_⟩
  rcases v.2 k with e | e
  · rw [← e]
    exact hit
  · exact e

-- When the apex is alone, any old point can join it if a companion stays.
theorem join_apex [DecidableEq X] (p : State X K) (v : Valid ok p)
    (alone : ∀ x, p.1 x ≠ p.2) (x y : X) (diff : y ≠ x)
    (companion : p.1 y = p.1 x)
    (shrink : ok (fun z => if z = x then p.2 else p.1 z)) :
    ∃ q, Step p q ∧ Valid ok q := by
  let b := fun z => if z = x then p.2 else p.1 z
  refine ⟨(b,p.2), Or.inr ⟨rfl,x,?_,?_⟩, shrink, fun k => ?_⟩
  · simpa [b] using alone x
  · intro z nz
    simp [b,nz]
  · rcases v.2 k with e | ⟨z,h⟩
    · exact Or.inl e
    · apply Or.inr
      by_cases ez : z = x
      · subst z
        exact ⟨y, by simpa [b,diff] using companion.trans h⟩
      · exact ⟨z, by simpa [b,ez] using h⟩

-- Homogenizing a strict separator at height 1, over signed coordinates.
theorem separator (value cut : Int) :
    (0 < value - cut * 1 ↔ cut < value) ∧
    (value - cut * 1 < 0 ↔ value < cut) ∧ (0 : Int) - cut * 0 = 0 := by
  simp
  <;> omega

#print axioms trapped
#print axioms apex_moves
#print axioms join_apex
#print axioms separator
end Apex
