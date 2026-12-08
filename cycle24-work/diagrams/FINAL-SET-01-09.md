# AI/SI Facts diagrams — FINAL SET, batch 1 (DIAG-01..09)

Assembled 8 Dec 2026 from the sources recommended in `VERIFY-01-09.md`,
with the DIAG-09 script fix applied and the DIAG-03 dark-theme choice made.
All finals live in `diagrams/final/` as PNG. JPG sources were converted
losslessly (decoded pixels re-encoded as PNG; pixel-identity confirmed for
every final against its source). Every final was re-read visually after
assembly: professional finish, legible, no clipped labels, consistent
MATHNET dark theme (DIAG-04/08 are super-realistic scenes, exempt from the
dark-background rule, and look professional). **No NEEDS-REGEN items.**

| Diagram | Final | Source | Method | Dimensions | SHA-256 |
|---|---|---|---|---|---|
| DIAG-01 | `final/diag-01.png` | `diag-01.jpg` | AI Studio | 1376×768 | `4af4ddfa1d2bd398e05e6f4cd088ab1e0914aa45d6e56a1e345126fe0ff5951c` |
| DIAG-02 | `final/diag-02.png` | `diag-02-shannon-chess-tree.png` | programmatic | 1920×1080 | `52aee9175e740d9afc2a8d85b91679f0bc95ec36a6c2c814ec38d4cd5c6399db` |
| DIAG-03 | `final/diag-03.png` | `diag-03-imitation-game.png` | programmatic | 1920×1080 | `ffbcd56fb123f695584608b35601c7b81fa0ecbdead1806c8375d9ad17919fe5` |
| DIAG-04 | `final/diag-04.png` | `diag-04.jpg` + Banzai composite | AI Studio + composite | 1376×768 | `6b2c7cb2d9cdd9d2a6fb9475d48b6f5ccf31e774218b172e8286698bdc2ffa2d` |
| DIAG-05 | `final/diag-05.png` | `diag-05-mark-i-perceptron.png` | programmatic composite | 1920×1080 | `e2e091a28c3a5de5db55c13cdadd02fd9533d6bdcdab1951972352a1039355a3` |
| DIAG-06 | `final/diag-06.png` | `diag-06-four-colour-map.png` | programmatic | 1920×1080 | `e1a9edd003cc79b7217d2a7454884ef2f39977b9e95c35ce0c19008ff20e40b5` |
| DIAG-07 | `final/diag-07.png` | `diag-07-deep-blue-rd1.png` | programmatic | 1920×1080 | `c43195f9bed71374c63783dc43f8879c5e89bff2f30132f2498738ab658d4e99` |
| DIAG-08 | `final/diag-08.png` | `diag-08-kepler-packing.png` | programmatic composite | 1920×1080 | `80bda657680bbca2f63d8f41f33bccd41de9b1b9857790f99c66d223b23cdfeb` |
| DIAG-09 | `final/diag-09.png` | `diag-09-go-positions-vs-atoms.png` (fixed) | programmatic | 1920×1080 | `fbe767289badc971068e761de62fde094d60e75a5ad02ac8fa1fe9ee495052b6` |

## Per-diagram verification evidence (summary; full detail in VERIFY-01-09.md)

- **DIAG-01 (FACT-004 McCulloch–Pitts):** PASS as generated. Five excitatory
  inputs converge on the threshold unit, distinct inhibitory "veto" line,
  output "fires / does not fire", AND/OR/NOT inset, caption verbatim
  "networks of these can realise logical expressions"; only number 1943.
- **DIAG-02 (FACT-005 Shannon):** JPG failed (tree not labelled schematic;
  garbled micro-glyphs on board icon). Final PNG: ≈30 / ≈40 / ≈10¹²⁰
  verbatim, searched cone highlighted, footer "Tree drawn schematically…".
