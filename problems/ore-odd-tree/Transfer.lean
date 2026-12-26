import Std

/-!
Local counting for the prescribed odd set problem.
A rooted tree is supplied through its partition of non-root vertices into
children. The derivation of these data and the tree surgeries are on paper.
-/
namespace BranchTransfer
variable {V : Type}

/-- At most one omitted neighbor per leaf. Every branch outside the
    unlinked set contributes at least one incidence. The other omitted
    vertices have nonnegative balance. -/
theorem manyBranches {leaves branches free leafInc branchInc by' bz : Nat}
    (tree : leaves = branches + 2) (one : leafInc ≤ leaves)
    (seen : branches ≤ free + branchInc)
    (bal : by' + bz + branchInc ≤ leafInc) (second : 2 ≤ bz) :
    by' ≤ free := by omega

/-- Missing every child of a neighbor of y consumes most of the root's
    nonneighbors. Here da and dy are ambient degrees, ry counts neighbors
    of y outside the tree, and r counts all omitted vertices. -/
theorem spare {n r da dy ry b miss child : Nat}
    (ore : n + 1 ≤ da + dy) (simple : ry < r)
    (root : miss + da + r = n)
    (childCount : child + b + ry = dy) (blocked : child ≤ miss) :
    2 ≤ b ∧ miss + 2 ≤ child + b := by omega

theorem blockedPairs (adj : V → Bool) (ps : List (V × V))
    (bad : ∀ p ∈ ps, ¬ (adj p.1 = true ∧ adj p.2 = true)) :
    ps.length ≤ (ps.flatMap fun p => [p.1, p.2]).countP (fun w => !adj w) := by
  induction ps with
  | nil => simp
  | cons p tail ih =>
    have h := bad p (by simp)
    have t := ih (fun q hq => bad q (by simp [hq]))
    simp only [List.length_cons, List.flatMap_cons, List.countP_append,
      List.countP_cons, List.countP_nil]
    cases hx : adj p.1 <;> cases hy : adj p.2 <;> simp_all only [Bool.not_true,
      Bool.not_false, Bool.false_eq_true, ↓reduceIte, and_self, not_true_eq_false] <;> omega

theorem fullyMissing (adj : V → Bool) (xs : List V)
    (h : ∀ x ∈ xs, adj x ≠ true) :
    xs.countP (fun x => !adj x) = xs.length := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    have hn : adj x = false := by
      cases hx : adj x
      · rfl
      · exact False.elim (h x (by simp) hx)
    simp [hn, ih (fun v hv => h v (by simp [hv]))]

/-- The child partition gives either a rerouting edge or two transferable
    siblings. Each pair is the pair of children of one unlinked branch. -/
theorem choice (adj : V → Bool) (nonroot D rest : List V) (pairs : List (V × V))
    {n r da dy ry b : Nat}
    (ore : n + 1 ≤ da + dy) (simple : ry < r)
    (root : nonroot.countP (fun x => !adj x) + da + r = n)
    (childCount : D.length + b + ry = dy)
    (parts : nonroot.Perm (D ++ (pairs.flatMap fun p => [p.1, p.2]) ++ rest))
    (enough : b ≤ pairs.length) :
    (∃ x ∈ D, adj x = true) ∨
    (∃ p ∈ pairs, adj p.1 = true ∧ adj p.2 = true) := by
  by_cases ok : ∃ x ∈ D, adj x = true
  · exact .inl ok
  right
  have h := fullyMissing adj D (fun x hx a => ok ⟨x, hx, a⟩)
  have count := List.Perm.countP_eq (fun x => !adj x) parts
  rw [List.countP_append, List.countP_append, h] at count
  have limit := (spare ore simple root childCount (by omega)).2
  apply Classical.byContradiction
  intro fail
  have many := blockedPairs adj pairs (fun p hp a => fail ⟨p, hp, a⟩)
  omega

/-- Transfer exchanges the two roles while keeping the omitted set fixed. -/
theorem drops (linked : V → Bool) (before after tail : List V) (a c : V)
    (old : before.Perm (a :: tail)) (new : after.Perm (c :: tail))
    (ha : linked a = true) (hc : linked c = false) :
    after.countP linked + 1 = before.countP linked := by
  rw [List.Perm.countP_eq linked old, List.Perm.countP_eq linked new]
  simp [ha, hc]

end BranchTransfer

#print axioms BranchTransfer.manyBranches
#print axioms BranchTransfer.spare
#print axioms BranchTransfer.blockedPairs
#print axioms BranchTransfer.fullyMissing
#print axioms BranchTransfer.choice
#print axioms BranchTransfer.drops
