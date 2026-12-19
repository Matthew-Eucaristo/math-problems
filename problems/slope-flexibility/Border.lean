import Mathlib.LinearAlgebra.Matrix.Adjugate
import Mathlib.Tactic.Ring

noncomputable section
open Matrix Finset
namespace Slope

variable {R ι : Type} [CommRing R] [Fintype ι] [DecidableEq ι]

def border (M : Matrix ι ι R) (r i : ι) (p a : ι → R) :=
  ((M.updateRow r p).updateRow i a).det

theorem exchange (M : Matrix ι ι R) {r i : ι} (ne : r ≠ i)
    (p q a b : ι → R) :
    border M r i p a * border M r i q b - border M r i q a * border M r i p b =
    border M r i p q * border M r i a b := by
  let N := (M.updateRow r p).updateRow i a
  let B := (M.updateRow r p).updateRow i b
  let c := Nᵀ.cramer q
  have cr : c r = border M r i q a := by
    rw [show c r = _ from cramer_transpose_apply N q r]
    simp only [N,updateRow_comm _ ne.symm,updateRow_idem,border]
  have ci : c i = border M r i p q := by
    rw [show c i = _ from cramer_transpose_apply N q i]
    simp only [N,updateRow_idem,border]
  have combined : N.det • q + c i • b = (∑ j, c j • B j) + c i • a := by
    have e := mulVec_cramer Nᵀ q
    rw [det_transpose,mulVec_transpose,vecMul_eq_sum] at e
    rw [← e]
    change (∑ j, c j • N j) + c i • b = _
    rw [← add_sum_erase _ _ (mem_univ i), ← add_sum_erase _ (fun j => c j • B j) (mem_univ i)]
    have eq : ∑ j ∈ univ.erase i, c j • N j = ∑ j ∈ univ.erase i, c j • B j := by
      refine sum_congr rfl fun j hj => ?_
      rw [show N j = B j by simp [N,B, (mem_erase.mp hj).1]]
    rw [eq,show N i = a from updateRow_self ..,show B i = b from updateRow_self ..]
    ac_rfl
  have eval (x : ι → R) : (B.updateRow r x).det = border M r i x b := by
    unfold B border
    rw [updateRow_comm _ ne.symm,updateRow_idem]
  have zero : (B.updateRow r b).det = 0 := by
    have h : B i = b := updateRow_self ..
    simpa only [h] using (det_updateRow_eq_zero (M:=B) ne.symm)
  have d := congrArg (fun u => (B.updateRow r u).det) combined
  change (B.updateRow r (N.det • q + c i • b)).det = (B.updateRow r ((∑ j, c j • B j) + c i • a)).det at d
  rw [det_updateRow_add,det_updateRow_smul,det_updateRow_smul,zero,mul_zero,add_zero,
    det_updateRow_add,det_updateRow_sum,smul_eq_mul,det_updateRow_smul,eval q,eval a,cr,ci] at d
  exact sub_eq_iff_eq_add.mpr (d.trans (add_comm _ _))

#print axioms Slope.exchange

end Slope
