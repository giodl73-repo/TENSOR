/- TENSOR · What traces determine
   A companion to thirty labs in Volume XII.
   Run with Lean 4.34.1. No downloads or mathlib imports are required.
   Each finite check is scoped to its stated model. -/
namespace TraceRecovery

-- 1103 · One step on a signed pair
abbrev Vector := Int × Int

def shear (v : Vector) : Vector := (v.1 + v.2, v.2)

theorem signed_input : shear (2, -3) = (-1, -3) := by decide

-- 1106 · A statement for every exponent
def steps (f : Vector → Vector) : Nat → Vector → Vector
  | 0, v => v
  | n + 1, v => f (steps f n v)

theorem power_formula (n : Nat) (v : Vector) :
    steps shear n v = (v.1 + (n : Int) * v.2, v.2) := by
  induction n with
  | zero => simp [steps]
  | succ n ih =>
    rw [steps, ih]
    simp [shear, Int.add_mul, Int.add_assoc]

-- 1109 · A single witness against equality of functions
theorem moved : shear (0, 1) ≠ id (0, 1) := by decide

theorem disagree : shear ≠ id := by
  intro h
  exact moved (congrFun h (0, 1))

-- 1113 · Assemble the laws of an integer action
structure IntegerAction (X : Type) where
  run : Int → X → X
  zero : ∀ v, run 0 v = v
  add : ∀ a b v, run (a + b) v = run a (run b v)

def move (a : Int) (v : Vector) : Vector := (v.1 + a * v.2, v.2)

theorem move_add (a b : Int) (v : Vector) :
    move (a + b) v = move a (move b v) := by
  simp [move, Int.add_mul, Int.add_comm, Int.add_left_comm]

def shearAction : IntegerAction Vector where
  run := move
  zero := by
    intro v
    simp [move]
  add := move_add

-- 1116 · A quotient coordinate with a trivial action
def height (v : Vector) : Int := v.2

theorem preserves_height (a : Int) (v : Vector) :
    height (shearAction.run a v) = height v := by rfl

theorem lifts_exist (y : Int) : ∃ v, height v = y := by
  exact ⟨(0, y), rfl⟩

-- 1119 · A lift that respects the shear cannot exist
theorem no_section (s : Int → Vector) (rightInverse : ∀ y, height (s y) = y) :
    ¬ (∀ y, shear (s y) = s y) := by
  intro fixed
  have first := congrArg Prod.fst (fixed 1)
  change (s 1).1 + (s 1).2 = (s 1).1 at first
  have second : (s 1).2 = 1 := rightInverse 1
  omega

-- 1123 · Translation has a two-sided inverse
theorem undo_left {G : Type} (mul : G → G → G) (e a b : G)
    (assoc : ∀ x y z, mul (mul x y) z = mul x (mul y z))
    (unit : ∀ x, mul e x = x)
    (ba : mul b a = e) (ab : mul a b = e) :
    (∀ x, mul b (mul a x) = x) ∧ (∀ x, mul a (mul b x) = x) := by
  constructor
  · intro x
    rw [← assoc, ba, unit]
  · intro x
    rw [← assoc, ab, unit]

-- 1126 · Reindex a sum when the translation permutes the list
theorem sum_perm {G : Type} {us vs : List G} (f : G → Int)
    (p : us.Perm vs) : (us.map f).sum = (vs.map f).sum := by
  induction p with
  | nil => rfl
  | cons x _ ih => simp only [List.map_cons, List.sum_cons, ih]
  | swap x y zs => simp only [List.map_cons, List.sum_cons, Int.add_left_comm]
  | trans _ _ ih jk => exact ih.trans jk

theorem left_reindex {G : Type} (g : G → G) (f : G → Int)
    (xs : List G) (p : (xs.map g).Perm xs) :
    (xs.map (fun x => f (g x))).sum = (xs.map f).sum := by
  have h := sum_perm f p
  rw [List.map_map] at h
  exact h

