/- TENSOR · Local fields and reciprocity
   A companion to thirty labs in Volume XIII.
   Run with Lean 4.34.1. No downloads or mathlib imports are required.
   Each finite check is scoped to its stated model. -/
namespace LocalReciprocity

-- 1203 · Reverse the order on finite depths before exponentiating.
theorem depth_to_distance (u v w : Int) (bound : min u v ≤ w) :
    -w ≤ max (-u) (-v) := by
  omega

-- 1206 · A compatible pair of reductions implies the endpoint test.
theorem drop_middle (a b c : Int)
    (low : b % 5 = a % 5) (high : c % 25 = b % 25) :
    c % 5 = a % 5 := by
  omega

theorem middle_matters : (57 : Int) % 5 = 2 ∧
    (12 : Int) % 5 = 2 ∧ (57 : Int) % 25 ≠ 12 := by decide

-- 1209 · Check both the branch and the new congruence for X² + 1.
abbrev liftOK (m M a b : Nat) : Prop :=
  b % m = a % m ∧ (b*b + 1) % M = 0

theorem lift57 : liftOK 25 125 7 57 := by decide

theorem reject_other :
    ¬ liftOK 25 125 7 68 ∧ ¬ liftOK 25 125 7 32 := by decide

-- 1213 · Work with all integer representatives of the constant terms.
theorem product_at_three (u v : Int) :
    (3*u)*(3*v) = 9*(u*v) := by
  rw [Int.mul_assoc 3 u (3*v), Int.mul_left_comm u 3 v, ← Int.mul_assoc 3 3 (u*v)]
  rfl

theorem depth_one_impossible (u v : Int) :
    (3*u)*(3*v) ≠ -3 := by
  rw [product_at_three]
  omega

-- 1216 · Count pairs in either basis, then distinguish the squares.
def label (a b : Nat) := a + 3*b

theorem pair_roundtrip (a b : Nat) (ha : a < 3) (hb : b < 3) :
    label a b < 9 ∧ label a b % 3 = a ∧ label a b / 3 = b := by
  unfold label
  omega

theorem card_roundtrip (k : Nat) (hk : k < 9) :
    k % 3 < 3 ∧ k / 3 < 3 ∧ label (k % 3) (k / 3) = k := by
  unfold label
  omega

theorem generator_squares : (-1 : Int) % 3 = 2 ∧ (3 : Int) % 3 = 0 := by decide

-- 1219 · Determinants of the two final multiplication matrices.
def qNorm (d a b : Int) : Int := a*a - d*b*b

def byI (r : Int) := qNorm (-1) (r*r - 4) (2*r)
def byPi (r : Int) := qNorm 3 (r*r + 4) (2*r)

theorem norm_routes : byI 1 = 13 ∧ byPi 1 = 13 := by decide

-- 1223 · The relation ω² = ω + c closes the lattice of pairs.
def orderMul (c a b r s : Int) : Int × Int :=
  (a*r + c*b*s, a*s + b*r + b*s)

theorem doubled_check (a b r s : Int) :
    let z := orderMul 1 a b r s
    2*(2*z.1 + z.2) = (2*a+b)*(2*r+s) + 5*b*s ∧
    2*z.2 = (2*a+b)*s + b*(2*r+s) := by
  simp only [orderMul]
  constructor <;> grind

theorem omega_square : orderMul 1 0 1 0 1 = (1, 1) := by decide

-- 1226 · Products in the basis 1, ω and a certificate for 11.
theorem mixed_products :
    orderMul 1 (-4) 1 (-8) 1 = (33, -11) ∧
    orderMul 1 11 0 (-8) 1 = (-88, 11) ∧
    orderMul 1 (-4) 1 11 0 = (-44, 11) := by decide

theorem recover_eleven :
    ((3*((-44)-(-88))-121, 3*(11-11)) : Int × Int) = (11, 0) := by decide

-- 1229 · Expand the entries of CᵀGC for G with rows (x,y), (y,z).
def gramEntry (x y z a b c d : Int) :=
  a*(x*c+y*d) + b*(y*c+z*d)

theorem index_square (x y z a b c d : Int) :
    gramEntry x y z a b a b * gramEntry x y z c d c d -
    gramEntry x y z a b c d * gramEntry x y z c d a b =
    (a*d-b*c)*(a*d-b*c)*(x*z-y*y) := by
  unfold gramEntry
  grind

