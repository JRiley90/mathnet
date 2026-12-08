# Diagram briefs — DRAFT (finalised in ai-facts-expansion2.md)

Working draft written 8 Dec 2026 while reserves/new-facts research runs. Briefs for
new facts (AlphaZero, Z3, Hopfield…) to be added after records land. Numbers in
briefs come ONLY from the cited record's `numbers` (or are flagged "add at staging"
with their source). Banzai rule throughout: Banzai never covers data; he appears
only as a small presenter in the margin on photographic-style briefs, at modest
scale (chart/board is the focus) — the card's speech bubble already carries him.

## Verified game positions (for DIAG-06, DIAG-10)

**Move 37 (FACT-027):** Game 2, 10 March 2016, AlphaGo Black. SGF main line to 37:
B: Q16 C16 P4 O3 C6 N4 J17 Q5 C4 B3 B4 D5 D3 D2 K4 E16 R15 O16 **P10** ·
W: D4 R4 P3 Q3 F3 R6 D10 R5 C3 C5 B5 B6 E4 C7 C13 R14 Q14 **Q11**.
Move 37 = P10, fifth-line shoulder hit on White 36 (Q11). Source: SGF record as
rendered at https://notrobo.shop/pages/move-37 (parsed from SGF); corroborated by
DeepMind commentary (fifth line, 1-in-10,000).

**Move 78 (FACT-027):** Game 4, 13 March 2016, Lee Sedol White. Move 78 = **L11**,
a wedge between Black K11 and M11; the stone has two liberties (L12, L10).
AlphaGo's 79 (K10) was the mistake; its win estimate dived around move 87;
AlphaGo resigned after move 180. Numbers 79/87/180 and the date 13 March 2016 are
NOT in FACT-027's numbers — add at staging (source: DeepMind match commentary /
game record) if the diagram labels them.

**Deep Blue (FACT-017):** Game 1, 3 May 1997, Kasparov White. PGN (chessprogramming
wiki / python-chess corpus): 1.Nf3 d5 2.g3 Bg4 3.b3 Nd7 4.Bb2 e6 5.Bg2 Ngf6 6.O-O c6
7.d3 Bd6 8.Nbd2 O-O 9.h3 Bh5 10.e3 h6 11.Qe1 Qa5 12.a3 Bc7 13.Nh4 g5 14.Nhf3 e5
15.e4 Rfe8 16.Nh2 Qb6 17.Qc1 a5 18.Re1 Bd6 19.Ndf1 dxe4 20.dxe4 Bc5 21.Ne3 Rad8
22.Nhf1 g4 23.hxg4 Nxg4 24.f3 Nxe3 25.Nxe3 Be7 26.Kh1 Bg5 27.Re2 a4 28.b4 f5
29.exf5 e4 30.f4 Bxe2 31.fxg5 Ne5 32.g6 Bf3 33.Bc3 Qb5 34.Qf1 Qxf1+ 35.Rxf1 h5
36.Kg1 Kf8 37.Bh3 b5 38.Kf2 Kg7 39.g4 Kh6 40.Rg1 hxg4 41.Bxg4 Bxg4 42.Nxg4+ Nxg4+
43.Rxg4 Rd5 44.f6 **Rd1** 45.g7 1-0.
FEN after 44.f6 (Black to move, the diagram position):
`4r3/8/2p2PPk/1p1r4/pP2p1R1/P1B5/2P2K2/8 b - - 0 44`
(derived from the PGN; cross-checked against the published FEN after 45.g7
`4r3/6P1/2p2P1k/1p6/pP2p1R1/P1B5/2P2K2/3r4 b - - 0 45` by reversing 45.g7 and
44...Rd1 — matches exactly. Muse re-verifies mechanically at staging.)

---

## Tier 1 briefs

