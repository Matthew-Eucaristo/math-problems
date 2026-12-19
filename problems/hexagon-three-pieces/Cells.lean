import Mathlib.Data.Int.Interval
import Mathlib.Data.Finset.Prod
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace Hive
open Finset

@[ext] structure Cell where
  x : ℤ
  y : ℤ
  z : ℤ
  deriving DecidableEq

def Unit (p : Cell) := p.x + p.y + p.z = -1 ∨ p.x + p.y + p.z = -2

@[ext] structure Box where
  xl : ℤ
  xh : ℤ
  yl : ℤ
  yh : ℤ
  zl : ℤ
  zh : ℤ
  deriving DecidableEq

def hex (n : ℤ) : Box := ⟨-n,n,-n,n,-n,n⟩

def Box.has (b : Box) (p : Cell) : Prop :=
  b.xl ≤ p.x ∧ p.x < b.xh ∧ b.yl ≤ p.y ∧ p.y < b.yh ∧ b.zl ≤ p.z ∧ p.z < b.zh

def Box.tight (b : Box) : Prop :=
  b.xl < b.xh ∧ b.yl < b.yh ∧ b.zl < b.zh ∧
  b.xh + b.yl + b.zl ≤ 0 ∧ b.xl + b.yh + b.zl ≤ 0 ∧ b.xl + b.yl + b.zh ≤ 0 ∧
  0 ≤ b.xl + b.yh + b.zh ∧ 0 ≤ b.xh + b.yl + b.zh ∧ 0 ≤ b.xh + b.yh + b.zl

def Box.inside (b : Box) (n : ℤ) :=
  -n ≤ b.xl ∧ b.xh ≤ n ∧ -n ≤ b.yl ∧ b.yh ≤ n ∧ -n ≤ b.zl ∧ b.zh ≤ n

def Good (n : ℤ) (b : Box) := b.tight ∧ b.inside n

def fill (a b c : ℤ) (t : ℤ × ℤ) : Cell :=
  let k := -(a+b+c)
  if t.1 + t.2 < k then ⟨a+t.1,b+t.2,-1-(a+t.1)-(b+t.2)⟩
  else ⟨a+k-1-t.1,b+k-1-t.2,-2-(a+k-1-t.1)-(b+k-1-t.2)⟩

def triangle (a b c : ℤ) :=
  let line := Ico 0 (-(a+b+c))
  (line ×ˢ line).image (fill a b c)

theorem mem_triangle {a b c : ℤ} {p : Cell} :
    p ∈ triangle a b c ↔ Unit p ∧ a ≤ p.x ∧ b ≤ p.y ∧ c ≤ p.z := by
  simp only [triangle,mem_image,mem_product,mem_Ico]
  constructor
  · rintro ⟨⟨i,j⟩,⟨hi,hj⟩,rfl⟩
    simp only [Unit,fill] at *
    split <;> simp only <;> omega
  · rintro ⟨h,ha,hb,hc⟩
    rcases h with h | h
    · refine ⟨(p.x-a,p.y-b),?_,?_⟩
      · simp only; omega
      · simp only [fill, if_pos (by omega : p.x-a+(p.y-b) < -(a+b+c))]
        ext <;> simp only <;> omega
    · refine ⟨(-(a+b+c)-1-(p.x-a),-(a+b+c)-1-(p.y-b)),?_,?_⟩
      · simp only; omega
      · simp only [fill]
        split
        · omega
        · ext <;> simp only <;> omega

theorem triangle_size (a b c : ℤ) (h : a+b+c ≤ 0) :
    ((triangle a b c).card : ℤ) = (a+b+c)^2 := by
  have inj : Function.Injective (fill a b c) := by
    rintro ⟨i,j⟩ ⟨x,y⟩ e
    simp only [fill] at e
    split_ifs at e <;> simp only [Cell.mk.injEq] at e <;> ext <;> simp only <;> omega
  simp only [triangle,card_image_of_injective _ inj,card_product,Int.card_Ico,sub_zero,
    Nat.cast_mul,Int.toNat_of_nonneg (by omega : 0 ≤ -(a+b+c))]
  ring

def Box.cells (b : Box) := (triangle b.xl b.yl b.zl).filter fun t =>
  t.x < b.xh ∧ t.y < b.yh ∧ t.z < b.zh

theorem mem_cells {b : Box} {t : Cell} : t ∈ b.cells ↔ Unit t ∧ b.has t := by
  simp only [Box.cells,mem_filter,mem_triangle,Box.has]
  tauto

def Box.area (b : Box) : ℤ := b.cells.card
def Box.dx (b : Box) := b.xh-b.xl
def Box.dy (b : Box) := b.yh-b.yl
def Box.dz (b : Box) := b.zh-b.zl
def Box.lower (b : Box) := -(b.xl+b.yl+b.zl)
def Box.upper (b : Box) := b.xh+b.yh+b.zh

theorem area_formula (b : Box) (h : b.tight) :
    b.area = 2*b.lower*b.upper - b.dx^2 - b.dy^2 - b.dz^2 := by
  let X := triangle b.xh b.yl b.zl
  let Y := triangle b.xl b.yh b.zl
  let Z := triangle b.xl b.yl b.zh
  unfold Box.tight at h
  have union : b.cells ∪ X ∪ Y ∪ Z = triangle b.xl b.yl b.zl := by
    ext t
    simp only [X,Y,Z,mem_union,mem_cells,mem_triangle,Box.has]
    unfold Unit
    omega
  have dX : Disjoint b.cells X := by
    rw [disjoint_left]
    intro t ht ht'
    simp only [X,mem_cells,mem_triangle,Box.has] at ht ht'
    omega
  have dY : Disjoint (b.cells ∪ X) Y := by
    rw [disjoint_left]
    intro t ht ht'
    simp only [X,Y,mem_union,mem_cells,mem_triangle,Unit,Box.has] at ht ht'
    omega
  have dZ : Disjoint (b.cells ∪ X ∪ Y) Z := by
    rw [disjoint_left]
    intro t ht ht'
    simp only [X,Y,Z,mem_union,mem_cells,mem_triangle,Unit,Box.has] at ht ht'
    omega
  have num := congrArg (fun s : Finset Cell => (s.card : ℤ)) union
  simp only [card_union_of_disjoint dZ,card_union_of_disjoint dY,card_union_of_disjoint dX,
    Nat.cast_add,X,Y,Z,triangle_size _ _ _ (by omega : b.xh+b.yl+b.zl ≤ 0),
    triangle_size _ _ _ (by omega : b.xl+b.yh+b.zl ≤ 0),
    triangle_size _ _ _ (by omega : b.xl+b.yl+b.zh ≤ 0),
    triangle_size _ _ _ (by omega : b.xl+b.yl+b.zl ≤ 0)] at num
  unfold Box.area Box.lower Box.upper Box.dx Box.dy Box.dz
  linarith

theorem hex_area (n : ℤ) (hn : 0 < n) : (hex n).area = 6*n*n := by
  rw [area_formula _ (by simp only [hex,Box.tight]; omega)]
  simp only [Box.lower,Box.upper,Box.dx,Box.dy,Box.dz,hex]
  ring

#print axioms area_formula
end Hive
