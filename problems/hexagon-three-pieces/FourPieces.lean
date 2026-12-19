import Pell

namespace Hive.Quad
open Finset

theorem build {n u w : ℤ} (lo : 0 < u) (hi : u < n) (pos : 0 < w)
    (line : n = 4*w) (d : discr n u = 2) :
    Layout n {cap n u,beam n u 0,left n 0 w,right n 0 w} ∧
    Range {cap n u,beam n u 0,left n 0 w,right n 0 w} 2 ∧
    (cap n u).area - (beam n u 0).area = 2 := by
  have ne : u ≠ w := by
    unfold discr at d
    rw [line] at d
    intro e
    rw [e] at d
    nlinarith
  have g0 : Good n (cap n u) := by exact cap_good lo.le hi
  have g1 : Good n (beam n u 0) := by simp only [Good,Box.tight,Box.inside,beam]; omega
  have g2 : Good n (left n 0 w) := by simp only [Good,Box.tight,Box.inside,left]; omega
  have g3 : Good n (right n 0 w) := by simp only [Good,Box.tight,Box.inside,right]; omega
  have s01 : (cap n u).sig ≠ (beam n u 0).sig := by
    intro eq
    simp only [Box.sig,Box.short,Box.long,Box.dx,Box.dy,Box.dz,Box.lower,Box.upper,
      cap,beam,Prod.mk.injEq] at eq
    omega
  have s02 : (cap n u).sig ≠ (left n 0 w).sig := by
    intro eq
    simp only [Box.sig,Box.short,Box.long,Box.dx,Box.dy,Box.dz,Box.lower,Box.upper,
      cap,left,Prod.mk.injEq] at eq
    omega
  have s03 : (cap n u).sig ≠ (right n 0 w).sig := by
    intro eq
    simp only [Box.sig,Box.short,Box.long,Box.dx,Box.dy,Box.dz,Box.lower,Box.upper,
      cap,right,Prod.mk.injEq] at eq
    omega
  have s12 : (beam n u 0).sig ≠ (left n 0 w).sig := by
    intro eq
    simp only [Box.sig,Box.short,Box.long,Box.dx,Box.dy,Box.dz,Box.lower,Box.upper,
      beam,left,Prod.mk.injEq] at eq
    omega
  have s13 : (beam n u 0).sig ≠ (right n 0 w).sig := by
    intro eq
    simp only [Box.sig,Box.short,Box.long,Box.dx,Box.dy,Box.dz,Box.lower,Box.upper,
      beam,right,Prod.mk.injEq] at eq
    omega
  have s23 : (left n 0 w).sig ≠ (right n 0 w).sig := by
    intro eq
    simp only [Box.sig,Box.short,Box.long,Box.dx,Box.dy,Box.dz,Box.lower,Box.upper,
      left,right,Prod.mk.injEq] at eq
    omega
  have shape : ∀ a ∈ ({cap n u,beam n u 0,left n 0 w,right n 0 w} : Finset Box),
      ∀ b ∈ ({cap n u,beam n u 0,left n 0 w,right n 0 w} : Finset Box), a ≠ b → a.sig ≠ b.sig := by
    simp only [mem_insert,mem_singleton]
    grind only
  have lay : Layout n {cap n u,beam n u 0,left n 0 w,right n 0 w} := by
    refine ⟨?_,?_,?_,?_,shape⟩
    · apply card_eq_four.mpr
      exact ⟨_,_,_,_,mt (congrArg Box.sig) s01,
        mt (congrArg Box.sig) s02,
        mt (congrArg Box.sig) s03,
        mt (congrArg Box.sig) s12,
        mt (congrArg Box.sig) s13,
        mt (congrArg Box.sig) s23,rfl⟩
    · simp only [mem_insert,mem_singleton]
      rintro a (rfl|rfl|rfl|rfl)
      · exact g0
      · exact g1
      · exact g2
      · exact g3
    · intro p i j
      simp [cap_has i j,left_has i j,right_has i j]
      simp only [Box.has,hex,beam] at j ⊢
      omega
    · simp only [mem_insert,mem_singleton,apart]
      rintro a (rfl|rfl|rfl|rfl) b (rfl|rfl|rfl|rfl) h p i x y <;>
        first | exact h rfl | (simp only [Box.has,cap,beam,left,right] at x y; omega)
  have a0 : 2*(cap n u).area = 3*n*n+2 := by
    rw [area_formula _ g0.1]
    simp only [cap,Box.lower,Box.upper,Box.dx,Box.dy,Box.dz]
    unfold discr at d
    linarith
  have a1 : 2*(beam n u 0).area = 3*n*n-2 := by
    rw [area_formula _ g1.1]
    simp only [beam,Box.lower,Box.upper,Box.dx,Box.dy,Box.dz]
    unfold discr at d
    linarith
  have a2 : 2*(left n 0 w).area = 3*n*n := by
    rw [area_formula _ g2.1]
    simp only [left,Box.lower,Box.upper,Box.dx,Box.dy,Box.dz]
    rw [line]
    ring
  have a3 : 2*(right n 0 w).area = 3*n*n := by
    rw [area_formula _ g3.1]
    simp only [right,Box.lower,Box.upper,Box.dx,Box.dy,Box.dz]
    rw [line]
    ring
  refine ⟨lay,?_,by omega⟩
  simp only [Range,mem_insert,mem_singleton]
  rintro a (rfl|rfl|rfl|rfl) b (rfl|rfl|rfl|rfl) <;> omega

theorem sufficiency (N : ℕ) (p : Pell N) : Reaches N 2 := by
  obtain ⟨u,w,l,r,b,e,d⟩ := parameters N p
  obtain ⟨lay,ra,eq⟩ := build l r b e d
  exact ⟨_,lay,ra,cap N u,by simp,beam N u 0,by simp,eq⟩

theorem defect_two_iff (N : ℕ) (hn : 1 ≤ N) : Reaches N 2 ↔ Pell N :=
  ⟨necessity N hn,sufficiency N⟩

theorem minimum (N D : ℕ) (hn : 1 ≤ N) (r : Reaches N D) : 2 ≤ D := by
  rcases eq_or_lt_of_le hn with h|h
  · subst N
    obtain ⟨_,g,_⟩ := r
    exact False.elim (side_one g)
  exact no_one_or_zero N D h r

#print axioms minimum
#print axioms lower_bound
#print axioms defect_two_iff

end Hive.Quad
