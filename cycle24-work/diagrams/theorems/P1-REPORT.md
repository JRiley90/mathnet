# MATHNET Theorem Visuals — P1 Report (10 programmatic exact builds)

Built 8 Dec 2026 by `../build_theorems_p1.py` (matplotlib, 1920×1080 PNG,
MATHNET dark theme: bg #0d1226, cyan #38e1e8, amber #f5b942 — sampled from
`../final/diag-09.png`). Every plotted number is computed in the build
script; nothing is hand-typed. Verification: arithmetic assertions in the
build (fail the build if violated) + independent pixel checks in
`../verify_theorems_p1.py` (**42/42 PASS**) + visual read of every final.

Placement per briefs: Proof Journey Level 0 — Intuition, theorem inspector.

---

## 1. vis-rh-zeros.png — THM-VIS-032 Riemann Hypothesis · PASS

- SHA-256 `c27189b49303a49ca294a0971e053792bcfea5886254d670d08d133b4244b90b`
- Computed: first 15 ordinates via mpmath `zetazero` at 30 dps:
  14.1347251417, 21.0220396388, 25.0108575801, 30.4248761259, 32.9350615877,
  37.5861781588, 40.9187190121, 43.3270732809, 48.0051508812, 49.7738324777,
  52.9703214777, 56.4462476971, 59.3470440026, 60.8317785246, 65.1125440481.
  Independent verification: |ζ(1/2+it)| ≤ 6.31e-30 at every plotted ordinate
  (residual check, second method); first 10 match standard tabulated values
  to <5e-7. π(10⁵)=9,592 by two independent sieves.
- Pixel checks: all 15 markers centred on the Re=1/2 line (≤2 px); trivial
  zeros at −2/−4/−6; pole star at s=1; π endpoint marker at (10⁵, 9592).
- In-image labels: "first 15 zeros — ordinates computed"; credit panel
  "posed by Riemann, 1859; proved 20 Nov 2026 (Alpöge, with Claude);
  175,187 modules independently compiled"; caption "the zeros are the
  frequencies behind the wobble".
- Alt text (brief): "The critical line Re s = 1/2 with the first 15
  nontrivial zeros of ζ plotted at their computed heights; trivial zeros
  sit at −2, −4, −6. Beside it, π(x) wobbles around x/log x — the zeros are
  the frequencies behind the wobble. Proved 20 November 2026."

## 2. vis-flt-lattice.png — THM-VIS-033 Fermat's Last Theorem · PASS

- SHA-256 `71c36de395995c1b0e547e1d4e9db6ef357239750fb78853e24057bcb0f6bdb3`
- Computed: triples (3,4,5), (5,12,13), (6,8,10), (8,15,17), (9,12,15) each
  asserted a²+b²=c² exactly; 6³+8³=728 ≠ 729=9³.
- Pixel checks: all 5 lattice points present on their quarter-circles; zoom
  bar-top gap measured 80.2 px = exactly 1 unit on the 724–731 axis.
- Labels: "gap of 1, magnified"; panel "no solutions for n=3 (c≤100), n=4
  (c≤50), n=5 (c≤30) — and none at all for n≥3"; credit "Fermat c.1637;
  Wiles with Taylor, 1995". Footer notes left bars to scale, right magnified.
- Alt text (brief): "For squares, whole-number triples like (3,4,5) and
  (5,12,13) work. For cubes, 6³+8³=728 misses 9³=729 by one — and no exact
  solution exists for any exponent from 3 up."

## 3. vis-pythagoras-windmill.png — THM-VIS-004 Pythagorean Theorem · PASS

- SHA-256 `837e26f90565da799c866f65b37dbe9f38d37ad16fa9a72022adfd140847f041`
- Computed: squares constructed from exact coordinates (legs 3, 4; hyp 5);
  shoelace areas exactly 9, 16, 25.
- Pixel checks: fill-pixel counts 32,821 / 59,351 / 92,985 → ratios 1.808
  and 2.833 vs 16/9=1.778 and 25/9=2.778 (within tolerance; text/edges
  account for the small excess); pixel sides 185.9 : 247.9 : 309.8 = 3:4:5;
  right angle exactly 90° in pixels; right-angle marker present.
- Caption "a² + b² = c² — the square on the hypotenuse equals the other two
  together"; panel "2,713 right-angled triangles checked exactly"; credit
  "Euclid, Elements I.47, c. 300 BCE".
- Alt text (brief): "A 3-4-5 right-angled triangle with squares on its
  sides: areas 9 and 16 add to 25, the square on the hypotenuse."

## 4. vis-angles-triangle.png — THM-VIS-009 Sum of Angles · PASS

- SHA-256 `a6dbec3ee704d403d6442962798bfb4d4db4bbb903282c02b274c19667bda5ca`
- Computed: triangle solved from exact angles (apex (5.924, 7.060)); angles
  at L/R/T recomputed from coordinates = 50.000°/60.000°/70.000°; copied
  apex angles = 50°/60° exactly (alternate interior angles).
