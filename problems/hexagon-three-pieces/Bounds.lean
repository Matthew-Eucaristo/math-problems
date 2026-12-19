import Hub
import Four

namespace Hive.Quad
open Finset

def Range (s : Finset Box) (d : ℤ) :=
  ∀ a ∈ s, ∀ b ∈ s, a.area - b.area ≤ d

def Reaches (n d : ℕ) :=
  ∃ s, Layout n s ∧ Range s d ∧ ∃ a ∈ s, ∃ b ∈ s, a.area-b.area = (d : ℤ)

variable {s : Finset Box} {a b : Box} {n d : ℤ}

theorem Layout.estimate (h : Layout n s) (hn : 0 < n) (r : Range s d) (ha : a ∈ s) :
    |4*a.area-6*n*n| ≤ 3*d := by
  obtain ⟨p,q,t,v,i,j,k,l,m,u,eq⟩ := card_eq_four.mp h.count
  have sum := h.total hn i j k l m u eq
  have mp : p ∈ s := by simp [eq]
  have lp := r a ha p mp
  have rp := r p mp a ha
  have mq : q ∈ s := by simp [eq]
  have lq := r a ha q mq
  have rq := r q mq a ha
  have mt : t ∈ s := by simp [eq]
  have lt := r a ha t mt
  have rt := r t mt a ha
  have mv : v ∈ s := by simp [eq]
  have lv := r a ha v mv
  have rv := r v mv a ha
  rw [eq] at ha
  simp only [mem_insert,mem_singleton] at ha
  rw [abs_le]
  rcases ha with rfl|rfl|rfl|rfl <;> omega

theorem Layout.near (h : Layout n s) (hn : 2 ≤ n) (r : Range s d) (small : d < n) :
    Near n s where
  toLayout := h
  side := hn
  close := fun a ha b hb => lt_of_le_of_lt (r a ha b hb) small
  size a ha := by
    have e := h.estimate (by omega) r ha
    rw [abs_le] at e
    have nn : 3*d < n*n := by nlinarith [mul_nonneg (show 0 ≤ n-2 by omega) (show 0 ≤ n-2 by omega)]
    obtain ⟨l,u⟩ := e
    constructor <;> nlinarith

theorem Range.move (r : Range s d) (h : Layout n s) {f : Box → Box} {g : Cell → Cell}
    (m : Motion f g) : Range (s.image f) d := by
  simp only [Range,forall_mem_image]
  intro a ha b hb
  rw [m.size _ (h.good _ ha).1,m.size _ (h.good _ hb).1]
  exact r a ha b hb

theorem Layout.short (h : Layout n s) (hn : 2 ≤ n) (r : Range s d) (small : d < n) :
    ∃ t : Finset Box, Near n t ∧ Range t d ∧
      ∃ u : ℤ, 0 < u ∧ u < n ∧ cap n u ∈ t ∧ |2*(2*n-u)*(2*n-u)-5*n*n| * 2 ≤ 3*d := by
  have e := h.near hn r small
  obtain ⟨a,ha,f,g,m,u,p,q,i⟩ := cap_forced e
  have near := e.move m
  have rr := r.move h m
  have mem : cap n u ∈ s.image f := i ▸ mem_image_of_mem f ha
  have est := near.estimate (by omega) rr mem
  rw [cap_area p.le q,abs_le] at est
  refine ⟨s.image f,near,rr,u,p,q,mem,?_⟩
  rcases est with ⟨e,f⟩
  rcases le_total 0 (2*(2*n-u)*(2*n-u)-5*n*n) with w|w
  · rw [abs_of_nonneg w]
    linarith
  rw [abs_of_nonpos w]
  linarith

theorem Layout.bound {N D : ℕ} (h : Layout N s) (hn : 2 ≤ N) (r : Range s D) :
    N ≤ D ∨ ∃ y, N < y ∧ y < 2*N ∧ 2*Four.delta N y ≤ 3*D := by
  by_cases d : N ≤ D
  · exact Or.inl d
  obtain ⟨_,_,_,u,p,q,_,est⟩ := h.short (by omega) r (by omega)
  let y := (2*(N : ℤ)-u).toNat
  have eq : (y : ℤ) = 2*(N : ℤ)-u := by unfold y; omega
  rw [← eq,abs_eq_max_neg] at est
  have e : ((2*y*y : ℕ) : ℤ) = 2*(y : ℤ)*y := by push_cast; rfl
  have f : ((5*N*N : ℕ) : ℤ) = 5*(N : ℤ)*N := by push_cast; rfl
  rw [← e,← f] at est
  refine Or.inr ⟨y,by omega,by omega,?_⟩
  unfold Four.delta
  omega

theorem lower_bound (N D E : ℕ) (hn : 2 ≤ N) (part : Reaches N D)
    (he : ∀ x, N < x → x < 2*N → E ≤ Four.delta N x) : min N ((2*E+2)/3) ≤ D := by
  obtain ⟨s,h,r,_⟩ := part
  rcases h.bound hn r with p|⟨y,p,q,e⟩
  · omega
  have := he y p q
  omega

theorem no_zero (N y : ℕ) (p : 0 < N) : Four.delta N y ≠ 0 := by
  induction N using Nat.strong_induction_on generalizing y with
  | h N ih =>
    intro e
    unfold Four.delta at e
    have eq : 2*y*y = 5*N*N := by omega
    have yy : y*y%5 = 0 := by rw [Nat.mul_assoc,Nat.mul_assoc 5] at eq; omega
    have div (x : ℕ) (a : x*x%5 = 0) : x%5 = 0 := by
      rw [Nat.mul_mod] at a
      have v : x%5 = 0 ∨ x%5 = 1 ∨ x%5 = 2 ∨ x%5 = 3 ∨ x%5 = 4 := by omega
      rcases v with v|v|v|v|v <;> rw [v] at a ⊢ <;> first | rfl | exact False.elim (by revert a; decide)
    have ey : y = 5*(y/5) := by have := div y yy; omega
    have ne : N*N = 10*(y/5)*(y/5) := by
      have v := congrArg (fun z => z*z) ey
      nlinarith
    have en : N = 5*(N/5) := by
      have := div N (by rw [ne,Nat.mul_assoc]; omega)
      omega
    apply ih (N/5) (by omega) (y/5) (by omega)
    have i : 2*(y/5)*(y/5) = 5*(N/5)*(N/5) := by
      have eq' := congrArg (fun z => z*z) en
      nlinarith
    unfold Four.delta
    omega

theorem no_one_or_zero (N D : ℕ) (hn : 2 ≤ N) (p : Reaches N D) : 2 ≤ D := by
  apply le_trans _ (lower_bound N D 2 hn p ?_)
  · omega
  intro x _ _
  have := Four.no_unit N x
  have := no_zero N x (by omega)
  omega

#print axioms lower_bound
#print axioms no_one_or_zero

end Hive.Quad
