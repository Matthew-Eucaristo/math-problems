import Std

/-!
Slow coloring on claw-free graphs. The game is expressed by the existence of
a strategy tree for a given budget. Lists name finite vertex sets, with their
order immaterial. Marks outside the current position are ignored.
-/
namespace SlowColor
variable {V : Type} (edge : V → V → Bool)

def Stable (xs : List V) : Prop :=
  ∀ x ∈ xs, ∀ y ∈ xs, edge x y = false

def Symmetric : Prop := ∀ x y, edge x y = edge y x

/-- A vertex cannot have three different pairwise nonadjacent neighbors. -/
def ClawFree : Prop :=
  ∀ p a b c, edge p a = true → edge p b = true → edge p c = true →
    edge a b = false → edge a c = false → edge b c = false →
    a = b ∨ a = c ∨ b = c

def Marked (m : V → Bool) (xs : List V) : Prop := ∀ x ∈ xs, m x = true

def Plan (S : List (List V)) : Prop := ∀ C ∈ S, Stable edge C

/-- Sum of the positive indices of all vertices' slots. -/
def cost : List (List V) → Nat
  | [] => 0
  | C :: S => (C ++ S.flatten).length + cost S

/-- A proper coloring by positive integers of sum at most b. -/
def Colorable (xs : List V) (b : Nat) : Prop :=
  ∃ S, S.flatten.Perm xs ∧ Plan edge S ∧ cost S ≤ b

/-- For every legal marking, Painter has a nonempty independent reply
    and a strategy on exactly the remaining vertices within the budget. -/
def Affordable (xs : List V) (b : Nat) : Prop :=
  xs = [] ∨ ∀ m : V → Bool, 0 < xs.countP m →
    ∃ I ys k, (I ++ ys).Perm xs ∧ I ≠ [] ∧ Stable edge I ∧ Marked m I ∧
      xs.countP m + k ≤ b ∧ (∃ _ : k < b, Affordable ys k)
termination_by b
decreasing_by assumption

variable {edge}

private theorem loss (cf : ClawFree edge) {C : List V}
    (hc : Stable edge C) (nc : C.Nodup) {p a : V} (ha : a ∈ C)
    (pa : edge p a = true) {m : V → Bool} (ma : m a = false) :
    C.countP m ≤ C.countP (fun x => m x && !edge p x) + 1 := by
  let bad := (C.filter m).filter (edge p)
  have uniq : ∀ x ∈ bad, ∀ y ∈ bad, x = y := by
    intro x hx y hy
    obtain ⟨hx, px⟩ := List.mem_filter.mp hx
    obtain ⟨hy, py⟩ := List.mem_filter.mp hy
    obtain ⟨xc, mx⟩ := List.mem_filter.mp hx
    obtain ⟨yc, my⟩ := List.mem_filter.mp hy
    rcases cf p a x y pa px py (hc a ha x xc) (hc a ha y yc) (hc x xc y yc) with h|h|h
    · subst x; simp [ma] at mx
    · subst y; simp [ma] at my
    · exact h
  have nod : bad.Nodup :=
    List.Nodup.sublist List.filter_sublist (List.Nodup.sublist List.filter_sublist nc)
  have small : bad.length ≤ 1 := by
    generalize bad = Z at uniq nod ⊢
    cases Z with
    | nil => simp
    | cons x xs =>
      cases xs with
      | nil => simp
      | cons y ys =>
        have xy := uniq x (by simp) y (by simp)
        subst y
        simp at nod
  have len := (List.filter_append_perm (edge p) (C.filter m)).length_eq
  rw [List.length_append] at len
  change ((C.filter m).filter (edge p)).length ≤ 1 at small
  rw [List.countP_eq_length_filter, List.countP_eq_length_filter]
  have comb : C.filter (fun x => m x && !edge p x) = (C.filter m).filter (fun x => !edge p x) := by
    rw [List.filter_filter]
    simp only [Bool.and_comm]
  rw [comb]
  omega

