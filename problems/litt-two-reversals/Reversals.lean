import Lean

namespace Litt

def move (s : Nat) (h : Bool) : Nat :=
  if h then match s with
    | 3 | 4 | 5 | 7 => 8
    | 8 => 9
    | _ => 1
  else match s with
    | 0 => 6
    | 1 | 8 => 2
    | 2 | 10 => 3
    | 3 => 4
    | 4 => 5
    | 9 => 10
    | _ => 7

def margin (s : Nat) (h : Bool) (d : Int) : Int :=
  if h then (if s = 5 then d + 1 else d) else (if s = 10 then d - 1 else d)

inductive Value : Nat → Nat → Int → Nat → Nat → Prop where
  | leaf (s : Nat) (d : Int) :
    Value 0 s d (if d > 0 then 1 else 0) (if d < 0 then 1 else 0)
  | step (n s : Nat) (d : Int) (a b c e : Nat)
      (t : Value n (move s false) (margin s false d) a b)
      (h : Value n (move s true) (margin s true d) c e) :
    Value (n+1) s d (253*a + 105*c) (253*b + 105*e)

def Ahead (n : Nat) (alice : Bool) : Prop :=
  ∃ a b, Value n 0 0 a b ∧ (if alice then b < a else a < b)

theorem certify (n : Nat) (alice : Bool) (a b : Nat) (v : Value n 0 0 a b)
    (h : decide (if alice then b < a else a < b) = true) : Ahead n alice :=
  ⟨a,b,v,of_decide_eq_true h⟩

abbrev Word := List Bool

def A : Word := [true,false,false,false,false,true]
def B : Word := [false,false,true,true,false,false]

def weight : Word → Nat
  | [] => 1
  | x::w => (if x then 105 else 253) * weight w

def overlap (p : Word) (j : Nat) :=
  if 0 < j ∧ j < p.length ∧ p.drop j = p.take (p.length-j)
  then weight (p.drop (p.length-j)) else 0

def hits (p : Word) : Word → Nat
  | [] => 0
  | x::w => (if p.isPrefixOf (x::w) then 1 else 0) + hits p w

def tally : Nat → Word → (Word → Nat) → Nat
  | 0, w, f => f w
  | n+1, w, f => 253 * tally n (false::w) f + 105 * tally n (true::w) f

theorem normalization (n : Nat) (w : Word) :
    tally n w (fun _ => 1) = 358 ^ n := by
  induction n generalizing w with
  | zero => rfl
  | succ n ih =>
    rw [tally,ih,ih,Nat.pow_succ]
    omega

def wins (p q : Word) (n : Nat) :=
  tally n [] fun w => if hits p w > hits q w then 1 else 0

def tag : Word → Nat
  | false::false::false::false::true::_ => 5
  | false::true::true::false::false::_ => 10
  | false::false::false::true::_ => 4
  | true::true::false::false::_ => 9
  | false::false::true::_ => 3
  | true::false::false::_ => 8
  | false::true::_ => 2
  | false::false::_ => 7
  | true::_ => 1
  | false::_ => 6
  | [] => 0

def diff (w : Word) : Int := (hits A w : Int) - hits B w

set_option maxHeartbeats 1600000 in
theorem machine (w : Word) (x : Bool) :
    tag (x::w) = move (tag w) x ∧
    (A.isPrefixOf (x::w) = (x && decide (tag w = 5))) ∧
    (B.isPrefixOf (x::w) = (!x && decide (tag w = 10))) := by
  cases x <;> cases w <;> try exact ⟨rfl, rfl, rfl⟩
  all_goals
    repeat' first | exact ⟨rfl, rfl, rfl⟩ | cases ‹Bool› | cases ‹List Bool›

theorem diff_move (x : Bool) (w : Word) :
    diff (x::w) = margin (tag w) x (diff w) := by
  obtain ⟨_,ha,hb⟩ := machine w x
  unfold diff
  simp only [hits,ha,hb]
  cases x <;> simp [margin] <;> split <;> omega

