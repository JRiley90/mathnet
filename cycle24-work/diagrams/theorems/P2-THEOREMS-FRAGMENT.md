# P2 Theorems Fragment — MATHNET VISUALS P2 (23 exact builds)

Built by `build_theorems_p2.py`; independently verified by `verify_theorems_p2.py` (111/111 checks PASS, exit 0). All PNGs 1920×1080, house style (BG #0d1226 etc.), every plotted number computed in-script; build assertions enforce each brief's Verify arithmetic. Professional bar applied (Jake, 8 Dec ~1:48am): every final was read visually and rebuilt until clean — no clipping, overlap, garbling or amateur layout remains; legible at 390px card width (titles ≥31pt-equivalent, body ≥11.5). Visual doctrine applied (Jake, 8 Dec ~1:59am): the theorem/proof itself is the picture in every frame; no Banzai depiction (none briefed for theorem visuals); side panels carry only brief-required text/credits and never outweigh the mathematical content.

## THM-VIS-001 — Infinitude of Primes

- File: `theorems/vis-primes-infinitude.png`
- SHA-256: `8365f4c0680ed6d195feff040b2504b3e32a0a81046514f102c762aa1efdcdb8`
- Computed values: chain = [3, 7, 31, 211, 2311]; pi_200 = 46; pi_1000 = 168
- Work-dominant (visual doctrine): yes — the mathematical construction/plot fills the frame; panels carry only brief-required captions, credits and honesty labels.
- Checklist verdicts (brief Verify items):
  - PASS — chain arithmetic recomputed: 3, 7, 31, 211, 2311 (each prime by trial division)
  - PASS — strip markers = sieve primes ≤200, cross-checked by trial division
  - PASS — π(1000)=168 recomputed
- Verifier evidence (independent recomputation + pixel checks):
  - PASS — 001: Euclid chain recomputed, each value prime (trial division)
  - PASS — 001: recorded strip primes == trial-division primes ≤200  46 primes
  - PASS — 001: every prime ≤200 has a tall cyan tick (probe at y=+0.35)  bad=[]
  - PASS — 001: no composite has a tall tick (probe at y=+0.35)  flagged=[]
  - PASS — 001: π(1000)=168 by odd-only sieve
  - PASS — 001: amber ring present around each chain result
- Alt text (verbatim from brief): "Euclid's construction: multiplying the first primes and adding one always produces a number with a new prime factor — 3, 7, 31, 211, 2311. There are 168 primes up to 1,000, and the primes never run out."

## THM-VIS-002 — Irrationality of √2

- File: `theorems/vis-sqrt2-irrational.png`
- SHA-256: `1df3f33318e64745d84e96fa1a44ed870887a9053d23791661c62e248a3ac746`
- Computed values: conv = [[3, 2], [7, 5], [17, 12], [41, 29], [99, 70]]
- Work-dominant (visual doctrine): yes — the mathematical construction/plot fills the frame; panels carry only brief-required captions, credits and honesty labels.
- Checklist verdicts (brief Verify items):
  - PASS — marker positions = p/q exactly (Fraction values recorded)
  - PASS — p²−2q²=±1 for each convergent
  - PASS — diagonal/side ratio = √2 (exact 45° construction)
  - PASS — exhaustive denominator ≤5,000 scan: no p²=2q²
- Verifier evidence (independent recomputation + pixel checks):
  - PASS — 002: p²−2q²=±1 for all convergents
  - PASS — 002: markers at exact p/q pixels, correct side of √2 line  bad=[]
  - PASS — 002: zoom inset — closest fractions visibly miss √2 (≥3px gap)  bad=[]
  - PASS — 002: diagonal/side pixel ratio = √2 within 1px  diag 641.1 side 453.3
  - PASS — 002: square sides equal in pixels (unit square)
  - PASS — 002: exhaustive q≤5000 — no fraction squares to 2
- Alt text (verbatim from brief): "The diagonal of a 1×1 square is √2. Fractions 3/2, 7/5, 17/12, 41/29 and 99/70 close in on it but never land: no fraction squares to exactly 2."

## THM-VIS-003 — Sum of the First n Numbers

- File: `theorems/vis-sum-staircase.png`
- SHA-256: `deb6a4571f1c1c7f3e3d9a128eadafeba97d8a894cad7d96c72d0d1de1c2120f`
- Computed values: dots_each = 55; rectangle = 110; sum100 = 5050
- Work-dominant (visual doctrine): yes — the mathematical construction/plot fills the frame; panels carry only brief-required captions, credits and honesty labels.
- Checklist verdicts (brief Verify items):
  - PASS — dot count 55 per staircase (computed placement, pixel blob count in verifier)
  - PASS — rectangle 10×11=110
  - PASS — 5,050 arithmetic recomputed
- Verifier evidence (independent recomputation + pixel checks):
  - PASS — 003: cyan dot blob count = 55  count=55
  - PASS — 003: amber dot blob count = 55  count=55
  - PASS — 003: 55+55=110=10×11; 100×101÷2=5050
  - PASS — 003: every recorded cyan dot centre is cyan in pixels  bad=[]
- Alt text (verbatim from brief): "Dots in a staircase 1 to 10 pair with a mirrored staircase to make a 10 by 11 rectangle, so the staircase holds 55 dots — half of 110. In general 1 to 100 sums to 5,050."

## THM-VIS-005 — Fundamental Theorem of Arithmetic

- File: `theorems/vis-fta-factor-trees.png`
- SHA-256: `5a641f6c5d264b4475931cee139dfa636e3fbf4ab3a35bb1c289a0aeb28872e9`
- Computed values: leaves = [2, 2, 3, 5]
- Work-dominant (visual doctrine): yes — the mathematical construction/plot fills the frame; panels carry only brief-required captions, credits and honesty labels.
- Checklist verdicts (brief Verify items):
  - PASS — every leaf prime (trial division)
  - PASS — leaf products recompute to 60
  - PASS — both trees' leaf multisets identical {2,2,3,5}
  - PASS — second panel: 3×20=4×15=60 and 3 | 6×10
- Verifier evidence (independent recomputation + pixel checks):
  - PASS — 005: leaves prime, products 60, multisets equal
  - PASS — 005: green leaf rings present at all 8 leaf positions  bad=[]
  - PASS — 005: lemma panel arithmetic 3×20=4×15=60, 3|60, 3|6
- Alt text (verbatim from brief): "60 breaks down two ways — 6×10 and 4×15 — and both end at the same primes 2, 2, 3, 5. Every number has exactly one prime recipe."

## THM-VIS-008 — Fermat's Little Theorem

- File: `theorems/vis-fermat-little-clock.png`
- SHA-256: `332b4b53802aa2990b22aa1dccbe7600524408fdc05855c9063ce9f0fa814c8b`
- Computed values: perm = 1=2; 2=4; 3=6; 4=1; 5=3; 6=5
- Work-dominant (visual doctrine): yes — the mathematical construction/plot fills the frame; panels carry only brief-required captions, credits and honesty labels.
- Checklist verdicts (brief Verify items):
  - PASS — arrows match ×2 mod 7 for all six residues (1→2→4→1, 3→6→5→3)
  - PASS — no residue maps to 0; permutation is a bijection
  - PASS — 2⁶=64, 64 mod 7 = 1 recomputed
- Verifier evidence (independent recomputation + pixel checks):
  - PASS — 008: ×2 mod 7 cycles 1→2→4→1, 3→6→5→3; bijective; never 0
  - PASS — 008: 2⁶=64, 64 mod 7 = 1
  - PASS — 008: residue nodes 1–6 present at clock positions (ring probe)  bad=[]
  - PASS — 008: clock nodes equally spaced (≈51.4° = 360/7 apart)  diffs=[51.4, 51.4, 51.4, 51.4, 51.4]
- Alt text (verbatim from brief): "On a 7-clock, multiplying by 2 shuffles the residues 1 to 6 without collision, and 2 to the power 6 is 64, which leaves remainder 1 on division by 7."

## THM-VIS-010 — Sum of a Geometric Series

- File: `theorems/vis-geometric-series.png`
- SHA-256: `d46081324daa684e16ef82757177b47bd235765607f920944ab837543724ca85`
- Computed values: S = 15
- Work-dominant (visual doctrine): yes — the mathematical construction/plot fills the frame; panels carry only brief-required captions, credits and honesty labels.
- Checklist verdicts (brief Verify items):
  - PASS — bar heights ratio 1:2:4:8 (pixel-measured)
  - PASS — total 15 recomputed
  - PASS — square subdivision areas exactly 1/2..1/64, sum with remainder = 1
- Verifier evidence (independent recomputation + pixel checks):
  - PASS — 010: bar pixel heights ratio 1:2:4:8  ratios=[1.0, 1.996, 3.988, 7.932]
  - PASS — 010: 1+2+4+8=15; (2⁴−1)/(2−1)=15
  - PASS — 010: square pieces are 1/2..1/64 and sum + remainder = 1
  - PASS — 010: each halving piece present (blend colour, offset from label)  bad=[]
- Alt text (verbatim from brief): "Bars 1, 2, 4, 8 sum to 15. Doubling the stack and subtracting cancels everything in the middle, leaving (2⁴−1)/(2−1)."

## THM-VIS-012 — Binomial Theorem

- File: `theorems/vis-binomial-pascal.png`
- SHA-256: `6cf36decc489938a071c0daade12a92fe2bc4cb0129b3d59a15212ba4e73a170`
- Computed values: rows = [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1], [1, 5, 10, 10, 5, 1], [1, 6, 15, 20, 15, 6, 1]]
- Work-dominant (visual doctrine): yes — the mathematical construction/plot fills the frame; panels carry only brief-required captions, credits and honesty labels.
- Checklist verdicts (brief Verify items):
  - PASS — every entry equals C(n,k) (math.comb)
  - PASS — highlighted row 3 = 1,3,3,1 matches (x+y)³ coefficients
  - PASS — arrows connect correct parents (6=3+3, 10=4+6, 20=10+10)
