import Rows
import Mathlib.LinearAlgebra.Matrix.SchurComplement

noncomputable section
open Matrix MvPolynomial Finset
namespace Slope

abbrev Edge (m : ℕ) := Fin m ⊕ Fin (m+1)
abbrev Slot (m : ℕ) := Fin (m+1) ⊕ Fin (m+1)

variable {m : ℕ} {k : Type} [Field k]

def treeMatrix (c : Matrix (Fin m) (Fin (m+1)) k) :
    Matrix (Fin m) (Fin (m+1)) (MvPolynomial (Edge m) k) :=
  Matrix.of fun i j => C (c i j) * (X (.inr j) - X (.inl i))

def flexibilityIdeal (c : Matrix (Fin m) (Fin (m+1)) k) :=
  Ideal.span (Set.range fun j : Fin (m+1) => ((treeMatrix c).submatrix id j.succAbove).det)

def varAt : Slot m → Edge m :=
  Sum.elim (Fin.cases (.inr 0) fun i => .inl i) Sum.inr

def free (m : ℕ) : Slot m := .inl 0

def active (m : ℕ) : Finset (Slot m) := univ.erase (free m)

theorem distinct : Set.InjOn (varAt (m := m)) ↑(active m) := by
  intro i hi j hj e
  simp [active,free] at hi hj
  cases i with
  | inl i =>
    cases i using Fin.cases with
    | zero => exact (hi rfl).elim
    | succ i =>
      cases j with
      | inl j =>
        cases j using Fin.cases with
        | zero => exact (hj rfl).elim
        | succ j => simp [varAt] at e; rw [e]
      | inr j => simp [varAt] at e
  | inr i =>
    cases j with
    | inl j =>
      cases j using Fin.cases with
      | zero => exact (hj rfl).elim
      | succ j => simp [varAt] at e
    | inr j => simp [varAt] at e; rw [e]

variable (c : Matrix (Fin m) (Fin (m+1)) k)

def negRows : Matrix (Fin (m+1)) (Fin (m+1)) k :=
  Matrix.of (Fin.cases 0 fun i => -c i)

def left : Matrix (Fin (m+1)) (Fin (m+1)) (MvPolynomial (Edge m) k) :=
  Matrix.of fun i j => X (varAt (.inl i)) * C (negRows c i j)

def liftMatrix : Matrix (Slot m) (Slot m) (MvPolynomial (Edge m) k) :=
  fromBlocks (left c) ((negRows c).map C) (diagonal fun j => X (.inr j)) 1

lemma regular : RegularRows varAt (active m) (liftMatrix c) := by
  refine ⟨distinct, fun i _ => ?_, fun i hi => ?_⟩
  · cases i with
    | inl i =>
      refine ⟨Sum.elim (negRows c i) 0,Sum.elim 0 (negRows c i),?_⟩
      funext j
      cases j <;> simp [liftMatrix,left]
    | inr i =>
      refine ⟨Sum.elim (Pi.single i 1) 0,Sum.elim 0 (Pi.single i 1),?_⟩
      funext j
      cases j with
      | inl j =>
        by_cases e : i = j
        · subst j
          simp [liftMatrix,varAt]
        · simp [liftMatrix,e]
      | inr j =>
        by_cases e : i = j
        · subst j
          simp [liftMatrix]
        · simp [liftMatrix,e]
  · simp [active] at hi
    subst i
    refine ⟨0,?_⟩
    funext j
    cases j <;> simp [free,liftMatrix,left,negRows]

def reduced (p : Slot m → k) : Matrix (Fin (m+1)) (Fin (m+1)) (MvPolynomial (Edge m) k) :=
  (left c).updateRow 0 (fun j => C (p (.inl j))) -
    ((negRows c).map C).updateRow 0 (fun j => C (p (.inr j))) * diagonal (fun j => X (.inr j))

lemma reduce (p : Slot m → k) :
    finish (liftMatrix c) (free m) p = (reduced c p).det := by
  rw [finish,reduced,← det_fromBlocks_one₂₂]
  congr 1
  apply Matrix.ext
  intro i j
  cases i <;> cases j <;> simp [liftMatrix,free,updateRow_apply]

lemma reduced_zero (p : Slot m → k) (j : Fin (m+1)) :
    reduced c p 0 j = C (p (.inl j)) - C (p (.inr j)) * X (.inr j) := by
  simp [reduced,mul_diagonal]

lemma reduced_minor (p : Slot m → k) (j : Fin (m+1)) :
    (reduced c p).submatrix Fin.succ j.succAbove = (treeMatrix c).submatrix id j.succAbove := by
  apply Matrix.ext
  intro i l
  simp [reduced,mul_diagonal,left,varAt,negRows,treeMatrix]
  ring

theorem cofactor (p : Slot m → k) :
    finish (liftMatrix c) (free m) p =
      ∑ j : Fin (m+1), (-1 : MvPolynomial (Edge m) k) ^ j.val *
        (C (p (.inl j)) - C (p (.inr j)) * X (.inr j)) *
        ((treeMatrix c).submatrix id j.succAbove).det := by
  rw [reduce,det_succ_row_zero]
  simp only [reduced_zero,reduced_minor]

theorem presentation : completions (liftMatrix c) (free m) none = flexibilityIdeal c := by
  apply le_antisymm
  · apply Ideal.span_le.mpr
    rintro _ ⟨p,rfl⟩
    change finish (liftMatrix c) (free m) p ∈ flexibilityIdeal c
    rw [cofactor]
    exact sum_mem fun j _ => Ideal.mul_mem_left _ _ (Ideal.subset_span (Set.mem_range_self j))
  · apply Ideal.span_le.mpr
    rintro _ ⟨j,rfl⟩
    let p : Slot m → k := Sum.elim (Pi.single j 1) 0
    have mem : finish (liftMatrix c) (free m) p ∈ completions (liftMatrix c) (free m) none :=
      Ideal.subset_span (Set.mem_range_self p)
    rw [cofactor,sum_eq_single j] at mem
    · apply (Ideal.unit_mul_mem_iff_mem _ (IsUnit.pow j.val
        (isUnit_neg_one : IsUnit (-1 : MvPolynomial (Edge m) k)))).mp
      simpa [p] using mem
    · intro u _ hu
      simp [p,hu]
    · simp

theorem question_4_10 [Infinite k] : (flexibilityIdeal c).IsRadical := by
  rw [← presentation]
  exact rows (regular c) (by simp [active]) none

#print axioms Slope.cofactor
#print axioms Slope.presentation
#print axioms Slope.question_4_10

end Slope
