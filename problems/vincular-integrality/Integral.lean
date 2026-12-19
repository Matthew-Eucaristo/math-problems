import Mathlib.Order.Interval.Finset.Fin
import Mathlib.Data.Finset.Sort
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace Vincular
open Finset
open scoped Classical

structure Pattern where
  n : ℕ
  value : ℕ → ℕ
  inj : ∀ i < n, ∀ j < n, value i = value j → i = j
  bound : ∀ i < n, value i < n
  dash : Finset ℕ
  ok : ∀ j ∈ dash, 0 < j ∧ j < n

structure Diagram where
  X : Finset ℕ
  Y : ℕ → ℕ
  inj : ∀ i ∈ X, ∀ j ∈ X, Y i = Y j → i = j

def Matches (p : Pattern) (D : Diagram) (f : Fin p.n → D.X) : Prop :=
  StrictMono (fun i => (f i).val) ∧
  (∀ i j, p.value i.val ≤ p.value j.val ↔ D.Y (f i) ≤ D.Y (f j)) ∧
  ∀ i j, i.val + 1 = j.val → j.val ∉ p.dash →
    ∀ z ∈ D.X, (f i).val < z → z < (f j).val → False

noncomputable def frequency (p : Pattern) (D : Diagram) :=
  (univ.filter (Matches p D)).card

def centered (p : Pattern) :=
  (p.n < 3 ∧ p.dash = ∅) ∨
  ∃ a b : Fin p.n, a.val < p.n / 2 ∧ p.n / 2 < b.val ∧
    (∀ i : Fin p.n, p.value a.val ≤ p.value i.val) ∧
    (∀ i : Fin p.n, p.value i.val ≤ p.value b.val)

def sameOrder (p q : Pattern) :=
  p.n = q.n ∧ ∀ i < p.n, ∀ j < p.n,
    p.value i ≤ p.value j ↔ q.value i ≤ q.value j

def slots (p : Pattern) : Finset ℕ :=
  ((range p.n).image (fun j => 2*j)) ∪ (p.dash.image (fun j => 2*j-1))

def height (p : Pattern) (z : ℕ) :=
  if z % 2 = 0 then 2*p.n + p.value (z/2)
  else if z < 2*(p.n/2) then 5*p.n - z else 2*p.n - z

theorem slot_range {p : Pattern} {z : ℕ} (h : z ∈ slots p) : z + 2 ≤ 2*p.n := by
  simp only [slots,mem_union,mem_image,mem_range] at h
  rcases h with ⟨i,hi,rfl⟩ | ⟨i,hi,rfl⟩
  · omega
  · have := p.ok i hi
    omega

theorem height_injective (p : Pattern) (x : ℕ) (hx : x ∈ slots p) (z : ℕ)
    (hz : z ∈ slots p) (he : height p x = height p z) : x = z := by
  have := slot_range hx
  have := slot_range hz
  have vx := p.bound (x/2) (by omega)
  have vz := p.bound (z/2) (by omega)
  have both := p.inj (x/2) (by omega) (z/2) (by omega)
  unfold height at he
  split_ifs at he <;> omega

def probe (p : Pattern) : Diagram := ⟨slots p,height p,height_injective p⟩

theorem even_slot (p : Pattern) (i : Fin p.n) : 2*i.val ∈ slots p :=
  mem_union_left _ (mem_image.mpr ⟨i.val,mem_range.mpr i.isLt,rfl⟩)

def natural (p : Pattern) (i : Fin p.n) : (probe p).X := ⟨2*i.val,even_slot p i⟩

theorem actual (p : Pattern) : Matches p (probe p) (natural p) := by
  refine ⟨fun i j h => ?_,fun i j => ?_,?_⟩
  · change 2*i.val < 2*j.val
    omega
  · simp [probe,natural,height]
  · intro i j eq nd z hz l r
    change 2*i.val < z at l
    change z < 2*j.val at r
    simp only [probe,slots,mem_union,mem_image] at hz
    rcases hz with ⟨k,hk,rfl⟩ | ⟨k,hk,rfl⟩
    · omega
    · have e : k = j.val := by omega
      exact nd (e ▸ hk)

