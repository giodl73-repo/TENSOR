import Reciprocity

/- Instructor checks for the transfer problems in Local fields and reciprocity.
   Each theorem checks the stated model or a key step only. -/

namespace ReciprocityPractice
open LocalReciprocity

-- 1203 · Cancellation makes the ultrametric bound strict.
theorem try1203 : min (2 : Int) 2 ≤ 3 ∧ (-3 : Int) < max (-2) (-2) := by decide

-- 1206 · Negative representatives yield the same residues.
theorem try1206 : (68 : Int) % 25 = (-7 : Int) % 25 ∧
    (-7 : Int) % 5 = (-2 : Int) % 5 ∧ (68 : Int) % 125 = (-57 : Int) % 125 := by decide

-- 1209 · The other sign passes the equation but fails the branch.
theorem try1209 : liftOK 125 625 57 182 ∧
    ¬ liftOK 125 625 57 443 ∧ ¬ liftOK 125 625 57 57 := by decide

-- 1213 · A possible product of two constants fails modulo 25.
theorem try1213 (u v : Int) : (5*u)*(5*v) ≠ 10 := by
  rw [Int.mul_assoc 5 u (5*v), Int.mul_left_comm u 5 v, ← Int.mul_assoc 5 5 (u*v)]
  change 25 * (u*v) ≠ 10
  omega

-- 1216 · The two squares of 1 + θ have different labels.
theorem try1216 : label ((1+2)%3) 2 = 6 ∧ label ((1+0)%3) 2 = 7 := by decide

-- 1219 · The two routes also agree for 3 + i + π.
theorem try1219 : byI 3 = 61 ∧ byPi 3 = 61 := by decide

-- 1223 · The constant 3 belongs in the first coordinate only.
theorem try1223 : orderMul 3 2 1 1 (-2) = (-4, -5) := by decide

-- 1226 · Multiply the square by 1 + ω.
theorem try1226 : orderMul 1 (-3) 1 (-3) 1 = (10, -5) ∧
    orderMul 1 10 (-5) 1 1 = (5, 0) := by decide

-- 1229 · Verify both determinants in the new quadratic example.
theorem try1229 : (2*7-1 : Int) = 13 ∧
    gramEntry 2 1 7 1 0 1 0 * gramEntry 2 1 7 (-1) 3 (-1) 3 -
    gramEntry 2 1 7 1 0 (-1) 3 * gramEntry 2 1 7 (-1) 3 1 0 = 117 := by decide

-- 1233 · Fixing one point fails under conjugation.
def swap01 : Nat → Nat | 0 => 1 | 1 => 0 | n => n
def swap12 : Nat → Nat | 1 => 2 | 2 => 1 | n => n

theorem try1233 : swap12 0 = 0 ∧ swap01 (swap12 (swap01 0)) = 2 := by decide

-- 1236 · Another order-two subgroup fails the displacement test.
theorem try1236 : 3*3 % 8 = 1 ∧ ¬ survives 3 := by decide

-- 1239 · Five indices, with four gaps.
theorem try1239 : stretch 5 5 = 20 ∧ stretch 5 4 = 16 := by decide

-- 1243 · Doubling is injective modulo nine but fails modulo six.
theorem try1243 : (∀ y : Int, (2*y)%9 = 0 → y%9 = 0) ∧
    (2*3 : Int)%6 = 0 ∧ (3 : Int)%6 ≠ 0 := by
  refine ⟨?_, by decide⟩
  intro y h
  omega

-- 1246 · Removing two half charges fools a remainder-only test.
theorem try1246 : charge [(4,3),(4,3),(2,1),(2,1)] = 4*7 ∧
    charge [(4,3),(4,3)] = 4*6 := by decide

-- 1249 · A single negative changes a nonzero coordinate.
theorem try1249 : (-4 : Int)*3 = -12 ∧ (-(-4) : Int)*3 = 12 := by decide

-- 1253 · A valid step and a level-zero failure.
theorem try1253 : ((11 : Int)*21-1)/5 % 5 = 1 ∧
    ((2 : Int)*2-1)%5 ≠ (1+1)%5 := by decide

-- 1256 · Both scalar choices miss the next digit in the same way.
theorem try1256 : (98 : Int)*361%81 = 62 ∧ (98 : Int)*442%81 = 62 := by decide

-- 1259 · Rule out the first depth and solve the second integer equation.
theorem try1259 : (∀ r : Int, 2*r ≠ -3) ∧ (2 : Int)*(-2) = -4 := by
  refine ⟨?_, by decide⟩
  intro r
  omega

-- 1263 · Only parity passes both representative tests.
theorem try1263 : (∀ x y : Int, x%4 = y%4 → x%2 = y%2) ∧
    (0 : Int)%4 = 4%4 ∧ (0 : Int)%3 ≠ 4%3 ∧ (0 : Int) ≠ 4 := by
  refine ⟨?_, by decide⟩
  intro x y h
  omega

