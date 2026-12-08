# MATHNET App Visuals — Batch 3+ Briefs (theorems, breakthroughs, sections)

Prepared 8 Dec 2026 (read-only prep; no model/generator/prototype files touched).
Directive: Jake, 8 Dec 2026 ~1:14am — use Google AI Studio to make any other
images needed anywhere in the app; exact, perfect, fully professional.
Batches 1–2 cover the 18 AI/SI Facts diagrams (DIAG-01..18). This file briefs
everything else: theorem visuals, breakthrough visuals, section art.

## House rules (apply to every brief below)

1. **Number parity.** Every number or label baked into an image must appear in
   the cited source record (theorem record field, `key_numbers`, or Batch A
   prep L5 spec) — cited inline as `[record]`. Numbers produced by a build
   computation (sieve counts, plotted ordinates) are allowed only when the
   brief specifies the computation and the verification step recomputes them
   independently; these are marked `[computed — verify]`. Design choices
   (e.g. "first 15 zeros") are marked `(build param)` and must be labelled in
   the image as what they are ("first 15 zeros, computed").
2. **Schematic honesty.** Any drawing that illustrates rather than depicts
   exact data carries the word "schematic" or "illustration" in the image.
   Finite illustrations of infinite statements (Cantor, RH zeros) say so.
3. **No third-party logos, no real people's likenesses, no copyrighted
   artwork.** Organisations are named in text panels only (record wording).
4. **Banzai.** Super-realistic avatar hyena, no ring, no circle crop, modest
   presenter scale (roughly a fifth to a quarter of frame), never covering
   data; margin/presenter position only. The subject is the focus.
5. **Route discipline (Batch 1 evidence).** In Batch 1, 6 of 9 AI Studio
   images failed exactness checks (wrong grid count, wrong king square,
   same-colour neighbours, wrong axis labels) while programmatic builds
   passed by construction. Therefore: **anything whose correctness is
   measurable (geometry, plots, grids, boards, counts) is programmatic-exact;
   AI Studio is used where the subject is photographic/illustrative** and
   correctness is panel-text + plausibility. AI-Studio briefs below carry a
   full generation prompt; programmatic briefs carry a build spec with the
   data source and the pixel/arithmetic verification.
6. **Placement.** Theorem visuals slot at **Proof Journey Level 0 —
   Intuition** in the theorem inspector (the level whose job is the picture
   before the proof). Breakthrough visuals sit on the breakthrough cards.
   Section visuals sit at section heads. All 16:9, dark theme, PNG
   1920×1080 final (AI-Studio JPGs converted losslessly), legible at 390px
   card width in both themes.
7. **Alt text** is drafted per brief; alt-text numbers obey the same parity
   rule. **Credit lines** name the people in the record where a visual
   depicts their work.
8. **Derived counts are never baked.** App-wide counts (theorem totals,
   Lab strip figures) change per increment; captions carry them, images
   don't.

---

## 1. Theorem visuals (40 briefs + 2 skips)

Brief IDs track record IDs: THM-VIS-0NN ↔ MN-THM-0000NN; Batch A/PNT/Dirichlet
are THM-VIS-035..042 in admission order. Priority tiers: **P1** landmarks +
Level 1 + core analysis; **P2** main body; **P3** marginal (drop first if
capacity tightens).

### THM-VIS-001 — MN-THM-000001 Infinitude of Primes · P2 · programmatic

- **Subject:** Euclid's multiply-and-add-one construction, plus primes
  thinning but never ending.
- **Must show:** left panel — the construction chain from the record's
  computational check `[MN-THM-000001 compcheck]`: 2+1=3; 2·3+1=7;
  2·3·5+1=31; 2·3·5·7+1=211; 2·3·5·7·11+1=2311, each new prime factor
  ringed, caption "the new number always has a prime factor not on the
  list". Right panel — number-line strip 2..200 with primes marked,
  caption "168 primes up to 1,000 — and always another" `[compcheck:
  π(1000)=168]`. Credit: "Euclid, Elements IX.20, c. 300 BCE" `[record
  date/technique]`.
- **Build spec:** sieve to 200 for the strip `[computed — verify]`; Euclid
  chain values are exact integers, recomputed at build.
- **Verify:** every marked point in the strip is prime (re-sieve and compare
  pixel positions); chain arithmetic recomputed; 168 matches π(1000).
- **Alt text:** "Euclid's construction: multiplying the first primes and
  adding one always produces a number with a new prime factor — 3, 7, 31,
  211, 2311. There are 168 primes up to 1,000, and the primes never run out."

### THM-VIS-002 — MN-THM-000002 Irrationality of √2 · P2 · programmatic

- **Subject:** √2 as the diagonal of a unit square; fractions approaching
  but never landing.
- **Must show:** unit square, side labelled 1, diagonal labelled √2, with
  "1² + 1² = 2" `[record L0 step 1]`. Number line 1.3–1.5 with fraction
  markers 3/2, 7/5, 17/12, 41/29, 99/70 converging on √2, none touching;
  panel: "every fraction with denominator up to 5,000 checked — none squares
  to exactly 2" `[compcheck]`.
- **Build spec:** convergents computed exactly (p²−2q² = ±1 alternating)
  `[computed — verify]`; diagonal drawn at exact 45° with exact √2 length
  ratio.
- **Verify:** marker positions = p/q to pixel precision; p²−2q²=±1 for each
  convergent; square's diagonal/side ratio = √2 within 1px.
- **Alt text:** "The diagonal of a 1×1 square is √2. Fractions 3/2, 7/5,
  17/12, 41/29 and 99/70 close in on it but never land: no fraction squares
  to exactly 2."

### THM-VIS-003 — MN-THM-000003 Sum of the First n Numbers · P2 · programmatic

- **Subject:** the staircase that pairs into a rectangle.
- **Must show:** dot staircase 1+2+…+10 (55 dots) beside its mirror,
  forming a 10×11 rectangle, caption "two staircases make n(n+1); one
  staircase is n(n+1)/2". Panel: "1+2+…+100 = 100×101÷2 = 5,050"
  `[record plain]`. (n=10 is a `(build param)`.)
- **Build spec:** dots placed on exact integer grid; counts computed.
- **Verify:** dot count 55 per staircase (count pixels/blobs); rectangle
  10×11=110; 5050 arithmetic.
- **Alt text:** "Dots in a staircase 1 to 10 pair with a mirrored staircase
  to make a 10 by 11 rectangle, so the staircase holds 55 dots — half of
  110. In general 1 to 100 sums to 5,050."

### THM-VIS-004 — MN-THM-000004 Pythagorean Theorem · P1 · programmatic

- **Subject:** Euclid's windmill — squares on the sides of a right-angled
  triangle.
- **Must show:** 3-4-5 right triangle (Euclid-formula triple m=2, n=1
  `[compcheck family 1]`) with squares erected on all three sides, areas
  labelled 9, 16, 25, right-angle marker at the corner, caption
  "a² + b² = c² — the square on the hypotenuse equals the other two
  together" `[record statement]`. Panel: "2,713 right-angled triangles
  checked exactly" `[compcheck]`. Credit: "Euclid, Elements I.47,
  c. 300 BCE" `[record author_note]`.
- **Build spec:** exact coordinates (legs 3, 4; hypotenuse 5); squares
  constructed geometrically, not eyeballed.
- **Verify:** side lengths by pixel measurement ratio 3:4:5; right angle
  90°±0.5°; square areas ratio 9:16:25; right-angle marker present.
- **Alt text:** "A 3-4-5 right-angled triangle with squares on its sides:
  areas 9 and 16 add to 25, the square on the hypotenuse."

### THM-VIS-005 — MN-THM-000005 Fundamental Theorem of Arithmetic · P2 · programmatic

- **Subject:** two different factor trees, same primes.
- **Must show:** 60 split as 6×10 → (2×3)×(2×5) and as 4×15 → (2×2)×(3×5),
  both ending at 2×2×3×5 `[record plain: 60 = 2×2×3×5]`; caption "every
  whole number above 1 has exactly one prime recipe". Panel: "every number
  up to 10,000 checked two independent ways" `[compcheck]`. Credit:
  "Euclid VII.30; Gauss, 1801" `[record author_note]`.
