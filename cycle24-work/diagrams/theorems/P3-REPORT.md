# MATHNET Theorem Visuals — P3 Report (5 marginal builds)

Built 8 Dec 2026. Method follows P1/P2: every plotted number computed in
`build_theorems_p3.py` (assertions enforce the briefs' arithmetic items);
independent recomputation + pixel measurement in `verify_theorems_p3.py`
driven by `verify-data-p3.json`. **Verifier result: 52/52 PASS.**
All finals 1920×1080, MATHNET dark theme, visually inspected after build.
Jake's visual doctrine applied: the work is the picture; no Banzai briefed
or shown in any P3 theorem visual. MATHNET model/prototype untouched —
wiring into Proof Journey Level 0 remains a staging step.

## THM-VIS-007 — Bézout's Identity (MN-THM-000007)

- **File:** `vis-bezout-euclid.png` — SHA-256 `3541fbbddb0127e68f3a2dd2e419198fb63b347c651e9435388ad62e14fe39cd`
- **Computed values:** Euclid steps on (69, 15) computed by loop:
  69=4·15+9, 15=1·9+6, 9=1·6+3, 6=2·3+0; remainders 9, 6, 3, 0 strictly
  decreasing (asserted). Back-substitution chain each line recomputed = 3;
  ending panel "15×(−9) + 69×2 = 3" verbatim from record plain.
  Credit "Bachet 1624; Bézout 1779".
- **Checklist:** division identities recomputed (build assert + verifier);
  final combination = gcd(15, 69) = 3 — verifier confirms (−9, 2) by
  brute-force search over s, t ∈ [−30, 30]; remainder bars strictly
  decreasing in pixels (121.4 > 81.0 > 40.5 px) and proportional to 9:6:3
  (unit 13.49 px, within 2 px); amber remainder fills sampled.
- **Alt text:** "Dividing 69 by 15 repeatedly shrinks the remainders 9, 6, 3, 0. Running the steps backwards builds the gcd: 15×(−9) + 69×2 = 3."
- **Verdict: PASS.** (First render had the row-1 equation overflowing into
  the right panel and a "0" label collision — fixed by widening the axis
  and dropping the duplicate label; re-verified.)

## THM-VIS-020 — Rational Root Theorem (MN-THM-000020)

- **File:** `vis-rational-root-filter.png` — SHA-256 `a559b3f5c2999f2649c2967bf36c0b9509c9c5baa2bbfb40158c34be05cb2af5`
- **Computed values:** candidate set {p/q : p|2, q|3} computed =
  {−2, −1, −2/3, −1/3, 1/3, 2/3, 1, 2}; exact Fraction evaluations of
  f(x) = 3x³−5x²+5x−2: f(−2)=−56, f(−1)=−15, f(−2/3)=−76/9,
  f(−1/3)=−13/3, f(1/3)=−7/9, f(2/3)=0, f(1)=1, f(2)=12. Term check
  8/9 − 20/9 + 30/9 − 18/9 = 0 asserted term-by-term. Caption verbatim:
  "p divides 2, q divides 3 — a filter, not a promise". Footer credit
  honest to record: "Author unknown — test usually credited to Descartes".
- **Checklist:** curve crosses zero at 2/3 (green ring at pixel (788, 475);
  curve sampled below axis at x=19/60, above at x=61/60, both recomputed
  by independent Horner evaluation); candidate set exact; non-root
  candidates f≠0 (Horner); 2/3 chip green-highlighted "the root", all
  seven other chips red-crossed "tested, not roots" with exact f-values.
- **Alt text:** "For 3x³−5x²+5x−2 any rational root must be among ±1, ±2, ±1/3, ±2/3. The graph crosses zero at 2/3; the theorem filters the candidates, it does not promise roots."
- **Verdict: PASS.**

## THM-VIS-022 — Well-Ordering Principle (MN-THM-000022)

- **File:** `vis-well-ordering-least.png` — SHA-256 `2f9f2ca68356db66d61572f709df039f0c9dcb524b8da9a1930ef6ba0a8a5ad9`
- **Computed values:** least n with n² > 1000 computed by scan = 32;
  31² = 961 ≤ 1000 < 1024 = 32² asserted. Halving points exact Fractions
  1, 1/2, …, 1/64 placed at −log₂ positions 0…6. Captions: "least member
  32 / 32² = 1024", "no smallest — halving never stops" (brief wording).
  Footer: "Author unknown — classical property of ℕ, equivalent to induction".
- **Checklist:** 31²=961 ≤ 1000 < 1024=32² (build + verifier linear scan);
  32 marker amber-filled, 31 hollow (no cyan at centre), 33 cyan-filled —
  least member is the leftmost filled point; halving pixel spacing equal
  (all six diffs 211.2 px, max−min ≤ 1 px).
- **Alt text:** "The naturals whose square beats 1000 start at 32 — every non-empty set of naturals has a smallest member. The positive reals 1, 1/2, 1/4, … descend forever with no smallest."
- **Verdict: PASS.**

## THM-VIS-025 — Archimedean Property (MN-THM-000025)

- **File:** `vis-archimedean-yardstick.png` — SHA-256 `84c5b9e6082a68b27d28cdf7bb729a9caf6587d5bad2e844fae655d71306e488`
- **Computed values:** x = 100.7 = 1007/10 < 101 (exact). Yardstick step
  0.7 = 7/10 (build param), y = 5; n = ⌊y/x⌋+1 = 8 computed;
  (n−1)x = 4.9 ≤ 5 < 5.6 = nx asserted in Fractions. Caption verbatim:
  "some n has nx > y — no real is infinitely large, none infinitesimally
  small". Credit "Eudoxus, 4th century BCE; Archimedes, c. 225 BCE".
- **Checklist:** 100.7 marker pixel-left of 101 (px 202 < 739 < 970) and
  amber-filled; step count n=8 by independent counting loop; yardstick
  step pixel widths equal (186.26 px ×7); y=5 flag pixel-between 7th and
  8th step ends (1495 < 1522 < 1681), red; overshoot step amber-filled.
- **Alt text:** "100.7 sits below 101: every real is below some natural number. Marking off any small yardstick enough times passes any distance."
- **Verdict: PASS.**

## THM-VIS-027 — Irrationality of √p (MN-THM-000027)

- **File:** `vis-sqrtp-parity.png` — SHA-256 `52b46dc28307e17107670e86ac1b791a8a1fad345ff59e819add47d066c8051f`
- **Computed values:** parity core spot-checked exactly (v_p(a²) even,
  v_p(p·a²) odd for p ∈ {2,3,5,7,11,13}); tile counts 4 (even, paired) vs
  5 (odd, one extra), labelled "schematic counts"; clash marker
  "even ≠ odd — impossible" verbatim. √p markers at computed positions
  √2≈1.414, √3≈1.732, √5≈2.236, √7≈2.646, √11≈3.317, √13≈3.606.
  Caption verbatim: "no fraction squares to any of them (denominators to
  2,000 checked)".
