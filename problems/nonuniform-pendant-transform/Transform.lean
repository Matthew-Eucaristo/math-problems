import Std

/-! Rational activity evaluations for a list of old independent sets.
Weights are arbitrary at the old vertices. -/
namespace PendantTransform
variable {V : Type}

def term (z p : V → Rat) (s : V → Bool) (vs : List V) :=
  (vs.map (fun v => if s v then z v else p v)).prod

def total (z p : V → Rat) (vs : List V) (family : List (V → Bool)) :=
  (family.map (fun s => term z p s vs)).sum

/-- q_v is the adjusted activity, specified without dividing by p_v. -/
theorem term_identity (z p q : V → Rat) (h : ∀ v, p v * q v = z v)
    (vs : List V) (s : V → Bool) :
    term z p s vs = (vs.map p).prod * term q (fun _ => 1) s vs := by
  induction vs with
  | nil => simp [term]
  | cons v vs ih =>
    unfold term at *
    simp only [List.map_cons, List.prod_cons]
    rw [ih]
    cases hs : s v <;> simp [← h v] <;> grind

theorem aggregate (z p q : V → Rat) (h : ∀ v, p v * q v = z v)
    (vs : List V) (family : List (V → Bool)) :
    total z p vs family = (vs.map p).prod * total q (fun _ => 1) vs family := by
  induction family with
  | nil => simp [total]
  | cons s family ih =>
    unfold total at *
    simp only [List.map_cons, List.sum_cons]
    rw [ih, term_identity z p q h vs s]
    grind

/-- At one child hyperedge the states count zero or exactly one occupied child. -/
def combine (u v : Rat × Rat) : Rat × Rat :=
  (u.1*v.1, u.2*v.1 + u.1*v.2)

theorem combine_assoc (u v w : Rat × Rat) :
    combine (combine u v) w = combine u (combine v w) := by
  simp [combine]
  constructor <;> grind

#print axioms term_identity
#print axioms aggregate
#print axioms combine_assoc
end PendantTransform
