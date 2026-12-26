import Std

/-! LinkStones on finite graphs, following Oginuma and Shinoda, arXiv:2612.31793,
    §§2 and 5. Positions record occupied vertices. An opening is a singleton.
    All new stones in a later move require neighbors in the OLD position. -/
namespace LinkStones

structure Board (V : Type) where
  vertices : List V
  covers : ∀ v, v ∈ vertices
  edge : V → V → Prop
  symm : ∀ {x y}, edge x y → edge y x
  simple : ∀ x, ¬ edge x x

abbrev Pos (V : Type) := V → Prop

variable {V : Type}

def single (v : V) : Pos V := fun x => x = v

namespace Board
variable (G : Board V)

def Touched (s : Pos V) (x : V) := ∃ y, s y ∧ G.edge y x
def Black (s : Pos V) (x : V) := ¬s x ∧ G.Touched s x
def White (s : Pos V) (x : V) := ¬s x ∧ ¬G.Touched s x
def Move (s t : Pos V) :=
  (∀ x, s x → t x) ∧ (∃ x, t x ∧ ¬s x) ∧
  ∀ x, t x → ¬s x → G.Touched s x

open Classical in
private noncomputable def free (s : Pos V) (l : List V) :=
  (l.filter (fun x => !decide (s x))).length

private theorem free_le {s t : Pos V} (inc : ∀ x, s x → t x) (l : List V) :
    free t l ≤ free s l := by
  classical
  induction l with
  | nil => simp [free]
  | cons x xs ih =>
    unfold free at *
    by_cases h : s x
    · simpa [h, inc x h]
    · by_cases k : t x
      · simp [h, k]; omega
      · simpa [h, k]

private theorem smaller {s t : Pos V} (m : G.Move s t) :
    free t G.vertices < free s G.vertices := by
  classical
  obtain ⟨x, hx, nx⟩ := m.2.1
  suffices ∀ l : List V, x ∈ l → free t l < free s l from this _ (G.covers x)
  intro l
  induction l with
  | nil => simp
  | cons y ys ih =>
    intro mem
    rcases List.mem_cons.mp mem with rfl | mem
    · have le := free_le m.1 ys
      unfold free at *
      simp [hx, nx]
      omega
    · specialize ih mem
      unfold free at *
      by_cases h : s y
      · simpa [h, m.1 y h]
      · by_cases k : t y
        · simp [h, k]; omega
        · simpa [h, k]

/-- Normal play after the opening. A position is losing for the next player
    precisely when none of that player's moves goes to a losing position. -/
noncomputable def Losing (s : Pos V) : Prop :=
  ∀ t, G.Move s t → ¬ Losing t
termination_by free s G.vertices
decreasing_by exact G.smaller ‹_›

def SecondWins := ∀ v, ¬ G.Losing (single v)

def Independent (c : Pos V) := ∀ ⦃x y⦄, c x → c y → ¬ G.edge x y

/-- An available stone that can no longer reveal a white vertex. -/
def Idle (s : Pos V) (x : V) :=
  G.Black s x ∧ ∀ y, G.White s y → ¬ G.edge x y

def clear (s : Pos V) : Pos V := fun x => s x ∨ G.Idle s x

private theorem white_back {s t : Pos V} (inc : ∀ x, s x → t x)
    {x : V} (h : G.White t x) : G.White s x :=
  ⟨fun hx => h.1 (inc x hx), fun ⟨y, hy, e⟩ => h.2 ⟨y, inc y hy, e⟩⟩

private theorem clear_white (s : Pos V) (x : V) :
    G.White (G.clear s) x ↔ G.White s x := by
  refine ⟨G.white_back (fun _ hx => Or.inl hx), fun h => ⟨?_, ?_⟩⟩
  · rintro (hs | hi)
    · exact h.1 hs
    · exact h.2 hi.1.2
  · rintro ⟨y, hs | hi, e⟩
    · exact h.2 ⟨y, hs, e⟩
    · exact hi.2 x h e

