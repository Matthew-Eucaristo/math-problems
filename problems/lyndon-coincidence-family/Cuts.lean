import Std

namespace LyndonCuts

def cuts (v : List Nat) := (List.range (v.length - 1)).map (· + 1)
def lyndon (v : List Nat) : Bool :=
  (cuts v).all fun i => decide (v < v.drop i)

def same (v : List Nat) : Bool :=
  (cuts v).reverse.find? (fun i => lyndon (v.take i)) =
    (cuts v).find? (fun i => lyndon (v.drop i)) |> decide

def w : List Nat := [0,2,1,0,2,2]
def rows := (List.range 6).map fun i => w.drop i ++ w.take i

theorem exampleCuts : lyndon w = true ∧ same w = true ∧
    same [0,2,1] = true ∧ same [0,2,2] = true := by decide

def order : List Nat := [0,3,2,5,1,4]
def sortedRows := order.map fun i => w.drop i ++ w.take i

theorem lastColumn :
    order.length = 6 ∧ order.Nodup ∧ (order.all (· < 6)) = true ∧
    sortedRows.Pairwise (· < ·) ∧ sortedRows.map List.getLast? =
    ([2,1,2,2,0,0].map some) := by decide

#print axioms exampleCuts
#print axioms lastColumn
end LyndonCuts
