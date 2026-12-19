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

namespace Cayley

def binomial : Nat → (Nat → Nat) → Nat
  | 0, f => f 0
  | n+1, f => binomial n f + binomial n (fun j => f (j+1))

theorem bin_add (n : Nat) (f g : Nat → Nat) :
    binomial n (fun j => f j + g j) = binomial n f + binomial n g := by
  induction n generalizing f g with
  | zero => rfl
  | succ n ih =>
    simp only [binomial]
    rw [ih, ih (fun j => f (j+1)) (fun j => g (j+1))]
    omega

theorem bin_zero (n : Nat) : binomial n (fun _ => 0) = 0 := by
  induction n <;> simp_all [binomial]

theorem bin_sum (n : Nat) (xs : Word) (f : Nat → Nat → Nat) :
    binomial n (fun j => (xs.map fun a => f a j).sum) =
    (xs.map fun a => binomial n (f a)).sum := by
  induction xs with
  | nil => simp [bin_zero]
  | cons a xs ih =>
    simp only [List.map_cons, List.sum_cons]
    rw [bin_add, ih]

theorem split_sum (xs : Word) (nd : xs.Nodup) (a : Nat) (mem : a ∈ xs) (f : Nat → Nat) :
    (xs.map f).sum = f a + (xs.map fun b => if a == b then 0 else f b).sum := by
  induction xs with
  | nil => simp at mem
  | cons b xs ih =>
    obtain ⟨ne,unique⟩ := List.nodup_cons.mp nd
    rcases List.mem_cons.mp mem with e|e
    · subst b
      simp only [List.map_cons, List.sum_cons, beq_self_eq_true, ↓reduceIte, Nat.zero_add]
      congr 2
      apply List.map_congr_left
      intro c hc
      have : a ≠ c := by grind
      simp [this]
    · have n : a ≠ b := by grind
      have z := ih unique e
      have q : (a == b) = false := by simp [n]
      simp only [List.map_cons, List.sum_cons, q, Bool.false_eq_true, ↓reduceIte]
      omega

theorem advance_good (a : Nat) (q : Word) (h : separated none q) :
    separated none (advance a q) ∧ advance a (advance a q) = advance a q := by
  cases q with
  | nil => simp [advance, separated]
  | cons b q =>
    by_cases e : b = a
    · subst b
      cases q with
      | nil => simp [advance, separated]
      | cons c q =>
        simp [separated] at h
        simp [advance, separated, Ne.symm h.1, h.2]
    · simp [advance,e,h]

theorem primitive_transform (k n : Nat) (a : Nat) (ha : a ∈ List.range k)
    (m : Word) (ps : List Word) (hp : ∀ q ∈ ps, separated none q) :
    transfer k false n (some a) (m.filter (· != a)) (ps.map (advance a)) =
    binomial n (fun j => transfer k true j (some a) (m.filter (· != a)) (ps.map (advance a))) := by
  induction n generalizing a m ps with
  | zero => simp [transfer, binomial, accept, separated]
  | succ n ih =>
    let m' := m.filter (· != a)
    let qs := ps.map (advance a)
    have good : ∀ q ∈ qs, separated none q := by
      intro q h
      obtain ⟨w,hw,rfl⟩ := List.mem_map.mp h
      exact (advance_good a w (hp w hw)).1
    have qm : qs.map (advance a) = qs := by
      unfold qs
      rw [List.map_map]
      apply List.map_congr_left
      exact fun q h => (advance_good a q (hp q h)).2
    have mm : m'.filter (· != a) = m' := by simp [m',List.filter_filter]
    let f := fun b => transfer k false n (some b) (m'.filter (· != b)) (qs.map (advance b))
    change transfer k false (n+1) (some a) m' qs =
      binomial (n+1) (fun j => transfer k true j (some a) m' qs)
    rw [binomial, transfer]
    change ((List.range k).map f).sum = _
    rw [split_sum _ List.nodup_range a ha]
    congr 1
    · unfold f
      rw [mm,qm]
      exact ih a ha m ps hp
    · simp only [transfer, Bool.true_and, Option.some_beq_some]
      rw [bin_sum]
      congr 1
      apply List.map_congr_left
      intro b hb
      cases h : a == b <;> simp [bin_zero, f, ih b hb m' qs good]

theorem same_flat (p q : Word) (h : sameOrder p q) (s : separated none p) :
    separated none q := by
  induction p generalizing q with
  | nil => cases q <;> simp_all [sameOrder,separated]
  | cons a p ih =>
    cases q with
    | nil => simp [separated]
    | cons b q =>
      simp only [sameOrder, Bool.and_eq_true] at h
      cases q with
      | nil => simp [separated]
      | cons d q =>
        cases p with
        | nil => simp [sameOrder] at h
        | cons c p =>
          simp [separated] at s
          have t := ih (d::q) h.2 (by simp [separated,s.2])
          have r := h.1
          simp [separated] at t
          simp at r
          by_cases e : d = b
          · subst d
            simp at r
            grind
          · simp [separated, Ne.symm e, t]

theorem run_transform (p : Word) (s : separated none p) (k n : Nat) :
    coeff p k (n+1) = binomial n (fun j => coeff p k (j+1) true) := by
  have hp : ∀ q ∈ targets p k, separated none q :=
    fun q h => same_flat p q (List.mem_filter.mp h).2 s
  simp [coeff, transfer]
  rw [bin_sum]
  congr 1
  apply List.map_congr_left
  intro a ha
  exact primitive_transform k n a ha _ _ hp

theorem runs1212 (k n : Nat) :
    coeff [1,2,1,2] k (n+1) = binomial n (fun j => coeff [1,2,1,2] k (j+1) true) :=
  run_transform _ (by decide) k n

#print axioms runs1212
end Cayley
