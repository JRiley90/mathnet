# MATHNET App Visuals — P2 Report (38 programmatic exact builds)

Built 8 Dec 2026. Briefs: `app-visuals-briefs.md` §4.4 P2 list (theorems 001, 002, 003, 005, 008, 010, 012, 013, 014, 015, 017, 018, 019, 021, 024, 026, 030, 036, 037, 038, 039, 040, 042; breakthroughs BT-VIS-002, 005, 006, 009, 013, 014, 020, 021, 022, 023, 024, 025; sections SEC-VIS-02, 03, 09). THM-VIS-041 (PNT) was completed in P1 as `vis-pnt-pi-x.png`; THM-VIS-042 (Dirichlet) is built here.

Method (P1 pattern): matplotlib 1920×1080 PNG, MATHNET dark theme (bg #0d1226, cyan #38e1e8, amber #f5b942). Every plotted number is computed in the build scripts (sieves, exact Fractions, `math.comb`, exact geometry) — nothing hand-typed; build assertions fail the build if a brief Verify item is violated. Independent verification recomputes by different code paths (trial division, odd-only sieve, Fraction/tree-sum recompute, cell-by-cell readbacks) and pixel-measures the finals through recorded transforms.

**Verification totals: theorems 111/111 PASS · breakthroughs 89/89 PASS · sections 42/42 PASS — 242/242, all exit 0.** All 38 finals read visually; first-pass defects were rebuilt until clean (details in the per-set sections below). MATHNET model/prototype untouched; staging (wiring into Level 0 / cards / section heads) is a separate increment step.

## Professional bar and visual doctrine (Jake's steers, 8 Dec 2026)

- **Professional bar (~1:48am):** "everything needs to look and be professional, not AI slop" — applied at visual inspection: cluttered, garbled, overlapping or amateur-looking finals were rebuilt until clean and legible at 390px card width.
- **Banzai identity (~1:48am):** any Banzai depiction must be Jake's real reference identity composited in, never an AI-invented hyena. P2 theorem and breakthrough briefs include no Banzai (none depicted). The three section visuals composite `diagrams/banzai-cutout.png` (Jake's real identity, true alpha cutout, SHA-256 `3391cf23863c1da6f89eeb1ddd724e211bcfc545c4ea946926c42f73fcac7693`) small in the top-right margin (155×170px); target regions measured 100% background before compositing, and the section verifier was re-run afterwards (42/42 PASS).
- **Visual doctrine (~1:59am):** every image depicts THE WORK itself professionally — the theorem/proof/fact is the picture. Banzai appears only as a small watermark-style presenter in the margin, never scene-led, never the focus. Doctrine compliance is recorded per visual below (theorems: "Work-dominant: yes" per entry; breakthroughs and sections: work-dominant notes in their sections). No final lets decoration outweigh the work; side panels carry only brief-required captions, credits and honesty labels.

## Summary — all 38 finals

