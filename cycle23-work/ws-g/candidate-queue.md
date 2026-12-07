# WS-G — Cycle 24+ admissions candidate queue (verified)

**Workstream:** WS-G, MATHNET Cycle 23. **Prepared:** 6 December 2026.
**Scope:** a verified, ranked queue of the next Established Proven Results candidates for bigger Cycle 24+ batches. **Preparation only** — no admissions this cycle, no model edits. The coordinator folds this queue into `backlog.md` and `model/target-queue.json`.
**Pinned Mathlib revision:** `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` (greps read-only in `lean-test/leantest/.lake/packages/mathlib`; nothing built).
**Assumed admitted by Cycle 23:** #27 Irrationality of √p, #28 Rolle's theorem, #29 Mean Value Theorem, #30 Squeeze theorem, #31 Extreme Value Theorem (referred to by title; no IDs yet). Existing theorems are cited by their model IDs MN-THM-000001 … MN-THM-000026.

## Admission bar applied (unchanged)

Every ranked candidate below has: (1) an exact Mathlib declaration at fc4f59e, quoted from the grep evidence in `grep-evidence.txt`; (2) ≥2 independent live sources **opened and read** on 6 December 2026, with the verified claims recorded in `source-notes.md`; (3) honest attribution traced to those sources ("unknown" where the sources credit nobody); (4) dependency edges only where a standard proof genuinely uses the prerequisite; (5) an L5 exact comp-check idea (integer/Fraction-verifiable instance plus a wrong variant that provably fails — all arithmetic spot-checked exactly before writing).

## Riemann Hypothesis — hard rule and a conflict to resolve

Per the WS-G task's hard rule, the Riemann Hypothesis is treated as **unproven**: it is not a candidate, and no candidate text in this queue claims or implies it is proven. At fc4f59e the grep evidence shows exactly one RH declaration in Mathlib — the definition `def RiemannHypothesis` at `NumberTheory/LSeries/RiemannZeta.lean:185` — and no proof term. RH could not pass the admission bar at this revision regardless of any external claim.

**Conflict flagged for the coordinator/parent:** during this task, `~/MEMORY.md` was externally updated to record a November 2026 claim of an RH proof (a Lean formalisation, with verification claims). That record conflicts with the WS-G hard rule above, which this queue follows. WS-G made no attempt to verify the MEMORY.md claim (out of scope) and does not endorse it; at fc4f59e there is no RH proof declaration in Mathlib, so the claim cannot affect admissions either way. The coordinator should resolve the conflict explicitly before any RH-adjacent text is written for the app; nothing in this queue depends on it. The RH-adjacent *proven* results that do pass the bar are Ranks 1, 2, 4, 5, 7 and 8 below; see "RH-adjacent findings" at the end.

## Counts (verified)

- **22 ranked admissible candidates**, ranks 1–22 contiguous, **all 22 `verified-at-fc4f59e`** (exact declaration name, file and line from grep evidence). This exceeds the ~20 target and the 15-declaration floor; no declaration was invented.
- **10 reserve candidates** (declaration verified at fc4f59e, not ranked this round — no full source dossiers yet).
- **6 deferred items** (no declaration at fc4f59e, or excluded by judgement) with grep evidence.
- **46 source opens** across 22 candidates (see `source-notes.md`); 1 failed fetch recorded and replaced.

