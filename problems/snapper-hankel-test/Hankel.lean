import Mathlib.LinearAlgebra.Vandermonde
import Mathlib.LinearAlgebra.Matrix.PosDef
import Mathlib.Algebra.Order.Star.Real
import Mathlib.Algebra.Polynomial.Degree.Operations
import Mathlib.Algebra.Polynomial.Eval.Degree
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

noncomputable section
namespace Magic
open Matrix Polynomial Finset
open scoped Matrix

def transform (p : ℝ[X]) : ℝ[X] :=
  ∑ i ∈ range (p.natDegree + 1), C (p.coeff i) * X ^ i * (1 - X) ^ (p.natDegree - i)

def Positive (p : ℝ[X]) : Prop := ∀ i : ℕ, 0 ≤ (transform p).coeff i

theorem bound (p : ℝ[X]) : (transform p).natDegree ≤ p.natDegree := by
  apply natDegree_sum_le_of_forall_le
  intro i hi
  have h : (1 - X : ℝ[X]).natDegree ≤ 1 :=
    (natDegree_sub_le _ _).trans (by simp)
  refine natDegree_mul_le.trans ((Nat.add_le_add natDegree_mul_le
    (natDegree_pow_le_of_le _ h)).trans ?_)
  have := mem_range.mp hi
  simp
  omega

theorem evaluation (p : ℝ[X]) (z : ℝ) (hz : z ≠ 1) :
    (transform p).eval z = (1 - z) ^ p.natDegree * p.eval (z / (1 - z)) := by
  rw [transform, eval_finsetSum, eval_eq_sum_range, Finset.mul_sum]
  refine Finset.sum_congr rfl ?_
  intro i hi
  simp only [eval_mul, eval_pow, eval_C, eval_X, eval_sub, eval_one, div_pow]
  have H : p.natDegree = p.natDegree - i + i := (Nat.sub_add_cancel
    (Nat.le_of_lt_succ (mem_range.mp hi))).symm
  conv_rhs => lhs; rw [H, pow_add]
  have h : 1 - z ≠ 0 := sub_ne_zero.mpr hz.symm
  field_simp

def point {n : ℕ} (i : Fin n) : ℝ := (2 : ℝ)⁻¹ ^ (i.val + 1)

theorem distinct {n : ℕ} : Function.Injective (point (n := n)) := by
  intro i j hij
  unfold point at hij
  rw [inv_pow, inv_pow, _root_.inv_inj] at hij
  exact Fin.ext (Nat.add_right_cancel (Nat.pow_right_injective (by norm_num : 2 ≤ 2)
    (by exact_mod_cast hij)))

def sample (p : ℝ[X]) (m : ℕ) : ℝ :=
  let z := (2 : ℝ)⁻¹ ^ (m + 2)
  (1 - z) ^ p.natDegree * p.eval (z / (1 - z))

def hankel (p : ℝ[X]) : Matrix (Fin (p.natDegree + 1)) (Fin (p.natDegree + 1)) ℝ :=
  Matrix.of fun i j => sample p (i.val + j.val)

def weights (p : ℝ[X]) (i : Fin (p.natDegree + 1)) : ℝ := (transform p).coeff i

theorem factor (p : ℝ[X]) :
    hankel p = vandermonde point * diagonal (weights p) * (vandermonde point)ᴴ := by
  ext i j
  have hz : (2 : ℝ)⁻¹ ^ (i.val + j.val + 2) ≠ 1 :=
    ne_of_lt (pow_lt_one₀ (by norm_num) (by norm_num) (by omega))
  have h : (2 : ℝ)⁻¹ ^ (i.val + j.val + 2) = point i * point j := by
    unfold point
    rw [← pow_add]
    congr 1
    omega
  rw [hankel, of_apply, sample]
  rw [← evaluation p _ hz, h, eval_eq_sum_range' (Nat.lt_succ_of_le (bound p)),
    ← Fin.sum_univ_eq_sum_range, Matrix.mul_apply]
  refine Finset.sum_congr rfl ?_
  intro k _
  rw [Matrix.mul_diagonal, conjTranspose_apply, star_trivial, vandermonde_apply,
    vandermonde_apply, mul_pow]
  unfold weights
  ring

theorem criterion (p : ℝ[X]) : Positive p ↔ (hankel p).PosSemidef := by
  rw [factor]
  let V := vandermonde (point (n := p.natDegree + 1))
  constructor
  · intro hp
    exact ((posSemidef_diagonal_iff (d := weights p)).mpr fun i => hp i.val
      ).mul_mul_conjTranspose_same V
  · intro hp
    have hV : IsUnit V.det := isUnit_iff_ne_zero.mpr
      (det_vandermonde_ne_zero_iff.mpr distinct)
    change (V * diagonal (weights p) * Vᴴ).PosSemidef at hp
    have h := hp.mul_mul_conjTranspose_same V⁻¹
    rw [← Matrix.mul_assoc, ← Matrix.mul_assoc, Matrix.nonsing_inv_mul V hV, Matrix.one_mul,
      Matrix.mul_assoc, ← conjTranspose_mul, Matrix.nonsing_inv_mul V hV,
      conjTranspose_one, Matrix.mul_one, posSemidef_diagonal_iff] at h
    intro i
    by_cases hi : i < p.natDegree + 1
    · exact h ⟨i, hi⟩
    · rw [coeff_eq_zero_of_natDegree_lt (lt_of_le_of_lt (bound p) (by omega))]

variable {F : Type} [Fintype F] [DecidableEq F]

def tuples (rank : Finset F → ℕ) : Finset ((i : F) → Fin (rank {i} + 1)) :=
  univ.filter fun k => ∀ J : Finset F, J.Nonempty → (∀ i ∈ J, 0 < (k i).val) →
    (∑ i ∈ J, (k i).val) < rank J

def snapper (rank : Finset F → ℕ) (weight : F → ℤ) : ℝ[X] :=
  ∑ k ∈ tuples rank, ∏ i : F, C (Nat.factorial (k i).val : ℝ)⁻¹ *
    ∏ j ∈ range (k i).val, (C (weight i : ℝ) * X + C (j : ℝ))

def flatValue (rank : Finset F → ℕ) (weight : F → ℤ) (q : ℝ) : ℝ :=
  ∑ k ∈ tuples rank, ∏ i : F, (Nat.factorial (k i).val : ℝ)⁻¹ *
    ∏ j ∈ range (k i).val, ((weight i : ℝ) * q + j)

def flatMatrix (rank : Finset F → ℕ) (weight : F → ℤ) (d : ℕ) :
    Matrix (Fin (d + 1)) (Fin (d + 1)) ℝ :=
  Matrix.of fun i j =>
    let z := (2 : ℝ)⁻¹ ^ (i.val + j.val + 2)
    (1 - z) ^ d * flatValue rank weight (z / (1 - z))

theorem snapper_iff (rank : Finset F → ℕ) (weight : F → ℤ) :
    Positive (snapper rank weight) ↔
    (flatMatrix rank weight (snapper rank weight).natDegree).PosSemidef := by
  rw [criterion]
  suffices hankel (snapper rank weight) =
      flatMatrix rank weight (snapper rank weight).natDegree by rw [this]
  ext i j
  simp only [hankel, flatMatrix, sample, flatValue, snapper, eval_finsetSum,
    eval_prod, eval_mul, eval_C, eval_add, eval_X]

#print axioms criterion
#print axioms snapper_iff

end Magic
