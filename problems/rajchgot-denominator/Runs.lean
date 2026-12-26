import Std

/-!
Invariance of both Rajchgot defects under duplicating a protected letter.
Use arbitrary natural labels. Only strict comparisons between letters matter.
-/
namespace Rajchgot

/-- Number of terms after the first in a longest increasing subsequence
that starts at x. Skip the next letter, or take it if it is larger. -/
def extend (x : Nat) : List Nat → Nat
  | [] => 0
  | y :: s => if x < y then max (1 + extend y s) (extend x s) else extend x s

def larger (x : Nat) : List Nat → Nat
  | [] => 0
  | y :: s => (if x < y then 1 else 0) + larger x s

def ascents (x : Nat) : List Nat → Nat
  | [] => 0
  | y :: s => (if x < y then 1 else 0) + ascents y s

inductive Defect where
  | inv
  | maj

def contribution (d : Defect) (x : Nat) (s : List Nat) : Nat :=
  (match d with
    | .inv => larger x s
    | .maj => ascents x s) - extend x s

def score (d : Defect) : List Nat → Nat
  | [] => 0
  | x :: s => contribution d x s + score d s

/-- Consecutive protected letters descend and have identical comparisons
to every value following the pair. k includes the first letter. -/
inductive Block : Nat → List Nat → Nat → Prop
  | one (x : Nat) (s : List Nat) : Block x s 1
  | more {x y k : Nat} {s : List Nat} (lt : y < x)
    (same : ∀ z ∈ s, x < z ↔ y < z) (rest : Block y s k) : Block x (y :: s) (k+1)

variable {x y k : Nat} {s : List Nat}

theorem compare (same : ∀ z ∈ s, x < z ↔ y < z) :
    extend x s = extend y s ∧ larger x s = larger y s := by
  induction s with
  | nil => simp [extend,larger]
  | cons z s ih =>
    obtain ⟨he,hl⟩ := ih (fun t ht => same t (by simp [ht]))
    simp only [extend, larger, he, hl, same z (by simp), and_self]

theorem twins (d : Defect) (lt : y < x) (same : ∀ z ∈ s, x < z ↔ y < z) :
    contribution d x (y :: s) = contribution d y s := by
  obtain ⟨he,hl⟩ := compare same
  cases d <;> simp [contribution, extend, larger, ascents, Nat.not_lt_of_ge (Nat.le_of_lt lt), he, hl]

theorem cost_bound (d : Defect) (b : Block y s k) :
    k * contribution d y s ≤ score d (y :: s) := by
  induction b with
  | one => simp [score]
  | more lt same _ ih =>
    rw [score,twins d lt same,Nat.succ_mul]
    omega

theorem cost_zero (d : Defect) (b : Block y s k) (cheap : score d (y :: s) < k) :
    contribution d y s = 0 := by
  by_cases h : contribution d y s = 0
  · exact h
  have g : k * 1 ≤ k * contribution d y s := Nat.mul_le_mul_left k (by omega)
  have := cost_bound d b
  omega

theorem before (lt : y < x) {p : List Nat} (early : ∀ t ∈ p, x < t)
    {z : Nat} (hz : x < z) :
    extend z (p ++ x :: y :: s) = extend z (p ++ y :: s) ∧
    larger z (p ++ x :: y :: s) = larger z (p ++ y :: s) ∧
    ascents z (p ++ x :: y :: s) = ascents z (p ++ y :: s) := by
  induction p generalizing z with
  | nil =>
    simp [extend, larger, ascents, show ¬z < x by omega,
      show ¬z < y by omega, show ¬x < y by omega]
  | cons w p ih =>
    have ep : ∀ t ∈ p, x < t := fun t ht => early t (by simp [ht])
    obtain ⟨ez,lz,_⟩ := ih ep hz
    obtain ⟨ew,_,aw⟩ := ih ep (early w (by simp))
    simp only [List.cons_append, extend, larger, ascents, ez, lz, ew, aw, and_self]

theorem duplicate (d : Defect) (lt : y < x) (same : ∀ z ∈ s, x < z ↔ y < z)
    {p : List Nat} (early : ∀ t ∈ p, x < t) :
    score d (p ++ x :: y :: s) = score d (p ++ y :: s) + contribution d y s := by
  induction p with
  | nil =>
    simp only [List.nil_append,score,twins d lt same]
    omega
  | cons w p ih =>
    have ep : ∀ t ∈ p, x < t := fun t ht => early t (by simp [ht])
    obtain ⟨ew,lw,aw⟩ := before (s := s) lt ep (early w (by simp))
    have hw : contribution d w (p ++ x :: y :: s) = contribution d w (p ++ y :: s) := by
      cases d <;> simp only [contribution,ew,lw,aw]
    simp only [List.cons_append,score,hw,ih ep,Nat.add_assoc]

