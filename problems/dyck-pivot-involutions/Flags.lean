import Std

/-! Sorting successful row assignments by their pivot preserves every label.
Columns are numbered from the largest partition down. -/
namespace DyckFlags

abbrev Row := Nat → Bool
def add (u v : Row) : Row := fun i => xor (u i) (v i)
def Lead (u : Row) (k : Nat) : Prop := u k = true ∧ ∀ i, i < k → u i = false

theorem cancellation {u v : Row} {i j : Nat}
    (hu : Lead u i) (hv : Lead v i) (h : Lead (add u v) j) : i < j := by
  have g := h.1
  by_cases lt : j < i
  · simp [add, hu.2 j lt, hv.2 j lt] at g
  by_cases eq : j = i
  · subst j; simp [add, hu.1, hv.1] at g
  omega

/-- A successful cancellation trace. The test that the final label is
unused is imposed separately, when inserting the result in a run. -/
inductive Reduce (saved : Nat → Row → Prop) : Row → Nat → Row → Prop
  | stop {u k} (lead : Lead u k) : Reduce saved u k u
  | more {u v out i k} (hu : Lead u i) (hv : Lead v i) (seen : saved i v)
      (rest : Reduce saved (add u v) k out) : Reduce saved u k out

theorem start {saved : Nat → Row → Prop} {u out : Row} {k : Nat}
    (h : Reduce saved u k out) : ∃ i, Lead u i ∧ i ≤ k := by
  induction h with
  | stop l => exact ⟨_, l, Nat.le_refl _⟩
  | more hu hv _ _ ih =>
    obtain ⟨_,hj,le⟩ := ih
    exact ⟨_, hu, Nat.le_trans (Nat.le_of_lt (cancellation hu hv hj)) le⟩

/-- Only pivots strictly before the final column can be consulted. -/
theorem transfer {s t : Nat → Row → Prop} {u out : Row} {k : Nat}
    (h : Reduce s u k out) (incl : ∀ i v, i < k → s i v → t i v) :
    Reduce t u k out := by
  induction h with
  | stop l => exact .stop l
  | more hu hv seen rest ih =>
    obtain ⟨_,hj,le⟩ := start rest
    exact .more hu hv (incl _ _ (Nat.lt_of_lt_of_le (cancellation hu hv hj) le) seen)
      (ih incl)

variable {α : Type}
def saved (key : α → Nat) (out : α → Row) (seen : List α) (i : Nat) (v : Row) :=
  ∃ x ∈ seen, key x = i ∧ out x = v

/-- Input and saved rows are indexed by path. 'seen' stores the preceding paths. -/
def Run (key : α → Nat) (input out : α → Row) (seen : List α) : List α → Prop
  | [] => True
  | x :: xs =>
      (∀ y ∈ seen, key y ≠ key x) ∧
      Reduce (saved key out seen) (input x) (key x) (out x) ∧
      Run key input out (x :: seen) xs

def Sorted (key : α → Nat) (xs : List α) := xs.Pairwise (fun x y => key x < key y)

variable {key : α → Nat} {input out : α → Row} {seen xs : List α}

theorem certificate (h : Run key input out seen xs) :
    ∀ x ∈ xs, Reduce (saved key out (seen ++ xs)) (input x) (key x) (out x) := by
  induction xs generalizing seen with
  | nil => simp
  | cons x xs ih =>
    rw [Run] at h
    intro y hy
    rcases List.mem_cons.mp hy with rfl | mem
    · apply transfer h.2.1
      rintro i v _ ⟨z,hz,eq,ev⟩
      exact ⟨z, List.mem_append_left _ hz, eq, ev⟩
    · apply transfer (ih h.2.2 y mem)
      rintro i v _ ⟨z,hz,eq,ev⟩
      exact ⟨z, (by simp at hz ⊢; grind), eq, ev⟩

theorem replay
    (sorted : Sorted key xs)
    (earlier : ∀ x ∈ seen, ∀ y ∈ xs, key x < key y)
    (cert : ∀ x ∈ xs, Reduce (saved key out (seen ++ xs)) (input x) (key x) (out x)) :
    Run key input out seen xs := by
  induction xs generalizing seen with
  | nil => trivial
  | cons x xs ih =>
    obtain ⟨low,tail⟩ := List.pairwise_cons.mp sorted
    rw [Run]
    refine ⟨fun y hy => Nat.ne_of_lt (earlier y hy x (by simp)), ?_, ?_⟩
    · apply transfer (cert x (by simp))
      rintro i v lt ⟨z,hz,eq,ev⟩
      refine ⟨z, ?_, eq, ev⟩
      rcases List.mem_append.mp hz with done | later
      · exact done
      rcases List.mem_cons.mp later with rfl | rest
      · omega
      · have := low z rest; omega
    · apply ih tail
      · intro y hy z hz
        rcases List.mem_cons.mp hy with rfl | old
        · exact low z hz
        exact earlier y old z (by simp [hz])
      · intro z hz
        apply transfer (cert z (by simp [hz]))
        rintro i v _ ⟨w,hw,eq,ev⟩
        exact ⟨w, (by simp at hw ⊢; grind), eq, ev⟩

theorem sort_run {ys : List α} (h : Run key input out [] xs)
    (same : xs.Perm ys) (sorted : Sorted key ys) : Run key input out [] ys := by
  apply replay sorted (by simp)
  intro x hx
  apply transfer (certificate h x (same.mem_iff.mpr hx))
  rintro i v _ ⟨z,hz,eq,ev⟩
  exact ⟨z, by simpa using same.mem_iff.mp (by simpa using hz : z ∈ xs), eq, ev⟩

/-- Index the right paths by their matched partners on the left. The two
successful runs can use different orders. A common sorted order works. -/
theorem synchronize {right leftOut rightOut : α → Row} {ys zs : List α}
    (leftRun : Run key input leftOut [] xs) (rightRun : Run key right rightOut [] ys)
    (lx : xs.Perm zs) (ry : ys.Perm zs) (sorted : Sorted key zs) :
    Run key input leftOut [] zs ∧ Run key right rightOut [] zs :=
  ⟨sort_run leftRun lx sorted, sort_run rightRun ry sorted⟩

#print axioms cancellation
#print axioms transfer
#print axioms sort_run
#print axioms synchronize
end DyckFlags
