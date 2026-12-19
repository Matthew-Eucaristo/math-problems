import Std

namespace Subtraction

abbrev Moves := Nat → Prop

def losing (S : Moves) (x : Nat) : Prop :=
  ∀ m, S m → 0 < m → ∀ y, y + m = x → ¬ losing S y
termination_by x
decreasing_by omega

def realizes (W S : Moves) : Prop :=
  ¬ S 0 ∧ ∀ x, losing S x ↔ W x

def minimum (W S : Moves) : Prop :=
  realizes W S ∧ ∀ T, realizes W T → ∀ m, S m → T m

def diff (A B : Moves) (x : Nat) := ∃ b, B b ∧ A (x+b)
def maximum (W : Moves) (m : Nat) := ¬ diff W W m

def W (x : Nat) := x % 5 ≤ 1
def S (m : Nat) := m = 2 ∨ m = 3

theorem positions (x : Nat) : losing S x ↔ W x := by
  induction x using Nat.strongRecOn with
  | ind x ih =>
    rw [losing]
    constructor
    · intro h
      have h2 : 2 ≤ x → ¬ W (x-2) := fun hx hy =>
        h 2 (Or.inl rfl) (by decide) (x-2) (by omega) ((ih _ (by omega)).2 hy)
      have h3 : 3 ≤ x → ¬ W (x-3) := fun hx hy =>
        h 3 (Or.inr rfl) (by decide) (x-3) (by omega) ((ih _ (by omega)).2 hy)
      unfold W at *
      omega
    · intro hw m hm hp y he hy
      have wy := (ih y (by omega)).1 hy
      unfold S at hm
      unfold W at hw wy
      omega

theorem least : minimum W S := by
  refine ⟨⟨by unfold S; omega, positions⟩, ?_⟩
  intro T h
  have allowed : ∀ m, T m → maximum W m := by
    rintro m hm ⟨y, hy, hsum⟩
    have a := (h.2 _).2 hsum
    rw [losing] at a
    exact a m hm (Nat.pos_of_ne_zero (by rintro rfl; exact h.1 hm)) y
      (Nat.add_comm _ _) ((h.2 _).2 hy)
  have cover : ∀ x, ¬ W x → ∃ m y, T m ∧ W y ∧ y + m = x := by
    intro x hx
    apply Classical.byContradiction
    intro bad
    apply hx
    apply (h.2 _).1
    rw [losing]
    exact fun m hm _ y eq hy => bad ⟨m,y,hm,(h.2 _).1 hy,eq⟩
  have no1 : ¬ T 1 := fun h1 => allowed 1 h1 ⟨0,by unfold W; omega,by unfold W; omega⟩
  have no4 : ¬ T 4 := fun h4 => allowed 4 h4 ⟨1,by unfold W; omega,by unfold W; omega⟩
  rintro m (rfl | rfl)
  · obtain ⟨b,y,hb,hy,he⟩ := cover 2 (by unfold W; omega)
    have : b ≠ 1 := by rintro rfl; contradiction
    unfold W at hy
    rwa [show 2 = b by omega]
  · obtain ⟨b,y,hb,hy,he⟩ := cover 4 (by unfold W; omega)
    have : b ≠ 4 := by rintro rfl; contradiction
    unfold W at hy
    rwa [show 3 = b by omega]

theorem counterexample : ¬ (∀ A B : Moves, A 0 → minimum A B →
    ∀ x, (diff B (maximum A) x ∧ A x) ↔ x = 0) := by
  intro h
  have ok : maximum W 2 := by
    rintro ⟨b,hb,hh⟩
    unfold W at hb hh
    omega
  have := (h W S (by unfold W; omega) least 1).mp
    ⟨⟨2,ok,Or.inr rfl⟩,by unfold W; omega⟩
  contradiction

#print axioms counterexample
end Subtraction