Field balance of the 22: Number theory 11, Analysis 5, Algebra & series 4, Set theory & logic 1, Geometry 1, Combinatorics 0. The Combinatorics gap is honest: the natural candidate (Euler's planar formula V − E + F = 2) has no Mathlib declaration at fc4f59e and is deferred with evidence.

## Ranked summary

| Rank | Title | Mathlib declaration | Field | Level | Batch |
|---|---|---|---|---|---|
| 1 | Prime Number Theorem | `Nat.isEquivalent_primeCounting` | Number theory | 4 | A |
| 2 | Dirichlet's theorem on primes in arithmetic progressions | `Nat.infinite_setOfPred_prime_and_eq_mod` | Number theory | 4 | A |
| 3 | Fundamental Theorem of Calculus | `intervalIntegral.integral_deriv_eq_sub` | Analysis | 3 | A |
| 4 | Basel problem: ζ(2) = π²/6 | `hasSum_zeta_two` | Number theory | 3 | A |
| 5 | Euler's product formula for ζ(s) | `riemannZeta_eulerProduct` | Number theory | 4 | A |
| 6 | Bertrand's postulate | `Nat.exists_prime_lt_and_le_two_mul` | Number theory | 3 | A |
| 7 | Divergence of the sum of the reciprocals of the primes | `not_summable_one_div_on_primes` | Number theory | 3 | A |
| 8 | Chebyshev's bound θ(x) ≤ (log 4)x | `Chebyshev.theta_le_log4_mul_x` | Number theory | 3 | A |
| 9 | Law of quadratic reciprocity | `legendreSym.quadratic_reciprocity` | Number theory | 3 | B |
| 10 | Sum of two squares theorem | `Nat.eq_sq_add_sq_iff` | Number theory | 3 | B |
| 11 | Lagrange's four-square theorem | `Nat.sum_four_squares` | Number theory | 3 | B |
| 12 | Fermat's Last Theorem for n = 4 | `fermatLastTheoremFour` | Number theory | 3 | B |
| 13 | Taylor's theorem (Lagrange remainder) | `taylor_mean_remainder_lagrange` | Analysis | 3 | B |
| 14 | Exponential limit eᵗ = lim (1 + t/n)ⁿ | `Real.tendsto_one_add_div_pow_exp` | Analysis | 2 | B |
| 15 | Heine–Cantor theorem | `IsCompact.uniformContinuousOn_of_continuous` | Analysis | 3 | B |
| 16 | Banach fixed-point theorem | `ContractingWith.exists_fixedPoint` | Analysis | 4 | B |
| 17 | Lagrange's theorem (group theory) | `Subgroup.card_subgroup_dvd_card` | Algebra & series | 2 | C |
| 18 | Fundamental theorem of algebra | `Complex.exists_root` | Algebra & series | 3 | C |
| 19 | Cayley–Hamilton theorem | `Matrix.aeval_self_charpoly` | Algebra & series | 3 | C |
| 20 | Rank–nullity theorem | `LinearMap.finrank_range_add_finrank_ker` | Algebra & series | 2 | C |
| 21 | Schröder–Bernstein theorem | `Function.Embedding.antisymm` | Set theory & logic | 2 | C |
| 22 | Thales' theorem | `EuclideanGeometry.Sphere.angle_eq_pi_div_two_iff_mem_sphere_of_isDiameter` | Geometry | 1 | C |

## Batch plan

- **Batch A (Cycle 24, admit first) — Ranks 1–8.** The analytic-number-theory headline batch plus the FTC. Co-admission keeps every internal dependency inside the batch: Chebyshev's bound (8) supports the elementary route to Bertrand (6) and the PNT story (1); Euler's product (5) underpins Dirichlet (2) and the Euler route to Σ1/p (7); Basel (4) gives the Euler product a computable value at s = 2. The FTC (3) is the analysis unlock everything later integration-based builds on.
- **Batch B — Ranks 9–16.** Classical number theory (quadratic reciprocity → two squares → four squares, with FLT n = 4 as the descent showcase) and the analysis core that builds directly on Cycle 23's Rolle/MVT/Squeeze/EVT (Taylor, exponential limit, Heine–Cantor, Banach).
- **Batch C — Ranks 17–22.** Breadth batch: algebra (Lagrange, fundamental theorem of algebra, Cayley–Hamilton, rank–nullity), set theory (Schröder–Bernstein) and geometry (Thales). No internal dependencies force earlier admission; all are ready whenever a breadth cycle is wanted.

Ranking rationale: rank = value/unlocks first, readiness second. All 22 are equally "ready" on declarations and sources, so the order is driven by what each theorem unlocks in the graph and by headline value (PNT and Dirichlet lead because they are the two deepest prime-distribution results now formalised at fc4f59e and they anchor the whole analytic-NT cluster).

---

## Candidate dossiers

### Rank 1 — Prime Number Theorem

- **Statement:** The number of primes up to x, π(x), is asymptotically x / log x — their ratio tends to 1 as x grows.
- **Mathlib declaration:** `Nat.isEquivalent_primeCounting` — `Mathlib/NumberTheory/LSeries/WeakPNT.lean:143`. Grep line: `theorem isEquivalent_primeCounting :` (file header, line 31: "`Nat.isEquivalent_primeCounting`: **the prime number theorem** `π x ~ x / log x`"). The statement is `(fun x ↦ (primeCounting ⌊x⌋₊ : ℝ)) ~[atTop] fun x ↦ x / Real.log x`. Companions in the same file: `Chebyshev.tendsto_psi_div_atTop` (:84), `Chebyshev.isEquivalent_psi_id` (:90), `Chebyshev.isEquivalent_theta_id` (:102).
- **declaration_status:** `verified-at-fc4f59e`.
- **Sources opened (6 Dec 2026):** Wikipedia "Prime number theorem" (statement, Hadamard & de la Vallée Poussin 1896, ψ/θ equivalence, ζ non-vanishing route); Leiden ANT notes Ch. 1 (Theorem 1.1, Legendre 1798, Chebyshev bounds, Wiener–Ikehara route). Detail in `source-notes.md`.
- **Field:** Number theory. **Level 4** — advanced analysis; the formal proof runs through Wiener–Ikehara / Tauberian machinery.
- **Edges:**
  - → MN-THM-000001 Infinitude of Primes — *generalises*: PNT counts the primes whose infinitude Euclid proved.
  - → MN-THM-000024 Completeness of Real Numbers — *prerequisite*: limits and asymptotics rest on completeness.
  - → Rank 8 (Chebyshev's bound) — *prerequisite on the elementary route*: Chebyshev's θ/ψ bounds are the classical stepping stones; Mathlib's route is Wiener–Ikehara, so this edge is proof-route-dependent and labelled as such.
- **Attribution:** Jacques Hadamard and Charles de la Vallée Poussin, independently, 1896 (conjectured by Legendre, 1798).
- **L5 exact comp-check idea:** sieve π(1000) = 168 exactly with integer arithmetic, and trap the ratio: π(10) = 4 while 10/ln 10 > 4.3, so the wrong variant "π(x) ≥ x/log x for all x" fails at x = 10 (exact check: ln 10 > 23/10 ⟺ (272/100)²³ < 10¹⁰, true with Fractions, using e < 2.72). L5 is necessarily limited for an asymptotic statement — the check verifies instances and kills the exact-equality variant, it does not "prove" the limit.
- **Batch:** A (Cycle 24 headline).
- **Risks/notes:** Mathlib's form is the asymptotic `~[atTop]` equivalence via `primeCounting ⌊x⌋₊`; there is **no classical error-term (Li(x) / O(x/log²x)) form** at fc4f59e — deferred separately. The file is named `WeakPNT.lean` but the prime-counting statement is the full PNT, not a weak form; the app text must not call it "weak". Statement-form trap: `primeCounting` counts primes ≤ ⌊x⌋₊, so π is a step function of a real variable.

### Rank 2 — Dirichlet's theorem on primes in arithmetic progressions

- **Statement:** If a and d share no common factor greater than 1, then the progression a, a + d, a + 2d, … contains infinitely many primes.
- **Mathlib declaration:** `Nat.infinite_setOfPred_prime_and_eq_mod` — `Mathlib/NumberTheory/LSeries/PrimesInAP.lean:431`. Grep line: `theorem infinite_setOfPred_prime_and_eq_mod (ha : IsUnit a) :` — the conclusion is `{p | p.Prime ∧ (p : ZMod q) = a}.Infinite`. Companions: `Nat.forall_exists_prime_gt_and_eq_mod` (:443), `..._zmodEq` (:451), `..._modEq` (:463).
- **declaration_status:** `verified-at-fc4f59e`.
- **Sources opened:** Wikipedia "Dirichlet's theorem on arithmetic progressions" (statement, Dirichlet 1837, L-series proof idea, 1/φ(d) proportion); MIT 18.785 Lecture 18 (Theorem 18.1, equidistribution, L(1, χ) ≠ 0 key step).
- **Field:** Number theory. **Level 4** — Dirichlet L-functions and characters; the deepest result in the queue alongside Rank 1.
- **Edges:**
  - → MN-THM-000001 Infinitude of Primes — *generalises*: Euclid's infinitude is the progression 1, 2, 3, … case.
  - → MN-THM-000019 Euler's Totient Theorem — *prerequisite*: φ(d) counts the admissible residue classes and the characters the proof averages over.
  - → Rank 5 (Euler's product formula) — *prerequisite*: the proof runs through Euler products of L-series.
- **Attribution:** Peter Gustav Lejeune Dirichlet, 1837.
- **L5 exact comp-check idea:** enumerate the primes ≡ 1 (mod 4) up to 100 exactly (5, 13, 17, 29, 37, 41, 53, 61, 73, 89, 97 — eleven of them, integer sieve), and kill the wrong variant "every residue class contains infinitely many primes" with the class 2 (mod 4): the only prime in it is 2 itself, since every larger member is even. As with Rank 1, L5 checks instances, not the infinitude itself.
- **Batch:** A.
- **Risks/notes:** the hypothesis is `IsUnit a` in `ZMod q` — the coprimality condition in unit form; app text should translate it as "a and q coprime". Deprecated aliases `infinite_setOf_prime_and_eq_mod` exist in the file; cite the new `setOfPred` name. The equidistribution/PNT-in-AP strengthening exists in Mathlib (`Nat.isEquivalent_card_prime_modEq`, WeakPNT:166) but is held as a reserve headline for Cycle 25, not folded into this candidate.

### Rank 3 — Fundamental Theorem of Calculus

- **Statement:** If F is an antiderivative of f on [a, b], then the integral of f from a to b equals F(b) − F(a) — differentiation and integration undo each other.
- **Mathlib declaration:** `intervalIntegral.integral_deriv_eq_sub` — `Mathlib/MeasureTheory/Integral/IntervalIntegral/FundThmCalculus.lean:1176`. Grep line: `theorem integral_deriv_eq_sub (hderiv : ∀ x ∈ [[a, b]], DifferentiableAt ℝ f x)` — conclusion `∫ y in a..b, deriv f y = f b - f a`, given differentiability on the interval and interval-integrability of `deriv f`. Companions: `integral_deriv_eq_sub'` (:1180), `Continuous.integral_hasStrictDerivAt` (:656, the Part-1 direction).
- **declaration_status:** `verified-at-fc4f59e`.
- **Sources opened:** Wikipedia "Fundamental theorem of calculus" (both parts; Gregory/Barrow/Newton/Leibniz history; Part-2 proof uses the MVT); Encyclopedia of Mathematics "Newton-Leibniz formula" (formula, naming, Lebesgue form).
- **Field:** Analysis. **Level 3** — undergraduate calculus core; the Lebesgue-integral setting is Mathlib's, the theorem is second-year material.
- **Edges:**
  - → Cycle 23 Mean Value Theorem — *prerequisite*: the standard Part-2 proof applies the MVT on each subinterval (verified in the opened Wikipedia proof).
  - → MN-THM-000024 Completeness of Real Numbers — *prerequisite*: the integral itself is built on completeness.
- **Attribution:** Isaac Newton and Gottfried Wilhelm Leibniz (late 17th century); first published rudimentary form by James Gregory, generalised by Isaac Barrow.
- **L5 exact comp-check idea:** ∫₁² 3x² dx = 2³ − 1³ = 7 exactly with Fractions (polynomial antiderivative arithmetic); the wrong variant F(b) + F(a) gives 8 + 1 = 9 and is excluded. (Endpoints 1 and 2 are chosen so F(a) ≠ 0 — with a = 0 the wrong variant accidentally agrees for F = x³.)
- **Batch:** A — the analysis unlock: Taylor's integral remainder, Basel-by-integration proofs and all later integral-based arguments build on it.
- **Risks/notes:** Mathlib's declaration is the Part-2 (integral-of-derivative) form with a `DifferentiableAt` + `IntervalIntegrable (deriv f)` hypothesis pair; the app text should present the familiar continuous-f form and note Mathlib's hypotheses honestly. The Part-1 direction (antiderivative exists) is `Continuous.integral_hasStrictDerivAt` — cite as companion, not as the headline declaration.

### Rank 4 — Basel problem: ζ(2) = π²/6

- **Statement:** The sum 1 + 1/4 + 1/9 + 1/16 + … of the reciprocals of the squares equals π²/6 exactly.
- **Mathlib declaration:** `hasSum_zeta_two` — `Mathlib/NumberTheory/ZetaValues.lean:448`. Grep line: `theorem hasSum_zeta_two : HasSum (fun n : ℕ => (1 : ℝ) / (n : ℝ) ^ 2) (π ^ 2 / 6) := by`. Companion: `hasSum_zeta_four` (ζ(4) = π⁴/90) in the same file.
- **declaration_status:** `verified-at-fc4f59e`.
- **Sources opened:** Wikipedia "Basel problem" (Mengoli 1644, Euler 1735, value ≈ 1.644934, cotangent proof); Schiessl, arXiv 2303.07526 (Euler 1734/1735, independent sine-product proof).
- **Field:** Number theory (the zeta-function home; an Analysis placement is arguable — Number theory chosen because the candidate's graph value is as ζ(2), pairing with Rank 5). **Level 3** — undergraduate series; Euler's original argument needs care to make rigorous.
- **Edges:**
  - → MN-THM-000014 Divergence of Harmonic Series — *related*: the p = 1 series diverges, the p = 2 series converges to a closed form; the pair brackets the p-series story.
  - → Cycle 23 Squeeze Theorem — *prerequisite on the elementary proof route*: squeezing between cotangent bounds is how the classical rigorous proof closes.
  - → MN-THM-000012 Binomial Theorem — *prerequisite on Euler's cot proof route*: the cotangent partial-fraction argument expands via binomial-type identities. Both proof-route edges are labelled route-dependent.
- **Attribution:** posed by Pietro Mengoli, 1644; solved by Leonhard Euler, 1735.
- **L5 exact comp-check idea:** compute the partial sum Σ_{n≤1000} 1/n² as an exact Fraction and trap the tail with 1/(N+1) < Σ_{n>N} 1/n² < 1/N (telescoping bounds, integer-verifiable), giving ζ(2) in an interval of width ~10⁻⁶; with Archimedes' exact bounds 223/71 < π < 22/7, π²/6 ∈ (1.64415…, 1.64625…) while the wrong variant π²/5 > 1.97298… is excluded exactly.
- **Batch:** A — pairs with Rank 5 (the Euler product at s = 2 evaluates to this number).
- **Risks/notes:** `HasSum` over ℕ includes the n = 0 term (1/0² = 0 in Lean's convention), so the sum is the usual one; app text should write Σ_{n≥1}. Do not present ζ(4) = π⁴/90 as part of this candidate — it is a companion declaration for a possible later micro-admission.

### Rank 5 — Euler's product formula for ζ(s)

- **Statement:** For Re(s) > 1, the zeta function ζ(s) = Σ 1/nˢ equals the product over all primes of 1/(1 − p^(−s)) — the primes generate the integers inside the zeta function.
- **Mathlib declaration:** `riemannZeta_eulerProduct` — `Mathlib/NumberTheory/EulerProduct/DirichletLSeries.lean:104`. Grep line: `theorem riemannZeta_eulerProduct (hs : 1 < s.re) :` — conclusion: the finite products ∏_{p < n} (1 − (p:ℂ)^(−s))⁻¹ tend to `riemannZeta s`. Companions: `riemannZeta_eulerProduct_hasProd` (:91), `riemannZeta_eulerProduct_tprod` (:98).
- **declaration_status:** `verified-at-fc4f59e`.
- **Sources opened:** Wikipedia "Euler product" (Re(s) > 1 product, zeta special case, Euler attribution); Hughes LMS notes (Lemma 1.1, Euler 1737, proof = unique factorisation + geometric series).
- **Field:** Number theory. **Level 4** — complex Dirichlet series; the bridge between ζ and the primes.
- **Edges:**
  - → MN-THM-000005 Fundamental Theorem of Arithmetic — *prerequisite*: unique factorisation is the engine of the product expansion (verified in the opened Hughes proof).
  - → MN-THM-000010 Sum of a Geometric Series — *prerequisite*: each local factor (1 − p^(−s))⁻¹ is a geometric series.
  - → MN-THM-000001 Infinitude of Primes — *related*: the product ranges over all primes; Euclid's theorem is what makes the index set infinite.
- **Attribution:** Leonhard Euler, 1737.
- **L5 exact comp-check idea:** at s = 2, compute the finite product ∏_{p≤100} (1 − p^(−2))⁻¹ as an exact Fraction (≈ 1.64195) and bound the missing factor: ∏_{p>100} (1 − p^(−2))⁻¹ ≤ ∏_{n>100} (1 − 1/n²)⁻¹ = 101/100 exactly (telescoping), so ζ(2) is trapped between the partial product and 1.01× it, consistent with π²/6; the wrong variant omitting the p = 2 factor multiplies by 3/4 (≈ 1.23146) and falls outside the trap.
- **Batch:** A — with Rank 4 it makes ζ(2) computable two ways; it is also the conceptual prerequisite for Rank 2's L-series and Rank 7's Euler route.
- **Risks/notes:** the declaration is the `Tendsto` (limit of finite products) form over `primesBelow n`, for complex s with 1 < Re(s); the `HasProd`/`tprod` companions are the cleaner "infinite product" phrasings — cite all three, headline the limit form. This candidate is about the product identity only; it says nothing about ζ's zeros and must not be worded to suggest anything about the Riemann Hypothesis.

### Rank 6 — Bertrand's postulate

- **Statement:** For every n ≥ 1 there is always a prime p with n < p ≤ 2n — the primes never thin out completely.
- **Mathlib declaration:** `Nat.exists_prime_lt_and_le_two_mul` — `Mathlib/NumberTheory/Bertrand.lean:225`. Grep line: `theorem exists_prime_lt_and_le_two_mul (n : ℕ) (hn0 : n ≠ 0) :` — conclusion `∃ p, Nat.Prime p ∧ n < p ∧ p ≤ 2 * n`.
- **declaration_status:** `verified-at-fc4f59e`.
- **Sources opened:** Wikipedia "Proof of Bertrand's postulate" (Bertrand 1845 conjecture, Chebyshev first proof, Erdős 1932 central-binomial proof); Nielsen "Bertrand's postulate" (statement, Chebyshev/Erdős, ∏ p ≤ 4ⁿ lemma).
- **Field:** Number theory. **Level 3** — elementary statement, undergraduate proof (binomial-coefficient estimates).
- **Edges:**
  - → MN-THM-000012 Binomial Theorem — *prerequisite*: Erdős's elementary proof estimates the central binomial coefficient (verified in both opened sources).
  - → Rank 8 (Chebyshev's bound) — *prerequisite*: the ∏_{p≤n} p ≤ 4ⁿ bound is the key lemma (verified in the opened Nielsen exposition and Chapman notes).
- **Attribution:** conjectured by Joseph Bertrand, 1845; first proved by Pafnuty Chebyshev; elementary proof by Paul Erdős, 1932.
- **L5 exact comp-check idea:** witness n = 100 → p = 101 ∈ (100, 200] by exact integer primality check, and verify the statement for all n ≤ 1000 by sieve; the wrong variant "there is always a prime in (n, n + 10]" fails at n = 114 — the next prime after 114 is 127 > 124 (verified exactly).
- **Batch:** A.
- **Risks/notes:** Mathlib's form allows p = 2n endpoint inclusion (p ≤ 2n) and requires n ≠ 0; for n = 1 the witness is p = 2. The classical statement is usually n < p < 2n for n > 1 — equivalent, but app text should match Mathlib's ≤ form or note the equivalence. "Postulate" is a historical name for a proved theorem; the app must not imply it is unproved.

### Rank 7 — Divergence of the sum of the reciprocals of the primes

- **Statement:** The sum 1/2 + 1/3 + 1/5 + 1/7 + 1/11 + … over all primes grows without bound — it diverges, even though the primes thin out.
- **Mathlib declaration:** `not_summable_one_div_on_primes` — `Mathlib/NumberTheory/SumPrimeReciprocals.lean:102`. Grep line: `theorem not_summable_one_div_on_primes :` — conclusion `¬ Summable (indicator {p | p.Prime} (fun n ↦ (1:ℝ)/n))`. Companion: `Nat.Primes.not_summable_one_div` (:124).
- **declaration_status:** `verified-at-fc4f59e`.
- **Sources opened:** Wikipedia "Divergence of the sum of the reciprocals of the primes" (Euler 1737, strengthens Euclid + Oresme, Mertens 1874); Conrad (UConn) "The Infinitude of the Primes" (Euler product proof, Corollary 3.2).
- **Field:** Number theory. **Level 3** — undergraduate; Euler's product argument is elementary once the product is in hand.
- **Edges:**
  - → MN-THM-000014 Divergence of Harmonic Series — *prerequisite*: Euler's argument compares the prime product against the diverging harmonic sum.
  - → Rank 5 (Euler's product formula) — *prerequisite on the Euler route*: the 1737 proof reads divergence off the product ∏ (1 − 1/p)⁻¹.
  - → MN-THM-000001 Infinitude of Primes — *generalises*: divergence of Σ1/p implies infinitely many primes, strictly strengthening Euclid.
- **Attribution:** Leonhard Euler, 1737.
- **L5 exact comp-check idea:** compute Σ_{p≤100} 1/p as an exact Fraction (≈ 1.80282 > 1.8) and Σ_{p≤1000} 1/p > 2 (exact, ≈ 2.19808), showing growth past fixed thresholds; contrast with the convergent Σ1/p² < 1 (partial sum p ≤ 100 is ≈ 0.45043, plus tail < 1/100, so < 1 exactly) — the wrong variant "Σ1/p converges like Σ1/p²" is excluded by the threshold crossings. L5 shows unbounded growth past chosen bounds, not divergence in full.
- **Batch:** A.
- **Risks/notes:** the declaration is a non-summability statement about an indicator function — a contrapositive-flavoured form; app text should state the positive "partial sums grow beyond any bound" version and note the equivalence. No Mertens-strength rate (log log x) is claimed; Mathlib's declaration gives divergence only.

### Rank 8 — Chebyshev's bound θ(x) ≤ (log 4)x

- **Statement:** The sum of log p over all primes p ≤ x is at most (log 4)·x — equivalently, the product of all primes up to x never exceeds 4ˣ.
- **Mathlib declaration:** `Chebyshev.theta_le_log4_mul_x` — `Mathlib/NumberTheory/Chebyshev.lean:190`. Grep line: `theorem theta_le_log4_mul_x {x : ℝ} (hx : 0 ≤ x) : θ x ≤ log 4 * x := by` (file header, line 33: "`Chebyshev.theta_le_log4_mul_x` gives Chebyshev's upper bound on `θ`").
- **declaration_status:** `verified-at-fc4f59e`.
- **Sources opened:** Chapman (Exeter) "Bertrand's postulate" (ϑ(n) ≤ n·log 4 by binomial induction); Shoup Ch. 5 (Theorem 5.6: ϑ(x) < 2(log 2)x, i.e. ∏ p < 4ˣ; Theorems 5.1/5.7 context).
- **Field:** Number theory. **Level 3** — undergraduate analytic NT, elementary proof.
- **Edges:**
  - → MN-THM-000012 Binomial Theorem — *prerequisite*: the proof bounds the primorial via the central binomial coefficient (verified in the opened Chapman proof).
  - → MN-THM-000001 Infinitude of Primes — *related*: θ bounds are quantitative refinements of prime distribution beyond mere infinitude.
- **Attribution:** Pafnuty Chebyshev (1850s prime-distribution memoirs; the θ(x) = O(x) bounds of 1852).
- **L5 exact comp-check idea:** integer form — the primorial 2·3·5·7 = 210 ≤ 4¹⁰ = 1,048,576 exactly, which is θ(10) ≤ 10·log 4 without floating point; the wrong variant θ(x) ≤ x/2 fails at x = 10 since θ(10) = log 210 ≈ 5.347 > 5 (exact: 210 > e⁵ ⟺ 210² > e¹⁰, and e < 2.72 gives e¹⁰ < 2.72¹⁰ < 210² — integer/Fraction-verifiable).
- **Batch:** A — co-admitted with Ranks 1 and 6, whose elementary routes use it.
- **Risks/notes:** this is the upper θ bound only; Mathlib also has lower-bound material in the same file, but the candidate is the single clean declaration above. Attribution date "1852" is the standard dating of Chebyshev's second memoir; the opened sources establish Chebyshev's authorship and the bound, and the queue does not lean on the exact year. The constant log 4 is not sharp (the PNT says θ(x) ~ x) — app text should say so, which is exactly the honest bridge to Rank 1.

### Rank 9 — Law of quadratic reciprocity

- **Statement:** For distinct odd primes p and q, whether p is a square modulo q and whether q is a square modulo p are linked by a sign depending only on p and q mod 4: (p/q)(q/p) = (−1)^((p−1)(q−1)/4).
- **Mathlib declaration:** `legendreSym.quadratic_reciprocity` — `Mathlib/NumberTheory/LegendreSymbol/QuadraticReciprocity.lean:107`. Grep line: `theorem quadratic_reciprocity (hp : p ≠ 2) (hq : q ≠ 2) (hpq : p ≠ q) :` — conclusion `legendreSym q p * legendreSym p q = (-1) ^ (p / 2 * (q / 2))` (natural-number division). Companion: `quadratic_reciprocity'` (:123, ratio form allowing p = q); Jacobi form `jacobiSym.quadratic_reciprocity` (JacobiSymbol.lean:423).
- **declaration_status:** `verified-at-fc4f59e`.
- **Sources opened:** Wikipedia "Quadratic reciprocity" (standard statement, Gauss 1801 first proof, Euler/Legendre conjectured); Stanford PBC notes (both statement forms, Eisenstein proof, worked example).
- **Field:** Number theory. **Level 3** — undergraduate algebra/NT; the statement needs Legendre symbols, the proof is a course highlight.
- **Edges:**
  - → MN-THM-000008 Fermat's Little Theorem — *prerequisite*: Euler's criterion (a^((p−1)/2) ≡ (a/p)) is Fermat's little theorem at work, and is how Legendre symbols are computed.
  - → MN-THM-000017 Wilson's Theorem — *related*: both are mod-p square/factorial tools; Wilson underlies the (−1)-is-a-square-mod-p fact that feeds Rank 10.
- **Attribution:** conjectured by Euler and Legendre; first proved by Carl Friedrich Gauss (Disquisitiones Arithmeticae, 1801).
- **L5 exact comp-check idea:** compute Legendre symbols exactly via Euler's criterion (pow(a, (p−1)/2, p)) and verify (p/q)(q/p) = (−1)^((p/2)(q/2)) for all odd prime pairs p, q ≤ 1000 (verified in preparation); the wrong variant "the product is always +1" fails at p = 3, q = 7: (7/3) = +1, (3/7) = −1, product −1.
- **Batch:** B — opens the classical-NT run (Ranks 9–12).
- **Risks/notes:** statement-form trap — Mathlib writes the exponent with natural-number division `p / 2 * (q / 2)`, which equals ((p−1)/2)((q−1)/2) only because p, q are odd; app text must use the (p−1)(q−1)/4 form and note the equivalence. The prime hypotheses are `Fact p.Prime`-style instance arguments in the file's variables — the coordinator should confirm how the model records instance-implicit hypotheses. The supplementary laws ((−1/p), (2/p)) are separate declarations, not part of this candidate.

### Rank 10 — Sum of two squares theorem

- **Statement:** A natural number n can be written as x² + y² exactly when every prime factor of n that is 3 mod 4 occurs to an even power.
- **Mathlib declaration:** `Nat.eq_sq_add_sq_iff` — `Mathlib/NumberTheory/SumTwoSquares.lean:212`. Grep line: `theorem Nat.eq_sq_add_sq_iff {n : ℕ} :` — conclusion `(∃ x y, n = x^2 + y^2) ↔ ∀ q ∈ n.primeFactors, q % 4 = 3 → Even (padicValNat q n)`. Prime form: `Nat.Prime.sq_add_sq` (:36, p % 4 ≠ 3 → ∃ a b, a^2 + b^2 = p).
- **declaration_status:** `verified-at-fc4f59e`.
- **Sources opened:** Wikipedia "Fermat's theorem on sums of two squares" (prime form, general even-exponent form, Girard 1625, Fermat 1640 letter, Euler descent proof 1747–49); Neary slides (Fermat statement, Euler 1747, Dedekind Gaussian-integer proofs using Fermat's little theorem, Zagier 1990).
- **Field:** Number theory. **Level 3** — undergraduate NT.
- **Edges:**
  - → MN-THM-000017 Wilson's Theorem and MN-THM-000008 Fermat's Little Theorem — *prerequisite*: the key step is that −1 is a square mod p for p ≡ 1 (mod 4), proved from Wilson/Fermat-little machinery.
  - → MN-THM-000022 Well-Ordering Principle — *prerequisite*: Euler's original proof is infinite descent (least-counterexample), verified in both opened sources.
  - → Rank 9 (quadratic reciprocity) — *related*: reciprocity also decides when −1 and other residues are squares; the Gaussian-integer route uses unique factorisation in ℤ[i] (concept edge, not an existing theorem).
- **Attribution:** general observation by Albert Girard, 1625; prime form stated by Pierre de Fermat in his letter to Mersenne, 25 December 1640; first proof by Leonhard Euler (announced 1747/1749, published 1752–1755).
- **L5 exact comp-check idea:** 65 = 8² + 1² = 7² + 4² exactly (two representations, integer check), and 21 = 3·7 fails: exhaustive integer search over a, b ≤ 4 finds no a² + b² = 21, matching the odd exponent of 3 — the wrong variant "every n with a prime factor 1 mod 4 is a sum of two squares" dies on 21.
- **Batch:** B — before Rank 11, whose classical proof builds on the same squares machinery.
- **Risks/notes:** the iff form quantifies over `n.primeFactors` with `padicValNat` — app text should present the prime form (p = x² + y² iff p = 2 or p ≡ 1 mod 4) as the headline and the general iff as the full statement. n = 0 edge: 0 = 0² + 0², and the iff holds vacuously; harmless but worth a footnote.

### Rank 11 — Lagrange's four-square theorem

- **Statement:** Every non-negative integer is a sum of four squares of integers (zeros allowed).
- **Mathlib declaration:** `Nat.sum_four_squares` — `Mathlib/NumberTheory/SumFourSquares.lean:202`. Grep line: `theorem sum_four_squares (n : ℕ) : ∃ a b c d : ℕ, a ^ 2 + b ^ 2 + c ^ 2 + d ^ 2 = n := by`.
- **declaration_status:** `verified-at-fc4f59e`.
- **Sources opened:** Wikipedia "Lagrange's four-square theorem" (Lagrange 1770, Bachet 1621 conjecture, classical proof: Euler identity + pigeonhole + least-m descent); Gardner ETSU §19 (Theorem 19.1, Bachet 1621, Euler product lemma + 1 + x² + y² ≡ 0 mod p step, Lagrange 1770, Euler 1773).
- **Field:** Number theory. **Level 3** — undergraduate NT; the descent proof is a course centrepiece.
- **Edges:**
  - → Rank 10 (sum of two squares) — *prerequisite (builds on)*: the same squares-closure/descent machinery; admitted earlier in the same batch.
  - → MN-THM-000005 Fundamental Theorem of Arithmetic — *prerequisite*: Euler's identity reduces the theorem to primes via multiplicativity.
  - → MN-THM-000011 Pigeonhole Principle — *prerequisite*: the classical proof finds a² + b² + 1 ≡ 0 (mod p) by pigeonhole (verified in the opened Wikipedia proof).
  - → MN-THM-000022 Well-Ordering Principle — *prerequisite*: the least-m descent step.
- **Attribution:** stated by Claude Gaspard Bachet, 1621 (Bachet's conjecture); proved by Joseph-Louis Lagrange, 1770, using Euler's results.
- **L5 exact comp-check idea:** verify representations for all n ≤ 100 by exact integer search (e.g. 7 = 2² + 1² + 1² + 1²), and kill the wrong variant "three squares always suffice" at n = 7: exhaustive search over a, b, c ≤ 2 finds no a² + b² + c² = 7 (verified exactly; 7 is the smallest failure, matching Legendre's three-square theorem).
- **Batch:** B.
- **Risks/notes:** Mathlib's form uses natural-number squares (a, b, c, d : ℕ) — equivalent to the integer form since signs vanish under squaring; app text should say so. The theorem is sometimes called "Bachet's conjecture" — historical name for a proved result; do not word it as open.

### Rank 12 — Fermat's Last Theorem for n = 4

- **Statement:** There are no positive integers a, b, c with a⁴ + b⁴ = c⁴ — Fermat's Last Theorem holds for exponent 4.
- **Mathlib declaration:** `fermatLastTheoremFour` — `Mathlib/NumberTheory/FLT/Four.lean:266`. Grep line: `theorem fermatLastTheoremFour : FermatLastTheoremFor 4 := by`. Stronger companion: `not_fermat_42` (:256, a⁴ + b⁴ ≠ c²). `FermatLastTheoremFor` is defined at `FLT/Basic.lean:54`; the general `FermatLastTheorem` (:62) is only a `def` — **no proof term exists in Mathlib at fc4f59e**.
- **declaration_status:** `verified-at-fc4f59e`.
- **Sources opened:** Wikipedia "Fermat's Last Theorem" (Fermat's own n = 4 descent proof via right-triangle areas, x⁴ + y⁴ = z² form; Frénicle 1676, Euler 1738); Gardner ETSU §17 (Theorem 17.1, least-z² descent, Lemma 16.3 triple parametrisation, Lemma 16.2 coprime squares).
- **Field:** Number theory. **Level 3** — undergraduate NT; infinite descent at its most famous.
- **Edges:**
  - → MN-THM-000004 Pythagorean Theorem — *prerequisite*: the proof turns a⁴ + b⁴ = c² into a Pythagorean triple (a², b², c) and parametrises it.
  - → MN-THM-000022 Well-Ordering Principle — *prerequisite*: infinite descent is least-solution contradiction (verified in the opened ETSU proof).
  - → MN-THM-000005 Fundamental Theorem of Arithmetic — *prerequisite*: coprime factors of a square are squares (Lemma 16.2 route).
  - → Pythagorean-triples classification (reserve) — *prerequisite in the standard proof*: the primitive-triple parametrisation (m² − n², 2mn) is Lemma 16.3 of the opened proof; the classification declaration exists at fc4f59e (reserve list) but is not itself ranked this round.
- **Attribution:** Pierre de Fermat (c. 1640s; his proof published posthumously in the 1670 Arithmetica).
- **L5 exact comp-check idea:** bounded exact search — for all a, b ≤ 100, a⁴ + b⁴ is never a perfect square (integer square-root check), witnessing the stronger `not_fermat_42` form; the wrong variant with exponent 2 fails immediately: 3² + 4² = 5². L5 is a bounded witness, not a proof — the app must present it as such.
- **Batch:** B.
- **Risks/notes:** **critical wording risk** — this candidate is exponent 4 only. Mathlib has no general FLT proof (only the definition and the n = 3, n = 4 cases; `fermatLastTheoremThree` at FLT/Three.lean:751 is on the reserve list). App text must never imply MATHNET holds the general theorem; Wiles's 1994/95 proof is literature context from the opened Wikipedia source, not a Mathlib declaration. The headline declaration is the c⁴ form; the stronger c² form (`not_fermat_42`) is what Fermat's descent actually proves — cite both.

### Rank 13 — Taylor's theorem (Lagrange remainder)

- **Statement:** A smooth function equals its Taylor polynomial plus a remainder term of the form f^(n+1)(ξ)/(n+1)! · (x − x₀)^(n+1) for some ξ between x₀ and x — so polynomial approximations come with exact error control.
- **Mathlib declaration:** `taylor_mean_remainder_lagrange` — `Mathlib/Analysis/Calculus/Taylor.lean:330`. Grep line: `theorem taylor_mean_remainder_lagrange {f : ℝ → ℝ} {x x₀ : ℝ} {n : ℕ} (hx : x₀ ≠ x)` — conclusion: ∃ x' ∈ uIoo x₀ x, f x − taylorWithinEval … = iteratedDerivWithin (n+1) f … x' · (x − x₀)^(n+1)/(n+1)!. Cleaner companion: `taylor_mean_remainder_lagrange_iteratedDeriv` (:348, ContDiffOn (n+1) form).
- **declaration_status:** `verified-at-fc4f59e`.
- **Sources opened:** Wikipedia "Taylor's theorem" (Taylor 1715, Gregory 1671 precursor, Lagrange remainder form, MVT/Cauchy-MVT proofs, eˣ example); Bary-Soroker & Leher arXiv:0801.1271 (Lagrange's classical formula, proof-route taxonomy).
- **Field:** Analysis. **Level 3** — undergraduate analysis; the remainder is where rigour bites.
- **Edges:**
  - → Cycle 23 Mean Value Theorem and Rolle's Theorem — *prerequisite*: the Lagrange remainder is proved via the Cauchy MVT, and is the MVT itself when n = 0 (verified in the opened Wikipedia proof).
- **Attribution:** Brook Taylor, 1715 (an earlier version mentioned by James Gregory, 1671); the remainder form is named for Joseph-Louis Lagrange.
- **L5 exact comp-check idea:** for e¹ with n = 1: e = 1 + 1 + e^ξ/2 with ξ ∈ (0, 1), so e > 2 exactly (remainder positive); the wrong variant with a negative remainder would force e < 2, excluded by the exact series bound e > 1 + 1 + 1/2 = 5/2 (Fraction arithmetic on the exponential series). Stronger: n = 4 polynomial 65/24 ≈ 2.70833 plus remainder e^ξ/120 ∈ (1/120, e/120) traps e in a Fraction interval using e < 2.72 (exact series bound).
- **Batch:** B — the first analysis theorem that spends Cycle 23's MVT/Rolle capital.
- **Risks/notes:** Mathlib's headline form uses `iteratedDerivWithin` on a set with `taylorWithinEval`; the `..._iteratedDeriv` companion (ContDiffOn) is closer to textbook form — cite both, headline the :330 declaration. The ξ existence is over `uIoo` (unordered interval) — app text should say "some ξ strictly between". Taylor *series* convergence (analyticity) is a different claim and is not part of this candidate.

### Rank 14 — Exponential limit eᵗ = lim (1 + t/n)ⁿ

- **Statement:** For any fixed real t, (1 + t/n)ⁿ tends to eᵗ as n grows — compound interest with ever-finer compounding converges to continuous growth.
- **Mathlib declaration:** `Real.tendsto_one_add_div_pow_exp` — `Mathlib/Analysis/SpecialFunctions/Complex/LogBounds.lean:444`. Grep line: `lemma tendsto_one_add_div_pow_exp (t : ℝ) :` — conclusion `Tendsto (fun n ↦ (1 + t / n) ^ n) atTop (𝓝 (exp t))`. Complex form at :366. Series companion: `expSeries_div_hasSum_exp` (Analysis/Normed/Algebra/Exponential.lean:639) — near-definitional for `NormedSpace.exp`, so the limit form is the theorem-shaped candidate.
- **declaration_status:** `verified-at-fc4f59e`.
- **Sources opened:** Clinical Biostats "The Exponential Limit (1+x/n)^n" (theorem for all real x; binomial + geometric-tail proof); Tam "Exponential Function Product Rule" (limit exists via binomial expansion, geometric-sum bound, monotone convergence); MacTutor "The number e" (Bernoulli 1683, Euler 1748 — opened to ground attribution).
- **Field:** Analysis. **Level 2** — high-school/early-undergraduate; the binomial-expansion proof is accessible, the statement is famous.
- **Edges:**
  - → MN-THM-000012 Binomial Theorem — *prerequisite*: both opened proofs expand (1 + t/n)ⁿ by the binomial theorem.
  - → MN-THM-000010 Sum of a Geometric Series — *prerequisite*: the tail bound is a geometric-sum estimate (verified in the opened Tam proof).
  - → MN-THM-000024 Completeness of Real Numbers — *prerequisite*: monotone convergence of the increasing sequence.
  - → Cycle 23 Squeeze Theorem — *prerequisite*: the two-sided squeeze closes the limit.
- **Attribution:** Jacob Bernoulli, 1683 (the (1 + 1/n)ⁿ compound-interest limit, shown to lie between 2 and 3); Leonhard Euler, 1748 (Introductio — e as this limit, unified with the series).
- **L5 exact comp-check idea:** (1 + 1/10)¹⁰ = (11/10)¹⁰ as an exact Fraction, with the sequence increasing (binomial comparison, exact), trapping e from below; the wrong variant "(1 + 2/n)ⁿ → e" fails: (1 + 2/10)¹⁰ = (6/5)¹⁰ ≈ 6.19174 > 2.71875 > e (exact series bound e < 1 + 1 + 1/2 + 1/6 + (1/24)(5/4) = 2.71875), and the sequence increases, so its limit exceeds e — in fact it is e².
- **Batch:** B.
- **Risks/notes:** Mathlib's `exp` is defined by the power series, so this limit is a genuine theorem about that definition, not a definition in disguise — app text should make the direction clear (series-defined exp equals the compound-interest limit). The declaration is a `lemma` in LogBounds.lean, not a headline `theorem` — status is unaffected (declaration verified), but the coordinator may prefer citing the complex form as companion.

### Rank 15 — Heine–Cantor theorem

- **Statement:** A continuous function on a compact set is automatically uniformly continuous — one δ works for the whole domain at once.
- **Mathlib declaration:** `IsCompact.uniformContinuousOn_of_continuous` — `Mathlib/Topology/UniformSpace/HeineCantor.lean:50`. Grep line: `theorem IsCompact.uniformContinuousOn_of_continuous {s : Set α} {f : α → β} (hs : IsCompact s)` — with `ContinuousOn f s` giving `UniformContinuousOn f s`. The file's doc comment names it the Heine-Cantor theorem.
- **declaration_status:** `verified-at-fc4f59e`.
- **Sources opened:** Wikipedia "Heine–Cantor theorem" (metric-space statement, Heine + Cantor naming, finite-subcover proof); Clinical Biostats "Proof of Heine-Cantor" (sequential proof via Heine–Borel + Bolzano–Weierstrass; Lebesgue-number proof; worked examples); MacTutor Heine biography (Dirichlet 1862 lectures first proof, Heine 1872 — opened to ground attribution).
- **Field:** Analysis. **Level 3** — undergraduate real analysis.
- **Edges:**
  - → MN-THM-000026 Bolzano–Weierstrass Theorem — *prerequisite on the sequential route*: the ℝ proof argues by contradiction from bad pairs and sequential compactness (verified in the opened Clinical Biostats proof); Mathlib's route is compactness/Lebesgue-number, so the edge is route-dependent.
  - → Cycle 23 Extreme Value Theorem — *related*: same compactness family (continuous-on-compact behaves well).
  - → MN-THM-000024 Completeness of Real Numbers — *prerequisite*: compactness of closed bounded intervals rests on completeness.
- **Attribution:** Eduard Heine, 1872 (first proof in Dirichlet's 1862 lectures, published 1904); the compact/metric-space form is named jointly for Heine and Georg Cantor.
- **L5 exact comp-check idea:** √x on [0, 1] is uniformly continuous with δ = ε²: |√x − √y|² ≤ |x − y| is Fraction-verifiable on rational grids (squaring keeps it exact); the wrong variant "continuous on (0, 1] suffices" fails for 1/x: at x = 1/10, y = 1/11, |x − y| = 1/110 exactly while |1/x − 1/y| = 1 — and the gap 1/(n(n+1)) shrinks while the f-gap stays 1.
- **Batch:** B.
- **Risks/notes:** Mathlib's form is for uniform spaces (α, β general), with compactness of the domain set as hypothesis — app text should present the metric/interval form and note the generality. Heine–Borel (compact ⟺ closed + bounded in ℝⁿ) is a different theorem and is not claimed here.

### Rank 16 — Banach fixed-point theorem

- **Statement:** A contraction (a map that shrinks all distances by a factor q < 1) on a complete metric space has exactly one fixed point, and iterating the map from any starting point converges to it.
- **Mathlib declaration:** `ContractingWith.exists_fixedPoint` — `Mathlib/Topology/MetricSpace/Contracting.lean:97`. Grep line: `theorem exists_fixedPoint (hf : ContractingWith K f) (x : α) (hx : edist x (f x) ≠ ∞) :` — conclusion: ∃ y, IsFixedPt f y, the iterates tend to y, with a geometric error bound. The doc comment names it the Banach fixed-point theorem. Metric-space `fixedPoint` API follows in the same file (~:250s).
- **declaration_status:** `verified-at-fc4f59e`.
- **Sources opened:** Wikipedia "Banach fixed-point theorem" (Banach 1922, uniqueness + convergence, geometric-series Cauchy bound, Picard–Lindelöf); Waterloo PMATH351 Ch. 6 (Theorem 6.4, cⁿ/(1 − c) bound, completeness gives the limit, cos x example).
- **Field:** Analysis. **Level 4** — metric-space analysis; the gateway to ODE existence theory.
- **Edges:**
  - → MN-THM-000024 Completeness of Real Numbers — *prerequisite*: completeness (Cauchy sequences converge) is the hypothesis that makes the limit exist — in general form, CompleteSpace.
  - → MN-THM-000010 Sum of a Geometric Series — *prerequisite*: the error bound qⁿ/(1 − q) is a geometric tail (verified in both opened proofs).
- **Attribution:** Stefan Banach, 1922 (Fundamenta Mathematicae).
- **L5 exact comp-check idea:** f(x) = x/2 + 1 on ℚ: iterates from 0 are exact Fractions 0, 1, 3/2, 7/4, 15/8, … with error 2 − xₙ = 1/2^(n−1) exactly, converging to the fixed point 2; the wrong variant with contraction constant K = 1 fails — the translation x ↦ x + 1 has no fixed point at all, and x ↦ −x + 2 (K = 1) has a fixed point its iterates never approach.
- **Batch:** B.
- **Risks/notes:** Mathlib's headline form is in an extended-metric setting with the side condition `edist x (f x) ≠ ∞` and completeness supplied by section variables; app text should present the ordinary metric-space statement and flag the side condition as vacuous for genuine metric spaces. Uniqueness is part of the package (the `fixedPoint` API) — the exists-form gives existence + convergence; the coordinator should record uniqueness from the companion API, not over-claim it from :97 alone.

### Rank 17 — Lagrange's theorem (group theory)

- **Statement:** In a finite group, the order of any subgroup divides the order of the group.
- **Mathlib declaration:** `Subgroup.card_subgroup_dvd_card` — `Mathlib/GroupTheory/Coset/Card.lean:72`. Grep line: `theorem card_subgroup_dvd_card (s : Subgroup α) : Nat.card s ∣ Nat.card α := by` (file header, line 14: "`Subgroup.card_subgroup_dvd_card`: Lagrange's theorem (for multiplicative groups)"). Companion: `card_eq_card_quotient_mul_card_subgroup` (:56, |G| = [G:H]·|H|).
- **declaration_status:** `verified-at-fc4f59e`.
- **Sources opened:** Wikipedia "Lagrange's theorem (group theory)" (coset-partition proof; Fermat-little/Euler corollaries; A₄ converse counterexample; Lagrange 1771 → Gauss 1801 → Cauchy 1844 → Jordan 1861 history); UCL MATH0007 (Theorem 4.2, Corollary 4.2 element order, Corollary 4.4 Fermat's Little Theorem as corollary).
- **Field:** Algebra & series. **Level 2** — early undergraduate algebra; the coset proof is short and visual.
- **Edges:**
  - → MN-THM-000008 Fermat's Little Theorem — *generalises*: Fermat's little theorem is the corollary for the group (ℤ/p)ˣ (verified in the opened UCL Corollary 4.4).
  - → MN-THM-000019 Euler's Totient Theorem — *generalises*: Euler's theorem is the corollary for (ℤ/n)ˣ.
  - No strong prerequisite among existing theorems: the proof is cosets partitioning the group with each coset in bijection with H — a concept edge (cosets, bijection counting). The pigeonhole principle is *not* claimed as a prerequisite; that would overstate the dependence.
- **Attribution:** Joseph-Louis Lagrange, 1771 (permutation/polynomial special case); the general form was reached via Gauss (1801, (ℤ/p)ˣ case), Cauchy (1844, S_n) and Jordan (1861, permutation groups). Lagrange did not prove the general statement — the app text must say so.
- **L5 exact comp-check idea:** in S₃ (6 elements, exact permutation arithmetic), enumerate subgroups and check each order divides 6; the wrong variant (the converse — "every divisor of |G| is the order of some subgroup") fails for A₄: |A₄| = 12, 6 divides 12, but A₄ has no subgroup of order 6 (counterexample verified in the opened Wikipedia source; brute-force checkable over the 12 even permutations).
- **Batch:** C.
- **Risks/notes:** `Nat.card` form — for infinite groups both sides are 0 and divisibility is vacuous; app text should state the finite-group version. Additive-group version exists separately; headline the multiplicative declaration.

### Rank 18 — Fundamental theorem of algebra

- **Statement:** Every non-constant polynomial with complex coefficients has a complex root — ℂ is algebraically closed.
- **Mathlib declaration:** `Complex.exists_root` — `Mathlib/Analysis/Complex/Polynomial/Basic.lean:37`. Grep line: `theorem exists_root {f : ℂ[X]} (hf : 0 < degree f) : ∃ z : ℂ, IsRoot f z := by`. Companion: instance `Complex.isAlgClosed` (:52).
- **declaration_status:** `verified-at-fc4f59e`.
- **Sources opened:** Wikipedia "Fundamental theorem of algebra" (d'Alembert 1746, Gauss 1799 + Ostrowski 1920 gap-fill, Argand 1806 first rigorous proof; no purely algebraic proof — needs IVT/continuity; Axler/EVT proof); nLab (all proofs need Dedekind completeness; real-closed route via IVT; Bolzano–Weierstrass min-|f| proof).
- **Field:** Algebra & series. **Level 3** — undergraduate; the statement is algebra, every proof borrows analysis — which is the teaching point.
- **Edges:**
  - → MN-THM-000024 Completeness of Real Numbers — *prerequisite*: every proof uses Dedekind completeness of ℝ (verified in the opened nLab analysis).
  - → MN-THM-000016 Intermediate Value Theorem — *prerequisite on the real-closed route*: odd-degree real polynomials have real roots via IVT.
  - → MN-THM-000026 Bolzano–Weierstrass Theorem / Cycle 23 Extreme Value Theorem — *prerequisite on the min-modulus route*: |p| attains its minimum on a closed disk (verified in both opened sources).
  - → MN-THM-000020 Rational Root Theorem — *generalises*: root existence for all complex polynomials, where the rational-root theorem only constrains rational roots.
- **Attribution:** Carl Friedrich Gauss, 1799 (first accepted proof; its topological gap was filled by Ostrowski in 1920); first rigorous proof by Jean-Robert Argand, 1806.
- **L5 exact comp-check idea:** Gaussian-rational arithmetic: (1 + i)² − 2(1 + i) + 2 = 0 exactly, exhibiting a root of x² − 2x + 2; the wrong variant "every real polynomial has a real root" fails for x² + 1: for every rational x, x² + 1 ≥ 1 > 0 exactly.
- **Batch:** C.
- **Risks/notes:** hypothesis is `0 < degree f` (degree in ℕ∞-style WithBot form) — app text: "non-constant". The name collision with MN-THM-000005 (Fundamental Theorem of *Arithmetic*) must be disambiguated in app text every time. Do not claim a purely algebraic proof exists — the opened sources establish the opposite.

### Rank 19 — Cayley–Hamilton theorem

- **Statement:** Every square matrix satisfies its own characteristic equation: if p(λ) = det(λI − A), then p(A) = 0.
- **Mathlib declaration:** `Matrix.aeval_self_charpoly` — `Mathlib/LinearAlgebra/Matrix/Charpoly/Basic.lean:222`. Grep line: `theorem aeval_self_charpoly (M : Matrix n n R) : aeval M M.charpoly = 0 := by`. Linear-map form: `LinearMap.aeval_self_charpoly` (LinearAlgebra/Charpoly/Basic.lean:86).
- **declaration_status:** `verified-at-fc4f59e`.
- **Sources opened:** Wikipedia "Cayley–Hamilton theorem" (commutative-ring statement, Hamilton 1853 special case, Cayley 1858, Frobenius 1878 general proof, 2×2 worked example); Lancaster MATH220 §6.A (Theorem 6.2, 3×3 verification, det(A − xI) sign convention).
- **Field:** Algebra & series. **Level 3** — undergraduate linear algebra.
- **Edges:**
  - → MN-THM-000020 Rational Root Theorem — *related*: both are polynomial-evaluation results; neither proof needs the other, so no prerequisite is claimed. Concept edges: characteristic polynomial, determinant (concepts, not existing theorems).
- **Attribution:** William Rowan Hamilton, 1853 (quaternion special case) and Arthur Cayley, 1858 (statement for small matrices, 2×2 proof); first general proof by Ferdinand Georg Frobenius, 1878.
- **L5 exact comp-check idea:** exact integer matrix arithmetic: A = [[1,2],[3,4]] has charpoly λ² − 5λ − 2 and A² − 5A − 2I = 0 entry-by-entry; the wrong variant for diag(1, 2) with polynomial (x − 1)(x − 3) evaluates to diag(0, −1) ≠ 0 (entry (2,2): (2−1)(2−3) = −1), so the wrong polynomial is excluded exactly.
- **Batch:** C.
- **Risks/notes:** sign-convention trap — Mathlib's `charpoly` is det(XI − M) (monic); some textbooks use det(A − xI), differing by (−1)ⁿ; both annihilate A, but app text must fix one convention and say which. The theorem holds over any commutative ring in Mathlib's form; app text can present ℝ/ℂ matrices and note the generality.

### Rank 20 — Rank–nullity theorem

- **Statement:** For a linear map T from a finite-dimensional space V, rank(T) + nullity(T) = dim V — the dimensions of image and kernel add up to the dimension of the domain.
- **Mathlib declaration:** `LinearMap.finrank_range_add_finrank_ker` — `Mathlib/LinearAlgebra/FiniteDimensional/Lemmas.lean:173`. Grep line: `theorem finrank_range_add_finrank_ker [Module.Finite K V] (f : V →ₗ[K] V₂) :` — conclusion `finrank K (range f) + finrank K (ker f) = finrank K V`.
- **declaration_status:** `verified-at-fc4f59e`.
- **Sources opened:** Wikipedia "Rank–nullity theorem" (statement, matrix form, Steinitz-exchange proof, injectivity ⟺ surjectivity corollary, no discoverer credited); Dartmouth §4.2 (Theorem 4.2.1, kernel-basis-extension proof, worked example T(f) = f″ + f′ on P₃(ℝ)).
- **Field:** Algebra & series. **Level 2** — early undergraduate linear algebra.
- **Edges:**
  - Concept edges only (basis, dimension, Steinitz exchange — verified in both opened proofs). No existing MATHNET theorem is a genuine prerequisite; none is claimed. This honesty is deliberate: forcing a theorem edge here would be decoration, not dependency.
- **Attribution:** unknown — a standard textbook theorem; neither opened source credits a single discoverer (stated e.g. as Theorem 3.22 in Axler, *Linear Algebra Done Right*).
- **L5 exact comp-check idea:** explicit integer matrix, e.g. T: ℚ³ → ℚ², (x, y, z) ↦ (x + y, y + z): rank 2, kernel spanned by (1, −1, 1) so nullity 1, and 2 + 1 = 3 = dim domain — all exact rational row-reduction; the wrong variant "rank + nullity = number of rows" gives 2 ≠ 3 and fails.
- **Batch:** C.
- **Risks/notes:** Mathlib's form carries `[Module.Finite K V]` and rank-nullity/strong-rank-condition variables from the section — over a field these are automatic; app text should state the field/finite-dimensional version. `finrank` is the natural-number dimension; the cardinal `rank` version is a different declaration family.

### Rank 21 — Schröder–Bernstein theorem

- **Statement:** If there is an injection from A into B and an injection from B into A, then there is a bijection between A and B — mutual embeddability means equal size.
- **Mathlib declaration:** `Function.Embedding.antisymm` — `Mathlib/SetTheory/Cardinal/SchroederBernstein.lean:97`. Grep line: `theorem antisymm : (α ↪ β) → (β ↪ α) → Nonempty (α ≃ β)` (namespaces Function > Embedding). Companion: `schroeder_bernstein` (injective-functions form) just above in the same file.
- **declaration_status:** `verified-at-fc4f59e`.
- **Sources opened:** Wikipedia "Schröder–Bernstein theorem" (statement, König chain proof, Cantor 1887 statement / Dedekind 1887 unpublished proof / Bernstein 1898 published proof / Schröder's flawed 1898 proof, no AC needed); Bogomolny cut-the-knot (lemma-iteration proof).
- **Field:** Set theory & logic. **Level 2** — early undergraduate; the statement needs only injections/bijections, the proof is a beautiful construction.
- **Edges:**
  - → MN-THM-000013 Cantor's Theorem — *related*: both compare cardinal sizes; the Schröder–Bernstein proof is independent of Cantor's diagonal argument, so no prerequisite is claimed.
- **Attribution:** stated by Georg Cantor, 1887; first proof by Richard Dedekind, 1887 (unpublished); first published proof by Felix Bernstein, 1898. Ernst Schröder's 1898 proof was flawed (shown by Korselt) — app text must not credit Schröder with a correct proof; the name is historical.
- **L5 exact comp-check idea:** finite brute force: for 3-element sets A, B, enumerate all functions exactly and confirm injections both ways yield a bijection; the wrong variant with only one injection fails — B = {a, b} injects into A = {1, 2, 3} but no bijection exists (counting, exact). Infinite-flavoured exact instance: the standard h: [0,1] → [0,1) (x/2 on {2^(−k)}, x elsewhere) restricted to rationals is a bijection ℚ∩[0,1] → ℚ∩[0,1), checkable exactly on Fraction grids.
- **Batch:** C.
- **Risks/notes:** the declaration concludes `Nonempty (α ≃ β)` — existence of an equivalence, not a constructed one; app text should present existence. Name order varies (Cantor–Bernstein–Schröder); the queue title uses the common short form and the attribution paragraph carries the honest history.

### Rank 22 — Thales' theorem

- **Statement:** An angle inscribed in a semicircle is a right angle: if AC is a diameter of a circle and B is any other point on the circle, then angle ABC is 90°.
- **Mathlib declaration:** `EuclideanGeometry.Sphere.angle_eq_pi_div_two_iff_mem_sphere_of_isDiameter` — `Mathlib/Geometry/Euclidean/Angle/Sphere.lean:79`. Grep line: `theorem angle_eq_pi_div_two_iff_mem_sphere_of_isDiameter {p₁ p₂ p₃ : P} {s : Sphere P}` — conclusion `∠ p₁ p₂ p₃ = π / 2 ↔ p₂ ∈ s` given `IsDiameter`. Alias `thales_theorem` at :104.
- **declaration_status:** `verified-at-fc4f59e`.
- **Sources opened:** Wikipedia "Thales's theorem" (statement, Euclid III.31, traditional Thales attribution with no surviving writing, angle-sum proof, dot-product proof, converse); AMSI "Circle Geometry" (semicircle statement, isosceles + angle-sum proof, "traditionally ascribed to Thales", converse via rectangle diagonals).
- **Field:** Geometry. **Level 1** — elementary; school geometry with a classical pedigree.
- **Edges:**
  - → MN-THM-000009 Sum of Angles of a Triangle — *prerequisite*: the classical proof adds the isosceles base angles using the 180° angle sum (verified in both opened proofs).
  - → MN-THM-000004 Pythagorean Theorem — *related*: the inner-product proof shows the dot product vanishes via length-squared (Pythagoras in vector form, verified in the opened Wikipedia proofs 2/4).
- **Attribution:** traditional attribution to Thales of Miletus (early 6th century BC; no writing of his survives); earliest surviving proof is Euclid, *Elements* Book III, Proposition 31 (c. 300 BC).
- **L5 exact comp-check idea:** diameter endpoints (−1, 0), (1, 0) and B = (3/5, 4/5) on the unit circle: vectors (8/5, 4/5) and (−2/5, 4/5) have dot product −16/25 + 16/25 = 0 exactly (Fractions), so the angle is right; the wrong variant with B = (0, 2) off the circle gives dot product (1, 2)·(−1, 2) = 3 ≠ 0.
- **Batch:** C — the queue's Level-1 geometry anchor; could be pulled forward into any batch needing an elementary geometry entry.
- **Risks/notes:** Mathlib's form is an iff (angle = π/2 ⟺ point on sphere, given the diameter pair) in a general Euclidean space — it proves Thales and its converse together; app text should present the forward direction as the theorem and the converse as the bonus. Angle is the unsigned `∠` (0 to π); the right-angle value is π/2.

---

## Reserve — declaration verified at fc4f59e, not ranked this round

These have exact Mathlib declarations (grep evidence in `grep-evidence.txt`) but no full source dossiers yet; they are **not** candidates until the ≥2-opened-sources bar is met. Listed so Cycle 24+ planning can see the bench.

| Reserve item | Declaration (fc4f59e) | Why held |
|---|---|---|
| Prime Number Theorem for arithmetic progressions | `Nat.isEquivalent_card_prime_modEq` — WeakPNT.lean:166 | Cycle 25 headline candidate; needs its own dossier (equidistribution form) |
| Fermat's Last Theorem for n = 3 | `fermatLastTheoremThree` — FLT/Three.lean:751 | Natural pairing with Rank 12; held to keep the FLT story honest and single |
| Zorn's lemma | `exists_maximal_of_chains_bounded` — Order/Zorn.lean:76 | Set-theory bench; equivalence-with-AC framing needs careful sourcing |
| Pythagorean triples classification | `Int.PythagoreanTriple.classified` / `coprime_classification` — PythagoreanTriples.lean:516 | **Exists** at fc4f59e (the task guessed "likely absent" — grep says otherwise); prerequisite for Rank 12's standard proof; strong Cycle 24 pull-forward candidate |
| Law of cosines | `EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_sub_two_mul_dist_mul_dist_mul_cos_angle` — Triangle.lean:240 (alias `law_cos` :251) | Geometry bench behind Thales (Rank 22) |
| Weierstrass M-test | `tendstoUniformlyOn_tsum` — Normed/Group/FunctionSeries.lean:31 | Analysis bench; natural successor to Rank 15 |
| Cauchy condensation test | `summable_condensed_iff_of_nonneg` — Analysis/PSeries.lean:231 | Series bench |
| Integral test | `Analysis/SumIntegralComparisons.lean` (e.g. `AntitoneOn.integrableOn_Ioi_zero_of_summable` :312) | **Exists** at fc4f59e; series bench (an erroneous "absent" echo line in the grep file was corrected against the raw output) |
| Weighted AM–GM (general n) | `Real.geom_mean_le_arith_mean_weighted` — MeanInequalities.lean:128 | Genuine generalisation of MN-THM-000015 (2-variable AM–GM) but overlaps it; admit only with explicit distinct-record rationale |
| Exponential series eˣ = Σ xⁿ/n! | `expSeries_div_hasSum_exp` — Normed/Algebra/Exponential.lean:639 | Near-definitional for Mathlib's exp; Rank 14's limit form is the theorem-shaped choice |

## Deferred — no declaration at fc4f59e (with grep evidence)

Full grep commands and raw outputs are in `grep-evidence.txt`; summaries here.

1. **Riemann Hypothesis** — deferred permanently under the task hard rule (treated as unproven; never a candidate). Grep evidence: `RiemannHypothesis` across Mathlib returns only the definition `def RiemannHypothesis` at `NumberTheory/LSeries/RiemannZeta.lean:185`; there is no proof term. See the conflict flag in the header.
2. **Prime Number Theorem with classical error term** (π(x) = Li(x) + O(x e^(−c√log x)) form) — no such declaration found; WeakPNT.lean provides asymptotic `~[atTop]` forms only. The asymptotic PNT is Rank 1; the error-term form is deferred until Mathlib formalises it.
3. **Euler's planar formula V − E + F = 2** — no declaration. Grep for `Planar` in `Combinatorics/SimpleGraph/` returns only a doc mention (`Coloring/Vertex.lean:51`, "* Planar graphs"); Mathlib at fc4f59e has no planar-graph/Euler-formula theorem. This is why the ranked queue has no Combinatorics entry — stated plainly rather than padded.
4. **Euclid VI.31** (similar figures on the sides of a right triangle) — re-confirmed: no declaration (Geometry greps for the similar-figures/Pythagoras-generalisation form are empty; the closest declarations are the already-admitted angle/right-angle forms). Remains deferred, consistent with its existing `target-queue.json` rank-2 unverified entry.
5. **Fermat's Last Theorem, general case (all n ≥ 3)** — only `def FermatLastTheorem` (FLT/Basic.lean:62) and the reduction `FermatLastTheorem.of_odd_primes`; no proof term. The n = 4 case is Rank 12; n = 3 is on the reserve bench. The general theorem must not be presented as held.
6. **De Morgan / set-algebra basics** — excluded by judgement, not by grep failure: the identities are definitional/trivial at the MATHNET bar (one-line `Iff` constructions, not theorem-shaped records). Recorded here so the exclusion is a decision, not an oversight.

## RH-adjacent findings at fc4f59e (what exists / what doesn't)

The task asked what RH-adjacent *proven* mathematics Mathlib actually holds at the pinned revision. Findings, all from `grep-evidence.txt`:

- **The full Prime Number Theorem exists** (`Nat.isEquivalent_primeCounting`, WeakPNT.lean:143) — contrary to the task's prior that Mathlib likely had only Chebyshev bounds. The file also carries ψ ~ x, θ ~ x, and the PNT for arithmetic progressions (:166). Mathlib's route is Wiener–Ikehara (per the file header), i.e. the Tauberian route that classically runs through ζ's non-vanishing on Re(s) = 1 — the proven landmark nearest to RH territory, and itself not RH.
- **ζ's Euler product exists** in limit, HasProd and tprod forms (DirichletLSeries.lean:91–104) for Re(s) > 1, and **Dirichlet's theorem** with its L-series machinery exists (PrimesInAP.lean:431).
- **ζ(2) and ζ(4) closed forms exist** (ZetaValues.lean:448 and companion).
- **Chebyshev's θ bound** θ(x) ≤ (log 4)x exists (Chebyshev.lean:190), as does **Σ1/p divergence** (SumPrimeReciprocals.lean:102).
- **What does not exist:** any RH proof term (definition only, RiemannZeta.lean:185); a classical error-term PNT; any declaration of ζ-zero-free regions beyond what the Wiener–Ikehara route packages internally. No candidate in this queue states or implies anything about the location of ζ's zeros beyond the proven PNT/Dirichlet content.

## Honest limits of this queue

- **L5 checks are witnesses, not proofs.** For asymptotic/infinitude statements (Ranks 1, 2, 7) an exact comp check can only verify instances and exclude wrong variants; the dossiers say so where it applies. The L5 layer's job is catching wrong statements, not replacing the L1–L4 evidence.
- **Edges are standard-proof edges.** Where Mathlib's formal proof takes a different route (e.g. PNT via Wiener–Ikehara rather than Chebyshev's elementary bounds; Heine–Cantor via Lebesgue numbers rather than Bolzano–Weierstrass), the dossier labels the edge route-dependent instead of pretending the formal proof uses the classical prerequisite.
- **Attribution dates trace to opened sources only.** Two dates needed extra opens (Bernoulli/Euler for Rank 14; Dirichlet/Heine for Rank 15) and got them (MacTutor). Rank 20's attribution is "unknown" because both opened sources credit nobody. Chebyshev's memoir year (Rank 8) is given as the standard dating with the caveat recorded in the dossier.
- **Field placement of Rank 4** (Basel) as Number theory rather than Analysis is a judgement call, recorded in the dossier; the coordinator may flip it without affecting any other record.
- **Combinatorics is empty** in the ranked 22 because its natural candidate (Euler planar formula) has no declaration at fc4f59e. The reserve/deferred sections show the bench honestly instead of padding the queue.
- **Source quality varies** (Wikipedia + university notes/textbooks/preprints; one textbook served from a mirror host, recorded in `source-notes.md`). All 46 opens were read for the specific claims cited; no claim in this queue rests on a search snippet.
- **The MEMORY.md/RH conflict** (header) is unresolved by WS-G and needs a coordinator decision. Nothing in this queue depends on it: at fc4f59e there is no RH declaration to admit under any reading.
