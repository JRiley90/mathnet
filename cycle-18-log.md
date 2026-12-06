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
