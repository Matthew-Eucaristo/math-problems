import Mathlib.RingTheory.Ideal.MinimalPrime.Noetherian
import Mathlib.Data.Set.Finite.Lattice
import Mathlib.RingTheory.Localization.FractionRing
import Mathlib.RingTheory.Polynomial.Basic
import Mathlib.RingTheory.Polynomial.Ideal
import Mathlib.RingTheory.Ideal.Quotient.Operations
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

noncomputable section
namespace Slope
open Polynomial

variable {k R ι : Type} [Field k] [CommRing R] [Algebra k R]

def line (a b : R) : R[X] := X * C a + C b

def lines (a b : ι → R) := Ideal.span (Set.range fun i => line (a i) (b i))

lemma carry {S : Type} [CommRing S] (φ : R →+* S) (g : ι → R) (I : Ideal S)
    (hg : ∀ i, φ (g i) ∈ I) {p : R} (hp : p ∈ Ideal.span (Set.range g)) :
    φ p ∈ I := by
  have h : Ideal.span (Set.range g) ≤ Ideal.comap φ I := by
    apply Ideal.span_le.mpr
    rintro _ ⟨i,rfl⟩
    exact hg i
  exact h hp

lemma radCarry {S : Type} [CommRing S] (φ : R →+* S) (g : ι → R) (I : Ideal S)
    (hg : ∀ i, φ (g i) ∈ I) {p : R} (hp : p ∈ (Ideal.span (Set.range g)).radical) :
    φ p ∈ I.radical := by
  obtain ⟨m,e⟩ := hp
  exact ⟨m, by rw [← map_pow]; exact carry φ g I hg e⟩

lemma omit_scalar (k : Type) [Field k] [Algebra k R] [Infinite k] [IsNoetherianRing R]
    (I : Ideal R[X]) :
    ∃ c : k, ∀ q : R[X], (X-C (algebraMap k R c))*q ∈ I.radical → q ∈ I.radical := by
  let bad (P : Ideal R[X]) := {t : k | X-C (algebraMap k R t) ∈ P}
  have fin : (⋃ P ∈ I.minimalPrimes, bad P).Finite := by
    refine (I.finite_minimalPrimes_of_isNoetherianRing).biUnion fun P hP => ?_
    have hp : P.IsPrime := hP.1.1
    apply Set.Subsingleton.finite
    intro x hx y hy
    by_contra h
    have a := P.sub_mem hy hx
    have b : C (algebraMap k R (x-y)) ∈ P := by
      rw [map_sub,map_sub]
      simpa only [sub_sub_sub_cancel_left] using a
    exact hp.ne_top (P.eq_top_of_isUnit_mem b
      (((isUnit_iff_ne_zero.mpr (sub_ne_zero.mpr h)).map (algebraMap k R)).map C))
  obtain ⟨c,hc⟩ := fin.exists_notMem
  refine ⟨c, fun q h => ?_⟩
  rw [← Ideal.sInf_minimalPrimes,Ideal.mem_sInf] at h ⊢
  intro P hp
  have p : P.IsPrime := hp.1.1
  exact (p.mem_or_mem (h hp)).resolve_left fun u => hc (Set.mem_iUnion₂.mpr ⟨P,hp,u⟩)

lemma constant_case {a b : ι → R} {J : Ideal R} (rad : J.IsRadical)
    (inside : ∀ r ∈ J, C r ∈ lines a b)
    (cross : ∀ i j, a i*b j - a j*b i ∈ J) {u : R}
    (hu : u ∈ Ideal.span (Set.range a)) (hq : C u ∈ (lines a b).radical) :
    C u ∈ lines a b := by
  apply inside
  apply rad
  rw [Ideal.radical_eq_sInf,Ideal.mem_sInf]
  rintro P ⟨jp,hp⟩
  by_cases all : ∀ i, a i ∈ P
  · exact (show Ideal.span (Set.range a) ≤ P from Ideal.span_le.mpr
      (by rintro _ ⟨j,rfl⟩; exact all j)) hu
  push Not at all
  obtain ⟨i,hi⟩ := all
  let : P.IsPrime := hp
  let L := FractionRing (R ⧸ P)
  let f : R →+* L := (algebraMap (R ⧸ P) L).comp (Ideal.Quotient.mk P)
  have kill (v : R) : f v = 0 ↔ v ∈ P := by
    refine Iff.trans ?_ Ideal.Quotient.eq_zero_iff_mem
    exact ⟨fun e => IsFractionRing.injective (R ⧸ P) L (by rw [map_zero]; exact e),
      fun e => by simp [f,e]⟩
  have nz : f (a i) ≠ 0 := mt (kill _).mp hi
  let φ := eval₂RingHom f (-f (b i)/f (a i))
  have annihilate (j : ι) : φ (line (a j) (b j)) ∈ (⊥ : Ideal L) := by
    have e := (kill _).mpr (jp (cross i j))
    rw [map_sub,map_mul,map_mul,sub_eq_zero] at e
    rw [Ideal.mem_bot]
    change eval₂ f _ (line _ _) = _
    rw [line, eval₂_add,eval₂_mul,eval₂_X,eval₂_C,eval₂_C]
    apply mul_left_cancel₀ nz
    rw [mul_add, ← mul_assoc, mul_div_cancel₀ _ nz, e]
    ring
  have h := Ideal.isRadical_bot
    (radCarry φ (fun j => line (a j) (b j)) ⊥ annihilate hq)
  apply (kill _).mp
  rw [Ideal.mem_bot] at h
  change eval₂ f _ (C u) = 0 at h
  rwa [eval₂_C] at h

