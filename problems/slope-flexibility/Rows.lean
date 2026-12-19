import Pencil
import Border
import Mathlib.RingTheory.PrincipalIdealDomain
import Mathlib.RingTheory.MvPolynomial.Basic

noncomputable section
open MvPolynomial Matrix
namespace Slope

variable {k σ ι τ : Type} [Field k] [Fintype ι] [DecidableEq ι]
  [DecidableEq σ]

def expandAt (i : σ) : (MvPolynomial σ k) →+* Polynomial (MvPolynomial σ k) :=
  eval₂Hom (Polynomial.C.comp C) fun j => if j = i then Polynomial.X else Polynomial.C (X j)

theorem retract (i : σ) (x : (MvPolynomial σ k)) :
    Polynomial.evalRingHom (X i : (MvPolynomial σ k)) (expandAt i x) = x := by
  have e : (Polynomial.evalRingHom (X i : (MvPolynomial σ k))).comp (expandAt i) = RingHom.id _ := by
    apply MvPolynomial.ringHom_ext
    · intro a
      simp [expandAt]
    · intro j
      by_cases h : j = i <;> simp [expandAt,h]
  exact DFunLike.congr_fun e x

theorem descend (i : σ) (g : τ → (MvPolynomial σ k)) (h : (Ideal.span (Set.range fun t => expandAt i (g t))).IsRadical) :
    (Ideal.span (Set.range g)).IsRadical := by
  intro p hp
  have a := h (radCarry (expandAt i) g _
    (fun t => Ideal.subset_span (Set.mem_range_self t)) hp)
  rw [← retract i p]
  apply carry (Polynomial.evalRingHom (X i)) _ _ _ a
  intro t
  rw [retract]
  exact Ideal.subset_span (Set.mem_range_self t)

def RegularRows (tag : ι → σ) (s : Finset ι) (M : Matrix ι ι (MvPolynomial σ k)) : Prop :=
  Set.InjOn tag s ∧
  (∀ i ∈ s, ∃ a b : ι → k, M i = (X (tag i) : (MvPolynomial σ k)) • (C ∘ a) + (C ∘ b)) ∧
  (∀ i ∉ s, ∃ b : ι → k, M i = C ∘ b)

variable {tag : ι → σ} {s : Finset ι} {M : Matrix ι ι (MvPolynomial σ k)} {i r : ι}

omit [Fintype ι] [DecidableEq σ] in
lemma freeze (h : RegularRows tag (insert i s) M) (hi : i ∉ s) (v : ι → k) :
    RegularRows tag s (M.updateRow i (C ∘ v)) := by
  refine ⟨h.1.mono (by simp),fun j hj => ?_, fun j hj => ?_⟩
  · rw [updateRow_ne (ne_of_mem_of_not_mem hj hi)]
    exact h.2.1 j (Finset.mem_insert_of_mem hj)
  · by_cases e : j = i
    · exact ⟨v,by rw [e,updateRow_self]⟩
    rw [updateRow_ne e]
    exact h.2.2 j (by simp [e,hj])

def finish (M : Matrix ι ι (MvPolynomial σ k)) (r : ι) (p : ι → k) :=
  (M.updateRow r (C ∘ p)).det

lemma invariant (h : RegularRows tag s M) {x : σ} (hx : ∀ j ∈ s, tag j ≠ x)
    (r : ι) (p : ι → k) :
    expandAt x (finish M r p) = Polynomial.C (finish M r p) := by
  unfold finish
  rw [RingHom.map_det,RingHom.map_det]
  congr 1
  apply Matrix.ext
  intro j l
  change expandAt x ((M.updateRow r (C ∘ p)) j l) = Polynomial.C ((M.updateRow r (C ∘ p)) j l)
  by_cases e : j = r
  · simp [e,expandAt]
  rw [updateRow_ne e]
  by_cases hj : j ∈ s
  · obtain ⟨a,b,u⟩ := h.2.1 j hj
    simp [u, Pi.smul_apply,expandAt,hx j hj]
  · obtain ⟨a,u⟩ := h.2.2 j hj
    simp [u,expandAt]

omit [DecidableEq σ] in
lemma linear_row (ne : r ≠ i) {a b : ι → k} {z : (MvPolynomial σ k)}
    (e : M i = z • (C ∘ a) + (C ∘ b)) (p : ι → k) :
    finish M r p = z * finish (M.updateRow i (C ∘ a)) r p +
                       finish (M.updateRow i (C ∘ b)) r p := by
  have t : (M.updateRow r (C ∘ p)) i = z • (C ∘ a) + (C ∘ b) := by
    rw [updateRow_ne ne.symm,e]
  have u := updateRow_eq_self (M.updateRow r (C ∘ p)) i
  rw [t] at u
  unfold finish
  rw [← u, det_updateRow_add,det_updateRow_smul,updateRow_comm M ne,updateRow_comm M ne]

def completions (M : Matrix ι ι (MvPolynomial σ k)) (r : ι) (P : Option (ι → k)) :=
  Ideal.span (Set.range fun p => finish M r (P.getD p))

