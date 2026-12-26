import Std

namespace CycleTail

-- Local ranks are zero-based. Keep ranks below t unchanged.
def turn (t m x : Nat) := if x < t then x else t + (m - 1 - x)

theorem bounded {t m x : Nat} (hx : x < m) : turn t m x < m := by
  unfold turn
  split <;> omega

theorem twice {t m x : Nat} (hx : x < m) : turn t m (turn t m x) = x := by
  unfold turn
  split
  · rfl
  · split <;> omega

theorem eligible {t m x : Nat} (_hx : x < m) : t ≤ turn t m x ↔ t ≤ x := by
  unfold turn
  split <;> omega

theorem reversed {t m x y : Nat} (hx : x < m) (hy : y < m)
    (ex : t ≤ x) (ey : t ≤ y) :
    turn t m x < turn t m y ↔ y < x := by
  unfold turn
  split <;> split <;> omega

-- An embedding f reads the chosen positions in cyclic order starting
-- at any selected position. The admissible choices are fixed in advance.
variable {C I : Type} {pos : C → Type} {size : C → Nat}
abbrev Host (pos : C → Type) (size : C → Nat) :=
  (c : C) → pos c → Fin (size c)

def reflect (cut : C → Nat) (h : Host pos size) : Host pos size :=
  fun c i => ⟨turn (cut c) (size c) (h c i).val, bounded (h c i).isLt⟩

theorem involutive (cut : C → Nat) (h : Host pos size) :
    reflect cut (reflect cut h) = h := by
  funext c i
  exact Fin.ext (twice (h c i).isLt)

def Matches (cut : C → Nat) (good : (c : C) → (I → pos c) → Prop)
    (h : Host pos size) (lt : I → I → Prop) :=
  ∃ c f, good c f ∧ (∀ i, cut c ≤ (h c (f i)).val) ∧
    ∀ i j, (h c (f i)).val < (h c (f j)).val ↔ lt i j

theorem match_iff (cut : C → Nat) (good : (c : C) → (I → pos c) → Prop)
    (h : Host pos size) (lt : I → I → Prop) :
    Matches cut good h lt ↔ Matches cut good (reflect cut h) (fun i j => lt j i) := by
  constructor
  · rintro ⟨c, f, ok, above, cmp⟩
    refine ⟨c, f, ok, fun i => (eligible (h c (f i)).isLt).mpr (above i), ?_⟩
    intro i j
    exact (reversed (h c (f i)).isLt (h c (f j)).isLt (above i) (above j)).trans (cmp j i)
  · rintro ⟨c, f, ok, above, cmp⟩
    have high (i : I) := (eligible (t := cut c) (h c (f i)).isLt).mp (above i)
    refine ⟨c, f, ok, high, ?_⟩
    intro i j
    exact (reversed (h c (f j)).isLt (h c (f i)).isLt (high j) (high i)).symm.trans (cmp j i)

#print axioms bounded
#print axioms twice
#print axioms eligible
#print axioms reversed
#print axioms involutive
#print axioms match_iff
end CycleTail
