-- MATHNET Dimension 3 (strong path): Lean verification of thirty-one classical theorems
-- (Cycle 23: Irrationality of √p, Rolle's Theorem, Mean Value Theorem,
-- Squeeze Theorem and Extreme Value Theorem added 6 Dec 2026;
-- Cycle 22: Well-Ordering Principle, Division Algorithm, Completeness of
-- the Reals, Archimedean Property and Bolzano–Weierstrass;
-- Cycle 21, Wave 3: Wilson, Chinese Remainder, Euler totient, Rational Root,
-- Cauchy–Schwarz.)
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
import Mathlib.NumberTheory.Wilson
import Mathlib.Data.ZMod.Basic
import Mathlib.RingTheory.Polynomial.RationalRoot
import Mathlib.Data.Nat.Find
import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Topology.MetricSpace.Sequences
import Mathlib.Analysis.Calculus.LocalExtr.Rolle
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Topology.Order.Basic
import Mathlib.Topology.Order.Compact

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

/- Wilson's Theorem (MN-THM-000017): for n ≠ 1, n is prime if and
    only if (n − 1)! ≡ −1 (mod n) — here the congruence is written
    as equality in ZMod n, ((n − 1)! : ZMod n) = −1.
    Mathlib declaration: `Nat.prime_iff_fac_equiv_neg_one`
    Source: Mathlib/NumberTheory/Wilson.lean, line 127 (verified
    6 Dec 2026 against rev fc4f59e; doc comment: "**Wilson's
    Theorem**: For `n ≠ 1`, `(n-1)!` is congruent to `-1` modulo
    `n` iff n is prime."). The full biconditional is used, NOT
    `ZMod.wilsons_lemma` (same file, line 62 — the forward
    direction only, for a prime p with [Fact p.Prime]).
    Two notation notes: the factorial is written `Nat.factorial`
    here (the same term as Mathlib's `(n - 1)!`), and Mathlib's
    statement `Prime n` sits inside `namespace Nat`, so it is
    `Nat.Prime n` — the classical primality predicate, written
    out here. (A first version of this example wrote the
    root-namespace `Prime n` and failed to type-check, exit 1,
    6 Dec 2026; the declaration's actual type is
    `Nat.Prime n ↔ ↑(n - 1).factorial = -1`.) -/
example {n : ℕ} (h : n ≠ 1) :
    Nat.Prime n ↔ ((Nat.factorial (n - 1) : ZMod n) = -1) :=
  Nat.prime_iff_fac_equiv_neg_one h

/- Chinese Remainder Theorem (MN-THM-000018), coprime-pair ring
    form: for coprime m n, the rings ZMod (m * n) and
    ZMod m × ZMod n are isomorphic — so a system x ≡ a (mod m),
    x ≡ b (mod n) has a solution, unique modulo m * n.
    Mathlib declaration: `ZMod.chineseRemainder`
    Source: Mathlib/Data/ZMod/Basic.lean, line 888 (verified
    6 Dec 2026 against rev fc4f59e; doc comment: "The **Chinese
    remainder theorem**. For a pair of coprime natural numbers,
    `m` and `n`, the rings `ZMod (m * n)` and `ZMod m × ZMod n`
    are isomorphic."). The declaration is a `def` constructing
    the ring isomorphism (≃+*); the example type-checks against
    its stated type. NOT `Nat.chineseRemainderOfList`
    (Mathlib/Data/Nat/ChineseRemainder.lean — the list form) and
    NOT `Nat.chineseRemainder` (Mathlib/Data/Nat/ModEq.lean —
    the pair-existence subtype form). -/
example {m n : ℕ} (h : m.Coprime n) :
    ZMod (m * n) ≃+* ZMod m × ZMod n :=
  ZMod.chineseRemainder h

/- Euler's Totient Theorem (MN-THM-000019): if x is coprime to n
    then x ^ φ(n) ≡ 1 (mod n), where φ is Euler's totient.
    Mathlib declaration: `Nat.ModEq.pow_totient`
    Source: Mathlib/FieldTheory/Finite/Basic.lean, line 531
    (verified 6 Dec 2026 against rev fc4f59e; doc comment: "The
    **Fermat-Euler totient theorem**. `ZMod.pow_totient` is an
    alternative statement of the same theorem."). The totient is
    written `Nat.totient` here (the same term as Mathlib's
    `φ n` notation). Fermat's little theorem (MN-THM-000008) is
    the prime case φ(p) = p − 1. -/
example {x n : ℕ} (h : Nat.Coprime x n) :
    x ^ Nat.totient n ≡ 1 [MOD n] :=
  Nat.ModEq.pow_totient h

/- Rational Root Theorem (MN-THM-000020): if a rational number r
    is a root of a polynomial with integer coefficients, then in
    lowest terms r = p / q, the numerator p divides the constant
    coefficient and the denominator q divides the leading
    coefficient. Mathlib proves this in two parts over a UFD A
    with fraction field K; the example below is the classical
    instantiation A = ℤ, K = ℚ, stated as one conjunction.
    Mathlib declarations: `num_dvd_of_is_root` (part 1) and
    `den_dvd_of_is_root` (part 2)
    Source: Mathlib/RingTheory/Polynomial/RationalRoot.lean,
    lines 68 and 88 (verified 6 Dec 2026 against rev fc4f59e;
    doc comments: "**Rational root theorem** part 1: … the
    numerator of `r` divides the constant coefficient" and
    "Rational root theorem part 2: … the denominator of `r`
    divides the leading coefficient"). `IsFractionRing.num ℤ r`
    and `IsFractionRing.den ℤ r` are Mathlib's numerator and
    denominator of r in lowest terms (den is a non-zero-divisor
    subtype, coerced to ℤ in the statement). -/
example {p : Polynomial ℤ} {r : ℚ} (hr : Polynomial.aeval r p = 0) :
    IsFractionRing.num ℤ r ∣ p.coeff 0 ∧
      (IsFractionRing.den ℤ r : ℤ) ∣ p.leadingCoeff :=
  ⟨num_dvd_of_is_root hr, den_dvd_of_is_root hr⟩

/- Cauchy–Schwarz Inequality (MN-THM-000021), real inner-product
    form: for vectors x y in a real inner product space,
    |⟪x, y⟫| ≤ ‖x‖ * ‖y‖ — the inner product never exceeds the
    product of the lengths.
    Mathlib declaration: `abs_real_inner_le_norm`
    Source: Mathlib/Analysis/InnerProductSpace/Basic.lean,
    line 474 (verified 6 Dec 2026 against rev fc4f59e; doc
    comment: "Cauchy–Schwarz inequality with norm"; variables
    [SeminormedAddCommGroup F] [InnerProductSpace ℝ F]). The
    general inner-product form is the primary declaration; the
    finite-sum form `Finset.sum_mul_sq_le_sq_mul_sq`
    (Mathlib/Algebra/Order/BigOperators/Ring/Finset.lean) is the
    dot-product special case and is NOT the declaration used.
    (Mathlib writes the inner product ⟪x, y⟫_ℝ; the same term is
    written `inner ℝ x y` here, as in example 4b above.) -/
example {F : Type*} [SeminormedAddCommGroup F] [InnerProductSpace ℝ F]
    (x y : F) :
    |inner ℝ x y| ≤ ‖x‖ * ‖y‖ :=
  abs_real_inner_le_norm x y

/- Well-Ordering Principle (MN-THM-000022): every non-empty set of
    natural numbers has a least element — an element a of the set
    with a ≤ x for every x in the set.
    Mathlib declarations: `Nat.find_spec` and `Nat.find_min'`
    Source: Mathlib/Data/Nat/Find.lean, lines 70 and 78 (verified
    6 Dec 2026 against rev fc4f59e; `Nat.find` itself is the
    protected def at line 67, built from `Nat.findX` by
    well-founded recursion in the same file). Two declarations
    carry this theorem because the statement needs both halves:
    `Nat.find_spec` gives membership of the least element and
    `Nat.find_min'` gives minimality. The generic core principle
    `WellFounded.has_min` is NOT the declaration used — the
    `Nat.find` form is Mathlib's binding of well-ordering to ℕ.
    (`Nat.find` needs a DecidablePred instance for membership in
    s, supplied by `classical`, and an existence proof, which is
    exactly `s.Nonempty`.) -/
example {s : Set ℕ} (hs : s.Nonempty) :
    ∃ a ∈ s, ∀ x ∈ s, a ≤ x := by
  classical
  exact ⟨Nat.find hs, Nat.find_spec hs, fun x hx => Nat.find_min' hs hx⟩

/- Division Algorithm (MN-THM-000023): for naturals m n with
    0 < n there are unique q r with m = n * q + r and r < n —
    existence and uniqueness of quotient and remainder.
    Lean core declarations: `Nat.div_add_mod` and `Nat.mod_lt`
    Source: Lean core Init/Data/Nat/Div/Basic.lean, line 241
    (`Nat.div_add_mod : n * (m / n) + m % n = m`) and
    Init/Prelude.lean, line 2418 (`Nat.mod_lt`), verified
    6 Dec 2026 against the Lean 4.36.0 toolchain. There is no
    Mathlib declaration stating the ℕ division algorithm as
    existence-plus-uniqueness (and no EuclideanDomain ℕ instance
    to route through), so the example assembles it from the two
    core declarations, with uniqueness proved from the core
    auxiliaries `Nat.div_eq_of_lt_le`
    (Init/Data/Nat/Div/Basic.lean, line 365), `Nat.mul_add_mod`
    (Init/Data/Nat/Lemmas.lean, line 1597) and `Nat.mod_eq_of_lt`
    (Init/Data/Nat/Div/Basic.lean, line 186): any competing pair
    (q', r') has m / n = q' by `Nat.div_eq_of_lt_le`, and then
    m % n = (n * q' + r') % n = r' % n = r' by `Nat.mul_add_mod`
    and `Nat.mod_eq_of_lt`. -/
example (m n : ℕ) (hn : 0 < n) :
    ∃ q r : ℕ, m = n * q + r ∧ r < n ∧
      ∀ q' r' : ℕ, m = n * q' + r' → r' < n → q' = q ∧ r' = r := by
  refine ⟨m / n, m % n, (Nat.div_add_mod m n).symm, Nat.mod_lt m hn, ?_⟩
  intro q' r' h hr'
  have hq : m / n = q' := by
    apply Nat.div_eq_of_lt_le
    · rw [h, Nat.mul_comm q' n]; exact Nat.le_add_right _ _
    · rw [h, Nat.add_mul, Nat.one_mul, Nat.mul_comm q' n]
      exact Nat.add_lt_add_left hr' _
  have hr : m % n = r' := by
    conv_lhs => rw [h]
    rw [Nat.mul_add_mod, Nat.mod_eq_of_lt hr']
  exact ⟨hq.symm, hr.symm⟩

/- Completeness of the Reals, least-upper-bound form
    (MN-THM-000024): every non-empty set of reals that is bounded
    above has a least upper bound.
    Mathlib declaration: `Real.exists_isLUB`
    Source: Mathlib/Algebra/Order/Archimedean/Real/Basic.lean,
    line 54 (verified 6 Dec 2026 against rev fc4f59e; statement:
    ∃ x, IsLUB s x given s.Nonempty and BddAbove s). This is the
    completeness fact from which ℝ's conditionally complete
    linear order instance is built in the same file. NOT
    `IsCompact.exists_isLUB` (Mathlib/Topology/Order/Compact.lean
    — the compact-set form). -/
example {s : Set ℝ} (hs : s.Nonempty) (hb : BddAbove s) :
    ∃ x, IsLUB s x :=
  Real.exists_isLUB hs hb

/- Archimedean Property (MN-THM-000025): for every real x there
    is a natural number n with x < n — the naturals are unbounded
    in ℝ.
    Mathlib declaration: `exists_nat_gt`
    Source: Mathlib/Algebra/Order/Archimedean/Defs.lean, line 76
    (verified 6 Dec 2026 against rev fc4f59e; the declaration
    sits in the StrictOrderedSemiring section with variables
    [Semiring R] [PartialOrder R] [IsStrictOrderedRing R]
    [Archimedean R], and the example instantiates it at R = ℝ,
    whose Archimedean instance is `Real.instArchimedean`,
    Mathlib/Algebra/Order/Archimedean/Real/Basic.lean, line 30).
    The companion `exists_nat_ge` (same file, line 67, the
    x ≤ n form) is NOT the declaration used — the strict form
    is the classical statement. -/
example (x : ℝ) : ∃ n : ℕ, x < n :=
  exists_nat_gt x

/- Bolzano–Weierstrass Theorem (MN-THM-000026): every bounded
    sequence of reals has a convergent subsequence — a point a in
    the closure of the bounding set and a strictly monotone
    φ : ℕ → ℕ with x ∘ φ tending to a.
    Mathlib declaration: `tendsto_subseq_of_bounded`
    Source: Mathlib/Topology/MetricSpace/Sequences.lean, line 39
    (verified 6 Dec 2026 against rev fc4f59e; doc comment: "A
    version of **Bolzano-Weierstrass**: in a proper metric space
    (e.g. ℝ^n), every bounded sequence has a converging
    subsequence."). The declaration's variables are
    [PseudoMetricSpace X] [ProperSpace X]; the example
    instantiates X = ℝ. The companion
    `tendsto_subseq_of_frequently_bounded` (same file, line 30 —
    the frequently-in-a-bounded-set form, from which Mathlib
    derives the bounded form) is NOT the declaration used.
    (Mathlib states boundedness with `Bornology.IsBounded` open
    and the limit with 𝓝 notation; both are written out here —
    `Bornology.IsBounded` and `nhds` are the same terms.) -/
example {s : Set ℝ} (hs : Bornology.IsBounded s)
    {x : ℕ → ℝ} (hx : ∀ n, x n ∈ s) :
    ∃ a ∈ closure s, ∃ φ : ℕ → ℕ, StrictMono φ ∧
      Filter.Tendsto (x ∘ φ) Filter.atTop (nhds a) :=
  tendsto_subseq_of_bounded hs hx

/- Irrationality of √p for prime p (MN-THM-000027): the square root
    of a prime number is irrational — no fraction squares to p.
    Mathlib declaration: `Nat.Prime.irrational_sqrt`
    Source: Mathlib/NumberTheory/Real/Irrational.lean, line 135
    (verified 6 Dec 2026 against rev fc4f59e; statement:
    Irrational (√p) given Nat.Prime p, proved from
    `irrational_sqrt_natCast_iff` and `Nat.Prime.not_isSquare`).
    The √p = √2 case is MN-THM-000002 (`irrational_sqrt_two`,
    same file line 139, proved from this declaration at p = 2);
    this example is the general prime form. (√ is Mathlib's
    prefix notation for Real.sqrt, Mathlib/Analysis/Real/Sqrt.lean
    line 116, so √p is Real.sqrt ↑p with the Nat.cast coercion.) -/
example {p : ℕ} (hp : Nat.Prime p) : Irrational (√p) := hp.irrational_sqrt

/- Rolle's Theorem (MN-THM-000028), HasDerivAt form: a function
    continuous on [a, b], differentiable on (a, b) with derivative
    f' at every point, and with f a = f b, has a point c in
    (a, b) where f' c = 0.
    Mathlib declaration: `exists_hasDerivAt_eq_zero`
    Source: Mathlib/Analysis/Calculus/LocalExtr/Rolle.lean,
    line 54 (verified 6 Dec 2026 against rev fc4f59e; doc
    comment: "**Rolle's Theorem** `HasDerivAt` version";
    variables {f f' : ℝ → ℝ} {a b : ℝ}, hypotheses
    (hab : a < b), (hfc : ContinuousOn f (Icc a b)),
    (hfI : f a = f b), (hff' : ∀ x ∈ Ioo a b, HasDerivAt f (f' x) x)).
    The companion `exists_deriv_eq_zero` (same file, line 61,
    the `deriv` form) is formalised in the next example
    (MN-FML-000033); the primed limit forms
    `exists_hasDerivAt_eq_zero'` (line 69) and
    `exists_deriv_eq_zero'` (line 80) are NOT used. -/
example {f f' : ℝ → ℝ} {a b : ℝ} (hab : a < b)
    (hfc : ContinuousOn f (Set.Icc a b)) (hfI : f a = f b)
    (hff' : ∀ x ∈ Set.Ioo a b, HasDerivAt f (f' x) x) :
    ∃ c ∈ Set.Ioo a b, f' c = 0 :=
  exists_hasDerivAt_eq_zero hab hfc hfI hff'

/- Rolle's Theorem (MN-THM-000028), deriv form (companion
    declaration): a function continuous on [a, b] with
    f a = f b has a point c in (a, b) where deriv f c = 0.
    Mathlib declaration: `exists_deriv_eq_zero`
    Source: Mathlib/Analysis/Calculus/LocalExtr/Rolle.lean,
    line 61 (verified 6 Dec 2026 against rev fc4f59e; doc
    comment: "**Rolle's Theorem** `deriv` version"). This form
    needs no differentiability hypothesis because Mathlib's
    `deriv` is 0 at points where f is not differentiable —
    the classical differentiability content is carried by
    the HasDerivAt form above (MN-FML-000032); this record
    formalises Mathlib's deriv statement as stated. -/
example {f : ℝ → ℝ} {a b : ℝ} (hab : a < b)
    (hfc : ContinuousOn f (Set.Icc a b)) (hfI : f a = f b) :
    ∃ c ∈ Set.Ioo a b, deriv f c = 0 :=
  exists_deriv_eq_zero hab hfc hfI

/- Mean Value Theorem (MN-THM-000029), HasDerivAt form
    (Lagrange): a function continuous on [a, b] and
    differentiable on (a, b) with derivative f' at every
    point has a point c in (a, b) where the derivative
    equals the overall slope (f b − f a) / (b − a).
    Mathlib declaration: `exists_hasDerivAt_eq_slope`
    Source: Mathlib/Analysis/Calculus/Deriv/MeanValue.lean,
    line 124 (verified 6 Dec 2026 against rev fc4f59e; doc
    comment: "Lagrange's Mean Value Theorem, `HasDerivAt`
    version"; variables (f f' : ℝ → ℝ) {a b : ℝ} with
    include hab hfc hff', so the declaration takes
    f f' hab hfc hff' explicitly). The companion
    `exists_deriv_eq_slope` (same file, line 154, the
    `deriv` form) is formalised in the next example
    (MN-FML-000035); the slope-notation form
    `exists_deriv_eq_slope'` (line 160) and the Cauchy
    ratio forms are NOT used. -/
example {f f' : ℝ → ℝ} {a b : ℝ} (hab : a < b)
    (hfc : ContinuousOn f (Set.Icc a b))
    (hff' : ∀ x ∈ Set.Ioo a b, HasDerivAt f (f' x) x) :
    ∃ c ∈ Set.Ioo a b, f' c = (f b - f a) / (b - a) :=
  exists_hasDerivAt_eq_slope f f' hab hfc hff'

/- Mean Value Theorem (MN-THM-000029), deriv form (companion
    declaration): a function continuous on [a, b] and
    differentiable on (a, b) has a point c in (a, b) where
    deriv f c equals the overall slope (f b − f a) / (b − a).
    Mathlib declaration: `exists_deriv_eq_slope`
    Source: Mathlib/Analysis/Calculus/Deriv/MeanValue.lean,
    line 154 (verified 6 Dec 2026 against rev fc4f59e; doc
    comment: "Lagrange's **Mean Value Theorem**, `deriv`
    version"; include hab hfc hfd, so the declaration takes
    f hab hfc hfd with hfd : DifferentiableOn ℝ f (Ioo a b)). -/
example {f : ℝ → ℝ} {a b : ℝ} (hab : a < b)
    (hfc : ContinuousOn f (Set.Icc a b))
    (hfd : DifferentiableOn ℝ f (Set.Ioo a b)) :
    ∃ c ∈ Set.Ioo a b, deriv f c = (f b - f a) / (b - a) :=
  exists_deriv_eq_slope f hab hfc hfd

/- Squeeze Theorem (MN-THM-000030), real-sequence form: if
    g n ≤ f n ≤ h n for every n and both outer sequences
    tend to a, then f tends to a as well.
    Mathlib declaration: `tendsto_of_tendsto_of_tendsto_of_le_of_le`
    Source: Mathlib/Topology/Order/Basic.lean, line 231
    (verified 6 Dec 2026 against rev fc4f59e; doc comment:
    "**Squeeze theorem** (also known as **sandwich
    theorem**). This version assumes that inequalities hold
    everywhere."). The declaration is general (an order-
    topology codomain and an arbitrary filter, with
    hypotheses (hg : Tendsto g b (𝓝 a)),
    (hh : Tendsto h b (𝓝 a)), (hgf : g ≤ f), (hfh : f ≤ h)
    in the pointwise Pi order); the example instantiates it
    at ℕ → ℝ with Filter.atTop, writing g ≤ f as
    ∀ n, g n ≤ f n — the same term by the Pi order
    definition, as Mathlib's own proof uses
    Eventually.of_forall on hgf. The Eventually form
    `tendsto_of_tendsto_of_tendsto_of_le_of_le'` (same
    file, line 220) is NOT the declaration used. (Mathlib
    states the limit with 𝓝 notation; it is written out
    here as nhds, the same term, as in the
    Bolzano–Weierstrass example above.) -/
example {f g h : ℕ → ℝ} {a : ℝ}
    (hg : Filter.Tendsto g Filter.atTop (nhds a))
    (hh : Filter.Tendsto h Filter.atTop (nhds a))
    (hgf : ∀ n, g n ≤ f n) (hfh : ∀ n, f n ≤ h n) :
    Filter.Tendsto f Filter.atTop (nhds a) :=
  tendsto_of_tendsto_of_tendsto_of_le_of_le hg hh hgf hfh

/- Extreme Value Theorem (MN-THM-000031): a function
    continuous on a closed interval [a, b] attains both a
    maximum and a minimum on it — stated here as one
    conjunction over the two Mathlib declarations.
    Mathlib declarations: `IsCompact.exists_isMaxOn`
    (maximum) and `IsCompact.exists_isMinOn` (minimum)
    Source: Mathlib/Topology/Order/Compact.lean, lines 273
    and 255 (verified 6 Dec 2026 against rev fc4f59e; doc
    comments: "The **extreme value theorem**: a continuous
    function realizes its maximum / minimum on a compact
    set."). Both declarations take (hs : IsCompact s),
    (ne_s : s.Nonempty) and (hf : ContinuousOn f s); the
    example instantiates s = Set.Icc a b at ℝ, with
    compactness from `isCompact_Icc` (same file, the
    CompactIccSpace projection exported at line 55) and
    nonemptiness from `Set.nonempty_Icc`
    (Mathlib/Order/Interval/Set/Basic.lean, line 139).
    The closed-set variants `ContinuousOn.exists_isMaxOn'`
    and `ContinuousOn.exists_isMinOn'` (same file, lines
    292 and 279) are NOT used. -/
example {a b : ℝ} (hab : a ≤ b) {f : ℝ → ℝ}
    (hf : ContinuousOn f (Set.Icc a b)) :
    (∃ x ∈ Set.Icc a b, IsMaxOn f (Set.Icc a b) x) ∧
      (∃ x ∈ Set.Icc a b, IsMinOn f (Set.Icc a b) x) :=
  ⟨isCompact_Icc.exists_isMaxOn (Set.nonempty_Icc.mpr hab) hf,
    isCompact_Icc.exists_isMinOn (Set.nonempty_Icc.mpr hab) hf⟩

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
#print axioms Nat.prime_iff_fac_equiv_neg_one
#print axioms ZMod.chineseRemainder
#print axioms Nat.ModEq.pow_totient
#print axioms num_dvd_of_is_root
#print axioms den_dvd_of_is_root
#print axioms abs_real_inner_le_norm
#print axioms Nat.find_spec
#print axioms Nat.find_min'
#print axioms Nat.div_add_mod
#print axioms Nat.mod_lt
#print axioms Real.exists_isLUB
#print axioms exists_nat_gt
#print axioms tendsto_subseq_of_bounded
#print axioms Nat.Prime.irrational_sqrt
#print axioms exists_hasDerivAt_eq_zero
#print axioms exists_deriv_eq_zero
#print axioms exists_hasDerivAt_eq_slope
#print axioms exists_deriv_eq_slope
#print axioms tendsto_of_tendsto_of_tendsto_of_le_of_le
#print axioms IsCompact.exists_isMaxOn
#print axioms IsCompact.exists_isMinOn
