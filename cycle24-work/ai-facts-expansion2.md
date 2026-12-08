# AI/SI Facts — expansion 2: more facts, story depth, diagram briefs

**Status:** PREP ONLY (8 Dec 2026). Read-only on the model; staging happens with the
Breakthroughs expansion after Increment 5 ships. Supersedes the record set, index and
strip figures in `ai-facts-prep.md` (its design §2 and guard spec §3 stand, updated
below). **Instruction:** Jake, 8 Dec 2026 ~12:19am — "Add even more, do even more and
in depth, figures where needed and necessary and detailed super realistic diagrams if
needed, get Gemini to make them!"
**Data:** `cycle24-work/ai-facts.json` — **81 records**, 191,192 bytes, SHA-256
`f2e510955055002d14a5ea9f09c728954e7f7a752bcc854b295c75046ede3925`. Checker
(`facts-expansion/check_facts.py`, R33a/b/c + story extension + R33h prep form):
**0 violations** across all 81 records.
**Research trails:** `facts-expansion/reserves-report.md` (19 reserves promoted),
`facts-expansion/newfacts-report.md` (26 candidates → 22 accepted), stories for the
original 40 in `facts-expansion/stories-40.json`, merge record in
`facts-expansion/merge-meta.json`.

---

## 1. The expanded set — 81 facts (FACT-001 … FACT-081)

40 original + 19 reserves promoted + 22 new = **81**. Chronologically renumbered
(old→new mapping for the original 40 in `merge-meta.json`; cross-links in
`ai-facts-prep.md` §2.4 update as: Deep Blue FACT-017→**034**, AlexNet 022→**041**,
Move 37/78 027→**051**, AlphaGo Zero 031→**054**, Transformer 030→**055**, Nobels
039→**080**). Categories unchanged (angle taxonomy; no Games category — game facts
sit by angle across Firsts/Surprises/Records/Maths & AI, and a topic axis would
fragment the filter chips).

**Derived strip (recomputed):** **81 facts · 1843–2025 · Firsts 17 · People 13 ·
Records 20 · Maths & AI 14 · Surprises 17 · 218 people credited · latest: 2025, a
library of 230,000 checked theorems (FACT-081)**.

Added records (final IDs): FACT-001 Lovelace Note G 1843 · 002 Turing universal
machine 1936 · 003 Zuse Z3 1941 · 007 Strachey checkers 1951 · 013 STUDENT 1964 ·
015 Shakey 1966 · 018 uncanny valley 1970 · 019 SHRDLU 1971 · 020 PARRY 1972 ·
024 Tesler's theorem 1979 · 025 MYCIN evaluation 1979 · 026 XCON 1980 · 027
Hopfield network 1982 · 028 Fifth Generation 1982 · 029 backpropagation 1986 · 030
"deep learning" term 1986 · 033 Feigenbaum Turing Award 1994 · 035 LSTM 1997 · 036
MNIST 1998 · 039 Netflix Prize 2009 · 043 word2vec 2013 · 045 GANs 2014 · 052
Libratus 2017 · 053 Schur number five 2017 · 057 AlphaZero 2018 · 059 esports
double 2019 · 060 GPT-2 staged release 2019 · 061 The Pile 2020 · 062 scaling laws
2020 · 063 MT-NLG 530B 2021 · 065 knot-theory ML 2021 · 067 stochastic parrots 2021
· 068 GPT-3 carbon estimate 2021 · 070 InstructGPT 2022 · 072 Chinchilla 2022 · 073
Stable Diffusion/LAION 2022 · 074 LLaMA-13B 2023 · 075 pause letter 2023 · 076
ChatGPT 100M estimate 2023 · 077 Sydney 2023 · 079 EU AI Act 2024.

