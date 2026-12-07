# WS-G source notes — Cycle 24+ candidate queue

**Workstream:** WS-G (Cycle 24+ admissions candidate queue), MATHNET Cycle 23.
**Date of all opens:** 6 December 2026 (evening, ~10:13pm–10:16pm UTC).
**Method:** web search followed by `browser.open` on the returned result; the claims listed under each source were read in the fetched page text and checked against the candidate's statement/history/attribution needs. URLs below are copied verbatim from the search results that returned them — none reconstructed.
**Admission bar applied:** ≥2 independent live sources opened and read per candidate. "Independent party" means a different author/organisation, not merely a different URL.

Notes on URL forms (all verbatim as returned, recorded for honesty):

- Basel (Rank 4) and Fermat's Last Theorem (Rank 12) Wikipedia URLs carry `oldid=` revision parameters; the fetched text is the revision shown.
- Nielsen (Rank 6) URL is the `comment-page-1` variant of the blog post; the article text is present in the fetched page.
- Shoup (Rank 8) is the textbook chapter served from a mirror host (`nscpolteksby.ac.id`); the party is the Shoup textbook, the host is a mirror — recorded plainly.
- nLab (Rank 18) URL is a revision-diff URL (`/nlab/revision/diff/.../39`); the fetched text is the article content at that revision.
- One fetch failed: a Dokanchi FLT n=4 PDF at simonrs.com returned a firewall "Unauthorized Access" page. It is **not** cited anywhere; Rank 12's second source is the ETSU Gardner notes instead.

---

## Rank 1 — Prime Number Theorem

1. **Party:** Wikipedia. **Title:** "Prime number theorem".
   **URL:** https://en.wikipedia.org/wiki/Prime_number_theorem
   **Claims verified:** the asymptotic statement π(x) ~ x/log x; first proved by Hadamard and de la Vallée Poussin in 1896; equivalence with ψ(x) ~ x and θ(x) ~ x; Chebyshev's earlier bounds as history; the proof route via ζ(s) having no zeros on Re(s) = 1.
2. **Party:** Leiden University (Evertse, Analytic Number Theory lecture notes, Ch. 1).
   **Title:** "Analytic Number Theory" notes, Chapter 1.
   **URL:** https://pub.math.leidenuniv.nl/~evertsejh/ant18-1.pdf
   **Claims verified:** Theorem 1.1 states the PNT, credited to Hadamard and de la Vallée Poussin (1896); Legendre's 1798 conjecture; Chebyshev's 0.921–1.056 bounds; the Wiener–Ikehara route; Theorem 1.2 (PNT for arithmetic progressions). The notes also state the Riemann Hypothesis is a still-unproved conjecture — consistent with the WS-G hard rule; cited here only for that consistency, never as an RH claim.

## Rank 2 — Dirichlet's theorem on primes in arithmetic progressions

1. **Party:** Wikipedia. **Title:** "Dirichlet's theorem on arithmetic progressions".
   **URL:** https://en.wikipedia.org/wiki/Dirichlet's_theorem_on_arithmetic_progressions
   **Claims verified:** statement (coprime a, d ⇒ infinitely many primes in a + nd); proved by Dirichlet in 1837; proof idea via Dirichlet L-series; asymptotic proportion 1/φ(d); worked examples.
2. **Party:** MIT (Sutherland, 18.785 Lecture 18, Fall 2017).
   **Title:** "Dirichlet's theorem on primes in arithmetic progressions" (Lecture Notes 18).
   **URL:** https://math.mit.edu/classes/18.785/2017fa/LectureNotes18.pdf
   **Claims verified:** Theorem 18.1 (Dirichlet, 1837); equidistribution statement; Euler-product motivation; L(1, χ) ≠ 0 as the key step.

## Rank 3 — Fundamental Theorem of Calculus

1. **Party:** Wikipedia. **Title:** "Fundamental theorem of calculus".
   **URL:** https://en.wikipedia.org/wiki/Fundamental_theorem_of_calculus
   **Claims verified:** both parts (Part 1: antiderivatives exist; Part 2: ∫ₐᵇ f = F(b) − F(a)); history — James Gregory first published a rudimentary form, Isaac Barrow proved a generalised version, Newton completed the theory, Leibniz systematised it and gave the notation; the Part 2 proof uses the Mean Value Theorem.
