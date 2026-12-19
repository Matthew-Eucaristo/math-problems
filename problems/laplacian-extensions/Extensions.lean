import Mathlib.Tactic.Linarith
import Mathlib.Combinatorics.SimpleGraph.LapMatrix
import Mathlib.Combinatorics.SimpleGraph.Diam
import Mathlib.LinearAlgebra.Matrix.Rank
import Mathlib.LinearAlgebra.Eigenspace.Basic

open Finset Module Matrix

open scoped Classical

namespace Laplacian

variable {V : Type} [Fintype V] [DecidableEq V]

variable (G : SimpleGraph V) [DecidableRel G.Adj]

noncomputable def shift (x : ℝ) : Matrix V V ℝ :=
  G.lapMatrix ℝ - x • (1 : Matrix V V ℝ)

noncomputable def mult (x : ℝ) : ℕ :=
  finrank ℝ (Module.End.eigenspace (Matrix.toLin' (G.lapMatrix ℝ)) x)

theorem nullity (M : Matrix V V ℝ) (x : ℝ) :
    (M - x • (1 : Matrix V V ℝ)).rank +
      finrank ℝ (Module.End.eigenspace (Matrix.toLin' M) x) = Fintype.card V := by
  have h := LinearMap.finrank_range_add_finrank_ker (Matrix.toLin' (M - x • (1 : Matrix V V ℝ)))
  rw [rank,← Matrix.toLin'_apply',End.eigenspace_def]
  have e : Matrix.toLin' (M - x • (1 : Matrix V V ℝ)) =
      Matrix.toLin' M - x • (1 : Module.End ℝ (V → ℝ)) := by
    ext f i
    simp [Matrix.toLin'_apply]
  rw [e] at h ⊢
  simpa using h

theorem rank_mult (x : ℝ) : (shift G x).rank + mult G x = Fintype.card V :=
  nullity (G.lapMatrix ℝ) x

theorem symmetric (x : ℝ) : (shift G x).IsSymm := by
  apply (G.isSymm_lapMatrix ℝ).sub
  exact isSymm_one.smul _

theorem off (x : ℝ) (a b : V) (hne : a ≠ b) :
    shift G x a b = if G.Adj a b then -1 else 0 := by
  by_cases e : G.Adj a b <;>
    simp [shift, SimpleGraph.lapMatrix, SimpleGraph.degMatrix, SimpleGraph.adjMatrix_apply, hne,e]

def diamPath (p : ℕ → V) : Prop :=
  (∀ i < G.diam, G.Adj (p i) (p (i+1))) ∧
  ∀ i ≤ G.diam, G.dist (p 0) (p i) = i

omit [Fintype V] [DecidableEq V] [DecidableRel G.Adj] in
theorem exists_path (g : G.Connected) : ∃ p, diamPath G p := by
  let _ := g.nonempty
  obtain ⟨a,b,hd⟩ := G.exists_dist_eq_diam
  obtain ⟨w,hw⟩ := g.exists_walk_length_eq_dist a b
  refine ⟨w.getVert, fun i hi => w.adj_getVert_succ (by omega), fun i hi => ?_⟩
  rw [w.getVert_zero]
  have ha := G.dist_le (w.take i)
  have hb := G.dist_le (w.drop i)
  rw [w.take_length, inf_eq_left.mpr (by omega)] at ha
  rw [w.drop_length] at hb
  have tri := g.dist_triangle (u := a) (v := w.getVert i) (w := b)
  omega

def spine (p : ℕ → V) : Fin G.diam → V := fun i => p i

theorem independent (x : ℝ) (g : G.Connected) {p : ℕ → V} (hp : diamPath G p) :
    LinearIndepOn ℝ (shift G x).row (Set.range (spine G p)) := by
  have inj : Function.Injective (spine G p) := by
    intro i j e
    apply Fin.ext
    change p i.val = p j.val at e
    exact (hp.2 i i.isLt.le).symm.trans ((congrArg (G.dist (p 0)) e).trans (hp.2 j j.isLt.le))
  rw [linearIndepOn_range_iff inj,Fintype.linearIndependent_iff]
  intro c hc j
  by_contra hj
  let supp := univ.filter fun i => c i ≠ 0
  obtain ⟨i,hi,hmax⟩ := exists_max_image supp Fin.val
    ⟨j,mem_filter.mpr ⟨mem_univ _,hj⟩⟩
  have hn := (mem_filter.mp hi).2
  have h := congrFun hc (p (i.val+1))
  rw [Finset.sum_apply, sum_eq_single i] at h
  · have he := hp.1 i.val i.isLt
    simp [row_apply,spine,off G x _ _ he.ne,he,hn] at h
  · intro k _ hki
    by_cases hz : c k = 0
    · simp [hz]
    have le := hmax k (mem_filter.mpr ⟨mem_univ _,hz⟩)
    have lt : k.val < i.val := by omega
    have hk := hp.2 k k.isLt.le
    have hi' := hp.2 (i.val+1) i.isLt
    have ne : p k.val ≠ p (i.val+1) := by
      intro e
      rw [e] at hk
      omega
    have na : ¬ G.Adj (p k.val) (p (i.val+1)) := by
      intro h'
      have tri := g.dist_triangle (u := p 0) (v := p k) (w := p (i.val+1))
      rw [SimpleGraph.dist_eq_one_iff_adj.mpr h'] at tri
      omega
    simp [row_apply,spine,off G x _ _ ne,na]
  · simp

section Core

variable (A : Matrix V V ℝ) (S : Set V)

def pivots : Prop :=
  ∀ c : S → ℝ, (∀ j : S, ∑ i : S, c i * A i j = 0) → ∀ i, c i = 0

def generates : Prop :=
  ∀ u : V, u ∉ S → ∃ c : S → ℝ,
    (∀ j : S, ∑ i : S, c i * A i j = A u j) ∧
    (∀ v : V, v ∉ S → ∑ i : S, c i * A i v = A u v)

def expansions : Prop := ∀ u : V, ∃ c : S → ℝ, ∀ v : V, ∑ i : S, c i * A i v = A u v

omit [DecidableEq V] in
theorem expands_iff : expansions A S ↔ generates A S := by
  constructor
  · intro h u _
    obtain ⟨c,hc⟩ := h u
    exact ⟨c,fun j => hc j,fun v _ => hc v⟩
  · intro h u
    by_cases hu : u ∈ S
    · refine ⟨fun i => if i = (⟨u,hu⟩ : S) then 1 else 0,fun v => ?_⟩
      simp
    · obtain ⟨c,hi,ho⟩ := h u hu
      refine ⟨c,fun v => ?_⟩
      by_cases hv : v ∈ S
      · exact hi ⟨v,hv⟩
      · exact ho v hv

omit [DecidableEq V] in
theorem expansion_iff_span : expansions A S ↔
    Submodule.span ℝ (Set.range (fun i : S => A.row i)) =
      Submodule.span ℝ (Set.range A.row) := by
  constructor
  · intro h
    refine le_antisymm (Submodule.span_mono ?_) (Submodule.span_le.mpr ?_)
    · rintro _ ⟨i,rfl⟩
      exact ⟨i,rfl⟩
    · rintro _ ⟨u,rfl⟩
      obtain ⟨c,hc⟩ := h u
      refine (Submodule.mem_span_range_iff_exists_fun ℝ).mpr ⟨c,?_⟩
      funext v
      simpa [Finset.sum_apply] using hc v
  · intro h u
    have hm : A.row u ∈ Submodule.span ℝ (Set.range (fun i : S => A.row i)) := by
      rw [h]
      exact Submodule.subset_span (Set.mem_range_self _)
    obtain ⟨c,hc⟩ := (Submodule.mem_span_range_iff_exists_fun ℝ).mp hm
    exact ⟨c,fun v => by simpa [Finset.sum_apply] using congrFun hc v⟩

omit [DecidableEq V] in
theorem determined (sym : A.IsSymm) (he : expansions A S) (w : S → ℝ)
    (h : ∀ j : S, ∑ i : S, w i * A i j = 0) :
    ∀ v, ∑ i : S, w i * A i v = 0 := by
  intro v
  obtain ⟨c,hc⟩ := he v
  calc
    _ = ∑ i : S, w i * (∑ j : S, c j * A i j) := by
      apply sum_congr rfl
      intro i _
      rw [sym.apply v i,← hc i]
      simp_rw [sym.apply i.val]
    _ = ∑ j : S, c j * (∑ i : S, w i * A i j) := by
      simp only [Finset.mul_sum]
      rw [Finset.sum_comm]
      exact sum_congr rfl fun _ _ => sum_congr rfl fun _ _ => mul_left_comm ..
    _ = 0 := by simp [h]

omit [DecidableEq V] in
theorem pivot_iff (sym : A.IsSymm) (he : expansions A S) :
    pivots A S ↔ LinearIndepOn ℝ A.row S := by
  change _ ↔ LinearIndependent ℝ (fun i : S => A.row i)
  rw [Fintype.linearIndependent_iff]
  constructor
  · intro h c hc
    exact h c (fun j => by simpa [Finset.sum_apply] using congrFun hc j.val)
  · intro h c hc
    apply h c
    funext v
    simpa [Finset.sum_apply] using determined A S sym he c hc v

omit [DecidableEq V] in
theorem core_rank (li : LinearIndepOn ℝ A.row S) (he : expansions A S) :
    A.rank = Fintype.card S := by
  rw [rank_eq_finrank_span_row,← (expansion_iff_span A S).mp he]
  exact finrank_span_eq_card li.linearIndependent

end Core

def extension (x : ℝ) (k : ℕ) (p : ℕ → V) : Prop :=
  ∃ S : Set V, Set.range (spine G p) ⊆ S ∧ Fintype.card S = G.diam + k ∧
    pivots (shift G x) S ∧ generates (shift G x) S

theorem extension_iff (g : G.Connected) (x : ℝ) (k : ℕ)
    (size : G.diam + k ≤ Fintype.card V) {p : ℕ → V} (hp : diamPath G p) :
    mult G x = Fintype.card V - G.diam - k ↔ extension G x k p := by
  have rm := rank_mult G x
  have sym := symmetric G x
  constructor
  · intro hm
    have hi := independent G x g hp
    let h : Set.range (spine G p) ⊆ Set.univ := Set.subset_univ _
    let S := hi.extend h
    have li : LinearIndepOn ℝ (shift G x).row S := hi.linearIndepOn_extend h
    have he : expansions (shift G x) S := by
      rw [expansion_iff_span]
      have H := hi.span_image_extend_eq_span_image h
      rw [Set.image_univ] at H
      exact (congrArg (Submodule.span ℝ) (Set.range_domRestrict (shift G x).row S)).trans H
    have hs := core_rank _ S li he
    exact ⟨S,hi.subset_extend h,by omega,(pivot_iff _ _ sym he).mpr li,
      (expands_iff _ _).mp he⟩
  · rintro ⟨S,_,hs,pi,generate⟩
    have he := (expands_iff _ _).mpr generate
    have hr := core_rank _ _ ((pivot_iff _ _ sym he).mp pi) he
    omega

#print axioms extension_iff

def candidates (B : Set V) : Set ℝ :=
  {x | Module.End.HasEigenvalue
    (Matrix.toLin' ((G.lapMatrix ℝ).submatrix (Subtype.val : B → V) (Subtype.val : B → V))) x}

theorem finite_candidates (B : Set V) : (candidates G B).Finite :=
  Module.End.finite_hasEigenvalue _

theorem in_candidates {B : Set V} {x : ℝ} (h : (shift G x).rank < Fintype.card B) :
    x ∈ candidates G B := by
  let M := (G.lapMatrix ℝ).submatrix (Subtype.val : B → V) (Subtype.val : B → V)
  have hl : (M - x • (1 : Matrix B B ℝ)).rank < Fintype.card B := by
    have hr := lt_of_le_of_lt (Matrix.rank_submatrix_le (shift G x)
      (Subtype.val : B → V) (Subtype.val : B → V)) h
    have e : (shift G x).submatrix (Subtype.val : B → V) (Subtype.val : B → V) =
        M - x • (1 : Matrix B B ℝ) := by
      ext i j
      simp [shift,M,Matrix.one_apply,Subtype.val_inj]
    exact e ▸ hr
  change Module.End.HasEigenvalue (Matrix.toLin' M) x
  rw [Module.End.hasEigenvalue_iff]
  intro hz
  have h₁ := nullity M x
  rw [hz,finrank_bot,Nat.add_zero] at h₁
  exact ne_of_lt hl h₁

theorem classification (g : G.Connected) (k : ℕ)
    (size : G.diam + k + 2 ≤ Fintype.card V)
    (B : Set V) (hB : Fintype.card B = G.diam + k + 1) {p : ℕ → V} (hp : diamPath G p) :
    (∃ x, mult G x = Fintype.card V - G.diam - k) ↔
       ∃ x ∈ candidates G B, extension G x k p := by
  constructor
  · rintro ⟨x,hx⟩
    have hr := rank_mult G x
    exact ⟨x,in_candidates G (by omega),(extension_iff G g x k (by omega) hp).mp hx⟩
  · rintro ⟨x,_,hx⟩
    exact ⟨x,(extension_iff G g x k (by omega) hp).mpr hx⟩

theorem same_profile {x : ℝ} {S : Set V} (h : generates (shift G x) S)
    {u v : V} (hu : u ∉ S) (hv : v ∉ S) (h₁ : ∀ j ∈ S, G.Adj j u ↔ G.Adj j v) :
    ∀ w, shift G x w u = shift G x w v := by
  have he := (expands_iff _ _).mpr h
  have eq (i : S) : shift G x i u = shift G x i v := by
    rw [off G x i u (fun e => hu (e ▸ i.property)),
        off G x i v (fun e => hv (e ▸ i.property))]
    simp only [h₁ i i.property]
  intro w
  obtain ⟨c,hc⟩ := he w
  rw [← hc u,← hc v]
  exact sum_congr rfl (fun i _ => by rw [eq i])

theorem twins {x : ℝ} {S : Set V} (h : generates (shift G x) S)
    {u v : V} (hu : u ∉ S) (hv : v ∉ S) (hne : u ≠ v)
    (h₁ : ∀ j ∈ S, G.Adj j u ↔ G.Adj j v) :
    x = (G.degree u : ℝ) + (if G.Adj u v then 1 else 0) ∧
    ∀ w, w ≠ u → w ≠ v → (G.Adj w u ↔ G.Adj w v) := by
  have eq := same_profile G h hu hv h₁
  constructor
  · have hx := eq u
    rw [off G x u v hne] at hx
    simp [shift,SimpleGraph.lapMatrix,SimpleGraph.degMatrix,SimpleGraph.adjMatrix_apply] at hx
    rw [sub_eq_iff_eq_add] at hx
    by_cases a : G.Adj u v <;> simp [a] at hx ⊢ <;> linarith
  · intro w hwu hwv
    have hw := eq w
    rw [off G x w u hwu,off G x w v hwv] at hw
    by_cases a : G.Adj w u <;> by_cases b : G.Adj w v <;> simp_all

#print axioms classification
#print axioms twins
theorem graph_test (g : G.Connected) (k : ℕ) (size : G.diam + k + 2 ≤ Fintype.card V) :
    (∃ x, mult G x = Fintype.card V - G.diam - k) ↔
      ∃ (p : ℕ → V) (B : Set V), diamPath G p ∧ Fintype.card B = G.diam + k + 1 ∧
        ∃ x ∈ candidates G B, extension G x k p := by
  constructor
  · intro h
    obtain ⟨p,hp⟩ := exists_path G g
    have hl : G.diam + k + 1 ≤ (univ : Finset V).card := by
      rw [card_univ]
      omega
    obtain ⟨T,_,hc⟩ := exists_subset_card_eq hl
    have aux (B : Set V) (e : B = ↑T) : Fintype.card B = G.diam + k + 1 := by
      subst B
      simpa using hc
    exact ⟨p,T,hp,aux _ rfl,(classification G g k size T (aux _ rfl) hp).mp h⟩
  · rintro ⟨p,B,hp,hB,h⟩
    exact (classification G g k size B hB hp).mpr h

#print axioms graph_test

end Laplacian
