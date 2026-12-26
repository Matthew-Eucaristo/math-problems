import Std

/- A full forward map f and a partial return map r.
   Chains start with an f edge and end with an f edge. -/
namespace Cancellation

variable {α β : Type}

inductive Chain (f : α → β) (r : β → Option α) : α → β → Prop where
  | one (a : α) : Chain f r a (f a)
  | step {a a' : α} {b : β} :
      r (f a) = some a' → Chain f r a' b → Chain f r a b

variable {f : α → β} {r : β → Option α} {a : α} {b : β}

theorem extend (p : Chain f r a b) {x : α} (edge : r b = some x) :
    Chain f r a (f x) := by
  induction p with
  | one => exact .step edge (.one x)
  | step e _ ih => exact .step e (ih edge)

theorem reverse (g : β → α) (s : α → Option β)
    (gf : ∀ x, g (f x) = x)
    (sr : ∀ y x, r y = some x → s x = some y)
    (p : Chain f r a b) : Chain g s b a := by
  induction p with
  | one x => simpa only [gf] using (Chain.one (f := g) (r := s) (f x))
  | @step x y _ edge _ ih =>
    simpa only [gf] using extend ih (sr (f x) y edge)

theorem unique_end (p : Chain f r a b) (end₁ : r b = none)
    {c : β} (q : Chain f r a c) (end₂ : r c = none) : b = c := by
  induction p with
  | one =>
    cases q with
    | one => rfl
    | step e _ => rw [end₁] at e; contradiction
  | step e _ ih =>
    cases q with
    | one => rw [end₂] at e; contradiction
    | step e' rest =>
      rw [e] at e'
      cases e'
      exact ih end₁ rest

-- The current start has no predecessor among the remaining vertices.
-- Deleting it preserves this invariant at the next start.
theorem finish [DecidableEq α]
    (inj : ∀ x y z, r (f x) = some z → r (f y) = some z → x = y)
    (n : Nat) (pool : List α) (len : pool.length = n)
    (nd : pool.Nodup) (atStart : a ∈ pool)
    (closed : ∀ x ∈ pool, ∀ y, r (f x) = some y → y ∈ pool)
    (fresh : ∀ x ∈ pool, r (f x) ≠ some a) :
    ∃ y, Chain f r a y ∧ r y = none := by
  induction n generalizing pool a with
  | zero =>
    have : pool = [] := List.eq_nil_of_length_eq_zero len
    simp [this] at atStart
  | succ n ih =>
    cases e : r (f a) with
    | none => exact ⟨f a, .one a, e⟩
    | some z =>
      have inside : ∀ x ∈ pool, ∀ y, r (f x) = some y → y ∈ pool.erase a := by
        intro x hx y hy
        apply nd.mem_erase_iff.mpr
        refine ⟨?_, closed x hx y hy⟩
        intro h
        subst y
        exact fresh x hx hy
      have len' : (pool.erase a).length = n := by rw [List.length_erase_of_mem atStart, len]; rfl
      obtain ⟨b, path, last⟩ := ih (pool.erase a) len' (nd.erase a)
        (inside a atStart z e)
        (fun x hx => inside x (nd.mem_erase_iff.mp hx).2)
        (fun x hx h => (nd.mem_erase_iff.mp hx).1 (inj x a z h e))
      exact ⟨b, .step e path, last⟩

theorem cancel [DecidableEq α]
    (pool : List α) (nd : pool.Nodup) (all : ∀ x, x ∈ pool)
    (g : β → α) (s : α → Option β)
    (gf : ∀ x, g (f x) = x)
    (sr : ∀ y x, r y = some x → s x = some y)
    (wanted : s a = none) :
    ∃ y, r y = none ∧ Chain f r a y ∧ Chain g s y a ∧
      (∀ z, Chain f r a z → r z = none → y = z) ∧
      (∀ x, Chain g s y x → s x = none → a = x) := by
  have inj : ∀ x y z, r (f x) = some z → r (f y) = some z → x = y := by
    intro x y z hx hy
    have he : f x = f y := Option.some.inj ((sr _ _ hx).symm.trans (sr _ _ hy))
    exact (gf x).symm.trans ((congrArg g he).trans (gf y))
  obtain ⟨y, path, last⟩ := finish (a := a) inj pool.length pool rfl nd
    (all a) (fun _ _ b _ => all b)
    (fun x _ h => by have hh := sr _ _ h; rw [wanted] at hh; contradiction)
  have back := reverse g s gf sr path
  exact ⟨y, last, path, back, fun _ => unique_end path last, fun _ => unique_end back wanted⟩

#print axioms extend
#print axioms reverse
#print axioms unique_end
#print axioms finish
#print axioms cancel
end Cancellation
