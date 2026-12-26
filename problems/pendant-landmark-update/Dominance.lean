import Std

/-! Mixed landmarks and dominated vertices. All objects are determined by
their endpoint sets, with a vertex represented as a singleton. -/
namespace MixedLandmarks

structure Distance (V : Type) where
  d : V → V → Nat
  self : ∀ x, d x x = 0
  sep : ∀ x y, d x y = 0 → x = y
  triangle : ∀ x y z, d x z ≤ d x y + d y z
  pred : ∀ {x u}, x ≠ u → ∃ w, d w u = 1 ∧ d x w + 1 = d x u

variable {V : Type} (g : Distance V)

def Dominated (u : V) := ∃ v, g.d v u = 1 ∧ ∀ w, g.d w u = 1 → g.d w v ≤ 1

def Hidden (u : V) := ∃ v, g.d v u = 1 ∧
    ∀ x, x ≠ u → min (g.d x u) (g.d x v) = g.d x v

theorem hidden_iff (u : V) : Hidden g u ↔ Dominated g u := by
  constructor
  · rintro ⟨v,hv,h⟩
    refine ⟨v,hv,?_⟩
    intro w hw
    have ne : w ≠ u := by
      intro eq
      subst w
      rw [g.self] at hw
      contradiction
    have := h w ne
    omega
  · rintro ⟨v,hv,h⟩
    refine ⟨v,hv,?_⟩
    intro x ne
    obtain ⟨w,hw,hp⟩ := g.pred ne
    have := h w hw
    have := g.triangle x w v
    omega

/-- A distance vector of a vertex or edge. -/
def Object (p : V → Nat) : Prop :=
  (∃ v, p = fun x => g.d x v) ∨
  (∃ u v, g.d u v = 1 ∧ p = fun x => min (g.d x u) (g.d x v))

def Mandatory (u : V) : Prop :=
  ∃ p q, Object g p ∧ Object g q ∧ p u ≠ q u ∧ ∀ x, x ≠ u → p x = q x

theorem mandatory_of_dominated (u : V) (hd : Dominated g u) : Mandatory g u := by
  obtain ⟨v,hv,h⟩ := (hidden_iff g u).mpr hd
  refine ⟨fun x => min (g.d x v) (g.d x u), fun x => g.d x v,
    Or.inr ⟨v, u, hv, rfl⟩, Or.inl ⟨v, rfl⟩, ?_, ?_⟩
  · have hzero : g.d u v ≠ 0 := by
      intro hz
      have he := g.sep _ _ hz
      subst v
      rw [g.self] at hv
      contradiction
    have := g.self u
    change min (g.d u v) (g.d u u) ≠ g.d u v
    omega
  · intro x ne
    change min (g.d x v) (g.d x u) = g.d x v
    rw [Nat.min_comm]
    exact h x ne

#print axioms hidden_iff
#print axioms mandatory_of_dominated
end MixedLandmarks
