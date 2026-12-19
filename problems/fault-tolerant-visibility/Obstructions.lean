import Mathlib.Combinatorics.SimpleGraph.Metric
import Mathlib.Combinatorics.SimpleGraph.Walk.Counting
import Mathlib.Combinatorics.SimpleGraph.Clique
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Fintype.Powerset

open Finset

namespace Visibility

variable {V : Type} [DecidableEq V]

abbrev Pattern (V : Type) := Finset V × Finset V

def occurs (p : Pattern V) (X : Finset V) := p.1 ⊆ X ∧ Disjoint p.2 X

def combine (p q : Pattern V) : Pattern V := (p.1 ∪ q.1, p.2 ∪ q.2)

theorem combine_iff (p q : Pattern V) (X : Finset V) :
    occurs (combine p q) X ↔ occurs p X ∧ occurs q X := by
  simp only [occurs, combine, union_subset_iff, disjoint_union_left]
  tauto

def avoids (ps : List (Pattern V)) (X : Finset V) := ∀ p ∈ ps, ¬ occurs p X

variable [Fintype V]

def count (r : ℕ) (p : Pattern V) : List (Pattern V) → ℕ
  | [] => if Disjoint p.1 p.2 ∧ p.1.card ≤ r
      then (univ \ (p.1 ∪ p.2)).card.choose (r-p.1.card) else 0
  | q::qs => count r p qs - count r (combine p q) qs

open scoped Classical in
noncomputable def valid (r : ℕ) (p : Pattern V) (ps : List (Pattern V)) :=
  (univ.powersetCard r).filter fun X => occurs p X ∧ avoids ps X

omit [DecidableEq V] in
theorem mem_valid {r : ℕ} {p : Pattern V} {ps : List (Pattern V)} {X : Finset V} :
    X ∈ valid r p ps ↔ X.card = r ∧ occurs p X ∧ avoids ps X := by
  simp [valid]

