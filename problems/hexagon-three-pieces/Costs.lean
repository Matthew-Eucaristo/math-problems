import Mathlib.Algebra.Order.Ring.Abs
import Pieces

namespace Hive
open Hexagon

theorem three_spread (A B C q : ℤ) (sum : A+B+C=3*q) :
    2*spread A B C = max (2*|B-C|) (3*|A-q| + |B-C|) := by
  simp only [spread,abs_eq_max_neg]
  omega

theorem cap_error (n y : ℕ) :
    (err n y : ℤ) = |(y : ℤ)*y - 3*(n : ℤ)*n| := by
  have e : ((3*n*n : ℕ) : ℤ) = 3*(n : ℤ)*n := by push_cast; rfl
  have f : ((y*y : ℕ) : ℤ) = (y : ℤ)*y := by push_cast; rfl
  rw [← e,← f,abs_eq_max_neg]
  unfold err
  omega

def targetGap (n y : ℕ) := (3*n-y)*rho (y-n)

theorem gap_formula (n y : ℕ) (u : ℤ) (lo : 0 ≤ u) (hi : u < n)
    (link : (y : ℤ) = 2*n-u) :
    (targetGap n y : ℤ) = ((n : ℤ)+u)*|n-u-4*((((y-n+1)/4 : ℕ) : ℤ))| := by
  unfold targetGap
  rw [Nat.cast_mul]
  have l : ((3*n-y : ℕ) : ℤ) = (n : ℤ)+u := by omega
  have r : (rho (y-n) : ℤ) = |(n : ℤ)-u-4*((((y-n+1)/4 : ℕ) : ℤ))| := by
    unfold rho
    rw [abs_eq_max_neg]
    omega
  rw [l,r]

theorem gap_bound (n y : ℕ) (u w : ℤ) (lo : 0 ≤ u) (hi : u < n)
    (link : (y : ℤ) = 2*n-u) :
    (targetGap n y : ℤ) ≤ |((n : ℤ)+u)*(n-u-4*w)| := by
  rw [gap_formula n y u lo hi link,abs_mul,abs_of_nonneg (by omega : 0 ≤ (n : ℤ)+u)]
  apply mul_le_mul_of_nonneg_left _ (by omega)
  have h := (best_cut (y-n) (by omega)).2.2 w.toNat
  unfold rho at h
  simp only [abs_eq_max_neg]
  omega

variable {a b c : Box} {n y : ℕ}

theorem cost_bridge (h : Tiling n a b c) (hn : 0 < n)
    (ha : a.area = (y : ℤ)*y - (n : ℤ)*n)
    (hb : (targetGap n y : ℤ) ≤ |b.area-c.area|) :
    (tCost n y (err n y) : ℤ) ≤ defect a b c ∧
    ((targetGap n y : ℤ) = |b.area-c.area| →
      (tCost n y (err n y) : ℤ) = defect a b c) := by
  have hs := h.total (by omega)
  have sum : a.area+b.area+c.area = 3*(2*(n : ℤ)*n) := by rw [hs]; ring
  have spreadEq := three_spread a.area b.area c.area _ sum
  have diff : |a.area-2*(n : ℤ)*n| = (err n y : ℤ) := by
    rw [cap_error,ha]
    congr 1
    ring
  rw [diff] at spreadEq
  change ((max (targetGap n y) ((3*err n y + targetGap n y + 1)/2) : ℕ) : ℤ) ≤
    spread a.area b.area c.area ∧ _
  unfold tCost defect
  change _ ∧ ((targetGap n y : ℤ) = _ →
    ((max (targetGap n y) ((3*err n y + targetGap n y + 1)/2) : ℕ) : ℤ) = _)
  omega

theorem parallel_bridge (h : Tiling n a b c) (hn : 0 < n)
    (z : ℕ) (ha : a.area = (y : ℤ)*y - (n : ℤ)*n)
    (hc : c.area = (z : ℤ)*z - (n : ℤ)*n)
    (hy : y*y < 3*n*n) (hz : 3*n*n < z*z) :
    (chords (err n y) (err n z) : ℤ) = defect a b c := by
  have hs := h.total (by omega)
  have fy : (y : ℤ)*y < 3*(n : ℤ)*n := by exact_mod_cast hy
  have fz : 3*(n : ℤ)*n < (z : ℤ)*z := by exact_mod_cast hz
  have ay : a.area = 2*(n : ℤ)*n - (err n y : ℤ) := by
    rw [cap_error,ha,abs_of_neg (sub_neg.mpr fy)]
    ring
  have cz : c.area = 2*(n : ℤ)*n + (err n z : ℤ) := by
    rw [cap_error,hc,abs_of_pos (sub_pos.mpr fz)]
    ring
  have eq : 6*(n : ℤ)*n = 3*(2*(n : ℤ)*n) := by ring
  rw [eq] at hs
  unfold chords defect spread
  omega

theorem caps_bound (h : Bad n a b c) {z : ℕ} (lt : y < z)
    (ha : a.area = (y : ℤ)*y - (n : ℤ)*n) (hc : c.area = (z : ℤ)*z - (n : ℤ)*n) : False := by
  have near (a b c : Box) (t : ℕ) (bad : Bad n a b c)
      (harea : a.area = (t : ℤ)*t - (n : ℤ)*n) :
      3*err n t ≤ 2*(defect a b c).toNat := by
    have d : |a.area-2*(n : ℤ)*n| = (err n t : ℤ) := by
      rw [cap_error,harea]
      congr 1
      ring
    have e := bad.near
    rw [d] at e
    omega
  apply h.noBound
  apply Bound.parallel y z lt
  · exact near _ _ _ _ h ha
  · have eq : defect a b c = defect c a b := by unfold defect spread; omega
    rw [eq]
    exact near _ _ _ _ h.cycle.cycle hc
  · intro hy hz
    have := parallel_bridge h.toTiling (by have := h.hn; omega) z ha hc hy hz
    omega
end Hive
