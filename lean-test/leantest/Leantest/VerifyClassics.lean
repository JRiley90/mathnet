-- MATHNET Dimension 3 (strong path): Lean verification of sixteen classical theorems
-- Project: leantest, Mathlib v4.36.0 (rev fc4f59e577feb1a4956671bc04ac18aaaf8cd842)
-- Each `example` below is proved by `exact` applied to the exact Mathlib
-- declaration named in the comment, so the Lean kernel must resolve and
-- type-check that declaration for the file to compile.
-- Boundary (recorded 5 Dec 2026, Gemini cross-check): this run type-checks
-- locally against the Mathlib v4.36.0 pre-built .olean cache (exit 0). It
-- does NOT recompile Mathlib proofs from source. Axiom cleanliness is
-- checked below with `#print axioms` (expected: only the standard axioms
-- propext, Classical.choice, Quot.sound).

-- Narrow imports: only the modules that declare the theorems used
-- (plus their transitive dependencies). `import Mathlib` was tried first
-- but loading the whole library's oleans on this VM was too slow
-- (>14 min, still loading); the verification below is identical in
-- strength — the kernel still checks each `example` against the exact
-- Mathlib declaration named in its comment.
import Mathlib.Data.Nat.PrimeFin
import Mathlib.Data.Nat.Prime.Defs
import Mathlib.Data.Nat.Factors
import Mathlib.Data.Int.GCD
import Mathlib.FieldTheory.Finite.Basic
import Mathlib.NumberTheory.Real.Irrational
import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Geometry.Euclidean.Angle.Unoriented.RightAngle
import Mathlib.Geometry.Euclidean.Triangle
import Mathlib.Algebra.Field.GeomSum
import Mathlib.Data.Fintype.Pigeonhole
import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Logic.Function.Basic
import Mathlib.Analysis.PSeries
import Mathlib.Analysis.MeanInequalities
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Topology.Order.IntermediateValue

open Finset

/-- 1. Infinitely many primes.
    Mathlib declaration: `Nat.infinite_setOfPred_prime`
    Source: Mathlib/Data/Nat/PrimeFin.lean, line 27 (verified 5 Dec 2026
    against rev fc4f59e; `Nat.infinite_setOf_prime` is a deprecated alias
    of it, line 30, since 2026-07-09.) -/
example : { p : ℕ | Nat.Prime p }.Infinite := Nat.infinite_setOfPred_prime

/-- 2. Irrationality of √2.
    Mathlib declaration: `irrational_sqrt_two`
    Source: Mathlib/NumberTheory/Real/Irrational.lean, line 139 (verified
    5 Dec 2026 against rev fc4f59e). -/
example : Irrational (Real.sqrt 2) := irrational_sqrt_two

/-- 3. Gauss sum, 1 + 2 + ... + n = n * (n + 1) / 2, direct form.
    Mathlib declaration: `Finset.sum_range_id`
    Source: Mathlib/Algebra/BigOperators/Intervals.lean, line 185 (verified
    5 Dec 2026 against rev fc4f59e). Applied at (n + 1) this is exactly
    ∑ i ∈ range (n+1), i = (n+1) * n / 2.
    (The doubled form `Finset.sum_range_id_mul_two`, same file line 175,
    states (∑ i ∈ range n, i) * 2 = n * (n - 1); it is NOT the /2 form.) -/
example (n : ℕ) : (∑ i ∈ Finset.range (n + 1), i) = (n + 1) * n / 2 :=
  Finset.sum_range_id (n + 1)

/-- 4a. Pythagoras, geometric iff form: for three points in a real
    Euclidean affine space, the squared distance from p₁ to p₃ equals the
    sum of the squared distances p₁–p₂ and p₃–p₂ exactly when the angle
    at p₂ is a right angle (π/2).
    Mathlib declaration:
    `EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two`
    Source: Mathlib/Geometry/Euclidean/Angle/Unoriented/RightAngle.lean,
    line 326 (verified 5 Dec 2026 against rev fc4f59e). -/