- Verifier evidence (independent recomputation + pixel checks):
  - PASS — 012: recorded rows == math.comb rows 0–6
  - PASS — 012: row 3 = 1,3,3,1 = (x+y)³ coefficients
  - PASS — 012: Pascal recurrence holds for every interior entry
  - PASS — 012: every Pascal cell ring present (row 3 amber, others cyan)  bad=[]
- Alt text (verbatim from brief): "Pascal's triangle to row 6. Row 3 — 1, 3, 3, 1 — gives the coefficients of (x+y)³, and each entry is the sum of the two above it."

## THM-VIS-013 — Cantor's Theorem

- File: `theorems/vis-cantor-diagonal.png`
- SHA-256: `04184b419063616645dbd3add162e5382ea2c98a71ecb1152dd67be15159dd73`
- Computed values: grid = [[1, 0, 1, 1, 0, 0, 1, 0], [0, 0, 1, 0, 1, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 1], [1, 0, 1, 0, 1, 0, 1, 1], [1, 1, 0, 0, 1, 0, 0, 0], [0, 0, 1, 0, 1, 0, 1, 0], [1, 0, 1, 1, 0, 1, 0, 1], [1, 1, 0, 0, 0, 1, 0, 1]]; flipped = [0, 1, 1, 1, 0, 1, 1, 0]
- Work-dominant (visual doctrine): yes — the mathematical construction/plot fills the frame; panels carry only brief-required captions, credits and honesty labels.
- Checklist verdicts (brief Verify items):
  - PASS — flipped row differs from row i at column i for every i (cell-by-cell readback in verifier)
  - PASS — honesty label present verbatim: 'finite illustration of the diagonal idea — the theorem is about infinite sets'
