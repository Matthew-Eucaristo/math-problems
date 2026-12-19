import Profile

namespace Hive.Quad

variable {n u p q r k A B C : ℤ}

theorem mod_three (n u k q : ℤ) (d : discr n u = -2) (b : 4*(n-q)*(n-k) = 3*n*n)
    (a : 4*(u+k)*(n+k-q)-2*k*k = 3*n*n+2) : False := by
  have test : ∀ i j h t : Fin 3,
      (3*(i.val:ℤ)*i.val - 8*i.val*(j.val:ℤ)+2*j.val*(j.val:ℤ))%3 = (-2:ℤ)%3 →
      (4*((i.val:ℤ)-t.val)*(i.val-(h.val:ℤ)))%3 = 0 →
      (4*((j.val:ℤ)+h.val)*(i.val+(h.val:ℤ)-t.val)-2*h.val*(h.val:ℤ))%3 ≠ 2 := by
    decide +kernel
  let rem (a : ℤ) : Fin 3 := ⟨(a%3).toNat,by omega⟩
  have e (a : ℤ) : ((rem a).val : ℤ) = a%3 := by simp only [rem]; omega
  have t := test (rem n) (rem u) (rem k) (rem q)
  simp only [e] at t
  have v (x : ℤ) : x%3 = x-3*(x/3) := Int.emod_def _ _
  have same (x y z : ℤ) (eq : x = y+3*z) : x%3 = y%3 := by rw [eq,Int.add_mul_emod_self_left]
  apply t
  · rw [v n,v u,← d]
    unfold discr
    apply same _ _ (-6*n*(n/3)+9*(n/3)*(n/3)+8*n*(u/3)+8*u*(n/3)-24*(n/3)*(u/3)
      -4*u*(u/3)+6*(u/3)*(u/3))
    ring
  · rw [v n,v q,v k]
    have r : (4*(n-q-3*(n/3-q/3))*(n-k-3*(n/3-k/3)))%3 = (4*(n-q)*(n-k))%3 := by
      apply same _ _ (-4*(n/3-q/3)*(n-k)-4*(n-q)*(n/3-k/3)+12*(n/3-q/3)*(n/3-k/3))
      ring
    rw [show n-3*(n/3)-(q-3*(q/3)) = n-q-3*(n/3-q/3) by ring,
        show n-3*(n/3)-(k-3*(k/3)) = n-k-3*(n/3-k/3) by ring,r,b,mul_assoc]
    omega
  · rw [v n,v q,v k,v u]
    have s := same (4*(u-3*(u/3)+(k-3*(k/3)))*(n-3*(n/3)+(k-3*(k/3))-(q-3*(q/3)))
      -2*(k-3*(k/3))*(k-3*(k/3))) (4*(u+k)*(n+k-q)-2*k*k)
      (-4*(u/3+k/3)*(n+k-q)-4*(u+k)*(n/3+k/3-q/3)+12*(u/3+k/3)*(n/3+k/3-q/3)
        +4*k*(k/3)-6*(k/3)*(k/3)) (by ring)
    rw [s,a,mul_assoc]
    omega

theorem odd_junction (d : discr n u = -3) (a : 4*(u+k)*(n+(k-q))-2*k^2 = 3*n*n+1)
    (b : 4*(n-q)*(n-k) = 3*n*n+1) (l : 0 < k-q) (m : 4*(k-q) < n+u) : False := by
  have i := divides_discr n u
  rw [d] at i
  have j : n+u ∣ 2*(n-k)^2+5*n*n+1 := by
    refine ⟨6*n-2*u-4*k+4*q,?_⟩
    unfold discr at d
    linarith
  have s : n+u ∣ 4*(n-k)*(k-q) := by
    have v := dvd_sub i (dvd_mul_of_dvd_right j 2)
    rw [show 4*(n-k)*(k-q) = 13*n*n- -3 - 2*(2*(n-k)^2+5*n*n+1) by linarith]
    exact v
  have t : n+u ∣ 52*(n-q)*(n-k)-4 := by
    rw [show 52*(n-q)*(n-k)-4 = (13*n*n- -3)*3 by linarith]
    exact dvd_mul_of_dvd_left i 3
  have div : n+u ∣ 4*(k-q) := by
    rw [show 4*(k-q) = 13*(n-q)*(4*(n-k)*(k-q)) - (52*(n-q)*(n-k)-4)*(k-q) by ring]
    exact dvd_sub (dvd_mul_of_dvd_right s _) (dvd_mul_of_dvd_left t _)
  exact (not_le_of_gt m) (Int.le_of_dvd (by omega) div)

theorem even_junction (d : discr n u = -2) (bl : Allowed n u B)
    (cl : Allowed n u C) (sum : discr n u+dev n A+dev n B+dev n C = 0)
    (a : A = 2*(u+k)*(n+(k-q))-k^2) (b : B = 2*(n-q)*(n-k)) : False := by
  obtain ⟨en,_⟩ := Profile.even d
  have t : 3*n*n = 4*(3*(2*(n/4)+1)^2) := by
    have f : n = 2*(2*(n/4)+1) := by omega
    have := congrArg (fun x => x*x) f
    linarith
  simp only [Allowed,dev] at bl cl sum
  have vb : 4*(n-q)*(n-k) = 3*n*n := by
    have w : 2*B = 4*((n-q)*(n-k)) := by linarith
    rw [mul_assoc 4]
    omega
  have odd : (n-q)*(n-k)%2 = 1 := by
    have e : (n-q)*(n-k) = 2*(6*(n/4)^2+6*(n/4)+1)+1 := by linarith
    omega
  have ko : k%2 = 1 := by
    rw [Int.mul_emod] at odd
    by_contra e
    rw [show (n-k)%2 = 0 by omega] at odd
    simp at odd
  have ka : k^2%2 = 1 := by rw [sq,Int.mul_emod,ko]; decide
  have va : 4*(u+k)*(n+k-q)-2*k*k = 3*n*n+2 := by
    have eq : A = 2*((u+k)*(n+(k-q)))-k^2 := by linarith
    have vv : 2*B = 3*n*n := by linarith
    have h : 2*A = 3*n*n+2 := by omega
    linarith
  exact mod_three n u k q d vb va

end Hive.Quad
