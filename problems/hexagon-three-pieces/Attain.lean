import Costs

namespace Hive
open Hexagon Finset

def CapX (n : ℤ) (a : Box) (u : ℤ) :=
  ∀ t, Unit t → (hex n).has t → (a.has t ↔ u ≤ t.x)

def CrossCut (n : ℤ) (a b c : Box) (u w : ℤ) :=
  CapX n a u ∧
  (∀ t, Unit t → (hex n).has t → (b.has t ↔ t.x < u ∧ w ≤ t.y)) ∧
  (∀ t, Unit t → (hex n).has t → (c.has t ↔ t.x < u ∧ t.y < w))

variable {n y z : ℕ} {u w : ℤ} {a b c : Box}

theorem cross_exists (p : 0 < u) (q : 0 ≤ w) (r : u+w < (n : ℤ)) :
    Admissible n (cap n u) (left n u w) (right n u w) ∧
    CrossCut n (cap n u) (left n u w) (right n u w) u w := by
  exact ⟨tee_allowed p q r,fun _ t e => cap_has t e,fun _ t e => left_has t e,
    fun _ t e => right_has t e⟩

theorem cross_bound (p : 0 < u) (q : u < (n : ℤ)) (r : u+w < (n : ℤ))
    (link : (y : ℤ) = 2*n-u) (h : Tiling n a b c) (cut : CrossCut n a b c u w) :
    (tCost n y (err n y) : ℤ) ≤ defect a b c := by
  have ha : a = cap n u := identify h.ha (cap_good p.le q)
    fun t ut ht => (cut.1 t ut ht).trans (cap_has ut ht).symm
  have area : a.area = (y : ℤ)*y - (n : ℤ)*n := by rw [ha,cap_area p.le q,link]
  apply (cost_bridge h (by omega) area _).1
  by_cases hw : 0 ≤ w
  · obtain ⟨l,m⟩ := tee_good p hw r
    have hb : b = left n u w := identify h.hb l
      fun t ut ht => (cut.2.1 t ut ht).trans (left_has ut ht).symm
    have hc : c = right n u w := identify h.hc m
      fun t ut ht => (cut.2.2 t ut ht).trans (right_has ut ht).symm
    rw [hb,hc,tee_gap p hw r]
    exact gap_bound n y u w p.le q link
  · have le : (left n u 0).cells ⊆ b.cells := by
      intro t ht
      obtain ⟨ut,hp⟩ := mem_cells.mp ht
      have he := inside_hex (tee_good p (le_refl 0) (by omega : u+0 < (n : ℤ))).1.2 hp
      have hx := (left_has ut he).mp hp
      exact mem_cells.mpr ⟨ut,(cut.2.1 _ ut he).mpr (by omega)⟩
    have le' : (left n u 0).area ≤ b.area := by
      unfold Box.area
      exact_mod_cast card_le_card le
    have total := (tee_tiling p (le_refl 0) (by omega : u+0 < (n : ℤ))).total (by omega)
    have total' := h.total (by omega)
    rw [ha] at total'
    have e := tee_gap p (le_refl 0) (by omega : u+0 < (n : ℤ))
    have g := gap_bound n y u 0 p.le q link
    have sign : 0 ≤ ((n : ℤ)+u)*(n-u-4*(0 : ℤ)) := mul_nonneg (by omega) (by omega)
    rw [abs_of_nonneg sign] at g
    rw [abs_eq_max_neg]
    omega

def Realizes (n d : ℕ) := ∃ a b c, Admissible n a b c ∧ defect a b c = (d : ℤ)

theorem rounded_cut (lo : n < y) (hi : y < 2*n) :
    let u := 2*(n : ℤ)-y
    let w := (((y-n+1)/4 : ℕ) : ℤ)
    Admissible n (cap n u) (left n u w) (right n u w) ∧
    CrossCut n (cap n u) (left n u w) (right n u w) u w ∧
    defect (cap n u) (left n u w) (right n u w) = (tCost n y (err n y) : ℤ) := by
  let u := 2*(n : ℤ)-y
  let w := (((y-n+1)/4 : ℕ) : ℤ)
  have cutpos := (best_cut (y-n) (by omega)).1
  have p : 0 < u := by unfold u; omega
  have q : 0 ≤ w := by unfold w; omega
  have r : u+w < (n : ℤ) := by unfold u w; omega
  have e : (y : ℤ) = 2*n-u := by unfold u; omega
  obtain ⟨ad,cross⟩ := cross_exists p q r
  have area : (cap n u).area = (y : ℤ)*y - (n : ℤ)*n := by
    rw [cap_area p.le (by omega),← e]
  have eq : (targetGap n y : ℤ) = |(left n u w).area-(right n u w).area| := by
    rw [tee_gap p q r,gap_formula n y u p.le (by omega) e,abs_mul,
      abs_of_nonneg (by omega : 0 ≤ (n : ℤ)+u)]
  exact ⟨ad,cross,((cost_bridge ad.toTiling (by omega) area eq.le).2 eq).symm⟩

theorem tee_realizes (lo : n < y) (hi : y < 2*n) : Realizes n (tCost n y (err n y)) :=
  ⟨_,_,_,(rounded_cut lo hi).1,(rounded_cut lo hi).2.2⟩

theorem parallel_realizes (lo : n < y) (yz : y < z) (hi : z < 2*n)
    (hy : y*y < 3*n*n) (hz : 3*n*n < z*z) : Realizes n (chords (err n y) (err n z)) := by
  let u := 2*(n : ℤ)-y
  let v := 2*(n : ℤ)-z
  have hu : 0 < u ∧ u < (n : ℤ) := by unfold u; omega
  have hv : 0 < v ∧ v < (n : ℤ) := by unfold v; omega
  have ad := parallel_allowed hu.1 hu.2 hv.1 hv.2 (by unfold u v; omega)
  refine ⟨_,_,_,ad,?_⟩
  symm
  apply parallel_bridge ad.toTiling (by omega) z _ _ hy hz
  · rw [cap_area hu.1.le hu.2,show 2*(n : ℤ)-u=y by unfold u; omega]
  · rw [motion_negate.size _ (cap_good hv.1.le hv.2).1,cap_area hv.1.le hv.2,
      show 2*(n : ℤ)-v=z by unfold v; omega]

theorem attained (n : ℕ) (hn : 2 ≤ n) : Realizes n (formula n) := by
  let x := Nat.sqrt (3*n*n)
  by_cases h : n < 4
  · rw [formula,if_pos h]
    apply tee_realizes
    · have : n = 2 ∨ n = 3 := by omega
      rcases this with rfl|rfl <;> decide +kernel
    · have : n = 2 ∨ n = 3 := by omega
      rcases this with rfl|rfl <;> decide +kernel
  obtain ⟨hl,hh,hx,hx'⟩ := brackets n (by omega)
  change x*x < _ at hl
  change _ < (x+1)*(x+1) at hh
  change 3*n ≤ 2*x at hx
  change x+1 < 2*n at hx'
  have take (i j : ℕ) (a : Realizes n i) (b : Realizes n j) : Realizes n (min i j) := by
    rcases le_total i j with e|e
    · rwa [min_eq_left e]
    · rwa [min_eq_right e]
  rw [formula,if_neg h]
  exact take _ _ (tee_realizes (by change n < x; omega) (by omega))
    (take _ _ (tee_realizes (by omega) hx') (parallel_realizes (by omega) (by omega) hx' hl hh))

#print axioms cross_bound
#print axioms attained
end Hive