theorem before_even {n : ℕ} (f : Fin n → ℕ) (hf : StrictMono f) (i : Fin n)
    (ev : ∀ j < i, f j % 2 = 0) : 2*i.val ≤ f i + 1 := by
  let group := Finset.Iio i
  have sub : group.image (fun j => f j / 2) ⊆ range ((f i+1)/2) := by
    intro z hz
    obtain ⟨j,hj,rfl⟩ := mem_image.mp hz
    have h : j < i := mem_Iio.mp hj
    have := hf h
    have := ev j h
    rw [mem_range]
    omega
  have inj : Set.InjOn (fun j => f j / 2) (↑group : Set (Fin n)) := by
    intro x hx y hy e
    have := ev x (mem_Iio.mp hx)
    have := ev y (mem_Iio.mp hy)
    change f x / 2 = f y / 2 at e
    exact hf.injective (by omega)
  have b := card_le_card sub
  rw [card_image_of_injOn inj,card_range] at b
  simp [group] at b
  omega

theorem after_even {n m : ℕ} (f : Fin n → ℕ) (hf : StrictMono f) (i : Fin n)
    (bound : ∀ j, f j + 2 ≤ 2*m) (ev : ∀ j > i, f j % 2 = 0) :
    f i + 2*(n-1-i.val) + 1 ≤ 2*m := by
  let g := fun j : Fin n => 2*m-2-f j.rev
  have hg : StrictMono g := by
    intro a b h
    have l : b.rev < a.rev := Fin.rev_lt_rev.mpr h
    have := hf l
    have := bound a.rev
    unfold g
    omega
  have even (j : Fin n) (hj : j < i.rev) : g j % 2 = 0 := by
    have l : i < j.rev := by
      simpa using Fin.rev_lt_rev.mpr hj
    have := ev j.rev l
    unfold g
    omega
  have b := before_even g hg i.rev even
  have := bound i
  simp [g,Fin.val_rev] at b
  omega

theorem all_even (p q : Pattern) (hp : centered p) (hq : centered q) (hn : p.n ≤ q.n)
    (f : Fin q.n → (probe p).X) (mf : Matches q (probe p) f) :
    ∀ i, (f i).val % 2 = 0 := by
  let g := fun i => (f i).val
  have mono : StrictMono g := mf.1
  have bound (i) : g i + 2 ≤ 2*p.n := slot_range (f i).2
  have heights (i j : Fin q.n) :
      q.value i.val ≤ q.value j.val ↔ height p (g i) ≤ height p (g j) := mf.2.1 i j
  have lim (i) : p.value (g i/2) < p.n := p.bound _ (by have := bound i; omega)
  rcases hq with small | ⟨a,b,ha,hb,hmin,hmax⟩
  · have smallp : p.dash = ∅ := by
      rcases hp with h | ⟨a,b,ha,hb,_⟩
      · exact h.2
      · omega
    intro i
    have h : g i ∈ slots p := (f i).2
    simp [slots,smallp] at h
    obtain ⟨j,_,e⟩ := h
    change g i % 2 = 0
    omega
  have top : ¬(g b % 2 ≠ 0 ∧ g b < 2*(p.n/2)) := by
    rintro ⟨odd,low⟩
    have ev (j) (hj : j < b) : g j % 2 = 0 := by
      have h := mono hj
      have cap := (heights j b).mp (hmax j)
      simp only [height] at cap
      split_ifs at cap <;> omega
    have := before_even g mono b ev
    omega
  have bottom : ¬(g a % 2 ≠ 0 ∧ 2*(p.n/2) ≤ g a) := by
    rintro ⟨odd,high⟩
    have ev (j) (hj : j > a) : g j % 2 = 0 := by
      have h := mono hj
      have floor := (heights a j).mp (hmin j)
      have := bound j
      simp only [height] at floor
      split_ifs at floor <;> omega
    have := after_even g mono a bound ev
    omega
  intro i
  change g i % 2 = 0
  by_contra odd
  by_cases low : g i < 2*(p.n/2)
  · have cap := (heights i b).mp (hmax i)
    have := lim b
    simp only [height] at cap
    split_ifs at cap <;> omega
  · have floor := (heights a i).mp (hmin i)
    have := bound i
    have := bound a
    have := lim a
    simp only [height] at floor
    split_ifs at floor <;> omega