| Brief | File | SHA-256 | Verdict |
|---|---|---|---|
| THM-VIS-001 | `theorems/vis-primes-infinitude.png` | `8365f4c0680ed6d195feff040b2504b3e32a0a81046514f102c762aa1efdcdb8` | PASS |
| THM-VIS-002 | `theorems/vis-sqrt2-irrational.png` | `1df3f33318e64745d84e96fa1a44ed870887a9053d23791661c62e248a3ac746` | PASS |
| THM-VIS-003 | `theorems/vis-sum-staircase.png` | `deb6a4571f1c1c7f3e3d9a128eadafeba97d8a894cad7d96c72d0d1de1c2120f` | PASS |
| THM-VIS-005 | `theorems/vis-fta-factor-trees.png` | `5a641f6c5d264b4475931cee139dfa636e3fbf4ab3a35bb1c289a0aeb28872e9` | PASS |
| THM-VIS-008 | `theorems/vis-fermat-little-clock.png` | `332b4b53802aa2990b22aa1dccbe7600524408fdc05855c9063ce9f0fa814c8b` | PASS |
| THM-VIS-010 | `theorems/vis-geometric-series.png` | `d46081324daa684e16ef82757177b47bd235765607f920944ab837543724ca85` | PASS |
| THM-VIS-012 | `theorems/vis-binomial-pascal.png` | `6cf36decc489938a071c0daade12a92fe2bc4cb0129b3d59a15212ba4e73a170` | PASS |
| THM-VIS-013 | `theorems/vis-cantor-diagonal.png` | `04184b419063616645dbd3add162e5382ea2c98a71ecb1152dd67be15159dd73` | PASS |
| THM-VIS-014 | `theorems/vis-harmonic-divergence.png` | `8709f67bf96c12f7919b2d355960f067b9d26f70eeb122d4ec0718690e3b477e` | PASS |
| THM-VIS-015 | `theorems/vis-amgm-semicircle.png` | `c22c7b05ce119dc61bdeac4fa03ed3125bf4dc896041e98a7f1afb569be06763` | PASS |
| THM-VIS-017 | `theorems/vis-wilson-pairing.png` | `69f7eca16cce48cc9b72e07f248d7334265416ffbb1d2bfa2717c33688bf78b1` | PASS |
| THM-VIS-018 | `theorems/vis-crt-clocks.png` | `c27614d9520c23f3efaecf95fdd123246885c77f3f2f6354802d0a73c8f68591` | PASS |
| THM-VIS-019 | `theorems/vis-totient-orbit.png` | `1a2f6f3c1ea913708c54bc01ae7c58298ed7e24fd025be5dbbb438f749a058a3` | PASS |
| THM-VIS-021 | `theorems/vis-cauchy-schwarz.png` | `05c57fa8fdf753f8bde939a62e1c6fc6e0be5986a481c6318fd8f780c975c1b3` | PASS |
| THM-VIS-024 | `theorems/vis-completeness-gap.png` | `2f160a3565f71b4ca80c1d05727ae6688ae545aacceff1cf1e0d0e49f664baa6` | PASS |
| THM-VIS-026 | `theorems/vis-bolzano-weierstrass.png` | `7b2d8b24f0ee65484acadf3944f5b2188796a6f1401f3244117380c9d60ecba4` | PASS |
| THM-VIS-030 | `theorems/vis-squeeze-corridor.png` | `ae5bedbed460a232482d7fca5b4439be62ffca61c99b4936b8904150ed7bfb06` | PASS |
| THM-VIS-036 | `theorems/vis-euler-product.png` | `912bd58fdded9ef01c43b6b9df571bd8cca8249fa9813a6f471c9d242cb20671` | PASS |
| THM-VIS-037 | `theorems/vis-basel-pi2-6.png` | `3ec4b8ebfcafcc5b074507284e0a48850ce7e6caad7f096cc42e630d113f6ad9` | PASS |
| THM-VIS-038 | `theorems/vis-sum-prime-reciprocals.png` | `9d01a6949325fd9e8be6cbada3acf42abaeb29071c6ec3e3e2cf9db1892d7dba` | PASS |
| THM-VIS-039 | `theorems/vis-chebyshev-bounds.png` | `bf48dcbe5ca529121e40508ad399314c17566b8c31bbbe1674ae26cf89ded491` | PASS |
| THM-VIS-040 | `theorems/vis-bertrand-band.png` | `324e7bc397592585a533d6d0b5fe776cce65f2780c57bf6a7d93f82eab58540a` | PASS |
| THM-VIS-042 | `theorems/vis-dirichlet-lanes.png` | `b395f94a12b2b3f704e18d1a27fe3820528201ced590f4e3d3159042d6626b83` | PASS |
| BT-VIS-002 | `bt-vis-002.png` | `c2d5b2bc0eab1eb6fae22f37f066f8ed331fe632d7a7c4d653beb77c0956ef03` | PASS |
| BT-VIS-005 | `bt-vis-005.png` | `b16c74d74bdcfe6be71ddd5822d5d2d4cfa65f58158de6711820197df8478050` | PASS |
| BT-VIS-006 | `bt-vis-006.png` | `b575343c6b55ee3d70cfc437eccb25975b225c709a078afa52f02eb6c2ad3ba1` | PASS |
| BT-VIS-009 | `bt-vis-009.png` | `f01e23cb05657a5cce3744fbdb52d3ccbd20f063f12dc824b09ecea63babe8f0` | PASS |
| BT-VIS-013 | `bt-vis-013.png` | `894d33a35709d43fc806cfaf43372c053bebeacdfc3869d94ab0f5d3a73c296f` | PASS |
| BT-VIS-014 | `bt-vis-014.png` | `e3e607167eb10d16ed2356aab3f2197ea848f08d95093d9c665f1c5224426284` | PASS |
| BT-VIS-020 | `bt-vis-020.png` | `01cb87610979d82488dc3c83a2fe97c52f8b59e95c478b51f0e6a975bd2015f7` | PASS |
| BT-VIS-021 | `bt-vis-021.png` | `9f298033ce305fe38deff880266b7cad74a233ed3866be0173074f611d5eacb9` | PASS |
| BT-VIS-022 | `bt-vis-022.png` | `bc9d7d3f02689417f33c0ba714dcde5a8d050d668c525bc4ef7a889f6179b4fe` | PASS |
| BT-VIS-023 | `bt-vis-023.png` | `fde9c7d58e45317ee6f6f89b6d55a2d23c4808a27bf996c26e15ea0e627adf33` | PASS |
| BT-VIS-024 | `bt-vis-024.png` | `4a8281ee990cbec68edc3c9664de3c5e321cefadba26a4e136f4447b7924464a` | PASS |
| BT-VIS-025 | `bt-vis-025.png` | `356566f533cdcbc8f915bc46dda2551d108aa9923a4cd44ee34619d760d5d7e8` | PASS |
| SEC-VIS-02 | `sec-vis-02.png` | `884e8982f0c9ca2a56cff6712272d3f97064e96eea04de95f1f3c1bcb43a8747` | PASS |
| SEC-VIS-03 | `sec-vis-03.png` | `6a0bf2f2bdfdb4b88f976a2e59188eb78ca1bb555db43479015460cf7750f158` | PASS |
| SEC-VIS-09 | `sec-vis-09.png` | `a9f78389d0c89f09907ac00b0eec0607df50af600805bcbbe10efa71ffa7b9c2` | PASS |