- **Build spec:** trees from exact factorisations; second panel (shared
  with the skipped Euclid's Lemma, see THM-VIS-006): 60's prime factors
  grouped as 3×20 and 4×15 — "a prime dividing a product divides one of
  the factors" `[MN-THM-000006 plain: 3 | 6×10 = 60]`.
- **Verify:** every leaf prime; products recompute to 60; both trees'
  leaf multisets identical {2,2,3,5}.
- **Alt text:** "60 breaks down two ways — 6×10 and 4×15 — and both end at
  the same primes 2, 2, 3, 5. Every number has exactly one prime recipe."

### THM-VIS-006 — MN-THM-000006 Euclid's Lemma · SKIPPED (covered)

No dedicated visual. The lemma's content — a prime inside a product must
divide a factor, with the composite counter-example 6 | 4×9 = 36 dividing
neither `[record plain]` — is a two-sentence contrast that the L0 text
carries fully, and its picture (primes inside 60) is THM-VIS-005's second
panel. A standalone blocks diagram would duplicate that visual language
without adding information.

### THM-VIS-007 — MN-THM-000007 Bézout's Identity · P3 · programmatic

- **Subject:** Euclid's algorithm shrinking to the gcd, then running
  backwards.
- **Must show:** remainder staircase for 69 and 15: 69=4·15+9, 15=1·9+6,
  9=1·6+3, 6=2·3+0 (remainders 9, 6, 3, 0 shrinking), ending panel
  "15×(−9) + 69×2 = 3" `[record plain]`. Credit: "Bachet 1624; Bézout
  1779" `[record author_note]`.
- **Build spec:** division steps computed exactly `[computed — verify]`.
- **Verify:** each division identity recomputed; final combination equals
  gcd(15,69)=3; remainder bars strictly decreasing lengths.
- **Alt text:** "Dividing 69 by 15 repeatedly shrinks the remainders 9, 6,
  3, 0. Running the steps backwards builds the gcd: 15×(−9) + 69×2 = 3."

### THM-VIS-008 — MN-THM-000008 Fermat's Little Theorem · P2 · programmatic

- **Subject:** multiplication by a shuffles the residues; a^(p−1) lands on 1.
- **Must show:** clock mod 7, residues 1–6; arrows ×2 permuting them
  (1→2→4→1 cycle and 3→6→5→3 cycle `[computed — verify]`); panel
  "2⁶ = 64, and 64 ÷ 7 leaves remainder 1" `[record plain]`. Credit:
  "Fermat 1640; Euler 1736" `[record author_note]`.
- **Build spec:** permutation computed mod 7; clock positions exact
  (60° spacing).
- **Verify:** arrows match ×2 mod 7 for all six residues; no residue maps
  to 0; 2⁶ mod 7 = 1 recomputed.
- **Alt text:** "On a 7-clock, multiplying by 2 shuffles the residues
  1 to 6 without collision, and 2 to the power 6 is 64, which leaves
  remainder 1 on division by 7."

### THM-VIS-009 — MN-THM-000009 Sum of Angles of a Triangle · P1 · programmatic

- **Subject:** the three corners reassembled on a straight line.
- **Must show:** triangle with angles 50°, 60°, 70° `[record plain]`,
  parallel line through the apex, base angles copied up (alternate
  interior angles, matching colours), the three angles meeting on a
  straight line, caption "50° + 60° + 70° = 180° — always". Credit:
  "Euclid, Elements I.32, c. 300 BCE" `[record author_note]`.
- **Build spec:** triangle constructed from exact angles (50/60/70);
  copied angles geometrically equal by the parallel construction.
- **Verify:** drawn angles measure 50/60/70 ±0.5°; copied angles equal
  their sources; three angles at the apex sum to a straight 180° line.
- **Alt text:** "A triangle with corners 50, 60 and 70 degrees. A line
  through the top corner, parallel to the base, copies the base angles up
  so all three sit on a straight line: 180 degrees."

### THM-VIS-010 — MN-THM-000010 Sum of a Geometric Series · P2 · programmatic

- **Subject:** multiply-and-subtract — only the ends survive.
- **Must show:** bar stack 1, 2, 4, 8 totalling 15 `[record plain:
  1+2+4+8=15]`, the same stack shifted ×2 beneath it, middle terms
  cancelling, caption "(2⁴−1)/(2−1) = 15". Second panel: halving squares
  1/2+1/4+1/8+… filling a unit square (ratio 1/2 `[compcheck ratios]`),
  caption "the sum collapses to its two ends".
- **Build spec:** bars exact powers of 2; unit-square subdivision exact
  halves.
- **Verify:** bar heights ratio 1:2:4:8; total 15; square subdivision
  areas sum to 1 within 1px².
- **Alt text:** "Bars 1, 2, 4, 8 sum to 15. Doubling the stack and
  subtracting cancels everything in the middle, leaving (2⁴−1)/(2−1)."

### THM-VIS-011 — MN-THM-000011 Pigeonhole Principle · P1 · AI-Studio

- **Subject:** five pigeons, four holes — one hole gets two.
- **Must show:** a dovecote with exactly 4 holes and exactly 5 pigeons, one
  hole visibly holding 2 pigeons; caption panel "5 pigeons, 4 holes: a
  clash is unavoidable" `[record plain]`. Small inset: "101 items, 100
  boxes — item 101 has nowhere new to go" `[compcheck]`. Credit:
  "Leurechon 1622; Dirichlet 1834" `[record author_note]`.
- **AI-Studio prompt:** "Warm storybook illustration, dark background,
  16:9: a wooden dovecote with exactly four round entrance holes in a row
  and exactly five pigeons — two pigeons squeezing into the second hole,
  one pigeon in each other hole. Clean, charming, professional children's
  book style. No text, no numbers, no logos." (Caption panel added
  programmatically after generation so text is exact.)
- **Verify:** count holes = 4, pigeons = 5, exactly one hole holds 2;
  panel text verbatim; no extra birds/animals.
- **Alt text:** "Five pigeons and four holes: one hole holds two pigeons.
  With more things than boxes, a clash is unavoidable."

### THM-VIS-012 — MN-THM-000012 Binomial Theorem · P2 · programmatic