omit [DecidableEq σ] in
lemma constants (h : RegularRows tag ∅ M) (r : ι) (P : Option (ι → k)) :
    (completions M r P).IsRadical := by
  choose N hn using fun i => h.2.2 i (by simp)
  let B : Matrix ι ι k := Matrix.of N
  have e : M = B.map C := by
    apply Matrix.ext
    intro i j
    exact congrFun (hn i) j
  by_cases z : ∀ p, finish M r (P.getD p) = 0
  · have bot : completions M r P = ⊥ := by
      apply Ideal.span_eq_bot.mpr
      rintro _ ⟨p,rfl⟩
      exact z p
    rw [bot]
    exact Ideal.isRadical_bot
  push Not at z
  obtain ⟨p,hp⟩ := z
  have d : finish M r (P.getD p) = C (B.updateRow r (P.getD p)).det := by
    rw [finish,e,RingHom.map_det]
    change _ = ((B.updateRow r (P.getD p)).map C).det
    rw [map_updateRow]
  have u : IsUnit (finish M r (P.getD p)) := by
    rw [d] at hp ⊢
    exact (isUnit_iff_ne_zero.mpr (fun t => hp (by rw [t,map_zero]))).map C
  rw [(completions M r P).eq_top_of_isUnit_mem (Ideal.subset_span (Set.mem_range_self p)) u]
  exact le_top

omit [DecidableEq σ] in
lemma specialize (ne : r ≠ i) (a b : ι → k) (p : ι → k) (c : k) :
    finish (M.updateRow i (C ∘ (c • a + b))) r p =
    algebraMap k (MvPolynomial σ k) c * finish (M.updateRow i (C ∘ a)) r p +
    finish (M.updateRow i (C ∘ b)) r p := by
  have e : (M.updateRow i (C ∘ (c • a + b))) i =
      algebraMap k (MvPolynomial σ k) c • (C ∘ a) + (C ∘ b) := by
    rw [updateRow_self]
    funext j
    simp [MvPolynomial.algebraMap_eq]
  rw [linear_row ne e,updateRow_idem,updateRow_idem]

omit [DecidableEq σ] in
lemma border_eq (ne : r ≠ i) (a p : ι → k) :
    finish (M.updateRow i (C ∘ a)) r p = border M r i (C ∘ p) (C ∘ a) := by
  rw [finish,updateRow_comm M ne.symm,border]

lemma split_row (h : RegularRows tag (insert i s) M) (hi : i ∉ s)
    (ne : r ≠ i) {a b : ι → k}
    (e : M i = (X (tag i) : MvPolynomial σ k) • (C ∘ a) + (C ∘ b)) (p : ι → k) :
    expandAt (tag i) (finish M r p) =
    line (finish (M.updateRow i (C ∘ a)) r p) (finish (M.updateRow i (C ∘ b)) r p) := by
  have hx : ∀ j ∈ s, tag j ≠ tag i := fun j hj u =>
    (ne_of_mem_of_not_mem hj hi) (h.1 (Finset.mem_insert_of_mem hj) (Finset.mem_insert_self ..) u)
  rw [linear_row ne e,map_add,map_mul,invariant (freeze h hi a) hx,invariant (freeze h hi b) hx]
  simp [line,expandAt]

theorem rows [Infinite k] [Finite σ] (h : RegularRows tag s M) (hr : r ∉ s)
    (P : Option (ι → k)) : (completions M r P).IsRadical := by
  induction s using Finset.induction_on generalizing M P with
  | empty => exact constants h r P
  | @insert i s hi ih =>
    obtain ⟨ne,hr'⟩ : r ≠ i ∧ r ∉ s := by simpa using hr
    obtain ⟨a,b,e⟩ := h.2.1 i (Finset.mem_insert_self ..)
    let N (v : ι → k) := M.updateRow i (C ∘ v)
    let A (p : ι → k) := finish (N a) r (P.getD p)
    let B (p : ι → k) := finish (N b) r (P.getD p)
    have fibers (c : k) : (atPoint A B (algebraMap k (MvPolynomial σ k) c)).IsRadical := by
      have eq : atPoint A B (algebraMap k (MvPolynomial σ k) c) =
          completions (N (c • a + b)) r P := by
        unfold atPoint completions
        refine congrArg (fun f => Ideal.span (Set.range f)) (funext fun p => ?_)
        exact (specialize ne a b _ c).symm
      rw [eq]
      exact ih (freeze h hi _) hr' P
    unfold completions
    apply descend (tag i)
    have eq : (fun p => expandAt (tag i) (finish M r (P.getD p))) =
        fun p => line (A p) (B p) := funext fun p => split_row h hi ne e _
    rw [eq]
    change (lines A B).IsRadical
    cases P with
    | some v =>
      apply pencil k (J := ⊥) Ideal.isRadical_bot _ _ fibers
      · intro x hx
        rw [Ideal.mem_bot] at hx
        rw [hx,map_zero]
        exact zero_mem _
      · intro p q
        change finish (N a) r v * finish (N b) r v - finish (N a) r v * finish (N b) r v ∈ _
        rw [sub_self]
        exact zero_mem _
    | none =>
      let J := completions (N b) r (some a)
      have hJ : J.IsRadical := ih (freeze h hi _) hr' _
      apply pencil k hJ _ _ fibers
      · intro x hx
        apply carry Polynomial.C (fun p => finish (N b) r ((some a).getD p)) _ _ hx
        intro p
        have van : finish (N a) r a = 0 := by
          have t : N a i = C ∘ a := updateRow_self ..
          simpa only [finish,t] using (det_updateRow_eq_zero (M := N a) ne.symm)
        have l : line (finish (N a) r a) (finish (N b) r a) ∈
            lines (fun p => finish (N a) r p) (fun p => finish (N b) r p) :=
          Ideal.subset_span (Set.mem_range_self a)
        rw [line,van,map_zero,mul_zero,zero_add] at l
        exact l
      · intro p q
        have m : finish (N b) r a ∈ J := Ideal.subset_span (Set.mem_range_self a)
        change finish (N a) r p * finish (N b) r q - finish (N a) r q * finish (N b) r p ∈ J
        simp only [N,border_eq ne] at m ⊢
        rw [exchange M ne]
        exact Ideal.mul_mem_left _ _ m

#print axioms Slope.rows

end Slope
