import Apex

namespace Hive.Quad

variable {n u v A : ℤ}

theorem high (h : Profile n u) (a : Allowed n u A) (t : mark n v)
    (e : A = phi n v (-u)) : False := by
  have hn := h.five
  have hu := h.lo
  have l := h.level
  obtain ⟨_,b⟩ := a.narrow
  unfold phi at e
  rw [min_eq_left (show -u ≤ 0 by omega)] at e
  have z : 0 < v := by
    by_contra! bad
    rw [min_eq_left bad] at e
    simp only [mark,mid] at t
    linarith [mul_nonneg (show 0 ≤ -v by omega) (show 0 ≤ 2*n+2*u+v by omega),
      mul_nonneg (show 0 ≤ u by omega) (show 0 ≤ 2*n-u by omega),
      mul_nonneg (show 0 ≤ n-5 by omega) (show 0 ≤ n+5 by omega)]
  rw [min_eq_right z.le] at e
  have w : n+u ∣ 8*n*n-discr n u-dev n A := by
    refine ⟨4*(n+v),?_⟩
    unfold discr dev
    linarith
  have d : n+u ∣ 5*discr n u+13*dev n A := by
    rw [show 5*discr n u+13*dev n A =
      8*(13*n*n-discr n u)-13*(8*n*n-discr n u-dev n A) by ring]
    exact dvd_sub (dvd_mul_of_dvd_right (divides_discr n u) _) (dvd_mul_of_dvd_right w _)
  have c := h.cases
  have small : 0 < |5*discr n u+13*dev n A| ∧ |5*discr n u+13*dev n A| < n+u := by
    unfold Allowed at a
    rw [abs_eq_max_neg]
    omega
  apply (not_le_of_gt small.2) (Int.le_of_dvd small.1 ?_)
  rcases le_total 0 (5*discr n u+13*dev n A) with t|t
  · rwa [abs_of_nonneg t]
  rw [abs_of_nonpos t]
  exact dvd_neg.mpr d

theorem low (h : Profile n u) (a : Allowed n u A) (t0 : mark n v)
    (e : A = 6*n*n - ((2*n-u)*(2*n-u)-n*n) - phi n v (-u)) :
    discr n u = 3 ∧ 36 < n ∧ -n < 5*v ∧ v < 0 ∧
      (n+u+v)^2 = 4*n*u+1 := by
  have hn := h.five
  have hu := h.lo
  simp only [mark,mid] at t0
  obtain ⟨l,r⟩ := h.level
  obtain ⟨_,b⟩ := a.narrow
  unfold phi at e
  rw [min_eq_left (show -u ≤ 0 by omega)] at e
  have z : v < 0 := by
    by_contra! bad
    rw [min_eq_right bad] at e
    linarith [mul_nonneg bad (show 0 ≤ n+u by omega),
      mul_nonneg (show 0 ≤ 5*u-2*n by omega) (show 0 ≤ n by omega),
      mul_nonneg (show 0 ≤ n-5 by omega) (show 0 ≤ n+5 by omega)]
  rw [min_eq_left z.le] at e
  have s : (n+u+v)*(n+u+v) = A+u*u := by linarith
  have t : 2*((n+u+v)*(n+u+v)) = 8*(n*u)+discr n u+dev n A := by
    unfold discr dev
    linarith
  have sq := square8 (n+u+v)
  have good : discr n u = 3 ∧ dev n A = -1 := by
    rcases a with a|a|a
    · omega
    · obtain ⟨x,y⟩ := Profile.even a.1
      have f : (n*u)%4 = 2 := by
        rw [Int.mul_emod,x]
        rcases (show u%4 = 1 ∨ u%4 = 3 by omega) with h|h <;> rw [h] <;> decide
      have eight : (n*u)%8 = 2 ∨ (n*u)%8 = 6 := by omega
      have sq16 : ((n+u+v)*(n+u+v))%16 ≠ 8 := by
        let b := n+u+v
        have test : ∀ i : Fin 16, ((i.val:ℤ)*i.val)%16 ≠ 8 := by decide +kernel
        rw [Int.mul_emod]
        have i := test ⟨(b%16).toNat,by omega⟩
        dsimp only at i
        rwa [show ((b%16).toNat:ℤ) = (n+u+v)%16 by unfold b; omega] at i
      omega
    · exact a
  have eq : (n+u+v)^2 = 4*n*u+1 := by rw [good.1,good.2] at t; linarith
  have bound : 36 < n := by
    have cs := h.cases
    by_contra bad
    have en : n = 5 := by omega
    have eu : u = 2 := by omega
    rw [en,eu] at eq
    have s₀ : 5+2+v ≤ 6 ∨ 7 ≤ 5+2+v := by omega
    rcases s₀ with t|t
    · nlinarith [mul_nonneg (show 0 ≤ 6-(5+2+v) by omega) (show 0 ≤ 6+(5+2+v) by omega)]
    · nlinarith
  refine ⟨good.1,bound,?_,z,eq⟩
  by_contra! bad
  have f := mul_nonneg (show 0 ≤ -(n+5*v) by omega) (show 0 ≤ 9*n+10*u+5*v by omega)
  have k := mul_nonneg (show 0 ≤ 5*u-2*n by omega) (show 0 ≤ 6*n-5*u by omega)
  linarith [mul_nonneg (show 0 ≤ 5*u-2*n by omega) (show 0 ≤ n by omega)]

theorem low_block (d : discr n u = 3) (hn : 36 < n) (l : (n+u+v)^2 = 4*n*u+1)
    (s : v < 0) (div : n-v ∣ 5*n*n-1) : False := by
  have t : n-v ∣ 4*n*n+u*u-1 := by
    refine ⟨3*n+2*u+v,?_⟩
    linarith
  have r : n-v ∣ 5*u*u-1 := by
    rw [show 5*u*u-1 = 5*(4*n*n+u*u-1)-4*(5*n*n-1) by ring]
    exact dvd_sub (dvd_mul_of_dvd_right t _) (dvd_mul_of_dvd_right div _)
  have q : n-v ∣ 8*n*u+2 := by
    unfold discr at d
    rw [show 8*n*u+2 = 2*(4*n*n+u*u-1)-(5*n*n-1) by linarith]
    exact dvd_sub (dvd_mul_of_dvd_right t _) div
  have f : n-v ∣ 36 := by
    rw [show (36 : ℤ) = 64*((5*n*n-1)*(5*u*u)+(5*u*u-1)) -
        (8*n*u+2)*(25*(8*n*u-2)) by ring]
    exact dvd_sub (dvd_mul_of_dvd_right (dvd_add (dvd_mul_of_dvd_left div _) r) _)
      (dvd_mul_of_dvd_left q _)
  have := Int.le_of_dvd (by decide : (0:ℤ) < 36) f
  omega

end Hive.Quad
