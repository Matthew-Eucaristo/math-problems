import Std

namespace Pressure1324

structure Cell where
  x : Nat
  y : Nat

def sw (a b : Cell) := a.x < b.x ∧ a.y < b.y

def forms132 (a h c : Cell) :=
  a.x < h.x ∧ h.x < c.x ∧ a.y < c.y ∧ c.y < h.y

def hit (a h c d : Cell) := forms132 a h c ∧ c.x < d.x ∧ h.y < d.y

variable (blue red : Cell → Prop)

def clear (b : Cell) :=
  (∀ z, red z → ¬sw z b) ∧
  (∀ u v, blue u → blue v → ¬forms132 u v b)

def forced (c : Cell) :=
  (∃ z, red z ∧ sw z c) ∨
  (∃ u v, blue u ∧ blue v ∧ forms132 u v c)

/-- Any pair of opposite-color interior cells whose witnesses lie
strictly beyond both cells forces a forbidden pattern. This includes
the horizontal and vertical tie cases. -/
theorem obstruction (a b c d : Cell)
    (ha : blue a) (hb : blue b) (hc : red c) (_hd : red d)
    (ab : sw a b) (cd : sw c d)
    (orientation : (a.x < c.x ∧ c.x < b.x ∧ b.x < d.x) ∨
                   (a.y < c.y ∧ c.y < b.y ∧ b.y < d.y))
    (guardB : clear blue red b) (ruleC : forced blue red c) :
    ∃ u v w, blue u ∧ (blue v ∨ red v) ∧ (blue w ∨ red w) ∧ hit u v w d := by
  unfold sw at ab cd
  by_cases h : c.x < b.x
  · have y : b.y < c.y := by
      apply Classical.byContradiction
      intro noh
      rcases ruleC with ⟨z, hz, zc⟩ | ⟨u, v, hu, hv, uv⟩
      · unfold sw at zc
        exact guardB.1 z hz (by unfold sw; omega)
      · by_cases sy : c.y < b.y
        · exact guardB.1 c hc ⟨h, sy⟩
        · unfold forms132 at uv
          exact guardB.2 u v hu hv (by unfold forms132; omega)
    exact ⟨a, c, b, ha, Or.inr hc, Or.inl hb, by unfold hit forms132; omega⟩
  by_cases h' : b.x < c.x
  · exact ⟨a, b, c, ha, Or.inl hb, Or.inr hc, by unfold hit forms132; omega⟩
  rcases ruleC with ⟨z, hz, zc⟩ | ⟨u, v, hu, hv, uv⟩
  · unfold sw at zc
    exact (guardB.1 z hz (by unfold sw; omega)).elim
  · unfold forms132 at uv
    by_cases y : b.y < v.y
    · exact (guardB.2 u v hu hv (by unfold forms132; omega)).elim
    · exact ⟨u, v, c, hu, Or.inl hv, Or.inr hc, by unfold hit forms132; omega⟩

#print axioms obstruction
end Pressure1324
