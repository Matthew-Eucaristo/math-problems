import Std

/-! Coupling of equal-length landmark words. The symbols p and q represent
equally large blocks, z the surplus block, and u the transferred vertex. -/
namespace LandmarkBalance

structure Hits where
  p : Bool
  q : Bool
  z : Bool
  u : Bool
  needBoth : Bool
  externalOK : Bool
  deriving DecidableEq

def Hits.swap (h : Hits) : Hits := { h with p := h.q, q := h.p }

def old (h : Hits) : Bool :=
  h.externalOK && if h.needBoth then (h.p || h.z || h.u) && h.q
  else h.p || h.q || h.z || h.u

def new (h : Hits) : Bool :=
  h.externalOK && if h.needBoth then (h.p || h.z) && (h.q || h.u)
  else h.p || h.q || h.z || h.u

/-- Swap the paired symbols on two-element orbits where their roles change. -/
def move (h : Hits) : Bool := h.needBoth && h.u && !h.z && (h.p != h.q)

theorem move_swap (h : Hits) : move h.swap = move h := by
  simp [move, Hits.swap, bne_comm]

theorem local_gain (h : Hits) : old h = true →
    new (if move h then h.swap else h) = true := by
  cases h with
  | mk p q z u b ok =>
    revert p q z u b ok
    decide

/-- The full sample is kept, so distinct words with the same hit flags
remain distinct. The swap permutes paired letters at every position. -/
structure Sampling (X : Type) where
  hits : X → Hits
  swap : X → X
  twice : ∀ x, swap (swap x) = x
  equivariant : ∀ x, hits (swap x) = (hits x).swap

variable {X : Type} (s : Sampling X)
def transport (x : X) := if move (s.hits x) then s.swap x else x

theorem involution (x : X) : transport s (transport s x) = x := by
  by_cases h : move (s.hits x) = true
  · simp [transport, h, s.equivariant, move_swap, s.twice]
  · simp [transport, h]

theorem injective (x y : X) (h : transport s x = transport s y) : x = y := by
  rw [← involution s x, h, involution]

theorem maps_success (x : X) (h : old (s.hits x) = true) :
    new (s.hits (transport s x)) = true := by
  have hl := local_gain (s.hits x) h
  by_cases hm : move (s.hits x) = true
  · simpa [transport, hm, s.equivariant] using hl
  · simpa [transport, hm] using hl

theorem strict_flag :
    let h := Hits.mk false false true true true true
    move h = false ∧ old h = false ∧ new h = true := by decide

#print axioms injective
#print axioms maps_success
#print axioms strict_flag
end LandmarkBalance