- Verifier evidence (independent recomputation + pixel checks):
  - PASS — 013: flipped[i] != grid[i][i] for all i (recorded data)
  - PASS — 013: pixel readback of all 64 cells matches recorded grid  bad=[]
  - PASS — 013: flipped row cells present (red) at all 8 positions  bad=[]
- Alt text (verbatim from brief): "A list of binary rows with the diagonal highlighted. Flipping the diagonal builds a row that differs from every listed row, so the list can never be complete. Finite illustration; the theorem concerns infinite sets."

## THM-VIS-014 — Divergence of the Harmonic Series

- File: `theorems/vis-harmonic-divergence.png`
- SHA-256: `8709f67bf96c12f7919b2d355960f067b9d26f70eeb122d4ec0718690e3b477e`
- Computed values: H = [1, 3/2, 25/12, 761/280, 2436559/720720, 586061125622639/144403552893600]; blocks = [1/2, 7/12, 533/840, 95549/144144, 13981692518567/20629078984800]; H1024 = 7.50918
- Work-dominant (visual doctrine): yes — the mathematical construction/plot fills the frame; panels carry only brief-required captions, credits and honesty labels.
- Checklist verdicts (brief Verify items):
  - PASS — bar heights match exact Fractions H₁..H₃₂
  - PASS — each doubling block ≥ 1/2 recomputed exactly
  - PASS — dashed floor values 1+k/2 at k=0..5; H₂ₖ ≥ floor
  - PASS — H(1024) > 6 exact
