import Std

namespace ParityBounds

-- (a,0,0) stands for [0;a]. Otherwise read [0;a,n,m].
abbrev Start := Nat × Nat × Nat
abbrev Row := Start × Start × Nat

def legal : Start → Bool
  | (a,n,m) => a > 0 && ((n == 0 && m == 0) || (n ≥ 5 && m > 0))

-- Value at tail zero, scale, and shape of the decreasing map.
def data : Start → Rat × Rat × Rat
  | (a,n,m) =>
    let q : Rat := ((a*n+1)*m+a : Nat)
    (↑(n*m+1) / q, 1 / (q*q), ↑(a*n+1) / q)

def bounds : Row → Rat × Rat
  | (a,b,j) =>
    let (u,s,h) := data a
    let (v,p,k) := data b
    let q : Rat := ((a.1*a.2.1+1)*a.2.2+a.1 : Nat)
    let z : Rat := ((b.1*b.2.1+1)*b.2.2+b.1 : Nat)
    let w := min (s/(5+h)) (max ((6+h)*p/(6+k)) (1/(3*q*z)))
    let endpt := u+v-j
    (endpt-w,endpt)

def check (stop : Rat) : Rat → List Row → Bool
  | x, [] => decide (stop ≤ x)
  | x, r :: rs =>
    legal r.1 && legal r.2.1 && decide ((bounds r).1 ≤ x) &&
    decide (x < (bounds r).2) && check stop (bounds r).2 rs

-- A half-open cover. A point equal to a right endpoint is passed on.
theorem sound {stop x t : Rat} {rs : List Row}
    (cert : check stop x rs = true) (lo : x ≤ t) (hi : t < stop) :
    ∃ r ∈ rs, legal r.1 = true ∧ legal r.2.1 = true ∧
        (bounds r).1 ≤ t ∧ t < (bounds r).2 := by
  induction rs generalizing x with
  | nil =>
    simp only [check, decide_eq_true_eq] at cert
    exact False.elim ((Rat.not_lt.mpr (Rat.le_trans cert lo)) hi)
  | cons r rs ih =>
    simp only [check, Bool.and_eq_true, decide_eq_true_eq] at cert
    obtain ⟨⟨⟨⟨ha,hb⟩,hl⟩,_⟩,next⟩ := cert
    by_cases ok : t < (bounds r).2
    · exact ⟨r,.head _,ha,hb,Rat.le_trans hl lo,ok⟩
    · obtain ⟨s,mem,hs⟩ := ih next (Rat.not_lt.mp ok)
      exact ⟨s,.tail _ mem,hs⟩

def bridge : List Row := [
    ((1,0,0),(2,0,0),1) ]

def chain : List Row := [
    ((2,0,0),(5,0,0),0),
    ((1,5,1),(1,5,2),1),
    ((2,5,1),(4,7,1),0),
    ((1,6,2),(1,5,6),1),
    ((2,5,1),(4,8,1),0),
    ((2,0,0),(4,0,0),0),
    ((1,5,1),(1,8,2),1),
    ((1,7,1),(1,6,3),1),
    ((1,6,1),(1,7,4),1),
    ((1,5,1),(1,8,1),1),
    ((1,5,2),(1,10,3),1),
    ((1,10,1),(1,5,3),1),
    ((1,6,2),(1,8,3),1),
    ((1,5,1),(1,9,2),1),
    ((1,6,1),(1,7,1),1),
    ((1,5,1),(1,9,1),1),
    ((1,6,1),(1,8,4),1),
    ((1,6,1),(1,8,3),1),
    ((1,6,1),(1,8,2),1),
    ((1,7,1),(1,7,2),1),
    ((1,5,1),(1,10,1),1),
    ((1,6,1),(1,8,1),1),
    ((1,5,1),(1,11,3),1),
    ((1,7,1),(1,7,1),1),
    ((1,5,1),(1,11,1),1),
    ((2,6,1),(3,5,2),0),
    ((1,8,1),(1,7,2),1),
    ((1,5,1),(1,12,1),1),
    ((1,6,1),(1,10,3),1),
    ((3,0,0),(2,5,1),0),
    ((2,0,0),(3,0,0),0),
    ((1,0,0),(1,0,0),1) ]

set_option maxRecDepth 8192
set_option maxHeartbeats 2000000
theorem mid : check (1/2) (1/3) bridge = true := by decide +kernel
theorem upper : check 1 (2/3) chain = true := by decide +kernel

#print axioms sound
#print axioms mid
#print axioms upper

-- R and P are the scales divided by the current unpaid amount.
-- The active side takes digit n, d = n+1+h and f = d-R.
section
variable {K : Type} [Lean.Grind.Field K] [LE K] [LT K]
  [Std.IsLinearOrder K] [Std.LawfulOrderLT K] [Lean.Grind.OrderedRing K]

theorem carry {r h H d R P : K}
    (rpos : 0 < r) (hp : 0 ≤ H) (dp : 1 ≤ d)
    (digit : d-1 ≤ R)
    (base : r+1+h ≤ d)
    (state : r ≤ H*(r+h)) (other : H ≤ P) :
    r ≤ H*(d-1) ∧ (r+H)*(d-R) ≤ P*d ∧ (d-1)*(d-R) ≤ R := by
  have step : r ≤ H*(d-1) := by
    have a : 0 ≤ H * (d-1-(r+h)) := Lean.Grind.OrderedRing.mul_nonneg (by grind) (by grind)
    grind
  have a : 0 ≤ (r+H) * (1-(d-R)) := Lean.Grind.OrderedRing.mul_nonneg (by grind) (by grind)
  have b : 0 ≤ (P-H) * d := Lean.Grind.OrderedRing.mul_nonneg (by grind) (by grind)
  have c : 0 ≤ (d-1) * (1-(d-R)) := Lean.Grind.OrderedRing.mul_nonneg (by grind) (by grind)
  exact ⟨step, by grind, by grind⟩

#print axioms carry
end
end ParityBounds
