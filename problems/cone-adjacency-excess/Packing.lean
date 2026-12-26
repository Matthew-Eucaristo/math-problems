import Std
namespace Packing

/-- If endpoint u is counted in addition to the symmetric difference,
    it is present in the intersection, as is v when counted. -/
theorem disjointFour (x y i e : Nat)
    (sizes : x ≤ 2 ∧ y ≤ 2) (endpoints : e ≤ i)
    (dist : 4 + 2*i ≤ x+y+e) :
    x = 2 ∧ y = 2 ∧ i = 0 := by omega

theorem overlapFive (x y i e : Nat)
    (sizes : x ≤ 3 ∧ y ≤ 3) (endpoints : e ≤ i)
    (dist : 5 + 2*i ≤ x+y+e) (hit : 0 < i) :
    x = 3 ∧ y = 3 ∧ i = 1 ∧ e = 1 := by omega

theorem shortFive (x y i e : Nat)
    (sizes : x ≤ 2 ∧ y ≤ 3) (endpoints : e ≤ i)
    (dist : 5 + 2*i ≤ x+y+e) :
    x = 2 ∧ y = 3 ∧ i = 0 := by omega

theorem orderEleven (n s t : Nat) (order : n ≤ 11)
    (packing : 2*t ≤ s) (repair : t+1 ≥ 5)
    (size : s+5 ≤ n+1) : False := by omega

#print axioms disjointFour
#print axioms overlapFive
#print axioms shortFive
#print axioms orderEleven
end Packing