def atPoint (a b : ι → R) (z : R) :=
  Ideal.span (Set.range fun j => z * a j + b j)

lemma linear_lift {a b : ι → R} (z : R) {x : R} (hx : x ∈ atPoint a b z) :
    ∃ p ∈ lines a b, eval z p = x ∧ p.natDegree ≤ 1 ∧ p.coeff 1 ∈ Ideal.span (Set.range a) := by
  induction hx using Submodule.span_induction with
  | mem x h =>
    obtain ⟨i,rfl⟩ := h
    refine ⟨line (a i) (b i),Ideal.subset_span (Set.mem_range_self i),?_,?_,?_⟩
    · rw [line, eval_add, eval_mul, eval_X, eval_C, eval_C]
    · apply (natDegree_add_le _ _).trans
      exact max_le ((natDegree_mul_C_le _ _).trans natDegree_X_le) (by simp)
    · rw [line,coeff_add,coeff_X_mul]
      simpa using (show a i ∈ Ideal.span (Set.range a) from Ideal.subset_span (Set.mem_range_self i))
  | zero => exact ⟨0,zero_mem _,by simp,by simp,by simp⟩
  | add x y _ _ hx hy =>
    obtain ⟨p,hp,rfl,np,cp⟩ := hx
    obtain ⟨q,hq,rfl,nq,cq⟩ := hy
    exact ⟨p+q,add_mem hp hq,eval_add,(natDegree_add_le _ _).trans (max_le np nq),
      by rw [coeff_add]; exact add_mem cp cq⟩
  | smul c x _ hx =>
    obtain ⟨p,hp,rfl,np,cp⟩ := hx
    exact ⟨C c *p, Ideal.mul_mem_left _ _ hp, by simp, (natDegree_C_mul_le _ _).trans np,
      by rw [coeff_C_mul]; exact Ideal.mul_mem_left _ _ cp⟩

theorem pencil (k : Type) [Field k] [Algebra k R] [Infinite k]
    [IsDomain R] [IsNoetherianRing R] {a b : ι → R} {J : Ideal R}
    (rad : J.IsRadical) (inside : ∀ r ∈ J, C r ∈ lines a b)
    (cross : ∀ i j, a i*b j - a j*b i ∈ J)
    (fibers : ∀ c : k, (atPoint a b (algebraMap k R c)).IsRadical) :
    (lines a b).IsRadical := by
  obtain ⟨c,hc⟩ := omit_scalar k (lines a b)
  let z := algebraMap k R c
  intro p hp
  induction hdeg : p.natDegree using Nat.strong_induction_on generalizing p with
  | h m ih =>
    have val : eval z p ∈ atPoint a b z := by
      apply fibers c
      apply radCarry (evalRingHom z) (fun i => line (a i) (b i)) _ _ hp
      intro i
      simp only [coe_evalRingHom, line, eval_add, eval_mul, eval_X, eval_C]
      exact Ideal.subset_span (Set.mem_range_self i)
    obtain ⟨l,hl,ev,nd,co⟩ := linear_lift z val
    obtain ⟨q,eq⟩ := dvd_iff_isRoot.mpr
      (show IsRoot (p-l) z by rw [IsRoot,eval_sub,ev,sub_self])
    have hq : q ∈ (lines a b).radical := hc _ (by rw [← eq]; exact sub_mem hp (Ideal.le_radical hl))
    have goal : q ∈ lines a b := by
      by_cases zero : q = 0
      · exact zero.symm ▸ zero_mem _
      have d := natDegree_sub_le p l
      rw [eq, natDegree_mul (X_sub_C_ne_zero _) zero, natDegree_X_sub_C] at d
      by_cases h : m = 0
      · have deg : q.natDegree = 0 := by omega
        have e := congrArg (fun u : R[X] => u.coeff 1) eq
        rw [eq_C_of_natDegree_eq_zero (hdeg.trans h),eq_C_of_natDegree_eq_zero deg] at e
        simp only [sub_mul,coeff_sub,coeff_C,one_ne_zero,↓reduceIte,coeff_X_mul,
          coeff_C_mul, mul_zero, sub_zero] at e
        rw [eq_C_of_natDegree_eq_zero deg] at hq ⊢
        apply constant_case rad inside cross _ hq
        rw [← e]
        exact sub_mem (zero_mem _) co
      · exact ih q.natDegree (by omega) hq rfl
    have sub : p-l ∈ lines a b := eq.symm ▸ Ideal.mul_mem_left _ _ goal
    simpa using add_mem sub hl

#print axioms Slope.pencil

end Slope