example {V P : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    [MetricSpace P] [NormedAddTorsor V P] (p₁ p₂ p₃ : P) :
    dist p₁ p₃ * dist p₁ p₃ = dist p₁ p₂ * dist p₁ p₂ + dist p₃ p₂ * dist p₃ p₂ ↔
      EuclideanGeometry.angle p₁ p₂ p₃ = Real.pi / 2 :=
  EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two p₁ p₂ p₃

/-- 4b. Pythagoras, vector inner-product form (one-way): for orthogonal
    vectors x y, ‖x + y‖² = ‖x‖² + ‖y‖².
    Mathlib declaration: `norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero`
    Source: Mathlib/Analysis/InnerProductSpace/Basic.lean, line 579
    (verified 5 Dec 2026 against rev fc4f59e; doc comment in Mathlib:
    "Pythagorean theorem, vector inner product form.")
    (Note: Mathlib states the hypothesis with the scoped notation `⟪x, y⟫`;
    that notation is scoped to Real/Complex inner-product spaces, so the
    hypothesis is written here as `inner 𝕜 x y = 0`, the same term.) -/
example {𝕜 E : Type*} [RCLike 𝕜] [SeminormedAddCommGroup E] [InnerProductSpace 𝕜 E]
    (x y : E) (h : inner 𝕜 x y = 0) :
    ‖x + y‖ * ‖x + y‖ = ‖x‖ * ‖x‖ + ‖y‖ * ‖y‖ :=
  norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero x y h

/-- 5. Fundamental theorem of arithmetic (unique prime factorisation):
    any list of primes multiplying to n is a permutation of n's own
    prime-factor list — so every whole number factors into primes in
    exactly one way, up to order.
    Mathlib declaration: `Nat.primeFactorsList_unique`
    Source: Mathlib/Data/Nat/Factors.lean, line 168 (verified
    6 Dec 2026 against rev fc4f59e; the doc comment above it reads
    "**Fundamental theorem of arithmetic**").
    (The statement is written with `List.Perm` spelled out: `~` is
    the same relation, but the explicit form leaves no notation
    to resolve.) -/
example {n : ℕ} {l : List ℕ} (h₁ : List.prod l = n)
    (h₂ : ∀ p ∈ l, Nat.Prime p) :
    List.Perm l (Nat.primeFactorsList n) :=
  Nat.primeFactorsList_unique h₁ h₂

/-- 6. Euclid's lemma (Elements VII.30): if a prime divides a product,
    it divides one of the factors — the key step in the uniqueness
    proof of the fundamental theorem of arithmetic.
    Mathlib declaration: `Nat.Prime.dvd_mul`
    Source: Mathlib/Data/Nat/Prime/Defs.lean, line 424 (verified
    6 Dec 2026 against rev fc4f59e; no doc comment directly above it —
    the theorem follows `Prime.coprime_iff_not_dvd` with a blank line).
    (The declaration is an iff; `.1` is the forward direction — the
    lemma as Euclid states it.) -/
example {p m n : ℕ} (pp : Nat.Prime p) (h : p ∣ m * n) :
    p ∣ m ∨ p ∣ n :=
  (Nat.Prime.dvd_mul pp).1 h

/-- 7. Bézout's identity: for any two integers, their greatest common
    divisor is an integer combination of them — there are integers x
    and y with a*x + b*y = gcd(a, b). The key step in the Bézout
    proof of Euclid's lemma (if p does not divide a, then gcd(p,a)=1,
    so Bézout gives xp + ya = 1, and multiplying by b shows p divides
    b); also the classical route to solving linear Diophantine
    equations.
    Mathlib declaration: `Int.gcd_eq_gcd_ab`
    Source: Mathlib/Data/Int/GCD.lean, line 172 (verified
    6 Dec 2026 against rev fc4f59e; the doc comment above it reads
    "**Bézout's lemma**"). The declaration is stated for all integers
    (∀ x y : ℤ); the Nat form is `Nat.gcd_eq_gcd_ab`, same file
    line 124. -/
