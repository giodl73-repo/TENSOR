/- First graduate problem. Lean 4.34.1, standard library only.
   The two functions below are linear on integer pairs. The coordinate
   calculation also makes sense over the rationals. We check the integer
   identities here. The dimension argument is a separate mathematical step. -/
namespace TensorPreview

abbrev Pair := Int × Int

def shear (v : Pair) : Pair := (v.1 + v.2, v.2)

def steps (f : Pair → Pair) : Nat → Pair → Pair
  | 0, v => v
  | n + 1, v => f (steps f n v)

-- Sum of the two diagonal entries for the indicated linear actions.
def diagonalSum (f : Pair → Pair) : Int :=
  (f (1, 0)).1 + (f (0, 1)).2

theorem shear_power (n : Nat) (v : Pair) :
    steps shear n v = (v.1 + (n : Int) * v.2, v.2) := by
  induction n with
  | zero => simp [steps]
  | succ n ih => simp [steps, ih, shear, Int.add_mul, Int.add_assoc]

theorem identity_power (n : Nat) (v : Pair) : steps id n v = v := by
  induction n with
  | zero => rfl
  | succ n ih => exact ih

theorem same_reading (n : Nat) :
    diagonalSum (steps shear n) = diagonalSum (steps id n) := by
  simp [diagonalSum, shear_power, identity_power]

theorem fixed_line (x y : Int) : shear (x, y) = (x, y) ↔ y = 0 := by
  simp [shear]
  constructor
  · intro h
    exact Int.add_left_cancel (show x + y = x + 0 from h.trans (Int.add_zero x).symm)
  · intro h
    rw [h, Int.add_zero]

theorem different_actions : shear (0, 1) ≠ id (0, 1) := by decide

-- The quotient q(x,y) = y is unchanged by the shear. An equivariant
-- section would lift every y to a fixed pair with second coordinate y.
theorem no_equivariant_section (s : Int → Pair) (section_law : ∀ y, (s y).2 = y) :
    ¬ (∀ y, shear (s y) = s y) := by
  intro commutes
  have zero : (s 1).2 = 0 := (fixed_line (s 1).1 (s 1).2).mp (commutes 1)
  have impossible : (1 : Int) = 0 := (section_law 1).symm.trans zero
  exact (by decide : (1 : Int) ≠ 0) impossible

#print axioms same_reading
#print axioms fixed_line
#print axioms different_actions
#print axioms no_equivariant_section

end TensorPreview