-- 1266 · Inversion has two fixed classes. A translation moves zero.
theorem try1266 : (∀ x : Int, (-x)%8 = x%8 ↔ x%8 = 0 ∨ x%8 = 4) ∧
    ((1 : Int)-0)%8 ≠ 0 := by
  refine ⟨?_, by decide⟩
  intro x
  omega

-- 1269 · Trivial one step earlier for the parity character.
theorem try1269 : (∀ x : Int, x%3 = 1 → x%9 = 1 ∨ x%9 = 4 ∨ x%9 = 7) ∧
    (2 : Int)%3 ≠ 0 ∧ (2 : Int)%9 ≠ 1 ∧ (2 : Int)%9 ≠ 4 ∧
    (2 : Int)%9 ≠ 7 ∧ (-2 : Int)%9 = 7 := by
  refine ⟨?_, by decide⟩
  intro x h
  omega

-- 1273 · The first cutoff that the weaker bound gives at discriminant −24.
theorem try1273 (m : Nat) (small : 9*(m*m) ≤ 96) : m < 4 :=
  cutoff m 4 96 small (by decide)

-- 1276 · Witnesses for a product and an inverse after clearing denominators.
theorem try1276 (a b c d r s m : Int) (ab : a-b = m*r) (cd : c-d = m*s) :
    a*c-b*d = m*(r*c+b*s) ∧ b-a = m*(-r) ∧ (11 : Int)*11-6*16 = 5*5 := by
  grind

-- 1279 · Transfer to 20 and separate two lifts of the same class at 4.
def positive20 (u : Int) :=
  u%20 = 1 ∨ u%20 = 9 ∨ u%20 = 11 ∨ u%20 = 19

theorem try1279 : (∀ u : Int, u%2 = 1 →
    (positive20 u ↔ u%5 = 1 ∨ u%5 = 4)) ∧
    (1 : Int)%4 = 13%4 ∧ positive20 1 ∧ ¬positive20 13 := by
  unfold positive20
  refine ⟨?_, by decide⟩
  intro u odd
  omega

-- 1283 · Cancellation at every label and a concrete support calculation.
theorem try1283 (p q : Nat) (n : Int) (xs : Instructions) :
    labelTotal q ((p,n) :: (p,-n) :: xs) = labelTotal q xs ∧
    labelTotal q [(3,-2),(2,1),(3,2)] = (if 2 = q then 1 else 0) := by
  constructor
  · by_cases h : p = q <;> simp [labelTotal, h] <;> omega
  · by_cases h : 3 = q <;> simp [labelTotal, h] <;> omega

-- 1286 · A forced identity and an allowed trivial value on the list.
theorem try1286 (f : Nat → Int)
    (good : ∀ v, v ∉ [0,7] → v ∉ [2,7,13] → f v = 1) :
    f 17 = 1 ∧ ∃ g : Nat → Int,
      (∀ v, v ∉ [0,7] → v ∉ [2,7,13] → g v = 1) ∧ g 13 = 1 :=
  ⟨good 17 (by decide) (by decide), fun _ => 1, fun _ _ _ => rfl, rfl⟩

-- 1289 · Evaluate the five factors of the transfer input.
theorem try1289 :
    (2 : Int)*4%7 = 1 ∧ (-45 : Int)*4%7 = 2 ∧
    [signPower (sign7 2) (-1), signPower (sign7 3) 2, sign7 5,
      sign7 (-45*4), -1] = [1,1,-1,1,-1] ∧
    signPower (sign7 2) (-1)*signPower (sign7 3) 2*
      sign7 5*sign7 (-45*4)*(-1) = 1 := by decide

-- 1293 · Check that the proposed lift passes two easier tests.
theorem try1293 : 31%3 = 1 ∧ 31%9 = 4 ∧ 31%27 ≠ 13 ∧
    ones3 4 = 40 ∧ (∀ n : Nat, n < 81 → (n%27 = 13 ↔ n = 13 ∨ n = 40 ∨ n = 67)) := by
  refine ⟨by decide, by decide, by decide, by decide, ?_⟩
  intro n hn
  omega

-- 1296 · Take inverse roots and distinguish cubing the single difference.
theorem try1296 : (4 : Int)*41%163 = 1 ∧ (41 : Int)^3%163 = 135 ∧
    (64 : Int)*135%163 = 1 ∧ triple163 41 = 29 ∧
    ((1 : Int)-41)^3%163 = 59 := by decide

-- 1299 · A second extension with a different slope after the cutoff.
theorem try1299 (N : Nat) :
    ∃ b : Nat → Nat, (∀ n, n ≤ N → b n = n+2) ∧
    b (N+1) = (N+1)+2+2 ∧ (∀ n, N ≤ n → b n + 2*N = 3*n + 2) := by
  refine ⟨fun n => n+2+2*(n-N), ?_, ?_, ?_⟩
  · intro n hn
    dsimp only
    omega
  · dsimp only
    omega
  · intro n hn
    dsimp only
    omega

end ReciprocityPractice
