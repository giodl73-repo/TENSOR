import Recovery

/- Instructor checks for the new case at the end of each Recovery lab.
   Each theorem tests a decisive step in the worked answer. A small model
   checks only the stated calculation. Read the field hypotheses and the
   argument for generalization in the accompanying lesson. -/

namespace RecoveryPractice
open TraceRecovery
abbrev XY := TraceRecovery.Vector

-- 1103 · The wrong height still passes the first projection.
theorem try1103 : shear (-5, 2) = (-3, 2) ∧
    (shear (-5, 2)).1 = (-3 : Int) ∧ (shear (-5, 2)).2 ≠ (-5 : Int) := by decide

-- 1106 · A correct update cannot determine the starting state.
def shifted (n : Nat) (v : XY) : XY := (v.1 + ((n : Int) + 1) * v.2, v.2)

theorem try1106 (n : Nat) (v : XY) :
    shifted (n+1) v = shear (shifted n v) ∧ shifted 0 (0,1) ≠ steps shear 0 (0,1) := by
  constructor
  · simp [shifted, shear, Int.add_mul, Int.add_assoc]
    omega
  · decide

-- 1109 · A distinguished input is weaker than a conjugacy invariant.
def flipY (v : XY) : XY := (v.1, -v.2)
def flipX (v : XY) : XY := (-v.1, v.2)

theorem try1109 (v : XY) :
    flipY (1,0) ≠ flipX (1,0) ∧ (flipY v).swap = flipX v.swap ∧ v.swap.swap = v := by
  exact ⟨by decide, rfl, rfl⟩

-- 1113 · The addition law holds for a constant move, but the identity fails.
def erase (_ : Int) (_ : XY) : XY := (0,0)

theorem try1113 (a b : Int) (v : XY) (X : Type) (A : IntegerAction X) (x : X) :
    erase (a+b) v = erase a (erase b v) ∧ erase 0 (1,0) ≠ (1,0) ∧
    A.run (-a) (A.run a x) = x := by
  refine ⟨rfl, by decide, ?_⟩
  rw [← A.add, show -a + a = 0 by omega, A.zero]

-- 1116 · Doubling the quotient coordinate misses 1 over the integers.
theorem try1116 (a : Int) (v : XY) :
    2 * height (shearAction.run a v) = 2 * height v ∧ ¬ ∃ y : Int, 2*y = 1 := by
  refine ⟨rfl, ?_⟩
  rintro ⟨y, hy⟩
  omega

-- 1119 · Try to lift 1 before and after reducing the coefficient modulo 2.
theorem try1119 (x : Int) (y : Fin 2) :
    move 2 (x,1) ≠ (x,1) ∧ ((0 : Fin 2) + 2*y, y) = (0,y) := by
  constructor
  · intro h
    have first : x + 2 = x := by simpa [move] using congrArg Prod.fst h
    omega
  · revert y
    decide

-- 1123 · The inverse to translation exists even when doubling has a collision.
theorem try1123 :
    (∀ x : Fin 6, (x + 2) + 4 = x) ∧ (0 : Fin 6) ≠ 3 ∧
    2 * (0 : Fin 6) = 2 * (3 : Fin 6) := by decide

-- 1126 · Use indicator weights on the label that went missing.
def fullList : List Tip := [.a, .b, .c]
def damagedList : List Tip := [.a, .a, .c]
def oldWeight : Tip → Int | .c => -1 | _ => 4
def detectB : Tip → Int | .b => 1 | _ => 0

theorem try1126 :
    (fullList.map oldWeight).sum = (damagedList.map oldWeight).sum ∧
    (fullList.map detectB).sum = 1 ∧ (damagedList.map detectB).sum = 0 := by decide

-- 1129 · Examine the normalization scalar in each of the three fields.
theorem try1129 :
    (∀ x : Fin 2, 6*x ≠ 1) ∧ (∀ x : Fin 3, 6*x ≠ 1) ∧
    6 * (1 : Fin 5) = 1 := by decide

