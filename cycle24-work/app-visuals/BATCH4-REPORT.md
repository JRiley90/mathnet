# Batch 4 — Verify + Finalise Report (8 Dec 2026)

Doctrine applied throughout: the work is the picture; professional finish; Banzai only as a
small watermark presenter (real cut-out `diagrams/banzai-cutout.png`, ~205px tall, bottom-right
margin, soft shadow); all panel text composited programmatically and asserted byte-exact in
`build_batch4.py`. All finals 1920×1080 PNG. Model/prototype untouched.

## Verdicts

| Final | Source | Verdict | Method |
|---|---|---|---|
| bt-vis-004 (AlexNet) | batch4-01 | **PASS** | AI scene + composited panel |
| bt-vis-011 (DDPM) | batch4-02 | **FAIL → rebuilt** | 9-panel AI grid rejected; 6-frame strip generated from extracted clean panel |
| sec-vis-04 (Learn 2) | batch4-03 | **PASS** | AI scene + exact Pythagorean inset + callouts |
| sec-vis-05 (Learn 3) | batch4-04 | **FAIL → rebuilt** | AI chain rejected (ambiguous link count, human hand); 7-link chain drawn programmatically |
| diag-19 (Chinook) | batch4-05 | **FAIL → rebuilt** | AI dot-grid fraction dishonest; computed log bars |
| diag-20 (ImageNet) | batch4-06 | **PASS** | AI mosaic + composited panel + counted 650-dot inset |
| diag-21 (Hopfield) | batch4-07 | **PASS** | AI landscape + live Hopfield demo inset |

No NEEDS-REGEN items: every failure was rebuilt or repaired programmatically.

## Per-visual verification evidence

### bt-vis-004 — AlexNet · `app-visuals/final/bt-vis-004.png` · SHA-256 `27e75e58bdcbd990…`
- Two graphics cards exactly: zoom crop confirms front dual-fan card plus a second card
  behind it (separate backplate edge and its own copper heat-pipe set). Fan-hub marks are
  generic swirls, no brand text or logos anywhere.
- Mosaic tiles are generic pixel-art icons (dog/car/flower/boat) — no recognisable
  copyrighted photographs.
- Panel byte-exact (asserted): "top-5 error 15.3% vs 26.2% · 60 million parameters ·
  1.2 million training images · 5–6 days on two GPUs"; credit
  "Krizhevsky, Sutskever & Hinton, University of Toronto". GPU model name omitted per brief.

### bt-vis-011 — DDPM · `app-visuals/final/bt-vis-011.png` · SHA-256 `ef09e721e2d40f56…`
- AI image was a 3×3 grid (brief: six-panel strip) → rejected as a layout, but its crisp
  bottom-right lighthouse cell was extracted (grid gutters detected programmatically:
  cols (33–426, 492–884, 950–1343), rows (1–250, 259–507, 517–736)).
- Six frames generated diffusion-style, x = √α·x₀ + √(1−α)·noise, α = 0, .18, .42, .66, .86, 1.
  Measured residual variance vs clean frame strictly decreasing (asserted):
  8959.2 → 4013.7 → 3134.1 → 2391.9 → 1420.5 → 0.0. Same scene throughout; frame 1 pure noise.
- Labels byte-exact: "T = 1000 steps", "illustration of the process — noise removed step by
  step", "CIFAR-10 FID 3.17", "Inception score 9.46 ± 0.11", credit "Ho, Jain & Abbeel, UC Berkeley".

### sec-vis-04 — Learn Part 2 · `app-visuals/final/sec-vis-04.png` · SHA-256 `84d86855257b5e7c…`
- AI theorem card dominates the scene (no text in AI image). Composited inset is an exact
  3-4-5 Pythagorean diagram built from coordinates: side lengths asserted 3/4/5 units
  (3²+4²=5²), squares on all three sides, right-angle marker drawn.
- Statement byte-exact "a² + b² = c²"; callouts point correctly (hypothesis → right-angle
  marker; conclusion → equation; symbols → side labels a/b/c); caption byte-exact
  "every symbol defined; every statement readable".

### sec-vis-05 — Learn Part 3 · `app-visuals/final/sec-vis-05.png` · SHA-256 `4f123c6c1e06c484…`
- AI chain rejected: link count ambiguous at zoom (5 glowing ovals + end ring + held link)
  and a human hand holds the last link (brief: Banzai lays the chain).
- Rebuilt programmatically: exactly 7 interlocking links (count asserted; spacing 155px <
  link length 215px so neighbours overlap; verticals drawn first, horizontals woven over),
  numbered 1–7, left→right sequence. End tags byte-exact "axioms & definitions" →
  "the statement"; caption byte-exact "a finite chain of justified steps — every step earned".
  No "examples prove" wording (sub-caption states the opposite).

### diag-19 — Chinook (FACT-038) · `diagrams/final/diag-19.png` · SHA-256 `d59348fcad37d500…`
- AI dot-grid rejected: its highlighted fraction (~0.7% of dots) misrepresents
  10¹⁴/5×10²⁰ = 2×10⁻⁷. Rebuilt as honest log bars.
- Bars computed: log₁₀(5×10²⁰) = 20.699 decades vs 14 decades; pixel-measured ends
  1480 / 1040 (expected 1480 / 1040); measured length ratio 0.6765 vs expected 0.6764.
- "One in every five million" computed (5×10²⁰/10¹⁴ = 5×10⁶, asserted). Axis labelled
  10⁰…10²⁰ in superscripts with "logarithmic scale — each step is ten times the last".
