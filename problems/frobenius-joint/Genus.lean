import Std

/-! Summing the L-shaped Apéry set of arXiv:2612.38981, Proposition 2.3.
All sums and comparisons below are exact integer calculations. -/
namespace Gap

def sum (f : Int → Int) : Nat → Int
  | 0 => 0
  | n+1 => sum f n + f n

theorem linear (n : Nat) (x a : Int) :
    2 * sum (fun i => x + a*i) n = n * (2*x + (n-1 : Int)*a) := by
  induction n with
  | zero => simp [sum]
  | succ n ih =>
    rw [sum, Int.natCast_succ]
    grind

def rectangle (A B : Nat) (a b x : Int) :=
  sum (fun i => sum (fun j => x + a*i + b*j) B) A

private theorem double (A : Nat) (f : Int → Int) :
    2 * sum f A = sum (fun i => 2 * f i) A := by
  induction A with
  | zero => simp [sum]
  | succ n ih => rw [sum, sum]; grind

theorem twice_rectangle (A B : Nat) (a b x : Int) :
    2 * rectangle A B a b x = A * B * (2*x + (A-1 : Int)*a + (B-1 : Int)*b) := by
  rw [rectangle, double]
  have f : (fun i : Int => 2 * sum (fun j => x + a*i + b*j) B) =
      (fun i => B * (2*x + (B-1 : Int)*b) + (2*B*a)*i) := by
    funext i
    rw [linear]
    grind
  rw [f]
  have h := linear A (B * (2*x + (B-1 : Int)*b)) (2*B*a)
  grind

/-- Sum of the Apéry representatives, using the full rectangle minus
the upper right corner. The corner begins at weight q*c. -/
def aperySum (A B W Z : Nat) (a b c q : Int) :=
  rectangle A B a b 0 - rectangle W Z a b (q*c)

theorem doubled_sum (A B W Z : Nat) (a b c q : Int)
    (area : (A:Int)*B - (W:Int)*Z = c)
    (corner : ((A:Int)-W)*a + ((B:Int)-Z)*b = q*c) :
    2 * aperySum A B W Z a b c q =
      c * (A*a+B*b-a-b-q*W*Z) := by
  rw [aperySum, Int.mul_sub, twice_rectangle, twice_rectangle]
  have h := congrArg (fun t : Int => t * (A*a+B*b-a-b)) area
  have k := congrArg (fun t : Int => t * W * Z) corner
  grind

/-- Start with the classical Apéry genus identity and the source L-shape.
This computes twice the decrease in genus, with no division. -/
theorem genus_drop (A B W Z : Nat) (a b c q g : Int) (hc : 0 < c)
    (area : (A:Int)*B - (W:Int)*Z = c)
    (corner : ((A:Int)-W)*a + ((B:Int)-Z)*b = q*c)
    (genus : 2 * aperySum A B W Z a b c q = c*(2*g + c-1)) :
    (a-1)*(b-1)-2*g = a*b - A*a - B*b + c + q*W*Z := by
  have id := doubled_sum A B W Z a b c q area corner
  have eq : 2*g + c-1 = A*a+B*b-a-b-q*W*Z := by
    exact Int.eq_of_mul_eq_mul_left (by omega : c ≠ 0) (genus.symm.trans id)
  grind

/-- The difference between the Frobenius drop and twice the genus drop. -/
theorem discrepancy (A B W Z : Nat) (a b c q g F : Int) (hc : 0 < c)
    (area : (A:Int)*B - (W:Int)*Z = c)
    (corner : ((A:Int)-W)*a + ((B:Int)-Z)*b = q*c)
    (genus : 2 * aperySum A B W Z a b c q = c*(2*g + c-1))
    (frobenius : F = A*a+B*b-min (W*a) (Z*b)-a-b-c) :
    a*b-a-b-F - ((a-1)*(b-1)-2*g) = min (W*a) (Z*b) - q*W*Z := by
  rw [genus_drop A B W Z a b c q g hc area corner genus, frobenius]
  grind

theorem sharp (W Z a b q : Int) (hw : 0 < W) (hz : 0 < Z)
    (u : q*Z ≤ a) (v : q*W ≤ b) :
    0 ≤ min (W*a) (Z*b) - q*W*Z ∧
    (min (W*a) (Z*b) - q*W*Z = 0 ↔ q*Z = a ∨ q*W = b) := by
  have h : W*a - q*W*Z = W*(a-q*Z) := by grind
  have k : Z*b - q*W*Z = Z*(b-q*W) := by grind
  have h₁ := Int.mul_nonneg (by omega : 0 ≤ W) (by omega : 0 ≤ a-q*Z)
  have h₂ := Int.mul_nonneg (by omega : 0 ≤ Z) (by omega : 0 ≤ b-q*W)
  have h₃ := Int.mul_eq_zero (a := W) (b := a-q*Z)
  have h₄ := Int.mul_eq_zero (a := Z) (b := b-q*W)
  omega

#print axioms genus_drop
#print axioms discrepancy
#print axioms sharp
end Gap
