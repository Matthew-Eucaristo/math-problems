import Center

namespace Hive.Quad
open Axis

variable {n u v t : ℤ} {a b c : Box}

theorem Rest.low (h : Rest n u a b c) (mv : mark n v) (s : Side n u a ⟨Y,false,v⟩) :
    discr n u = 3 ∧ 36 < n ∧ -n < 5*v ∧ v < 0 ∧ (n+u+v)^2 = 4*n*u+1 := by
  have hn := h.pro.five
  have l := pieces (wedge_good (by omega) mv h.pro.central) h.gb.good h.gc.good (by
    intro p w z
    have i := h.all p w z
    have x := apart.mp h.ab p w
    have y := apart.mp h.ca p w
    have d := apart.mp h.bc p w
    rw [wedge_has _ _ w z]
    rw [s p w z] at i x y
    simp only [Cut.test,Axis.coord,Bool.false_eq_true,if_false] at i x y
    grind)
  rw [wedge_area (by omega) mv h.pro.central] at l
  apply Quad.low h.pro h.ga.area mv
  have sum := h.sum
  unfold discr dev at sum
  linarith

theorem lowX (h : Profile n u) (g : Fits n u a) (mv : mark n v) (mt : mark n t)
    (d : discr n u = 3) (hn : 36 < n) (z : v < 0) (eq : (n+u+v)^2 = 4*n*u+1)
    (mem : ∀ p, Unit p → (hex n).has p → (a.has p ↔ v ≤ p.y ∧ p.x < t)) : False := by
  have l : dev n a.area = -1 := by have := g.area; unfold Allowed at this; omega
  unfold dev at l
  have non : t ≤ 0 := by
    by_contra! bad
    have m := zeroMark (n := n) (by omega)
    have e := portion (b := a) (wedge_good (by omega) mv m) (by
      intro p w j
      rw [wedge_has _ _ w j,mem p w j]
      omega)
    rw [wedge_area (by omega) mv m,phi,min_eq_left z.le,neg_zero,min_self] at e
    unfold mark mid at mv
    linarith [mul_nonneg (show 0 ≤ -v by omega) (show 0 ≤ 2*n+v by omega),sq_nonneg n]
  have i := wedge_size h g.good mv mt mem
  rw [phi,min_eq_left z.le,min_eq_right (show 0 ≤ -t by omega)] at i
  apply low_block d hn eq z
  refine ⟨6*n+2*v+4*t,?_⟩
  linarith

theorem lowZ (h : Profile n u) (g : Fits n u a)
    (d : discr n u = 3) (hn : 36 < n) (p : -n < 5*v) (z : v < 0) (eq : (n+u+v)^2 = 4*n*u+1)
    (mem : ∀ p, Unit p → (hex n).has p → (a.has p ↔ (p.x < u ∧ v ≤ p.y) ∧ t ≤ p.z)) : False := by
  have l : dev n a.area = -1 := by have := g.area; unfold Allowed at this; omega
  unfold dev at l
  obtain ⟨lo,hi⟩ := h.level
  have f : -u-v ≤ t := by
    by_contra! bad
    have tt : -u-v ≤ 0 := by omega
    have vv : -n < v+(-u-v) := by omega
    have j := portion (b := a) (corner_good vv z.le tt) (by
      intro p w r
      rw [corner_has _ _ w r,mem p w r]
      unfold Unit at w
      omega)
    rw [corner_area vv z.le tt] at j
    linarith [mul_nonneg (show 0 ≤ 5*u-2*n by omega) (show 0 ≤ n by omega),
      mul_nonneg (show 0 ≤ -v by omega) (show 0 ≤ u+v by omega),sq_nonneg n]
  have t0 : t < 0 := by
    by_contra! bad
    have vv : -n < v+0 := by omega
    have j := portion g.good (b := corner n v 0) (by
      intro p w r
      rw [corner_has _ _ w r,mem p w r]
      omega)
    rw [corner_area vv z.le le_rfl] at j
    linarith [mul_nonneg (show 0 ≤ 5*v+n by omega) (show 0 ≤ n by omega),
      mul_nonneg (show 0 ≤ n-36 by omega) (show 0 ≤ n+36 by omega)]
  have vt : -n < v+t := by omega
  have e := identify g.good (corner_good vt z.le t0.le) (fun p i j => by
    rw [mem _ i j,corner_has _ _ i j]
    unfold Unit at i
    omega)
  rw [e,corner_area vt z.le t0.le] at l
  apply low_block d hn eq z
  refine ⟨4*n-4*t,?_⟩
  linarith

theorem Rest.notLow (h : Rest n u a b c) (mv : mark n v) (s : Side n u a ⟨Y,false,v⟩) : False := by
  obtain ⟨d,hn,p,z,eq⟩ := h.low mv s
  obtain ⟨⟨j,f,t⟩,sp,mt⟩ := chooseSplit h.gb h.gc h.bc
  change mark n t at mt
  have parts (p : Cell) (w : Unit p) (g : (hex n).has p) := h.partition s sp p w g
  simp only [Cut.test,Axis.coord,Bool.false_eq_true,if_false,not_lt] at parts
  cases j <;> cases f <;> simp only [Bool.false_eq_true,if_false,if_true,not_le,not_lt] at parts
  · have bound : t < u := by
      obtain ⟨y,w,g⟩ := occupied h.gc.good.1
      have l := (parts y w (inside_hex h.gc.good.2 g)).2.mp g
      omega
    apply lowX h.pro h.gb mv mt d hn z eq
    intro y w g
    rw [(parts y w g).1]
    omega
  · have bound : t < u := by
      obtain ⟨y,w,g⟩ := occupied h.gb.good.1
      have l := (parts y w (inside_hex h.gb.good.2 g)).1.mp g
      omega
    apply lowX h.pro h.gc mv mt d hn z eq
    intro y w g
    rw [(parts y w g).2]
    omega
  · have bound : v < t := by
      obtain ⟨y,w,g⟩ := occupied h.gb.good.1
      have l := (parts y w (inside_hex h.gb.good.2 g)).1.mp g
      omega
    apply h.pro.notHigh h.gc mt
    intro y w g
    rw [(parts y w g).2]
    omega
  · have bound : v < t := by
      obtain ⟨y,w,g⟩ := occupied h.gc.good.1
      have l := (parts y w (inside_hex h.gc.good.2 g)).2.mp g
      omega
    apply h.pro.notHigh h.gb mt
    intro y w g
    rw [(parts y w g).1]
    omega
  · apply lowZ h.pro h.gc d hn p z eq
    intro y w g
    rw [(parts y w g).2]
  · apply lowZ h.pro h.gb d hn p z eq
    intro y w g
    rw [(parts y w g).1]

end Hive.Quad
