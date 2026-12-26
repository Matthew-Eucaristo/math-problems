import Std

namespace RookCost

abbrev OptionCost := Nat × Nat

def first (allowed : Nat → Bool) : List OptionCost → Option Nat
  | [] => none
  | (c, m)::xs => if allowed m then some c else first allowed xs

def ordered : List OptionCost → Prop
  | [] => True
  | (c, _)::xs => (∀ p ∈ xs, c ≤ p.1) ∧ ordered xs

/-- For each fixed marked set, the first response covering it in the
cost sweep attains the minimum over legal responses. -/
theorem minimum (allowed : Nat → Bool) (xs : List OptionCost) (c : Nat)
    (hs : ordered xs) (hf : first allowed xs = some c) :
    (∃ m, (c,m) ∈ xs ∧ allowed m = true) ∧
      ∀ p ∈ xs, allowed p.2 = true → c ≤ p.1 := by
  induction xs with
  | nil => simp [first] at hf
  | cons x xs ih =>
    obtain ⟨a, m⟩ := x
    simp only [ordered] at hs
    simp only [first] at hf
    split at hf
    next h =>
      have he : a = c := Option.some.inj hf
      subst a
      refine ⟨⟨m, List.mem_cons_self, h⟩, ?_⟩
      intro p hp _
      rcases List.mem_cons.mp hp with rfl | h'
      · exact Nat.le_refl _
      · exact hs.1 p h'
    next h =>
      obtain ⟨⟨v, hv, ok⟩, lower⟩ := ih hs.2 hf
      refine ⟨⟨v, List.mem_cons_of_mem _ hv, ok⟩, ?_⟩
      intro p hp hm
      rcases List.mem_cons.mp hp with rfl | h'
      · exact (h hm).elim
      · exact lower p h' hm

#print axioms minimum
end RookCost