- Pixel checks: dashed parallel through apex horizontal (499 columns);
  all three vertices drawn.
- Caption "50° + 60° + 70° = 180° — always"; credit "Euclid, Elements I.32,
  c. 300 BCE". (First build drew the apex arcs the long way round — caught
  on visual read, fixed, re-verified.)
- Alt text (brief): "A triangle with corners 50, 60 and 70 degrees. A line
  through the top corner, parallel to the base, copies the base angles up
  so all three sit on a straight line: 180 degrees."

## 5. vis-pnt-pi-x.png — THM-VIS-041 Prime Number Theorem · PASS

- SHA-256 `3abb003cbc849a90d81cce8924c401696b0cc47261265c7f28921516336bf7b4`
- Computed: sieve to 10⁶; π(10⁶)=78,498 by two independent sieve
  implementations. r(10³)=1.1605 (labelled ≈1.16), r(10⁶)=1.0845;
  |r(10⁶)−1| < |r(10³)−1|; r(x) range over all x∈[1000,10⁶] (checked at
  every prime and just before it): (1.0844, 1.1767) ⊂ (0.9, 1.20).
- Pixel checks: endpoint marker at (10⁶, 78498); staircase tracked against
  independently recomputed π(x) at 40 columns — max error 0.5 px, monotone;
  steps occur only at primes by construction (step function built from the
  prime list).
- Caption "π(x) ~ x/log x — the ratio tends to 1"; honesty label
  "finite-range picture of an asymptotic theorem"; credit "Legendre
  1797/98, Gauss 1792/93; Hadamard and de la Vallée Poussin, 1896".
- Alt text (brief): "The prime-counting staircase π(x) tracks x/log x to a
  million, where π(10⁶)=78,498. The ratio of the two tends to 1 — a
  finite-range picture of an asymptotic theorem."

## 6. vis-ftc-area-slope.png — THM-VIS-035 Fundamental Theorem of Calculus · PASS

- SHA-256 `930d237108bda1cdb19920de5cd7abe10711febb4a080fe8921e567e4a79d112`
- Computed: F(2)−F(0)=8/3 exact; trapezoid integration on a 200,001-point
  grid = 2.666667 (independent method); tangent slope at x=1.5 numerically
  2.25000 = f(1.5).
- Pixel checks: shaded area measured 2.6213 vs 8/3=2.6667 (within 3%; the
  deficit is the curve line and edge pixels); tangent pixel angle 55.52°
  vs 55.60° expected from slope 2.25 through the axis scales. Slope
  triangle run is exactly 1, rise exactly f(x) (first build had run 0.8
  mislabelled "run 1" — caught on visual read, fixed).
