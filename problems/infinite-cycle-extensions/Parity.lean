import Mathlib.Combinatorics.Compactness
import Mathlib.Data.Finset.Powerset
import Mathlib.Algebra.Group.Pointwise.Finset.BigOperators
import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Pi
import Mathlib.Data.Finset.Lattice.Fold

open Finset
open scoped Pointwise
namespace Extend

abbrev Graph := ℕ → Finset ℕ
abbrev Family := ℕ → Finset ℕ
abbrev Demand := ℕ → ℕ

def EvenAt (G : Graph) (v : ℕ) (c : Finset ℕ) : Prop :=
  Even ((G v ∩ c).card)

def Cycles (G : Graph) (f : Family) : Prop := ∀ v i, EvenAt G v (f i)

def Copies (f : Family) (r : Demand) : Prop :=
  ∀ e, ∃ t : Finset ℕ, t.card = r e ∧ ∀ i, i ∈ t ↔ e ∈ f i

def Realized (G : Graph) (r : Demand) : Prop :=
  ∃ f, Cycles G f ∧ Copies f r

def palette (b : ℕ → ℕ) (e : ℕ) : Finset ℕ :=
  (range (b e + 1)).filter (fun i => e ≤ b i)

lemma mem_palette {b : ℕ → ℕ} {e i : ℕ} : i ∈ palette b e ↔ i ≤ b e ∧ e ≤ b i := by
  simp [palette]

def legal (b r : ℕ → ℕ) (e : ℕ) : Finset (Finset ℕ) :=
  (palette b e).powersetCard (r e)

def parity (G : Graph) (d : ℕ → Finset ℕ) (v i : ℕ) : ZMod 2 :=
  ∑ e ∈ G v, if i ∈ d e then 1 else 0

lemma switch {G : Graph} {f : Family} {d : ℕ → Finset ℕ} {v i : ℕ}
    (hd : ∀ e, i ∈ d e ↔ e ∈ f i) :
    parity G d v i = 0 ↔ EvenAt G v (f i) := by
  have eq : (G v).filter (fun e => i ∈ d e) = G v ∩ f i := by
    ext e
    simp [hd]
  rw [parity, ← sum_filter, eq, sum_const, nsmul_eq_mul, mul_one,
    CharP.cast_eq_zero_iff (ZMod 2) 2, EvenAt, even_iff_two_dvd]

def Colored (G : Graph) (r b : ℕ → ℕ) : Prop :=
  ∃ d, (∀ e, d e ∈ legal b r e) ∧ ∀ v i, parity G d v i = 0

lemma color_iff (G : Graph) (r : Demand) : Realized G r ↔ ∃ b, Colored G r b := by
  constructor
  · rintro ⟨f, cf, h⟩
    choose d size mem using h
    let b (e : ℕ) := max ((d e).sup id) ((f e).sup id)
    refine ⟨b, d, fun e => mem_powersetCard.mpr ⟨?_, size e⟩, fun v i =>
      (switch (fun e => mem e i)).mpr (cf v i)⟩
    intro i hi
    exact mem_palette.mpr ⟨le_max_of_le_left (le_sup (f:=id) hi),
      le_max_of_le_right (le_sup (f:=id) ((mem e i).mp hi))⟩
  · rintro ⟨b, d, h, p⟩
    let f (i : ℕ) := (range (b i+1)).filter (fun e => i ∈ d e)
    have mem (e i : ℕ) : i ∈ d e ↔ e ∈ f i := by
      simp only [f, mem_filter, mem_range, Nat.lt_succ_iff]
      exact ⟨fun hi => ⟨(mem_palette.mp ((mem_powersetCard.mp (h e)).1 hi)).2, hi⟩, And.right⟩
    exact ⟨f, fun v i => (switch (fun e => mem e i)).mp (p v i),
      fun e => ⟨d e, (mem_powersetCard.mp (h e)).2, mem e⟩⟩

def window (G : Graph) (m : ℕ) : Finset ℕ :=
  range (m+1) ∪ (range (m+1)).biUnion G

def height (G : Graph) (b : ℕ → ℕ) (m : ℕ) := (window G m).sup b + 1

abbrev State (G : Graph) (b : ℕ → ℕ) (m : ℕ) :=
  Fin (m+1) → Fin (height G b m) → ZMod 2

def toggle (G : Graph) (b : ℕ → ℕ) (m e : ℕ) (d : Finset ℕ) : State G b m :=
  fun v i => if e ∈ G v ∧ i.val ∈ d then 1 else 0