-- 1133 · The same fiber argument works on integers, with the same missing zero.
theorem try1133 (x : Int) (h : x*x = 9) :
    (-x)*(-x) = 9 ∧ (0 : Int)*0 ≠ 9 := by
  exact ⟨kernel_step (fun z : Int => z*z) (fun z => -z) id 9
    (fun z => Int.neg_mul_neg z z) rfl x h, by decide⟩

-- 1136 · A Boolean probe can either hide or expose the reversed order.
def probeAt (a : Fin 3) (x : Fin 3) := decide (a = x)

theorem try1136 :
    carry id flip01 (carry id flip12 (probeAt 0)) 0 =
      carry id flip12 (carry id flip01 (probeAt 0)) 0 ∧
    carry id flip01 (carry id flip12 (probeAt 2)) 0 ≠
      carry id flip12 (carry id flip01 (probeAt 2)) 0 := by decide

-- 1139 · A wrong class size escapes both tests that use the plane.
def undercount (u v : ClassRow) : Int :=
  u.one*v.one + u.swap*v.swap + 2*u.cycle*v.cycle

def sample : ClassRow := ⟨5, 1, -1⟩
def sign : ClassRow := ⟨1,-1,1⟩
def constant : ClassRow := ⟨1,1,1⟩

theorem try1139 :
    numerator sample sign = 0 ∧ numerator sample constant = 6 ∧
    undercount sample sign = 2 ∧ undercount sample constant = 4 ∧
    undercount plane plane = 6 ∧ undercount plane sample = 12 := by decide

-- 1143 · Replace only the bad entry. The empty word is unaffected.
def wrongLeft : Move → Move
  | .r => .rs
  | g => leftS g

theorem try1143 (x : Tip) :
    act (word leftR wrongLeft .s .r) .a ≠ act .s (act .r .a) ∧ act .e x = x := by
  constructor
  · intro h
    change Tip.b = Tip.c at h
    cases h
  · rfl

-- 1146 · One probe gives equal totals and the second separates the rows.
def fRow : ClassRow := ⟨3,1,0⟩
def gRow : ClassRow := ⟨3,-1,0⟩

theorem try1146 : numerator plane fRow = 6 ∧ numerator plane gRow = 6 ∧
    numerator constant fRow = 6 ∧ numerator constant gRow = 0 ∧
    fRow.swap ≠ gRow.swap := by decide

-- 1149 · Verify the maps on arbitrary integer coordinates, then the stated input.
def modelU (v : XY) : XY := (v.1 + v.2, v.2)
def modelV (v : XY) : XY := (v.1, v.1 + v.2)
def forward (v : XY) : XY := (v.1 + v.2, -v.1)
def backward (v : XY) : XY := (-v.2, v.1 + v.2)

theorem try1149 (x y : Int) :
    modelV (forward (x,y)) = modelU (x,y) ∧ backward (forward (x,y)) = (x,y) ∧
    forward (backward (x,y)) = (x,y) ∧ forward (2,3) = (5,-2) := by
  refine ⟨Prod.ext rfl ?_, Prod.ext ?_ ?_, Prod.ext ?_ ?_, by decide⟩
  · change x+y + -x = y
    omega
  · change -(-x) = x
    omega
  · change x+y + -x = y
    omega
  · change -y + (x+y) = x
    omega
  · change -(-y) = y
    omega

-- 1153 · Only one reduced parity pair survives. Exclude the rational-root candidates.
theorem try1153 :
    (∀ a b : Fin 2, (a ≠ 0 ∨ b ≠ 0) → a*a*a = 2*b*b*b → a = 0 ∧ b = 1) ∧
    (0 : Fin 2) = 2*1*1*1 ∧
    ([-2,-1,1,2] : List Int).all (fun z => z*z*z != 2) = true := by decide

-- 1156 · Squaring a sign is insensitive to the error.
def incorrectSign : Move → Int
  | .s => 1
  | g => signMove g

theorem try1156 :
    incorrectSign (compose .r .s) ≠ incorrectSign .r * incorrectSign .s ∧
    incorrectSign (compose .s .s) = incorrectSign .s * incorrectSign .s := by decide

