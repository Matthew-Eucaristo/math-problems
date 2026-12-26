import Std

/-! Recovering label assignments from classwise aggregate profiles.
The README identifies these aggregates as matching counts in deleted graphs. -/
namespace HubCycles

theorem decode_exponents {n m j p q : Nat} (h : m+2*j ≤ n)
    (hp : p = n-m+1-j) (hq : q = n-m-2*j) :
    j = p-q-1 ∧ m = n-q-2*j := by omega

theorem decode_label {m a b : Nat} (ha : 2*a ≤ m) (hb : 2*b ≤ m) :
    (a = b ∨ a = m-b) ↔ a = b := by omega

variable {I R L : Type}
def Recover (profile : (I → Prop) → R) (L : Type) : Prop :=
  ∀ f g : I → L, (∀ l, profile (fun i => f i = l) = profile (fun i => g i = l)) → f = g

def Distinct (profile : (I → Prop) → R) : Prop :=
  ∀ A B, profile A = profile B → A = B

theorem aggregate_criterion (profile : (I → Prop) → R)
    (complement : ∀ A B, profile A = profile B →
      profile (fun i => ¬ A i) = profile (fun i => ¬ B i))
    (u v : L) (ne : u ≠ v) :
    Recover profile L ↔ Distinct profile := by
  classical
  constructor
  · intro recover A B same
    let f := fun i => if A i then u else v
    let g := fun i => if B i then u else v
    have equal : f = g := by
      apply recover
      intro l
      by_cases hu : l = u
      · subst l
        have ef : (fun i => f i = u) = A := by
          funext i
          by_cases h : A i <;> simp [f, h, Ne.symm ne]
        have eg : (fun i => g i = u) = B := by
          funext i
          by_cases h : B i <;> simp [g, h, Ne.symm ne]
        rw [ef, eg]
        exact same
      by_cases hv : l = v
      · subst l
        have ef : (fun i => f i = v) = (fun i => ¬ A i) := by
          funext i
          by_cases h : A i <;> simp [f, h, ne]
        have eg : (fun i => g i = v) = (fun i => ¬ B i) := by
          funext i
          by_cases h : B i <;> simp [g, h, ne]
        rw [ef, eg]
        exact complement A B same
      apply congrArg profile
      funext i
      by_cases ha : A i <;> by_cases hb : B i <;>
        simp [f,g,ha,hb,Ne.symm hu,Ne.symm hv]
    funext i
    have h := congrFun equal i
    by_cases ha : A i <;> by_cases hb : B i <;> simp [f,g,ha,hb,ne,Ne.symm ne] at h ⊢
  · intro distinct f g same
    funext i
    have h := congrFun (distinct _ _ (same (g i))) i
    exact Eq.mpr h rfl

#print axioms decode_exponents
#print axioms decode_label
#print axioms aggregate_criterion
end HubCycles