- Verifier evidence (independent recomputation + pixel checks):
  - PASS — 014: H values match brief decimals
  - PASS — 014: each doubling block ≥ 1/2 (exact)  blocks=['1/2', '7/12', '533/840', '95549/144144', '13981692518567/20629078984800']
  - PASS — 014: H₂ₖ ≥ 1+k/2 for k=0..5
  - PASS — 014: H(1024) > 6 exact  H1024=7.5092
  - PASS — 014: bar tops at exact H heights in pixels  bad=[]
  - PASS — 014: dashed floor markers at 1+k/2 in pixels  bad=[]
- Alt text (verbatim from brief): "Partial sums of 1 + 1/2 + 1/3 + … at 1, 2, 4, 8, 16 and 32 terms climb past 4, because each doubling block of terms adds at least a half. The total grows without bound."

## THM-VIS-015 — AM–GM Inequality

- File: `theorems/vis-amgm-semicircle.png`
- SHA-256: `c22c7b05ce119dc61bdeac4fa03ed3125bf4dc896041e98a7f1afb569be06763`
- Computed values: a = 2; b = 8; radius = 5; altitude = 4
- Work-dominant (visual doctrine): yes — the mathematical construction/plot fills the frame; panels carry only brief-required captions, credits and honesty labels.
- Checklist verdicts (brief Verify items):
  - PASS — altitude/radius pixel ratio = 4/5
  - PASS — foot splits diameter 2:8
  - PASS — equality panel altitude = radius exactly
- Verifier evidence (independent recomputation + pixel checks):
  - PASS — 015: altitude/radius pixel ratio = 4/5  377.1/471.4=0.800
  - PASS — 015: foot splits diameter 2:8 in pixels  188.6:754.3
  - PASS — 015: altitude marker (green) at (2,4)
  - PASS — 015: equality panel altitude = radius in pixels  alt 257.1 rad 257.1
  - PASS — 015: exact geometry 2·8=16, √16=4, (2+8)/2=5
- Alt text (verbatim from brief): "A semicircle on a diameter split 2 and 8. The radius is 5, the altitude at the split is 4 — the geometric mean never exceeds the arithmetic mean, and they match only when the parts are equal."

## THM-VIS-017 — Wilson's Theorem

- File: `theorems/vis-wilson-pairing.png`
- SHA-256: `69f7eca16cce48cc9b72e07f248d7334265416ffbb1d2bfa2717c33688bf78b1`
- Computed values: pairs = [[2, 4], [3, 5]]
- Work-dominant (visual doctrine): yes — the mathematical construction/plot fills the frame; panels carry only brief-required captions, credits and honesty labels.
- Checklist verdicts (brief Verify items):
  - PASS — 2·4≡1, 3·5≡1, 1²≡1, 6²≡1 (mod 7)
  - PASS — 720 mod 7 = 6; 5040 mod 8 = 0
  - PASS — product of all residues ≡ 6 ≡ −1 (mod 7)
  - PASS — 3! mod 4 = 2
- Verifier evidence (independent recomputation + pixel checks):
  - PASS — 017: 2·4≡1, 3·5≡1, 1²≡1, 6²≡1 (mod 7)
  - PASS — 017: 720 mod 7=6; 5040 mod 8=0; 3! mod 4=2; product ≡−1
  - PASS — 017: nodes present — loners 1,6 amber-ringed, partners cyan  bad=[]
- Alt text (verbatim from brief): "Modulo 7 the numbers 2 and 4, and 3 and 5, pair up to give 1, leaving 1 and 6 alone — so 6! leaves remainder 6. For 8 the remainder is 0: the remainder is n−1 exactly for primes."

## THM-VIS-018 — Chinese Remainder Theorem

- File: `theorems/vis-crt-clocks.png`
- SHA-256: `c27614d9520c23f3efaecf95fdd123246885c77f3f2f6354802d0a73c8f68591`
- Computed values: marks = [23, 128, 233]
- Work-dominant (visual doctrine): yes — the mathematical construction/plot fills the frame; panels carry only brief-required captions, credits and honesty labels.
- Checklist verdicts (brief Verify items):
  - PASS — 23 mod 3=2, mod 5=3, mod 7=2
  - PASS — spacing 105 = 3·5·7
  - PASS — no other solution in [0,105) (exhaustive scan)
  - PASS — clock hands at remainder/modulus × 360°