-- 1233 · The residue action of a conjugate of a kernel element.
theorem invisible_conjugate {X : Type} (g back h : X → X)
    (undo : ∀ x, g (back x) = x) (fixed : ∀ y, h y = y) (x : X) :
    g (h (back x)) = x := by
  rw [fixed (back x), undo x]

-- 1236 · The proposed middle group in the units modulo eight.
abbrev survives (a : Nat) := a = 1 ∨ a = 5

theorem filter_product (a b : Nat) (ha : survives a) (hb : survives b) :
    survives ((a*b)%8) := by
  rcases ha with rfl | rfl <;> rcases hb with rfl | rfl <;> decide

theorem filter_identity_inverse :
    survives 1 ∧ (1*1)%8 = 1 ∧ (5*5)%8 = 1 := by decide

-- 1239 · A run of equal lower groups.
def stretch (m : Nat) : Nat → Nat
  | 0 => 0
  | n+1 => stretch m n + (m-1)

theorem stretch_count (m n : Nat) : stretch m n = n*(m-1) := by
  induction n with
  | zero => simp [stretch]
  | succ n ih => rw [stretch, ih, Nat.succ_mul]

theorem four_layers : stretch 4 2 + stretch 2 2 + stretch 1 5 = 8 := by decide

-- 1243 · The field step is isolated in onlyZero.
theorem reflection_axis {X : Type} (neg : X → X) (z : X)
    (atZero : neg z = z) (onlyZero : ∀ y, neg y = y → y = z) (x y : X) :
    (x, neg y) = (x, y) ↔ y = z := by
  constructor
  · intro h
    exact onlyZero y (congrArg Prod.snd h)
  · intro h
    rw [h, atZero]

theorem five_axis (y : Int) (h : (-y)%5 = y%5) : y%5 = 0 := by omega

theorem two_fails : (-1 : Int)%2 = 1%2 := by decide

-- 1246 · Clear one denominator for the entire lower filtration.
def charge : List (Nat × Nat) → Nat
  | [] => 0
  | (g,c) :: tail => g*c + charge tail

theorem full_charge : charge [(4,2),(4,2),(2,1),(2,1)] = 4*5 := by decide

theorem missed_half : charge [(4,2),(4,2),(2,1)] % 4 = 2 := by decide

-- 1249 · Compute coordinates in the chosen product basis.
theorem both_negative (x y : Int) : (-x)*(-y) = x*y := by
  grind

theorem sign_fixed (x : Int) (h : -x = x) : x = 0 := by omega

theorem one_negative : (-(1 : Int))*1 ≠ 1*1 := by decide

-- 1253 · The coefficient at the first visible level of a product.
theorem unit_expand (t a b : Int) :
    (1+t*a)*(1+t*b) - 1 = t*(a+b+t*a*b) := by grind

theorem visible_digit (a b : Int) :
    (a+b+3*a*b)%3 = (a+b)%3 := by
  rw [Int.mul_assoc]
  omega

-- 1256 · The quadratic part disappears at the next precision.
theorem norm_expand (t a b : Int) :
    (1+t*a)^2 + (t*b)^2 = 1 + 2*t*a + t^2*(a^2+b^2) := by
  grind

theorem norm_digit (a b : Int) :
    ((1+9*a)^2+(9*b)^2)%27 = (1+2*9*a)%27 := by
  rw [norm_expand]
  change (1+2*9*a+81*(a^2+b^2))%27 = _
  omega

theorem corrected_norm : (98 : Int)*(19^2+9^2)%27 = 8 ∧
    (98 : Int)*(19^2+9^2)%81 ≠ 8 := by decide

-- 1259 · The local norm identity is supplied as a hypothesis.
theorem even_norm (r t k : Int) (fromNorm : t = 2*r) :
    t ≠ 2*k+1 := by omega

theorem no_minus_five (r : Int) : (-5 : Int) ≠ 2*r := by omega

-- 1263 · Descend a label and prove uniqueness on representatives.
def liftLabel {A B : Type} (R : A → A → Prop) (f : A → B)
    (same : ∀ a b, R a b → f a = f b) : Quot R → B :=
  Quot.lift f same

theorem on_input {A B : Type} (R : A → A → Prop) (f : A → B)
    (same : ∀ a b, R a b → f a = f b) (a : A) :
    liftLabel R f same (Quot.mk R a) = f a := rfl