- **Subject:** Pascal's triangle as choice-counts.
- **Must show:** Pascal rows 0–6 exact (1; 1 1; 1 2 1; 1 3 3 1; 1 4 6 4 1;
  1 5 10 10 5 1; 1 6 15 20 15 6 1 `[computed — verify]`), row 3 highlighted
  feeding "(x+y)³ = x³ + 3x²y + 3xy² + y³" `[record plain]`, arrows showing
  each entry as the sum of the two above (Pascal's rule `[compcheck: 210
  recurrence checks]`). Credit: "al-Karajī c. 1000; Pascal 1654"
  `[record author_note]`.
- **Build spec:** entries from math.comb; recurrence arrows computed.
- **Verify:** every entry equals C(n,k); highlighted row matches the
  expansion coefficients; arrows connect correct parents.
- **Alt text:** "Pascal's triangle to row 6. Row 3 — 1, 3, 3, 1 — gives the
  coefficients of (x+y)³, and each entry is the sum of the two above it."

### THM-VIS-013 — MN-THM-000013 Cantor's Theorem · P2 · programmatic

- **Subject:** the diagonal that dodges every label.
- **Must show:** grid of binary rows (a purported list of subsets), main
  diagonal cells highlighted, flipped diagonal row beneath labelled "the
  dodging subset — differs from row n at position n" `[record technique:
  {x ∈ A : x ∉ f(x)}]`. Honesty label in-image: "finite illustration of
  the diagonal idea — the theorem is about infinite sets" `[compcheck:
  finite tests cannot check it]`. Credit: "Cantor, 1891"
  `[record author_note]`.
- **Build spec:** 8×8 grid `(build param)`; diagonal flip computed cell
  by cell.
- **Verify:** flipped row differs from row i at column i for every i
  (cell-by-cell readback); honesty label present verbatim.
- **Alt text:** "A list of binary rows with the diagonal highlighted.
  Flipping the diagonal builds a row that differs from every listed row,
  so the list can never be complete. Finite illustration; the theorem
  concerns infinite sets."

### THM-VIS-014 — MN-THM-000014 Divergence of the Harmonic Series · P2 · programmatic

- **Subject:** doubling blocks, each adding at least a half.
- **Must show:** bars for H₁=1, H₂=1.5, H₄≈2.0833, H₈≈2.7179, H₁₆≈3.3807,
  H₃₂≈4.0585 `[compcheck exact values]`, block brackets (1/3+1/4),
  (1/5+…+1/8), (1/9+…+1/16) each labelled "≥ ½", dashed line 1+k/2
  `[record statement: H_{2^k} ≥ 1 + k/2]`, caption "the total passed 6 by
  the 1,024th term — and keeps growing" `[compcheck]`. Credit: "Oresme,
  c. 1350" `[record author_note]`.
- **Build spec:** exact Fraction partial sums plotted; block sums computed.
- **Verify:** bar heights match exact fractions; each block ≥ 1/2
  recomputed; dashed line values 1+k/2 at k=0..5.
- **Alt text:** "Partial sums of 1 + 1/2 + 1/3 + … at 1, 2, 4, 8, 16 and 32
  terms climb past 4, because each doubling block of terms adds at least a
  half. The total grows without bound."

### THM-VIS-015 — MN-THM-000015 AM–GM Inequality · P2 · programmatic

- **Subject:** the semicircle proof — altitude never beats radius.
- **Must show:** semicircle on diameter a+b with a=2, b=8 `(build param,
  computed example)`: radius labelled (a+b)/2 = 5, altitude at the join
  labelled √(ab) = 4, caption "√(ab) ≤ (a+b)/2 — equality only when a = b"
  `[record statement]`. Second mini-panel: a=b case, altitude = radius.
  Credit: "Euclid V.25 (two-variable case); Cauchy 1821" `[record
  author_note]`.
- **Build spec:** exact geometry (altitude² = a·b by similar triangles;
  2·8=16, √16=4 exact).
- **Verify:** altitude/radius pixel ratio = 4/5; foot of altitude splits
  diameter 2:8; equality panel altitude = radius exactly.
- **Alt text:** "A semicircle on a diameter split 2 and 8. The radius is 5,
  the altitude at the split is 4 — the geometric mean never exceeds the
  arithmetic mean, and they match only when the parts are equal."

### THM-VIS-016 — MN-THM-000016 Intermediate Value Theorem · P1 · programmatic

- **Subject:** no jumps allowed — and the bisection trap.
- **Must show:** continuous curve from height 3 to height 5 crossing height
  4 `[record plain]`, crossing point marked c with f(c)=4. Second panel:
  bisection on x²−2 over [0,2] — nested brackets closing on √2
  `[compcheck]`, caption "halve the trap: the sign change holds at every
  step". Credit: "Bolzano, 1817" `[record author_note]`.
- **Build spec:** panel 1 curve is a drawn continuous function through
  (a,3), (c,4), (b,5) (schematic curve, labelled "schematic curve");
  panel 2 brackets computed by exact bisection (8 steps `(build param)`).
- **Verify:** curve unbroken (single path, no gaps); crosses y=4 exactly
  where marked; panel 2 brackets satisfy lo²<2<hi² at every step and nest.
- **Alt text:** "A continuous curve rising from height 3 to height 5 must
  cross height 4. Bisection traps the crossing of x²−2 in ever-smaller
  brackets around √2."

### THM-VIS-017 — MN-THM-000017 Wilson's Theorem · P2 · programmatic

- **Subject:** inverse partners cancel; ±1 survive.
- **Must show:** clock mod 7 with pairing arcs 2↔4, 3↔5 (products ≡1) and
  loners 1, 6 marked; panel "1×2×3×4×5×6 = 720 → remainder 6" `[record
  plain]`; contrast strip: "n=8: 5040 ÷ 8 → remainder 0" `[record plain]`
  and "n=4 is the unique composite exception: 3! mod 4 = 2" `[compcheck]`.
  Credit: "Ibn al-Haytham c. 1000; first proof 1771" `[record author_note]`.
- **Build spec:** pairings computed mod 7 `[computed — verify]`.
- **Verify:** 2·4≡1, 3·5≡1, 1²≡1, 6²≡1 (mod 7); 720 mod 7 = 6; 5040 mod 8
  = 0; product of all residues ≡ 6 ≡ −1.
- **Alt text:** "Modulo 7 the numbers 2 and 4, and 3 and 5, pair up to give
  1, leaving 1 and 6 alone — so 6! leaves remainder 6. For 8 the remainder
  is 0: the remainder is n−1 exactly for primes."

### THM-VIS-018 — MN-THM-000018 Chinese Remainder Theorem · P2 · programmatic

- **Subject:** Sunzi's three clocks aligning.
- **Must show:** three clocks mod 3, 5, 7 with hands at remainders 2, 3, 2;
  number line marking 23, 128, 233 (every 105) `[record plain]`, caption
  "23 works — and every 105 after it". Panel: "Sunzi's puzzle, 3rd–5th
  century CE; complete solution 1247" `[record author_note]`.
- **Build spec:** clock hand angles exact (remainder/modulus × 360°);
  solutions computed (23 + 105k).
- **Verify:** 23 mod 3=2, mod 5=3, mod 7=2; spacing 105 = 3·5·7; no other
  solution in [0,105) (exhaustive scan at build).
- **Alt text:** "Three clocks for remainders modulo 3, 5 and 7, set to 2,
  3 and 2. They align at 23, and again every 105 numbers: 128, 233, …"

### THM-VIS-019 — MN-THM-000019 Euler's Totient Theorem · P2 · programmatic

- **Subject:** count the good residues; they shuffle and land on 1.
- **Must show:** clock mod 10 with units {1,3,7,9} highlighted, others
  dimmed, panel "φ(10) = 4" `[record plain]`; orbit of 3: 3→9→7→1 with
  "3⁴ = 81 ≡ 1 (mod 10)" `[record plain]`. Caption: "Fermat's little
  theorem is the prime case: φ(p) = p−1" `[record statement]`. Credit:
  "Euler, 1763" `[record author_note]`.
- **Build spec:** units computed by gcd; orbit computed mod 10.
- **Verify:** highlighted set = {a : gcd(a,10)=1}; orbit 3,9,7,1 correct;
  3⁴ mod 10 = 1.
- **Alt text:** "On a 10-clock only 1, 3, 7 and 9 share no factor with 10,
  so φ(10) = 4. Multiplying by 3 cycles through them and 3⁴ = 81 lands
  back on 1."

### THM-VIS-020 — MN-THM-000020 Rational Root Theorem · P3 · programmatic

- **Subject:** the candidate filter.
- **Must show:** plot of 3x³−5x²+5x−2 crossing zero at x=2/3; candidate
  chips ±1, ±2, ±1/3, ±2/3 with 2/3 highlighted "the root" and the rest
  crossed "tested, not roots"; caption "p divides 2, q divides 3 — a
  filter, not a promise" `[record plain/technique]`.
- **Build spec:** polynomial plotted from exact coefficients; f(2/3)=0
  verified exactly (8/9−20/9+30/9−18/9=0); other candidates evaluated
  exactly ≠ 0 `[computed — verify]`.
- **Verify:** curve crosses zero at 2/3 pixel position; candidate set =
  {p/q : p|2, q|3} exactly; non-root candidates have f≠0.
- **Alt text:** "For 3x³−5x²+5x−2 any rational root must be among ±1, ±2,
  ±1/3, ±2/3. The graph crosses zero at 2/3; the theorem filters the
  candidates, it does not promise roots."

### THM-VIS-021 — MN-THM-000021 Cauchy–Schwarz Inequality · P2 · programmatic

- **Subject:** overlap bounded by lengths.
- **Must show:** two arrows u, v from one origin; projection of v onto u
  drawn, labelled "|⟨u,v⟩| = ‖u‖·‖v‖·cos θ ≤ ‖u‖·‖v‖" `[record
  statement]`; equality panel: v parallel to u, "full overlap — equality
  exactly when parallel" `[record plain]`. In-image label: "two-dimensional
  picture of the general statement". Credit: "Cauchy 1821; Bunyakovsky
  1859; Schwarz 1888" `[record author_note]`.
- **Build spec:** u=(4,1), v=(2,3) `(build param)`; dot 11, ‖u‖=√17,
  ‖v‖=√13 computed `[computed — verify]`; projection foot computed
  exactly (11/17·u).
- **Verify:** arrow endpoints at computed coordinates; projection foot
  perpendicular (dot with u direction exact); cos θ < 1 in main panel,
  = 1 in equality panel.
- **Alt text:** "Two arrows: the overlap of v along u is ‖u‖‖v‖cos θ,
  never more than ‖u‖‖v‖, and equal only when the arrows are parallel.
  Two-dimensional picture of the general statement."

### THM-VIS-022 — MN-THM-000022 Well-Ordering Principle · P3 · programmatic

- **Subject:** naturals always have a smallest member; reals can halve
  forever.
- **Must show:** top number line: scattered set {n : n² > 1000} with least
  member 32 ringed, "32² = 1024" `[compcheck: least witness 32]`; bottom
  line: positive reals 1, 1/2, 1/4, 1/8, … descending with "no smallest —
  halving never stops" `[record L0 objective]`.
- **Build spec:** set points computed (n≥32); halving points exact powers
  of 1/2.
- **Verify:** 31²=961 ≤ 1000 < 1024=32²; halving points at exact positions
  (log spacing equal).
- **Alt text:** "The naturals whose square beats 1000 start at 32 — every
  non-empty set of naturals has a smallest member. The positive reals
  1, 1/2, 1/4, … descend forever with no smallest."

### THM-VIS-023 — MN-THM-000023 Division Algorithm · SKIPPED (covered)

No dedicated visual. "17 = 3·5 + 2" with groups and leftovers
`[record plain]` is already fully concrete in text; a blocks picture would
duplicate THM-VIS-011's boxes language while adding nothing about the
theorem's actual content — uniqueness and why r < n is forced, which is
algebraic. The L0 text carries it.

### THM-VIS-024 — MN-THM-000024 Completeness of the Real Numbers · P2 · programmatic

- **Subject:** the rational gap at √2; ℝ fills it.
- **Must show:** number line zoom at √2: rational points dense on both
  sides with a visible gap labelled "no rational here — {x : x² < 2} has
  no least upper bound in ℚ"; same line in ℝ with the point filled,
  labelled "sup = √2 ∈ ℝ" `[record plain]`. Bracket panel: bisection
  bracket [lo, hi] with "hi − lo = 2/2⁴⁰ after 40 steps" `[compcheck]`
  (bracket endpoints computed at build, shown to 6 dp `(build param)`).
  Credit: "Bolzano 1817; Dedekind and Cantor 1872" `[record author_note]`.
- **Build spec:** bracket from exact Fraction bisection (40 steps);
  rational points sampled exactly.
- **Verify:** lo²<2<hi² exactly; hi−lo = 2/2⁴⁰; no rational marker sits at
  the √2 position in the ℚ panel.
- **Alt text:** "Rationals crowd both sides of √2 but none sits there, so
  {x : x² < 2} has no least upper bound among rationals. In the reals the
  gap is filled: the least upper bound is √2 itself."

### THM-VIS-025 — MN-THM-000025 Archimedean Property · P3 · programmatic

- **Subject:** mark off a yardstick past any distance.
- **Must show:** number line with x=100.7 marked below 101 `[record plain]`;
  yardstick panel: small step x repeated n times passing a far mark y,
  caption "some n has nx > y — no real is infinitely large, none
  infinitesimally small" `[record plain]`. Credit: "Eudoxus, 4th century
  BCE; Archimedes, c. 225 BCE" `[record author_note]`.
- **Build spec:** yardstick steps exact multiples (step 0.7 `(build
  param)`, computed n = ⌊y/x⌋+1).
- **Verify:** 100.7 marker left of 101; step count n satisfies (n−1)x ≤ y
  < nx exactly.
- **Alt text:** "100.7 sits below 101: every real is below some natural
  number. Marking off any small yardstick enough times passes any
  distance."

### THM-VIS-026 — MN-THM-000026 Bolzano–Weierstrass Theorem · P2 · programmatic

- **Subject:** oscillation that still settles in part.
- **Must show:** scatter of xₙ=(−1)ⁿ+1/(n+1), n=0..99 `[compcheck]`: even
  terms (one colour) closing on 1, odd terms closing on −1, limit lines
  at ±1; caption "bounded terms crowd somewhere — a subsequence
  converges". Inset: nested-interval bisection halving (b−a)/2ᵏ
  `[record technique]`. Credit: "Bolzano 1817; Weierstrass 1860s"
  `[record author_note]`.
- **Build spec:** points computed exactly (Fractions); inset intervals
  computed.
- **Verify:** even points satisfy |x₂ₖ−1|=1/(2k+1) (spot-check k=0,1,2,10
  by pixel position); all points within [−2,2]; inset widths halve.
- **Alt text:** "The sequence (−1)ⁿ + 1/(n+1) never settles, but its even
  terms close in on 1 and its odd terms on −1: every bounded sequence has
  a convergent subsequence."

### THM-VIS-027 — MN-THM-000027 Irrationality of √p · P3 · programmatic

- **Subject:** the even-versus-odd counting clash.
- **Must show:** exponent-count bars for a² = p·b²: left bar "p appears an
  even number of times in a²", right bar "p appears an odd number of times
  in p·b²", clash marker "even ≠ odd — impossible" `[record technique]`.
  Number line with √2, √3, √5, √7, √11, √13 marked `[compcheck primes]`,
  caption "no fraction squares to any of them (denominators to 2,000
  checked)" `[compcheck]`.
- **Build spec:** √p positions computed (float, labelled positions);
  bars schematic counts (labelled "schematic counts").
- **Verify:** markers at √p positions in order; 2,000-denominator claim
  verbatim from compcheck; bars labelled even/odd correctly.
- **Alt text:** "If √p were a fraction a/b, then a² = p·b² would need p to
  appear an even number of times on the left and an odd number on the
  right — impossible. So √2, √3, √5, √7, √11 and √13 are all irrational."

### THM-VIS-028 — MN-THM-000028 Rolle's Theorem · P1 · programmatic

- **Subject:** same height at both ends forces a level point.
- **Must show:** f(x)=x²−3x+2 on [1,2]: endpoints f(1)=f(2)=0, horizontal
  tangent at c=3/2 with f(3/2)=−1/4 `[compcheck]`; second panel "a corner
  escapes": V-curve |x| on [−1,1], endpoints equal, corner at 0, no
  horizontal tangent `[record L0 step 3]` (V computed: derivative ±1
  either side, undefined at 0). Credit: "Rolle 1691 (polynomials);
  Cauchy 1823" `[record author_note]`.
- **Build spec:** parabola plotted exactly; tangent line y=−1/4 touching
  at x=3/2.
- **Verify:** endpoints at height 0; tangent touches at (3/2,−1/4) and is
  horizontal; V panel endpoints equal height, corner sharp (no rounding).
- **Alt text:** "x²−3x+2 starts and ends at height 0 on [1,2], and its
  tangent is level at x=3/2. A V-shaped graph with a corner escapes: equal
  endpoints but no level point."

### THM-VIS-029 — MN-THM-000029 Mean Value Theorem · P1 · programmatic

- **Subject:** the speedometer principle; tangent parallel to chord.
- **Must show:** f(x)=x² on [1,3]: chord from (1,1) to (3,9) slope 4,
  tangent at c=2 parallel to chord, f′(2)=4 `[compcheck]`; speedometer
  panel: "80 km in one hour — the speedometer read exactly 80 at some
  instant" `[record plain]`. Credit: "Lagrange 1797; Cauchy 1823"
  `[record author_note]`.
- **Build spec:** parabola, chord, tangent computed exactly; speedometer
  dial drawn programmatically with needle at 80 (dial scale `(build
  param)`, labelled schematic).
- **Verify:** chord slope (9−1)/(3−1)=4; tangent slope at c=2 equals 4
  (parallel by pixel angle); tangent touches at (2,4).
- **Alt text:** "For x² on [1,3] the chord has slope 4, and the tangent at
  x=2 is parallel to it. Drive 80 kilometres in an hour and your
  speedometer must at some instant have read exactly 80."

### THM-VIS-030 — MN-THM-000030 Squeeze Theorem · P2 · programmatic

- **Subject:** two escorts, one destination.
- **Must show:** corridor plot: gₙ=1−1/n below, hₙ=1+1/n above, fₙ=
  (n²+n+1)/(n²+2n) between, all converging to L=1 `[compcheck]`; ε-band
  shading around 1 with "past some point, f is trapped inside"
  `[record technique]`. Credit: "geometric squeeze: Archimedes and
  Eudoxus; modern form: Gauss" `[record author_note]`.
- **Build spec:** points computed exactly for n=1..60 `(build param)`;
  ε=1/10 band `(build param)`.
- **Verify:** gₙ ≤ fₙ ≤ hₙ at every plotted n (recompute); |fₙ−1| =
  (n−1)/(n(n+2)) ≤ 1/n spot-checked; curves converge to y=1.
- **Alt text:** "fₙ = (n²+n+1)/(n²+2n) is trapped between 1−1/n and 1+1/n.
  Both escorts approach 1, so fₙ is forced to 1 as well."

### THM-VIS-031 — MN-THM-000031 Extreme Value Theorem · P1 · programmatic

- **Subject:** a highest point exists — and the two escapes the hypotheses
  block.
- **Must show:** main panel f(x)=x²−4x+3 on [0,5]: minimum −1 at x=2,
  maximum 8 at x=5, f(0)=3 `[compcheck]`, endpoints marked closed dots.
  Escape panels: open interval — x/(1+x) creeping toward 1, never reaching
  `[record plain]`; jump — discontinuous curve whose supremum is not
  attained (constructed example, labelled "constructed example"). Credit:
  "Bolzano 1830s; Weierstrass 1860" `[record author_note]`.
- **Build spec:** main parabola exact; escape panels computed curves.
- **Verify:** min/max positions and values exact (f(2)=−1, f(5)=8);
  x/(1+x) panel asymptote at 1 not touched; jump panel supremum point
  drawn as open circle (not attained).
- **Alt text:** "x²−4x+3 on [0,5] attains its minimum −1 at x=2 and its
  maximum 8 at x=5. Open the interval or allow a jump and the highest
  point can escape: closed plus continuous forces attainment."

### THM-VIS-032 — MN-THM-000032 Riemann Hypothesis · P1 · programmatic

- **Subject:** all nontrivial zeros on one line.
- **Must show:** critical strip panel: vertical line Re s = 1/2
  `[record statement]` with the first 15 nontrivial zeros plotted at
  computed ordinates `(build param)` `[computed — verify]`, trivial zeros
  at −2, −4, −6 on the real axis, pole at s=1 marked "ζ has a pole at
  s = 1" `[statement: s ≠ 1]`. Side panel: π(x) staircase vs x/log x
  curve to x=10⁵ `(build param)`, caption "the zeros are the frequencies
  behind the wobble" `[record L0 objective]`. Credit panel: "posed by
  Riemann, 1859; proved 20 Nov 2026 (Alpöge, with Claude); 175,187 modules
  independently compiled" `[record author_note; AI-025 key_numbers]`.
  In-image label: "first 15 zeros — ordinates computed".
- **Build spec:** ordinates via mpmath `zetazero` at 30-digit precision,
  first zero ≈14.1347251417 (recomputed at build, not hand-typed);
  π(x) by sieve to 10⁵.
- **Verify:** ordinates recomputed independently match plotted heights
  (±1px); all plotted zeros on Re s=1/2 line exactly; π(10⁵)=9592
  `[computed — verify]`; trivial zeros at negative even integers only.
- **Alt text:** "The critical line Re s = 1/2 with the first 15 nontrivial
  zeros of ζ plotted at their computed heights; trivial zeros sit at −2,
  −4, −6. Beside it, π(x) wobbles around x/log x — the zeros are the
  frequencies behind the wobble. Proved 20 November 2026."

### THM-VIS-033 — MN-THM-000033 Fermat's Last Theorem · P1 · programmatic

- **Subject:** exponent 2 works; cubes fail — narrowly.
- **Must show:** left panel: lattice points (a,b) with a²+b²=c² — (3,4,5),
  (5,12,13), (6,8,10), (8,15,17), (9,12,15) `[compcheck boundary
  witnesses]` on quarter-circles; right panel: near-miss bars 6³+8³=728
  vs 9³=729, gap of 1 highlighted `[compcheck]`; caption "no solutions
  for n=3 (c≤100), n=4 (c≤50), n=5 (c≤30) — and none at all for n≥3"
  `[compcheck]`. Credit: "Fermat c.1637; Wiles with Taylor, 1995"
  `[record author_note]`.
- **Build spec:** triples verified exactly; bars exact integers 728/729.
- **Verify:** each triple satisfies a²+b²=c²; 6³+8³=728≠729; bar heights
  ratio 728:729 (gap exaggerated visually — label "gap of 1, magnified").
- **Alt text:** "For squares, whole-number triples like (3,4,5) and
  (5,12,13) work. For cubes, 6³+8³=728 misses 9³=729 by one — and no
  exact solution exists for any exponent from 3 up."

### THM-VIS-034 — MN-THM-000034 Poincaré Conjecture · P1 · AI-Studio

- **Subject:** loops that shrink — and one that cannot.
- **Must show:** three super-realistic 3D panels: (1) sphere surface with a
  loop of string shrinking to a point; (2) doughnut (torus) surface with a
  loop around the hole that cannot shrink; (3) dumbbell surface with a
  pinching neck, cut-and-cap arrows (Ricci flow with surgery
  `[record technique]`). Honesty label: "2D surfaces illustrate the idea —
  the theorem is about 3D spaces" `[record plain]`. Credit panel:
  "Poincaré 1904; Perelman 2002–03" `[record author_note]`.
- **AI-Studio prompt:** "Super-realistic 3D render, dark background, 16:9,
  three panels: a glossy sphere with a glowing loop of string on its
  surface shrinking toward a point; a glossy torus (doughnut) with a
  glowing loop passing around its hole; a dumbbell-shaped surface with a
  pinching narrow neck and two small cap spheres beside the pinch. Clean
  scientific visualisation, soft studio lighting. No text, no numbers, no
  logos." (Labels/captions added programmatically.)
- **Verify:** panel 2's loop genuinely encircles the torus hole (topology
  check — if the loop lies flat on the surface, reject); panel 1 loop on
  sphere surface; neck pinch visible in panel 3; honesty label present.
  Fallback if AI fails topology twice: programmatic wireframe surfaces.
- **Alt text:** "On a sphere every loop shrinks to a point; on a doughnut a
  loop around the hole cannot. Perelman's Ricci flow smooths 3D spaces the
  same way — the 2D pictures illustrate the 3D theorem."

### THM-VIS-035 — FTC (Batch A #3) · P1 · programmatic

- **Subject:** area accumulates; the accumulation's slope is the height.
- **Must show:** f(x)=x² on [0,2] with shaded area growing to a movable
  edge x; F(x)=x³/3 curve beside it with tangent at x whose slope equals
  f(x)'s height; panel "∫₀² x² dx = F(2)−F(0) = 8/3" `[computed exact —
  verify]`; caption "Part 1: F′ = f. Part 2: ∫ₐᵇ f = F(b) − F(a)"
  `[batch-a-prep §3]`. Credit: "Gregory 1668; Barrow; Newton; Leibniz"
  `[batch-a-prep §3]`. Note in caption: "Mathlib's FTC-2 is the Lebesgue
  form" `[batch-a-prep §3 statement match]`.
- **Build spec:** curves exact; shaded area by polygon integration,
  cross-checked against 8/3.
- **Verify:** shaded area at x=2 equals 8/3 (pixel-area vs exact within
  tolerance, labelled); tangent slope at sample x equals x²; F(2)=8/3.
- **Alt text:** "The area under x² from 0 to x grows as F(x)=x³/3, and the
  slope of F at each point equals the height of x² there. The whole area
  to 2 is 8/3."

### THM-VIS-036 — Euler product for ζ (Batch A #5) · P2 · programmatic

- **Subject:** primes multiply to ζ.
- **Must show:** partial products P_N=∏_{p≤N}(1−p⁻²)⁻¹ climbing to π²/6
  ≈1.644934 `[batch-a-prep §4/§5]`, P₁₀₀ and P₁₀₀₀ marked `[computed —
  verify]`; mechanism panel: (1+2⁻²+2⁻⁴+…)(1+3⁻²+…)(1+5⁻²+…)(1+7⁻²+…)
  expanding to 1+1/4+1/9+1/16+… "each n⁻² appears exactly once — unique
  factorisation" `[batch-a-prep §5]`. Caption: "ζ(s) = ∏_p (1−p⁻ˢ)⁻¹ for
  Re s > 1" `[batch-a-prep §5]`. Credit: "Euler, 1737" `[batch-a-prep §5]`.
- **Build spec:** products computed exactly (Fractions) to p≤1000;
  mechanism identity checked exactly (7-smooth expansion `[batch-a-prep
  §5 L5]`).
- **Verify:** P₁₀₀₀ < π²/6 and within 0.01 `[batch-a-prep §5 L5]`; P
  increasing; mechanism panel terms match the exact expansion.
- **Alt text:** "Multiplying (1−p⁻²)⁻¹ over the primes climbs toward
  π²/6 ≈ 1.644934. Expanded, each factor is a geometric series and unique
  factorisation makes every 1/n² appear exactly once."

### THM-VIS-037 — Basel problem ζ(2)=π²/6 (Batch A #4) · P2 · programmatic

- **Subject:** partial sums closing on π²/6 inside a 1/N tail band.
- **Must show:** staircase S_N=Σ₁ᴺ1/n² for N=1..50 `(build param)` rising
  to dashed line π²/6≈1.644934 `[batch-a-prep §4]`, shaded tail band
  "π²/6 − S_N < 1/N" `[batch-a-prep §4 L5]`; markers S₁₀₀>8/5
  `[batch-a-prep §4 L5]`. Caption: "1 + 1/4 + 1/9 + 1/16 + … = π²/6".
  Credit: "posed by Mengoli 1650; proved by Euler 1735" `[batch-a-prep
  §4]`. Note: "the n=0 term is 0 by convention" `[batch-a-prep §4]` in
  caption (junk-value honesty).
- **Build spec:** exact Fraction partial sums; tail bound from telescoping
  Σ_{n>N}1/n²<1/N.
- **Verify:** S_N<π²/6 at every plotted N; gap<1/N recomputed; S₁₀₀>8/5
  exact.
- **Alt text:** "Partial sums of 1/n² climb toward π²/6 ≈ 1.644934,
  always below it, with the remaining gap under 1/N. Euler found the
  exact value in 1735."

### THM-VIS-038 — Divergence of Σ1/p (Batch A #7) · P2 · programmatic

- **Subject:** prime reciprocals diverge; prime-square reciprocals don't.
- **Must show:** log-x plot: S(N)=Σ_{p≤N}1/p rising through 2 by N=10⁴
  `[batch-a-prep §7 L5: S(10⁴)>2, ≈2.48]` vs T(N)=Σ1/p² flattening below
  3/5 `[batch-a-prep §7 L5]`, caption "Σ1/p grows without bound; Σ1/p²
  settles near 0.4522" `[batch-a-prep §7 L5: limit ≈0.4522]`. Credit:
  "Euler, 1737" `[batch-a-prep §7]`.
- **Build spec:** exact Fraction sums to N=10⁵ (sieve primes).
- **Verify:** S(10⁴)>2 exact; S(10⁵)>S(10⁴)+1/10 exact `[batch-a-prep §7
  L5]`; T(10⁵)<3/5 exact; curves monotone.
- **Alt text:** "Summing 1/p over primes passes 2 by 10,000 and keeps
  growing; summing 1/p² flattens below 0.6. The prime reciprocals diverge
  — Euler's 1737 strengthening of Euclid."

### THM-VIS-039 — Chebyshev bounds (Batch A #8) · P2 · programmatic

- **Subject:** θ and ψ trapped between elementary bounds — order x,
  honestly stated.
- **Must show:** θ(x) and ψ(x) staircases to x=1000 `(build param)` with
  bound lines θ≤x·log 4 and ψ lower line from ψ(n)≥n·log 2 − log(n+1)
  `[batch-a-prep §8]`; honesty panel verbatim in substance: "Mathlib's
  constants are the elementary log 2 ≈ 0.693 and log 4 ≈ 1.386 — weaker
  than Chebyshev's original 0.92129 and 1.1056; the theorem admitted is
  exact order x with explicit elementary constants" `[batch-a-prep §8
  admission requirement]`. Credit: "Chebyshev, 1852 (memoir 1850)"
  `[batch-a-prep §8]`.
- **Build spec:** θ/ψ computed from sieve primes (θ=Σ_{p≤x}log p,
  ψ=Σ_{pᵏ≤x}log p); bound lines from the stated formulas.
- **Verify:** θ(x)≤x·log4 at all plotted x; θ(1000)/1000∈(0.9,1.01)
  `[batch-a-prep §8 L5]`; primorial(n)≤4ⁿ spot-check n≤2000 exact
  `[batch-a-prep §8 L5]`; honesty panel wording matches prep.
- **Alt text:** "Chebyshev's θ(x) and ψ(x) staircases stay trapped between
  elementary bound lines, proving the primes have exact order x. The
  constants shown are log 2 and log 4 — weaker than Chebyshev's original
  0.92129 and 1.1056, and the panel says so."

### THM-VIS-040 — Bertrand's postulate (Batch A #6) · P2 · programmatic

- **Subject:** a prime always waits between n and 2n.
- **Must show:** band chart to n=100 `(build param)`: for each n, next
  prime p plotted, band between lines p=n and p=2n shaded, all points
  inside; caption "for every n ≥ 1 a prime p with n < p ≤ 2n"
  `[batch-a-prep §6]`; panel "verified here to n=10,000" `[batch-a-prep
  §6 L5]`. Credit: "conjectured Bertrand 1845; proved Chebyshev 1852"
  `[batch-a-prep §6]`.
- **Build spec:** sieve; least prime > n computed per n.
- **Verify:** every plotted point satisfies n<p≤2n (recompute to 10,000);
  band edges exact lines p=n, p=2n.
- **Alt text:** "For each n up to 100, the next prime after n is plotted —
  every point lands between the lines p=n and p=2n. Bertrand conjectured
  it in 1845; Chebyshev proved it in 1852."

### THM-VIS-041 — Prime Number Theorem (Increment 4) · P1 · programmatic

- **Subject:** π(x) hugs x/log x ever closer.
- **Must show:** π(x) staircase vs x/log x curve to x=10⁶, endpoint
  labelled π(10⁶)=78,498 `[batch-a-prep §1 L5]`; ratio inset r(x)=
  π(x)·log x/x → 1 with r(10³)≈1.16 marked `[batch-a-prep §1 L5]`;
  caption "π(x) ~ x/log x — the ratio tends to 1". Honesty label:
  "finite-range picture of an asymptotic theorem" `[batch-a-prep §1 L5]`.
  Credit: "conjectured Legendre 1797/98, Gauss 1792/93; proved Hadamard
  and de la Vallée Poussin, 1896" `[batch-a-prep §1]`.
- **Build spec:** sieve to 10⁶; ratio computed (float log, labelled
  tolerance).
- **Verify:** π(10⁶)=78498 exact; 0.9<r(x)<1.20 for x≥1000 and
  |r(10⁶)−1|<|r(10³)−1| `[batch-a-prep §1 L5]`; staircase steps only at
  primes.
- **Alt text:** "The prime-counting staircase π(x) tracks x/log x to a
  million, where π(10⁶)=78,498. The ratio of the two tends to 1 — a
  finite-range picture of an asymptotic theorem."

### THM-VIS-042 — Dirichlet's theorem (Increment 4) · P2 · programmatic

- **Subject:** primes in every coprime lane.
- **Must show:** four lanes mod 5 (residues 1,2,3,4) to 500 `(build
  param)`, primes marked in their lane, lane counts growing roughly
  equally; caption "infinitely many primes ≡ a (mod q) whenever
  gcd(a,q)=1" `[batch-a-prep §2]`; control lane: mod 4, a=2 — "only p=2:
  coprimality is essential" `[batch-a-prep §2 L5 wrong-variant]`.
  PNT-in-AP panel: "each lane gets share 1/φ(q) — for q=5, 1/4"
  `[batch-a-prep §2]`. Credit: "Dirichlet, 1837" `[batch-a-prep §2]`.
- **Build spec:** sieve to 10⁵ for counts; lane marks to 500.
- **Verify:** every marked prime in correct lane; counts at 10⁵ each ≥5
  and increasing with N `[batch-a-prep §2 L5]`; control lane contains
  only 2.
- **Alt text:** "Primes sorted into the four lanes modulo 5 — every lane
  keeps filling, roughly equally. The non-coprime lane 2 mod 4 holds only
  the prime 2: coprimality is essential. Dirichlet proved it in 1837."

---

## 2. Breakthrough visuals (25 entries: 8 reuse + 17 new)

### 2.1 Reuse map (Facts diagrams that already serve a breakthrough)

| Breakthrough | Reused diagram | Parity check |
|---|---|---|
| AI-001 Perceptron | DIAG-05 Mark I Perceptron | 400 photocells / 512 units match AI-001 `key_numbers` exactly |
| AI-007 AlphaGo | DIAG-10 Move 37 & Move 78 | "1 in 10,000" matches AI-007 `key_numbers`; caption adds 4–1, 99.8% |
| AI-008 Transformer | DIAG-11 Attention | DIAG-11 bakes no numbers; caption carries BLEU 28.4 / 41.0 `[AI-008]` |
| AI-010 GPT-3 | DIAG-13 Parameter ladder | GPT-3 175B rung matches AI-010; caption adds TriviaQA 71.2% |
| AI-015 FunSearch | DIAG-15 Cap set | briefed against AI-015 `key_numbers` |
| AI-016 GraphCast | DIAG-16 GraphCast | briefed against AI-016 `key_numbers` |
| AI-017 AlphaGeometry | DIAG-17 AlphaGeometry | briefed against AI-017 `key_numbers` |
| AI-018 AlphaFold 3 | DIAG-18 AlphaFold 3 | briefed against AI-018 `key_numbers` |

Reused diagrams keep their Facts placement too (same file, two cards).
Captions on breakthrough cards carry the entry's remaining `key_numbers`
so no number is baked twice.

### 2.2 New briefs

### BT-VIS-002 — AI-002 Backpropagation (1986) · programmatic

- **Subject:** error flowing backwards through hidden units.
- **Must show:** three-layer network schematic (input → hidden → output)
  with forward arrows thin, backward error arrows bold red, weight-update
  ticks on every connection; panels: "mirror symmetry learned in 1,425
  sweeps (2 hidden units, 64 inputs)", "family tree: 100 of 104 triples,
  generalising to the 4 held out; 1,500 sweeps" `[AI-002 key_numbers]`.
  Credit: "Rumelhart, Hinton & Williams, Nature 1986" `[AI-002]`. Label:
  "schematic network".
- **Build spec:** node/edge diagram drawn programmatically (unit counts in
  labels, not drawn one-for-one — schematic label covers this).
- **Verify:** backward arrows run output→hidden→input (direction check);
  panel numbers verbatim; no invented layer sizes beyond the labelled
  2 hidden units / 64 inputs.
- **Alt text:** "A network with error flowing backwards from output to
  hidden units, adjusting every connection. It learned mirror symmetry in
  1,425 sweeps and family-tree relations from 100 of 104 triples."

### BT-VIS-003 — AI-003 Deep Blue (1997) · AI-Studio

- **Subject:** the machine that out-searched a champion.
- **Must show:** super-realistic 1997 tournament scene: tall black
  computer cabinets with blinking lights beside a chess board mid-game
  (generic position, no claim to a specific game), empty champion's chair
  (no person's likeness); panel: "won 3.5–2.5 · 200 million positions per
  second · Game 6: resigned after 19 moves" `[AI-003 key_numbers]`.
  Credit: "IBM Research; Hsu, Campbell, Hoane, Brody, Tan, Benjamin"
  `[AI-003 people]`.
- **AI-Studio prompt:** "Super-realistic photograph-style scene, 16:9:
  1997 chess tournament room, tall black computer server cabinets with
  small blinking lights beside a wooden chess table with a game in
  progress, an empty chair opposite, dramatic spotlight, dark room. No
  people, no text, no logos." (Panel added programmatically.)
- **Verify:** no logos/branding on cabinets; no person; board position
  generic (caption must not claim a specific game position — DIAG-07
  carries the exact Game 1 board); panel verbatim.
- **Alt text:** "Deep Blue's cabinets beside the tournament board, 1997.
  It beat Kasparov 3.5–2.5 examining 200 million positions per second;
  Kasparov resigned Game 6 after 19 moves."

### BT-VIS-004 — AI-004 AlexNet (2012) · AI-Studio

- **Subject:** deep learning takes computer vision.
- **Must show:** two graphics cards in a workstation (generic, unbranded)
  beneath a mosaic of generic image thumbnails (drawn shapes/objects, NOT
  real ImageNet images — rights); panel: "top-5 error 15.3% vs 26.2% ·
  60 million parameters · 1.2 million training images · 5–6 days on two
  GPUs" `[AI-004 key_numbers]` (GPU model name omitted from image to avoid
  branding; record names GTX 580 — caption may carry it). Credit:
  "Krizhevsky, Sutskever & Hinton, University of Toronto" `[AI-004]`.
- **AI-Studio prompt:** "Super-realistic photograph-style scene, 16:9: an
  open desktop workstation with two large graphics cards, cooling fans
  spinning, above it a floating mosaic grid of small generic colourful
  picture tiles (simple drawn objects: dog, car, flower, boat). Dark
  background. No text, no logos, no brand names."
- **Verify:** no brand marks; mosaic tiles generic (no recognisable
  copyrighted photos); panel verbatim; two cards exactly.
- **Alt text:** "AlexNet trained on 1.2 million images for 5–6 days on two
  GPUs and won ImageNet 2012 with 15.3% top-5 error against 26.2% for
  second place."

### BT-VIS-005 — AI-005 Word2Vec (2013) · programmatic

- **Subject:** words as vectors; the analogy parallelogram.
- **Must show:** 2D scatter of word points (schematic placement, labelled
  "schematic 2D view") with parallelogram man→woman, king→queen and the
  equation "king − man + woman ≈ queen"; caveat caption verbatim in
  substance: "the analogy was shown in the authors' companion work"
  `[AI-005 caveats]`; panels: "1.6 billion words learned in under a day",
  "65.6% analogy accuracy (1000-dimensional, 6B words)" `[AI-005
  key_numbers]`. Credit: "Mikolov, Chen, Corrado & Dean, Google"
  `[AI-005]`.
- **Build spec:** queen placed exactly at king−man+woman (parallelogram
  exact by construction); other words schematic.
- **Verify:** parallelogram closes exactly (vector arithmetic on plotted
  coordinates); caveat caption present; panels verbatim.
- **Alt text:** "Words plotted as points in space: the step from man to
  woman equals the step from king to queen, so king − man + woman ≈
  queen. Word2Vec learned such vectors from 1.6 billion words in under a
  day."

### BT-VIS-006 — AI-006 Generative Adversarial Nets (2014) · programmatic

- **Subject:** learning by competition.
- **Must show:** two-network duel diagram: generator (noise → sample)
  vs discriminator (real/fake verdict), feedback loop arrows; equilibrium
  caption "at the optimum the discriminator can do no better than chance"
  `[AI-006 what_happened]`; panels: "MNIST log-likelihood 225 ± 2",
  "Toronto Face Database 2057 ± 26", "more than 85,000 citations by
  November 2024" `[AI-006 key_numbers]`. Credit: "Goodfellow et al.,
  Université de Montréal" `[AI-006]`.
- **Build spec:** schematic boxes/arrows programmatic; sample tiles
  generic digit-like blobs (labelled "schematic samples", not MNIST data).
- **Verify:** loop direction correct (discriminator verdict feeds both
  networks); panels verbatim; no real dataset images.
- **Alt text:** "A generator makes samples; a discriminator judges real
  from fake; both improve against each other until the discriminator is
  reduced to guessing."

### BT-VIS-009 — AI-009 BERT (2019) · programmatic

- **Subject:** read both ways; fill the mask.
- **Must show:** sentence strip "The cat sat on the [MASK]" with arrows
  from both sides converging on the mask, filled "mat" (illustrative
  sentence, labelled "illustration"); panels: "GLUE 80.5 (+7.7)",
  "MultiNLI 86.7%", "SQuAD v1.1 F1 93.2 · v2.0 83.1", "helped Search
  understand 1 in 10 US English searches (2019)" `[AI-009 key_numbers]`.
  Caveat caption: "93.2 came from a seven-model ensemble" `[AI-009
  caveats]`. Credit: "Devlin, Chang, Lee & Toutanova, Google AI Language"
  `[AI-009]`.
- **Build spec:** text schematic programmatic (exact typography).
- **Verify:** arrows bidirectional (left+right context); panels verbatim;
  ensemble caveat present.
- **Alt text:** "BERT reads a sentence in both directions to fill masked
  words. It reached GLUE 80.5 and helped Google Search better understand
  1 in 10 US English searches."

### BT-VIS-011 — AI-011 Denoising Diffusion (2020) · AI-Studio

- **Subject:** generation by reversing noise.
- **Must show:** horizontal strip: pure static noise gradually resolving
  into a recognisable image (a lighthouse `(build param)`), step labels
  "T = 1000 steps" `[AI-011 key_numbers]` with intermediate frames
  labelled "illustration of the process"; panels: "CIFAR-10 FID 3.17",
  "Inception score 9.46 ± 0.11" `[AI-011 key_numbers]`. Credit: "Ho, Jain
  & Abbeel, UC Berkeley" `[AI-011]`.
- **AI-Studio prompt:** "16:9 strip of six panels showing the same
  lighthouse scene emerging from television static: panel 1 pure noise,
  each next panel clearer, panel 6 a crisp lighthouse photograph. Dark
  background between panels. No text, no logos."
- **Verify:** six panels, noise strictly decreasing left→right; same scene
  throughout; "illustration" label present; panels verbatim (added
  programmatically).
- **Alt text:** "Pure noise resolving step by step into a lighthouse over
  1,000 diffusion steps. DDPM reached a CIFAR-10 FID of 3.17, competitive
  with the best GANs of its time."

### BT-VIS-012 — AI-012 AlphaFold 2 (2020) · AI-Studio

- **Subject:** protein structure at experimental accuracy.
- **Must show:** super-realistic protein ribbon render (generic fold,
  labelled "illustrative structure — not a specific protein"); panels:
  "CASP14 median GDT_TS 92.4 of 100", "summed z-score 244.0 (next best
  90.8)", "median backbone accuracy 0.96 Å", "58 of 92 domains above 90"
  `[AI-012 key_numbers]`. Credit: "Jumper, Evans, Pritzel et al.,
  DeepMind" `[AI-012]`.
- **AI-Studio prompt:** "Super-realistic molecular render, 16:9: a single
  protein ribbon structure in teal and amber helices and sheets floating
  on a dark background, depth of field, scientific visualisation style.
  No text, no labels, no logos."
- **Verify:** ribbon plausibly protein-like (continuous chain, helices/
  sheets); illustrative label present; no fake residue numbers; panels
  verbatim.
- **Alt text:** "An illustrative protein ribbon. AlphaFold 2 won CASP14
  with median GDT_TS 92.4 of 100 and 0.96 Å median backbone accuracy —
  experimental accuracy."

### BT-VIS-013 — AI-013 Grokking (2022) · programmatic

- **Subject:** memorisation first, generalisation a million steps later.
- **Must show:** log-x accuracy chart (schematic curves, labelled
  "schematic — milestones from the paper"): training accuracy near-perfect
  before 1,000 steps; validation flat near chance, then jumping near
  1,000,000 steps, "little generalisation before ~100,000" `[AI-013
  key_numbers]`; caption "division modulo 97, 50% training data"
  `[AI-013 key_numbers]`. Credit: "Power, Burda, Edwards, Babuschkin &
  Misra, OpenAI" `[AI-013]`.
- **Build spec:** curves drawn through the record's milestone points only;
  no invented intermediate values (smooth schematic between milestones,
  labelled).
- **Verify:** training milestone <1,000; validation jump at ~1,000,000;
  validation flat before ~100,000; schematic label present.
- **Alt text:** "Training accuracy hits near-perfect before 1,000 steps
  while validation stays at chance — then, near a million steps,
  validation suddenly jumps. That delayed generalisation is grokking."

### BT-VIS-014 — AI-014 InstructGPT (2022) · programmatic

- **Subject:** three steps from raw model to assistant.
- **Must show:** pipeline diagram: 1) supervised fine-tuning on human
  demonstrations → 2) reward model from human rankings → 3) PPO against
  the reward model `[AI-014 what_happened]`; panels: "1.3B InstructGPT
  preferred to 175B GPT-3", "40 contractor labelers" `[AI-014
  key_numbers]`; caption "the direct precursor of ChatGPT (30 Nov 2022)"
  `[AI-014 why_it_matters]`. Credit: "Ouyang et al., OpenAI" `[AI-014]`.
- **Build spec:** three-stage schematic programmatic.
- **Verify:** stage order and names exact; panels verbatim; no logos.
- **Alt text:** "InstructGPT: fine-tune on human demonstrations, train a
  reward model on human rankings, then optimise against it. Humans
  preferred the 1.3B aligned model to the 175B original."

### BT-VIS-019 — AI-019 GenCast (2024) · AI-Studio

- **Subject:** the odds themselves, forecast.
- **Must show:** super-realistic Earth with an ensemble fan: many faint
  storm-track trajectories spreading from one region (uncertainty made
  visible, labelled "schematic ensemble"); panels: "greater skill than
  ECMWF ENS on 97.2% of 1,320 targets", "15 days · 12-hour steps · more
  than 80 variables at 0.25°", "8 minutes per ensemble member" `[AI-019
  key_numbers]`. Credit: "Price, Sanchez-Gonzalez et al., DeepMind"
  `[AI-019]`. (Deliberately distinct from DIAG-16's single GraphCast
  trajectory.)
- **AI-Studio prompt:** "Super-realistic satellite view of Earth, 16:9,
  Atlantic hurricane region: dozens of faint translucent forecast track
  lines fanning out from one storm, spreading wider over time, over
  realistic cloud patterns. Dark space background. No text, no place
  labels, no logos."
- **Verify:** fan spreads (many trajectories, not one); no place labels;
  schematic label present; panels verbatim.
- **Alt text:** "An ensemble of possible storm tracks fanning out over
  the Atlantic. GenCast beat the best operational ensemble on 97.2% of
  1,320 targets by forecasting the odds, not just one future."

### BT-VIS-020 — AI-020 AlphaProof + AlphaGeometry 2 (IMO 2024) · programmatic

- **Subject:** silver standard, kernel-checked.
- **Must show:** scoreboard: six problem tiles, four solved (2 algebra,
  hardest problem, geometry), two combinatorics unsolved `[AI-020
  key_numbers]`; score "28 of 42 — gold threshold 29"; panels: "geometry
  in 19 seconds after formalisation", "hardest problem: solved by 5 human
  contestants", "every AlphaProof solution verified by the Lean kernel"
  `[AI-020]`. Credit: "Hubert, Mehta, Sartran, Luong et al., DeepMind"
  `[AI-020]`.
- **Build spec:** tile scoreboard programmatic (exact counts).
- **Verify:** 4 solved / 2 unsolved tiles; 28<29 shown; 19 seconds and 5
  verbatim; no medal imagery claiming an award (record: medal-equivalent
  score, not a contestant).
- **Alt text:** "IMO 2024 scoreboard: four of six problems solved for 28
  of 42, one point below gold. AlphaGeometry 2 took 19 seconds on the
  geometry problem; AlphaProof's solutions were Lean-kernel verified."

### BT-VIS-021 — AI-021 Gemini Deep Think (IMO 2025) · programmatic

- **Subject:** gold standard, officially graded.
- **Must show:** scoreboard: five of six solved perfectly, Problem 6
  unsolved; "35 of 42 — the gold threshold"; panels: "worked in natural
  language within the 4.5-hour limit", "solutions officially graded and
  certified by IMO coordinators" `[AI-021]`. Credit: "Google DeepMind
  Gemini team" `[AI-021]`. No Google logo.
- **Build spec:** scoreboard matching BT-VIS-020's design family.
- **Verify:** 5 solved tiles; 35 = threshold wording exact ("equals the
  threshold", not "won gold"); certification wording matches record
  caveat (solutions certified, not the system).
- **Alt text:** "IMO 2025: five problems solved perfectly for 35 of 42,
  exactly the gold threshold, in natural language inside the time limit —
  the first AI solutions officially graded by IMO coordinators."

### BT-VIS-022 — AI-022 OpenAI experimental model (IMO 2025) · programmatic

- **Subject:** a second lab at gold level — lab-reported.
- **Must show:** scoreboard: five of six solved, "35 of 42 (reported)";
  prominent ribbon "LAB-REPORTED — not IMO-certified" `[AI-022 caveats]`;
  panels: "each proof graded independently by 3 former IMO medalists",
  "two 4.5-hour sessions, no tools or internet" `[AI-022]`. Credit:
  "Wei, Hsu, Brown et al., OpenAI" `[AI-022]`. No OpenAI logo.
- **Build spec:** scoreboard family with the lab-reported ribbon visually
  distinct from BT-VIS-021's certified badge.
- **Verify:** ribbon present and legible; "35 of 42" never paired with
  "won"/"gold medal" wording; 3 graders verbatim.
- **Alt text:** "OpenAI reported 35 of 42 at IMO 2025, graded by three
  former medalists. Lab-reported, not IMO-certified — a second lab at
  gold level the same week."

### BT-VIS-023 — AI-023 FLT formalised in Lean (2026) · programmatic

- **Subject:** a human proof, machine-checked end to end.
- **Must show:** log-scale size bars: "13 million lines · 29,500
  theorems" `[AI-023 key_numbers]`; build panel "60,475 modules rebuilt
  from scratch in 5h32m" `[AI-023 key_numbers]`; kernel-check motif
  (statement → comparator → independent kernel); caption "Wiles &
  Taylor's proof (1995), formalised 2026 — related milestone, not a
  proof" `[AI-023 caveats, spec §5 label]`. Credit: "Anthropic (Claude
  agents); independently checked by Kevin Buzzard" `[AI-023]`.
- **Build spec:** bars from record numbers (log axis labelled).
- **Verify:** bar values exact; 5h32m verbatim; "related milestone, not a
  proof" label present; no claim the AI proved FLT originally.
- **Alt text:** "The Lean formalisation of Fermat's Last Theorem: 13
  million lines, 29,500 theorems, rebuilt from scratch in 5 hours 32
  minutes and checked with an independent kernel."

### BT-VIS-024 — AI-024 Poincaré formalised twice (2026) · programmatic

- **Subject:** two independent formalisations, one statement.
- **Must show:** twin-verification diagram: two team lanes (Qin–Liao–
  Khaitan–Chow, 27 Sept 2026; FrenzyMath, 6 Oct 2026) converging on
  "Mathlib's Poincaré statement" with comparator + Nanoda kernel checks,
  plus "independent rebuild and audit, 10 Oct 2026" `[AI-024]`; panel:
  "2 independent complete formalisations" `[AI-024 key_numbers]`;
  caption "Perelman's proof (2002–03), formalised — related milestone,
  not a proof" `[AI-024 caveats]`.
- **Build spec:** lane diagram programmatic; dates verbatim.
- **Verify:** two lanes distinct; dates exact; no smooth-4D Poincaré
  mention (different problem, excluded by record); milestone label
  present.
- **Alt text:** "Two independent teams formalised Perelman's Poincaré
  proof in Lean in autumn 2026, agreeing on Mathlib's statement with
  independent-kernel checks — the strongest corroboration formal
  mathematics offers."

### BT-VIS-025 — AI-025 Riemann Hypothesis proved (2026) · programmatic

- **Subject:** verified by machines, at machine scale.
- **Must show:** verification timeline: 20 Nov 2026 proof released →
  21 Nov 2026 Lean FRO + Mathlib Initiative joint certification `[AI-025]`;
  scale bars: "175,187 modules compiled with zero errors", "Sernau
  editions: 299,902 readable / 76,149 compact lines" `[AI-025
  key_numbers]`; caption "no complete human-readable account yet —
  machine re-verification is the load-bearing check" `[AI-025
  why_it_matters/caveats]`; cross-reference chip "see the zeros:
  MN-THM-000032". Credit: "Alpöge (with Claude); Sernau; Sutherland;
  Lean FRO & Mathlib Initiative" `[AI-025]`.
- **Build spec:** timeline + log bars programmatic from record numbers.
- **Verify:** dates and counts verbatim; caveat caption present; no
  "human-verified" wording anywhere.
- **Alt text:** "Alpöge's Lean proof of the Riemann Hypothesis, released
  20 November 2026 and jointly certified the next day: 175,187 modules
  compiled with zero errors, replayed under multiple kernels."

---

## 3. Section visuals (9 briefs)

### SEC-VIS-01 — Learn Part 1 hero: How to Use MATHNET · AI-Studio

- **Subject:** Banzai presenting the Universe Graph.
- **Must show:** Banzai (presenter scale, margin) gesturing at a glowing
  node graph: cyan nodes, one amber node, silver concept nodes
  `[learn_guide PART1_GRAPH: cyan=Established, amber=Under challenge,
  silver=supporting ideas]`; caption "cyan = Established · amber = Under
  challenge · silver = concepts" `[PART1_GRAPH]`. No baked counts.
- **AI-Studio prompt:** "Super-realistic scene, dark background, 16:9: a
  muscular black and khaki-green spiky hyena with sharp teeth and a
  piercing stare, standing at the left margin presenting a glowing
  network graph of cyan nodes joined by arrows, one amber node, several
  silver nodes, on a dark academic backdrop. The graph is the focus; the
  hyena is small. No text, no numbers, no logos, no ring or frame around
  the hyena."
- **Verify:** hyena matches avatar identity (super-realistic, teeth,
  stare, no ring); amber node present exactly once-ish; caption verbatim.
- **Alt text:** "Banzai presents MATHNET's map: cyan nodes are Established
  proofs, amber means under challenge, silver nodes are supporting
  concepts."

### SEC-VIS-02 — Learn §1.3 The Six Evidence Layers · programmatic

- **Subject:** L1–L6 stacked, with the Established gate.
- **Must show:** six labelled layers L1 literature, L2 structured proof,
  L3 Lean, L4 independent re-verification, L5 computational checks, L6
  challenge log `[model evidence layers; PART1 §1.3]`; gate bracket over
  L1+L2+L3 + "0 open critical challenges" `[PART1_INTRO gate wording]`;
  amber branch "open critical challenge → Under challenge, not counted".
- **Build spec:** stacked-bar diagram programmatic; layer names from the
  model/Learn text verbatim.
- **Verify:** six layers in order; gate covers exactly L1–L3 + challenge
  condition; amber branch wording matches Learn text.
- **Alt text:** "Six evidence layers: literature, structured proof, Lean,
  independent re-verification, computational checks and the challenge
  log. A theorem is Established when L1, L2 and L3 are present with no
  open critical challenge."

### SEC-VIS-03 — Learn §1.4 Proof Journey Levels 0–4 · programmatic

- **Subject:** the staircase from intuition to Lean code.
- **Must show:** five ascending steps labelled verbatim: "Level 0 —
  Intuition", "Level 1 — Informal proof", "Level 2 — Rigorous proof",
  "Level 3 — Formal statement", "Level 4 — Lean code" `[detail_v20.js
  LEVEL_NAMES]`; Guided Paths ribbon beneath (3 paths `[model
  guided_paths]` — count derived at build, caption carries it).
- **Build spec:** staircase diagram programmatic.
- **Verify:** level names byte-identical to LEVEL_NAMES; five steps
  ascending left→right.
- **Alt text:** "The Proof Journey climbs five levels: intuition, informal
  proof, rigorous proof, formal statement, and Lean code."

### SEC-VIS-04 — Learn Part 2 hero: Reading a Theorem & Glossary · AI-Studio

- **Subject:** Banzai annotating a theorem statement.
- **Must show:** Banzai beside a large statement card reading
  "a² + b² = c²" `[MN-THM-000004 statement]` with annotation callouts
  (hypothesis / conclusion / symbols) added programmatically; caption
  "every symbol defined; every statement readable" `[Part 2 structure]`.
- **AI-Studio prompt:** "Super-realistic scene, dark background, 16:9: a
  muscular black and khaki-green spiky hyena with sharp teeth presenting
  a large glowing theorem card showing a right-angled triangle diagram,
  dark academic backdrop, hyena small at the margin. No text, no logos,
  no ring or frame around the hyena." (Statement text + callouts added
  programmatically so wording is exact.)
- **Verify:** card text exact a²+b²=c²; callouts point at hypothesis/
  conclusion correctly; hyena identity consistent.
- **Alt text:** "Banzai walks through a theorem statement — a² + b² = c² —
  with each part labelled: hypothesis, conclusion, and every symbol
  defined in the glossary."

### SEC-VIS-05 — Learn Part 3 hero: Doing Proofs Yourself · AI-Studio

- **Subject:** a proof is a chain of justified steps.
- **Must show:** Banzai laying a chain of glowing links from "axioms &
  definitions" to "the statement" `[PART3_INTRO]`; caption "a finite chain
  of justified steps — every step earned" `[PART3_INTRO, paraphrase
  labelled]`. Seven-techniques motif optional (seven links `(build
  param)` — §3.2 has seven techniques `[learn_guide §3.2]`).
- **AI-Studio prompt:** "Super-realistic scene, dark background, 16:9: a
  muscular black and khaki-green spiky hyena with sharp teeth placing
  glowing chain links in a line across a dark workbench, each link
  lighting as it connects, hyena small at the margin. No text, no logos,
  no ring or frame around the hyena."
- **Verify:** chain reads left→right as a sequence; hyena identity;
  caption matches PART3_INTRO substance (no "examples prove" wording).
- **Alt text:** "Banzai lays a chain link by link: a proof is a finite
  chain of justified steps from axioms and definitions to the exact
  statement — never a pile of examples."

### SEC-VIS-06 — Research Lab banner · AI-Studio

- **Subject:** honest drafts on a workbench — preprints, not established.
- **Must show:** Banzai at a workbench with draft manuscripts, pencil
  annotations, amber/draft lighting (visually distinct from cyan
  Established); banner text verbatim: "AUTHOR'S RESEARCH PREPRINTS — NOT
  HUMAN-REFEREED" `[_LAB_BANNER, build_prototype.py]`; caption "strictly
  separated from the established collection; published so anyone can
  check them" `[_LAB_BANNER substance]`. No baked counts (Lab strip is
  derived).
- **AI-Studio prompt:** "Super-realistic scene, warm amber workshop
  lighting, 16:9: a muscular black and khaki-green spiky hyena with sharp
  teeth at a wooden workbench covered with draft manuscript pages,
  pencils and margin notes, reading glasses beside the pages. Hyena small
  at the margin. No text, no logos, no ring or frame around the hyena."
  (Banner text added programmatically, verbatim.)
- **Verify:** banner byte-identical to _LAB_BANNER opening; amber (not
  cyan) palette; no "proved/established" wording in image; hyena
  identity.
- **Alt text:** "Banzai at a workbench of draft manuscripts. The Research
  Lab holds the author's preprints — not human-refereed, strictly
  separated from the established collection."

### SEC-VIS-07 — AI/SI Breakthroughs header · AI-Studio

- **Subject:** a timeline of turning points, 1958–2026.
- **Must show:** Banzai presenting a rising timeline ribbon with milestone
  markers (generic icons: perceptron grid, chess piece, Go stone, protein
  ribbon, medal) `[AI-001/003/007/012/020 subjects]`; end labels "1958"
  and "2026" `[AI-001 year; AI-025 year]`; caption "documented
  milestones, not proofs" `[_AI_INTRO, build_prototype.py]`.
- **AI-Studio prompt:** "Super-realistic scene, dark background, 16:9: a
  muscular black and khaki-green spiky hyena with sharp teeth presenting
  a glowing rising timeline ribbon with small milestone icons — a grid of
  dots, a chess knight, a Go stone, a protein ribbon, a gold medal —
  hyena small at the margin. No text, no numbers, no logos, no ring or
  frame around the hyena." (Years + caption added programmatically.)
- **Verify:** icons generic (no logos); 1958/2026 labels match record
  range; caption verbatim from _AI_INTRO.
- **Alt text:** "Banzai presents a timeline of AI turning points from 1958
  to 2026 — documented milestones, not proofs."

### SEC-VIS-08 — AI/SI Facts header · AI-Studio

- **Subject:** fact cards, sourced stories.
- **Must show:** Banzai fanning a hand of glowing fact cards (generic
  card backs, no readable invented text); caption "interesting facts,
  every one sourced" `[Facts section design, ai-facts-expansion2.md]`.
  No baked fact count (derived at build; caption carries it).
- **AI-Studio prompt:** "Super-realistic scene, dark background, 16:9: a
  muscular black and khaki-green spiky hyena with sharp teeth fanning a
  hand of glowing blank cards like a card sharp, playful grin, hyena at
  the margin, cards as the focus. No text, no numbers, no logos, no ring
  or frame around the hyena."
- **Verify:** cards blank/generic (no invented facts readable); hyena
  identity; no baked counts.
- **Alt text:** "Banzai fans a hand of fact cards — interesting AI/SI
  facts, every one sourced and checked."

### SEC-VIS-09 — Contribute: submit a proof · programmatic

- **Subject:** the contribution pipeline, honestly gated.
- **Must show:** pipeline: "Submit a proof" → "verified at the full bar
  (sources checked, Lean type-check where possible)" → "admitted and
  credited by name" `[Inc 1 form terms]`; side note "submitting transfers
  no ownership — MATHNET belongs to Jake Riley" `[Inc 1 form terms]`.
- **Build spec:** three-stage pipeline programmatic; wording from the
  live form/contribute copy.
- **Verify:** stage wording matches the form's stated terms; no promise
  of admission without verification.
- **Alt text:** "Submit a proof; it is verified at the full bar — sources
  checked, Lean type-checked where possible — and admitted credited by
  name. Submitting transfers no ownership."

---

## 4. Batching plan

### 4.1 Counts

| Set | Briefs | AI-Studio | Programmatic | Reuse |
|---|---|---|---|---|
| Theorem visuals | 40 (+2 skips: THM-VIS-006, THM-VIS-023) | 2 (011 Pigeonhole, 034 Poincaré) | 38 | — |
| Breakthrough visuals | 17 new | 5 (003, 004, 011, 012, 019) | 12 | 8 (DIAG-05/10/11/13/15/16/17/18) |
| Section visuals | 9 | 6 (01, 04, 05, 06, 07, 08) | 3 (02, 03, 09) | — |
| **New builds** | **66** | **13** | **53** | 8 placements reused |

Total placements: 74 (40 theorem + 25 breakthrough + 9 section).

### 4.2 AI-Studio Batch 3 (9, in value order)

1. **SEC-VIS-06** Research Lab banner — honesty-critical surface; do first.
2. **SEC-VIS-07** Breakthroughs header — ships with the 25-entry expansion.
3. **SEC-VIS-08** Facts header — ships with the Facts section.
4. **THM-VIS-034** Poincaré loops — landmark; topology check is the risk.
5. **SEC-VIS-01** Learn Part 1 hero.
6. **BT-VIS-012** AlphaFold 2 ribbon.
7. **BT-VIS-019** GenCast ensemble fan.
8. **BT-VIS-003** Deep Blue scene.
9. **THM-VIS-011** Pigeonhole dovecote.

### 4.3 AI-Studio Batch 4 (4 + 3 Facts alternates)

1. **BT-VIS-004** AlexNet workstation. 2. **BT-VIS-011** DDPM strip.
3. **SEC-VIS-04** Learn Part 2 hero. 4. **SEC-VIS-05** Learn Part 3 hero.
Fillers (Facts alternates, one-line briefs in `diag-briefs-for-doc.txt`):
FACT-038 Chinook search-scale bar (10^14 of 5×10^20); FACT-047 ImageNet
mosaic (14,197,122 / 21,841 / ≈650 — generic thumbnails only, no real
ImageNet images); FACT-027 Hopfield energy landscape (1982/2024 only).
Each filler needs its full brief written from its FACT record before
generation (numbers above are the alternate-line citations).

### 4.4 Programmatic build order (53)

**P1 — landmarks + core (10):** THM-VIS-032 RH zeros · 033 FLT lattice ·
004 Pythagoras windmill · 009 Angles · 041 PNT · 035 FTC · 016 IVT ·
029 MVT · 028 Rolle · 031 EVT.

**P2 — main body (38):** theorems 001, 002, 003, 005, 008, 010, 012, 013,
014, 015, 017, 018, 019, 021, 024, 026, 030, 036, 037, 038, 039, 040, 042;
breakthroughs BT-VIS-002, 005, 006, 009, 013, 014, 020, 021, 022, 023, 024,
025; sections SEC-VIS-02, 03, 09.

**P3 — marginal, drop first (5):** THM-VIS-007 Bézout · 020 Rational Root ·
022 Well-Ordering · 025 Archimedean · 027 √p parity.

### 4.5 Verification harness (same discipline as Batch 1)

- Every programmatic build ships with its recomputation: sieve counts
  (π(10⁶)=78,498; π(10⁵)=9,592), exact Fraction identities (bisection
  brackets, f(2/3)=0, block sums ≥½), pixel measurements (bar ratios,
  angle readings, projection feet), and cell-by-cell readbacks (Cantor
  diagonal, Pascal entries). A build is done when the measurement passes,
  not when it looks right.
- Every AI-Studio image gets its brief checklist applied (counts, topology,
  no logos/likenesses, Banzai identity); text panels are composited
  programmatically afterwards so wording is byte-exact. Two failed
  generations on a topology/count check → programmatic fallback (specified
  per brief where relevant).
- Finals land in `cycle24-work/app-visuals/final/` as
  `{thm,bt,sec}-vis-NNN.png` (1920×1080) with a FINAL-SET record (source,
  method, evidence, SHA-256), mirroring `diagrams/FINAL-SET-01-09.md`.

### 4.6 Staging notes

- **Guards:** extend the R33h number-parity discipline to these visuals at
  staging — every baked number must resolve to the cited record field,
  `key_numbers`, compcheck, or Batch A prep L5 spec; alt-text numbers
  whitelisted the same way. Theorem visuals attach at Proof Journey
  Level 0; breakthrough visuals on cards; section visuals at section
  heads. Derived counts (theorem totals, Lab strip, fact counts) stay in
  captions, never baked.
- **Increment pairing:** THM-VIS-035..040 ship with their Batch A records
  (Increment 3); THM-VIS-041/042 with PNT/Dirichlet (Increment 4);
  BT-VIS-019..025 ship with the Breakthroughs expansion (Increment 6). Landmark theorem visuals
  (032/033/034) can ship in any increment — their records are live.
- **Credit lines** travel with the images (caption or panel) naming the
  record's people; breakthrough visuals keep the entry's status honesty
  (BT-VIS-022's lab-reported ribbon is the load-bearing example).
- **No likenesses:** Kasparov, Lee Sedol, and all named people appear as
  names in panels only, never as depicted faces.
