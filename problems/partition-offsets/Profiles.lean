import Std

/-! Profile arithmetic of Conjecture 6.1. Put e=1 for a square and e=0 for
a product. The two signed offsets i and j sum to -e. -/
namespace Offset

structure Profile (e k h : Int) where
  i : Int
  j : Int
  r : Int
  family : e = 0 ∨ e = 1
  level : k ≥ h + e
  balance : i + j = -e
  cost : r = h + i*j
  nonneg : r ≥ 0

namespace Profile
variable {e k h : Int}
def a (p : Profile e k h) := k + p.i
def b (p : Profile e k h) := k + p.j

def swap (p : Profile e k h) : Profile e k h :=
  ⟨p.j,p.i,p.r,p.family,p.level,by have := p.balance; omega,by rw [Int.mul_comm, p.cost],p.nonneg⟩

theorem slack (p : Profile e k h) :
    p.a - p.r = k - h - e + (p.i+1)*(p.i+e) := by
  have hj : p.j = -e - p.i := by have := p.balance; omega
  rw [a, p.cost, hj]
  grind

theorem positions (p : Profile e k h) :
    p.r ≤ p.a ∧
    (p.r = p.a ↔ k = h+e ∧ (p.i = -1 ∨ p.i = -e)) := by
  have hi : 0 ≤ (p.i+1)*(p.i+e) := by
    have := p.family
    by_cases u : p.i < 0
    · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
    · exact Int.mul_nonneg (by omega) (by omega)
  have zero : (p.i+1)*(p.i+e) = 0 ↔ (p.i = -1 ∨ p.i = -e) := by
    rw [Int.mul_eq_zero]; omega
  have := p.slack
  have := p.level
  omega

theorem bounds (p : Profile e k h) :
    p.r ≤ p.a ∧ p.r ≤ p.b := ⟨p.positions.1, p.swap.positions.1⟩

theorem strict (p : Profile e k h) (hk : k > h + e) :
    p.r < p.a ∧ p.r < p.b := by
  have left := p.positions
  have right := p.swap.positions
  change _ ≤ p.b ∧ (p.r = p.b ↔ _) at right
  change p.r ≤ p.b ∧ _ at right
  omega

def twiceT (a : Int) := a*(a+1)

theorem total (p : Profile e k h) :
    twiceT p.a + twiceT p.b + 2*p.r = 2*(k*(k+1-e)+h) := by
  have hj : p.j = -e - p.i := by have := p.balance; omega
  unfold twiceT a b
  rw [p.cost, hj]
  rcases p.family with rfl | rfl <;> grind

theorem stair_gap {a c : Int} (hc : 0 ≤ c) (ha : c < a) :
    2*(c+1) ≤ twiceT a - twiceT c ∧
    (twiceT a - twiceT c ≤ 2*(c+1) → a = c+1) := by
  have id : twiceT a - twiceT c - 2*(c+1) = (a-c-1)*(a+c+2) := by
    unfold twiceT
    grind
  by_cases h : a = c+1
  · have : a-c-1 = 0 := by omega
    rw [this, Int.zero_mul] at id
    omega
  · have := Int.mul_pos (a := a-c-1) (b := a+c+2) (by omega) (by omega)
    omega

/-- In different profiles the first component sizes must differ by at most one.
Here x and y are the residual weights in the two first components. -/
def close (p q : Profile e k h) (x y : Int) :=
  0 ≤ x ∧ x ≤ p.r ∧ 0 ≤ y ∧ y ≤ q.r ∧
    twiceT p.a + 2*x ≤ twiceT q.a + 2*y + 2

/-- The only possible orientation with p.a > q.a. -/
theorem crossing (p q : Profile e k h) (lt : q.a < p.a) (x y : Int) :
    close p q x y ↔
      p.a = q.a+1 ∧ q.b = p.b+1 ∧ x = 0 ∧ y = q.r ∧ p.r = p.b ∧ q.r = q.a := by
  have hp := p.bounds
  have hq := q.bounds
  have xp := p.nonneg
  have xq := q.nonneg
  have eq : p.a + p.b = q.a + q.b := by
    have := p.balance
    have := q.balance
    unfold a b
    omega
  have ea := stair_gap (a := p.a) (c := q.a) (by omega) lt
  have eb := stair_gap (a := q.b) (c := p.b) (by omega) (by omega)
  have E := p.total
  have F := q.total
  unfold close
  constructor
  · intro
    omega
  · rintro ⟨l,_,_,_,_,_⟩
    have d : twiceT p.a - twiceT q.a = 2*(q.a+1) := by
      rw [l]
      unfold twiceT
      grind
    omega

theorem cross_indices (p q : Profile e k h) (lt : q.a < p.a) (x y : Int) :
    close p q x y ↔
      k = h+e ∧ (p.i = 0 ∨ p.i = 1-e) ∧ q.i = p.i-1 ∧ x = 0 ∧ y = q.r := by
  rw [crossing _ _ lt]
  have hp : p.r = p.b ↔ k = h+e ∧ (p.j = -1 ∨ p.j = -e) := p.swap.positions.2
  have hq := q.positions.2
  have := p.balance
  have := q.balance
  unfold a b at *
  omega

theorem no_crossing (p q : Profile e k h) (stable : k > h+e) (lt : q.a < p.a)
    (x y : Int) : ¬close p q x y := by
  rw [cross_indices p q lt]
  omega

/-- The shift in k does not change admissible offsets or residual weights. -/
def move (p : Profile e k h) (l : Int) (hl : l ≥ h+e) : Profile e l h :=
  ⟨p.i,p.j,p.r,p.family,hl,p.balance,p.cost,p.nonneg⟩

theorem inverse (p : Profile e k h) (l : Int) (hl : l ≥ h+e) :
    (p.move l hl).move k p.level = p := rfl
end Profile

/-- Count pairs of nonconsecutive gap positions among 0,...,s. -/
def missing : Nat → Nat
  | 0 => 0
  | s+1 => missing s + s

theorem twice_missing (s : Nat) : 2*(missing s : Int) = (s:Int)*(s-1 : Int) := by
  induction s with
  | zero => decide
  | succ s ih =>
    simp only [missing, Int.natCast_add, Int.natCast_succ]
    grind

/-- For a cross-profile edge, choose a corner from each of the two staircases. -/
def choices (a b : Int) := a*(b+1)

/-- At k=h+1 there are two saturated components, both of side h, and
one profile crossing from (h+1,h) to (h,h+1). -/
theorem square_jump (h : Nat) :
    2*(missing h : Int) + choices (h+1) h = 2*(h:Int)*h + h + 1 := by
  rw [twice_missing]
  unfold choices
  grind

/-- At k=h the central profile contributes twice and the two neighboring
profiles once each. The cross-profile rectangles have transposed dimensions. -/
theorem product_jump (h : Nat) (hh : 1 ≤ h) :
    2*(missing h : Int) + 2*(missing (h-1) : Int) +
      choices (h+1) (h-1) + choices h h = 4*(h:Int)*h - 2*h + 2 := by
  rw [twice_missing, twice_missing, Int.ofNat_sub hh]
  unfold choices
  grind

#print axioms Profile.positions
#print axioms Profile.crossing
#print axioms Profile.cross_indices
#print axioms Profile.no_crossing
#print axioms Profile.inverse
#print axioms square_jump
#print axioms product_jump
end Offset