**Folklore corrected this round** (full log in the two research reports): MYCIN's
famous "69%" is **65%** in Yu et al. JAMA 1979 (52/80; faculty 42.5–62.5%); PARRY's
"48%" was the computer scientists' score — psychiatrists scored **51%** (21/41,
Colby AIM-194); AlphaZero's "8 hours" mark passed **AlphaGo Lee, not AlphaGo
Zero**; "too dangerous to release" was press framing, never OpenAI's words; Z3's
relay count is disputed (2,300/2,600 quoted) so the record uses "more than 2,000";
Fifth Generation "$850M" dropped for the verified **¥54.15 billion**; Netflix
margin **20 minutes** per contemporary New Scientist (one later account says 22 —
caveat carried); XCON $25M and ChatGPT 100M labelled estimates throughout; Dechter
priority labelled "believed to be first" (and her 1986 "deep learning" meant
search depth, not neural nets).
**Dropped (verified, swappable reserves):** Rosenblatt NYT "embryo" quote (exact
wording + 8 July 1958 verified; perceptron already covered), Deep Thought beats
Larsen 1988, Sutton's Bitter Lesson 2019, DALL·E 2021 — all dropped for overlap,
documented in `newfacts-report.md`, ready to swap in. (The prep §5 named 19
reserves; all 19 promoted.)

## 2. Story depth — new `story` field on all 81 records

Every record now carries `story`: 2–4 sentences of deeper context — what led to it,
what happened next, why it mattered — in plain English. Rendering: under "Why it's
interesting" on the fact card, headed **"The story."** Numbers discipline: every
digit in a story traces to the record's `numbers`/`date`/`year` (R33c extended,
§4); stories reuse sourced numbers rather than introducing new ones. Examples of
the register: FACT-051's story sets Go's branching factor against chess's before
the two moves; FACT-034's walks from the 1996 loss to Campbell's 2012 explanation.

## 3. Diagram briefs — 18 for Gemini to make

Jake's direction: detailed, super-realistic where the subject is photographic;
clean technical diagrams where schematic fits. Banzai rule throughout: never
covering data; small presenter in the margin only on photographic briefs (the
card's speech bubble already carries him). Every number/label below comes from the
record's `numbers` unless flagged **ADD AT STAGING** (add to the record with
`source_ref` before generation). Muse verifies each returned diagram against the
checklist in §3.19 before it stages.

### DIAG-01 — FACT-004 McCulloch–Pitts neuron (1943)
- **Subject:** the all-or-none logic neuron.
- **Must show:** excitatory input lines converging on a threshold unit; one
  inhibitory "veto" line; output "fires / does not fire"; small AND/OR/NOT inset
  ("networks of these can realise logical expressions"). Numbers: 1943 only.
- **Style:** clean technical schematic, MATHNET dark theme. 16:9.
- **Verify:** threshold/veto logic matches the paper; labels exact; no extra numbers.

### DIAG-02 — FACT-005 Shannon chess tree (1950)
- **Must show:** branching tree exploding from one position: "≈30 legal moves" ×
  "≈40 moves deep" → "≈10^120 possible games"; a highlighted depth-limited cone:
  "score positions approximately, search a few moves deep".
- **Style:** clean schematic tree. 16:9.
- **Verify:** 30/40/10^120 match record; tree labelled schematic.

### DIAG-03 — FACT-006 The imitation game (1950)
- **Must show:** interrogator at a teletype; two hidden rooms (man, woman — the man
  imitating the woman, the woman helping the interrogator); third panel: a machine
  takes the man's part. Caption: "Can machines think? → Can it imitate?"
- **Style:** clean schematic with period teletype detail. 16:9.
- **Verify:** setup matches Turing's paper exactly; no modern chatbot imagery.

### DIAG-04 — FACT-003 Zuse Z3 (1941)
- **Subject:** the relay computer in wartime Berlin.
- **Must show:** super-realistic relay-cabinet machine (rows of relays, punched-film
  program tape, keyboard panel); panel: "12 May 1941", "more than 2,000 relays",
  "64 numbers of 22 bits", "destroyed in an air raid, 1943".
- **Style:** detailed super-realistic technical illustration, museum-piece feel;
  Banzai small in margin. 16:9.
- **Verify:** relay wording conservative ("more than 2,000", per record caveat);
  no invented dial readings; no logos/insignia beyond generic period hardware.

### DIAG-05 — FACT-012 Mark I Perceptron (1960)
- **Must show:** three-stage flow: 20×20 photocell grid (400) → random plugboard →
  512 association units → 8 response units; electric motors turning potentiometer
  dials. Labels: 400, 512, 8, "23 June 1960".
- **Style:** detailed super-realistic period hardware; Banzai small in margin. 16:9.
- **Verify:** counts match record; grid visibly 20×20; no invented numbers/logos.

