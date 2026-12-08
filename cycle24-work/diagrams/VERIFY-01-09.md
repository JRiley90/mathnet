# AI/SI Facts diagrams — verification, batch 1 (DIAG-01..09)

Verified 8 Dec 2026 against `diag-briefs-for-doc.txt` (briefs + §3.19 checklist)
and `ai-facts.json` records FACT-003/004/005/006/012/023/034/044/050.
Method: each JPG read visually; DIAG-05/07 crops enlarged and counted;
DIAG-06/09 measured in pixels (PIL/numpy/scipy); where an AI Studio JPG
failed, the programmatic PNG (`build_diagrams.py` output) was checked
against the same checklist.

**Summary: 3 AI Studio JPGs pass (01, 03, 04). 6 fail (02, 05, 06, 07, 08,
09). Programmatic PNGs pass for 02, 05, 06, 07, 08. DIAG-09 fails in both
versions — one-line script fix specified below.**

---

## DIAG-01 — FACT-004 McCulloch–Pitts neuron — **PASS** → use `diag-01.jpg`

- Excitatory input lines (5) converge on a labelled threshold unit; one
  distinct inhibitory line labelled "veto" with inhibit bar; output
  "fires / does not fire" — threshold/veto logic matches the paper.
- AND/OR/NOT inset present with correct gate symbols; caption verbatim:
  "networks of these can realise logical expressions".
- Only number in image: 1943 (record ✓). All labels spelled correctly.
  Dark schematic, 16:9. No deviations.

## DIAG-02 — FACT-005 Shannon chess tree — **FAIL (minor)** → use `diag-02-shannon-chess-tree.png`

JPG evidence:
- Numbers correct and verbatim: "≈30 legal moves", "≈40 moves deep",
  "≈10^120 possible games"; highlighted cone labelled "score positions
  approximately, search a few moves deep".
- **Missing brief requirement:** brief Verify requires the tree be
  *labelled schematic* — the word does not appear.
- The small chessboard icon at the root carries garbled pseudo-glyphs
  (illegible invented micro-text on the board).

PNG check: passes fully — same three numbers verbatim, highlighted
searched cone, "Shannon's answer" panel, and footer "Tree drawn
schematically — the real tree is far too large to draw." Recommend PNG.
(AI regen fix if JPG preferred: add the word "schematic" to the tree
label and a clean, text-free chessboard icon.)

## DIAG-03 — FACT-006 The imitation game — **PASS with deviations** → use `diag-03.jpg`

- Setup matches Turing exactly: Panel 1 interrogator at a period
  teletype; Panel 2 hidden rooms — MAN (Imitating, "I AM A WOMAN"),
  WOMAN (Helping, "TELL THE TRUTH"); Panel 3 machine takes the man's
  part ("IMITATE HUMAN"). Teletype links drawn between panels.
- Caption verbatim: "Can machines think? → Can it imitate?"
- No modern chatbot imagery; period teletype/valve-machine detail.
- Deviations (accepted): light aged-paper background instead of MATHNET
  dark theme; structural panel numerals 1/2/3 (record numbers: 1950
  only — panel numbers are diagram structure, not factual claims);
  added explanatory labels ("PANEL 1/2/3" headings duplicated top and
  bottom, "TELETYPE LINK", thought bubbles) — all consistent with the
  brief's setup. A dark programmatic alternative exists
  (`diag-03-imitation-game.png`, not needed).

## DIAG-04 — FACT-003 Zuse Z3 — **PASS** → use `diag-04.jpg`

- Super-realistic relay cabinets (rows of relays), punched-film tape
  feeding a keyboard/control console; wartime Berlin dressing
  (sandbags, brick workshop), museum-piece feel.
- Plaque verbatim: "12 May 1941 / more than 2,000 relays / 64 numbers
  of 22 bits / destroyed in an air raid, 1943" — conservative relay
  wording honoured.
- No logos/insignia, no invented dial readings (console lamps/keys
  unnumbered). Banzai small in bottom-right margin, not covering data.
- All numbers in record ✓. No deviations of substance.

## DIAG-05 — FACT-012 Mark I Perceptron — **FAIL** → use `diag-05-mark-i-perceptron.png`

