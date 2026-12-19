import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith

namespace Reversal

abbrev V := Fin 10
abbrev Network := V → V → Bool

def vertices : List V := List.finRange 10

def link (i j : V) : Bool :=
  if i == j then false
  else if i.val < 6 ∧ j.val < 6 then (i.val + 3) % 6 == j.val
  else i.val % 2 == j.val % 2

def walk (a : Network) (t : V) : V → List V → Bool
  | s, [] => a s t
  | s, i :: rest => a s i && walk a t i rest

def isShortest (a : Network) (s t : V) (p : List V) : Prop :=
  walk a t s p ∧ ∀ q, walk a t s q → p.length ≤ q.length

def first (a : Network) (s t : V) : List (List V) :=
  (vertices.filter fun i => a s i && a i t).map fun i => [i]

def second (a : Network) (s t : V) : List (List V) :=
  vertices.flatMap fun i =>
    if a s i then (vertices.filter fun j => a i j && a j t).map fun j => [i,j]
    else []

def paths (a : Network) (s t : V) : List (List V) :=
  if a s t then [[]] else if (first a s t).isEmpty then second a s t else first a s t

theorem has_all (i : V) : i ∈ vertices := by simp [vertices]

theorem mem_first {a : Network} {s t : V} {p : List V} :
    p ∈ first a s t ↔ walk a t s p ∧ p.length = 1 := by
  cases p with
  | nil => simp [first]
  | cons i q =>
    cases q <;> simp [first,walk,has_all]

theorem mem_second {a : Network} {s t : V} {p : List V} :
    p ∈ second a s t ↔ walk a t s p ∧ p.length = 2 := by
  have key : p ∈ second a s t ↔
      ∃ i j, a s i ∧ a i j ∧ a j t ∧ [i,j] = p := by
    simp only [second,List.mem_flatMap,has_all,true_and]
    apply exists_congr
    intro i
    split <;> simp_all [has_all]
    tauto
  rw [key]
  cases p with
  | nil => simp
  | cons i q =>
    cases q with
    | nil => simp
    | cons j r =>
      cases r <;> simp [walk]