- **Checklist:** markers at √p positions in order (pixel max error 0.00 px
  vs predicted); 2,000-denominator claim recomputed independently —
  binary-search perfect-square test confirms no a² = p·q² for any
  q ≤ 2000 and any of the six primes (build used `math.isqrt`, verifier
  binary search — different code paths); bars labelled even/odd correctly
  (tile counts 4/5, fills sampled cyan/amber).
- **Alt text:** "If √p were a fraction a/b, then a² = p·b² would need p to appear an even number of times on the left and an odd number on the right — impossible. So √2, √3, √5, √7, √11 and √13 are all irrational."
- **Verdict: PASS.** (First render's ≠ marker drew as an ellipse under
  non-equal aspect — resized to render as a true circle; re-verified.)

## Notes

- Build scripts: `build_theorems_p3.py`, `verify_theorems_p3.py`,
  `verify-data-p3.json` (in `theorems/`).
- One build-system defect found and fixed during P3: figure-level panel
  patches draw above axes in matplotlib, initially hiding all axes
  content; fixed by raising axes zorder with transparent patches. P1/P2
  were unaffected (their panels sit beside, not behind, axes).
- With P3 complete, all 40 theorem visuals in the briefs are built
  (P1 10 + P2 23 theorems + P3 5, plus THM-VIS-034 Poincaré and
  THM-VIS-011 Pigeonhole via AI Studio Batch 3; Euclid's Lemma and
  Division Algorithm skipped with reasons per briefs).
