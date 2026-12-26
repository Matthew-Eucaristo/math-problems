import Std

/-! Threshold profiles for the Rajchgot defects. Ranks start at zero. -/
namespace RajProfiles

abbrev Word := List Nat
def liftAt (r x : Nat) := if x < r then x else x + 1
def back (r t : Nat) := if t ≤ r then t else t - 1
def put (r : Nat) (w : Word) := r :: w.map (liftAt r)

/-- Maximum length of a strictly increasing subsequence on letters ≥ t:
skip the first letter, or use it when eligible. -/
def lis (t : Nat) : Word → Nat
  | [] => 0
  | x :: w => if t ≤ x then max (lis t w) (lis (x+1) w + 1) else lis t w

def high (t : Nat) : Word → Nat
  | [] => 0
  | x :: w => (if t ≤ x then 1 else 0) + high t w

def rising (t : Nat) : Option Nat → Nat
  | none => 0
  | some x => if t ≤ x then 1 else 0

def asc : Word → Nat
  | [] => 0
  | x :: w => rising (x+1) w.head? + asc w

def scoreI : Word → Nat
  | [] => 0
  | x :: w => (high (x+1) w - lis (x+1) w) + scoreI w

def scoreJ : Word → Nat
  | [] => 0
  | x :: w => (asc (x :: w) - lis (x+1) w) + scoreJ w

theorem lis_mono (w : Word) (a b : Nat) (h : a ≤ b) : lis b w ≤ lis a w := by
  induction w with
  | nil => simp [lis]
  | cons x w ih => simp only [lis]; split <;> split <;> omega

theorem lis_step (w : Word) (t : Nat) : lis t w ≤ lis (t+1) w + 1 := by
  induction w with
  | nil => simp [lis]
  | cons x w ih =>
    simp only [lis]
    by_cases h : x = t
    · subst x; split <;> split <;> omega
    split <;> split <;> omega

theorem lis_bounds (w : Word) (t : Nat) :
    lis t w ≤ high t w ∧ lis t w ≤ rising t w.head? + asc w := by
  induction w generalizing t with
  | nil => simp [lis, high, asc, rising]
  | cons x w ih =>
    have ht := ih t
    have hx := ih (x+1)
    have hm : high (x+1) w ≤ high t w ∨ x < t := by
      by_cases h : x < t
      · exact .inr h
      left
      clear ih ht hx
      induction w with
      | nil => simp [high]
      | cons y w i => simp only [high]; split <;> split <;> omega
    have hr : rising t w.head? ≤ (if t ≤ x then 1 else 0) + rising (x+1) w.head? := by
      cases w.head? with
      | none => simp [rising]
      | some y => simp only [rising]; split <;> split <;> split <;> omega
    have hcons : rising t (some x) = (if t ≤ x then 1 else 0) := rfl
    simp only [lis, high, asc, List.head?_cons, hcons]
    split
    · rw [ite_eq_left (by assumption : t ≤ x)] at hr; omega
    · rw [ite_eq_right (by assumption : ¬t ≤ x)] at hr; omega

theorem lift_order (r t x : Nat) : t ≤ liftAt r x ↔ back r t ≤ x := by
  unfold liftAt back
  split <;> split <;> omega

theorem back_succ (r x : Nat) : back r (liftAt r x + 1) = x + 1 := by
  unfold back liftAt
  split <;> split <;> omega

theorem lift_profile (w : Word) (r t : Nat) :
    lis t (w.map (liftAt r)) = lis (back r t) w ∧
    high t (w.map (liftAt r)) = high (back r t) w ∧
    rising t (w.map (liftAt r)).head? = rising (back r t) w.head? := by
  induction w generalizing t with
  | nil => simp [lis, high, rising]
  | cons x w ih =>
    simp only [List.map_cons, lis, high, List.head?_cons, rising, lift_order,
      (ih t).1, (ih t).2.1, (ih (liftAt r x + 1)).1, back_succ, and_self]

