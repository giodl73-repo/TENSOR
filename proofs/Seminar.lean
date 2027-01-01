/-!
TENSOR · Volume XI · Small proofs for lessons 1071–1090.
Run with Lean 4.34.1. Only Lean's default library is used.
The two-point models describe logical choices in the seminar. They do not
formalize the source repositories, their analytic claims or their verifiers.
-/
namespace TensorSeminar

-- 1071 · Convert before subtraction.
def trace (p n : Nat) : Int := (p : Int) + 1 - (n : Int)

theorem signedCount : trace 17 20 = -2 ∧ (18 : Nat) - 20 = 0 := by
  decide

-- 1072 · An identity for arbitrary integer inputs.
def second (p a : Int) : Int := a * a - 2 * p

theorem evenBlind (p a : Int) : second p (-a) = second p a := by
  unfold second
  rw [Int.neg_mul_neg]

-- 1073 · Recover the input if the known trace is negative one.
theorem recoverNegative (a b : Int) (h : -a = -b) : a = b := by
  have twice := congrArg (fun z : Int => -z) h
  simpa using twice

-- 1074 · Every pair of list positions contributes.
def products (xs ys : List Int) : List Int :=
  xs.flatMap fun x => ys.map fun y => x * y

theorem repeatedProducts :
    products [2, 2] [3, -3] = [6, -6, 6, -6] ∧
    (products [2, 2] [3, -3]).count 6 = 2 := by
  decide

-- 1075 · Exhibit the permutation without identifying it with list equality.
theorem swapBlind (a b : Int) :
    List.Perm [a, -a, b, -b] [-a, a, -b, b] := by
  exact (List.Perm.swap (-a) a [b, -b]).trans
    ((List.Perm.swap (-b) b []).cons a |>.cons (-a))

-- 1076 · An Euler denominator evaluated at a variable.
def factor (a t : Int) : Int := 1 - a*t

theorem exchangeFactors (a b t : Int) :
    factor a t * factor b t = factor b t * factor a t := by
  exact Int.mul_comm _ _

-- 1077 · Two endpoint coefficients miss a middle coefficient.
def middle (x y z : Int) : Int := x*y + x*z + y*z

theorem middleWitness :
    (1+6+6 : Int) = 2+2+9 ∧ (1*6*6 : Int) = 2*2*9 ∧
    middle 1 6 6 = 48 ∧ middle 2 2 9 = 40 := by
  decide

-- 1078 · A necessary exact check for normalized roots.
def normSq (x y : Int) : Int := x*x + y*y

theorem scaleTest : normSq 1 4 = 17 ∧ normSq (-1) (-4) = 17 ∧ normSq 1 3 ≠ 17 := by
  decide

-- 1079 · Enumerate a short Weierstrass equation plus the point at infinity.
def pointCount (p d : Nat) : Nat :=
  let field := List.range p
  1 + (field.flatMap fun x =>
    field.filter fun y => (y*y + d*d*x) % p == (x*x*x) % p).length

set_option maxRecDepth 4096 in
theorem atSeventeen : pointCount 17 1 = 16 ∧ pointCount 17 11 = 20 := by
  decide +kernel

-- 1080 · Test the observed trace against a second representation.
def cubicTrace (p : Nat) : Int :=
  ((List.range p).filter fun x => x*x*x % p == (x+1) % p).length - (1 : Int)

def observed (p d : Nat) : Int := trace p (pointCount p d) * cubicTrace p

set_option maxRecDepth 4096 in
theorem oralTest : cubicTrace 13 = -1 ∧ observed 13 1 = -6 ∧ observed 13 11 = 6 := by
  decide +kernel

-- 1081 · Models of local and common choices.
def PerPlace (accept : Bool → Bool → Prop) : Prop :=
  ∀ p, ∃ w, accept w p

def Shared (accept : Bool → Bool → Prop) : Prop :=
  ∃ w, ∀ p, accept w p

theorem sharedGivesLocal (accept) (h : Shared accept) : PerPlace accept := by
  obtain ⟨w, hw⟩ := h
  intro p
  exact ⟨w, hw p⟩

-- 1082 · A genuine counterexample to the converse.
def diagonal (w p : Bool) : Prop := w = p

theorem noCommon : PerPlace diagonal ∧ ¬ Shared diagonal := by
  constructor
  · intro p
    exact ⟨p, rfl⟩
  · intro h
    obtain ⟨w, hw⟩ := h
    have a : w = false := hw false
    have b : w = true := hw true
    exact Bool.false_ne_true (a.symm.trans b)

-- 1083 · An exceptional place can hide a failure.
def Away (skip : Bool → Prop) (test : Bool → Prop) : Prop :=
  ∀ p, ¬ skip p → test p

theorem omitOne : Away (fun p => p = true) (fun p => p = false) := by
  intro p keep
  cases p
  · rfl
  · exact False.elim (keep rfl)

-- 1084 · Shrinking the exception set strengthens the obligation.
theorem discardMore (small large test : Bool → Prop)
    (inc : ∀ p, small p → large p) (h : Away small test) : Away large test := by
  intro p out
  exact h p (fun inside => out (inc p inside))

-- 1085 · Positive pieces must have the requested total.
def shape (target : Nat) (parts : List Nat) : Bool :=
  parts.all (fun n => 0 < n) && parts.sum == target

theorem sizes : shape 4 [1, 3] = true ∧ shape 4 [0, 4] = false ∧
    shape 4 [] = false ∧ shape 0 [] = true := by
  decide

-- 1086 · Only the witness is fixed. Local auxiliary data can vary.
def TwoStages (r : Bool → Bool → Bool → Prop) : Prop :=
  ∃ w, ∀ p, ∃ x, r w p x

theorem localAuxiliary : TwoStages (fun w p x => w = true ∧ x = p) := by
  refine ⟨true, ?_⟩
  intro p
  exact ⟨p, rfl, rfl⟩

-- 1087 · A finite analogue of a signed-order condition.
-- u counts quarters of a unit on the real axis.
def orderOK (u k : Int) : Bool :=
  if u ≤ 0 then true
  else if 0 < k then u == 2
  else if k < 0 then u == 4 && k == -1
  else true

theorem orderCases : orderOK 1 1 = false ∧ orderOK 2 2 = true ∧
    orderOK 4 (-1) = true ∧ orderOK 4 (-2) = false ∧ orderOK 0 1 = true := by
  decide

-- 1088 · The name of a predicate carries no proof of its content.
def Both (p q : Prop) : Prop := p ∧ q

theorem unpack (p q : Prop) (h : Both p q) : q ∧ p := by
  exact ⟨h.2, h.1⟩

-- 1089 · A conditional proof retains its hypothesis.
theorem exportResult (p q : Prop) (rule : p → q) (cert : p) : q := by
  exact rule cert

-- 1090 · One witness, varying local evidence, a strict boundary.
def Admits (w p x : Bool) : Prop := w = true ∧ x = p

theorem twoStageDefense : TwoStages Admits ∧ ¬ (∃ w x, ∀ p, Admits w p x) := by
  constructor
  · exact localAuxiliary
  · intro h
    obtain ⟨w, x, hx⟩ := h
    have a : x = false := (hx false).2
    have b : x = true := (hx true).2
    exact Bool.false_ne_true (a.symm.trans b)

end TensorSeminar