- Verifier evidence (independent recomputation + pixel checks):
  - PASS — 018: exhaustive scan — unique solution 23 in [0,105)
  - PASS — 018: 128, 233 also satisfy; spacing 105=3·5·7
  - PASS — 018: clock mod 3 hand tip at remainder 2 (amber)
  - PASS — 018: mod 3 hand angle = 90 − 360·2/3  -150.0 vs -150.0
  - PASS — 018: clock mod 5 hand tip at remainder 3 (amber)
  - PASS — 018: mod 5 hand angle = 90 − 360·3/5  -126.0 vs -126.0
  - PASS — 018: clock mod 7 hand tip at remainder 2 (amber)
  - PASS — 018: mod 7 hand angle = 90 − 360·2/7  -12.9 vs -12.9
  - PASS — 018: number-line markers at 23, 128, 233  bad=[]
- Alt text (verbatim from brief): "Three clocks for remainders modulo 3, 5 and 7, set to 2, 3 and 2. They align at 23, and again every 105 numbers: 128, 233, …"

## THM-VIS-019 — Euler's Totient Theorem

- File: `theorems/vis-totient-orbit.png`
- SHA-256: `1a2f6f3c1ea913708c54bc01ae7c58298ed7e24fd025be5dbbb438f749a058a3`
- Computed values: units = [1, 3, 7, 9]; orbit = [3, 9, 7, 1]
- Work-dominant (visual doctrine): yes — the mathematical construction/plot fills the frame; panels carry only brief-required captions, credits and honesty labels.
- Checklist verdicts (brief Verify items):
  - PASS — highlighted set = {a : gcd(a,10)=1} = {1,3,7,9}
  - PASS — orbit 3,9,7,1 correct (×3 mod 10)
  - PASS — 3⁴=81 ≡ 1 (mod 10)
- Verifier evidence (independent recomputation + pixel checks):
  - PASS — 019: units = {1,3,7,9}; φ(10)=4
  - PASS — 019: orbit 3,9,7,1; 3⁴=81≡1 mod 10
  - PASS — 019: units cyan-highlighted, non-units dimmed (centre probe)  bad=[]
- Alt text (verbatim from brief): "On a 10-clock only 1, 3, 7 and 9 share no factor with 10, so φ(10) = 4. Multiplying by 3 cycles through them and 3⁴ = 81 lands back on 1."

## THM-VIS-021 — Cauchy–Schwarz Inequality

- File: `theorems/vis-cauchy-schwarz.png`
- SHA-256: `05c57fa8fdf753f8bde939a62e1c6fc6e0be5986a481c6318fd8f780c975c1b3`
- Computed values: dot = 11; foot = [2.58824, 0.647059]; cos = 0.73994; theta_deg = 42.2737
- Work-dominant (visual doctrine): yes — the mathematical construction/plot fills the frame; panels carry only brief-required captions, credits and honesty labels.
- Checklist verdicts (brief Verify items):
  - PASS — arrow endpoints at computed coordinates u=(4,1), v=(2,3)
  - PASS — projection foot (44/17, 11/17) perpendicular: (v−foot)·u = 0 exactly
  - PASS — cos θ = 11/√221 < 1 in main panel; = 1 in equality panel
  - PASS — label 'two-dimensional picture of the general statement' present
- Verifier evidence (independent recomputation + pixel checks):
  - PASS — 021: dot=11, foot=(44/17,11/17), (v−foot)·u=0
  - PASS — 021: cos θ = 11/√221 < 1; equality cos=1 when parallel
  - PASS — 021: projection foot marker (green) at computed foot
  - PASS — 021: u tip cyan, v tip amber at computed endpoints
  - PASS — 021: projection perpendicular in pixels (|cos| < 0.02)  cos=-0.0000
- Alt text (verbatim from brief): "Two arrows: the overlap of v along u is ‖u‖‖v‖cos θ, never more than ‖u‖‖v‖, and equal only when the arrows are parallel. Two-dimensional picture of the general statement."

## THM-VIS-024 — Completeness of the Real Numbers

- File: `theorems/vis-completeness-gap.png`
- SHA-256: `2f160a3565f71b4ca80c1d05727ae6688ae545aacceff1cf1e0d0e49f664baa6`
- Computed values: lo = 777472127993/549755813888; hi = 388736063997/274877906944; n_rats = 41
- Work-dominant (visual doctrine): yes — the mathematical construction/plot fills the frame; panels carry only brief-required captions, credits and honesty labels.
- Checklist verdicts (brief Verify items):
  - PASS — lo²<2<hi² exactly (Fraction bisection, 40 steps)
  - PASS — hi−lo = 2/2⁴⁰ exactly
  - PASS — no rational marker at the √2 position in the ℚ panel (all r²≠2)
