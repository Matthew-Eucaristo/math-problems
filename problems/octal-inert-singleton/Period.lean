import Std

namespace SplitPeriod

-- At sizes above 2, the five reduced games have only splitting moves.
def option (split : Nat → Prop) (g : Nat → Nat) (n z : Nat) : Prop :=
  ∃ k a b, k ≤ 2 ∧ split k ∧ 0 < a ∧ 0 < b ∧
    a + b + k = n ∧ (g a ^^^ g b) = z

def mex (f : Nat → Prop) (v : Nat) : Prop :=
  ¬ f v ∧ ∀ t, t < v → f t

theorem mex_unique {f h : Nat → Prop} {x y : Nat}
    (a : mex f x) (b : mex h y) (e : ∀ z, f z ↔ h z) : x = y := by
  rcases Nat.lt_trichotomy x y with lt | eq | gt
  · exact False.elim (a.1 ((e x).mpr (b.2 x lt)))
  · exact eq
  · exact False.elim (b.1 ((e y).mp (a.2 y gt)))

-- Strong induction in the heap size. Enough initial data are the
-- comparisons s <= n < 2s+p+2 between g(n) and g(n+p).
theorem periodic_of_window (split : Nat → Prop) (g : Nat → Nat)
    (s p : Nat) (hs : s ≥ 1) (hp : p ≥ 1)
    (rule : ∀ n, n > 2 → mex (option split g n) (g n))
    (window : ∀ n, n ≥ s → n < 2*s+p+2 → g n = g (n+p)) :
    ∀ n, n ≥ s → g n = g (n+p) := by
  intro n
  induction n using Nat.strongRecOn with
  | ind n ih =>
    intro hn
    by_cases small : n < 2*s+p+2
    · exact window n hn small
    apply mex_unique (rule n (by omega)) (rule (n+p) (by omega))
    intro z
    constructor
    · rintro ⟨k,a,b,hk,r,ha,hb,he,hz⟩
      by_cases h : a ≥ s
      · refine ⟨k,a+p,b,hk,r,by omega,hb,by omega,?_⟩
        rw [← ih a (by omega) h]
        exact hz
      · refine ⟨k,a,b+p,hk,r,ha,by omega,by omega,?_⟩
        rw [← ih b (by omega) (by omega)]
        exact hz
    · rintro ⟨k,a,b,hk,r,ha,hb,he,hz⟩
      by_cases h : a ≥ s+p
      · refine ⟨k,a-p,b,hk,r,by omega,hb,by omega,?_⟩
        rw [ih (a-p) (by omega) (by omega), Nat.sub_add_cancel (by omega : p ≤ a)]
        exact hz
      · refine ⟨k,a,b-p,hk,r,ha,by omega,by omega,?_⟩
        rw [ih (b-p) (by omega) (by omega), Nat.sub_add_cancel (by omega : p ≤ b)]
        exact hz

#print axioms mex_unique
#print axioms periodic_of_window

end SplitPeriod
