import Std

namespace Misere

/-- Players are false (Left) and true (Right). -/
structure Arena (S : Type) where
  move : S → Bool → S → Prop
  height : S → Nat
  down : ∀ {g p h}, move g p h → height h < height g

namespace Arena
variable {S : Type} (A : Arena S)

def End (g : S) (p : Bool) := ∀ h, ¬ A.move g p h
def Zero (g : S) := ∀ p, A.End g p

/-- No move wins. Otherwise the player must move to a loss for the opponent. -/
def Wins (g : S) (p : Bool) : Prop :=
  A.End g p ∨ ∃ h, ∃ _m : A.move g p h, ¬ Wins h (!p)
termination_by A.height g
decreasing_by exact A.down _m

/-- Literal P-freeness includes the current position. -/
def Free (g : S) : Prop :=
  (A.Wins g false ∨ A.Wins g true) ∧
  ∀ p h, A.move g p h → Free h
termination_by A.height g
decreasing_by exact A.down (by assumption)

/-- The form with only one player able to move, and only to zero. -/
def UnitForm (g : S) (p : Bool) :=
  ¬ A.End g p ∧ A.End g (!p) ∧ ∀ h, A.move g p h → A.Zero h

structure Family (U : S → Prop) : Prop where
  hasZero : ∃ z, U z ∧ A.Zero z
  hereditary : ∀ {g p h}, U g → A.move g p h → U h
  noUnits : ∀ {g}, U g → ∀ p, ¬ A.UnitForm g p

theorem zero_wins {g : S} (z : A.Zero g) (p : Bool) : A.Wins g p := by
  rw [Wins]
  exact Or.inl (z p)

theorem zero_free {g : S} (z : A.Zero g) : A.Free g := by
  rw [Free]
  exact ⟨Or.inl (A.zero_wins z false), fun p h m => False.elim (z p h m)⟩

theorem collapse {U : S → Prop} (F : A.Family U) (g : S) (ug : U g) :
    A.Free g ↔ A.Zero g := by
  refine ⟨fun fg => ?_, A.zero_free⟩
  rw [Free] at fg
  have next : ∀ p h, A.move g p h → A.Zero h := by
    intro p h m
    exact (collapse F h (F.hereditary ug m)).mp (fg.2 p h m)
  have stop : ∀ p, A.Wins g p → A.End g p := by
    intro p w
    rw [Wins] at w
    rcases w with e | ⟨h,m,lose⟩
    · exact e
    · exact False.elim (lose (A.zero_wins (next p h m) (!p)))
  intro p
  apply Classical.byContradiction
  intro plays
  apply F.noUnits ug p
  refine ⟨plays, ?_, next p⟩
  rcases fg.1 with w | w
  · have h := stop false w
    cases p
    · exact False.elim (plays h)
    · exact h
  · have h := stop true w
    cases p
    · exact h
    · exact False.elim (plays h)
termination_by A.height g
decreasing_by exact A.down m

/-- Disjunctive sum. -/
def sum : Arena (S × S) where
  move a p b := (A.move a.1 p b.1 ∧ a.2 = b.2) ∨ (a.1 = b.1 ∧ A.move a.2 p b.2)
  height a := A.height a.1 + A.height a.2
  down := by
    rintro a p b (⟨m,e⟩|⟨e,m⟩) <;> have := A.down m <;> rw [e] <;> omega

theorem plus_zero (g z : S) (hz : A.Zero z) (p : Bool) :
    A.sum.Wins (g,z) p ↔ A.Wins g p := by
  have moves : ∀ h y, A.sum.move (g,z) p (h,y) ↔ A.move g p h ∧ z = y := by
    intro h y
    simp [sum, hz p y]
  rw [Wins, Wins]
  constructor
  · rintro (e | ⟨⟨h,y⟩,m,l⟩)
    · exact Or.inl (fun h m => e (h,z) ((moves h z).mpr ⟨m,rfl⟩))
    · obtain ⟨mg,rfl⟩ := (moves h y).mp m
      exact Or.inr ⟨h,mg,fun w => l ((plus_zero h z hz (!p)).mpr w)⟩
  · rintro (e | ⟨h,m,l⟩)
    · left
      rintro ⟨h,y⟩ m
      exact e h ((moves h y).mp m).1
    · exact Or.inr ⟨(h,z),(moves h z).mpr ⟨m,rfl⟩,fun w => l ((plus_zero h z hz (!p)).mp w)⟩
termination_by A.height g
decreasing_by all_goals apply A.down; assumption

def Better (g h : S) :=
  (A.Wins h false → A.Wins g false) ∧ (A.Wins g true → A.Wins h true)

theorem comparison {U : S → Prop} (F : A.Family U) (g h : S) :
    (∀ x, U x → A.Free x → A.sum.Better (g,x) (h,x)) ↔ A.Better g h := by
  have reduce : ∀ x, A.Zero x → (A.sum.Better (g,x) (h,x) ↔ A.Better g h) := by
    intro x z
    simp only [Better, A.plus_zero g x z, A.plus_zero h x z]
  constructor
  · intro allx
    obtain ⟨z,u,hz⟩ := F.hasZero
    exact (reduce z hz).mp (allx z u (A.zero_free hz))
  · intro test x ux fx
    exact (reduce x ((A.collapse F x ux).mp fx)).mpr test

#print axioms collapse
#print axioms comparison

end Arena
end Misere