-- 1129 · The normalization used on a fixed subspace
theorem normalize_on {V : Type} (W : V → Prop) (raw scale timesOrder : V → V)
    (count : ∀ w, W w → raw w = timesOrder w)
    (undo : ∀ w, scale (timesOrder w) = w) (w : V) (hw : W w) :
    scale (raw w) = w := by
  rw [count w hw, undo]

theorem cannot_undo_zero (s : Bool → Bool) : ¬ (∀ x : Bool, s false = x) := by
  intro h
  have clash := (h false).symm.trans (h true)
  cases clash

-- 1133 · Stability of the kernel for one group element
theorem kernel_step {X Y : Type} (T : X → Y) (A : X → X) (B : Y → Y)
    (zeroY : Y) (commutes : ∀ x, T (A x) = B (T x))
    (fixes : B zeroY = zeroY) (v : X) (k : T v = zeroY) :
    T (A v) = zeroY := by
  rw [commutes, k, fixes]

-- 1136 · The input reverses the order
def carry {X Y : Type} (out : Y → Y) (back : X → X) (T : X → Y) : X → Y :=
  fun v => out (T (back v))

theorem carry_twice {X Y : Type} (a b : Y → Y) (i j : X → X) (T : X → Y) :
    carry a i (carry b j T) = carry (a ∘ b) (j ∘ i) T := by
  rfl

def flip01 (k : Fin 3) : Fin 3 := if k = 0 then 1 else if k = 1 then 0 else k

def flip12 (k : Fin 3) : Fin 3 := if k = 1 then 2 else if k = 2 then 1 else k

theorem order_matters :
    (flip12 ∘ flip01) 0 ≠ (flip01 ∘ flip12) 0 := by decide

-- 1139 · Weights of three conjugacy classes
structure ClassRow where
  one : Int
  swap : Int
  cycle : Int

def numerator (u v : ClassRow) : Int :=
  u.one * v.one + 3 * u.swap * v.swap + 2 * u.cycle * v.cycle

def plane : ClassRow := ⟨2, 0, -1⟩

theorem plane_norm : numerator plane plane = 6 := by decide

theorem plane_count : numerator plane ⟨5, 1, -1⟩ = 6 * 2 := by decide

-- 1143 · Evaluate a symmetry word on vertices and on moves
inductive Tip where | a | b | c
inductive Move where | e | r | rr | s | rs | rrs

def word {X : Type} (R S : X → X) : Move → X → X
  | .e => id
  | .r => R
  | .rr => R ∘ R
  | .s => S
  | .rs => R ∘ S
  | .rrs => R ∘ R ∘ S

def turn : Tip → Tip
  | .a => .b | .b => .c | .c => .a

def mirror : Tip → Tip
  | .a => .a | .b => .c | .c => .b

def act := word turn mirror

def leftR : Move → Move
  | .e => .r | .r => .rr | .rr => .e
  | .s => .rs | .rs => .rrs | .rrs => .s

def leftS : Move → Move
  | .e => .s | .r => .rrs | .rr => .rs
  | .s => .e | .rs => .rr | .rrs => .r

def compose := word leftR leftS

theorem act_identity (x : Tip) : act .e x = x := by rfl

theorem act_product (g h : Move) (x : Tip) :
    act (compose g h) x = act g (act h x) := by
  cases g <;> cases h <;> cases x <;> rfl

-- 1146 · Equal class functions, equal pairings
def weighted {K : Type} (classes : List K) (size probe value : K → Int) : Int :=
  (classes.map (fun k => size k * probe k * value k)).sum

theorem pair_equal {K : Type} (classes : List K) (size probe f g : K → Int)
    (agree : ∀ k, f k = g k) :
    weighted classes size probe f = weighted classes size probe g := by
  have same : f = g := funext agree
  rw [same]

-- 1149 · Two identifications with one model give an isomorphism
structure IsoOps {X Y L : Type} (a : L → X → X) (b : L → Y → Y) where
  toMap : X → Y
  undo : Y → X
  left : ∀ x, undo (toMap x) = x
  right : ∀ y, toMap (undo y) = y
  respect : ∀ l x, toMap (a l x) = b l (toMap x)