/-- Place two independent classes into two slots. The new early slot
    consists of marked vertices and pays for the marks in C. -/
theorem split (symm : Symmetric edge) (cf : ClawFree edge)
    (C P : List V) (m : V → Bool)
    (hc : Stable edge C) (nc : C.Nodup)
    (hp : Stable edge P) (mp : Marked m P) :
    ∃ I D, (I ++ D).Perm (C ++ P) ∧ Stable edge I ∧ Stable edge D ∧
      Marked m I ∧ C.countP m ≤ I.length := by
  by_cases h : ∃ p ∈ P, ∃ a ∈ C, m a = false ∧ edge p a = true
  · obtain ⟨p, inP, a, inC, ma, pa⟩ := h
    obtain ⟨l, r, eq⟩ := List.mem_iff_append.mp inP
    let tail := l ++ r
    have perm : P.Perm (p :: tail) := eq ▸ List.perm_middle
    have sub : ∀ x ∈ tail, x ∈ P := fun x hx => perm.mem_iff.mpr (by simp [hx])
    let m' := fun x => m x && !edge p x
    have st : Stable edge tail := fun x hx y hy => hp x (sub x hx) y (sub y hy)
    have mk : Marked m' tail := by
      intro x hx
      simp [m', mp x (sub x hx), hp p inP x (sub x hx)]
    have shorter : tail.length < P.length := by
      have := perm.length_eq
      simp at this
      omega
    obtain ⟨I,D,bij,si,sd,mi,count⟩ := split symm cf C tail m' hc nc st mk
    refine ⟨p :: I, D, ?_, ?_, sd, ?_, ?_⟩
    · exact (bij.cons p).trans
        (List.perm_middle.symm.trans (perm.symm.append_left C))
    · intro x hx y hy
      simp only [List.mem_cons] at hx hy
      rcases hx with rfl|hx <;> rcases hy with rfl|hy
      · exact hp _ inP _ inP
      · simpa [m'] using (Bool.and_eq_true _ _).mp (mi y hy) |>.2
      · rw [symm]
        simpa [m'] using (Bool.and_eq_true _ _).mp (mi x hx) |>.2
      · exact si x hx y hy
    · intro x hx
      rcases List.mem_cons.mp hx with h|hx
      · exact h.symm ▸ mp p inP
      · exact ((Bool.and_eq_true _ _).mp (mi x hx)).1
    · have step := loss cf hc nc inC pa ma
      change C.countP m ≤ C.countP m' + 1 at step
      simp only [List.length_cons]
      omega
  · let B := C.filter (fun x => !m x)
    refine ⟨C.filter m, B ++ P, ?_, ?_, ?_, ?_, ?_⟩
    · rw [← List.append_assoc]
      exact (List.filter_append_perm m C).append_right P
    · exact fun x hx y hy => hc _ (List.mem_filter.mp hx).1 _ (List.mem_filter.mp hy).1
    · have off : ∀ p ∈ P, ∀ a ∈ B, edge p a = false := by
        intro p inp a ina
        obtain ⟨ina, notm⟩ := List.mem_filter.mp ina
        cases he : edge p a with
        | false => rfl
        | true => exact False.elim (h ⟨p, inp, a, ina, by simpa using notm, he⟩)
      intro x hx y hy
      rcases List.mem_append.mp hx with hx|hx <;> rcases List.mem_append.mp hy with hy|hy
      · exact hc x (List.mem_filter.mp hx).1 y (List.mem_filter.mp hy).1
      · rw [symm]; exact off y hy x hx
      · exact off x hx y hy
      · exact hp x hx y hy
    · exact fun x hx => (List.mem_filter.mp hx).2
    · simp only [List.countP_eq_length_filter, Nat.le_refl]
termination_by P.length

/-- Work from the last class back to the first. Slot zero is this round's
    response. D and T are the revised first class and remaining schedule. -/
theorem sweep (symm : Symmetric edge) (cf : ClawFree edge) (m : V → Bool)
    (S : List (List V)) (ok : Plan edge S) (nd : S.flatten.Nodup) :
    ∃ I T, (I ++ T.flatten).Perm S.flatten ∧ Stable edge I ∧ Marked m I ∧
      Plan edge T ∧ S.flatten.countP m + cost T ≤ cost S := by
  induction S with
  | nil => exact ⟨[], [], by simp, by simp [Stable], by simp [Marked],
                   by simp [Plan], by simp [cost]⟩
  | cons C S ih =>
    have nc := List.nodup_append.mp (show (C ++ S.flatten).Nodup from nd)
    obtain ⟨P,T,b1,sp,mp,ot,h1⟩ :=
      ih (fun D h => ok D (by simp [h])) nc.2.1
    obtain ⟨I,D,b2,si,sd,mi,h2⟩ :=
      split symm cf C P m (ok C (by simp)) nc.1 sp mp
    have bij : (I ++ (D :: T).flatten).Perm (C :: S).flatten := by
      simp only [List.flatten_cons, ← List.append_assoc]
      apply (b2.append_right T.flatten).trans
      rw [List.append_assoc]
      exact b1.append_left C
    refine ⟨I,D :: T, bij, si, mi, ?_, ?_⟩
    · intro X h
      rcases List.mem_cons.mp h with h|h
      · exact h.symm ▸ sd
      · exact ot X h
    · have sizes := bij.length_eq
      simp only [cost, List.flatten_cons, List.countP_append, List.length_append] at sizes ⊢
      omega

/-- Each positive-sum coloring gives a Painter budget on a claw-free graph. -/
theorem painter (symm : Symmetric edge) (cf : ClawFree edge)
    (b : Nat) (xs : List V) (nd : xs.Nodup) (h : Colorable edge xs b) :
    Affordable edge xs b := by
  induction b using Nat.strongRecOn generalizing xs with
  | ind b ih =>
    obtain ⟨S,perm,plan,bound⟩ := h
    rw [Affordable]
    right
    intro m pos
    obtain ⟨I,T,bij,si,mi,ot,save⟩ := sweep symm cf m S plan (perm.symm.nodup nd)
    rw [perm.countP_eq m] at save
    have next : cost T < b := by omega
    by_cases hnil : I = []
    · -- An empty first slot can be discarded by restarting with the cheaper
      -- coloring of the identical graph, without playing a move.
      subst I
      simp only [List.nil_append] at bij
      have cheap := ih (cost T) next xs nd ⟨T, bij.trans perm, ot, Nat.le_refl _⟩
      rw [Affordable] at cheap
      rcases cheap with hx|moves
      · simp [hx] at pos
      · obtain ⟨J,ys,k,p,ne,st,mk,hk,_,rest⟩ := moves m pos
        exact ⟨J,ys,k,p,ne,st,mk,by omega,by omega,rest⟩
    · have nd' := (List.nodup_append.mp ((bij.trans perm).symm.nodup nd)).2.1
      exact ⟨I,T.flatten,cost T,bij.trans perm,hnil,si,mi,by omega,next,
             ih (cost T) next T.flatten nd' ⟨T,List.Perm.refl _,ot,Nat.le_refl _⟩⟩

/-- Lister's all-vertices strategy, with no graph restriction. -/
theorem lister (b : Nat) (xs : List V) (h : Affordable edge xs b) :
    Colorable edge xs b := by
  induction b using Nat.strongRecOn generalizing xs with
  | ind b ih =>
    rw [Affordable] at h
    by_cases hx : xs = []
    · exact ⟨[], by simp [hx], by simp [Plan], by simp [cost]⟩
    · have moves := h.resolve_left hx
      obtain ⟨I,ys,k,perm,_,si,_,bill,lt,rest⟩ :=
        moves (fun _ => true) (by simpa using List.length_pos_iff.mpr hx)
      obtain ⟨T,p,ot,low⟩ := ih k lt ys rest
      have eq : ((I :: T).flatten).Perm xs :=
        (p.append_left I).trans perm
      refine ⟨I :: T,eq,?_,?_⟩
      · intro X hX
        rcases List.mem_cons.mp hX with hX|hX
        · exact hX.symm ▸ si
        · exact ot X hX
      · have len := eq.length_eq
        simp only [List.flatten_cons] at len
        simp only [cost, len]
        simp at bill
        omega

/-- The entire set of achievable budgets agrees, hence so do the minima. -/
theorem exactBudget (symm : Symmetric edge) (cf : ClawFree edge)
    (xs : List V) (nd : xs.Nodup) (b : Nat) :
    Affordable edge xs b ↔ Colorable edge xs b :=
  ⟨lister b xs, painter symm cf b xs nd⟩

#print axioms split
#print axioms sweep
#print axioms painter
#print axioms lister
#print axioms exactBudget


/-- Relaxing the conflict relation never hurts Painter. -/
theorem relax {sub : V → V → Bool} (weak : ∀ a b, edge a b = false → sub a b = false)
    (b : Nat) (xs : List V) (h : Affordable edge xs b) :
    Affordable sub xs b := by
  induction b using Nat.strongRecOn generalizing xs with
  | ind b ih =>
    rw [Affordable] at h ⊢
    rcases h with h|moves
    · exact Or.inl h
    right
    intro m pos
    obtain ⟨I,ys,k,bij,ne,st,mk,bill,lt,rest⟩ := moves m pos
    exact ⟨I,ys,k,bij,ne,fun a ha c hc => weak a c (st a ha c hc),
      mk,bill,lt,ih k lt ys rest⟩

abbrev Cell := Nat × Nat

def rook (x y : Cell) : Bool :=
  decide (x ≠ y ∧ (x.1 = y.1 ∨ x.2 = y.2))

private theorem rookSymm : Symmetric rook := by
  intro x y
  simp [rook, eq_comm]

theorem rookFree : ClawFree rook := by
  unfold ClawFree
  simp only [rook, decide_eq_true_eq, decide_eq_false_iff_not]
  grind

/-- Any finite board, with no restriction on its shape. -/
theorem board (xs : List Cell) (nd : xs.Nodup) (b : Nat) :
    Affordable rook xs b ↔ Colorable rook xs b :=
  exactBudget rookSymm rookFree xs nd b

private theorem full {xs ys : List V} (nd : xs.Nodup)
    (sub : xs ⊆ ys) (len : ys.length ≤ xs.length) : ys.Perm xs := by
  induction xs generalizing ys with
  | nil => simp at len; simp [len]
  | cons x xs ih =>
    obtain ⟨l,r,eq⟩ := List.mem_iff_append.mp (sub (List.mem_cons_self ..))
    have p : ys.Perm (x :: (l ++ r)) := eq ▸ List.perm_middle
    have ll := p.length_eq
    obtain ⟨notin,nod⟩ := List.nodup_cons.mp nd
    have smaller : xs ⊆ l ++ r := by
      intro v hv
      have mem := p.mem_iff.mp (sub (List.mem_cons_of_mem x hv))
      rcases List.mem_cons.mp mem with h|h
      · subst v
        exact (notin hv).elim
      · exact h
    exact p.trans ((ih nod smaller (by simp only [List.length_cons] at ll len; omega)).cons x)

private theorem atMost (m : Nat) (C : List Cell) (nd : C.Nodup)
    (bound : ∀ x ∈ C, x.1 < m) (rows : ∀ x ∈ C, ∀ y ∈ C, x.1 = y.1 → x = y) :
    C.length ≤ m := by
  have inj : (C.map Prod.fst).Nodup := by
    apply List.pairwise_map.mpr
    exact List.Pairwise.imp_of_mem (fun hx hy h eq => h (rows _ hx _ hy eq)) nd
  have sub : C.map Prod.fst ⊆ List.range m := by
    intro v hv
    obtain ⟨x,hx,rfl⟩ := List.mem_map.mp hv
    exact List.mem_range.mpr (bound x hx)
  simpa using inj.length_le_of_subset sub

private theorem lower (m n : Nat) (S : List (List Cell))
    (nd : S.flatten.Nodup)
    (bound : ∀ x ∈ S.flatten, x.1 < m)
    (rows : ∀ C ∈ S, ∀ x ∈ C, ∀ y ∈ C, x.1 = y.1 → x = y)
    (enough : m*n ≤ S.flatten.length) :
    m*n*(n+1) ≤ 2 * cost S := by
  induction n generalizing S with
  | zero => simp
  | succ n ih =>
    cases S with
    | nil =>
      simp [Nat.mul_succ] at enough
      have : m = 0 := by omega
      simp [this]
    | cons C S =>
      have cut := List.nodup_append.mp (show (C ++ S.flatten).Nodup from nd)
      have cap := atMost m C cut.1 (fun x hx => bound x (by simp [hx]))
        (rows C (by simp))
      have tail : m*n ≤ S.flatten.length := by
        simp only [List.flatten_cons,List.length_append,Nat.mul_succ] at enough
        omega
      have h := ih S cut.2.1 (fun x hx => bound x (by simp [hx]))
        (fun D hd => rows D (by simp [hd])) tail
      rw [cost]
      rw [List.flatten_cons] at enough
      have arith : m*(n+1)*(n+1+1) = m*n*(n+1)+2*(m*(n+1)) := by grind
      rw [arith]
      omega

private theorem lengths (m : Nat) (S : List (List Cell)) (sizes : ∀ C ∈ S, C.length = m) :
    S.flatten.length = m*S.length ∧ 2*cost S = m*S.length*(S.length+1) := by
  induction S with
  | nil => simp [cost]
  | cons C S ih =>
    obtain ⟨len,price⟩ := ih (fun D hd => sizes D (by simp [hd]))
    have hc := sizes C (by simp)
    simp only [cost, List.flatten_cons,List.length_append,List.length_cons,hc,len]
    constructor <;> grind

private theorem cyclic (i t n : Nat) (hi : i < n) (ht : t < n) :
    (i+t)%n = if i+t < n then i+t else i+t-n := by
  split
  · exact Nat.mod_eq_of_lt (by omega)
  · rw [Nat.mod_eq_sub_mod (by omega)]
    exact Nat.mod_eq_of_lt (by omega)

private theorem schedule (m n : Nat) (mn : m ≤ n) (xs : List Cell)
    (nd : xs.Nodup) (num : xs.length = m*n)
    (inside : ∀ x ∈ xs, x.1 < m ∧ x.2 < n) :
    ∃ S, S.flatten.Perm xs ∧ Plan rook S ∧ 2*cost S = m*n*(n+1) := by
  let slot (t : Nat) := (List.range m).map fun i => (i,(i+t)%n)
  let S := (List.range n).map slot
  have sn : S.length = n := by simp [S]
  have sizes : ∀ C ∈ S, C.length = m := by
    intro C h
    obtain ⟨t,_,rfl⟩ := List.mem_map.mp h
    simp [slot]
  obtain ⟨size,price⟩ := lengths m S sizes
  rw [sn] at size price
  refine ⟨S,full nd ?_ (by omega),?_,price⟩
  · intro x hx
    obtain ⟨hi,hj⟩ := inside x hx
    let t := if x.1 ≤ x.2 then x.2-x.1 else n+x.2-x.1
    have ht : t < n := by unfold t; split <;> omega
    apply List.mem_flatten.mpr
    refine ⟨slot t, List.mem_map.mpr ⟨t, List.mem_range.mpr ht,rfl⟩,
      List.mem_map.mpr ⟨x.1,List.mem_range.mpr hi,?_⟩⟩
    change (x.1,(x.1+t)%n) = x
    rw [cyclic _ _ _ (by omega) ht]
    apply Prod.ext
    · rfl
    · simp only
      unfold t
      split <;> split <;> omega
  · intro C h x hx y hy
    obtain ⟨t,ht,rfl⟩ := List.mem_map.mp h
    obtain ⟨i,hi,rfl⟩ := List.mem_map.mp hx
    obtain ⟨j,hj,rfl⟩ := List.mem_map.mp hy
    simp only [List.mem_range] at ht hi hj
    simp only [rook, decide_eq_false_iff_not]
    rintro ⟨ne,same⟩
    change i = j ∨ (i+t)%n = (j+t)%n at same
    have hij : i = j := by
      rw [cyclic i t n (by omega) ht, cyclic j t n (by omega) ht] at same
      split at same <;> split at same <;> omega
    subst j
    exact ne rfl

/-- Every graph between the union of the row cliques and the rook graph.
    In particular this covers all Cartesian products H □ K_n on m ≤ n rows. -/
theorem rectangle (g : Cell → Cell → Bool)
    (maximal : ∀ a b, rook a b = false → g a b = false)
    (rows : ∀ a b : Cell, a.1 = b.1 → g a b = false → a = b)
    (m n : Nat) (mn : m ≤ n) (xs : List Cell) (nd : xs.Nodup)
    (num : xs.length = m*n) (inside : ∀ x ∈ xs, x.1 < m ∧ x.2 < n) (b : Nat) :
    (Affordable g xs b ↔ m*n*(n+1) ≤ 2*b) ∧
    (Colorable g xs b ↔ m*n*(n+1) ≤ 2*b) := by
  have hi : m*n*(n+1) ≤ 2*b → Affordable g xs b := by
    intro budget
    obtain ⟨S,perm,plan,price⟩ := schedule m n mn xs nd num inside
    exact relax maximal b xs ((board xs nd b).mpr ⟨S,perm,plan,by omega⟩)
  have lo : Colorable g xs b → m*n*(n+1) ≤ 2*b := by
    rintro ⟨S,p,ok,price⟩
    have len := p.length_eq
    have test := lower m n S (p.symm.nodup nd)
      (fun x hx => (inside x (p.mem_iff.mp hx)).1)
      (fun C h x hx y hy he => rows x y he (ok C h x hx y hy)) (by omega)
    omega
  exact ⟨⟨fun a => lo (lister b xs a),hi⟩,⟨lo,fun a => lister b xs (hi a)⟩⟩

/-- Number the vertices of the first factor from zero through m-1. -/
def productGraph (H : Nat → Nat → Bool) (a b : Cell) : Bool :=
  decide (a ≠ b ∧ (a.1 = b.1 ∨ (a.2 = b.2 ∧ H a.1 b.1 = true)))

theorem cartesian (H : Nat → Nat → Bool) (m n : Nat) (mn : m ≤ n)
    (xs : List Cell) (nd : xs.Nodup) (num : xs.length = m*n)
    (inside : ∀ x ∈ xs, x.1 < m ∧ x.2 < n) (b : Nat) :
    (Affordable (productGraph H) xs b ↔ m*n*(n+1) ≤ 2*b) ∧
    (Colorable (productGraph H) xs b ↔ m*n*(n+1) ≤ 2*b) := by
  refine rectangle (productGraph H) ?_ ?_ m n mn xs nd num inside b
  · intro a c
    simp only [rook, productGraph, decide_eq_false_iff_not]
    grind
  · intro a c
    simp only [productGraph, decide_eq_false_iff_not]
    grind

theorem fullRook (m n : Nat) (mn : m ≤ n)
    (xs : List Cell) (nd : xs.Nodup) (num : xs.length = m*n)
    (inside : ∀ x ∈ xs, x.1 < m ∧ x.2 < n) (b : Nat) :
    (Affordable rook xs b ↔ m*n*(n+1) ≤ 2*b) ∧
    (Colorable rook xs b ↔ m*n*(n+1) ≤ 2*b) := by
  refine rectangle rook (fun _ _ h => h) ?_ m n mn xs nd num inside b
  intro a c
  simp only [rook, decide_eq_false_iff_not]
  grind

#print axioms relax
#print axioms rookFree
#print axioms board
#print axioms rectangle
#print axioms cartesian
#print axioms fullRook

end SlowColor
