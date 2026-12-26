import Std

namespace CommonFrontier

/-- openBoard n has all n vacancies available. In hidden w b i
    there are w+1 unavailable vertices with exactly the same b+1
    available neighbors, plus i other available vertices. -/
inductive State where
  | openBoard (n : Nat)
  | hidden (w b i : Nat)
open State

inductive Move : State → State → Prop where
  | take {n j : Nat} (fewer : j < n) : Move (openBoard n) (openBoard j)
  | keep {w b i j : Nat} (fewer : j < i) :
      Move (hidden w b i) (hidden w b j)
  | expose {w b i x y : Nat} (avail : x ≤ b) (other : y ≤ i) :
      Move (hidden w b i) (openBoard (w + 1 + (b-x) + (i-y)))

def size : State → Nat
  | openBoard n => n
  | hidden w b i => w + 1 + (b + 1) + i

def value : State → Nat
  | openBoard n => n
  | hidden w b i => if i < w + 1 then i else w + 1 + (b + 1) + i

theorem small {s t : State} (m : Move s t) : size t < size s := by
  cases m <;> simp only [size] <;> omega

/-- To expose the hidden group choose x+1 common neighbors and
    y others. Every remaining count in the interval is attained. -/
theorem reveal {w b i j : Nat} (lo : w + 1 ≤ j) (hi : j < size (hidden w b i)) :
    Move (hidden w b i) (openBoard j) := by
  simp only [size] at hi
  let x := min b (w + 1 + b + i - j)
  let y := w + 1 + b + i - j - x
  have eq : j = w + 1 + (b-x) + (i-y) := by unfold y x; omega
  rw [eq]
  exact Move.expose (by unfold x; omega) (by unfold y x; omega)

def Mex (f : State → Nat) (s : State) :=
  (∀ t, Move s t → f t ≠ f s) ∧
  (∀ j, j < f s → ∃ t, Move s t ∧ f t = j)

theorem recurrence (s : State) : Mex value s := by
  constructor
  · intro t m
    cases m <;> simp only [value] <;> grind
  · intro j h
    cases s with
    | openBoard n => exact ⟨_,Move.take (j:=j) h,rfl⟩
    | hidden w b i =>
      simp only [value] at h
      by_cases l : j < w+1
      · refine ⟨hidden w b j,Move.keep ?_,ite_eq_left l⟩
        split at h <;> omega
      · refine ⟨openBoard j,reveal (by omega) ?_,rfl⟩
        simp only [size]
        split at h <;> omega

/-- The recurrence pins down the unique Grundy function. -/
theorem unique (f : State → Nat) (hf : ∀ s, Mex f s) (s : State) : f s = value s := by
  have eq : ∀ t, Move s t → f t = value t := by
    intro t m
    exact unique f hf t
  by_cases h : f s < value s
  · obtain ⟨t,m,e⟩ := (recurrence s).2 _ h
    exact False.elim ((hf s).1 t m ((eq t m).trans e))
  by_cases l : value s < f s
  · obtain ⟨t,m,e⟩ := (hf s).2 _ l
    exact False.elim ((recurrence s).1 t m ((eq t m).symm.trans e))
  omega
termination_by size s
decreasing_by exact small m

#print axioms reveal
#print axioms recurrence
#print axioms unique
end CommonFrontier