def matchCopies {I X Y L : Type} {a : L → X → X} {b : L → Y → Y}
    (D : (I → Nat) → Type) (op : ∀ m, L → D m → D m)
    (m n : I → Nat) (same : ∀ i, m i = n i)
    (u : IsoOps a (op m)) (v : IsoOps b (op n)) : IsoOps a b := by
  have e : m = n := funext same
  subst n
  exact {
    toMap := fun x => v.undo (u.toMap x)
    undo := fun y => u.undo (v.toMap y)
    left := by intro x; rw [v.right, u.left]
    right := by intro y; rw [u.right, v.left]
    respect := by
      intro l x
      rw [u.respect]
      have t := v.respect l (v.undo (u.toMap x))
      rw [v.right] at t
      rw [← t, v.left]
  }

theorem isomorphic_of_counts {I X Y L : Type} {a : L → X → X} {b : L → Y → Y}
    (D : (I → Nat) → Type) (op : ∀ m, L → D m → D m)
    (m n : I → Nat) (same : ∀ i, m i = n i)
    (u : IsoOps a (op m)) (v : IsoOps b (op n)) : Nonempty (IsoOps a b) :=
  ⟨matchCopies D op m n same u v⟩

-- 1153 · A parity obstruction for a rational root
theorem triple_mod_two (a b c : Int) :
    (a*b*c) % 2 = (((a%2)*(b%2))%2 * (c%2)) % 2 := by
  rw [Int.mul_emod (a*b), Int.mul_emod a b]

theorem no_reduced_root (a b : Int) (reduced : a%2 ≠ 0 ∨ b%2 ≠ 0) :
    a*a*a ≠ a*b*b + b*b*b := by
  intro h
  have eq : (a*a*a)%2 = (a*b*b + b*b*b)%2 := congrArg (fun z => z%2) h
  rw [Int.add_emod, triple_mod_two, triple_mod_two, triple_mod_two] at eq
  have ha : a%2 = 0 ∨ a%2 = 1 := by omega
  have hb : b%2 = 0 ∨ b%2 = 1 := by omega
  rcases ha with ha | ha <;> rcases hb with hb | hb
  · exact reduced.elim (fun h => h ha) (fun h => h hb)
  all_goals rw [ha, hb] at eq; revert eq; decide

-- 1156 · Two images identify a move, and signs multiply
def signMove : Move → Int
  | .e | .r | .rr => 1
  | .s | .rs | .rrs => -1

theorem moves_apart (g h : Move) :
    act g .a = act h .a → act g .b = act h .b → g = h := by
  cases g <;> cases h <;> simp [act, word, turn, mirror]

theorem sign_product (g h : Move) :
    signMove (compose g h) = signMove g * signMove h := by
  cases g <;> cases h <;> decide

-- 1159 · Recover the trace from the vertex count
def sameTip : Tip → Tip → Int
  | .a, .a | .b, .b | .c, .c => 1
  | _, _ => 0

def letterCount (g : Move) : Int :=
  sameTip (act g .a) .a + sameTip (act g .b) .b + sameTip (act g .c) .c

def onPlane := word (fun v : Vector => (-v.1-v.2, v.1))
                    (fun v : Vector => (v.1, -v.1-v.2))

def planeTrace (g : Move) : Int :=
  (onPlane g (1, 0)).1 + (onPlane g (0, 1)).2

theorem fixed_formula (g : Move) : planeTrace g = letterCount g - 1 := by
  cases g <;> decide

-- 1163 · Squaring in the four-element field
abbrev Four := Bool × Bool

def plus4 (x y : Four) : Four := (xor x.1 y.1, xor x.2 y.2)

def times4 (x y : Four) : Four :=
  (xor (x.1 && y.1) (x.2 && y.2),
   xor (xor (x.1 && y.2) (x.2 && y.1)) (x.2 && y.2))

def sq4 (x : Four) := times4 x x