Outputs: theorem visuals in `diagrams/theorems/vis-<slug>.png`; breakthrough/section visuals in `app-visuals/bt-vis-NNN.png` / `sec-vis-NNN.png`. Build scripts: `diagrams/build_theorems_p2.py`, `app-visuals/build_bt_p2.py`, `app-visuals/build_sec_p2.py`; verifiers alongside them; verify data: `diagrams/theorems/verify-data-p2.json`, `app-visuals/verify-data-bt-p2.json`, `app-visuals/verify-data-sec-p2.json`.

---

# Part 1 — Theorem visuals (23)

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


---

# Part 2 — Breakthrough visuals (12)

# MATHNET Visuals P2 — Breakthroughs (12 builds)

Build: `build_bt_p2.py` · Verify: `verify_bt_p2.py` (89/89 PASS, exit 0) ·
Data: `verify-data-bt-p2.json`. All PNGs 1920×1080, house style (BG #0d1226,
PANEL #161d38, EDGE #3d4a7a, TEXT #e8ecf8, MUTED #9aa7c7, CYAN #38e1e8,
AMBER #f5b942, GREEN #7ee08a, RED #f27059, GRID #232c4d; 19.2×10.8 @ dpi 100).
Panel numbers byte-exact per `app-visuals-briefs.md`. No logos anywhere.
No Banzai depiction in this set.

**Professional bar applied (Jake, 8 Dec ~1:48am — "everything needs to look
and be professional, not AI slop"):** every final was read visually and
rebuilt where needed — stretched ellipse nodes/badges/dots replaced with
true circles, BT-009 rebuilt (arcs bowing through boxes, overlapping
panels), BT-021/BT-022 badge/ribbon overlaps with the score line fixed,
BT-013 legend moved off the "sudden jump" label, BT-006 scribble samples
replaced with clean digit tiles, BT-005 duplicate label removed and step
arrowheads made visible, panel text vertically centred. Finals are clean,
uncluttered, and legible at 390px card width (large titles, ≥12pt body at
full size, high-contrast panels).

## BT-VIS-002 — Backpropagation (1986)
- File: `bt-vis-002.png` · SHA-256 `c2d5b2bc0eab1eb6fae22f37f066f8ed331fe632d7a7c4d653beb77c0956ef03`
- Computed: backward lanes output→hidden→input (pixel direction + red arrowheads verified); hidden units drawn = 2, inputs labelled 64 (schematic ellipsis, no invented sizes).
- Checklist: "schematic network" label ✓; forward thin cyan / backward bold red ✓; weight-update "+" ticks on connections ✓; panels verbatim (1,425 sweeps; 100 of 104 triples; 1,500 sweeps) ✓; credit ✓.
- Alt text: "A network with error flowing backwards from output to hidden units, adjusting every connection. It learned mirror symmetry in 1,425 sweeps and family-tree relations from 100 of 104 triples."

## BT-VIS-005 — Word2Vec (2013)
- File: `bt-vis-005.png` · SHA-256 `b16c74d74bdcfe6be71ddd5822d5d2d4cfa65f58158de6711820197df8478050`
- Computed: man (2,2), woman (3,4.5), king (6.5,2), queen = king−man+woman = (7.5,4.5) asserted in-build; step (1,2.5) both sides; pixel diagonals share midpoint (0.00px error).
- Checklist: "schematic 2D view" ✓; equation ✓; caveat "the analogy was shown in the authors' companion work" ✓; panels verbatim (1.6 billion words; 65.6%, 1000-dimensional, 6B words) ✓.
- Alt text: "Words plotted as points in space: the step from man to woman equals the step from king to queen, so king − man + woman ≈ queen. Word2Vec learned such vectors from 1.6 billion words in under a day."

## BT-VIS-006 — Generative Adversarial Nets (2014)
- File: `bt-vis-006.png` · SHA-256 `b575343c6b55ee3d70cfc437eccb25975b225c709a078afa52f02eb6c2ad3ba1`
- Computed: verdict loop discriminator→(bottom rail)→generator + dashed branch to discriminator (pixel-verified amber loop, correct direction).
- Checklist: "schematic samples" label, generic digit tiles (no dataset images) ✓; equilibrium caption verbatim ✓; panels verbatim (225 ± 2; 2057 ± 26; more than 85,000 citations by November 2024) ✓.
- Alt text: "A generator makes samples; a discriminator judges real from fake; both improve against each other until the discriminator is reduced to guessing."

## BT-VIS-009 — BERT (2019)
- File: `bt-vis-009.png` · SHA-256 `f01e23cb05657a5cce3744fbdb52d3ccbd20f063f12dc824b09ecea63babe8f0`
- Computed: left sources x < mask x < right source x (pixel-verified bidirectional); fill "mat" below mask.
- Checklist: "illustration" label ✓; sentence "The cat sat on the [MASK] today" (right-context word added so both directions are genuine) ✓; panels verbatim (GLUE 80.5 (+7.7); MultiNLI 86.7%; SQuAD v1.1 F1 93.2 · v2.0 83.1; 1 in 10 US English searches (2019)) ✓; caveat "93.2 came from a seven-model ensemble" ✓.
- Alt text: "BERT reads a sentence in both directions to fill masked words. It reached GLUE 80.5 and helped Google Search better understand 1 in 10 US English searches."

## BT-VIS-013 — Grokking (2022)
- File: `bt-vis-013.png` · SHA-256 `894d33a35709d43fc806cfaf43372c053bebeacdfc3869d94ab0f5d3a73c296f`
- Computed: milestone points only — train (800, 99%) <1,000; val ≤5% at ≤100,000; val jump (1,000,000, 92%); log-x pixel order verified.
- Checklist: "schematic — milestones from the paper" ✓; caption "division modulo 97, 50% training data" ✓; no invented intermediate values (smooth schematic between dotted milestones, labelled) ✓.
- Alt text: "Training accuracy hits near-perfect before 1,000 steps while validation stays at chance — then, near a million steps, validation suddenly jumps. That delayed generalisation is grokking."

## BT-VIS-014 — InstructGPT (2022)
- File: `bt-vis-014.png` · SHA-256 `e3e607167eb10d16ed2356aab3f2197ea848f08d95093d9c665f1c5224426284`
- Computed: stage order/names asserted exact; stage centres left→right pixel-verified.
- Checklist: stages verbatim (supervised fine-tuning on human demonstrations → reward model from human rankings → PPO against the reward model) ✓; panels verbatim (1.3B preferred to 175B; 40 contractor labelers) ✓; caption "the direct precursor of ChatGPT (30 Nov 2022)" ✓; no logos ✓.
- Alt text: "InstructGPT: fine-tune on human demonstrations, train a reward model on human rankings, then optimise against it. Humans preferred the 1.3B aligned model to the 175B original."

## BT-VIS-020 — AlphaProof + AlphaGeometry 2 (IMO 2024)
- File: `bt-vis-020.png` · SHA-256 `01cb87610979d82488dc3c83a2fe97c52f8b59e95c478b51f0e6a975bd2015f7`
- Computed: 6 tiles, 4 solved / 2 unsolved (tile pixel colours verified per tile); 28 < 29 asserted.
- Checklist: "28 of 42 — gold threshold 29" ✓; "medal-equivalent score (not a contestant)" — no medal imagery claiming an award ✓; panels verbatim (19 seconds; 5 human contestants; Lean kernel) ✓.
- Alt text: "IMO 2024 scoreboard: four of six problems solved for 28 of 42, one point below gold. AlphaGeometry 2 took 19 seconds on the geometry problem; AlphaProof's solutions were Lean-kernel verified."

## BT-VIS-021 — Gemini Deep Think (IMO 2025)
- File: `bt-vis-021.png` · SHA-256 `9f298033ce305fe38deff880266b7cad74a233ed3866be0173074f611d5eacb9`
- Computed: 5 solved / 1 unsolved (Problem 6); 35 = 35 threshold asserted.
- Checklist: "35 of 42 — the gold threshold" + "35 equals the threshold exactly" ✓; badge "SOLUTIONS CERTIFIED" (solutions, not the system) ✓; panel "solutions officially graded and certified by IMO coordinators" ✓; no "won gold" wording ✓; no logo ✓.
- Alt text: "IMO 2025: five problems solved perfectly for 35 of 42, exactly the gold threshold, in natural language inside the time limit — the first AI solutions officially graded by IMO coordinators."

## BT-VIS-022 — OpenAI experimental model (IMO 2025)
- File: `bt-vis-022.png` · SHA-256 `bc9d7d3f02689417f33c0ba714dcde5a8d050d668c525bc4ef7a889f6179b4fe`
- Computed: 5 solved / 1 unsolved tiles (pixel-verified); ribbon red-pixel count 2,523 in ribbon rect.
- Checklist: prominent ribbon "LAB-REPORTED — not IMO-certified" ✓; "35 of 42 (reported)" never paired with won/gold-medal wording (the word "gold" does not appear in the image) ✓; panels verbatim (3 former IMO medalists; two 4.5-hour sessions, no tools or internet) ✓; no logo ✓.
- Alt text: "OpenAI reported 35 of 42 at IMO 2025, graded by three former medalists. Lab-reported, not IMO-certified — a second lab at gold level the same week."

## BT-VIS-023 — FLT formalised in Lean (2026)
- File: `bt-vis-023.png` · SHA-256 `fde9c7d58e45317ee6f6f89b6d55a2d23c4808a27bf996c26e15ea0e627adf33`
- Computed: log bars 13,000,000 / 29,500 / 60,475 — bar tops pixel-verified against log transform.
- Checklist: "13 million lines · 29,500 theorems" ✓; "60,475 modules rebuilt from scratch in 5h32m" ✓; kernel motif statement→comparator→independent kernel ✓; caption "Wiles & Taylor's proof (1995), formalised 2026 — related milestone, not a proof" ✓; no claim AI proved FLT originally ✓.
- Alt text: "The Lean formalisation of Fermat's Last Theorem: 13 million lines, 29,500 theorems, rebuilt from scratch in 5 hours 32 minutes and checked with an independent kernel."

## BT-VIS-024 — Poincaré formalised twice (2026)
- File: `bt-vis-024.png` · SHA-256 `4a8281ee990cbec68edc3c9664de3c5e321cefadba26a4e136f4447b7924464a`
- Computed: two distinct lanes (border-colour pixel checks); dates asserted.
- Checklist: dates verbatim (27 Sept 2026; 6 Oct 2026; 10 Oct 2026) ✓; converge on "Mathlib's Poincaré statement" with comparator + Nanoda ✓; "2 independent complete formalisations" ✓; caption "Perelman's proof (2002–03), formalised — related milestone, not a proof" ✓; no smooth-4D mention ✓.
- Alt text: "Two independent teams formalised Perelman's Poincaré proof in Lean in autumn 2026, agreeing on Mathlib's statement with independent-kernel checks — the strongest corroboration formal mathematics offers."

## BT-VIS-025 — Riemann Hypothesis proved (2026)
- File: `bt-vis-025.png` · SHA-256 `356566f533cdcbc8f915bc46dda2551d108aa9923a4cd44ee34619d760d5d7e8`
- Computed: timeline 20 Nov 2026 → 21 Nov 2026 (pixel order + dots verified); log bars 175,187 / 299,902 / 76,149 tops pixel-verified.
- Checklist: "175,187 modules compiled with zero errors" ✓; Sernau 299,902 readable / 76,149 compact ✓; caveat "no complete human-readable account yet — machine re-verification is the load-bearing check" ✓; chip "see the zeros: MN-THM-000032" ✓; no "human-verified" wording anywhere ✓.
- Alt text: "Alpöge's Lean proof of the Riemann Hypothesis, released 20 November 2026 and jointly certified the next day: 175,187 modules compiled with zero errors, replayed under multiple kernels."

## Defects found & fixed during build
1. Verifier sampling misses (BT-002 forward lane, BT-024 lane borders) — sampling corrected to true geometry; no image defect.
2. Visual pass defects (all fixed + re-verified): ellipse-stretched circles (002/014/025), BT-009 arcs/panel overlaps (rebuilt), BT-021 badge + BT-022 ribbon overlapping score text, BT-013 legend covering annotation, BT-006 scribble samples, BT-005 duplicate label/hidden arrowheads, BT-020 hyphenated "Combinatorics".
Final state: verifier 89/89 PASS; all 12 finals read visually clean.


### Visual doctrine compliance — breakthroughs (per visual)

Every BT visual depicts the breakthrough's work itself as the picture (network, duel diagram, scoreboard, chart or pipeline fills the frame); no Banzai is briefed or depicted in this set; panels carry only brief-required record numbers, credits and honesty labels; no scene-led decoration.

| Visual | Work depicted (the picture) | Banzai | Doctrine |
|---|---|---|---|
| BT-VIS-002 | backpropagation network, backward error flow | none briefed | compliant |
| BT-VIS-005 | word-vector parallelogram | none briefed | compliant |
| BT-VIS-006 | generator/discriminator duel loop | none briefed | compliant |
| BT-VIS-009 | masked-sentence bidirectional arrows | none briefed | compliant |
| BT-VIS-013 | grokking accuracy curves (milestones) | none briefed | compliant |
| BT-VIS-014 | three-stage RLHF pipeline | none briefed | compliant |
| BT-VIS-020 | IMO 2024 six-tile scoreboard | none briefed | compliant |
| BT-VIS-021 | IMO 2025 scoreboard, certified badge | none briefed | compliant |
| BT-VIS-022 | IMO 2025 scoreboard, lab-reported ribbon | none briefed | compliant |
| BT-VIS-023 | FLT formalisation scale bars + kernel motif | none briefed | compliant |
| BT-VIS-024 | twin formalisation lanes | none briefed | compliant |
| BT-VIS-025 | RH verification timeline + scale bars | none briefed | compliant |


---

# Part 3 — Section visuals (3)

# MATHNET Visuals P2 — Sections Fragment (SEC-VIS-02 / 03 / 09)

Built 8 Dec 2026. Method: programmatic-exact (matplotlib), P1 house pattern
(`diagrams/build_theorems_p1.py`): BG `#0d1226`, PANEL `#161d38`, EDGE
`#3d4a7a`, TEXT `#e8ecf8`, MUTED `#9aa7c7`, CYAN `#38e1e8`, AMBER `#f5b942`,
GREEN `#7ee08a`, 1920×1080 PNG (19.2×10.8 @ dpi 100), title bold 31,
subtitle 15.5 muted, footer credit. Build: `build_sec_p2.py`; pixel
verification: `verify_sec_p2.py` driven by `verify-data-sec-p2.json`
(recorded transforms). **Verifier result: 42/42 PASS, failures none,
exit 0.**

**Professional bar applied (Jake, 8 Dec 2026 ~1:48am — "professional, not
AI slop"):** every final was read visually at full size and rebuilt until
clean — SEC-02 text overlap in the "Beyond the gate" panel fixed and
redundant double colour blocks reduced to single L-chips; SEC-03 empty
towers filled with sourced mid-details, dotted guides (segmented so they
never cross text), base motifs and rounded depth tints, Level 0 caption/
picture overlap fixed, checklist ticks redrawn; SEC-09 icons rebuilt
aspect-correct (portrait document, shield, circular badge), a garbled
arrow-over-kicker overlap removed, gate card completed with a checklist.
Main labels remain legible at 390px card width (checked by downscale
colour-distinguishability in the verifier and by eye at 390×219).
No Banzai depiction in these three section visuals, per brief/steer.

---

## SEC-VIS-02 — Learn §1.3 The Six Evidence Layers

- **File:** `sec-vis-02.png` (1920×1080)
- **SHA-256:** `884e8982f0c9ca2a56cff6712272d3f97064e96eea04de95f1f3c1bcb43a8747`
- **Computed / checked values:**
  - Layer band sample rows (image y, top→bottom): L1 316, L2 433, L3 551,
    L4 668, L5 785, L6 903 — strictly increasing; each band's colour is
    nearest to its own layer colour (dist 0 at recorded centres).
  - Gate bracket: data span y 48.8–90.0 (= L3 bottom to L1 top); pixel
    bracket rows 263–603 vs L1 top 265 / L3 bottom 601 (within 2px);
    bracket continuous (max gap 1px) and stops 65px above L4 centre.
  - Amber branch panel: 7,897 amber pixels. 37 text artists asserted
    inside the figure (no clipping).
- **Checklist verdicts:**
  - Six layers in order L1–L6 — **PASS**. Primary labels are the
    model/Learn names verbatim ("Classical / literature proof",
    "Structured modern proof", "Machine formal verification (Lean)",
    "Independent re-verification", "Computational instance checks",
    "Community challenge log"; each asserted as a substring of
    `learn_guide.py` at build). The brief's shorthand phrases
    (literature, structured proof, Lean, independent re-verification,
    computational checks, challenge log) also appear verbatim in the
    descriptor lines, so both wordings are present.
  - Gate bracket over exactly L1+L2+L3 + "0 open critical challenges" —
    **PASS** (pixel span above; condition chip verbatim; "→ Established"
    outcome shown).
  - Amber branch "open critical challenge → Under challenge, not
    counted" — **PASS** (verbatim, fed by an amber arrow from L6).
  - No derived app counts baked — **PASS** (the "0" is the brief's gate
    condition, not an app-wide count). Professional bar / 390px — **PASS**.
- **Alt text (verbatim from brief):** "Six evidence layers: literature,
  structured proof, Lean, independent re-verification, computational
  checks and the challenge log. A theorem is Established when L1, L2 and
  L3 are present with no open critical challenge."

## SEC-VIS-03 — Learn §1.4 Proof Journey Levels 0–4

- **File:** `sec-vis-03.png` (1920×1080)
- **SHA-256:** `6a0bf2f2bdfdb4b88f976a2e59188eb78ca1bb555db43479015460cf7750f158`
- **Computed / checked values:**
  - Level names parsed from `detail_v20.js` `LEVEL_NAMES` at build and
    asserted **byte-identical** to the labels drawn.
  - Step tops (data y): 42, 54, 66, 78, 90; pixel heights 163, 261, 359,
    457, 554 — strictly increasing; bar x-centres 254, 610, 965, 1321,
    1677 (left→right); pixel-measured bar rows 668, 570, 473, 376, 278,
    max error 0.8px from recorded centres.
  - Guided Paths: titles loaded from `model/mathnet-model-v1.json`
    `guided_paths` at build (build-time count 3, not baked): "The Road
    to the Irrationality of √2", "From Peano Axioms to FTA", "Building
    the Real Numbers" — drawn verbatim (two-line wrap in chips). Ribbon
    route dots: 1,311 cyan pixels. 30 text artists inside the figure.
- **Checklist verdicts:**
  - Five ascending steps, labels byte-identical ("Level 0 — Intuition",
    "Level 1 — Informal proof", "Level 2 — Rigorous proof", "Level 3 —
    Formal statement", "Level 4 — Lean code") — **PASS**.
  - Guided Paths ribbon beneath, no baked count — **PASS** (ribbon
    labelled "Guided Paths"; chips carry the model titles verbatim with
    no count numeral/word and no invented Path A/B/C labels; the "√2"
    numeral is record title text). Caption at staging carries the count.
  - Professional bar / 390px — **PASS** (motifs: picture, words,
    checklist, "{ ⊢ }", "</>"; mid-details sourced from the Journey
    guide: declaration & axiom footprint, exact re-runnable code).
- **Alt text (verbatim from brief):** "The Proof Journey climbs five
  levels: intuition, informal proof, rigorous proof, formal statement,
  and Lean code."

## SEC-VIS-09 — Contribute: submit a proof

- **File:** `sec-vis-09.png` (1920×1080)
- **SHA-256:** `a9f78389d0c89f09907ac00b0eec0607df50af600805bcbbe10efa71ffa7b9c2`
- **Computed / checked values:**
  - Stage accent-bar x-centres (pixels): 340, 960, 1580 — strictly
    left→right; arrows measured present at (636, 526) and (1284, 526);
    ownership side panel: 10,188 amber pixels. 28 text artists inside
    the figure.
  - All four stage/ownership phrases asserted present in the brief's
    form terms at build (whitespace-normalised substring check).
- **Checklist verdicts:**
  - Pipeline "Submit a proof" → "verified at the full bar (sources
    checked, Lean type-check where possible)" → "admitted and credited
    by name" — **PASS** (verbatim stage wording; gate card repeats the
    two checks as a ticked checklist).
  - No promise of admission without verification — **PASS** ("no
    verification → no admission" header, "only if verified" on the
    admission arrow, "admission only after this gate", "only after
    passing verification").
  - Side note "submitting transfers no ownership — MATHNET belongs to
    Jake Riley" — **PASS** (verbatim, under an OWNERSHIP label).
  - Professional bar / 390px — **PASS**.
- **Alt text (verbatim from brief):** "Submit a proof; it is verified at
  the full bar — sources checked, Lean type-checked where possible — and
  admitted credited by name. Submitting transfers no ownership."

---

## Support files

- `build_sec_p2.py` — builds all three PNGs; asserts wording against
  Learn text, `LEVEL_NAMES`, model `guided_paths` and brief terms;
  asserts no text clipping; writes `verify-data-sec-p2.json`.
- `verify_sec_p2.py` — 42 pixel checks (sizes, colour bands, bracket
  span, step ascent/heights, pipeline order/arrows, 390px
  distinguishability); exit 0.
- Model/prototype untouched (model JSON read only, for Guided Path
  titles).

## Visual doctrine compliance (Jake, 8 Dec ~1:59am)

Each section visual depicts the work itself (evidence layers / proof journey / contribution pipeline) as the dominant picture. Banzai is composited small (155x170px, top-right margin, from diagrams/banzai-cutout.png — Jake real reference identity, true alpha cutout) as a watermark-style presenter; target regions were 100% background before compositing, no content covered. Verifier re-run after compositing: 42/42 PASS. SHAs above updated post-composite.


---

## Remaining / notes

- All 38 P2 visuals are complete; none remain. P3 marginal briefs (THM-VIS-007, 020, 022, 025, 027) were out of scope for this task.
- THM-VIS-008 uses true 7-position clock geometry (360/7° spacing, residue 0 dimmed) rather than the brief's parenthetical "60° spacing", which would misplace residues mod 7; the ×2 permutation is verified exactly (flagged in Part 1).
- SEC-VIS-02 layer primary labels use the full Learn names verbatim (asserted against `learn_guide.py`), with the brief's shorthand phrases verbatim in the descriptor lines — both wordings present (documented in Part 3).
- SEC-VIS-03 Guided Paths ribbon uses model titles verbatim with no baked count.