def table (G : Graph) (r b : ℕ → ℕ) (m : ℕ) : Finset (State G b m) :=
  ∑ e ∈ window G m, (legal b r e).image (toggle G b m e)


lemma combine {A : Type} [AddCommMonoid A] [DecidableEq A] (s : Finset ℕ)
    (options : ℕ → Finset (Finset ℕ)) (cost : ℕ → Finset ℕ → A) (x : A) :
    x ∈ (∑ e ∈ s, (options e).image (cost e)) ↔
    ∃ d : ℕ → Finset ℕ, (∀ e ∈ s, d e ∈ options e) ∧ ∑ e ∈ s, cost e (d e) = x := by
  induction s using Finset.induction_on generalizing x with
  | empty => simp [eq_comm]
  | @insert a s ha ih =>
    rw [sum_insert ha, mem_add]
    constructor
    · rintro ⟨y,hy,z,hz,rfl⟩
      obtain ⟨k, hk, rfl⟩ := mem_image.mp hy
      obtain ⟨d, hd, rfl⟩ := (ih z).mp hz
      refine ⟨Function.update d a k, ?_, ?_⟩
      · intro e he
        rcases mem_insert.mp he with rfl|he
        · simpa using hk
        · rw [Function.update_of_ne (ne_of_mem_of_not_mem he ha)]
          exact hd e he
      · rw [sum_insert ha, Function.update_self]
        congr 1
        refine sum_congr rfl fun e he => ?_
        rw [Function.update_of_ne (ne_of_mem_of_not_mem he ha)]
    · rintro ⟨d,hd,rfl⟩
      rw [sum_insert ha]
      exact ⟨_, mem_image_of_mem _ (hd a (by simp)), _, (ih _).mpr
        ⟨d, fun e he => hd e (mem_insert_of_mem he), rfl⟩,rfl⟩

lemma inside {G : Graph} {v m : ℕ} (hv : v ≤ m) : G v ⊆ window G m :=
  fun _ he => mem_union_right _ (mem_biUnion.mpr ⟨v,mem_range.mpr (by omega),he⟩)

lemma entry (G : Graph) (b : ℕ → ℕ) (m : ℕ) (d : ℕ → Finset ℕ)
    (v : Fin (m+1)) (i : Fin (height G b m)) :
    (∑ e ∈ window G m, toggle G b m e (d e)) v i = parity G d v i := by
  simp only [sum_apply, toggle, parity, ite_and]
  rw [sum_ite_mem, inter_eq_right.mpr (inside (Nat.lt_succ_iff.mp v.isLt))]