-- 1159 · Reverse the rotation and compare the original basis vectors.
def otherPlane := word (onPlane .rr) (onPlane .s)

theorem try1159 (g : Move) :
    (otherPlane g (1,0)).1 + (otherPlane g (0,1)).2 = letterCount g - 1 ∧
    onPlane .r (1,0) = (-1,1) ∧ otherPlane .r (1,0) = (0,-1) := by
  cases g <;> decide

-- 1163 · In the new algebra t² vanishes. Multiplication has no t² contribution.
def dualProduct (x y : Four) : Four :=
  (x.1 && y.1, xor (x.1 && y.2) (x.2 && y.1))
def dualSquare (x : Four) := dualProduct x x

theorem try1163 :
    [(false,false), (true,false), (false,true), (true,true)].map dualSquare =
    [(false,false), (true,false), (false,false), (true,false)] ∧
    dualSquare (dualSquare (false,true)) ≠ (false,true) := by decide

-- 1166 · Repeated indices change the total despite a commuting square.
def labels := [false,false,true]

theorem try1166 (x : Bool) :
    (fun _ : Bool => true) (!x) = !((fun _ : Bool => false) x) ∧
    (labels.map (indicator (fun _ => false))).sum = 2 ∧
    (labels.map (indicator (fun _ => true))).sum = 1 ∧
    ¬ (labels.map Bool.not).Perm labels := by
  refine ⟨rfl, by decide, by decide, ?_⟩
  intro h
  have clash := sum_perm (fun b : Bool => if b then 1 else 0) h
  exact (by decide : (2 : Int) ≠ 1) clash

-- 1169 · Two function values and one coefficient give different blind spots.
def atPoint (g : Move) (t : Int) : Int :=
  let (a,b,c) := localCoeffs g
  a + b*t + c*t*t

theorem try1169 :
    atPoint .e 0 = atPoint .s 0 ∧ atPoint .e 1 = atPoint .s 1 ∧
    atPoint .e (-1) = 4 ∧ atPoint .s (-1) = 0 ∧
    (localCoeffs .e).2.2 = (localCoeffs .r).2.2 ∧ localCoeffs .e ≠ localCoeffs .r := by decide

-- 1173 · One row forces a negative dimension. A separate function splits a class.
def onlyR : Move → Int | .r => 1 | _ => 0

theorem try1173 (g h : Move) (n : Nat) :
    readClass ⟨-1,0,0⟩ (compose (compose h g) (inverseMove h)) = readClass ⟨-1,0,0⟩ g ∧
    readClass ⟨-1,0,0⟩ .e ≠ (n : Int) ∧
    onlyR (compose (compose .s .r) (inverseMove .s)) ≠ onlyR .r := by
  refine ⟨class_invariant _ _ _, ?_, by decide⟩
  change (-1 : Int) ≠ (n : Int)
  omega

-- 1176 · Use the identity tag. Only the first of the two observations is eligible.
def eligible (x : Bool) := x = false
def blankRow (_ : Bool) : Int := 0
def stepRow (x : Bool) : Int := if x then 1 else 0

theorem try1176 :
    (∃ x, eligible x) ∧ (∀ k : Bool, ∃ x, id x = k) ∧
    (∀ x, eligible x → blankRow x = stepRow x) ∧ blankRow true ≠ stepRow true ∧
    ¬ (∀ k : Bool, ∃ x, eligible x ∧ id x = k) := by
  refine ⟨⟨false,rfl⟩, fun k => ⟨k,rfl⟩, ?_, by decide, ?_⟩
  · intro x hx
    rw [show x = false from hx]
    rfl
  · intro all
    obtain ⟨x, good, equality⟩ := all true
    exact Bool.false_ne_true ((show x = false from good).symm.trans equality)

-- 1179 · One representative per class works. Duplicating the swap class fails.
def reps : List Move := [.e, .s, .r]
def missed : List Move := [.e, .s, .rs]

