import Std

/-! Lifted cyclic cut indices. Fits x y means that the unwrapped angular
difference from point index x to point index y is less than a half-turn.
The order predicate need not use numerical angles. -/
namespace PlanarCuts

abbrev Cuts := Int → Int
abbrev Fits := Int → Int → Prop

def Valid (f : Fits) (a : Cuts) : Prop :=
  ∀ i, a i < a (i+1) ∧ f (a i) (a (i+1)-1)

def Mono (f : Fits) : Prop :=
  ∀ x y u v, x ≤ u → v ≤ y → f x y → f u v

def Can (f : Fits) (a b : Cuts) (i : Int) : Prop :=
  a i < b i ∧ a i + 1 < a (i+1) ∧ f (a (i-1)) (a i)

variable {a b : Cuts} {f : Fits}

/-- Either an edge-width is small enough for the previous cut to grow
somewhere, or all the angular widths would be at least half a turn.
The two window assumptions follow from periodicity and the point count. -/
theorem progress (mono : Mono f) (adj : ∀ x, f x (x+1))
    (va : Valid f a) (vb : Valid f b) (le : ∀ i, a i ≤ b i)
    (need : ∃ i, a i < b i)
    (multi : ∀ i, ∃ n : Nat, a (i+n)+1 < a (i+n+1))
    (short : ∀ i, ∃ n : Nat, f (a (i-n-1)) (a (i-n))) :
    ∃ i, Can f a b i := by
  apply Classical.byContradiction
  intro stopped
  have no : ∀ i, a i < b i → a i + 1 < a (i+1) → ¬f (a (i-1)) (a i) :=
    fun i h g eq => stopped ⟨i,h,g,eq⟩
  -- A needed singleton forces another needed singleton to its right.
  have full : ∀ i, a i < b i → a i + 1 < a (i+1) := by
    intro i hi
    by_cases step : a i + 1 < a (i+1)
    · exact step
    have one : a (i+1) = a i+1 := by have := (va i).1; omega
    have chain (n : Nat) : a (i+n) < b (i+n) ∧ a (i+n+1) = a (i+n)+1 := by
      induction n with
      | zero => simpa using And.intro hi one
      | succ n ih =>
        have next : a (i+n+1) < b (i+n+1) := by
          have := (vb (i+n)).1; omega
        have fit : f (a (i+n+1-1)) (a (i+n+1)) := by
          rw [show i+n+1-1 = i+n by omega, ih.2]
          exact adj _
        have small := no (i+n+1) next
        have upper : ¬ a (i+n+1)+1 < a (i+n+1+1) := fun h => small h fit
        have := (va (i+n+1)).1
        rw [show i+↑(n+1 : Nat) = i+n+1 by omega]
        exact ⟨next, by omega⟩
    obtain ⟨n,large⟩ := multi i
    have := (chain n).2
    omega
  -- Every remaining need propagates to the left across a wide block.
  obtain ⟨i,hi⟩ := need
  have chain (n : Nat) : a (i-n) < b (i-n) := by
    induction n with
    | zero => simpa using hi
    | succ n ih =>
      have wide := no (i-n) ih (full _ ih)
      have fit := (vb (i-n-1)).2
      rw [show i-n-1+1 = i-n by omega] at fit
      rw [show i-↑(n+1 : Nat) = i-n-1 by omega]
      have h := le (i-n-1)
      apply Classical.byContradiction
      intro stay
      exact wide (mono _ _ _ _ (by omega) (by omega) fit)
  obtain ⟨n,small⟩ := short i
  exact no _ (chain n) (full _ (chain n)) small

/-- A mask marks all periodic representatives of one cut. -/
def advance (a : Cuts) (mask : Int → Bool) : Cuts :=
  fun i => if mask i then a i+1 else a i

theorem move (mono : Mono f) (va : Valid f a) (le : ∀ i, a i ≤ b i)
    (mask : Int → Bool) (can : ∀ i, mask i = true → Can f a b i) :
    Valid f (advance a mask) ∧ ∀ i, a i ≤ advance a mask i ∧ advance a mask i ≤ b i := by
  have bounds (i : Int) : a i ≤ advance a mask i ∧ advance a mask i ≤ b i := by
    unfold advance
    split
    next h => have := (can i h).1; omega
    next => exact ⟨Int.le_refl _,le i⟩
  refine ⟨?_, bounds⟩
  intro i
  have left := (bounds i).1
  have right := (bounds (i+1)).1
  constructor
  · unfold advance
    split
    next h => have := (can i h).2.1; split <;> omega
    next => have := (va i).1; split <;> omega
  · by_cases h : mask (i+1) = true
    · have fit := (can (i+1) h).2.2
      rw [show i+1-1 = i by omega] at fit
      have eq : advance a mask (i+1) = a (i+1)+1 := by simp [advance,h]
      exact mono _ _ _ _ left (by omega) fit
    · have eq : advance a mask (i+1) = a (i+1) := by simp [advance,h]
      exact mono _ _ _ _ left (by omega) (va i).2

#print axioms progress
#print axioms move
end PlanarCuts