theorem suffix_le (d : Defect) (p t : List Nat) :
    score d t ≤ score d (p ++ t) := by
  induction p with
  | nil => simp
  | cons _ _ ih =>
    rw [List.cons_append,score]
    omega

/-- If the length of a protected block exceeds the available defect,
adding a twin at the front preserves that defect. The same equality
can be read backwards to remove the twin. -/
theorem run_invariance (d : Defect) (lt : y < x) (same : ∀ z ∈ s, x < z ↔ y < z)
    {p : List Nat} (early : ∀ t ∈ p, x < t) (b : Block y s k)
    (budget : score d (p ++ y :: s) < k) :
    score d (p ++ x :: y :: s) = score d (p ++ y :: s) := by
  have h := Nat.lt_of_le_of_lt (suffix_le d p (y :: s)) budget
  rw [duplicate d lt same early,cost_zero d b h,Nat.add_zero]

/-- Increasing the starting value can only remove larger letters. -/
theorem larger_mono (s : List Nat) (h : x ≤ y) : larger y s ≤ larger x s := by
  induction s with
  | nil => exact Nat.le_refl _
  | cons z s ih =>
    simp only [larger]
    split <;> split <;> omega

theorem extend_le (x : Nat) (s : List Nat) : extend x s ≤ larger x s := by
  induction s generalizing x with
  | nil => exact Nat.le_refl _
  | cons z s ih =>
    have a := ih x
    have b := ih z
    simp only [extend,larger]
    split
    next h =>
      have := larger_mono s (Nat.le_of_lt h)
      omega
    next => omega

theorem extend_skip {u : List Nat} (h : ∀ z ∈ u, z < x) (s : List Nat) :
    extend x (u ++ s) = extend x s := by
  induction u with
  | nil => rfl
  | cons z u ih =>
    have hz : ¬ x < z := by have := h z (by simp); omega
    simp only [List.cons_append,extend,ite_eq_right hz,ih (fun w hw => h w (by simp [hw]))]

variable {u v : List Nat} {M m : Nat}

/-- In u, M, v, y, no low letter of v can follow x in an increasing
subsequence. Using y instead of the record M cannot improve the length. -/
theorem record_bound (hx : x < M) (hy : y < M)
    (hi : ∀ z ∈ u, z < M) (lo : ∀ z ∈ v, z < x) :
    extend x (u ++ M :: (v ++ [y])) ≤ larger x (u ++ [M]) := by
  induction u generalizing x with
  | nil =>
    have loM : ∀ z ∈ v, z < M := fun z hz => Nat.lt_trans (lo z hz) hx
    simp only [List.nil_append,extend,larger,ite_eq_left hx,extend_skip lo,extend_skip loM]
    split <;> split <;> omega
  | cons z u ih =>
    have hM : z < M := hi z (by simp)
    have hi' : ∀ t ∈ u, t < M := fun t ht => hi t (by simp [ht])
    have a := ih hx hi' lo
    simp only [List.cons_append,extend,larger]
    split
    next h =>
      have b := ih hM hi' (fun t ht => Nat.lt_trans (lo t ht) h)
      have c := larger_mono (u ++ [M]) (Nat.le_of_lt h)
      omega
    next => omega

theorem larger_append (x : Nat) (s t : List Nat) :
    larger x (s ++ t) = larger x s + larger x t := by
  induction s with
  | nil => simp [larger]
  | cons z s ih => simp [larger, ih, Nat.add_assoc]

theorem record_charge (h : x < y) (hy : y < M)
    (hi : ∀ z ∈ u, z < M) (lo : ∀ z ∈ v, z < x) :
    1 ≤ contribution .inv x (u ++ M :: (v ++ [y])) := by
  have a := record_bound (Nat.lt_trans h hy) hy hi lo
  unfold contribution
  simp only [larger_append, larger, ite_eq_left h] at a ⊢
  omega

def below (m : Nat) : List Nat → Nat
  | [] => 0
  | z :: t => (if z < m then 1 else 0) + below m t

