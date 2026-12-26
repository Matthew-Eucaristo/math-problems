import Std

namespace Orbit

def fib : Nat → Nat
  | 0 => 0
  | 1 => 1
  | n+2 => fib (n+1) + fib n

-- A determinant changes sign at every step of a Fibonacci recurrence.
theorem det (u : Nat → Int)
    (step : ∀ n, u (n+2) = u (n+1) + u n) (n : Nat) :
    (fib (n+1) : Int) * u n - (fib n : Int) * u (n+1) = (-1 : Int)^n * u 0 := by
  induction n with
  | zero => simp [fib]
  | succ n ih =>
    rw [show fib (n+1+1) = fib (n+1) + fib n from rfl, step n,
        Int.natCast_add, Int.add_mul, Int.mul_add, Int.pow_succ,
        Int.mul_neg_one, Int.neg_mul, ← ih]
    omega

-- An initially nonzero coordinate that vanishes at time n must start
-- with magnitude at least F_n. No estimate for irrational powers is needed.
theorem collisionBound (u : Nat → Int)
    (step : ∀ n, u (n+2) = u (n+1) + u n) (n : Nat)
    (initial : u 0 ≠ 0) (meet : u n = 0) : fib n ≤ (u 0).natAbs := by
  have h := congrArg Int.natAbs (det u step n)
  simp only [meet, Int.mul_zero, Int.zero_sub, Int.natAbs_neg, Int.natAbs_mul,
             Int.natAbs_natCast, Int.natAbs_pow, Int.natAbs_one, Nat.one_pow, Nat.one_mul] at h
  have nz : (u (n+1)).natAbs ≠ 0 := by
    intro hx
    rw [hx, Nat.mul_zero] at h
    omega
  rw [← h]
  exact Nat.le_mul_of_pos_right _ (by omega)

theorem repeatOutput (f : Nat → Nat) (eqn : ∀ n, 0 < n → f (f n) = n * f n)
    (pos : ∀ n, 0 < n → 0 < f n) (i j : Nat)
    (hi : 0 < i) (hj : 0 < j) (same : f i = f j) : i = j := by
  have h := eqn i hi
  rw [same, eqn j hj] at h
  exact Nat.eq_of_mul_eq_mul_right (pos j hj) h.symm

#print axioms det
#print axioms collisionBound
#print axioms repeatOutput
end Orbit