### DIAG-01 — FACT-001 McCulloch–Pitts neuron
- **Subject:** The 1943 all-or-none logic neuron.
- **Must show:** input lines labelled "excitatory inputs" converging on a threshold
  unit; one "inhibitory input (veto)" line; output labelled "fires / does not
  fire"; a small AND/OR/NOT truth-table inset showing networks realise logical
  expressions. Numbers: none beyond year 1943 (record numbers).
- **Style:** clean technical schematic, dark background matching MATHNET theme,
  labelled in plain English. 16:9.
- **Verify:** labels spelled as briefed; no extra numbers; threshold/veto logic
  matches the paper's model (fires only when enough excitatory inputs arrive AND
  no inhibitory input is active).

### DIAG-04 — FACT-008 Mark I Perceptron
- **Subject:** The Mark I Perceptron hardware, 1960.
- **Must show:** three-stage machine flow: 20×20 photocell grid (400) → random
  plugboard → 512 association units → 8 response units; electric motors turning
  potentiometer dials (weights you can see move). Labels with exactly the record's
  numbers: 400, 512, 8, 23 June 1960.
- **Style:** detailed super-realistic technical illustration of period hardware
  (cabinets, wiring, dials), museum-piece feel; Banzai small presenter bottom-right
  margin, not covering the machine. 16:9.
- **Verify:** counts in labels match record; grid reads 20×20; no invented dial
  readings/numbers; no logos.

### DIAG-05 — FACT-014 Four-colour map
- **Subject:** A map coloured with four colours so neighbours always differ.
- **Must show:** a planar map of ~18–24 irregular regions in exactly 4 colours,
  every neighbouring pair different; side panel: "1,936 configurations checked",
  "over 1,000 hours of computer time", "1976". One region pair highlighted to show
  the neighbour rule.
- **Style:** clean flat cartographic schematic, high contrast, print-legible. 16:9.
- **Verify:** Muse checks every adjacent pair in the render differs (the diagram
  must itself satisfy the theorem); exactly 4 colours used; panel numbers match
  record verbatim.

### DIAG-06 — FACT-017 Deep Blue 44...Rd1
- **Subject:** The Game 1 position before the bug move.
- **Must show:** chess board from FEN `4r3/8/2p2PPk/1p1r4/pP2p1R1/P1B5/2P2K2/8 b - - 0 44`
  (White: Kf2 Rg4 Bc3 pawns a3 b4 c2 f6 g6; Black: Kh6 Re8 Rd5 pawns a5 b5 c6 e4),
  White at the bottom; arrow from d5 to d1 labelled "44...Rd1 — the fail-safe
  move"; panel: "200 million positions per second", "3 May 1997", "Kasparov won
  this game".
- **Style:** super-realistic tournament chess board, top-down, pieces clearly
  readable; annotation panel right. 16:9 canvas, board square left.
- **Verify:** Muse replays the PGN to 44.f6 and compares every piece square;
  arrow d5→d1 only; no other arrows/labels; panel numbers match record.

### DIAG-08 — FACT-024 Kepler sphere packing
- **Subject:** Densest sphere packing (cannonball stacking).
- **Must show:** super-realistic render of equal spheres in face-centred-cubic
  stacking (layers visible, one layer peeled/highlighted); panel: "1611 conjecture",
  "1998 proof", "12 referees: '99% certain'", "11 years: Flyspeck", "10 August 2014
  formal proof complete". Density figure π/√18 ≈ 74.05% only if added to record
  numbers at staging (source: Hales) — flag: ADD AT STAGING or omit.
- **Style:** super-realistic 3D render, studio lighting; Banzai small in margin.
  16:9.
- **Verify:** stacking is genuinely FCC (each sphere nestled in hollows of layer
  below); panel numbers match record; no density number unless staged into record.

