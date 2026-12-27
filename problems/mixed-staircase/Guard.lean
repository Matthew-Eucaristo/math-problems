import Std

/- Columns are numbered from the right: Y=0, B=1, H=2, A=3,
   and X_r=3+r. The class indexed by j contains the pivot H_j.
   The written proof identifies the slots and their cardinalities. -/
namespace Staircase

abbrev Incidence := Nat → Nat → Nat → Prop

def Separate (p : Incidence) (i : Nat) :=
  ∀ h j, 1 ≤ h → h < j → j ≤ i → ¬p h 2 j

def Clear (p : Incidence) (l i : Nat) :=
  ∀ j, l ≤ j → j ≤ i → ∀ b h, p j b h → l ≤ h

def Guarded (p : Incidence) (k i : Nat) :=
  p i 1 i ∧ (i < k → p i 0 i) ∧
    ∀ r, 1 ≤ r → r < i → p i (3+r) i

structure Rules (k : Nat) (p : Incidence) : Prop where
  shape : ∀ j b h, p j b h → 1 ≤ h ∧ b ≤ h+2
  pivot : ∀ j, 1 ≤ j → j ≤ k → p j 2 j
  samePivot : ∀ j h, p j 2 h → p h 2 j
  bulk : ∀ j, 1 ≤ j → j ≤ k → ∃ a, p j 3 a
  adjacent : ∀ j b h s, p j (b+1) h → p j b s → h ≤ s
  hit : ∀ l i b, 1 ≤ l → l ≤ i → i ≤ k →
    Separate p i → Clear p l i →
    (b = 1 ∨ (b = 0 ∧ i < k) ∨ (4 ≤ b ∧ b ≤ i+2)) →
    ∃ j, l ≤ j ∧ j ≤ i ∧ p j b i

variable {k : Nat} {p : Incidence}

-- A single class cannot contain an earlier row once the indicated
-- entries on the left, and B on the right, are present.
theorem exclude (R : Rules k p) {l j : Nat} (hl : 1 ≤ l)
    (lo : l ≤ j) (hi : j ≤ k) (sep : Separate p j) (B : p j 1 j)
    (left : ∀ r, 1 ≤ r → r < l → p j (3+r) j)
    (b h : Nat) (mem : p j b h) : l ≤ h := by
  have shape := R.shape j b h mem
  apply Nat.le_of_not_lt
  intro small
  have H := R.pivot j (by omega) hi
  by_cases zero : b = 0
  · subst b
    have := R.adjacent j 0 j h B mem
    omega
  by_cases one : b = 1
  · subst b
    have := R.adjacent j 1 j h H mem
    omega
  by_cases two : b = 2
  · subst b
    exact sep h j shape.1 (by omega) (by omega) (R.samePivot j h mem)
  have pin := left (b-2) (by omega) (by omega)
  rw [show 3 + (b-2) = b+1 by omega] at pin
  have := R.adjacent j b j h pin mem
  omega
theorem forced (R : Rules k p) (i : Nat) (li : 1 ≤ i) (hi : i ≤ k) :
    Guarded p k i := by
  induction i using Nat.strongRecOn with
  | ind i ih =>
    have sep : Separate p i := by
      intro h j h1 hj ji eq
      have B := (ih h (by omega) h1 (by omega)).1
      have := R.adjacent h 1 j h eq B
      omega
    have first : Clear p 1 i := by
      intro j _ _ b h mem
      exact (R.shape j b h mem).1
    have B : p i 1 i := by
      obtain ⟨j, lj, hj, mem⟩ := R.hit 1 i 1 (by omega) li hi sep first (.inl rfl)
      by_cases eq : j = i
      · exact eq ▸ mem
      have Y := (ih j (by omega) lj (by omega)).2.1 (by omega)
      have := R.adjacent j 0 i j mem Y
      omega
    have left : ∀ r, 1 ≤ r → r < i → p i (3+r) i := by
      intro r
      induction r using Nat.strongRecOn with
      | ind r step =>
        intro lr ri
        have clear : Clear p r i := by
          intro j rj ji
          have Bj : p j 1 j := by
            by_cases e : j = i
            · exact e.symm ▸ B
            exact (ih j (by omega) (by omega) (by omega)).1
          have prior : ∀ s, 1 ≤ s → s < r → p j (3+s) j := by
            intro s ls sr
            by_cases e : j = i
            · subst j
              exact step s sr ls (by omega)
            exact (ih j (by omega) (by omega) (by omega)).2.2 s ls (by omega)
          exact exclude R lr rj (by omega)
            (fun h a lh ha aj => sep h a lh ha (by omega)) Bj prior
        obtain ⟨j, rj, ji, mem⟩ :=
          R.hit r i (3+r) lr (by omega) hi sep clear (by omega)
        by_cases eq : j = i
        · subst j
          exact mem
        by_cases one : r = 1
        · subst r
          obtain ⟨a, A⟩ := R.bulk j (by omega) (by omega)
          have := R.adjacent j 3 i a mem A
          have := R.adjacent j 2 a j A (R.pivot j (by omega) (by omega))
          omega
        have pin := (ih j (by omega) (by omega) (by omega)).2.2 (r-1)
          (by omega) (by omega)
        rw [show 3+r = (3+(r-1))+1 by omega] at mem
        have := R.adjacent j (3+(r-1)) i j mem pin
        omega
    refine ⟨B, ?_, left⟩
    intro ik
    have clear : Clear p i i := by
      intro j ij ji
      have e : j = i := by omega
      subst j
      exact exclude R li (by omega) hi sep B left
    obtain ⟨j, ij, ji, mem⟩ :=
      R.hit i i 0 li (by omega) hi sep clear (.inr (.inl ⟨rfl, ik⟩))
    have e : j = i := by omega
    subst j
    exact mem

