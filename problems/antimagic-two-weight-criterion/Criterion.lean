import Std

namespace TwoWeights

abbrev Edge (n : Nat) := Fin n × Fin n
abbrev Graph (n : Nat) := List (Edge n)
abbrev Marked (n : Nat) := List (Edge n × Nat)
abbrev Vector (n : Nat) := Fin n → Nat
variable {n : Nat}

def pool (g : Graph n) := List.range' 1 (n + g.length)

def load : Marked n → Vector n
  | [], _ => 0
  | (e,a)::es, i => (if i = e.1 ∨ i = e.2 then a else 0) + load es i

def weight (es : Marked n) (v : Vector n) (i : Fin n) := v i + load es i

def proper {α : Type} (g : Graph n) (c : Fin n → α) :=
  ∀ e ∈ g, c e.1 ≠ c e.2

def total (g : Graph n) (es : Marked n) (v : Vector n) :=
  es.map Prod.fst = g ∧
  ((es.map Prod.snd) ++ (List.finRange n).map v).Perm (pool g) ∧ proper g (weight es v)

def exactlyTwo (w : Vector n) :=
  ∃ i j, w i ≠ w j ∧ ∀ x, w x = w i ∨ w x = w j

def chiTwo (g : Graph n) :=
  (∃ es v, total g es v ∧ exactlyTwo (weight es v)) ∧
  ∀ es v, total g es v → ∃ i j, weight es v i ≠ weight es v j

structure State (n : Nat) where
  rest : List Nat
  sums : Vector n

instance : DecidableEq (State n) := fun s t =>
  decidable_of_iff (s.rest = t.rest ∧ ∀ i, s.sums i = t.sums i) (by
    cases s
    cases t
    simp [funext_iff])

def add (e : Edge n) (a : Nat) (s : State n) : State n :=
  ⟨s.rest,fun i => (if i = e.1 ∨ i = e.2 then a else 0) + s.sums i⟩

def states : Graph n → List Nat → List (State n)
  | [], k => [⟨k,fun _ => 0⟩]
  | e::g, k => (k.flatMap fun a => (states g (k.erase a)).map (add e a)).eraseDups

theorem reachable (g : Graph n) (k : List Nat) (s : State n) (h : s ∈ states g k) :
    ∃ es : Marked n, es.map Prod.fst = g ∧
      (es.map Prod.snd ++ s.rest).Perm k ∧ s.sums = load es := by
  induction g generalizing k s with
  | nil =>
    simp [states] at h
    subst s
    exact ⟨[],rfl,.rfl,rfl⟩
  | cons e g ih =>
    rw [states,List.mem_eraseDups] at h
    obtain ⟨a,ha,q⟩ := List.mem_flatMap.mp h
    obtain ⟨u,hu,rfl⟩ := List.mem_map.mp q
    obtain ⟨es,he,hp,hl⟩ := ih _ _ hu
    exact ⟨(e,a)::es,by simp [he],List.cons_perm_iff_perm_erase.mpr ⟨ha,hp⟩,
      by funext i; simp [add,load,hl]⟩

theorem generate (es : Marked n) (k v : List Nat) (hp : (es.map Prod.snd ++ v).Perm k) :
    ∃ s ∈ states (es.map Prod.fst) k, s.rest.Perm v ∧ s.sums = load es := by
  induction es generalizing k with
  | nil =>
    exact ⟨⟨k,fun _ => 0⟩,List.mem_singleton_self _,hp.symm,rfl⟩
  | cons e es ih =>
    obtain ⟨ha,hp'⟩ := List.cons_perm_iff_perm_erase.mp hp
    obtain ⟨s,hs,hr,hf⟩ := ih _ hp'
    refine ⟨add e.1 e.2 s,?_,hr,?_⟩
    · rw [List.map_cons,states,List.mem_eraseDups]
      exact List.mem_flatMap.mpr ⟨_,ha,List.mem_map.mpr ⟨s,hs,rfl⟩⟩
    · funext i; simp [add,load,hf]

def peak (u : Vector n) (c : Fin n → Bool) (b : Bool) :=
  ((((List.finRange n).filter fun i => c i == b).map u).max?).getD 0

def low (s : State n) (c : Fin n → Bool) :=
  s.rest.min?.getD 0 + peak s.sums c false

def removed (s : State n) (c : Fin n → Bool) :=
  ((List.finRange n).filter fun i => !c i).map (fun i => low s c - s.sums i)