### DIAG-06 — FACT-023 Four-colour map (1976)
- **Must show:** planar map of ~18–24 irregular regions in exactly 4 colours, every
  neighbouring pair different; one neighbouring pair highlighted; panel: "1,936
  configurations checked", "over 1,000 hours of computer time", "1976".
- **Style:** clean flat cartographic schematic. 16:9.
- **Verify:** Muse checks every adjacent pair in the render differs — the diagram
  must itself satisfy the theorem; exactly 4 colours; panel verbatim.

### DIAG-07 — FACT-034 Deep Blue 44...Rd1 (1997)
- **Must show:** board from FEN `4r3/8/2p2PPk/1p1r4/pP2p1R1/P1B5/2P2K2/8 b - - 0 44`
  (White Kf2 Rg4 Bc3 pawns a3 b4 c2 f6 g6; Black Kh6 Re8 Rd5 pawns a5 b5 c6 e4),
  White at bottom; arrow d5→d1 "44...Rd1 — the fail-safe move"; panel: "200 million
  positions per second", "3 May 1997", "Kasparov won this game".
- **Style:** super-realistic tournament board top-down + annotation panel. 16:9.
- **Verify:** Muse replays the PGN (in §3.19 notes) to 44.f6 and compares every
  piece; FEN cross-checked against the published post-45.g7 FEN by reversing
  45.g7 and 44...Rd1 (matches exactly); arrow d5→d1 only.

### DIAG-08 — FACT-044 Kepler sphere packing (2014)
- **Must show:** super-realistic equal-sphere stacking (face-centred cubic, one
  layer highlighted); panel: "1611 conjecture", "1998 proof", "12 referees: '99%
  certain'", "11 years: Flyspeck", "10 August 2014 formal proof complete".
  Density π/√18 ≈ 74.05%: **ADD AT STAGING** (source Hales) or omit.
- **Style:** super-realistic 3D render; Banzai small in margin. 16:9.
- **Verify:** stacking genuinely FCC; panel verbatim; no density number unless staged.

### DIAG-09 — FACT-050 Go positions vs atoms (2016)
- **Must show:** honest log-scale bars: "atoms in the observable universe ≈ 10^80"
  vs "legal Go positions on 19×19 ≈ 10^170", gap bracketed "≈ 10^90 times more";
  wording "positions, not games" visible; small 19×19 board icon.
- **Style:** clean data graphic, equal decades = equal lengths. 16:9.
- **Verify:** log spacing arithmetically correct; numbers match record.

### DIAG-10 — FACT-051 Move 37 & Move 78 (2016)
- **Must show:** two Go boards side by side. Left: Game 2 after move 37 from the
  SGF list below; Black 37 at **P10** ringed; White 36 at Q11 marked; fifth line
  from right edge highlighted; caption "Move 37 — P10, fifth-line shoulder hit ·
  1 in 10,000". Right: Game 4 after move 78; White 78 at **L11** ringed between
  Black K11 and M11; liberties L12/L10 dotted; caption "Move 78 — L11 wedge ·
  1 in 10,000". Coordinates A–T (skip I), 1–19.
  Game 2 SGF main line to 37 — B: Q16 C16 P4 O3 C6 N4 J17 Q5 C4 B3 B4 D5 D3 D2 K4
  E16 R15 O16 P10 · W: D4 R4 P3 Q3 F3 R6 D10 R5 C3 C5 B5 B6 E4 C7 C13 R14 Q14 Q11.
  Game 4 position: reproduce from the public SGF to move 78. Numbers 13 March
  2016 / 79 / 87 / 180 (Game 4 date, AlphaGo's mistaken reply, win-rate dive,
  resignation): **ADD AT STAGING** if labelled (source: DeepMind match record).
- **Style:** super-realistic wooden board, slate/shell stones, top-down; captions
  beneath. 16:9 overall.
- **Verify:** Muse replays both SGFs stone-by-stone; P10/Q11/K11/L11/M11 exact;
  L12/L10 empty; no extra stones.