theorem lift_scores (w : Word) (r : Nat) :
    asc (w.map (liftAt r)) = asc w ∧ scoreI (w.map (liftAt r)) = scoreI w ∧
    scoreJ (w.map (liftAt r)) = scoreJ w := by
  induction w with
  | nil => simp [asc, scoreI, scoreJ]
  | cons x w ih =>
    obtain ⟨a,b,c⟩ := lift_profile w r (liftAt r x + 1)
    rw [back_succ] at a b c
    simp only [List.map_cons, scoreI, scoreJ, asc, a,b,c,ih.1,ih.2.1,ih.2.2,and_self]

structure State where
  first : Option Nat
  ascents : Nat
  f : Nat → Nat
  count : Nat → Nat
  i : Nat
  j : Nat

def profile (w : Word) : State :=
  ⟨w.head?, asc w, fun t => lis t w, fun t => high t w, scoreI w, scoreJ w⟩

def step (s : State) (r : Nat) : State :=
  let a := rising r s.first + s.ascents
  ⟨some r, a,
    fun t => if t ≤ r then max (s.f t) (s.f r + 1) else s.f (t-1),
    fun t => (if t ≤ r then 1 else 0) + s.count (back r t),
    s.count r - s.f r + s.i, a - s.f r + s.j⟩

theorem prepend (w : Word) (r : Nat) :
    profile (put r w) = step (profile w) r := by
  have hr : back r (r+1) = r := by simp [back]
  obtain ⟨a,b,c⟩ := lift_profile w r (r+1)
  rw [hr] at a b c
  have hf : (fun t => lis t (put r w)) =
      (fun t => if t ≤ r then max (lis t w) (lis r w + 1) else lis (t-1) w) := by
    funext t
    simp only [put, lis, a, (lift_profile w r t).1, back]
    split <;> rfl
  have hh : (fun t => high t (put r w)) =
      (fun t => (if t ≤ r then 1 else 0) + high (back r t) w) := by
    funext t; simp only [put, high, (lift_profile w r t).2.1]
  unfold profile step
  rw [hf,hh]
  obtain ⟨d,e,f⟩ := lift_scores w r
  simp only [put, List.head?_cons, scoreI, scoreJ, asc, a,b,c,d,e,f]

def words : Nat → List Word
  | 0 => [[]]
  | n+1 => (words n).flatMap fun w => (List.range (n+1)).map fun r => put r w

def states : Nat → List State
  | 0 => [profile []]
  | n+1 => (states n).flatMap fun s => (List.range (n+1)).map (step s)

theorem enumeration (n : Nat) : (words n).map profile = states n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp [words, states, ← ih, List.map_flatMap, List.flatMap_map, Function.comp_def, prepend]

/-- Capping the input of a monotone update one unit beyond the
largest admissible cost does not change the capped output. -/
theorem clip_add (b x k : Nat) : min b (min b x + k) = min b (x+k) := by omega

theorem clip_I (k x y gap : Nat) :
    min (k+1) (min (min (k+1) x + 1) (gap + min (k+1) y)) =
    min (k+1) (min (x + 1) (gap + y)) := by omega

theorem clip_J (k x y a : Nat) (ok : y+a ≤ k+1) :
    min (k+2) (min (min (k+2) x + a) (min (k+2) y + a - 1)) =
    min (k+2) (min (x+a) (y+a-1)) := by
  rw [show min (k+2) y = y by omega]
  omega

/-- Nonnegative cost and update formulas, with x = f(t), y = f(r),
and t ≤ r. -/
theorem update_I (m t r x y : Nat) (a : t ≤ r) (b : x+t ≤ m) (c : y+r ≤ m) :
    m+1-t-max x (y+1) = min ((m-t-x)+1) ((r-t)+(m-r-y)) := by omega

theorem update_J (A x y a : Nat) (b : x ≤ A+1) (c : y ≤ A+a) (d : a ≤ 1) :
    A+a+1-max x (y+1) = min (A+1-x+a) (A+1-y+a-1) := by omega

#print axioms clip_add
#print axioms clip_I
#print axioms clip_J
#print axioms update_I
#print axioms update_J
#print axioms lis_mono
#print axioms lis_bounds
#print axioms lis_step
#print axioms prepend
#print axioms enumeration
end RajProfiles
