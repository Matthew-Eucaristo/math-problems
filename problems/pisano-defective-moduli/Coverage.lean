import Mathlib.Data.Fintype.Pigeonhole
import Mathlib.Data.Nat.Fib.Basic
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.Ring

namespace BlockDifference

variable {m : ℕ}

def F (m i : ℕ) : ZMod m := Nat.fib i

theorem recF (m i : ℕ) : F m (i + 2) = F m i + F m (i + 1) := by
  simp [F,Nat.fib_add_two]

def pair (m i : ℕ) := (F m i,F m (i+1))

theorem pair_step (i j : ℕ) : pair m (i+1) = pair m (j+1) ↔ pair m i = pair m j := by
  simp only [pair,Prod.mk.injEq,recF]
  constructor
  · rintro ⟨e,h⟩
    rw [e] at h
    exact ⟨add_right_cancel h,e⟩
  · rintro ⟨e,h⟩
    exact ⟨h,by rw [e,h]⟩

theorem period (hm : 1 < m) :
    ∃ p, 0 < p ∧ p ≤ m*m ∧ ∀ i, F m (i+p) = F m i := by
  let : NeZero m := ⟨by omega⟩
  have h : Fintype.card (ZMod m × ZMod m) < Fintype.card (Fin (m*m+1)) := by
    simp [ZMod.card]
  obtain ⟨a,b,ne,eq⟩ := Fintype.exists_ne_map_eq_of_card_lt
    (fun i : Fin (m*m+1) => pair m i.val) h
  have key (i j : ℕ) (lt : i < j) (le : j ≤ m*m) (e : pair m i = pair m j) :
      ∃ p, 0 < p ∧ p ≤ m*m ∧ ∀ t, F m (t+p) = F m t := by
    let p := j-i
    have back (r : ℕ) (a : pair m (r+p) = pair m r) : pair m p = pair m 0 := by
      induction r with
      | zero => simpa using a
      | succ r ih =>
        apply ih
        rw [Nat.succ_add] at a
        exact (pair_step _ _).mp a
    have base := back i (by rw [show i+p=j by omega,e])
    refine ⟨p,by omega,by omega,?_⟩
    intro t
    have all : pair m (t+p) = pair m t := by
      induction t with
      | zero => simpa using base
      | succ t ih => rw [Nat.succ_add]; exact (pair_step _ _).mpr ih
    exact congrArg Prod.fst all
  by_cases lt : a.val < b.val
  · exact key _ _ lt (by omega) eq
  · exact key b.val a.val (by omega) (by omega) eq.symm

def image (m : ℕ) := {z : ZMod m | ∃ i < m*m, F m i = z}

theorem image_tail (hm : 1 < m) (d : ℕ) (z : ZMod m) :
    z ∈ image m ↔ ∃ t, F m (d+t) = z := by
  obtain ⟨p,hp,bd,per⟩ := period hm
  constructor
  · rintro ⟨i,_,rfl⟩
    induction d with
    | zero => exact ⟨i,by simp⟩
    | succ d ih =>
      obtain ⟨t,e⟩ := ih
      exact ⟨t+p-1,by rw [show d+1+(t+p-1)=d+t+p by omega,per,e]⟩
  · rintro ⟨t,rfl⟩
    generalize d+t = j
    induction j using Nat.strong_induction_on with
    | h j ih =>
      by_cases hj : j < p
      · exact ⟨j,by omega,rfl⟩
      · have a := per (j-p)
        rw [show j-p+p=j by omega] at a
        rw [a]
        exact ih _ (by omega)

variable (hm : 1 < m)

def block (hm : 1 < m) (s k : ℕ) : ZMod m :=
  if k = 0 then 0 else (k % m : ℕ) * F m s + block hm (s+1) (k/m)
termination_by k
decreasing_by exact Nat.div_lt_self (by omega) hm

@[simp] theorem zero (s : ℕ) : block hm s 0 = 0 := by rw [block]; simp

theorem step (s k : ℕ) :
    block hm s k = (k % m : ℕ) * F m s + block hm (s+1) (k/m) := by
  by_cases hk : k = 0
  · subst k; simp
  · rw [block,if_neg hk]