JPG evidence:
- Labels all correct: 400, 512, 8, "23 June 1960", "MARK I
  PERCEPTRON", "RANDOM PLUGBOARD", motors caption. Flow order correct;
  response units count = 8 boxes (crop-counted).
- **Grid is not 20×20:** enlarged crop counts **12 columns × 20 rows**
  of photocells (240, not 400); ink-projection confirms ~12 vertical
  divisions, not 21 gridlines. Brief Verify: "grid visibly 20×20" —
  failed.

PNG check: passes — overlay grid counted **20 columns × 20 rows**
(crop-counted), caption panel carries "400 photocells (20×20 grid) →
random plugboard → 512 association units → 8 response units", motors
sentence, date; Banzai avatar in margin box. Caveat: the photographic
right cabinet shows dials/tubes rather than literally 8 countable
response units — counts are carried by the caption, which matches the
record. Recommend PNG.

## DIAG-06 — FACT-023 Four-colour map — **FAIL** → use `diag-06-four-colour-map.png`

JPG evidence (US-state map as reported):
- Panel verbatim ✓ ("1,936 configurations checked / over 1,000 hours
  of computer time / 1976"); one neighbouring pair highlighted
  (Ohio/Pennsylvania, white outline).
- **Same-colour neighbours (pixel-sampled, RGB):** Idaho (68,100,139)
  = Montana (67,101,139) blue/blue; Wisconsin (67,100,141) = Illinois
  (68,100,138) blue/blue; Texas (134,40,54) = Oklahoma (137,44,62)
  red/red. Further same-colour adjacencies visible: Missouri–Oklahoma
  (red/red), Pennsylvania–West Virginia (blue/blue). The diagram
  violates the theorem it illustrates.
- **More than 4 colours:** Nebraska samples teal-grey (65,87,84),
  distinct from the green (60,108,66) and blue fills — a 5th colour
  (colour-cluster analysis confirms a separate teal bucket).
- ~48 US-state regions, not the briefed ~18–24 abstract regions;
  title spelling "FOUR-COLOR" (US) vs record/brief "four-colour".

PNG check: passes — 22 abstract regions, exactly 4 colours; adjacency
proven by construction (`build_diagrams.py` d06: Voronoi ridge
adjacency + backtracking 4-colouring with assert on every adjacent
pair) and confirmed on pixels: every same-colour pair has contact
length 0–3px (vertex touches / highlight-outline fragments only, no
shared border segment). Highlighted pair = a true adjacent pair with
leader to the shared border. Panel verbatim; "four-colour" spelling.
Recommend PNG.

## DIAG-07 — FACT-034 Deep Blue 44...Rd1 — **FAIL** → use `diag-07-deep-blue-rd1.png`

JPG square-by-square vs FEN `4r3/8/2p2PPk/1p1r4/pP2p1R1/P1B5/2P2K2/8`
(White at bottom, a1 dark ✓):
- Correct (14 of 15 pieces): Re8, pawn c6, pawns f6/g6, Kh6, pawns
  a5/b5, Rd5, pawn b4, pawn e4, Rg4, pawn a3, Bc3, pawn c2.
- **Wrong (crop-confirmed): white king on g2 and an extra white pawn
  on f2.** FEN requires Kf2 and g2 empty. Position fidelity failed.
- Arrow d5→d1 only ✓, label "44...Rd1 — the fail-safe move" ✓; panel
  verbatim ("200 million positions per second", "3 May 1997",
  "Kasparov won this game"); Kasparov spelled correctly.

PNG check: passes — all 15 pieces exact (Kf2 ✓, no f2 pawn, g2 empty),
arrow d5→d1 only, panel verbatim; extra text ("Game 1", "Position
after 44.f6, Black to move") consistent with record. Recommend PNG.
(AI regen would need the king/pawn squares re-specified; programmatic
is exact by construction — prefer PNG.)

## DIAG-08 — FACT-044 Kepler sphere packing — **FAIL** → use `diag-08-kepler-packing.png`

JPG evidence:
- Panel verbatim ✓ ("1611 conjecture", "1998 proof", "12 referees:
  99% certain", "11 years: Flyspeck", "10 August 2014 formal proof
  complete"); **no density number** ✓; one copper layer highlighted ✓.
- **Stacking is not FCC:** centre crop shows spheres in vertically
  aligned columns (each sphere directly above the one below, square
  front-face grid through all layers) — simple-cubic-style alignment,
  not face-centred-cubic nesting (upper spheres do not sit in the
  hollows of the layer below). Brief Verify: "stacking genuinely
  FCC" — failed.
- Minor: Banzai rendered as a tactical-gear action figure holding the
  sign (margin position ✓, avatar fidelity loose).

PNG check: passes — nested close packing with visible half-step
offset between layers (spheres seated in hollows), gold layer
highlighted, panel verbatim including quotes ("12 referees: '99%
certain'"), caption "Equal spheres, face-centred cubic stacking — one
layer highlighted", no density number, avatar Banzai in margin.
Recommend PNG.

## DIAG-09 — FACT-050 Go positions vs atoms — **FAIL (both versions)** → fix PNG script, then use PNG

JPG evidence (pixel-measured, 1376×768):
- Labels verbatim ✓ ("atoms in the observable universe ≈ 10^80",
  "legal Go positions on 19×19 ≈ 10^170", "≈ 10^90 times more",
  "positions, not games", Go board icon).
- **Blue-bar axis labels are nonsense:** left-to-right "10^90, 10^100,
  10^90, 10^80" — non-monotonic, duplicated, exceeding the bar's own
  value.
- **Decades not equal:** blue bar x≈164–630 (466px for 80 decades ≈
  5.8px/decade); orange bar x≈65–1293 (1227px; its ticks ≈13–15
  px/decade). Bars do not share an origin (orange starts ~100px left
  of blue). Length ratio ≈2.6 vs the required 170/80 = 2.125.

PNG check: axis exact (ticks at x=119,279,…,1559 — uniform 160px per
20 decades = 8px/decade), amber bar exact (ends x=1480; 10^170
predicted 1479), board icon counted 19×19 lines ✓, labels verbatim —
**but the cyan atoms bar ends at x=915, the 10^100 tick, not 10^80
(x=759)**: overshoot of 156px / 20 decades (bar width apparently set
by its inline text), so the "≈10^90" bracket spans only ~71 decades.
Bar-length fidelity failed.

**Fix (programmatic, one change in `build_diagrams.py` d09):** draw
the cyan bar from x=119 to x=759 (640px = 80 decades × 8px); move the
"atoms in the observable universe" text above the bar (or two-line /
smaller font) so text width no longer sets bar length; bracket from
x=759 to x=1479. Re-verify by the same pixel measurement. (AI regen
prompt would need: "both bars start at the same 10^0 origin; atoms bar
ends exactly at 10^80; Go bar exactly 2.125× as long; axis ticks
10^0, 10^20, …, 10^180 evenly spaced, no other tick labels" — but
pixel-ratio fidelity is unreliable from a generator; the script fix
is the dependable route.)

---

## Recommended file set

| Diagram | Recommended file | Basis |
|---|---|---|
| DIAG-01 | `diag-01.jpg` | PASS |
| DIAG-02 | `diag-02-shannon-chess-tree.png` | JPG missing "schematic" label + garbled icon |
| DIAG-03 | `diag-03.jpg` | PASS (light-bg deviation noted) |
| DIAG-04 | `diag-04.jpg` | PASS |
| DIAG-05 | `diag-05-mark-i-perceptron.png` | JPG grid 12×20; PNG 20×20 exact |
| DIAG-06 | `diag-06-four-colour-map.png` | JPG ≥5 colours + same-colour neighbours; PNG proven |
| DIAG-07 | `diag-07-deep-blue-rd1.png` | JPG Kg2 + extra f2 pawn; PNG exact |
| DIAG-08 | `diag-08-kepler-packing.png` | JPG simple-cubic stacking; PNG nested FCC |
| DIAG-09 | PNG after script fix | JPG axis/scale wrong; PNG cyan bar overshoots to 10^100 |

No model/prototype files were edited; no images were regenerated.