theorem distinct (R : Rules k p) : Separate p k := by
  intro h j lh hj jk together
  have B := (forced R h lh (by omega)).1
  have := R.adjacent h 1 j h together B
  omega

theorem noEarlier (R : Rules k p) (i : Nat) (li : 1 ≤ i) (hi : i ≤ k) :
    ∀ b h, p i b h → i ≤ h := by
  have g := forced R i li hi
  exact exclude R li (by omega) hi
    (fun h j lh hj ji => distinct R h j lh hj (by omega)) g.1 g.2.2

-- Each copy contributes its own pair (column,row) to a multiset.
abbrev Cell := Nat × Nat

def available (l i : Nat) (x : Cell) : Bool :=
  decide (l ≤ x.2 ∧ (x.2 ≤ i ∨ x.1 ≠ 3))

def block (i b : Nat) (x : Cell) : Bool := decide (x = (b,i))

theorem monotone (u v : Cell → Bool) (le : ∀ x, u x = true → v x = true)
    (xs : List Cell) : xs.countP u ≤ xs.countP v := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    rw [List.countP_cons, List.countP_cons]
    by_cases h : u a = true
    · simp [h, le a h, ih]
    · rw [ite_eq_right h]
      omega

-- Data supplied by a partition. For disjoint pivot classes, used
-- lists their members, and free the other entries.
structure Partition (k m : Nat) (p : Incidence) : Prop where
  shape : ∀ j b h, p j b h → 1 ≤ h ∧ b ≤ h+2
  pivot : ∀ j, 1 ≤ j → j ≤ k → p j 2 j
  samePivot : ∀ j h, p j 2 h → p h 2 j
  bulk : ∀ j, 1 ≤ j → j ≤ k → ∃ a, p j 3 a
  adjacent : ∀ j b h s, p j (b+1) h → p j b s → h ≤ s
  counts : ∀ l i, 1 ≤ l → l ≤ i → i ≤ k → Separate p i →
    ∃ used free : List Cell,
      used.length = (i-l+1)*m ∧
      (∀ x ∈ used, ∃ j, l ≤ j ∧ j ≤ i ∧ p j x.1 x.2) ∧
      ∀ b, (b = 1 ∨ (b = 0 ∧ i < k) ∨ (4 ≤ b ∧ b ≤ i+2)) →
        (used ++ free).countP (available l i) <
          (i-l+1)*m + (used ++ free).countP (block i b)

theorem interval {m : Nat} (D : Partition k m p) : Rules k p := by
  refine ⟨D.shape, D.pivot, D.samePivot, D.bulk, D.adjacent, ?_⟩
  intro l i b hl li ik sep clear valid
  obtain ⟨used, free, n, mem, gap⟩ := D.counts l i hl li ik sep
  have all : used.countP (available l i) = used.length := by
    apply List.countP_eq_length.mpr
    intro x hx
    obtain ⟨j, lj, ji, h⟩ := mem x hx
    have low := clear j lj ji x.1 x.2 h
    simp only [available, decide_eq_true_eq]
    refine ⟨low, ?_⟩
    by_cases a : x.1 = 3
    · rw [a] at h
      have := D.adjacent j 2 x.2 j h (D.pivot j (by omega) (by omega))
      omega
    · exact .inr a
  have subset : free.countP (block i b) ≤ free.countP (available l i) := by
    apply monotone
    intro x hx
    simp only [block, decide_eq_true_eq] at hx
    subst x
    simp [available, li]
  by_cases e : (b,i) ∈ used
  · exact mem (b,i) e
  have miss : used.countP (block i b) = 0 := by
    apply List.countP_eq_zero.mpr
    intro x h he
    simp only [block, decide_eq_true_eq] at he
    exact e (he ▸ h)
  have tooFew := gap b valid
  rw [List.countP_append, List.countP_append, miss, all, n] at tooFew
  omega

theorem rigidity {m : Nat} (D : Partition k m p) :
    Separate p k ∧ ∀ i, 1 ≤ i → i ≤ k → Guarded p k i ∧
      ∀ b h, p i b h → i ≤ h := by
  have R := interval D
  exact ⟨distinct R, fun i a b => ⟨forced R i a b, noEarlier R i a b⟩⟩

#print axioms interval
#print axioms forced
#print axioms rigidity
end Staircase
