import Std

/-! In any commutative ring, an expansion modulo eight times the 2-part
of the exponent. Apply in the group ring of missing counts modulo h. -/
open Lean.Grind

namespace Missing
attribute [local instance] Semiring.natCast
variable {R : Type} [CommRing R]

private theorem iterate (x : R) (m n : Nat) : x^(m*n) = (x^m)^n := by
  induction n with
  | zero => simp [Semiring.pow_zero]
  | succ n ih => rw [Nat.mul_succ, Semiring.pow_add, ih, Semiring.pow_succ]

/-- Only the first two binomial terms matter modulo 8. -/
theorem first (B : R) (u : Nat) : ∃ t : R,
    (1+2*B)^u = 1 + 2*(u:R)*B + 2*(u:R)*((u:R)-1)*B^2 + 8*t := by
  induction u with
  | zero => exact ⟨0, by grind⟩
  | succ u ih =>
    obtain ⟨t,h⟩ := ih
    have even : ∃ m : Nat, (u:R)*((u:R)-1) = 2*(m:R) := by
      have k : u = 2*(u/2) ∨ u = 2*(u/2)+1 := by omega
      generalize u/2 = n at k
      rcases k with rfl | rfl
      · exact ⟨n*(2*n-1), by
          cases n with
          | zero => simp; grind
          | succ n =>
            rw [show 2*(n+1)-1 = 2*n+1 by omega]
            grind⟩
      · exact ⟨(2*n+1)*n, by grind⟩
    obtain ⟨m,hm⟩ := even
    refine ⟨t*(1+2*B)+(m:R)*B^3, ?_⟩
    rw [Semiring.pow_succ, h]
    have := congrArg (fun z : R => 4*z*B^3) hm
    grind

theorem twice_odd (B : R) (m : Nat) :
    let u := 2*m+1
    ∃ t : R, (1+2*B)^(2*u) = 1+4*(u:R)*B+4*(u:R)*(2*(u:R)-1)*B^2+16*t := by
  let u := 2*m+1
  let C := B+B^2
  have eq : (1+2*B)^2 = 1+2*(2*C) := by unfold C; grind
  -- Expanding directly to second order in 4 gives a multiple of 16.
  have lift (n : Nat) : ∃ z : R, (1+4*C)^n = 1+4*(n:R)*C+16*z := by
    induction n with
    | zero => exact ⟨0, by grind⟩
    | succ n ih =>
      obtain ⟨z,hz⟩ := ih
      refine ⟨z*(1+4*C)+(n:R)*C^2, ?_⟩
      rw [Semiring.pow_succ, hz]
      grind
  obtain ⟨z,hz⟩ := lift u
  refine ⟨z-(u:R)*m*B^2, ?_⟩
  rw [iterate, eq, show 1+2*(2*C)=1+4*C by grind, hz]
  unfold C u
  grind

/-- Once four colours have been grouped, every subsequent doubling
increases the precision by one bit. -/
private theorem lift8 (C : R) (u t : Nat) :
    ∃ z : R, (1+8*C)^(u*2^t) = 1+8*(u:R)*2^t*C+32*2^t*z := by
  induction t with
  | zero =>
    rw [Nat.pow_zero, Nat.mul_one]
    induction u with
    | zero => exact ⟨0, by grind⟩
    | succ u ih =>
      obtain ⟨z,hz⟩ := ih
      refine ⟨z*(1+8*C)+2*(u:R)*C^2, ?_⟩
      rw [Semiring.pow_succ, hz]
      grind
  | succ t ih =>
    obtain ⟨z,hz⟩ := ih
    refine ⟨z + 2^t*((u:R)*C+4*z)^2, ?_⟩
    rw [Nat.pow_succ, ← Nat.mul_assoc, Nat.mul_two, Semiring.pow_add, hz,
      Semiring.pow_succ (2:R) t]
    grind

theorem four_multiple (B : R) (u t : Nat) :
    let k := 4*u*2^t
    ∃ z : R, (1+2*B)^k = 1+2*(k:R)*B+2*(k:R)*((k:R)-1)*B^2+
      4*(k:R)*B^4+32*2^t*z := by
  let C := B + 3*B^2 + 4*B^3 + 2*B^4
  have eq : (1+2*B)^4 = 1+8*C := by unfold C; grind
  obtain ⟨z,hz⟩ := lift8 C u t
  refine ⟨z + (u:R)*((1-(u:R)*2^t)*B^2+B^3), ?_⟩
  rw [Nat.mul_assoc, iterate, eq, hz]
  unfold C
  simp only [Semiring.natCast_mul, Semiring.natCast_pow]
  grind

/-- Keep one-size and two-size terms. Remainders here are multiples
of 8k, regardless of the 2-part of the colour count. -/
theorem truncate (D E T K : R) (b : R) :
    let B := D+2*E+4*T
    ∃ z : R, 2*K*B+2*K*(K-1)*B^2+4*K*b*B^4 =
      2*K*D+4*K*E+2*K*(K-1)*D^2+4*K*b*D^4+8*K*z := by
  let L := E+2*T
  let B := D+2*L
  refine ⟨T+(K-1)*L*(D+L) + b*L*(B+D)*(B^2+D^2), ?_⟩
  unfold B L
  grind

#print axioms first
#print axioms twice_odd
#print axioms four_multiple
#print axioms truncate
end Missing