private theorem clear_safe (s : Pos V) : ∀ x, ¬ G.Idle (G.clear s) x := by
  classical
  intro x h
  have ns : ¬s x := fun hs => h.1.1 (Or.inl hs)
  have adj : G.Touched s x := by
    apply Classical.byContradiction
    intro h'
    exact ((G.clear_white s x).mpr ⟨ns, h'⟩).2 h.1.2
  exact h.1.1 (Or.inr ⟨⟨ns, adj⟩, fun y hy =>
    h.2 y ((G.clear_white s y).mpr hy)⟩)

/-- If the whites are independent, the idle black vertices determine
    the outcome. When there are any, taking all of them wins. -/
theorem white_test (s : Pos V) (ind : G.Independent (G.White s)) :
    G.Losing s ↔ ∀ x, ¬ G.Idle s x := by
  classical
  generalize hr : free s G.vertices = n
  induction n using Nat.strongRecOn generalizing s with
  | ind n ih =>
    have child : ∀ t, G.Move s t → (G.Losing t ↔ ∀ x, ¬ G.Idle t x) := by
      intro t m
      have indep : G.Independent (G.White t) := fun _ _ hu hv =>
        ind (G.white_back m.1 hu) (G.white_back m.1 hv)
      exact ih _ (hr ▸ G.smaller m) t indep rfl
    rw [Losing]
    constructor
    · intro lose x hx
      have move : G.Move s (G.clear s) := by
        refine ⟨fun _ hy => Or.inl hy, ⟨x, Or.inr hx, hx.1.1⟩, ?_⟩
        exact fun _ hy ns => (hy.resolve_left ns).1.2
      exact lose _ move ((child _ move).mpr (G.clear_safe s))
    · intro safe t move lose
      obtain ⟨x, tx, nx⟩ := move.2.1
      have reveal : ∃ y, G.White s y ∧ G.edge x y := by
        apply Classical.byContradiction
        intro h
        exact safe x ⟨⟨nx, move.2.2 x tx nx⟩, fun y hy e => h ⟨y, hy, e⟩⟩
      obtain ⟨y, wy, e⟩ := reveal
      have ny : ¬t y := fun ty => wy.2 (move.2.2 y ty wy.1)
      exact (child t move).mp lose y ⟨⟨ny, x, tx, e⟩, fun _ wz =>
        ind wy (G.white_back move.1 wz)⟩

structure Split (C : Pos V) : Prop where
  clique : ∀ ⦃x y⦄, C x → C y → x ≠ y → G.edge x y
  other : G.Independent (fun x => ¬ C x)

variable {C : Pos V}

private theorem clique_touched (h : G.Split C) {s : Pos V}
    (used : ∃ c, C c ∧ s c) {x : V} (cx : C x) (nx : ¬s x) :
    G.Touched s x := by
  obtain ⟨c, cc, sc⟩ := used
  exact ⟨c, sc, h.clique cc cx (fun e => nx (e ▸ sc))⟩

/-- The two tests after any clique vertex is occupied. -/
def Balanced (C s : Pos V) :=
  (∀ x, ¬ C x → ¬s x → ¬ G.Touched s x) ∧
  (∀ x, C x → ¬s x → ∃ y, ¬ C y ∧ ¬s y ∧ G.edge x y)

theorem after_clique (h : G.Split C) {s : Pos V} (used : ∃ c, C c ∧ s c) :
    G.Losing s ↔ G.Balanced C s := by
  classical
  have wc : ∀ {x}, G.White s x → ¬ C x :=
    fun w cx => w.2 (G.clique_touched h used cx w.1)
  have wi : G.Independent (G.White s) :=
    fun _ _ wx wy => h.other (wc wx) (wc wy)
  rw [G.white_test s wi]
  constructor
  · intro safe
    constructor
    · intro x ix nx tx
      exact safe x ⟨⟨nx, tx⟩, fun _ wy => h.other ix (wc wy)⟩
    · intro x cx nx
      apply Classical.byContradiction
      intro no
      exact safe x ⟨⟨nx, G.clique_touched h used cx nx⟩, fun y wy e =>
        no ⟨y, wc wy, wy.1, e⟩⟩
  · intro b x idle
    have cx : C x := Classical.byContradiction fun ix =>
      b.1 x ix idle.1.1 idle.1.2
    obtain ⟨y, iy, ny, e⟩ := b.2 x cx idle.1.1
    exact idle.2 y ⟨ny, b.1 y iy ny⟩ e

def Bare (C : Pos V) (c : V) := ∀ i, ¬ C i → ¬ G.edge c i

def PrivateTo (C : Pos V) (i c : V) :=
  G.edge c i ∧ ∀ j, ¬ C j → G.edge c j → j = i

private theorem single_adj {v x : V} :
    G.Touched (single v) x ↔ G.edge v x := by
  constructor
  · rintro ⟨y, hy, e⟩
    change y = v at hy
    subst y
    exact e
  · exact fun e => ⟨v, rfl, e⟩

/-- Opening in the clique wins precisely at a unique bare clique vertex. -/
theorem clique_open (h : G.Split C) {v : V} (cv : C v) :
    G.Losing (single v) ↔ G.Bare C v ∧
      ∀ x, C x → x ≠ v → ¬ G.Bare C x := by
  rw [G.after_clique (s := single v) h ⟨v, cv, rfl⟩]
  constructor
  · intro b
    constructor
    · intro x ix e
      exact b.1 x ix (fun eq => ix (Eq.mpr (congrArg C eq) cv))
        (G.single_adj.mpr e)
    · intro x cx nx bare
      obtain ⟨i, ii, _, e⟩ := b.2 x cx nx
      exact bare i ii e
  · rintro ⟨bare, unique⟩
    constructor
    · exact fun x ix _ touch => bare x ix (G.single_adj.mp touch)
    · intro x cx nx
      apply Classical.byContradiction
      exact fun no => unique x cx nx fun i ii e =>
        no ⟨i, ii, fun eq => ii (Eq.mpr (congrArg C eq) cv), e⟩

/-- A canonical reply to an opening away from the clique. -/
def answer (C : Pos V) (i : V) : Pos V :=
  fun c => c = i ∨ (C c ∧ G.PrivateTo C i c)

theorem outside_open (h : G.Split C) {i : V} (ii : ¬ C i) :
    ¬ G.Losing (single i) ↔
    (∀ c, C c → ¬ G.Bare C c) ∧ ∃ c, C c ∧ G.PrivateTo C i c := by
  rw [Losing]
  constructor
  · intro win
    have good : ∃ s, G.Move (single i) s ∧ G.Losing s := by
      apply Classical.byContradiction
      exact fun no => win fun s move lose => no ⟨s, move, lose⟩
    obtain ⟨s, m, lose⟩ := good
    have ci : ∀ c, s c → ¬ single i c → C c := by
      intro c sc ne
      apply Classical.byContradiction
      exact fun ic => h.other ii ic (G.single_adj.mp (m.2.2 c sc ne))
    obtain ⟨x, sx, nx⟩ := m.2.1
    have cx := ci x sx nx
    have b := (G.after_clique h ⟨x, cx, sx⟩).mp lose
    constructor
    · intro c cc bare
      by_cases sc : s c
      · have ne : ¬single i c := fun eq => ii (Eq.mp (congrArg C eq) cc)
        exact bare i ii (G.symm (G.single_adj.mp (m.2.2 c sc ne)))
      · obtain ⟨j, ij, _, e⟩ := b.2 c cc sc
        exact bare j ij e
    · refine ⟨x, cx, G.symm (G.single_adj.mp (m.2.2 x sx nx)), ?_⟩
      intro j ij e
      apply Classical.byContradiction
      intro nj
      have ns : ¬s j := fun sj => ij (ci j sj nj)
      exact b.1 j ij ns ⟨x, sx, e⟩
  · rintro ⟨all, x, cx, px⟩ lose
    have sx : G.answer C i x := Or.inr ⟨cx, px⟩
    have move : G.Move (single i) (G.answer C i) := by
      refine ⟨fun _ eq => Or.inl eq, ⟨x, sx, fun eq => ii (Eq.mp (congrArg C eq) cx)⟩, ?_⟩
      intro c sc ne
      exact G.single_adj.mpr (G.symm (sc.resolve_left ne).2.1)
    apply lose _ move
    apply (G.after_clique h ⟨x, cx, sx⟩).mpr
    constructor
    · rintro j ij nj ⟨c, eq | ⟨_, pc⟩, e⟩
      · subst c
        exact h.other ii ij e
      · exact nj (Or.inl (pc.2 j ij e))
    · intro c cc nc
      apply Classical.byContradiction
      intro no
      have only : ∀ j, ¬ C j → G.edge c j → j = i := by
        intro j ij e
        apply Classical.byContradiction
        exact fun ne => no ⟨j, ij, fun sj => ij (sj.resolve_left ne).1, e⟩
      have e : G.edge c i := by
        apply Classical.byContradiction
        intro miss
        exact all c cc fun j ij ce => miss ((only j ij ce) ▸ ce)
      exact nc (Or.inr ⟨cc, e, only⟩)

/-- A complete outcome classification for split graphs with nonempty
    independent side. Any complete graph admits such a split as well. -/
theorem split_winner (h : G.Split C) (outside : ∃ i, ¬ C i) :
    G.SecondWins ↔
      (∀ c, C c → ¬ G.Bare C c) ∧
      ∀ i, ¬ C i → ∃ c, C c ∧ G.PrivateTo C i c := by
  constructor
  · intro second
    obtain ⟨j, ij⟩ := outside
    exact ⟨((G.outside_open h ij).mp (second j)).1,
      fun i ii => ((G.outside_open h ii).mp (second i)).2⟩
  · rintro ⟨all, priv⟩ v
    by_cases cv : C v
    · exact fun lose => all v cv ((G.clique_open h cv).mp lose).1
    · exact (G.outside_open h cv).mpr ⟨all, priv v cv⟩

/-- With independent whites there is only one possible winning move. -/
theorem unique_clear {s t : Pos V} (ind : G.Independent (G.White s))
    (m : G.Move s t) (lose : G.Losing t) : t = G.clear s := by
  have safe := (G.white_test t (fun _ _ wx wy =>
    ind (G.white_back m.1 wx) (G.white_back m.1 wy))).mp lose
  funext x
  apply propext
  constructor
  · intro tx
    by_cases sx : s x
    · exact Or.inl sx
    refine Or.inr ⟨⟨sx, m.2.2 x tx sx⟩, ?_⟩
    intro y wy e
    have ny : ¬t y := fun ty => wy.2 (m.2.2 y ty wy.1)
    exact safe y ⟨⟨ny, x, tx, e⟩, fun _ wz => ind wy (G.white_back m.1 wz)⟩
  · rintro (sx | idle)
    · exact m.1 x sx
    apply Classical.byContradiction
    intro nx
    obtain ⟨y, sy, e⟩ := idle.1.2
    exact safe x ⟨⟨nx, y, m.1 y sy, e⟩, fun _ wz => idle.2 _ (G.white_back m.1 wz)⟩

/-- The canonical reply to an outside opening is forced whenever it wins. -/
theorem unique_answer (h : G.Split C) {i : V} (ii : ¬ C i)
    {s : Pos V} (m : G.Move (single i) s) (lose : G.Losing s) :
    s = G.answer C i := by
  have ci : ∀ c, s c → ¬ single i c → C c := by
    intro c sc ne
    apply Classical.byContradiction
    exact fun ic => h.other ii ic (G.single_adj.mp (m.2.2 c sc ne))
  obtain ⟨x, sx, nx⟩ := m.2.1
  have b := (G.after_clique h ⟨x, ci x sx nx, sx⟩).mp lose
  funext c
  apply propext
  constructor
  · intro sc
    by_cases ne : single i c
    · exact Or.inl ne
    refine Or.inr ⟨ci c sc ne, G.symm (G.single_adj.mp (m.2.2 c sc ne)), ?_⟩
    intro j ij e
    apply Classical.byContradiction
    intro nj
    exact b.1 j ij (fun sj => ij (ci j sj nj)) ⟨c, sc, e⟩
  · rintro (eq | ⟨cc, pc⟩)
    · exact m.1 c eq
    apply Classical.byContradiction
    intro nc
    obtain ⟨j, ij, nj, e⟩ := b.2 c cc nc
    exact nj (m.1 j (pc.2 j ij e))

end Board
end LinkStones

#print axioms LinkStones.Board.white_test
#print axioms LinkStones.Board.after_clique
#print axioms LinkStones.Board.clique_open
#print axioms LinkStones.Board.outside_open
#print axioms LinkStones.Board.split_winner
#print axioms LinkStones.Board.unique_clear
#print axioms LinkStones.Board.unique_answer
