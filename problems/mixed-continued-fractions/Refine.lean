import Std

namespace AlternatingCF

variable {K : Type} [Lean.Grind.Field K] [LE K] [LT K]
  [Std.IsLinearOrder K] [Std.LawfulOrderLT K] [Lean.Grind.OrderedRing K]

-- Each interval is recorded by endpoints and its next gap length.
def Good (a b g c d h : K) : Prop :=
  a < d ∧ c < b ∧ g < d - c ∧ h < b - a

-- If the other gap is small, either child is long enough.
theorem splitEither {a b g c d h u v l r : K}
    (ok : Good a b g c d h) (gap : v - u = g)
    (large : h < u - a) (small : h < b - v)
    (gl : l ≤ g) (gr : r ≤ g) :
    Good a u l c d h ∨ Good v b r c d h := by
  unfold Good at *
  grind

-- Both cut lengths are only bounded from below. The left one
-- is long, the right one may be shorter than the removed gap.
theorem refine {a b g c d h u v w x l r m n : K}
    (ok : Good a b g c d h)
    (gpos : 0 < g) (hpos : 0 < h)
    (gapG : v - u = g) (gapH : x - w = h)
    (il : g + g < u - a) (ir : g < (b - v) + (b - v))
    (jl : h + h < w - c) (jr : h < (d - x) + (d - x))
    (gl : l ≤ g) (gr : r ≤ g) (hl : m ≤ h) (hr : n ≤ h) :
    (Good a u l c d h ∨ Good v b r c d h) ∨
    (Good a b g c w m ∨ Good a b g x d n) := by
  by_cases small : h + h ≤ g
  · exact Or.inl (splitEither ok gapG (by grind) (by grind) gl gr)
  by_cases other : g + g ≤ h
  · have rev : Good c d h a b g := by unfold Good at *; grind
    have choice := splitEither rev gapH (by grind) (by grind) hl hr
    unfold Good at *
    grind
  by_cases later : c ≤ a
  · left; left; unfold Good at *; grind
  · right; left; unfold Good at *; grind

-- At a shared origin, scaled by the same positive factor, the gap
-- denominator cannot be smaller than the interval denominator in
-- the direction required for a strict comparison.
theorem contact {p i j : K} (hi : 1 ≤ i+i) (hj : 1 ≤ j+j) :
    ¬ (p+j < p+1-i) := by
  grind

#print axioms splitEither
#print axioms refine
#print axioms contact
end AlternatingCF