def high (s : State n) (c : Fin n → Bool) :=
  (s.rest.filter fun x => !(removed s c).contains x).min?.getD 0 + peak s.sums c true

def predicted (s : State n) (c : Fin n → Bool) (i : Fin n) :=
  if c i then high s c else low s c

def fill (s : State n) (c : Fin n → Bool) (i : Fin n) :=
  predicted s c i - s.sums i

def criterion (g : Graph n) :=
  ∃ s ∈ states g (pool g), ∃ c : Fin n → Bool,
    proper g c ∧ (∃ i, c i = false) ∧ (∃ i, c i = true) ∧
    low s c ≠ high s c ∧ (∀ i, s.sums i ≤ predicted s c i) ∧
    ((List.finRange n).map (fill s c)).Perm s.rest

theorem peak_of_min (u v : Vector n) (c : Fin n → Bool) (i : Fin n)
    (same : ∀ j, c j = c i → v j + u j = v i + u i)
    (least : ∀ j, c j = c i → v i ≤ v j) :
    peak u c (c i) = u i := by
  unfold peak
  have h : (((List.finRange n).filter fun j => c j == c i).map u).max? = some (u i) := by
    apply List.max?_eq_some_iff.mpr
    constructor
    · exact List.mem_map.mpr ⟨i,by simp,rfl⟩
    · intro a ha
      obtain ⟨j,hj,rfl⟩ := List.mem_map.mp ha
      have eq := beq_iff_eq.mp (List.mem_filter.mp hj).2
      have := same j eq
      have := least j eq
      omega
  rw [h]
  rfl

theorem first_in (xs : List Nat) (x : Nat) (h : x ∈ xs) :
    ∃ a, xs.min? = some a := by
  cases eq : xs.min? with
  | none => simp [List.min?_eq_none_iff.mp eq] at h
  | some a => exact ⟨a,rfl⟩