### DIAG-10 — FACT-027 Move 37 & Move 78
- **Subject:** The two one-in-ten-thousand moves.
- **Must show:** two Go boards side by side. Left: Game 2 position after move 37
  from the SGF list above, Black 37 at P10 ringed, White 36 at Q11 marked, fifth
  line from right edge highlighted; caption "Move 37 — P10, fifth-line shoulder
  hit · 1 in 10,000". Right: Game 4 position after move 78, White 78 at L11
  ringed between Black K11 and M11, its two liberties (L12, L10) dotted; caption
  "Move 78 — L11 wedge · 1 in 10,000". Board coordinates A–T (skip I), 1–19.
- **Style:** super-realistic wooden Go board with slate/shell stones, top-down;
  annotation panel beneath each board. Overall 16:9 (two square boards + captions).
- **Verify:** Muse replays both SGFs and compares every stone; P10/Q11/K11/L11/M11
  exact; liberties L12/L10 empty; no extra stones; captions match record numbers
  (37, 78, 1 in 10,000, 10 March 2016).

### DIAG-11 — FACT-028 Go positions vs atoms
- **Subject:** 10^170 legal Go positions vs 10^80 atoms.
- **Must show:** logarithmic scale visual: two bars/columns on a log axis labelled
  "atoms in the observable universe ≈ 10^80" and "legal Go positions on 19×19 ≈
  10^170", with the gap bracketed "≈ 10^90 times more positions than atoms"; small
  19×19 board icon. Wording "positions, not games" visible.
- **Style:** clean data-graphic, log scale honestly drawn (equal decades = equal
  lengths). 16:9.
- **Verify:** log spacing arithmetically correct (170 vs 80 decades); numbers match
  record; "positions not games" present.

### DIAG-12 — FACT-030 Transformer attention
- **Subject:** How attention lets words look at each other.
- **Must show:** a short example sentence as tokens; attention arcs from one token
  to the others with varying weights; Q/K/V labels ("query / key / value") in plain
  English ("what am I looking for / what do I contain / what do I pass on");
  multi-head shown as parallel arc sets. Numbers: none from record except 2017 —
  head count / dimensions (8 heads, 512) only if added to record at staging from
  the paper — flag: ADD AT STAGING or omit numbers.
- **Style:** clean technical schematic. 16:9.
- **Verify:** arcs connect token-to-token (not token-to-self only); Q/K/V roles not
  swapped; no numbers unless staged.

### DIAG-13 — FACT-036 Parameter ladder
- **Subject:** Frontier model growth 2018–2022.
- **Must show:** log-scale bar chart: BERT-Large 340M (2018), GPT-2 1.5B (2019),
  GPT-3 175B (2020), PaLM 540B (2022); bracket "about 1,600-fold in four years
  (computed from the papers)".
- **Style:** clean data chart, log axis labelled. 16:9.
- **Verify:** bar heights proportional on log scale; values/years match record;
  "computed" label present.

### DIAG-14 — FACT-037 AlphaTensor
- **Subject:** Beating Strassen at 4×4 matrix multiplication.
- **Must show:** two 4×4 matrices multiplying; three bars/counts: textbook method
  (64 — ADD AT STAGING from AlphaTensor paper, or omit), Strassen 49 (1969),
  AlphaTensor 47; label "4×4 matrices, mod-2 arithmetic" prominent.
- **Style:** clean technical schematic + small bar comparison. 16:9.
- **Verify:** mod-2 caveat impossible to miss; 47 < 49 ordering correct; no claim
  about real-number arithmetic.

### DIAG-16 — AI-016 GraphCast
- **Subject:** Learned global weather forecasting.
- **Must show:** super-realistic Earth weather visualisation with a 0.25° grid
  overlay dissolving into forecast flow; panel: "10-day forecast", "under 1
  minute", "outperformed ECMWF HRES on 90% of 1,380 targets".
- **Style:** super-realistic satellite-style render; Banzai small in margin. 16:9.
- **Verify:** panel numbers match AI-016 key_numbers; grid labelled 0.25°; no
  invented place labels/date stamps.

