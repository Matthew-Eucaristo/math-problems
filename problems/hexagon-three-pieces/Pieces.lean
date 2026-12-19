import Partition

namespace Hive
open Finset

def cap (n u : ℤ) : Box := ⟨u,n,-n,n-u,-n,n-u⟩
def beam (n u v : ℤ) : Box := ⟨-v,u,-n,n,-n,n⟩
def left (n u w : ℤ) : Box := ⟨-n,u,w,n,-n,n-w⟩
def right (n u w : ℤ) : Box := ⟨-n,u,-n,w,-u-w,n⟩

variable {n u v w : ℤ} {t : Cell}

theorem cap_good (lo : 0 ≤ u) (hi : u < n) : Good n (cap n u) := by
  simp only [Good,cap,Box.tight,Box.inside]
  omega

theorem cap_has (unit : Unit t) (e : (hex n).has t) :
    (cap n u).has t ↔ u ≤ t.x := by
  simp only [cap,hex,Unit,Box.has] at *
  omega

theorem cap_neg_has (unit : Unit t) (e : (hex n).has t) :
    (cap n v).negate.has t ↔ t.x < -v := by
  simp only [cap,hex,Unit,Box.has,Box.negate] at *
  omega

theorem cap_area (lo : 0 ≤ u) (hi : u < n) :
    (cap n u).area = (2*n-u)*(2*n-u)-n*n := by
  rw [area_formula _ (cap_good lo hi).1]
  simp only [Box.lower,Box.upper,Box.dx,Box.dy,Box.dz,cap]
  ring

theorem tee_good (p : 0 < u) (q : 0 ≤ w) (r : u+w < n) :
    Good n (left n u w) ∧ Good n (right n u w) := by
  simp only [Good,left,right,Box.tight,Box.inside]
  omega

theorem left_has (unit : Unit t) (e : (hex n).has t) :
    (left n u w).has t ↔ t.x < u ∧ w ≤ t.y := by
  simp only [left,hex,Unit,Box.has] at *
  omega

theorem right_has (unit : Unit t) (e : (hex n).has t) :
    (right n u w).has t ↔ t.x < u ∧ t.y < w := by
  simp only [right,hex,Unit,Box.has] at *
  omega

theorem tee_gap (p : 0 < u) (q : 0 ≤ w) (r : u+w < n) :
    (left n u w).area - (right n u w).area = (n+u)*(n-u-4*w) := by
  obtain ⟨h,k⟩ := tee_good p q r
  rw [area_formula _ h.1,area_formula _ k.1]
  simp only [Box.lower,Box.upper,Box.dx,Box.dy,Box.dz,left,right]
  ring

theorem tee_tiling (p : 0 < u) (q : 0 ≤ w) (r : u+w < n) :
    Tiling n (cap n u) (left n u w) (right n u w) where
  ha := cap_good p.le (by omega)
  hb := (tee_good p q r).1
  hc := (tee_good p q r).2
  ab := by rw [apart]; intro t _; simp only [Box.has,cap,left]; omega
  bc := by rw [apart]; intro t _; simp only [Box.has,left,right]; omega
  ca := by rw [apart]; intro t _; simp only [Box.has,right,cap]; omega
  cover t ut ht := by rw [cap_has ut ht,left_has ut ht,right_has ut ht]; omega

theorem tee_allowed (p : 0 < u) (q : 0 ≤ w) (r : u+w < n) :
    Admissible n (cap n u) (left n u w) (right n u w) where
  toTiling := tee_tiling p q r
  nab := by
    rw [congruence]
    simp only [Box.sig,Box.short,Box.long,Box.dx,Box.dy,Box.dz,Box.lower,Box.upper,
      cap,left,Prod.mk.injEq]
    omega
  nbc := by
    rw [congruence]
    simp only [Box.sig,Box.short,Box.long,Box.dx,Box.dy,Box.dz,Box.lower,Box.upper,
      left,right,Prod.mk.injEq]
    omega
  nca := by
    rw [congruence]
    simp only [Box.sig,Box.short,Box.long,Box.dx,Box.dy,Box.dz,Box.lower,Box.upper,
      right,cap,Prod.mk.injEq]
    omega

theorem parallel_allowed (p : 0 < u) (q : u < n) (r : 0 < v) (s : v < n) (ne : u ≠ v) :
    Admissible n (cap n u) (beam n u v) (cap n v).negate where
  ha := cap_good p.le q
  hb := by simp only [Good,beam,Box.tight,Box.inside]; omega
  hc := motion_negate.good _ _ (cap_good r.le s)
  ab := by rw [apart]; intro t _; simp only [Box.has,cap,beam]; omega
  bc := by rw [apart]; intro t _; simp only [Box.has,beam,Box.negate,cap]; omega
  ca := by rw [apart]; intro t _; simp only [Box.has,Box.negate,cap]; omega
  cover t ut ht := by
    rw [cap_has ut ht,cap_neg_has ut ht]
    simp only [Box.has,hex,beam] at ht ⊢
    omega
  nab := by
    rw [congruence]
    intro h
    have := congrArg (fun z => z.2.1) h
    simp only [Box.sig,Box.long,Box.dx,Box.dy,Box.dz,cap,beam] at this
    omega
  nbc := by
    rw [congruence,sig_negate]
    intro h
    have := congrArg (fun z => z.2.1) h
    simp only [Box.sig,Box.long,Box.dx,Box.dy,Box.dz,cap,beam] at this
    omega
  nca := by
    rw [congruence,sig_negate]
    intro h
    have := congrArg (fun z => z.1) h
    simp only [Box.sig,Box.short,Box.dx,Box.dy,Box.dz,cap] at this
    omega

#print axioms tee_allowed
#print axioms parallel_allowed
end Hive
