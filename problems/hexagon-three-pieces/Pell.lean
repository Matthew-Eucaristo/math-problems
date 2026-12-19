import SideTwo

namespace Hive.Quad

def Pell (N : ℕ) := ∃ m x : ℕ, 0 < m ∧ 0 < x ∧ N = 2*m ∧ x*x = 10*m*m+1

theorem necessity (N : ℕ) (hn : 1 ≤ N) (p : Reaches N 2) : Pell N := by
  obtain ⟨s,h,r,_⟩ := p
  change Range s 2 at r
  rcases (show N = 1 ∨ N = 2 ∨ 3 ≤ N by omega) with e|e|e
  · subst N; exact False.elim (side_one h)
  · subst N; exact False.elim (side_two h r)
  obtain ⟨t,g,rr,u,lo,hi,c,est⟩ := h.short (by omega) r (by omega)
  let y := (2*(N : ℤ)-u).toNat
  have eq : (y : ℤ) = 2*(N : ℤ)-u := by unfold y; omega
  have dd : discr N u = 2*(y : ℤ)*y - 5*(N : ℤ)*N := by rw [eq]; unfold discr; ring
  have err : |discr N u| ≤ 3 := by rw [dd,eq]; omega
  have big : 2 ≤ |discr N u| := by
    have f : ((2*y*y : ℕ) : ℤ) = 2*(y : ℤ)*y := by push_cast; rfl
    have l : ((5*N*N : ℕ) : ℤ) = 5*(N : ℤ)*N := by push_cast; rfl
    rw [dd,← f,← l,abs_eq_max_neg]
    have v := no_zero N y (by omega)
    have w := Four.no_unit N y
    unfold Four.delta at v w
    omega
  have pos : discr N u = 2 := by
    by_contra ne
    rw [abs_eq_max_neg] at big err
    have q : Profile N u := ⟨by omega,lo,hi,by omega⟩
    obtain ⟨a,b,c,h'⟩ := g.rest rr q c
    exact h'.impossible
  have line : 2*(y*y:ℤ)-5*(N*N:ℤ) = 2 := by linarith
  have ev : N%2 = 0 := by
    have parity := Int.mul_emod N N 2
    by_contra odd
    rw [show (N:ℤ)%2 = 1 by omega] at parity
    omega
  refine ⟨N/2,y,by omega,by omega,by omega,?_⟩
  have z : (N:ℤ) = 2*((N/2:ℕ):ℤ) := by omega
  rw [z] at line
  have sol : (y:ℤ)*y = 10*((N/2:ℕ):ℤ)*((N/2:ℕ):ℤ)+1 := by linarith
  exact_mod_cast sol

theorem parameters (N : ℕ) (pell : Pell N) :
    ∃ u w : ℤ, 0 < u ∧ u < N ∧ 0 < w ∧ (N:ℤ) = 4*w ∧ discr N u = 2 := by
  obtain ⟨m,x,pm,px,e,sol⟩ := pell
  have z : (x:ℤ)*x = 10*((m:ℤ)*m)+1 := by
    rw [← mul_assoc]
    exact_mod_cast sol
  have even : (m:ℤ)%2 = 0 := by
    by_contra odd
    have t := square8 m
    have u := square8 x
    have r := Int.mul_emod m m 2
    rw [show (m:ℤ)%2 = 1 by omega] at r
    omega
  have v : (N:ℤ) = 2*(m:ℤ) := by omega
  refine ⟨2*(N:ℤ)-x,(m:ℤ)/2,?_,?_,by omega,by omega,?_⟩
  · rw [v]
    by_contra! bad
    have f : 1 ≤ (m:ℤ) := by omega
    nlinarith
  · rw [v]
    by_contra! bad
    have f : 0 < (x:ℤ) := by omega
    nlinarith
  · unfold discr
    rw [v]
    linarith

#print axioms necessity

end Hive.Quad
