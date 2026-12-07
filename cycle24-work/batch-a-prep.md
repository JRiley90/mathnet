# MATHNET Batch A Admissions — Preparation Report (Cycle 24)

Prepared 7 Dec 2026 (read-only prep; no model/generator/prototype files touched).
Directive: Jake, 7 Dec 2026 ~5:57pm — add real proven theorems faster, in batches,
without lowering the bar. Queue source: cycle-23-log.md §13 item 7 (Batch A).

Mathlib pin for every declaration below: checkout
`lean-test/leantest/.lake/packages/mathlib` at fc4f59e577feb1a4956671bc04ac18aaaf8cd842.
All greps read-only; no Lean/lake/git executed. Line numbers are at the pin.
Admission-time pipeline runs (EXPECTED_DECLS additions, VerifyClassics, #print axioms)
remain subject to the usual go-ahead at admission.

## Summary table

| # | Candidate | Mathlib declaration (at pin) | Statement match | Sources (2 parties) | Verdict |
|---|---|---|---|---|---|
| 1 | Prime Number Theorem | `Nat.isEquivalent_primeCounting`, LSeries/WeakPNT.lean:143 | Exact (π(⌊x⌋₊) ~ x/log x) | Wikipedia + MIT 18.785 Lecture 16 | READY |
| 2 | Dirichlet's theorem (primes in AP) | `Nat.forall_exists_prime_gt_and_modEq`, LSeries/PrimesInAP.lean:463 (+ infinitude form :475, PNT-in-AP WeakPNT:166) | Exact | Wikipedia + MIT 18.785 Lecture 17 | READY |
| 3 | Fundamental Theorem of Calculus | `Continuous.deriv_integral` :664 + `intervalIntegral.integral_deriv_eq_sub` :1176, IntervalIntegral/FundThmCalculus.lean | Exact (FTC-2 in Lebesgue form) | Wikipedia + Kent State (White) | READY |
| 4 | Basel problem ζ(2)=π²/6 | `hasSum_zeta_two`, NumberTheory/ZetaValues.lean:448 | Exact (n=0 term is 0 by junk-value convention) | Wikipedia + Hassler–Hosseinkouchack (arXiv) | READY |
| 5 | Euler product for ζ | `riemannZeta_eulerProduct_hasProd`, EulerProduct/DirichletLSeries.lean:91 (+ tprod :98, finite-products :104) | Exact for Re s > 1 | Wikipedia + Hughes (Manchester LMS notes) | READY |
| 6 | Bertrand's postulate | `Nat.exists_prime_lt_and_le_two_mul`, NumberTheory/Bertrand.lean:225 | Exact (p ≤ 2n form) | Wikipedia + Univ. de Montréal text | READY |
| 7 | Divergence of Σ 1/p | `Nat.Primes.not_summable_one_div`, NumberTheory/SumPrimeReciprocals.lean:124 | Exact | Wikipedia + Conrad (UConn) | READY |
| 8 | Chebyshev bounds | `Chebyshev.theta_le_log4_mul_x` :190, `Chebyshev.psi_ge` :517, `Chebyshev.psi_le_const_mul_self` :484, NumberTheory/Chebyshev.lean | Same theorem family; constants weaker than Chebyshev's originals (must be stated plainly) | Broadbent et al. (arXiv) + Nonagon (memoir exposition) | READY (with constants honesty note) |

All eight candidates have an exact Mathlib declaration at the pin. No candidate is
blocked on a missing formalisation. The only statement-match caveats are FTC-2's
Lebesgue packaging (matches the modern standard form) and Chebyshev's constants.

## Recommended Increment 3 batch (6 theorems, then the deep pair)

Queue item 7 listed PNT first; Jake's speed directive favours front-loading the
six whose dossiers are lightest and whose edges interlock, so the graph gains
connected structure immediately. Recommended order:

1. **FTC** — independent Analysis win; edges to MVT + concepts only.
2. **Euler product** — edges to FTA + geometric series (both live).
3. **Basel** — ζ(2) value; text cross-refers the Euler product's s=2 case.
4. **Σ 1/p divergence** — edges to FTA; Erdős route is self-contained.
5. **Chebyshev bounds** — θ/ψ machinery record.
6. **Bertrand** — depends on the Chebyshev θ-bound (primorial ≤ 4^n form), so it lands after Chebyshev.

Then Increment 4 (deep pair): **PNT** and **Dirichlet** (with PNT-in-AP as
Dirichlet's strengthening companion). Their L2 architecture writing is the
heaviest (Wiener–Ikehara route), and both gain edges to the Chebyshev and
Euler-product records admitted in Increment 3.

Admission mechanics per theorem (unchanged bar): ≥2 literature source parties
opened live (below), declaration at pin (below), VerifyClassics example +
#print axioms with explicit VERIFY_MAX_AXIOMS bound, pipeline PASS + MN-VRF
mint, ONE regeneration per increment from the then-current base, Levels 0–4,
L5 check + self-test wrong variants (specs below), R28c glossary additions
(θ, ψ, π(x) counting-vs-constant distinction, ∫, ∏, ~[atTop] asymptotic
equivalence, Λ if used), PRE-FLIGHT, pack, Gemini verdict, upload, CI, deploy,
live check.

---

## 1. Prime Number Theorem

**Declaration:** `Nat.isEquivalent_primeCounting`,
Mathlib/NumberTheory/LSeries/WeakPNT.lean:143 (namespace Nat):

```lean
/-- **The prime number theorem**: the prime counting function satisfies `π x ~ x / Real.log x`. -/
theorem isEquivalent_primeCounting :
    (fun x : ℝ ↦ (primeCounting ⌊x⌋₊ : ℝ)) ~[atTop] fun x ↦ x / Real.log x
```

`primeCounting n` = number of primes ≤ n (PrimeCounting.lean:57,
`primeCounting' (n+1)`, `Nat.count Prime`). Companion forms in the same file:
`tendsto_psi_div_atTop` :84 (ψ x / x → 1), `isEquivalent_theta_id` :102
(θ ~ id) — the θ-form is proved first and the π-form derived from it
(`isEquivalent_primeCounting` proof uses `tendsto_theta_div_atTop`).

**Statement match:** exact. The real-variable floor form π(⌊x⌋₊) ~ x/log x is
the standard PNT; `~[atTop]` is asymptotic equivalence. No added conditions.

**Proof route in Mathlib:** Wiener–Ikehara Tauberian theorem
(LSeries/WienerIkehara.lean, adapted from the PrimeNumberTheoremAnd project)
applied to ζ'/ζ via nonvanishing of ζ on Re s = 1 — the Hadamard /
de la Vallée Poussin analytic route in Tauberian form. L2 must present this as
architecture (labelled), not a readable elementary proof.

**Sources (2 parties, opened live):**
- Wikipedia, "Prime number theorem" —
  https://en.wikipedia.org/wiki/Prime_number_theorem — π(x) = number of
  primes ≤ x, π(x) ~ x/log x (natural log); proved independently by
  Hadamard and de la Vallée Poussin, 1896; route: complex analysis extending
  Riemann (1859), key step ζ(1+it) ≠ 0. Conjectured: Legendre 1797/98
  (refined 1808), Gauss 1792/93.
- MIT 18.785 Number Theory I, Lecture 16 (Fall 2025) —
  https://math.mit.edu/classes/18.785/2025/LectureNotes16.pdf —
  π(x) = #{primes p ≤ x}, π(x) ∼ x/log x (∼ = ratio → 1); Hadamard and
  de la Vallée Poussin independently, 1896; route via ζ zeros (no zeros on
  Re s ≥ 1); notes the elementary Erdős–Selberg proofs (1940s) as separate.
  (Britannica and NIST DLMF pages cross-checked: agree on statement,
  conjecturers, and 1896 provers.)

**Credit:** conjectured by Legendre (1797/98) and Gauss (1792/93); proved
by Jacques Hadamard and Charles Jean de la Vallée Poussin, independently,
1896. Contributor records: Hadamard, de la Vallée Poussin (proof);
Legendre/Gauss in author_note.

**Edges / field / level:** Field: Number theory. Level 4.
- → MN-THM-000001 (Infinitude of Primes) `generalises` — PNT gives π(x)→∞ with exact rate.
- → Chebyshev bounds (Batch A #8) `depends_on` — traced in formalisation: π-form derived from θ ~ x (`tendsto_theta_div_atTop`); note must state elementary Chebyshev bounds alone do not suffice (θ ≍ x ≠ θ ~ x).
- → c-prime `uses_definition`; → c-limit `uses_definition` (asymptotic equivalence).
- No edge to RH (MN-THM-000032): PNT needs ζ≠0 on Re s = 1 only; RH would sharpen the error term (ψ(x) = x + O(√x log²x)) — state this in L2 text, do not draw a dependence edge.

**L5 spec:** sieve-exact π(x) for x ∈ {10²,…,10⁶}; assert π(10⁶) = 78498
(sieve result cross-checked against the known constant — catches sieve bugs);
ratio r(x) = π(x)·log x / x (float log, labelled tolerance): assert
0.9 < r(x) < 1.20 for x ≥ 1000 and |r(10⁶) − 1| < |r(10³) − 1| (finite-range
convergence direction). Wrong variants for --self-test: (a) constant 2
(2x/log x) — ratio bounds fail; (b) claim |r(x) − 1| < 0.05 for all x ≥ 1000 —
fails at x = 1000 (r ≈ 1.16), so the harness must catch it. Honesty label:
finite-range instance test of an asymptotic claim; does not prove the limit.

**Verdict:** READY.

---

## 2. Dirichlet's theorem on primes in arithmetic progressions

**Declarations:** Mathlib/NumberTheory/LSeries/PrimesInAP.lean (namespace Nat):
- `Nat.forall_exists_prime_gt_and_modEq` :463:
  `(n : ℕ) {q a : ℕ} (hq : q ≠ 0) (h : a.Coprime q) : ∃ p > n, p.Prime ∧ p ≡ a [MOD q]`
- `Nat.infinite_setOfPred_prime_and_modEq` :475:
  `{q a : ℕ} (hq : q ≠ 0) (h : a.Coprime q) : Set.Infinite {p : ℕ | p.Prime ∧ p ≡ a [MOD q]}`
- Strengthening (PNT in AP): `Nat.isEquivalent_card_prime_modEq`,
  LSeries/WeakPNT.lean:166 — π(x;q,a) ~ x/(φ(q)·log x); and
  `Nat.tendsto_card_prime_modEq_mul_log_div_atTop` :157.

**Statement match:** exact. Coprimality + q ≠ 0 are the classical hypotheses.
Deprecated aliases (`infinite_setOf_prime_and_eq_mod`, since 2026-07-09) must
not be used; current names above.

**Proof route in Mathlib:** Dirichlet characters + L-function nonvanishing at
s = 1 (PrimesInAP.lean residue-class L-function machinery,
`not_summable_residueClass_prime_div` :379 is the analytic heart) — Dirichlet's
own route in modern form. The PNT-in-AP strengthening comes via Wiener–Ikehara.

**Sources (2 parties, opened live):**
- Wikipedia, "Dirichlet's theorem on arithmetic progressions" —
  https://en.wikipedia.org/wiki/Dirichlet's_theorem_on_arithmetic_progressions
  — infinitely many primes ≡ a (mod d) for coprime a, d; Dirichlet, 1837;
  route: Dirichlet L-series, L(1,χ) ≠ 0 for non-trivial χ (Selberg's 1949
  elementary proof also noted). Conjectured by Legendre (general form);
  Euler had the a = 1 case in 1775.
- MIT 18.785 Number Theory I, Lecture 17 (Fall 2015) —
  https://math.mit.edu/classes/18.785/2015fa/LectureNotes17.pdf —
  Theorem 17.1 (Dirichlet 1837): gcd(a,m) = 1 ⟹ infinitely many primes
  p ≡ a mod m; route: characters isolate the class, log L(s,χ) analysis,
  L(1,χ) ≠ 0 key claim; notes Dirichlet proved more — equidistribution
  with Dirichlet density 1/φ(m) (weaker than PNT-in-AP natural density).

**Credit:** conjectured by Legendre (general form; Euler, a = 1 case,
1775); proved by Peter Gustav Lejeune Dirichlet, 1837.

**Statement-match detail:** Lean's ∀n ∃p>n form is equivalent to
infinitude (unbounded ⟺ infinite for subsets of ℕ). `hq : q ≠ 0` is
explicit in Lean where sources build in a positive modulus. Lean covers
a = 0, q = 1 (vacuous congruence) and unreduced a — encoding, not a
mathematical difference. The infinitude statement alone does not assert
equidistribution; the PNT-in-AP companion declaration supplies the
stronger form.

**Edges / field / level:** Field: Number theory. Level 4.
- → MN-THM-000001 `generalises` — infinitude in every coprime class.
- → MN-THM-000019 (Euler's Totient Theorem) `depends_on` — φ(q) counts the
  Dirichlet characters / unit group mod q; the PNT-in-AP constant is 1/φ(q).
  Note must state the traced role (character count), not the totient congruence itself.
- → c-prime `uses_definition`.
- Admission pattern: two formalisations (infinitude primary + PNT-in-AP
  strengthening), following the Rational Root two-FML precedent.

**L5 spec:** exact sieve counts: for (q,a) ∈ {(3,1),(3,2),(4,1),(4,3),(5,2),
(6,5),(10,3),(100,99)} count primes ≤ N with p ≡ a [MOD q] for N = 10³, 10⁴, 10⁵;
assert each count ≥ 5 at 10⁵, counts strictly increase with N, and every counted
p satisfies p % q = a % q and gcd(a,q) = 1. PNT-in-AP finite check: ratio
count·φ(q)·log N/N ∈ (0.75, 1.30) at N = 10⁵ for q ≤ 10 (float log, labelled;
margins to be confirmed at implementation). Wrong variants: (a) non-coprime
class (q=4, a=2): claim ≥ 2 primes — fails (only p = 2); (b) claim
count(3,1) > count(3,2) + 100 at 10⁵ — fails (counts are close). 

**Verdict:** READY.

---

## 3. Fundamental Theorem of Calculus

**Declarations:** Mathlib/MeasureTheory/Integral/IntervalIntegral/FundThmCalculus.lean:
- FTC-1: `Continuous.deriv_integral` :664:
  `(f : ℝ → E) (hf : Continuous f) (a b : ℝ) : deriv (fun u => ∫ x : ℝ in a..u, f x) b = f b`
  (also `Continuous.integral_hasStrictDerivAt` :656).
- FTC-2: `intervalIntegral.integral_deriv_eq_sub` :1176:
  `(hderiv : ∀ x ∈ [[a, b]], DifferentiableAt ℝ f x) (hint : IntervalIntegrable (deriv f) volume a b) : ∫ y in a..b, deriv f y = f b - f a`
  (also `intervalIntegral.integral_eq_sub_of_hasDerivAt` :1148).

**Statement match:** FTC-1 exact (continuous f; Lebesgue intervalIntegral
agrees with Riemann for continuous f). FTC-2 exact in its modern Lebesgue
form: differentiability everywhere on [[a,b]] + Lebesgue integrability of the
derivative. Hypothesis packaging differs from Riemann-course versions
(continuity of f′ not assumed; endpoint differentiability assumed) — L1/L2
must state the Lebesgue form plainly, with the continuous-derivative corollary
as the beginner-facing special case.

**Sources (2 parties, opened live):**
- Wikipedia, "Fundamental theorem of calculus" —
  https://en.wikipedia.org/wiki/Fundamental_theorem_of_calculus — Part 1:
  F(x)=∫ₐˣ f, F′(x)=f(x) for continuous f; Part 2 (Newton–Leibniz):
  ∫ₐᵇ f = F(b)−F(a) (Riemann form) plus the Lebesgue generalisation
  (derivative everywhere + Lebesgue integrable) matching Mathlib's FTC-2.
  History: first published proof (rudimentary geometric form) James Gregory
  1668; generalised by Barrow; Newton completed the theory, Leibniz
  systematised. Proof routes: Part 1 via mean value theorem for integrals +
  squeeze; Part 2 via partition telescoping + MVT.
- Donald L. White, Kent State MATH 12002 §4.4 slides —
  https://www.math.kent.edu/~white/12002-web/lecture53-slides.pdf — both
  parts for continuous f on [a,b]; Part 1 by min/max bounding + Squeeze
  Theorem; Part 2 because antiderivatives differ by a constant.

**Credit:** James Gregory 1668 (first published proof, geometric form);
Barrow generalised; Newton and Leibniz completed/systematised (Part 2 =
Newton–Leibniz theorem). Contributor records: Gregory, Barrow, Newton,
Leibniz (author_note distinguishes roles; do not flatten to "Newton–Leibniz"
alone — Gregory's priority is sourced).

**Edges / field / level:** Field: Analysis. Level 4.
- → MN-THM-000029 (Mean Value Theorem) `depends_on` — FTC-2's proof
  (antiderivatives differ by a constant / partition argument) rests on MVT;
  both source parties' routes use it. Traced.
- → c-cont `uses_definition`; → c-limit `uses_definition`.
- Two formalisations (FTC-1 + FTC-2), Rational Root precedent.

**L5 spec:** exact Fraction antiderivative values vs independent numeric
integration. For polynomials of degree 4–6 with small integer coefficients on
[0,1] and [−1,2]: exact value F(b)−F(a) as Fraction; Simpson's rule with
N = 2000 subintervals (float, labelled tolerance 1e-9 relative) must agree.
FTC-1 finite check: G(x) = numeric integral from a to x (Simpson); central
difference (G(x+h)−G(x−h))/(2h), h = 1e-3, must match f(x) within labelled
tolerance 1e-5 at sample points. Wrong variants: (a) F(a)−F(b) sign flip —
agreement fails; (b) FTC-1 claim derivative equals f(a) (wrong endpoint) —
fails at interior points. 

**Verdict:** READY.

---

## 4. Basel problem (ζ(2) = π²/6)

**Declaration:** `hasSum_zeta_two`, Mathlib/NumberTheory/ZetaValues.lean:448
(root namespace; section Examples):

```lean
theorem hasSum_zeta_two : HasSum (fun n : ℕ => (1 : ℝ) / (n : ℝ) ^ 2) (π ^ 2 / 6)
```

**Statement match:** exact. The sum runs over all naturals; the n = 0 term is
1/0² = 0 by Lean's division-by-zero convention, so the sum is Σ_{n≥1} 1/n².
L1 must state the n = 0 convention explicitly (junk-value honesty, cf. Rolle
deriv companion note). Mathlib proof route: Bernoulli polynomials / Fourier
(`hasSum_zeta_nat`, Bernoulli numbers) — not Euler's sine-product argument;
L2 presents Euler's route as history and the Fourier route as the formalised
proof, labelled as such.

**Sources (2 parties, opened live):**
- Wikipedia, "Basel problem" — https://en.wikipedia.org/wiki/Basel_problem —
  Σ 1/n² = π²/6 ≈ 1.644934; posed by Pietro Mengoli 1650; solved by Euler
  1734, read 5 Dec 1735; accepted proof 1741. Euler's route: compare x²
  coefficients of sin x/x (Taylor vs infinite product over roots); rigour
  completed later (Weierstrass factorisation; Fourier/Parseval routes).
- Hassler & Hosseinkouchack, "New Proofs of the Basel Problem using
  Stochastic Processes" (arXiv:2103.13249, 2021) —
  https://arxiv.org/pdf/2103.13249 — ζ(2) = π²/6; Mengoli posed (1650),
  Bernoulli popularised; Euler 1735 (presented 1734/35, printed 1740),
  second proof 1743 via arcsine expansion.

**Credit:** posed by Pietro Mengoli, 1650; proved by Leonhard Euler, 1735
(solved 1734; accepted proof 1741). Contributor records: Euler (proof),
Mengoli (poser, author_note).

**Edges / field / level:** Field: Analysis. Level 4.
- → c-limit `uses_definition` (HasSum = convergence to the value).
- No depends_on edge to the Euler product: Mathlib's proof is Fourier-analytic.
  L2 text cross-refers: with the Euler product admitted, ∏_p (1−p⁻²)⁻¹ = π²/6
  follows as the s = 2 identification — a corollary relationship, not a proof
  dependence. (Poincaré zero-edge precedent: honest isolation over invented edges.)

**L5 spec:** exact Fraction partial sums S_N = Σ_{n=1}^N 1/n² for N = 100,
1000, 2000. Assert S_N > 8/5 for N ≥ 100 (exact Fraction comparison);
S_N < π²/6 and π²/6 − S_N < 1/N (float π, labelled; the 1/N tail bound is
the exact telescoping bound Σ_{n>N} 1/n² < Σ 1/(n(n−1)) = 1/N). Wrong
variants: (a) π²/6 → π²/5 — upper-bound assertion fails; (b) claim S_N > π²/6
— fails. 

**Verdict:** READY.

---

## 5. Euler product for the Riemann zeta function

**Declarations:** Mathlib/NumberTheory/EulerProduct/DirichletLSeries.lean:
- `riemannZeta_eulerProduct_hasProd` :91:
  `(hs : 1 < s.re) : HasProd (fun p : Primes ↦ (1 - (p : ℂ) ^ (-s))⁻¹) (riemannZeta s)`
- `riemannZeta_eulerProduct_tprod` :98 (∏′ form).
- `riemannZeta_eulerProduct` :104 (finite partial products Tendsto form —
  the beginner-friendliest statement for L1/L2).

**Statement match:** exact for Re s > 1 (complex s, product over the Primes
subtype). Conditional convergence on Re s = 1 (s ≠ 1) is outside the Lean
statement — L2 may mention it as beyond-scope, never as covered.

**Sources (2 parties, opened live):**
- Wikipedia, "Proof of the Euler product formula for the Riemann zeta
  function" — https://en.wikipedia.org/wiki/Proof_of_the_Euler_product_formula_for_the_Riemann_zeta_function
  — ζ(s) = ∏_p 1/(1−p⁻ˢ), absolutely convergent for Re s > 1; Euler, 1737,
  *Variae observationes circa series infinitas*; routes: sieve-style removal
  of multiples, and geometric-series + FTA.
- Christopher Hughes, LMS Summer School lecture notes (Manchester, 2017) —
  https://personal.maths.manchester.ac.uk/jm/wiki/uploads/LMS/Hughes-lectures.pdf
  — Lemma 1.1: ζ(s) = ∏_p (1−p⁻ˢ)⁻¹ for Re s > 1; Euler discovered 1737;
  route: expand each factor as a geometric series, unique factorisation
  makes each n⁻ˢ appear once.

**Credit:** Leonhard Euler, 1737.

**Edges / field / level:** Field: Number theory. Level 3.
- → MN-THM-000005 (FTA) `depends_on` — unique factorisation is the engine;
  Mathlib's proof runs through complete multiplicativity of n ↦ n⁻ˢ.
  Traced.
- → MN-THM-000010 (Geometric Series) `proves_using` — each factor
  (1−p⁻ˢ)⁻¹ = Σ_k p^−ks. Traced (both source routes).
- → c-prime `uses_definition`; → c-limit `uses_definition` (HasProd).
- L2 note (no edge): the product also shows ζ(s) ≠ 0 for Re s > 1 — first
  step on the road to PNT/RH territory; RH record does not depend on it.

**L5 spec:** at s = 2 (exact Fractions): P_N = ∏_{p≤N} (1−p⁻²)⁻¹ for
N = 100, 1000; assert P_N increasing, P_1000 < π²/6 (float π labelled),
|P_1000 − π²/6| < |P_100 − π²/6|, and P_1000 within 0.01 of π²/6. Exact
mechanism check: ∏_{p≤7} (Σ_{k=0}^{12} p^−2k) equals Σ 1/n² over 7-smooth n
with each prime exponent ≤ 12 — exact Fraction equality (tests the FTA
mechanism, not just numerics). At s = 3: P_1000(3) ∈ (1.201, 1.203) (float
reference ζ(3) ≈ 1.2020569, labelled; no closed form claimed). Divergence
contrast at s = 1: P_1000(1) > 10 exact Fraction comparison (product blows
up as s → 1⁺). Wrong variants: (a) (1+p⁻²)⁻¹ factors — convergence assertions
fail; (b) product including composite factors — exact identity check fails.

**Verdict:** READY.

---

## 6. Bertrand's postulate

**Declaration:** `Nat.exists_prime_lt_and_le_two_mul`,
Mathlib/NumberTheory/Bertrand.lean:225 (namespace Nat):

```lean
/-- **Bertrand's Postulate**: For any positive natural number, there is a prime which is greater than it, but no more than twice as large. -/
theorem exists_prime_lt_and_le_two_mul (n : ℕ) (hn0 : n ≠ 0) :
    ∃ p, Nat.Prime p ∧ n < p ∧ p ≤ 2 * n
```

**Statement match:** exact. Literature usually states n < p < 2n for n > 1;
p ≤ 2n is equivalent there (2n composite) and additionally covers n = 1
(p = 2). Mathlib proof: Erdős's central-binomial route
(`bertrand_main_inequality`, `primorial_le_four_pow` at :187, small cases by
explicit prime list).

**Sources (2 parties, opened live):**
- Wikipedia, "Bertrand's postulate" —
  https://en.wikipedia.org/wiki/Bertrand%27s_postulate — prime p with
  n < p < 2n for n > 1 (stronger n < p < 2n−2 for n > 3 also stated);
  conjectured by Joseph Bertrand 1845 (verified to 3,000,000); proved by
  Chebyshev 1852; Erdős 1932 simpler proof via binomial coefficients and θ;
  Ramanujan 1919 via Gamma function.
- Université de Montréal, textbook Appendix 5A "Bertrand's postulate and
  beyond" — https://dms.umontreal.ca/~revealed/Appendix5A.pdf — prime
  between n and 2n for n ≥ 1; Bertrand conjectured 1845; proved by Chebyshev
  (dated 1850, the memoir); Erdős route via prime powers dividing C(2n,n)
  (Kummer), small n by explicit list.

**Credit:** conjectured by Joseph Bertrand, 1845; proved by Pafnuty
Chebyshev, 1852 (memoir 1850 — record both datings). Erdős 1932 elementary
proof is Mathlib's route (formalisation credit note, not proof credit).

**Edges / field / level:** Field: Number theory. Level 3.
- → MN-THM-000001 `generalises` — Bertrand implies infinitude.
- → MN-THM-000005 (FTA) `depends_on` — prime factorisation of the central
  binomial coefficient (Mathlib imports Data.Nat.Choose.Factorization).
  Traced.
- → Chebyshev bounds (Batch A #8) `depends_on` — traced: Mathlib's proof
  uses `primorial_le_four_pow` (primorial n ≤ 4^n), the primorial form of
  θ(n) ≤ n·log 4; classically Chebyshev proved Bertrand from his θ bounds
  (1852). Note states both.
- → c-prime `uses_definition`.

**L5 spec:** exact sieve: for every n in 1..10000, witness = least prime > n;
assert witness prime (trial-division cross-check on a deterministic sample)
and n < witness ≤ 2n. Assert at least two Bertrand primes for n ≥ 10
(strengthening sanity). Wrong variants: (a) strict p < 2n for all n ≥ 1 —
fails at n = 1; (b) p ≤ n + n/2 for all n — fails at n = 3 (next prime 5 > 4).
Both must be caught by --self-test.

**Verdict:** READY.

---

## 7. Divergence of Σ 1/p over primes

**Declaration:** `Nat.Primes.not_summable_one_div`,
Mathlib/NumberTheory/SumPrimeReciprocals.lean:124:

```lean
/-- The sum over the reciprocals of the primes diverges. -/
theorem Nat.Primes.not_summable_one_div : ¬ Summable (fun p : Nat.Primes ↦ (1 / p : ℝ))
```

Companions: `not_summable_one_div_on_primes` :102 (indicator form);
`Nat.Primes.summable_rpow` :128 (Σ p^r converges iff r < −1 — good L2 companion).

**Statement match:** exact. For positive terms, ¬Summable ⟺ partial sums
unbounded ⟺ Σ_p 1/p = ∞. Mathlib proof: Erdős's elementary smooth/rough
numbers counting proof (Proofs from THE BOOK, ch. 1 sixth proof), NOT
Euler's Euler-product argument — L2 presents Euler's route as history and
Erdős's as the formalised proof, labelled.

**Sources (2 parties, opened live):**
- Wikipedia, "Divergence of the sum of the reciprocals of the primes" —
  https://en.wikipedia.org/wiki/Divergence_of_the_sum_of_the_reciprocals_of_the_primes
  — Σ_p 1/p = ∞; Euler 1737, strengthening Euclid + Oresme; route: log of
  Euler product, −log(1−1/p) expansion isolates Σ1/p + bounded constant.
- Keith Conrad (UConn), "The Infinitude of the Primes" handout —
  https://kconrad.math.uconn.edu/math3240s20/handouts/infinitudeofprimes.pdf
  — Corollary 3.2: Σ 1/p diverges; Euler 1737; route: finite Euler product
  ≥ harmonic partial sums, logs, −log(1−1/p) < 1/p + 1/p², Σ1/p² converges.

**Credit:** Leonhard Euler, 1737. (Erdős: elementary proof route used by
Mathlib — formalisation-route note.)

**Edges / field / level:** Field: Number theory. Level 3.
- → MN-THM-000005 (FTA) `depends_on` — traced: Erdős counting proof rests on
  prime factorisation (smooth/rough decomposition; imports
  NumberTheory.SmoothNumbers).
- → MN-THM-000001 `generalises` — divergence implies infinitude (Euler's
  strengthening of Euclid, per both sources).
- → c-prime `uses_definition`.
- No edge to Euler product / harmonic divergence: those are Euler's
  historical route, not Mathlib's traced proof. L2 text explains Euler's
  route and names the Euler product + harmonic series as its ingredients
  (historical dependence, labelled as such).

**L5 spec:** exact Fraction partial sums S(N) = Σ_{p≤N} 1/p for
N = 10³, 10⁴, 10⁵. Assert S(10⁴) > 2 (exact; true value ≈ 2.48),
S(10⁵) > S(10⁴) + 1/10 (exact; true increment ≈ 0.22), S strictly increasing.
Contrast control: T(N) = Σ_{p≤N} 1/p² < 3/5 at N = 10⁵ (exact; limit ≈ 0.4522)
with shrinking increments — proves the harness can distinguish convergence
from divergence. Wrong variants: (a) claim S(10⁵) < 2 — fails; (b) claim
T(10⁵) > 1 — fails. Margins to be re-confirmed at implementation run.

**Verdict:** READY.

---

## 8. Chebyshev bounds

**Declarations:** Mathlib/NumberTheory/Chebyshev.lean (namespace Chebyshev):
- `Chebyshev.theta_le_log4_mul_x` :190: `{x : ℝ} (hx : 0 ≤ x) : θ x ≤ log 4 * x`
- `Chebyshev.psi_ge` :517: `(n : ℕ) : n * log 2 - log (n + 1) ≤ ψ n`
  (via `psi_eq_log_lcmUpto` + `two_pow_le_mul_lcmUpto`)
- `Chebyshev.psi_ge'` (real form): `(x - 1) * log 2 - log (x + 2) ≤ ψ x`
- `Chebyshev.psi_le_const_mul_self` :484: `{x : ℝ} (hx : 0 ≤ x) : ψ x ≤ (log 4 + 4) * x`
- `Chebyshev.psi_le` :472 (sharper upper: ψ x ≤ log 4 · x + 2√x·log x)
- `Chebyshev.theta_le_psi` :432; `abs_psi_sub_theta_le_sqrt_mul_log` :441
  (ψ − θ = O(√x log x), so θ ≍ x follows from the ψ bounds).

**Statement match:** same theorem family (explicit two-sided bounds proving
ψ, θ of exact order x), with weaker constants than Chebyshev's originals.
Chebyshev (1852): 0.92129x ≲ ψ(x) ≲ 1.1056x eventually (A = 0.921292…,
(6/5)A = 1.1056…). Mathlib: ψ lower asymptotic constant log 2 ≈ 0.693;
θ ≤ (log 4)x ≈ 1.386x (log 4 = 1.38629 is Erdős's 1932 all-x bound);
ψ ≤ (log 4 + 4)x ≈ 5.386x (crude packaging; `psi_le` is sharper).
Trade-off: Mathlib's bounds hold for ALL x ≥ 0 with no threshold.
**Admission honesty requirement:** the record must state plainly that
Mathlib's constants are the elementary log 2 / log 4 ones, weaker than
Chebyshev's original 0.92129 / 1.1056, and that the theorem admitted is
"ψ and θ are of exact order x, with explicit elementary constants" — the
Chebyshev-bounds theorem in its standard textbook form (cf. Apostol Thm 4.4
shape), not Chebyshev's sharpest 1852 constants.

**Sources (2 parties, opened live):**
- Broadbent, Kadiri, Lumley, Ng & Wilk, "Sharper bounds for the Chebyshev
  function θ(x)" (arXiv:2002.11068) — https://arxiv.org/html/2002.11068v1 —
  Chebyshev 1852: 0.9212 x/log x ≤ π(x) ≤ 1.1056 x/log x for large x;
  introduced θ, ψ; explicit bounds for x ≥ 30 with A = 0.9212…, (6/5)A =
  1.1055…; "Such bounds are now known as Chebyshev bounds"; tabulates
  Erdős 1932 ψ(x)/x ≤ 1.38629 for all x > 0.
- Nonagon Ex Libris, "Chebyshev's Mémoire sur les nombres premiers" —
  https://nonagon.org/ExLibris/chebyshevs-memoire-nombres-premiers — memoir
  of 1850; A = ½log2 + ⅓log3 + ⅕log5 − (1/30)log30 = 0.92129202293; two-sided
  ψ and θ bounds with log-correction terms; route: T(x) = log⌊x⌋! via
  Legendre + Stirling, S(x) = T(x)+T(x/30)−T(x/2)−T(x/3)−T(x/5), telescoping
  by 6s, then ψ → θ → π.

**Credit:** Pafnuty Chebyshev, 1852 (memoir 1850). No separate conjecturer;
Gauss/Legendre had guessed π(x) ≈ x/log x numerically (author_note).

**Edges / field / level:** Field: Number theory. Level 4.
- → MN-THM-000005 (FTA) `depends_on` — Legendre's formula (prime exponents
  in n!) / lcmUpto factorisation bounds drive both sides in Mathlib's proof.
  Traced.
- → c-prime `uses_definition`.
- Incoming: Bertrand → Chebyshev (primorial ≤ 4^n form); PNT → Chebyshev
  (θ-form vehicle, with the insufficiency note). New concept candidate:
  none required (θ/ψ are notation, glossary entries suffice; consider
  c-prime only).

**L5 spec:** exact integer forms (θ/ψ bounds via primorial/lcmUpto avoid
floats): assert primorial(n) ≤ 4^n for n ≤ 2000 (exact; equivalent to
θ(n) ≤ n·log 4); assert lcmUpto(n) ≥ 2^n for 7 ≤ n ≤ 300 (exact; equivalent
to ψ(n) ≥ n·log 2 via ψ(n) = log lcmUpto(n), matching
`psi_ge_of_seven_le`). Float-labelled extra: θ(x)/x ∈ (0.9, 1.01) at
x = 1000, 10000. Wrong variants: (a) primorial(n) ≤ 2^n — fails at n = 7
(210 > 128); (b) lcmUpto(n) ≥ 3^n — fails (lcmUpto(n) ≈ e^n < 3^n).

**Verdict:** READY (with the constants honesty note above as a hard
admission requirement).

---

## NQE Research Lab sourcing scope (read-only findings)

Question (Jake approved sourcing in principle 6 Dec 2026): which NQE results
8.1, 8.2.1, 8.2.2, 8.3.1, 8.3.2, 8.5, 8.6 have statements/proofs locatable in
Jake's Drive manuscripts, and what verification would each need before Lab
admission? (8.7 stays quarantined — not sourced, not detailed here.)

### Manuscripts located (Drive, read-only)

- **NQE — LIVING RESEARCH DOSSIER — CANONICAL CONSOLIDATED**
  (`1HqHZkWtw0agirTjxOvWDXtPoOjX9SVJ0XPokxirztHM`, 27 Nov 2026) — canonical
  core; §N-numbering (§N10 = 8.1, §N14 = 8.5, §N18 = 8.6).
- **NQE — Jensen Stability… Standalone Paper (26 Nov 2026)**
  (`1xXCI3OIY3FWKhY0yJlgATTqxiXByhnAgVDc7srayy_A`) — uses 8.x numbering
  directly (§8.1–§8.7); full statements + proofs in text. This is the
  cleanest sourcing target.
- Consolidated Reading Copy (`1M3JuNaW9tKUsqDwpJdpiFfdc59JyfTvEKDFBE_og2kU`),
  Reader's Summary, Consolidation Supplement, plus ~20 dated backups
  (all 25–27 Nov 2026) — backups not needed for sourcing.
- Verification scripts/logs are referenced as archived in Drive folders
  "NQE / CERTIFICATES AND EVIDENCE" and "SOURCE CODE AND SCRIPTS"
  (per Standalone Paper front matter); local completion records under
  ~/workspace/drive-cleanup/completion-programme-2026-11-25/nqe/.

### Per-item findings (Standalone Paper §8 structure; Dossier equivalents)

| Item | What it is | Statement + proof located? | Exact/computational verification on record | Lean bundle? |
|---|---|---|---|---|
| 8.1 | Theorem: finite Jensen stability on D_d for arbitrary maps into any normed space, explicit C_d (C₂≤18, C₃≤149) | Yes — Standalone §8.1 (statement), §8.2–§8.3 (proof), §8.4 (scope); Dossier §N10 | Random-function checks: verify_tree_extension.py, 400 trials/setting, worst ratios 2.68 (d=2), 4.07 (d=3) vs constants 18/149 | No |
| 8.2.1 | Lemma (inradius/circumradius of D_d: R = √((d−1)/d), ‖ρ−c‖₂² = Tr(ρ²) − 1/d) | Yes — Standalone §8.2 (first lemma) | Exact geometry (analytic); part of §8.2's "three exact geometric facts" | No |
| 8.2.2 | Lemma (signed barycentric coordinates; negative-mass bound S₋ ≤ M) | Yes — Standalone §8.2 (second lemma; simplex definition between the lemmas) | Exact analytic bound | No |
| 8.3.1 | Lemma (tree bound on a simplex: ‖e(y)‖ ≤ Δ · weighted tree depth) | Yes — Standalone §8.3 (first lemma) | Induction; checked against §8.3 proof text in §8.5 pass | No |
| 8.3.2 | Lemma (signed extension: ‖e(x)‖ ≤ S₊Δ + S₊‖e(y₊)‖ + S₋‖e(y₋)‖) | Yes — Standalone §8.3 (second lemma, proof in full) | Random-function checks (same verify_tree_extension.py run) | No |
| 8.5 | Theorem: sharpened general constant (M′ negative-mass lemma + Huffman tree factor τ_d; C₃ ≤ 25.28) | Yes — Standalone §8.5 (both lemmas + Table 2); Dossier §N14 | M′ derived twice (u-basis and ℝ^{N+1}), checked numerically; τ replacement checked against exact §8.3 text; constants table computed exactly (sharpen_cd.py) | No |
| 8.6 | Theorem: SIC-POVM sharpened constants C₂ ≤ 4, C₃ ≤ 9 (Hesse SIC for d=3, tetrahedron for d=2) | Yes — Standalone §8.6 (statement + full analytic proof, j-case evaluation); Dossier §N18 | "Independently re-derived and SymPy-verified (61/61 checks pass, script and log archived in NQE / CERTIFICATES AND EVIDENCE)" | No |

### Verification each item would need before Lab admission

Common to all seven (Lab rules from research-lab-spec.md §9 + Cycle 23
re-check discipline):
1. **Statement transcription + location pin**: statement copied from the
   Standalone Paper §8.x (governing text; Dossier §N equivalent noted),
   with the same part-level honesty as existing Lab items (constants "crude,
   not claimed sharp" where the manuscript says so).
2. **Independent re-verification pass** (Muse, fresh implementation —
   not re-running Jake's scripts alone): re-derive the exact arithmetic
   (8.5 constants table; 8.6 j-case evaluations m_j, τ values, exact
   fractions like 149/21, 56/9; 8.2.1 radius identities) in SymPy/Fractions
   from the statements, and re-run randomised inequality checks for
   8.1/8.3.2 with independent code. Manuscript status for every item is
   "checked within the 25–27 Nov passes; independent replication and
   specialist review not done" — Lab cards must say exactly that
   (`human_refereed: false`, AI-verification labelled as AI verification).
3. **No Lean claim**: no Lean bundles exist for any NQE item (dossier +
   standalone greps: no Lean formalisation). Lab chips must not imply Lean
   verification; computational status = "exact SymPy arithmetic +
   randomised numeric checks (AI-run)", per item.
4. **Guard wording ruling (Jake/Gemini decision needed)**: current R2/R17
   guards ban the token "NQE" and "Jensen stability" in Lab data/HTML.
   Admitting 8.1–8.6 under their real names requires an agreed wording
   change (e.g. allow "NQE" + theorem numbers 8.1–8.6 while 8.7 and its
   title stay banned), with break-proofs both ways. This is a ruling for
   Jake (open question #3 in research-lab-spec.md §9), not an agent decision.
5. **Granularity decision**: 8.2.1/8.2.2/8.3.1/8.3.2 are lemmas inside
   8.1's proof, not standalone theorems. Options: (a) admit 8.1 as one Lab
   item with the four lemmas as its proof parts (part-level honesty inside
   one card); (b) admit seven items mirroring the paper's numbering.
   Recommendation: (a) three items — 8.1 (with 8.2.1/8.2.2/8.3.1/8.3.2 as
   named proof parts), 8.5, 8.6 — matching how the manuscripts present them
   (8.5 sharpens 8.1's constant; 8.6 sharpens d=2,3 further). Jake decides.

Item-specific notes:
- **8.1**: the manuscript itself flags the constant as crude and the proof
  as circumventing (not answering) the continuity obstruction — Lab text
  must carry both. Randomised checks are evidence, not proof; the analytic
  proof is short enough for full independent re-derivation in the pass.
- **8.2.1/8.2.2**: pure exact geometry — cheapest to re-verify exactly
  (radius identities, barycentric coordinate formula, negative-mass bound
  M = (d²−1)(d−1) derivation).
- **8.3.1**: tree induction — re-verify the weighted-depth bound on random
  trees/weights exactly (Fractions) plus read the induction line by line.
- **8.3.2**: signed extension — algebra is exact; re-verify the S₊
  conversion identity symbolically.
- **8.5**: re-compute Table 2 exactly (M′ j-maxima, τ_d values, C_d table)
  from the lemma statements; manuscript claims exact computation
  (sharpen_cd.py) — independent recomputation is the check.
- **8.6**: strongest existing verification (independent re-derivation +
  SymPy 61/61, archived script/log). Still needs: fresh exact recomputation
  of the Hesse SIC identities (|⟨ψ_j|ψ_k⟩|² = 1/4, Σα = 1, m_j maxima,
  j-case table) and the d=2 tetrahedron case, plus the Zauner/SIC existence
  caveat stated (d=2,3 SICs exhibited explicitly, so no conjecture is
  assumed for the stated cases — verify the manuscript says this and the
  Lab card repeats it).

**Bottom line:** all seven items (8.1, 8.2.1, 8.2.2, 8.3.1, 8.3.2, 8.5, 8.6)
have full statements and proofs locatable in the Standalone Paper §8 (with
Dossier §N equivalents). None has a Lean bundle. Each needs the standard Lab
verification pass (independent exact recomputation + honest status labelling)
and two Jake rulings (guard wording; granularity) before admission. 8.7
remains quarantined and was not sourced.

---

## Admission notes (all candidates)

- **EXPECTED_DECLS / pipeline**: each admission adds its declaration(s) to
  VerifyClassics.lean + EXPECTED_DECLS with explicit per-declaration
  VERIFY_MAX_AXIOMS bounds (standard set {propext, Classical.choice,
  Quot.sound} expected; record actual #print axioms output at admission —
  do not pre-claim).
- **Glossary (R28c) additions needed**: θ(x), ψ(x) (Chebyshev functions),
  π(x) prime-counting vs π constant (explicit disambiguation entry),
  ∫ interval integral, ∏/∏′ product, ~[atTop] asymptotic equivalence,
  Λ (von Mangoldt) if PNT L2 uses it, φ(q) totient (check existing entry),
  HasSum/HasProd plain meanings, Re(s) (added Cycle 24 Inc 2 — verify
  present), ζ(s) (present). Every new symbol needs a model-occurring
  verbatim example.
- **Docs links (R22)**: slash-form mathlib4_docs URLs per declaration;
  WeakPNT/PrimesInAP/EulerProduct pages are recent Mathlib additions —
  verify docs pages exist at admission (fallback: GitHub permalink only,
  R22 home pattern as for Poincaré's Wanted home).
- **Levels**: sketches above are proposals; Gemini builds full Levels 0–4
  text per queue item 7, Muse verifies line by line (Cycle 23 F9 lesson:
  derived/stat-filled prose + coverage guards for every count/list named).
- **Geometry**: 34 → 40 nodes (Increment 3) → 42 (Increment 4). MN-BL-19
  routed bundling was queued for 35–40+ nodes (queue item 9) — Increment 3
  crosses that threshold; layout repair budget should be planned in the
  increment brief (narrow-layout crossings bound re-check at 40 nodes).