theorem inj_labels (v : Vector n) (nd : ((List.finRange n).map v).Nodup) :
    ∀ i j, v i = v j → i = j := by
  have aux (l : List (Fin n)) (h : (l.map v).Nodup) :
      ∀ i ∈ l, ∀ j ∈ l, v i = v j → i = j := by
    induction l with
    | nil => simp
    | cons a l ih =>
      rw [List.map_cons,List.nodup_cons] at h
      intro i hi j hj he
      rcases List.mem_cons.mp hi with hi'|hi' <;> rcases List.mem_cons.mp hj with hj'|hj'
      · exact hi'.trans hj'.symm
      · subst i; exact False.elim (h.1 (List.mem_map.mpr ⟨_,hj',he.symm⟩))
      · subst j; exact False.elim (h.1 (List.mem_map.mpr ⟨_,hi',he⟩))
      · exact ih h.2 i hi' j hj' he
  exact fun i j => aux _ nd i (List.mem_finRange _) j (List.mem_finRange _)

theorem labels_inj {g : Graph n} {es : Marked n} {v} (h : total g es v) :
    ∀ i j, v i = v j → i = j := by
  have nd := h.2.1.symm.nodup (List.nodup_range' _)
  exact inj_labels _ ((List.nodup_append.mp nd).2.1)

theorem sufficient (g : Graph n) (h : criterion g) : chiTwo g := by
  obtain ⟨s,hs,c,hc,⟨i,hi⟩,⟨j,hj⟩,diff,bd,lab⟩ := h
  obtain ⟨es,hg,hp,hl⟩ := reachable _ _ _ hs
  have eq : weight es (fill s c) = predicted s c := by
    funext a
    unfold weight fill
    rw [← hl,Nat.sub_add_cancel (bd _)]
  constructor
  · refine ⟨es,fill s c,⟨hg,(lab.append_left _).trans hp,?_⟩,?_⟩
    · rw [eq]
      intro e he
      have := hc e he
      unfold predicted
      split <;> split <;> grind
    · rw [eq]
      refine ⟨i,j,by simp [predicted,hi,hj,diff],?_⟩
      intro a
      cases h : c a <;> simp [predicted,h,hi,hj]
  · intro e v a
    cases e with
    | nil =>
      refine ⟨i,j,?_⟩
      intro he
      have equal : v i = v j := by simpa [weight,load] using he
      have := labels_inj a _ _ equal
      grind
    | cons e es =>
      exact ⟨e.1.1,e.1.2,a.2.2 _ (a.1 ▸ List.mem_cons_self ..)⟩

theorem necessary (g : Graph n) (h : chiTwo g) : criterion g := by
  obtain ⟨es,v,ht,i,j,diff,two⟩ := h.1
  obtain ⟨s,hs,rest,loads⟩ := generate _ _ _ ht.2.1
  rw [ht.1] at hs
  have inRest (z : Nat) : z ∈ s.rest ↔ ∃ a, v a = z := by
    rw [rest.mem_iff]
    simp
  obtain ⟨x,mx⟩ := first_in _ _ ((inRest (v i)).mpr ⟨i,rfl⟩)
  obtain ⟨mem,least⟩ := List.min?_eq_some_iff.mp mx
  obtain ⟨a,rfl⟩ := (inRest _).mp mem
  let c := fun b => decide (weight es v b ≠ weight es v a)
  have ca : c a = false := by simp [c]
  have other : ∃ b, c b = true := by
    by_cases e : weight es v i = weight es v a
    · exact ⟨j,by simp [c]; grind⟩
    · exact ⟨i,by simp [c,e]⟩
  have same (x y : Fin n) : c x = c y ↔ weight es v x = weight es v y := by
    have u := two x
    have t := two y
    have z := two a
    simp only [c,decide_eq_decide]
    grind
  have total_same (i j : Fin n) (hc : c j = c i) :
      v j + s.sums j = v i + s.sums i := by
    rw [loads]
    exact (same j i).mp hc
  have eq0 : low s c = weight es v a := by
    have pk := peak_of_min s.sums v c a (total_same a)
      (fun j _ => least _ ((inRest _).mpr ⟨j,rfl⟩))
    rw [ca] at pk
    unfold low
    rw [pk,mx,loads]
    rfl
  have rem (x : Fin n) : v x ∈ removed s c ↔ c x = false := by
    constructor
    · intro h
      obtain ⟨y,hy,e⟩ := List.mem_map.mp h
      have cy : c y = false := by simpa using (List.mem_filter.mp hy).2
      have hy' := (same y a).mp (cy.trans ca.symm)
      rw [eq0,← hy',loads] at e
      have xy : y = x := labels_inj ht _ _ (by simpa [weight] using e)
      exact xy ▸ cy
    · intro cx
      refine List.mem_map.mpr ⟨x,by simp [cx],?_⟩
      rw [eq0,← (same x a).mp (cx.trans ca.symm),loads]
      simp [weight]
  let tail := s.rest.filter fun y => !(removed s c).contains y
  have left (x : Fin n) : v x ∈ tail ↔ c x = true := by
    have h' := (inRest _).mpr ⟨x,rfl⟩
    simp [tail,h',rem]
  obtain ⟨b,cb⟩ := other
  obtain ⟨y,my⟩ := first_in _ _ ((left b).mpr cb)
  obtain ⟨ym,yle⟩ := List.min?_eq_some_iff.mp my
  obtain ⟨d,rfl⟩ := (inRest y).mp (List.mem_filter.mp ym).1
  have cd := (left d).mp ym
  have eq1 : high s c = weight es v d := by
    have pk := peak_of_min s.sums v c d (total_same d)
      (fun j hj => yle _ ((left j).mpr (hj.trans cd)))
    rw [cd] at pk
    change tail.min?.getD 0 + peak s.sums c true = _
    rw [pk,my,loads]
    rfl
  have expected (x : Fin n) : predicted s c x = weight es v x := by
    unfold predicted
    cases cx : c x with
    | false => exact eq0.trans ((same a x).mp (ca.trans cx.symm))
    | true => exact eq1.trans ((same d x).mp (cd.trans cx.symm))
  refine ⟨s,hs,c,fun e he eq => ht.2.2 e he ((same _ _).mp eq),⟨a,ca⟩,⟨d,cd⟩,?_,?_,?_⟩
  · rw [eq0,eq1,Ne,← same,ca,cd]
    decide
  · intro x
    rw [expected,loads]
    exact Nat.le_add_left _ _
  · have hf : fill s c = v := by
      funext x
      simp [fill,expected,weight,loads]
    rw [hf]
    exact rest.symm

theorem characterization (g : Graph n) : chiTwo g ↔ criterion g :=
  ⟨necessary g,sufficient g⟩

#print axioms characterization
end TwoWeights