2. **Party:** Encyclopedia of Mathematics. **Title:** "Newton-Leibniz formula".
   **URL:** https://www.encyclopediaofmath.org/index.php?title=Fundamental_theorem_of_calculus
   **Claims verified:** the formula ∫ₐᵇ f(x) dx = F(b) − F(a); named after Newton and Leibniz; also called the fundamental theorem of calculus; Lebesgue form F′ = f almost everywhere.

## Rank 4 — Basel problem: ζ(2) = π²/6

1. **Party:** Wikipedia. **Title:** "Basel problem".
   **URL:** https://en.wikipedia.org/wiki/Basel_problem?oldid=8521950
   **Claims verified:** posed by Mengoli in 1644; solved by Euler in 1735; Σ 1/n² = π²/6 ≈ 1.644934; identification with ζ(2); sketch of Euler's rigorous cotangent proof.
2. **Party:** Schiessl (arXiv preprint). **Title:** "Just another solution to the Basel Problem".
   **URL:** https://arxiv.org/pdf/2303.07526
   **Claims verified:** Euler 1734/1735; Σ 1/k² = π²/6; an independent proof (Weierstrass sine product + L'Hôpital); Euler references [1], [2].

## Rank 5 — Euler's product formula for ζ(s)

1. **Party:** Wikipedia. **Title:** "Euler product".
   **URL:** https://en.wikipedia.org/wiki/Euler_product
   **Claims verified:** Dirichlet series equals the prime product for Re(s) > 1; zeta special case ∏_p (1 − p^(−s))⁻¹ = ζ(s); attribution to Euler.
2. **Party:** Hughes (LMS lecture notes, Manchester/York).
   **Title:** LMS lectures on L-functions (Hughes).
   **URL:** https://personal.maths.manchester.ac.uk/jm/wiki/uploads/LMS/Hughes-lectures.pdf
   **Claims verified:** Lemma 1.1 (Euler product for Re(s) > 1); Euler 1737; proof rests on unique factorisation (fundamental theorem of arithmetic) and the geometric series.

## Rank 6 — Bertrand's postulate

1. **Party:** Wikipedia. **Title:** "Proof of Bertrand's postulate".
   **URL:** https://en.wikipedia.org/wiki/Proof_of_Bertrand%27s_postulate
   **Claims verified:** statement n < p < 2n (for n > 1); conjectured by Bertrand in 1845; first proved by Chebyshev; Erdős's 1932 elementary proof via the central binomial coefficient.
2. **Party:** Michael Nielsen (blog exposition).
   **Title:** "Bertrand's postulate".
   **URL:** https://michaelnielsen.org/blog/bertrands-postulate/comment-page-1/
   **Claims verified:** statement; Chebyshev first proved it; Erdős's proof; the ∏ p ≤ 4ⁿ (Chebyshev) lemma used in the proof.

## Rank 7 — Divergence of Σ 1/p over the primes

1. **Party:** Wikipedia. **Title:** "Divergence of the sum of the reciprocals of the primes".
   **URL:** https://en.wikipedia.org/wiki/Divergence_of_the_sum_of_the_reciprocals_of_the_primes
   **Claims verified:** Σ 1/p = ∞; Euler 1737; strengthens Euclid's infinitude and Oresme's harmonic divergence; log-log lower bound; Mertens 1874.
2. **Party:** Conrad (University of Connecticut). **Title:** "The Infinitude of the Primes" (handout).
   **URL:** https://kconrad.math.uconn.edu/math3240s20/handouts/infinitudeofprimes.pdf
   **Claims verified:** Euler's 1737 product proof; Corollary 3.2 (Σ 1/p diverges); Dirichlet's theorem context (Theorem 3.3).

## Rank 8 — Chebyshev's bound θ(x) ≤ (log 4)x

1. **Party:** Chapman (University of Exeter). **Title:** "Bertrand's postulate" (notes).
   **URL:** https://empslocal.ex.ac.uk/people/staff/rjchapma/etc/bertrand.pdf
   **Claims verified:** ϑ(n) = Σ_{p≤n} log p; Chebyshev's bound ϑ(n) ≤ n·log 4 proved by induction via a binomial coefficient.
2. **Party:** Shoup (textbook, *A Computational Introduction to Number Theory and Algebra*, Ch. 5; served from a mirror host).
   **Title:** "The distribution of primes" (Chapter 5).
   **URL:** https://nscpolteksby.ac.id/ebook/files/Ebook/Computer%20Engineering/A%20Computational%20Introduction%20to%20Number%20Theory%20and%20Algebra%20(2008)/6.%20Chapter%205%20-%20The%20distribution%20of%20primes.pdf
   **Claims verified:** Theorem 5.1 (Chebyshev: π(x) = Θ(x/log x)); Theorem 5.6 (ϑ(x) < 2(log 2)x, i.e. ∏ p < 4ˣ); Theorem 5.7 (ϑ(x) = Θ(x)).

## Rank 9 — Law of quadratic reciprocity

1. **Party:** Wikipedia. **Title:** "Quadratic reciprocity".
   **URL:** https://en.wikipedia.org/wiki/Law_of_quadratic_reciprocity
   **Claims verified:** standard statement (p/q)(q/p) = (−1)^((p−1)(q−1)/4); first proved by Gauss (Disquisitiones Arithmeticae, 1801); conjectured by Euler and Legendre.
2. **Party:** Stanford PBC (Boneh et al., cryptography course notes). **Title:** "Number Theory — Quadratic Reciprocity".
   **URL:** https://crypto.stanford.edu/pbc/notes/numbertheory/quadrecip.html
   **Claims verified:** theorem statement in both forms; Eisenstein's lattice proof; Gauss attribution; worked example (31/103).

## Rank 10 — Sum of two squares theorem

1. **Party:** Wikipedia. **Title:** "Fermat's theorem on sums of two squares" (proofs article).
   **URL:** https://en.wikipedia.org/wiki/Proofs_of_Fermat%27s_theorem_on_sums_of_two_squares
   **Claims verified:** odd prime p = x² + y² iff p ≡ 1 (mod 4); general form — n is a sum of two squares iff every prime factor ≡ 3 (mod 4) occurs to an even exponent (via the Diophantus identity); Girard's first observation 1625; Fermat's letter to Mersenne, 25 December 1640 ("Christmas theorem"); Euler first proof by infinite descent, announced in letters to Goldbach (6 May 1747, 12 April 1749), published 1752–1755; Zagier's one-sentence proof 1990.
2. **Party:** Neary (talk slides, April 2021). **Title:** "Fermat's Two Squares Theorem".
   **URL:** https://raw.githubusercontent.com/dneary/math/03f5f0e64a06a6cbb3c417d5d818ac11b623c2c1/two_squares_presentation.pdf
   **Claims verified:** Fermat stated the theorem without proof (letter of 25 December 1640); Euler first published proof by infinite descent, 1747; Dedekind's Gaussian-integer proofs (1877/1894) using Fermat's little theorem; Zagier 1990.

## Rank 11 — Lagrange's four-square theorem

1. **Party:** Wikipedia. **Title:** "Lagrange's four-square theorem".
   **URL:** https://en.wikipedia.org/wiki/Lagrange%27s_four-square_theorem
   **Claims verified:** every non-negative integer is a sum of four squares; proved by Lagrange in 1770; Bachet stated it in 1621 (Bachet's conjecture), Diophantus aware of the result; classical proof — Euler's four-square identity reduces to primes, a pigeonhole argument gives a² + b² + 1² + 0² = np, then least-m descent; Legendre's three-square theorem 1797–8.
2. **Party:** Gardner (ETSU, Dudley-based notes). **Title:** "Section 19. Sums of Four Squares".
   **URL:** https://faculty.etsu.edu/gardnerr/3120/notes-Dudley/Dudley-Section-19.pdf
   **Claims verified:** Theorem 19.1 (every positive integer is a sum of four squares); Bachet's unproved 1621 statement; Euler's product lemma and the 1 + x² + y² ≡ 0 (mod p) step; Lagrange's proof 1770 using Euler's results; Euler's simpler proof 1773.

## Rank 12 — Fermat's Last Theorem for n = 4

1. **Party:** Wikipedia. **Title:** "Fermat's Last Theorem".
   **URL:** https://en.wikipedia.org/w/index.php?title=Fermat%27s_Last_Theorem&oldid=1346178883
   **Claims verified:** general statement and Wiles 1994/95 (context only — the candidate is n = 4 alone); the n = 4 case was proved by Fermat himself — his surviving proof uses infinite descent to show a right-triangle area is never a square, equivalent to x⁴ + y⁴ = z² having no primitive solutions, hence a⁴ + b⁴ = c⁴ none; later n = 4 proofs by Frénicle (1676), Euler (1738), and others.
2. **Party:** Gardner (ETSU, Dudley-based notes). **Title:** "Section 17. Infinite Descent and Fermat's Conjecture".
   **URL:** http://faculty.etsu.edu/gardnerr/3120/Beamer-Dudley/Proofs-Dudley-17.pdf
   **Claims verified:** Theorem 17.1 (no non-trivial solutions of x⁴ + y⁴ = z²); proof takes least z² (well-ordering), coprime reduction, primitive Pythagorean triple parametrisation (Lemma 16.3), coprime-squares lemma (Lemma 16.2), and produces a smaller solution — contradiction.
   **Failed fetch recorded:** Dokanchi n=4 paper (simonrs.com) returned a firewall page; replaced by this source.

## Rank 13 — Taylor's theorem (Lagrange remainder)

1. **Party:** Wikipedia. **Title:** "Taylor's theorem".
   **URL:** https://en.wikipedia.org/wiki/Taylor's_theorem
   **Claims verified:** named after Brook Taylor, stated version 1715; an earlier version mentioned by James Gregory in 1671; Lagrange form of the remainder R_k = f^(k+1)(ξ)/(k+1)!·(x − a)^(k+1); mean-value forms proved using the MVT / Cauchy MVT (the Lagrange form is the MVT when k = 0); eˣ worked example with remainder bounds.
2. **Party:** Bary-Soroker & Leher (arXiv). **Title:** "On the remainder in the Taylor theorem".
   **URL:** http://arxiv.org/pdf/0801.1271v1
   **Claims verified:** Lagrange's classical formula R_n(b) = f^(n+1)(ξ)/(n+1)!·(b − a)^(n+1); literature proofs fall into Cauchy-MVT, integral-form, and trick categories; the paper proves a remainder bound then deduces the Lagrange formula via Darboux's IVT.

## Rank 14 — Exponential limit eᵗ = lim (1 + t/n)ⁿ

1. **Party:** Clinical Biostats (tutorial). **Title:** "The Exponential Limit (1+x/n)^n".
   **URL:** https://www.clinicalbiostats.com/tutorials/undergraduate-mathematics-calculus-ii/the-exponential-limit-1-x-n-n/
   **Claims verified:** theorem (1 + x/n)ⁿ → eˣ for every fixed real x; proof via binomial-theorem expansion plus exponential-series tail control (geometric tail bound).
2. **Party:** Tam (blog exposition). **Title:** "Exponential Function Product Rule".
   **URL:** https://vincenttam.gitlab.io/post/2022-09-19-exponential-function-product-rule/
   **Claims verified:** defines e^s as lim (1 + s/n)ⁿ; proves the limit exists via binomial expansion, a geometric-sum bound, strict increase, and the monotone convergence theorem; compound-interest motivation.
3. **Party:** MacTutor History of Mathematics (O'Connor & Robertson, University of St Andrews). **Title:** "The number e".
   **URL:** https://mathshistory.st-andrews.ac.uk/HistTopics/e/
   **Claims verified:** Jacob Bernoulli (1683) studied lim (1 + 1/n)ⁿ for continuous compound interest and used the binomial theorem to show the limit lies between 2 and 3; Euler (Introductio in analysin infinitorum, 1748) showed e = Σ 1/k! and that e is the limit of (1 + 1/n)ⁿ. Opened specifically to ground the attribution dates, which sources 1–2 do not give.

## Rank 15 — Heine–Cantor theorem

1. **Party:** Wikipedia. **Title:** "Heine–Cantor theorem".
   **URL:** https://en.wikipedia.org/wiki/Heine%E2%80%93Cantor_theorem
   **Claims verified:** a continuous function between metric spaces with compact domain is uniformly continuous; named after Eduard Heine and Georg Cantor; proof via a finite subcover of δ_x/2-neighbourhoods. (The opened text gives no year.)
2. **Party:** Clinical Biostats (tutorial). **Title:** "Proof of Heine-Cantor".
   **URL:** https://www.clinicalbiostats.com/tutorials/undergraduate-mathematics-real-analysis/proof-of-heine-cantor/
   **Claims verified:** sequential proof — compact E ⊆ ℝ is sequentially compact via Heine–Borel + Bolzano–Weierstrass; contradiction from bad pairs; also a Lebesgue-number proof; worked examples x³ on [−1, 1], sin(x²) on [−2, 2].
3. **Party:** MacTutor History of Mathematics (O'Connor & Robertson). **Title:** "Eduard Heine (1821–1881) — Biography".
   **URL:** https://mathshistory.st-andrews.ac.uk/Biographies/Heine/
   **Claims verified:** Heine introduced/formulated uniform continuity; the first proof that a continuous function on a closed bounded interval is uniformly continuous was given by Dirichlet in his 1862 lectures (published 1904), before Heine proved it in 1872 (citing Dugac's analysis of Heine's letters). Opened to ground the attribution dates.

## Rank 16 — Banach fixed-point theorem

1. **Party:** Wikipedia. **Title:** "Banach fixed-point theorem".
   **URL:** https://en.wikipedia.org/wiki/Banach_fixed-point_theorem
   **Claims verified:** named after Stefan Banach, first stated in 1922 (Fundamenta Mathematicae 3); non-empty complete metric space + contraction with q < 1 ⇒ unique fixed point, iterates converge; proof bounds the Cauchy tail via the geometric series qⁿ/(1 − q) plus completeness; Picard–Lindelöf application.
2. **Party:** University of Waterloo (PMATH 351 notes, S. New). **Title:** "Chapter 6. Some Applications".
   **URL:** https://math.uwaterloo.ca/~snew/PMATH351/Chap6Applications.pdf
   **Claims verified:** Theorem 6.4 (Banach Fixed-Point Theorem — every contraction on a complete metric space has a unique fixed point); proof: iterates are Cauchy via the geometric bound cⁿ/(1 − c), completeness gives the limit; cos x example; Picard theorem application.

## Rank 17 — Lagrange's theorem (group theory)

1. **Party:** Wikipedia. **Title:** "Lagrange's theorem (group theory)".
   **URL:** https://en.wikipedia.org/wiki/Lagrange%27s_theorem_(group_theory)
   **Claims verified:** |H| divides |G|, |G| = [G:H]·|H|; proof — cosets partition G and each coset bijects with H; applications — element order divides group order, proves Fermat's little theorem and Euler's theorem; converse false — A₄ (12 elements) has no subgroup of order 6 (full counterexample proof given); history — Lagrange 1771 (polynomial/permutation special case, Réflexions), Gauss 1801 proved the (ℤ/p)ˣ case, Cauchy 1844 S_n, Jordan 1861 permutation groups.
2. **Party:** UCL (MATH0007 notes). **Title:** "Cosets and Lagrange's Theorem".
   **URL:** https://www.homepages.ucl.ac.uk/~ucahmto/0007_2021/4-6-cosets-and-lagranges-theorem.html
   **Claims verified:** Theorem 4.2 (|G| = |G:H|·|H|); Corollary 4.2 (element order divides group order); Corollary 4.4 (Fermat's Little Theorem proved as a corollary via (ℤ_p)ˣ of order p − 1).

## Rank 18 — Fundamental theorem of algebra

1. **Party:** Wikipedia. **Title:** "Fundamental theorem of algebra".
   **URL:** https://en.wikipedia.org/wiki/Fundamental_theorem_of_algebra
   **Claims verified:** every non-constant complex polynomial has a complex root; ℂ is algebraically closed; history — d'Alembert 1746 incomplete, Gauss 1799 mainly geometric with a topological gap filled by Ostrowski in 1920, Argand 1806 first rigorous proof and first complex-coefficient statement, Gauss further proofs 1816/1849; the theorem cannot be proved purely algebraically — it needs e.g. the IVT/continuity; Axler's proof uses the Extreme Value Theorem on a compact set; complex-analytic proofs via min |p| on a disk + maximum modulus / Liouville.
2. **Party:** nLab. **Title:** "fundamental theorem of algebra".
   **URL:** https://ncatlab.org/nlab/revision/diff/fundamental+theorem+of+algebra/39
   **Claims verified:** ℂ algebraically/integrally closed statement; all proofs involve the Dedekind completeness of ℝ (hence archimedean); real-closed-fields proof (Artin) reduces the analysis to the IVT for ℝ; advanced-calculus proof — minimising sequence bounded, Bolzano–Weierstrass gives a convergent subsequence attaining min |f|, contradiction; Gauss 1799 first accepted proof, with gaps.

## Rank 19 — Cayley–Hamilton theorem

1. **Party:** Wikipedia. **Title:** "Cayley–Hamilton theorem".
   **URL:** https://en.wikipedia.org/wiki/Cayley%E2%80%93Hamilton_theorem
   **Claims verified:** every square matrix over a commutative ring satisfies its characteristic equation p_A(A) = 0 with p_A(λ) = det(λI − A); Hamilton proved a special case in 1853 (quaternions), Cayley in 1858 stated the 3×3-and-smaller cases with a 2×2 proof, the general case first proved by Frobenius in 1878; 2×2 worked verification A = [[1,2],[3,4]], p = λ² − 5λ − 2.
2. **Party:** Lancaster University (MATH220 notes). **Title:** "6.A The Cayley-Hamilton theorem".
   **URL:** http://lancaster.ac.uk/~prendivs/accessible/math220/MATH220-Complete-Notes-2017.tex/Ch6.S1.html
   **Claims verified:** Theorem 6.2 (c_A(A) = 0 — "any square matrix satisfies its own characteristic equation"); worked 3×3 verification; sign convention c_A(x) = det(A − xI), differing from det(xI − A) by (−1)ⁿ — both annihilate (recorded as a statement-form trap; Mathlib's charpoly is the monic det(XI − M) form).

## Rank 20 — Rank–nullity theorem

1. **Party:** Wikipedia. **Title:** "Rank–nullity theorem".
   **URL:** https://en.wikipedia.org/wiki/Rank%E2%80%93nullity_theorem
   **Claims verified:** rank(T) + nullity(T) = dim V; matrix form rank + nullity = number of columns; proof extends a kernel basis via Steinitz exchange, T(𝒮) a basis of the image; no named discoverer (cites Axler; Friedberg–Insel–Spence; etc.); injectivity ⇔ surjectivity corollary in equal finite dimension.
2. **Party:** Dartmouth (linear algebra companion notes). **Title:** "Section 4.2 Rank and Nullity".
   **URL:** https://math.dartmouth.edu/~trs/PreTeXtProjects/UGLinearAlgebraCompanion-CLI-old/output/html/sec-rank-nullity.html
   **Claims verified:** Theorem 4.2.1 (dim V = rank + nullity); proof by extending a kernel basis to a basis of V; worked example T(f) = f″ + f′ on P₃(ℝ), rank 3, nullity 1.
   **Attribution outcome:** neither source credits a discoverer — recorded as "unknown" plainly in the queue.

## Rank 21 — Schröder–Bernstein theorem

1. **Party:** Wikipedia. **Title:** "Schröder–Bernstein theorem" (Cantor–Bernstein–Schroeder).
   **URL:** https://en.wikipedia.org/wiki/Cantor%E2%80%93Bernstein%E2%80%93Schroeder_theorem
   **Claims verified:** injections A → B and B → A ⇒ a bijection A → B (|A| ≤ |B| and |B| ≤ |A| ⇒ |A| = |B|); König chain proof; history — Cantor stated it in 1887 without proof, Dedekind proved it on 11 July 1887 (unpublished), Bernstein presented a proof in 1897, published 1898 (Borel), Schröder's 1898 proof shown flawed by Korselt (1902, published 1911); no axiom of choice needed.
2. **Party:** Bogomolny (cut-the-knot). **Title:** "Cantor-Bernstein-Schroeder theorem".
   **URL:** https://www.cut-the-knot.org/WhatIs/Infinity/Bernstein.shtml
   **Claims verified:** theorem statement; proof via the lemma (an injection A → B ⊆ A yields a bijection A ≃ B by iterating f on Y = A − B), then composing with g⁻¹.

## Rank 22 — Thales' theorem

1. **Party:** Wikipedia. **Title:** "Thales's theorem".
   **URL:** https://en.wikipedia.org/wiki/Thales_theorem
   **Claims verified:** A, B, C distinct on a circle with AC a diameter ⇒ angle ABC is a right angle; Euclid Elements III.31 (c. 300 BC); generally attributed to Thales of Miletus (early 6th century BC) but no Thales writing survives — attribution by later doxographers; proof 1 uses the triangle angle sum (180°) plus isosceles base angles; vector proof via a vanishing dot product; converse — the circumcentre of a right triangle lies on the hypotenuse.
2. **Party:** AMSI (Australian Mathematical Sciences Institute, teacher module). **Title:** "Circle Geometry".
   **URL:** https://amsi.org.au/teacher_modules/Circle_Geometry.html
   **Claims verified:** "An angle in a semicircle is a right angle"; proof joins the radius PO, uses isosceles triangles AOP/BOP, and the angle sum of triangle APB gives α + β = 90°; "traditionally ascribed to Thales"; converse via rectangle diagonals.

---

## Source-opening summary

- 22 ranked candidates × ≥2 independent parties = **46 source opens** recorded above (Ranks 14 and 15 have a third, MacTutor, opened to ground attribution dates).
- 1 failed fetch (Dokanchi FLT n=4 PDF, firewall block) — not cited; replaced by ETSU Gardner.
- Every attribution date asserted in `candidate-queue.md` traces to a claim verified in one of the opens above. Where no discoverer is credited by the sources (Rank 20), the queue says "unknown" plainly.
