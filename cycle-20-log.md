# Cycle 20 Log — Six-Layer Evidence, Graph v2, Wave 2 Batch 2

Date: 6 Dec 2026. Build coordinator: Muse (Banzai), DISK-ONLY.
Parent owns: Gemini verdict turn, GitHub upload, CI, deploy.
Authorisation: Jake, 6 Dec 2026 ~3:47pm blanket approval
("do everything thats best for the app… I give you approval for
everything"), including the Lean run for Batch 2 admissions.

## 1. What shipped on disk

- `model/generated-prototype-v20.html` — 772,044 bytes,
  SHA-256 `0474ab95f67528acc63213058df04cc3d6a28b440df2c74c5cb01c0b5bfff7ab`.
  Built by `model/build_prototype.py` (never hand-edited); the
  generator's internal suite passed on the shipped output.
- Model: 16 theorems, 28 proofs, 17 formal proofs, 18
  verification runs, 24 dependencies (5 theorem→theorem), 46
  sources, 16 contributors, 6 concepts, 4 pathways, 1 guided
  path. Chain 145 → 177 entries (one regeneration from the
  Cycle 19 base), cumulative
  `d132bf82885a6e24813cd64304e23b3b0d2594cf480512112bfd296516295a49`,
  tip `cda8452cd202…` (MN-GP-000001). Model SHA-256
  `a4c939a35e6d13ebdee0a7656bd5d8eaab9eedaf5a585bf14941f20bb6bd7fba`;
  anchor SHA-256 `540557e4bf3fad152fe0351fb4a1903ba66b6107057123f5d06ec223672c5261`.
- PRE-FLIGHT OK: all 7 checks passed
  (`run_all_checks.py --base-model cycle20-work/base-model-cycle19.json
  --base-anchor cycle20-work/base-anchor-cycle19.json`).

## 2. Wave 2 Batch 2 admissions (WS-A)

Three theorems admitted with the full Admission Checklist;
declarations grepped at pinned Mathlib fc4f59e, sources
live-fetched with quoted statements on record:

- MN-THM-000014 Divergence of the Harmonic Series (Analysis,
  Level 3). Formal MN-FML-000015
  `Real.not_summable_one_div_natCast`
  (Mathlib/Analysis/PSeries.lean:355). Main proof Oresme
  grouping (MN-PRF-000023), alternative integral comparison
  (MN-PRF-000024). Edge MN-DEP-000023 → c-induct.
- MN-THM-000015 AM–GM Inequality (Algebra & series, Level 2).
  Formal MN-FML-000016
  `Real.geom_mean_le_arith_mean2_weighted`
  (Mathlib/Analysis/MeanInequalities.lean:389); the classical
  √(ab) ≤ (a+b)/2 form is derived from the weighted
  declaration at w1=w2=1/2 via `Real.sqrt_eq_rpow` +
  `Real.mul_rpow` (weighted fallback not needed). Main proof
  square ≥ 0 (MN-PRF-000025), alternative Cauchy induction
  (MN-PRF-000026). Judgement logged: no MN-DEP edge for AM–GM
  — the main proof uses no named concept; the Cauchy route's
  induction ancestry is recorded on MN-PRF-000026 without a
  graph edge. Standing alone is the honest graph state.
- MN-THM-000016 Intermediate Value Theorem (Analysis,
  Level 4). Formal MN-FML-000017 `intermediate_value_Icc`
  (Mathlib/Topology/Order/IntermediateValue.lean:586). Main
  proof least-upper-bound (MN-PRF-000027), alternative
  bisection (MN-PRF-000028). New concept c-cont (Continuity &
  completeness); edge MN-DEP-000024 → c-cont. New pathway
  MN-PTH-000004 (Level 4 — Real Analysis), steps [ivt];
  MN-PTH-000002 += am-gm, MN-PTH-000003 += harmonic.

Lean pipeline: PASS 34 checks, run
`lean-test/runs/run-20261206T165059156430Z.json` (SHA-256
`893a47fa…`), VerifyClassics 17 declarations, SHA-256
`938123ee…`; MN-VRF-000016/17/18 minted. Hardening:
VERIFY_MAX_AXIOMS is now explicit per-declaration bounds
derived from observed axioms (Cantor [], Bézout
[propext, Quot.sound], others the standard three); a
declaration without an explicit bound fails by name, and the
pipeline unit suite proves a Classical.choice creep into
Cantor fails. Boundary wording unchanged: "Type-checked
locally against Mathlib v4.36.0 pre-built .olean cache,
upstream proofs not recompiled from source."

MN-BL-07 remainder closed: MN-SRC-000046 (Euclid, Heath/Joyce
Book VI) live-verified (VI.31 statement + proof, VI.8, VI.4);
MN-PRF-000012's similarity ancestry now sources to Book VI.

## 3. Six-layer evidence model (Gemini Part 2(a), implemented exactly)

The task brief paraphrased the layers differently; the
coordinator implemented Gemini's audit definitions, not the
paraphrase numbering:

- L1 Classical/Literature Proof: literature dimension present
  AND ≥2 distinct source parties. Peer-reviewed is a
  sub-badge (from the peer-reviewed dimension), never a bonus.
- L2 Structured Modern Proof: main proof ≥2 steps +
  documented misconceptions + logical ancestry.
- L3 Machine Formal Verification: Lean dimension present +
  formal proof verified + latest per-formal-proof run success.
- L4 Independent Re-Verification: absent day-1 for all 16
  (MN-BL-11). UI: "Pending independent re-verification
  (MN-BL-11)" + "Offer independent verification". A second
  textbook is L1, never L4.
- L5 Computational Verification: pinned
  `model/run_comp_checks.py` (SHA-256 `3a79ee5b…`) run
  `model/comp-checks-run.json` (SHA-256 `1ef931d8…`): 15
  pass, Cantor `not_applicable` ("Transfinite set-theoretic
  statement — finite instance testing is not applicable;
  machine-checked constructively in L3 with zero axioms.").
  Checks are exact-arithmetic instance tests, labelled as
  such; the two float-labelled checks (angle-sum, IVT cos)
  say so. The harness self-test catches deliberately wrong
  variants.
- L6 Community Challenge Log: open, 0 reviews, 0 challenges,
  day-1 for every theorem.

Gate (generator-enforced): L1+L2+L3 present AND
open_critical_challenges == 0 → ESTABLISHED; challenges > 0 →
UNDER_CHALLENGE (amber); missing L1/L2/L3 → the generator
REFUSES the build (break-proven, §8). Strength: L1 20, L2 15,
L3 25, L4 20, L5 10, L6 5+5; L5 not-applicable renormalises
round-half-up(earned/90×100). Day-1 truth: 15 theorems at
75/100, Cantor 72/100 (renormalised, depth 4/6), mean depth
4.9 of 6, mean strength 75/100. Status bar reads exactly
that, recomputed by R12 and R19 independently. The subtitle
still does NOT say "human checked" — L4 is empty and every
theorem's `human_review_status` remains "unreviewed".

## 4. Graph v2 (Gemini Part 2(b))

Canvas 2D (HiDPI, on-demand rAF, no CDN), sr-only keyboard
mirror (one focusable button per visible node; focus ring on
canvas), hybrid field-clustered layout (field columns ×
foundational depth), quadratic-Bézier edges, cyan established
nodes / silver concepts, edge labels only on hover / chain /
zoom ≥1.35×fit, 300ms easeOutCubic camera (disabled under
prefers-reduced-motion), Pin-a-Path vertical DAG of the
prerequisite cone. Paint order preserved from the Cycle 19
live-fix: edges → halos/cores → node labels → edge labels
last with halo → focus ring (R13 asserts the order).

Layout (`model/graph_layout.py`): deterministic; growth
search under a 1150-unit legibility width cap + multi-start
node-shift descent with pair-move lookahead. Shipped layout:
desktop 979.5×1322 (titles 13.1px at an 804px stage), narrow
560×1358 (titles 11.25px at 350px render width). Hard
geometry violations = 0 on BOTH layouts (a–f all zero,
including zero Bezier curve crossings — the Cycle 19 narrow
bound of ≤88 straight-line crossings is beaten outright).
The stage takes its aspect ratio from the active layout
(fit-all legibility at default view) and passes page scroll
through until zoomed (touch-action pan-y → none when
zoomed). Determinism verified (layout twice → identical
JSON, in the Node graph suite).

Inspector: 7 tabs (Plain English; Structured Proof with
Levels 0–4 switcher + opt-in step-by-step, full proof
default; Formal with Lean source, declaration, file:line,
Copy, View-in-Lean, Lean Centre jump; Evidence Trail L1–L6 +
strength + MN-VRF history; Ancestry & Descendants with
Builds-on/Used-by + Pin proof tree; Computational
Verification; Historical Notes + sources). Filters: field,
technique bucket, evidence strength, formalisation status,
foundational depth. Meaning-aware search: deterministic
token/synonym matching, Enter focuses the top hit.
Prerequisite/dependent cones replace Cycle 19's
dependencyChain semantics (R21 verifies cones + pin rows
against independent Python BFS).

Foundational depths (recomputed): √2 depth 4, FTA/Fermat 3,
Euclid's Lemma 2, everything else 1 (Batch 2 all depth 1).

## 5. Proof Journey Levels 0–4 + Guided Path A

Every theorem carries Levels 0–2 in the model record (WS-C
authored; L2 for non-pilots reuses main-proof text verbatim
with provenance recorded — T17 asserts completeness +
provenance + step counts). Levels 3–4 are derived at
generation from the formal record (never hand-authored):
L3 = formal statement + declaration + pilot corrections +
axiom footprint; L4 = exact Lean code + axiom check + how to
re-run. Pilots FTA + √2 carry WS-C-verified corrections:
Gemini's √2 multiplicity claim was FALSE at fc4f59e
(`irrational_sqrt_two` goes via `Nat.prime_two.irrational_sqrt`
→ ¬IsSquare 2; `irrational_sqrt_of_multiplicity_odd` is the
separate generalisation) and the FTA L3 drops the spurious
n ≠ 0 hypothesis (uniqueness is List.Perm). Disk + live
verification won over the audit text; logged here per the
truth bar.

Level 4 pathway copy shipped ("The Real Numbers &
Continuity"); MN-PTH-000004 steps [ivt]. Honest note from
WS-C, kept: completeness/Archimedean/Bolzano–Weierstrass are
named as skills the level teaches toward but are not yet
admitted theorems (they sit in the target queue, Path C);
harmonic divergence appears in the Level 4 scaffold as the
divergence example while its pathway placement is Level 3 —
a scaffold illustration, not a pathway claim.

Guided Path A shipped: MN-GP-000001 "The Road to the
Irrationality of √2" (0 new admissions): c-right →
Pythagoras → c-div + c-contra → √2 parity (MN-PRF-000005);
branch Bézout → Euclid's Lemma → FTA → √2 valuation
(MN-PRF-000006). Paths B/C wait for their theorems (target
queue ranks 1–6).

Exact-maths widgets (cannot show a wrong number): geometric
series partial sums (BigInt rationals, partial == closed
form asserted), Cantor anti-diagonal flipper (exhaustive
3×3), prime sieve (π(10)=4, π(100)=25, π(200)=46). The
angle-drag widget was skipped — float rounding could
misstate.

## 6. View-in-Lean, Lean Centre, contribution, query engine, light mode

View-in-Lean (MN-BL-06): every formal proof links its
Mathlib declaration — GitHub permalink pinned fc4f59e +
mathlib4_docs page — in the Formal tab (including
Pythagoras' second formalisation MN-FML-000005, rendered as
an alternative formalisation) and in the Lean Centre queue
(17 rows, one per formal proof, with axioms + latest run).
Docs URL pattern live-verified for 2 declarations; the
GitHub permalink fetch returned a network error (not 404)
during the coordinator check — the pattern is pinned-rev +
grepped file:line and R22 asserts every URL string; parent
live check should click one.

Contribution: Gemini's standards verbatim + 4 copyable
templates (Propose / Alternative / Challenge / Offer
verification) + pipeline states PROPOSED → UNDER_REVIEW →
EVIDENCE_BUILDING → ESTABLISHED / UNDER_CHALLENGE / REJECTED
(reason recorded permanently). The repo is private, so v1
renders templates with an honest channel note; the public
submission channel is Jake's decision (open question). No
email address published, no endpoint fabricated.

Query engine v1: deterministic catalogue (explain at level,
shortest path directed/undirected distinguished, most
foundational, weakest evidence, highest-value missing,
zero-axiom, search) + refusal verbatim: "Not in the current
MATHNET graph — MATHNET speaks only from verified model
records." Every non-refusal answer carries record citations.
Page-data smoke (cycle20-work/query_smoke20.py): 8/8 pass,
including refusal for an out-of-scope question. Two engine
bugs were caught by the smoke and fixed before shipping:
search matched stopword substrings ("in") and answered
weather questions (now stopword-filtered, word-matched,
thresholded), and path answers printed "[undefined]" edge
labels (now label/relationship); qMissing citations and
qWeakest layer-status reading were likewise fixed to the
shipped data shapes.

Light mode: Gemini palette implemented; contrast computed
independently — all text pairs ≥ 4.5 (R24 asserts; e.g. ink
16.40, cyan 5.36, amber chip 6.37, code 13.35). Theme toggle
persists via localStorage (theme only), respects
prefers-color-scheme on first load, redraws the canvas.

## 7. Guards

Model suite T15–T19 added (challenge_log schema with
entry-backed open challenges; comp-check SHA/run pinning;
levels completeness/provenance; guided_paths resolution;
target-queue disjointness/schema). Generated-HTML suite:
R13/R16 rewritten to LAYOUT geometry (independent
re-implementation, same glyph discipline — never weakened:
narrow crossings now asserted 0, not ≤88), R14 rewritten to
the Canvas/inspector contract, R12 status bar recomputed
over 6 layers, R3 object-EDGES with per-edge model binding,
R11 JSON extraction made balanced-scan (PROOFS text now
contains "];"), R5 needle updated to the shipped openDetail
signature. New: R19 (independent six-layer recomputation),
R20 (gate integrity), R21 (graph structure + cones vs
Python BFS + pin-row partition), R22 (View-in-Lean + queue),
R23 (query catalogue + 3 Node suites + queue embed), R24
(computed light-mode contrast + toggle). Node suites: query
engine 28/28, widgets 23/23, graph v2 20/20 (fast mode;
geometry 13/16 + determinism included).

## 8. Break-proofs (cycle20-work/break_proofs20.py — 10/10)

Each new guard was proven to fire on a mutated input:
R19 strength drift, R20 NOT_ESTABLISHED rendered, R21 NODES
depth drift, R22 permalink line drift, R23 refusal drift,
R24 light-ink contrast, R13 desktop title size, R16 narrow
title size. Gate: a scratch build with L3 flipped absent is
REFUSED ("ESTABLISHED GATE REFUSAL… MN-THM-000001"); a
scratch build with an open critical challenge on Cantor
builds successfully and renders amber (15 Established + 1
Under Challenge in the status bar, "Under challenge" badge).

## 9. Decisions and deviations

- Audit layer definitions implemented over the task
  brief's paraphrase numbering (the audit is the spec).
- AM–GM carries no graph edge (main proof uses no named
  concept); IVT technique bucket = Direct/Constructive
  (completeness gives the point directly). Both judgements
  recorded in evidence_layers.py.
- Lean Centre queue lists one row per formal proof (17),
  not per theorem, so Pythagoras' second formalisation gets
  its own View-in-Lean row; the Formal tab renders it too.
- test_graph_v2.js: layout computations memoised and the
  synthetic 100-theorem geometry runs in full mode
  (MATHNET_GRAPH_TEST=full) as per-cycle evidence; the
  per-build suite runs pure functions + geometry 13/16 +
  determinism (~23s). R13/R16 verify the shipped layout on
  every build regardless.
- `model/graph_positions` is superseded by LAYOUT (the
  generator's graph block emits POS from the layout); the
  model field is left untouched to avoid a needless
  re-chain.
- Duplicate-name audit of shipped JS: graph_wiring's
  nodeTitle renamed graphNodeTitle (query_engine owns
  nodeTitle(data,id)); no duplicate top-level functions
  remain.

## 10. Honest incompletes

- L4 independent re-verification: 0/16 (MN-BL-11 blocked on
  an independent party). "Human checked" stays out of the
  subtitle. All theorems `human_review_status: unreviewed`.
- MN-BL-08 full accessibility audit still needs the live
  browser (screen-reader pass, keyboard-only walk); parent
  live check after upload is the closing step.
- Contribution public submission channel not chosen
  (Jake decision); v1 is copyable templates + honest note.
- Synthetic 100-theorem layout evidence: full-mode run
  launched this cycle; result recorded in §11 when it lands.
  At 16 theorems the layout is exact; 100-scale behaviour
  (runtime + crossing counts) is reported, not assumed.
- GitHub permalink click-through not yet live-verified
  (network error on the coordinator fetch; parent to click).
- Research Lab empirical checks remain transcribed, not
  re-run (unchanged from Cycle 19; needs Experiment 1
  checkpoints).

## 11. Scalability evidence (100-theorem synthetic)

Full-mode run (`MATHNET_GRAPH_TEST=full`, 37s total suite):
21 passed, 0 failed. Synthetic 100 theorems + 14 concepts
(193 edges): desktop stage 1036×6544, titles 12.42px at an
804px stage (legibility cap holds), label geometry (a)–(e)
all zero — no label outside, overlapping, on a core, or
edge-label violations at 100 nodes. Curve crossings (f) are
405 at this scale, reported honestly: the descent's route
budget for large graphs trades crossing elimination for
bounded runtime, so crossings at 100 remain future work
(MN-BL-19 stays in progress on that residue). At the shipped
16 theorems crossings are 0 on both layouts. The pair-move
lookahead was made incremental this cycle (it previously
re-routed every edge per trial; the 100-theorem layout went
from >20 minutes unfinished to seconds, with the shipped
16-theorem layout byte-identical before/after).

## 12. Push manifest for the parent (disk-only build)

Changed/new files the parent should push (build from this
list, not memory): model/mathnet-model-v1.json,
model/chain-anchor.json, model/generated-prototype-v20.html,
model/build_prototype.py, model/test_model.py,
model/test_prototype.py, model/check_committed_html.py,
model/regenerate_chain.py, model/evidence_layers.py,
model/graph_layout.py, model/graph_v2.js,
model/graph_wiring.js, model/detail_v20.js,
model/query_engine.js, model/query_ui.js, model/widgets.js,
model/cycle20.css, model/run_comp_checks.py,
model/comp-checks-run.json, model/target-queue.json,
model/level4-copy.json, run_all_checks.py, backlog.md,
cycle-20-log.md, cycle-20-evidence-pack.md,
lean-test/verify_pipeline.py, lean-test/test_verify_pipeline.py,
lean-test/leantest/Leantest/VerifyClassics.lean (via WS-A stage),
lean-test/runs/run-20261206T165059156430Z.json,
lean-test/runs/latest.json, and the R23 Node-suite fixtures:
cycle20-work/test_query_engine.js,
cycle20-work/test_widgets.js,
cycle20-work/ws-d/test_graph_v2.js,
cycle20-work/base-model-cycle19.json,
cycle20-work/break_proofs20.py,
cycle20-work/query_smoke20.py. (Verify VerifyClassics.lean
and pipeline files against the WS-A stage copies before
pushing — WS-A staged them; the live lean-test/ copies are
the ones the pipeline ran.)

## 13. Cycle 20b — pack-fix pass (Gemini Cycle 20 verdict: FAIL, incomplete pack)

Gemini's verdict blocked on evidence, not on the build: the
first Cycle 20 pack Doc was a 6,190-byte summary. This pass
answered Gemini's five embedded questions from disk, fixed the
real gaps, rebuilt v20, and republished the pack in full
(§13.6). Disk-only: no upload, no deploy.

### 13.1 Q1 — AM–GM degree-0 node: REAL GAP (missing edge), fixed

MN-THM-000015 rendered with no edges. Placement was clean
(Algebra & series cluster: desktop (274.5, 517) in a
979.5×1322 stage, narrow (385, 1088) in 560×1358; R13/R16
zero hard violations before and after), but the record set was
incomplete: the main proof MN-PRF-000025 (square proof) does
not use induction, while the recorded independent route
MN-PRF-000026 (Cauchy forward–backward induction, 1821) is
induction throughout and its conclusion includes the
two-variable case. Model precedent records route-scoped edges
(MN-DEP-000011 via MN-PRF-000006; MN-DEP-000005 via
MN-PRF-000004), so the honest record is a proves_using edge
scoped to MN-PRF-000026. Added **MN-DEP-000025**
(MN-THM-000015 → c-induct, traced, MN-SRC-000042,
MN-CON-000015, 1821) via `cycle20-work/stage20b.py`, then
rebuilt from the Cycle 19 base with ONE regeneration
(stage_model20 + DEP-000025; chain 145 → 178, cumulative
`a8d541dbc140`; anchor continuity vs Cycle 19 OK — a first
two-step regeneration was discarded because its anchor
prev_* pointed at the never-committed Cycle 20 state).
Edges 24 → 25; AM–GM cones now include c-induct; R13/R16
still zero hard violations with the new edge routed.

### 13.2 Q2 — L5 not_applicable gaming vector: REAL GAP, fixed

Before: any theorem could claim not_applicable with a
non-empty note (T16) and receive the renormalised score
(evidence_layers derived it unconditionally). Now:
`L5_NOT_APPLICABLE_ALLOWLIST = {MN-THM-000013}` with the
transfinite justification recorded
(`model/evidence_layers.py:73`); an unallowlisted or
unjustified claim derives **absent** with no renormalisation
(`evidence_layers.py:210`). T16 enforces the same allowlist
on the model records plus non-empty note AND detail
(`model/test_model.py:802,835`); R12/R19 mirror the
derivation (`model/test_prototype.py:798,1697`). Cantor is
unchanged: not_applicable, strength 72 (65/90 renormalised).

### 13.3 Q3 — L5 substance + pin: substance SOUND, pin strengthened

Substance verified by reading every check: all 15 passing
checks exercise real instances with exact arithmetic
(exhaustive fraction search q ≤ 5,000 for √2; 10,000 direct
sums; 2,713 exact triangles; factorisation cross-checked by
two independent methods to 10,000; ~1M Euclid-lemma cases;
65,536 AM–GM pairs; exact bisection for IVT; 63 `require()`
calls, no assert-True stubs; the script self-tests that a
wrong formula fails, `run_comp_checks.py:1104`). Pin: T16
previously cross-checked run-vs-disk SHAs (both editable);
it now also pins the script SHA-256 as a constant
(`model/test_model.py:803`, T12e style):
`3a79ee5bbe90089134bbda7b3fc18bf8a824df08e5299c07ee953b0a0f0870fe`.

### 13.4 Q4 — UNDER_CHALLENGE split: count SOUND, colour REAL GAP, fixed

Status-bar exclusion was already correct and break-proven
(`collection_stats` counts gate == ESTABLISHED only; R20
recomputes the bar; scratch build shows 15 + 1 Under
Challenge). But the canvas painted **every** theorem cyan —
halo, ring and core — with no gate check, contradicting the
app's own copy ("never shown in Established counts or the
cyan graph"). Fixed: NODES now carries each theorem's gate
(`model/build_prototype.py:370`); `graph_v2.js:371` branches
UNDER_CHALLENGE to amber (halo gradient, ring, core) via
`th.amber`; the legend gained an amber swatch ("Under
challenge (not counted as Established)"). R20 now asserts
NODES gate == proof gate per theorem and the amber-branch
fragments (`model/test_prototype.py:1857`).

### 13.5 Q5 — keyboard mirror sync: SOUND, now Node-proven

`buildMirror()` already rebuilt on every visibility change
and skipped invisible nodes, so filtered-out theorems left
the tab order. The membership logic is now a pure exported
helper `mirrorIds(posObj, visSet)` (`model/graph_v2.js:168`,
used at :518) and R21's Node suite asserts it returns
exactly the visible ids (all / filtered / none) against a
Python expectation (`model/test_prototype.py:2014`). Search
(Enter → focusNode) does not change visibility; filters do,
via `applyFilters → applyVisibility → buildMirror`.

### 13.6 Rebuild, guards, pack

- v20 rebuilt: **773,914 bytes, SHA-256
  `18ac474cda53db5ff14f246b4ed77eebb61c071fac03c0d560b1abfdb1e225de`**
  (was 772,044 / `0474ab95…`).
- `run_all_checks.py` vs Cycle 19 base: **PRE-FLIGHT OK
  7/7**.
- Break-proofs: `cycle20-work/break_proofs20b.py` **9/9**
  (Q2 allowlist + derivation + Cantor control, Q3 pin, Q4
  gate drift + branch removal + scratch UNDER_CHALLENGE
  build, Q5 Node bite + fragment); `break_proofs20.py`
  re-run **10/10** (one anchor updated for the NODES gate
  field).
- Evidence pack rebuilt in full as
  `cycle-20-evidence-pack.md` and published as a new Drive
  Doc (see pack §0 for the Doc link + export size). Cycle 19
  baselines for diffs were fetched byte-exact from the repo
  at b3beba5c (blob-SHA verified; VerifyClassics matches the
  Cycle 19 pack pin `c01fccbb…`; generator/test pins differ
  from the Cycle 19 pack §0 by the parent's pre-upload
  avatar-b64 fallback patch, v19 byte-identical).
- Push-manifest additions for the parent (§12 list plus):
  `cycle20-work/stage20b.py`,
  `cycle20-work/break_proofs20b.py`,
  `cycle20-work/base-model-cycle20.json`,
  `cycle20-work/base-anchor-cycle20.json` (pre-20b state,
  kept as evidence of the discarded two-step chain).
- Honest limits unchanged from §10, plus: the amber state
  has never rendered in the shipped build (no theorem is
  UNDER_CHALLENGE); it is proven by scratch build + R20 +
  break-proofs, and the parent's live check should include a
  challenged-state render if a challenge ever lands.
