import Std

/-! In a connected triangle-free graph of minimum degree at least two,
a P₄-closed edge set containing a pair at line distance one or two is full. -/
namespace PathSpread
variable {V : Type}

inductive Reach (E : V → V → Prop) (s : V) : V → Prop
  | base : Reach E s s
  | step {u v} : Reach E s u → E u v → Reach E s v

structure Process (V : Type) where
  E : V → V → Prop
  A : V → V → Prop
  simple : ∀ x, ¬ E x x
  symm : ∀ {x y}, E x y → E y x
  triFree : ∀ {x y z}, E x y → E y z → ¬ E x z
  alternative : ∀ {x y}, E x y → ∃ z, E x z ∧ z ≠ y
  connected : ∀ x y, Reach E x y
  sub : ∀ {x y}, A x y → E x y
  reverse : ∀ {x y}, A x y → A y x
  finish : ∀ {w x y z}, A w x → A x y → E y z → w ≠ y → x ≠ z → w ≠ z → A y z
  bridge : ∀ {w x y z}, A w x → E x y → A y z → w ≠ y → x ≠ z → w ≠ z → A x y

variable (g : Process V)
def Full (x : V) := ∀ y, g.E x y → g.A x y

theorem full_at_tip {w x y : V} (a : g.A w x) (b : g.A x y) (ne : w ≠ y) :
    Full g y := by
  intro z edge
  by_cases eq : x = z
  · subst z
    exact g.reverse b
  apply g.finish a b edge ne eq
  intro h
  subst z
  exact g.triFree (g.sub a) (g.sub b) (g.symm edge)

theorem propagate {x y : V} (h : Full g x) (e : g.E x y) : Full g y := by
  obtain ⟨w,ew,ne⟩ := g.alternative e
  exact full_at_tip g (g.reverse (h w ew)) (h y e) ne

theorem adjacent {w x y : V} (a : g.A w x) (b : g.A x y) (ne : w ≠ y) :
    ∀ z, Full g z := by
  intro z
  have path := g.connected y z
  induction path with
  | base => exact full_at_tip g a b ne
  | step _ edge ih => exact propagate g ih edge

theorem distance_two {w x y z : V} (a : g.A w x) (e : g.E x y) (b : g.A y z)
    (wy : w ≠ y) (xz : x ≠ z) (wz : w ≠ z) : ∀ v, Full g v :=
  adjacent g a (g.bridge a e b wy xz wz) wy

#print axioms full_at_tip
#print axioms adjacent
#print axioms distance_two
end PathSpread