theorem square_laws (x y : Four) :
    sq4 (plus4 x y) = plus4 (sq4 x) (sq4 y) ∧
    sq4 (times4 x y) = times4 (sq4 x) (sq4 y) := by
  obtain ⟨a,b⟩ := x
  obtain ⟨c,d⟩ := y
  cases a <;> cases b <;> cases c <;> cases d <;> decide

theorem square_orbits (x : Four) :
    sq4 (sq4 x) = x ∧ (sq4 x = x ↔ x.2 = false) := by
  obtain ⟨a,b⟩ := x
  cases a <;> cases b <;> decide

-- 1166 · Renaming preserves the fixed-point count
def indicator {X : Type} [DecidableEq X] (f : X → X) (x : X) : Int :=
  if f x = x then 1 else 0

theorem count_after_rename {X : Type} [DecidableEq X]
    (xs : List X) (h f g : X → X)
    (inj : ∀ x y, h x = h y → x = y)
    (perm : (xs.map h).Perm xs) (square : ∀ x, g (h x) = h (f x)) :
    (xs.map (indicator g)).sum = (xs.map (indicator f)).sum := by
  have same : (fun x => indicator g (h x)) = indicator f := by
    funext x
    have test : g (h x) = h x ↔ f x = x := by
      rw [square]
      exact ⟨inj _ _, congrArg h⟩
    simp only [indicator, test]
  rw [← left_reindex h (indicator g) xs perm, same]

-- 1169 · Compare coefficients of det(I − tA)
def localCoeffs (g : Move) : Int × Int × Int :=
  let u := onPlane g (1, 0)
  let v := onPlane g (0, 1)
  (1, -(u.1 + v.2), u.1 * v.2 - u.2 * v.1)

def byCycles : Move → Int × Int × Int
  | .e => (1, -2, 1)
  | .r | .rr => (1, 1, 1)
  | .s | .rs | .rrs => (1, 0, -1)

theorem cycle_coefficients (g : Move) : localCoeffs g = byCycles g := by
  cases g <;> decide

theorem top_sign (g : Move) : (localCoeffs g).2.2 = signMove g := by
  cases g <;> decide

-- 1173 · A table gives a class function on six moves
def readClass (v : ClassRow) : Move → Int
  | .e => v.one
  | .r | .rr => v.cycle
  | .s | .rs | .rrs => v.swap

def inverseMove : Move → Move
  | .r => .rr
  | .rr => .r
  | g => g

theorem inverse_move_check (g : Move) :
    compose g (inverseMove g) = Move.e ∧ compose (inverseMove g) g = Move.e := by
  cases g <;> constructor <;> rfl

theorem class_invariant (v : ClassRow) (g h : Move) :
    readClass v (compose (compose h g) (inverseMove h)) = readClass v g := by
  cases g <;> cases h <;> rfl

-- 1176 · A representative of every class outside the exclusions
theorem class_recovery {K P A : Type} (tag : P → K) (good : P → Prop)
    (f g : K → A) (cover : ∀ k, ∃ p, good p ∧ tag p = k)
    (agree : ∀ p, good p → f (tag p) = g (tag p)) :
    ∀ k, f k = g k := by
  intro k
  obtain ⟨p, ok, here⟩ := cover k
  rw [← here]
  exact agree p ok

-- 1179 · A genuine pair of characters separated by the missing class
def twoLines : ClassRow := ⟨2, 0, 2⟩

def seen : List Move := [.e, .s, .rs, .rrs]

theorem sample_equal :
    seen.map (readClass twoLines) = seen.map (readClass plane) := by
  rfl

theorem missing_turn :
    readClass twoLines .r ≠ readClass plane .r := by decide

theorem missed_by_sample : readClass twoLines ≠ readClass plane := by
  intro equality
  exact missing_turn (congrFun equality .r)

-- 1183 · A nonidentity involution after reduction
def binaryLift (v : Bool × Bool) := (xor v.1 v.2, v.2)

