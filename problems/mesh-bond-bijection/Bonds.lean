import Std

/-!
A direct bijection in the marked two-colour encoding of 123-avoiders.
Values are read from n down to 1. A true colour denotes a nonminimum.
A mark ends a cell in the projection onto that colour.
-/
namespace MeshBonds

structure Letter where
  upper : Bool
  mark : Bool

abbrev Word := List Letter

def colour : Word → Bool
  | [] => false
  | x :: _ => x.upper

def markers : Word → List Bool
  | [] => []
  | x :: w => if x.mark then x.upper :: markers w else markers w

def Dyck (s : List Bool) : Prop :=
  s.count true = s.count false ∧
    ∀ k, (s.take k).count false ≤ (s.take k).count true

def Shape (s : List Bool) : Prop :=
  Dyck s ∨ ∃ d, Dyck d ∧ s = d ++ [false]

/-- Every unmarked value has a later L marker, and an unmarked U
also has a later U marker. -/
def Safe : Word → Prop
  | [] => True
  | x :: w => Safe w ∧ (x.mark = false →
      false ∈ markers w ∧ (x.upper = true → true ∈ markers w))

def Valid (w : Word) := Safe w ∧ Shape (markers w)

/-- For the forward map, compare with the original next colour.
For the inverse, compare with the recovered next colour. -/
def flip (x : Letter) (b : Bool) : Letter :=
  ⟨if x.mark then x.upper else x.upper ^^ b, x.mark⟩

def forward : Word → Word
  | [] => []
  | x :: w => flip x (colour w) :: forward w

def backward : Word → Word
  | [] => []
  | x :: w => flip x (colour (backward w)) :: backward w

theorem flip_twice (x : Letter) (b : Bool) : flip (flip x b) b = x := by
  rcases x with ⟨u,m⟩
  cases u <;> cases m <;> cases b <;> rfl

theorem inverse (w : Word) : backward (forward w) = w ∧ forward (backward w) = w := by
  induction w with
  | nil => exact ⟨rfl,rfl⟩
  | cons x w ih => simp [forward,backward,ih.1,ih.2,flip_twice]

theorem markers_flip (w : Word) :
    markers (forward w) = markers w ∧ markers (backward w) = markers w := by
  induction w with
  | nil => exact ⟨rfl,rfl⟩
  | cons x w ih =>
    cases h : x.mark <;> simp [forward,backward,markers,flip,h,ih.1,ih.2]

theorem upper_present {w : Word} (hw : Safe w) (hu : colour w = true) :
    true ∈ markers w := by
  cases w with
  | nil => contradiction
  | cons x w =>
    rw [colour] at hu
    rw [Safe] at hw
    cases h : x.mark
    · simpa [markers,h] using (hw.2 h).2 hu
    · simp [markers,h,hu]

theorem safe_step {x : Letter} {w v : Word} (hw : Safe (x :: w))
    (hv : Safe v) (hm : markers v = markers w)
    {b : Bool} (hb : b = true → true ∈ markers w) : Safe (flip x b :: v) := by
  rw [Safe] at hw ⊢
  refine ⟨hv, fun h => ?_⟩
  have hx : x.mark = false := h
  obtain ⟨hl,hu⟩ := hw.2 hx
  rw [hm]
  refine ⟨hl, fun ht => ?_⟩
  cases he : b
  · exact hu (by simpa [flip,hx,he] using ht)
  · exact hb he

theorem safe_both {w : Word} (h : Safe w) :
    Safe (forward w) ∧ Safe (backward w) := by
  induction w with
  | nil => exact ⟨trivial,trivial⟩
  | cons x w ih =>
    have hw : Safe w := (show Safe w ∧ _ from h).1
    obtain ⟨hf,hb⟩ := ih hw
    obtain ⟨mf,mb⟩ := markers_flip w
    exact ⟨safe_step h hf mf (upper_present hw),
      safe_step h hb mb (fun he => mb ▸ upper_present hb he)⟩