### DIAG-11 — FACT-055 Transformer attention (2017)
- **Must show:** example sentence as tokens; attention arcs from one token to the
  others at varying weights; Q/K/V in plain English ("what am I looking for / what
  do I contain / what do I pass on"); multi-head as parallel arc sets. Head count /
  dimensions (8 heads, 512): **ADD AT STAGING** from the paper or omit numbers.
- **Style:** clean technical schematic. 16:9.
- **Verify:** Q/K/V roles not swapped; arcs token-to-token; no unstaged numbers.

### DIAG-12 — FACT-057 AlphaZero (2018)
- **Must show:** self-play growth chart: training hours (log axis) vs strength, three
  schematic curves crossing opponent lines at "under 2 hours — Elmo (shogi)",
  "4 hours — Stockfish (chess)", "8 hours — AlphaGo Lee (Go)"; side panels:
  "vs Stockfish: 28 wins, 0 losses, 72 draws", "vs 3-day AlphaGo Zero: 60 wins to
  40". Curves labelled "schematic — crossing times from the paper".
- **Style:** clean data graphic. 16:9.
- **Verify:** crossings at labelled times; panels verbatim; caveat honoured (8h =
  AlphaGo Lee, not Zero; Stockfish/Elmo limits 64 threads / 1 GB in caption or
  record link).

### DIAG-13 — FACT-069 Parameter ladder (2022)
- **Must show:** log-scale bars: BERT-Large 340M (2018), GPT-2 1.5B (2019), GPT-3
  175B (2020), PaLM 540B (2022); bracket "about 1,600-fold in four years (computed
  from the papers)".
- **Style:** clean data chart, log axis labelled. 16:9.
- **Verify:** log heights proportional; values/years verbatim; "computed" present.

### DIAG-14 — FACT-071 AlphaTensor (2022)
- **Must show:** two 4×4 matrices multiplying; counts: textbook method (64 —
  **ADD AT STAGING** from the AlphaTensor paper or omit), Strassen 49 (1969),
  AlphaTensor 47; label "4×4 matrices, mod-2 arithmetic" prominent.
- **Style:** clean schematic + small bar comparison. 16:9.
- **Verify:** mod-2 caveat unmissable; 47 < 49; no real-arithmetic claim.

### DIAG-15 — AI-015 FunSearch cap set (2023)
- **Must show:** 3D point grid with a highlighted cap (no three in line), labelled
  "illustration in 3 dimensions"; panel: "512-point cap set in dimension 8",
  "capacity bound 2.2180 → 2.2202". No dim-3 maximum claimed.
- **Style:** clean 3D schematic. 16:9.
- **Verify:** Muse checks highlighted points contain no three collinear;
  "illustration" label present; panel matches AI-015 key_numbers.

### DIAG-16 — AI-016 GraphCast (2023)
- **Must show:** super-realistic Earth weather visualisation, 0.25° grid overlay
  dissolving into forecast flow; panel: "10-day forecast", "under 1 minute",
  "outperformed ECMWF HRES on 90% of 1,380 targets".
- **Style:** super-realistic satellite render; Banzai small in margin. 16:9.
- **Verify:** panel matches AI-016; no invented place labels/date stamps.

### DIAG-17 — AI-017 AlphaGeometry (2024)
- **Must show:** olympiad geometry figure (triangle, circle, dashed auxiliary
  construction lines) mid-proof; panel: "25 of 30 IMO-AG-30 problems", "previous
  best: 10", "average gold medallist: 25.9".
- **Style:** clean textbook schematic. 16:9.
- **Verify:** construction geometrically consistent; panel matches AI-017.

### DIAG-18 — AI-018 AlphaFold 3 (2024)
- **Must show:** super-realistic biomolecular complex: protein chain binding a small
  molecule ligand, DNA strand alongside; panel: "76.4% of PoseBusters ligands
  within 2 Å".
- **Style:** super-realistic molecular render; Banzai small in margin. 16:9.
- **Verify:** ligand in binding pocket; DNA present; panel exact; no fake residue
  labels/numbers.

**Alternate briefs (one-line, if Gemini capacity allows):** FACT-038 Chinook
search-scale bar (10^14 of 5×10^20); FACT-047 ImageNet mosaic (14,197,122 /
21,841 / ≈650, generic thumbnails only — no real ImageNet images, rights);
FACT-027 Hopfield associative-memory energy landscape (pattern completion from a
fragment; 1982/2024 only).

### 3.19 Global verification checklist (Muse applies to every returned diagram)
1. **Number parity (R33h):** every number/label in the image appears in the
   record's `numbers` values (or was added with `source_ref` before generation).