- Panel: "1994 — Man-Machine World Champion", "2007 — checkers proved a draw with perfect
  play"; honesty chip from record caveats: "Chinook never beat Tinsley in a match — the
  1994 title came on his withdrawal"; credit "Jonathan Schaeffer and team, University of Alberta".

### diag-20 — ImageNet (FACT-047) · `diagrams/final/diag-20.png` · SHA-256 `9bdfe189fe1cf0a9…`
- AI mosaic tiles are generic hand-drawn-style icons (animals/vehicles/food/buildings) —
  no real ImageNet photographs, no logos. (Wall has a dark worn patch centre-frame; reads
  as texture under the panel, not a defect.)
- Panel byte-exact from record: "14,197,122 annotated images", "21,841 WordNet synsets
  (categories)", "about 650 manually verified images per synset", "figures as of August 2014";
  chip "tiles are generic drawings — no real ImageNet photographs"; credit
  "Olga Russakovsky, Jia Deng, Li Fei-Fei and the ImageNet team".
- Inset draws the ≈650 average to count: 26×25 = 650 dots (count asserted in code).

### diag-21 — Hopfield (FACT-027) · `diagrams/final/diag-21.png` · SHA-256 `8ea3410f07e73221…`
- AI energy landscape (wells + ball settling) depicts the work; pattern completion added as
  a live inset: a real 64-unit Hopfield network (Hebbian weights from 3 stored 8×8 patterns)
  run in the build — fragment with 22 of 64 pixels flipped (seeded, counted) settles back to
  the stored ring pattern **exactly** (asserted array equality). Grids shown: stored / fragment / settled.
- Numbers 1982/2024 only (plus the demo's own computed 22/64, labelled as run live in the build).
- Panel: "1982 — patterns stored in a network of simple units", "a fragment settles into the
  closest stored pattern", "2024 — Hopfield and Hinton share the Nobel Prize in Physics";
  caveat chip from record: "the 1982 network stored patterns it was given — it did not learn
  from examples"; credit "John Hopfield, California Institute of Technology".

## FACT briefs written for this batch (from `ai-facts.json` records)

### DIAG-19 — FACT-038 Chinook search-scale (2007)
- **Subject:** the fraction of checkers the proof actually had to evaluate.
- **Must show:** two log-scale bars — "possible positions in checkers: 5×10²⁰" vs
  "positions evaluated in the proof: 10¹⁴" `[FACT-038 numbers]`; bracket "the proof needed
  only one in every five million positions" `[computed 5×10²⁰/10¹⁴]`; decade axis 10⁰–10²⁰
  labelled logarithmic; generic 8×8 checkers board motif. Panel: "1994 — Man-Machine World
  Champion", "2007 — checkers proved a draw with perfect play" `[FACT-038]`.
- **Honesty:** chip from record caveats — Chinook never beat Tinsley in a match; 1994 title
  came on his withdrawal. Credit: Jonathan Schaeffer and team, University of Alberta.
- **Verify:** bar lengths pixel-measured ∝ log₁₀ (20.699 vs 14 decades); ratio recomputed;
  no linear-scale implication (axis labelled logarithmic).

### DIAG-20 — FACT-047 ImageNet mosaic (2015; figures Aug 2014)
- **Subject:** data at a scale nobody had attempted.
- **Must show:** mosaic of generic drawn tiles only (no real ImageNet images — rights);
  panel: "14,197,122 annotated images", "21,841 WordNet synsets (categories)", "about 650
  manually verified images per synset", "figures as of August 2014" `[FACT-047 numbers]`;
  a 650-dot inset drawn to count for the per-category average.
- **Honesty:** chip "tiles are generic drawings — no real ImageNet photographs"; record
  caveat noted (fourteen-million figure is the mature database snapshot).
- **Verify:** dot count = 650 asserted; numbers byte-exact vs record; tiles generic.

### DIAG-21 — FACT-027 Hopfield energy landscape (1982/2024)
- **Subject:** associative memory — whole patterns rebuilt from fragments.
- **Must show:** energy landscape with wells and a state settling into one; inset of a real
  stored → fragment → settled completion (run live, convergence asserted); numbers 1982
  and 2024 only `[FACT-027]`.
- **Honesty:** chip from record caveats — the 1982 network stored patterns it was given; it
  did not learn from examples. Credit: John Hopfield, California Institute of Technology.
- **Verify:** settled grid equals stored pattern exactly; flipped-pixel count computed, not typed.

## Build record
- Builder: `app-visuals/build_batch4.py` (assertions: panel strings byte-exact, DDPM noise
  strictly decreasing, 3-4-5 geometry, 7-link count, Chinook bar ends/ratio, 650-dot count,
  Hopfield convergence). All assertions pass.
- Alt text (from briefs): BT-004 "AlexNet trained on 1.2 million images for 5–6 days on two
  GPUs and won ImageNet 2012 with 15.3% top-5 error against 26.2% for second place.";
  BT-011 "Pure noise resolving step by step into a lighthouse over 1,000 diffusion steps.
  DDPM reached a CIFAR-10 FID of 3.17, competitive with the best GANs of its time.";
  SEC-04 "Banzai walks through a theorem statement — a² + b² = c² — with each part labelled:
  hypothesis, conclusion, and every symbol defined in the glossary."; SEC-05 "Banzai lays a
  chain link by link: a proof is a finite chain of justified steps from axioms and definitions
  to the exact statement — never a pile of examples."
