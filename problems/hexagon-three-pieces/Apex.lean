import Junction

namespace Hive.Quad

variable {n u p q r k A B C : ℤ}

set_option maxHeartbeats 500000 in
theorem apex (h : Profile n u) (i : mark n p) (j : mark n q) (v : mark n r)
    (eq : p+q+r = 0) (al : Allowed n u A) (bl : Allowed n u B)
    (a : A = phi n p (-r) - phi n u (-r)) (b : B = phi n q (-p)) :
    p < 0 ∧ 0 ≤ q ∧ 0 < r ∧ 4*r < n+u := by
  have hn := h.five
  obtain ⟨lo,hi⟩ := h.level
  obtain ⟨as',at'⟩ := al.narrow
  obtain ⟨bs,bt⟩ := bl.narrow
  simp only [mark,mid] at i j v
  have zn : 0 ≤ (n-5)*(n+5) := mul_nonneg (by omega) (by omega)
  unfold phi at a b
  rw [min_eq_right h.lo.le] at a
  have x : p < 0 := by
    by_contra! e
    rw [min_eq_right e] at a
    linarith only [zn,a,as',mul_nonneg e (show 0 ≤ n+r by omega),
      mul_nonneg (show 0 ≤ 3*n-7*u by omega) (show 0 ≤ n+r by omega),
      mul_nonneg (show 0 ≤ n-2*r by omega) (show 0 ≤ n by omega)]
  rw [min_eq_left x.le] at a
  rw [min_eq_right (show 0 ≤ -p by omega)] at b
  have y : 0 ≤ q := by
    by_contra! e
    rw [min_eq_left e.le] at b
    have t : n ≤ -4*p := by
      by_contra! small
      linarith only [zn,b,bt,hn,small,(show 4 ≤ 2*n+2*p+q by omega),mul_nonneg (show 0 ≤ n+4*p by omega) (show 0 ≤ n by omega),
        mul_nonneg (show 0 ≤ -q-1 by omega) (show 0 ≤ 2*n+2*p+q by omega),
        mul_nonneg (show 0 ≤ -q by omega) (show 0 ≤ 2*n+4*p by omega)]
    have k : 0 ≤ (5*u-2*n)*(n+r) := mul_nonneg (by omega) (by omega)
    have w := mul_nonneg (show 0 ≤ -4*p-n by omega) (show 0 ≤ n by omega)
    have z := mul_nonneg (show 0 ≤ r+p by omega) (show 0 ≤ 2*n-5*p by omega)
    linarith only [zn,a,at',k,w,z,sq_nonneg (4*p+n)]
  rw [min_eq_right y] at b
  have z : 0 < r := by
    by_contra! e
    have t : -5*p ≤ n := by
      by_contra! small
      linarith only [zn,b,bs,mul_nonneg (show 0 ≤ q+p by omega) (show 0 ≤ n+p by omega),
        mul_nonneg (show 0 ≤ -5*p-n by omega) (show 0 ≤ 9*n+5*p by omega)]
    linarith only [zn,a,as',mul_nonneg (show 0 ≤ -r by omega) (show 0 ≤ u-p by omega),
      mul_nonneg (show 0 ≤ 22*n-35*(u-p) by omega) (show 0 ≤ n by omega),sq_nonneg p]
  refine ⟨x,y,z,?_⟩
  by_contra! e
  linarith only [zn,a,at',mul_nonneg (show 0 ≤ 4*(u-p)-3*n by omega) (show 0 ≤ n+r by omega),
    mul_nonneg (show 0 ≤ 20*r-7*n by omega) (show 0 ≤ n by omega),
    mul_nonneg (show 0 ≤ n+2*p by omega) (show 0 ≤ n-2*p by omega)]

theorem no_junction (h : Profile n u) (i : mark n p) (j : mark n q) (v : mark n r)
    (eq : p+q+r = 0) (al : Allowed n u A) (bl : Allowed n u B) (cl : Allowed n u C)
    (sum : discr n u+dev n A+dev n B+dev n C = 0)
    (a : A = phi n p (-r) - phi n u (-r)) (b : B = phi n q (-p)) : False := by
  obtain ⟨x,y,z,w⟩ := apex h i j v eq al bl a b
  let k := -p
  have t : r = k-q := by unfold k; omega
  unfold phi at a b
  rw [min_eq_left x.le,min_eq_right h.lo.le] at a
  rw [min_eq_right y,min_eq_right (show 0 ≤ -p by omega)] at b
  have l : A = 2*(u+k)*(n+(k-q))-k^2 := by rw [t] at a; unfold k at *; linarith
  have m : B = 2*(n-q)*(n-k) := by unfold k; linarith
  rcases h.residual with d|d|d
  · have i : dev n A = 1 := by unfold Allowed at al; omega
    have j : dev n B = 1 := by unfold Allowed at bl; omega
    unfold dev at i j
    exact odd_junction (q := q) (k := k) d (by linarith) (by linarith) (by omega) (by omega)
  · exact even_junction d bl cl sum l m
  · have i : dev n B = -1 := by unfold Allowed at bl; omega
    have e : 4*((n-q)*(n-k)) = 3*(n*n)-1 := by unfold dev at i; linarith
    have := square8 n
    omega

end Hive.Quad
