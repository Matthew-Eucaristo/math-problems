import Std

namespace PathFour

abbrev V := Fin 4
abbrev Ranking := V → V
abbrev Orientation := Bool × Bool × Bool

def edge (o : Orientation) (i j : V) : Bool :=
  let right := fun x : V => if x = 0 then o.1 else if x = 1 then o.2.1 else o.2.2
  (i.val + 1 == j.val && right i) || (j.val + 1 == i.val && !right j)

abbrev valid (r : Ranking) := ∀ i j, r i = r j → i = j

def weak (o : Orientation) (r : Ranking) (x y : V) (plus : Bool) :=
  let path := fun a b =>
    edge o a b || (List.finRange 4).any fun z => edge o a z && edge o z b && r x ≤ r z
  x == y || (r x ≤ r y && (path y x || (!plus && path x y)))

def score (o : Orientation) (r : Ranking) (y : V) (plus : Bool) :=
  ((List.finRange 4).filter fun x => weak o r x y plus).length

def within (o : Orientation) (plus : Bool) (k : Nat) :=
  ∃ r : Ranking, valid r ∧ ∀ y, score o r y plus ≤ k

def value (o : Orientation) (plus : Bool) (k : Nat) :=
  within o plus k ∧ ∀ j, within o plus j → k ≤ j

def graphValue (k : Nat) :=
  (∀ o, within o false k) ∧ ∀ j, (∀ o, within o false j) → k ≤ j

def ranks (a b c d : V) : Ranking :=
  fun i => if i = 0 then a else if i = 1 then b else if i = 2 then c else d

set_option maxHeartbeats 4000000
set_option maxRecDepth 8000

theorem orientations : ∀ (o : Orientation) (i j : V), (edge o i j ∨ edge o j i ↔
    i.val + 1 = j.val ∨ j.val + 1 = i.val) ∧ ¬(edge o i j ∧ edge o j i) := by
  intro o
  exact (by decide +kernel : ∀ (a b c : Bool) (i j : V),
    (edge (a,b,c) i j ∨ edge (a,b,c) j i ↔
    i.val + 1 = j.val ∨ j.val + 1 = i.val) ∧
    ¬(edge (a,b,c) i j ∧ edge (a,b,c) j i)) o.1 o.2.1 o.2.2

theorem exhaustive (D : V → V → Bool) (h : ∀ i j, (D i j ∨ D j i ↔
    i.val + 1 = j.val ∨ j.val + 1 = i.val) ∧ ¬(D i j ∧ D j i)) :
    D = edge (D 0 1,D 1 2,D 2 3) := by
  funext i j
  have cases4 : ∀ x : V, x = 0 ∨ x = 1 ∨ x = 2 ∨ x = 3 := by decide
  have a := h i j
  rcases cases4 i with rfl|rfl|rfl|rfl <;>
    rcases cases4 j with rfl|rfl|rfl|rfl <;>
    apply Bool.eq_iff_iff.mpr <;> simp [edge] at * <;> grind

theorem plus_bound (o : Orientation) : within o true 1 := by
  have all : ∀ a b c : Bool, ∃ i j k l : V, valid (ranks i j k l) ∧
      ∀ y, score (a,b,c) (ranks i j k l) y true ≤ 1 := by decide +kernel
  obtain ⟨i,j,k,l,hr,h⟩ := all o.1 o.2.1 o.2.2
  exact ⟨_,hr,h⟩

theorem lower (n : Nat) (h : ∀ o, within o false n) : 3 ≤ n := by
  let f : Orientation := (true,true,true)
  obtain ⟨r,hr,hb⟩ := h f
  have e : r = ranks (r 0) (r 1) (r 2) (r 3) := by
    funext i
    have cases4 : ∀ x : V, x = 0 ∨ x = 1 ∨ x = 2 ∨ x = 3 := by decide
    rcases cases4 i with rfl|rfl|rfl|rfl <;> rfl
  have key : ∀ i j k l : V, valid (ranks i j k l) →
      ∃ y, 3 ≤ score (true,true,true) (ranks i j k l) y false := by decide +kernel
  rw [e] at hr hb
  obtain ⟨y,hy⟩ := key _ _ _ _ hr
  exact Nat.le_trans hy (hb y)

theorem three : graphValue 3 := by
  refine ⟨?_,lower⟩
  intro o
  have h : ∀ a b c : Bool, ∀ y, score (a,b,c) (ranks 1 0 2 3) y false ≤ 3 := by
    decide +kernel
  exact ⟨ranks 1 0 2 3, by decide +kernel, h o.1 o.2.1 o.2.2⟩

theorem counterexample : graphValue 3 ∧
    ¬ ∃ n o, graphValue n ∧ value o true ((n+1)/2) := by
  refine ⟨three,?_⟩
  rintro ⟨n,o,hn,ho⟩
  have := lower n hn.1
  have := ho.2 1 (plus_bound o)
  omega

#print axioms exhaustive
#print axioms orientations
#print axioms counterexample
end PathFour