### DIAG-17 — AI-018 AlphaFold 3
- **Subject:** Predicting biomolecular complexes.
- **Must show:** super-realistic molecular render: protein chain binding a small
  molecule ligand, with DNA strand alongside (complex, not single protein);
  panel: "76.4% of PoseBusters ligands within 2 Å".
- **Style:** super-realistic molecular visualisation, publication quality; Banzai
  small in margin. 16:9.
- **Verify:** ligand visibly in a binding pocket; DNA present; panel number exact;
  no fake residue labels/numbers.

## Tier 2 briefs

### DIAG-02 — FACT-002 Shannon chess tree
- **Must show:** branching tree exploding from one position: "≈30 legal moves" ×
  "≈40 moves deep" → "≈10^120 possible games"; a depth-limited search cone
  highlighted ("score positions approximately, search a few moves deep").
- **Style:** clean schematic tree. 16:9.
- **Verify:** 30/40/10^120 match record; tree labelled as schematic (not literal).

### DIAG-03 — FACT-003 Imitation game
- **Must show:** interrogator at a teletype; two hidden rooms (man, woman); third
  panel: machine takes the man's part; caption "Can machines think? → Can it
  imitate?" Numbers: 1950 only.
- **Style:** clean schematic, period teletype detail. 16:9.
- **Verify:** setup matches the paper (man imitates woman; woman helps
  interrogator); no modern chatbot imagery.

### DIAG-07 — FACT-019 Chinook solution scale
- **Must show:** checkers board + search-tree scale bar: "10^14 positions evaluated"
  of "5×10^20 possible"; "1994 champion · 2007 solved: a draw with perfect play".
- **Style:** clean schematic + board. 16:9.
- **Verify:** numbers match record; "draw with perfect play" wording exact.

### DIAG-09 — FACT-025 ImageNet scale
- **Must show:** mosaic wall of tiny labelled photo thumbnails (generic, no
  recognisable brands/faces) with counters: "14,197,122 images", "21,841
  categories", "≈650 verified images each", "August 2014 snapshot".
- **Style:** photo-mosaic data graphic. 16:9.
- **Verify:** counters match record; thumbnails generic (no logos, no real
  ImageNet images — rights).

### DIAG-15 — AI-015 FunSearch cap set
- **Must show:** 3D grid of points with a highlighted cap (no three in line)
  labelled "illustration in 3 dimensions"; panel: "512-point cap set in dimension
  8", "capacity bound 2.2180 → 2.2202". No dim-3 maximum claimed.
- **Style:** clean 3D schematic. 16:9.
- **Verify:** highlighted points genuinely contain no three collinear (Muse checks
  coordinates); "illustration" label present; panel numbers match AI-015.

### DIAG-18 — AI-017 AlphaGeometry
- **Must show:** olympiad-style geometry figure (triangle, circle, auxiliary
  construction lines dashed) mid-proof; panel: "25 of 30 IMO-AG-30 problems",
  "previous best: 10", "average gold medallist: 25.9".
- **Style:** clean geometric schematic, textbook quality. 16:9.
- **Verify:** construction geometrically consistent (points on circle etc.);
  panel numbers match AI-017.

## Global verification checklist (Muse applies to every diagram)
1. Every number/label in the image appears in the record's numbers (or was added
   to the record with source_ref before generation) — R33h.
2. Spelling of names/labels exact (McCulloch, Spärck Jones, Kasparov…).
3. Positions/boards replay-verified (DIAG-06 PGN, DIAG-10 SGFs, DIAG-05 adjacency,
   DIAG-15 collinearity, DIAG-18 geometry consistency).
4. No third-party logos, no real photographs of people, no copyrighted artwork;
   generic thumbnails only (DIAG-09).
5. Banzai (where present) in margin only, modest scale, never covering data;
   super-realistic hyena consistent with avatar reference.
6. Alt text drafted per diagram (numbers in alt text also whitelisted).
7. Dark-theme legible at card size; text ≥ legible at 390px width.