2. **Spelling:** names/labels exact (McCulloch, Spärck Jones, Kasparov, Chinchilla…).
3. **Position fidelity:** DIAG-07 replayed from PGN `1.Nf3 d5 2.g3 Bg4 3.b3 Nd7
   4.Bb2 e6 5.Bg2 Ngf6 6.O-O c6 7.d3 Bd6 8.Nbd2 O-O 9.h3 Bh5 10.e3 h6 11.Qe1 Qa5
   12.a3 Bc7 13.Nh4 g5 14.Nhf3 e5 15.e4 Rfe8 16.Nh2 Qb6 17.Qc1 a5 18.Re1 Bd6
   19.Ndf1 dxe4 20.dxe4 Bc5 21.Ne3 Rad8 22.Nhf1 g4 23.hxg4 Nxg4 24.f3 Nxe3 25.Nxe3
   Be7 26.Kh1 Bg5 27.Re2 a4 28.b4 f5 29.exf5 e4 30.f4 Bxe2 31.fxg5 Ne5 32.g6 Bf3
   33.Bc3 Qb5 34.Qf1 Qxf1+ 35.Rxf1 h5 36.Kg1 Kf8 37.Bh3 b5 38.Kf2 Kg7 39.g4 Kh6
   40.Rg1 hxg4 41.Bxg4 Bxg4 42.Nxg4+ Nxg4+ 43.Rxg4 Rd5 44.f6 Rd1 45.g7 1-0`;
   DIAG-10 from both SGFs; DIAG-06 adjacency; DIAG-15 collinearity; DIAG-17
   geometric consistency; DIAG-09/12/13 log arithmetic.
4. **No third-party logos, no real people's likenesses, no copyrighted artwork.**
5. **Banzai** margin-only, modest scale, super-realistic avatar-consistent.
6. **Alt text** drafted per diagram; alt-text numbers whitelisted too.
7. **Legibility** at 390px card width, both themes.

## 4. Guard updates — R33 revised for story + diagrams

- **R33a:** `story` joins required fields; 2–4 sentences (count = terminal
  punctuation followed by space + capital/quote, so "Jeopardy! clues" does not
  split); year floor widened **1900 → 1800** (FACT-001 Lovelace 1843).
- **R33c:** whitelist field list becomes `title, fact, why_interesting, caveats,
  story`. (Prep checker already enforces this: 0 violations on 81 records.)
- **R33h (new) — diagram parity:** each record may carry `diagram` {asset, alt,
  diagram_numbers[]}; every `diagram_numbers` token must appear in the record's
  `numbers` values; alt text passes the R33c whitelist; rendered `<img>` alt ==
  data alt; diagram assets exist under the staged path; records without diagrams
  render no figure. Muse's visual checklist (§3.19) is the human half of R33h —
  the guard proves numbers/alt parity, the checklist proves position fidelity.
- **Break-proofs (additions):** (6) insert an unsourced digit into a `story` →
  R33c fails; (7) add a `diagram_numbers` entry absent from `numbers` → R33h
  fails; (8) extend a story to five sentences → R33a fails. Each must fail R33 alone.
- **Rendering:** story block headed "The story."; diagram `<figure>` between the
  fact text and the numbers list, caption = alt short form; category chips/strip
  recompute unchanged (81-based figures above). R18 region end-marker note from
  `ai-facts-prep.md` §2.1 stands.

## 5. Staging notes

1. Copy `ai-facts.json` (SHA above) → `model/ai-facts.json`; re-run checker.
2. **Numbers to add before diagram generation** (each with `source_ref`):
   FACT-051: 13 March 2016, 79, 87, 180 (DeepMind match record); FACT-044:
   density π/√18 ≈ 74.05% (Hales); FACT-055: 8 heads / 512 (Attention paper);
   FACT-071: textbook 64 (AlphaTensor paper).
3. URL hygiene from research reports: Nature backprop URL canonicalised (session
   params stripped); knot-theory Nature via PMC full text and MT-NLG via paper-text
   mirror — canonical swaps after a live check; re-open GPT-2/3/4 PDFs once
   (429-limited during prep).
4. Diagrams: Gemini generates from §3 briefs; Muse verifies per §3.19; assets
   named `fact-diag-{FACT-id}.webp` (breakthroughs `ai-diag-{AI-id}.webp`); failed
   diagrams regenerate, never hand-patch numbers into images.
5. Pack: full JSON of all 81 records (new file — full, not diff), briefs + returned
   assets + verification results, guard diffs, break-proofs, PRE-FLIGHT verbatim.
