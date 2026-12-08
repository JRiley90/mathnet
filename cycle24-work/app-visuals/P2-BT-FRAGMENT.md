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