theorem try1179 (a b : ClassRow)
    (same : reps.map (readClass a) = reps.map (readClass b)) :
    (∀ g, readClass a g = readClass b g) ∧
    missed.map (readClass twoLines) = missed.map (readClass plane) ∧
    readClass twoLines .r ≠ readClass plane .r := by
  refine ⟨?_, rfl, missing_turn⟩
  simp [reps, readClass] at same
  intro g
  cases g
  · exact same.1
  · exact same.2.2
  · exact same.2.2
  · exact same.2.1
  · exact same.2.1
  · exact same.2.1

-- 1183 · The order changes from two to three.
def shift3 (v : Fin 3 × Fin 3) : Fin 3 × Fin 3 := (v.1 + v.2, v.2)

theorem try1183 :
    (∀ x y, shift3 (shift3 (shift3 (x,y))) = (x,y)) ∧
    shift3 (0,1) ≠ (0,1) ∧ shift3 (shift3 (0,1)) = (2,1) := by decide

-- 1186 · Enumerate the entire interval with an equivalence, including its endpoints.
theorem try1186 :
    (∀ i : Fin 8, trivialTrace 7 (18 + i.val) = 4 ↔ i.val = 0 ∨ i.val = 7) ∧
    (∀ i : Fin 7, trivialTrace 7 (18 + i.val) = 4 ↔ i.val = 0) := by decide

-- 1189 · A nonzero entry below the first block changes the determinant.
theorem try1189 :
    detThree 0 (-1) 0 (-1) 1 0 0 0 (-2) = 2 ∧
    (0 : Int) * (1 * (-2) - 0*0) = 0 ∧ (-1 : Int)*(-2) - 0*0 = 2 := by decide

-- 1193 · Both sides of the identity count the repeated index. Neither repairs it.
def A (_ _ : Unit) : Int := 1
def B (_ : Unit) (j : Bool) : Int := if j then -1 else 3
def D (i j : Bool) : Int := if i then (if j then 3 else 0) else (if j then 4 else 2)
def listed (ys : List Bool) :=
  diagSum ([()].map Sum.inl ++ ys.map Sum.inr) (block A B D)

theorem try1193 : listed [false,false,true] = 8 ∧
    diagSum [()] A + diagSum [false,false,true] D = 8 ∧ listed [false,true] = 6 := by
  unfold listed
  rw [trace_layers, trace_layers]
  decide

-- 1196 · Characteristic matters even if all the other inputs to the proof survive.
theorem try1196 (k : Int) :
    ((∀ m n : Int, k*m = k*n → m = n) ↔ k ≠ 0) ∧
    (6 : Fin 3)*0 = 6*1 ∧ (0 : Fin 3) ≠ 1 := by
  refine ⟨⟨?_, fun hk _ _ eq => Int.eq_of_mul_eq_mul_left hk eq⟩, by decide, by decide⟩
  intro cancel hz
  subst k
  exact (by decide : (0 : Int) ≠ 1) (cancel 0 1 (by decide))

-- 1199 · The integer calculation checks the power and the intertwining relation.
-- Inverting the rescaling additionally requires a field where -3 is a unit.
def rescale (v : XY) : XY := (-3 * v.1, v.2)

theorem try1199 (v : XY) (n : Nat) :
    steps (move (-3)) n v = (v.1 + (-3 * (n : Int)) * v.2, v.2) ∧
    productTrace id (steps (move (-3)) n) = 2 ∧ move (-3) (0,1) = (-3,1) ∧
    rescale (shear v) = move (-3) (rescale v) := by
  have allPowers (m : Nat) (z : XY) :
      steps (move (-3)) m z = move (-3 * (m : Int)) z := by
    induction m with
    | zero => simp [steps, move]
    | succ m ih =>
      rw [steps, ih, ← move_add]
      simp [Int.mul_add, Int.add_comm]
  refine ⟨allPowers n v, ?_, by decide, ?_⟩
  · simp [productTrace, allPowers, move]
  · simp [rescale, shear, move, Int.mul_add]

end RecoveryPractice