/-- Of the letters before the special y, count separately the ones
below m and above y. Charge every other old letter to its I defect. -/
theorem record_count (hy : y < M)
    (hi : ∀ z ∈ u, z < M ∧ z ≠ y) (lo : ∀ z ∈ v, z < m) :
    u.length + 1 ≤ score .inv (u ++ M :: (v ++ [y])) + below m u + larger y (u ++ [M]) := by
  induction u with
  | nil => simp [larger,below,hy]
  | cons z u ih =>
    have hz := hi z (by simp)
    have hi' : ∀ t ∈ u, t < M ∧ t ≠ y := fun t ht => hi t (by simp [ht])
    have a := ih hi'
    rw [List.length_cons,List.cons_append,score,below,List.cons_append,larger]
    split
    next => omega
    next h =>
      split
      next => omega
      next =>
        have b := record_charge (x := z) (u := u) (v := v) (by omega) hy
          (fun t ht => (hi' t ht).1) (fun t ht => by have := lo t ht; omega)
        omega

/-- The record M is at position |u|+1. The intervening lower letters v
lie below m, with at most i old exceptions below m. A special y has
at most j larger old letters. -/
theorem record_cutoff {i j : Nat} (hy : y < M)
    (hi : ∀ z ∈ u, z < M ∧ z ≠ y) (lo : ∀ z ∈ v, z < m)
    (exceptional : below m u ≤ i) (rank : larger y (u ++ [M]) ≤ j)
    (budget : score .inv (u ++ M :: (v ++ [y])) ≤ i) :
    u.length + 1 ≤ 2*i+j := by
  have := record_count hy hi lo
  omega


/-- Witnesses for taking r more strictly increasing letters after x,
in their original order. -/
inductive Takes : Nat → List Nat → Nat → Prop
  | nil (x : Nat) : Takes x [] 0
  | skip {x y r : Nat} {t : List Nat} (h : Takes x t r) : Takes x (y :: t) r
  | take {x y r : Nat} {t : List Nat} (lt : x < y) (h : Takes y t r) :
      Takes x (y :: t) (1+r)

theorem longest (x : Nat) (s : List Nat) :
    Takes x s (extend x s) ∧ ∀ r, Takes x s r → r ≤ extend x s := by
  induction s generalizing x with
  | nil =>
    exact ⟨.nil _, fun r hr => by cases hr; exact Nat.le_refl _⟩
  | cons z s ih =>
    obtain ⟨hx, bx⟩ := ih x
    obtain ⟨hz, bz⟩ := ih z
    constructor
    · rw [extend]
      split
      next h =>
        by_cases he : extend x s ≤ 1 + extend z s
        · rw [Nat.max_eq_left he]
          exact .take h hz
        · rw [Nat.max_eq_right (by omega)]
          exact .skip hx
      next => exact .skip hx
    · intro r hr
      rw [extend]
      cases hr with
      | skip h =>
        have := bx _ h
        split <;> omega
      | take lt h =>
        have := bz _ h
        split <;> omega

theorem extend_le_ascents (x : Nat) (s : List Nat) : extend x s ≤ ascents x s := by
  induction s generalizing x with
  | nil => exact Nat.le_refl _
  | cons z s ih =>
    have h : ascents x s ≤ (if x < z then 1 else 0) + ascents z s := by
      cases s with
      | nil => simp [ascents]
      | cons w t =>
        simp only [ascents]
        split <;> split <;> split <;> omega
    have a := ih x
    have b := ih z
    simp only [extend, ascents]
    by_cases hz : x < z <;> simp [hz] at h ⊢ <;> omega

/-- For distinct letters, length minus the number of later larger
letters counts inversions starting here. Length minus the number of
ascents counts descents in this suffix, giving the major code. -/
def code (d : Defect) (x : Nat) (s : List Nat) : Nat :=
  s.length - (match d with
    | .inv => larger x s
    | .maj => ascents x s)

def index (d : Defect) : List Nat → Nat
  | [] => 0
  | x :: s => code d x s + index d s

def raj : List Nat → Nat
  | [] => 0
  | x :: s => (s.length - extend x s) + raj s

theorem score_spec (d : Defect) (s : List Nat) : score d s + index d s = raj s := by
  induction s with
  | nil => rfl
  | cons x t ih =>
    have len : ∀ z, larger z t ≤ t.length ∧ ascents z t ≤ t.length := by
      clear ih
      induction t with
      | nil => intro z; simp [larger,ascents]
      | cons w t hi =>
        intro z
        have a := hi z
        have b := hi w
        simp only [larger,ascents,List.length_cons]
        split <;> omega
    have hc := len x
    have hi := extend_le x t
    have hj := extend_le_ascents x t
    rw [score,index,raj,← ih]
    cases d <;> simp only [contribution,code] <;> omega


/- Append comparisons. Relabel an old permutation and its extension on
the same alphabet so the extension simply appends y. -/

theorem final_ascent (x a y : Nat) (s : List Nat) :
    ascents x (s ++ [a,y]) = ascents x (s ++ [a]) + (if a < y then 1 else 0) := by
  induction s generalizing x with
  | nil => simp [ascents]
  | cons z s ih => simp [ascents, ih, Nat.add_assoc]

theorem extend_lower (x : Nat) (s : List Nat) {a : Nat} (ha : y < a) :
    extend x (s ++ [a,y]) = extend x (s ++ [a]) := by
  induction s generalizing x with
  | nil =>
    simp only [List.nil_append,extend,ite_eq_right (show ¬a < y by omega)]
    split <;> split <;> omega
  | cons z s ih => simp [extend,ih]

theorem lower_rule (u : List Nat) {a : Nat} (ha : y < a) :
    score .inv (u ++ [a,y]) = score .inv (u ++ [a]) + below y u ∧
    score .maj (u ++ [a,y]) = score .maj (u ++ [a]) := by
  induction u with
  | nil =>
    simp [score,contribution,extend,ascents,larger,below,show ¬a < y by omega]
  | cons z u ih =>
    have b := extend_le z (u ++ [a])
    have he := extend_lower z u ha
    have hc := final_ascent z a y u
    have hl : larger z (u ++ [a,y]) = larger z (u ++ [a]) + (if z < y then 1 else 0) := by
      simp [larger_append,larger,Nat.add_assoc]
    simp only [List.cons_append,score,contribution,below,hl,he,hc,
      ite_eq_right (show ¬a < y by omega)]
    omega

theorem maximum_step {z : Nat} (hz : z < y) (h : ∀ t ∈ s, t < y) :
    extend z (s ++ [y]) = extend z s + 1 ∧
    ascents z (s ++ [y]) = ascents z s + 1 := by
  induction s generalizing z with
  | nil => simp [extend,ascents,hz]
  | cons w t ih =>
    have ht : ∀ a ∈ t, a < y := fun a ha => h a (by simp [ha])
    obtain ⟨ez,_⟩ := ih hz ht
    obtain ⟨ew,aw⟩ := ih (h w (by simp)) ht
    simp only [List.cons_append,extend,ascents,ez,ew,aw]
    split <;> omega

theorem maximum_rule (d : Defect) (h : ∀ t ∈ s, t < y) :
    score d (s ++ [y]) = score d s := by
  induction s with
  | nil => cases d <;> simp [score,contribution,extend,ascents,larger]
  | cons z s ih =>
    have ht : ∀ a ∈ s, a < y := fun a ha => h a (by simp [ha])
    have hz := h z (by simp)
    obtain ⟨ez,az⟩ := maximum_step hz ht
    rw [List.cons_append,score,score,ih ht]
    cases d <;> simp [contribution, ez, az, larger_append, larger, hz]

theorem growth (x y : Nat) (s : List Nat) :
    extend x (s ++ [y]) ≤ extend x s + (if x < y then 1 else 0) := by
  induction s generalizing x with
  | nil => simp [extend]
  | cons z s ih =>
    have a := ih x
    have b := ih z
    simp only [List.cons_append, extend]
    by_cases hx : x < y <;> by_cases hz : z < y <;>
      simp [hx,hz] at a b ⊢ <;> split <;> omega

theorem upper_rule (u : List Nat) {a : Nat} (ha : a < y) :
    score .maj (u ++ [a]) + larger y (u ++ [a]) ≤ score .maj (u ++ [a,y]) := by
  induction u with
  | nil => simp [score, contribution, ascents, larger, extend, ha, show ¬y < a by omega]
  | cons z u ih =>
    have b := extend_le_ascents z (u ++ [a])
    have g := growth z y (u ++ [a])
    rw [show (u ++ [a]) ++ [y] = u ++ [a,y] by simp] at g
    simp only [List.cons_append,score,contribution,larger,final_ascent,ite_eq_left ha]
    by_cases hy : z < y <;> by_cases hz : y < z <;> simp [hy, hz] at g ⊢ <;> omega

#print axioms run_invariance
#print axioms record_cutoff
#print axioms longest
#print axioms score_spec
#print axioms lower_rule
#print axioms maximum_rule
#print axioms upper_rule

end Rajchgot