theorem unique_label {A B : Type} (R : A → A → Prop) (f : A → B)
    (same : ∀ a b, R a b → f a = f b) (g : Quot R → B)
    (values : ∀ a, g (Quot.mk R a) = f a) : g = liftLabel R f same := by
  funext q
  exact Quot.inductionOn q values

-- 1266 · Negation of a cyclic exponent respects the relation and the law.
theorem inverse_coset (j k m t : Int) (pair : j - k = m*t) :
    -j - (-k) = m*(-t) := by
  rw [Int.mul_neg, ← pair]
  omega

theorem inverse_law (j k : Int) :
    -(j+k) = (-j)+(-k) ∧ -(-j) = j := by omega

theorem bad_row : ((4 : Int)+4)%5 ≠ 2 := by decide

-- 1269 · Trivial on the second layer, with a witness on the first.
def inKernel9 (n : Int) := n%9 = 1 ∨ n%9 = 8

theorem second_layer (n : Int) (close : n%9 = 1) : inKernel9 n :=
  Or.inl close

theorem first_witness : (4 : Int)%3 = 1 ∧ ¬inKernel9 4 := by
  unfold inKernel9
  decide

-- 1273 · Cut down the small representative using an integer budget.
theorem cutoff (m k b : Nat) (small : 9*(m*m) ≤ b)
    (strict : b < 9*(k*k)) : m < k := by
  apply Nat.lt_of_not_ge
  intro hkm
  have sq := Nat.mul_le_mul hkm hkm
  exact (Nat.not_le_of_lt strict) (Nat.le_trans (Nat.mul_le_mul_left 9 sq) small)

theorem below_three (m : Nat) (small : 9*(m*m) ≤ 80) : m < 3 :=
  cutoff m 3 80 small (by decide)

theorem budget_edge : 9*(3*3) ≤ 81 := by decide

-- 1276 · Push all three subgroup conditions along a map.
def represented {A G : Type} (f : A → G) (good : A → Prop) (x : G) :=
  ∃ a, good a ∧ f a = x

theorem image_closed {A G : Type} (f : A → G) (good : A → Prop)
    (e : A) (mul : A → A → A) (inv : A → A)
    (one : G) (prod : G → G → G) (rev : G → G)
    (idLaw : f e = one) (prodLaw : ∀ a b, f (mul a b) = prod (f a) (f b))
    (invLaw : ∀ a, f (inv a) = rev (f a)) (idOk : good e)
    (mulOk : ∀ a b, good a → good b → good (mul a b))
    (invOk : ∀ a, good a → good (inv a)) :
    represented f good one ∧
    (∀ x y, represented f good x → represented f good y →
      represented f good (prod x y)) ∧
    (∀ x, represented f good x → represented f good (rev x)) := by
  refine ⟨⟨e, idOk, idLaw⟩, ?_, ?_⟩
  · rintro _ _ ⟨a, ha, rfl⟩ ⟨b, hb, rfl⟩
    exact ⟨mul a b, mulOk a b ha hb, prodLaw a b⟩
  · rintro _ ⟨a, ha, rfl⟩
    exact ⟨inv a, invOk a ha, invLaw a⟩

-- 1279 · An explicit positive table on units and its smaller modulus.
def positive28 (u : Int) :=
  u%28 = 1 ∨ u%28 = 9 ∨ u%28 = 11 ∨ u%28 = 15 ∨ u%28 = 23 ∨ u%28 = 25

def unit28 (u : Int) := u%2 = 1 ∧ u%7 ≠ 0

theorem compress28 (u : Int) (hu : unit28 u) :
    positive28 u ↔ u%7 = 1 ∨ u%7 = 2 ∨ u%7 = 4 := by
  unfold unit28 at hu
  unfold positive28
  omega

theorem fibers28 (u v : Int) (hu : unit28 u) (hv : unit28 v)
    (same : u%7 = v%7) : positive28 u ↔ positive28 v := by
  rw [compress28 u hu, compress28 v hv, same]

-- 1283 · Read a list of prime powers using the valuation laws.
abbrev Instructions := List (Nat × Int)

def labelTotal (q : Nat) : Instructions → Int
  | [] => 0
  | (p,n) :: xs => (if p = q then n else 0) + labelTotal q xs

