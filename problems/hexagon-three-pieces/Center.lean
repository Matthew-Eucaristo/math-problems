import Regions

namespace Hive.Quad
open Axis

variable {n u v t : ℤ} {a b c : Box}

theorem Rest.central (h : Rest n u a b c) (mv : mark n v) (s : Side n u a ⟨X,true,v⟩) :
    v = 0 := by
  have hn := h.pro.five
  have hu := h.pro.hi
  have mv' : -n < v ∧ v < n := by unfold mark mid at mv; omega
  have cut (p : Cell) (i : Unit p) (j : (hex n).has p) :
      a.has p ↔ p.x < u ∧ v ≤ p.x := s p i j
  rcases lt_trichotomy v 0 with neg|eq|pos
  · have vg := cap_good (show 0 ≤ -v by omega) (show -v < n by omega)
    have e := pieces (motion_negate.good _ _ vg) h.gb.good h.gc.good (by
      intro p i j
      rw [cap_neg_has i j,neg_neg]
      have all := h.all p i j
      have x := apart.mp h.ab p i
      have y := apart.mp h.ca p i
      have z := apart.mp h.bc p i
      rw [cut p i j] at all x y
      have lo := h.pro.lo
      grind)
    rw [motion_negate.size _ vg.1,cap_area (by omega) (by omega)] at e
    linarith [h.gb.area.narrow.1,h.gc.area.narrow.1,
      mul_nonneg (show 0 ≤ -v-1 by omega) (show 0 ≤ 4*n+v by omega)]
  · exact eq
  · have i := cap_good pos.le mv'.2
    have j := cap_good h.pro.lo.le hu
    obtain ⟨p,t,z⟩ := occupied h.ga.good.1
    have lt := (cut p t (inside_hex h.ga.good.2 z)).mp z
    have e := pieces i h.ga.good j (by
      intro r w g
      rw [cap_has w g,cap_has w g,cut r w g]
      omega)
    rw [cap_area pos.le mv'.2,cap_area h.pro.lo.le hu] at e
    have d := h.pro.residual
    have t : -3 ≤ discr n u := by omega
    unfold discr at t
    linarith [h.ga.area.narrow.1,
      mul_nonneg (show 0 ≤ v-1 by omega) (show 0 ≤ 4*n-v by omega)]

theorem Profile.centralY (h : Profile n u) (g : Fits n u b) (m : mark n t)
    (mem : ∀ p, Unit p → (hex n).has p → (b.has p ↔ t ≤ p.y ∧ p.x < 0)) : False := by
  have hn := h.five
  have e := wedge_size h g.good m (zeroMark (by omega)) mem
  have l := g.area.narrow
  unfold phi at e
  rw [neg_zero,min_self] at e
  have pos : 0 < t := by
    by_contra! bad
    rw [min_eq_left bad] at e
    unfold mark mid at m
    linarith [mul_nonneg (show 0 ≤ -t by omega) (show 0 ≤ 2*n+t by omega),
      mul_nonneg (show 0 ≤ n-5 by omega) (show 0 ≤ n+5 by omega)]
  rw [min_eq_right pos.le] at e
  have q : n = 4*t := by
    rcases lt_trichotomy n (4*t) with v|v|v
    · linarith [mul_nonneg (show 0 ≤ 4*t-n-1 by omega) (show 0 ≤ n by omega)]
    · exact v
    · linarith [mul_nonneg (show 0 ≤ n-4*t-1 by omega) (show 0 ≤ n by omega)]
  exact h.mod4 (by omega)

theorem Rest.notCenter (h : Rest n u a b c) (mv : mark n v)
    (s : Side n u a ⟨X,true,v⟩) : False := by
  have e := h.central mv s
  subst v
  obtain ⟨⟨j,d,t⟩,z,mt⟩ := chooseSplit h.gb h.gc h.bc
  change mark n t at mt
  have pu := h.pro.lo
  have parts (p : Cell) (w : Unit p) (g : (hex n).has p) := h.partition s z p w g
  simp only [Cut.test,Axis.coord,if_true] at parts
  cases j <;> cases d <;> simp only [Bool.false_eq_true,if_false,if_true] at parts
  · have t0 : t < 0 := by
      obtain ⟨p,w,g⟩ := occupied h.gc.good.1
      have l := (parts p w (inside_hex h.gc.good.2 g)).2.mp g
      omega
    apply h.pro.notCap h.gb mt
    intro p w g
    rw [(parts p w g).1]
    omega
  · have t0 : t < 0 := by
      obtain ⟨p,w,g⟩ := occupied h.gb.good.1
      have l := (parts p w (inside_hex h.gb.good.2 g)).1.mp g
      omega
    apply h.pro.notCap h.gc mt
    intro p w g
    rw [(parts p w g).2]
    omega
  · apply h.pro.centralY h.gc mt
    intro p w g
    rw [(parts p w g).2]
    omega
  · apply h.pro.centralY h.gb mt
    intro p w g
    rw [(parts p w g).1]
    omega
  · apply h.pro.centralY h.gc.mirror mt
    intro p w g
    rw [motion_mirror.action,(parts _ (motion_mirror.unit _ w) (motion_mirror.region _ _ g)).2]
    simp only [Cell.mirror]
    omega
  · apply h.pro.centralY h.gb.mirror mt
    intro p w g
    rw [motion_mirror.action,(parts _ (motion_mirror.unit _ w) (motion_mirror.region _ _ g)).1]
    simp only [Cell.mirror]
    omega

end Hive.Quad