theorem binary_square (v : Bool × Bool) : binaryLift (binaryLift v) = v := by
  obtain ⟨x,y⟩ := v
  cases x <;> cases y <;> rfl

theorem binary_fixed (v : Bool × Bool) :
    binaryLift v = v ↔ v.2 = false := by
  obtain ⟨x,y⟩ := v
  cases x <;> cases y <;> decide

theorem binary_nontrivial : binaryLift (false, true) ≠ (false, true) := by decide

-- 1186 · A trace in the prime field records a remainder
def trivialTrace (p rank : Nat) := rank % p

theorem extra_batch (p rank : Nat) :
    trivialTrace p (rank+p) = trivialTrace p rank := by
  exact Nat.add_mod_right rank p

theorem distinct_dimensions :
    2 ≠ (4 : Nat) ∧ trivialTrace 2 2 = trivialTrace 2 4 := by decide

-- 1189 · One scalar block and one two-by-two block
def detThree (a b c d e f g h i : Int) : Int :=
  a * (e*i - f*h) - b * (d*i - f*g) + c * (d*h - e*g)

theorem upper_blocks (x a b c e f h i : Int) :
    detThree (x-a) (-b) (-c) 0 (x-e) (-f) 0 (-h) (x-i) =
    (x-a) * ((x-e)*(x-i) - f*h) := by
  simp [detThree, Int.neg_mul_neg]

-- 1193 · The diagonal of an adapted block matrix
def diagSum {I : Type} (xs : List I) (A : I → I → Int) :=
  (xs.map (fun i => A i i)).sum

def block {I J : Type} (A : I → I → Int) (B : I → J → Int)
    (D : J → J → Int) : Sum I J → Sum I J → Int
  | .inl i, .inl j => A i j
  | .inl i, .inr j => B i j
  | .inr _, .inl _ => 0
  | .inr i, .inr j => D i j

theorem trace_layers {I J : Type} (xs : List I) (ys : List J)
    (A : I → I → Int) (B : I → J → Int) (D : J → J → Int) :
    diagSum (xs.map Sum.inl ++ ys.map Sum.inr) (block A B D) =
    diagSum xs A + diagSum ys D := by
  simp [diagSum, List.map_map, Function.comp_def, block]

-- 1196 · Compose class coverage and the multiplicity calculation
theorem count_from_cover {P K : Type} (tag : P → K) (good : P → Prop)
    (f g : K → Int) (cover : ∀ k, ∃ p, good p ∧ tag p = k)
    (agree : ∀ p, good p → f (tag p) = g (tag p))
    (classes : List K) (size probe : K → Int) (m n : Int)
    (left : weighted classes size probe f = 6*m)
    (right : weighted classes size probe g = 6*n) : m = n := by
  have same := class_recovery tag good f g cover agree
  have sums := pair_equal classes size probe f g same
  rw [left, right] at sums
  omega

-- 1199 · A true implication and a failed converse
def productTrace (A B : Vector → Vector) : Int :=
  (A (B (1, 0))).1 + (A (B (0, 1))).2

def lin (a b c d : Int) (v : Vector) : Vector :=
  (a*v.1+b*v.2, c*v.1+d*v.2)

theorem cyclic_two (a b c d e f g h : Int) :
    productTrace (lin a b c d) (lin e f g h) =
    productTrace (lin e f g h) (lin a b c d) := by
  simp [productTrace, lin, Int.mul_comm]
  ac_rfl

def stationary (_ : Nat) : Vector → Vector := id
def sliding (n : Nat) : Vector → Vector := steps shear n

theorem every_trace (n : Nat) :
    productTrace id (sliding n) = productTrace id (stationary n) := by
  simp [productTrace, sliding, stationary, power_formula]

theorem no_identification : ¬ Nonempty (IsoOps stationary sliding) := by
  rintro ⟨F⟩
  have h := F.respect 1 (F.undo (0, 1))
  change F.toMap (F.undo (0, 1)) = shear (F.toMap (F.undo (0, 1))) at h
  rw [F.right] at h
  exact moved h.symm

end TraceRecovery