- Verifier evidence (independent recomputation + pixel checks):
  - PASS — 024: 40-step bisection lo²<2<hi², hi−lo=2/2⁴⁰
  - PASS — 024: ℚ panel — rational markers present, none at √2 pixel  bad=[]
  - PASS — 024: ℚ panel red × at √2 position
  - PASS — 024: ℝ panel green sup point at √2
  - PASS — 024: independent rational sample — all r²≠2, dense both sides
- Alt text (verbatim from brief): "Rationals crowd both sides of √2 but none sits there, so {x : x² < 2} has no least upper bound among rationals. In the reals the gap is filled: the least upper bound is √2 itself."

## THM-VIS-026 — Bolzano–Weierstrass Theorem

- File: `theorems/vis-bolzano-weierstrass.png`
- SHA-256: `7b2d8b24f0ee65484acadf3944f5b2188796a6f1401f3244117380c9d60ecba4`
- Computed values: widths = [4, 2, 1, 1/2, 1/4, 1/8]
- Work-dominant (visual doctrine): yes — the mathematical construction/plot fills the frame; panels carry only brief-required captions, credits and honesty labels.
- Checklist verdicts (brief Verify items):
  - PASS — even points satisfy |x₂ₖ−1|=1/(2k+1) (k=0,1,2,10 exact; pixel spot-check)
  - PASS — all points within [−2,2]
  - PASS — inset widths halve: (b−a)/2ᵏ
- Verifier evidence (independent recomputation + pixel checks):
  - PASS — 026: |x₂ₖ−1|=1/(2k+1) for k=0,1,2,10 exact
  - PASS — 026: all xₙ in [−2,2] for n=0..99
  - PASS — 026: sampled even (cyan) / odd (amber) markers at exact positions  bad=[]
  - PASS — 026: pixel spot-check x₂₀ = 1+1/21
  - PASS — 026: inset widths halve exactly ((b−a)/2ᵏ, b−a=4)
- Alt text (verbatim from brief): "The sequence (−1)ⁿ + 1/(n+1) never settles, but its even terms close in on 1 and its odd terms on −1: every bounded sequence has a convergent subsequence."

## THM-VIS-030 — Squeeze Theorem

- File: `theorems/vis-squeeze-corridor.png`
- SHA-256: `ae5bedbed460a232482d7fca5b4439be62ffca61c99b4936b8904150ed7bfb06`
- Computed values: n_eps = 7
- Work-dominant (visual doctrine): yes — the mathematical construction/plot fills the frame; panels carry only brief-required captions, credits and honesty labels.
- Checklist verdicts (brief Verify items):
  - PASS — gₙ ≤ fₙ ≤ hₙ at every plotted n (exact Fractions)
  - PASS — |fₙ−1| = (n−1)/(n(n+2)) ≤ 1/n exact at every n
  - PASS — curves converge to y=1; ε=1/10 band entry computed
- Verifier evidence (independent recomputation + pixel checks):
  - PASS — 030: gₙ≤fₙ≤hₙ all n=1..60 (exact)
  - PASS — 030: |fₙ−1|=(n−1)/(n(n+2))≤1/n all n (exact)
  - PASS — 030: f curve tracks exact values in pixels (sampled)  bad=[]
  - PASS — 030: f pixel inside corridor (between h and g pixels)  bad=[]
- Alt text (verbatim from brief): "fₙ = (n²+n+1)/(n²+2n) is trapped between 1−1/n and 1+1/n. Both escorts approach 1, so fₙ is forced to 1 as well."

## THM-VIS-036 — Euler product for ζ

- File: `theorems/vis-euler-product.png`
- SHA-256: `912bd58fdded9ef01c43b6b9df571bd8cca8249fa9813a6f471c9d242cb20671`
- Computed values: P100 = 1.64195; P1000 = 1.64473; target = 1.64493
- Work-dominant (visual doctrine): yes — the mathematical construction/plot fills the frame; panels carry only brief-required captions, credits and honesty labels.
- Checklist verdicts (brief Verify items):
  - PASS — P₁₀₀₀ < π²/6 and within 0.01 (exact Fraction product)
  - PASS — P increasing at every prime step
  - PASS — mechanism: each 7-smooth n ≤ 60 arises from exactly one exponent tuple
