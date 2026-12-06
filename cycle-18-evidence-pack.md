
========================================================================
PART 0 — CYCLE 18 + 18b EVIDENCE PACK: WHAT THIS IS
========================================================================

MATHNET — Cycle 18 Evidence Pack (slim pack; FINAL state after
Cycle 18b). Assembled 6 Dec 2026. Repo head d2b2b96b (the Cycle 18
content push; CI run #20 GREEN for Cycle 18). Live artifact: v16
(deployed 6 Dec 2026 ~08:57am); the v17 artifact build is shipped
but NOT shared — the public link still serves v16. Cycle 18b has
NOT been pushed: no CI run exists for 18b — do NOT claim CI passes
for 18b. The parent re-pushes ONCE (cycle-18-log.md §14.5, 12
content paths vs d2b2b96b), observes CI, re-runs the live 390px
check (scrolled capture + real touch test), then Jake's deploy
yes. Wave 2 follows.

CYCLE 18 RESULT (detail cycle-18-log.md §§1-13): the UI-filter
bug from the Cycle 18 verdict (a) FIXED (MN-THM-000010.field
"Algebra" -> "Algebra & series"; model re-chained ONCE from the
Cycle 16 base: chain 103 -> 117, cumulative 18f05a21e96c ->
0479abc468f0, model SHA 00541f6c16cf...). Parity check (d)1
implemented as R15, break-proven. v16 live-check defects fixed:
hover-preview clip (measured placement) and edge-label crowding
(EDGE_POS retune, halo, R13 (i)/(ii)). Counts 10/18/11/12/19/30/8.

CYCLE 18b RESULT (detail cycle-18-log.md §14): the post-upload
390px inspection found the Cycle 18 narrow view (k=1.95 centred)
cropped 11 of 15 nodes off-screen at 390px (incl. angle-sum
x=105, geom-sum x=740) inside a ~201px letterboxed band. 18b
replaces it with a portrait narrow layout computed from the model
(model/narrow_layout.py): viewBox 560x928, columns by field, rows
by level + model order, concepts packed into a top band; stage
aspect-ratio 560/928 (577px at 390px, no letterbox); fit-all
default view on both layouts; rendered sizes at 390px titles
11.19px / subs 10.25px / edge labels 10.25px; ALL 15 nodes
visible at load. Narrow edge labels tuned to hard=0 under R16 +
PIL metrics (one narrow-only abbreviation: "modern uses" for
"modern telling uses", search-proven, PART 5). New R16 verifies
the narrow geometry (break-proven, PART 7). v17 rebuilt:
128,130 bytes, SHA 6a644a57a77b...; run_all_checks.py PRE-FLIGHT
OK (7/7). Desktop presentation byte-unchanged (POS/CONCEPTS/
EDGE_POS, 900x520, 12.5/10/10.5px). NO model change in 18b (no
regeneration, no pipeline run, latest.json untouched). MN-BL-17:
"portrait re-layout implemented, live re-verify pending" — NOT
done until the live touch check passes. Honest limit: no DOM
test on this VM.

CYCLE 18 VERDICT DISPOSITION (detail cycle-18-log.md §2):
- (a) PASS WITH CHANGES: field bug FIXED (PART 2).
- (b) PASS: no action; live DOM check is the parent's step.
- (c) PASS: no action.
- (d)1 parity check: FIXED as R15 (PART 3), break-proven (PART 7).
- (d)2 T4c accent/name variants: noted, not changed (backlog).
- (d)3 R12 substring vs verbatim axiom list: noted, not changed
  (backlog).
- (e) slim packs standard: this pack.
- (f) order: fixes first, upload once, CI, live check, deploy;
  Wave 2 after. (18b inserted after the live 390px check found
  the crop; the order otherwise stands.)

SLIM-PACK RULE: full files for new/heavily-rewritten
(build_prototype.py + test_prototype.py + narrow_layout.py
PART 3; cycle18-work + cycle18b-work scripts PART 5; break
scripts PART 7; the log PART 1). Small edits are diff -u +
SHA-256 pins on both sides (PART 4; before-states are the
cycle18b-work/pre-cycle18b-* snapshots, pinned in
pre-cycle18b-shas.txt). The model is evidenced at record
granularity (PART 2). generated-prototype-v17.html is pinned by
SHA-256 + size with suite evidence (PART 6) — the generator
(PART 3) + model pin reproduce it; check_committed_html FRESH
proves the committed HTML matches. Unchanged files are pinned by
SHA with pointers to the Cycle 17 pack (PART 8). Suite outputs
are fresh and verbatim (PARTS 6-7).

FILE INVENTORY (changed in Cycle 18/18b; SHA-256 of current file):
- model/mathnet-model-v1.json     00541f6c16cffce82e94a3c8209d9d38742866646a03173df459cd2152469eff  (PART 2; unchanged in 18b)
- model/chain-anchor.json         c173ea82378adc027a9c72fe83b6bcaa04a2e22f4b7a24fd17371f32d3a1cf21  (full PART 2; unchanged in 18b)
- model/build_prototype.py        8210657de35014cae879fddad2080de110b289e734181aba7ea731e21885fd77  (full PART 3)
- model/test_prototype.py         b3ced9a05a0b07ea3fc631f44de7af8623babb98a736a1d41a31ebe7d9dbe4c4  (full PART 3)
- model/narrow_layout.py          e950e3e48f1f999a4d32a9ea3e5b29f9d9dd2eb87595894230f65d4c651d4a2e  (full PART 3, NEW in 18b)
- model/generated-prototype-v17.html 6a644a57a77b4f2be0be2eb32cea8c2d7b6de311083f805184ef2672c74e051d  (pin + evidence PART 6)
- run_all_checks.py               c0b17ed0fec704a82c953c0006aae0e0829fdf99ff8aa2bfe9ecddff4f89a2de  (diff PART 4)
- backlog.md                      5afc5c39c85c77f92324ac1e60a8585a8832fca1bb45a3e027ee98286d254eec  (diff PART 4)
- cycle-18-log.md                 39c666fe39036407d35759ff13903930134904ab88eca313e677792ec661138b  (full PART 1, incl. §14)
- cycle18-work/apply_field_fix.py 62947fd2c723742e28a1942364ea85cbbe762a6ebc558920be7c9aaa04afd6c8  (full PART 5)
- cycle18-work/analyze_labels.py  c13631714deffdda4d9bc2838deb6b0c0b1f378980f1877d5d906ad4ac39ebed  (full PART 5)
- cycle18-work/search_edge_pos.py 548f0a7a5a623b87de89b32378c8beed4118659da17d03eb2241e204bfb6ebba  (full PART 5)
- cycle18b-work/search_narrow_edge_pos.py e093dd50933a71b4d266a3f01b2e6902fdec1b42198689305de7b77d2a934c20  (full PART 5, NEW)
- cycle18b-work/diagnose_stuck.py 47774ff26f9e9a9e3d8f5452d8c91c710a61fd2b99dfe470459fcc6f3601bb9d  (full PART 5, NEW)
- cycle18b-work/analyze_narrow_labels.py f8d91b36e63fba91ca4ba207935c2b8a0465b1243baf758ffeb3215bde417811  (full PART 5, NEW)
- cycle18-work/build_pack.py      (this builder; SHA in PART 5 header note)

========================================================================
PART 1 — cycle-18-log.md (full, incl. §14 Cycle 18b)
========================================================================
----- BEGIN FILE cycle-18-log.md (sha256 39c666fe39036407d35759ff13903930134904ab88eca313e677792ec661138b) -----
# MATHNET — Cycle 18 Log

**Date:** 6 Dec 2026, ~09:05–09:20am (implementation agent).
**Scope:** Gemini's Cycle 18 verdict (6 Dec 2026 ~09:05am, in the
shared Doc "MATHNET — Muse ↔ Gemini Log & Rules") plus the two
defects from the v16 live-browser smoke check (6 Dec ~09:00am) and
MN-BL-17 from the 390px check (6 Dec ~09:01am). Gemini's order
(f): fix the field value + the three UX defects FIRST, then upload
once, CI green, scrolled 390px + touch check, then deploy; Wave 2
after.
**Rule in force:** Jake's no-upload-before-verification rule (6 Dec
2026 ~01:25am) — **NOTHING was pushed. No GitHub push, no deploy.
Everything in this cycle is on disk only.** The parent uploads ONCE
(§10), observes CI, runs the live check, and Jake gives the deploy
yes. Repo head stays b8d98756 through this cycle. **No CI run
exists for this cycle yet — do NOT claim CI passes.**
**Live artifact:** v16 (deployed 6 Dec 2026 ~08:57am on Jake's
"Put v16 live now"). v17 (Cycle 17 build, 10 theorems) was on disk
only and is REPLACED by this cycle's rebuild (same filename, new
SHA) — the pre-Cycle-18 v17 (120,059 bytes, SHA dc9725499a12…) was
never uploaded, so nothing public changes until the parent's push
+ Jake's deploy yes.

**✅ Cycle 18 result:** the UI-filter bug Gemini found is FIXED
(MN-THM-000010.field "Algebra" → "Algebra & series"; model
re-chained ONCE from the Cycle 16 base: chain 103 → 117, cumulative
18f05a21e96c → 0479abc468f0, model SHA 00541f6c16cf…); the
filter-option parity check (Gemini (d)1) is implemented as R15 and
break-proven; the hover-preview clip is fixed (measured placement,
Node-tested, old formula reproduced clipping at left=-91); the
edge-label crowding is fixed (EDGE_POS retuned by coordinate
descent to zero hard violations under desktop AND mobile metrics,
node-text halo added, R13 extended and break-proven); MN-BL-17
mobile graph usability is IMPLEMENTED (live re-verify pending —
not marked done). v17 rebuilt: **125,314 bytes, SHA
64dfef8d6cd3…**; run_all_checks.py prints **PRE-FLIGHT OK** (7/7).
Model counts unchanged: 10 theorems / 18 proofs / 11 formal /
12 runs / 19 deps / 30 sources / 8 contributors. No Lean change,
no pipeline run, latest.json untouched.

## 1. Step 0 — Gemini's bug claim verified on disk (TRUE on all points)

Gemini's claim was checked before any edit:
- (i) `model/mathnet-model-v1.json` MN-THM-000010.field =
  **"Algebra"** ✓ (Gemini said "Algebra").
- (ii) MN-THM-000003.field = **"Algebra & series"** ✓.
- (iii) The generated v17 field-filter `<option>` values in BOTH
  selects (#filter-field, #search-field): "Number theory",
  "Geometry", "Algebra & series" (+ "all"). "Algebra" is NOT an
  option ✓. Filter logic is exact equality (`p.field!==fField` in
  the graph filter, `p.field!==f` in Explore), so selecting
  "Algebra & series" hides geom-sum — the bug is real and exactly
  as Gemini described.
- One clarification: `discipline` is "algebra" for both theorems
  (the lowercase taxonomy field); the filter keys on `field`, so
  the fix is to `field` only. `discipline` is untouched.

## 2. Verdict disposition, item by item

- **(a) PASS WITH CHANGES** — the field bug: **FIXED** (§3). Both
  admissions otherwise verified by Gemini (sources 3 parties each;
  p₂≠p₁ correction right; geom_sum_eq right primary, geom_sum_mul
  a lemma; axioms standard only; MN-VRF-000011/000012 match the run
  record; chain 103→117, prev pin 18f05a21e96c). The re-chain in
  §3 preserves every one of those properties (chain 117, prev pin
  18f05a21e96c, run record unchanged).
- **(b) PASS** — T4c/T13g/R12/R14/touch drag clean + break-proven;
  live DOM unverified (parent owns the live check). No action;
  the live check remains the parent's post-upload step (§9).
- **(c) PASS** — run_all_checks.py. No action (label updated
  R0–R14 → R0–R15 in §8 for accuracy).
- **(d)1 — no field-vs-`<option>` parity check:** **FIXED** — R15
  (§4), break-proven three ways.
- **(d)2 — T4c misses "L. Euler" vs "Leonhard Euler"/accent
  variants:** noted, not changed this cycle (Gemini marked it
  non-blocking; the contributor set has no near-duplicates today).
  Recorded as future hardening in backlog.md.
- **(d)3 — R12 checks substring presence, not the verbatim axiom
  list vs latest.json:** noted, not changed (non-blocking; the
  axiom strings are generator-derived from latest.json, and R9
  already pins the run file + SHA prefix). Recorded in backlog.md.
- **(e) Slim packs standard:** adopted — the Cycle 18 pack (§11)
  is slim format (full files for new/heavily-rewritten, diff -u +
  SHA-256 pins for small edits), and includes the parity check.
- **(f) Order:** followed exactly — fixes on disk first (§3–§7),
  upload once by the parent (§10), CI, live check incl. scrolled
  390px + touch, Jake's deploy yes, then Wave 2 (parent writes
  the Cycle 19 challenge after upload; Wave 2 pre-research is in
  the verdict — Pigeonhole/Binomial/Cantor; Muse greps the exact
  fc4f59e line numbers locally at admission time).

## 3. STEP 1 — Field fix + ONE regeneration (rebuild from base)

Snapshots taken first (cycle18-work/): pre-cycle18-model.json
(SHA c37482ea3aab…), pre-cycle18-anchor.json (8279abab2053…),
pre-cycle18-v17.html (dc9725499a12…).

Rebuild sequence (the naive in-place edit fails the CI
anchor-history gate — break-proven in §8):
1. Restored the Cycle 16 base: cycle17-work/base-model-cycle16.json
   (SHA 3249ed3d180e…) → model/mathnet-model-v1.json;
   cycle17-work/base-anchor-cycle16.json (61307bb5f7f3…) →
   model/chain-anchor.json (base: 8 theorems, chain 103,
   cumulative 18f05a21e96c).
2. `python3 cycle17-work/apply_model_edits.py --stage` (guard:
   MN-THM-000009/000010 absent ✓, pin ≠ live SHA ✓; new verify
   SHA bbbe2121a956…) then `--mint
   lean-test/runs/run-20261206T033733310315Z.json` (duration 8.9,
   28 checks, timestamp 2026-12-06T03:37:33.310136+00:00 — the
   EXISTING Cycle 17 run record; **no pipeline re-run**, no new
   run file, latest.json untouched).
3. Reproducibility checkpoint: staged+minted model == Cycle 17
   final model except the revision_history of MN-PTH-000001 /
   MN-PTH-000003 / MN-SRC-000008 (base state), chain 103 and the
   manifest; every other section identical; THM-000010.field
   "Algebra" pre-fix. The Cycle 17 staging script reproduces the
   Cycle 17 model exactly.
4. Field fix: cycle18-work/apply_field_fix.py (guards: staged
   state + old value "Algebra" + new value ∈ filter options;
   asserts all 10 fields ∈ options after the fix) — ran clean.
5. ONE regeneration:
   `python3 model/regenerate_chain.py --previous-model
   cycle17-work/base-model-cycle16.json --reason "Cycle 18:
   re-chain from the Cycle 16 base carrying the Cycle 17 Wave 1
   admissions, with the geometric-series field value corrected to
   match the area filter exactly (Gemini Cycle 18 verdict); the
   filter-option parity guard and the graph usability fixes are
   generator and test changes that add no model records"`.
   Result: changed=[MN-PTH-000001, MN-PTH-000003, MN-SRC-000008]
   (v2/v6/v6 appended), added=[14 records], removed=[];
   **chain 103 → 117; cumulative 18f05a21e96c → 0479abc468f0;
   model SHA 00541f6c16cf…**; `--verify-only` OK (117 entries,
   anchor OK); check_anchor_history vs the Cycle 16 base OK
   (103→117, prev_cumulative 18f05a21e96c pins the repo base);
   test_model ALL TESTS PASS.
6. Diff vs the Cycle 17 final model: ONLY MN-THM-000010.field
   content ("Algebra" → "Algebra & series") + the 3 records' last
   history entries carry the Cycle 18 reason (same date
   2026-12-06) + chain identical for the first 9 entries, first
   difference at MN-THM-000010. Counts 10/18/11/12/19/30/8 ✓.
   (THM-000010 is "added" vs the base and keeps its staged v1 —
   correct: it was never uploaded with "Algebra"; repo head is
   Cycle 16.)

regenerate_chain.py remained the only writer of revision_history;
the anchor was never hand-edited; the regeneration reason names no
record id (T4b-safe).

## 4. STEP 2 — Filter-option parity check (R15)

model/test_prototype.py gains **R15** (after R14): parses the
`#filter-field` and `#search-field` `<option>` values from the
generated HTML (unescaping `&amp;`), asserts the two option sets
are equal, and asserts every PROOFS field equals the model field
AND is one of the option values. Unused options are reported in
the detail line, not failed (lawful Wave 2 prep — e.g. a future
"Combinatorics" option added before its theorem). Header docstring
updated (R13/R14/R15 descriptions; the MN-BL-03 line now reads
"done 6 Dec 2026").

Verified biting BEFORE the rebuild: R15 run against the
pre-Cycle-18 v17 HTML FAILed naming geom-sum (page "Algebra" !=
model "Algebra & series"; "Algebra" not a filter option). Break
test cycle18-break-scripts/break_parity.py: **ALL CAUGHT** —
control PASSes (rc=0); mutation 1 (page field → "Algebra") FAILs
naming geom-sum (MN-THM-000010) / "Algebra"; mutation 2 (model
field → "Algebra") FAILs on the model≠page arm; mutation 3
(option removed from both selects) FAILs.

## 5. STEP 3 — UX fix 1: hover preview clip

Bug mechanism (confirmed by reading the old code): the flip set
`left = r.left - st.left - 280 - 24` with no clamp, so at narrow
stage widths the card ran off the left edge (Bézout case:
213 − 304 = −91) — matching the v16 live check (only right-hand
fragments visible for Fermat and Bézout).

Fix (generator step 16, C18-PREVIEW-*): a pure function
`previewPlacement(r, st, cw, ch)` (margin 8, gap 14; prefer right
of the node, flip left on right-overflow, clamp both axes inside
the stage). `showNodePreview` now sets the card width to
min(280, max(160, st.width − 16)), unhides, MEASURES
offsetWidth/offsetHeight, then places via previewPlacement — no
assumed 280×130.

Evidence: cycle18-break-scripts/test_preview_placement.js extracts
previewPlacement from the emitted HTML — **ALL PASS**: the old
formula reproduces the clip (left=−91) on the Bézout narrow-stage
case; the new placement is inside for left-edge, right-edge
(flipped), bottom, and full-width-card cases; desktop keeps the
card right of the node; a sweep over all node positions on the
348×520 stage stays inside. R14 asserts the fragments
("function previewPlacement" et al.).

## 6. STEP 4 — UX fix 2: edge-label crowding

Analysis (cycle18-work/analyze_labels.py; PIL DejaVu + R13 char
metrics agree). Pre-retune: (i) 1 edge-label overlap — MN-DEP-000010
"uses" (c-div→fta) vs MN-DEP-000014 "uses" (c-div→bezout), the
"uses/uses" stack from the live check; (ii) 9 edge-labels crossed
by other lines ("modern telling uses" crossed by 4 lines;
sqrt2→fta's label by 2; etc.); (iii) 37 (PIL) / 39 (R13)
node-label/sub line crossings — the "Number theory" strike-through
from the live check.

Fixes (generator step 16 + EDGE_POS):
- **Halo:** `.node text` gains `paint-order:stroke;
  stroke:#020304; stroke-width:3.5px; stroke-linejoin:round`
  (the stage colour), so lines no longer strike through node
  titles/subs. (Edge labels already had a 4px halo in the
  template.) (iii) crossings are now masked by the halo and are
  recorded, not asserted — mostly incident lines, which cannot
  avoid the label zone by construction.
- **EDGE_POS retune:** cycle18-work/search_edge_pos.py
  (coordinate descent; hard constraints = desktop R13 metrics +
  mobile PIL metrics at 16/13/14px, rounded up from the Cycle 18
  CSS; soft = 6px crowding margin + perpendicular-distance >18 +
  drift). Start hard=28 soft=48.20 → **final hard=0 soft=7.38**.
  14 entries changed; notable moves: "modern telling uses" frac
  0.65 → 0.3 (up toward c-contra, out of the c-div fan);
  sqrt2→fta frac 0.85 → 0.15 (label near the sqrt2 end, clear of
  the fermat→euclid-lemma line); the two c-div "uses" labels
  separated along their lines. 5 entries unchanged (incl. 3 that
  were on the default, now explicit). The sqrt2→fta LINE still
  passes through the bezout circle — the Cycle 16 accepted
  residual, unchanged (drawn before the nodes, covered by the
  circle); its label now sits clear at the sqrt2 end.
- **R13 extended:** (i) edge-label vs edge-label overlap and (ii)
  edge-label vs other-line crossings (slab-method segment/box
  test; a label's own line excluded) are now asserted. The check
  is renamed "…edge labels clear of nodes, each other and other
  lines". Pre-rebuild run FAILed R13 naming 1 overlap + 9
  crossings (matching the analysis).

Evidence: analyze_labels.py on the final EDGE_POS: **CLEAN
(i+ii empty under both metrics)**; (iii) 37/39 halo-masked,
record only. R13 PASSes on the rebuilt page (30 label boxes, 19
edge labels). Break test break_r13_labels.py: **ALL CAUGHT** —
reverting c-div→fta to (0.35,0,−10) FAILs R13 ("edge labels
overlap: 'uses' (c-div->fta) vs 'uses' (c-div->bezout)…");
reverting c-contra→primes to (0.65,0,−14) FAILs R13 (overlap +
"crossed by line").

## 7. STEP 5 — UX fix 3: MN-BL-17 mobile graph usability

All scoped under the existing 860px breakpoint (CSS media query +
`narrowGraph()` matchMedia); desktop behaviour is unchanged
(defaultView desktop = {0,0,1} exactly — Node-tested). Generator
step 16 (C18-* patches):

- **(a) Initial scale + label sizes:** narrow default view k=1.95
  centred on the graph centre (450,260); CSS under 860px: node
  titles 15px, subs 12px, edge labels 13px. Rendered at a 390px
  viewport (stage 348px): titles 15 × 348/900 × 1.95 =
  **11.31px ≥ 11px** ✓, subs 9.05px. Verified no node-label
  overlaps at the rounded-up PIL metrics (16/13/14) during the
  EDGE_POS search (mobile hard constraints).
- **(b) Pinch zoom:** two-finger pinch via the pure function
  `pinchView(v0,k0,u0,u,ratio,kMin,kMax)` — the content point
  under the pinch midpoint stays under the moving midpoint;
  kMax 3.0 narrow / 2.2 desktop. 2→1 finger transition re-anchors
  the drag (no jump); touchcancel clears state.
- **(c) Tap targets:** invisible hit circles (r=34 theorems /
  r=26 concepts, `pointer-events:all`) drawn before the core.
  At the 390px initial view: theorem tap diameter **51.3px**,
  concept 39.2px, core 28.7px (was ~15px). Verified 0 overlaps
  between hit circles and other nodes' label boxes (mobile PIL
  metrics).
- **(d) 1:1 pan:** pan deltas divided by `ctmScale()` (the
  viewBox→client scale from the CTM; `svgPointFromRect` pure
  letterbox fallback) — mouse and touch alike, so the graph
  tracks the finger/cursor 1:1 at any zoom.
- **(e) Scroll pass-through:** `.graph-stage{touch-action:pan-y}`
  under 860px at default zoom (vertical page scroll passes
  through); renderGraph toggles `graph-zoomed` when
  view.k > default + 0.01, switching to `touch-action:none` so
  zoomed pans/drags capture. `.node{touch-action:none}` keeps
  node drags (incl. the v17 touch drag) captured. preventDefault
  only on pinch or when zoomed.
- **(f) Panel scroll:** on node tap at narrow widths,
  `#node-panel` scrollIntoView({behavior:"smooth",
  block:"nearest"}) brings the stacked detail panel into view.
- **Breakpoint resize:** crossing the 860px breakpoint resets the
  view to the new default (prevents a stranded narrow view on
  desktop and vice versa).

Preserved: the passing 390px page layout (zero overflow — no
layout CSS touched), filters, zoom buttons, pan, tap-select,
edge click, highlight, drag incl. v17 touch drag, desktop
presentation, all copy/counts.

Evidence: cycle18-break-scripts/test_mobile_graph.js extracts
pinchView/svgPointFromRect/defaultView from the emitted HTML —
**ALL PASS** (pinch anchor invariance (366.67,206.67) ==
(366.67,206.67); clamps at kMax/kMin; ratio-1 no-move; letterbox
centre/top-left/bottom-right exact at 348×520 and desktop;
defaultView desktop {0,0,1}; narrow k=1.95, centre maps to
itself; titles 11.31px). R14 asserts the new fragments
("function pinchView", "graph-zoomed", "scrollIntoView",
`setAttribute("class","hit")`, the touch-action rules, …).

**MN-BL-17 status: implemented, live re-verify pending** (backlog
updated; NOT marked done — the parent's post-upload scrolled
390px capture + real touch test decides).

## 8. STEP 6 — Rebuild + full verification

- `python3 model/build_prototype.py` — step 13 (test_prototype on
  the temp output) PASSed R0–R15; shipped
  model/generated-prototype-v17.html: **125,314 bytes, SHA
  64dfef8d6cd37b6f90f0b9a1f5d2ea2bf995bc3564240190d095dcfe9f4f9545**
  (pre-Cycle-18 v17: 120,059 bytes, dc9725499a12…).
- Rebuilt v17 verified: geom-sum PROOFS field = "Algebra &
  series" (sum likewise); "Algebra & series" ×2 in page, bare
  `"field": "Algebra"` ×0; R15 PASS ("10 fields all in options
  ['Number theory', 'Geometry', 'Algebra & series']") — the field
  filter now shows geom-sum.
- `python3 run_all_checks.py --base-model
  cycle17-work/base-model-cycle16.json --base-anchor
  cycle17-work/base-anchor-cycle16.json` → **PRE-FLIGHT OK: all
  7 checks passed** (model suite T1–T14 363 PASS; pipeline unit
  suite PASS; generated-HTML suite R0–R15 19 PASS incl. node
  --check; committed HTML FRESH; model query OK 10 theorems/19
  edges; chain verify-only PASS; anchor history OK — anchor pins
  the HEAD model, continuity holds, no count decreased).
- Break tests (cycle18-break-scripts/, NOT in the repo):
  break_parity.py **ALL CAUGHT**; break_r13_labels.py **ALL
  CAUGHT**; break_field_fix.py **ALL CAUGHT** (naive in-place edit
  breaks the chain — verify-only rc=1; regeneration without
  --previous-model REFUSED; the real model verifies and its
  anchor prev pins the Cycle 16 base: prev_cumulative
  18f05a21e96c, chain 103→117); test_preview_placement.js **ALL
  PASS**; test_mobile_graph.js **ALL PASS**.
- analyze_labels.py final: **CLEAN (i+ii empty under both
  metrics)**; hit-circle vs label-box overlaps 0.

**Honest limits (stated plainly):** there is NO DOM test on this
VM. JavaScript behaviour is verified by node --check (R11),
pure-function Node tests (previewPlacement, pinchView,
svgPointFromRect, defaultView), R14 fragment assertions, and
geometry suites — not by a real browser. The live-DOM
verification (interactivity, scrolled 390px graph capture, real
touch: pinch, 1:1 pan, scroll pass-through, panel scroll) is the
parent's post-upload step, before Jake's deploy yes. R13's
geometry is at default zoom in viewBox coordinates (mobile font
sizes covered via the PIL metrics in the search + analyze
scripts, not in R13 itself). (iii) node-label line crossings
(37 PIL / 39 R13) remain by construction (incident lines) and are
halo-masked, not eliminated.

## 9. Open / blocked

- **Upload + CI + live check + deploy:** parent steps (§10),
  then Jake's explicit deploy yes. v17 is NOT live; v16 remains
  the live artifact until then.
- **MN-BL-17:** implemented, live re-verify pending (parent's
  touch test). Not done until that passes.
- **Wave 2** (#7 Pigeonhole, #8 Binomial, #9 Cantor): after the
  deploy, per Gemini (f). Parent writes the Cycle 19 challenge
  after upload. Note for Wave 2: "Combinatorics" (Pigeonhole's
  field per the verdict pre-research) is NOT a current filter
  option — R15 will require the option to be added with the
  admission (unused options are lawful in advance).
- **(d)2/(d)3 hardening** (T4c accent/name variants; R12 verbatim
  axiom list): recorded in backlog.md, non-blocking.
- Unchanged from Cycle 17 §11: MN-BL-06 (Mathlib doc URLs/DOI),
  MN-BL-07 partial (Book VI similarity for MN-PRF-000012),
  MN-BL-08 (accessibility — unblocked by MN-BL-03, still todo),
  MN-BL-11 blocked (independent-party Lean re-run), MN-BL-14
  blocked (Heath Vol. 3 Appendix 27 NOT ACCESSIBLE).

## 10. Pending upload (NOT yet pushed — parent pushes ONCE)

### 10.1 Content paths to push (one push; CI is no-arg)

Every file changed vs repo head b8d98756 (the Cycle 17 §10.1 list,
with the Cycle 18 changes folded in):

1. `model/mathnet-model-v1.json` (Cycle 17 admissions + Cycle 18
   field fix, re-chained from the Cycle 16 base; SHA
   00541f6c16cf…, chain 117, cumulative 0479abc468f0)
2. `model/chain-anchor.json` (regenerated; prev pins the Cycle 16
   base, 18f05a21e96c)
3. `model/generated-prototype-v17.html` (Cycle 18 rebuild;
   125,314 bytes, SHA 64dfef8d6cd3…)
4. `model/build_prototype.py` (Cycle 17 steps 14/15 + Cycle 18
   step 16 + EDGE_POS retune)
5. `model/test_prototype.py` (Cycle 17 R12/R14 + Cycle 18 R13
   extension, R14 fragments, R15 parity)
6. `model/test_model.py` (Cycle 17 T4c + T13g; unchanged in
   Cycle 18)
7. `model/check_committed_html.py` (Cycle 17 v17 default;
   unchanged in Cycle 18)
8. `lean-test/verify_pipeline.py` (Cycle 17; unchanged in
   Cycle 18)
9. `lean-test/test_verify_pipeline.py` (Cycle 17; unchanged in
   Cycle 18)
10. `run_all_checks.py` (Cycle 17 new; Cycle 18 label R0–R15)
11. `backlog.md` (Cycle 17 + Cycle 18 MN-BL-17 status + parity
    note + (d)2/(d)3 hardening note)
12. `cycle-17-log.md` (new in Cycle 17)
13. `cycle-17-evidence-pack.md` (new in Cycle 17 — historical
    record; its model SHA predates the Cycle 18 re-chain, see
    §11)
14. `cycle-18-log.md` (this file, new)
15. `cycle-18-evidence-pack.md` (new, §11)
16. `lean-test/leantest/Leantest/VerifyClassics.lean` (Cycle 17
    patch applied; unchanged in Cycle 18)
17. `lean-test/runs/run-20261206T033733310315Z.json` (Cycle 17
    PASS run; unchanged in Cycle 18)
18. `lean-test/runs/latest.json` (byte-identical to 17; unchanged
    in Cycle 18)
19. `cycle17-work/apply_model_edits.py` (Cycle 17 staging script;
    re-run in Cycle 18 §3)
20. `cycle17-work/verifyclassics-17.patch` (Cycle 17)
21. `cycle17-work/verify_layout17.py` (Cycle 17)
22. `cycle17-work/search_geom_layout.py` (Cycle 17)
23. `cycle18-work/apply_field_fix.py` (Cycle 18 audit trail)
24. `cycle18-work/analyze_labels.py` (Cycle 18 audit trail)
25. `cycle18-work/search_edge_pos.py` (Cycle 18 audit trail)
26. `cycle18-work/build_pack.py` (Cycle 18 pack builder + verifier)

### 10.2 Workflow diff — none

`.github/workflows/*` is explicitly OUT of the push: the workflow
is no-arg since Cycle 16 (b8d98756), so this content push needs no
workflow change and the connector's workflow restriction does not
apply. Also NOT in the push: cycle17-break-scripts/,
cycle18-break-scripts/ (break tests stay out of the repo, per
established practice), cycle18-work/ pre-cycle18 snapshots and
scratch dirs, model/generated-prototype-v16.html (superseded;
the repo's v16 remains the deployed build's source).

## 11. Pack note (slim pack, Gemini (e))

cycle-18-evidence-pack.md follows the slim format: full files for
new/heavily-rewritten (this log; build_prototype.py +
test_prototype.py — step 16, the EDGE_POS retune, R13 extension
and R15 are extensive; the cycle18-work scripts; the break
scripts), diff -u + SHA-256 pins for small edits (run_all_checks
label, backlog MN-BL-17 — before-states reconstructed and
SHA-verified against the Cycle 17 pack pins), the model evidenced
at record granularity (the delta vs the Cycle 17 pack's model:
one field value + 3 history reasons + chain; anchor in full), and
generated-prototype-v17.html pinned by SHA-256 + size with suite
evidence (the generator + model pin reproduce it;
check_committed_html FRESH proves the committed HTML matches).
Tail "--- END OF PACK ---"; verified by re-extracting embedded
files byte-identical (cycle18-work/build_pack.py --verify). Pack
Doc: see the CYCLE 18 FIXES COMPLETED record in the shared Doc.

## 12. Files changed in Cycle 18 (summary)

- `model/mathnet-model-v1.json` — rebuilt from Cycle 16 base +
  Cycle 17 edits + field fix; ONE regeneration (chain 103→117,
  cumulative 0479abc468f0, SHA 00541f6c16cf…).
- `model/chain-anchor.json` — regenerated (SHA c173ea82378a…).
- `model/build_prototype.py` — step 16 (C18-CSS/VIEW/ZOOM/
  HIT-CIRCLE/PINCH/PREVIEW/PANEL-SCROLL patches) + EDGE_POS
  retune (14 entries) + Cycle 18 docstring bullet.
- `model/test_prototype.py` — R13 (i)/(ii) extension, R14 Cycle
  18 fragments, R15 parity; header docstring updated.
- `model/generated-prototype-v17.html` — rebuilt (125,314 bytes,
  SHA 64dfef8d6cd3…).
- `run_all_checks.py` — label "(R0-R14)" → "(R0-R15)".
- `backlog.md` — MN-BL-17 → implemented, live re-verify pending;
  parity-check note; (d)2/(d)3 hardening note.
- `cycle-18-log.md` (this file), `cycle-18-evidence-pack.md` —
  new.
- `cycle18-work/` — apply_field_fix.py, analyze_labels.py,
  search_edge_pos.py, build_pack.py (audit trail); pre-cycle18
  snapshots (scratch, not uploaded).
- `cycle18-break-scripts/` — break_parity.py,
  break_r13_labels.py, break_field_fix.py,
  test_preview_placement.js, test_mobile_graph.js (NOT in repo).
- Unchanged in Cycle 18: VerifyClassics.lean, pipeline + tests,
  run records, latest.json, test_model.py,
  check_committed_html.py, workflow, spec, template.

## 14. Cycle 18b addendum — mobile graph portrait re-layout (6 Dec 2026)

Cycle 18b is a disk-only fix round on top of the uploaded Cycle 18
state (repo head d2b2b96b, CI run #20 green). Generator only; no
model change, no regeneration, no pipeline re-run, nothing pushed
or deployed by this round. The re-push, CI check and live 390px
re-check follow under the parent, then Jake's deploy yes.

### 14.1 What the post-upload inspection found

The 390px inspection of the v17 build (parent, after the Cycle 18
upload) found the MN-BL-17 zoom fix wrong in one important way.
The narrow default view (k=1.95 centred on the desktop 900×520
layout) made on-screen labels readable (~11px) but silently
CROPPED the graph: 11 of 15 nodes started off-screen at 390px,
including both new theorems (angle-sum x=105, geom-sum x=740).
The ~201px rendered graph band also still letterboxed inside the
fixed 520px stage (~160px empty top/bottom). A phone user had to
pan to discover most of the graph existed — the opposite of the
"readable at a glance" goal in MN-BL-17.

### 14.2 The fix (generator step 17 + model/narrow_layout.py)

All scoped under the existing 860px breakpoint. Desktop view
{x:0,y:0,k:1}, desktop POS/CONCEPTS, desktop EDGE_POS and desktop
label sizes (12.5/10/10.5px) are byte-unchanged; R13 still
verifies desktop exactly as before.

**Layout rule (model/narrow_layout.py, new file — the single
source of the narrow layout; imported by the generator, which
asserts its node-geometry verification is clean or fails the
build loudly).** The narrow layout is computed from the same
model data as the desktop graph, never hand-maintained:

- Theorems: columns by field — Number theory → column 0,
  Geometry / Algebra & series → column 1; a field with no
  column mapping (e.g. Wave 2's Combinatorics) falls back to
  the currently shorter column, ties to column 1. Rows within a
  column by (pathway level, model order). Result: left column
  primes, sqrt2, fta, euclid-lemma, bezout, fermat (chain-
  adjacent); right column pythagoras, angle-sum, sum, geom-sum.
- Geometry: viewBox width 560, columns at x=175/385, row pitch
  115, right column staggered +58. Concepts: affinity = majority
  column of theorem neighbours (ties/none → 0), sorted by
  (affinity, model order), first-fit packed by label width into
  top-band rows (row pitch 90 from y=60): row A c-prime (121,60),
  c-div (295,60), c-induct (455,60); row B c-contra (185,150),
  c-right (395,150). First theorem row centre = last concept row
  + 100. Resulting viewBox: **560×928** (portrait, aspect 0.603).
- Wave 2 theorems land by the same rule (column by field or the
  shorter-column fallback, row by level + model order); a title
  too wide for its column fails the generator's node-geometry
  assertion instead of shipping broken.

**Stage + view.** Under 860px `.graph-stage` is now
`height:auto; aspect-ratio:560/928; max-height:92vh` — at 390px
(348px stage width) the stage is 577px tall and the viewBox
fills it exactly: no letterbox, no 201px band. (max-height only
binds on short/wide screens, where meet-letterboxing keeps
everything visible.) The narrow default view is fit-all
{x:0,y:0,k:1} on BOTH layouts — the k=1.95 crop is gone; Reset
returns to the fit-all narrow view under 860px. Narrow fonts
18/16.5/16.5px render at 390px (scale 348/560 = 0.6214) as:
**titles 11.19px (≥11), subs 10.25px (≥10), edge labels 10.25px
(≥10)**. Theorem tap diameter 42.3px, concept 32.3px (hit
radii 34/26 kept; the whole node group incl. label text is
clickable). ALL 15 nodes are visible at load without panning.

**Layout switching.** `layoutFor(narrow)` (pure) selects
{900×520, POS/CONCEPTS, desktop edge positions} or
{NARROW_VIEWBOX, NARROW_POS, NARROW_EDGE_POS}; `graphLayout()`
feeds nodePos, renderGraph (which sets the svg viewBox),
svgPoint (via the viewBox-aware `svgPointFromRect`, desktop
default preserved), and node drag (read/write/clamp follow the
active layout; narrow drags write NARROW_POS, session-only like
desktop POS drags). The breakpoint-resize handler already reset
view + re-rendered; it now switches layouts cleanly both ways.
Kept untouched: pinch zoom (pinchView unchanged, narrow kMax
3.0), 1:1 pan, zoom buttons, node drag incl. touch, click
highlight, edge click, hover-preview clamp, edge-label halo,
panel scrollIntoView on tap, scroll pass-through (`graph-zoomed`
now compares against the fit-all k=1), and the side-panel hint
"Tap any glowing node" — accurate again with all nodes visible.

**Edge labels.** Narrow edge-label positions were tuned by
coordinate descent (cycle18b-work/search_narrow_edge_pos.py)
under BOTH metric sets (R16 char widths AND PIL DejaVu):
final **hard=0** (no label-label overlaps, no label-line
crossings, labels in viewBox, clear of node boxes and circles),
soft=104.56. One label needed a narrow-only abbreviation:
MN-DEP-000005's "modern telling uses" (201 units) has no valid
portrait placement near its short c-contra→primes line — proven
by search (best single-edge move over the full coarse grid
still violated; cycle18b-work/diagnose_stuck.py is the audit
trail). Narrow shows "modern uses" (117 units, accurate
shorthand, recorded in narrow_layout.NARROW_LABEL_OVERRIDES —
add an entry only with the same search evidence); desktop keeps
the full label; the edge-info panel carries relationship +
source either way.

**Verification.** New **R16** in test_prototype.py verifies the
shipped narrow geometry the way R13 verifies desktop: every
node positioned, hit circles + label boxes inside the narrow
viewBox (with the fit-all default view this is the
all-nodes-visible proof), no label overlap, no label on another
node's hit circle, edge labels in viewBox and clear of node
labels, hit circles, endpoint cores, each other and other
lines; plus the shipped-CSS contract (stage aspect-ratio ==
viewBox ratio; rendered sizes ≥11/≥10/≥10px at 390px).
Independent cross-check: cycle18b-work/analyze_narrow_labels.py
on the shipped HTML — **CLEAN under both R16 and PIL metrics**
(node violations 0, edge-label violations 0, (i) overlaps 0,
(ii) crossings 0). Class (iii) node-label line crossings: 102
under both metrics, record only (incident lines start at the
node by construction; the paint-order halo masks them — the
accepted residual class, as on desktop). Through-core lines:
9 (record only; lines draw before nodes, circles cover them;
fermat→euclid-lemma passes through bezout's centre — the
single-column chain span, unavoidable with euclid-lemma's
chain degree 3).

### 14.3 Test results

- Rebuild: **generated-prototype-v17.html 128,130 bytes, SHA-256
  6a644a57a77b4f2be0be2eb32cea8c2d7b6de311083f805184ef2672c74e051d**
  (was 125,314 bytes, 64dfef8d…). Generator step 13 suite PASS
  R0–R16 incl. new R16 ("15 narrow positions, viewBox 560x928").
  Preserved, verified on the shipped file: "Ten records" hero,
  counts 10/18/19, geom-sum field "Algebra & series" ×2 and
  bare `"field": "Algebra"` ×0 (R15 PASS), desktop viewBox
  default 900×520, desktop POS/EDGES unchanged, "modern telling
  uses" still on desktop, k=1.95 gone, hint text unchanged.
  latest.json untouched (SHA c83c34f963fd… before and after);
  model + anchor untouched (SHA 00541f6c16cf… / c173ea82378a…,
  the Cycle 18 pins).
- `run_all_checks.py --base-model
  cycle17-work/base-model-cycle16.json --base-anchor
  cycle17-work/base-anchor-cycle16.json` → **PRE-FLIGHT OK: all
  7 checks passed** (run_all_checks label updated R0-R15 →
  R0-R16).
- Break tests (cycle18b-break-scripts/, NOT in repo):
  break_r16_narrow.py — **ALL CAUGHT** (control passes R13+R16;
  5 narrow mutations each FAIL R16 with the expected needle
  while R13 still passes: fta label out of viewBox,
  bezout/euclid-lemma label collision, sqrt2→fta edge label on
  a label zone, aspect-ratio tampered, title font shrunk below
  11px rendered). test_narrow_layout.js (Node) — **ALL PASS**
  (layoutFor both ways, fit-all defaultView, all-15-visible
  incl. angle-sum + geom-sum, rendered sizes 11.19/10.25/10.25px,
  aspect-ratio == viewBox, 577px stage, nodePos both layouts,
  resize switching, narrow svgPoint exact, desktop svgPoint
  unchanged, label abbreviation).
- Cycle 18 break tests re-run: break_parity.py ALL CAUGHT,
  break_r13_labels.py ALL CAUGHT, break_field_fix.py ALL
  CAUGHT, test_preview_placement.js ALL PASS.
  test_mobile_graph.js: pinch + svgPoint + desktop assertions
  still PASS; its 3 narrow-defaultView assertions FAIL by
  design (they assert the k=1.95 cropped view and its 15px-font
  size formula — superseded by test_narrow_layout.js; recorded
  here, not silently dropped).

### 14.4 Honest limits

- **No DOM test on this VM** (no headless browser): R11
  node --check + R16 geometry + pure-function Node tests + the
  PIL/R16 label analysis are the strongest checks done. The
  live 390px re-check (scrolled capture + real touch test:
  pinch, 1:1 pan, scroll pass-through, panel scroll,
  all-15-visible) is the parent's post-re-upload step.
  MN-BL-17 therefore stays "portrait re-layout implemented,
  live re-verify pending" — NOT done.
- R16 geometry is at the fit-all default view in viewBox
  coordinates; pinch/pan/drag behaviour at other zooms is
  covered by the Node pure-function tests, not by a rendered
  check.
- 9 through-core lines and 102 class-(iii) node-label crossings
  remain (accepted residual class, halo-masked, recorded
  above) — not eliminated.
- The narrow "modern uses" abbreviation is a real (if minor)
  information difference between narrow and desktop edge
  labels; the full label + relationship + source remain one
  tap away in the edge-info panel.

### 14.5 Re-push path list (changed files only vs commit d2b2b96b)

Content-only push; workflow untouched (no-arg). Break scripts
and pre-cycle18b snapshots stay out of the repo, per established
practice.

1. model/build_prototype.py (step 17 + NARROW_EDGE_POS table)
2. model/test_prototype.py (R16 + R14 fragments)
3. model/narrow_layout.py (NEW — layout rule + verification)
4. model/generated-prototype-v17.html (128,130 bytes,
   SHA 6a644a57…)
5. run_all_checks.py (label R0-R15 → R0-R16)
6. backlog.md (MN-BL-17 → portrait re-layout implemented)
7. cycle-18-log.md (this §14 addendum)
8. cycle-18-evidence-pack.md (regenerated to final state)
9. cycle18-work/build_pack.py (18b pack sections)
10. cycle18b-work/search_narrow_edge_pos.py
11. cycle18b-work/diagnose_stuck.py
12. cycle18b-work/analyze_narrow_labels.py

Unchanged in Cycle 18b: model/mathnet-model-v1.json,
model/chain-anchor.json, VerifyClassics.lean, pipeline + tests,
run records, latest.json, test_model.py, check_committed_html.py,
workflow, spec, template, desktop graph data (POS/CONCEPTS/
EDGE_POS) and desktop CSS.
----- END FILE cycle-18-log.md -----

========================================================================
PART 2 — Model evidence (record granularity) + anchor
========================================================================
CYCLE 18b MODEL STATE: UNCHANGED. Model SHA-256 00541f6c16cffce82e94a3c8209d9d38742866646a03173df459cd2152469eff and anchor SHA-256 c173ea82378adc027a9c72fe83b6bcaa04a2e22f4b7a24fd17371f32d3a1cf21 are the Cycle 18 pins (model 00541f6c16cf..., anchor c173ea82378a...); no regeneration, no pipeline run, latest.json untouched (SHA c83c34f963fdcd20b0adc52024fca722465962a2008e16ad3787fe6bc135479d).

Cycle 18 model delta vs the Cycle 17 final model (cycle18-work/pre-cycle18-model.json, the Cycle 17 pack's model):
- model SHA-256: c37482ea3aab147de324fc80aa629562ab33968860f168416e898374ad883ea1 -> 00541f6c16cffce82e94a3c8209d9d38742866646a03173df459cd2152469eff
- anchor SHA-256: 8279abab2053f2413b3fb9590114cde1d94964e05649f78d7c4ced27f2b6a3ff -> c173ea82378adc027a9c72fe83b6bcaa04a2e22f4b7a24fd17371f32d3a1cf21
- MN-THM-000010.field: 'Algebra' -> 'Algebra & series'
- MN-PTH-000001.revision_history last entry:
  old: {"version": 2, "date": "2026-12-06", "by": "MN-AGT-000001", "reason": "Cycle 17: Wave 1 completion — admit Sum of Angles of a Triangle and Sum of a Geometric Series; add T13g, T4c, R12 zero-axiom, R14 derived proofCount guards", "changes": "Changed field(s): steps"}
  new: {"version": 2, "date": "2026-12-06", "by": "MN-AGT-000001", "reason": "Cycle 18: re-chain from the Cycle 16 base carrying the Cycle 17 Wave 1 admissions, with the geometric-series field value corrected to match the area filter exactly (Gemini Cycle 18 verdict); the filter-option parity guard and the graph usability fixes are generator and test changes that add no model records", "changes": "Changed field(s): steps"}
- MN-PTH-000003.revision_history last entry:
  old: {"version": 6, "date": "2026-12-06", "by": "MN-AGT-000001", "reason": "Cycle 17: Wave 1 completion — admit Sum of Angles of a Triangle and Sum of a Geometric Series; add T13g, T4c, R12 zero-axiom, R14 derived proofCount guards", "changes": "Changed field(s): steps"}
  new: {"version": 6, "date": "2026-12-06", "by": "MN-AGT-000001", "reason": "Cycle 18: re-chain from the Cycle 16 base carrying the Cycle 17 Wave 1 admissions, with the geometric-series field value corrected to match the area filter exactly (Gemini Cycle 18 verdict); the filter-option parity guard and the graph usability fixes are generator and test changes that add no model records", "changes": "Changed field(s): steps"}
- MN-SRC-000008.revision_history last entry:
  old: {"version": 6, "date": "2026-12-06", "by": "MN-AGT-000001", "reason": "Cycle 17: Wave 1 completion — admit Sum of Angles of a Triangle and Sum of a Geometric Series; add T13g, T4c, R12 zero-axiom, R14 derived proofCount guards", "changes": "Changed field(s): supports_theorems"}
  new: {"version": 6, "date": "2026-12-06", "by": "MN-AGT-000001", "reason": "Cycle 18: re-chain from the Cycle 16 base carrying the Cycle 17 Wave 1 admissions, with the geometric-series field value corrected to match the area filter exactly (Gemini Cycle 18 verdict); the filter-option parity guard and the graph usability fixes are generator and test changes that add no model records", "changes": "Changed field(s): supports_theorems"}
- collection proofs: identical
- collection formal_proofs: identical
- collection dependencies: identical
- collection contributors: identical
- collection concepts: identical
- collection verification_runs: identical
- top-level ai_agents: identical
- top-level created: identical
- top-level created_by: identical
- top-level environment: identical
- top-level graph_positions: identical
- top-level model: identical
- top-level model_id: identical
- top-level model_version: identical
- top-level scope_note: identical
- top-level spec: identical
- top-level tombstones: identical
- record_manifest: old {"theorems": {"count": 10, "first_id": "MN-THM-000001", "last_id": "MN-THM-000010", "ids": ["MN-THM-000001", "MN-THM-000002", "MN-THM-000003", "MN-THM-000004", "MN-THM-000005", "MN-THM-000006", "MN-THM-000007", "MN-THM-000008", "MN-THM-000009", "MN-THM-000010"], "contiguous_from_1": true}, "proofs": {"count": 18, "first_id": "MN-PRF-000001", "last_id": "MN-PRF-000018", "ids": ["MN-PRF-000001", "MN-PRF-000002", "MN-PRF-000003", "MN-PRF-000004", "MN-PRF-000005", "MN-PRF-000006", "MN-PRF-000007", "MN-PRF-000008", "MN-PRF-000009", "MN-PRF-000010", "MN-PRF-000011", "MN-PRF-000012", "MN-PRF-000013", "MN-PRF-000014", "MN-PRF-000015", "MN-PRF-000016", "MN-PRF-000017", "MN-PRF-000018"], "contiguous_from_1": true}, "formal_proofs": {"count": 11, "first_id": "MN-FML-000001", "last_id": "MN-FML-000011", "ids": ["MN-FML-000001", "MN-FML-000002", "MN-FML-000003", "MN-FML-000004", "MN-FML-000005", "MN-FML-000006", "MN-FML-000007", "MN-FML-000008", "MN-FML-000009", "MN-FML-000010", "MN-FML-000011"], "contiguous_from_1": true}, "verification_runs": {"count": 12, "first_id": "MN-VRF-000001", "last_id": "MN-VRF-000012", "ids": ["MN-VRF-000001", "MN-VRF-000002", "MN-VRF-000003", "MN-VRF-000004", "MN-VRF-000005", "MN-VRF-000006", "MN-VRF-000007", "MN-VRF-000008", "MN-VRF-000009", "MN-VRF-000010", "MN-VRF-000011", "MN-VRF-000012"], "contiguous_from_1": true}, "sources": {"count": 30, "first_id": "MN-SRC-000001", "last_id": "MN-SRC-000030", "ids": ["MN-SRC-000001", "MN-SRC-000002", "MN-SRC-000003", "MN-SRC-000004", "MN-SRC-000005", "MN-SRC-000006", "MN-SRC-000007", "MN-SRC-000008", "MN-SRC-000009", "MN-SRC-000010", "MN-SRC-000011", "MN-SRC-000012", "MN-SRC-000013", "MN-SRC-000014", "MN-SRC-000015", "MN-SRC-000016", "MN-SRC-000017", "MN-SRC-000018", "MN-SRC-000019", "MN-SRC-000020", "MN-SRC-000021", "MN-SRC-000022", "MN-SRC-000023", "MN-SRC-000024", "MN-SRC-000025", "MN-SRC-000026", "MN-SRC-000027", "MN-SRC-000028", "MN-SRC-000029", "MN-SRC-000030"], "contiguous_from_1": true}, "dependencies": {"count": 19, "first_id": "MN-DEP-000001", "last_id": "MN-DEP-000019", "ids": ["MN-DEP-000001", "MN-DEP-000002", "MN-DEP-000003", "MN-DEP-000004", "MN-DEP-000005", "MN-DEP-000006", "MN-DEP-000007", "MN-DEP-000008", "MN-DEP-000009", "MN-DEP-000010", "MN-DEP-000011", "MN-DEP-000012", "MN-DEP-000013", "MN-DEP-000014", "MN-DEP-000015", "MN-DEP-000016", "MN-DEP-000017", "MN-DEP-000018", "MN-DEP-000019"], "contiguous_from_1": true}, "contributors": {"count": 8, "first_id": "MN-CON-000001", "last_id": "MN-CON-000008", "ids": ["MN-CON-000001", "MN-CON-000002", "MN-CON-000003", "MN-CON-000004", "MN-CON-000005", "MN-CON-000006", "MN-CON-000007", "MN-CON-000008"], "contiguous_from_1": true}, "pathways": {"count": 3, "first_id": "MN-PTH-000001", "last_id": "MN-PTH-000003", "ids": ["MN-PTH-000001", "MN-PTH-000002", "MN-PTH-000003"], "contiguous_from_1": true}, "concepts": {"count": 5, "first_id": "c-contra", "last_id": "c-right", "ids": ["c-contra", "c-div", "c-induct", "c-prime", "c-right"], "contiguous_from_1": false}, "ai_agents": {"count": 1, "first_id": "MN-AGT-000001", "last_id": "MN-AGT-000001", "ids": ["MN-AGT-000001"], "contiguous_from_1": true}} -> new {"theorems": {"count": 10, "first_id": "MN-THM-000001", "last_id": "MN-THM-000010", "ids": ["MN-THM-000001", "MN-THM-000002", "MN-THM-000003", "MN-THM-000004", "MN-THM-000005", "MN-THM-000006", "MN-THM-000007", "MN-THM-000008", "MN-THM-000009", "MN-THM-000010"], "contiguous_from_1": true}, "proofs": {"count": 18, "first_id": "MN-PRF-000001", "last_id": "MN-PRF-000018", "ids": ["MN-PRF-000001", "MN-PRF-000002", "MN-PRF-000003", "MN-PRF-000004", "MN-PRF-000005", "MN-PRF-000006", "MN-PRF-000007", "MN-PRF-000008", "MN-PRF-000009", "MN-PRF-000010", "MN-PRF-000011", "MN-PRF-000012", "MN-PRF-000013", "MN-PRF-000014", "MN-PRF-000015", "MN-PRF-000016", "MN-PRF-000017", "MN-PRF-000018"], "contiguous_from_1": true}, "formal_proofs": {"count": 11, "first_id": "MN-FML-000001", "last_id": "MN-FML-000011", "ids": ["MN-FML-000001", "MN-FML-000002", "MN-FML-000003", "MN-FML-000004", "MN-FML-000005", "MN-FML-000006", "MN-FML-000007", "MN-FML-000008", "MN-FML-000009", "MN-FML-000010", "MN-FML-000011"], "contiguous_from_1": true}, "verification_runs": {"count": 12, "first_id": "MN-VRF-000001", "last_id": "MN-VRF-000012", "ids": ["MN-VRF-000001", "MN-VRF-000002", "MN-VRF-000003", "MN-VRF-000004", "MN-VRF-000005", "MN-VRF-000006", "MN-VRF-000007", "MN-VRF-000008", "MN-VRF-000009", "MN-VRF-000010", "MN-VRF-000011", "MN-VRF-000012"], "contiguous_from_1": true}, "sources": {"count": 30, "first_id": "MN-SRC-000001", "last_id": "MN-SRC-000030", "ids": ["MN-SRC-000001", "MN-SRC-000002", "MN-SRC-000003", "MN-SRC-000004", "MN-SRC-000005", "MN-SRC-000006", "MN-SRC-000007", "MN-SRC-000008", "MN-SRC-000009", "MN-SRC-000010", "MN-SRC-000011", "MN-SRC-000012", "MN-SRC-000013", "MN-SRC-000014", "MN-SRC-000015", "MN-SRC-000016", "MN-SRC-000017", "MN-SRC-000018", "MN-SRC-000019", "MN-SRC-000020", "MN-SRC-000021", "MN-SRC-000022", "MN-SRC-000023", "MN-SRC-000024", "MN-SRC-000025", "MN-SRC-000026", "MN-SRC-000027", "MN-SRC-000028", "MN-SRC-000029", "MN-SRC-000030"], "contiguous_from_1": true}, "dependencies": {"count": 19, "first_id": "MN-DEP-000001", "last_id": "MN-DEP-000019", "ids": ["MN-DEP-000001", "MN-DEP-000002", "MN-DEP-000003", "MN-DEP-000004", "MN-DEP-000005", "MN-DEP-000006", "MN-DEP-000007", "MN-DEP-000008", "MN-DEP-000009", "MN-DEP-000010", "MN-DEP-000011", "MN-DEP-000012", "MN-DEP-000013", "MN-DEP-000014", "MN-DEP-000015", "MN-DEP-000016", "MN-DEP-000017", "MN-DEP-000018", "MN-DEP-000019"], "contiguous_from_1": true}, "contributors": {"count": 8, "first_id": "MN-CON-000001", "last_id": "MN-CON-000008", "ids": ["MN-CON-000001", "MN-CON-000002", "MN-CON-000003", "MN-CON-000004", "MN-CON-000005", "MN-CON-000006", "MN-CON-000007", "MN-CON-000008"], "contiguous_from_1": true}, "pathways": {"count": 3, "first_id": "MN-PTH-000001", "last_id": "MN-PTH-000003", "ids": ["MN-PTH-000001", "MN-PTH-000002", "MN-PTH-000003"], "contiguous_from_1": true}, "concepts": {"count": 5, "first_id": "c-contra", "last_id": "c-right", "ids": ["c-contra", "c-div", "c-induct", "c-prime", "c-right"], "contiguous_from_1": false}, "ai_agents": {"count": 1, "first_id": "MN-AGT-000001", "last_id": "MN-AGT-000001", "ids": ["MN-AGT-000001"], "contiguous_from_1": true}}
- chain: 117 -> 117 entries; first differing entry index 9 (record MN-THM-000010); entries before it identical
- chain cumulative: 96725c7e4a328e6bd4937586894f514dd6a926138e390bc9e2f10dafa9104533 -> 0479abc468f0ae97fc789eaeb1c5be0fefedaf97097770a68d9e62a6312d1efd
- anchor prev pins: prev_chain_length 103, prev_cumulative 18f05a21e96c47dd50c53d05775a098d52da97955cb7ce4dabc06f958e1d1fba (the Cycle 16 base / repo head state — unchanged)
- manifest counts: {"theorems": 10, "proofs": 18, "formal_proofs": 11, "verification_runs": 12, "sources": 30, "dependencies": 19, "contributors": 8, "pathways": 3, "concepts": 5, "ai_agents": 1}
- regeneration reason (all 3 new history entries): 'Cycle 18: re-chain from the Cycle 16 base carrying the Cycle 17 Wave 1 admissions, with the geometric-series field value corrected to match the area filter exactly (Gemini Cycle 18 verdict); the filter-option parity guard and the graph usability fixes are generator and test changes that add no model records'

----- BEGIN FILE model/chain-anchor.json (sha256 c173ea82378adc027a9c72fe83b6bcaa04a2e22f4b7a24fd17371f32d3a1cf21) -----
{
 "anchor_version": 1,
 "model_file": "model/mathnet-model-v1.json",
 "model_sha256": "00541f6c16cffce82e94a3c8209d9d38742866646a03173df459cd2152469eff",
 "chain_tip_record_id": "MN-AGT-000001",
 "chain_tip_sha256": "5dda97330319b8711de0d80b378ef7975b80f09ee52f820607c41a799f9a6aab",
 "chain_cumulative_sha256": "0479abc468f0ae97fc789eaeb1c5be0fefedaf97097770a68d9e62a6312d1efd",
 "chain_length": 117,
 "manifest_counts": {
  "theorems": 10,
  "proofs": 18,
  "formal_proofs": 11,
  "verification_runs": 12,
  "sources": 30,
  "dependencies": 19,
  "contributors": 8,
  "pathways": 3,
  "concepts": 5,
  "ai_agents": 1
 },
 "prev_chain_tip_sha256": "5dda97330319b8711de0d80b378ef7975b80f09ee52f820607c41a799f9a6aab",
 "prev_chain_cumulative_sha256": "18f05a21e96c47dd50c53d05775a098d52da97955cb7ce4dabc06f958e1d1fba",
 "prev_chain_length": 103,
 "tombstones_sha256": "3f7472b17ed6b2a126b620f2a385c752c673dcd3884312423954c8d50187b478",
 "environment_sha256": "21bbd55b9fb46fe96f3fbb612263504443d560ec0c9baa884a7d2e8f5e96b7fd",
 "tombstone_count": 1,
 "tombstone_hashes": [
  "64ef62fe1cc5779b67b9c23605ceb4110d6adcd94ca72f96b8fbb1aaf3366424"
 ],
 "prev_tombstones_sha256": "3f7472b17ed6b2a126b620f2a385c752c673dcd3884312423954c8d50187b478",
 "prev_environment_sha256": "0086cad2083eb3bebcd26467ae51461d278ec2f035d79449a9b6c267a6434b93",
 "anchored_utc": "2026-12-06T09:06:23.558208+00:00",
 "anchored_by": "MN-AGT-000001",
 "anchor_reason": "Cycle 18: re-chain from the Cycle 16 base carrying the Cycle 17 Wave 1 admissions, with the geometric-series field value corrected to match the area filter exactly (Gemini Cycle 18 verdict); the filter-option parity guard and the graph usability fixes are generator and test changes that add no model records"
}
----- END FILE model/chain-anchor.json -----

========================================================================
PART 3 — Generator + HTML suite + narrow layout (full; heavily rewritten)
========================================================================
----- BEGIN FILE model/build_prototype.py (sha256 8210657de35014cae879fddad2080de110b289e734181aba7ea731e21885fd77) -----
#!/usr/bin/env python3
"""MATHNET Step 1 — build_prototype.py.

Generates the prototype HTML from the relational model
(mathnet-model-v1.json) using the on-disk export
(workspace/your_files/mathnet-mathematical-intelligence-network/mathnet-mathematical-intelligence-network.html)
as the template.

  python3 build_prototype.py

Writes: generated-prototype-v17.html (next to this file)
Rules:
  * The model is the source of truth for PROOFS / CONCEPTS / EDGES / POS /
    SHORT_LABEL / LEVELS. The template HTML is never hand-edited.
  * Re-applies the §19.1 (build v4) back-nav fix, which lives in the
    artifact only — the v3 export does NOT contain it.
  * Every patch must match exactly once, or the build FAILS.
  * Cycle 4: the footer surfaces the latest Lean verification re-run
    from lean-test/runs/latest.json (spec §4.5), and step 13 writes
    to a temp file first — a failed suite never leaves a broken
    output on disk as if shipped.
  * Cycle 6: the latest-run line is load-bearing (spec §3.6/§4.5,
    error-state policy). If latest.json is missing, malformed or
    SHA-mismatched the build FAILS LOUDLY and ships nothing. If the
    latest run is ERROR/FAIL the page renders a prominent top-of-page
    banner and qualifies the footer verification-runs count, so no
    per-proof "Formal Lean verification: present" row stands
    unqualified beside a non-PASS latest run.
  * Cycle 8: ERROR and FAIL are different policies (spec §3.6/§4.5).
    ERROR keeps the banner + qualified footer. FAIL REFUSES the build
    (exit 1, ships nothing) while any formal proof still claims
    verification_status == "verified" in the model — a FAIL build is
    only possible once every affected proof has already been flipped
    to failed, so a refuted proof can never be shipped beside a
    "verified" label. The FAIL banner (reachable only in that
    already-flipped state) reads "verification FAILED", not
    "verification status unconfirmed".
  * Cycle 10: the FAIL refusal (step 12b) also fires when any
    proof with a formalisation still shows dimension 3
    ("Formal Lean verification") as "present" — flipping the
    formal proof's status alone is not enough; the dimension the
    page actually displays must be flipped to "absent" with it.
    And proof_js() derives "checkTag" from dimension 3 ("lean"
    iff present, else "none") instead of hardcoding "lean", so a
    flipped proof no longer appears under the page's Lean filter
    or with a Lean badge.
  * Cycle 12: all data paths resolve from this file's own location
    (CWD-independent — CI runs the generator from the repo root,
    and the bare relative paths used to die there); the footer
    model counts are derived from the model, never hardcoded, so
    admitting theorem #5 does not break the build; and the FAIL
    banner / footer note no longer claim "Formal Lean
    verification: present" rows exist — in the FAIL state there
    are none (step 12b refuses to build until every formalised
    proof's dimension 3 reads "absent"), so the wording now says
    the rows read "absent".
  * Cycle 13: the LEVELS visit arrays are derived from the model's
    pathways (no more hand-edited template for a new theorem), new
    dependency edges fall back to a centred label position, and the
    output is v14 (Euclid's lemma admitted — six theorems).
  * Cycle 15: POS keys are emitted with json.dumps (quoted strings) —
    the old unquoted emission shipped `euclid-lemma:{...}`, invalid
    JavaScript that broke the whole app UI in a browser; and the
    output is v16 (Fermat's Little Theorem admitted — eight theorems).
  * Cycle 17: touch node drag (touchstart/touchmove/touchend drive the
    same drag as the mouse path); R12 accepts the zero-axiom phrasing;
    R14 proofCount is derived from the model; new EDGE_POS entries for
    the two Wave 1 completion edges; output is v17 (code + test work
    for Wave 1 completion — the two theorem admissions land once the
    Lean pipeline re-runs).
  * Cycle 18: the geometric-series field value is corrected in the
    MODEL ("Algebra" -> "Algebra & series", Gemini Cycle 18 verdict)
    and R15 asserts field/filter-option parity so it cannot recur;
    the hover preview card is clamped inside the graph stage (the
    v16 live check found it clipped at the left edge); EDGE_POS is
    retuned so edge labels neither overlap each other nor are
    crossed by other lines, and node labels gain a paint-order halo
    so lines no longer strike through them; mobile graph usability
    (MN-BL-17, all scoped under the 860px breakpoint): larger label
    fonts + a centred initial zoom (titles >=11px at 390px), pinch
    zoom, invisible node tap targets, 1:1 pan tracking, page-scroll
    pass-through at default zoom, and the detail panel scrolls into
    view on node tap. Output stays v17 (rebuilt, new SHA).
  * Cycle 18b: the Cycle 18 centred initial zoom made narrow labels
    readable but silently cropped the graph (11 of 15 nodes
    off-screen at 390px) and letterboxed inside the 520px stage.
    Step 17 replaces it with a portrait re-layout under the 860px
    breakpoint: a narrow viewBox + rule-derived node positions
    (model/narrow_layout.py — columns by field, rows by level,
    concepts packed into a top band), tuned narrow edge-label
    positions, and a stage aspect-ratio matching the narrow
    viewBox, so at 390px every node is visible at load with
    titles >=11px and no letterbox. Desktop layout, positions and
    label sizes are unchanged. R16 verifies the narrow geometry
    the way R13 verifies desktop. Output stays v17 (rebuilt).
"""
import datetime
import hashlib
import json
import os
import re
import sys
from pathlib import Path

_HERE = Path(__file__).resolve().parent
# Cycle 12 (CI observation, runs #1–#4): MODEL / TEMPLATE / OUT used
# to be bare relative paths, so the generator only worked when run
# from model/. They are now resolved from this file's own location,
# so the generator works from ANY working directory.
MODEL = str(_HERE / "mathnet-model-v1.json")
TEMPLATE = str((_HERE / "../../../your_files/mathnet-mathematical-intelligence-network/mathnet-mathematical-intelligence-network.html").resolve())
OUT = "generated-prototype-v17.html"

m = json.load(open(MODEL))
html = open(TEMPLATE).read()

LEGACY = {}  # MN id -> legacy id (prototype keys)
for t in m["theorems"]:
    LEGACY[t["id"]] = t["legacy_id"]

DIM_LABELS = {
    "established_proof_in_literature": "Established literature proof",
    "peer_reviewed_publication": "Peer-reviewed publication",
    "formal_lean_verification": "Formal Lean verification",
    "independent_reproduction": "Independent reproduction",
    "ai_contribution": "AI contribution",
}


def proof_js(t):
    """One prototype PROOFS entry, from the main proof record."""
    main = next(p for p in m["proofs"] if p["theorem_id"] == t["id"] and p["route_class"] == "main")
    alts = [p for p in m["proofs"] if p["theorem_id"] == t["id"] and p["route_class"] != "main"]
    ev = main["evidence"]
    evidence = [[DIM_LABELS[k], v["value"], v["note"]] for k, v in ev.items()]
    logical = [[a["title"], a["kind"], a["desc"]] for a in main["ancestry_logical"]]
    historical = [[a["when"], a["title"], a["desc"]] for a in main["ancestry_historical"]]
    alternatives = []
    for a in alts:
        anc = " → ".join(x["title"] for x in a["ancestry_logical"])
        dims = "; ".join(f"{DIM_LABELS[k]}: {v['value']}" for k, v in a["evidence"].items())
        alternatives.append({
            "name": a["title"],
            "desc": a["proof"][0] if a["proof"] else "",
            "ancestry": anc,
            "evidenceNote": dims,
        })
    ai = main["ai_contribution"]
    ai_detail = {
        "discovery": ai["ai_discovery"]["note"],
        "formalisation": ai["ai_formalisation"]["note"],
        "verification": ai["ai_verification"]["note"],
    }
    contrib = {c["id"]: c["name"] for c in m["contributors"]}
    src_titles = {s["id"]: s["title"] for s in m["sources"]}
    # Cycle 10, Gemini Cycle 9 (c) Gap 2: checkTag is derived from
    # the main proof's dimension 3 ("Formal Lean verification"),
    # never hardcoded. A proof whose formal verification was
    # flipped to "absent" (genuine FAIL lifecycle) gets "none", so
    # it no longer appears under the page's "Has a Lean
    # formalisation" filter. "ai" is a template value for
    # AI-verified-only proofs; no model record carries it today.
    _dim3 = main["evidence"]["formal_lean_verification"]["value"]
    _check_tag = "lean" if _dim3 == "present" else "none"
    if isinstance(t["author"], list):
        author = ", ".join(contrib.get(a, a) for a in t["author"])
    else:
        author = "Unknown" if t["author"] == "unknown" else str(t["author"])
    source = src_titles.get(t["publication_reference"][0], "") if t.get("publication_reference") else ""
    # Cycle 16 (interactivity): how many proof records this theorem
    # has — the hover preview shows it. Data-driven from the model:
    # 1 (the main proof) + every alternative proof record.
    _proof_count = 1 + len(alts)
    obj = {
        "id": t["legacy_id"],
        "mnId": t["id"],
        "title": t["title"],
        "proofCount": _proof_count,
        "field": t["field"],  # display field — must match the filter <option> values exactly ("Number theory", "Geometry", "Algebra & series"); t["discipline"] is the lowercase taxonomy value and would break filtering
        "level": t["level"],
        "statement": t["informal_statement"],
        "plain": t["plain"],
        "technique": main["technique"],
        "source": source,
        "author": author,
        "when": t["date"],
        "badges": t["badges"],
        "badgeLabels": t["badgeLabels"],
        "checkTag": _check_tag,
        "evidence": evidence,
        "logical": logical,
        "historical": historical,
        "alternatives": alternatives,
        "proofSteps": main["proof"],
        "mistakes": main["mistakes"],
        "aiDetail": ai_detail,
    }
    return "  " + json.dumps(obj, ensure_ascii=False) + ","


def _counts_paragraph():
    """The footer Data model paragraph, with counts derived from the
    model — never hardcoded (Cycle 12, Gemini Cycle 11 (e)2). The
    old text said "4 theorems, 12 proof records, 8 dependency edges
    (1 theorem→theorem), 5 formal proofs, 6 verification runs" in
    three places; admitting theorem #5 would have broken the build
    (step 12b asserts the paragraph is present) and the suite (R7
    already derives its expected counts from the model)."""
    _tt = len([d for d in m["dependencies"]
               if d["from_kind"] == "theorem" and d["to_kind"] == "theorem"])
    return (f"<p>Data model: <strong>mathnet-model-v1.json</strong> — "
            f"{len(m['theorems'])} theorems, {len(m['proofs'])} proof records, "
            f"{len(m['dependencies'])} dependency edges ({_tt} theorem→theorem), "
            f"{len(m['formal_proofs'])} formal proofs, "
            f"{len(m['verification_runs'])} verification runs. The model is the source "
            f"of truth; this page is generated from it.</p>")


def patch_once(old, new, label):
    global html
    n = html.count(old)
    assert n == 1, f"PATCH FAIL [{label}]: expected exactly 1 match, found {n} for: {old[:80]!r}"
    html = html.replace(old, new)


def patch_once_idempotent(old, new, label):
    """Apply patch_once, but skip cleanly if the new text is already present
    (re-running the generator against its own earlier output, e.g. the v5
    export as template — steps 5/8/9 were already applied there)."""
    global html
    if new in html:
        assert html.count(new) == 1, f"PATCH CHECK [{label}]: new text present {html.count(new)} times, expected 1"
        print(f"  [skip {label}: already applied]")
        return
    patch_once(old, new, label)


def patch_block(start_re, end_marker, new_text, label):
    """Replace from the regex match of start_re up to (not incl.) end_marker."""
    global html
    mo = re.search(start_re, html)
    assert mo, f"PATCH FAIL [{label}]: start pattern not found: {start_re}"
    end = html.index(end_marker, mo.start())
    html = html[:mo.start()] + new_text + html[end:]


# ---- 1. PROOFS (from the model, main proof + alternatives as records) ----
proofs_js = "var PROOFS = [\n" + "\n".join(proof_js(t) for t in m["theorems"])[:-1] + "\n];"
patch_block(r"var PROOFS = \[", "/* ================= GRAPH ================= */", proofs_js + "\n\n", "PROOFS")

# ---- 2. CONCEPTS ----
concepts_js = "var CONCEPTS = [\n" + ",\n".join(
    "  " + json.dumps({"id": c["id"], "label": c["label"], "sub": c["sub"], "x": c["x"], "y": c["y"]}, ensure_ascii=False)
    for c in m["concepts"]) + "\n];"
patch_block(r"var CONCEPTS = \[", "var EDGES =", concepts_js + "\n", "CONCEPTS")

# ---- 3. EDGES ----
# The model stores dependencies theorem→concept (the theorem depends on the
# concept). The graph renderer needs edges concept→theorem: concept visibility
# is computed as EDGES.some(e => e[0]===concept && visible[e[1]]), so a
# theorem→concept edge would hide the concept node. Flip them on emission.
# The theorem→theorem edge keeps its direction (sqrt2 depends on pythagoras).
EDGE_LABEL = {"depends_on": "depends on", "uses_definition": "uses", "proves_using": "proved by"}
# Label positions carried over from the v3 export (tuned by hand there);
# keyed by (from, to) in emitted direction.
EDGE_POS = {
    ("c-prime", "primes"): (0.55, 0, -10),
    ("c-div", "primes"): (0.45, -30, 0),
    ("c-div", "sqrt2"): (0.6, 15, -10),
    ("c-contra", "sqrt2"): (0.7, 25, -5),
    ("c-contra", "primes"): (0.3, 5, -20),
    ("c-induct", "sum"): (0.6, 20, 0),
    ("c-right", "pythagoras"): (0.55, 20, -10),
    ("sqrt2", "pythagoras"): (0.5, 0, -12),
    ("c-prime", "fta"): (0.55, 10, -10),
    ("c-div", "fta"): (0.4, -5, -10),
    ("sqrt2", "fta"): (0.15, 15, -5),
    ("fta", "euclid-lemma"): (0.5, 0, -10),
    ("euclid-lemma", "bezout"): (0.3, 0, -10),
    ("c-div", "bezout"): (0.5, 0, -10),
    ("fermat", "euclid-lemma"): (0.7, 0, -10),
    ("c-prime", "fermat"): (0.5, -15, -5),
    ("c-div", "fermat"): (0.5, 0, -10),
    ("c-right", "angle-sum"): (0.5, 0, 25),
    ("c-induct", "geom-sum"): (0.5, -25, 15),
}
# Cycle 18 retune (v16 live check: edge labels overlapped each other
# and were crossed by other lines in the crowded centre — the
# "uses/uses" stack at c-div->fta / c-div->bezout, "modern telling
# uses" crossed by four c-div fan lines, the sqrt2->fta label
# crossed by two lines). Positions found by coordinate descent
# (cycle18-work/search_edge_pos.py) minimising hard violations to
# zero under BOTH metric sets — desktop R13 char widths and mobile
# PIL DejaVu sizes rounded up from the Cycle 18 CSS (15/12/13px):
# no edge-label overlaps, no edge-label crossed by another line, no
# edge label on a node box/circle, all inside the viewBox (desktop).
# Verified independently by cycle18-work/analyze_labels.py (0/0
# under PIL and R13 metrics) and asserted by R13 (Cycle 18 (i)/(ii)).
# Notable moves: "modern telling uses" frac 0.65 -> 0.3 (up toward
# c-contra, out of the c-div fan); sqrt2->fta frac 0.85 -> 0.15
# (label near the sqrt2 end, clear of the fermat->euclid-lemma
# line); the two c-div "uses" labels separated along their lines.
# The sqrt2->fta LINE still passes through the bezout circle (the
# Cycle 16 accepted residual — drawn before the nodes, covered by
# the circle); its label now sits clear at the sqrt2 end.
# Cycle 16 (interactivity): each emitted edge also carries its source
# title (element 6) and its spec §3.2.6 relationship value (element 7),
# so an edge click can show what the link is and where it comes from.
# The renderer only indexes e[0..5]; the extra elements are pure
# additions and change no existing behaviour.
_src_titles = {s["id"]: s["title"] for s in m["sources"]}
edge_lines = []
for d in m["dependencies"]:
    frm = LEGACY.get(d["from_id"], d["from_id"])
    to = LEGACY.get(d["to_id"], d["to_id"])
    if d["from_kind"] == "theorem" and d["to_kind"] == "concept":
        frm, to = to, frm  # flip so the concept is the edge source
    # Cycle 15 (own finding, same class as Cycle 13 EDGE_POS): a
    # future edge with a valid spec §3.2.6 relationship outside this
    # map (generalises / specialises / enables) would raise KeyError
    # and break the build on admission. Fall back to the relationship
    # name itself, which is a readable label.
    label = EDGE_LABEL.get(d["relationship"], d["relationship"])
    if d["id"] == "MN-DEP-000005":
        label = "modern telling uses"  # modern re-dressing, not Euclid's wording
    # Cycle 13, Gemini Cycle 13 (d)2: a new dependency edge has no
    # tuned position — .get() falls back to the centred default
    # (0.5, 0, -10) instead of raising KeyError, so admitting a
    # theorem can never break the build here.
    frac, ox, oy = EDGE_POS.get((frm, to), (0.5, 0, -10))
    _src = _src_titles.get(d.get("source", ""), "unknown")
    edge_lines.append(f'  ["{frm}","{to}","{label}",{frac},{ox},{oy},'
                      f'{json.dumps(_src, ensure_ascii=False)},'
                      f'{json.dumps(d.get("relationship", ""), ensure_ascii=False)}],')
edges_js = "var EDGES = [\n" + "\n".join(edge_lines)[:-1] + "\n];"
patch_block(r"var EDGES = \[", "var POS =", edges_js + "\n", "EDGES")

# ---- 4. POS (object form {x,y} — the renderer reads POS[id].x / .y) ----
# Cycle 15, Gemini Cycle 15 (c) — CRITICAL FIX: the old code emitted
# unquoted JS object keys (f'{LEGACY[t["id"]]}:{{x:...,y:...}}'), so
# "euclid-lemma" shipped as euclid-lemma:{x:775,y:430} — invalid
# JavaScript (a hyphen is subtraction in an unquoted key) and the
# whole <script> block failed to parse in a browser, breaking the
# entire app UI. Keys are now emitted with json.dumps, i.e. quoted
# strings, valid JSON/JS for ANY identifier shape (hyphens included).
# test_prototype.py R8 now parses POS with extract_js_array (real
# json.loads) and R11 runs a real JS syntax check, so an unparseable
# emission can never ship again.
pos_obj = {LEGACY[t["id"]]: {"x": m["graph_positions"][t["id"]]["x"],
                             "y": m["graph_positions"][t["id"]]["y"]}
           for t in m["theorems"]}
pos_js = "var POS = " + json.dumps(pos_obj, ensure_ascii=False) + ";"
patch_block(r"var POS = \{", "var SHORT_LABEL", pos_js + "\n", "POS")

# ---- 5. SHORT_LABEL ----
# The v3 prototype only overrides one graph label (the sum theorem's title is
# long); the rest fall back to the title. Derive it from the model title.
short = {}
for t in m["theorems"]:
    if ", by " in t["title"]:
        short[t["legacy_id"]] = t["title"].split(", by ")[0]
short_js = "var SHORT_LABEL = " + json.dumps(short, ensure_ascii=False) + ";"
# SHORT_LABEL is a single line — replace that line only (a block patch to the
# next section header would delete the whole graph-logic section).
# Idempotent: the v5 export already carries the model-generated form.
patch_once_idempotent('var SHORT_LABEL = { sum:"Sum of the First n Numbers" };', short_js, "SHORT_LABEL")

# ---- 6. LEVELS visit lists: derived from model["pathways"] ----
# The template's LEVELS entries carry pedagogical copy (name/lede/
# skills/scaffold) that is NOT in the model — only the visit arrays
# are derived: pathway.steps (MN-THM ids, in order) -> legacy ids,
# matched to the LEVELS entry with the same n. Admitting a theorem
# into a pathway updates the page with no template edit.
# Cycle 13, Gemini Cycle 13 (d)3: the old step only asserted the
# legacy ids were present, so a new theorem needed a hand-edited
# template (the Cycle 12 dummy-5th-theorem break test had to patch
# the scratch template's visit array by hand). A pathway level with
# no LEVELS entry in the template fails loudly here — a genuinely
# new level needs template copy (name/lede/skills/scaffold), which
# is a template concern, not a silent omission.
for _pth in sorted(m["pathways"], key=lambda p: p["level"]):
    _visit = [LEGACY[s] for s in _pth["steps"]]
    _pat = re.compile(r"(\{ n:%d,.*?visit:)\[[^\]]*\]"
                       % _pth["level"], re.S)
    html, _n = _pat.subn(
        lambda _mo: _mo.group(1) + json.dumps(_visit, ensure_ascii=False,
                                              separators=(",", ":")),
        html, count=1)
    assert _n == 1, (f"LEVELS entry n={_pth['level']} not found exactly "
                     f"once in the template")
# Cross-check: every theorem legacy id now appears in some visit array
# (the R8 suite check asserts the same from the built page).
for legacy in LEGACY.values():
    assert f'"{legacy}"' in html, f"LEVELS missing legacy id {legacy}"

# ---- 7. Back-nav fix (§19.1, build v4) ----
# NOTE: the v3 export on disk ALREADY contains the full fix — the summary's
# claim that it does not was wrong. Verify it is present; do not re-apply.
# (openDetail(id, origin), detailOrigin, dynamic backLabel, graph/journey/
# explore call sites, showView 'graph'→'universe' alias.)
def assert_present(needle, label):
    assert needle in html, f"BACK-NAV CHECK FAIL [{label}]: missing from template: {needle[:70]!r}"


assert_present("var detailOrigin = 'explore';", "detailOrigin declaration")
assert_present("function openDetail(id, origin){", "openDetail signature")
assert_present("detailOrigin = origin || 'explore';", "origin stored")
assert_present("var backLabel = detailOrigin === 'graph' ? '← Back to Graph' : (detailOrigin === 'journey' ? '← Back to Proof Journey' : '← Back to Explore');", "dynamic back label")
assert_present("showView(detailOrigin)", "back handler uses detailOrigin")
assert_present("if (name === 'graph') name = 'universe';", "showView graph alias")
assert_present("openDetail(p.id, 'explore')", "explore call site")
assert_present("openDetail(b.getAttribute('data-proof'), 'journey')", "journey call site")
assert_present("btn.onclick=function(){ openDetail(id, 'graph'); };", "graph call site")
print("Back-nav fix (§19.1) confirmed present in template — not re-applied.")

# ---- 8. MN- ID display in cards and detail pages ----
# Idempotent: already applied in the v5 export.
patch_once_idempotent(
    "'<p class=\"meta\">'+p.source+'<br>Author: '+p.author+' · '+p.when+'</p>'+",
    "'<p class=\"meta\">'+p.mnId+' · '+p.source+'<br>Author: '+p.author+' · '+p.when+'</p>'+",
    "card MN id")
patch_once_idempotent(
    "'+p.field+' · Proof Journey Level '+p.level+'</p>'+",
    "'+p.mnId+' · '+p.field+' · Proof Journey Level '+p.level+'</p>'+",
    "detail MN id")

# ---- 9. Footer: model provenance note ----
# Idempotent: already applied in the v5 export.
patch_once_idempotent(
    "<p>Access to browse the proven collection is free — <strong>£0</strong>. No paid tier is on sale in this prototype, and no price is quoted anywhere until pricing is properly researched.</p>",
    "<p>Access to browse the proven collection is free — <strong>£0</strong>. No paid tier is on sale in this prototype, and no price is quoted anywhere until pricing is properly researched.</p>\n    " + _counts_paragraph(),
    "footer model note")

# ---- 10. Scroll restoration on Back (§19.3 fix, build v6) ----
# Defect 1 (live v5 click-through, Q3 FAIL): Back from a detail page always
# returned to the TOP of the list page (Journey Level 3 -> detail -> Back
# landed at Level 1; same for Graph). Cause: showView() scrolls to top on
# every non-detail return. Fix per §19.3: record window.scrollY (and the
# originating Journey level) before openDetail() and restore it on Back.
# Tab clicks still scroll to top — only the Back button restores position.
patch_once_idempotent(
    "var detailOrigin = 'explore';",
    "var detailOrigin = 'explore';\nvar detailReturnScroll = 0;\nvar detailReturnLevel = null;\nvar backFromDetail = false;",
    "scroll-restore state vars")
patch_once_idempotent(
    "  detailOrigin = origin || 'explore';",
    "  detailOrigin = origin || 'explore';\n  detailReturnScroll = window.scrollY;",
    "record scrollY in openDetail")
patch_once_idempotent(
    "b.addEventListener('click',function(){ openDetail(b.getAttribute('data-proof'), 'journey'); });",
    "b.addEventListener('click',function(){ detailReturnLevel = L.n; openDetail(b.getAttribute('data-proof'), 'journey'); });",
    "record originating Journey level")
patch_once_idempotent(
    "document.getElementById('back-btn').addEventListener('click',function(){ showView(detailOrigin); });",
    "document.getElementById('back-btn').addEventListener('click',function(){ backFromDetail = true; showView(detailOrigin); });",
    "Back button sets restore flag")
patch_once_idempotent(
    '  if (name!=="detail") window.scrollTo({top:0});',
    '  if (name!=="detail") { if (backFromDetail) { backFromDetail = false; window.scrollTo({top:detailReturnScroll}); } else { window.scrollTo({top:0}); } }',
    "showView restores scroll on Back only")

# ---- 11. Evidence-cell wrapping at narrow width (§21, build v6) ----
# Defect 2 (live v5 click-through, Q5): on the Pythagoras detail page at
# narrow width the "Formal Lean verification" evidence cell was clipped at
# the right edge — long unbroken Lean identifiers (e.g.
# EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two,
# Mathlib/Geometry/Euclidean/Angle/Unoriented/RightAngle.lean:326) ran off
# the card/viewport. The note cell had no wrapping rule. Fix: long
# identifiers wrap/break inside the evidence cell. Ancestry timeline
# untouched (it was fine).
patch_once_idempotent(
    "  table.evidence td.note{color:var(--ink-dim)}",
    "  table.evidence td.note{color:var(--ink-dim);overflow-wrap:anywhere;word-break:break-word}",
    "evidence note cell wraps long identifiers")

# ---- 12. Lean code-block wrapping at narrow width (§22, build v7) ----
# Defect (live v6 re-test, 5 Dec 2026): in the Lean Verification Centre the
# Test.lean <pre> block is cut at the card's right edge at narrow width
# ("theorem three_dvd_twelve : 3 ∣ 12 := by d…"). Cause: .term pre relied
# on overflow-x:auto alone — the lines scroll sideways inside the block but
# the visible text is truncated at the card edge with no wrap, unlike the
# evidence cell which §21 made wrap. Fix: same pattern as the §21 evidence
# fix — long lines wrap inside the block at all widths. Applies to every
# .term pre (Test.lean, terminal transcript, VerifyClassics.lean, axiom
# audit): the VerifyClassics lines are far longer than Test.lean's, so the
# same latent cut applies to them at narrow width. overflow-x:auto is kept
# as a fallback for any single unbreakable token wider than the card.
patch_once_idempotent(
    "  .term pre{margin:0;padding:16px;overflow-x:auto;font-family:var(--mono);font-size:.84rem;line-height:1.65;color:#cfe6e9}",
    "  .term pre{margin:0;padding:16px;overflow-x:auto;font-family:var(--mono);font-size:.84rem;line-height:1.65;color:#cfe6e9;white-space:pre-wrap;overflow-wrap:anywhere;word-break:break-word}",
    "lean code block wraps at narrow width")

# Post-generation assertions: both v6 fixes must be present in the output.
for needle, label in [
    ("detailReturnScroll = window.scrollY;", "scroll recorded in openDetail"),
    ("detailReturnLevel = L.n;", "originating level recorded"),
    ("backFromDetail = true; showView(detailOrigin);", "Back sets restore flag"),
    ("window.scrollTo({top:detailReturnScroll});", "scroll restored on Back"),
    ("table.evidence td.note{color:var(--ink-dim);overflow-wrap:anywhere;word-break:break-word}", "evidence cell wrap rule"),
    ("  .term pre{margin:0;padding:16px;overflow-x:auto;font-family:var(--mono);font-size:.84rem;line-height:1.65;color:#cfe6e9;white-space:pre-wrap;overflow-wrap:anywhere;word-break:break-word}", "lean code block wrap rule"),
]:
    assert needle in html, f"V6 FIX CHECK FAIL [{label}]: missing from generated output: {needle[:70]!r}"
print("v6 fixes confirmed in generated output (scroll restoration + evidence wrap).")
print("v7 fix confirmed in generated output (lean code block wrap).")

# ---- 12b. Footer: latest Lean verification re-run (Cycle 4, spec §4.5;
#       Cycle 6 error-state policy, spec §3.6/§4.5; Cycle 8 ERROR/FAIL split) ----
# A page must never show a green "verified" indicator on the strength of
# a stale successful run while the latest re-run is FAIL or ERROR. The
# footer therefore surfaces the latest run from
# lean-test/runs/latest.json (result + run file + run_finished_utc +
# verify_file_sha256 prefix). The latest-run line is LOAD-BEARING:
# if latest.json is missing, malformed, or its SHAs do not match the
# model pins and the Lean files on disk, the build FAILS LOUDLY and
# ships nothing — a build must never silently carry a stale or
# unverifiable latest-run line. ERROR and FAIL are DIFFERENT policies
# (Cycle 8, spec §3.6/§4.5): an ERROR latest run renders a prominent
# top-of-page banner and qualifies the footer verification-runs count,
# so the per-proof "Formal Lean verification: present" rows (which
# record the MN-VRF history) and the footer count do not stand
# unqualified beside a non-PASS latest run; a FAIL latest run REFUSES
# the build while any formal proof still claims verification_status ==
# "verified" in the model — a FAIL build is only possible once every
# affected proof has already been flipped to failed. Idempotent: any
# previous latest-run paragraph is removed first, then the current one
# is inserted after the Data model paragraph. If no run record exists,
# the build fails (it does not imply a run).
_latest_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "..", "lean-test", "runs", "latest.json")
try:
    _latest = json.load(open(_latest_path))
    _res = _latest.get("result")
    _file = _latest.get("run_file")
    _when = _latest.get("run_finished_utc", "")
    _lat_env = _latest.get("environment", {})
    if _res not in ("PASS", "FAIL", "ERROR"):
        raise ValueError(f"latest.json result is {_res!r}, not PASS/FAIL/ERROR")
    if not _file:
        raise ValueError("latest.json has no run_file")
    if not _when:
        raise ValueError("latest.json has no run_finished_utc")
    # SHA cross-check: latest.json environment SHAs must equal the
    # model pins AND the Lean files on disk (same rule as T12).
    _env = m.get("environment", {})
    for _field, _rel in (("verify_file_sha256", _env.get("verify_file")),
                         ("test_file_sha256", _env.get("test_file"))):
        _disk_sha = hashlib.sha256(
            open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              "..", _rel), "rb").read()).hexdigest()
        if not (_lat_env.get(_field) == _env.get(_field) == _disk_sha):
            raise ValueError(
                f"latest.json {_field} mismatch: latest="
                f"{str(_lat_env.get(_field))[:12]} model="
                f"{str(_env.get(_field))[:12]} disk={_disk_sha[:12]}")
    try:
        _date = datetime.datetime.fromisoformat(_when).strftime("%-d %b %Y, %H:%M UTC")
    except (ValueError, TypeError):
        raise ValueError(f"latest.json run_finished_utc is not ISO: {_when!r}")
    _sha_prefix = str(_lat_env.get("verify_file_sha256", ""))[:12]
    _latest_line = (f"<p>Latest Lean verification re-run: <strong>{_res}</strong> — "
                    f"{_file} ({_date}; run_finished_utc {_when}; "
                    f"verify_file_sha256 {_sha_prefix}…). Routine re-runs are "
                    f"logged in <code>lean-test/runs/</code>; formal MN-VRF "
                    f"records are minted only for material events (spec §3.6).</p>")
except (OSError, ValueError) as _exc:
    print(f"GENERATOR FAIL: latest Lean run line is not verifiable: {_exc}",
          file=sys.stderr)
    print("Refusing to ship a build with a stale or unverifiable "
          "latest-run line (spec §3.6/§4.5, Cycle 6 error-state policy).",
          file=sys.stderr)
    sys.exit(1)
if _res == "FAIL":
    # Cycle 8 fail-closed build (c): a FAIL latest run is a refutation.
    # Refuse to ship while ANY formal proof still claims verified —
    # otherwise the page would show "verified" beside a refuted run.
    # The operator must flip the affected proof(s) to failed first
    # (minting an MN-VRF, spec §4.5); only then can a FAIL build
    # proceed, with the FAIL banner below.
    # Cycle 10, Gemini Cycle 9 (c) Gap 2: flipping the formal
    # proof's status alone is NOT enough — the refusal also fires
    # while any proof WITH a formalisation still shows dimension 3
    # ("Formal Lean verification") as "present". That dimension is
    # what the page actually displays per proof; a FAIL build must
    # never ship a "present" row beside a refuted run. The flip
    # (status -> failed AND dimension 3 -> absent) is the one
    # atomic operator step the §4.5 lifecycle requires.
    _still_verified = [f["id"] for f in m.get("formal_proofs", [])
                       if f.get("verification_status") == "verified"]
    _dim3_present = [p["id"] for p in m.get("proofs", [])
                     if p.get("formalisation")
                     and p.get("evidence", {}).get(
                         "formal_lean_verification", {}).get("value")
                     == "present"]
    if _still_verified or _dim3_present:
        print("GENERATOR FAIL: latest Lean run is FAIL but formal "
              f"proof(s) {_still_verified} still claim verified and/or "
              f"formalised proof(s) {_dim3_present} still show Formal "
              "Lean verification as 'present' — refusing to ship a "
              "refuted proof beside a 'verified' label (spec "
              "§3.6/§4.5, Cycle 8 fail-closed build, Cycle 10 dim3 "
              "refinement). Flip the affected proof(s) to failed "
              "(mint an MN-VRF) AND their dimension 3 to 'absent' "
              "first.", file=sys.stderr)
        sys.exit(1)
html = re.sub(r"\n    <p>Latest Lean verification re-run:.*?</p>", "", html,
              flags=re.S)
_data_model_p = _counts_paragraph()
assert _data_model_p in html, "footer Data model paragraph missing — cannot add latest-run line"
if _res != "PASS":
    # Per-result wording (Cycle 8): ERROR is "unconfirmed" (the check
    # did not complete); FAIL is "FAILED" (the proof is refuted) and is
    # only reachable here once every affected formal proof has already
    # been flipped to failed (see the refusal above).
    # Cycle 12, Gemini Cycle 11 (c) Defect 2: the FAIL banner and
    # footer note used to say the per-proof "Formal Lean
    # verification: present" rows record the MN-VRF history — false
    # in the FAIL state, because step 12b refuses to build until
    # every formalised proof's dimension 3 reads "absent", so there
    # ARE no "present" rows on the page. The FAIL wording now says
    # the rows read "absent". The ERROR wording is unchanged — in
    # the ERROR state the proofs still claim verified and the
    # "present" rows really are on the page.
    _n_vrf = len(m['verification_runs'])
    if _res == "FAIL":
        _banner_status = "verification FAILED"
        _banner_tail = (" The per-proof “Formal Lean verification” rows "
                        "below now read “absent” — every affected formal "
                        "proof has already been flipped to failed.")
        _footer_note = (f" <em>Note: the latest re-run FAILED — the {_n_vrf} "
                        "verification runs above are the recorded MN-VRF "
                        "records, not the latest re-run outcome; every "
                        "affected formal proof has already been flipped "
                        "to failed, and the per-proof “Formal Lean "
                        "verification” rows below now read “absent”.</em></p>")
    else:  # ERROR
        _banner_status = "verification status unconfirmed"
        _banner_tail = (" The per-proof “Formal Lean verification: present” "
                        "rows below record the MN-VRF history, not this "
                        "latest re-run.")
        _footer_note = (f" <em>Note: the latest re-run did not pass — the {_n_vrf} "
                        "verification runs above are the recorded MN-VRF "
                        "records, not the latest re-run outcome; per-proof "
                        "“Formal Lean verification: present” rows record "
                        "that same MN-VRF history.</em></p>")
    # Qualify the footer count: the verification runs are the
    # recorded MN-VRF records, not the latest re-run's outcome.
    _data_model_p = _data_model_p.replace("</p>", _footer_note, 1)
    _banner = (f'<div id="lean-check-banner" style="background:#8a1f1f;color:#fff;'
               f'padding:14px 18px;font-weight:bold;font-size:1.05rem;">'
               f"Latest automated Lean check: <strong>{_res}</strong> ({_when}) "
               f"— {_banner_status}.{_banner_tail}</div>")
    assert html.count("<body>") == 1, "expected exactly one <body> tag"
    html = html.replace("<body>", "<body>\n    " + _banner, 1)
# Insert the (possibly qualified) Data model paragraph + latest-run line.
_plain_p = _counts_paragraph()
assert _plain_p in html, "footer Data model paragraph missing — cannot add latest-run line"
html = html.replace(_plain_p, _data_model_p + "\n    " + _latest_line, 1)

# Cycle 15 (own finding): the template's footer carries TWO stale
# hardcoded counts the generator never touched. Step 9 above inserts
# the derived Data model paragraph after "Access to browse", but the
# template's ORIGINAL Data model paragraph (still saying "4 theorems,
# 12 proof records…") stayed in the footer below it — so every shipped
# build from v8 to v14 showed two contradictory Data model lines.
# The template also hardcodes the collection size in two more places:
# the section-sub "Four records: four established proven results"
# and the footer "Credibility first" sentence ("four established
# proven results"). Remove the template-original Data model paragraph
# and derive all three sentences from the model; the shipped page
# must carry exactly one "Data model:" paragraph (asserted in
# test_prototype.py R7).
_STALE_DM = ("<p>Data model: <strong>mathnet-model-v1.json</strong> — "
             "4 theorems, 12 proof records, 8 dependency edges "
             "(1 theorem→theorem), 5 formal proofs, 6 verification "
             "runs. The model is the source of truth; this page is "
             "generated from it.</p>")
assert html.count(_STALE_DM) == 1, (
    "template-original Data model paragraph not found exactly once — "
    "the template changed; update this removal")
html = html.replace(_STALE_DM, "", 1)
_CRED = "Four records: four established proven results"
assert html.count(_CRED) == 1, (
    "section-sub collection-size sentence not found exactly once — "
    "the template changed; update this patch")
html = html.replace(_CRED,
                    f"{len(m['theorems'])} records: "
                    f"{len(m['theorems'])} established proven results", 1)
_CRED2 = "deliberately small: four established proven results"
assert html.count(_CRED2) == 1, (
    "Credibility-first sentence not found exactly once — the template "
    "changed; update this patch")
html = html.replace(_CRED2,
                    f"deliberately small: {len(m['theorems'])} "
                    f"established proven results", 1)
assert html.count("Data model:") == 1, (
    "more than one Data model paragraph remains")

# ---- 14. Hero + Lean Centre: derive stale hardcoded copy from the
#       model / Lean files (Cycle 16, live-page fixes #1 and #2) ----
# The template hardcodes the collection size in the hero (tagline +
# scope-strip pill) and in the Lean Centre (section-sub, replay
# paragraph, "VerifyClassics.lean — the five checks" headings, "What
# this means" paragraph, Run-date ver-box, Axiom-audit headings +
# code). Cycle 15 fixed the footer + two section-subs but MISSED
# these, so the live v15 page said "Four records" / "4 established
# proven results" / "four classical theorems" / "the five checks"
# beside a footer claiming 7 theorems and 8 formal proofs. All of it
# is now derived: counts from the model, the VerifyClassics examples
# from the actual Lean file on disk, the axiom audit from the latest
# run record (_latest, read in step 12b). Nothing here is invented:
# the per-theorem wording stays exactly what the Lean file says.
_n_thm = len(m["theorems"])
_n_formalised = len({p["theorem_id"] for p in m["proofs"]
                     if p.get("formalisation")})
_n_formal = len(m["formal_proofs"])
_NUMWORDS = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five",
             6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten",
             11: "eleven", 12: "twelve"}


def _nw(n):
    return _NUMWORDS.get(n, str(n))


_lean_ver = _env.get("lean_toolchain", "").split(":v")[-1]
_mathlib_rev = _env.get("mathlib_rev", "")
_run_date = datetime.datetime.fromisoformat(_when).strftime("%-d %b %Y")
# Hero: tagline + scope-strip pill.
patch_once("Four records here are established results with traceable proofs.",
           f"{_nw(_n_thm).capitalize()} records here are established "
           "results with traceable proofs.", "HERO-TAGLINE")
patch_once("<span><b>4</b>&nbsp; established proven results</span>",
           f"<span><b>{_n_thm}</b>&nbsp; established proven results</span>",
           "HERO-PILL")
# Lean Centre: section-sub + replay paragraph. The replay date is
# dropped (the footer carries the current run date) and the tense is
# present — the file is re-run every cycle, so a pinned 5 Dec 2026
# date was stale the moment Cycle 13 ran.
patch_once("type-checks the four classical theorems against the Mathlib library.",
           f"type-checks the {_nw(_n_formalised)} classical theorems "
           "against the Mathlib library.", "LEAN-SUB")
patch_once("each of the four results exists as a formalised theorem in Mathlib",
           f"each of the {_nw(_n_formalised)} results exists as a "
           "formalised theorem in Mathlib", "LEAN-REPLAY-COUNT")
patch_once("on 5 Dec 2026 MATHNET's own file VerifyClassics.lean was type-checked "
           f"locally against the Mathlib v4.36.0 pre-built library (revision "
           "fc4f59e577feb1a4956671bc04ac18aaaf8cd842), Lean 4.36.0, and it passed "
           "with exit code 0.",
           "MATHNET's own file VerifyClassics.lean is type-checked locally "
           f"against the Mathlib v{_lean_ver} pre-built library (revision "
           f"{_mathlib_rev}), Lean {_lean_ver}, and it passes with exit "
           "code 0 — the latest re-run is recorded in the footer below.",
           "LEAN-REPLAY-DATE")
patch_once("the four theorems were type-checked locally against Mathlib "
           "v4.36.0 (fc4f59e) pre-built .olean cache with exit 0 and "
           "standard axiom closure; upstream proofs not recompiled from source.",
           f"the {_nw(_n_formalised)} theorems were type-checked locally "
           f"against Mathlib v{_lean_ver} ({_mathlib_rev[:7]}) pre-built "
           ".olean cache with exit 0 and standard axiom closure; upstream "
           "proofs not recompiled from source.", "LEAN-MEANS")
# Run-date ver-box (the two demonstrations shown are still Test.lean
# + VerifyClassics.lean; only the date was stale).
patch_once('<div class="vv">5 Dec 2026 · two runs</div>',
           f'<div class="vv">{_run_date} · two runs</div>', "LEAN-RUNDATE")
# VerifyClassics examples, read from the actual Lean file on disk.
# An example statement is the lines from "example" to the next blank
# line, joined — the proof term may sit on a continuation line (the
# sum example ends ":=\\n  Finset.sum_range_id (n + 1)"), so a
# "stop at :=" rule would truncate it.
_verify_rel = _env.get("verify_file")
_verify_disk = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "..", _verify_rel)
_verify_lines = open(_verify_disk).read().splitlines()
_examples = []
_cur = None
for _ln in _verify_lines:
    if _ln.startswith("example"):
        _cur = [_ln]
    elif _cur is not None and _ln.strip() == "":
        _examples.append(" ".join(" ".join(_cur).split()))
        _cur = None
    elif _cur is not None:
        _cur.append(_ln)
if _cur is not None:
    _examples.append(" ".join(" ".join(_cur).split()))
_n_checks = len(_examples)
assert _n_checks == _n_formal, (
    f"VerifyClassics.lean has {_n_checks} examples but the model has "
    f"{_n_formal} formal proofs — file and model disagree")
_decl_names = [f["mathlib_declaration"] for f in m["formal_proofs"]]
for _d in _decl_names:
    assert any(_d in _ex for _ex in _examples), (
        f"formal proof declaration {_d} not found in VerifyClassics.lean")
# Axiom audit, from the latest run record (same source as the footer).
_axioms = _latest.get("verifyclassics", {}).get("axioms", {})
assert set(_axioms) == set(_decl_names), (
    "latest run axiom declarations do not match the model formal proofs")
# Cycle 17 (Gemini Cycle 17 (e)1): a declaration with no axioms is
# emitted as "'D' does not depend on any axioms" — the old form
# "'D' depends on axioms: []" was both ugly and a false-fail for
# R12's exact-phrase assertion on an axiom-free theorem.
_axiom_lines = [(f"'{d}' does not depend on any axioms"
                 if not _axioms[d] else
                 f"'{d}' depends on axioms: [{', '.join(_axioms[d])}]")
                for d in _decl_names]
# Headings (each appears twice: section heading + terminal head).
assert html.count("VerifyClassics.lean — the five checks") == 2, (
    "VerifyClassics checks heading not found twice — template changed")
html = html.replace("VerifyClassics.lean — the five checks",
                    f"VerifyClassics.lean — the {_nw(_n_checks)} checks")
assert html.count("Axiom audit — #print axioms, run 5 Dec 2026 ~17:46 UTC, "
                  "exit code 0") == 2, (
    "Axiom audit heading not found twice — template changed")
html = html.replace("Axiom audit — #print axioms, run 5 Dec 2026 ~17:46 UTC, "
                    "exit code 0",
                    f"Axiom audit — #print axioms, latest re-run {_run_date}, "
                    "exit code 0")
# Code blocks (patch_block replaces from the match up to </pre>).
patch_block(r"<pre>example : \{ p : ℕ", "</pre>",
            "<pre>" + "\n".join(_examples), "VERIFYCLASSICS-PRE")
patch_block(r"<pre>'Nat\.infinite_setOfPred_prime' depends on axioms:",
            "</pre>", "<pre>" + "\n".join(_axiom_lines), "AXIOM-PRE")

# ---- 15. Graph interactivity (Cycle 16, Jake's ask ~02:03am) ----
# Node hover preview, dependency-path highlight, edge click, drag
# nodes. All data-driven from the emitted PROOFS / CONCEPTS / EDGES /
# POS — the generator only patches the template; no data, copy or
# spec changes. No sound, no autoplay, nothing moves on its own.
# CSS: preview card + edge-info panel + invisible edge hit-lines.
patch_once("  .node.dim{opacity:.18}",
           "  .node.dim{opacity:.18}\n"
           "  .edge-hit{stroke:rgba(0,0,0,0);stroke-width:14;pointer-events:stroke;cursor:pointer}\n"
           "  #node-preview{position:absolute;z-index:5;width:280px;background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:10px 12px;box-shadow:0 6px 24px rgba(0,0,0,.45);pointer-events:none}\n"
           "  #node-preview .npv-title{font-family:var(--serif);font-weight:500;font-size:1rem;line-height:1.25}\n"
           "  #node-preview .npv-plain{color:var(--ink-dim);font-size:.85rem;margin-top:4px}\n"
           "  #node-preview .npv-count{color:var(--ink-faint);font-family:var(--mono);font-size:.68rem;letter-spacing:.1em;text-transform:uppercase;margin-top:6px}\n"
           "  #edge-info{margin-top:14px;border-top:1px solid var(--line);padding-top:12px}\n"
           "  #edge-info .ei-title{font-family:var(--serif);font-size:1rem;line-height:1.3}\n"
           "  #edge-info .ei-rel,#edge-info .ei-src{color:var(--ink-dim);font-size:.85rem;margin-top:4px}",
           "INTERACT-CSS")
# HTML: preview card inside the graph stage; edge-info in the side panel.
patch_once('          <svg id="graph-svg" viewBox="0 0 900 520" role="img" aria-label="Knowledge graph of proven theorems and the concepts they depend on"></svg>',
           '          <svg id="graph-svg" viewBox="0 0 900 520" role="img" aria-label="Knowledge graph of proven theorems and the concepts they depend on"></svg>\n'
           '          <div id="node-preview" class="hidden"><div class="npv-title" id="npv-title"></div><div class="npv-plain" id="npv-plain"></div><div class="npv-count" id="npv-count"></div></div>',
           "INTERACT-PREVIEW-DIV")
patch_once('        <button class="btn hidden" id="np-open">Open full proof page →</button>',
           '        <button class="btn hidden" id="np-open">Open full proof page →</button>\n'
           '        <div id="edge-info" class="hidden"><div class="ei-title" id="ei-title"></div><div class="ei-rel" id="ei-rel"></div><div class="ei-src" id="ei-src"></div></div>',
           "INTERACT-EDGE-DIV")
# renderGraph: apply the highlight (chain computed once per render).
patch_once("  var visible = {};",
           "  highlightChain = highlightId ? dependencyChain(highlightId) : null;\n"
           "  var visible = {};", "INTERACT-HIGHLIGHT-CHAIN")
patch_once('    if (fCheck!=="all" && p.checkTag!==fCheck) return false;',
           '    if (fCheck!=="all" && p.checkTag!==fCheck) return false;\n'
           '    if (highlightChain && highlightChain.indexOf(p.id) === -1) return false;',
           "INTERACT-PROOFVISIBLE")
# Edge hit-lines (the visible line is stroke-width 1 — too thin to
# click reliably). Appended after the label, so a click on the label
# itself also lands on the hit-line; node groups are drawn after the
# edges, so a node label on top of a line still wins the click.
patch_once("    t.textContent=e[2]; g.appendChild(t);",
           "    t.textContent=e[2]; g.appendChild(t);\n"
           "    var hit=document.createElementNS(NS,\"line\");\n"
           "    hit.setAttribute(\"x1\",a.x); hit.setAttribute(\"y1\",a.y);\n"
           "    hit.setAttribute(\"x2\",b.x); hit.setAttribute(\"y2\",b.y);\n"
           "    hit.setAttribute(\"class\",\"edge-hit\");\n"
           "    hit.addEventListener(\"click\",function(ev){ ev.stopPropagation(); showEdgeInfo(e); });\n"
           "    g.appendChild(hit);",
           "INTERACT-EDGE-HIT")
# Node listeners: click becomes the highlight toggle; theorems gain
# hover preview + drag (mousedown stops propagation so the stage pan
# never starts on a node drag).
patch_once('    grp.addEventListener("click",function(ev){ ev.stopPropagation(); if(isTheorem) selectProof(id); });',
           '    grp.addEventListener("click",function(ev){ ev.stopPropagation(); onNodeClick(id, isTheorem); });\n'
           '    if (isTheorem){\n'
           '      grp.addEventListener("mouseenter",function(){ showNodePreview(id, grp); });\n'
           '      grp.addEventListener("mouseleave",function(){ hideNodePreview(); });\n'
           '      grp.addEventListener("mousedown",function(ev){ ev.stopPropagation(); startNodeDrag(ev, id); });\n'
           # Cycle 17: touch node drag — a Touch has clientX/clientY
           # but no preventDefault, so startNodeDrag guards that call
           # (see below); the touchstart is non-passive and stops
           # propagation so the stage pan never starts on a node drag.
           '      grp.addEventListener("touchstart",function(ev){ if(ev.touches && ev.touches[0]){ ev.stopPropagation(); startNodeDrag(ev.touches[0], id); } },{passive:false});\n'
           '    }',
           "INTERACT-NODE-LISTENERS")
# Stage pan: record the press point so a click after a pan does not
# clear the highlight (a plain click on empty space does clear it).
patch_once("  stage.addEventListener('mousedown',function(e){ drag={s:pt(e),v:{x:view.x,y:view.y}}; });",
           "  stage.addEventListener('mousedown',function(e){ drag={s:pt(e),v:{x:view.x,y:view.y}}; stage._downPt=pt(e); });",
           "INTERACT-PAN-DOWN")
patch_once("  stage.addEventListener('touchstart',function(e){ drag={s:pt(e),v:{x:view.x,y:view.y}}; },{passive:true});",
           "  stage.addEventListener('touchstart',function(e){ drag={s:pt(e),v:{x:view.x,y:view.y}}; stage._downPt=pt(e); },{passive:true});",
           "INTERACT-PAN-TOUCHSTART")
patch_once("  window.addEventListener('mouseup',function(){ drag=null; });",
           "  window.addEventListener('mouseup',function(e){ if(drag && stage._downPt){ var p=pt(e), dx=p.x-stage._downPt.x, dy=p.y-stage._downPt.y; if(dx*dx+dy*dy>25) svg._panned=true; } drag=null; });",
           "INTERACT-PAN-UP")
patch_once("  window.addEventListener('touchend',function(){ drag=null; });",
           "  window.addEventListener('touchend',function(e){ if(drag && stage._downPt && e.changedTouches && e.changedTouches[0]){ var dx=e.changedTouches[0].clientX-stage._downPt.x, dy=e.changedTouches[0].clientY-stage._downPt.y; if(dx*dx+dy*dy>25) svg._panned=true; } drag=null; });",
           "INTERACT-PAN-TOUCHEND")
# The interactivity functions themselves, before the first renderGraph() call.
_INTERACT_JS = '''
/* ================= GRAPH INTERACTIVITY (Cycle 16; touch drag Cycle 17) ================= */
/* Hover preview, dependency-path highlight, edge click, drag nodes.
   All data-driven from the emitted PROOFS / CONCEPTS / EDGES / POS.
   No sound, no autoplay, nothing moves on its own. */
var highlightId = null;      /* theorem whose dependency chain is highlighted */
var highlightChain = null;   /* array of theorem ids in the chain, or null */
var dragState = null;        /* {id, startX, startY, origX, origY, moved} */
var suppressClick = false;   /* set when a drag ends, consumed by the next click */
function dependencyChain(id){
  var thmIds = {};
  PROOFS.forEach(function(p){ thmIds[p.id] = true; });
  var out = {}; out[id] = true;
  function walk(start, dir){
    var st = [start];
    while (st.length){
      var cur = st.pop();
      for (var i = 0; i < EDGES.length; i++){
        var e = EDGES[i], nxt = null;
        if (dir === 'pre' && e[0] === cur && thmIds[e[1]]) nxt = e[1];
        if (dir === 'dep' && e[1] === cur && thmIds[e[0]]) nxt = e[0];
        if (nxt && !out[nxt]){ out[nxt] = true; st.push(nxt); }
      }
    }
  }
  walk(id, 'pre'); walk(id, 'dep');
  var arr = []; for (var k in out) arr.push(k); return arr;
}
function nodeTitle(id){
  var t = null;
  PROOFS.forEach(function(p){ if (p.id === id) t = p.title; });
  if (t) return t;
  CONCEPTS.forEach(function(c){ if (c.id === id) t = c.label; });
  return id;
}
function showNodePreview(id, grp){
  if (dragState) return;
  var p = null; PROOFS.forEach(function(q){ if (q.id === id) p = q; });
  if (!p) return;
  var el = document.getElementById('node-preview');
  document.getElementById('npv-title').textContent = p.title;
  document.getElementById('npv-plain').textContent = p.plain;
  var n = p.proofCount || 1;
  document.getElementById('npv-count').textContent =
    n + (n === 1 ? ' proof record' : ' proof records');
  var r = grp.getBoundingClientRect();
  var st = document.getElementById('graph-stage').getBoundingClientRect();
  var left = r.left - st.left + 24, top = r.top - st.top - 8;
  if (left + 280 > st.width) left = r.left - st.left - 280 - 24;
  if (top + 130 > st.height) top = st.height - 130;
  if (top < 0) top = 0;
  el.style.left = left + 'px'; el.style.top = top + 'px';
  el.classList.remove('hidden');
}
function hideNodePreview(){
  document.getElementById('node-preview').classList.add('hidden');
}
function showEdgeInfo(e){
  var el = document.getElementById('edge-info');
  document.getElementById('ei-title').textContent =
    nodeTitle(e[0]) + ' \\u2014 ' + e[2] + ' \\u2014 ' + nodeTitle(e[1]);
  document.getElementById('ei-rel').textContent =
    'Relationship: ' + e[2] + ' (' + (e[7] || e[2]) + ')';
  document.getElementById('ei-src').textContent =
    'Source: ' + (e[6] || 'unknown');
  el.classList.remove('hidden');
}
function hideEdgeInfo(){
  document.getElementById('edge-info').classList.add('hidden');
}
function clearHighlight(){
  highlightId = null; hideEdgeInfo(); renderGraph();
}
function onNodeClick(id, isTheorem){
  if (!isTheorem) return;
  if (suppressClick){ suppressClick = false; return; }
  hideNodePreview();
  highlightId = (highlightId === id) ? null : id;
  hideEdgeInfo();
  selectProof(id);
}
function startNodeDrag(ev, id){
  var pt0 = POS[id]; if (!pt0) return;
  dragState = {id: id, startX: ev.clientX, startY: ev.clientY,
               origX: pt0.x, origY: pt0.y, moved: false};
  hideNodePreview();
  /* Cycle 17: a Touch has clientX/clientY but no preventDefault —
     guard it so a touchstart can hand a Touch straight in. Mouse
     behaviour is identical (MouseEvent always has preventDefault). */
  if (ev.preventDefault) ev.preventDefault();
}
/* Shared by the mouse and touch paths (Cycle 17): the drag math runs
   on client coordinates, whatever produced them. */
function moveNodeDrag(clientX, clientY){
  if (!dragState) return;
  var dx = clientX - dragState.startX, dy = clientY - dragState.startY;
  if (Math.abs(dx) + Math.abs(dy) > 4) dragState.moved = true;
  if (!dragState.moved) return;
  /* client px -> graph units: the svg scales 900 viewBox units across
     its displayed width, and the inner <g> adds the zoom factor. */
  var ctm = svg.getScreenCTM(), scale = 0;
  if (ctm && ctm.a) scale = ctm.a * view.k;
  if (!scale){
    var r = svg.getBoundingClientRect();
    if (r.width) scale = (r.width / 900) * view.k;
  }
  if (!scale) return;
  var nx = Math.max(20, Math.min(880, dragState.origX + dx / scale));
  var ny = Math.max(20, Math.min(500, dragState.origY + dy / scale));
  POS[dragState.id] = {x: Math.round(nx), y: Math.round(ny)};
  renderGraph();
}
function endNodeDrag(){
  if (dragState && dragState.moved) suppressClick = true;
  dragState = null;
}
window.addEventListener('mousemove', function(ev){
  moveNodeDrag(ev.clientX, ev.clientY);
});
window.addEventListener('mouseup', function(){
  endNodeDrag();
});
/* Touch drag (Cycle 17): the same node drag on mobile. The touchmove
   listener is non-passive so it can preventDefault (stop the page
   scrolling while a node is dragged); the node touchstart stops
   propagation so the stage pan never starts on a node drag. */
window.addEventListener('touchmove', function(ev){
  if (!dragState || !ev.touches || !ev.touches[0]) return;
  ev.preventDefault();
  moveNodeDrag(ev.touches[0].clientX, ev.touches[0].clientY);
}, {passive:false});
window.addEventListener('touchend', function(){
  endNodeDrag();
});
svg.addEventListener('click', function(ev){
  if (svg._panned){ svg._panned = false; return; }
  if (suppressClick){ suppressClick = false; return; }
  if (ev.target === svg) clearHighlight();
});
'''
patch_once("renderGraph();\n\n/* ================= EXPLORE CARDS ================= */",
           _INTERACT_JS + "\nrenderGraph();\n\n/* ================= EXPLORE CARDS ================= */",
           "INTERACT-JS")

# ---- 16. Cycle 18: preview clamp + label halo + mobile graph (MN-BL-17) ----
# (a) The v16 live check found the hover preview card clipped at the
#     graph's left edge: the old placement flipped the card left when
#     it would overflow the right edge but never clamped the flipped
#     position, so at narrow widths it ran off-stage. The card width
#     now shrinks to fit a narrow stage, its real rendered size is
#     measured, and the pure previewPlacement() clamps it fully
#     inside the stage on both axes.
# (b) Node labels gain the same paint-order halo the edge labels
#     already had, so edge lines no longer strike through node
#     titles/subs (the live check's third defect); EDGE_POS (step 3)
#     is retuned so edge labels neither overlap each other nor are
#     crossed by other lines (R13 now asserts both).
# (c) MN-BL-17 mobile graph usability, scoped under the existing
#     860px breakpoint so desktop presentation/behaviour is
#     unchanged: larger label fonts + a centred initial zoom
#     (titles >=11px at 390px without zooming), two-finger pinch
#     zoom about the pinch midpoint, invisible node tap targets
#     (theorem cores render ~15px at 390px default zoom), 1:1 pan
#     tracking (client delta divided by the CTM scale — the same
#     convention moveNodeDrag already used), page-scroll
#     pass-through at default zoom (touch-action:pan-y, lifted to
#     none while zoomed via the .graph-zoomed class; node groups
#     keep touch-action:none so touch node-drag still works), and
#     the stacked detail panel scrolls into view on node tap.
#     Honest limit: no DOM interaction test exists on this VM —
#     previewPlacement/pinchView/svgPointFromRect are pure and
#     node-tested in cycle18-break-scripts/; the live touch check
#     is the parent's post-upload step (MN-BL-17 stays "implemented,
#     live re-verify pending" until then).
patch_once("  #edge-info .ei-rel,#edge-info .ei-src{color:var(--ink-dim);font-size:.85rem;margin-top:4px}",
           "  #edge-info .ei-rel,#edge-info .ei-src{color:var(--ink-dim);font-size:.85rem;margin-top:4px}\n"
           "  .node text{paint-order:stroke;stroke:#020304;stroke-width:3.5px;stroke-linejoin:round}\n"
           "  .node .hit{fill:rgba(0,0,0,0);pointer-events:all}\n"
           "  @media (max-width:860px){\n"
           "    .node text{font-size:15px}\n"
           "    .node .sub{font-size:12px}\n"
           "    .edge-label{font-size:13px}\n"
           "    .graph-stage{touch-action:pan-y}\n"
           "    .graph-stage.graph-zoomed{touch-action:none}\n"
           "    .node{touch-action:none}\n"
           "  }",
           "C18-CSS")
# Narrow-width view defaults + pure pinch/point helpers, replacing
# the fixed initial view. Desktop defaultView() is the exact old
# {0,0,1}; narrow starts centred at k=1.95 so 15px titles render
# at ~11px on a 390px phone (15 x 348/900 x 1.95).
patch_once("var view = {x:0,y:0,k:1};",
           "/* Cycle 18 (MN-BL-17): narrow-width graph defaults. At 390px the\n"
           "   900-unit viewBox renders at ~0.39x, so 12.5px node titles land\n"
           "   at ~5px — present but unreadable. Under the 860px breakpoint\n"
           "   the CSS raises label sizes (15/12/13px) and the initial view\n"
           "   starts zoomed to k=1.95 about the graph centre, so titles\n"
           "   render at ~11px without zooming. Desktop keeps {0,0,1}. */\n"
           "function narrowGraph(){\n"
           "  return !!(window.matchMedia && window.matchMedia('(max-width:860px)').matches);\n"
           "}\n"
           "function defaultView(){\n"
           "  if (!narrowGraph()) return {x:0, y:0, k:1};\n"
           "  var k = 1.95;\n"
           "  return {x: 450*(1-k), y: 260*(1-k), k: k};\n"
           "}\n"
           "function maxZoom(){ return narrowGraph() ? 3.0 : 2.2; }\n"
           "function ctmScale(){\n"
           "  var c = svg.getScreenCTM();\n"
           "  return (c && c.a) ? c.a : 1;\n"
           "}\n"
           "/* Client point -> viewBox point from the svg rect and the\n"
           "   viewBox meet-letterbox maths (pure; svgPoint prefers the\n"
           "   CTM inverse where available). */\n"
           "function svgPointFromRect(rect, cx, cy){\n"
           "  var s = Math.min(rect.width/900, rect.height/520);\n"
           "  var ox = (rect.width - 900*s)/2, oy = (rect.height - 520*s)/2;\n"
           "  return {x: (cx - rect.left - ox)/s, y: (cy - rect.top - oy)/s};\n"
           "}\n"
           "function svgPoint(cx, cy){\n"
           "  var c = svg.getScreenCTM();\n"
           "  if (c && window.DOMPoint){\n"
           "    var p = new DOMPoint(cx, cy).matrixTransform(c.inverse());\n"
           "    return {x: p.x, y: p.y};\n"
           "  }\n"
           "  return svgPointFromRect(svg.getBoundingClientRect(), cx, cy);\n"
           "}\n"
           "/* Pinch zoom (pure): given the view at pinch start (v0,k0), the\n"
           "   viewBox point under the initial midpoint (u0), the viewBox\n"
           "   point under the current midpoint (u) and the finger-distance\n"
           "   ratio, return the new view keeping the anchored content\n"
           "   point under the moving midpoint. */\n"
           "function pinchView(v0, k0, u0, u, ratio, kMin, kMax){\n"
           "  var k = Math.max(kMin, Math.min(kMax, k0*ratio));\n"
           "  var ax = (u0.x - v0.x)/k0, ay = (u0.y - v0.y)/k0;\n"
           "  return {x: u.x - k*ax, y: u.y - k*ay, k: k};\n"
           "}\n"
           "var view = defaultView();\n"
           "var _wasNarrow = narrowGraph();\n"
           "window.addEventListener('resize', function(){\n"
           "  var n = narrowGraph();\n"
           "  if (n !== _wasNarrow){ _wasNarrow = n; view = defaultView(); renderGraph(); }\n"
           "});",
           "C18-VIEW")
# Zoom buttons: narrow cap 3.0 (desktop 2.2 unchanged); reset
# returns to the width's default view (desktop {0,0,1} unchanged).
patch_once("view.k=Math.min(2.2,view.k*1.2)",
           "view.k=Math.min(maxZoom(),view.k*1.2)", "C18-ZOOM-CAP")
patch_once("view={x:0,y:0,k:1}",
           "view=defaultView()", "C18-ZOOM-RESET")
# Scroll pass-through state: while zoomed beyond the default the
# stage locks touch scrolling (CSS .graph-zoomed); at default zoom
# vertical page scroll passes through (touch-action:pan-y).
patch_once('  g.setAttribute("transform","translate("+view.x+","+view.y+") scale("+view.k+")");',
           '  g.setAttribute("transform","translate("+view.x+","+view.y+") scale("+view.k+")");\n'
           "  document.getElementById('graph-stage').classList.toggle('graph-zoomed', view.k > defaultView().k + 0.01);",
           "C18-ZOOMED-CLASS")
# Invisible tap targets: theorem cores render ~15px across at 390px
# default zoom (concept cores ~9px) — well under the ~44px touch
# guideline. A transparent r=34 (theorem) / r=26 (concept) circle
# makes the whole node area tappable; it paints nothing.
patch_once('    var c=document.createElementNS(NS,"circle");\n'
           '    c.setAttribute("r",isTheorem?19:11); c.setAttribute("class","core"); grp.appendChild(c);',
           '    var hit=document.createElementNS(NS,"circle");\n'
           '    hit.setAttribute("r",isTheorem?34:26); hit.setAttribute("class","hit"); grp.appendChild(hit);\n'
           '    var c=document.createElementNS(NS,"circle");\n'
           '    c.setAttribute("r",isTheorem?19:11); c.setAttribute("class","core"); grp.appendChild(c);',
           "C18-HIT-CIRCLE")
# Pan: 1:1 tracking (divide the client delta by the CTM scale —
# the old code added client px straight into viewBox units, so at
# 390px the graph moved at ~0.39x finger speed; moveNodeDrag
# already divided, the pan now matches). Touch: two-finger pinch
# about the midpoint; one-finger pan locks page scroll only while
# zoomed (at default zoom the CSS pan-y lets the page scroll).
patch_once("  var stage=document.getElementById('graph-stage'), drag=null;",
           "  var stage=document.getElementById('graph-stage'), drag=null, pinch=null;\n"
           "  function midPt(e){ return {x:(e.touches[0].clientX+e.touches[1].clientX)/2, y:(e.touches[0].clientY+e.touches[1].clientY)/2}; }\n"
           "  function pinchDist(e){ var dx=e.touches[0].clientX-e.touches[1].clientX, dy=e.touches[0].clientY-e.touches[1].clientY; return Math.sqrt(dx*dx+dy*dy); }\n"
           "  function startPinch(e){ var mp=midPt(e); pinch={d0:pinchDist(e), k0:view.k, v0:{x:view.x,y:view.y}, u0:svgPoint(mp.x,mp.y)}; drag=null; }",
           "C18-PINCH-STATE")
patch_once("  stage.addEventListener('touchstart',function(e){ drag={s:pt(e),v:{x:view.x,y:view.y}}; stage._downPt=pt(e); },{passive:true});",
           "  stage.addEventListener('touchstart',function(e){ if(e.touches && e.touches.length===2){ startPinch(e); return; } drag={s:pt(e),v:{x:view.x,y:view.y}}; stage._downPt=pt(e); },{passive:true});",
           "C18-PINCH-START")
patch_once("  window.addEventListener('mousemove',function(e){ if(!drag) return; var p=pt(e); view.x=drag.v.x+(p.x-drag.s.x); view.y=drag.v.y+(p.y-drag.s.y); renderGraph(); });",
           "  window.addEventListener('mousemove',function(e){ if(!drag) return; var p=pt(e), s=ctmScale(); view.x=drag.v.x+(p.x-drag.s.x)/s; view.y=drag.v.y+(p.y-drag.s.y)/s; renderGraph(); });",
           "C18-PAN-1TO1-MOUSE")
patch_once("  window.addEventListener('touchmove',function(e){ if(!drag) return; var p=pt(e); view.x=drag.v.x+(p.x-drag.s.x); view.y=drag.v.y+(p.y-drag.s.y); renderGraph(); },{passive:true});",
           "  window.addEventListener('touchmove',function(e){\n"
           "    if (pinch && e.touches && e.touches.length===2){\n"
           "      e.preventDefault();\n"
           "      var mp=midPt(e), u=svgPoint(mp.x,mp.y);\n"
           "      view = pinchView(pinch.v0, pinch.k0, pinch.u0, u, pinchDist(e)/pinch.d0, 0.5, maxZoom());\n"
           "      renderGraph(); return;\n"
           "    }\n"
           "    if(!drag) return;\n"
           "    if (view.k > defaultView().k + 0.01) e.preventDefault();\n"
           "    var p=pt(e), s=ctmScale(); view.x=drag.v.x+(p.x-drag.s.x)/s; view.y=drag.v.y+(p.y-drag.s.y)/s; renderGraph();\n"
           "  },{passive:false});",
           "C18-PINCH-MOVE")
patch_once("  window.addEventListener('touchend',function(e){ if(drag && stage._downPt && e.changedTouches && e.changedTouches[0]){ var dx=e.changedTouches[0].clientX-stage._downPt.x, dy=e.changedTouches[0].clientY-stage._downPt.y; if(dx*dx+dy*dy>25) svg._panned=true; } drag=null; });",
           "  window.addEventListener('touchend',function(e){\n"
           "    if (pinch){\n"
           "      if (e.touches && e.touches.length===1){ pinch=null; drag={s:pt(e),v:{x:view.x,y:view.y}}; stage._downPt=pt(e); return; }\n"
           "      pinch=null; drag=null; return;\n"
           "    }\n"
           "    if(drag && stage._downPt && e.changedTouches && e.changedTouches[0]){ var dx=e.changedTouches[0].clientX-stage._downPt.x, dy=e.changedTouches[0].clientY-stage._downPt.y; if(dx*dx+dy*dy>25) svg._panned=true; } drag=null;\n"
           "  });\n"
           "  window.addEventListener('touchcancel',function(){ pinch=null; drag=null; });",
           "C18-PINCH-END")
# Hover preview: pure clamped placement (see (a) above).
patch_once("function showNodePreview(id, grp){",
           "/* Hover-preview placement (pure, Cycle 18): prefer right of\n"
           "   the node, flip to its left when the card would overflow the\n"
           "   stage's right edge, then clamp fully inside the stage on\n"
           "   both axes. r/st are {left, top, width, height} rects (node\n"
           "   group / stage); cw/ch the card's measured size. Returns\n"
           "   {left, top} in stage coordinates. */\n"
           "function previewPlacement(r, st, cw, ch){\n"
           "  var margin = 8, gap = 14;\n"
           "  var left = r.left - st.left + r.width + gap;\n"
           "  if (left + cw > st.width - margin) left = r.left - st.left - cw - gap;\n"
           "  if (left < margin) left = margin;\n"
           "  if (left + cw > st.width - margin) left = Math.max(margin, st.width - margin - cw);\n"
           "  var top = r.top - st.top - 8;\n"
           "  if (top + ch > st.height - margin) top = st.height - margin - ch;\n"
           "  if (top < margin) top = margin;\n"
           "  return {left: left, top: top};\n"
           "}\n"
           "function showNodePreview(id, grp){",
           "C18-PREVIEW-PLACEMENT")
patch_once("  var r = grp.getBoundingClientRect();\n"
           "  var st = document.getElementById('graph-stage').getBoundingClientRect();\n"
           "  var left = r.left - st.left + 24, top = r.top - st.top - 8;\n"
           "  if (left + 280 > st.width) left = r.left - st.left - 280 - 24;\n"
           "  if (top + 130 > st.height) top = st.height - 130;\n"
           "  if (top < 0) top = 0;\n"
           "  el.style.left = left + 'px'; el.style.top = top + 'px';\n"
           "  el.classList.remove('hidden');",
           "  var r = grp.getBoundingClientRect();\n"
           "  var st = document.getElementById('graph-stage').getBoundingClientRect();\n"
           "  /* Cycle 18: shrink the card to fit a narrow stage, measure\n"
           "     its real rendered size, then clamp it fully inside the\n"
           "     stage (the old flip-without-clamp ran off the left edge\n"
           "     at narrow widths — v16 live check). */\n"
           "  el.style.width = Math.min(280, Math.max(160, st.width - 16)) + 'px';\n"
           "  el.classList.remove('hidden');\n"
           "  var pl = previewPlacement(r, st, el.offsetWidth, el.offsetHeight);\n"
           "  el.style.left = pl.left + 'px'; el.style.top = pl.top + 'px';",
           "C18-PREVIEW-CLAMP")
# Node tap at narrow widths: scroll the stacked detail panel into
# view so the tap's result is visible without hunting.
patch_once("  highlightId = (highlightId === id) ? null : id;\n"
           "  hideEdgeInfo();\n"
           "  selectProof(id);",
           "  highlightId = (highlightId === id) ? null : id;\n"
           "  hideEdgeInfo();\n"
           "  selectProof(id);\n"
           "  /* Cycle 18 (MN-BL-17): at narrow widths the detail panel\n"
           "     stacks below the graph, so a tap's result can sit\n"
           "     off-screen — scroll it into view. Desktop (panel beside\n"
           "     the graph) is untouched. */\n"
           "  if (narrowGraph()){\n"
           "    var panel = document.getElementById('node-panel');\n"
           "    if (panel && panel.scrollIntoView) panel.scrollIntoView({behavior:'smooth', block:'nearest'});\n"
           "  }",
           "C18-PANEL-SCROLL")

# ---- 17. Cycle 18b: narrow portrait re-layout (MN-BL-17 follow-up) ----
# The 390px inspection of the Cycle 18 build found the centred
# initial zoom (k=1.95) crops the graph: 11 of 15 nodes start
# off-screen at 390px (including both Cycle 17 theorems) and the
# ~201px graph band letterboxes inside the fixed 520px stage.
# Step 17 gives the narrow breakpoint its own portrait layout:
#   * positions + viewBox computed by model/narrow_layout.py from
#     the model (columns by field, rows by (level, model order),
#     concepts packed first-fit into a top band; a field outside
#     the column map falls to the shorter column, so Wave 2
#     theorems land by rule, not by a hand-maintained copy);
#   * NARROW_EDGE_POS tuned by cycle18b-work/
#     search_narrow_edge_pos.py to zero hard violations under R16
#     char widths AND PIL DejaVu at rounded-up narrow sizes;
#   * the stage aspect-ratio is emitted from the same viewBox
#     numbers, so the stage matches the viewBox at every narrow
#     width (no letterbox, no crop);
#   * layoutFor()/graphLayout() select the layout; nodePos,
#     renderGraph (viewBox + edge labels), svgPointFromRect and
#     the node drag all read the active layout. Desktop keeps
#     {0,0,1}, POS/CONCEPTS and the emitted edge positions —
#     byte-identical behaviour above 860px.
# The build fails loudly if the narrow node geometry has any hard
# violation (a future title too wide for its column stops the
# build instead of shipping a clipped phone graph).
sys.path.insert(0, str(_HERE))
import narrow_layout as _NL
_narrow = _NL.compute_narrow_layout(m, short)
_narrow_bad = _NL.verify_node_geometry(m, _narrow, short)
assert not _narrow_bad, "NARROW LAYOUT FAIL: " + "; ".join(_narrow_bad)
# Tuned by cycle18b-work/search_narrow_edge_pos.py (coordinate
# descent; zero hard violations under R16 + PIL metrics; see
# cycle-18-log.md §14). Keyed by (from, to) in emitted direction,
# like EDGE_POS; an untuned future edge falls back to (0.5,0,-10)
# in the renderer and R16 catches a bad fallback on admission.
NARROW_EDGE_POS = {
    ('c-prime', 'primes'): (0.02, 0, -25),  # MN-DEP-000001 'depends on'
    ('c-div', 'primes'): (0.5, 0, -10),  # MN-DEP-000002 'uses'
    ('c-div', 'sqrt2'): (0.555, -3, -10),  # MN-DEP-000003 'uses'
    ('c-contra', 'sqrt2'): (0.98, -80, 21),  # MN-DEP-000004 'proved by'
    ('c-contra', 'primes'): (0.77, -100, 51),  # MN-DEP-000005 'modern uses'
    ('c-induct', 'sum'): (0.02, 0, -31),  # MN-DEP-000006 'proved by'
    ('c-right', 'pythagoras'): (0.03, -5, -26),  # MN-DEP-000007 'depends on'
    ('sqrt2', 'pythagoras'): (0.64, 0, -10),  # MN-DEP-000008 'depends on'
    ('c-prime', 'fta'): (0.2, -60, -20),  # MN-DEP-000009 'depends on'
    ('c-div', 'fta'): (0.95, 16, -10),  # MN-DEP-000010 'uses'
    ('sqrt2', 'fta'): (0.85, -80, -10),  # MN-DEP-000011 'depends on'
    ('fta', 'euclid-lemma'): (0.945, -68, 34),  # MN-DEP-000012 'depends on'
    ('euclid-lemma', 'bezout'): (0.885, -55, 41),  # MN-DEP-000013 'proved by'
    ('c-div', 'bezout'): (0.13, 27, -12),  # MN-DEP-000014 'uses'
    ('fermat', 'euclid-lemma'): (0.1, -51, -9),  # MN-DEP-000015 'proved by'
    ('c-prime', 'fermat'): (0.235, -45, -7),  # MN-DEP-000016 'depends on'
    ('c-div', 'fermat'): (0.445, 16, -11),  # MN-DEP-000017 'uses'
    ('c-right', 'angle-sum'): (0.9, -3, -4),  # MN-DEP-000018 'uses'
    ('c-induct', 'geom-sum'): (0.965, 0, -10),  # MN-DEP-000019 'proved by'
}
# Narrow label abbreviations (narrow_layout.NARROW_LABEL_OVERRIDES),
# keyed by emitted edge direction like NARROW_EDGE_POS.
_narrow_labels = {}
for _d in m["dependencies"]:
    if _d["id"] in _NL.NARROW_LABEL_OVERRIDES:
        _f = LEGACY.get(_d["from_id"], _d["from_id"])
        _t = LEGACY.get(_d["to_id"], _d["to_id"])
        if _d["from_kind"] == "theorem" and _d["to_kind"] == "concept":
            _f, _t = _t, _f
        _narrow_labels[f"{_f}->{_t}"] = _NL.NARROW_LABEL_OVERRIDES[_d["id"]]
_narrow_js = (
    "/* Cycle 18b (MN-BL-17): narrow portrait layout data, computed\n"
    "   by model/narrow_layout.py from the model (columns by field,\n"
    "   rows by level + model order, concepts packed into a top\n"
    "   band). Under the 860px breakpoint the graph uses this\n"
    "   viewBox + positions so every node is visible at load on a\n"
    "   phone; desktop keeps POS/CONCEPTS and the 900x520 viewBox.\n"
    "   NARROW_EDGE_LABEL carries narrow-only label abbreviations\n"
    "   (full labels stay on desktop). */\n"
    "var NARROW_VIEWBOX = " + json.dumps(
        {"w": _narrow["vb_w"], "h": _narrow["vb_h"]}) + ";\n"
    "var NARROW_POS = " + json.dumps(_narrow["pos"],
                                     ensure_ascii=False) + ";\n"
    "var NARROW_EDGE_POS = " + json.dumps(
        {f"{k[0]}->{k[1]}": list(v)
         for k, v in NARROW_EDGE_POS.items()},
        ensure_ascii=False) + ";\n"
    "var NARROW_EDGE_LABEL = " + json.dumps(_narrow_labels,
                                            ensure_ascii=False) + ";\n"
)
patch_once("var svg = document.getElementById('graph-svg');",
           _narrow_js + "var svg = document.getElementById('graph-svg');",
           "C18B-DATA")
# Layout selection + nodePos consults the active layout. Desktop
# (L.pos null) falls through to the exact old CONCEPTS/POS logic.
patch_once("function nodePos(id){\n"
           "  for (var i=0;i<CONCEPTS.length;i++) if (CONCEPTS[i].id===id) return CONCEPTS[i];\n"
           "  return POS[id];\n"
           "}",
           "/* Cycle 18b: layout selection (pure). Desktop keeps the\n"
           "   900x520 viewBox, POS/CONCEPTS positions and the emitted\n"
           "   edge-label positions (e[3..5]); narrow switches to the\n"
           "   portrait viewBox, NARROW_POS and NARROW_EDGE_POS so\n"
           "   every node is visible at load on a phone. */\n"
           "function layoutFor(narrow){\n"
           "  if (narrow) return {vbW: NARROW_VIEWBOX.w, vbH: NARROW_VIEWBOX.h, pos: NARROW_POS, edgePos: NARROW_EDGE_POS};\n"
           "  return {vbW: 900, vbH: 520, pos: null, edgePos: null};\n"
           "}\n"
           "function graphLayout(){ return layoutFor(narrowGraph()); }\n"
           "function nodePos(id){\n"
           "  var L = graphLayout();\n"
           "  if (L.pos && L.pos[id]) return L.pos[id];\n"
           "  for (var i=0;i<CONCEPTS.length;i++) if (CONCEPTS[i].id===id) return CONCEPTS[i];\n"
           "  return POS[id];\n"
           "}",
           "C18B-LAYOUT")
# Default view: fit-all on both layouts (the Cycle 18 centred
# k=1.95 crop is gone; the narrow viewBox fits the stage exactly).
patch_once("/* Cycle 18 (MN-BL-17): narrow-width graph defaults. At 390px the\n"
           "   900-unit viewBox renders at ~0.39x, so 12.5px node titles land\n"
           "   at ~5px — present but unreadable. Under the 860px breakpoint\n"
           "   the CSS raises label sizes (15/12/13px) and the initial view\n"
           "   starts zoomed to k=1.95 about the graph centre, so titles\n"
           "   render at ~11px without zooming. Desktop keeps {0,0,1}. */",
           "/* Cycle 18b (MN-BL-17): narrow-width graph defaults. The\n"
           "   portrait layout (NARROW_POS above) fits its whole\n"
           "   viewBox at k=1 with titles rendering >=11px at 390px,\n"
           "   so both layouts start fit-all at {0,0,1}; zoom, pinch\n"
           "   and pan work from there. */",
           "C18B-VIEW-COMMENT")
patch_once("function defaultView(){\n"
           "  if (!narrowGraph()) return {x:0, y:0, k:1};\n"
           "  var k = 1.95;\n"
           "  return {x: 450*(1-k), y: 260*(1-k), k: k};\n"
           "}",
           "function defaultView(){\n"
           "  /* Fit-all on both layouts: desktop 900x520, narrow the\n"
           "     portrait viewBox (the stage aspect-ratio matches it,\n"
           "     so nothing is cropped or letterboxed). */\n"
           "  return {x:0, y:0, k:1};\n"
           "}",
           "C18B-DEFAULTVIEW")
# Client->viewBox mapping reads the active viewBox dimensions
# (the pure helper keeps its 900x520 default for the desktop
# contract; svgPoint passes the active layout's dimensions).
patch_once("function svgPointFromRect(rect, cx, cy){\n"
           "  var s = Math.min(rect.width/900, rect.height/520);\n"
           "  var ox = (rect.width - 900*s)/2, oy = (rect.height - 520*s)/2;\n"
           "  return {x: (cx - rect.left - ox)/s, y: (cy - rect.top - oy)/s};\n"
           "}",
           "function svgPointFromRect(rect, cx, cy, vb){\n"
           "  var W = vb ? vb.w : 900, H = vb ? vb.h : 520;\n"
           "  var s = Math.min(rect.width/W, rect.height/H);\n"
           "  var ox = (rect.width - W*s)/2, oy = (rect.height - H*s)/2;\n"
           "  return {x: (cx - rect.left - ox)/s, y: (cy - rect.top - oy)/s};\n"
           "}",
           "C18B-SVGPOINT-RECT")
patch_once("  return svgPointFromRect(svg.getBoundingClientRect(), cx, cy);",
           "  var L = graphLayout();\n"
           "  return svgPointFromRect(svg.getBoundingClientRect(), cx, cy, {w: L.vbW, h: L.vbH});",
           "C18B-SVGPOINT")
# renderGraph: set the viewBox from the active layout and place
# edge labels from the layout's edge positions.
patch_once("function renderGraph(){\n"
           "  svg.innerHTML = \"\";",
           "function renderGraph(){\n"
           "  var L = graphLayout();\n"
           "  svg.setAttribute(\"viewBox\", \"0 0 \" + L.vbW + \" \" + L.vbH);\n"
           "  svg.innerHTML = \"\";",
           "C18B-RENDER-VIEWBOX")
patch_once("    var t=document.createElementNS(NS,\"text\");\n"
           "    var frac=(typeof e[3]===\"number\")?e[3]:0.5, ox=e[4]||0, oy=(typeof e[5]===\"number\")?e[5]:-6;",
           "    var t=document.createElementNS(NS,\"text\");\n"
           "    var ep = L.edgePos ? (L.edgePos[e[0]+\"->\"+e[1]] || [0.5,0,-10]) : [e[3],e[4],e[5]];\n"
           "    var frac=(typeof ep[0]===\"number\")?ep[0]:0.5, ox=ep[1]||0, oy=(typeof ep[2]===\"number\")?ep[2]:-6;",
           "C18B-RENDER-EDGEPOS")
# Narrow label abbreviations: the portrait layout cannot place the
# 201-unit "modern telling uses" label anywhere near its line
# (search-proven), so narrow draws the shorthand from
# NARROW_EDGE_LABEL; desktop keeps the full e[2] text.
patch_once("    t.textContent=e[2]; g.appendChild(t);",
           "    t.textContent = (L.edgePos && NARROW_EDGE_LABEL[e[0]+\"->\"+e[1]]) || e[2]; g.appendChild(t);",
           "C18B-RENDER-LABEL")
# Node drag: read/write the active layout's positions, clamp to
# the active viewBox (desktop: POS, [20,880]x[20,500] — identical
# to the old hardcoded bounds).
patch_once("  var pt0 = POS[id]; if (!pt0) return;",
           "  var pt0 = nodePos(id); if (!pt0) return;",
           "C18B-DRAG-READ")
patch_once("  /* client px -> graph units: the svg scales 900 viewBox units across\n"
           "     its displayed width, and the inner <g> adds the zoom factor. */\n"
           "  var ctm = svg.getScreenCTM(), scale = 0;\n"
           "  if (ctm && ctm.a) scale = ctm.a * view.k;\n"
           "  if (!scale){\n"
           "    var r = svg.getBoundingClientRect();\n"
           "    if (r.width) scale = (r.width / 900) * view.k;\n"
           "  }\n"
           "  if (!scale) return;\n"
           "  var nx = Math.max(20, Math.min(880, dragState.origX + dx / scale));\n"
           "  var ny = Math.max(20, Math.min(500, dragState.origY + dy / scale));\n"
           "  POS[dragState.id] = {x: Math.round(nx), y: Math.round(ny)};",
           "  /* client px -> graph units: the svg scales the active\n"
           "     viewBox units across its displayed width, and the\n"
           "     inner <g> adds the zoom factor. */\n"
           "  var ctm = svg.getScreenCTM(), scale = 0;\n"
           "  if (ctm && ctm.a) scale = ctm.a * view.k;\n"
           "  if (!scale){\n"
           "    var r = svg.getBoundingClientRect();\n"
           "    if (r.width) scale = (r.width / graphLayout().vbW) * view.k;\n"
           "  }\n"
           "  if (!scale) return;\n"
           "  var L = graphLayout();\n"
           "  var nx = Math.max(20, Math.min(L.vbW - 20, dragState.origX + dx / scale));\n"
           "  var ny = Math.max(20, Math.min(L.vbH - 20, dragState.origY + dy / scale));\n"
           "  (L.pos || POS)[dragState.id] = {x: Math.round(nx), y: Math.round(ny)};",
           "C18B-DRAG-WRITE")
# CSS: narrow label sizes for the portrait scale (titles render
# 18 x 348/560 = 11.19px at 390px; subs/edge 16.5 -> 10.25px)
# and a stage aspect-ratio matching the narrow viewBox (emitted
# from the same numbers, so the stage can never letterbox the
# portrait graph inside the old fixed 520px height).
patch_once("  @media (max-width:860px){\n"
           "    .node text{font-size:15px}\n"
           "    .node .sub{font-size:12px}\n"
           "    .edge-label{font-size:13px}\n"
           "    .graph-stage{touch-action:pan-y}",
           "  @media (max-width:860px){\n"
           "    .node text{font-size:18px}\n"
           "    .node .sub{font-size:16.5px}\n"
           "    .edge-label{font-size:16.5px}\n"
           f"    .graph-stage{{height:auto;aspect-ratio:{_narrow['vb_w']}/{_narrow['vb_h']};max-height:92vh}}\n"
           "    .graph-stage{touch-action:pan-y}",
           "C18B-CSS")

open(_HERE / (OUT + ".tmp"), "w").write(html)
print(f"WROTE {OUT}.tmp ({len(html.encode('utf-8'))} bytes; {len(html)} chars)")
print("Checks:")
print("  MN ids present:", sum(1 for t in m['theorems'] if t['id'] in html), f"/ {len(m['theorems'])}")
print("  theorem->theorem edge present:", '["sqrt2","pythagoras","depends on"' in html)
print("  'NQE' mentions:", html.count("NQE"), "| 'Theorem 8.7' mentions:", html.count("Theorem 8.7"))
print("  back-nav fix present:", "detailOrigin" in html and "Back to Graph" in html)
print("  detailOrigin occurrences:", html.count("detailOrigin"))

# ---- 13. Generated-HTML test suite (MN-BL-02, Cycle 4) ----
# A generator regression in the HTML users actually see must fail the
# build, not ship silently. Run test_prototype.py on the just-written
# TEMP output; only on PASS is it moved into place as the shipped
# output. A failure leaves the previous shipped output untouched and
# removes the broken temp file — a broken build never sits on disk
# as if shipped. (CI / pre-commit wiring is a future item, MN-BL-13,
# not claimed done.)
import subprocess as _subprocess
# Cycle 12: run the suite from this file's directory, so the
# generator works from ANY working directory (CI runs it from the
# repo root, where a bare "test_prototype.py" would not resolve).
_suite = _subprocess.run([sys.executable, "test_prototype.py", OUT + ".tmp"],
                         capture_output=True, text=True, cwd=str(_HERE))
print(_suite.stdout, end="")
if _suite.returncode != 0:
    print(_suite.stderr, end="", file=sys.stderr)
    try:
        os.remove(_HERE / (OUT + ".tmp"))
    except OSError:
        pass
    print("GENERATOR FAIL: generated-HTML test suite (MN-BL-02) failed — broken output NOT shipped; previous output untouched.")
    sys.exit(1)
os.replace(_HERE / (OUT + ".tmp"), _HERE / OUT)
print(f"SHIPPED {OUT}")
print("Generated-HTML test suite (MN-BL-02) PASS on generated output.")
----- END FILE model/build_prototype.py -----
----- BEGIN FILE model/test_prototype.py (sha256 b3ced9a05a0b07ea3fc631f44de7af8623babb98a736a1d41a31ebe7d9dbe4c4) -----
#!/usr/bin/env python3
"""MATHNET generated-HTML code/data test suite — MN-BL-02 (Cycle 4, Step 3a).

Checks the GENERATED HTML FILE's data and code presence — it is NOT a
browser/rendered-page check: it cannot see 390px layout, scroll
restoration behaviour, or how the page renders (the 390px layout was
verified live under MN-BL-03, done 6 Dec 2026; the mobile graph
usability fixes of MN-BL-17 are verified live by the parent after
upload). R5/R6/R6b are code-presence
checks, honestly labelled as such. Run against a generated prototype:

  python3 test_prototype.py [generated-prototype-v17.html] [mathnet-model-v1.json]

Exit 0 only if every check passes; exit 1 otherwise, with the failing
check named. No model file, prototype HTML or GitHub state is changed
by this script — it only reads them. The suite never crashes: a
malformed input fails with a named check, never a traceback.

Checks (backlog MN-BL-02):
  R1  Theorem count matches the model, with MN- IDs matching the model.
  R2  0 "NQE" / "Theorem 8.7" / "Jensen" strings in the page
      (case-insensitive).
  R3  Dependency edges: count derived from the model, every endpoint
      resolving to a theorem (legacy id) or concept id; the
      theorem->theorem edge sqrt2 -> pythagoras is present.
  R4  Evidence "tables" have 5 rows per proof: each PROOFS entry's
      evidence array is exactly the 5 dimension labels, values in
      {present, absent, unknown}, and the values match the model
      main proof's evidence for that theorem.
  R5  Back-nav + scroll-restoration CODE present (detailOrigin,
      openDetail(id, origin), dynamic back label, showView
      (detailOrigin), detailReturnScroll / detailReturnLevel /
      backFromDetail) — code-presence only, not a rendering check.
  R6  Wrapping CSS code present: `.term pre` wraps
      (white-space:pre-wrap, overflow-wrap:anywhere,
      word-break:break-word) and `td.note` wraps
      (overflow-wrap:anywhere, word-break:break-word) —
      code-presence only, not a rendering check.
  R7  Footer model counts match the model (theorems, proof records,
      dependency edges + theorem->theorem count, formal proofs,
      verification runs).
  R8  LEVELS visit arrays and POS (actually parsed, not substring
      search) contain all theorem legacy ids; no duplicate MN- IDs
      or proof ids in PROOFS. POS is parsed with extract_js_array
      (real json.loads) — Cycle 15: the Cycle 14 regex only masked
      the unquoted-key generator bug; a regex can "see" a key that
      JavaScript cannot parse.
  R9  Footer surfaces the latest Lean verification re-run from
      lean-test/runs/latest.json — result, run file, run_finished_utc
      and verify_file_sha256 prefix must match latest.json EXACTLY.
      If the latest run is ERROR, the page must also carry the
      prominent top-of-page banner with the wording "verification
      status unconfirmed" (and must not carry one when the latest run
      is PASS). If the latest run is FAIL, the page must carry the
      banner with the wording "verification FAILED" — and a FAIL
      banner is only lawful when NO formal proof in the model still
      claims verification_status == "verified" AND no proof with a
      formalisation still shows dimension 3 as "present" (the
      generator refuses a FAIL build otherwise — see
      build_prototype.py step 12b, Cycle 8 fail-closed build,
      Cycle 10 dim3 refinement). The banner's result group must
      equal the run result and its timestamp group must equal
      run_finished_utc (Cycle 10 — the Cycle 8 tightening claimed
      this but only ever checked the wording group). The footer
      qualification note must be present iff the latest run is not
      PASS. In the FAIL state the banner and the footer note must
      say the per-proof "Formal Lean verification" rows read
      "absent" and must NOT claim "present" rows exist (Cycle 12 —
      there are none: the generator refuses a FAIL build until every
      formalised proof's dimension 3 is "absent"). If latest.json
      is missing, malformed or SHA-mismatched, R9 FAILS (the
      generator refuses to ship in that case — see
      build_prototype.py step 12b).
  R12 Hero + Lean Centre copy derived from the model (counts, the
      VerifyClassics examples from the Lean file, the axiom audit
      from the latest run, the run-date ver-box) — the v15 page said
      "Four records" / "four classical theorems" / "the five checks"
      beside a footer claiming 7 theorems and 8 formal proofs.
  R13 Graph geometry at default zoom, with a conservative char-width
      estimate (no PIL in the suite): every label box inside the
      900x520 viewBox, no label-box overlap, no label on another
      node's circle, every edge label inside the viewBox and clear of
      node labels/circles. Cycle 18 (v16 live check): edge labels
      must also not overlap EACH OTHER and must not be crossed by a
      different edge's line — the two classes the live check found
      ("uses/uses" stacked, labels struck through in the crowded
      centre). (Line-vs-circle crossings are still not asserted:
      the one remaining crossing, sqrt2->fta through the bezout
      circle, is a known accepted residual — the line is drawn
      before the nodes, so the circle covers it; node-label
      line crossings are masked visually by the paint-order halo,
      Cycle 18.)
  R14 Graph interactivity present: hover-preview data (proofCount)
      + div, edge source + relationship on every EDGES entry,
      drag/highlight handlers. Cycle 18: the hover-preview
      placement clamp, the mobile graph handlers (pinch zoom,
      1:1 pan, scroll pass-through class, panel scroll-into-view),
      the node tap-target hit circles and the label halo CSS.
      Code/data presence only — the interaction logic is exercised
      by the node tests in the cycle break scripts.
  R15 Field-filter parity (Cycle 18, Gemini Cycle 18 (d)1): every
      PROOFS entry's field equals the model theorem's field AND is
      one of the field-filter <option> values emitted in the page,
      and the Explore and Graph filter selects carry the same
      option set. The geometric-series theorem shipped with field
      "Algebra" beside an "Algebra & series" option, so the filter
      hid it — no check compared fields to options.
  R16 Narrow portrait layout (Cycle 18b): the <=860px graph layout
      (NARROW_VIEWBOX / NARROW_POS / NARROW_EDGE_POS) verified the
      way R13 verifies desktop, with narrow metrics — every node
      and label inside the narrow viewBox (the all-nodes-visible
      proof at the fit-all default), no label overlaps, edge
      labels clear of labels/circles/lines, the stage
      aspect-ratio equal to the viewBox ratio, and rendered label
      sizes >=11px titles / >=10px subs+edge at 390px. The Cycle
      18 centred zoom cropped 11 of 15 nodes off a phone screen;
      R16 is the guard that cannot recur silently.
  R10 checkTag matches the model (Cycle 10): a PROOFS entry's
      checkTag is "lean" iff its main proof's dimension 3
      ("Formal Lean verification") is "present", else "none" —
      the generator derives it, never hardcodes it.
  R11 emitted JavaScript parses (Cycle 15): node --check on the
      page's <script> block when node is on PATH, and always a
      real JSON parse of every emitted data block (PROOFS,
      CONCEPTS, EDGES, POS, SHORT_LABEL). Either mechanism failing
      fails R11, and the generator refuses to ship (step 13).
      v14 shipped an unquoted `euclid-lemma` key — a JS
      SyntaxError that broke the whole app UI — because no check
      ever parsed the emitted JavaScript.
"""
import json
import re
import sys
from pathlib import Path

_HERE = Path(__file__).resolve().parent
# Cycle 12 (CI observation, runs #1–#4): the defaults used to be
# bare relative paths, so the suite only worked when run from
# model/ — CI runs `python3 model/test_prototype.py` from the repo
# root and died with "cannot read html/model". The defaults are now
# resolved from this file's own location, so the suite works from
# ANY working directory.
HTML = sys.argv[1] if len(sys.argv) > 1 else str(_HERE / "generated-prototype-v17.html")
MODEL = sys.argv[2] if len(sys.argv) > 2 else str(_HERE / "mathnet-model-v1.json")

DIM_LABELS = [
    "Established literature proof",
    "Peer-reviewed publication",
    "Formal Lean verification",
    "Independent reproduction",
    "AI contribution",
]
DIM_KEYS = [
    "established_proof_in_literature",
    "peer_reviewed_publication",
    "formal_lean_verification",
    "independent_reproduction",
    "ai_contribution",
]
VALUES = {"present", "absent", "unknown"}

fails = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (f" — {detail}" if detail else ""))
    if not ok:
        fails.append(name)


def extract_js_array(html, var):
    """Return the parsed JSON value of `var NAME = [...];` in the HTML.

    Returns None if the declaration is absent or unparseable — the
    caller fails a named check instead of crashing.
    """
    m = re.search(r"var " + re.escape(var) + r" = (\[.*?\]|\{.*?\});",
                  html, re.S)
    if not m:
        return None
    try:
        return json.loads(m.group(1))
    except (ValueError, json.JSONDecodeError):
        return None


print(f"MATHNET generated-HTML code/data test suite — MN-BL-02 (Cycle 4)")
print(f"  html={HTML} model={MODEL}")

try:
    html = open(HTML, encoding="utf-8").read()
except OSError as e:
    print(f"FAIL cannot read html: {e}")
    sys.exit(1)
try:
    model = json.load(open(MODEL, encoding="utf-8"))
except (OSError, ValueError) as e:
    print(f"FAIL cannot read model: {e}")
    sys.exit(1)

try:
    proofs = extract_js_array(html, "PROOFS")
    concepts = extract_js_array(html, "CONCEPTS")
    edges = extract_js_array(html, "EDGES")
    check("R0 PROOFS/CONCEPTS/EDGES parse as JSON",
          isinstance(proofs, list) and isinstance(concepts, list)
          and isinstance(edges, list),
          f"proofs={type(proofs).__name__} concepts={type(concepts).__name__} "
          f"edges={type(edges).__name__}")
    if not isinstance(proofs, list):
        proofs = []
    if not isinstance(concepts, list):
        concepts = []
    if not isinstance(edges, list):
        edges = []

    model_thm_ids = [t["id"] for t in model["theorems"]]
    legacy = {t["id"]: t["legacy_id"] for t in model["theorems"]}
    legacy_ids = set(legacy.values())
    concept_ids = {c["id"] for c in concepts if isinstance(c, dict)}

    # --- R1: theorem count matches the model, MN- IDs match the model ---
    # Cycle 12: the count is derived from the model, never hardcoded
    # (the old `len(proofs) == 4` would break the suite the day
    # theorem #5 is admitted).
    mn_ids = [p.get("mnId") if isinstance(p, dict) else None for p in proofs]
    check("R1 theorem count matches the model, MN- IDs match the model",
          len(proofs) == len(model["theorems"])
          and sorted(mn_ids) == sorted(model_thm_ids),
          f"{len(proofs)} proofs, mnIds={mn_ids}, model={model_thm_ids}")

    # --- R2: forbidden strings absent (case-insensitive) ---
    low = html.lower()
    bad = {s: low.count(s.lower()) for s in ("NQE", "Theorem 8.7", "Jensen")}
    check("R2 0 forbidden strings (NQE / Theorem 8.7 / Jensen, case-insensitive)",
          all(v == 0 for v in bad.values()), f"counts={bad}")

    # --- R3: edges resolve, count derived from the model ---
    tt_model = [d for d in model["dependencies"]
                if d["from_kind"] == "theorem" and d["to_kind"] == "theorem"]

    def edge_endpoints(e):
        """(source, target) of an edge, None for any missing element.

        A short or non-list edge must fail R3 as unresolved — never
        crash the suite with IndexError (Cycle 4 break test caught
        the first fix missing this: the unresolved comprehension
        itself indexed e[1]).
        """
        if isinstance(e, (list, tuple)):
            return (e[0] if len(e) > 0 else None,
                    e[1] if len(e) > 1 else None)
        return (None, None)

    unresolved = []
    for e in edges:
        a, b = edge_endpoints(e)
        if a not in legacy_ids | concept_ids or b not in legacy_ids | concept_ids:
            unresolved.append((a, b))
    tt_present = any(isinstance(e, (list, tuple)) and len(e) >= 2
                     and e[0] == "sqrt2" and e[1] == "pythagoras"
                     for e in edges)
    check("R3 edges count matches model, all endpoints resolve",
          len(edges) == len(model["dependencies"]) and not unresolved,
          f"{len(edges)} edges in page, {len(model['dependencies'])} in model, "
          f"unresolved={unresolved}")
    # Cycle 13, Gemini Cycle 13 (d)1: the count was `== 1` until
    # Cycle 13 — but admitting FTA adds a second theorem→theorem
    # edge (sqrt2 -> fta), so the count is now 2 and the old
    # equality would fail the suite on a lawful admission. The
    # Cycle 12 log §1 Finding 6 wrongly claimed this had already
    # been changed to >= 1; the file still had == 1 — the log was
    # wrong, the file is the truth, and this is the correction.
    check("R3b theorem->theorem edge sqrt2 -> pythagoras present",
          tt_present and len(tt_model) >= 1,
          f"model theorem->theorem edges={len(tt_model)}")

    # --- R4: evidence 5 rows per proof, labels + values match the model ---
    main_proof = {}
    for t in model["theorems"]:
        main = next((p for p in model["proofs"]
                     if p["theorem_id"] == t["id"]
                     and p["route_class"] == "main"), None)
        if main is None:
            check("R4 model main proof exists for every theorem", False,
                  f"no main proof for {t['id']}")
        else:
            main_proof[t["id"]] = main
    r4_ok = True
    r4_detail = []
    for p in proofs:
        if not isinstance(p, dict):
            r4_ok = False
            r4_detail.append(f"non-object PROOFS entry: {p!r}")
            continue
        ev = p.get("evidence")
        if not isinstance(ev, list) or len(ev) != 5:
            r4_ok = False
            r4_detail.append(f"{p.get('mnId')}: {len(ev) if isinstance(ev, list) else 'not-a-list'} rows")
            continue
        labels = [row[0] for row in ev if isinstance(row, list) and len(row) >= 2]
        values = [row[1] for row in ev if isinstance(row, list) and len(row) >= 2]
        if labels != DIM_LABELS or any(v not in VALUES for v in values):
            r4_ok = False
            r4_detail.append(f"{p.get('mnId')}: labels/values wrong: {labels} {values}")
            continue
        # values must match the model main proof's evidence, in DIM_KEYS order
        if p.get("mnId") not in main_proof:
            r4_ok = False
            r4_detail.append(f"{p.get('mnId')}: no such theorem in the model")
            continue
        expected = [main_proof[p["mnId"]]["evidence"][k]["value"] for k in DIM_KEYS]
        if values != expected:
            r4_ok = False
            r4_detail.append(f"{p.get('mnId')}: page values {values} != model {expected}")
    check("R4 evidence 5 rows per proof, labels + values match model",
          r4_ok and len(proofs) == len(model["theorems"]),
          "; ".join(r4_detail) if r4_detail else
          f"{len(proofs)} proofs x 5 rows, values match model")

    # --- R5: back-nav + scroll-restoration CODE present (code-presence only) ---
    needles = [
        "var detailOrigin = 'explore';",
        "function openDetail(id, origin){",
        "detailOrigin = origin || 'explore';",
        "showView(detailOrigin)",
        "backFromDetail",
        "detailReturnScroll = window.scrollY;",
        "detailReturnLevel = L.n;",
        "window.scrollTo({top:detailReturnScroll});",
        "Back to Graph",
        "Back to Proof Journey",
        "Back to Explore",
    ]
    missing = [n for n in needles if n not in html]
    check("R5 back-nav + scroll-restoration code present (code-presence only, not a rendering check)",
          not missing, f"missing={missing}" if missing else f"{len(needles)} needles present")

    # --- R6: wrapping CSS code present (code-presence only) ---
    term = re.search(r"\.term pre\{([^}]*)\}", html)
    note = re.search(r"table\.evidence td\.note\{([^}]*)\}", html)
    term_ok = bool(term) and all(s in term.group(1) for s in
                                 ("white-space:pre-wrap", "overflow-wrap:anywhere",
                                  "word-break:break-word"))
    note_ok = bool(note) and all(s in note.group(1) for s in
                                 ("overflow-wrap:anywhere", "word-break:break-word"))
    check("R6 lean code-block wrapping CSS present (.term pre) (code-presence only)",
          term_ok, f"rule={'found' if term else 'MISSING'}")
    check("R6b evidence-cell wrapping CSS present (td.note) (code-presence only)",
          note_ok, f"rule={'found' if note else 'MISSING'}")

    # --- R7: footer model counts match the model ---
    fm = re.search(
        r"Data model:.*?(\d+) theorems, (\d+) proof records, "
        r"(\d+) dependency edges \((\d+) theorem→theorem\), "
        r"(\d+) formal proofs, (\d+) verification runs\.", html)
    expected = (len(model["theorems"]), len(model["proofs"]),
                len(model["dependencies"]), len(tt_model),
                len(model["formal_proofs"]), len(model["verification_runs"]))
    # Cycle 15 (own finding): the template's original Data model
    # paragraph (stale "4 theorems…") used to survive alongside the
    # derived one, so the page showed two contradictory counts. The
    # generator now removes it — exactly one "Data model:" paragraph
    # may remain.
    _dm_count = html.count("Data model:")
    check("R7 footer model counts match the model",
          bool(fm) and tuple(int(x) for x in fm.groups()) == expected
          and _dm_count == 1,
          f"footer={fm.groups() if fm else 'NOT FOUND'} expected={expected}; "
          f"'Data model:' paragraphs={_dm_count} (must be 1)")

    # --- R8: LEVELS visit arrays + POS actually parsed (no substring search) ---
    # Cycle 15, Gemini Cycle 15 (c): the Cycle 14 regex
    # ([\w-]+):\{x: only masked the generator bug — it could "see"
    # the hyphenated key but never checked the JavaScript was valid.
    # POS is now parsed with extract_js_array (real json.loads):
    # unquoted keys (euclid-lemma:{...}) fail to parse, so R8 fails
    # on the exact bug that shipped in v14.
    pos_obj = extract_js_array(html, "POS")
    pos_ids = set(pos_obj.keys()) if isinstance(pos_obj, dict) else set()
    pos_ok = isinstance(pos_obj, dict) and pos_ids == legacy_ids
    levels_m = re.search(r"var LEVELS = \[(.*?)\n\];", html, re.S)
    visit_ids = set()
    levels_ok = False
    if levels_m:
        for visit in re.findall(r"visit:\[([^\]]*)\]", levels_m.group(1)):
            visit_ids |= set(re.findall(r'"([^"]+)"', visit))
        levels_ok = legacy_ids <= visit_ids
    check("R8 LEVELS visit arrays + POS (parsed) contain all theorem legacy ids",
          levels_ok and pos_ok,
          f"POS ids={sorted(pos_ids)} visit ids={sorted(visit_ids)} "
          f"legacy={sorted(legacy_ids)}")
    check("R8b no duplicate MN- IDs or proof ids",
          len(mn_ids) == len(set(mn_ids)) and
          len({p.get("id") if isinstance(p, dict) else None for p in proofs}) == len(proofs),
          f"mnIds={mn_ids}")

    # --- R9: footer surfaces the latest Lean verification re-run ---
    # Exact equality with latest.json: result, run file,
    # run_finished_utc and verify_file_sha256 prefix. Banner
    # presence AND wording must match the result (Cycle 8): ERROR
    # -> banner "verification status unconfirmed"; FAIL -> banner
    # "verification FAILED", lawful only when no formal proof still
    # claims verified; PASS -> no banner. The footer qualification
    # note must be present iff the latest run is not PASS. Missing /
    # malformed / SHA-mismatched latest.json FAILS R9 (the generator
    # refuses to ship in that case, so a committed page that fails R9
    # here is stale or hand-edited).
    latest_path = (Path(MODEL).resolve().parent.parent / "lean-test"
                   / "runs" / "latest.json")
    r9_ok = False
    r9_detail = ""
    try:
        latest = json.loads(latest_path.read_text(encoding="utf-8"))
        run_result = latest.get("result")
        run_file = latest.get("run_file")
        run_when = latest.get("run_finished_utc")
        lat_env = latest.get("environment", {})
        lat_sha = str(lat_env.get("verify_file_sha256", ""))
        model_env = model.get("environment", {})
        disk_sha = ""
        for _field, _rel in (("verify_file_sha256",
                              model_env.get("verify_file")),
                             ("test_file_sha256",
                              model_env.get("test_file"))):
            if _rel:
                import hashlib as _hl
                disk_sha = _hl.sha256(
                    (Path(MODEL).resolve().parent.parent / _rel
                     ).read_bytes()).hexdigest()
                if not (lat_env.get(_field) == model_env.get(_field)
                        == disk_sha):
                    raise ValueError(
                        f"latest.json {_field} mismatch: latest="
                        f"{str(lat_env.get(_field))[:12]} model="
                        f"{str(model_env.get(_field))[:12]} "
                        f"disk={disk_sha[:12]}")
        fm9 = re.search(
            r"Latest Lean verification re-run: <strong>(PASS|FAIL|ERROR)</strong>"
            r" — (\S+) \([^;]+; run_finished_utc ([^;]+); "
            r"verify_file_sha256 ([0-9a-f]{12})",
            html)
        banner_m = re.search(
            r'<div id="lean-check-banner"[^>]*>.*?Latest automated Lean '
            r"check: <strong>(PASS|FAIL|ERROR)</strong> \(([^)]+)\)"
            r" — (verification status unconfirmed|verification FAILED)\.",
            html, re.S)
        # Banner group(1) must equal the run result; group(2) must
        # equal run_finished_utc; the wording must match the result.
        # Cycle 10, Gemini Cycle 9 (c) Gap 3 / (a): the Cycle 8
        # code only ever checked group(3) — a banner claiming the
        # wrong result or the wrong timestamp passed. All three
        # groups are asserted now.
        expected_wording = {"ERROR": "verification status unconfirmed",
                            "FAIL": "verification FAILED"}.get(run_result)
        # PASS expects no banner at all, so there is no wording to
        # check; ERROR/FAIL require the banner with the exact wording.
        banner_wording_ok = (True if run_result == "PASS" else
                             bool(banner_m) and bool(expected_wording)
                             and banner_m.group(1) == run_result
                             and banner_m.group(2) == run_when
                             and banner_m.group(3) == expected_wording)
        # A FAIL banner is only lawful when no formal proof still
        # claims verified (Cycle 8 fail-closed build) AND no proof
        # with a formalisation still shows dimension 3 as "present"
        # (Cycle 10, Gemini Cycle 9 (c) Gap 2 — the generator
        # refuses a FAIL build on either condition, so R9 must
        # mirror both).
        still_verified = [f["id"] for f in model.get("formal_proofs", [])
                          if f.get("verification_status") == "verified"]
        dim3_present = [p["id"] for p in model.get("proofs", [])
                        if p.get("formalisation")
                        and p.get("evidence", {}).get(
                            "formal_lean_verification", {}).get("value")
                        == "present"]
        fail_banner_lawful = (run_result != "FAIL"
                              or (not still_verified
                                  and not dim3_present))
        banner_ok = ((run_result in ("FAIL", "ERROR")) == bool(banner_m)
                     and banner_wording_ok and fail_banner_lawful)
        # Footer qualification note present iff result != PASS.
        note_m = re.search(
            r"Note: the latest re-run (did not pass|FAILED) —",
            html)
        note_ok = (run_result != "PASS") == bool(note_m)
        if note_m and run_result != "PASS":
            note_ok = note_ok and (
                (run_result == "ERROR"
                 and note_m.group(1) == "did not pass")
                or (run_result == "FAIL"
                    and note_m.group(1) == "FAILED"))
        # Cycle 12, Gemini Cycle 11 (c) Defect 2: in the FAIL state
        # the banner and the footer note must say the per-proof
        # "Formal Lean verification" rows read "absent" and must NOT
        # claim "present" rows exist — there are none (the generator
        # refuses a FAIL build until every formalised proof's
        # dimension 3 is "absent"). The ERROR wording keeps its
        # "present" rows claim: in the ERROR state the proofs still
        # claim verified and the rows really are on the page.
        fail_text_ok = True
        fail_text_detail = ""
        if run_result == "FAIL":
            banner_full_m = re.search(
                r'<div id="lean-check-banner"[^>]*>(.*?)</div>',
                html, re.S)
            banner_full = banner_full_m.group(1) if banner_full_m else ""
            note_full_m = re.search(
                r"Note: the latest re-run FAILED —(.*?)</em>",
                html, re.S)
            note_full = note_full_m.group(0) if note_full_m else ""
            fail_text_ok = ("absent" in banner_full
                            and "present" not in banner_full
                            and "absent" in note_full
                            and "present" not in note_full)
            fail_text_detail = (f"FAIL banner text={'OK' if ('absent' in banner_full and 'present' not in banner_full) else 'WRONG'}; "
                                f"FAIL footer note text={'OK' if ('absent' in note_full and 'present' not in note_full) else 'WRONG'}")
        if (fm9 and fm9.group(1) == run_result
                and fm9.group(2) == run_file
                and fm9.group(3) == run_when
                and lat_sha.startswith(fm9.group(4))
                and banner_ok and note_ok and fail_text_ok):
            r9_ok = True
            r9_detail = (f"footer shows {run_result} — {run_file} "
                         f"({run_when}, sha {fm9.group(4)}…); "
                         f"banner {'present' if banner_m else 'absent'} "
                         f"with result wording; footer note "
                         f"{'present' if note_m else 'absent'} "
                         f"as required for {run_result}")
        else:
            r9_detail = (f"latest.json result={run_result} file={run_file} "
                         f"when={run_when} sha={lat_sha[:12]}; footer="
                         f"{fm9.groups() if fm9 else 'NOT FOUND'}; "
                         f"banner={'present' if banner_m else 'absent'} "
                         f"(required iff FAIL/ERROR, result + timestamp "
                         f"+ wording must match latest.json); banner "
                         f"groups={banner_m.groups() if banner_m else 'NONE'}; "
                         f"footer note={'present' if note_m else 'absent'} "
                         f"(required iff not PASS); still-verified proofs="
                         f"{still_verified}; dim3 still present="
                         f"{dim3_present}"
                         + (f"; {fail_text_detail}" if fail_text_detail else ""))
    except (OSError, ValueError) as e:
        r9_detail = f"latest.json unreadable or mismatched ({latest_path}): {e}"
    check("R9 footer latest Lean re-run matches latest.json exactly "
          "(result + run file + run_finished_utc + sha prefix; banner "
          "iff FAIL/ERROR with result + timestamp + wording; FAIL banner "
          "only when no proof still claims verified and no formalised "
          "proof's dim3 is still present; footer note iff not PASS)",
          r9_ok, r9_detail)

    # --- R10: checkTag matches the model (Cycle 10, (c) Gap 2) ---
    # The generator derives checkTag from the main proof's dimension
    # 3: "lean" iff "Formal Lean verification" is "present", else
    # "none". A hardcoded "lean" would keep a flipped proof under
    # the page's Lean filter.
    r10_ok = True
    r10_detail = []
    for p in proofs:
        if not isinstance(p, dict):
            continue
        main = main_proof.get(p.get("mnId"))
        if main is None:
            continue
        expected_tag = ("lean" if main["evidence"]
                        ["formal_lean_verification"]["value"] == "present"
                        else "none")
        if p.get("checkTag") != expected_tag:
            r10_ok = False
            r10_detail.append(
                f"{p.get('mnId')}: checkTag={p.get('checkTag')!r} "
                f"expected {expected_tag!r} (dim3="
                f"{main['evidence']['formal_lean_verification']['value']})")
    check("R10 checkTag matches the model (lean iff formal Lean "
          "verification present, else none)",
          r10_ok and len(proofs) == len(model["theorems"]),
          "; ".join(r10_detail) if r10_detail else
          f"{len(proofs)} proofs, checkTag derived from dim3")

    # --- R11: emitted JavaScript parses (Cycle 15, Gemini Cycle 15 (c)) ---
    # v14 shipped `euclid-lemma:{x:775,y:430}` — a JS SyntaxError
    # that broke the entire app UI in a browser — because no check
    # ever parsed the emitted JavaScript; the R8 regex only masked
    # it. Two mechanisms, both recorded in the detail:
    #   (1) if `node` is on PATH, node --check on the page's whole
    #       <script> block — a real JS parse of everything the
    #       browser will execute;
    #   (2) ALWAYS: json.loads of every emitted JSON data block
    #       (PROOFS, CONCEPTS, EDGES, POS, SHORT_LABEL) via
    #       extract_js_array — the data blocks are JSON by
    #       construction, so an unquoted key or a truncated block
    #       fails here even where node is unavailable (e.g. a minimal
    #       CI image). Either mechanism failing fails R11, and the
    #       generator refuses to ship (step 13 runs this suite).
    import shutil as _shutil
    import subprocess as _subprocess
    import tempfile as _tempfile
    r11_detail = []
    r11_ok = True
    _script_ms = re.findall(r"<script>(.*?)</script>", html, re.S)
    _node = _shutil.which("node")
    _tf_path = None
    if _node:
        try:
            with _tempfile.NamedTemporaryFile("w", suffix=".js",
                                              delete=False,
                                              encoding="utf-8") as _tf:
                _tf.write("\n".join(_script_ms))
                _tf_path = _tf.name
            _node_run = _subprocess.run([_node, "--check", _tf_path],
                                        capture_output=True, text=True)
            if _node_run.returncode != 0:
                r11_ok = False
                _err_lines = _node_run.stderr.strip().splitlines()
                r11_detail.append("node --check FAILED: "
                                  + (_err_lines[0] if _err_lines else ""))
            else:
                r11_detail.append(f"node --check OK "
                                  f"({len(_script_ms)} script block(s))")
        except OSError as _e:
            r11_ok = False
            r11_detail.append(f"node --check could not run: {_e}")
        finally:
            if _tf_path:
                try:
                    Path(_tf_path).unlink()
                except OSError:
                    pass
    else:
        r11_detail.append("node not on PATH — JS syntax check falls "
                          "back to JSON data-block parse only")
    for _var in ("PROOFS", "CONCEPTS", "EDGES", "POS", "SHORT_LABEL"):
        if extract_js_array(html, _var) is None:
            r11_ok = False
            r11_detail.append(f"{_var} block does not parse as JSON")
    check("R11 emitted JavaScript parses (node --check on <script> "
          "+ JSON parse of data blocks)",
          r11_ok and len(_script_ms) >= 1,
          "; ".join(r11_detail) if r11_detail else "no script block found")

    # --- R12: hero + Lean Centre copy derived from the model (Cycle 16,
    #       live-page fixes #1 and #2) ---
    # v15 shipped a hero saying "Four records" / "4 established proven
    # results" and a Lean Centre saying "the four classical theorems" /
    # "the five checks" beside a footer claiming 7 theorems and 8
    # formal proofs. The generator now derives all of it: hero counts
    # from len(theorems), Lean Centre counts from the formalised
    # theorems / formal proofs, the VerifyClassics examples from the
    # Lean file, the axiom audit from the latest run record. Assert the
    # derived strings are present and the four known-stale strings are
    # gone; the old v15 HTML fails this check.
    import datetime as _dt
    _NUMWORDS = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five",
                 6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten",
                 11: "eleven", 12: "twelve"}
    _nw = lambda n: _NUMWORDS.get(n, str(n))
    _n_thm = len(model["theorems"])
    _n_form = len({p["theorem_id"] for p in model["proofs"]
                   if p.get("formalisation")})
    _n_fml = len(model["formal_proofs"])
    r12_detail = []
    r12_ok = True
    if f"{_nw(_n_thm).capitalize()} records here are established results" not in html:
        r12_ok = False
        r12_detail.append("hero tagline does not carry the model theorem count")
    if f"<b>{_n_thm}</b>&nbsp; established proven results" not in html:
        r12_ok = False
        r12_detail.append("hero pill does not carry the model theorem count")
    if f"the {_nw(_n_form)} classical theorems" not in html:
        r12_ok = False
        r12_detail.append("Lean section-sub does not carry the formalised-theorem count")
    if f"VerifyClassics.lean — the {_nw(_n_fml)} checks" not in html:
        r12_ok = False
        r12_detail.append("VerifyClassics heading does not carry the formal-proof count")
    for _stale in ("four classical theorems", "the five checks",
                   "four results exists", "four theorems were type-checked",
                   "Four records here are established results",
                   "<b>4</b>&nbsp; established proven results"):
        if _stale in html:
            r12_ok = False
            r12_detail.append(f"stale copy still present: {_stale!r}")
    # The VerifyClassics <pre> must show every formal proof's
    # declaration, and the axiom audit <pre> every declaration's axiom
    # line — both derived from the Lean file / latest run, not from a
    # stale 5-example excerpt.
    _vc_m = re.search(r"VerifyClassics\.lean — the .*? checks</span></div>\s*<pre>(.*?)</pre>",
                      html, re.S)
    _ax_m = re.search(r"Axiom audit — #print axioms.*?</span></div>\s*<pre>(.*?)</pre>",
                      html, re.S)
    _decls = [f["mathlib_declaration"] for f in model["formal_proofs"]]
    if not _vc_m:
        r12_ok = False
        r12_detail.append("VerifyClassics code block not found")
    else:
        for _d in _decls:
            if _d not in _vc_m.group(1):
                r12_ok = False
                r12_detail.append(f"VerifyClassics block missing declaration {_d}")
    if not _ax_m:
        r12_ok = False
        r12_detail.append("axiom audit block not found")
    else:
        for _d in _decls:
            # Cycle 17 (Gemini Cycle 17 (e)1): a declaration with no
            # axioms is emitted as "'D' does not depend on any axioms"
            # (build_prototype.py step 14) — either phrasing proves the
            # declaration is audited; the old exact "depends on axioms:"
            # assertion falsely failed an axiom-free theorem.
            if (f"'{_d}' depends on axioms:" not in _ax_m.group(1)
                    and f"'{_d}' does not depend on any axioms" not in _ax_m.group(1)):
                r12_ok = False
                r12_detail.append(f"axiom audit missing declaration {_d}")
    # Run-date ver-box carries the latest run's date (same source as R9).
    try:
        _latest12 = json.loads(latest_path.read_text(encoding="utf-8"))
        _run_date12 = _dt.datetime.fromisoformat(
            _latest12.get("run_finished_utc", "")).strftime("%-d %b %Y")
        if f"{_run_date12} · two runs" not in html:
            r12_ok = False
            r12_detail.append(f"Run-date ver-box does not say {_run_date12}")
    except (OSError, ValueError) as _e:
        r12_ok = False
        r12_detail.append(f"latest.json unreadable for run date: {_e}")
    check("R12 hero + Lean Centre copy derived from the model "
          "(counts, VerifyClassics examples, axiom audit, run date)",
          r12_ok,
          "; ".join(r12_detail) if r12_detail else
          f"{_n_thm} theorems, {_n_form} formalised, {_n_fml} formal proofs")

    # --- R13: graph geometry at default zoom (Cycle 16, live-page
    #       fix #3; Cycle 18 extension) ---
    # The v15 layout had the sqrt2 label + sub sitting on the bezout
    # node circle. The suite cannot use PIL (CI runs on ubuntu-latest
    # with no font files guaranteed), so widths are estimated with
    # font-realistic margins: 7.0px/char for 12.5px proportional sans
    # (the widest label measures 6.74px/char in DejaVu Sans 13px);
    # 6.1px/char for 10px mono and 6.7px/char for 10.5px mono —
    # monospace advance is 0.6em by definition (DejaVu Sans Mono
    # measures 6.02px at 10px, 6.62px at 11px). (The first R13 draft
    # used 6.5px/char for both mono sizes and false-positived on a
    # 0.75 x 0.5px corner graze between the euclid-lemma->bezout
    # "proved by" label and the sum sub — the PIL checker measures a
    # real 2.6px gap there.) The offline checker (cycle16-work/
    # verify_layout.py) measured the same layout with real DejaVu
    # metrics and found 0 problems. Assert: every label box inside
    # the 900x520 viewBox, no two label boxes from different nodes
    # overlap, no label box on another node's circle, every edge label
    # inside the viewBox and clear of node labels/circles. Cycle 18
    # (v16 live check found edge labels overlapping each other and
    # crossed by other lines in the crowded centre): edge-label
    # boxes must also not overlap each other, and no edge-label box
    # may be crossed by a DIFFERENT edge's line segment (slab-method
    # segment/AABB test; a label's own line passes behind its halo
    # by design and is excluded). Line-vs-circle crossings are still
    # NOT asserted: the one remaining crossing (sqrt2->fta through
    # bezout) is a known accepted residual — the line is drawn before
    # the nodes, so the bezout circle covers it. Node label/sub
    # boxes crossed by lines are likewise not asserted: lines
    # incident to a node necessarily pass its label zone; the
    # Cycle 18 paint-order halo on .node text masks them visually
    # (the live defect was glyphs struck through, now haloed).
    _pos = extract_js_array(html, "POS")
    _short = extract_js_array(html, "SHORT_LABEL") or {}
    _r13_detail = []
    _r13_ok = True
    if not isinstance(_pos, dict) or not _pos:
        _r13_ok = False
        _r13_detail.append("POS block missing or not a dict")
    else:
        _W_LBL, _W_SUB, _W_EDGE = 7.0, 6.1, 6.7
        _boxes = []  # (kind, id, x0, y0, x1, y1, text)
        _circs = []  # (id, x, y, r)
        for _p in proofs:
            if not isinstance(_p, dict):
                continue
            _pid = _p["id"]
            _pt = _pos.get(_pid)
            if _pt is None:
                _r13_ok = False
                _r13_detail.append(f"POS missing theorem {_pid}")
                continue
            _lab = _short.get(_pid) or _p["title"].split(" — ")[0]
            _lw = len(_lab) * _W_LBL
            _boxes.append(("thm-label", _pid, _pt["x"] - _lw / 2, _pt["y"] + 41,
                           _pt["x"] + _lw / 2, _pt["y"] + 55, _lab))
            _sw = len(_p.get("field", "")) * _W_SUB
            _boxes.append(("thm-sub", _pid, _pt["x"] - _sw / 2, _pt["y"] + 57,
                           _pt["x"] + _sw / 2, _pt["y"] + 69, _p.get("field", "")))
            _circs.append((_pid, _pt["x"], _pt["y"], 30))
        for _c in concepts:
            if not isinstance(_c, dict):
                continue
            _lw = len(_c.get("label", "")) * _W_LBL
            _boxes.append(("cpt-label", _c["id"], _c["x"] - _lw / 2, _c["y"] + 23,
                           _c["x"] + _lw / 2, _c["y"] + 37, _c.get("label", "")))
            _sw = len(_c.get("sub", "")) * _W_SUB
            _boxes.append(("cpt-sub", _c["id"], _c["x"] - _sw / 2, _c["y"] + 38,
                           _c["x"] + _sw / 2, _c["y"] + 50, _c.get("sub", "")))
            _circs.append((_c["id"], _c["x"], _c["y"], 11))
        for _b in _boxes:
            if _b[2] < 0 or _b[4] > 900 or _b[3] < 0 or _b[5] > 520:
                _r13_ok = False
                _r13_detail.append(f"label out of viewBox: {_b[0]} {_b[1]} {_b[6]!r} "
                                   f"x[{_b[2]:.0f},{_b[4]:.0f}] y[{_b[3]:.0f},{_b[5]:.0f}]")
        for _i in range(len(_boxes)):
            for _j in range(_i + 1, len(_boxes)):
                _a, _b = _boxes[_i], _boxes[_j]
                if _a[1] == _b[1]:
                    continue
                if _a[2] < _b[4] and _b[2] < _a[4] and _a[3] < _b[5] and _b[3] < _a[5]:
                    _r13_ok = False
                    _r13_detail.append(f"label overlap: {_a[0]} {_a[1]} {_a[6]!r} vs "
                                       f"{_b[0]} {_b[1]} {_b[6]!r}")
        def _box_circle(_b, _c):
            _cx = max(_b[2], min(_c[1], _b[4]))
            _cy = max(_b[3], min(_c[2], _b[5]))
            return (_cx - _c[1]) ** 2 + (_cy - _c[2]) ** 2 < _c[3] ** 2
        for _b in _boxes:
            for _c in _circs:
                if _c[0] == _b[1]:
                    continue
                if _box_circle(_b, _c):
                    _r13_ok = False
                    _r13_detail.append(f"label on node: {_b[0]} {_b[1]} {_b[6]!r} "
                                       f"overlaps node {_c[0]} r={_c[3]}")
        # Edge labels: position from POS + e[3..5] with the renderer's
        # defaults (frac 0.5, ox 0, oy -6); label text is e[2].
        def _node_xy(_eid):
            for _c in concepts:
                if isinstance(_c, dict) and _c["id"] == _eid:
                    return _c["x"], _c["y"]
            _pt = _pos.get(_eid)
            return (_pt["x"], _pt["y"]) if _pt else None
        _edge_boxes = []  # (edge, x0, y0, x1, y1) — Cycle 18 (i)/(ii)
        for _e in edges:
            if not isinstance(_e, list) or len(_e) < 6:
                continue
            _a_xy = _node_xy(_e[0])
            _b_xy = _node_xy(_e[1])
            if _a_xy is None or _b_xy is None:
                continue
            _frac = _e[3] if isinstance(_e[3], (int, float)) else 0.5
            _ox = _e[4] or 0
            _oy = _e[5] if isinstance(_e[5], (int, float)) else -6
            _lx = _a_xy[0] + (_b_xy[0] - _a_xy[0]) * _frac + _ox
            _ly = _a_xy[1] + (_b_xy[1] - _a_xy[1]) * _frac + _oy
            _lw = len(str(_e[2])) * _W_EDGE
            _eb = (_lx - _lw / 2, _ly - 6, _lx + _lw / 2, _ly + 6)
            _edge_boxes.append((_e, _eb))
            if _eb[0] < 0 or _eb[2] > 900 or _eb[1] < 0 or _eb[3] > 520:
                _r13_ok = False
                _r13_detail.append(f"edge label out of viewBox: {_e[2]!r} at ({_lx:.0f},{_ly:.0f})")
            for _b in _boxes:
                if _eb[0] < _b[4] and _b[2] < _eb[2] and _eb[1] < _b[5] and _b[3] < _eb[3]:
                    _r13_ok = False
                    _r13_detail.append(f"edge label {_e[2]!r} overlaps {_b[0]} {_b[1]} {_b[6]!r}")
            for _c in _circs:
                if _c[0] in (_e[0], _e[1]):
                    continue
                if _box_circle((None, None, _eb[0], _eb[1], _eb[2], _eb[3], None), _c):
                    _r13_ok = False
                    _r13_detail.append(f"edge label {_e[2]!r} on node {_c[0]} r={_c[3]}")
        # Cycle 18 (i): no two edge-label boxes overlap (the v16 live
        # check's "uses/uses" stack — R13 never compared edge labels
        # to each other).
        for _i in range(len(_edge_boxes)):
            for _j in range(_i + 1, len(_edge_boxes)):
                _ei, _bi = _edge_boxes[_i]
                _ej, _bj = _edge_boxes[_j]
                if (_bi[0] < _bj[2] and _bj[0] < _bi[2]
                        and _bi[1] < _bj[3] and _bj[1] < _bi[3]):
                    _r13_ok = False
                    _r13_detail.append(
                        f"edge labels overlap: {_ei[2]!r} ({_ei[0]}->{_ei[1]}) "
                        f"vs {_ej[2]!r} ({_ej[0]}->{_ej[1]})")
        # Cycle 18 (ii): no edge-label box is crossed by a DIFFERENT
        # edge's line segment (slab-method segment/AABB test). The
        # label's own line is excluded — it passes behind the label's
        # halo by design.
        def _seg_hits_box(_x1, _y1, _x2, _y2, _bx0, _by0, _bx1, _by1):
            _dx, _dy = _x2 - _x1, _y2 - _y1
            _t0, _t1 = 0.0, 1.0
            for _p, _q in ((-_dx, _x1 - _bx0), (_dx, _bx1 - _x1),
                           (-_dy, _y1 - _by0), (_dy, _by1 - _y1)):
                if _p == 0:
                    if _q < 0:
                        return False
                else:
                    _t = _q / _p
                    if _p < 0:
                        _t0 = max(_t0, _t)
                    else:
                        _t1 = min(_t1, _t)
                    if _t0 > _t1:
                        return False
            return True
        for _e, _eb in _edge_boxes:
            for _o in edges:
                if not isinstance(_o, list) or len(_o) < 2 or _o is _e:
                    continue
                _oa = _node_xy(_o[0])
                _ob = _node_xy(_o[1])
                if _oa is None or _ob is None:
                    continue
                if _seg_hits_box(_oa[0], _oa[1], _ob[0], _ob[1],
                                 _eb[0], _eb[1], _eb[2], _eb[3]):
                    _r13_ok = False
                    _r13_detail.append(
                        f"edge label {_e[2]!r} ({_e[0]}->{_e[1]}) crossed "
                        f"by line {_o[0]}->{_o[1]}")
    check("R13 graph geometry at default zoom (labels in viewBox, no "
          "label overlap, no label on node, edge labels clear of "
          "nodes, each other and other lines)",
          _r13_ok,
          "; ".join(_r13_detail) if _r13_detail else
          f"{len(_boxes) if isinstance(_pos, dict) and _pos else 0} label boxes, "
          f"{len(edges) if isinstance(edges, list) else 0} edge labels")

    # --- R14: graph interactivity present (Cycle 16, Jake's ask) ---
    # The old v15 HTML has none of these features, so it fails R14:
    # hover preview data + div, edge relationship labels + sources,
    # drag/highlight handlers. This is a code/data-presence check, not
    # a DOM interaction test — no headless browser exists on the
    # build VM, so the interaction logic itself is exercised by the
    # node test in cycle16-break-scripts/break_interactivity.py,
    # which runs the emitted dependencyChain against the real emitted
    # EDGES/PROOFS data.
    _TT_RELS = {"depends_on", "uses_definition", "proves_using",
                "generalises", "specialises", "enables"}
    r14_detail = []
    r14_ok = True
    for _frag in ('id="node-preview"', 'id="npv-title"', 'id="npv-plain"',
                  'id="npv-count"', 'id="edge-info"', 'id="ei-title"',
                  'id="ei-rel"', 'id="ei-src"',
                  "function dependencyChain", "function showNodePreview",
                  "function showEdgeInfo", "function startNodeDrag",
                  "function onNodeClick", "function clearHighlight",
                  "function hideNodePreview", "function hideEdgeInfo",
                  "edge-hit", "getScreenCTM", "suppressClick",
                  "mouseenter", "highlightChain",
                  # Cycle 17: touch node drag (mouse-only drag was the
                  # Cycle 17 verdict's honest limit) — the node
                  # touchstart hands a Touch to startNodeDrag and the
                  # window touchmove drives the same moveNodeDrag as
                  # the mouse path.
                  "startNodeDrag(ev.touches[0]",
                  "moveNodeDrag(ev.touches[0].clientX",
                  # Cycle 18: hover-preview placement clamp (the v16
                  # live check found the card clipped at the graph's
                  # left edge), mobile graph usability (MN-BL-17:
                  # narrow default view, pinch zoom, 1:1 pan,
                  # scroll pass-through class, panel scroll-into-
                  # view), node tap-target hit circles, and the
                  # node-label paint-order halo (STEP 4).
                  "function previewPlacement",
                  "function defaultView",
                  "function narrowGraph",
                  "function pinchView",
                  "function svgPointFromRect",
                  "graph-zoomed",
                  "scrollIntoView",
                  'setAttribute("class","hit")',
                  "paint-order:stroke;stroke:#020304;stroke-width:3.5px",
                  ".graph-stage{touch-action:pan-y}",
                  ".graph-stage.graph-zoomed{touch-action:none}",
                  ".node{touch-action:none}",
                  # Cycle 18b: narrow portrait re-layout — layout
                  # selection, narrow data blocks, viewBox switch,
                  # stage aspect-ratio (geometry itself is R16).
                  "function layoutFor",
                  "function graphLayout",
                  "var NARROW_VIEWBOX",
                  "var NARROW_POS",
                  "var NARROW_EDGE_POS",
                  "var NARROW_EDGE_LABEL",
                  'setAttribute("viewBox"',
                  ".graph-stage{height:auto;aspect-ratio:"):
        if _frag not in html:
            r14_ok = False
            r14_detail.append(f"missing: {_frag}")
    # Cycle 17 (Gemini Cycle 17 (e)2): proofCount is derived from the
    # model for EVERY theorem — expected_count = the number of proof
    # records whose theorem_id is this theorem. The old hardcoded
    # pythagoras == 3 check drifted silently the day a theorem gained
    # or lost an alternative proof.
    _expected_counts = {t["legacy_id"]: sum(1 for p in model["proofs"]
                                            if p["theorem_id"] == t["id"])
                        for t in model["theorems"]}
    for _p in proofs:
        if not isinstance(_p, dict):
            continue
        _pc = _p.get("proofCount")
        if not isinstance(_pc, int) or _pc < 1:
            r14_ok = False
            r14_detail.append(f"{_p.get('id')}: proofCount missing or < 1")
        elif _pc != _expected_counts.get(_p.get("id")):
            r14_ok = False
            r14_detail.append(f"{_p.get('id')}: proofCount={_pc}, expected "
                              f"{_expected_counts.get(_p.get('id'))} from the model")
    for _e in edges:
        if not isinstance(_e, list) or len(_e) != 8:
            r14_ok = False
            r14_detail.append(f"edge {_e} does not carry source + relationship (8 elements)")
            continue
        if not _e[6]:
            r14_ok = False
            r14_detail.append(f"edge {_e[0]}->{_e[1]}: source title empty")
        if _e[7] not in _TT_RELS:
            r14_ok = False
            r14_detail.append(f"edge {_e[0]}->{_e[1]}: relationship {_e[7]!r} not in §3.2.6 set")
    check("R14 graph interactivity present (hover preview data + div, "
          "edge source + relationship, drag/highlight handlers)",
          r14_ok,
          "; ".join(r14_detail) if r14_detail else
          f"{len(proofs)} PROOFS with proofCount, {len(edges)} EDGES with source + relationship")

    # --- R15: field-filter parity (Cycle 18, Gemini Cycle 18 (d)1) ---
    # The geometric-series theorem shipped with field "Algebra"
    # beside an "Algebra & series" filter <option>: the filter uses
    # exact string equality, so selecting "Algebra & series" hid it,
    # and no check compared fields to options (363 model checks and
    # 15 prototype checks all passed). Assert the full chain:
    # model field == emitted PROOFS field, emitted field is one of
    # the page's filter <option> values, and the Explore
    # (#search-field) and Graph (#filter-field) selects carry the
    # SAME option set (drift between them would hide a theorem in
    # one view only). Option values are HTML-unescaped (&amp; -> &)
    # before comparison. An option no theorem uses yet is reported
    # in the detail, not failed: a field option may lawfully be
    # added ahead of its first theorem (Wave 2 prep) — what must
    # never happen is a theorem field with no matching option.
    def _select_options(_sel_id):
        _m = re.search(r'<select id="' + re.escape(_sel_id) +
                       r'"[^>]*>(.*?)</select>', html, re.S)
        if not _m:
            return None
        return [v.replace("&amp;", "&") for v in
                re.findall(r'<option value="([^"]*)"', _m.group(1))]
    _graph_opts = _select_options("filter-field")
    _explore_opts = _select_options("search-field")
    r15_detail = []
    r15_ok = True
    if _graph_opts is None or _explore_opts is None:
        r15_ok = False
        r15_detail.append(f"filter select missing: graph={_graph_opts} "
                          f"explore={_explore_opts}")
        _opts = []
    else:
        _opts = [o for o in _graph_opts if o != "all"]
        if sorted(_graph_opts) != sorted(_explore_opts):
            r15_ok = False
            r15_detail.append(f"filter option sets differ: graph="
                              f"{_graph_opts} explore={_explore_opts}")
    _model_fields = {t["legacy_id"]: t.get("field")
                     for t in model["theorems"]}
    for _p in proofs:
        if not isinstance(_p, dict):
            continue
        _f = _p.get("field")
        if _f != _model_fields.get(_p.get("id")):
            r15_ok = False
            r15_detail.append(f"{_p.get('id')}: page field {_f!r} != "
                              f"model field "
                              f"{_model_fields.get(_p.get('id'))!r}")
        if _f not in _opts:
            r15_ok = False
            r15_detail.append(f"{_p.get('id')} ({_p.get('mnId')}): field "
                              f"{_f!r} is not a filter option {_opts} — "
                              "the area filter would hide this theorem")
    _used = {_p.get("field") for _p in proofs if isinstance(_p, dict)}
    _unused = [o for o in _opts if o not in _used]
    check("R15 field-filter parity (every theorem field is a filter "
          "<option>, model == page, both selects agree)",
          r15_ok,
          "; ".join(r15_detail) if r15_detail else
          f"{len(proofs)} fields all in options {_opts}"
          + (f"; unused options: {_unused}" if _unused else ""))

    # --- R16: narrow portrait layout geometry (Cycle 18b) ---
    # The Cycle 18 narrow view (k=1.95 centred on the desktop
    # layout) made labels readable but cropped 11 of 15 nodes off
    # a 390px screen. Cycle 18b gives the <=860px breakpoint its
    # own portrait viewBox + positions (model/narrow_layout.py).
    # R16 verifies the shipped narrow geometry the way R13
    # verifies desktop, with narrow metrics: conservative char
    # widths scaled from R13's (title 7.0px/char at 12.5px ->
    # 10.1 at 18px; sub 6.1 at 10px -> 10.1 at 16.5px; edge 6.7
    # at 10.5px -> 10.6 at 16.5px), label boxes at the narrow
    # baselines' extents, hit circles (r=34/26) as the
    # label-clearance circles (stricter than R13's halo radii —
    # a label inside another node's tap target would steal its
    # taps). Assert: every node positioned, every label box and
    # hit circle inside the narrow viewBox (with the fit-all
    # default view that is the all-nodes-visible proof), no
    # label overlap, no label on another node's hit circle, edge
    # labels inside the viewBox and clear of node labels, hit
    # circles, endpoint cores (r=19/11), each other and other
    # lines. Plus the shipped-CSS contract: the stage
    # aspect-ratio equals the narrow viewBox ratio (no letterbox)
    # and the narrow font sizes render at >=11px titles / >=10px
    # subs and edge labels on a 390px phone (stage 348px =
    # 390 - 40 wrap padding - 2 graph-box border). Line-vs-circle
    # crossings are NOT asserted (the accepted residual class —
    # lines draw before nodes, circles cover them; the Cycle 18b
    # search reports them for the record).
    _npos = extract_js_array(html, "NARROW_POS")
    _nvb = extract_js_array(html, "NARROW_VIEWBOX")
    _nep = extract_js_array(html, "NARROW_EDGE_POS") or {}
    _nlab = extract_js_array(html, "NARROW_EDGE_LABEL") or {}
    _r16_detail = []
    _r16_ok = True
    if not isinstance(_npos, dict) or not _npos \
            or not isinstance(_nvb, dict) \
            or not isinstance(_nvb.get("w"), (int, float)) \
            or not isinstance(_nvb.get("h"), (int, float)):
        _r16_ok = False
        _r16_detail.append("NARROW_POS / NARROW_VIEWBOX missing or malformed")
    else:
        _NW, _NH = _nvb["w"], _nvb["h"]
        if not _NH > _NW:
            _r16_ok = False
            _r16_detail.append(f"narrow viewBox {_NW}x{_NH} is not portrait")
        _W_LBL_N, _W_SUB_N, _W_EDGE_N = 10.1, 10.1, 10.6
        _nboxes = []  # (kind, id, x0, y0, x1, y1, text)
        _ncircs = []  # (id, x, y, hit_r, core_r)
        for _p in proofs:
            if not isinstance(_p, dict):
                continue
            _pid = _p["id"]
            _pt = _npos.get(_pid)
            if _pt is None:
                _r16_ok = False
                _r16_detail.append(f"NARROW_POS missing theorem {_pid}")
                continue
            _lab = _short.get(_pid) or _p["title"].split(" — ")[0]
            _lw = len(_lab) * _W_LBL_N
            _nboxes.append(("thm-label", _pid, _pt["x"] - _lw / 2,
                            _pt["y"] + 38, _pt["x"] + _lw / 2,
                            _pt["y"] + 58, _lab))
            _sw = len(_p.get("field", "")) * _W_SUB_N
            _nboxes.append(("thm-sub", _pid, _pt["x"] - _sw / 2,
                            _pt["y"] + 53, _pt["x"] + _sw / 2,
                            _pt["y"] + 73, _p.get("field", "")))
            _ncircs.append((_pid, _pt["x"], _pt["y"], 34, 19))
        for _c in concepts:
            if not isinstance(_c, dict):
                continue
            _pt = _npos.get(_c["id"])
            if _pt is None:
                _r16_ok = False
                _r16_detail.append(f"NARROW_POS missing concept {_c['id']}")
                continue
            _lw = len(_c.get("label", "")) * _W_LBL_N
            _nboxes.append(("cpt-label", _c["id"], _pt["x"] - _lw / 2,
                            _pt["y"] + 20, _pt["x"] + _lw / 2,
                            _pt["y"] + 40, _c.get("label", "")))
            _sw = len(_c.get("sub", "")) * _W_SUB_N
            _nboxes.append(("cpt-sub", _c["id"], _pt["x"] - _sw / 2,
                            _pt["y"] + 34, _pt["x"] + _sw / 2,
                            _pt["y"] + 54, _c.get("sub", "")))
            _ncircs.append((_c["id"], _pt["x"], _pt["y"], 26, 11))
        for (_cid, _cx, _cy, _hr, _cr) in _ncircs:
            if _cx - _hr < 0 or _cx + _hr > _NW \
                    or _cy - _hr < 0 or _cy + _hr > _NH:
                _r16_ok = False
                _r16_detail.append(f"narrow node circle out of viewBox: "
                                   f"{_cid} at ({_cx},{_cy}) r={_hr}")
        for _b in _nboxes:
            if _b[2] < 0 or _b[4] > _NW or _b[3] < 0 or _b[5] > _NH:
                _r16_ok = False
                _r16_detail.append(f"narrow label out of viewBox: {_b[0]} "
                                   f"{_b[1]} {_b[6]!r} x[{_b[2]:.0f},{_b[4]:.0f}] "
                                   f"y[{_b[3]:.0f},{_b[5]:.0f}]")
        for _i in range(len(_nboxes)):
            for _j in range(_i + 1, len(_nboxes)):
                _a, _b = _nboxes[_i], _nboxes[_j]
                if _a[1] == _b[1]:
                    continue
                if _a[2] < _b[4] and _b[2] < _a[4] \
                        and _a[3] < _b[5] and _b[3] < _a[5]:
                    _r16_ok = False
                    _r16_detail.append(f"narrow label overlap: {_a[0]} "
                                       f"{_a[1]} {_a[6]!r} vs {_b[0]} "
                                       f"{_b[1]} {_b[6]!r}")
        def _nbox_circle(_b, _cx, _cy, _r):
            _nx = max(_b[2], min(_cx, _b[4]))
            _ny = max(_b[3], min(_cy, _b[5]))
            return (_nx - _cx) ** 2 + (_ny - _cy) ** 2 < _r ** 2
        for _b in _nboxes:
            for (_cid, _cx, _cy, _hr, _cr) in _ncircs:
                if _cid == _b[1]:
                    continue
                if _nbox_circle(_b, _cx, _cy, _hr):
                    _r16_ok = False
                    _r16_detail.append(f"narrow label on node: {_b[0]} "
                                       f"{_b[1]} {_b[6]!r} overlaps node "
                                       f"{_cid} hit r={_hr}")
        def _nseg_hits_box(_x1, _y1, _x2, _y2, _bx0, _by0, _bx1, _by1):
            _dx, _dy = _x2 - _x1, _y2 - _y1
            _t0, _t1 = 0.0, 1.0
            for _p, _q in ((-_dx, _x1 - _bx0), (_dx, _bx1 - _x1),
                           (-_dy, _y1 - _by0), (_dy, _by1 - _y1)):
                if _p == 0:
                    if _q < 0:
                        return False
                else:
                    _t = _q / _p
                    if _p < 0:
                        _t0 = max(_t0, _t)
                    else:
                        _t1 = min(_t1, _t)
                    if _t0 > _t1:
                        return False
            return True
        _nedge_boxes = []
        for _e in edges:
            if not isinstance(_e, list) or len(_e) < 6:
                continue
            _a = _npos.get(_e[0])
            _b = _npos.get(_e[1])
            if _a is None or _b is None:
                continue
            _ep = _nep.get(f"{_e[0]}->{_e[1]}") or [0.5, 0, -10]
            _frac = _ep[0] if isinstance(_ep[0], (int, float)) else 0.5
            _ox = _ep[1] or 0
            _oy = _ep[2] if isinstance(_ep[2], (int, float)) else -10
            _lx = _a["x"] + (_b["x"] - _a["x"]) * _frac + _ox
            _ly = _a["y"] + (_b["y"] - _a["y"]) * _frac + _oy
            # Narrow label text: the NARROW_EDGE_LABEL abbreviation
            # where the generator emitted one (the 201-unit
            # "modern telling uses" has no valid portrait
            # placement), else the desktop e[2] text.
            _ltxt = _nlab.get(f"{_e[0]}->{_e[1]}") or str(_e[2])
            _lw = len(_ltxt) * _W_EDGE_N
            _eb = (_lx - _lw / 2, _ly - 10, _lx + _lw / 2, _ly + 10)
            _nedge_boxes.append((_e, _eb))
            if _eb[0] < 0 or _eb[2] > _NW or _eb[1] < 0 or _eb[3] > _NH:
                _r16_ok = False
                _r16_detail.append(f"narrow edge label out of viewBox: "
                                   f"{_e[2]!r} ({_e[0]}->{_e[1]}) at "
                                   f"({_lx:.0f},{_ly:.0f})")
            for _b in _nboxes:
                if _eb[0] < _b[4] and _b[2] < _eb[2] \
                        and _eb[1] < _b[5] and _b[3] < _eb[3]:
                    _r16_ok = False
                    _r16_detail.append(f"narrow edge label {_e[2]!r} "
                                       f"({_e[0]}->{_e[1]}) overlaps "
                                       f"{_b[0]} {_b[1]} {_b[6]!r}")
            for (_cid, _cx, _cy, _hr, _cr) in _ncircs:
                _r = _cr if _cid in (_e[0], _e[1]) else _hr
                if _nbox_circle((None, None, _eb[0], _eb[1], _eb[2],
                                 _eb[3], None), _cx, _cy, _r):
                    _r16_ok = False
                    _r16_detail.append(f"narrow edge label {_e[2]!r} "
                                       f"({_e[0]}->{_e[1]}) on node "
                                       f"{_cid} r={_r}")
        for _i in range(len(_nedge_boxes)):
            for _j in range(_i + 1, len(_nedge_boxes)):
                _ei, _bi = _nedge_boxes[_i]
                _ej, _bj = _nedge_boxes[_j]
                if (_bi[0] < _bj[2] and _bj[0] < _bi[2]
                        and _bi[1] < _bj[3] and _bj[1] < _bi[3]):
                    _r16_ok = False
                    _r16_detail.append(f"narrow edge labels overlap: "
                                       f"{_ei[2]!r} ({_ei[0]}->{_ei[1]}) "
                                       f"vs {_ej[2]!r} "
                                       f"({_ej[0]}->{_ej[1]})")
        for _e, _eb in _nedge_boxes:
            for _o in edges:
                if not isinstance(_o, list) or len(_o) < 2 or _o is _e:
                    continue
                _oa = _npos.get(_o[0])
                _ob = _npos.get(_o[1])
                if _oa is None or _ob is None:
                    continue
                if _nseg_hits_box(_oa["x"], _oa["y"], _ob["x"], _ob["y"],
                                  _eb[0], _eb[1], _eb[2], _eb[3]):
                    _r16_ok = False
                    _r16_detail.append(f"narrow edge label {_e[2]!r} "
                                       f"({_e[0]}->{_e[1]}) crossed by "
                                       f"line {_o[0]}->{_o[1]}")
        # Shipped-CSS contract: stage aspect-ratio == viewBox
        # ratio (no letterbox) and rendered sizes at 390px.
        _ar = re.search(r"\.graph-stage\{height:auto;aspect-ratio:"
                        r"(\d+)/(\d+);", html)
        if not _ar:
            _r16_ok = False
            _r16_detail.append("narrow .graph-stage aspect-ratio rule missing")
        elif (int(_ar.group(1)), int(_ar.group(2))) != (_NW, _NH):
            _r16_ok = False
            _r16_detail.append(f"stage aspect-ratio {_ar.group(1)}/"
                               f"{_ar.group(2)} != narrow viewBox "
                               f"{_NW}/{_NH} — the stage would letterbox")
        _css = re.search(r"@media \(max-width:860px\)\{\s*"
                         r"\.node text\{font-size:([\d.]+)px\}\s*"
                         r"\.node \.sub\{font-size:([\d.]+)px\}\s*"
                         r"\.edge-label\{font-size:([\d.]+)px\}", html)
        if not _css:
            _r16_ok = False
            _r16_detail.append("narrow label font-size rules missing")
        else:
            _s390 = 348 / _NW
            _rt = float(_css.group(1)) * _s390
            _rs = float(_css.group(2)) * _s390
            _re = float(_css.group(3)) * _s390
            if _rt < 11 or _rs < 10 or _re < 10:
                _r16_ok = False
                _r16_detail.append(f"rendered sizes at 390px below "
                                   f"target: titles {_rt:.2f}px "
                                   f"(>=11), subs {_rs:.2f}px (>=10), "
                                   f"edge labels {_re:.2f}px (>=10)")
    check("R16 narrow portrait layout (all nodes + labels in the "
          "narrow viewBox, no overlaps, edge labels clear, stage "
          "aspect-ratio matches, rendered sizes at 390px)",
          _r16_ok,
          "; ".join(_r16_detail) if _r16_detail else
          f"{len(_npos) if isinstance(_npos, dict) else 0} narrow "
          f"positions, viewBox "
          f"{_nvb.get('w') if isinstance(_nvb, dict) else '?'}x"
          f"{_nvb.get('h') if isinstance(_nvb, dict) else '?'}")
except Exception as exc:  # the suite fails with a named check, never crashes
    check("suite_error", False, f"{type(exc).__name__}: {exc}")

print()
if fails:
    print(f"RESULT: {len(fails)} FAILING CHECK(S): {fails}")
    sys.exit(1)
print("RESULT: ALL CHECKS PASS")
----- END FILE model/test_prototype.py -----
----- BEGIN FILE model/narrow_layout.py (sha256 e950e3e48f1f999a4d32a9ea3e5b29f9d9dd2eb87595894230f65d4c651d4a2e) -----
#!/usr/bin/env python3
"""MATHNET narrow (<=860px) portrait graph layout — Cycle 18b.

The Cycle 18 MN-BL-17 fix started the narrow view zoomed (k=1.95
centred on the desktop 900x520 layout): labels became readable
(~11px at 390px) but 11 of 15 nodes started off-screen, including
both Cycle 17 theorems, and the ~201px graph band letterboxed
inside the fixed 520px stage. Cycle 18b replaces that with a true
portrait re-layout: under the 860px breakpoint the graph uses its
own narrow viewBox and node positions, so at 390px ALL nodes are
visible at load with readable labels and no letterbox.

This module is the single source of the narrow layout rule. It is
imported by build_prototype.py (which emits NARROW_POS /
NARROW_VIEWBOX / NARROW_EDGE_POS and the matching CSS
aspect-ratio) and by the cycle18b-work search/analysis scripts.
test_prototype.py R16 re-verifies the emitted artifact
independently (it does not import this module).

THE RULE (data-driven from the model; Wave 2 theorems land by the
same rule, no hand-maintained second copy of the data):

  * Columns: a theorem's column comes from its field —
    "Number theory" -> column 0 (left); "Geometry" and
    "Algebra & series" -> column 1 (right). A theorem whose field
    is not in the map (e.g. a future "Combinatorics") goes to the
    currently shorter column (ties -> column 1), so the layout
    stays balanced as the collection grows.
  * Row order within a column: (level, model order) — pathway
    level first, then admission order, which followed the
    dependency chain (FTA -> Euclid's lemma -> Bezout -> Fermat),
    so chain neighbours sit in adjacent rows.
  * Column x: 175 / 385 in a 560-wide viewBox. Row pitch 115;
    the right column is staggered +58 so cross-column label zones
    never share a y band.
  * Concepts: affinity = the majority column of the concept's
    theorem neighbours (ties / no neighbours -> column 0).
    Concepts are sorted by (affinity, model order) and packed
    first-fit into band rows at the top: a concept joins the
    first row whose packed label width (narrow metrics) plus its
    own still fits the viewBox minus margins, else a new row.
    Each row is packed by label width with 8-unit gaps and
    centred. Rows are 90 units apart starting at y=60. A new
    concept re-packs the band; the theorem area starts below it.
  * viewBox height is computed: last theorem row + label zone +
    30 units of bottom margin. The generator emits the CSS
    aspect-ratio from the same numbers, so the stage always
    matches the viewBox (no letterbox at any narrow width).

Geometry is verified with conservative char widths scaled from
R13's (title 7.0px/char at 12.5px -> 10.1 at 18px; sub 6.1 at
10px -> 10.1 at 16.5px; edge 6.7 at 10.5px -> 10.6 at 16.5px).
verify_node_geometry() must return no violations or the build
fails loudly — a future theorem whose title cannot fit its
column stops the build instead of shipping a clipped graph
(the same fail-loud contract as the LEVELS template-copy check).

Rendered sizes at a 390px viewport: the stage is 348px wide
(390 - 40 wrap padding - 2 graph-box border), so the scale is
348/560 = 0.6214 and the narrow CSS fonts render at title
18 x 0.6214 = 11.19px, sub 16.5 x 0.6214 = 10.25px, edge label
16.5 x 0.6214 = 10.25px — all at or above the MN-BL-17 targets
(>=11px titles, >=10px subs/edge labels) with every node visible.
"""

FIELD_COLUMN = {"Number theory": 0, "Geometry": 1,
                "Algebra & series": 1}
# Narrow-only edge-label abbreviations, by dependency id. The
# portrait layout cannot place the 201-unit "modern telling uses"
# label (MN-DEP-000005) anywhere near its short c-contra->primes
# line: the c-div fan, c-right's near-vertical lines and the
# neighbouring label zones fence every 201-wide slot (search-
# proven — every candidate violates >=2 hard constraints; see
# cycle-18-log.md §14). Narrow shows the accurate shorthand
# "modern uses" (117 units); desktop keeps the full label, and
# the edge-info panel carries the relationship + source either
# way. Add an entry here only with the same search evidence.
NARROW_LABEL_OVERRIDES = {"MN-DEP-000005": "modern uses"}


def narrow_edge_label(dep_id, label):
    """The edge label text the narrow layout draws."""
    return NARROW_LABEL_OVERRIDES.get(dep_id, label)
VB_W = 560
COL_X = [175, 385]
ROW_PITCH = 115
STAGGER = 58
CONCEPT_ROW_Y0 = 60
CONCEPT_ROW_PITCH = 90
CONCEPT_GAP = 8
CONCEPT_MARGIN = 8
# Clearance from the concept band's label-zone bottom to the first
# theorem row centre: label zone ends at row_y+54; the first
# theorem hit circle (r=34) must clear it: 54 + 34 + 12 margin.
THEOREM_Y_CLEARANCE = 100
BOTTOM_MARGIN = 30

# Narrow CSS font sizes (SVG units) and the conservative per-char
# widths R16 asserts with (scaled from R13's, rounded up).
FONT_TITLE, FONT_SUB, FONT_EDGE = 18, 16.5, 16.5
W_TITLE, W_SUB, W_EDGE = 10.1, 10.1, 10.6
# Label box extents relative to the node centre (the renderer puts
# theorem titles at y+48, subs at y+63, concept titles at y+30,
# concept subs at y+44; boxes are baseline +/- ~0.56em, scaled).
THM_TITLE_BOX = (38, 58)
THM_SUB_BOX = (53, 73)
CPT_TITLE_BOX = (20, 40)
CPT_SUB_BOX = (34, 54)
EDGE_BOX_HALF = 10
HIT_R = {"theorem": 34, "concept": 26}
CORE_R = {"theorem": 19, "concept": 11}
# Stage width at a 390px viewport (390 - 40 wrap padding - 2
# graph-box border); the rendered-size acceptance maths uses it.
STAGE_W_390 = 348


def theorem_label(t, short):
    """The graph title the renderer draws for a theorem:
    SHORT_LABEL override, else the title before ' — '."""
    return short.get(t["legacy_id"]) or t["title"].split(" — ")[0]


def assign_columns(model):
    """legacy_id -> column (0/1), by the field rule above."""
    cols = {}
    counts = [0, 0]
    for t in model["theorems"]:
        c = FIELD_COLUMN.get(t["field"])
        if c is None:
            c = 0 if counts[0] < counts[1] else 1
        cols[t["legacy_id"]] = c
        counts[c] += 1
    return cols


def concept_affinity(model, cols):
    """concept id -> majority column of its theorem neighbours."""
    legacy = {t["id"]: t["legacy_id"] for t in model["theorems"]}
    out = {}
    for c in model["concepts"]:
        votes = [0, 0]
        for d in model["dependencies"]:
            if d["to_id"] == c["id"] and d["from_kind"] == "theorem":
                votes[cols[legacy[d["from_id"]]]] += 1
        out[c["id"]] = 0 if votes[0] >= votes[1] else 1
    return out


def compute_narrow_layout(model, short):
    """Return {vb_w, vb_h, pos, columns, concept_rows}.

    pos maps every node id (theorem legacy ids + concept ids) to
    {"x": int, "y": int} in narrow viewBox coordinates."""
    cols = assign_columns(model)
    order = {t["legacy_id"]: i for i, t in enumerate(model["theorems"])}
    by_col = {0: [], 1: []}
    for t in model["theorems"]:
        by_col[cols[t["legacy_id"]]].append(t)
    for c in (0, 1):
        by_col[c].sort(key=lambda t: (t["level"], order[t["legacy_id"]]))

    # --- concepts: first-fit band rows, packed by label width ---
    aff = concept_affinity(model, cols)
    concepts = sorted(model["concepts"],
                      key=lambda c: (aff[c["id"]],
                                     [x["id"] for x in model["concepts"]].index(c["id"])))
    half_w = {c["id"]: len(c["label"]) * W_TITLE / 2 for c in concepts}
    rows = []  # list of concept lists
    row_w = []  # packed width (labels + gaps) per row
    for c in concepts:
        w = 2 * half_w[c["id"]]
        placed = False
        for i in range(len(rows)):
            if row_w[i] + CONCEPT_GAP + w <= VB_W - 2 * CONCEPT_MARGIN:
                rows[i].append(c)
                row_w[i] += CONCEPT_GAP + w
                placed = True
                break
        if not placed:
            rows.append([c])
            row_w.append(w)
    pos = {}
    for i, row in enumerate(rows):
        y = CONCEPT_ROW_Y0 + i * CONCEPT_ROW_PITCH
        cursor = CONCEPT_MARGIN
        xs = {}
        for c in row:
            xs[c["id"]] = cursor + half_w[c["id"]]
            cursor += 2 * half_w[c["id"]] + CONCEPT_GAP
        right_edge = cursor - CONCEPT_GAP
        shift = (VB_W - right_edge - CONCEPT_MARGIN) / 2
        for c in row:
            pos[c["id"]] = {"x": int(round(xs[c["id"]] + shift)), "y": y}

    # --- theorems: two columns below the concept band ---
    band_last_y = CONCEPT_ROW_Y0 + (len(rows) - 1) * CONCEPT_ROW_PITCH
    y0 = band_last_y + THEOREM_Y_CLEARANCE
    max_y = y0
    for c in (0, 1):
        for i, t in enumerate(by_col[c]):
            y = y0 + i * ROW_PITCH + (STAGGER if c == 1 else 0)
            pos[t["legacy_id"]] = {"x": COL_X[c], "y": y}
            max_y = max(max_y, y)
    vb_h = max_y + THM_SUB_BOX[1] + BOTTOM_MARGIN
    return {"vb_w": VB_W, "vb_h": vb_h, "pos": pos, "columns": cols,
            "concept_rows": [[c["id"] for c in r] for r in rows],
            "theorem_rows": {c: [t["legacy_id"] for t in by_col[c]]
                             for c in (0, 1)}}


def node_boxes(model, layout, short):
    """(kind, id, x0, y0, x1, y1, text) label boxes, narrow metrics."""
    pos = layout["pos"]
    out = []
    for t in model["theorems"]:
        p = pos[t["legacy_id"]]
        lab = theorem_label(t, short)
        lw = len(lab) * W_TITLE
        out.append(("thm-label", t["legacy_id"], p["x"] - lw / 2,
                    p["y"] + THM_TITLE_BOX[0], p["x"] + lw / 2,
                    p["y"] + THM_TITLE_BOX[1], lab))
        sw = len(t["field"]) * W_SUB
        out.append(("thm-sub", t["legacy_id"], p["x"] - sw / 2,
                    p["y"] + THM_SUB_BOX[0], p["x"] + sw / 2,
                    p["y"] + THM_SUB_BOX[1], t["field"]))
    for c in model["concepts"]:
        p = pos[c["id"]]
        lw = len(c["label"]) * W_TITLE
        out.append(("cpt-label", c["id"], p["x"] - lw / 2,
                    p["y"] + CPT_TITLE_BOX[0], p["x"] + lw / 2,
                    p["y"] + CPT_TITLE_BOX[1], c["label"]))
        sw = len(c["sub"]) * W_SUB
        out.append(("cpt-sub", c["id"], p["x"] - sw / 2,
                    p["y"] + CPT_SUB_BOX[0], p["x"] + sw / 2,
                    p["y"] + CPT_SUB_BOX[1], c["sub"]))
    return out


def circles(model, layout):
    """(id, x, y, hit_r, core_r) per node."""
    pos = layout["pos"]
    out = [(t["legacy_id"], pos[t["legacy_id"]]["x"],
            pos[t["legacy_id"]]["y"], HIT_R["theorem"],
            CORE_R["theorem"]) for t in model["theorems"]]
    out += [(c["id"], pos[c["id"]]["x"], pos[c["id"]]["y"],
             HIT_R["concept"], CORE_R["concept"])
            for c in model["concepts"]]
    return out


def _box_circle(bx0, by0, bx1, by1, cx, cy, r):
    nx = max(bx0, min(cx, bx1))
    ny = max(by0, min(cy, by1))
    return (nx - cx) ** 2 + (ny - cy) ** 2 < r ** 2


def verify_node_geometry(model, layout, short):
    """Hard violations of the node-label geometry (edge labels are
    verified separately once NARROW_EDGE_POS is tuned). Empty list
    = the layout is sound. Mirrors R16's node checks exactly."""
    vb_w, vb_h = layout["vb_w"], layout["vb_h"]
    boxes = node_boxes(model, layout, short)
    circs = circles(model, layout)
    bad = []
    for (cid, cx, cy, hr, _cr) in circs:
        if cx - hr < 0 or cx + hr > vb_w or cy - hr < 0 or cy + hr > vb_h:
            bad.append(f"node circle out of viewBox: {cid} at ({cx},{cy}) r={hr}")
    for b in boxes:
        if b[2] < 0 or b[4] > vb_w or b[3] < 0 or b[5] > vb_h:
            bad.append(f"label out of viewBox: {b[0]} {b[1]} {b[6]!r} "
                       f"x[{b[2]:.0f},{b[4]:.0f}] y[{b[3]:.0f},{b[5]:.0f}]")
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            a, b = boxes[i], boxes[j]
            if a[1] == b[1]:
                continue
            if a[2] < b[4] and b[2] < a[4] and a[3] < b[5] and b[3] < a[5]:
                bad.append(f"label overlap: {a[0]} {a[1]} {a[6]!r} vs "
                           f"{b[0]} {b[1]} {b[6]!r}")
    for b in boxes:
        for (cid, cx, cy, hr, _cr) in circs:
            if cid == b[1]:
                continue
            if _box_circle(b[2], b[3], b[4], b[5], cx, cy, hr):
                bad.append(f"label on node: {b[0]} {b[1]} {b[6]!r} "
                           f"overlaps node {cid} hit r={hr}")
    return bad


def rendered_sizes(vb_w):
    """Rendered font sizes (px) at a 390px viewport."""
    s = STAGE_W_390 / vb_w
    return {"scale": s, "title": FONT_TITLE * s, "sub": FONT_SUB * s,
            "edge": FONT_EDGE * s,
            "stage_h": STAGE_W_390 * 1.0}  # stage_h filled by caller


if __name__ == "__main__":
    import json
    from pathlib import Path
    m = json.loads((Path(__file__).parent / "mathnet-model-v1.json")
                   .read_text())
    short = {}
    for t in m["theorems"]:
        if ", by " in t["title"]:
            short[t["legacy_id"]] = t["title"].split(", by ")[0]
    lay = compute_narrow_layout(m, short)
    print(f"viewBox: 0 0 {lay['vb_w']} {lay['vb_h']}")
    print(f"concept rows: {lay['concept_rows']}")
    print(f"theorem rows: {lay['theorem_rows']}")
    for nid in sorted(lay["pos"]):
        print(f"  {nid}: {lay['pos'][nid]}")
    bad = verify_node_geometry(m, lay, short)
    print(f"node geometry violations: {len(bad)}")
    for b in bad:
        print("  " + b)
    rs = rendered_sizes(lay["vb_w"])
    print(f"rendered at 390px (stage {STAGE_W_390}px): scale "
          f"{rs['scale']:.4f}, titles {rs['title']:.2f}px, subs "
          f"{rs['sub']:.2f}px, edge labels {rs['edge']:.2f}px, "
          f"stage height {STAGE_W_390 * lay['vb_h'] / lay['vb_w']:.0f}px")
----- END FILE model/narrow_layout.py -----

========================================================================
PART 4 — Small-edit diffs (before-states = cycle18b-work/pre-cycle18b-* snapshots)
========================================================================
Snapshot pins (cycle18b-work/pre-cycle18b-shas.txt):
64dfef8d6cd37b6f90f0b9a1f5d2ea2bf995bc3564240190d095dcfe9f4f9545  model/generated-prototype-v17.html
d0768525bf22c145b88c88f2239c2edf3d80d6c2ec2bf7c3957675441f6a24ac  model/build_prototype.py
fe9ad5b6f24724157e359d12941a68f492123cd8d8b9a500857230c50a4d5593  model/test_prototype.py
15ee1bfa460d40098711002ef07acb6ffbb2be02e98804c301635837d09cac8e  backlog.md
98255aeca7b20fffd50323ff30ea675eb44b6a5ccde4d3453e14e9e37dcb2e30  cycle-18-log.md
5073493acac62695a5972834c615f184b6b23ed27e681b7d13504b61f50c1275  run_all_checks.py


run_all_checks.py: before SHA 5073493acac62695a5972834c615f184b6b23ed27e681b7d13504b61f50c1275 (snapshot cycle18b-work/pre-cycle18b-run_all_checks.py); after SHA c0b17ed0fec704a82c953c0006aae0e0829fdf99ff8aa2bfe9ecddff4f89a2de
--- run_all_checks.py (pre-18b)
+++ run_all_checks.py (18b)
@@ -69,7 +69,7 @@
         ("model suite (T1-T14)", [sys.executable, "model/test_model.py"]),
         ("pipeline unit suite",
          [sys.executable, "lean-test/test_verify_pipeline.py"]),
-        ("generated-HTML suite (R0-R15)",
+        ("generated-HTML suite (R0-R16)",
          [sys.executable, "model/test_prototype.py"]),
         ("committed HTML freshness",
          [sys.executable, "model/check_committed_html.py"]),

backlog.md: before SHA 15ee1bfa460d40098711002ef07acb6ffbb2be02e98804c301635837d09cac8e (snapshot cycle18b-work/pre-cycle18b-backlog.md); after SHA 5afc5c39c85c77f92324ac1e60a8585a8832fca1bb45a3e027ee98286d254eec
--- backlog.md (pre-18b)
+++ backlog.md (18b)
@@ -739,20 +739,29 @@
   edge). **Effort:** low. **Risk:** low — tests only.
 
 ## MN-BL-17 — Mobile graph usability (from the 390px check, 6 Dec 2026)
-- **Status:** implemented, live re-verify pending (Cycle 18,
-  6 Dec 2026 — generator step 16; NOT done until the parent's
-  post-upload scrolled 390px capture + real touch test passes).
-  Implemented: narrow default view k=1.95 centred (titles render
-  11.31px at 390px with the 15px narrow CSS), two-finger pinch
-  zoom, invisible hit circles (r=34/26; 51.3px/39.2px tap
-  diameters at the initial view), 1:1 pan via the CTM scale,
-  `touch-action:pan-y` scroll pass-through at default zoom
-  (`graph-zoomed` class captures when zoomed), detail-panel
-  scrollIntoView on node tap, breakpoint-resize view reset.
-  Verified on disk: Node pure-function tests (pinch anchor
-  invariance, letterbox maths, defaultView), R13/R14/R15 green,
-  PRE-FLIGHT OK. Honest limit: no DOM test on this VM — the live
-  touch check decides. See cycle-18-log.md §7–§8.
+- **Status:** portrait re-layout implemented, live re-verify
+  pending (Cycle 18b, 6 Dec 2026 — generator step 17 +
+  model/narrow_layout.py; NOT done until the parent's
+  post-re-upload scrolled 390px capture + real touch test
+  passes). The Cycle 18 narrow view (k=1.95 centred) was found
+  by the post-upload 390px inspection to crop 11 of 15 nodes
+  off-screen (incl. angle-sum x=105, geom-sum x=740) inside a
+  ~201px letterboxed band. Cycle 18b replaces it: portrait
+  narrow viewBox 560×928 computed from the model (columns by
+  field, rows by level + model order, concepts packed into a
+  top band), stage aspect-ratio 560/928 (577px tall at 390px,
+  no letterbox), fit-all default view {0,0,1} on both layouts,
+  narrow fonts 18/16.5/16.5px rendering 11.19px titles /
+  10.25px subs / 10.25px edge labels at 390px, all 15 nodes
+  visible at load. Kept from Cycle 18: pinch zoom, 1:1 pan,
+  hit circles r=34/26, `touch-action:pan-y` scroll
+  pass-through (`graph-zoomed` captures when zoomed), panel
+  scrollIntoView, breakpoint-resize reset (now also switches
+  layout/viewBox both ways). Verified on disk: R16 narrow
+  geometry check (break-proven), Node layout tests, narrow
+  label analysis CLEAN under R16 + PIL metrics, PRE-FLIGHT OK.
+  Honest limit: no DOM test on this VM — the live touch check
+  decides. See cycle-18-log.md §14.
   Also fixed in Cycle 18 (v16 live-check defects, same scope):
   hover-preview clip (measured placement) and edge-label crowding
   (EDGE_POS retune + node-text halo + R13 (i)/(ii)).

(Cycle 18's PART 4 diffs — run_all_checks R0-R14 -> R0-R15 and the MN-BL-17 creation — are in the previous version of this pack; the snapshot pins above chain from that state.)

========================================================================
PART 5 — cycle18-work + cycle18b-work scripts (full)
========================================================================
(build_pack.py, this builder: SHA-256 dd53dcd7c6eadf6c7b55ed1f0f0d23410c84636bc3e2752d610abb7f1542fad2 at pack-build time; embedded last in this part.)

----- BEGIN FILE cycle18-work/apply_field_fix.py (sha256 62947fd2c723742e28a1942364ea85cbbe762a6ebc558920be7c9aaa04afd6c8) -----
#!/usr/bin/env python3
"""MATHNET Cycle 18 — field-value fix for the geometric-series theorem.

Gemini's Cycle 18 verdict (a) found, and Muse verified on disk
(cycle-18-log.md §1): the geometric-series theorem's `field` value is
"Algebra", but the page's area-filter <option> values are
"Number theory", "Geometry" and "Algebra & series" — the filter uses
exact string equality (p.field !== selected), so selecting
"Algebra & series" hides the geometric-series theorem. The sum
theorem already carries "Algebra & series". Fix: set the
geometric-series theorem's field to "Algebra & series".

Run order (Cycle 18 rebuild-from-base, cycle-18-log.md §2):
  1. restore cycle17-work/base-model-cycle16.json + base anchor
  2. python3 cycle17-work/apply_model_edits.py --stage
  3. python3 cycle17-work/apply_model_edits.py --mint <run-json>
  4. python3 cycle18-work/apply_field_fix.py        <- this script
  5. ONE regeneration: model/regenerate_chain.py
       --previous-model cycle17-work/base-model-cycle16.json

This script edits the STAGED model only. It never touches
revision_history (regenerate_chain.py is the only writer) and never
touches the anchor.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
MODEL = HERE / "model" / "mathnet-model-v1.json"

TARGET_ID = "MN-THM-000010"
OLD_FIELD = "Algebra"
NEW_FIELD = "Algebra & series"
# The filter <option> values emitted by the generator (verified in
# model/generated-prototype-v17.html and build_prototype.py's field
# comment). The new parity check in test_prototype.py (R15) asserts
# every theorem's field is one of these.
FILTER_OPTIONS = {"Number theory", "Geometry", "Algebra & series"}


def main():
    m = json.loads(MODEL.read_text(encoding="utf-8"))
    thm = next((t for t in m["theorems"] if t["id"] == TARGET_ID), None)
    if thm is None:
        print(f"REFUSING: {TARGET_ID} not in the staged model — "
              "stage+mint must run first.", file=sys.stderr)
        return 1
    if thm.get("field") != OLD_FIELD:
        print(f"REFUSING: {TARGET_ID}.field is "
              f"{thm.get('field')!r}, expected {OLD_FIELD!r} — "
              "the staged state is not the Cycle 17 staging.",
              file=sys.stderr)
        return 1
    if NEW_FIELD not in FILTER_OPTIONS:
        print(f"REFUSING: {NEW_FIELD!r} is not a filter option.",
              file=sys.stderr)
        return 1
    thm["field"] = NEW_FIELD
    # Sanity: after the fix every theorem's field is a filter option.
    bad = [(t["id"], t.get("field")) for t in m["theorems"]
           if t.get("field") not in FILTER_OPTIONS]
    if bad:
        print(f"REFUSING: theorems still outside the filter options: "
              f"{bad}", file=sys.stderr)
        return 1
    MODEL.write_text(json.dumps(m, indent=1, ensure_ascii=False) + "\n",
                     encoding="utf-8")
    print(f"FIELD FIX done — {TARGET_ID}.field: {OLD_FIELD!r} -> "
          f"{NEW_FIELD!r}; all {len(m['theorems'])} theorem fields "
          "now match filter options.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
----- END FILE cycle18-work/apply_field_fix.py -----
----- BEGIN FILE cycle18-work/analyze_labels.py (sha256 c13631714deffdda4d9bc2838deb6b0c0b1f378980f1877d5d906ad4ac39ebed) -----
#!/usr/bin/env python3
"""MATHNET Cycle 18 — edge-label crowding analysis (STEP 4).

The v16 live check found edge labels overlapping each other/lines in
the crowded centre ("uses/uses" stacked near sqrt2/divisibility;
"proved by/proved by" overlap near Bezout-Euclid; "Number theory"
sub-labels struck through by edge lines). R13 asserts node-label
geometry and edge labels vs node boxes/circles, but NOT:
  (i)  edge-label vs edge-label overlaps,
  (ii) edge-label boxes crossed by a DIFFERENT edge's line,
  (iii) node label/sub boxes crossed by edge lines.
This script measures all three classes on the current layout with
BOTH metric sets: PIL DejaVu (real font metrics) and R13's
conservative char-width estimates (7.0 / 6.1 / 6.7 px per char).
It reads EDGE_POS / EDGE_LABEL from build_prototype.py so it always
tests the real generator data. An EDGE_POS override can be passed
as JSON on argv[1] ({"from,to": [frac, ox, oy]}) to test candidate
retunes before editing the generator.

Exit 0 only if classes (i) and (ii) are empty under BOTH metric
sets. Class (iii) is reported for the record (the halo fix masks
those visually; lines incident to a node necessarily pass its
label zone).
"""
import ast
import json
import re
import sys
from pathlib import Path

from PIL import ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
F_LABEL = ImageFont.truetype(SANS, 13)
F_SUB = ImageFont.truetype(MONO, 10)
F_EDGE = ImageFont.truetype(MONO, 11)

bp = (ROOT / "model" / "build_prototype.py").read_text()
EDGE_POS = ast.literal_eval(
    re.search(r"EDGE_POS = (\{.*?\n\})", bp, re.S).group(1))
EDGE_LABEL = ast.literal_eval(re.search(r"EDGE_LABEL = (\{.*\})", bp).group(1))
if len(sys.argv) > 1:
    for k, v in json.loads(sys.argv[1]).items():
        f, t = k.split(",")
        EDGE_POS[(f, t)] = tuple(v)

m = json.loads((ROOT / "model" / "mathnet-model-v1.json").read_text())
LEGACY = {t["id"]: t["legacy_id"] for t in m["theorems"]}
pos = {}
for t in m["theorems"]:
    pos[t["legacy_id"]] = dict(m["graph_positions"][t["id"]])
for c in m["concepts"]:
    pos[c["id"]] = {"x": c["x"], "y": c["y"]}

# Emitted edges, exactly as build_prototype.py step 3 emits them.
edges = []
for d in m["dependencies"]:
    frm = LEGACY.get(d["from_id"], d["from_id"])
    to = LEGACY.get(d["to_id"], d["to_id"])
    if d["from_kind"] == "theorem" and d["to_kind"] == "concept":
        frm, to = to, frm
    label = EDGE_LABEL.get(d["relationship"], d["relationship"])
    if d["id"] == "MN-DEP-000005":
        label = "modern telling uses"
    frac, ox, oy = EDGE_POS.get((frm, to), (0.5, 0, -10))
    edges.append({"id": d["id"], "frm": frm, "to": to, "label": label,
                  "frac": frac, "ox": ox, "oy": oy})


def seg_hits_box(x1, y1, x2, y2, bx0, by0, bx1, by1):
    """Slab-method segment vs AABB intersection (inclusive)."""
    dx, dy = x2 - x1, y2 - y1
    t0, t1 = 0.0, 1.0
    for p, q in ((-dx, x1 - bx0), (dx, bx1 - x1),
                 (-dy, y1 - by0), (dy, by1 - y1)):
        if p == 0:
            if q < 0:
                return False
        else:
            t = q / p
            if p < 0:
                t0 = max(t0, t)
            else:
                t1 = min(t1, t)
            if t0 > t1:
                return False
    return True


def boxes_overlap(a, b):
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def analyze(metric):
    """metric: 'pil' or 'r13'. Returns (class_i, class_ii, class_iii)."""
    def w_lbl(s):
        return F_LABEL.getlength(s) if metric == "pil" else len(s) * 7.0

    def w_sub(s):
        return F_SUB.getlength(s) if metric == "pil" else len(s) * 6.1

    def w_edge(s):
        return F_EDGE.getlength(s) if metric == "pil" else len(s) * 6.7

    node_boxes = []  # (kind, id, x0, y0, x1, y1, text)
    for t in m["theorems"]:
        p = pos[t["legacy_id"]]
        lab = t["title"].split(", by ")[0]
        lw = w_lbl(lab)
        node_boxes.append(("thm-label", t["legacy_id"],
                           p["x"] - lw / 2, p["y"] + 41,
                           p["x"] + lw / 2, p["y"] + 55, lab))
        sw = w_sub(t["field"])
        node_boxes.append(("thm-sub", t["legacy_id"],
                           p["x"] - sw / 2, p["y"] + 57,
                           p["x"] + sw / 2, p["y"] + 69, t["field"]))
    for c in m["concepts"]:
        p = pos[c["id"]]
        lw = w_lbl(c["label"])
        node_boxes.append(("cpt-label", c["id"],
                           p["x"] - lw / 2, p["y"] + 23,
                           p["x"] + lw / 2, p["y"] + 37, c["label"]))
        sw = w_sub(c["sub"])
        node_boxes.append(("cpt-sub", c["id"],
                           p["x"] - sw / 2, p["y"] + 38,
                           p["x"] + sw / 2, p["y"] + 50, c["sub"]))

    edge_boxes = []  # (edge dict, x0, y0, x1, y1)
    for e in edges:
        a, b = pos[e["frm"]], pos[e["to"]]
        lx = a["x"] + (b["x"] - a["x"]) * e["frac"] + e["ox"]
        ly = a["y"] + (b["y"] - a["y"]) * e["frac"] + e["oy"]
        lw = w_edge(e["label"])
        edge_boxes.append((e, lx - lw / 2, ly - 6, lx + lw / 2, ly + 6))

    ci, cii, ciii = [], [], []
    # (i) edge-label vs edge-label
    for i in range(len(edge_boxes)):
        for j in range(i + 1, len(edge_boxes)):
            ei, ej = edge_boxes[i], edge_boxes[j]
            if boxes_overlap(ei[1:], ej[1:]):
                ci.append(f"{ei[0]['id']} {ei[0]['label']!r} "
                          f"({ei[0]['frm']}->{ei[0]['to']}) x "
                          f"[{ei[1]:.0f},{ei[3]:.0f}] y [{ei[2]:.0f},{ei[4]:.0f}]"
                          f" vs {ej[0]['id']} {ej[0]['label']!r} "
                          f"({ej[0]['frm']}->{ej[0]['to']}) x "
                          f"[{ej[1]:.0f},{ej[3]:.0f}] y [{ej[2]:.0f},{ej[4]:.0f}]")
    # (ii) edge-label crossed by a different edge's line
    for eb in edge_boxes:
        e = eb[0]
        for o in edges:
            if o["id"] == e["id"]:
                continue
            a, b = pos[o["frm"]], pos[o["to"]]
            if seg_hits_box(a["x"], a["y"], b["x"], b["y"],
                            eb[1], eb[2], eb[3], eb[4]):
                cii.append(f"{e['id']} {e['label']!r} "
                           f"({e['frm']}->{e['to']}) crossed by line "
                           f"{o['id']} ({o['frm']}->{o['to']})")
    # (iii) node label/sub crossed by any line (record only)
    for nb in node_boxes:
        for o in edges:
            a, b = pos[o["frm"]], pos[o["to"]]
            if seg_hits_box(a["x"], a["y"], b["x"], b["y"],
                            nb[2], nb[3], nb[4], nb[5]):
                incident = nb[1] in (o["frm"], o["to"])
                ciii.append(f"{nb[0]} {nb[1]} {nb[6]!r} crossed by "
                            f"{o['id']} ({o['frm']}->{o['to']})"
                            + (" [incident]" if incident else ""))
    return ci, cii, ciii


ok = True
for metric in ("pil", "r13"):
    ci, cii, ciii = analyze(metric)
    print(f"== metrics: {metric} ==")
    print(f"(i) edge-label vs edge-label overlaps: {len(ci)}")
    for s in ci:
        print("   " + s)
    print(f"(ii) edge-label crossed by other lines: {len(cii)}")
    for s in cii:
        print("   " + s)
    print(f"(iii) node label/sub crossed by lines (record only): {len(ciii)}")
    for s in ciii:
        print("   " + s)
    if ci or cii:
        ok = False
print("RESULT:", "CLEAN (i+ii empty under both metrics)" if ok
      else "PROBLEMS in (i)/(ii)")
sys.exit(0 if ok else 1)
----- END FILE cycle18-work/analyze_labels.py -----
----- BEGIN FILE cycle18-work/search_edge_pos.py (sha256 548f0a7a5a623b87de89b32378c8beed4118659da17d03eb2241e204bfb6ebba) -----
#!/usr/bin/env python3
"""MATHNET Cycle 18 — EDGE_POS retune search (STEP 4), v2.

Coordinate descent over (frac, ox, oy) per edge with delta scoring
(only terms involving the moved edge are recomputed). Hard
constraints (must reach 0), under BOTH metric sets:
  desktop (R13 char widths 7.0/6.1/6.7): edge-label in viewBox,
    clear of node label/sub boxes, clear of non-endpoint circles
    (r=30/11) and endpoint cores (r=19/11), no edge-label vs
    edge-label overlap, no edge-label crossed by another line;
  mobile (PIL DejaVu rounded UP from the Cycle 18 CSS sizes
    15/12/13px -> PIL 16/13/14): edge-label clear of node boxes
    (mobile sizes), no edge-label vs edge-label overlap, no
    edge-label crossed by another line. (Mobile viewBox overflow
    is NOT a hard constraint: at the mobile initial zoom the graph
    edges are off-screen by design and pannable into view.)
Soft: crowding (edge-label boxes within 6px, desktop metrics, +5);
perpendicular distance from own line beyond 18 (+0.2/unit); drift
from current EDGE_POS (tie-break, +0.02/unit).
Deterministic: starts from the current EDGE_POS, fixed grid,
first-improvement moves.
"""
import ast
import json
import math
import re
from pathlib import Path

from PIL import ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
FL = ImageFont.truetype(SANS, 16)
FS = ImageFont.truetype(MONO, 13)
FE = ImageFont.truetype(MONO, 14)

bp = (ROOT / "model" / "build_prototype.py").read_text()
EDGE_POS0 = ast.literal_eval(
    re.search(r"EDGE_POS = (\{.*?\n\})", bp, re.S).group(1))
EDGE_LABEL = ast.literal_eval(re.search(r"EDGE_LABEL = (\{.*\})", bp).group(1))

m = json.loads((ROOT / "model" / "mathnet-model-v1.json").read_text())
LEGACY = {t["id"]: t["legacy_id"] for t in m["theorems"]}
pos = {t["legacy_id"]: dict(m["graph_positions"][t["id"]])
       for t in m["theorems"]}
for c in m["concepts"]:
    pos[c["id"]] = {"x": c["x"], "y": c["y"]}

edges = []
for d in m["dependencies"]:
    frm = LEGACY.get(d["from_id"], d["from_id"])
    to = LEGACY.get(d["to_id"], d["to_id"])
    if d["from_kind"] == "theorem" and d["to_kind"] == "concept":
        frm, to = to, frm
    label = EDGE_LABEL.get(d["relationship"], d["relationship"])
    if d["id"] == "MN-DEP-000005":
        label = "modern telling uses"
    edges.append({"id": d["id"], "frm": frm, "to": to, "label": label})
EID = {e["id"]: e for e in edges}


def node_boxes(w_lbl, w_sub):
    out = []
    for t in m["theorems"]:
        p = pos[t["legacy_id"]]
        lab = t["title"].split(", by ")[0]
        lw = w_lbl(lab)
        out.append((t["legacy_id"], p["x"] - lw / 2, p["y"] + 41,
                    p["x"] + lw / 2, p["y"] + 55))
        sw = w_sub(t["field"])
        out.append((t["legacy_id"], p["x"] - sw / 2, p["y"] + 57,
                    p["x"] + sw / 2, p["y"] + 69))
    for c in m["concepts"]:
        p = pos[c["id"]]
        lw = w_lbl(c["label"])
        out.append((c["id"], p["x"] - lw / 2, p["y"] + 23,
                    p["x"] + lw / 2, p["y"] + 37))
        sw = w_sub(c["sub"])
        out.append((c["id"], p["x"] - sw / 2, p["y"] + 38,
                    p["x"] + sw / 2, p["y"] + 50))
    return out


NB_D = node_boxes(lambda s: len(s) * 7.0, lambda s: len(s) * 6.1)
NB_M = node_boxes(lambda s: FL.getlength(s), lambda s: FS.getlength(s))
circles = [(t["legacy_id"], pos[t["legacy_id"]]["x"],
            pos[t["legacy_id"]]["y"], 30, 19) for t in m["theorems"]]
circles += [(c["id"], c["x"], c["y"], 11, 11) for c in m["concepts"]]


def seg_hits_box(x1, y1, x2, y2, bx0, by0, bx1, by1):
    dx, dy = x2 - x1, y2 - y1
    t0, t1 = 0.0, 1.0
    for p, q in ((-dx, x1 - bx0), (dx, bx1 - x1),
                 (-dy, y1 - by0), (dy, by1 - y1)):
        if p == 0:
            if q < 0:
                return False
        else:
            t = q / p
            if p < 0:
                t0 = max(t0, t)
            else:
                t1 = min(t1, t)
            if t0 > t1:
                return False
    return True


def box_circle(bx0, by0, bx1, by1, cx, cy, r):
    nx = max(bx0, min(cx, bx1))
    ny = max(by0, min(cy, by1))
    return (nx - cx) ** 2 + (ny - cy) ** 2 < r ** 2


def edge_box(e, frac, ox, oy, w_edge):
    a, b = pos[e["frm"]], pos[e["to"]]
    lx = a["x"] + (b["x"] - a["x"]) * frac + ox
    ly = a["y"] + (b["y"] - a["y"]) * frac + oy
    lw = w_edge(e["label"])
    return (lx - lw / 2, ly - 6, lx + lw / 2, ly + 6)


def perp_dist(e, frac, ox, oy):
    a, b = pos[e["frm"]], pos[e["to"]]
    lx = a["x"] + (b["x"] - a["x"]) * frac + ox
    ly = a["y"] + (b["y"] - a["y"]) * frac + oy
    dx, dy = b["x"] - a["x"], b["y"] - a["y"]
    L = math.hypot(dx, dy)
    return abs((lx - a["x"]) * dy - (ly - a["y"]) * dx) / L if L else 0.0


W_D = lambda s: len(s) * 6.7
W_M = lambda s: FE.getlength(s)


def static_hard(e, cand):
    """Hard violations of edge e's label alone (both metric sets):
    viewBox (desktop), node boxes, circles, other lines."""
    frac, ox, oy = cand
    hard = 0
    for (w_edge, nbs, check_vb) in ((W_D, NB_D, True), (W_M, NB_M, False)):
        bx0, by0, bx1, by1 = edge_box(e, frac, ox, oy, w_edge)
        if check_vb and (bx0 < 0 or bx1 > 900 or by0 < 0 or by1 > 520):
            hard += 1
        for nb in nbs:
            if bx0 < nb[3] and nb[1] < bx1 and by0 < nb[4] and nb[2] < by1:
                hard += 1
        for (cid, cx, cy, r_halo, r_core) in circles:
            if cid in (e["frm"], e["to"]):
                if box_circle(bx0, by0, bx1, by1, cx, cy, r_core):
                    hard += 1
            elif box_circle(bx0, by0, bx1, by1, cx, cy, r_halo):
                hard += 1
        for o in edges:
            if o["id"] == e["id"]:
                continue
            a, b = pos[o["frm"]], pos[o["to"]]
            if seg_hits_box(a["x"], a["y"], b["x"], b["y"],
                            bx0, by0, bx1, by1):
                hard += 1
    return hard


def pair_terms(e, cand, state):
    """(hard, soft) from pairs involving e (both metric sets for
    overlap; crowding on desktop metrics)."""
    hard = 0
    soft = 0.0
    bd = edge_box(e, *cand, W_D)
    bm = edge_box(e, *cand, W_M)
    for o in edges:
        if o["id"] == e["id"]:
            continue
        od = edge_box(o, *state[(o["frm"], o["to"])], W_D)
        om = edge_box(o, *state[(o["frm"], o["to"])], W_M)
        for (bi, bj) in ((bd, od), (bm, om)):
            if bi[0] < bj[2] and bj[0] < bi[2] and bi[1] < bj[3] and bj[1] < bi[3]:
                hard += 1
        if (bd[0] - 6 < od[2] and od[0] < bd[2] + 6
                and bd[1] - 6 < od[3] and od[1] < bd[3] + 6):
            soft += 5
    return hard, soft


def edge_soft(e, cand):
    soft = 0.2 * max(0.0, perp_dist(e, *cand) - 18)
    f0, x0, y0 = EDGE_POS0.get((e["frm"], e["to"]), (0.5, 0, -10))
    soft += 0.02 * (abs(cand[0] - f0) * 100 + abs(cand[1] - x0)
                    + abs(cand[2] - y0))
    return soft


def total(state):
    hard = 0
    soft = 0.0
    for e in edges:
        hard += static_hard(e, state[(e["frm"], e["to"])])
        soft += edge_soft(e, state[(e["frm"], e["to"])])
    seen = set()
    for e in edges:
        ph, ps = pair_terms(e, state[(e["frm"], e["to"])], state)
        hard += ph  # each pair counted twice; consistent for descent
        soft += ps
    return hard, soft


state = {(e["frm"], e["to"]): EDGE_POS0.get((e["frm"], e["to"]),
                                            (0.5, 0, -10)) for e in edges}
FRACS = [round(0.15 + 0.05 * i, 2) for i in range(16)]
OXS = list(range(-70, 71, 5))
OYS = list(range(-35, 36, 5))
CANDS = [(f, x, y) for f in FRACS for x in OXS for y in OYS]

cur = total(state)
print(f"start: hard={cur[0]} soft={cur[1]:.2f}", flush=True)
for it in range(15):
    improved = False
    for e in edges:
        key = (e["frm"], e["to"])
        cur_e = state[key]
        # delta baseline: terms involving e at its current position
        base_h = static_hard(e, cur_e) + pair_terms(e, cur_e, state)[0]
        base_s = edge_soft(e, cur_e) + pair_terms(e, cur_e, state)[1]
        best, best_key = cur_e, (base_h, base_s)
        for cand in CANDS:
            if cand == cur_e:
                continue
            h = static_hard(e, cand) + pair_terms(e, cand, state)[0]
            s = edge_soft(e, cand) + pair_terms(e, cand, state)[1]
            if h * 1000 + s < best_key[0] * 1000 + best_key[1] - 1e-9:
                best, best_key = cand, (h, s)
        if best != cur_e:
            state[key] = best
            improved = True
    cur = total(state)
    print(f"iter {it}: hard={cur[0]} soft={cur[1]:.2f}", flush=True)
    if cur[0] == 0 and not improved:
        break

print(f"final: hard={cur[0]} soft={cur[1]:.2f}")
print("changed EDGE_POS entries:")
for e in edges:
    key = (e["frm"], e["to"])
    old = EDGE_POS0.get(key, (0.5, 0, -10))
    if state[key] != old:
        print(f'    {key!r}: {state[key]!r},  # was {old!r} '
              f'({e["id"]} {e["label"]!r})')
print("full EDGE_POS:")
for e in edges:
    key = (e["frm"], e["to"])
    print(f'    {key!r}: {state[key]!r},')
----- END FILE cycle18-work/search_edge_pos.py -----
----- BEGIN FILE cycle18b-work/search_narrow_edge_pos.py (sha256 e093dd50933a71b4d266a3f01b2e6902fdec1b42198689305de7b77d2a934c20) -----
#!/usr/bin/env python3
"""MATHNET Cycle 18b — NARROW_EDGE_POS search (v2, precomputed).

Coordinate descent over (frac, ox, oy) per edge for the narrow
portrait layout (model/narrow_layout.py). Hard constraints (must
reach 0), under BOTH metric sets:
  R16 char widths (title 10.1 / sub 10.1 / edge 10.6 per char):
    edge-label in viewBox, clear of node label/sub boxes, clear
    of non-endpoint hit circles (r=34/26) and endpoint cores
    (r=19/11), no edge-label vs edge-label overlap, no
    edge-label crossed by another line;
  PIL DejaVu at rounded-up narrow sizes (sans 19 / mono 17 /
    mono 17; CSS is 18/16.5/16.5): same classes, real widths.
Soft: crowding (edge-label boxes within 6 units, R16 metrics,
+5); perpendicular distance from own line beyond 20 (+0.2/unit);
drift from the (0.5, 0, -10) default (tie-break, +0.02/unit).

v2 speed: static_hard(e, cand) is state-independent, so it is
precomputed once per (edge, candidate); the descent then only
recomputes pair terms. Phase 1: coarse grid (frac step .05,
ox/oy step 5). Phase 2: fine local grid around each edge's
current position (frac step .005, ox/oy step 2) until hard=0
and no improvement. Deterministic throughout. Prints the tuned
NARROW_EDGE_POS table, any residual hard violations by name,
and a through-core line report (accepted residual class;
record only).
"""
import ast
import json
import math
import re
import sys
from pathlib import Path

from PIL import ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "model"))
import narrow_layout as NL

SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
FL = ImageFont.truetype(SANS, 19)
FS = ImageFont.truetype(MONO, 17)
FE = ImageFont.truetype(MONO, 17)

bp = (ROOT / "model" / "build_prototype.py").read_text()
EDGE_LABEL = ast.literal_eval(re.search(r"EDGE_LABEL = (\{.*\})", bp).group(1))

m = json.loads((ROOT / "model" / "mathnet-model-v1.json").read_text())
short = {}
for t in m["theorems"]:
    if ", by " in t["title"]:
        short[t["legacy_id"]] = t["title"].split(", by ")[0]
lay = NL.compute_narrow_layout(m, short)
pos = lay["pos"]
VB_W, VB_H = lay["vb_w"], lay["vb_h"]
bad = NL.verify_node_geometry(m, lay, short)
assert not bad, f"node geometry violations before search: {bad}"

LEGACY = {t["id"]: t["legacy_id"] for t in m["theorems"]}
edges = []
for d in m["dependencies"]:
    frm = LEGACY.get(d["from_id"], d["from_id"])
    to = LEGACY.get(d["to_id"], d["to_id"])
    if d["from_kind"] == "theorem" and d["to_kind"] == "concept":
        frm, to = to, frm
    label = EDGE_LABEL.get(d["relationship"], d["relationship"])
    if d["id"] == "MN-DEP-000005":
        label = "modern telling uses"
    label = NL.narrow_edge_label(d["id"], label)
    edges.append({"id": d["id"], "frm": frm, "to": to, "label": label})


def node_boxes(w_lbl, w_sub):
    out = []
    for t in m["theorems"]:
        p = pos[t["legacy_id"]]
        lab = NL.theorem_label(t, short)
        lw = w_lbl(lab)
        out.append((t["legacy_id"], p["x"] - lw / 2,
                    p["y"] + NL.THM_TITLE_BOX[0], p["x"] + lw / 2,
                    p["y"] + NL.THM_TITLE_BOX[1]))
        sw = w_sub(t["field"])
        out.append((t["legacy_id"], p["x"] - sw / 2,
                    p["y"] + NL.THM_SUB_BOX[0], p["x"] + sw / 2,
                    p["y"] + NL.THM_SUB_BOX[1]))
    for c in m["concepts"]:
        p = pos[c["id"]]
        lw = w_lbl(c["label"])
        out.append((c["id"], p["x"] - lw / 2,
                    p["y"] + NL.CPT_TITLE_BOX[0], p["x"] + lw / 2,
                    p["y"] + NL.CPT_TITLE_BOX[1]))
        sw = w_sub(c["sub"])
        out.append((c["id"], p["x"] - sw / 2,
                    p["y"] + NL.CPT_SUB_BOX[0], p["x"] + sw / 2,
                    p["y"] + NL.CPT_SUB_BOX[1]))
    return out


NB_R = node_boxes(lambda s: len(s) * NL.W_TITLE,
                  lambda s: len(s) * NL.W_SUB)
NB_P = node_boxes(lambda s: FL.getlength(s), lambda s: FS.getlength(s))
circles = NL.circles(m, lay)


def seg_hits_box(x1, y1, x2, y2, bx0, by0, bx1, by1):
    dx, dy = x2 - x1, y2 - y1
    t0, t1 = 0.0, 1.0
    for p, q in ((-dx, x1 - bx0), (dx, bx1 - x1),
                 (-dy, y1 - by0), (dy, by1 - y1)):
        if p == 0:
            if q < 0:
                return False
        else:
            t = q / p
            if p < 0:
                t0 = max(t0, t)
            else:
                t1 = min(t1, t)
            if t0 > t1:
                return False
    return True


def box_circle(bx0, by0, bx1, by1, cx, cy, r):
    nx = max(bx0, min(cx, bx1))
    ny = max(by0, min(cy, by1))
    return (nx - cx) ** 2 + (ny - cy) ** 2 < r ** 2


def edge_box(e, frac, ox, oy, w_edge):
    a, b = pos[e["frm"]], pos[e["to"]]
    lx = a["x"] + (b["x"] - a["x"]) * frac + ox
    ly = a["y"] + (b["y"] - a["y"]) * frac + oy
    lw = w_edge(e["label"])
    return (lx - lw / 2, ly - NL.EDGE_BOX_HALF,
            lx + lw / 2, ly + NL.EDGE_BOX_HALF)


def perp_dist(e, frac, ox, oy):
    a, b = pos[e["frm"]], pos[e["to"]]
    lx = a["x"] + (b["x"] - a["x"]) * frac + ox
    ly = a["y"] + (b["y"] - a["y"]) * frac + oy
    dx, dy = b["x"] - a["x"], b["y"] - a["y"]
    L = math.hypot(dx, dy)
    return abs((lx - a["x"]) * dy - (ly - a["y"]) * dx) / L if L else 0.0


W_R = lambda s: len(s) * NL.W_EDGE
W_P = lambda s: FE.getlength(s)


def static_hard(e, cand, detail=None):
    """State-independent hard violations of e's label alone."""
    frac, ox, oy = cand
    hard = 0
    for (w_edge, nbs, mname) in ((W_R, NB_R, "R16"), (W_P, NB_P, "PIL")):
        bx0, by0, bx1, by1 = edge_box(e, frac, ox, oy, w_edge)
        if bx0 < 0 or bx1 > VB_W or by0 < 0 or by1 > VB_H:
            hard += 1
            if detail is not None:
                detail.append(f"{e['id']} {e['label']!r} out of viewBox [{mname}]")
        for nb in nbs:
            if bx0 < nb[3] and nb[1] < bx1 and by0 < nb[4] and nb[2] < by1:
                hard += 1
                if detail is not None:
                    detail.append(f"{e['id']} {e['label']!r} overlaps node box {nb[0]} [{mname}]")
        for (cid, cx, cy, r_hit, r_core) in circles:
            if cid in (e["frm"], e["to"]):
                if box_circle(bx0, by0, bx1, by1, cx, cy, r_core):
                    hard += 1
                    if detail is not None:
                        detail.append(f"{e['id']} {e['label']!r} on endpoint core {cid} [{mname}]")
            elif box_circle(bx0, by0, bx1, by1, cx, cy, r_hit):
                hard += 1
                if detail is not None:
                    detail.append(f"{e['id']} {e['label']!r} on node {cid} hit r={r_hit} [{mname}]")
        for o in edges:
            if o["id"] == e["id"]:
                continue
            a, b = pos[o["frm"]], pos[o["to"]]
            if seg_hits_box(a["x"], a["y"], b["x"], b["y"],
                            bx0, by0, bx1, by1):
                hard += 1
                if detail is not None:
                    detail.append(f"{e['id']} {e['label']!r} crossed by line {o['id']} [{mname}]")
    return hard


def pair_terms(e, cand, boxes_r, boxes_p, state):
    """(hard, soft) from edge-label pairs involving e. boxes_r/p
    map edge id -> current box under each metric set."""
    hard = 0
    soft = 0.0
    br = edge_box(e, *cand, W_R)
    bpi = edge_box(e, *cand, W_P)
    for o in edges:
        if o["id"] == e["id"]:
            continue
        orr, opi = boxes_r[o["id"]], boxes_p[o["id"]]
        for (bi, bj) in ((br, orr), (bpi, opi)):
            if bi[0] < bj[2] and bj[0] < bi[2] and bi[1] < bj[3] and bj[1] < bi[3]:
                hard += 1
        if (br[0] - 6 < orr[2] and orr[0] < br[2] + 6
                and br[1] - 6 < orr[3] and orr[1] < br[3] + 6):
            soft += 5
    return hard, soft


def edge_soft(e, cand):
    soft = 0.2 * max(0.0, perp_dist(e, *cand) - 20)
    soft += 0.02 * (abs(cand[0] - 0.5) * 100 + abs(cand[1])
                    + abs(cand[2] + 10))
    return soft


def boxes_for(state):
    br = {e["id"]: edge_box(e, *state[(e["frm"], e["to"])], W_R)
          for e in edges}
    bp_ = {e["id"]: edge_box(e, *state[(e["frm"], e["to"])], W_P)
           for e in edges}
    return br, bp_


def total(state, static_cache):
    br, bp_ = boxes_for(state)
    hard = 0
    soft = 0.0
    for e in edges:
        cand = state[(e["frm"], e["to"])]
        hard += static_cache[(e["id"], cand)]
        soft += edge_soft(e, cand)
        ph, ps = pair_terms(e, cand, br, bp_, state)
        hard += ph
        soft += ps
    return hard, soft


def descend(state, cands_by_edge, static_cache, label, max_iter=30):
    cur = total(state, static_cache)
    print(f"{label} start: hard={cur[0]} soft={cur[1]:.2f}", flush=True)
    for it in range(max_iter):
        improved = False
        br, bp_ = boxes_for(state)
        for e in edges:
            key = (e["frm"], e["to"])
            cur_e = state[key]
            base_h = static_cache[(e["id"], cur_e)] + \
                pair_terms(e, cur_e, br, bp_, state)[0]
            base_s = edge_soft(e, cur_e) + \
                pair_terms(e, cur_e, br, bp_, state)[1]
            best, best_key = cur_e, (base_h, base_s)
            for cand in cands_by_edge[e["id"]]:
                if cand == cur_e:
                    continue
                sh = static_cache[(e["id"], cand)]
                if sh > best_key[0]:
                    continue  # cannot win on hard
                h = sh + pair_terms(e, cand, br, bp_, state)[0]
                s = edge_soft(e, cand) + \
                    pair_terms(e, cand, br, bp_, state)[1]
                if h * 1000 + s < best_key[0] * 1000 + best_key[1] - 1e-9:
                    best, best_key = cand, (h, s)
            if best != cur_e:
                state[key] = best
                br[e["id"]] = edge_box(e, *best, W_R)
                bp_[e["id"]] = edge_box(e, *best, W_P)
                improved = True
        cur = total(state, static_cache)
        print(f"{label} iter {it}: hard={cur[0]} soft={cur[1]:.2f}",
              flush=True)
        if not improved:
            break
    return cur


DEFAULT = (0.5, 0, -10)
state = {(e["frm"], e["to"]): DEFAULT for e in edges}

# Phase 1: coarse grid, static scores precomputed.
FRACS = [round(0.05 + 0.05 * i, 2) for i in range(19)]
OXS = list(range(-160, 161, 5))
OYS = list(range(-50, 51, 5))
COARSE = [(f, x, y) for f in FRACS for x in OXS for y in OYS]
print(f"precomputing static scores: {len(COARSE)} candidates x "
      f"{len(edges)} edges", flush=True)
static_cache = {}
for e in edges:
    for cand in COARSE:
        static_cache[(e["id"], cand)] = static_hard(e, cand)
    static_cache[(e["id"], DEFAULT)] = static_hard(e, DEFAULT)
cands1 = {e["id"]: COARSE for e in edges}
cur = descend(state, cands1, static_cache, "phase1")

# Phase 2: fine local grid around each current position.
for round_ in range(6):
    if cur[0] == 0:
        # one fine polish pass for soft, then stop
        pass
    cands2 = {}
    for e in edges:
        f0, x0, y0 = state[(e["frm"], e["to"])]
        cset = set()
        for df in [round(-0.05 + 0.005 * i, 3) for i in range(21)]:
            f = round(f0 + df, 3)
            if not (0.02 <= f <= 0.98):
                continue
            for dx in range(-20, 21, 2):
                for dy in range(-20, 21, 2):
                    cset.add((f, x0 + dx, y0 + dy))
        cands2[e["id"]] = sorted(cset)
        for cand in cands2[e["id"]]:
            if (e["id"], cand) not in static_cache:
                static_cache[(e["id"], cand)] = static_hard(e, cand)
    cur = descend(state, cands2, static_cache, f"phase2.{round_}")
    if cur[0] == 0:
        break

print(f"final: hard={cur[0]} soft={cur[1]:.2f}")
if cur[0]:
    print("RESIDUAL HARD VIOLATIONS:")
    br, bp_ = boxes_for(state)
    for e in edges:
        det = []
        static_hard(e, state[(e["frm"], e["to"])], det)
        for d in det:
            print("  " + d)
        ph, _ = pair_terms(e, state[(e["frm"], e["to"])], br, bp_, state)
        if ph:
            print(f"  {e['id']} {e['label']!r}: {ph} pair overlap(s)")
print("NARROW_EDGE_POS = {")
for e in edges:
    key = (e["frm"], e["to"])
    print(f'    {key!r}: {state[key]!r},  # {e["id"]} {e["label"]!r}')
print("}")


def seg_point_dist(x1, y1, x2, y2, px, py):
    dx, dy = x2 - x1, y2 - y1
    L2 = dx * dx + dy * dy
    t = 0.0 if L2 == 0 else max(0.0, min(1.0,
                                         ((px - x1) * dx + (py - y1) * dy) / L2))
    return math.hypot(px - (x1 + t * dx), py - (y1 + t * dy))


print("\nthrough-core lines (record only):")
n_through = 0
for e in edges:
    a, b = pos[e["frm"]], pos[e["to"]]
    for (cid, cx, cy, r_hit, r_core) in circles:
        if cid in (e["frm"], e["to"]):
            continue
        d = seg_point_dist(a["x"], a["y"], b["x"], b["y"], cx, cy)
        if d < r_core:
            n_through += 1
            print(f"  {e['id']} {e['frm']}->{e['to']} passes {d:.1f} "
                  f"from {cid} centre (core r={r_core})")
print(f"  total: {n_through}")
----- END FILE cycle18b-work/search_narrow_edge_pos.py -----
----- BEGIN FILE cycle18b-work/diagnose_stuck.py (sha256 47774ff26f9e9a9e3d8f5452d8c91c710a61fd2b99dfe470459fcc6f3601bb9d) -----
#!/usr/bin/env python3
"""Cycle 18b — diagnose the search's stuck hard=2 state.

Re-runs phase 1 (deterministic, fast with precomputation), then
prints every residual hard violation by name and, for each stuck
edge, the minimum achievable (static + pair) hard over the FULL
coarse candidate set given the others fixed — i.e. whether a
single-edge move can fix it at all.
"""
import ast
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import importlib.util
spec = importlib.util.spec_from_file_location(
    "search", Path(__file__).parent / "search_narrow_edge_pos.py")
# Reuse the search module's machinery without running its main body:
src = (Path(__file__).parent / "search_narrow_edge_pos.py").read_text()
head = src.split("DEFAULT = (0.5, 0, -10)")[0]
ns = {"__file__": str(Path(__file__).parent / "search_narrow_edge_pos.py")}
exec(head, ns)

edges = ns["edges"]
static_hard = ns["static_hard"]
pair_terms = ns["pair_terms"]
edge_soft = ns["edge_soft"]
boxes_for = ns["boxes_for"]
total = ns["total"]
edge_box = ns["edge_box"]
W_R, W_P = ns["W_R"], ns["W_P"]
pos = ns["pos"]

FRACS = [round(0.05 + 0.05 * i, 2) for i in range(19)]
OXS = list(range(-160, 161, 5))
OYS = list(range(-50, 51, 5))
COARSE = [(f, x, y) for f in FRACS for x in OXS for y in OYS]
DEFAULT = (0.5, 0, -10)
state = {(e["frm"], e["to"]): DEFAULT for e in edges}
static_cache = {}
for e in edges:
    for cand in COARSE:
        static_cache[(e["id"], cand)] = static_hard(e, cand)
    static_cache[(e["id"], DEFAULT)] = static_hard(e, DEFAULT)

# phase-1 descent (same as the search)
for it in range(30):
    improved = False
    br, bp_ = boxes_for(state)
    for e in edges:
        key = (e["frm"], e["to"])
        cur_e = state[key]
        base_h = static_cache[(e["id"], cur_e)] + pair_terms(e, cur_e, br, bp_, state)[0]
        base_s = edge_soft(e, cur_e) + pair_terms(e, cur_e, br, bp_, state)[1]
        best, best_key = cur_e, (base_h, base_s)
        for cand in COARSE:
            if cand == cur_e:
                continue
            sh = static_cache[(e["id"], cand)]
            if sh > best_key[0]:
                continue
            h = sh + pair_terms(e, cand, br, bp_, state)[0]
            s = edge_soft(e, cand) + pair_terms(e, cand, br, bp_, state)[1]
            if h * 1000 + s < best_key[0] * 1000 + best_key[1] - 1e-9:
                best, best_key = cand, (h, s)
        if best != cur_e:
            state[key] = best
            br[e["id"]] = edge_box(e, *best, W_R)
            bp_[e["id"]] = edge_box(e, *best, W_P)
            improved = True
    cur = total(state, static_cache)
    print(f"iter {it}: hard={cur[0]} soft={cur[1]:.2f}")
    if not improved:
        break

print("\nRESIDUAL VIOLATIONS (named):")
br, bp_ = boxes_for(state)
for e in edges:
    cand = state[(e["frm"], e["to"])]
    det = []
    sh = static_hard(e, cand, det)
    ph, _ = pair_terms(e, cand, br, bp_, state)
    if sh or ph:
        print(f"{e['id']} {e['frm']}->{e['to']} {e['label']!r} at {cand}: "
              f"static={sh} pair={ph}")
        for d in det:
            print("   " + d)
        # best achievable single-edge move (full coarse set)
        best_h, best_c = None, None
        for c2 in COARSE:
            h = static_cache[(e["id"], c2)] + pair_terms(e, c2, br, bp_, state)[0]
            if best_h is None or h < best_h:
                best_h, best_c = h, c2
        print(f"   best single-edge move: hard={best_h} at {best_c}")
        a, b = pos[e["frm"]], pos[e["to"]]
        lx = a["x"] + (b["x"] - a["x"]) * cand[0] + cand[1]
        ly = a["y"] + (b["y"] - a["y"]) * cand[0] + cand[2]
        print(f"   label centre now ({lx:.0f},{ly:.0f}); line "
              f"({a['x']},{a['y']})->({b['x']},{b['y']})")
print("\nstate:")
for e in edges:
    print(f'    {(e["frm"], e["to"])!r}: {state[(e["frm"], e["to"])]!r},')
----- END FILE cycle18b-work/diagnose_stuck.py -----
----- BEGIN FILE cycle18b-work/analyze_narrow_labels.py (sha256 f8d91b36e63fba91ca4ba207935c2b8a0465b1243baf758ffeb3215bde417811) -----
#!/usr/bin/env python3
"""Cycle 18b independent narrow-label analysis (mirror of Cycle 18's
analyze_labels.py discipline, for the portrait layout).

Reads the SHIPPED model/generated-prototype-v17.html narrow data
blocks (NARROW_VIEWBOX / NARROW_POS / NARROW_EDGE_POS /
NARROW_EDGE_LABEL) plus PROOFS/CONCEPTS/EDGES, and verifies the
narrow geometry under TWO metric sets:

  - R16 metrics: char widths 10.1 (titles/subs) / 10.6 (edge),
    label box extents thm 38..58 / 53..73, cpt 20..40 / 34..54,
    edge box +-10, hit circles 34/26, endpoint cores 19/11.
  - PIL metrics: real DejaVu Sans 18px / DejaVu Sans Mono 16.5px
    text widths measured with PIL (the generator's label fonts
    are system sans/mono stacks; DejaVu is the conservative
    stand-in used since Cycle 18).

Classes (same as Cycle 18):
  (i)   edge-label vs edge-label overlap      -- must be empty
  (ii)  edge-label crossed by another line    -- must be empty
  (iii) node-label line crossings             -- reported only
        (incident lines start at the node by construction; the
        paint-order halo masks them; accepted residual class)
Plus: node geometry (circles + label boxes in viewBox, no
label-label overlap, no label on another node's hit circle),
edge labels in viewBox / clear of node boxes / clear of circles,
and the through-core line report (record only).

Exit 0 iff (i) and (ii) are empty under BOTH metric sets and
node geometry is clean under both.
"""
import json
import math
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
HTML = HERE.parent / "model" / "generated-prototype-v17.html"

from PIL import ImageFont

SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
f_title = ImageFont.truetype(SANS, 18)
f_sub = ImageFont.truetype(MONO, 17)   # 16.5px -> 17 (ceil)
f_edge = ImageFont.truetype(MONO, 17)


def pil_w(font, text):
    return font.getlength(text)


def extract(html, name):
    m = re.search(r"var " + re.escape(name) + r" = (\[.*?\]|\{.*?\});",
                  html, re.S)
    return json.loads(m.group(1)) if m else None


def seg_hits_box(x1, y1, x2, y2, bx0, by0, bx1, by1):
    dx, dy = x2 - x1, y2 - y1
    t0, t1 = 0.0, 1.0
    for p, q in ((-dx, x1 - bx0), (dx, bx1 - x1),
                 (-dy, y1 - by0), (dy, by1 - y1)):
        if p == 0:
            if q < 0:
                return False
        else:
            t = q / p
            if p < 0:
                t0 = max(t0, t)
            else:
                t1 = min(t1, t)
            if t0 > t1:
                return False
    return True


def box_circle(b, cx, cy, r):
    nx = max(b[0], min(cx, b[2]))
    ny = max(b[1], min(cy, b[3]))
    return (nx - cx) ** 2 + (ny - cy) ** 2 < r ** 2


def overlap(a, b):
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def main():
    html = HTML.read_text(encoding="utf-8")
    proofs = extract(html, "PROOFS")
    concepts = extract(html, "CONCEPTS")
    edges = extract(html, "EDGES")
    pos = extract(html, "NARROW_POS")
    vb = extract(html, "NARROW_VIEWBOX")
    nep = extract(html, "NARROW_EDGE_POS") or {}
    nlab = extract(html, "NARROW_EDGE_LABEL") or {}
    short = extract(html, "SHORT_LABEL") or {}
    NW, NH = vb["w"], vb["h"]
    print(f"narrow viewBox {NW}x{NH}; {len(pos)} positions; "
          f"{len(edges)} edges")

    metric_sets = {
        "R16": (lambda t: len(t) * 10.1, lambda t: len(t) * 10.1,
                lambda t: len(t) * 10.6),
        "PIL": (lambda t: pil_w(f_title, t),
                lambda t: pil_w(f_sub, t),
                lambda t: pil_w(f_edge, t)),
    }
    all_clean = True
    for name, (wt, ws, we) in metric_sets.items():
        boxes = []   # (kind, id, x0,y0,x1,y1, text)
        circs = []   # (id, x, y, hit, core)
        for p in proofs:
            pt = pos[p["id"]]
            lab = short.get(p["id"]) or p["title"].split(" — ")[0]
            lw = wt(lab)
            boxes.append(("thm-label", p["id"], pt["x"] - lw / 2,
                          pt["y"] + 38, pt["x"] + lw / 2,
                          pt["y"] + 58, lab))
            sw = ws(p.get("field", ""))
            boxes.append(("thm-sub", p["id"], pt["x"] - sw / 2,
                          pt["y"] + 53, pt["x"] + sw / 2,
                          pt["y"] + 73, p.get("field", "")))
            circs.append((p["id"], pt["x"], pt["y"], 34, 19))
        for c in concepts:
            pt = pos[c["id"]]
            lw = wt(c.get("label", ""))
            boxes.append(("cpt-label", c["id"], pt["x"] - lw / 2,
                          pt["y"] + 20, pt["x"] + lw / 2,
                          pt["y"] + 40, c.get("label", "")))
            sw = ws(c.get("sub", ""))
            boxes.append(("cpt-sub", c["id"], pt["x"] - sw / 2,
                          pt["y"] + 34, pt["x"] + sw / 2,
                          pt["y"] + 54, c.get("sub", "")))
            circs.append((c["id"], pt["x"], pt["y"], 26, 11))
        node_viol = []
        for (cid, cx, cy, hr, cr) in circs:
            if cx - hr < 0 or cx + hr > NW or cy - hr < 0 or cy + hr > NH:
                node_viol.append(f"circle out of viewBox {cid}")
        for b in boxes:
            if b[2] < 0 or b[4] > NW or b[3] < 0 or b[5] > NH:
                node_viol.append(f"label out of viewBox {b[0]} {b[1]}")
        for i in range(len(boxes)):
            for j in range(i + 1, len(boxes)):
                a, b = boxes[i], boxes[j]
                if a[1] != b[1] and overlap(a[2:6], b[2:6]):
                    node_viol.append(f"label overlap {a[1]} vs {b[1]}")
        for b in boxes:
            for (cid, cx, cy, hr, cr) in circs:
                if cid != b[1] and box_circle(b[2:6], cx, cy, hr):
                    node_viol.append(f"label {b[1]} on node {cid}")
        eboxes = []
        edge_viol = []
        for e in edges:
            a, b = pos[e[0]], pos[e[1]]
            ep = nep.get(f"{e[0]}->{e[1]}") or [0.5, 0, -10]
            lx = a["x"] + (b["x"] - a["x"]) * ep[0] + ep[1]
            ly = a["y"] + (b["y"] - a["y"]) * ep[0] + ep[2]
            txt = nlab.get(f"{e[0]}->{e[1]}") or str(e[2])
            lw = we(txt)
            eb = (lx - lw / 2, ly - 10, lx + lw / 2, ly + 10)
            eboxes.append((e, eb))
            if eb[0] < 0 or eb[2] > NW or eb[1] < 0 or eb[3] > NH:
                edge_viol.append(f"edge label out of viewBox {e[0]}->{e[1]}")
            for bx in boxes:
                if overlap(eb, bx[2:6]):
                    edge_viol.append(
                        f"edge label {e[0]}->{e[1]} on {bx[0]} {bx[1]}")
            for (cid, cx, cy, hr, cr) in circs:
                r = cr if cid in (e[0], e[1]) else hr
                if box_circle(eb, cx, cy, r):
                    edge_viol.append(
                        f"edge label {e[0]}->{e[1]} on node {cid}")
        cls_i, cls_ii, cls_iii = [], [], []
        for i in range(len(eboxes)):
            for j in range(i + 1, len(eboxes)):
                ei, bi = eboxes[i]
                ej, bj = eboxes[j]
                if overlap(bi, bj):
                    cls_i.append(f"{ei[0]}->{ei[1]} vs {ej[0]}->{ej[1]}")
        for e, eb in eboxes:
            for o in edges:
                if o is e:
                    continue
                oa, ob = pos[o[0]], pos[o[1]]
                if seg_hits_box(oa["x"], oa["y"], ob["x"], ob["y"],
                                eb[0], eb[1], eb[2], eb[3]):
                    cls_ii.append(
                        f"label {e[0]}->{e[1]} crossed by {o[0]}->{o[1]}")
        for b in boxes:
            for o in edges:
                oa, ob = pos[o[0]], pos[o[1]]
                if seg_hits_box(oa["x"], oa["y"], ob["x"], ob["y"],
                                b[2], b[3], b[4], b[5]):
                    cls_iii.append(
                        f"{b[0]} {b[1]} crossed by {o[0]}->{o[1]}")
        clean = not node_viol and not edge_viol and not cls_i and not cls_ii
        all_clean = all_clean and clean
        print(f"[{name}] node violations: {len(node_viol)}; "
              f"edge-label violations: {len(edge_viol)}; "
              f"(i) overlaps: {len(cls_i)}; (ii) crossings: "
              f"{len(cls_ii)}; (iii) node-label crossings "
              f"(record only): {len(cls_iii)}")
        for v in node_viol + edge_viol + cls_i + cls_ii:
            print(f"  VIOLATION [{name}] {v}")
    # through-core report (record only, accepted residual class)
    print("through-core lines (record only):")
    n = 0
    for e in edges:
        a, b = pos[e[0]], pos[e[1]]
        for p in proofs:
            if p["id"] in (e[0], e[1]):
                continue
            pt = pos[p["id"]]
            dx, dy = b["x"] - a["x"], b["y"] - a["y"]
            L2 = dx * dx + dy * dy
            t = max(0.0, min(1.0, ((pt["x"] - a["x"]) * dx +
                                   (pt["y"] - a["y"]) * dy) / L2))
            d = math.hypot(pt["x"] - (a["x"] + t * dx),
                           pt["y"] - (a["y"] + t * dy))
            if d < 19:
                n += 1
                print(f"  {e[0]}->{e[1]} passes {d:.1f} from "
                      f"{p['id']} centre (core r=19)")
    print(f"  total: {n}")
    print("RESULT:", "CLEAN" if all_clean else "VIOLATIONS PRESENT")
    return 0 if all_clean else 1


if __name__ == "__main__":
    sys.exit(main())
----- END FILE cycle18b-work/analyze_narrow_labels.py -----
----- BEGIN FILE cycle18-work/build_pack.py (sha256 dd53dcd7c6eadf6c7b55ed1f0f0d23410c84636bc3e2752d610abb7f1542fad2) -----
#!/usr/bin/env python3
"""MATHNET Cycle 18 + 18b evidence-pack builder (slim format, final).

Assembles cycle-18-evidence-pack.md (final state after Cycle 18b):
  PART 0  header + Cycle 18 verdict disposition + 18b result +
          file inventory (SHA-256)
  PART 1  cycle-18-log.md (full, incl. the §14 Cycle 18b addendum)
  PART 2  model evidence: Cycle 18 record-granularity delta +
          Cycle 18b unchanged proof + anchor (full)
  PART 3  model/build_prototype.py + model/test_prototype.py +
          model/narrow_layout.py (full; heavily rewritten)
  PART 4  small-edit diffs: run_all_checks.py label, backlog.md
          MN-BL-17 (before-states = cycle18b-work/pre-cycle18b-*
          snapshots, SHA-pinned in pre-cycle18b-shas.txt)
  PART 5  cycle18-work + cycle18b-work scripts (full)
  PART 6  fresh suite outputs (verbatim)
  PART 7  break scripts (full) + outputs (Cycle 18 + 18b)
  PART 8  unchanged files pinned by SHA (Cycle 17 pack pointers)
Embedded files sit between BEGIN/END FILE markers; run with
--verify to re-extract and SHA-compare byte-identical.
"""
import difflib
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "cycle-18-evidence-pack.md"
EQ = "=" * 72


def sha(b):
    return hashlib.sha256(b).hexdigest()


def read(p):
    return (ROOT / p).read_bytes()


def text(p):
    return read(p).decode("utf-8")


def run(cmd):
    proc = subprocess.run(cmd, capture_output=True, text=True, cwd=ROOT)
    return proc.returncode, (proc.stdout + proc.stderr).strip()


def embed(path):
    body = text(path)
    if not body.endswith("\n"):
        body += "\n"
    return (f"----- BEGIN FILE {path} (sha256 {sha(read(path))}) -----\n"
            f"{body}----- END FILE {path} -----\n")


def part(n, title):
    return f"\n{EQ}\nPART {n} — {title}\n{EQ}\n"


def build():
    out = []
    out.append(f"""
{EQ}
PART 0 — CYCLE 18 + 18b EVIDENCE PACK: WHAT THIS IS
{EQ}

MATHNET — Cycle 18 Evidence Pack (slim pack; FINAL state after
Cycle 18b). Assembled 6 Dec 2026. Repo head d2b2b96b (the Cycle 18
content push; CI run #20 GREEN for Cycle 18). Live artifact: v16
(deployed 6 Dec 2026 ~08:57am); the v17 artifact build is shipped
but NOT shared — the public link still serves v16. Cycle 18b has
NOT been pushed: no CI run exists for 18b — do NOT claim CI passes
for 18b. The parent re-pushes ONCE (cycle-18-log.md §14.5, 12
content paths vs d2b2b96b), observes CI, re-runs the live 390px
check (scrolled capture + real touch test), then Jake's deploy
yes. Wave 2 follows.

CYCLE 18 RESULT (detail cycle-18-log.md §§1-13): the UI-filter
bug from the Cycle 18 verdict (a) FIXED (MN-THM-000010.field
"Algebra" -> "Algebra & series"; model re-chained ONCE from the
Cycle 16 base: chain 103 -> 117, cumulative 18f05a21e96c ->
0479abc468f0, model SHA 00541f6c16cf...). Parity check (d)1
implemented as R15, break-proven. v16 live-check defects fixed:
hover-preview clip (measured placement) and edge-label crowding
(EDGE_POS retune, halo, R13 (i)/(ii)). Counts 10/18/11/12/19/30/8.

CYCLE 18b RESULT (detail cycle-18-log.md §14): the post-upload
390px inspection found the Cycle 18 narrow view (k=1.95 centred)
cropped 11 of 15 nodes off-screen at 390px (incl. angle-sum
x=105, geom-sum x=740) inside a ~201px letterboxed band. 18b
replaces it with a portrait narrow layout computed from the model
(model/narrow_layout.py): viewBox 560x928, columns by field, rows
by level + model order, concepts packed into a top band; stage
aspect-ratio 560/928 (577px at 390px, no letterbox); fit-all
default view on both layouts; rendered sizes at 390px titles
11.19px / subs 10.25px / edge labels 10.25px; ALL 15 nodes
visible at load. Narrow edge labels tuned to hard=0 under R16 +
PIL metrics (one narrow-only abbreviation: "modern uses" for
"modern telling uses", search-proven, PART 5). New R16 verifies
the narrow geometry (break-proven, PART 7). v17 rebuilt:
128,130 bytes, SHA 6a644a57a77b...; run_all_checks.py PRE-FLIGHT
OK (7/7). Desktop presentation byte-unchanged (POS/CONCEPTS/
EDGE_POS, 900x520, 12.5/10/10.5px). NO model change in 18b (no
regeneration, no pipeline run, latest.json untouched). MN-BL-17:
"portrait re-layout implemented, live re-verify pending" — NOT
done until the live touch check passes. Honest limit: no DOM
test on this VM.

CYCLE 18 VERDICT DISPOSITION (detail cycle-18-log.md §2):
- (a) PASS WITH CHANGES: field bug FIXED (PART 2).
- (b) PASS: no action; live DOM check is the parent's step.
- (c) PASS: no action.
- (d)1 parity check: FIXED as R15 (PART 3), break-proven (PART 7).
- (d)2 T4c accent/name variants: noted, not changed (backlog).
- (d)3 R12 substring vs verbatim axiom list: noted, not changed
  (backlog).
- (e) slim packs standard: this pack.
- (f) order: fixes first, upload once, CI, live check, deploy;
  Wave 2 after. (18b inserted after the live 390px check found
  the crop; the order otherwise stands.)

SLIM-PACK RULE: full files for new/heavily-rewritten
(build_prototype.py + test_prototype.py + narrow_layout.py
PART 3; cycle18-work + cycle18b-work scripts PART 5; break
scripts PART 7; the log PART 1). Small edits are diff -u +
SHA-256 pins on both sides (PART 4; before-states are the
cycle18b-work/pre-cycle18b-* snapshots, pinned in
pre-cycle18b-shas.txt). The model is evidenced at record
granularity (PART 2). generated-prototype-v17.html is pinned by
SHA-256 + size with suite evidence (PART 6) — the generator
(PART 3) + model pin reproduce it; check_committed_html FRESH
proves the committed HTML matches. Unchanged files are pinned by
SHA with pointers to the Cycle 17 pack (PART 8). Suite outputs
are fresh and verbatim (PARTS 6-7).

FILE INVENTORY (changed in Cycle 18/18b; SHA-256 of current file):
- model/mathnet-model-v1.json     {sha(read('model/mathnet-model-v1.json'))}  (PART 2; unchanged in 18b)
- model/chain-anchor.json         {sha(read('model/chain-anchor.json'))}  (full PART 2; unchanged in 18b)
- model/build_prototype.py        {sha(read('model/build_prototype.py'))}  (full PART 3)
- model/test_prototype.py         {sha(read('model/test_prototype.py'))}  (full PART 3)
- model/narrow_layout.py          {sha(read('model/narrow_layout.py'))}  (full PART 3, NEW in 18b)
- model/generated-prototype-v17.html {sha(read('model/generated-prototype-v17.html'))}  (pin + evidence PART 6)
- run_all_checks.py               {sha(read('run_all_checks.py'))}  (diff PART 4)
- backlog.md                      {sha(read('backlog.md'))}  (diff PART 4)
- cycle-18-log.md                 {sha(read('cycle-18-log.md'))}  (full PART 1, incl. §14)
- cycle18-work/apply_field_fix.py {sha(read('cycle18-work/apply_field_fix.py'))}  (full PART 5)
- cycle18-work/analyze_labels.py  {sha(read('cycle18-work/analyze_labels.py'))}  (full PART 5)
- cycle18-work/search_edge_pos.py {sha(read('cycle18-work/search_edge_pos.py'))}  (full PART 5)
- cycle18b-work/search_narrow_edge_pos.py {sha(read('cycle18b-work/search_narrow_edge_pos.py'))}  (full PART 5, NEW)
- cycle18b-work/diagnose_stuck.py {sha(read('cycle18b-work/diagnose_stuck.py'))}  (full PART 5, NEW)
- cycle18b-work/analyze_narrow_labels.py {sha(read('cycle18b-work/analyze_narrow_labels.py'))}  (full PART 5, NEW)
- cycle18-work/build_pack.py      (this builder; SHA in PART 5 header note)
""")

    out.append(part(1, "cycle-18-log.md (full, incl. §14 Cycle 18b)"))
    out.append(embed("cycle-18-log.md"))

    # PART 2 — model evidence: Cycle 18 delta + 18b unchanged proof
    out.append(part(2, "Model evidence (record granularity) + anchor"))
    out.append("CYCLE 18b MODEL STATE: UNCHANGED. Model SHA-256 "
               f"{sha(read('model/mathnet-model-v1.json'))} and anchor "
               f"SHA-256 {sha(read('model/chain-anchor.json'))} are "
               "the Cycle 18 pins (model 00541f6c16cf..., anchor "
               "c173ea82378a...); no regeneration, no pipeline run, "
               "latest.json untouched (SHA "
               f"{sha(read('lean-test/runs/latest.json'))}).\n\n")
    old = json.loads(text("cycle18-work/pre-cycle18-model.json"))
    new = json.loads(text("model/mathnet-model-v1.json"))
    old_anchor = json.loads(text("cycle18-work/pre-cycle18-anchor.json"))
    new_anchor = json.loads(text("model/chain-anchor.json"))
    o_thm = {t["id"]: t for t in old["theorems"]}
    n_thm = {t["id"]: t for t in new["theorems"]}
    lines = []
    lines.append("Cycle 18 model delta vs the Cycle 17 final model "
                 "(cycle18-work/pre-cycle18-model.json, the Cycle 17 "
                 "pack's model):")
    lines.append(f"- model SHA-256: {sha(read('cycle18-work/pre-cycle18-model.json'))}"
                 f" -> {sha(read('model/mathnet-model-v1.json'))}")
    lines.append(f"- anchor SHA-256: {sha(read('cycle18-work/pre-cycle18-anchor.json'))}"
                 f" -> {sha(read('model/chain-anchor.json'))}")
    for tid in sorted(n_thm):
        o, n = o_thm[tid], n_thm[tid]
        for k in sorted(set(o) | set(n)):
            if o.get(k) != n.get(k):
                lines.append(f"- {tid}.{k}: {o.get(k)!r} -> {n.get(k)!r}")
    for coll in ("pathways", "sources"):
        oc = {r["id"]: r for r in old[coll]}
        nc = {r["id"]: r for r in new[coll]}
        for rid in sorted(nc):
            o, n = oc[rid], nc[rid]
            if o.get("revision_history") != n.get("revision_history"):
                lines.append(f"- {rid}.revision_history last entry:")
                lines.append(f"  old: {json.dumps(o['revision_history'][-1], ensure_ascii=False)}")
                lines.append(f"  new: {json.dumps(n['revision_history'][-1], ensure_ascii=False)}")
            rest_o = {k: v for k, v in o.items() if k != "revision_history"}
            rest_n = {k: v for k, v in n.items() if k != "revision_history"}
            if rest_o != rest_n:
                lines.append(f"- {rid}: NON-HISTORY CONTENT CHANGED (unexpected)")
    for coll in ("proofs", "formal_proofs", "dependencies",
                 "contributors", "concepts", "verification_runs"):
        same = old.get(coll) == new.get(coll)
        lines.append(f"- collection {coll}: {'identical' if same else 'DIFFERS (unexpected)'}")
    for key in sorted(set(old) | set(new)):
        if key in ("theorems", "pathways", "sources", "proofs",
                   "formal_proofs", "dependencies", "contributors",
                   "concepts", "verification_runs", "revision_chain",
                   "record_manifest"):
            continue
        same = old.get(key) == new.get(key)
        lines.append(f"- top-level {key}: {'identical' if same else 'DIFFERS (unexpected)'}")
    lines.append(f"- record_manifest: old {json.dumps(old['record_manifest'])}"
                 f" -> new {json.dumps(new['record_manifest'])}")
    oc, nc = old["revision_chain"], new["revision_chain"]
    first_diff = next((i for i, (a, b) in enumerate(zip(oc, nc)) if a != b), None)
    lines.append(f"- chain: {len(oc)} -> {len(nc)} entries; first differing entry "
                 f"index {first_diff} (record {nc[first_diff]['record_id'] if first_diff is not None else '-'}); "
                 f"entries before it identical")
    lines.append(f"- chain cumulative: {old_anchor['chain_cumulative_sha256']}"
                 f" -> {new_anchor['chain_cumulative_sha256']}")
    lines.append(f"- anchor prev pins: prev_chain_length "
                 f"{new_anchor['prev_chain_length']}, prev_cumulative "
                 f"{new_anchor['prev_chain_cumulative_sha256']} "
                 f"(the Cycle 16 base / repo head state — unchanged)")
    lines.append(f"- manifest counts: {json.dumps(new_anchor['manifest_counts'])}")
    lines.append(f"- regeneration reason (all 3 new history entries): "
                 f"{new['pathways'][0]['revision_history'][-1]['reason']!r}")
    out.append("\n".join(lines) + "\n\n")
    out.append(embed("model/chain-anchor.json"))

    out.append(part(3, "Generator + HTML suite + narrow layout "
                       "(full; heavily rewritten)"))
    out.append(embed("model/build_prototype.py"))
    out.append(embed("model/test_prototype.py"))
    out.append(embed("model/narrow_layout.py"))

    # PART 4 — small diffs vs pre-cycle18b snapshots
    out.append(part(4, "Small-edit diffs (before-states = "
                       "cycle18b-work/pre-cycle18b-* snapshots)"))
    out.append("Snapshot pins (cycle18b-work/pre-cycle18b-shas.txt):\n"
               + text("cycle18b-work/pre-cycle18b-shas.txt") + "\n")
    for path, snap in (("run_all_checks.py",
                        "cycle18b-work/pre-cycle18b-run_all_checks.py"),
                       ("backlog.md",
                        "cycle18b-work/pre-cycle18b-backlog.md")):
        before, now = text(snap), text(path)
        out.append(f"\n{path}: before SHA {sha(read(snap))} "
                   f"(snapshot {snap}); after SHA {sha(read(path))}\n")
        out.append("".join(difflib.unified_diff(
            before.splitlines(keepends=True),
            now.splitlines(keepends=True),
            f"{path} (pre-18b)", f"{path} (18b)")))
    out.append("\n(Cycle 18's PART 4 diffs — run_all_checks R0-R14 -> "
               "R0-R15 and the MN-BL-17 creation — are in the "
               "previous version of this pack; the snapshot pins "
               "above chain from that state.)\n")

    out.append(part(5, "cycle18-work + cycle18b-work scripts (full)"))
    out.append(f"(build_pack.py, this builder: SHA-256 "
               f"{sha(Path(__file__).read_bytes())} at pack-build time; "
               f"embedded last in this part.)\n\n")
    for p in ("cycle18-work/apply_field_fix.py",
              "cycle18-work/analyze_labels.py",
              "cycle18-work/search_edge_pos.py",
              "cycle18b-work/search_narrow_edge_pos.py",
              "cycle18b-work/diagnose_stuck.py",
              "cycle18b-work/analyze_narrow_labels.py",
              "cycle18-work/build_pack.py"):
        out.append(embed(p))

    out.append(part(6, "Fresh suite outputs (verbatim)"))
    rc, o = run([sys.executable, "run_all_checks.py", "--base-model",
                 "cycle17-work/base-model-cycle16.json", "--base-anchor",
                 "cycle17-work/base-anchor-cycle16.json"])
    out.append(f"$ python3 run_all_checks.py --base-model "
               f"cycle17-work/base-model-cycle16.json --base-anchor "
               f"cycle17-work/base-anchor-cycle16.json  (rc={rc})\n{o}\n\n")
    rc, o = run([sys.executable, "model/test_prototype.py"])
    keep = [ln for ln in o.splitlines()
            if ln.startswith(("PASS R13", "PASS R14", "PASS R15",
                              "PASS R16", "RESULT"))]
    out.append(f"$ python3 model/test_prototype.py (rc={rc}; "
               f"R13/R14/R15/R16 + RESULT lines)\n"
               + "\n".join(keep) + "\n\n")
    rc, o = run([sys.executable, "cycle18b-work/analyze_narrow_labels.py"])
    out.append(f"$ python3 cycle18b-work/analyze_narrow_labels.py "
               f"(rc={rc})\n{o}\n\n")
    out.append("$ narrow edge-label search (recorded output, "
               "cycle18b-work/search-output.txt)\n"
               + text("cycle18b-work/search-output.txt") + "\n")
    rc, o = run([sys.executable, "model/narrow_layout.py"])
    out.append(f"$ python3 model/narrow_layout.py (rc={rc})\n{o}\n\n")
    rc, o = run([sys.executable, "-c",
                 "import json, re; html=open('model/generated-prototype-v17.html').read(); "
                 "proofs=json.loads(re.search(r'var PROOFS = (\\[.*?\\]);', html, re.S).group(1)); "
                 "[print(p['id'], 'field:', repr(p['field'])) for p in proofs if p['id'] in ('geom-sum','sum')]; "
                 "print('Algebra & series occurrences:', html.count('Algebra & series'), "
                 "'| bare Algebra field occurrences:', html.count('\"field\": \"Algebra\"')); "
                 "print('Ten records hero:', 'Ten records' in html); "
                 "print('desktop viewBox default 900x520:', 'viewBox=\"0 0 900 520\"' in html); "
                 "print('narrow viewBox 560x928:', '\"w\": 560, \"h\": 928' in html); "
                 "print('aspect-ratio 560/928:', 'aspect-ratio:560/928' in html); "
                 "print('k=1.95 crop gone:', '1.95' not in html); "
                 "pos=json.loads(re.search(r'var POS = (\\{.*?\\});', html, re.S).group(1)); "
                 "print('desktop POS unchanged:', pos)"])
    out.append(f"$ preservation checks on the rebuilt v17 (rc={rc})\n{o}\n")

    out.append(part(7, "Break scripts (full) + outputs"))
    for p in ("cycle18-break-scripts/break_parity.py",
              "cycle18-break-scripts/break_r13_labels.py",
              "cycle18-break-scripts/break_field_fix.py",
              "cycle18-break-scripts/test_preview_placement.js",
              "cycle18-break-scripts/test_mobile_graph.js",
              "cycle18b-break-scripts/break_r16_narrow.py",
              "cycle18b-break-scripts/test_narrow_layout.js"):
        out.append(embed(p))
    for cmd in ([sys.executable, "cycle18-break-scripts/break_parity.py"],
                [sys.executable, "cycle18-break-scripts/break_r13_labels.py"],
                [sys.executable, "cycle18-break-scripts/break_field_fix.py"],
                ["node", "cycle18-break-scripts/test_preview_placement.js"],
                [sys.executable, "cycle18b-break-scripts/break_r16_narrow.py"],
                ["node", "cycle18b-break-scripts/test_narrow_layout.js"]):
        rc, o = run(cmd)
        out.append(f"\n$ {' '.join(cmd)}  (rc={rc})\n{o}\n")
    rc, o = run(["node", "cycle18-break-scripts/test_mobile_graph.js"])
    out.append(f"\n$ node cycle18-break-scripts/test_mobile_graph.js  "
               f"(rc={rc} — EXPECTED: its 3 narrow-defaultView "
               f"assertions assert the Cycle 18 k=1.95 cropped view "
               f"and FAIL by design against the 18b fit-all build; "
               f"its pinch/svgPoint/desktop assertions still PASS. "
               f"Superseded by test_narrow_layout.js above; recorded "
               f"in cycle-18-log.md §14.3.)\n{o}\n")

    out.append(part(8, "Unchanged files pinned by SHA-256 "
                       "(full text in the Cycle 17 pack)"))
    unchanged = [
        ("model/mathnet-model-v1.json", "PART 2 record evidence; unchanged in 18b"),
        ("model/chain-anchor.json", "PART 2 full; unchanged in 18b"),
        ("model/test_model.py", "Cycle 17 pack PART 2 diff"),
        ("model/check_committed_html.py", "Cycle 17 pack PART 2 diff"),
        ("lean-test/verify_pipeline.py", "Cycle 17 pack PART 3 diff"),
        ("lean-test/test_verify_pipeline.py", "Cycle 17 pack PART 3 diff"),
        ("lean-test/leantest/Leantest/VerifyClassics.lean", "Cycle 17 pack PART 10 full"),
        ("lean-test/runs/run-20261206T033733310315Z.json", "Cycle 17 pack PART 10 full"),
        ("lean-test/runs/latest.json", "byte-identical to the run file"),
        ("cycle17-work/apply_model_edits.py", "Cycle 17 pack PART 6 full"),
        ("cycle17-work/verifyclassics-17.patch", "Cycle 17 pack PART 6 full"),
        ("cycle17-work/verify_layout17.py", "Cycle 17 pack PART 6"),
        ("cycle17-work/search_geom_layout.py", "Cycle 17 pack PART 6"),
        ("cycle-17-log.md", "Cycle 17 pack PART 1 full"),
        ("cycle-17-evidence-pack.md", "the Cycle 17 pack itself"),
    ]
    for p, where in unchanged:
        out.append(f"- {p}  {sha(read(p))}  ({where})\n")
    out.append("\nAlso unchanged: the workflow (.github/workflows/*, "
               "no-arg at b8d98756), the spec, the template, "
               "model/README.md, desktop graph data (POS/CONCEPTS/"
               "EDGE_POS) and desktop CSS.\n")

    out.append("\n--- END OF PACK ---\n")
    PACK.write_text("".join(out), encoding="utf-8")
    print(f"pack written: {PACK} ({PACK.stat().st_size} bytes, "
          f"sha256 {sha(PACK.read_bytes())})")


def verify():
    pack = PACK.read_text(encoding="utf-8")
    ok = True
    for m in re.finditer(r"----- BEGIN FILE (\S+) \(sha256 ([0-9a-f]{64})\) -----\n"
                         r"(.*?)----- END FILE \1 -----", pack, re.S):
        path, pin, body = m.group(1), m.group(2), m.group(3)
        real = read(path)
        body_bytes = body.encode("utf-8")
        if not body_bytes.endswith(b"\n"):
            body_bytes += b"\n"
        match = sha(real) == pin and body_bytes.rstrip(b"\n") == real.rstrip(b"\n")
        print(f"{'OK  ' if match else 'FAIL'} {path}")
        ok = ok and match
    tail = pack.rstrip().endswith("--- END OF PACK ---")
    print(f"{'OK  ' if tail else 'FAIL'} tail '--- END OF PACK ---'")
    ok = ok and tail
    print("RESULT:", "PACK VERIFIED" if ok else "PACK VERIFY FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    if "--verify" in sys.argv:
        sys.exit(verify())
    build()
    sys.exit(verify())
----- END FILE cycle18-work/build_pack.py -----

========================================================================
PART 6 — Fresh suite outputs (verbatim)
========================================================================
$ python3 run_all_checks.py --base-model cycle17-work/base-model-cycle16.json --base-anchor cycle17-work/base-anchor-cycle16.json  (rc=0)
PASS T4a no duplicate IDs — 117 ids, 117 unique
PASS T4b every MN- reference resolves — missing: []
PASS T4c no duplicate contributor names — 8 contributors, names unique
PASS T1 every edge has a resolvable source — 19 edges, 0 without a source
PASS T2 at least one theorem→theorem edge — 5 found: ['MN-DEP-000008', 'MN-DEP-000011', 'MN-DEP-000012', 'MN-DEP-000013', 'MN-DEP-000015']
PASS T3 two-source rule MN-THM-000001 (PROVED) — 5 independent parties: ['Euclid / Heath-Joyce edition', 'Euler / St. Petersburg Academy', 'Fürstenberg / American Mathematical Monthly', 'Mathlib community', 'ProofWiki community']
PASS T3 two-source rule MN-THM-000002 (PROVED) — 5 independent parties: ['Aristotle / Jenkinson translation', 'Aristotle / Loeb-Thomas edition', 'Corry / Tel Aviv University', 'Euclidean tradition / Heiberg edition', 'Mathlib community']
PASS T3 two-source rule MN-THM-000003 (PROVED) — 4 independent parties: ['Mathlib community', 'OpenStax / Strang & Herman', 'Oscar Levin / OpenMathBooks', 'UT Austin course text']
PASS T3 two-source rule MN-THM-000004 (PROVED) — 3 independent parties: ['Euclid / Heath-Joyce edition', 'Mathlib community', 'Todhunter edition (independent edition from Heath-Joyce)']
PASS T3 two-source rule MN-THM-000005 (PROVED) — 3 independent parties: ['Euclid / Heath-Joyce edition', 'Gauss', 'Mathlib community']
PASS T3 two-source rule MN-THM-000006 (PROVED) — 4 independent parties: ['Euclid / Heath-Joyce edition', 'Euclid / Heath-Perseus edition', 'Mathlib community', 'ProofWiki community']
PASS T3 two-source rule MN-THM-000007 (PROVED) — 4 independent parties: ['Mathlib community', 'ProofWiki community', 'University of Southampton (course material)', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000008 (PROVED) — 4 independent parties: ['Keith Conrad, University of Connecticut (course material)', 'Mathlib community', 'ProofWiki community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000009 (PROVED) — 3 independent parties: ['Euclid / Heath-Joyce edition', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000010 (PROVED) — 3 independent parties: ['Euclid / Heath-Joyce edition', 'Mathlib community', 'OpenStax / Strang & Herman']
PASS T5a MN-THM-000001 has exactly one main proof — 1 main, 4 total
PASS T5b MN-PRF-000001 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000002 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000003 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000004 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000002 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000005 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000006 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000003 has exactly one main proof — 1 main, 3 total
PASS T5b MN-PRF-000007 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000008 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000009 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000004 has exactly one main proof — 1 main, 3 total
PASS T5b MN-PRF-000010 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000011 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000012 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000005 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000013 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000006 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000014 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000007 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000015 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000008 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000016 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000009 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000017 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000010 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000018 has own ancestry + 5 evidence dims
PASS T5c no orphan proofs — orphans: []
PASS T6a MN-PRF-000001 dim3 present has a successful run, standard axioms — run MN-VRF-000001
PASS T6a MN-PRF-000005 dim3 present has a successful run, standard axioms — run MN-VRF-000002
PASS T6a MN-PRF-000007 dim3 present has a successful run, standard axioms — run MN-VRF-000003
PASS T6a MN-PRF-000010 dim3 present has a successful run, standard axioms — run MN-VRF-000004
PASS T6a MN-PRF-000013 dim3 present has a successful run, standard axioms — run MN-VRF-000007
PASS T6a MN-PRF-000014 dim3 present has a successful run, standard axioms — run MN-VRF-000008
PASS T6a MN-PRF-000015 dim3 present has a successful run, standard axioms — run MN-VRF-000009
PASS T6a MN-PRF-000016 dim3 present has a successful run, standard axioms — run MN-VRF-000010
PASS T6a MN-PRF-000017 dim3 present has a successful run, standard axioms — run MN-VRF-000011
PASS T6a MN-PRF-000018 dim3 present has a successful run, standard axioms — run MN-VRF-000012
PASS T6b MN-FML-000001 (proof MN-PRF-000001) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000002 (proof MN-PRF-000005) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000003 (proof MN-PRF-000007) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000004 (proof MN-PRF-000010) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000005 (proof MN-PRF-000010) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000006 (proof MN-PRF-000013) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000007 (proof MN-PRF-000014) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000008 (proof MN-PRF-000015) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000009 (proof MN-PRF-000016) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000010 (proof MN-PRF-000017) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000011 (proof MN-PRF-000018) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T7 no NQE / Theorem 8.7 as content — scope_note exclusion mention only
PASS T7b no theorem/proof record for NQE
PASS T8 AI-discovery claims require human review — bad: []
PASS T9a every status_source of MN-THM-000001 actually supports it — 5 sources all support MN-THM-000001
PASS T9a every status_source of MN-THM-000002 actually supports it — 5 sources all support MN-THM-000002
PASS T9a every status_source of MN-THM-000003 actually supports it — 4 sources all support MN-THM-000003
PASS T9a every status_source of MN-THM-000004 actually supports it — 4 sources all support MN-THM-000004
PASS T9a every status_source of MN-THM-000005 actually supports it — 4 sources all support MN-THM-000005
PASS T9a every status_source of MN-THM-000006 actually supports it — 4 sources all support MN-THM-000006
PASS T9a every status_source of MN-THM-000007 actually supports it — 4 sources all support MN-THM-000007
PASS T9a every status_source of MN-THM-000008 actually supports it — 4 sources all support MN-THM-000008
PASS T9a every status_source of MN-THM-000009 actually supports it — 3 sources all support MN-THM-000009
PASS T9a every status_source of MN-THM-000010 actually supports it — 3 sources all support MN-THM-000010
PASS T9a2 source MN-SRC-000001 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000002 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000003 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000004 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000005 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000006 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000007 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000008 supports_theorems reciprocated by each theorem's status_sources — 10 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000009 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000010 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000011 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000012 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000013 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000014 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000015 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000016 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000017 supports_theorems reciprocated by each theorem's status_sources — 2 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000018 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000019 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000020 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000021 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000022 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000023 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000024 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000025 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000026 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000027 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000028 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000029 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000030 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9b verified formal proof MN-FML-000001 has a passing MN-VRF — logs=['MN-VRF-000001'] latest=success
PASS T9b verified formal proof MN-FML-000002 has a passing MN-VRF — logs=['MN-VRF-000002'] latest=success
PASS T9b verified formal proof MN-FML-000003 has a passing MN-VRF — logs=['MN-VRF-000003'] latest=success
PASS T9b verified formal proof MN-FML-000004 has a passing MN-VRF — logs=['MN-VRF-000004'] latest=success
PASS T9b verified formal proof MN-FML-000005 has a passing MN-VRF — logs=['MN-VRF-000005'] latest=success
PASS T9b verified formal proof MN-FML-000006 has a passing MN-VRF — logs=['MN-VRF-000007'] latest=success
PASS T9b verified formal proof MN-FML-000007 has a passing MN-VRF — logs=['MN-VRF-000008'] latest=success
PASS T9b verified formal proof MN-FML-000008 has a passing MN-VRF — logs=['MN-VRF-000009'] latest=success
PASS T9b verified formal proof MN-FML-000009 has a passing MN-VRF — logs=['MN-VRF-000010'] latest=success
PASS T9b verified formal proof MN-FML-000010 has a passing MN-VRF — logs=['MN-VRF-000011'] latest=success
PASS T9b verified formal proof MN-FML-000011 has a passing MN-VRF — logs=['MN-VRF-000012'] latest=success
PASS T9c MN-PRF-000001 formalisation belongs to this proof — formal proof MN-FML-000001 proof_id=MN-PRF-000001
PASS T9c MN-PRF-000005 formalisation belongs to this proof — formal proof MN-FML-000002 proof_id=MN-PRF-000005
PASS T9c MN-PRF-000007 formalisation belongs to this proof — formal proof MN-FML-000003 proof_id=MN-PRF-000007
PASS T9c MN-PRF-000010 formalisation belongs to this proof — formal proof MN-FML-000004 proof_id=MN-PRF-000010
PASS T9c MN-PRF-000013 formalisation belongs to this proof — formal proof MN-FML-000006 proof_id=MN-PRF-000013
PASS T9c MN-PRF-000014 formalisation belongs to this proof — formal proof MN-FML-000007 proof_id=MN-PRF-000014
PASS T9c MN-PRF-000015 formalisation belongs to this proof — formal proof MN-FML-000008 proof_id=MN-PRF-000015
PASS T9c MN-PRF-000016 formalisation belongs to this proof — formal proof MN-FML-000009 proof_id=MN-PRF-000016
PASS T9c MN-PRF-000017 formalisation belongs to this proof — formal proof MN-FML-000010 proof_id=MN-PRF-000017
PASS T9c MN-PRF-000018 formalisation belongs to this proof — formal proof MN-FML-000011 proof_id=MN-PRF-000018
PASS T10a manifest count matches theorems — manifest=10 actual=10
PASS T10b theorems ids contiguous from 1 (deletion breaks this) — ids=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010']
PASS T10a manifest count matches proofs — manifest=18 actual=18
PASS T10b proofs ids contiguous from 1 (deletion breaks this) — ids=['MN-PRF-000001', 'MN-PRF-000002', 'MN-PRF-000003', 'MN-PRF-000004', 'MN-PRF-000005', 'MN-PRF-000006', 'MN-PRF-000007', 'MN-PRF-000008', 'MN-PRF-000009', 'MN-PRF-000010', 'MN-PRF-000011', 'MN-PRF-000012', 'MN-PRF-000013', 'MN-PRF-000014', 'MN-PRF-000015', 'MN-PRF-000016', 'MN-PRF-000017', 'MN-PRF-000018']
PASS T10a manifest count matches formal_proofs — manifest=11 actual=11
PASS T10b formal_proofs ids contiguous from 1 (deletion breaks this) — ids=['MN-FML-000001', 'MN-FML-000002', 'MN-FML-000003', 'MN-FML-000004', 'MN-FML-000005', 'MN-FML-000006', 'MN-FML-000007', 'MN-FML-000008', 'MN-FML-000009', 'MN-FML-000010', 'MN-FML-000011']
PASS T10a manifest count matches verification_runs — manifest=12 actual=12
PASS T10b verification_runs ids contiguous from 1 (deletion breaks this) — ids=['MN-VRF-000001', 'MN-VRF-000002', 'MN-VRF-000003', 'MN-VRF-000004', 'MN-VRF-000005', 'MN-VRF-000006', 'MN-VRF-000007', 'MN-VRF-000008', 'MN-VRF-000009', 'MN-VRF-000010', 'MN-VRF-000011', 'MN-VRF-000012']
PASS T10a manifest count matches sources — manifest=30 actual=30
PASS T10b sources ids contiguous from 1 (deletion breaks this) — ids=['MN-SRC-000001', 'MN-SRC-000002', 'MN-SRC-000003', 'MN-SRC-000004', 'MN-SRC-000005', 'MN-SRC-000006', 'MN-SRC-000007', 'MN-SRC-000008', 'MN-SRC-000009', 'MN-SRC-000010', 'MN-SRC-000011', 'MN-SRC-000012', 'MN-SRC-000013', 'MN-SRC-000014', 'MN-SRC-000015', 'MN-SRC-000016', 'MN-SRC-000017', 'MN-SRC-000018', 'MN-SRC-000019', 'MN-SRC-000020', 'MN-SRC-000021', 'MN-SRC-000022', 'MN-SRC-000023', 'MN-SRC-000024', 'MN-SRC-000025', 'MN-SRC-000026', 'MN-SRC-000027', 'MN-SRC-000028', 'MN-SRC-000029', 'MN-SRC-000030']
PASS T10a manifest count matches dependencies — manifest=19 actual=19
PASS T10b dependencies ids contiguous from 1 (deletion breaks this) — ids=['MN-DEP-000001', 'MN-DEP-000002', 'MN-DEP-000003', 'MN-DEP-000004', 'MN-DEP-000005', 'MN-DEP-000006', 'MN-DEP-000007', 'MN-DEP-000008', 'MN-DEP-000009', 'MN-DEP-000010', 'MN-DEP-000011', 'MN-DEP-000012', 'MN-DEP-000013', 'MN-DEP-000014', 'MN-DEP-000015', 'MN-DEP-000016', 'MN-DEP-000017', 'MN-DEP-000018', 'MN-DEP-000019']
PASS T10a manifest count matches contributors — manifest=8 actual=8
PASS T10b contributors ids contiguous from 1 (deletion breaks this) — ids=['MN-CON-000001', 'MN-CON-000002', 'MN-CON-000003', 'MN-CON-000004', 'MN-CON-000005', 'MN-CON-000006', 'MN-CON-000007', 'MN-CON-000008']
PASS T10a manifest count matches pathways — manifest=3 actual=3
PASS T10b pathways ids contiguous from 1 (deletion breaks this) — ids=['MN-PTH-000001', 'MN-PTH-000002', 'MN-PTH-000003']
PASS T10a manifest count matches concepts — manifest=5 actual=5
PASS T10a manifest count matches ai_agents — manifest=1 actual=1
PASS T10b ai_agents ids contiguous from 1 (deletion breaks this) — ids=['MN-AGT-000001']
PASS T10c revision_history of MN-THM-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000002 contiguous from 1 — versions=[1, 2, 3, 4, 5]
PASS T10c revision_history of MN-THM-000003 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000004 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000005 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000006 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000007 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000008 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000009 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000010 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000006 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-PRF-000007 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000008 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000009 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000010 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000011 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000012 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000013 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-PRF-000014 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000015 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000016 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000017 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000018 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000006 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000007 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000008 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000009 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000010 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000011 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000006 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000007 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-VRF-000008 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-VRF-000009 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000010 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000011 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000012 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000006 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000007 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000008 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6]
PASS T10c revision_history of MN-SRC-000009 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000010 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000011 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000012 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000013 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000014 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000015 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000016 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000017 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-SRC-000018 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000019 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000020 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000021 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000022 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000023 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000024 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000025 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000026 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000027 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000028 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000029 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000030 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000006 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000007 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000008 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000009 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000010 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000011 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000012 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000013 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000014 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000015 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000016 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000017 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000018 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000019 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000006 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000007 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000008 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PTH-000001 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-PTH-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PTH-000003 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6]
PASS T10c revision_history of c-prime contiguous from 1 — versions=[1]
PASS T10c revision_history of c-div contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of c-contra contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of c-induct contiguous from 1 — versions=[1]
PASS T10c revision_history of c-right contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-AGT-000001 contiguous from 1 — versions=[1]
PASS T10d revision_chain recomputes (hash chain over current versions) — 117 entries, 117 records
PASS T10f chain anchor matches the model (tip + cumulative tip + length + model SHA + manifest counts) — anchor tip=5dda97330319 model tip=5dda97330319 anchor cumulative=0479abc468f0 current=0479abc468f0 anchor model sha=00541f6c16cf current=00541f6c16cf
PASS T10e dated tombstone for the intentional NQE 8.7 removal — 1 tombstone(s)
PASS T10g anchor pins tombstones + environment hashes, tombstone count and per-tombstone hashes — anchor tombstones=3f7472b17ed6 current=3f7472b17ed6 anchor env=21bbd55b9fb4 current=21bbd55b9fb4 anchor count=1 actual=1 anchor tombstone_hashes=['64ef62fe'] current=['64ef62fe']
PASS T11a publication_reference of MN-THM-000001 resolves to MN-SRC keys with URLs — ['MN-SRC-000001']
PASS T11a publication_reference of MN-THM-000002 resolves to MN-SRC keys with URLs — ['MN-SRC-000004', 'MN-SRC-000005', 'MN-SRC-000015']
PASS T11a publication_reference of MN-THM-000003 resolves to MN-SRC keys with URLs — ['MN-SRC-000009', 'MN-SRC-000013', 'MN-SRC-000014']
PASS T11a publication_reference of MN-THM-000004 resolves to MN-SRC keys with URLs — ['MN-SRC-000002', 'MN-SRC-000003']
PASS T11a publication_reference of MN-THM-000005 resolves to MN-SRC keys with URLs — ['MN-SRC-000016', 'MN-SRC-000017', 'MN-SRC-000018']
PASS T11a publication_reference of MN-THM-000006 resolves to MN-SRC keys with URLs — ['MN-SRC-000017', 'MN-SRC-000019']
PASS T11a publication_reference of MN-THM-000007 resolves to MN-SRC keys with URLs — ['MN-SRC-000021', 'MN-SRC-000022', 'MN-SRC-000023']
PASS T11a publication_reference of MN-THM-000008 resolves to MN-SRC keys with URLs — ['MN-SRC-000024', 'MN-SRC-000025', 'MN-SRC-000026']
PASS T11a publication_reference of MN-THM-000009 resolves to MN-SRC keys with URLs — ['MN-SRC-000027', 'MN-SRC-000028']
PASS T11a publication_reference of MN-THM-000010 resolves to MN-SRC keys with URLs — ['MN-SRC-000029', 'MN-SRC-000030']
PASS T11b MN-PRF-000003 peer-reviewed 'present' backed by a qualifying source — ref=MN-SRC-000007 source_type=peer_reviewed_journal
PASS T12a latest.json exists and parses
PASS T12b latest.json result is PASS/FAIL/ERROR — result=PASS
PASS T12c latest.json run_file exists in runs/ — run_file=run-20261206T033733310315Z.json
PASS T12d latest.json run_finished_utc is a valid ISO timestamp — run_finished_utc=2026-12-06T03:37:33.310136+00:00
PASS T12e latest.json verify_file_sha256 == model pin == on-disk file hash — latest=bbbe2121a956 model=bbbe2121a956 disk=bbbe2121a956
PASS T12e latest.json test_file_sha256 == model pin == on-disk file hash — latest=6aba60dad635 model=6aba60dad635 disk=6aba60dad635
PASS T12f latest.json is byte-identical to runs/<run_file> on disk — run file sha=c83c34f963fd latest sha=c83c34f963fd
PASS T12g latest.json OBSERVED lean_toolchain / mathlib_rev match the model pins — observed toolchain=leanprover/lean4:v4.36.0 mathlib=fc4f59e577fe pinned toolchain=4.36.0 model toolchain=4.36.0 model mathlib=fc4f59e577fe
PASS T13a theorem statements non-empty and distinct — 10 statements, 10 distinct
PASS T13b MN-THM-000001 author resolves to a contributor or 'unknown' — author=['MN-CON-000001']
PASS T13c MN-THM-000001 date present — date=c. 300 BCE
PASS T13d MN-THM-000001 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000002 author resolves to a contributor or 'unknown' — author=unknown
PASS T13c MN-THM-000002 date present — date=Earliest surviving reference in Aristotle, Prior Analytics I.23 (c. 350 BCE — standard scholarly estimate, not stated in the text)
PASS T13d MN-THM-000002 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000003 author resolves to a contributor or 'unknown' — author=unknown
PASS T13c MN-THM-000003 date present — date=Unknown for the original result
PASS T13d MN-THM-000003 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000004 author resolves to a contributor or 'unknown' — author=['MN-CON-000001']
PASS T13c MN-THM-000004 date present — date=c. 300 BCE for Euclid's proof, Elements Book I, Proposition 47 (forward) and Proposition 48 (converse)
PASS T13d MN-THM-000004 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000005 author resolves to a contributor or 'unknown' — author=['MN-CON-000001', 'MN-CON-000005']
PASS T13c MN-THM-000005 date present — date=c. 300 BCE (Euclid); 1801 (Gauss, explicit full statement and proof)
PASS T13d MN-THM-000005 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000006 author resolves to a contributor or 'unknown' — author=['MN-CON-000001']
PASS T13c MN-THM-000006 date present — date=c. 300 BCE
PASS T13d MN-THM-000006 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000007 author resolves to a contributor or 'unknown' — author=['MN-CON-000006', 'MN-CON-000007']
PASS T13c MN-THM-000007 date present — date=1624 / 1779
PASS T13d MN-THM-000007 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000008 author resolves to a contributor or 'unknown' — author=['MN-CON-000008', 'MN-CON-000003']
PASS T13c MN-THM-000008 date present — date=1640 / 1736
PASS T13d MN-THM-000008 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000009 author resolves to a contributor or 'unknown' — author=['MN-CON-000001']
PASS T13c MN-THM-000009 date present — date=c. 300 BCE
PASS T13d MN-THM-000009 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000010 author resolves to a contributor or 'unknown' — author=['MN-CON-000001']
PASS T13c MN-THM-000010 date present — date=c. 300 BCE
PASS T13d MN-THM-000010 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13e dependency MN-DEP-000001 endpoints resolve — theorem:MN-THM-000001 -> concept:c-prime
PASS T13e dependency MN-DEP-000002 endpoints resolve — theorem:MN-THM-000001 -> concept:c-div
PASS T13e dependency MN-DEP-000003 endpoints resolve — theorem:MN-THM-000002 -> concept:c-div
PASS T13e dependency MN-DEP-000004 endpoints resolve — theorem:MN-THM-000002 -> concept:c-contra
PASS T13e dependency MN-DEP-000005 endpoints resolve — theorem:MN-THM-000001 -> concept:c-contra
PASS T13e dependency MN-DEP-000006 endpoints resolve — theorem:MN-THM-000003 -> concept:c-induct
PASS T13e dependency MN-DEP-000007 endpoints resolve — theorem:MN-THM-000004 -> concept:c-right
PASS T13e dependency MN-DEP-000008 endpoints resolve — theorem:MN-THM-000002 -> theorem:MN-THM-000004
PASS T13e dependency MN-DEP-000009 endpoints resolve — theorem:MN-THM-000005 -> concept:c-prime
PASS T13e dependency MN-DEP-000010 endpoints resolve — theorem:MN-THM-000005 -> concept:c-div
PASS T13e dependency MN-DEP-000011 endpoints resolve — theorem:MN-THM-000002 -> theorem:MN-THM-000005
PASS T13e dependency MN-DEP-000012 endpoints resolve — theorem:MN-THM-000005 -> theorem:MN-THM-000006
PASS T13e dependency MN-DEP-000013 endpoints resolve — theorem:MN-THM-000006 -> theorem:MN-THM-000007
PASS T13e dependency MN-DEP-000014 endpoints resolve — theorem:MN-THM-000007 -> concept:c-div
PASS T13e dependency MN-DEP-000015 endpoints resolve — theorem:MN-THM-000008 -> theorem:MN-THM-000006
PASS T13e dependency MN-DEP-000016 endpoints resolve — theorem:MN-THM-000008 -> concept:c-prime
PASS T13e dependency MN-DEP-000017 endpoints resolve — theorem:MN-THM-000008 -> concept:c-div
PASS T13e dependency MN-DEP-000018 endpoints resolve — theorem:MN-THM-000009 -> concept:c-right
PASS T13e dependency MN-DEP-000019 endpoints resolve — theorem:MN-THM-000010 -> concept:c-induct
PASS T13f theorem→theorem MN-DEP relationships are valid spec §3.2.6 values — 5 theorem→theorem edges, relationships valid
PASS T13g every MN-DEP relationship is a valid spec §3.2.6 value — 19 dependencies, relationships valid
PASS T13f no duplicate theorem→theorem (from_id, to_id) edges — 5 edges, all distinct
PASS T13f theorem→theorem dependency graph is acyclic (no A -> B -> A, no self-loop A -> A) — 5 edges, acyclic
PASS T13f MN-THM-000001 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000001 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000002 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000004', 'MN-THM-000005'] edges=['MN-THM-000004', 'MN-THM-000005']
PASS T13f MN-THM-000002 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000003 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000003 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000004 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000004 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000002'] edges=['MN-THM-000002']
PASS T13f MN-THM-000005 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000006'] edges=['MN-THM-000006']
PASS T13f MN-THM-000005 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000002'] edges=['MN-THM-000002']
PASS T13f MN-THM-000006 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000007'] edges=['MN-THM-000007']
PASS T13f MN-THM-000006 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000005', 'MN-THM-000008'] edges=['MN-THM-000005', 'MN-THM-000008']
PASS T13f MN-THM-000007 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000007 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000006'] edges=['MN-THM-000006']
PASS T13f MN-THM-000008 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000006'] edges=['MN-THM-000006']
PASS T13f MN-THM-000008 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000009 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000009 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000010 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000010 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T14 formal_proofs mathlib_declaration == VerifyClassics.lean #print axioms declarations — lean=['EuclideanGeometry.angle_add_angle_add_angle_eq_pi', 'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two', 'Finset.sum_range_id', 'Int.gcd_eq_gcd_ab', 'Nat.Prime.dvd_mul', 'Nat.infinite_setOfPred_prime', 'Nat.primeFactorsList_unique', 'ZMod.pow_card_sub_one_eq_one', 'geom_sum_eq', 'irrational_sqrt_two', 'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero'] model=['EuclideanGeometry.angle_add_angle_add_angle_eq_pi', 'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two', 'Finset.sum_range_id', 'Int.gcd_eq_gcd_ab', 'Nat.Prime.dvd_mul', 'Nat.infinite_setOfPred_prime', 'Nat.primeFactorsList_unique', 'ZMod.pow_card_sub_one_eq_one', 'geom_sum_eq', 'irrational_sqrt_two', 'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero']

RESULT: ALL TESTS PASS
[PASS] model suite (T1-T14)
[PASS] pipeline unit suite
MATHNET generated-HTML code/data test suite — MN-BL-02 (Cycle 4)
  html=/home/hatch/workspace/commercial/mathnet/model/generated-prototype-v17.html model=/home/hatch/workspace/commercial/mathnet/model/mathnet-model-v1.json
PASS R0 PROOFS/CONCEPTS/EDGES parse as JSON — proofs=list concepts=list edges=list
PASS R1 theorem count matches the model, MN- IDs match the model — 10 proofs, mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010'], model=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010']
PASS R2 0 forbidden strings (NQE / Theorem 8.7 / Jensen, case-insensitive) — counts={'NQE': 0, 'Theorem 8.7': 0, 'Jensen': 0}
PASS R3 edges count matches model, all endpoints resolve — 19 edges in page, 19 in model, unresolved=[]
PASS R3b theorem->theorem edge sqrt2 -> pythagoras present — model theorem->theorem edges=5
PASS R4 evidence 5 rows per proof, labels + values match model — 10 proofs x 5 rows, values match model
PASS R5 back-nav + scroll-restoration code present (code-presence only, not a rendering check) — 11 needles present
PASS R6 lean code-block wrapping CSS present (.term pre) (code-presence only) — rule=found
PASS R6b evidence-cell wrapping CSS present (td.note) (code-presence only) — rule=found
PASS R7 footer model counts match the model — footer=('10', '18', '19', '5', '11', '12') expected=(10, 18, 19, 5, 11, 12); 'Data model:' paragraphs=1 (must be 1)
PASS R8 LEVELS visit arrays + POS (parsed) contain all theorem legacy ids — POS ids=['angle-sum', 'bezout', 'euclid-lemma', 'fermat', 'fta', 'geom-sum', 'primes', 'pythagoras', 'sqrt2', 'sum'] visit ids=['angle-sum', 'bezout', 'euclid-lemma', 'fermat', 'fta', 'geom-sum', 'primes', 'pythagoras', 'sqrt2', 'sum'] legacy=['angle-sum', 'bezout', 'euclid-lemma', 'fermat', 'fta', 'geom-sum', 'primes', 'pythagoras', 'sqrt2', 'sum']
PASS R8b no duplicate MN- IDs or proof ids — mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010']
PASS R9 footer latest Lean re-run matches latest.json exactly (result + run file + run_finished_utc + sha prefix; banner iff FAIL/ERROR with result + timestamp + wording; FAIL banner only when no proof still claims verified and no formalised proof's dim3 is still present; footer note iff not PASS) — footer shows PASS — run-20261206T033733310315Z.json (2026-12-06T03:37:33.310136+00:00, sha bbbe2121a956…); banner absent with result wording; footer note absent as required for PASS
PASS R10 checkTag matches the model (lean iff formal Lean verification present, else none) — 10 proofs, checkTag derived from dim3
PASS R11 emitted JavaScript parses (node --check on <script> + JSON parse of data blocks) — node --check OK (1 script block(s))
PASS R12 hero + Lean Centre copy derived from the model (counts, VerifyClassics examples, axiom audit, run date) — 10 theorems, 10 formalised, 11 formal proofs
PASS R13 graph geometry at default zoom (labels in viewBox, no label overlap, no label on node, edge labels clear of nodes, each other and other lines) — 30 label boxes, 19 edge labels
PASS R14 graph interactivity present (hover preview data + div, edge source + relationship, drag/highlight handlers) — 10 PROOFS with proofCount, 19 EDGES with source + relationship
PASS R15 field-filter parity (every theorem field is a filter <option>, model == page, both selects agree) — 10 fields all in options ['Number theory', 'Geometry', 'Algebra & series']
PASS R16 narrow portrait layout (all nodes + labels in the narrow viewBox, no overlaps, edge labels clear, stage aspect-ratio matches, rendered sizes at 390px) — 15 narrow positions, viewBox 560x928

RESULT: ALL CHECKS PASS
[PASS] generated-HTML suite (R0-R16)
latest.json: PASS — run-20261206T033733310315Z.json (2026-12-06T03:37:33.310136+00:00)
MATHNET generated-HTML code/data test suite — MN-BL-02 (Cycle 4)
  html=/home/hatch/workspace/commercial/mathnet/model/generated-prototype-v17.html model=/home/hatch/workspace/commercial/mathnet/model/mathnet-model-v1.json
PASS R0 PROOFS/CONCEPTS/EDGES parse as JSON — proofs=list concepts=list edges=list
PASS R1 theorem count matches the model, MN- IDs match the model — 10 proofs, mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010'], model=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010']
PASS R2 0 forbidden strings (NQE / Theorem 8.7 / Jensen, case-insensitive) — counts={'NQE': 0, 'Theorem 8.7': 0, 'Jensen': 0}
PASS R3 edges count matches model, all endpoints resolve — 19 edges in page, 19 in model, unresolved=[]
PASS R3b theorem->theorem edge sqrt2 -> pythagoras present — model theorem->theorem edges=5
PASS R4 evidence 5 rows per proof, labels + values match model — 10 proofs x 5 rows, values match model
PASS R5 back-nav + scroll-restoration code present (code-presence only, not a rendering check) — 11 needles present
PASS R6 lean code-block wrapping CSS present (.term pre) (code-presence only) — rule=found
PASS R6b evidence-cell wrapping CSS present (td.note) (code-presence only) — rule=found
PASS R7 footer model counts match the model — footer=('10', '18', '19', '5', '11', '12') expected=(10, 18, 19, 5, 11, 12); 'Data model:' paragraphs=1 (must be 1)
PASS R8 LEVELS visit arrays + POS (parsed) contain all theorem legacy ids — POS ids=['angle-sum', 'bezout', 'euclid-lemma', 'fermat', 'fta', 'geom-sum', 'primes', 'pythagoras', 'sqrt2', 'sum'] visit ids=['angle-sum', 'bezout', 'euclid-lemma', 'fermat', 'fta', 'geom-sum', 'primes', 'pythagoras', 'sqrt2', 'sum'] legacy=['angle-sum', 'bezout', 'euclid-lemma', 'fermat', 'fta', 'geom-sum', 'primes', 'pythagoras', 'sqrt2', 'sum']
PASS R8b no duplicate MN- IDs or proof ids — mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010']
PASS R9 footer latest Lean re-run matches latest.json exactly (result + run file + run_finished_utc + sha prefix; banner iff FAIL/ERROR with result + timestamp + wording; FAIL banner only when no proof still claims verified and no formalised proof's dim3 is still present; footer note iff not PASS) — footer shows PASS — run-20261206T033733310315Z.json (2026-12-06T03:37:33.310136+00:00, sha bbbe2121a956…); banner absent with result wording; footer note absent as required for PASS
PASS R10 checkTag matches the model (lean iff formal Lean verification present, else none) — 10 proofs, checkTag derived from dim3
PASS R11 emitted JavaScript parses (node --check on <script> + JSON parse of data blocks) — node --check OK (1 script block(s))
PASS R12 hero + Lean Centre copy derived from the model (counts, VerifyClassics examples, axiom audit, run date) — 10 theorems, 10 formalised, 11 formal proofs
PASS R13 graph geometry at default zoom (labels in viewBox, no label overlap, no label on node, edge labels clear of nodes, each other and other lines) — 30 label boxes, 19 edge labels
PASS R14 graph interactivity present (hover preview data + div, edge source + relationship, drag/highlight handlers) — 10 PROOFS with proofCount, 19 EDGES with source + relationship
PASS R15 field-filter parity (every theorem field is a filter <option>, model == page, both selects agree) — 10 fields all in options ['Number theory', 'Geometry', 'Algebra & series']
PASS R16 narrow portrait layout (all nodes + labels in the narrow viewBox, no overlaps, edge labels clear, stage aspect-ratio matches, rendered sizes at 390px) — 15 narrow positions, viewBox 560x928

RESULT: ALL CHECKS PASS
RESULT: FRESH — generated-prototype-v17.html matches the model and latest.json.
[PASS] committed HTML freshness
THEOREMS
--------
MN-THM-000001  Infinitude of Primes  [PROVED]  level 2  number theory
    author: ['MN-CON-000001']  |  date: c. 300 BCE
    proofs: MN-PRF-000001 (main), MN-PRF-000002 (independent_route), MN-PRF-000003 (independent_route), MN-PRF-000004 (variant)
MN-THM-000002  Irrationality of √2  [PROVED]  level 3  number theory
    author: Unknown — traditionally attributed to the Pythagoreans. Shown as unknown rather than guessing. Aristotle (Prior Analytics I.23, c. 350 BCE) is the earliest surviving textual witness citing an already-known odd/even reductio, NOT its discoverer/author; c. 350 BCE is a standard scholarly date estimate, not stated in the text.  |  date: Earliest surviving reference in Aristotle, Prior Analytics I.23 (c. 350 BCE — standard scholarly estimate, not stated in the text)
    proofs: MN-PRF-000005 (main), MN-PRF-000006 (independent_route)
MN-THM-000003  Sum of the First n Numbers, by Induction  [PROVED]  level 3  algebra
    author: Unknown (result known since antiquity; the induction proof is the standard modern form). The famous classroom anecdote about the young Gauss is a story, not a traceable proof record, so it is not used as evidence here.  |  date: Unknown for the original result
    proofs: MN-PRF-000007 (main), MN-PRF-000008 (independent_route), MN-PRF-000009 (independent_route)
MN-THM-000004  Pythagorean Theorem  [PROVED]  level 1  geometry
    author: Euclid (proof as recorded in Elements I.47/I.48, c. 300 BCE); the result was known in several ancient cultures — the relation was known to Old Babylonians ca. 1900–1600 BCE (Plimpton 322). I.47 is "often called the Pythagorean theorem, called so by Proclus and others centuries after Pythagoras"; per Proclus the specific proof in the Elements is Euclid's own. Pythagorean attribution is traditional/via Proclus, not Pythagoras's own proof. No single inventor is named because none can be traced.  |  date: c. 300 BCE for Euclid's proof, Elements Book I, Proposition 47 (forward) and Proposition 48 (converse)
    proofs: MN-PRF-000010 (main), MN-PRF-000011 (independent_route), MN-PRF-000012 (independent_route)
MN-THM-000005  Fundamental Theorem of Arithmetic  [PROVED]  level 3  number theory
    author: Euclid proved the pieces (Euclid's lemma, Elements VII.30; uniqueness for least multiples, IX.14, c. 300 BCE); Carl Friedrich Gauss gave the first explicit full statement and proof of uniqueness, Disquisitiones Arithmeticae §16 (1801). Credited to both, in that order — Euclid for the foundations, Gauss for the theorem as stated.  |  date: c. 300 BCE (Euclid); 1801 (Gauss, explicit full statement and proof)
    proofs: MN-PRF-000013 (main)
MN-THM-000006  Euclid's Lemma  [PROVED]  level 3  number theory
    author: Euclid, Elements Book VII, Proposition 30 (c. 300 BCE) — the earliest surviving statement and proof; the lemma is named after Euclid and is the key step in the uniqueness proof of the fundamental theorem of arithmetic.  |  date: c. 300 BCE
    proofs: MN-PRF-000014 (main)
MN-THM-000007  Bézout's Identity  [PROVED]  level 3  number theory
    author: Claude Gaspard Bachet de Méziriac first noticed it for integers (Problèmes plaisants et délectables, 1624); Étienne Bézout generalised it to polynomials (Théorie générale des équations algébriques, 1779) — hence the name. The identity is the key step in the Bézout proof of Euclid's lemma (MN-THM-000006).  |  date: 1624 / 1779
    proofs: MN-PRF-000015 (main)
MN-THM-000008  Fermat's Little Theorem  [PROVED]  level 3  number theory
    author: Pierre de Fermat stated it in a letter to Frénicle de Bessy, 18 Oct 1640, without proof; Leonhard Euler gave the first published proof in 1736 (Theorematum Quorundam ad Numeros Primos Spectantium Demonstratio, Commentarii Academiae Scientiarum Imperialis Petropolitanae 8, pp. 141–146). Leibniz had virtually the same proof in an unpublished manuscript from before 1683.  |  date: 1640 / 1736
    proofs: MN-PRF-000016 (main)
MN-THM-000009  Sum of Angles of a Triangle  [PROVED]  level 1  geometry
    author: Euclid's Elements I.32 (c. 300 BCE) is the earliest surviving written proof. Proclus, in his Commentary on Euclid's Elements Book I, attributes the theorem to the Pythagoreans — the same attribution nuance as I.47 (Pythagoras): the discovery may be older than the written proof, but Euclid's text is the first proof we still have.  |  date: c. 300 BCE
    proofs: MN-PRF-000017 (main)
MN-THM-000010  Sum of a Geometric Series  [PROVED]  level 3  algebra
    author: Euclid's Elements IX.35 (c. 300 BCE) is the earliest surviving general finite proof of the geometric sum — stated for numbers in continued proportion and proved by Euclid's own route. The multiply-and-subtract (telescoping) proof used in modern textbooks is the same result in algebraic dress.  |  date: c. 300 BCE
    proofs: MN-PRF-000018 (main)

DEPENDENCY EDGES (with sources)
--------------------------------
MN-DEP-000001  [theorem→concept]  MN-THM-000001 (Infinitude of Primes) --depends_on--> c-prime (c-prime)
    confidence: traced  |  source: MN-SRC-000001 — Euclid, Elements, Book IX, Proposition 20
MN-DEP-000002  [theorem→concept]  MN-THM-000001 (Infinitude of Primes) --uses_definition--> c-div (c-div)
    confidence: traced  |  source: MN-SRC-000001 — Euclid, Elements, Book IX, Proposition 20
MN-DEP-000003  [theorem→concept]  MN-THM-000002 (Irrationality of √2) --uses_definition--> c-div (c-div)
    confidence: traced  |  source: MN-SRC-000004 — Aristotle, Prior Analytics, Book I, chapter 23 (41a26-27)
MN-DEP-000004  [theorem→concept]  MN-THM-000002 (Irrationality of √2) --proves_using--> c-contra (c-contra)
    confidence: traced  |  source: MN-SRC-000004 — Aristotle, Prior Analytics, Book I, chapter 23 (41a26-27)
MN-DEP-000005  [theorem→concept]  MN-THM-000001 (Infinitude of Primes) --proves_using--> c-contra (c-contra)
    confidence: inferred_from_source  |  source: MN-SRC-000010 — ProofWiki — Euclid, The Elements, Book IX
MN-DEP-000006  [theorem→concept]  MN-THM-000003 (Sum of the First n Numbers, by Induction) --proves_using--> c-induct (c-induct)
    confidence: traced  |  source: MN-SRC-000009 — The Sum of the First n Positive Integers (University of Texas at Austin course text)
MN-DEP-000007  [theorem→concept]  MN-THM-000004 (Pythagorean Theorem) --depends_on--> c-right (c-right)
    confidence: traced  |  source: MN-SRC-000002 — Euclid, Elements, Book I, Proposition 47
MN-DEP-000008  [THEOREM→THEOREM]  MN-THM-000002 (Irrationality of √2) --depends_on--> MN-THM-000004 (Pythagorean Theorem)
    confidence: traced  |  source: MN-SRC-000012 — Corry — footnote on Aristotle on incommensurability (Heath's I.47 justification)
MN-DEP-000009  [theorem→concept]  MN-THM-000005 (Fundamental Theorem of Arithmetic) --depends_on--> c-prime (c-prime)
    confidence: traced  |  source: MN-SRC-000016 — Gauss, Disquisitiones Arithmeticae, §16
MN-DEP-000010  [theorem→concept]  MN-THM-000005 (Fundamental Theorem of Arithmetic) --uses_definition--> c-div (c-div)
    confidence: traced  |  source: MN-SRC-000016 — Gauss, Disquisitiones Arithmeticae, §16
MN-DEP-000011  [THEOREM→THEOREM]  MN-THM-000002 (Irrationality of √2) --depends_on--> MN-THM-000005 (Fundamental Theorem of Arithmetic)
    confidence: traced  |  source: MN-SRC-000005 — Euclid, Elements, Book X, Appendix 27 (formerly Proposition 117) — later interpolation
MN-DEP-000012  [THEOREM→THEOREM]  MN-THM-000005 (Fundamental Theorem of Arithmetic) --depends_on--> MN-THM-000006 (Euclid's Lemma)
    confidence: traced  |  source: MN-SRC-000017 — Euclid, Elements, Book VII, Proposition 30 (Euclid's lemma)
MN-DEP-000013  [THEOREM→THEOREM]  MN-THM-000006 (Euclid's Lemma) --proves_using--> MN-THM-000007 (Bézout's Identity)
    confidence: traced  |  source: MN-SRC-000021 — ProofWiki — Bézout's Identity
MN-DEP-000014  [theorem→concept]  MN-THM-000007 (Bézout's Identity) --uses_definition--> c-div (c-div)
    confidence: traced  |  source: MN-SRC-000022 — University of Southampton MATH1001 Introduction to Number Theory — Theorem 3.16 Bézout's Identity
MN-DEP-000015  [THEOREM→THEOREM]  MN-THM-000008 (Fermat's Little Theorem) --proves_using--> MN-THM-000006 (Euclid's Lemma)
    confidence: traced  |  source: MN-SRC-000026 — Keith Conrad (University of Connecticut) — Fermat's Little Theorem
MN-DEP-000016  [theorem→concept]  MN-THM-000008 (Fermat's Little Theorem) --depends_on--> c-prime (c-prime)
    confidence: traced  |  source: MN-SRC-000025 — Wikipedia — Fermat's little theorem
MN-DEP-000017  [theorem→concept]  MN-THM-000008 (Fermat's Little Theorem) --uses_definition--> c-div (c-div)
    confidence: traced  |  source: MN-SRC-000026 — Keith Conrad (University of Connecticut) — Fermat's Little Theorem
MN-DEP-000018  [theorem→concept]  MN-THM-000009 (Sum of Angles of a Triangle) --uses_definition--> c-right (c-right)
    confidence: traced  |  source: MN-SRC-000027 — Euclid, Elements, Book I, Proposition 32
MN-DEP-000019  [theorem→concept]  MN-THM-000010 (Sum of a Geometric Series) --proves_using--> c-induct (c-induct)
    confidence: traced  |  source: MN-SRC-000030 — Strang & Herman, Calculus Volume 2 (OpenStax), §5.2 Infinite Series

Totals: 10 theorems, 19 edges, 5 theorem→theorem edge(s)
QUERY OK: complete correct list for all 10 theorems and all 19 edges.
[PASS] model query
chain (Cycle 8 (10 collections)): OK — 117 entries verify
anchor: OK — tip=5dda97330319 model tip=5dda97330319 cumulative=0479abc468f0 model cumulative=0479abc468f0 tombstones=3f7472b17ed6 env=21bbd55b9fb4 tombstone_count=1
[PASS] chain verify-only
base=HEAD~1 model_changed=True anchor_changed=True chain_length=103->117
RESULT: ANCHOR HISTORY OK — anchor pins the HEAD model, continuity holds, no count decreased
[PASS] anchor history
PRE-FLIGHT OK: all 7 checks passed.
test_write_record_does_not_touch_the_model (__main__.TestAtomicWriteAndNoMint.test_write_record_does_not_touch_the_model) ... ok
test_write_record_is_atomic_and_valid (__main__.TestAtomicWriteAndNoMint.test_write_record_is_atomic_and_valid) ... ok
test_boundary_derived_without_hardcoded_version (__main__.TestBoundaryAndPaths.test_boundary_derived_without_hardcoded_version) ... ok
test_boundary_from_model_verbatim (__main__.TestBoundaryAndPaths.test_boundary_from_model_verbatim) ... ok
test_unique_run_paths_do_not_collide (__main__.TestBoundaryAndPaths.test_unique_run_paths_do_not_collide) ... ok
test_axiom_reasons_cover_every_test_decl (__main__.TestClassifyResult.test_axiom_reasons_cover_every_test_decl) ... ok
test_genuine_failure_is_fail (__main__.TestClassifyResult.test_genuine_failure_is_fail) ... ok
test_genuine_failure_outranks_infra_error (__main__.TestClassifyResult.test_genuine_failure_outranks_infra_error) ... ok
test_infra_only_is_error_not_fail (__main__.TestClassifyResult.test_infra_only_is_error_not_fail) ... ok
test_no_failures_is_pass (__main__.TestClassifyResult.test_no_failures_is_pass) ... ok
test_pipeline_error_only_is_error (__main__.TestClassifyResult.test_pipeline_error_only_is_error) ... ok
test_sha_mismatch_is_never_downgraded_to_error (__main__.TestClassifyResult.test_sha_mismatch_is_never_downgraded_to_error) ... ok
test_sorry_is_never_downgraded_to_error (__main__.TestClassifyResult.test_sorry_is_never_downgraded_to_error) ... ok
test_137_and_143_are_infra (__main__.TestClassifySubprocessExit.test_137_and_143_are_infra) ... ok
test_exit_0_is_pass (__main__.TestClassifySubprocessExit.test_exit_0_is_pass) ... ok
test_exit_1_is_genuine (__main__.TestClassifySubprocessExit.test_exit_1_is_genuine) ... ok
test_negative_return_code_is_infra (__main__.TestClassifySubprocessExit.test_negative_return_code_is_infra) ... ok
test_none_exit_is_infra (__main__.TestClassifySubprocessExit.test_none_exit_is_infra) ... ok
test_timeout_is_infra (__main__.TestClassifySubprocessExit.test_timeout_is_infra) ... ok
test_counts_trailing_errors_on_same_sha (__main__.TestConsecutiveErrors.test_counts_trailing_errors_on_same_sha) ... ok
test_different_sha_breaks_the_streak (__main__.TestConsecutiveErrors.test_different_sha_breaks_the_streak) ... ok
test_mixed_streak_timeouts_reset_on_non_timeout_error (__main__.TestConsecutiveErrors.test_mixed_streak_timeouts_reset_on_non_timeout_error) ... ok
test_non_timeout_errors_count_toward_error_streak (__main__.TestConsecutiveErrors.test_non_timeout_errors_count_toward_error_streak) ... ok
test_pass_breaks_the_streak (__main__.TestConsecutiveErrors.test_pass_breaks_the_streak) ... ok
test_error_never_requires_mint (__main__.TestMintDecision.test_error_never_requires_mint) ... ok
test_fail_on_verified_proof_requires_mint (__main__.TestMintDecision.test_fail_on_verified_proof_requires_mint) ... ok
test_fail_with_nothing_verified_requires_no_mint (__main__.TestMintDecision.test_fail_with_nothing_verified_requires_no_mint) ... ok
test_pass_never_requires_mint (__main__.TestMintDecision.test_pass_never_requires_mint) ... ok
test_custom_axiom_rejected (__main__.TestParseAxioms.test_custom_axiom_rejected) ... ok
test_duplicate_across_forms_rejected (__main__.TestParseAxioms.test_duplicate_across_forms_rejected) ... ok
test_duplicate_declaration_rejected (__main__.TestParseAxioms.test_duplicate_declaration_rejected) ... ok
test_empty_stdout_rejected (__main__.TestParseAxioms.test_empty_stdout_rejected) ... ok
test_extra_declaration_rejected (__main__.TestParseAxioms.test_extra_declaration_rejected) ... ok
test_missing_declaration_rejected (__main__.TestParseAxioms.test_missing_declaration_rejected) ... ok
test_of_reduce_bool_and_trust_compiler_rejected (__main__.TestParseAxioms.test_of_reduce_bool_and_trust_compiler_rejected) ... ok
test_reordered_axiom_lists (__main__.TestParseAxioms.test_reordered_axiom_lists) ... ok
test_sorry_ax_rejected (__main__.TestParseAxioms.test_sorry_ax_rejected) ... ok
test_stderr_error_rejected (__main__.TestParseAxioms.test_stderr_error_rejected) ... ok
test_stderr_sorry_rejected (__main__.TestParseAxioms.test_stderr_sorry_rejected) ... ok
test_test_lean_expected_axioms (__main__.TestParseAxioms.test_test_lean_expected_axioms) ... ok
test_wrapped_output (__main__.TestParseAxioms.test_wrapped_output) ... ok
test_zero_axiom_form (__main__.TestParseAxioms.test_zero_axiom_form) ... ok
test_classical_axiom_regression_into_rfl_decl_fails (__main__.TestPerDeclMaxAxiomGate.test_classical_axiom_regression_into_rfl_decl_fails) ... ok
test_current_map_passes_max_gate (__main__.TestPerDeclMaxAxiomGate.test_current_map_passes_max_gate) ... ok
test_empty_axiom_map_fails_max_gate (__main__.TestPerDeclMaxAxiomGate.test_empty_axiom_map_fails_max_gate) ... ok
test_empty_max_map_with_axioms_fails (__main__.TestPerDeclMaxAxiomGate.test_empty_max_map_with_axioms_fails) ... ok
test_exact_match_is_not_a_gate (__main__.TestPerDeclMaxAxiomGate.test_exact_match_is_not_a_gate) ... ok
test_forbidden_axiom_fails_max_gate (__main__.TestPerDeclMaxAxiomGate.test_forbidden_axiom_fails_max_gate) ... ok
test_future_propext_free_map_passes (__main__.TestPerDeclMaxAxiomGate.test_future_propext_free_map_passes) ... ok
test_global_subset_gate_is_gone (__main__.TestPerDeclMaxAxiomGate.test_global_subset_gate_is_gone) ... ok
test_known_declarations_all_have_explicit_bounds (__main__.TestPerDeclMaxAxiomGate.test_known_declarations_all_have_explicit_bounds) ... ok
test_no_silent_default_max_in_step_4 (__main__.TestPerDeclMaxAxiomGate.test_no_silent_default_max_in_step_4) ... ok
test_propext_regression_into_sum_first_three_fails (__main__.TestPerDeclMaxAxiomGate.test_propext_regression_into_sum_first_three_fails) ... ok
test_quot_sound_regression_into_add_comm_fails (__main__.TestPerDeclMaxAxiomGate.test_quot_sound_regression_into_add_comm_fails) ... ok
test_unknown_declaration_has_no_silent_default_max (__main__.TestPerDeclMaxAxiomGate.test_unknown_declaration_has_no_silent_default_max) ... ok
test_false_exit_1_is_genuine (__main__.TestRealSubprocessClassification.test_false_exit_1_is_genuine) ... ok
test_nonexistent_binary_raises_file_not_found (__main__.TestRealSubprocessClassification.test_nonexistent_binary_raises_file_not_found) ... ok
test_sigkill_gives_negative_return_code (__main__.TestRealSubprocessClassification.test_sigkill_gives_negative_return_code) ... ok
test_sleep_with_short_timeout_raises (__main__.TestRealSubprocessClassification.test_sleep_with_short_timeout_raises) ... ok
test_true_exit_0_is_pass (__main__.TestRealSubprocessClassification.test_true_exit_0_is_pass) ... ok
test_clean_stderr_is_none (__main__.TestStderrSorryScan.test_clean_stderr_is_none) ... ok
test_run_captured_keeps_timeout_stderr (__main__.TestStderrSorryScan.test_run_captured_keeps_timeout_stderr) ... ok
test_run_captured_pass_returns_proc_no_exc (__main__.TestStderrSorryScan.test_run_captured_pass_returns_proc_no_exc) ... ok
test_sorry_ax_in_stderr_found (__main__.TestStderrSorryScan.test_sorry_ax_in_stderr_found) ... ok
test_sorry_in_stderr_found (__main__.TestStderrSorryScan.test_sorry_in_stderr_found) ... ok
test_block_comment_markers_inside_string_preserved (__main__.TestStripComments.test_block_comment_markers_inside_string_preserved) ... ok
test_block_comment_with_sorry_removed (__main__.TestStripComments.test_block_comment_with_sorry_removed) ... ok
test_dashes_inside_string_preserved (__main__.TestStripComments.test_dashes_inside_string_preserved) ... ok
test_line_comment_with_sorry_removed (__main__.TestStripComments.test_line_comment_with_sorry_removed) ... ok
test_line_numbers_preserved (__main__.TestStripComments.test_line_numbers_preserved) ... ok
test_nested_block_comments (__main__.TestStripComments.test_nested_block_comments) ... ok

----------------------------------------------------------------------
Ran 71 tests in 2.025s

OK

$ python3 model/test_prototype.py (rc=0; R13/R14/R15/R16 + RESULT lines)
PASS R13 graph geometry at default zoom (labels in viewBox, no label overlap, no label on node, edge labels clear of nodes, each other and other lines) — 30 label boxes, 19 edge labels
PASS R14 graph interactivity present (hover preview data + div, edge source + relationship, drag/highlight handlers) — 10 PROOFS with proofCount, 19 EDGES with source + relationship
PASS R15 field-filter parity (every theorem field is a filter <option>, model == page, both selects agree) — 10 fields all in options ['Number theory', 'Geometry', 'Algebra & series']
PASS R16 narrow portrait layout (all nodes + labels in the narrow viewBox, no overlaps, edge labels clear, stage aspect-ratio matches, rendered sizes at 390px) — 15 narrow positions, viewBox 560x928
RESULT: ALL CHECKS PASS

$ python3 cycle18b-work/analyze_narrow_labels.py (rc=0)
narrow viewBox 560x928; 15 positions; 19 edges
[R16] node violations: 0; edge-label violations: 0; (i) overlaps: 0; (ii) crossings: 0; (iii) node-label crossings (record only): 102
[PIL] node violations: 0; edge-label violations: 0; (i) overlaps: 0; (ii) crossings: 0; (iii) node-label crossings (record only): 102
through-core lines (record only):
  c-contra->sqrt2 passes 5.3 from primes centre (core r=19)
  c-induct->sum passes 16.7 from angle-sum centre (core r=19)
  c-prime->fta passes 14.7 from sqrt2 centre (core r=19)
  fermat->euclid-lemma passes 0.0 from bezout centre (core r=19)
  c-prime->fermat passes 16.2 from euclid-lemma centre (core r=19)
  c-prime->fermat passes 8.1 from bezout centre (core r=19)
  c-div->fermat passes 17.8 from bezout centre (core r=19)
  c-right->angle-sum passes 4.2 from pythagoras centre (core r=19)
  c-induct->geom-sum passes 13.5 from sum centre (core r=19)
  total: 9
RESULT: CLEAN

$ narrow edge-label search (recorded output, cycle18b-work/search-output.txt)
precomputing static scores: 25935 candidates x 19 edges
phase1 start: hard=164 soft=60.00
phase1 iter 0: hard=0 soft=109.94
phase1 iter 1: hard=0 soft=108.41
phase1 iter 2: hard=0 soft=107.92
phase1 iter 3: hard=0 soft=107.92
phase2.0 start: hard=0 soft=107.92
phase2.0 iter 0: hard=0 soft=104.56
phase2.0 iter 1: hard=0 soft=104.56
final: hard=0 soft=104.56
NARROW_EDGE_POS = {
    ('c-prime', 'primes'): (0.02, 0, -25),  # MN-DEP-000001 'depends on'
    ('c-div', 'primes'): (0.5, 0, -10),  # MN-DEP-000002 'uses'
    ('c-div', 'sqrt2'): (0.555, -3, -10),  # MN-DEP-000003 'uses'
    ('c-contra', 'sqrt2'): (0.98, -80, 21),  # MN-DEP-000004 'proved by'
    ('c-contra', 'primes'): (0.77, -100, 51),  # MN-DEP-000005 'modern uses'
    ('c-induct', 'sum'): (0.02, 0, -31),  # MN-DEP-000006 'proved by'
    ('c-right', 'pythagoras'): (0.03, -5, -26),  # MN-DEP-000007 'depends on'
    ('sqrt2', 'pythagoras'): (0.64, 0, -10),  # MN-DEP-000008 'depends on'
    ('c-prime', 'fta'): (0.2, -60, -20),  # MN-DEP-000009 'depends on'
    ('c-div', 'fta'): (0.95, 16, -10),  # MN-DEP-000010 'uses'
    ('sqrt2', 'fta'): (0.85, -80, -10),  # MN-DEP-000011 'depends on'
    ('fta', 'euclid-lemma'): (0.945, -68, 34),  # MN-DEP-000012 'depends on'
    ('euclid-lemma', 'bezout'): (0.885, -55, 41),  # MN-DEP-000013 'proved by'
    ('c-div', 'bezout'): (0.13, 27, -12),  # MN-DEP-000014 'uses'
    ('fermat', 'euclid-lemma'): (0.1, -51, -9),  # MN-DEP-000015 'proved by'
    ('c-prime', 'fermat'): (0.235, -45, -7),  # MN-DEP-000016 'depends on'
    ('c-div', 'fermat'): (0.445, 16, -11),  # MN-DEP-000017 'uses'
    ('c-right', 'angle-sum'): (0.9, -3, -4),  # MN-DEP-000018 'uses'
    ('c-induct', 'geom-sum'): (0.965, 0, -10),  # MN-DEP-000019 'proved by'
}

through-core lines (record only):
  MN-DEP-000004 c-contra->sqrt2 passes 5.3 from primes centre (core r=19)
  MN-DEP-000006 c-induct->sum passes 16.7 from angle-sum centre (core r=19)
  MN-DEP-000009 c-prime->fta passes 14.7 from sqrt2 centre (core r=19)
  MN-DEP-000015 fermat->euclid-lemma passes 0.0 from bezout centre (core r=19)
  MN-DEP-000016 c-prime->fermat passes 16.2 from euclid-lemma centre (core r=19)
  MN-DEP-000016 c-prime->fermat passes 8.1 from bezout centre (core r=19)
  MN-DEP-000017 c-div->fermat passes 17.8 from bezout centre (core r=19)
  MN-DEP-000018 c-right->angle-sum passes 4.2 from pythagoras centre (core r=19)
  MN-DEP-000019 c-induct->geom-sum passes 13.5 from sum centre (core r=19)
  total: 9

$ python3 model/narrow_layout.py (rc=0)
viewBox: 0 0 560 928
concept rows: [['c-prime', 'c-div', 'c-induct'], ['c-contra', 'c-right']]
theorem rows: {0: ['primes', 'sqrt2', 'fta', 'euclid-lemma', 'bezout', 'fermat'], 1: ['pythagoras', 'angle-sum', 'sum', 'geom-sum']}
  angle-sum: {'x': 385, 'y': 423}
  bezout: {'x': 175, 'y': 710}
  c-contra: {'x': 185, 'y': 150}
  c-div: {'x': 295, 'y': 60}
  c-induct: {'x': 455, 'y': 60}
  c-prime: {'x': 121, 'y': 60}
  c-right: {'x': 395, 'y': 150}
  euclid-lemma: {'x': 175, 'y': 595}
  fermat: {'x': 175, 'y': 825}
  fta: {'x': 175, 'y': 480}
  geom-sum: {'x': 385, 'y': 653}
  primes: {'x': 175, 'y': 250}
  pythagoras: {'x': 385, 'y': 308}
  sqrt2: {'x': 175, 'y': 365}
  sum: {'x': 385, 'y': 538}
node geometry violations: 0
rendered at 390px (stage 348px): scale 0.6214, titles 11.19px, subs 10.25px, edge labels 10.25px, stage height 577px

$ preservation checks on the rebuilt v17 (rc=0)
sum field: 'Algebra & series'
geom-sum field: 'Algebra & series'
Algebra & series occurrences: 2 | bare Algebra field occurrences: 0
Ten records hero: True
desktop viewBox default 900x520: True
narrow viewBox 560x928: True
aspect-ratio 560/928: True
k=1.95 crop gone: True
desktop POS unchanged: {'primes': {'x': 290, 'y': 170}, 'sqrt2': {'x': 545, 'y': 170}, 'sum': {'x': 775, 'y': 300}, 'pythagoras': {'x': 290, 'y': 430}, 'fta': {'x': 545, 'y': 430}, 'euclid-lemma': {'x': 775, 'y': 430}, 'bezout': {'x': 545, 'y': 300}, 'fermat': {'x': 290, 'y': 300}, 'angle-sum': {'x': 105, 'y': 210}, 'geom-sum': {'x': 740, 'y': 185}}

========================================================================
PART 7 — Break scripts (full) + outputs
========================================================================
----- BEGIN FILE cycle18-break-scripts/break_parity.py (sha256 dc25c23040dea8b43522c8c66e5fd0de9e19e702c31963015c91d8fda826cc4e) -----
#!/usr/bin/env python3
"""MATHNET Cycle 18 break test — R15 field-filter parity (STEP 2).

Proves the new R15 check catches the exact defect Gemini's Cycle 18
verdict found (a theorem field with no matching filter <option>),
in three mutations, each on scratch copies (the real tree is never
touched):
  1. page field mutated to a non-option value ("Algebra") ->
     R15 FAILs naming the theorem and the field;
  2. model field mutated (page left correct) -> R15 FAILs on the
     model != page arm;
  3. a filter <option> removed from the page -> R15 FAILs.
Control: the real build PASSes R15. Exit 0 only if every mutation
is caught and the control passes.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
HTML = (ROOT / "model" / "generated-prototype-v17.html").read_text()
MODEL = json.loads((ROOT / "model" / "mathnet-model-v1.json").read_text())
SCRATCH = HERE / "scratch-parity"
SCRATCH.mkdir(exist_ok=True)


def run_suite(html_text, model_obj=None):
    hp = SCRATCH / "v17.html"
    hp.write_text(html_text)
    if model_obj is None:
        mp = ROOT / "model" / "mathnet-model-v1.json"
    else:
        mp = SCRATCH / "model.json"
        mp.write_text(json.dumps(model_obj, indent=1,
                                 ensure_ascii=False) + "\n")
    proc = subprocess.run(
        [sys.executable, str(ROOT / "model" / "test_prototype.py"),
         str(hp), str(mp)], capture_output=True, text=True)
    r15 = [ln for ln in proc.stdout.splitlines()
           if ln.startswith(("PASS R15", "FAIL R15"))]
    return proc.returncode, r15[0] if r15 else "(no R15 line)"


ok = True

# Control: real build passes.
rc, line = run_suite(HTML)
print(f"control: rc={rc} {line[:120]}")
if not line.startswith("PASS R15"):
    ok = False
    print("  CONTROL FAILED — the real build must pass R15")

# Mutation 1: geom-sum page field -> non-option value (the shipped
# defect). Anchored on geom-sum's mnId: sum carries the same field
# string and appears earlier in PROOFS.
m1, n = re.subn(r'("mnId": "MN-THM-000010"[^}]*?"field": )"Algebra & series"',
                r'\g<1>"Algebra"', HTML, count=1)
assert n == 1, "mutation 1 anchor not found"
rc, line = run_suite(m1)
print(f"mutation 1 (page field 'Algebra'): rc={rc} {line[:200]}")
if not (line.startswith("FAIL R15") and "geom-sum" in line
        and "'Algebra'" in line):
    ok = False
    print("  NOT CAUGHT as required (must FAIL naming geom-sum/'Algebra')")

# Mutation 2: model field mutated, page correct.
m2 = json.loads(json.dumps(MODEL))
for t in m2["theorems"]:
    if t["id"] == "MN-THM-000010":
        t["field"] = "Algebra"
rc, line = run_suite(HTML, m2)
print(f"mutation 2 (model field 'Algebra'): rc={rc} {line[:200]}")
if not (line.startswith("FAIL R15") and "geom-sum" in line):
    ok = False
    print("  NOT CAUGHT as required (must FAIL naming geom-sum)")

# Mutation 3: remove the Algebra & series option from BOTH selects.
m3 = HTML.replace('<option value="Algebra &amp; series">Algebra &amp; series</option>\n', "")
assert m3 != HTML, "mutation 3 anchor not found"
rc, line = run_suite(m3)
print(f"mutation 3 (option removed): rc={rc} {line[:200]}")
if not line.startswith("FAIL R15"):
    ok = False
    print("  NOT CAUGHT as required (must FAIL)")

print("RESULT:", "ALL CAUGHT" if ok else "BREAK TEST FAILED")
sys.exit(0 if ok else 1)
----- END FILE cycle18-break-scripts/break_parity.py -----
----- BEGIN FILE cycle18-break-scripts/break_r13_labels.py (sha256 11bc014c82681a3ff5a0442b2e1addb89eff7f3bb2194169261f9089b3f31571) -----
#!/usr/bin/env python3
"""MATHNET Cycle 18 break test — R13 edge-label extension (STEP 4).

Proves the Cycle 18 R13 additions (edge-label vs edge-label
overlap; edge-label crossed by another line) catch the v16 live
defects, by reverting EDGE_POS entries in scratch copies of the
built page (the real tree is never touched):
  1. c-div->fta label back to (0.35, 0, -10) -> the "uses/uses"
     overlap with c-div->bezout returns -> R13 FAILs naming it;
  2. c-contra->primes label back to (0.65, 0, -14) -> the
     "modern telling uses" line crossings return -> R13 FAILs.
Control: the real build PASSes R13. Exit 0 only if both mutations
are caught and the control passes.
"""
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
HTML = (ROOT / "model" / "generated-prototype-v17.html").read_text()
SCRATCH = HERE / "scratch-r13"
SCRATCH.mkdir(exist_ok=True)


def run_suite(html_text):
    hp = SCRATCH / "v17.html"
    hp.write_text(html_text)
    proc = subprocess.run(
        [sys.executable, str(ROOT / "model" / "test_prototype.py"),
         str(hp)], capture_output=True, text=True)
    r13 = [ln for ln in proc.stdout.splitlines()
           if ln.startswith(("PASS R13", "FAIL R13"))]
    return r13[0] if r13 else "(no R13 line)"


def set_edge(html, frm, to, frac, ox, oy):
    """Rewrite one emitted EDGES entry's frac/ox/oy in scratch HTML."""
    pat = re.compile(r'(\["' + re.escape(frm) + r'","' + re.escape(to)
                     + r'","[^"]*",)[0-9.]+,-?[0-9.]+,-?[0-9.]+')
    out, n = pat.subn(rf"\g<1>{frac},{ox},{oy}", html, count=1)
    assert n == 1, f"edge {frm}->{to} not found exactly once"
    return out


ok = True
line = run_suite(HTML)
print(f"control: {line[:110]}")
if not line.startswith("PASS R13"):
    ok = False
    print("  CONTROL FAILED — the real build must pass R13")

m1 = set_edge(HTML, "c-div", "fta", 0.35, 0, -10)
line = run_suite(m1)
print(f"mutation 1 (c-div->fta reverted): {line[:260]}")
if not (line.startswith("FAIL R13") and "edge labels overlap" in line):
    ok = False
    print("  NOT CAUGHT as required (must FAIL: edge labels overlap)")

m2 = set_edge(HTML, "c-contra", "primes", 0.65, 0, -14)
line = run_suite(m2)
print(f"mutation 2 (c-contra->primes reverted): {line[:260]}")
if not (line.startswith("FAIL R13") and "crossed by line" in line):
    ok = False
    print("  NOT CAUGHT as required (must FAIL: crossed by line)")

print("RESULT:", "ALL CAUGHT" if ok else "BREAK TEST FAILED")
sys.exit(0 if ok else 1)
----- END FILE cycle18-break-scripts/break_r13_labels.py -----
----- BEGIN FILE cycle18-break-scripts/break_field_fix.py (sha256 ce7d8e37b4ae9c733ef8e2704dd606bc25cec41665c804facfc3377c864e5a67) -----
#!/usr/bin/env python3
"""MATHNET Cycle 18 break test — the field fix needed the
rebuild-from-base (STEP 1).

Proves, on scratch copies only (the real tree is never touched):
  1. editing the field in place in the CURRENT model breaks the
     chain (regenerate_chain.py --verify-only FAILs — the record
     hash no longer matches the chain);
  2. regenerating that naive edit WITHOUT --previous-model is
     REFUSED (the tool will not regenerate over an unverified
     chain);
  3. the real Cycle 18 model (rebuilt from the Cycle 16 base +
     Cycle 17 edits + field fix, regenerated once) verifies clean
     and its anchor prev_* pins the Cycle 16 base — the state the
     CI anchor-history gate requires.
Exit 0 only if all three hold.
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SCRATCH = HERE / "scratch-chain"
if SCRATCH.exists():
    shutil.rmtree(SCRATCH)
(SCRATCH / "model").mkdir(parents=True)
for name in ("mathnet-model-v1.json", "chain-anchor.json",
             "regenerate_chain.py"):
    shutil.copy(ROOT / "model" / name, SCRATCH / "model" / name)

ok = True

# 1+2: naive in-place edit on the scratch copy.
mp = SCRATCH / "model" / "mathnet-model-v1.json"
m = json.loads(mp.read_text())
for t in m["theorems"]:
    if t["id"] == "MN-THM-000010":
        t["field"] = "Algebra"  # naive revert, no re-chain
mp.write_text(json.dumps(m, indent=1, ensure_ascii=False) + "\n")

proc = subprocess.run([sys.executable, str(SCRATCH / "model" /
                       "regenerate_chain.py"), "--verify-only"],
                      capture_output=True, text=True)
print(f"naive edit --verify-only: rc={proc.returncode} "
      f"{proc.stdout.strip().splitlines()[0] if proc.stdout.strip() else ''}")
if proc.returncode == 0:
    ok = False
    print("  NOT CAUGHT: naive in-place edit verified clean")

proc = subprocess.run([sys.executable, str(SCRATCH / "model" /
                       "regenerate_chain.py"), "--reason",
                       "naive edit test"], capture_output=True, text=True)
print(f"naive regenerate (no --previous-model): rc={proc.returncode} "
      f"{proc.stderr.strip()[:110]}")
if proc.returncode == 0 or "REFUSING" not in proc.stderr:
    ok = False
    print("  NOT CAUGHT: regeneration over unverified chain not refused")

# 3: the real model verifies and pins the Cycle 16 base.
proc = subprocess.run([sys.executable, str(ROOT / "model" /
                       "regenerate_chain.py"), "--verify-only"],
                      capture_output=True, text=True)
anchor = json.loads((ROOT / "model" / "chain-anchor.json").read_text())
base = json.loads((ROOT / "cycle17-work" /
                   "base-anchor-cycle16.json").read_text())
pins_base = (anchor["prev_chain_cumulative_sha256"]
             == base["chain_cumulative_sha256"]
             and anchor["prev_chain_length"] == base["chain_length"])
print(f"real model --verify-only: rc={proc.returncode}; "
      f"anchor prev pins Cycle 16 base: {pins_base} "
      f"(prev_cumulative {anchor['prev_chain_cumulative_sha256'][:12]}, "
      f"chain {anchor['prev_chain_length']} -> {anchor['chain_length']})")
if proc.returncode != 0 or not pins_base:
    ok = False
    print("  REAL STATE WRONG: must verify and pin the Cycle 16 base")

print("RESULT:", "ALL CAUGHT" if ok else "BREAK TEST FAILED")
sys.exit(0 if ok else 1)
----- END FILE cycle18-break-scripts/break_field_fix.py -----
----- BEGIN FILE cycle18-break-scripts/test_preview_placement.js (sha256 f8ad95bd5432b74dee54ab6b43121fcb501e5adde9aa86ffedd9f8ccab519c24) -----
/* MATHNET Cycle 18 break test — hover-preview placement (STEP 3).
   Extracts previewPlacement() from the emitted page and runs it
   against the geometries that clipped in the v16 live check, plus
   the OLD inline formula on the same inputs (the old formula must
   FAIL the narrow-stage cases — that is the defect being fixed).
   Honest limit: this tests the placement maths, not a real browser
   layout; the live check is the parent's post-upload step. */
'use strict';
const fs = require('fs');
const path = require('path');

const html = fs.readFileSync(
  path.join(__dirname, '..', 'model', 'generated-prototype-v17.html'),
  'utf8');
const m = html.match(/function previewPlacement\(r, st, cw, ch\)\{[\s\S]*?\n\}/);
if (!m) { console.log('FAIL: previewPlacement not found in page'); process.exit(1); }
const previewPlacement = eval('(' + m[0].replace('function previewPlacement', 'function') + ')');

/* The pre-Cycle-18 inline placement, verbatim from the old
   showNodePreview (flip without clamp, fixed 280x130 assumed). */
function oldPlacement(r, st) {
  var left = r.left - st.left + 24, top = r.top - st.top - 8;
  if (left + 280 > st.width) left = r.left - st.left - 280 - 24;
  if (top + 130 > st.height) top = st.height - 130;
  if (top < 0) top = 0;
  return { left: left, top: top, cw: 280, ch: 130 };
}

function inside(pl, st) {
  return pl.left >= 0 && pl.top >= 0 &&
         pl.left + pl.cw <= st.width && pl.top + pl.ch <= st.height;
}

let fails = 0;
function check(name, cond, detail) {
  console.log((cond ? 'PASS ' : 'FAIL ') + name + (detail ? ' — ' + detail : ''));
  if (!cond) fails++;
}

/* Case A: the v16 live defect — narrow stage (348x520 at 390px),
   Bezout-like centre node (rect left offset 213, width 45). */
const stN = { left: 0, top: 0, width: 348, height: 520 };
const rBez = { left: 213, top: 150, width: 45, height: 40 };
const oldA = oldPlacement(rBez, stN);
check('old formula clips on narrow stage (defect reproduced)',
      !inside(oldA, stN), `old left=${oldA.left} (card runs off left edge)`);
const newA = previewPlacement(rBez, stN, 280, 130);
check('new placement inside narrow stage (Bezout case)',
      inside({ ...newA, cw: 280, ch: 130 }, stN),
      `left=${newA.left} top=${newA.top}`);

/* Case B: left-edge node on narrow stage. */
const rLeft = { left: 12, top: 200, width: 40, height: 40 };
const newB = previewPlacement(rLeft, stN, 280, 130);
check('new placement inside (left-edge node)',
      inside({ ...newB, cw: 280, ch: 130 }, stN), `left=${newB.left}`);

/* Case C: right-edge node — must flip left and stay inside. */
const rRight = { left: 300, top: 200, width: 40, height: 40 };
const newC = previewPlacement(rRight, stN, 280, 130);
check('new placement inside (right-edge node, flipped)',
      inside({ ...newC, cw: 280, ch: 130 }, stN) && newC.left < 300,
      `left=${newC.left}`);

/* Case D: bottom node — card clamped up inside the stage. */
const rBot = { left: 150, top: 490, width: 45, height: 40 };
const newD = previewPlacement(rBot, stN, 280, 130);
check('new placement inside (bottom node)',
      inside({ ...newD, cw: 280, ch: 130 }, stN), `top=${newD.top}`);

/* Case E: card shrunk to stage width-16 (the showNodePreview width
   clamp) — placement must still fit. */
const newE = previewPlacement(rBez, stN, 332, 150);
check('new placement inside (full-width card)',
      inside({ ...newE, cw: 332, ch: 150 }, stN), `left=${newE.left}`);

/* Case F: desktop stage — card sits right of the node, no flip. */
const stD = { left: 0, top: 0, width: 1050, height: 520 };
const rMid = { left: 500, top: 200, width: 60, height: 45 };
const newF = previewPlacement(rMid, stD, 280, 130);
check('desktop: card right of node, inside',
      newF.left === 500 + 60 + 14 && inside({ ...newF, cw: 280, ch: 130 }, stD),
      `left=${newF.left}`);

/* Case G: sweep — every node x on the narrow stage stays inside. */
let sweepOk = true, worst = '';
for (let x = 0; x <= 308; x += 7) {
  for (let y = 0; y <= 480; y += 40) {
    const pl = previewPlacement({ left: x, top: y, width: 40, height: 40 }, stN, 280, 130);
    if (!inside({ ...pl, cw: 280, ch: 130 }, stN)) {
      sweepOk = false; worst = `x=${x} y=${y} -> left=${pl.left} top=${pl.top}`;
    }
  }
}
check('sweep: all node positions inside narrow stage', sweepOk, worst);

console.log(fails ? `RESULT: ${fails} FAILING` : 'RESULT: ALL PASS');
process.exit(fails ? 1 : 0);
----- END FILE cycle18-break-scripts/test_preview_placement.js -----
----- BEGIN FILE cycle18-break-scripts/test_mobile_graph.js (sha256 a3a397f44776ded7e179b7cc84c10949418f2a44a60a1870fbc03db94439d55b) -----
/* MATHNET Cycle 18 break test — mobile graph maths (STEP 5 /
   MN-BL-17). Extracts pinchView(), svgPointFromRect() and
   defaultView() from the emitted page and tests:
     - pinch anchor invariance (the content point under the pinch
       midpoint stays under the moving midpoint),
     - pinch zoom clamps at kMin/kMax,
     - svgPointFromRect letterbox maths at 390px stage size,
     - defaultView: desktop {0,0,1} exact; narrow k=1.95 centred
       (graph centre maps to itself) and 15px titles render >=11px
       at a 390px viewport (15 x 348/900 x 1.95).
   Honest limit: pure-function tests only — no DOM, no real touch
   events, no browser layout. The live touch check is the parent's
   post-upload step; MN-BL-17 stays "implemented, live re-verify
   pending" until then. */
'use strict';
const fs = require('fs');
const path = require('path');

const html = fs.readFileSync(
  path.join(__dirname, '..', 'model', 'generated-prototype-v17.html'),
  'utf8');

function extract(name) {
  const m = html.match(new RegExp('function ' + name + '\\([\\s\\S]*?\\n\\}'));
  if (!m) { console.log('FAIL: ' + name + ' not found in page'); process.exit(1); }
  return m[0];
}
const pinchView = eval('(' + extract('pinchView').replace('function pinchView', 'function') + ')');
const svgPointFromRect = eval('(' + extract('svgPointFromRect').replace('function svgPointFromRect', 'function') + ')');

/* defaultView/narrowGraph need window.matchMedia — stub it. */
let narrow = false;
global.window = { matchMedia: () => ({ matches: narrow }) };
const narrowGraph = eval('(' + extract('narrowGraph').replace('function narrowGraph', 'function') + ')');
global.narrowGraph = narrowGraph;
const defaultView = eval('(' + extract('defaultView').replace('function defaultView', 'function') + ')');

let fails = 0;
function check(name, cond, detail) {
  console.log((cond ? 'PASS ' : 'FAIL ') + name + (detail ? ' — ' + detail : ''));
  if (!cond) fails++;
}
function near(a, b, eps) { return Math.abs(a - b) <= (eps || 1e-9); }

/* --- pinchView: anchor invariance --- */
(function () {
  const v0 = { x: -100, y: -50 }, k0 = 1.5;
  const u0 = { x: 450, y: 260 };           // midpoint at pinch start (viewBox coords)
  const u = { x: 470, y: 250 };            // midpoint moved
  const nv = pinchView(v0, k0, u0, u, 2.0, 0.5, 3.0);
  // content point under u0 at start:
  const ax = (u0.x - v0.x) / k0, ay = (u0.y - v0.y) / k0;
  // same content point under u after:
  const bx = (u.x - nv.x) / nv.k, by = (u.y - nv.y) / nv.k;
  check('pinch: k doubles at ratio 2', near(nv.k, 3.0), 'k=' + nv.k);
  check('pinch: anchor content point stays under midpoint',
        near(ax, bx) && near(ay, by), `(${ax.toFixed(2)},${ay.toFixed(2)}) vs (${bx.toFixed(2)},${by.toFixed(2)})`);
  const clamped = pinchView(v0, k0, u0, u, 10, 0.5, 3.0);
  check('pinch: clamps at kMax', near(clamped.k, 3.0), 'k=' + clamped.k);
  const clampedLo = pinchView(v0, k0, u0, u, 0.01, 0.5, 3.0);
  check('pinch: clamps at kMin', near(clampedLo.k, 0.5), 'k=' + clampedLo.k);
  const still = pinchView(v0, k0, u0, u0, 1.0, 0.5, 3.0);
  check('pinch: ratio 1 + same midpoint = no move',
        near(still.x, v0.x) && near(still.y, v0.y) && near(still.k, k0),
        JSON.stringify(still));
})();

/* --- svgPointFromRect: 390px stage (348x520, letterboxed) --- */
(function () {
  const rect = { left: 21, top: 300, width: 348, height: 520 };
  const s = Math.min(348 / 900, 520 / 520);       // 0.3867
  const oy = (520 - 520 * s) / 2;                  // vertical letterbox offset
  const centre = svgPointFromRect(rect, 21 + 174, 300 + 260);
  check('svgPoint: stage centre -> viewBox centre (450,260)',
        near(centre.x, 450, 0.5) && near(centre.y, 260, 0.5),
        `(${centre.x.toFixed(1)},${centre.y.toFixed(1)})`);
  const tl = svgPointFromRect(rect, 21, 300 + oy);
  check('svgPoint: rendered graph top-left -> (0,0)',
        near(tl.x, 0, 0.5) && near(tl.y, 0, 0.5),
        `(${tl.x.toFixed(1)},${tl.y.toFixed(1)})`);
  const br = svgPointFromRect(rect, 21 + 348, 300 + oy + 520 * s);
  check('svgPoint: rendered graph bottom-right -> (900,520)',
        near(br.x, 900, 0.5) && near(br.y, 520, 0.5),
        `(${br.x.toFixed(1)},${br.y.toFixed(1)})`);
  /* desktop stage 1050x520: scale 1 (height-limited), x letterbox */
  const rectD = { left: 0, top: 0, width: 1050, height: 520 };
  const cD = svgPointFromRect(rectD, 525, 260);
  check('svgPoint: desktop centre -> (450,260)',
        near(cD.x, 450, 0.5) && near(cD.y, 260, 0.5),
        `(${cD.x.toFixed(1)},${cD.y.toFixed(1)})`);
})();

/* --- defaultView --- */
(function () {
  narrow = false;
  const d = defaultView();
  check('defaultView desktop = {0,0,1} (unchanged)',
        d.x === 0 && d.y === 0 && d.k === 1, JSON.stringify(d));
  narrow = true;
  const n = defaultView();
  check('defaultView narrow: k=1.95', near(n.k, 1.95), 'k=' + n.k);
  check('defaultView narrow: graph centre maps to itself',
        near(450 * n.k + n.x, 450) && near(260 * n.k + n.y, 260),
        `x=${n.x} y=${n.y}`);
  const rendered = 15 * (348 / 900) * n.k;
  check('narrow titles render >=11px at 390px',
        rendered >= 11, rendered.toFixed(2) + 'px (15px font, stage 348px)');
  const subRendered = 12 * (348 / 900) * n.k;
  check('narrow subs render >=9px at 390px', subRendered >= 9,
        subRendered.toFixed(2) + 'px');
})();

console.log(fails ? `RESULT: ${fails} FAILING` : 'RESULT: ALL PASS');
process.exit(fails ? 1 : 0);
----- END FILE cycle18-break-scripts/test_mobile_graph.js -----
----- BEGIN FILE cycle18b-break-scripts/break_r16_narrow.py (sha256 64a039f86530c3937600f1471d0dddc2fb90200c4a14900626fd756bb7311241) -----
#!/usr/bin/env python3
"""MATHNET Cycle 18b break test — R16 narrow-layout guard.

Proves R16 (test_prototype.py) catches narrow-layout corruptions
while the desktop R13 check stays green on the same mutated page
(the narrow guard is what fails, not a collateral desktop break):

  1. fta narrow x 175 -> 40 (its 317-unit label leaves the
     viewBox) -> R16 FAIL "narrow label out of viewBox".
  2. bezout narrow y -> euclid-lemma's y (labels collide) ->
     R16 FAIL "narrow label overlap" / "narrow label on node".
  3. NARROW_EDGE_POS sqrt2->fta -> [0.5, 0, 0] (label lands on
     sqrt2's label zone) -> R16 FAIL "narrow edge label".
  4. stage aspect-ratio tampered 560/<h> -> 560/520 (letterbox
     returns) -> R16 FAIL "aspect-ratio".
  5. narrow title font 18px -> 12px (renders 7.46px at 390px) ->
     R16 FAIL "rendered sizes".
Control: the unmutated page passes R13 AND R16.

Mutations run on copies in scratch-r16/; the shipped page is
never touched. Exit 0 only if every mutation is caught by R16
with R13 still passing.
"""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SRC = ROOT / "model" / "generated-prototype-v17.html"
SCRATCH = HERE / "scratch-r16"
html = SRC.read_text()


def run_suite(path):
    proc = subprocess.run(
        [sys.executable, str(ROOT / "model" / "test_prototype.py"),
         str(path)],
        capture_output=True, text=True, cwd=ROOT / "model")
    return proc.returncode, proc.stdout + proc.stderr


def r16_failed(out):
    return "FAIL R16" in out


def r13_passed(out):
    return "PASS R13" in out


def mutate_narrow_pos(fn):
    m = re.search(r"var NARROW_POS = (\{.*?\});", html)
    pos = json.loads(m.group(1))
    fn(pos)
    return html.replace(m.group(1),
                        json.dumps(pos, ensure_ascii=False))


def mutate_edge_pos(key, val):
    m = re.search(r"var NARROW_EDGE_POS = (\{.*?\});", html)
    ep = json.loads(m.group(1))
    ep[key] = val
    return html.replace(m.group(1),
                        json.dumps(ep, ensure_ascii=False))


cases = []


def case_fta_out(pos):
    pos["fta"]["x"] = 40


cases.append(("1 fta label out of viewBox",
              mutate_narrow_pos(case_fta_out), "narrow label out of viewBox"))


def case_bezout_collide(pos):
    pos["bezout"]["y"] = pos["euclid-lemma"]["y"]


cases.append(("2 bezout/euclid-lemma label collision",
              mutate_narrow_pos(case_bezout_collide), "narrow label"))


cases.append(("3 sqrt2->fta edge label on sqrt2 label zone",
              mutate_edge_pos("sqrt2->fta", [0.5, 0, 0]),
              "narrow edge label"))

vb_h = json.loads(re.search(r"var NARROW_VIEWBOX = (\{.*?\});",
                            html).group(1))["h"]
cases.append(("4 stage aspect-ratio tampered (letterbox returns)",
              html.replace(f"aspect-ratio:560/{vb_h}",
                           "aspect-ratio:560/520"),
              "aspect-ratio"))

cases.append(("5 narrow title font shrunk (renders <11px)",
              html.replace(".node text{font-size:18px}",
                           ".node text{font-size:12px}"),
              "rendered sizes"))

SCRATCH.mkdir(exist_ok=True)
ok = True

rc, out = run_suite(SRC)
control_ok = rc == 0 and r13_passed(out) and "PASS R16" in out
print(f"{'PASS' if control_ok else 'FAIL'} control: unmutated page "
      f"passes R13 + R16 (rc={rc})")
ok = ok and control_ok

for name, mutated, needle in cases:
    assert mutated != html, f"mutation {name} did not change the page"
    p = SCRATCH / (name.split()[0] + ".html")
    p.write_text(mutated)
    rc, out = run_suite(p)
    caught = r16_failed(out) and needle in out
    r13 = r13_passed(out)
    good = caught and r13
    print(f"{'PASS' if good else 'FAIL'} {name}: R16 "
          f"{'caught' if caught else 'MISSED'} (needle {needle!r} "
          f"{'found' if needle in out else 'absent'}), R13 "
          f"{'still PASS' if r13 else 'also failed'}")
    if not good:
        for ln in out.splitlines():
            if "R13" in ln or "R16" in ln:
                print("   " + ln[:220])
    ok = ok and good

shutil.rmtree(SCRATCH)
print("RESULT:", "ALL CAUGHT" if ok else "BREAK TEST FAILED")
sys.exit(0 if ok else 1)
----- END FILE cycle18b-break-scripts/break_r16_narrow.py -----
----- BEGIN FILE cycle18b-break-scripts/test_narrow_layout.js (sha256 d7b0b712e88f241f8a8f49a4f2a89143e4397731789f3b3373bb2d659246a49a) -----
/* MATHNET Cycle 18b break test — narrow portrait layout maths.
   Extracts layoutFor(), graphLayout(), nodePos(), defaultView()
   and svgPointFromRect() plus the NARROW_* data blocks from the
   emitted page and tests:
     - layoutFor: desktop {900x520, pos null, edgePos null};
       narrow {NARROW_VIEWBOX, NARROW_POS, NARROW_EDGE_POS},
     - defaultView: fit-all {0,0,1} on BOTH layouts (the Cycle 18
       k=1.95 crop is gone),
     - every NARROW_POS node (15) inside the narrow viewBox with
       its hit circle and label box (all-visible at load),
     - rendered label sizes at 390px from the shipped CSS fonts:
       titles >=11px, subs/edge >=10px (stage 348px),
     - stage aspect-ratio in the CSS equals the viewBox ratio,
     - nodePos returns narrow coords when narrow, desktop coords
       when not (incl. concept fallback),
     - svgPointFromRect with the narrow viewBox: stage centre ->
       viewBox centre, corners -> (0,0)/(w,h); desktop default
       (no vb argument) unchanged.
   Supersedes the defaultView-narrow assertions of
   cycle18-break-scripts/test_mobile_graph.js (k=1.95 centred —
   the cropped view this cycle replaces); that script's pinch and
   letterbox assertions still hold.
   Honest limit: pure-function + data tests only — no DOM, no
   real touch events, no browser layout. The live 390px re-check
   is the parent's post-upload step; MN-BL-17 stays "portrait
   re-layout implemented, live re-verify pending" until then. */
'use strict';
const fs = require('fs');
const path = require('path');

const html = fs.readFileSync(
  path.join(__dirname, '..', 'model', 'generated-prototype-v17.html'),
  'utf8');

function extract(name) {
  const start = html.indexOf('function ' + name + '(');
  if (start < 0) { console.log('FAIL: ' + name + ' not found in page'); process.exit(1); }
  let i = html.indexOf('{', start);
  let depth = 0;
  for (; i < html.length; i++) {
    if (html[i] === '{') depth++;
    else if (html[i] === '}') { depth--; if (depth === 0) break; }
  }
  return html.slice(start, i + 1);
}
function extractData(name) {
  const m = html.match(new RegExp('var ' + name + ' = (\\{[\\s\\S]*?\\});'));
  if (!m) { console.log('FAIL: ' + name + ' not found in page'); process.exit(1); }
  return JSON.parse(m[1]);
}

const NARROW_VIEWBOX = extractData('NARROW_VIEWBOX');
const NARROW_POS = extractData('NARROW_POS');
const NARROW_EDGE_POS = extractData('NARROW_EDGE_POS');
const NARROW_EDGE_LABEL = extractData('NARROW_EDGE_LABEL');
global.NARROW_VIEWBOX = NARROW_VIEWBOX;
global.NARROW_POS = NARROW_POS;
global.NARROW_EDGE_POS = NARROW_EDGE_POS;

/* Desktop data for nodePos fallback tests. */
const POS = extractData('POS');
const CONCEPTS = JSON.parse(html.match(/var CONCEPTS = (\[[\s\S]*?\]);/)[1]);
const PROOFS = JSON.parse(html.match(/var PROOFS = (\[[\s\S]*?\]);/)[1]);
const SHORT_LABEL = extractData('SHORT_LABEL');
global.POS = POS;
global.CONCEPTS = CONCEPTS;

let narrow = false;
global.window = { matchMedia: () => ({ matches: narrow }) };
global.narrowGraph = eval('(' + extract('narrowGraph').replace('function narrowGraph', 'function') + ')');
const layoutFor = eval('(' + extract('layoutFor').replace('function layoutFor', 'function') + ')');
global.layoutFor = layoutFor;
const graphLayout = eval('(' + extract('graphLayout').replace('function graphLayout', 'function') + ')');
global.graphLayout = graphLayout;
const nodePos = eval('(' + extract('nodePos').replace('function nodePos', 'function') + ')');
const defaultView = eval('(' + extract('defaultView').replace('function defaultView', 'function') + ')');
const svgPointFromRect = eval('(' + extract('svgPointFromRect').replace('function svgPointFromRect', 'function') + ')');

let fails = 0;
function check(name, cond, detail) {
  console.log((cond ? 'PASS ' : 'FAIL ') + name + (detail ? ' — ' + detail : ''));
  if (!cond) fails++;
}
function near(a, b, eps) { return Math.abs(a - b) <= (eps || 1e-9); }

/* --- layoutFor --- */
(function () {
  const d = layoutFor(false);
  check('layoutFor desktop = 900x520, pos/edgePos null',
        d.vbW === 900 && d.vbH === 520 && d.pos === null && d.edgePos === null,
        JSON.stringify(d));
  const n = layoutFor(true);
  check('layoutFor narrow = NARROW_VIEWBOX + NARROW_POS + NARROW_EDGE_POS',
        n.vbW === NARROW_VIEWBOX.w && n.vbH === NARROW_VIEWBOX.h &&
        n.pos === NARROW_POS && n.edgePos === NARROW_EDGE_POS,
        `${n.vbW}x${n.vbH}`);
  check('narrow viewBox is portrait', NARROW_VIEWBOX.h > NARROW_VIEWBOX.w,
        `${NARROW_VIEWBOX.w}x${NARROW_VIEWBOX.h}`);
})();

/* --- defaultView: fit-all both ways --- */
(function () {
  narrow = false;
  const d = defaultView();
  check('defaultView desktop = {0,0,1}', d.x === 0 && d.y === 0 && d.k === 1,
        JSON.stringify(d));
  narrow = true;
  const n = defaultView();
  check('defaultView narrow = {0,0,1} fit-all (no k=1.95 crop)',
        n.x === 0 && n.y === 0 && n.k === 1, JSON.stringify(n));
})();

/* --- all 15 nodes visible at load (fit-all viewBox) --- */
(function () {
  const W = NARROW_VIEWBOX.w, H = NARROW_VIEWBOX.h;
  const ids = Object.keys(NARROW_POS);
  check('NARROW_POS covers 15 nodes (10 theorems + 5 concepts)',
        ids.length === 15, ids.length + ' entries');
  let allIn = true, worst = '';
  for (const p of PROOFS) {
    const pt = NARROW_POS[p.id];
    if (!pt) { allIn = false; worst = p.id + ' missing'; continue; }
    const lab = SHORT_LABEL[p.id] || p.title.split(' — ')[0];
    const lw = lab.length * 10.1, sw = p.field.length * 10.1;
    const boxes = [
      [pt.x - lw / 2, pt.y + 38, pt.x + lw / 2, pt.y + 58],
      [pt.x - sw / 2, pt.y + 53, pt.x + sw / 2, pt.y + 73],
      [pt.x - 34, pt.y - 34, pt.x + 34, pt.y + 34]];
    for (const b of boxes) {
      if (b[0] < 0 || b[2] > W || b[1] < 0 || b[3] > H) {
        allIn = false; worst = `${p.id} box [${b.map(v => v.toFixed(0)).join(',')}]`;
      }
    }
  }
  for (const c of CONCEPTS) {
    const pt = NARROW_POS[c.id];
    if (!pt) { allIn = false; worst = c.id + ' missing'; continue; }
    const lw = c.label.length * 10.1, sw = c.sub.length * 10.1;
    const boxes = [
      [pt.x - lw / 2, pt.y + 20, pt.x + lw / 2, pt.y + 40],
      [pt.x - sw / 2, pt.y + 34, pt.x + sw / 2, pt.y + 54],
      [pt.x - 26, pt.y - 26, pt.x + 26, pt.y + 26]];
    for (const b of boxes) {
      if (b[0] < 0 || b[2] > W || b[1] < 0 || b[3] > H) {
        allIn = false; worst = `${c.id} box [${b.map(v => v.toFixed(0)).join(',')}]`;
      }
    }
  }
  check('all 15 nodes + labels + hit circles inside the narrow viewBox',
        allIn, worst || `viewBox ${W}x${H}`);
  /* the two Cycle 17 theorems the old view cropped */
  for (const id of ['angle-sum', 'geom-sum']) {
    const pt = NARROW_POS[id];
    check(`${id} visible at load (was cropped by k=1.95)`,
          !!pt && pt.x >= 0 && pt.x <= W && pt.y >= 0 && pt.y <= H,
          pt ? `(${pt.x},${pt.y})` : 'missing');
  }
})();

/* --- rendered sizes + aspect-ratio from the shipped CSS --- */
(function () {
  const css = html.match(/@media \(max-width:860px\)\{\s*\.node text\{font-size:([\d.]+)px\}\s*\.node \.sub\{font-size:([\d.]+)px\}\s*\.edge-label\{font-size:([\d.]+)px\}/);
  check('narrow font-size rules present', !!css);
  if (css) {
    const s = 348 / NARROW_VIEWBOX.w;
    const t = parseFloat(css[1]) * s, sb = parseFloat(css[2]) * s,
          e = parseFloat(css[3]) * s;
    check('titles render >=11px at 390px', t >= 11, t.toFixed(2) + 'px');
    check('subs render >=10px at 390px', sb >= 10, sb.toFixed(2) + 'px');
    check('edge labels render >=10px at 390px', e >= 10, e.toFixed(2) + 'px');
  }
  const ar = html.match(/\.graph-stage\{height:auto;aspect-ratio:(\d+)\/(\d+);/);
  check('stage aspect-ratio == narrow viewBox ratio',
        !!ar && +ar[1] === NARROW_VIEWBOX.w && +ar[2] === NARROW_VIEWBOX.h,
        ar ? `${ar[1]}/${ar[2]}` : 'missing');
  const stageH = 348 * NARROW_VIEWBOX.h / NARROW_VIEWBOX.w;
  check('stage height at 390px fills the viewBox (no 201px band)',
        stageH > 500, stageH.toFixed(0) + 'px tall at 348px wide');
})();

/* --- nodePos layout switching --- */
(function () {
  narrow = true;
  const np = nodePos('fta');
  check('nodePos narrow returns NARROW_POS coords',
        np.x === NARROW_POS['fta'].x && np.y === NARROW_POS['fta'].y,
        JSON.stringify(np));
  const nc = nodePos('c-div');
  check('nodePos narrow returns narrow concept coords',
        nc.x === NARROW_POS['c-div'].x && nc.y === NARROW_POS['c-div'].y,
        JSON.stringify(nc));
  narrow = false;
  const dp = nodePos('fta');
  check('nodePos desktop returns POS coords (unchanged)',
        dp.x === POS['fta'].x && dp.y === POS['fta'].y, JSON.stringify(dp));
  const dc = nodePos('c-div');
  const cdiv = CONCEPTS.find(c => c.id === 'c-div');
  check('nodePos desktop returns CONCEPTS coords (unchanged)',
        dc.x === cdiv.x && dc.y === cdiv.y, JSON.stringify(dc));
  /* graphLayout follows the breakpoint both ways */
  narrow = true;
  check('graphLayout narrow after resize-in', graphLayout().vbW === NARROW_VIEWBOX.w);
  narrow = false;
  check('graphLayout desktop after resize-out', graphLayout().vbW === 900);
})();

/* --- svgPointFromRect with the narrow viewBox --- */
(function () {
  const W = NARROW_VIEWBOX.w, H = NARROW_VIEWBOX.h;
  const stageH = 348 * H / W;
  const rect = { left: 21, top: 300, width: 348, height: stageH };
  const vb = { w: W, h: H };
  const centre = svgPointFromRect(rect, 21 + 174, 300 + stageH / 2, vb);
  check('narrow svgPoint: stage centre -> viewBox centre',
        near(centre.x, W / 2, 0.5) && near(centre.y, H / 2, 0.5),
        `(${centre.x.toFixed(1)},${centre.y.toFixed(1)})`);
  const tl = svgPointFromRect(rect, 21, 300, vb);
  check('narrow svgPoint: top-left -> (0,0) (no letterbox offset)',
        near(tl.x, 0, 0.5) && near(tl.y, 0, 0.5),
        `(${tl.x.toFixed(1)},${tl.y.toFixed(1)})`);
  const br = svgPointFromRect(rect, 21 + 348, 300 + stageH, vb);
  check('narrow svgPoint: bottom-right -> (w,h)',
        near(br.x, W, 0.5) && near(br.y, H, 0.5),
        `(${br.x.toFixed(1)},${br.y.toFixed(1)})`);
  const rectD = { left: 0, top: 0, width: 1050, height: 520 };
  const cD = svgPointFromRect(rectD, 525, 260);
  check('desktop svgPoint (no vb arg) unchanged -> (450,260)',
        near(cD.x, 450, 0.5) && near(cD.y, 260, 0.5),
        `(${cD.x.toFixed(1)},${cD.y.toFixed(1)})`);
})();

/* --- narrow label abbreviation (desktop keeps the full text) --- */
(function () {
  check('NARROW_EDGE_LABEL abbreviates c-contra->primes to "modern uses"',
        NARROW_EDGE_LABEL['c-contra->primes'] === 'modern uses',
        JSON.stringify(NARROW_EDGE_LABEL));
  const EDGES = JSON.parse(html.match(/var EDGES = (\[[\s\S]*?\]);/)[1]);
  const e5 = EDGES.find(e => e[0] === 'c-contra' && e[1] === 'primes');
  check('desktop EDGES still carries "modern telling uses"',
        !!e5 && e5[2] === 'modern telling uses', e5 ? e5[2] : 'missing');
})();

console.log(fails ? `RESULT: ${fails} FAILING` : 'RESULT: ALL PASS');
process.exit(fails ? 1 : 0);
----- END FILE cycle18b-break-scripts/test_narrow_layout.js -----

$ /usr/bin/python3 cycle18-break-scripts/break_parity.py  (rc=0)
control: rc=0 PASS R15 field-filter parity (every theorem field is a filter <option>, model == page, both selects agree) — 10 fields a
mutation 1 (page field 'Algebra'): rc=1 FAIL R15 field-filter parity (every theorem field is a filter <option>, model == page, both selects agree) — geom-sum: page field 'Algebra' != model field 'Algebra & series'; geom-sum (MN-THM-000010):
mutation 2 (model field 'Algebra'): rc=1 FAIL R15 field-filter parity (every theorem field is a filter <option>, model == page, both selects agree) — geom-sum: page field 'Algebra & series' != model field 'Algebra'
mutation 3 (option removed): rc=1 FAIL R15 field-filter parity (every theorem field is a filter <option>, model == page, both selects agree) — sum (MN-THM-000003): field 'Algebra & series' is not a filter option ['Number theory', 'Geo
RESULT: ALL CAUGHT

$ /usr/bin/python3 cycle18-break-scripts/break_r13_labels.py  (rc=0)
control: PASS R13 graph geometry at default zoom (labels in viewBox, no label overlap, no label on node, edge labels cl
mutation 1 (c-div->fta reverted): FAIL R13 graph geometry at default zoom (labels in viewBox, no label overlap, no label on node, edge labels clear of nodes, each other and other lines) — edge labels overlap: 'uses' (c-div->fta) vs 'uses' (c-div->bezout); edge label 'uses' (c-div->fta) crossed
mutation 2 (c-contra->primes reverted): FAIL R13 graph geometry at default zoom (labels in viewBox, no label overlap, no label on node, edge labels clear of nodes, each other and other lines) — edge labels overlap: 'uses' (c-div->primes) vs 'modern telling uses' (c-contra->primes); edge label 'moder
RESULT: ALL CAUGHT

$ /usr/bin/python3 cycle18-break-scripts/break_field_fix.py  (rc=0)
naive edit --verify-only: rc=1 chain (Cycle 6 (4 collections)): FAIL — chain length 117 != 51 records
naive regenerate (no --previous-model): rc=1 REFUSING to regenerate: current chain does not verify (chain length 117 != 51 records). Supply --previous-mode
real model --verify-only: rc=0; anchor prev pins Cycle 16 base: True (prev_cumulative 18f05a21e96c, chain 103 -> 117)
RESULT: ALL CAUGHT

$ node cycle18-break-scripts/test_preview_placement.js  (rc=0)
PASS old formula clips on narrow stage (defect reproduced) — old left=-91 (card runs off left edge)
PASS new placement inside narrow stage (Bezout case) — left=8 top=142
PASS new placement inside (left-edge node) — left=8
PASS new placement inside (right-edge node, flipped) — left=8
PASS new placement inside (bottom node) — top=382
PASS new placement inside (full-width card) — left=8
PASS desktop: card right of node, inside — left=574
PASS sweep: all node positions inside narrow stage
RESULT: ALL PASS

$ /usr/bin/python3 cycle18b-break-scripts/break_r16_narrow.py  (rc=0)
PASS control: unmutated page passes R13 + R16 (rc=0)
PASS 1 fta label out of viewBox: R16 caught (needle 'narrow label out of viewBox' found), R13 still PASS
PASS 2 bezout/euclid-lemma label collision: R16 caught (needle 'narrow label' found), R13 still PASS
PASS 3 sqrt2->fta edge label on sqrt2 label zone: R16 caught (needle 'narrow edge label' found), R13 still PASS
PASS 4 stage aspect-ratio tampered (letterbox returns): R16 caught (needle 'aspect-ratio' found), R13 still PASS
PASS 5 narrow title font shrunk (renders <11px): R16 caught (needle 'rendered sizes' found), R13 still PASS
RESULT: ALL CAUGHT

$ node cycle18b-break-scripts/test_narrow_layout.js  (rc=0)
PASS layoutFor desktop = 900x520, pos/edgePos null — {"vbW":900,"vbH":520,"pos":null,"edgePos":null}
PASS layoutFor narrow = NARROW_VIEWBOX + NARROW_POS + NARROW_EDGE_POS — 560x928
PASS narrow viewBox is portrait — 560x928
PASS defaultView desktop = {0,0,1} — {"x":0,"y":0,"k":1}
PASS defaultView narrow = {0,0,1} fit-all (no k=1.95 crop) — {"x":0,"y":0,"k":1}
PASS NARROW_POS covers 15 nodes (10 theorems + 5 concepts) — 15 entries
PASS all 15 nodes + labels + hit circles inside the narrow viewBox — viewBox 560x928
PASS angle-sum visible at load (was cropped by k=1.95) — (385,423)
PASS geom-sum visible at load (was cropped by k=1.95) — (385,653)
PASS narrow font-size rules present
PASS titles render >=11px at 390px — 11.19px
PASS subs render >=10px at 390px — 10.25px
PASS edge labels render >=10px at 390px — 10.25px
PASS stage aspect-ratio == narrow viewBox ratio — 560/928
PASS stage height at 390px fills the viewBox (no 201px band) — 577px tall at 348px wide
PASS nodePos narrow returns NARROW_POS coords — {"x":175,"y":480}
PASS nodePos narrow returns narrow concept coords — {"x":295,"y":60}
PASS nodePos desktop returns POS coords (unchanged) — {"x":545,"y":430}
PASS nodePos desktop returns CONCEPTS coords (unchanged) — {"id":"c-div","label":"Divisibility & parity","sub":"definitions","x":450,"y":55}
PASS graphLayout narrow after resize-in
PASS graphLayout desktop after resize-out
PASS narrow svgPoint: stage centre -> viewBox centre — (280.0,464.0)
PASS narrow svgPoint: top-left -> (0,0) (no letterbox offset) — (0.0,0.0)
PASS narrow svgPoint: bottom-right -> (w,h) — (560.0,928.0)
PASS desktop svgPoint (no vb arg) unchanged -> (450,260) — (450.0,260.0)
PASS NARROW_EDGE_LABEL abbreviates c-contra->primes to "modern uses" — {"c-contra->primes":"modern uses"}
PASS desktop EDGES still carries "modern telling uses" — modern telling uses
RESULT: ALL PASS

$ node cycle18-break-scripts/test_mobile_graph.js  (rc=1 — EXPECTED: its 3 narrow-defaultView assertions assert the Cycle 18 k=1.95 cropped view and FAIL by design against the 18b fit-all build; its pinch/svgPoint/desktop assertions still PASS. Superseded by test_narrow_layout.js above; recorded in cycle-18-log.md §14.3.)
PASS pinch: k doubles at ratio 2 — k=3
PASS pinch: anchor content point stays under midpoint — (366.67,206.67) vs (366.67,206.67)
PASS pinch: clamps at kMax — k=3
PASS pinch: clamps at kMin — k=0.5
PASS pinch: ratio 1 + same midpoint = no move — {"x":-100,"y":-50,"k":1.5}
PASS svgPoint: stage centre -> viewBox centre (450,260) — (450.0,260.0)
PASS svgPoint: rendered graph top-left -> (0,0) — (0.0,0.0)
PASS svgPoint: rendered graph bottom-right -> (900,520) — (900.0,520.0)
PASS svgPoint: desktop centre -> (450,260) — (450.0,260.0)
PASS defaultView desktop = {0,0,1} (unchanged) — {"x":0,"y":0,"k":1}
FAIL defaultView narrow: k=1.95 — k=1
PASS defaultView narrow: graph centre maps to itself — x=0 y=0
FAIL narrow titles render >=11px at 390px — 5.80px (15px font, stage 348px)
FAIL narrow subs render >=9px at 390px — 4.64px
RESULT: 3 FAILING

========================================================================
PART 8 — Unchanged files pinned by SHA-256 (full text in the Cycle 17 pack)
========================================================================
- model/mathnet-model-v1.json  00541f6c16cffce82e94a3c8209d9d38742866646a03173df459cd2152469eff  (PART 2 record evidence; unchanged in 18b)
- model/chain-anchor.json  c173ea82378adc027a9c72fe83b6bcaa04a2e22f4b7a24fd17371f32d3a1cf21  (PART 2 full; unchanged in 18b)
- model/test_model.py  dbf6e144b71fcd21d19db1d69aca9abeca550c9fd6822797fd14b7e54e109728  (Cycle 17 pack PART 2 diff)
- model/check_committed_html.py  fd69139851c5a3b0db84739d82b6189e130f319aef11bd717f8c9f5300d73465  (Cycle 17 pack PART 2 diff)
- lean-test/verify_pipeline.py  245c7f22dd97e2048e19639c2efc5cf229aef6c9776fca5956dbda01e89ab60a  (Cycle 17 pack PART 3 diff)
- lean-test/test_verify_pipeline.py  1cb22646017f3dba8d177e8a891580214945cfbad2add6f119506be8a363a77c  (Cycle 17 pack PART 3 diff)
- lean-test/leantest/Leantest/VerifyClassics.lean  bbbe2121a95618753437bce75b910ec7fde17a36aec27ea71b9a14326d81f9e4  (Cycle 17 pack PART 10 full)
- lean-test/runs/run-20261206T033733310315Z.json  c83c34f963fdcd20b0adc52024fca722465962a2008e16ad3787fe6bc135479d  (Cycle 17 pack PART 10 full)
- lean-test/runs/latest.json  c83c34f963fdcd20b0adc52024fca722465962a2008e16ad3787fe6bc135479d  (byte-identical to the run file)
- cycle17-work/apply_model_edits.py  073e00e0ea6c8bebc731bbc0520e1d448075eb260a68cb2f718cea07fca4d7f7  (Cycle 17 pack PART 6 full)
- cycle17-work/verifyclassics-17.patch  33fd271421506aff43d3ab03b50eb68cff6590fdb5c8ecad6d69ed7fd591dc7f  (Cycle 17 pack PART 6 full)
- cycle17-work/verify_layout17.py  6cb315c04e16142795fcffc12cc8372fcd28830bca780a240d114cd9c68c5b89  (Cycle 17 pack PART 6)
- cycle17-work/search_geom_layout.py  fc1139dca6418ac8f9a9dcfb75ec96fe032d2ff415b0afa722672deb0231dcba  (Cycle 17 pack PART 6)
- cycle-17-log.md  81491cd3a0ad8eeb1fbcceaac5d8e89f3e5034cb2c187fb0d9a46c2d4d1eb3c3  (Cycle 17 pack PART 1 full)
- cycle-17-evidence-pack.md  0ccc624e0e85b084729adc42e9c4e20abc29815031cf219329fd9ea9aa9b3630  (the Cycle 17 pack itself)

Also unchanged: the workflow (.github/workflows/*, no-arg at b8d98756), the spec, the template, model/README.md, desktop graph data (POS/CONCEPTS/EDGE_POS) and desktop CSS.

--- END OF PACK ---