theorem valid_both {w : Word} (h : Valid w) :
    Valid (forward w) ∧ Valid (backward w) := by
  obtain ⟨hf,hb⟩ := safe_both h.1
  obtain ⟨mf,mb⟩ := markers_flip w
  exact ⟨⟨hf,mf.symm ▸ h.2⟩, ⟨hb,mb.symm ▸ h.2⟩⟩

/-- Bits, from value n to 1, for the upper labels of descending bonds. -/
def bonds : Word → List Bool
  | [] => []
  | x :: w => (!x.mark && (x.upper == colour w)) :: bonds w

/-- Upper labels of adjacent pairs of left-to-right minima. -/
def paired : Word → List Bool
  | [] => []
  | x :: w => (!x.mark && !x.upper) :: paired w

theorem label_sets (w : Word) : paired (forward w) = bonds w := by
  induction w with
  | nil => rfl
  | cons x w ih =>
    rw [forward,paired,bonds,ih]
    cases hx : x.upper <;> cases hm : x.mark <;> cases hc : colour w <;>
      simp [flip,hx,hm]

def nonmin : Word → Nat
  | [] => 0
  | x :: w => (if x.upper then 1 else 0) + nonmin w

def desc (w : Word) := w.length - 1 - (markers w).count true

def endpoint (w : Word) :=
  if w.length > 0 ∧ (markers w).count true = (markers w).count false then 1 else 0

def rbdes (w : Word) := desc w - (bonds w).count true + endpoint w

theorem partition (w : Word) :
    nonmin w + (paired w).count true + (markers w).count false = w.length := by
  induction w with
  | nil => rfl
  | cons x w ih =>
    cases hx : x.upper <;> cases hm : x.mark <;>
      simp [nonmin,markers,paired,hx,hm] <;> omega

theorem length_forward (w : Word) : (forward w).length = w.length := by
  induction w <;> simp_all [forward]

theorem shape_count {s : List Bool} (h : Shape s) :
    s.count false = s.count true ∨ s.count false = s.count true + 1 := by
  rcases h with h | ⟨d,h,rfl⟩
  · exact Or.inl h.1.symm
  · right
    simp [List.count_append, h.1]

theorem some_marker {w : Word} (h : Safe w) (hne : w.length > 0) :
    (markers w).count false + (markers w).count true > 0 := by
  cases w with
  | nil => contradiction
  | cons x w =>
    rw [Safe] at h
    cases hm : x.mark
    · have hl := List.count_pos_iff.mpr (h.2 hm).1
      simp only [markers,hm,Bool.false_eq_true,ite_false]
      omega
    · cases hu : x.upper <;> simp [markers,hm,hu] <;> omega

theorem marks_le (w : Word) : (markers w).count true ≤ nonmin w := by
  induction w with
  | nil => exact Nat.le_refl _
  | cons x w ih =>
    cases hx : x.upper <;> cases hm : x.mark <;>
      simp [markers,nonmin,hx,hm] <;> omega

theorem transport {w : Word} (h : Valid w) : nonmin (forward w) = rbdes w := by
  by_cases hn : w.length > 0
  · have p := partition (forward w)
    rw [length_forward,label_sets,(markers_flip w).1] at p
    have u := marks_le (forward w)
    rw [(markers_flip w).1] at u
    have q := some_marker h.1 hn
    have r := shape_count h.2
    unfold rbdes desc endpoint
    split <;> omega
  · have he : w = [] := List.length_eq_zero_iff.mp (by omega)
    subst w
    rfl

theorem bijection (w : Word) (h : Valid w) :
    Valid (forward w) ∧ Valid (backward w) ∧
    backward (forward w) = w ∧ forward (backward w) = w ∧
    (forward w).length = w.length ∧ paired (forward w) = bonds w ∧
    desc (forward w) = desc w ∧ endpoint (forward w) = endpoint w ∧
    nonmin (forward w) = rbdes w := by
  obtain ⟨hf,hb⟩ := valid_both h
  obtain ⟨l,r⟩ := inverse w
  refine ⟨hf,hb,l,r,length_forward w,label_sets w,?_,?_,transport h⟩ <;>
    simp [desc,endpoint,length_forward,(markers_flip w).1]

#print axioms bijection
end MeshBonds