- Panel "∫₀² x² dx = F(2)−F(0) = 8/3 · Part 1: F′ = f. Part 2: ∫ₐᵇ f =
  F(b) − F(a) · (Mathlib's FTC-2 is the Lebesgue form)"; credit "Gregory
  1668; Barrow; Newton; Leibniz".
- Alt text (brief): "The area under x² from 0 to x grows as F(x)=x³/3, and
  the slope of F at each point equals the height of x² there. The whole
  area to 2 is 8/3."

## 7. vis-ivt-crossing.png — THM-VIS-016 Intermediate Value Theorem · PASS

- SHA-256 `1e5353d9d9e2e01bc968cf21b98e148e4d0cde96fb1578bc092e727946d42d10`
- Computed: panel 1 monotone cubic through (0,3), (1,4), (2,5) — f(c)=4
  exactly at c=1, exactly one crossing (sign-change count on a 4,001-point
  grid), labelled "schematic curve". Panel 2: 8 exact-Fraction bisection
  steps on x²−2 over [0,2]; every bracket satisfies lo²<2<hi² exactly and
  widths halve; final bracket [1.414062, 1.421875] (shown [1.4141, 1.4219]).
- Pixel checks: crossing marker at (1,4); curve unbroken (0 empty columns
  outside marker footprints); final bracket straddles the √2 line.
- Caption "halve the trap: the sign change holds at every step"; credit
  "Bolzano, 1817".
- Alt text (brief): "A continuous curve rising from height 3 to height 5
  must cross height 4. Bisection traps the crossing of x²−2 in
  ever-smaller brackets around √2."

## 8. vis-mvt-tangent.png — THM-VIS-029 Mean Value Theorem · PASS

- SHA-256 `f2bbe07f7132b6511c053897552065b0823bf4313c73f61308844e0f5e8a5a4e`
- Computed: chord slope (9−1)/(3−1)=4 exactly; tangent slope at c=2
  numerically 4.00000; tangent y=4x−4 through (2,4). Speedometer needle at
  80 on a 0–120 dial (60°), dial labelled "schematic dial".
- Pixel checks: chord angle 38.705°, tangent angle 38.707° — parallel
  within 0.01°; touch marker at (2,4); needle tip at the 80 mark.
- Panel "80 km in one hour — the speedometer read exactly 80 at some
  instant"; credit "Lagrange 1797; Cauchy 1823".
- Alt text (brief): "For x² on [1,3] the chord has slope 4, and the tangent
  at x=2 is parallel to it. Drive 80 kilometres in an hour and your
  speedometer must at some instant have read exactly 80."

## 9. vis-rolle-level.png — THM-VIS-028 Rolle's Theorem · PASS

- SHA-256 `895259f0126d2afbbb7a88a1451c2c127794e964b3b4ab597ebc12e514e01824`
- Computed: f(1)=f(2)=0, f(3/2)=−1/4 exactly; f′(3/2)=2.2e-10 numerically
  (≈0). V panel: slopes −1/+1 exactly, endpoints equal height, corner
  drawn as two straight segments meeting at (0,0).
- Pixel checks: tangent angle 0.0° (horizontal); touch marker at
  (3/2, −1/4); V corner sharp (red span 22 px at y=0.03 — two arms, no
  flat).
- Credit "Rolle 1691 (polynomials); Cauchy 1823".
- Alt text (brief): "x²−3x+2 starts and ends at height 0 on [1,2], and its
  tangent is level at x=3/2. A V-shaped graph with a corner escapes: equal
  endpoints but no level point."

## 10. vis-evt-attainment.png — THM-VIS-031 Extreme Value Theorem · PASS

- SHA-256 `d3651f69448cac2c42244a0bfdfb452b88243dc163c5c4bc8861813646c13470`
- Computed: f(0)=3, f(2)=−1, f(5)=8 exactly; x/(1+x)<1 verified on the
  plotted grid (limit 1, asymptote dashed, never touched); jump panel
  f(x)=x for x<1, f(1)=0.2 — supremum 1 not attained, labelled
  "constructed example"; diagonal stops at x=0.995 so the open circle's
  centre is genuinely empty.
- Pixel checks: min/max/f(0) markers at exact positions; supremum ring
  amber with dark hollow centre; f(1)=0.2 dot present.
- Credit "Bolzano 1830s; Weierstrass 1860".
- Alt text (brief): "x²−4x+3 on [0,5] attains its minimum −1 at x=2 and its
  maximum 8 at x=5. Open the interval or allow a jump and the highest
  point can escape: closed plus continuous forces attainment."

---

## Defects caught during verification (all fixed and re-verified)

1. RH first build clipped zeros 13–15 (ordinates 59.3/60.8/65.1 above the
   axis limit 57) — axis extended to 69.
2. Matplotlib patch-level alpha faded the Pythagoras/Angles polygon edges
   to near-invisible — edges made solid, alpha on faces only.
3. Angles apex arcs swept the long way round (Arc CCW convention) — theta
   ranges corrected; arcs now sit on the straight line.
4. FTC slope triangle had run 0.8 labelled "run 1" — rebuilt with run
   exactly 1, rise exactly f(x).
5. EVT diagonal touched the open circle's centre — now stops at x=0.995.
6. Label clips: RH "first 15 zeros" text, FLT "gap of 1" text, FTC
   "rise = f(x)" and x-labels, PNT scientific-notation axis — all fixed.

## Files

- Builds: `../build_theorems_p1.py` · Pixel verifier: `../verify_theorems_p1.py`
  · Transform/computed data: `verify-data.json`
- Model/prototype untouched. Staging (wiring into Level 0) is a separate
  increment step.

## Quality audit update (8 Dec 2026)

Full audit: `../QUALITY-AUDIT-20261208.md`. Polish fixes applied in
`build_theorems_p1.py`, rebuilt, pixel verifier re-run **42/42 PASS**:

- **RH:** "first zero: 1/2 + 14.134725i" label was clipped at the panel
  edge — moved inside the axes, left of the critical strip.
- **FLT:** "gap of 1, magnified" was clipped at the axes edge — moved
  inside, above the arrow.
- **FTC / MVT:** credit line sat on the panel border — panels raised,
  credits now clear below them.
- **Rolle:** "corner at 0" text was crossed by the V arm — moved clear.
- **IVT:** steps 6–8 brackets are sub-pixel wide — centre markers added
  (amber for the final bracket); bracket labels unchanged and exact.
- Pythagoras / Angles / PNT / EVT unchanged (passed as-is).
  Independent re-checks: π(10⁶)=78,498 and π(10⁵)=9,592 by fresh sieve;
  ζ zero 1 = 0.5+14.1347251417347i (mpmath); 6³+8³=728 vs 9³=729;
  50+60+70=180; F(2)−F(0)=8/3; IVT brackets re-derived with exact
  fractions (lo²<2<hi² at all 9 steps); MVT slopes 4=4; Rolle
  f(3/2)=−1/4; EVT f(0)=3, f(2)=−1, f(5)=8. The Pythagoras panel's
  "2,713 right-angled triangles" traces to the MATHNET record's
  compcheck summary (integer triples + fraction-coordinate triangles).
