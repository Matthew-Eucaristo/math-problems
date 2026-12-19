import Std

namespace Cayley
abbrev Word := List Nat

def words (k : Nat) : Nat → List Word
  | 0 => [[]]
  | n+1 => (List.range k).flatMap fun a => (words k n).map (a :: ·)

theorem word_mem (k n : Nat) (w : Word) :
    w ∈ words k n ↔ w.length = n ∧ ∀ a ∈ w, a < k := by
  induction n generalizing w with
  | zero => simp [words]; grind
  | succ n ih =>
    cases w with
    | nil => simp [words]
    | cons a w => simp [words, ih]; grind

theorem word_unique (k n : Nat) : (words k n).Nodup := by
  induction n with
  | zero => simp [words]
  | succ n ih =>
    rw [words, List.Nodup, List.pairwise_flatMap]
    constructor
    · intro a _
      rw [List.pairwise_map]
      exact ih.imp (by simp)
    · apply (List.nodup_range (n := k)).imp
      simp
      grind

def sameOrder : Word → Word → Bool
  | [], [] => true
  | a::p, b::q =>
    (p.zip q).all (fun (x,y) => compare a x == compare b y) && sameOrder p q
  | _, _ => false

def targets (p : Word) (k : Nat) :=
  (words k p.length).filter (sameOrder p)

def separated (prev : Option Nat) : Word → Bool
  | [] => true
  | a::w => prev != some a && separated (some a) w

def accept (prim : Bool) (prev : Option Nat) (missing : Word) (ps : List Word) (w : Word) :=
  (!prim || separated prev w) && missing.all (fun a => w.contains a) &&
  ps.all (fun p => !p.isSublist w)

def advance (a : Nat) : Word → Word
  | [] => []
  | b::p => if b = a then p else b::p

theorem residual (a : Nat) (p w : Word) :
    (advance a p).Sublist w ↔ p.Sublist (a::w) := by
  cases p with
  | nil => simp [advance]
  | cons b p =>
    by_cases h : b = a
    · subst b; simp [advance, List.cons_sublist_cons]
    · simp [advance, h, List.sublist_cons_iff]

theorem step (prim : Bool) (prev : Option Nat) (m : Word) (ps : List Word) (a : Nat) (w : Word) :
    accept prim prev m ps (a::w) =
      ((!prim || prev != some a) &&
        accept prim (some a) (m.filter (· != a)) (ps.map (advance a)) w) := by
  apply Bool.eq_iff_iff.mpr
  simp [accept, separated, List.all_eq_true, List.isSublist_iff_sublist,
        ← Bool.not_eq_true, residual]
  grind

def transfer (k : Nat) (prim : Bool) : Nat → Option Nat → Word → List Word → Nat
  | 0, prev, m, ps => (accept prim prev m ps []).toNat
  | n+1, prev, m, ps =>
    ((List.range k).map fun a =>
      if prim && prev == some a then 0
      else transfer k prim n (some a) (m.filter (· != a)) (ps.map (advance a))).sum

theorem noWords (l : List Word) : l.filter (fun _ => false) = [] := by
  induction l <;> simp_all

theorem exact_transfer (k : Nat) (prim : Bool) (n : Nat)
    (prev : Option Nat) (m : Word) (ps : List Word) :
    transfer k prim n prev m ps =
      ((words k n).filter (accept prim prev m ps)).length := by
  induction n generalizing prev m ps with
  | zero =>
    simp only [transfer, words, List.filter_cons]
    cases accept prim prev m ps [] <;> rfl
  | succ n ih =>
    rw [transfer, words, List.filter_flatMap, List.length_flatMap]
    congr 1
    apply List.map_congr_left
    intro a _
    have test : (prev == some a) = decide (prev = some a) := by apply Bool.eq_iff_iff.mpr; simp
    cases prim <;> by_cases h : prev = some a <;>
      simp [List.filter_map, Function.comp_def, step, bne, h, ih, test, noWords]

def coeff (p : Word) (k n : Nat) (prim : Bool := false) :=
  if prim && n == 0 then 0
  else transfer k prim n none (List.range k) (targets p k)

theorem cayley_count (p : Word) (k n : Nat) (prim : Bool) :
    coeff p k n prim =
    ((words k n).filter fun w =>
      (!prim || (n != 0 && separated none w)) &&
      (List.range k).all (fun a => w.contains a) &&
      (targets p k).all (fun q => !q.isSublist w)).length := by
  cases prim <;> cases n <;> simp [coeff, exact_transfer, show ∀ b m ps, accept b none m ps = fun w =>
    (!b || separated none w) && m.all (fun a => w.contains a) && ps.all (fun p => !p.isSublist w) from
    fun _ _ _ => rfl, noWords]

#print axioms word_mem
#print axioms word_unique
#print axioms cayley_count
end Cayley