theorem rigid (p q : Pattern) (hp : centered p) (hq : centered q) (hn : p.n ≤ q.n)
    (f : Fin q.n → (probe p).X) (mf : Matches q (probe p) f) :
    ∀ i, (f i).val = 2*i.val := by
  let g := fun i => (f i).val
  have mono : StrictMono g := mf.1
  have ev : ∀ i, g i % 2 = 0 := all_even p q hp hq hn f mf
  intro i
  have := before_even g mono i (fun j _ => ev j)
  have := after_even g mono i (m := p.n) (fun j => slot_range (f j).2) (fun j _ => ev j)
  have := ev i
  change g i = _
  omega

theorem unique (p : Pattern) (hp : centered p) : frequency p (probe p) = 1 := by
  have one : univ.filter (Matches p (probe p)) = {natural p} := by
    ext f
    simp only [mem_filter,mem_univ,true_and,mem_singleton]
    constructor
    · intro hf
      funext i
      exact Subtype.ext (rigid p p hp hp le_rfl f hf i)
    · rintro rfl
      exact actual p
  simp [frequency,one]

theorem triangle (p q : Pattern) (hp : centered p) (hq : centered q) (hn : p.n ≤ q.n)
    (hc : frequency q (probe p) ≠ 0) : sameOrder p q ∧ p.dash ⊆ q.dash := by
  obtain ⟨f,hf⟩ := card_pos.mp (Nat.pos_of_ne_zero hc)
  have mf := (mem_filter.mp hf).2
  have fix := rigid p q hp hq hn f mf
  have eq : p.n = q.n := by
    by_contra e
    let i : Fin q.n := ⟨p.n, by omega⟩
    have b : (f i).val + 2 ≤ 2*p.n := slot_range (f i).2
    rw [fix] at b
    have : i.val = p.n := rfl
    omega
  refine ⟨⟨eq,?_⟩,?_⟩
  · intro i hi j hj
    let a : Fin q.n := ⟨i,by omega⟩
    let b : Fin q.n := ⟨j,by omega⟩
    have h := (mf.2.1 a b).symm
    change height p (f a).val ≤ height p (f b).val ↔ _ at h
    rw [fix,fix] at h
    simpa [height,a,b] using h
  · intro j hj
    have := p.ok _ hj
    let x : Fin q.n := ⟨j-1,by omega⟩
    let y : Fin q.n := ⟨j,by omega⟩
    have ex : x.val = j-1 := rfl
    have ey : y.val = j := rfl
    by_contra h
    have hz : 2*j-1 ∈ (probe p).X := mem_union_right _ (mem_image.mpr ⟨j,hj,rfl⟩)
    exact mf.2.2 x y (by omega) h _ hz (by rw [fix]; omega) (by rw [fix]; omega)

def rank (p : Pattern) := p.n * (p.n+1) - p.dash.card

theorem dash_bound (p : Pattern) : p.dash.card ≤ p.n := by
  have h : p.dash ⊆ range p.n := fun j hj => mem_range.mpr (p.ok _ hj).2
  simpa using card_le_card h

