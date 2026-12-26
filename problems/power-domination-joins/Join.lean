import Std

/-! Exact budget feasibility after reducing the graph to one-sided hit profiles.
The reduction from observations to these profiles is given in README.md. -/
namespace SensorJoin

/-- On i isolated vertices with a sensors, every pair has at least r sensors.
Here x counts selected vertices of a pair and y counts unselected ones. -/
def PairHits (i a r : Nat) : Prop :=
  a ≤ i ∧ ∀ x y : Nat, x ≤ a → y ≤ i-a → x+y = 2 → r ≤ x

theorem pair_cases (i a r : Nat) :
    PairHits i a r ↔ a ≤ i ∧
      (i ≤ 1 ∨ r = 0 ∨ (r = 1 ∧ i ≤ a+1) ∨ (r = 2 ∧ i = a)) := by
  constructor
  · rintro ⟨hi,h⟩
    refine ⟨hi, ?_⟩
    by_cases hzero : 2 ≤ i-a
    · have := h 0 2 (by omega) hzero rfl
      omega
    by_cases hone : 1 = i-a ∧ 1 ≤ a
    · have := h 1 1 hone.2 (by omega) rfl
      omega
    by_cases htwo : 2 ≤ a
    · have := h 2 0 htwo (by omega) rfl
      omega
    omega
  · rintro ⟨hi,h⟩
    refine ⟨hi, ?_⟩
    intro x y h₁ h₂ h₃
    omega

/-- hits r a means some set of a sensors meets every relevant neighborhood
in at least r positions. Only monotonicity and attainment are required. -/
structure Profile where
  n : Nat
  hits : Nat → Nat → Prop
  cap : ∀ {r a}, hits r a → a ≤ n
  relax : ∀ {r a s b}, hits r a → s ≤ r → a ≤ b → b ≤ n → hits s b
  minimum : ∀ {r a}, hits r a →
    ∃ u, hits r u ∧ ∀ w, hits r w → u ≤ w

def Best (A : Profile) (r u : Nat) : Prop :=
  A.hits r u ∧ ∀ w, A.hits r w → u ≤ w

def Feasible (A B : Profile) (t p : Nat) : Prop :=
  ∃ a b, a + b = p ∧ t ≤ p ∧ A.hits (t-b) a ∧ B.hits (t-a) b

def CellBound (A B : Profile) (t p : Nat) : Prop :=
  t ≤ p ∧ p ≤ A.n + B.n ∧
  ∃ r s u v, r ≤ t ∧ s ≤ t ∧ Best A r u ∧ Best B s v ∧
    max (t-s) u ≤ A.n ∧ max (t-r) v ≤ B.n ∧
    max (t-s) u + max (t-r) v ≤ p

theorem join_formula (A B : Profile) (t p : Nat) :
    Feasible A B t p ↔ CellBound A B t p := by
  constructor
  · rintro ⟨a,b,hp,ht,ha,hb⟩
    obtain ⟨u,hu,hu'⟩ := A.minimum ha
    obtain ⟨v,hv,hv'⟩ := B.minimum hb
    have ua := hu' a ha
    have vb := hv' b hb
    have ac := A.cap ha
    have bc := B.cap hb
    refine ⟨ht, by omega, t-b, t-a, u, v, by omega, by omega, ⟨hu,hu'⟩, ⟨hv,hv'⟩,
      by omega, by omega, by omega⟩
  · rintro ⟨ht,hp,r,s,u,v,_,_,⟨hu,_⟩,⟨hv,_⟩,hx,hy,hxy⟩
    let a := max (max (t-s) u) (p-B.n)
    have ha : a ≤ A.n := by unfold a; omega
    have hb : p-a ≤ B.n := by unfold a; omega
    have ax : max (t-s) u ≤ a := Nat.le_max_left _ _
    have bymin : max (t-r) v ≤ p-a := by unfold a; omega
    refine ⟨a, p-a, ?_, ht, A.relax hu (by omega) (by omega) ha,
      B.relax hv (by omega) (by omega) hb⟩
    unfold a
    omega

#print axioms pair_cases
#print axioms join_formula
end SensorJoin