theorem Value.correct {n s a b : Nat} {d : Int} (v : Value n s d a b)
    (w : Word) (hs : s = tag w) (hd : d = diff w) :
    tally n w (fun u => if hits A u > hits B u then 1 else 0) = a ∧
    tally n w (fun u => if hits B u > hits A u then 1 else 0) = b := by
  induction v generalizing w with
  | leaf s d =>
    subst d
    simp only [tally,diff]
    have b : ((hits A w : Int) - hits B w < 0) ↔ hits B w > hits A w := by omega
    simp [b]
  | step n s d a b c e t h ihT ihH =>
    subst s d
    obtain ⟨tf,ts⟩ := ihT (false::w) (machine w false).1.symm (diff_move false w).symm
    obtain ⟨hf,hh⟩ := ihH (true::w) (machine w true).1.symm (diff_move true w).symm
    constructor
    · rw [tally,tf,hf]
    · rw [tally,ts,hh]

theorem Ahead.wins_cmp {n : Nat} {alice : Bool} (h : Ahead n alice) :
    if alice then wins B A n < wins A B n else wins A B n < wins B A n := by
  obtain ⟨a,b,v,cmp⟩ := h
  obtain ⟨ha,hb⟩ := v.correct [] rfl rfl
  unfold wins
  rw [ha,hb]
  exact cmp

open Lean Elab Tactic Meta

private abbrev Cache := Std.HashMap (Nat × Nat × Int) (Nat × Nat × Expr)

private def build (s : Nat) (d : Int) : Nat → StateM Cache (Nat × Nat × Expr)
  | 0 => return (if d > 0 then 1 else 0, if d < 0 then 1 else 0,
    mkApp2 (mkConst ``Value.leaf) (toExpr s) (toExpr d))
  | n+1 => do
    if let some v := (← get)[(n+1,s,d)]? then return v
    let (a,b,t) ← build (move s false) (margin s false d) n
    let (c,e,h) ← build (move s true) (margin s true d) n
    let p := mkAppN (mkConst ``Value.step)
      #[toExpr n,toExpr s,toExpr d,toExpr a,toExpr b,toExpr c,toExpr e,t,h]
    let v := (253*a + 105*c,253*b + 105*e,p)
    modify (·.insert (n+1,s,d) v)
    return v

elab "check_margin" : tactic => withMainContext do
  let_expr Ahead n alice := (← getMainTarget) | throwError "expected Ahead"
  let some k ← getNatValue? n | throwError "expected a numeral"
  let (a,b,p) := (build 0 0 k).run' {}
  let e := mkAppN (mkConst ``certify) #[n,alice,toExpr a,toExpr b,p,← mkEqRefl (toExpr true)]
  closeMainGoalUsing `check_margin (fun _ _ => pure e)

set_option maxHeartbeats 12000000
set_option maxRecDepth 8192

private theorem beforeOne : Ahead 81 true := by check_margin
private theorem afterOne : Ahead 82 false := by check_margin
private theorem beforeTwo : Ahead 85 false := by check_margin
private theorem afterTwo : Ahead 86 true := by check_margin

theorem two_reversals :
    A ≠ B ∧ A.length = B.length ∧ weight A = weight B ∧ overlap A ≠ overlap B ∧
    wins A B 81 > wins B A 81 ∧ wins A B 82 < wins B A 82 ∧
    wins A B 85 < wins B A 85 ∧ wins A B 86 > wins B A 86 := by
  refine ⟨by decide, rfl, by decide, ?_, beforeOne.wins_cmp, afterOne.wins_cmp,
    beforeTwo.wins_cmp, afterTwo.wins_cmp⟩
  exact fun e => (by decide : overlap A 4 ≠ overlap B 4) (congrFun e 4)

#print axioms normalization
#print axioms two_reversals
end Litt
