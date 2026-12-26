import Stability
import Profiles

/-! Labelled offset graphs. For each component the two columns of the
list of bands are the parts of two partitions, padded with zeros. -/
namespace Offset

def canonical (u : Shape) :=
  (∀ p ∈ u, 0 < p.1 + p.2) ∧
  u.Pairwise (fun p q => q.1 ≤ p.1 ∧ q.2 ≤ p.2)

structure Vertex (e k h : Int) where
  p : Profile e k h
  data : Pair
  first : canonical data.1
  second : canonical data.2
  cost : (weight data : Int) = p.r

namespace Vertex
variable {e k h : Int}

/-- A larger first staircase loses a corner and the second gains one.
Both smaller staircases must carry their entire surplus on diagonal one. -/
def transfer (v w : Vertex e k h) :=
  w.p.a < v.p.a ∧
  v.p.close w.p (mass v.data.1) (mass w.data.1) ∧
  w.data.1.length ≤ 1 ∧ v.data.2.length ≤ 1

def edge (v w : Vertex e k h) :=
  (v.p.i = w.p.i ∧ within v.p.a.toNat v.p.b.toNat v.data w.data) ∨
    transfer v w ∨ transfer w v

theorem fixed (v w : Vertex e k h) (hk : k > h+e) :
    edge v w ↔ v.p.i = w.p.i ∧ permanent v.data w.data := by
  have none (s t : Vertex e k h) : ¬transfer s t :=
    fun z => s.p.no_crossing t.p hk z.1 _ _ z.2.1
  simp only [edge, none, or_false]
  by_cases same : v.p.i = w.p.i
  · have sj : v.p.j = w.p.j := by
      have := v.p.balance
      have := w.p.balance
      omega
    have sr : v.p.r = w.p.r := by rw [v.p.cost, w.p.cost, same, sj]
    have := v.p.strict hk
    have := v.cost
    have := w.cost
    rw [stable_internal _ _ (weight v.data) _ _ rfl (by omega) (by omega) (by omega)]
  · simp [same]

def shift (l : Int) (hl : l ≥ h+e) (v : Vertex e k h) : Vertex e l h :=
  ⟨v.p.move l hl,v.data,v.first,v.second,v.cost⟩

/-- Both stable families, with the bijection and its inverse specified. -/
theorem stability (e h k l : Int) (hk : k > h+e) (hl : l > h+e) :
    ∃ (f : Vertex e k h → Vertex e l h) (g : Vertex e l h → Vertex e k h),
    (∀ v, g (f v) = v) ∧ (∀ w, f (g w) = w) ∧
    (∀ v w, edge v w ↔ edge (f v) (f w)) := by
  refine ⟨shift l (by omega), shift k (by omega), fun _ => rfl, fun _ => rfl, ?_⟩
  intro v w
  rw [fixed v w hk, fixed _ _ hl]
  rfl

#print axioms stability
end Vertex
end Offset
