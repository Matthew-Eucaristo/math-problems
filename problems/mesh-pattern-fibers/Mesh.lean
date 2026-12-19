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

namespace Mesh
variable {n : Nat}

def extend (n a : Nat) (u : Nat → Nat) (j : Nat) := if j = n then a else u j

def tuples : Nat → List (Nat → Nat)
  | 0 => [fun _ => 0]
  | n+1 => (List.range (n+1)).flatMap fun a => (tuples n).map (extend n a)

theorem tuple_mem (u : Nat → Nat) :
    u ∈ tuples n ↔ (∀ i, u i ≤ i) ∧ (∀ i, n ≤ i → u i = 0) := by
  induction n generalizing u with
  | zero =>
    simp [tuples,funext_iff]
    grind
  | succ n ih =>
    simp only [tuples,List.mem_flatMap,List.mem_range,List.mem_map,ih]
    constructor
    · rintro ⟨a,ha,v,⟨b,e⟩,rfl⟩
      unfold extend
      constructor <;> intros <;> split <;> grind
    · rintro ⟨b,e⟩
      refine ⟨u n,by have := b n; omega,fun i => if i = n then 0 else u i,⟨?_,?_⟩,?_⟩
      · intro i; dsimp; split <;> grind
      · intro i hi; dsimp; split <;> grind
      · funext i; simp [extend]; grind

theorem tuples_nd (n : Nat) : (tuples n).Nodup := by
  induction n with
  | zero => simp [tuples]
  | succ n ih =>
    rw [tuples,List.Nodup,List.pairwise_flatMap]
    constructor
    · intro a _
      rw [List.pairwise_map]
      have aux (l : List (Nat → Nat)) (hl : l.Nodup) (sub : l ⊆ tuples n) :
          l.Pairwise (fun f g => extend n a f ≠ extend n a g) := by
        induction l with
        | nil => simp
        | cons f l recu =>
          rw [List.pairwise_cons]
          obtain ⟨hf,hn⟩ := List.nodup_cons.mp hl
          have sl : l ⊆ tuples n := fun x hx => sub (List.mem_cons_of_mem _ hx)
          refine ⟨?_,recu hn sl⟩
          intro g hg he
          have eq : f = g := by
            funext i
            by_cases hi : i = n
            · subst i
              rw [((tuple_mem _).mp (sub (List.mem_cons_self ..))).2 _ (by omega),
                ((tuple_mem _).mp (sl hg)).2 _ (by omega)]
            · simpa [extend,hi] using congrFun he i
          exact hf (eq ▸ hg)
      exact aux _ ih (fun _ h => h)
    · apply List.nodup_range.imp
      intro a b ne x hx y hy eq
      obtain ⟨u,_,rfl⟩ := List.mem_map.mp hx
      obtain ⟨v,_,rfl⟩ := List.mem_map.mp hy
      exact ne (by simpa [extend] using congrFun eq n)

abbrev nestedAt (n : Nat) (f : Nat → Nat) :=
  ∀ i j : Fin n, i.val < j.val → f j.val ≤ i.val → f j.val ≤ f i.val