example (x y : ℤ) : (Int.gcd x y : ℤ) = x * Int.gcdA x y + y * Int.gcdB x y :=
  Int.gcd_eq_gcd_ab x y

/-- 8. Fermat's little theorem: for a prime p and a nonzero a : ZMod p,
    a^(p - 1) = 1 — the residues 1..p-1 permuted by multiplication by a,
    so their product is (p-1)! on both sides and cancelling (p-1)!
    (coprime to p) leaves a^(p-1) = 1. The key step is that the
    residues are distinct mod p, which uses Euclid's lemma
    (MN-THM-000006): p ∣ a(x−y) with p ∤ a forces p ∣ (x−y).
    Mathlib declaration: `ZMod.pow_card_sub_one_eq_one`
    Source: Mathlib/FieldTheory/Finite/Basic.lean, line 579 (verified
    6 Dec 2026 against rev fc4f59e; the doc comment above it reads
    "**Fermat's Little Theorem**"). The companion `ZMod.pow_card`,
    same file line 556, is the corollary form x^p = x ("A variation
    on Fermat's little theorem") — NOT the declaration used; and
    `FiniteField.pow_card_sub_one_eq_one`, same file line 218, is the
    general finite-field version, not the ZMod statement. -/
example (p : ℕ) [Fact p.Prime] (a : ZMod p) (ha : a ≠ 0) : a ^ (p - 1) = 1 :=
  ZMod.pow_card_sub_one_eq_one ha

/- Sum of Angles of a Triangle (MN-THM-000009, Euclid I.32): the three
    interior angles of a triangle sum to a straight angle (π). The
    statement below is the Mathlib form with the non-degeneracy
    hypothesis p₂ ≠ p₁ (NOT p₂ ≠ p₃ — verified 6 Dec 2026 against
    rev fc4f59e; the binders are {p₁ p₂ : P} (p₃ : P) (h : p₂ ≠ p₁)).
    Mathlib declaration: `EuclideanGeometry.angle_add_angle_add_angle_eq_pi`
    Source: Mathlib/Geometry/Euclidean/Triangle.lean, line 315 (verified
    6 Dec 2026 against rev fc4f59e; doc comment: "The **sum of the angles
    of a triangle** (possibly degenerate, where two given vertices are
    distinct), angle-at-point."). No `Fact (finrank = 2)` is needed —
    that is only in the Orientation section of the file. -/
example {V : Type*} {P : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    [MetricSpace P] [NormedAddTorsor V P]
    (p₁ p₂ p₃ : P) (h : p₂ ≠ p₁) :
    EuclideanGeometry.angle p₁ p₂ p₃ + EuclideanGeometry.angle p₂ p₃ p₁
      + EuclideanGeometry.angle p₃ p₁ p₂ = Real.pi :=
  EuclideanGeometry.angle_add_angle_add_angle_eq_pi p₃ h

/- Sum of a Geometric Series (MN-THM-000010, Euclid IX.35): the finite
    partial sum 1 + x + x² + … + xⁿ⁻¹ equals (xⁿ − 1) / (x − 1) for
    x ≠ 1. The companion `geom_sum_mul` (Mathlib/Algebra/Ring/GeomSum.lean,
    line 233) is the multiplied-out form and a `lemma`, not a theorem —
    `geom_sum_eq` is the primary declaration because it states the
    classical closed form directly.
    Mathlib declaration: `geom_sum_eq`
    Source: Mathlib/Algebra/Field/GeomSum.lean, line 43 (verified
    6 Dec 2026 against rev fc4f59e; variables {K : Type*} [DivisionRing K]
    {x y : K}, statement `∑ i ∈ range n, x ^ i = (x ^ n - 1) / (x - 1)`
    with h : x ≠ 1). -/
example {K : Type*} [DivisionRing K] (x : K) (hx : x ≠ 1) (n : ℕ) :
    ∑ i ∈ Finset.range n, x ^ i = (x ^ n - 1) / (x - 1) :=
  geom_sum_eq hx n

/- Pigeonhole Principle, finite form (MN-THM-000011): if there are more
    pigeons than pigeonholes — a map f : α → β with Fintype.card β <
    Fintype.card α — then two distinct pigeons share a hole: ∃ x y,
    x ≠ y ∧ f x = f y.
    Mathlib declaration: `Fintype.exists_ne_map_eq_of_card_lt`
    Source: Mathlib/Data/Fintype/Pigeonhole.lean, line 47 (verified
    6 Dec 2026 against rev fc4f59e; doc comment: "The pigeonhole
    principle for finitely many pigeons and pigeonholes."). The
    declaration's variables are [Fintype α] [Fintype β] and the card
    comparison is `Fintype.card β < Fintype.card α` (holes < pigeons). -/
example {α β : Type*} [Fintype α] [Fintype β] (f : α → β)
    (h : Fintype.card β < Fintype.card α) :
    ∃ x y, x ≠ y ∧ f x = f y :=
  Fintype.exists_ne_map_eq_of_card_lt f h

/- Binomial Theorem (MN-THM-000012): (x + y) ^ n expands to the sum
    over m = 0..n of x ^ m * y ^ (n - m) * (n choose m).
    Mathlib declaration: `add_pow`
    Source: Mathlib/Data/Nat/Choose/Sum.lean, line 76 (verified
    6 Dec 2026 against rev fc4f59e; doc comment: "The **binomial
    theorem**"). The declaration is stated for [CommSemiring R] with
    the sum over `range (n + 1)` (Finset.range, via `open Finset` in
    that file) and the coefficient written `n.choose m` (Nat.choose,
    coerced into R). NOT `Commute.add_pow` (same file, line 34 — the
    commuting-elements form) and NOT `add_pow'` (line 68). -/
example {R : Type*} [CommSemiring R] (x y : R) (n : ℕ) :
    (x + y) ^ n = ∑ m ∈ Finset.range (n + 1), x ^ m * y ^ (n - m) * n.choose m :=
  add_pow x y n

/- Cantor's Theorem (MN-THM-000013): no function from a set α to its
    power set Set α is surjective — the diagonal set
    {x | x ∉ f x} is missed by every f.
    Mathlib declaration: `Function.cantor_surjective`
    Source: Mathlib/Logic/Function/Basic.lean, line 374 (verified
    6 Dec 2026 against rev fc4f59e; doc comment: "**Cantor's diagonal
    argument** implies that there are no surjective functions from α
    to Set α."). The declaration sits in `namespace Function`, so the
    full name is `Function.cantor_surjective` and its statement is
    ¬Surjective f for f : α → Set α. -/
example {α : Type*} (f : α → Set α) : ¬ Function.Surjective f :=
  Function.cantor_surjective f

/- Divergence of the Harmonic Series (MN-THM-000014): the harmonic
    series ∑ 1/n does not converge — its partial sums grow without
    bound even though the terms tend to 0.
    Mathlib declaration: `Real.not_summable_one_div_natCast`
    Source: Mathlib/Analysis/PSeries.lean, line 355 (verified
    6 Dec 2026 against rev fc4f59e; doc comment: "Harmonic series
    is not unconditionally summable."). The companion
    `Real.tendsto_sum_range_one_div_nat_succ_atTop`, same file
    line 359 (doc comment: "**Divergence of the Harmonic
    Series**"), states the partial sums tend to atTop; it is NOT
    the declaration used — `not_summable_one_div_natCast` is the
    primary declaration because it states non-summability
    directly, and the tendsto form is derived from it in
    Mathlib's own proof. -/
example : ¬ Summable (fun n => 1 / n : ℕ → ℝ) :=
  Real.not_summable_one_div_natCast

/- AM–GM Inequality (MN-THM-000015), classical two-variable form:
    for non-negative a b, √(a * b) ≤ (a + b) / 2. Proved here from
    the weighted two-variable declaration at weights 1/2, 1/2:
    a^(1/2) * b^(1/2) ≤ (1/2) * a + (1/2) * b, with
    `Real.sqrt_eq_rpow` (√x = x^(1/2), Mathlib/Analysis/
    SpecialFunctions/Pow/Real.lean, line 990) and `Real.mul_rpow`
    ((x * y) ^ z = x ^ z * y ^ z for 0 ≤ x, 0 ≤ y, same file
    line 476) converting √(a * b) to a^(1/2) * b^(1/2).
    Mathlib declaration: `Real.geom_mean_le_arith_mean2_weighted`
    Source: Mathlib/Analysis/MeanInequalities.lean, line 389
    (verified 6 Dec 2026 against rev fc4f59e; statement:
    p₁ ^ w₁ * p₂ ^ w₂ ≤ w₁ * p₁ + w₂ * p₂ given 0 ≤ w₁, 0 ≤ w₂,
    0 ≤ p₁, 0 ≤ p₂ and w₁ + w₂ = 1). NOT the NNReal version
    (same file, line 364) and NOT the ENNReal version (line 461). -/
example (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    Real.sqrt (a * b) ≤ (a + b) / 2 := by
  have h := Real.geom_mean_le_arith_mean2_weighted
    (w₁ := (1 : ℝ) / 2) (w₂ := (1 : ℝ) / 2) (p₁ := a) (p₂ := b)
    (by norm_num) (by norm_num) ha hb (by norm_num)
  calc Real.sqrt (a * b) = a ^ ((1 : ℝ) / 2) * b ^ ((1 : ℝ) / 2) := by
        rw [Real.sqrt_eq_rpow, Real.mul_rpow ha hb]
    _ ≤ (1 : ℝ) / 2 * a + (1 : ℝ) / 2 * b := h
    _ = (a + b) / 2 := by ring

/- Intermediate Value Theorem (MN-THM-000016), real form: a
    function continuous on [a, b] takes every value between f a
    and f b — Set.Icc (f a) (f b) ⊆ f '' Set.Icc a b.
    Mathlib declaration: `intermediate_value_Icc`
    Source: Mathlib/Topology/Order/IntermediateValue.lean,
    line 586 (verified 6 Dec 2026 against rev fc4f59e; doc
    comment: "**Intermediate Value Theorem** for continuous
    functions on closed intervals, case `f a ≤ t ≤ f b`").
    The declaration is general (α a conditionally complete linear
    order, δ a linear order with the order topology); the
    example below instantiates it at ℝ → ℝ. NOT
    `intermediate_value_Icc'` (same file, line 592 — the
    f a ≥ t ≥ f b case) and NOT `intermediate_value_uIcc`
    (the unordered case). -/
example {a b : ℝ} (hab : a ≤ b) {f : ℝ → ℝ}
    (hf : ContinuousOn f (Set.Icc a b)) :
    Set.Icc (f a) (f b) ⊆ f '' Set.Icc a b :=
  intermediate_value_Icc hab hf

-- Axiom cleanliness audit (each must report only standard axioms, no sorryAx).
#print axioms Nat.infinite_setOfPred_prime
#print axioms irrational_sqrt_two
#print axioms Finset.sum_range_id
#print axioms EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two
#print axioms norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero
#print axioms Nat.primeFactorsList_unique
#print axioms Nat.Prime.dvd_mul
#print axioms Int.gcd_eq_gcd_ab
#print axioms ZMod.pow_card_sub_one_eq_one
#print axioms EuclideanGeometry.angle_add_angle_add_angle_eq_pi
#print axioms geom_sum_eq
#print axioms Fintype.exists_ne_map_eq_of_card_lt
#print axioms add_pow
#print axioms Function.cantor_surjective
#print axioms Real.not_summable_one_div_natCast
#print axioms Real.geom_mean_le_arith_mean2_weighted
#print axioms intermediate_value_Icc