theorem digit (s x k : ℕ) (hx : x < m) :
    block hm s (x+m*k) = (x : ZMod m) * F m s + block hm (s+1) k := by
  rw [step,Nat.add_mul_mod_self_left,Nat.mod_eq_of_lt hx,
    Nat.add_mul_div_left _ _ (by omega),Nat.div_eq_of_lt hx,Nat.zero_add]

theorem split (s d x k : ℕ) (hx : x < m^d) :
    block hm s (x+m^d*k) = block hm s x + block hm (s+d) k := by
  induction d generalizing s x with
  | zero =>
    have : x = 0 := by simpa using hx
    simp [this]
  | succ d ih =>
    rw [pow_succ] at hx
    have lo : x/m < m^d := (Nat.div_lt_iff_lt_mul (by omega)).mpr hx
    rw [pow_succ',Nat.mul_assoc,step,step hm s x,Nat.add_mul_mod_self_left,
      Nat.add_mul_div_left _ _ (by omega),ih _ _ lo,show s+1+d=s+(d+1) by omega,add_assoc]

theorem carry (s k : ℕ) :
    (∃ t, block hm s (k+1) - block hm s k = F m (s+t+2) - F m (s+1)) := by
  induction k using Nat.strong_induction_on generalizing s with
  | h k ih =>
    have bd := Nat.mod_lt k (show 0<m by omega)
    have eq := Nat.mod_add_div k m
    rw [step hm s k]
    by_cases h : k%m + 1 < m
    · have next : k+1 = k%m+1+m*(k/m) := by omega
      refine ⟨0,?_⟩
      rw [next,digit hm _ _ _ h, Nat.cast_add,Nat.cast_one,Nat.add_zero,recF]
      ring
    · have last : k%m + 1 = m := by omega
      have cast : (k%m : ℕ) + (1 : ZMod m) = 0 := by
        rw [← Nat.cast_one,← Nat.cast_add,last,ZMod.natCast_self]
      have e : ((k%m : ℕ) : ZMod m) = -1 := eq_neg_of_add_eq_zero_left cast
      have next : k+1 = 0+m*(k/m+1) := by rw [Nat.mul_add,Nat.mul_one]; omega
      obtain ⟨t,ht⟩ := ih (k/m) (Nat.div_lt_self (by omega) hm) (s+1)
      refine ⟨t+1,?_⟩
      rw [next,digit hm _ _ _ (by omega),Nat.cast_zero,zero_mul,zero_add,e,
        show s+(t+1)=s+1+t by omega]
      rw [sub_eq_iff_eq_add.mp ht,show s+1+1=s+2 by omega,recF m s]
      ring