theorem earlier (p q : Pattern) (hp : centered p) (hq : centered q)
    (different : sameOrder p q → p.dash = q.dash → False)
    (hc : frequency q (probe p) ≠ 0) : rank q < rank p := by
  have one := dash_bound p
  have two := dash_bound q
  unfold rank
  by_cases h : p.n ≤ q.n
  · obtain ⟨ord,sub⟩ := triangle p q hp hq h hc
    have lt := card_lt_card (show p.dash ⊂ q.dash from
      ⟨sub,fun rev => different ord (Subset.antisymm sub rev)⟩)
    have b : q.n ≤ q.n*(q.n+1) := by rw [Nat.mul_succ]; omega
    rw [ord.1]
    omega
  · have l : q.n * (q.n+1) < p.n * p.n :=
      Nat.mul_lt_mul_of_lt_of_le (by omega) (by omega) (by omega)
    rw [Nat.mul_succ p.n]
    omega

def Integral (x : ℝ) : Prop := ∃ z : ℤ, x = (z : ℝ)

variable {I : Type} [Fintype I] (p : I → Pattern) (c : I → ℝ)

noncomputable def statistic (D : Diagram) :=
  ∑ i, c i * (frequency (p i) D : ℝ)

theorem integral_coefficients
    (shape : ∀ i, centered (p i))
    (reduced : ∀ i j, sameOrder (p i) (p j) → (p i).dash = (p j).dash → i = j)
    (integer : ∀ i, Integral (statistic p c (probe (p i)))) :
    ∀ i, Integral (c i) := by
  suffices step : ∀ r : ℕ, ∀ i, rank (p i) = r → Integral (c i) from
    fun i => step _ i rfl
  intro r
  induction r using Nat.strong_induction_on with
  | h r ih =>
    intro i hr
    let D := probe (p i)
    let F := fun j => c j * (frequency (p j) D : ℝ)
    let T := univ.erase i
    have term (j : I) (hj : j ∈ T) : Integral (F j) := by
      by_cases hz : frequency (p j) D = 0
      · exact ⟨0,by simp [F,hz]⟩
      have lt := earlier (p i) (p j) (shape i) (shape j)
        (fun h e => (mem_erase.mp hj).1 (reduced _ _ h e).symm) hz
      obtain ⟨z,hz'⟩ := ih _ (lt.trans_eq hr) j rfl
      exact ⟨z * (frequency (p j) D : ℤ), by simp [F,hz']⟩
    have total : Integral (∑ j ∈ T, F j) := by
      have aux (s : Finset I) (hs : ∀ j ∈ s, Integral (F j)) :
          Integral (∑ j ∈ s, F j) := by
        induction s using Finset.induction_on with
        | empty => exact ⟨0,by simp⟩
        | insert a s h ih' =>
          obtain ⟨z,hz⟩ := hs a (mem_insert_self _ _)
          obtain ⟨w,hw⟩ := ih' (fun j hj => hs j (mem_insert_of_mem hj))
          exact ⟨z+w,by rw [sum_insert h,hz,hw,Int.cast_add]⟩
      exact aux _ term
    obtain ⟨z,hz⟩ := integer i
    obtain ⟨w,hw⟩ := total
    have e : (∑ j ∈ T, F j) + F i = statistic p c D :=
      sum_erase_add _ _ (mem_univ i)
    have hi : F i = c i := by simp [F,D,unique _ (shape i)]
    rw [hw,hi,hz,add_comm] at e
    exact ⟨z-w,by rw [Int.cast_sub]; exact eq_sub_of_add_eq e⟩


def Pattern.occurs {n : ℕ} (q : Pattern) (σ : Equiv.Perm (Fin n))
    (f : Fin q.n → Fin n) : Prop :=
  StrictMono f ∧
  (∀ i j, q.value i.val ≤ q.value j.val ↔ σ (f i) ≤ σ (f j)) ∧
  ∀ i j, i.val + 1 = j.val → j.val ∉ q.dash → (f i).val + 1 = (f j).val

noncomputable def occurrences {n : ℕ} (q : Pattern) (σ : Equiv.Perm (Fin n)) :=
  (univ.filter (q.occurs σ)).card

theorem standardize (D : Diagram) :
    ∃ σ : Equiv.Perm (Fin D.X.card), ∀ q, occurrences q σ = frequency q D := by
  let E := D.X.orderIsoOfFin rfl
  have inj : Set.InjOn D.Y (↑D.X : Set ℕ) := fun i hi j hj => D.inj i hi j hj
  let F := (D.X.image D.Y).orderIsoOfFin (card_image_of_injOn inj)
  let g := fun i : Fin D.X.card =>
    F.symm ⟨D.Y (E i),mem_image.mpr ⟨_,(E i).2,rfl⟩⟩
  have hg : Function.Injective g := by
    intro i j h
    apply E.injective
    apply Subtype.ext
    apply D.inj _ (E i).2 _ (E j).2
    exact congrArg Subtype.val (F.symm.injective h)
  let σ := Equiv.ofBijective g (Finite.injective_iff_bijective.mp hg)
  have cmp (i j) : σ i ≤ σ j ↔ D.Y (E i) ≤ D.Y (E j) := F.symm.le_iff_le
  refine ⟨σ,fun q => ?_⟩
  have match_iff (f : Fin q.n → Fin D.X.card) : q.occurs σ f ↔ Matches q D (E ∘ f) := by
    constructor
    · rintro ⟨mono,ord,adj⟩
      refine ⟨fun i j h => E.strictMono (mono h),fun i j => (ord i j).trans (cmp _ _),?_⟩
      intro i j eq nd z hz hl hr
      let t := E.symm ⟨z,hz⟩
      have et : E t = ⟨z,hz⟩ := E.apply_symm_apply _
      have l : f i < t := E.lt_iff_lt.mp (by rw [et]; exact hl)
      have r : t < f j := E.lt_iff_lt.mp (by rw [et]; exact hr)
      have := adj i j eq nd
      omega
    · rintro ⟨mono,ord,adj⟩
      have hf : StrictMono f := fun i j h => E.lt_iff_lt.mp (mono h)
      refine ⟨hf,fun i j => (ord i j).trans (cmp _ _).symm,?_⟩
      intro i j eq nd
      have h := hf (show i < j by omega)
      by_contra e
      let t : Fin D.X.card := ⟨(f i).val+1,by omega⟩
      have et : t.val = (f i).val + 1 := rfl
      exact adj i j eq nd _ (E t).2 (E.strictMono (by omega : f i < t))
        (E.strictMono (by omega : t < f j))
  unfold occurrences frequency
  apply card_bij (fun f _ => E ∘ f)
  · intro f hf
    exact mem_filter.mpr ⟨mem_univ _, (match_iff f).mp (mem_filter.mp hf).2⟩
  · intro f _ w _ he
    exact funext fun i => E.injective (congrFun he i)
  · intro f hf
    have h : E ∘ (E.symm ∘ f) = f := by ext; simp
    refine ⟨E.symm ∘ f,mem_filter.mpr ⟨mem_univ _,(match_iff _).mpr ?_⟩,h⟩
    rw [h]
    exact (mem_filter.mp hf).2

theorem finite_integrality (d : ℕ) (lengths : ∀ i, (p i).n ≤ d)
    (shape : ∀ i, centered (p i))
    (reduced : ∀ i j, sameOrder (p i) (p j) → (p i).dash = (p j).dash → i = j)
    (integer : ∀ n ≤ 2*d-1, ∀ σ : Equiv.Perm (Fin n),
      Integral (∑ i, c i * (occurrences (p i) σ : ℝ))) :
    ∀ i, Integral (c i) := by
  apply integral_coefficients p c shape reduced
  intro i
  obtain ⟨σ,eq⟩ := standardize (probe (p i))
  have sub : (probe (p i)).X ⊆ range (2*d-1) := by
    intro z hz
    have h : z + 2 ≤ 2*(p i).n := slot_range hz
    have := lengths i
    exact mem_range.mpr (by omega)
  have h := card_le_card sub
  rw [card_range] at h
  simpa only [eq,statistic] using integer _ h σ

#print axioms finite_integrality
end Vincular
