import Bounds

namespace Hive.Quad

def discr (n u : ℤ) := 3*n*n - 8*n*u + 2*u*u

def dev (n A : ℤ) := 2*A - 3*n*n

structure Profile (n u : ℤ) : Prop where
  side : 3 ≤ n
  lo : 0 < u
  hi : u < n
  residual : discr n u = -3 ∨ discr n u = -2 ∨ discr n u = 3

def Allowed (n u A : ℤ) :=
  (discr n u = -3 ∧ dev n A = 1) ∨
  (discr n u = -2 ∧ (dev n A = -2 ∨ dev n A = 0 ∨ dev n A = 2)) ∨
  (discr n u = 3 ∧ dev n A = -1)

variable {n u A B C : ℤ}

theorem Allowed.narrow (a : Allowed n u A) :
    3*n*n-2 ≤ 2*A ∧ 2*A ≤ 3*n*n+2 := by
  simp only [Allowed,dev] at a
  omega

theorem Profile.other (h : Profile n u) (sum : discr n u + dev n A + dev n B + dev n C = 0)
    (l : |dev n A - discr n u| ≤ 4) (r : |dev n B - discr n u| ≤ 4)
    (t : |dev n C - discr n u| ≤ 4) : Allowed n u A := by
  have p := h.residual
  have parity : (dev n A - discr n u)%2 = 0 := by
    have e : dev n A - discr n u = 2*(A-3*n*n+4*n*u-u*u) := by unfold dev discr; ring
    rw [e]
    omega
  rw [abs_le] at l r t
  unfold Allowed
  omega

set_option maxHeartbeats 3000000 in
theorem short_list : ∀ i j : Fin 37, 3 ≤ (i.val : ℤ) → 0 < (j.val : ℤ) → j.val < i.val →
    (discr i.val j.val = -3 ∨ discr i.val j.val = -2 ∨ discr i.val j.val = 3) →
    (i.val = 5 ∧ j.val = 2 ∧ discr i.val j.val = 3) ∨
    (i.val = 7 ∧ j.val = 3 ∧ discr i.val j.val = -3) ∨
    (i.val = 31 ∧ j.val = 13 ∧ discr i.val j.val = -3) := by
  decide +kernel

theorem Profile.cases (h : Profile n u) :
    36 < n ∨ (n = 5 ∧ u = 2 ∧ discr n u = 3) ∨
      (n = 7 ∧ u = 3 ∧ discr n u = -3) ∨ (n = 31 ∧ u = 13 ∧ discr n u = -3) := by
  have hn := h.side
  have p := h.lo
  have q := h.hi
  by_cases e : 36 < n
  · exact Or.inl e
  have eqn : (n.toNat : ℤ) = n := by omega
  have equ : (u.toNat : ℤ) = u := by omega
  have t := short_list ⟨n.toNat,by omega⟩ ⟨u.toNat,by omega⟩
  dsimp only at t
  rw [eqn,equ] at t
  have := t hn p (by omega) h.residual
  omega

theorem Profile.five (h : Profile n u) : 5 ≤ n := by have := h.cases; omega

theorem Profile.level (h : Profile n u) : 2*n ≤ 5*u ∧ 7*u ≤ 3*n := by
  have hn := h.five
  have hu := h.hi
  have r := h.residual
  have small : -3 ≤ discr n u ∧ discr n u ≤ 3 := by omega
  unfold discr at small
  have e := h.cases
  by_cases m : 36 < n
  · constructor
    · by_contra! bad
      nlinarith [mul_nonneg (show 0 ≤ 2*n-5*u by omega) (show 0 ≤ 18*n-5*u by omega)]
    · by_contra! bad
      nlinarith [mul_nonneg (show 0 ≤ 7*u-3*n by omega) (show 0 ≤ 25*n-7*u by omega)]
  omega

theorem Profile.central (h : Profile n u) : mark n u := by
  have := h.level
  have := h.lo
  unfold mark mid
  omega

theorem square8 (x : ℤ) : (x*x)%8 = 0 ∨ (x*x)%8 = 1 ∨ (x*x)%8 = 4 := by
  rw [Int.mul_emod]
  have p : x%8 = 0 ∨ x%8 = 1 ∨ x%8 = 2 ∨ x%8 = 3 ∨ x%8 = 4 ∨
      x%8 = 5 ∨ x%8 = 6 ∨ x%8 = 7 := by omega
  rcases p with p|p|p|p|p|p|p|p <;> rw [p] <;> decide

theorem Profile.even (h : discr n u = -2) : n%4 = 2 ∧ u%2 = 1 := by
  have e : 2*(u*u) + 3*(n*n) - 8*(n*u) = -2 := by unfold discr at h; linarith
  have l := square8 n
  have r := square8 u
  have en : n*n%4 = (n%4)*(n%4)%4 := Int.mul_emod _ _ _
  have eu : u*u%2 = (u%2)*(u%2)%2 := Int.mul_emod _ _ _
  have n8 : n*n%8 = 4 := by omega
  have n4 : n%4 = 2 := by
    have d : n%4 = 0 ∨ n%4 = 1 ∨ n%4 = 2 ∨ n%4 = 3 := by omega
    rcases d with d|d|d|d
    · obtain ⟨z,f⟩ : 4 ∣ n := Int.dvd_of_emod_eq_zero d
      have w : n*n = 8*(2*z*z) := by rw [f]; ring
      omega
    · rw [d] at en; omega
    · exact d
    · rw [d] at en; omega
  refine ⟨n4,?_⟩
  by_contra bad
  rw [show u%2 = 0 by omega] at eu
  omega

theorem Profile.mod4 (h : Profile n u) : n%4 ≠ 0 := by
  rcases h.residual with d|d|d
  · unfold discr at d
    rw [mul_assoc 3,mul_assoc 8,mul_assoc 2] at d
    have p := Int.mul_emod n n 2
    intro e
    rw [show n%2 = 0 by omega] at p
    omega
  · have := even d
    omega
  · unfold discr at d
    rw [mul_assoc 3,mul_assoc 8,mul_assoc 2] at d
    have p := Int.mul_emod n n 2
    intro e
    rw [show n%2 = 0 by omega] at p
    omega

theorem divides_discr (n u : ℤ) : n+u ∣ 13*n*n-discr n u :=
  ⟨10*n-2*u,by unfold discr; ring⟩

end Hive.Quad