- Verifier evidence (independent recomputation + pixel checks):
  - PASS — 036: P₁₀₀₀ < π²/6 within 0.01 (odd-sieve recompute)  P1000=1.644725 gap=0.00021
  - PASS — 036: mechanism — each 7-smooth n≤60 exactly once
  - PASS — 036: P100 marker at recomputed height
  - PASS — 036: P1000 marker at recomputed height
  - PASS — 036: product curve tracks recomputed values (sampled)  bad=[]
- Alt text (verbatim from brief): "Multiplying (1−p⁻²)⁻¹ over the primes climbs toward π²/6 ≈ 1.644934. Expanded, each factor is a geometric series and unique factorisation makes every 1/n² appear exactly once."

## THM-VIS-037 — Basel problem ζ(2)=π²/6

- File: `theorems/vis-basel-pi2-6.png`
- SHA-256: `3ec4b8ebfcafcc5b074507284e0a48850ce7e6caad7f096cc42e630d113f6ad9`
- Computed values: S50 = 1.62513; S100 = 1.63498
- Work-dominant (visual doctrine): yes — the mathematical construction/plot fills the frame; panels carry only brief-required captions, credits and honesty labels.
- Checklist verdicts (brief Verify items):
  - PASS — S_N < π²/6 at every plotted N
  - PASS — gap < 1/N recomputed at every N
  - PASS — S₁₀₀ > 8/5 exact (Fraction)
- Verifier evidence (independent recomputation + pixel checks):
  - PASS — 037: S_N<π²/6 and gap<1/N for all N≤50
  - PASS — 037: S₁₀₀>8/5 exact  S100=1.634984
  - PASS — 037: staircase tracks exact S_N in pixels (sampled)  bad=[]
  - PASS — 037: π²/6 inside tail band at sampled N
- Alt text (verbatim from brief): "Partial sums of 1/n² climb toward π²/6 ≈ 1.644934, always below it, with the remaining gap under 1/N. Euler found the exact value in 1735."

## THM-VIS-038 — Divergence of Σ1/p

- File: `theorems/vis-sum-prime-reciprocals.png`
- SHA-256: `9d01a6949325fd9e8be6cbada3acf42abaeb29071c6ec3e3e2cf9db1892d7dba`
- Computed values: S1e4 = 2.48306; S1e5 = 2.70527; T1e5 = 0.452247
- Work-dominant (visual doctrine): yes — the mathematical construction/plot fills the frame; panels carry only brief-required captions, credits and honesty labels.
- Checklist verdicts (brief Verify items):
  - PASS — S(10⁴)>2 exact
  - PASS — S(10⁵)>S(10⁴)+1/10 exact
  - PASS — T(10⁵)<3/5 exact
  - PASS — both curves monotone (strictly increasing at each prime)
- Verifier evidence (independent recomputation + pixel checks):
  - PASS — 038: S(10⁴)>2 exact (odd-sieve + tree sum)  S=2.4831
  - PASS — 038: S(10⁵)>S(10⁴)+1/10 exact
  - PASS — 038: T(10⁵)<3/5 exact; T≈0.4522  T=0.4522
  - PASS — 038: S1e4 marker at recomputed height (log-x transform)
  - PASS — 038: S1e5 marker at recomputed height (log-x transform)
  - PASS — 038: S curve tracks recomputed values (sampled, log-x)  bad=[]
- Alt text (verbatim from brief): "Summing 1/p over primes passes 2 by 10,000 and keeps growing; summing 1/p² flattens below 0.6. The prime reciprocals diverge — Euler's 1737 strengthening of Euclid."

## THM-VIS-039 — Chebyshev bounds

- File: `theorems/vis-chebyshev-bounds.png`
- SHA-256: `bf48dcbe5ca529121e40508ad399314c17566b8c31bbbe1674ae26cf89ded491`
- Computed values: theta_ratio = 0.956245; theta1000 = 956.245; psi1000 = 996.681
- Work-dominant (visual doctrine): yes — the mathematical construction/plot fills the frame; panels carry only brief-required captions, credits and honesty labels.
- Checklist verdicts (brief Verify items):
  - PASS — θ(x)≤x·log4 at all plotted x
  - PASS — ψ(x)≥x·log2−log(x+1) at all plotted x
  - PASS — θ(1000)/1000 ∈ (0.9, 1.01)
  - PASS — primorial(n)≤4ⁿ spot-checked (exact n≤60, log-form to 2000)
  - PASS — honesty panel wording matches prep (log2/log4 vs 0.92129/1.1056)