lemma finite_test (G : Graph) (r b : ℕ → ℕ) (m : ℕ) :
    0 ∈ table G r b m ↔
    ∃ d : ℕ → Finset ℕ, (∀ e ∈ window G m, d e ∈ legal b r e) ∧
      ∀ v ≤ m, ∀ i, parity G d v i = 0 := by
  rw [table, combine]
  constructor
  · rintro ⟨d, hd, eq⟩
    refine ⟨d,hd,fun v hv i => ?_⟩
    by_cases h : i < height G b m
    · rw [← entry G b m d ⟨v,by omega⟩ ⟨i,h⟩, eq]
      rfl
    · refine sum_eq_zero fun e he => if_neg fun hi => ?_
      have he' : e ∈ window G m := inside hv he
      have p := (mem_palette.mp ((mem_powersetCard.mp (hd e he')).1 hi)).1
      exact h (Nat.lt_succ_of_le (p.trans (le_sup (f:=b) he')))
  · rintro ⟨d,hd,h⟩
    refine ⟨d,hd,?_⟩
    funext v i
    exact (entry G b m d v i).trans (h v (Nat.lt_succ_iff.mp v.isLt) i)

theorem all_windows (G : Graph) (r b : ℕ → ℕ) :
    Colored G r b ↔ ∀ m, 0 ∈ table G r b m := by
  constructor
  · rintro ⟨d,hd,h⟩ m
    exact (finite_test G r b m).mpr ⟨d, fun e _ => hd e, fun v _ => h v⟩
  intro h
  classical
  choose d ok even using fun m => (finite_test G r b m).mp (h m)
  let f (s : Finset ℕ) (e : ℕ) : ↥((palette b e).powerset) :=
    if he : e ∈ window G (s.sup id) then
      ⟨d (s.sup id) e, mem_powerset.mpr (mem_powersetCard.mp (ok _ _ he)).1⟩
    else ⟨∅, mem_powerset.mpr (empty_subset _)⟩
  obtain ⟨l,hit⟩ := rado_selection f
  refine ⟨fun e => (l e).val, fun e => ?_, fun v i => ?_⟩
  · obtain ⟨t,st,ht⟩ := hit {e}
    have he : e ≤ t.sup id := le_sup (f:=id) (st (mem_singleton_self e))
    have ew : e ∈ window G (t.sup id) := mem_union_left _ (mem_range.mpr (by omega))
    simp only [ht e (by simp), f, dif_pos ew]
    exact ok _ e ew
  · obtain ⟨t,st,ht⟩ := hit (insert v (G v))
    have hv : v ≤ t.sup id := le_sup (f:=id) (st (mem_insert_self _ _))
    refine Eq.trans ?_ (even _ v hv i)
    refine sum_congr rfl fun e he => ?_
    have ew : e ∈ window G (t.sup id) := inside hv he
    simp only [ht e (mem_insert_of_mem he), f, dif_pos ew]

theorem criterion (G : Graph) (r : Demand) :
    Realized G r ↔ ∃ b, ∀ m, 0 ∈ table G r b m := by
  simp_rw [color_iff, all_windows]

structure Given (G : Graph) where
  blocks : Family
  even : Cycles G blocks
  separate : ∀ e i j, e ∈ blocks i → e ∈ blocks j → i = j

variable {G : Graph}

noncomputable def used (S : Given G) (e : ℕ) : ℕ := by
  classical
  exact if ∃ i, e ∈ S.blocks i then 1 else 0

def Extends (S : Given G) : Prop :=
  ∃ f : Family, Cycles G f ∧ ∀ e, ∃ t : Finset (ℕ ⊕ ℕ), t.card = 2 ∧
    (∀ i, Sum.inl i ∈ t ↔ e ∈ S.blocks i) ∧ (∀ i, Sum.inr i ∈ t ↔ e ∈ f i)

lemma fixed_count (S : Given G) (e : ℕ) (t : Finset ℕ)
    (h : ∀ i, i ∈ t ↔ e ∈ S.blocks i) : t.card = used S e := by
  classical
  unfold used
  split
  · rename_i hit
    obtain ⟨j,hj⟩ := hit
    exact card_eq_one.mpr ⟨j, by
      ext i
      rw [h, mem_singleton]
      exact ⟨fun hi => S.separate e i j hi hj, fun h => h.symm ▸ hj⟩⟩
  · rename_i h'
    exact card_eq_zero.mpr (eq_empty_of_forall_notMem fun i hi => h' ⟨i,(h i).mp hi⟩)


noncomputable def rest (S : Given G) (e : ℕ) := 2 - used S e

lemma residual (S : Given G) : Extends S ↔ Realized G (rest S) := by
  classical
  constructor
  · rintro ⟨f, h, covers⟩
    refine ⟨f, h, fun e => ?_⟩
    obtain ⟨t,size,left,right⟩ := covers e
    have a := fixed_count S e t.toLeft (fun i => mem_toLeft.trans (left i))
    have d : t.toLeft.card + t.toRight.card = t.card := card_toLeft_add_card_toRight
    exact ⟨t.toRight, by unfold rest; omega, fun i => mem_toRight.trans (right i)⟩
  · rintro ⟨f, h, covers⟩
    refine ⟨f,h,fun e => ?_⟩
    obtain ⟨t,size,right⟩ := covers e
    have exists_fixed : ∃ a : Finset ℕ, ∀ i, i ∈ a ↔ e ∈ S.blocks i := by
      by_cases q : ∃ i, e ∈ S.blocks i
      · obtain ⟨j,hj⟩ := q
        refine ⟨{j},fun i => ?_⟩
        rw [mem_singleton]
        exact ⟨fun hi => hi.symm ▸ hj, fun hi => S.separate e i j hi hj⟩
      · exact ⟨∅,fun i => by simp [show e ∉ S.blocks i from fun hi => q ⟨i,hi⟩]⟩
    obtain ⟨a,left⟩ := exists_fixed
    refine ⟨a.disjSum t, ?_, fun i => by simp [left], fun i => by simp [right]⟩
    rw [card_disjSum, fixed_count S e a left, size, rest]
    unfold used
    split <;> decide

theorem problem_7_2 (S : Given G) :
    Extends S ↔ ∃ b : ℕ → ℕ, ∀ m, 0 ∈ table G (rest S) b m :=
  (residual S).trans (criterion G (rest S))

#print axioms Extend.criterion
#print axioms Extend.problem_7_2
end Extend