theorem by_length (a : Network) (s t : V) :
    ∃ k ≤ 2, (∀ p, p ∈ paths a s t ↔ walk a t s p ∧ p.length = k) ∧
      ∀ p, walk a t s p → k ≤ p.length := by
  unfold paths
  split
  next h =>
    refine ⟨0,by decide,?_,fun _ _ => Nat.zero_le _⟩
    intro p
    cases p <;> simp [walk,h]
  next h =>
    split
    next h' =>
      refine ⟨2,by decide,fun _ => mem_second,?_⟩
      rintro (_ | ⟨i, _ | ⟨j,q⟩⟩) hp
      · exact (h hp).elim
      · have hi : [i] ∈ first a s t := mem_first.mpr ⟨hp,rfl⟩
        rw [List.isEmpty_iff.mp h'] at hi
        contradiction
      · simp
    next =>
      refine ⟨1,by decide,fun _ => mem_first,?_⟩
      rintro (_ | ⟨i,q⟩) hp
      · exact (h hp).elim
      · simp

set_option maxHeartbeats 2000000 in
theorem structural : (∀ i, link i i = false) ∧ (∀ i j, link i j = link j i) ∧
    ∀ s t, s ≠ t → (paths link s t).isEmpty = false ∧ (paths link s t).Nodup := by
  decide +kernel

theorem exact_paths {s t : V} (hne : s ≠ t) (p : List V) :
    p ∈ paths link s t ↔ isShortest link s t p := by
  obtain ⟨k,_,hp,hmin⟩ := by_length link s t
  rw [hp]
  constructor
  · exact fun ⟨w,h⟩ => ⟨w,fun q hq => h ▸ hmin q hq⟩
  · rintro ⟨w,h⟩
    obtain ⟨q,hq⟩ := List.exists_mem_of_ne_nil _
      (List.isEmpty_eq_false_iff.mp (structural.2.2 s t hne).1)
    exact ⟨w,le_antisymm ((h q ((hp q).mp hq).1).trans (le_of_eq ((hp q).mp hq).2)) (hmin p w)⟩

def pairs : List (V × V) :=
  vertices.flatMap fun i => (vertices.filter fun j => decide (i < j)).map (i, ·)

theorem all_pairs : pairs.Nodup ∧ ∀ i j, ((i,j) ∈ pairs ↔ i < j) := by
  decide +kernel

def degree (a : Network) (i : V) : ℕ := (vertices.filter (a i)).length

def betweenness (a : Network) (i : V) : ℚ :=
  (pairs.map fun (s,t) =>
    if i = s ∨ i = t then 0 else
    let ps := paths a s t
    ((ps.filter fun p => p.contains i).length : ℚ) / ps.length).sum

def d (i : V) : ℕ := if i.val < 6 then 3 else 4
def b (i : V) : ℚ := if i.val < 6 then 13/3 else 3

theorem degrees : degree link = d := by
  funext i
  decide +revert

set_option maxHeartbeats 3000000 in
theorem scores : betweenness link = b := by
  funext i
  revert i
  decide +kernel

def count (p : V → V → Bool) : ℕ :=
  (pairs.filter fun z => p z.1 z.2).length

def stats (x : V → ℕ) (y : V → ℚ) : ℕ × ℕ × ℕ × ℕ :=
  (count fun i j => decide ((x i < x j ∧ y i < y j) ∨ (x j < x i ∧ y j < y i)),
   count fun i j => decide ((x i < x j ∧ y j < y i) ∨ (x j < x i ∧ y i < y j)),
   count fun i j => x i != x j,
   count fun i j => y i != y j)

def centered {α : Type} [LinearOrder α] (x : V → α) (i : V) : ℤ :=
  ((vertices.filter fun j => decide (x j < x i)).length : ℤ) -
  ((vertices.filter fun j => decide (x i < x j)).length : ℤ)

def dot (u v : V → ℤ) : ℤ := (vertices.map fun i => u i * v i).sum

def moments (x : V → ℕ) (y : V → ℚ) : ℤ × ℤ × ℤ :=
  (dot (centered x) (centered y), dot (centered x) (centered x),
   dot (centered y) (centered y))

noncomputable def coefficients (x : V → ℕ) (y : V → ℚ) : ℝ × ℝ × ℝ :=
  let (c,r,p,q) := stats x y
  let (uv,uu,vv) := moments x y
  (((c : ℝ) - r) / (c + (r : ℝ)),
    ((c : ℝ) - r) / Real.sqrt ((p : ℝ) * q),
    (uv : ℝ) / Real.sqrt ((uu : ℝ) * vv))

theorem arithmetic : stats d b = (0,24,24,24) ∧ moments d b = (-240,240,240) := by
  decide +kernel

theorem simultaneous :
    (∀ i, link i i = false) ∧ (∀ i j, link i j = link j i) ∧
    (∀ s t, s ≠ t → (paths link s t).isEmpty = false ∧ (paths link s t).Nodup ∧
      ∀ p, p ∈ paths link s t ↔ isShortest link s t p) ∧
    (∀ k, (∃ i, degree link i = k) ↔ k = 3 ∨ k = 4) ∧
    stats (degree link) (betweenness link) = (0,24,24,24) ∧
    moments (degree link) (betweenness link) = (-240,240,240) ∧
    coefficients (degree link) (betweenness link) = (-1,-1,-1) := by
  refine ⟨structural.1,structural.2.1,fun s t h =>
    ⟨(structural.2.2 s t h).1,(structural.2.2 s t h).2,exact_paths h⟩,?_⟩
  rw [degrees,scores]
  refine ⟨?_,arithmetic.1,arithmetic.2,?_⟩
  · intro k
    constructor
    · rintro ⟨i,rfl⟩
      unfold d
      split <;> simp
    · rintro (rfl|rfl)
      · exact ⟨0,rfl⟩
      · exact ⟨6,rfl⟩
  · unfold coefficients
    rw [arithmetic.1,arithmetic.2]
    have h₁ : Real.sqrt 576 = 24 := by
      rw [show (576 : ℝ) = 24 * 24 by norm_num,Real.sqrt_mul_self (by norm_num)]
    have h₂ : Real.sqrt 57600 = 240 := by
      rw [show (57600 : ℝ) = 240 * 240 by norm_num,Real.sqrt_mul_self (by norm_num)]
    norm_num [h₁,h₂]

#print axioms simultaneous
end Reversal
