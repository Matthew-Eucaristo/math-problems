import Std
namespace InvariantTrees

/-- A competitor moving at least three vertices has exponent at most n-4. -/
theorem powers (n f h : Nat) (hn : 7 ≤ n) (hf : f+3 ≤ n)
    (count : f+2*h ≤ n) : f-2+h ≤ n-4 := by omega

/-- For n at least 100, x = (n-2)(n-6) and the elementary exponential
    estimate give (n-3)(1-16/x)/81 > 1. -/
theorem margin (n x : Nat) (hn : 100 ≤ n) (hx : 9000 ≤ x) :
    81*x < (n-3)*(x-16) := by
  have := Nat.mul_le_mul_right (x-16) (show 97 ≤ n-3 by omega)
  omega

def squareLower (n : Nat) : Nat :=
  (n-3)^2 * ((n-2)*(n-6))^(n-4)

def coarse (n f : Nat) : Nat :=
  f^(f-2) * n^((n-f)/2)

def testAt (n : Nat) : Bool :=
  (List.range (n-2)).all fun f => decide ((coarse n f)^2 < squareLower n)

set_option maxRecDepth 50000 in
set_option maxHeartbeats 3000000 in
theorem intermediate : ((List.range 91).all fun i => testAt (i+9)) = true := by
  decide +kernel

#print axioms powers
#print axioms margin
#print axioms intermediate
/-- a,b,c encode edges 01,02,12 on three fixed vertices and x,y,z encode
    their adjacency to the swapped pair. The three clauses preclude each
    transposition among the fixed vertices. -/
def rigid (a b c x y z : Bool) : Bool :=
  (b != c || x != y) && (a != c || x != z) && (a != b || y != z)

def count (a b c x y z : Bool) : Nat :=
  ((a && b).toNat + (a && c).toNat + (b && c).toNat) *
    (x.toNat + y.toNat + z.toNat)

theorem orderFive : ∀ a b c x y z : Bool,
    rigid a b c x y z = true → count a b c x y z ≤ 2 := by
  decide +kernel

#print axioms orderFive
end InvariantTrees