- Verifier evidence (independent recomputation + pixel checks):
  - PASS — 039: θ(x)≤x·log4 all x≤1000 (independent θ)
  - PASS — 039: ψ(x)≥x·log2−log(x+1) all x≤1000 (independent ψ)
  - PASS — 039: θ(1000)/1000 ∈ (0.9,1.01)  0.9562
  - PASS — 039: primorial(n)≤4ⁿ (exact n≤60; log-form to 2000)
  - PASS — 039: constants log2≈0.693, log4≈1.386 as panel states
  - PASS — 039: θ(1000) marker at recomputed height
  - PASS — 039: θ staircase tracks recomputed values (sampled)  bad=[]
- Alt text (verbatim from brief): "Chebyshev's θ(x) and ψ(x) staircases stay trapped between elementary bound lines, proving the primes have exact order x. The constants shown are log 2 and log 4 — weaker than Chebyshev's original 0.92129 and 1.1056, and the panel says so."

## THM-VIS-040 — Bertrand's postulate

- File: `theorems/vis-bertrand-band.png`
- SHA-256: `324e7bc397592585a533d6d0b5fe776cce65f2780c57bf6a7d93f82eab58540a`
- Computed values: n_checked = 10000
- Work-dominant (visual doctrine): yes — the mathematical construction/plot fills the frame; panels carry only brief-required captions, credits and honesty labels.
- Checklist verdicts (brief Verify items):
  - PASS — every plotted point satisfies n<p≤2n (recomputed to 10,000)
  - PASS — band edges are the exact lines p=n and p=2n
- Verifier evidence (independent recomputation + pixel checks):
  - PASS — 040: n<p≤2n for all n≤10,000 (odd-sieve recompute)
  - PASS — 040: recorded points == recomputed least primes  bad=[]
  - PASS — 040: sampled points present in pixels  bad=[]
  - PASS — 040: band containment — all 100 point pixels between p=n and p=2n lines  bad=[]
- Alt text (verbatim from brief): "For each n up to 100, the next prime after n is plotted — every point lands between the lines p=n and p=2n. Bertrand conjectured it in 1845; Chebyshev proved it in 1852."

## THM-VIS-042 — Dirichlet's theorem

- File: `theorems/vis-dirichlet-lanes.png`
- SHA-256: `b395f94a12b2b3f704e18d1a27fe3820528201ced590f4e3d3159042d6626b83`
- Computed values: counts_1e5 = 1=2387; 2=2412; 3=2402; 4=2390; counts_500 = 1=22; 2=25; 3=24; 4=23
- Work-dominant (visual doctrine): yes — the mathematical construction/plot fills the frame; panels carry only brief-required captions, credits and honesty labels.
- Checklist verdicts (brief Verify items):
  - PASS — every marked prime in its correct lane (p mod 5 recomputed)
  - PASS — counts at 10⁵ each ≥5 and increasing with N (10³<10⁴<10⁵)
  - PASS — control lane ≡2 (mod 4) contains only 2
- Verifier evidence (independent recomputation + pixel checks):
  - PASS — 042: lane counts at 10⁵ each ≥5 and increasing 10³<10⁴<10⁵  {1: 2387, 2: 2412, 3: 2402, 4: 2390}
  - PASS — 042: control lane ≡2 (mod 4) contains only 2
  - PASS — 042: every recorded lane mark is a prime in its correct lane  bad=[]
  - PASS — 042: sampled lane marks present in lane colours in pixels  bad=[]
  - PASS — 042: lane membership — recorded y matches lane row for every mark
  - PASS — 042: control-lane marker at p=2 (red)
- Alt text (verbatim from brief): "Primes sorted into the four lanes modulo 5 — every lane keeps filling, roughly equally. The non-coprime lane 2 mod 4 holds only the prime 2: coprimality is essential. Dirichlet proved it in 1837."

## Notes

- THM-VIS-008 clock uses the true 7-position clock (360/7° spacing, residue 0 shown dimmed and never hit); the brief's parenthetical "60° spacing" would misplace residues on a 7-clock, so exact mod-7 positions were used and the arrows/permutation verified.
- THM-VIS-002 adds a zoom inset (1.4132–1.4172) so the closest convergents' miss of √2 is pixel-visible, as the brief's "none touching" requires at pixel precision.
- THM-VIS-038 exact checkpoint sums use pairwise tree summation of Fractions (identical exact values, tractable denominators); the plotted curve is float and cross-checked against the exact checkpoints to <1e-9.
- No P1 files, model, or prototype files were edited. Verify data: `theorems/verify-data-p2.json` (separate from P1's `verify-data.json`).