theorem run (s t : ℕ) :
    block hm s (m^t) - block hm s (m^t-1) = F m (s+t+2) - F m (s+1) := by
  induction t generalizing s with
  | zero =>
    simp only [pow_zero,Nat.sub_self,zero,Nat.add_zero]
    rw [step hm s 1,Nat.mod_eq_of_lt hm,Nat.div_eq_of_lt hm,zero,recF]
    ring
  | succ t ih =>
    have a : (m:ZMod m) = 0 := ZMod.natCast_self _
    have e : ((m-1 : ℕ) : ZMod m) = -1 := by rw [Nat.cast_sub (by omega),a]; simp
    have pos : 0 < m^t := Nat.pow_pos (by omega)
    have last : m^(t+1)-1 = (m-1)+m*(m^t-1) := by
      rw [pow_succ',Nat.mul_sub,Nat.mul_one]
      have := Nat.mul_le_mul_left m pos
      omega
    have next : m^(t+1) = 0 + m*m^t := by rw [pow_succ',Nat.zero_add]
    rw [last,next,digit hm _ _ _ (by omega),digit hm _ _ _ (by omega),Nat.cast_zero,
      zero_mul,zero_add,e,sub_eq_iff_eq_add.mp (ih (s+1)),show s+(t+1)=s+1+t by omega,
      show s+1+1=s+2 by omega,recF m s]
    ring

def delta (hm : 1 < m) (q : ℕ) :=
  {z : ZMod m | ∃ k, block hm 0 (k+q) - block hm 0 k = z}

def test (hm : 1 < m) (q d : ℕ) (z : ZMod m) :=
  ∃ x < m^d,
    (x+q < m^d ∧ block hm 0 (x+q) - block hm 0 x = z) ∨
    (m^d ≤ x+q ∧ ∃ u ∈ image m,
      block hm 0 (x+q-m^d) - block hm 0 x + u - F m (d+1) = z)

theorem high_carry (d x q y : ℕ) (hx : x < m^d) (hq : q ≤ m^d)
    (h : m^d ≤ x+q) :
    block hm 0 (x + m^d*y + q) - block hm 0 (x + m^d*y) =
    block hm 0 (x+q-m^d) - block hm 0 x +
      (block hm d (y+1) - block hm d y) := by
  have eq : x+m^d*y+q = x+q-m^d + m^d*(y+1) := by rw [Nat.mul_add,Nat.mul_one]; omega
  rw [eq,split hm _ _ _ _ (by omega),split hm _ _ _ _ hx,zero_add]
  ring

theorem exact_test (q d : ℕ) (hq : q ≤ m^d) (z : ZMod m) :
    z ∈ delta hm q ↔ test hm q d z := by
  constructor
  · rintro ⟨k,rfl⟩
    let x := k % m^d
    let y := k / m^d
    have hx : x < m^d := Nat.mod_lt _ (Nat.pow_pos (by omega))
    have eq : k = x + m^d*y := (Nat.mod_add_div _ _).symm
    refine ⟨x,hx,?_⟩
    by_cases h : x+q < m^d
    · left
      refine ⟨h,?_⟩
      rw [eq,show x+m^d*y+q=x+q+m^d*y by omega,split hm _ _ _ _ h,split hm _ _ _ _ hx]
      ring
    · obtain ⟨t,ht⟩ := carry hm d y
      refine Or.inr ⟨by omega,F m (d+t+2),
        (image_tail hm (d+2) _).mpr ⟨t,by rw [show d+2+t=d+t+2 by omega]⟩,?_⟩
      rw [eq,high_carry hm _ _ _ _ hx hq (by omega),ht]
      ring
  · rintro ⟨x,hx,⟨_,rfl⟩|⟨h,u,hu,rfl⟩⟩
    · exact ⟨x,rfl⟩
    · obtain ⟨t,rfl⟩ := (image_tail hm (d+2) u).mp hu
      refine ⟨x+m^d*(m^t-1),?_⟩
      rw [high_carry hm _ _ _ _ hx hq h,
        Nat.sub_add_cancel (Nat.pow_pos (by omega : 0 < m)),run hm d t,
        show d+2+t=d+t+2 by omega]
      ring

theorem unit_shift (z : ZMod m) :
    z ∈ delta hm 1 ↔ z+1 ∈ image m := by
  rw [image_tail hm 2]
  constructor
  · rintro ⟨k,rfl⟩
    obtain ⟨t,h⟩ := carry hm 0 k
    refine ⟨t,?_⟩
    rw [h,show 0+t+2=2+t by omega,show F m (0+1) = 1 by simp [F]]
    ring
  · rintro ⟨t,h⟩
    refine ⟨m^t-1,?_⟩
    rw [Nat.sub_add_cancel (Nat.pow_pos (by omega : 0 < m)),run hm 0 t,
      show 0+t+2=2+t by omega,h,show F m (0+1) = 1 by simp [F]]
    ring

theorem covers_all (full : ∀ u, u ∈ image m) (q : ℕ) (pos : 0 < q) :
    ∀ z, z ∈ delta hm q := by
  intro z
  have hq : q ≤ m^q := (Nat.lt_two_pow_self (n := q)).le.trans
    (Nat.pow_le_pow_left (by omega) _)
  rw [exact_test hm q q hq]
  refine ⟨m^q-q,by omega,Or.inr ⟨by omega,
    z + F m (q+1) + block hm 0 (m^q-q),full _,?_⟩⟩
  rw [Nat.sub_add_cancel hq,Nat.sub_self,zero]
  ring

theorem defective : (∃ q > 0, ∃ z, z ∉ delta hm q) ↔
    ∃ u : ZMod m, ∀ i < m*m, F m i ≠ u := by
  constructor
  · rintro ⟨q,pos,z,hz⟩
    by_contra! all
    exact hz (covers_all hm all q pos z)
  · rintro ⟨u,h⟩
    refine ⟨1,by omega,u-1,?_⟩
    rw [unit_shift,sub_add_cancel]
    rintro ⟨i,hi,e⟩
    exact h i hi e

#print axioms exact_test
#print axioms unit_shift
#print axioms defective
end BlockDifference