- **DIAG-03 (FACT-006 imitation game) — choice made: programmatic PNG.**
  Both candidates are exact on Turing's setup and the caption
  "Can machines think? → Can it imitate?". The AI Studio JPG is a rich
  period illustration but sits on a light aged-paper background (breaks
  MATHNET's dark theme and the set's consistency) and duplicates every
  panel heading top and bottom. The PNG is dark, exact (interrogator asks
  questions; teletype, typed text only; man imitates the woman; woman
  helps the interrogator; machine takes the man's part), caption verbatim,
  only number 1950, no modern chatbot imagery. Trade-off accepted: the
  PNG's period detail is schematic (labelled teletype) rather than drawn.
  One polish applied before assembly: the machine glyph was redrawn as a
  cabinet with dials, vent grille and tape slot (was a face-like circle);
  setup and caption unchanged, re-verified visually.
- **DIAG-04 (FACT-003 Zuse Z3):** PASS as generated. Relay cabinets,
  punched-film tape, console; plaque verbatim ("12 May 1941 / more than
  2,000 relays / 64 numbers of 22 bits / destroyed in an air raid, 1943");
  no logos/insignia, no invented dial readings; Banzai small in margin.
- **DIAG-05 (FACT-012 Mark I Perceptron):** JPG failed (grid counted
  12×20, not 20×20). Final PNG: overlay grid counted 20×20; caption
  carries 400 → random plugboard → 512 → 8 and "23 June 1960"; motors
  sentence present. Caveat carried from verification: the photographic
  right cabinet shows dials/tubes rather than 8 literally countable
  response units — the counts are carried by the caption, matching the
  record.
- **DIAG-06 (FACT-023 four-colour):** JPG failed (US-state map, ≥5
  colours, same-colour neighbours pixel-sampled). Final PNG: 22 abstract
  regions, exactly 4 colours; adjacency proven by construction
  (Voronoi ridge adjacency + backtracking 4-colouring with assert on
  every adjacent pair) and confirmed on pixels (no same-colour shared
  border); highlighted pair is a true adjacent pair; panel verbatim.
- **DIAG-07 (FACT-034 Deep Blue):** JPG failed (white king on g2 + extra
  f2 pawn vs FEN). Final PNG: all 15 pieces exact vs
  `4r3/8/2p2PPk/1p1r4/pP2p1R1/P1B5/2P2K2/8` (Kf2, g2 empty), arrow
  d5→d1 only, panel verbatim ("200 million positions per second",
  "3 May 1997", "Kasparov won this game").
- **DIAG-08 (FACT-044 Kepler):** JPG failed (simple-cubic column
  alignment, not FCC). Final PNG: nested close packing with half-step
  layer offset (spheres seated in hollows), gold layer highlighted,
  panel verbatim including "12 referees: '99% certain'", no density
  number (π/√18 ≈ 74.05% still to be added at staging or omitted, per
  brief).
- **DIAG-09 (FACT-050 Go vs atoms) — fixed and re-verified by pixel
  measurement.** `build_diagrams.py` d09 rebuilt: cyan bar x=120–759
  (640px = 80 decades × 8px), amber bar x=120–1479 (1360px = 170
  decades), labels above the bars (value follows the label text, so text
  width cannot set bar length), gap bracket 759→1479. Measured on the
  rebuilt PNG: cyan band xmin 120 / xmax 759 (mid-row solid run
  120–759); amber band xmin 120 / xmax 1479; axis tick centres
  120, 280, …, 1560 — uniform 160px per 20 decades = 8px/decade;
  bar-length ratio 1360/640 = 2.125 = 170/80. Labels verbatim
  ("atoms in the observable universe ≈ 10⁸⁰", "legal Go positions on
  19×19 ≈ 10¹⁷⁰", "≈ 10⁹⁰ times more", "positions, not games"); board
  icon 19×19. (Root cause of the original failure: the cyan value text
  sat right of the bar in bar colour and was measured as bar; the bar
  geometry is now exact by construction and the label placement removes
  the ambiguity.)

## Assembly notes

- Conversion: `Image.open(src).convert("RGB").save(final, PNG)` for all
  nine; pixel-identity (shape + every pixel) confirmed source→final for
  all nine, so JPG finals are lossless re-encodes of the verified JPGs.
- DIAG-01/04 finals are 1376×768 (AI Studio native); the other seven are
  1920×1080. All are 16:9. Upscaling the two AI Studio finals was not
  done — no benefit, and it would invent pixels.
- Nothing in the MATHNET model/prototype was edited. Staging flags from
  the briefs still stand (e.g. DIAG-08 density number add-at-staging or
  omit; record `numbers` parity R33h to be re-checked at staging).

## Quality audit update (8 Dec 2026, Jake's bar: exact, professional, not AI slop)

Full audit: `QUALITY-AUDIT-20261208.md`. Changes applied and re-verified:

- **DIAG-02:** explosion dots moved below the headline zone (were scattered
  behind "≈10¹²⁰ possible games"). Numbers unchanged (30/40/10¹²⁰ vs FACT-005).
- **DIAG-03:** stick figures replaced with filled person silhouettes
  (rectangular torso). Setup/caption unchanged, still exact vs FACT-006.
- **DIAG-04:** the AI Studio scene's cartoon hyena (generic, not Jake's
  Banzai) erased and replaced with Jake's real reference Banzai
  (`banzai-cutout.png`, cut from `banzai-avatar-reference-2-full.png`)
  composited at presenter scale, bottom-right, feet in frame, soft shadow.
  Plaque re-verified verbatim vs FACT-003 (12 May 1941; more than 2,000
  relays; 64 numbers of 22 bits; destroyed in an air raid, 1943).
- **DIAG-05 / DIAG-08:** white square-framed avatar insets replaced with the
  real Banzai cut-out composited directly on the dark panel (no frame).
  Counts/panels re-verified vs FACT-012 / FACT-044.
- DIAG-01/06/07/09 unchanged (passed all three audit legs as-is).