def realize {I : Type} (one : I) (mul : I → I → I)
    (power : Nat → Int → I) : Instructions → I
  | [] => one
  | (p,n) :: xs => mul (power p n) (realize one mul power xs)

theorem ideal_total {I : Type} (one : I) (mul : I → I → I)
    (power : Nat → Int → I) (q : Nat) (v : I → Int)
    (start : v one = 0) (prod : ∀ a b, v (mul a b) = v a + v b)
    (single : ∀ p n, v (power p n) = if p = q then n else 0)
    (xs : Instructions) : v (realize one mul power xs) = labelTotal q xs := by
  induction xs with
  | nil => exact start
  | cons item xs ih =>
    obtain ⟨p,n⟩ := item
    rw [realize, prod, single, ih, labelTotal]

theorem outside_labels (q : Nat) (xs : Instructions)
    (h : q ∉ xs.map Prod.fst) : labelTotal q xs = 0 := by
  induction xs with
  | nil => rfl
  | cons item xs ih =>
    obtain ⟨p,n⟩ := item
    have zero : p ≠ q := by
      intro eq
      exact h (by simp [eq])
    have tail : q ∉ xs.map Prod.fst := fun he => h (List.mem_cons_of_mem _ he)
    simp [labelTotal, zero, ih tail]

-- 1286 · An envelope for the support, given a good-place rule.
theorem inspect_places {A B : Type} (r s : List A) (f : A → B) (one : B)
    (good : ∀ v, v ∉ r → v ∉ s → f v = one)
    (v : A) (acts : f v ≠ one) : v ∈ r ++ s := by
  apply List.mem_append.mpr
  by_cases hv : v ∈ r
  · exact Or.inl hv
  · exact Or.inr (Classical.byContradiction (fun hs => acts (good v hv hs)))

-- 1289 · Signs on units modulo seven and their valuation powers.
def sign7 (n : Int) : Int :=
  if n%7 = 1 ∨ n%7 = 2 ∨ n%7 = 4 then 1 else -1

def signPower (s v : Int) : Int := if v%2 = 0 then 1 else s

theorem principal98 :
    (9 : Int)*4%7 = 1 ∧ (-2 : Int)*4%7 = 6 ∧
    sign7 (-2) = sign7 (-2*4) ∧
    signPower (sign7 2) 1 * signPower (sign7 3) (-2) *
      sign7 (-2*4) * (-1) = 1 := by decide

theorem denominator_matters :
    (3 : Int)*5%7 = 1 ∧ signPower (sign7 3) (-1)*sign7 5 = 1 ∧
    signPower (sign7 3) (-1)*sign7 1 = -1 := by decide

-- 1293 · Partial ternary sums give compatible exponents.
def ones3 : Nat → Nat
  | 0 => 0
  | n+1 => ones3 n + 3^n

theorem compatible_ones (n : Nat) :
    3^n ∣ ones3 (n+1) - ones3 n := by
  exact ⟨1, by simp [ones3]⟩

theorem twice_ones (n : Nat) : 2*ones3 n + 1 = 3^n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [ones3, Nat.pow_succ]
    omega

-- 1296 · Evaluate three conjugate products in the residue model.
def triple163 (t : Int) :=
  (1-t)*(1-104*t)*(1-104^2*t)%163

theorem root_order :
    (4 : Int)^81%163 = 1 ∧ (4 : Int)^27%163 = 104 ∧
    (4 : Int)^3%163 = 64 ∧ (64 : Int)^3%163 = 40 ∧
    (40 : Int)^3%163 = 104 := by decide

theorem norm_steps :
    triple163 4 = (1-64)%163 ∧ triple163 64 = (1-40)%163 ∧
    triple163 40 = (1-104)%163 := by decide

-- 1299 · Choose the cutoff before choosing the two sequences.
theorem different_futures (N : Nat) :
    ∃ a b : Nat → Nat, (∀ n, n ≤ N → a n = b n) ∧
    b (N+1) = a (N+1) + 1 ∧ (∀ n, a n = n + 2) ∧
    (∀ n, N ≤ n → b n + N = 2*n + 2) := by
  refine ⟨fun n => n+2, fun n => n+2+(n-N), ?_, ?_, ?_, ?_⟩
  · intro n hn
    dsimp only
    omega
  · dsimp only
    omega
  · intro n
    rfl
  · intro n hn
    dsimp only
    omega

end LocalReciprocity