theorem initial (r : ℕ) (p : Pattern V) :
    count r p [] = (valid r p []).card := by
  classical
  rw [count]
  split
  next h =>
    rw [← card_powersetCard]
    apply card_bij' (fun U _ => p.1 ∪ U) (fun X _ => X \ p.1)
    · intro U hu
      obtain ⟨sub,num⟩ := mem_powersetCard.mp hu
      have dis : Disjoint p.1 U := by
        exact disjoint_left.mpr fun x hx hy => (mem_sdiff.mp (sub hy)).2 (mem_union_left _ hx)
      rw [mem_valid,card_union_of_disjoint dis,num,Nat.add_sub_of_le h.2]
      refine ⟨rfl,⟨subset_union_left,disjoint_union_right.mpr ⟨h.1.symm,?_⟩⟩,by simp [avoids]⟩
      exact disjoint_left.mpr fun x hx hy => (mem_sdiff.mp (sub hy)).2 (mem_union_right _ hx)
    · intro X hx
      obtain ⟨num,⟨sub,dis⟩,_⟩ := mem_valid.mp hx
      rw [mem_powersetCard,card_sdiff_of_subset sub,num]
      refine ⟨?_,rfl⟩
      intro x h
      obtain ⟨hx',hp⟩ := mem_sdiff.mp h
      exact mem_sdiff.mpr ⟨mem_univ _,by simp [hp,disjoint_left.mp dis.symm hx']⟩
    · intro U hu
      have sub := (mem_powersetCard.mp hu).1
      ext x
      simp only [mem_sdiff,mem_union]
      have : x ∈ U → x ∉ p.1 :=
        fun hx hy => (mem_sdiff.mp (sub hx)).2 (mem_union_left _ hy)
      tauto
    · intro X hx
      have sub := (mem_valid.mp hx).2.1.1
      ext x
      simp only [mem_union,mem_sdiff]
      have : x ∈ p.1 → x ∈ X := fun hx => sub hx
      tauto
  next h =>
    symm
    rw [card_eq_zero]
    apply eq_empty_of_forall_notMem
    intro X hx
    obtain ⟨num,⟨sub,dis⟩,_⟩ := mem_valid.mp hx
    exact h ⟨dis.symm.mono_left sub,num ▸ card_le_card sub⟩

theorem counted (r : ℕ) (p : Pattern V) (ps : List (Pattern V)) :
    count r p ps = (valid r p ps).card := by
  classical
  induction ps generalizing p with
  | nil => exact initial r p
  | cons q qs ih =>
    have pos : (valid r p qs).filter (occurs q) = valid r (combine p q) qs := by
      ext X
      simp only [mem_filter,mem_valid,combine_iff]
      tauto
    have neg : (valid r p qs).filter (fun X => ¬occurs q X) = valid r p (q::qs) := by
      ext X
      simp [mem_valid,avoids]
      tauto
    have h := card_filter_add_card_filter_not (s := valid r p qs) (occurs q)
    rw [pos,neg] at h
    rw [count,ih,ih,← h,Nat.add_sub_cancel_left]

theorem positive (r : ℕ) (ps : List (Pattern V)) :
    0 < count r (∅,∅) ps ↔ ∃ X : Finset V, X.card = r ∧ avoids ps X := by
  rw [counted,card_pos]
  simp [Finset.Nonempty,mem_valid,occurs]

def transversals : List (Finset V) → Finset (Finset V)
  | [] => {∅}
  | a::l => a.biUnion fun v => (transversals l).image (insert v)

omit [Fintype V] in
theorem hits_all (l : List (Finset V)) (X : Finset V) :
    (∃ B ∈ transversals l, B ⊆ X) ↔ ∀ A ∈ l, ¬ Disjoint A X := by
  induction l with
  | nil => simp [transversals]
  | cons a l ih =>
    simp only [transversals,mem_biUnion,mem_image,List.forall_mem_cons,← ih]
    constructor
    · rintro ⟨B,⟨x,hx,C,hC,rfl⟩,sub⟩
      have h := insert_subset_iff.mp sub
      exact ⟨fun e => disjoint_left.mp e hx h.1,C,hC,h.2⟩
    · rintro ⟨nd,C,hC,hsub⟩
      obtain ⟨x,hx,hx'⟩ := not_disjoint_iff.mp nd
      exact ⟨insert x C,⟨x,hx,C,hC,rfl⟩,insert_subset_iff.mpr ⟨hx',hsub⟩⟩

variable (G : SimpleGraph V) (u v : V)

def interior (p : G.Walk u v) : Finset V := (p.support.toFinset.erase u).erase v

def shortest (t : ℕ) (f : Fin t → G.Walk u v) : Prop :=
  Function.Injective f ∧ (∀ i, (f i).IsPath ∧ (f i).length = G.dist u v) ∧
  ∀ i j, i ≠ j → Disjoint (interior G u v (f i)) (interior G u v (f j))

def clear (k : ℕ) (X : Finset V) :=
  ∃ f : Fin (k+1) → G.Walk u v, shortest G u v (k+1) f ∧
    ∀ i, Disjoint (interior G u v (f i)) X

open scoped Classical in
noncomputable def supports (k : ℕ) : Finset (Finset V) :=
  univ.filter fun C => ∃ f : Fin (k+1) → G.Walk u v, shortest G u v (k+1) f ∧
    C = univ.biUnion fun i => interior G u v (f i)

noncomputable def blockers (k : ℕ) := transversals (supports G u v k).toList

theorem blocked (k : ℕ) (X : Finset V) :
    (∃ B ∈ blockers G u v k, B ⊆ X) ↔ ¬ clear G u v k X := by
  rw [blockers,hits_all]
  simp only [mem_toList,supports,mem_filter,mem_univ,true_and,clear]
  constructor
  · rintro h ⟨f,hf,hd⟩
    apply h _ ⟨f,hf,rfl⟩
    exact disjoint_left.mpr fun x hx => by
      obtain ⟨i,_,h⟩ := mem_biUnion.mp hx
      exact disjoint_left.mp (hd i) h
  · rintro h C ⟨f,hf,rfl⟩ hd
    apply h
    exact ⟨f,hf,fun i => hd.mono_left (fun x hx => mem_biUnion.mpr ⟨i,mem_univ _,hx⟩)⟩

def gap := u ≠ v ∧ ¬ G.Adj u v

def feasible (dual : Bool) (k : ℕ) (X : Finset V) : Prop :=
  ∀ u v, gap G u v → (u ∈ X ∧ v ∈ X ∨ dual = true ∧ u ∉ X ∧ v ∉ X) →
    clear G u v k X

open scoped Classical in
noncomputable def patterns (dual : Bool) (k : ℕ) : Finset (Pattern V) :=
  univ.filter fun p => ∃ u v, gap G u v ∧ ∃ B ∈ blockers G u v k,
    (p = (insert u (insert v B),∅) ∨ (dual = true ∧ p = (B,{u,v})))

theorem obstruction (dual : Bool) (k : ℕ) (X : Finset V) :
    avoids (patterns G dual k).toList X ↔ feasible G dual k X := by
  simp only [avoids,patterns,mem_toList,mem_filter,mem_univ,true_and]
  constructor
  · intro h u v hg ha
    by_contra hc
    obtain ⟨B,hB,hsub⟩ := (blocked G u v k X).mpr hc
    rcases ha with ⟨hu,hv⟩ | ⟨hd,hu,hv⟩
    · apply h _ ⟨u,v,hg,B,hB,Or.inl rfl⟩
      simp [occurs,insert_subset_iff,hu,hv,hsub]
    · apply h _ ⟨u,v,hg,B,hB,Or.inr ⟨hd,rfl⟩⟩
      simp [occurs,hsub,hu,hv]
  · rintro ok p ⟨u,v,hg,B,hB,rfl | ⟨hd,rfl⟩⟩ h
    · obtain ⟨hu,hv,sub⟩ := (show u ∈ X ∧ v ∈ X ∧ B ⊆ X by
        simpa only [insert_subset_iff] using h.1)
      exact (blocked G u v k X).mp ⟨B,hB,sub⟩ (ok u v hg (Or.inl ⟨hu,hv⟩))
    · obtain ⟨hu,hv⟩ := (show u ∉ X ∧ v ∉ X by simpa using h.2)
      exact (blocked G u v k X).mp ⟨B,hB,h.1⟩ (ok u v hg (Or.inr ⟨hd,hu,hv⟩))

noncomputable def coefficient (dual : Bool) (k r : ℕ) :=
  count r (∅,∅) (patterns G dual k).toList

open scoped Classical in
theorem size_distribution (dual : Bool) (k r : ℕ) :
    coefficient G dual k r =
    ((univ.powersetCard r).filter (feasible G dual k)).card := by
  rw [coefficient,counted]
  congr 1
  ext X
  simp [mem_valid,obstruction,occurs]

theorem coefficient_pos (dual : Bool) (k r : ℕ) :
    0 < coefficient G dual k r ↔ ∃ X : Finset V, X.card = r ∧ feasible G dual k X := by
  simp only [coefficient,positive,obstruction]

theorem dual_existence (k : ℕ) :
    (∃ X, feasible G true k X) ↔ ∃ r ≤ Fintype.card V, 0 < coefficient G true k r := by
  simp only [coefficient_pos]
  constructor
  · rintro ⟨X,hX⟩
    exact ⟨X.card,card_le_univ X,X,rfl,hX⟩
  · rintro ⟨r,_,X,_,hX⟩
    exact ⟨X,hX⟩

def capped (k : ℕ) := ∀ u v, gap G u v → ¬ clear G u v k ∅

theorem cap_exists : ∃ k, capped G k := by
  classical
  let b := fun z : V × V => Fintype.card (G.Path z.1 z.2)
  refine ⟨univ.sup b,?_⟩
  rintro u v _ ⟨f,⟨hi,hf,_⟩,_⟩
  let g : Fin (univ.sup b + 1) → G.Path u v := fun i => ⟨f i,(hf i).1⟩
  have hg : Function.Injective g := by
    intro i j h
    apply hi
    exact congrArg Subtype.val h
  have le := Fintype.card_le_of_injective g hg
  rw [Fintype.card_fin] at le
  exact Nat.not_succ_le_self _ (le.trans (le_sup (f := b) (mem_univ (u,v))))

open scoped Classical in
noncomputable def peak := Nat.find (cap_exists G)

def stable (k : ℕ) := ∀ X : Finset V, feasible G false k X → X.card ≤ G.cliqueNum

theorem peak_stable : stable G (peak G) := by
  classical
  have cap : capped G (peak G) := Nat.find_spec (cap_exists G)
  intro X hx
  have cl : G.IsClique (↑X : Set V) := by
    intro a ha b hb hab
    by_contra he
    have hg : gap G a b := ⟨hab,he⟩
    obtain ⟨f,hf,_⟩ := hx a b hg (Or.inl ⟨ha,hb⟩)
    exact cap a b hg ⟨f,hf,fun _ => disjoint_empty_right _⟩
  exact cl.card_le_cliqueNum

theorem stable_exists : ∃ k, stable G k := ⟨peak G,peak_stable G⟩

open scoped Classical in
noncomputable def threshold := Nat.find (stable_exists G)

omit [Fintype V] in
theorem shrink {k j : ℕ} {X Y : Finset V} (hj : j ≤ k) (hy : Y ⊆ X)
    (h : feasible G false k X) : feasible G false j Y := by
  intro a b hg req
  have both : a ∈ Y ∧ b ∈ Y := by simpa using req
  obtain ⟨f,⟨hi,hf,hd⟩,hx⟩ := h a b hg (.inl ⟨hy both.1,hy both.2⟩)
  let e : Fin (j+1) → Fin (k+1) := Fin.castLE (Nat.succ_le_succ hj)
  have ei : Function.Injective e := by
    intro i t he
    have hval := congrArg Fin.val he
    exact Fin.ext hval
  exact ⟨f ∘ e,⟨hi.comp ei,fun i => hf (e i),
    fun i t ne => hd (e i) (e t) (fun he => ne (ei he))⟩, fun i => (hx (e i)).mono_right hy⟩

theorem tight :
    threshold G = peak G ↔ peak G = 0 ∨
      0 < coefficient G false (peak G - 1) (G.cliqueNum + 1) := by
  classical
  have le : threshold G ≤ peak G := Nat.find_min' (stable_exists G) (peak_stable G)
  rw [coefficient_pos]
  constructor
  · intro eq
    by_cases hz : peak G = 0
    · exact .inl hz
    right
    have ns : ¬ stable G (peak G - 1) := by
      intro h
      have low : threshold G ≤ peak G - 1 := Nat.find_min' (stable_exists G) h
      omega
    unfold stable at ns
    push Not at ns
    obtain ⟨X,hX,lt⟩ := ns
    obtain ⟨Y,sub,size⟩ := exists_subset_card_eq (Nat.succ_le_of_lt lt)
    exact ⟨Y,size,shrink G le_rfl sub hX⟩
  · rintro (hz | ⟨X,size,hX⟩)
    · omega
    by_contra hne
    have st : stable G (threshold G) := Nat.find_spec (stable_exists G)
    have h := st X (shrink G (by omega : threshold G ≤ peak G - 1) (Subset.refl _) hX)
    omega

#print axioms size_distribution
#print axioms dual_existence
#print axioms tight
end Visibility