def checkTuple (n : Nat) (f : {u // u ∈ tuples n}) : Option (Code n) :=
  if h : nestedAt n f.val then
    some ⟨f.val,((tuple_mem _).mp f.property).1,((tuple_mem _).mp f.property).2,
      fun i j ij jn => h ⟨i,by omega⟩ ⟨j,jn⟩ ij⟩
  else none

def codes (n : Nat) := (tuples n).attach.filterMap (checkTuple n)

theorem codes_full (c : Code n) : c ∈ codes n := by
  let f : {u // u ∈ tuples n} := ⟨c.left,(tuple_mem _).mpr ⟨c.bounds,c.endZero⟩⟩
  have ok : nestedAt n f.val := fun i j h => c.nested _ _ h j.isLt
  exact List.mem_filterMap.mpr ⟨f,List.mem_attach _ _,by unfold checkTuple; rw [dite_eq_left ok]⟩

theorem codes_nd (n : Nat) : (codes n).Nodup := by
  have nd : ((tuples n).attach.map Subtype.val).Nodup := by simpa using tuples_nd n
  rw [List.Nodup,List.pairwise_map] at nd
  rw [codes,List.Nodup,List.pairwise_filterMap]
  apply nd.imp
  intro f g ne a ha b hb e
  unfold checkTuple at ha hb
  split at ha <;> split at hb <;> simp_all
  grind

structure Perm132 (n : Nat) where
  val : Fin n → Fin n
  injective : ∀ i j, val i = val j → i = j
  avoids : ∀ i j k, i < j → j < k → val i < val j → val i < val k → val j < val k

def below (p : Host n) (x y : Fin n) :=
  if x < y then p.up x.val y.val else (y < x && !p.up y.val x.val)

theorem total (p : Host n) (x y : Fin n) : below p x y ↔ x ≠ y ∧ ¬below p y x := by
  unfold below
  split <;> split <;> simp <;> grind

theorem trans (p : Host n) (x y z : Fin n)
    (a : below p x y) (b : below p y z) : below p x z := by
  have asc (i j k : Fin n) (h : i < j) (g : j < k) := p.asc _ _ _ h g k.isLt
  have desc (i j k : Fin n) (h : i < j) (g : j < k) := p.desc _ _ _ h g k.isLt
  have xy := (total _ _ _).mp a
  have yz := (total _ _ _).mp b
  have xz : x ≠ z := by rintro rfl; exact xy.2 b
  unfold below at a b ⊢
  split at a <;> split at b <;> split <;> (try simp_all only [Bool.and_eq_true,decide_eq_true_eq,
    Bool.not_eq_true']) <;> grind

def rank (p : Host n) (i : Fin n) : Fin n :=
  ⟨((List.finRange n).filter (fun j => below p j i)).length,by
    have h : ¬below p i i := fun hz => ((total _ _ _).mp hz).1 rfl
    have lt := (List.length_filter_lt_length_iff_exists
      (p := fun j => below p j i) (l := List.finRange n)).mpr ⟨i,List.mem_finRange _,h⟩
    simpa using lt⟩

theorem lt_rank (p : Host n) (x y : Fin n) (h : below p x y) :
    rank p x < rank p y := by
  let a := fun j => below p j x
  let b := fun j => below p j y
  have eq : (fun j => a j && b j) = a := by
    funext j
    apply Bool.eq_iff_iff.mpr
    simp only [Bool.and_eq_true]
    exact ⟨And.left,fun hj => ⟨hj,trans p j x y hj h⟩⟩
  have hh := (List.length_filter_lt_length_iff_exists
    (p := a) (l := (List.finRange n).filter b)).mpr
      ⟨x,List.mem_filter.mpr ⟨List.mem_finRange _,h⟩,fun hx => ((total _ _ _).mp hx).1 rfl⟩
  rw [List.filter_filter,eq] at hh
  exact hh

theorem rank_iff (p : Host n) (x y : Fin n) : rank p x < rank p y ↔ below p x y := by
  refine ⟨fun h => (total _ _ _).mpr ⟨?_,?_⟩,lt_rank p x y⟩
  · rintro rfl; omega
  · intro a; have := lt_rank p y x a; omega

theorem perm {f : Fin n → Fin n} (inj : ∀ i j, f i = f j → i = j) :
    ((List.finRange n).map f).Perm (List.finRange n) := by
  have nd : ((List.finRange n).map f).Nodup := by
    rw [List.Nodup,List.pairwise_map]
    exact (List.nodup_finRange _).imp fun ne he => ne (inj _ _ he)
  apply (List.perm_ext_iff_of_nodup nd (List.nodup_finRange _)).mpr
  intro a
  refine ⟨fun _ => List.mem_finRange _,fun _ => ?_⟩
  apply Classical.byContradiction
  intro ha
  have aux : ∀ (l v : List (Fin n)), l.Nodup → l ⊆ v → l.length ≤ v.length := by
    intro l
    induction l with
    | nil => simp
    | cons b l ih =>
      intro v h hv
      have hb := hv (List.mem_cons_self ..)
      have sub : l ⊆ v.erase b := by
        intro c hc
        have ne : c ≠ b := by rintro rfl; exact (List.nodup_cons.mp h).1 hc
        exact (List.mem_erase_of_ne ne).mpr (hv (List.mem_cons_of_mem _ hc))
      have ht := ih _ (List.nodup_cons.mp h).2 sub
      rw [List.length_erase_of_mem hb] at ht
      have := List.length_pos_of_mem hb
      simp only [List.length_cons]
      omega
  have := aux (a :: (List.finRange n).map f) (List.finRange n)
    (List.nodup_cons.mpr ⟨ha,nd⟩) (fun _ _ => List.mem_finRange _)
  simp at this
  omega

theorem compare_rank (p : Host n) (i j : Fin n) (ij : i < j) :
    rank p i < rank p j ↔ p.up i.val j.val := by
  simp [rank_iff,below,ij]

def realize (p : Host n) : Perm132 n where
  val := rank p
  injective i j he := by
    apply Classical.byContradiction
    intro ne
    have h : ¬below p j i := fun h => by have := lt_rank p _ _ h; omega
    have := lt_rank p _ _ ((total _ _ _).mpr ⟨ne,h⟩)
    omega
  avoids i j k ij jk a b :=
    (compare_rank p _ _ jk).mpr (p.avoid _ _ _ ij jk k.isLt
      ((compare_rank p _ _ ij).mp a) ((compare_rank p _ _ (by omega)).mp b))

def upper (q : Perm132 n) (i j : Nat) : Bool :=
  if h : i < j ∧ j < n then decide (q.val ⟨i,by omega⟩ < q.val ⟨j,h.2⟩) else false

theorem upper_iff (q : Perm132 n) (i j : Fin n) (ij : i < j) :
    upper q i.val j.val ↔ q.val i < q.val j := by
  simp [upper,show i.val < j.val from ij,j.isLt]

def table (q : Perm132 n) : Host n where
  up := upper q
  region := by intro i j; unfold upper; split <;> simp_all
  asc := by
    intro i j k ij jk kn
    simp [upper,ij,jk,kn,show j < n by omega, show i < k by omega]
    intros; omega
  desc := by
    intro i j k ij jk kn
    simp [upper,ij,jk,kn,show j < n by omega, show i < k by omega]
    intros; omega
  avoid := by
    intro i j k ij jk kn
    simp [upper,ij,jk,kn,show j < n by omega, show i < k by omega]
    exact q.avoids ⟨i,by omega⟩ ⟨j,by omega⟩ ⟨k,kn⟩ ij jk

theorem recover_table (p : Host n) : table (realize p) = p := by
  have h : upper (realize p) = p.up := by
    funext i j
    apply Bool.eq_iff_iff.mpr
    by_cases a : i < j ∧ j < n
    · exact (upper_iff _ ⟨i,by omega⟩ ⟨j,a.2⟩ a.1).trans
        (compare_rank p _ _ a.1)
    · have off := fun e => a (p.region i j e)
      simp [upper,a]
      grind
  cases p
  exact Host.mk.injEq _ _ _ _ _ _ _ _ _ _ |>.mpr h

theorem table_lt (q : Perm132 n) (i j : Fin n) :
    below (table q) i j ↔ q.val i < q.val j := by
  by_cases ij : i < j
  · simp [below,ij,table,upper_iff q i j ij]
  by_cases ji : j < i
  · have ne := fun h => show i = j from q.injective _ _ h
    simp [below,ij,ji,table,← Bool.not_eq_true,upper_iff q j i ji]
    grind
  have : i = j := by omega
  subst j
  simp [below]

theorem recover_perm (q : Perm132 n) : realize (table q) = q := by
  let r := realize (table q)
  have h (i j : Fin n) : r.val i < r.val j ↔ q.val i < q.val j :=
    (rank_iff (table q) _ _).trans (table_lt _ _ _)
  have same : r.val = q.val := by
    funext i
    let f := fun a : Fin n => decide (a < r.val i)
    let g := fun a : Fin n => decide (a < q.val i)
    have e : f ∘ r.val = g ∘ q.val := by funext j; simp [f,g,h]
    have a := ((perm r.injective).filter f).length_eq
    have b := ((perm q.injective).filter g).length_eq
    rw [List.filter_map,List.length_map,e] at a
    rw [List.filter_map,List.length_map] at b
    have lt (x y : Fin n) (xy : x < y) :
        ((List.finRange n).filter fun j => decide (j < x)).length <
        ((List.finRange n).filter fun j => decide (j < y)).length := by
      have t := (List.length_filter_lt_length_iff_exists
        (p := fun j => decide (j < x))
        (l := (List.finRange n).filter fun j => decide (j < y))).mpr
          ⟨x,by simp [xy],by simp⟩
      rw [List.filter_filter] at t
      have e' : (fun j => decide (j < x) && decide (j < y)) = (fun j => decide (j < x)) := by
        funext j; apply Bool.eq_iff_iff.mpr; simp; omega
      rw [e'] at t
      exact t
    have eq := a.symm.trans b
    unfold f g at eq
    by_cases lo : r.val i < q.val i
    · have := lt _ _ lo; omega
    by_cases hi : q.val i < r.val i
    · have := lt _ _ hi; omega
    omega
  cases q
  exact Perm132.mk.injEq _ _ _ _ _ _ |>.mpr same

def permutations (n : Nat) := ((codes n).map decode).map realize

def score (p : Pattern) (q : Perm132 n) := statistic n (upper q) p

def series (p : Pattern) (n t : Nat) := (fiber (codes n) (exponent p) t).length

theorem series_exact (n : Nat) (p : Pattern) :
    (∀ q : Perm132 n, q ∈ permutations n) ∧ (permutations n).Nodup ∧
    ∀ t, series p n t = (fiber (permutations n) (score p) t).length := by
  have h := complete (codes n) codes_full (codes_nd n)
  refine ⟨fun q => List.mem_map.mpr ⟨table q,h.1 _,recover_perm q⟩,?_,?_⟩
  · rw [permutations,List.Nodup,List.pairwise_map]
    apply h.2.imp
    intro a b ne e
    have := congrArg table e
    rw [recover_table,recover_table] at this
    exact ne this
  · intro t
    have eq : (fun a : Host n => score p (realize a)) = occurrences p := by
      funext a
      change occurrences p (table (realize a)) = _
      rw [recover_table]
    unfold series
    rw [← coefficient]
    unfold fiber permutations
    symm
    rw [List.filter_map,List.length_map]
    simp only [Function.comp_def,show ∀ a : Host n, score p (realize a) = occurrences p a
      from congrFun eq]

theorem matching (n : Nat) (p q : Pattern)
    (eq : EqualCounts (permutations n) (score p) (score q)) :
    ∃ F G : Perm132 n → Perm132 n, (∀ v, G (F v) = v) ∧ (∀ v, F (G v) = v) ∧
      ∀ v, score q (F v) = score p v := by
  classical
  obtain ⟨full,uniq,_⟩ := series_exact n p
  refine ⟨fun v => (transport eq ⟨v,full v⟩).val,
          fun v => (transport (flipCounts eq) ⟨v,full v⟩).val, ?_, ?_, ?_⟩
  · exact fun v => congrArg Subtype.val (undo uniq eq ⟨v,full v⟩)
  · exact fun v => congrArg Subtype.val (undo uniq (flipCounts eq) ⟨v,full v⟩)
  · exact fun v => preserves eq ⟨v,full v⟩

#print axioms perm
#print axioms series_exact
#print axioms matching
end Mesh
