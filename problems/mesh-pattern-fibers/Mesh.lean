import Std

namespace Mesh

structure Host (n : Nat) where
  up : Nat → Nat → Bool
  region : ∀ i j, up i j → i < j ∧ j < n
  asc : ∀ i j k, i < j → j < k → k < n → up i j → up j k → up i k
  desc : ∀ i j k, i < j → j < k → k < n → ¬up i j → ¬up j k → ¬up i k
  avoid : ∀ i j k, i < j → j < k → k < n → up i j → up i k → up j k

structure Code (n : Nat) where
  left : Nat → Nat
  bounds : ∀ j, left j ≤ j
  endZero : ∀ j, n ≤ j → left j = 0
  nested : ∀ j k, j < k → k < n → left k ≤ j → left k ≤ left j

variable {n : Nat}

def decode (c : Code n) : Host n where
  up i j := decide (i < j ∧ j < n ∧ c.left j ≤ i)
  region := by simp; omega
  asc := by
    intro i j k ij jk kn
    simp only [decide_eq_true_eq]
    intro a b
    have := c.nested j k jk kn b.2.2
    omega
  desc := by simp; omega
  avoid := by simp; omega

theorem start_exists (p : Host n) (j : Nat) :
    ∃ a, a ≤ j ∧ (n ≤ j → a = 0) ∧
      ∀ i, p.up i j ↔ i < j ∧ j < n ∧ a ≤ i := by
  by_cases endp : n ≤ j
  · refine ⟨0,by omega,by simp,?_⟩
    intro i
    have := p.region i j
    grind
  have up : ∀ i k, i < k → k < j → p.up i j → p.up k j := by
    intro i k ik kj h
    by_cases t : p.up i k
    · exact p.avoid i k j ik kj (by omega) t h
    · apply Classical.byContradiction; intro g
      exact p.desc i k j ik kj (by omega) t g h
  have find : ∀ b, b ≤ j → ∃ a, a ≤ b ∧ ∀ i, i < b → (p.up i j ↔ a ≤ i) := by
    intro b
    induction b with
    | zero => exact fun _ => ⟨0,by omega,by omega⟩
    | succ b ih =>
      intro h
      by_cases t : p.up b j
      · obtain ⟨a,ha,hp⟩ := ih (by omega)
        refine ⟨a,by omega,?_⟩
        intro i hi
        by_cases e : i = b
        · subst i; exact iff_of_true t ha
        · exact hp i (by omega)
      · refine ⟨b+1,by omega,?_⟩
        intro i hi
        have g := up i b
        by_cases e : i = b
        · subst i; simp [t]
        · have h' : ¬p.up i j := fun z => t (g (by omega) (by omega) z)
          simp [h',Nat.not_le.mpr hi]
  obtain ⟨a,h,t⟩ := find j (by omega)
  refine ⟨a,h,by omega,?_⟩
  intro i
  have := p.region i j
  by_cases hi : i < j
  · rw [t i hi]; omega
  · grind

noncomputable def encode (p : Host n) : Code n where
  left j := (start_exists p j).choose
  bounds j := (start_exists p j).choose_spec.1
  endZero j := (start_exists p j).choose_spec.2.1
  nested := by
    intro j k jk kn h
    have uj := (start_exists p j).choose_spec
    have uk := (start_exists p k).choose_spec
    let i := (start_exists p j).choose
    by_cases e : i < j
    · have a := (uj.2.2 i).mpr ⟨e,by omega,Nat.le_refl _⟩
      have b := (uk.2.2 j).mpr ⟨jk,kn,h⟩
      exact ((uk.2.2 i).mp (p.asc i j k e jk kn a b)).2.2
    · exact Nat.le_trans h (Nat.le_of_not_lt e)

theorem inverse_host (p : Host n) : decode (encode p) = p := by
  cases p with
  | mk up r a d v =>
    simp only [decode, Host.mk.injEq]
    funext i j
    apply Bool.eq_iff_iff.mpr
    rw [decide_eq_true_eq]
    exact ((start_exists (Host.mk up r a d v) j).choose_spec.2.2 i).symm

theorem inverse_code (c : Code n) : encode (decode c) = c := by
  cases c with
  | mk f b e h =>
    simp only [encode, Code.mk.injEq]
    funext j
    have s := (start_exists (decode (Code.mk f b e h)) j).choose_spec
    generalize (start_exists (decode (Code.mk f b e h)) j).choose = a at *
    have t := s.2.2
    simp only [decode, decide_eq_true_eq] at t
    have := b j
    have := e j
    have := t a
    have := t (f j)
    omega

#print axioms inverse_host
#print axioms inverse_code
end Mesh

namespace Mesh
variable {α : Type} [DecidableEq α]

def fiber (xs : List α) (f : α → Nat) (t : Nat) :=
  xs.filter fun x => f x == t

def EqualCounts (xs : List α) (f g : α → Nat) :=
  ∀ t, (fiber xs f t).length = (fiber xs g t).length

variable {xs : List α} {f g : α → Nat}

omit [DecidableEq α] in
theorem flipCounts (h : EqualCounts xs f g) : EqualCounts xs g f :=
  fun t => (h t).symm

def transport (h : EqualCounts xs f g) (x : {a // a ∈ xs}) : {a // a ∈ xs} :=
  let i := (fiber xs f (f x.val)).idxOf x.val
  have hi : i < (fiber xs g (f x.val)).length := by
    rw [← h]
    exact List.idxOf_lt_length_of_mem (by simp [fiber, x.property])
  ⟨(fiber xs g (f x.val))[i], (List.mem_filter.mp (List.getElem_mem hi)).1⟩

theorem preserves (h : EqualCounts xs f g) (x : {a // a ∈ xs}) :
    g (transport h x).val = f x.val := by
  have ht : (transport h x).val ∈ fiber xs g (f x.val) := List.getElem_mem _
  exact beq_iff_eq.mp (List.mem_filter.mp ht).2

theorem undo (nd : xs.Nodup) (h : EqualCounts xs f g) (x : {a // a ∈ xs}) :
    transport (flipCounts h) (transport h x) = x := by
  apply Subtype.ext
  have score := preserves h x
  let i := (fiber xs f (f x.val)).idxOf x.val
  have mem : x.val ∈ fiber xs f (f x.val) := by simp [fiber, x.property]
  have hi : i < (fiber xs g (f x.val)).length := by
    rw [← h]
    exact List.idxOf_lt_length_of_mem mem
  have member := List.getElem_mem hi
  have idx : (fiber xs g (f x.val)).idxOf (transport h x).val = i := by
    have uniq : (fiber xs g (f x.val)).Nodup := nd.filter _
    exact uniq.eq_of_getElem_eq (List.idxOf_lt_length_of_mem member) hi (List.getElem_idxOf _)
  let y := transport h x
  have index : (fiber xs g (g y.val)).idxOf y.val = i := by
    change (fiber xs g (g (transport h x).val)).idxOf (transport h x).val = i
    rw [score,idx]
  have finish : ∀ t j, ∀ hj : j < (fiber xs f t).length, t = f x.val → j = i →
      (fiber xs f t)[j] = x.val := by
    intro t j hj ht he
    subst t j
    exact List.getElem_idxOf hj
  exact finish (g y.val) ((fiber xs g (g y.val)).idxOf y.val) (by rw [index,h]; change i < (fiber xs g (g (transport h x).val)).length; rw [score]; exact hi) score index

#print axioms preserves
#print axioms undo
end Mesh

namespace Mesh

structure Pattern where
  rising : Bool
  shaded : Nat → Nat → Bool

def cell (x y : Bool) := x.toNat + y.toNat

def statistic (n : Nat) (up : Nat → Nat → Bool) (p : Pattern) : Nat :=
  let less := fun i j => if i < j then up i j else (j < i && !up j i)
  let sites := List.range n
  (sites.map fun i => (sites.filter fun j =>
    i < j && up i j == p.rising &&
    sites.all fun k => k == i || k == j ||
      !p.shaded (cell (decide (i < k)) (decide (j < k)))
        (cell (less i k) (less j k))).length).sum

variable {n : Nat}

def exponent (p : Pattern) (c : Code n) :=
  statistic n (fun i j => decide (i < j ∧ j < n ∧ c.left j ≤ i)) p

def occurrences (p : Pattern) (v : Host n) := statistic n v.up p

theorem complete (cs : List (Code n)) (all : ∀ c, c ∈ cs) (nd : cs.Nodup) :
    (∀ v, v ∈ cs.map decode) ∧ (cs.map decode).Nodup := by
  constructor
  · exact fun v => List.mem_map.mpr ⟨encode v, all _, inverse_host v⟩
  · rw [List.Nodup, List.pairwise_map]
    apply nd.imp
    intro a b h eq
    have := congrArg encode eq
    rw [inverse_code,inverse_code] at this
    exact h this

theorem coefficient (cs : List (Code n)) (p : Pattern) (t : Nat) :
    (fiber (cs.map decode) (occurrences p) t).length =
      (fiber cs (exponent p) t).length := by
  unfold fiber
  rw [List.filter_map,List.length_map]
  rfl

theorem occurrence_bijection [DecidableEq (Host n)] (cs : List (Code n))
    (all : ∀ c, c ∈ cs) (nd : cs.Nodup) (p q : Pattern)
    (eq : EqualCounts (cs.map decode) (occurrences p) (occurrences q)) :
    ∃ F G : Host n → Host n, (∀ v, G (F v) = v) ∧ (∀ v, F (G v) = v) ∧
      ∀ v, occurrences q (F v) = occurrences p v := by
  obtain ⟨full,uniq⟩ := complete cs all nd
  refine ⟨fun v => (transport eq ⟨v,full v⟩).val,
          fun v => (transport (flipCounts eq) ⟨v,full v⟩).val, ?_, ?_, ?_⟩
  · exact fun v => congrArg Subtype.val (undo uniq eq ⟨v,full v⟩)
  · exact fun v => congrArg Subtype.val (undo uniq (flipCounts eq) ⟨v,full v⟩)
  · exact fun v => preserves eq ⟨v,full v⟩

#print axioms complete
#print axioms coefficient
#print axioms occurrence_bijection
end Mesh
