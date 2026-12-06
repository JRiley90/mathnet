# MATHNET — Cycle 20 Evidence Pack (full, incl. Cycle 20b pack-fix)

This pack replaces the 6,190-byte summary pack Doc (1y1oBkD6z3S38dBs65mD-tZYkONzciwMvH8ntKOVJRZw) that Gemini's Cycle 20 verdict blocked on. It contains the primary evidence Gemini listed, plus §1 answering Gemini's five embedded questions from disk (Cycle 20b fixes included). Cycle 19 baselines for every diff were fetched byte-exact from the repo at commit b3beba5c06a42cd455f895b7f2ee0ec1ce3e4e19 (get_file_contents; git blob SHAs verified; VerifyClassics.lean matches the Cycle 19 pack pin c01fccbb…; build_prototype.py/test_prototype.py differ from the Cycle 19 pack §0 pins by the parent's pre-upload avatar-b64 fallback patch — v19 byte-identical — so the repo files are the true baselines).

## 0. Pins

- v20: `model/generated-prototype-v20.html` 773914 bytes, SHA-256 `18ac474cda53db5ff14f246b4ed77eebb61c071fac03c0d560b1abfdb1e225de`
- Model: `model/mathnet-model-v1.json` 550844 bytes, SHA-256 `5eb9243e309a4a40aedc031d1c139abe9ae983276e4308e21a0b4fefdbf0436c`
- Chain anchor: `model/chain-anchor.json` 1956 bytes, SHA-256 `6b75894fc38e8b7b6ac956ec9b8a648eff0100e7277f3233aa0d5faf22d0a6b7`
- Generator: `model/build_prototype.py` 192894 bytes, SHA-256 `9e92f0f2aa07cabcb27f0cdabcb31fc82000a6490ee413881f65d007904bae5e`
- Model tests: `model/test_model.py` 47734 bytes, SHA-256 `32b69a5d6cb482ff419e3c47c63ccb1db0ef5c78211c12d628eb7b825ee4323e`
- HTML tests: `model/test_prototype.py` 106806 bytes, SHA-256 `4b5adb45cfa345895759fe5380b0a74e719827344a629aa6f01dc774820fa834`
- Evidence layers: `model/evidence_layers.py` 14072 bytes, SHA-256 `35559bbe2e093115a02e1bef350fcc549c456d95c9dfee5d39c7cca8f916da6a`
- Graph layout: `model/graph_layout.py` 86649 bytes, SHA-256 `746d5cc90895435f71b3fd9696d05e9184ef89ad6738aabbfdec5f8bef6a9d76`
- Graph v2 JS: `model/graph_v2.js` 29626 bytes, SHA-256 `c72aa29d47caf49aa34ed93ed91f4bc3964d61037bcba5e548e241acfb392bde`
- Comp script (L5): `model/run_comp_checks.py` 45787 bytes, SHA-256 `3a79ee5bbe90089134bbda7b3fc18bf8a824df08e5299c07ee953b0a0f0870fe`
- Comp run (L5): `model/comp-checks-run.json` 13366 bytes, SHA-256 `1ef931d8b260c5950ed20586bfff5e3fb839aaf1c91647195b20f43d839330f2`
- VerifyClassics.lean: `lean-test/leantest/Leantest/VerifyClassics.lean` 16703 bytes, SHA-256 `938123ee6839583430581bbd1d3b4c6059c829bc501a743011dca20dbea89dd1`
- Pipeline run: `lean-test/runs/run-20261206T165059156430Z.json` 13143 bytes, SHA-256 `893a47faef8fb2cf749dff6339cf0e3a1b081bf27fc40b40be616c8a46741048`
- Cycle log: `cycle-20-log.md` 24383 bytes, SHA-256 `54afecd4fd4a1a8acbe6c78e5fa55b4487be5c739f05ca88c1e7f6ee2633a0eb`
- Chain: 178 entries, cumulative `a8d541dbc140` (Cycle 19 base: 145, `7d0e180b30c7`); one regeneration from the Cycle 19 base including MN-DEP-000025 (Cycle 20b Q1).
- Counts: 16 theorems / 28 proofs / 17 formal / 18 runs / 25 deps / 46 sources / 16 contributors / 4 pathways / 1 guided path(s).
- Status bar (derived, R12/R19-asserted): 16 Established Proven Results · 0 Conjectures · 0 Open Problems · Average Evidence Depth: 4.9 of 6 layers · Mean Strength: 75/100 · Last formal verification: 6 Dec 2026, 4:50pm UTC.
- Pre-flight: `run_all_checks.py --base-model cycle20-work/base-model-cycle19.json --base-anchor cycle20-work/base-anchor-cycle19.json` → PRE-FLIGHT OK 7/7 (verbatim in §8). Break-proofs: break_proofs20.py 10/10, break_proofs20b.py 9/9 (scripts + outputs in §8).
- Six-layer derivations (recomputed for this pack via evidence_layers.collection_stats; R19 recomputes independently):

| Theorem | L1 | L2 | L3 | L4 | L5 | L6 | Strength | Depth | Gate |
|---|---|---|---|---|---|---|---|---|---|
| MN-THM-000001 Infinitude of Primes | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000002 Irrationality of √2 | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000003 Sum of the First n Numbers, by Induction | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000004 Pythagorean Theorem | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000005 Fundamental Theorem of Arithmetic | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000006 Euclid's Lemma | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000007 Bézout's Identity | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000008 Fermat's Little Theorem | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000009 Sum of Angles of a Triangle | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000010 Sum of a Geometric Series | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000011 Pigeonhole Principle | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000012 Binomial Theorem | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000013 Cantor's Theorem | present | present | present | absent | not_applicable | present | 72 | 4/6 | ESTABLISHED |
| MN-THM-000014 Divergence of the Harmonic Series | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000015 AM–GM Inequality | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000016 Intermediate Value Theorem | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |

## 1. Answers to Gemini's five questions (Cycle 20 verdict, embedded questions)

**Q1 — AM–GM isolated degree-0 node. REAL GAP, fixed.**
Disk evidence: MN-THM-000015 had zero dependency edges
(`model/mathnet-model-v1.json` dependencies, pre-20b: 24
edges, none from MN-THM-000015). Placement was clean:
desktop (274.5, 517) in a 979.5×1322 stage inside the
Algebra & series cluster (binomial 317, geom-sum 717, sum
917 on the same column), narrow (385, 1088) in 560×1358;
R13/R16 zero hard violations before and after the fix
(§8 outputs). The main proof MN-PRF-000025 (technique
"non-negativity of a square") does not use induction; the
independent route MN-PRF-000026 (technique
"forward–backward induction (Cauchy)") is induction
throughout and concludes the two-variable case. Model
precedent records route-scoped edges (MN-DEP-000011 via
MN-PRF-000006; MN-DEP-000005 via MN-PRF-000004). Fix:
MN-DEP-000025 (MN-THM-000015 → c-induct, proves_using,
traced, MN-SRC-000042, MN-CON-000015, 1821) staged by
`cycle20-work/stage20b.py`, one regeneration from the
Cycle 19 base (chain 145 → 178; §3 carries the record).
Rendered edge: am-gm → c-induct "proved by" (R3/R21 pass;
cones include c-induct).

**Q2 — L5 not_applicable gaming vector. REAL GAP, fixed.**
Before: T16 required only a non-empty note;
evidence_layers renormalised any not_applicable claim.
Now: `L5_NOT_APPLICABLE_ALLOWLIST = {MN-THM-000013}` with
the transfinite justification recorded
(`model/evidence_layers.py:73`); unallowlisted/unjustified
claims derive absent with no renormalisation
(`evidence_layers.py:210-224`); T16 enforces allowlist +
non-empty note + detail (`model/test_model.py:802,835`);
R12/R19 mirror (`model/test_prototype.py:798,1697`).
Break-proofs (§8): consistent AM–GM N/A mutation → FAIL
T16 "outside the allowlist"; derivation unit check →
L5 absent, strength 65 (not renormalised); Cantor control
→ not_applicable, strength 72.

**Q3 — L5 substance + pin. Substance SOUND; pin
strengthened.** Every check exercises real instances
(§5 full script): √2 exhaustive q ≤ 5,000
(`run_comp_checks.py:168`); sum direct addition to 10,000
(:194); Pythagoras 2,713 exact triangles (:226); FTA
two-method factorisation to 10,000 (:356); Euclid's lemma
~1M cases (:392); Bézout pairs to 300 (:445); Fermat all
primes < 500 (:498); angles 780 triangles float (:523);
geom-sum exact fractions (:574); pigeonhole exhaustive
(:626); binomial to n=20 (:671); harmonic exact blocks to
2^10 (:738); AM–GM 65,536 exact pairs (:783); IVT exact
bisection (:859). 63 `require()` calls; no assert-True
stubs; script self-tests a wrong formula fails (:1104).
Pin: T16 now carries the script SHA-256 as a constant
(`model/test_model.py:803`):
`3a79ee5bbe90089134bbda7b3fc18bf8a824df08e5299c07ee953b0a0f0870fe`.
Break-proof: fully-consistent tamper → FAIL T16 "SHA !=
T16 pin" (§8).

**Q4 — UNDER_CHALLENGE split. Count SOUND; colour REAL
GAP, fixed.** Count: `collection_stats` counts gate ==
ESTABLISHED only (`evidence_layers.py`, established_gate);
R20 recomputes the status bar against gate counts
(`model/test_prototype.py` R20); scratch build with an
open challenge renders "<b>15</b> Established Proven
Results" + "<b>1</b> Under Challenge" (§8). Colour: the
canvas previously painted every theorem cyan with no gate
check. Fix: NODES carries gate
(`model/build_prototype.py:370`); draw branches
UNDER_CHALLENGE → amber halo/ring/core
(`model/graph_v2.js:371-387`, `th.amber` in theme());
legend swatch added. R20 asserts NODES gate == proof gate
and the amber fragments (`test_prototype.py:1857`).
Break-proofs: gate drift → FAIL R20; branch removal →
FAIL R20; scratch build carries
`"gate": "UNDER_CHALLENGE"` for Cantor (§8).

**Q5 — Keyboard mirror sync. SOUND, now Node-proven.**
`applyFilters → MathnetGraph.applyVisibility →
buildMirror` already rebuilt the sr-only mirror per
visibility change, skipping invisible nodes. Membership
is now the pure exported `mirrorIds(posObj, visSet)`
(`model/graph_v2.js:168`, used :518); R21's Node suite
asserts all/filtered/none against a Python expectation
(`model/test_prototype.py:2014`). Break-proofs: broken
mirrorIds copy fails the Node assertion; fragment removal
→ FAIL R21 (§8). Search focuses (focusNode) without
changing visibility; filters drive the mirror.

## 2. Cycle log (full)

````markdown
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
````

## 3. Model records — new + changed (exact JSON)

New records are exact dumps from `model/mathnet-model-v1.json` (SHA in §0). Theorem records include the six-layer fields (challenge_log, computational_checks, levels, independent_reverification) inline.

### 3.1 Theorems MN-THM-000014..16

#### MN-THM-000014

````json
{
 "id": "MN-THM-000014",
 "legacy_id": "harmonic",
 "discipline": "analysis",
 "title": "Divergence of the Harmonic Series",
 "informal_statement": "The harmonic series ∑ₙ₌₁^∞ 1/n = 1 + 1/2 + 1/3 + 1/4 + … diverges: its partial sums H_N = 1 + 1/2 + … + 1/N grow without bound (H_{2^k} ≥ 1 + k/2), even though the terms 1/n themselves tend to 0.",
 "plain": "Add up the fractions 1, 1/2, 1/3, 1/4, … forever. Each new term is tinier than the last, so you might expect the total to settle down somewhere. It never does. Group the terms in doubling blocks — (1/3 + 1/4), (1/5 + … + 1/8), (1/9 + … + 1/16) — and every block adds at least a half, because each block has twice as many terms as the one before, each at least half as big. Halves keep arriving forever, so the total passes 10, passes 100, passes anything — just very, very slowly. Shrinking terms are not enough for a sum to settle; this series is the classic proof of that.",
 "formal_statement": "¬ Summable (fun n => 1 / n : ℕ → ℝ)",
 "definitions": [
  {
   "term": "harmonic series",
   "definition": "The infinite series ∑_{n=1}^∞ 1/n = 1 + 1/2 + 1/3 + 1/4 + 1/5 + …, formed by summing all positive unit fractions.",
   "source_id": "MN-SRC-000038"
  },
  {
   "term": "partial sum",
   "definition": "The sum of the first N terms, H_N = ∑_{k=1}^N 1/k (the Nth harmonic number). A series converges exactly when its partial sums settle to a finite limit; here they grow arbitrarily large.",
   "source_id": "MN-SRC-000038"
  },
  {
   "term": "divergent series",
   "definition": "A series whose partial sums do not approach any finite limit — here they exceed every bound, so the series has no finite sum.",
   "source_id": "MN-SRC-000039"
  }
 ],
 "assumptions": [],
 "difficulty": "intermediate",
 "level": 3,
 "author": [
  "MN-CON-000014"
 ],
 "author_note": "Nicole Oresme first proved the divergence in the 14th century (Wikipedia: 'first proven in 1350 by Nicole Oresme'; MathWorld: 'first demonstrated by Nicole d'Oresme (ca. 1323-1382), but was mislaid for several centuries'). The result was proved again by Pietro Mengoli in 1647, by Johann Bernoulli in 1687, and by Jakob Bernoulli shortly thereafter (MathWorld, citing Derbyshire 2004).",
 "date": "c. 1350",
 "publication_reference": [
  "MN-SRC-000038",
  "MN-SRC-000039"
 ],
 "source_url": [
  "https://en.wikipedia.org/wiki/Zeta(1)",
  "https://math.libretexts.org/Bookshelves/Calculus/Calculus_(OpenStax)/09:_Sequences_and_Series/9.03:_The_Divergence_and_Integral_Tests"
 ],
 "formalisation_status": "formalised_and_verified",
 "verification_status": "verified",
 "human_review_status": "unreviewed",
 "status": "PROVED",
 "status_sources": [
  "MN-SRC-000038",
  "MN-SRC-000039",
  "MN-SRC-000040",
  "MN-SRC-000008"
 ],
 "status_sources_note": "PROVED rests on the Wikipedia article (statement, Oresme's comparison proof, 1350 attribution), the OpenStax calculus text (partial-sum bound S_{2^k} > 1 + k/2 and the integral-test proof), Wolfram MathWorld (Oresme's block proof and the 17th-century reproofs), and the Mathlib formalisation — four sources from four distinct parties. The Two-Person, Two-Source Rule needs two; this record has four.",
 "prerequisites": [],
 "dependents": [],
 "field": "Analysis",
 "technique_main": "Block grouping (Oresme) — doubling blocks of terms each contribute at least 1/2, so the partial sums are unbounded (the integral comparison is recorded as an independent route)",
 "badges": [
  "human",
  "repro"
 ],
 "badgeLabels": [
  "Human-discovered",
  "Independently reproduced"
 ],
 "checkTag": "lean",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-06",
   "by": "MN-AGT-000001",
   "reason": "Cycle 20: admitted (Wave 2 Batch 2, Divergence of the Harmonic Series) — Oresme, c. 1350.",
   "changes": "Created."
  }
 ],
 "levels": {
  "0": {
   "objectives": [
    "Feel why adding ever-smaller pieces can still grow forever",
    "See the grouping trick: blocks that each add at least a half"
   ],
   "steps": [
    {
     "title": "Smaller and smaller pieces",
     "body": "1 + 1/2 + 1/3 + 1/4 + … The pieces shrink toward zero, so it feels like the total should settle down.",
     "why": "The intuition 'terms → 0' is true but not enough — that is the trap this theorem exposes."
    },
    {
     "title": "Group into blocks",
     "body": "Group the terms in doubling blocks: (1/3 + 1/4), (1/5 + … + 1/8), (1/9 + … + 1/16), … Each block adds up to at least 1/2.",
     "why": "Inside a block every term is at least the block's last term, and there are enough of them."
    },
    {
     "title": "Half after half, forever",
     "body": "There are infinitely many blocks, each contributing at least 1/2, so the total passes any bound you name — 10, 1000, a million.",
     "why": "Infinitely many halves cannot fit under any ceiling."
    }
   ],
   "misconceptions": "“The terms go to zero, so the sum must converge.” Terms tending to zero is necessary for convergence but not sufficient — the harmonic series is the standard counterexample.",
   "provenance": "authored from plain + main proof (Cycle 20 WS-C)"
  },
  "1": {
   "objectives": [
    "Prove divergence by Oresme's grouping",
    "Show partial sums exceed any given bound"
   ],
   "steps": [
    {
     "title": "Write the partial sums",
     "body": "Let Hₙ = 1 + 1/2 + … + 1/n. We show Hₙ grows beyond every bound.",
     "why": "Divergence means exactly this: no ceiling contains all partial sums."
    },
    {
     "title": "Group in powers of two",
     "body": "Block k consists of the terms from 1/(2^{k−1}+1) to 1/2^k: there are 2^{k−1} terms, each at least 1/2^k.",
     "why": "Grouping by powers of two makes each block easy to bound below."
    },
    {
     "title": "Each block contributes ≥ 1/2",
     "body": "Block k sums to at least 2^{k−1} × (1/2^k) = 1/2.",
     "why": "The smallest term in the block, times the number of terms, gives the bound."
    },
    {
     "title": "Exceed any bound",
     "body": "H_{2^k} ≥ 1 + k/2. Given any bound M, choose k > 2M; then H_{2^k} > M. The partial sums are unbounded, so the series diverges. ∎",
     "why": "k blocks give k halves — enough to beat any fixed M."
    }
   ],
   "misconceptions": "Concluding convergence from 1/n → 0. The correct test is whether the partial sums stay bounded — here they do not.",
   "provenance": "authored from main proof (Cycle 20 WS-C)"
  },
  "2": {
   "objectives": [
    "Prove H_{2^k} ≥ 1 + k/2 by block estimation",
    "Conclude non-summability from unbounded partial sums"
   ],
   "steps": [
    {
     "title": "Where this proof sits",
     "body": "Logical ancestry: Definition — partial sum and convergence → Block estimate (2^{k−1} terms, each ≥ 1/2^k) → Unbounded partial sums → Theorem — the harmonic series diverges. The argument is Oresme's grouping proof.",
     "why": "Shows the proof needs only the definition of divergence via partial sums and one block estimate."
    },
    {
     "title": "Step 1",
     "body": "Define Hₙ = Σ_{j=1}^{n} 1/j. The series Σ 1/j converges only if the partial sums Hₙ form a bounded (indeed convergent) sequence.",
     "why": "For series of positive terms, convergence is equivalent to boundedness of partial sums."
    },
    {
     "title": "Step 2",
     "body": "For k ≥ 1, the block Bₖ = Σ_{j=2^{k−1}+1}^{2^k} 1/j has exactly 2^{k−1} terms, and each term satisfies 1/j ≥ 1/2^k. Hence Bₖ ≥ 2^{k−1}·(1/2^k) = 1/2.",
     "why": "The uniform lower bound 1/2^k on every term of the block is the whole estimate."
    },
    {
     "title": "Step 3",
     "body": "Summing the first k blocks: H_{2^k} = 1 + Σ_{i=1}^{k} Bᵢ ≥ 1 + k/2. Given any M, choose k with 1 + k/2 > M; then H_{2^k} > M. The partial sums are unbounded, so Σ 1/n diverges (is not summable). ∎",
     "why": "Unbounded partial sums are exactly divergence for a positive-term series."
    }
   ],
   "misconceptions": "Inferring convergence from 1/n → 0. Termwise decay to zero is necessary but not sufficient; the harmonic series diverges despite 1/n → 0.",
   "provenance": "authored from Cycle 20 admission brief (Oresme grouping); no prior model record"
  }
 },
 "challenge_log": {
  "log_status": "open",
  "independent_human_reviews": 0,
  "open_critical_challenges": 0,
  "entries": []
 },
 "computational_checks": {
  "status": "pass",
  "summary": "Added up 1 + 1/2 + 1/3 + ... with exact fractions: the total passed 6 by the 1,024th term, and every doubling block added at least a half — so the total keeps growing without bound.",
  "detail": "Exact Fraction partial sums H_n to n=1,024. For each k=1..10: block sum over n in (2^(k-1), 2^k] verified >= 1/2 exactly (the block has 2^(k-1) terms, each >= 1/2^k), and H_{2^k} >= 1 + k/2 verified exactly. Decimal renderings of the exact fractions: k=1: block=0.5000 (>=1/2), H_2=1.5000 (>= 1.5); k=2: block=0.5833 (>=1/2), H_4=2.0833 (>= 2.0); k=3: block=0.6345 (>=1/2), H_8=2.7179 (>= 2.5); k=4: block=0.6629 (>=1/2), H_16=3.3807 (>= 3.0); k=5: block=0.6778 (>=1/2), H_32=4.0585 (>= 3.5); k=6: block=0.6854 (>=1/2), H_64=4.7439 (>= 4.0); k=7: block=0.6893 (>=1/2), H_128=5.4331 (>= 4.5); k=8: block=0.6912 (>=1/2), H_256=6.1243 (>= 5.0); k=9: block=0.6922 (>=1/2), H_512=6.8165 (>= 5.5); k=10: block=0.6927 (>=1/2), H_1024=7.5092 (>= 6.0).",
  "note": "Exact arithmetic (fractions, no rounding). Divergence is a statement about all partial sums; L5 verifies the block-growth pattern (>= 1/2 per doubling) exactly for the first ten doublings. Instance test — not a proof.",
  "run_sha256": "1ef931d8b260c5950ed20586bfff5e3fb839aaf1c91647195b20f43d839330f2",
  "script_sha256": "3a79ee5bbe90089134bbda7b3fc18bf8a824df08e5299c07ee953b0a0f0870fe"
 }
}
````

#### MN-THM-000015

````json
{
 "id": "MN-THM-000015",
 "legacy_id": "am-gm",
 "discipline": "algebra",
 "title": "AM–GM Inequality",
 "informal_statement": "For non-negative real numbers a and b, √(ab) ≤ (a + b)/2 — the geometric mean of a and b never exceeds their arithmetic mean — with equality if and only if a = b. This is the two-variable case of the general AM–GM inequality: for any list of non-negative numbers, the arithmetic mean is at least the geometric mean, with equality only when all the numbers are equal.",
 "plain": "Take two non-negative numbers. Their average (add them, halve) is always at least the square root of their product — and the two match only when the numbers themselves match. A rectangle and a square with the same area say it geometrically: the square always has the smaller perimeter, so for a fixed product the sum is smallest when the numbers are equal. The proof for two numbers is one line: (√a − √b)² is a square, so it cannot be negative, and expanding it gives exactly the inequality. Cauchy's forward–backward induction (recorded as the alternative route) stretches the same fact to any number of terms.",
 "formal_statement": "∀ (a b : ℝ), 0 ≤ a → 0 ≤ b → Real.sqrt (a * b) ≤ (a + b) / 2",
 "definitions": [
  {
   "term": "arithmetic mean",
   "definition": "The sum of a list of numbers divided by how many there are: (x₁ + … + xₙ)/n. For two numbers, (a + b)/2.",
   "source_id": "MN-SRC-000041"
  },
  {
   "term": "geometric mean",
   "definition": "For non-negative numbers, the nth root of their product: ⁿ√(x₁···xₙ). For two numbers, √(ab).",
   "source_id": "MN-SRC-000041"
  },
  {
   "term": "equality case",
   "definition": "The two means are equal if and only if every number in the list is the same; for two numbers, equality holds exactly when a = b.",
   "source_id": "MN-SRC-000042"
  }
 ],
 "assumptions": [
  "a ≥ 0 and b ≥ 0 (the geometric mean is only defined for non-negative numbers)"
 ],
 "difficulty": "elementary",
 "level": 2,
 "author": [
  "MN-CON-000015"
 ],
 "author_note": "The two-variable case is implicit in Euclid's Elements, Book V, Proposition 25 (Wikipedia). The general inequality's classical proof is Augustin-Louis Cauchy's forward–backward induction, in his Cours d'analyse (1821, Note II, Theorem 17, pp. 457–459 — Wikipedia; Brilliant states the proof as Cauchy's). No single inventor of the two-variable inequality is claimed.",
 "date": "1821 (Cauchy's general proof); two-variable case implicit in Euclid, Elements V.25",
 "publication_reference": [
  "MN-SRC-000041",
  "MN-SRC-000042"
 ],
 "source_url": [
  "https://en.wikipedia.org/wiki/Inequality_of_arithmetic_and_geometric_means",
  "https://brilliant.org/wiki/arithmetic-mean-geometric-mean/"
 ],
 "formalisation_status": "formalised_and_verified",
 "verification_status": "verified",
 "human_review_status": "unreviewed",
 "status": "PROVED",
 "status_sources": [
  "MN-SRC-000041",
  "MN-SRC-000042",
  "MN-SRC-000008"
 ],
 "status_sources_note": "PROVED rests on the Wikipedia article (statement, the square proof, Euclid V.25 and Cauchy 1821) and the Brilliant exposition (statement, the (√x − √y)² ≥ 0 proof and Cauchy's forward–backward induction), plus the Mathlib formalisation — three sources from three distinct parties. The Two-Person, Two-Source Rule needs two; this record has three.",
 "prerequisites": [],
 "dependents": [],
 "field": "Algebra & series",
 "technique_main": "A square is non-negative — (√a − √b)² ≥ 0 expands to the inequality (Cauchy's forward–backward induction to n variables is recorded as an independent route)",
 "badges": [
  "human",
  "repro"
 ],
 "badgeLabels": [
  "Human-discovered",
  "Independently reproduced"
 ],
 "checkTag": "lean",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-06",
   "by": "MN-AGT-000001",
   "reason": "Cycle 20: admitted (Wave 2 Batch 2, AM–GM Inequality) — two-variable case implicit in Euclid V.25; Cauchy's general proof 1821.",
   "changes": "Created."
  }
 ],
 "levels": {
  "0": {
   "objectives": [
    "See that the average of two positive numbers is never below their geometric mean",
    "Feel the equality case: the gap vanishes exactly when the numbers match"
   ],
   "steps": [
    {
     "title": "Two kinds of average",
     "body": "For 4 and 9: the ordinary average is 6.5; the geometric mean √(4×9) = 6. The ordinary average wins.",
     "why": "The theorem says this always happens for non-negative numbers."
    },
    {
     "title": "The gap is a square",
     "body": "The difference between the averages is half of (√a − √b)² — a square, so it can never be negative.",
     "why": "Squares are never negative: that single fact is the whole proof in embryo."
    },
    {
     "title": "When are they equal?",
     "body": "Exactly when √a = √b, i.e. when a = b. Otherwise the arithmetic mean is strictly bigger.",
     "why": "Equality holds precisely for equal inputs."
    }
   ],
   "misconceptions": "Applying the inequality to negative numbers (square roots of negatives are not real, and the statement is for a, b ≥ 0), or reversing the mean chain: the order is harmonic ≤ geometric ≤ arithmetic ≤ quadratic (RMS).",
   "provenance": "authored from plain + main proof (Cycle 20 WS-C)"
  },
  "1": {
   "objectives": [
    "Prove √(ab) ≤ (a+b)/2 from (√a − √b)² ≥ 0",
    "Determine the equality case"
   ],
   "steps": [
    {
     "title": "Start from a square",
     "body": "For a, b ≥ 0, (√a − √b)² ≥ 0, since every square of a real number is non-negative.",
     "why": "One non-negativity fact drives everything."
    },
    {
     "title": "Expand",
     "body": "(√a − √b)² = a − 2√(ab) + b ≥ 0, so a + b ≥ 2√(ab).",
     "why": "Expanding converts the square into the two means."
    },
    {
     "title": "Divide by 2",
     "body": "(a + b)/2 ≥ √(ab): the arithmetic mean is at least the geometric mean. ∎",
     "why": "Dividing by 2 puts both sides in mean form."
    },
    {
     "title": "Equality case",
     "body": "Equality holds iff (√a − √b)² = 0 iff √a = √b iff a = b.",
     "why": "The square vanishes exactly when its base does."
    }
   ],
   "misconceptions": "Forgetting the hypothesis a, b ≥ 0, or claiming equality can hold for distinct a, b.",
   "provenance": "authored from main proof (Cycle 20 WS-C)"
  },
  "2": {
   "objectives": [
    "Prove AM–GM for two non-negative reals via the square (√a − √b)²",
    "Characterise equality exactly"
   ],
   "steps": [
    {
     "title": "Where this proof sits",
     "body": "Logical ancestry: Definition — arithmetic and geometric means for a, b ≥ 0 → Squares of reals are non-negative → Expansion of (√a − √b)² → Theorem — √(ab) ≤ (a+b)/2 with equality iff a = b.",
     "why": "The proof rests on a single order fact about ℝ: squares are non-negative."
    },
    {
     "title": "Step 1",
     "body": "Let a, b ≥ 0. Then √a, √b are real and (√a − √b)² ≥ 0.",
     "why": "Non-negativity of squares is the only inequality input."
    },
    {
     "title": "Step 2",
     "body": "Expanding: a − 2√a√b + b ≥ 0. Since √a√b = √(ab) for a, b ≥ 0, this gives a + b ≥ 2√(ab), i.e. (a+b)/2 ≥ √(ab). ∎",
     "why": "The cross term of the square is exactly twice the geometric mean."
    },
    {
     "title": "Step 3",
     "body": "Equality holds iff (√a − √b)² = 0 iff √a = √b iff a = b.",
     "why": "A square is zero iff its base is zero."
    }
   ],
   "misconceptions": "Dropping the non-negativity hypothesis, or misstating the mean chain (the correct order is HM ≤ GM ≤ AM ≤ RMS).",
   "provenance": "authored from Cycle 20 admission brief ((√a−√b)² ≥ 0); no prior model record"
  }
 },
 "challenge_log": {
  "log_status": "open",
  "independent_human_reviews": 0,
  "open_critical_challenges": 0,
  "entries": []
 },
 "computational_checks": {
  "status": "pass",
  "summary": "Checked 65,536 pairs of fractions: the average of two numbers is never less than the square root of their product, with equality only when the two numbers are equal.",
  "detail": "Exact rational grid: a,b ranging over all 256 distinct fractions p/q with 0<=p<=20, 1<=q<=20 (65,536 ordered pairs, including 0). Verified (a+b)^2 >= 4ab exactly for every pair; equality holds exactly on the 256 diagonal pairs a=b and is strict otherwise. A floating-point cross-check sqrt(ab) <= (a+b)/2 (tolerance 1e-12) agreed on the same grid.",
  "note": "Exact arithmetic (fractions). Tested the squared form (a+b)^2 >= 4ab, which for a,b >= 0 is equivalent to sqrt(ab) <= (a+b)/2 because both sides are non-negative and squaring preserves order; a floating-point square-root cross-check (tolerance 1e-12) agreed on the same grid. Finite instance test — not a proof.",
  "run_sha256": "1ef931d8b260c5950ed20586bfff5e3fb839aaf1c91647195b20f43d839330f2",
  "script_sha256": "3a79ee5bbe90089134bbda7b3fc18bf8a824df08e5299c07ee953b0a0f0870fe"
 }
}
````

#### MN-THM-000016

````json
{
 "id": "MN-THM-000016",
 "legacy_id": "ivt",
 "discipline": "analysis",
 "title": "Intermediate Value Theorem",
 "informal_statement": "If f is continuous on the closed interval [a, b] and s lies between f(a) and f(b), then there is a point c in [a, b] with f(c) = s: a continuous function on an interval takes every value between its endpoint values — its image contains the whole interval [f(a), f(b)] (for f(a) ≤ f(b)). In particular (Bolzano's theorem), if f(a) and f(b) have opposite signs, f has a root in (a, b).",
 "plain": "Draw the graph of a continuous function from a to b without lifting your pen. If it starts at height 3 and ends at height 5, it must pass through height 4 somewhere — and through every height in between. There is no way to jump over a value: jumping is exactly what continuity forbids. The theorem looks obvious from a picture, but the picture smuggles in something deep about the real numbers: they have no gaps. Over the rationals the theorem fails (x² goes from 0 to 4 without ever equalling 2), so the real content of the proof is completeness — the supremum of the points still below the target height is itself a point where the function equals the target.",
 "formal_statement": "∀ {a b : ℝ} (hab : a ≤ b) {f : ℝ → ℝ}, ContinuousOn f (Set.Icc a b) → Set.Icc (f a) (f b) ⊆ f '' Set.Icc a b",
 "definitions": [
  {
   "term": "continuous function",
   "definition": "A function with no jumps: small changes in the input give small changes in the output, at every point of the interval (including the endpoints, from inside the interval).",
   "source_id": "MN-SRC-000043"
  },
  {
   "term": "completeness of the real numbers",
   "definition": "The real numbers have no gaps: every non-empty set of reals that is bounded above has a least upper bound (supremum). The theorem depends on, and is equivalent to, this completeness.",
   "source_id": "MN-SRC-000043"
  },
  {
   "term": "supremum",
   "definition": "The least upper bound of a set S: the smallest number greater than or equal to every member of S. In the main proof, c = sup{x ∈ [a,b] : f(x) < s} is the crossing point.",
   "source_id": "MN-SRC-000044"
  }
 ],
 "assumptions": [
  "f is continuous on the whole closed interval [a, b] (continuity at the endpoints included)",
  "a ≤ b"
 ],
 "difficulty": "intermediate",
 "level": 4,
 "author": [
  "MN-CON-000016"
 ],
 "author_note": "Bernard Bolzano first proved the theorem in 1817 (Wikipedia: 'The theorem was first proved by Bernard Bolzano in 1817'; UCLA notes: 'the classical result dating back to B. Bolzano in 1817 (although attributions to K. Weierstrass are made as well)'). His Rein analytischer Beweis (Gottlieb Haase, Prague, 1817) is the primary source (MN-SRC-000045): between any two values giving opposite-sign results lies a real root.",
 "date": "1817",
 "publication_reference": [
  "MN-SRC-000045",
  "MN-SRC-000044"
 ],
 "source_url": [
  "https://dml.cz/handle/10338.dmlcz/400016",
  "https://www.math.ucla.edu/~biskup/131bh.1.26s/PDFs/ch26.pdf"
 ],
 "formalisation_status": "formalised_and_verified",
 "verification_status": "verified",
 "human_review_status": "unreviewed",
 "status": "PROVED",
 "status_sources": [
  "MN-SRC-000045",
  "MN-SRC-000044",
  "MN-SRC-000043",
  "MN-SRC-000008"
 ],
 "status_sources_note": "PROVED rests on Bolzano's 1817 primary source (the opposite-sign root theorem in his own title), a modern university treatment (UCLA MATH 131BH Ch. 26 — Theorem 26.1 with both the supremum and bisection proofs), the Wikipedia article (statement, completeness dependence, supremum proof), and the Mathlib formalisation — four sources from four distinct parties. The Two-Person, Two-Source Rule needs two; this record has four.",
 "prerequisites": [],
 "dependents": [],
 "field": "Analysis",
 "technique_main": "Supremum argument — c = sup{x : f(x) < s} exists by completeness, and continuity forces f(c) = s (bisection is recorded as an independent route)",
 "badges": [
  "human",
  "repro"
 ],
 "badgeLabels": [
  "Human-discovered",
  "Independently reproduced"
 ],
 "checkTag": "lean",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-06",
   "by": "MN-AGT-000001",
   "reason": "Cycle 20: admitted (Wave 2 Batch 2, Intermediate Value Theorem) — Bolzano, 1817.",
   "changes": "Created."
  }
 ],
 "levels": {
  "0": {
   "objectives": [
    "See a continuous curve cannot jump over a height",
    "Feel the bisection idea: trap the crossing in ever-smaller intervals"
   ],
   "steps": [
    {
     "title": "No jumps allowed",
     "body": "Draw a curve from height 1 to height 5 without lifting your pen. Somewhere it must pass through height 3 — it cannot jump over it.",
     "why": "Continuity is exactly 'no jumps': the pen never leaves the page."
    },
    {
     "title": "Halve the trap",
     "body": "Check the midpoint's height. If it is below 3, the crossing is in the right half; if above, in the left half. Repeat: the interval trapping the crossing halves each time.",
     "why": "Bisection keeps the target height bracketed between a low point and a high point."
    },
    {
     "title": "The trap closes on a point",
     "body": "The intervals shrink to a single point c, and continuity forces the curve's height at c to be exactly 3.",
     "why": "The crossing point is where the shrinking trap closes."
    }
   ],
   "misconceptions": "Thinking the IVT 'finds' or constructs the root (it proves existence, not a formula), that it works for discontinuous functions, or that the crossing point is unique (a curve can cross many times).",
   "provenance": "authored from plain + main proof (Cycle 20 WS-C)"
  },
  "1": {
   "objectives": [
    "Prove the IVT via the least upper bound of the 'below' set",
    "Explain where completeness of ℝ enters"
   ],
   "steps": [
    {
     "title": "Set up",
     "body": "Let f be continuous on [a, b] with f(a) ≤ y ≤ f(b). Let S = {x ∈ [a, b] : f(x) ≤ y} and c = sup S (the least upper bound; it exists by completeness of ℝ).",
     "why": "c is the last point where f is still at or below y — intuitively, the crossing."
    },
    {
     "title": "f(c) cannot exceed y",
     "body": "If f(c) > y, continuity gives a whole interval left of c where f > y, so points of S stay below c − δ — contradicting c being the least upper bound.",
     "why": "Continuity spreads the value f(c) > y to a neighbourhood, pushing sup(S) down."
    },
    {
     "title": "f(c) cannot be below y",
     "body": "If f(c) < y then c < b (since f(b) ≥ y), and continuity gives points right of c with f < y, i.e. points of S beyond c — contradicting c being an upper bound.",
     "why": "Continuity spreads f(c) < y rightwards, breaking the upper bound."
    },
    {
     "title": "Conclusion",
     "body": "Both alternatives fail, so f(c) = y: the intermediate value y is attained. ∎",
     "why": "Completeness supplied c; continuity pinned its value."
    }
   ],
   "misconceptions": "Believing the IVT needs no completeness (over ℚ it fails: x² − 2 changes sign on ℚ ∩ [1, 2] with no rational root), or that it gives uniqueness.",
   "provenance": "authored from main proof (Cycle 20 WS-C)"
  },
  "2": {
   "objectives": [
    "Prove the IVT rigorously from completeness (existence of suprema) and ε–δ continuity",
    "Locate exactly where each hypothesis is used"
   ],
   "steps": [
    {
     "title": "Where this proof sits",
     "body": "Logical ancestry: Definitions — continuity and completeness (least upper bound property) → The set S = {x ∈ [a,b] : f(x) ≤ y} and c = sup S → Two ε–δ exclusions (f(c) > y and f(c) < y both impossible) → Theorem — every intermediate value is attained.",
     "why": "Completeness of ℝ provides the candidate point c; continuity alone cannot."
    },
    {
     "title": "Step 1",
     "body": "Let f : [a,b] → ℝ be continuous, f(a) ≤ y ≤ f(b). Set S = {x ∈ [a,b] : f(x) ≤ y}. S is non-empty (a ∈ S) and bounded above by b, so by completeness c := sup S exists and c ∈ [a,b].",
     "why": "The least-upper-bound property of ℝ is what makes c available."
    },
    {
     "title": "Step 2",
     "body": "Suppose f(c) > y. Let ε = f(c) − y > 0. By continuity at c there is δ > 0 with f(x) > y for all x ∈ [a,b] with |x − c| < δ. Then no point of S lies in (c − δ, c], so sup S ≤ c − δ < c (or S ∩ (c−δ, c] = ∅ forces a smaller upper bound), contradicting c = sup S. Hence f(c) ≤ y.",
     "why": "Continuity turns the strict inequality f(c) > y into a whole excluded interval, contradicting leastness of the upper bound."
    },
    {
     "title": "Step 3",
     "body": "Suppose f(c) < y. Then c ≠ b (as f(b) ≥ y), so c < b. Let ε = y − f(c) > 0; continuity gives δ > 0 with f(x) < y for x ∈ [a,b], |x − c| < δ. Points x with c < x < min(b, c + δ) lie in S, contradicting c being an upper bound of S. Hence f(c) ≥ y. Combined with Step 2, f(c) = y. ∎",
     "why": "Continuity turns f(c) < y into points of S beyond c, contradicting c being an upper bound at all."
    }
   ],
   "misconceptions": "Assuming the IVT constructs the root or gives uniqueness; assuming it holds over ℚ (it fails there — completeness is essential); applying it to discontinuous f.",
   "provenance": "authored from Cycle 20 admission brief (sup proof + bisection intuition); no prior model record"
  }
 },
 "challenge_log": {
  "log_status": "open",
  "independent_human_reviews": 0,
  "open_critical_challenges": 0,
  "entries": []
 },
 "computational_checks": {
  "status": "pass",
  "summary": "Used bisection (repeatedly halving the interval) on three example functions: each time it narrowed in on a point where the function crosses the target value, with the sign change holding at every step.",
  "detail": "Exact rational bisection (80 iterations, exact sign tests, sign change asserted at every step, final width exactly (b-a)/2^80): x^2-2 on [0,2] brackets sqrt(2) with lo^2<2<hi^2; x^3-x-1 on [1,2] brackets its root. Floating-point bisection: cos(x)-x on [0,1], 51 iterations to final float bracket [0.7390851332151607, 0.7390851332151607] (width 0.000e+00, <=1e-15; the bracket collapses to the float fixed point where cos(x)==x exactly in double precision), |f(mid)|=0.000e+00 (<1e-12). Discrimination control: the discontinuous jump function (-1 below 1/2, +1 at/above 1/2) keeps its sign change under bisection yet never equals 0 — continuity is essential, which is why these instances test IVT but cannot prove it.",
  "note": "Exact rational bisection for x^2-2 and x^3-x-1; floating-point bisection for cos(x)-x. Instance testing only: the theorem's proof rests on completeness of the real numbers (L1-L3); L5 tests instances and does not prove the theorem.",
  "run_sha256": "1ef931d8b260c5950ed20586bfff5e3fb839aaf1c91647195b20f43d839330f2",
  "script_sha256": "3a79ee5bbe90089134bbda7b3fc18bf8a824df08e5299c07ee953b0a0f0870fe"
 }
}
````

### 3.2 Proofs MN-PRF-000023..28

#### MN-PRF-000023

````json
{
 "id": "MN-PRF-000023",
 "theorem_id": "MN-THM-000014",
 "title": "Oresme's grouping proof — the main proof",
 "route_class": "main",
 "proof": [
  "<strong>Group the terms in doubling blocks.</strong> Write the series as 1 + 1/2 + (1/3 + 1/4) + (1/5 + 1/6 + 1/7 + 1/8) + (1/9 + … + 1/16) + … — after the first two terms, blocks of 2, 4, 8, 16, … terms, each block ending at a power of two.",
  "<strong>Every block is worth more than a half.</strong> In a block of 2^k terms ending at 1/2^{k+1}, every term is at least the block's smallest term, 1/2^{k+1} — so the block sums to at least 2^k × 1/2^{k+1} = 1/2. Check the first blocks: 1/3 + 1/4 > 1/4 + 1/4 = 1/2; 1/5 + … + 1/8 > 4 × 1/8 = 1/2.",
  "<strong>So the partial sums outgrow every bound.</strong> After k blocks the partial sum is at least 1 + k/2: S_{2^k} ≥ 1 + k/2 for every positive integer k. The bound is proved block by block — each new block adds another half — which is an induction on the number of blocks.",
  "<strong>Therefore the series diverges.</strong> A convergent series would have bounded partial sums; these exceed 1 + k/2 for every k, so they are unbounded. The terms 1/n tend to 0, but the total does not settle — shrinking terms are necessary for convergence, never sufficient."
 ],
 "mistakes": "The classic mistake is concluding convergence from 1/n → 0: terms tending to zero is necessary for a series to converge, not sufficient — this series is the standard counterexample. A subtler slip is bounding a block by its largest term (which bounds nothing from below); the block bound must use the smallest term, and the count of terms must double exactly as fast as the terms halve.",
 "technique": "block grouping / comparison (Oresme)",
 "author": [
  "MN-CON-000014"
 ],
 "author_note": "Nicole Oresme's proof, c. 1350 — 'the original proof given by Nicole Oresme in around 1350' (Wikipedia), 'considered to be a high point of medieval mathematics'. MathWorld gives the same block form (2, 4, 8, 16, … terms, each block > 1/2) and notes the result was mislaid and reproved in the 17th century.",
 "date": "c. 1350",
 "publication_reference": [
  "MN-SRC-000038",
  "MN-SRC-000040"
 ],
 "source_url": [
  "https://en.wikipedia.org/wiki/Zeta(1)",
  "https://mathworld.wolfram.com/HarmonicSeries.html"
 ],
 "formalisation": "MN-FML-000015",
 "verification_status": "verified",
 "human_review_status": "unreviewed",
 "status": "PROVED",
 "evidence": {
  "established_proof_in_literature": {
   "value": "present",
   "evidence_ref": "MN-SRC-000038",
   "note": "Wikipedia 'Harmonic series (mathematics)', Comparison test: replacing each denominator by the next power of two gives 1 + 1/2 + 1/2 + 1/2 + …, and 'for every positive integer k, ∑_{n=1}^{2^k} 1/n ≥ 1 + k/2. This is the original proof given by Nicole Oresme in around 1350.' MathWorld states the same block proof."
  },
  "peer_reviewed_publication": {
   "value": "absent",
   "evidence_ref": null,
   "note": "Oresme's 14th-century proof predates the modern peer-review system by centuries, and this record's verified sources are an encyclopedia article, a textbook and MathWorld — no peer-reviewed journal publication is claimed. Its authority is the literature record itself."
  },
  "formal_lean_verification": {
   "value": "present",
   "evidence_ref": "MN-VRF-000016",
   "note": "Formalised in Mathlib as Real.not_summable_one_div_natCast (Mathlib/Analysis/PSeries.lean:355: ¬Summable (fun n => 1 / n : ℕ → ℝ)). Local MATHNET replay: VerifyClassics.lean type-checked it against the Mathlib v4.36.0 pre-built cache, exit 0, standard axioms only; upstream proofs not recompiled from source. Separate from the core-Lean demonstration run shown in the Lean Centre."
  },
  "independent_reproduction": {
   "value": "present",
   "evidence_ref": "MN-PRF-000024",
   "note": "The integral-comparison proof (MN-PRF-000024) reaches divergence by a genuinely different route — area under y = 1/x instead of term grouping — documented independently by OpenStax (MN-SRC-000039). (No independent re-run of MATHNET's own Lean check exists yet — backlog MN-BL-11.)"
  },
  "ai_contribution": {
   "value": "absent",
   "evidence_ref": null,
   "note": "None in the discovery — the proof is Oresme's, c. 1350. AI formalisation of a classic like this would be translation work, not a new discovery, and none is claimed here."
  }
 },
 "ai_contribution": {
  "ai_discovery": {
   "value": "none",
   "agent_id": null,
   "evidence_ref": null,
   "note": "Absent — human discovery, c. 1350."
  },
  "ai_formalisation": {
   "value": "none",
   "agent_id": null,
   "evidence_ref": null,
   "note": "Formalised versions exist in Lean/Mathlib — translation of an existing result, not a new discovery."
  },
  "ai_verification": {
   "value": "evidenced",
   "agent_id": "MN-AGT-000001",
   "evidence_ref": "MN-VRF-000016",
   "note": "The local MATHNET Lean replay (VerifyClassics.lean, 6 Dec 2026) was executed by a Muse AI subagent (Banzai) — an AI-run check of existing Mathlib formalisations, not an AI discovery and not an independent human review."
  }
 },
 "ancestry_logical": [
  {
   "title": "Definition — induction",
   "kind": "concept",
   "concept_id": "c-induct",
   "desc": "The block bound S_{2^k} ≥ 1 + k/2 is established for every k by adding one block at a time: each doubling block contributes at least another 1/2."
  },
  {
   "title": "Partial sums",
   "kind": "text",
   "desc": "H_N = 1 + 1/2 + … + 1/N. The series converges exactly when these partial sums stay bounded and settle."
  },
  {
   "title": "The block bound",
   "kind": "text",
   "desc": "A block of 2^k terms ending at 1/2^{k+1} has every term ≥ 1/2^{k+1}, so it sums to at least 2^k × 1/2^{k+1} = 1/2."
  },
  {
   "title": "Infinitely many halves",
   "kind": "text",
   "desc": "There are infinitely many blocks, so S_{2^k} ≥ 1 + k/2 for every k — the partial sums exceed every bound."
  },
  {
   "title": "Theorem — harmonic series diverges",
   "kind": "theorem",
   "theorem_id": "MN-THM-000014",
   "desc": "The conclusion: ∑ 1/n has no finite sum, although 1/n → 0."
  }
 ],
 "ancestry_historical": [
  {
   "when": "c. 1350",
   "title": "Oresme's grouping proof",
   "desc": "Nicole Oresme proves divergence by grouping terms in doubling blocks, each worth more than 1/2 — a precursor of the Cauchy condensation test. The achievement fell into obscurity (Wikipedia; MathWorld: 'mislaid for several centuries')."
  },
  {
   "when": "1647",
   "title": "Mengoli reproves it",
   "desc": "Pietro Mengoli proves the divergence again (MathWorld, citing Derbyshire 2004)."
  },
  {
   "when": "1687",
   "title": "The Bernoullis reprove it",
   "desc": "Johann Bernoulli (1687) and Jakob Bernoulli shortly thereafter give further proofs (MathWorld); Wikipedia notes Jacob Bernoulli credited his brother Johann."
  }
 ],
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-06",
   "by": "MN-AGT-000001",
   "reason": "Cycle 20: admitted with Divergence of the Harmonic Series (MN-THM-000014).",
   "changes": "Created."
  }
 ]
}
````

#### MN-PRF-000024

````json
{
 "id": "MN-PRF-000024",
 "theorem_id": "MN-THM-000014",
 "title": "The integral-comparison proof",
 "route_class": "independent_route",
 "proof": [
  "<strong>Draw the rectangles.</strong> Stand a rectangle of width 1 and height 1/n over each interval [n, n+1]. The rectangles' total area is exactly the harmonic series: 1 + 1/2 + 1/3 + ….",
  "<strong>The rectangles cover the curve.</strong> The curve y = 1/x is decreasing, so on [n, n+1] it lies below the rectangle of height 1/n. Hence the partial sum beats the area under the curve: S_k = ∑_{n=1}^k 1/n > ∫_1^{k+1} dx/x.",
  "<strong>The area is a logarithm.</strong> ∫_1^{k+1} dx/x = ln(k+1), and ln(k+1) → ∞ as k → ∞. So S_k > ln(k+1) for every k.",
  "<strong>Therefore the series diverges.</strong> The partial sums are unbounded — they outgrow ln(k+1) — so {S_k} diverges and with it ∑ 1/n. This is the integral test applied to f(x) = 1/x: ∫_1^∞ dx/x = ∞."
 ],
 "mistakes": "The slip to avoid is claiming the integral EQUALS the series: the integral test compares convergence, not values — S_k and ln(k+1) differ (by an amount approaching the Euler–Mascheroni constant γ ≈ 0.577). Only the inequality S_k > ln(k+1) is needed, and only in that direction: rectangles must overhang the curve (left endpoints), not sit under it.",
 "technique": "integral comparison (area under 1/x)",
 "author": "unknown",
 "author_note": "Standard calculus argument (the integral test); documented in OpenStax Calculus §9.3 and Wikipedia's Integral test section. No single traceable author is claimed for this route.",
 "date": "unknown",
 "publication_reference": [
  "MN-SRC-000039"
 ],
 "source_url": [
  "https://math.libretexts.org/Bookshelves/Calculus/Calculus_(OpenStax)/09:_Sequences_and_Series/9.03:_The_Divergence_and_Integral_Tests"
 ],
 "formalisation": null,
 "verification_status": "not_attempted",
 "human_review_status": "unreviewed",
 "status": "PROVED",
 "evidence": {
  "established_proof_in_literature": {
   "value": "present",
   "evidence_ref": "MN-SRC-000039",
   "note": "OpenStax Calculus §9.3: 'S_k = ∑_{n=1}^k 1/n > ∫_1^{k+1} dx/x = ln(k+1) … the sequence of partial sums {S_k} is unbounded. Therefore, {S_k} diverges, and, consequently, the series ∑ 1/n also diverges.'"
  },
  "peer_reviewed_publication": {
   "value": "absent",
   "evidence_ref": null,
   "note": "Textbook literature, not a journal publication."
  },
  "formal_lean_verification": {
   "value": "absent",
   "evidence_ref": null,
   "note": "No separate formalisation of this route is recorded; the theorem's formal verification is recorded on the main proof (MN-PRF-000023) via MN-VRF-000016."
  },
  "independent_reproduction": {
   "value": "present",
   "evidence_ref": "MN-PRF-000023",
   "note": "Independent of Oresme's grouping route: continuous area comparison instead of discrete term blocks. Two routes with different logical foundations — one arithmetic, one geometric/analytic."
  },
  "ai_contribution": {
   "value": "absent",
   "evidence_ref": null,
   "note": "None."
  }
 },
 "ai_contribution": {
  "ai_discovery": {
   "value": "none",
   "agent_id": null,
   "evidence_ref": null,
   "note": "Absent."
  },
  "ai_formalisation": {
   "value": "none",
   "agent_id": null,
   "evidence_ref": null,
   "note": "None recorded."
  },
  "ai_verification": {
   "value": "none",
   "agent_id": null,
   "evidence_ref": null,
   "note": "None recorded."
  }
 },
 "ancestry_logical": [
  {
   "title": "Rectangles for the terms",
   "kind": "text",
   "desc": "Each term 1/n is the area of a unit-width rectangle of height 1/n over [n, n+1]; the series is the total rectangle area."
  },
  {
   "title": "Rectangles cover the curve",
   "kind": "text",
   "desc": "y = 1/x decreases, so each rectangle contains the curve segment beneath it: S_k > ∫_1^{k+1} dx/x."
  },
  {
   "title": "The integral is ln(k+1)",
   "kind": "text",
   "desc": "∫_1^{k+1} dx/x = ln(k+1) → ∞, so the partial sums are unbounded."
  },
  {
   "title": "Theorem — harmonic series diverges",
   "kind": "theorem",
   "theorem_id": "MN-THM-000014",
   "desc": "The conclusion: ∑ 1/n diverges (the integral test: ∫_1^∞ dx/x = ∞)."
  }
 ],
 "ancestry_historical": [
  {
   "when": "unknown",
   "title": "The integral-comparison proof",
   "desc": "Standard calculus proof via the integral test, comparing the series with ∫_1^∞ dx/x = ∞. Date of first use unknown; documented in OpenStax Calculus §9.3 and Wikipedia."
  }
 ],
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-06",
   "by": "MN-AGT-000001",
   "reason": "Cycle 20: admitted with Divergence of the Harmonic Series (MN-THM-000014) as an independent route.",
   "changes": "Created."
  }
 ]
}
````

#### MN-PRF-000025

````json
{
 "id": "MN-PRF-000025",
 "theorem_id": "MN-THM-000015",
 "title": "The square proof — the main proof",
 "route_class": "main",
 "proof": [
  "<strong>A square cannot be negative.</strong> For non-negative a and b, √a and √b are real numbers, so (√a − √b)² ≥ 0 — the square of a real number is always non-negative.",
  "<strong>Expand the square.</strong> (√a − √b)² = (√a)² − 2√a√b + (√b)² = a − 2√(ab) + b, using √a√b = √(ab) for non-negative a, b.",
  "<strong>Rearrange.</strong> a − 2√(ab) + b ≥ 0 gives a + b ≥ 2√(ab), and dividing by 2: (a + b)/2 ≥ √(ab) — the arithmetic mean is at least the geometric mean.",
  "<strong>Equality exactly when a = b.</strong> Equality needs (√a − √b)² = 0, i.e. √a = √b, i.e. a = b. Geometrically: of all rectangles with a given area, only the square has the smallest perimeter."
 ],
 "mistakes": "Two slips to avoid: applying the inequality to negative numbers (the geometric mean √(ab) is not a real mean when a or b is negative — the hypothesis a, b ≥ 0 is load-bearing, and √a√b = √(ab) needs it too); and claiming equality whenever the product is fixed — equality holds only at a = b, which is exactly where (√a − √b)² vanishes.",
 "technique": "non-negativity of a square",
 "author": "unknown",
 "author_note": "The two-variable proof is elementary and standard; Wikipedia derives it from '(x+y)² ≥ 4xy' via the non-negativity of (x−y)², and Brilliant from '(√x − √y)² ≥ 0'. The simplest case is implicit in Euclid's Elements V.25 (Wikipedia). No single traceable author is claimed for the two-variable proof; Cauchy's 1821 induction proof of the general case is recorded as MN-PRF-000026.",
 "date": "unknown",
 "publication_reference": [
  "MN-SRC-000041",
  "MN-SRC-000042"
 ],
 "source_url": [
  "https://en.wikipedia.org/wiki/Inequality_of_arithmetic_and_geometric_means",
  "https://brilliant.org/wiki/arithmetic-mean-geometric-mean/"
 ],
 "formalisation": "MN-FML-000016",
 "verification_status": "verified",
 "human_review_status": "unreviewed",
 "status": "PROVED",
 "evidence": {
  "established_proof_in_literature": {
   "value": "present",
   "evidence_ref": "MN-SRC-000041",
   "note": "Wikipedia 'Inequality of arithmetic and geometric means': 'The simplest non-trivial case is for two non-negative numbers x and y, that is, (x+y)/2 ≥ √(xy) with equality if and only if x = y. This follows from the fact that the square of a real number is always non-negative' — 0 ≤ (x−y)² = (x+y)² − 4xy, then take square roots and divide by 2. Brilliant gives the same proof as (√x − √y)² ≥ 0."
  },
  "peer_reviewed_publication": {
   "value": "absent",
   "evidence_ref": null,
   "note": "Cauchy's Cours d'analyse (1821) gave the general proof, but it is a book predating the modern peer-review system and is not among this record's verified sources as a journal publication; the record cites an encyclopedia article and the Brilliant exposition, so no peer-reviewed journal publication is claimed. Its authority is the literature record itself."
  },
  "formal_lean_verification": {
   "value": "present",
   "evidence_ref": "MN-VRF-000017",
   "note": "Formalised in Mathlib as Real.geom_mean_le_arith_mean2_weighted (Mathlib/Analysis/MeanInequalities.lean:389: p₁^w₁ · p₂^w₂ ≤ w₁p₁ + w₂p₂). The VerifyClassics example proves the classical form √(ab) ≤ (a+b)/2 from it at weights 1/2, 1/2 via Real.sqrt_eq_rpow and Real.mul_rpow. Local MATHNET replay: type-checked against the Mathlib v4.36.0 pre-built cache, exit 0, standard axioms only; upstream proofs not recompiled from source."
  },
  "independent_reproduction": {
   "value": "present",
   "evidence_ref": "MN-PRF-000026",
   "note": "Cauchy's forward–backward induction (MN-PRF-000026) proves the general n-variable inequality by a genuinely different route — induction on the number of variables, with no appeal to (√a − √b)² beyond the base case — documented by Brilliant (MN-SRC-000042) and Wikipedia (MN-SRC-000041). (No independent re-run of MATHNET's own Lean check exists yet — backlog MN-BL-11.)"
  },
  "ai_contribution": {
   "value": "absent",
   "evidence_ref": null,
   "note": "None in the discovery — the two-variable case is implicit in Euclid (Elements V.25) and the general proof is Cauchy's (1821). AI formalisation of a classic like this would be translation work, not a new discovery, and none is claimed here."
  }
 },
 "ai_contribution": {
  "ai_discovery": {
   "value": "none",
   "agent_id": null,
   "evidence_ref": null,
   "note": "Absent — human discovery (Euclid V.25 implicit; Cauchy 1821)."
  },
  "ai_formalisation": {
   "value": "none",
   "agent_id": null,
   "evidence_ref": null,
   "note": "Formalised versions exist in Lean/Mathlib — translation of an existing result, not a new discovery."
  },
  "ai_verification": {
   "value": "evidenced",
   "agent_id": "MN-AGT-000001",
   "evidence_ref": "MN-VRF-000017",
   "note": "The local MATHNET Lean replay (VerifyClassics.lean, 6 Dec 2026) was executed by a Muse AI subagent (Banzai) — an AI-run check of existing Mathlib formalisations, not an AI discovery and not an independent human review."
  }
 },
 "ancestry_logical": [
  {
   "title": "Squares are non-negative",
   "kind": "text",
   "desc": "For any real number t, t² ≥ 0. Applied to t = √a − √b (real because a, b ≥ 0)."
  },
  {
   "title": "Expand (√a − √b)²",
   "kind": "text",
   "desc": "(√a − √b)² = a − 2√(ab) + b, using √a√b = √(ab) for non-negative a, b."
  },
  {
   "title": "Rearrange and halve",
   "kind": "text",
   "desc": "a + b ≥ 2√(ab), so (a + b)/2 ≥ √(ab): arithmetic mean ≥ geometric mean."
  },
  {
   "title": "Equality case",
   "kind": "text",
   "desc": "Equality needs (√a − √b)² = 0, i.e. a = b — the square is the rectangle of least perimeter for its area."
  },
  {
   "title": "Theorem — AM–GM inequality",
   "kind": "theorem",
   "theorem_id": "MN-THM-000015",
   "desc": "The conclusion: √(ab) ≤ (a+b)/2 for a, b ≥ 0, equality iff a = b."
  }
 ],
 "ancestry_historical": [
  {
   "when": "c. 300 BCE",
   "title": "Implicit in Euclid V.25",
   "desc": "The simplest case of the inequality is implicit in Euclid's Elements, Book V, Proposition 25 (Wikipedia)."
  },
  {
   "when": "1821",
   "title": "Cauchy's general proof",
   "desc": "Augustin-Louis Cauchy proves the inequality for any number of terms by forward–backward induction in his Cours d'analyse (Note II, Theorem 17, pp. 457–459) — recorded as the independent route MN-PRF-000026."
  }
 ],
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-06",
   "by": "MN-AGT-000001",
   "reason": "Cycle 20: admitted with the AM–GM Inequality (MN-THM-000015).",
   "changes": "Created."
  }
 ]
}
````

#### MN-PRF-000026

````json
{
 "id": "MN-PRF-000026",
 "theorem_id": "MN-THM-000015",
 "title": "Cauchy's forward–backward induction",
 "route_class": "independent_route",
 "proof": [
  "<strong>Set up the induction that goes both ways.</strong> Let P(n) be AM–GM for n non-negative numbers. Ordinary induction (P(n) ⇒ P(n+1)) is awkward here; Cauchy instead proves three things: P(2) holds; P(n) ⇒ P(2n); and P(n) ⇒ P(n−1).",
  "<strong>Forward: double the variables.</strong> P(2) is the square proof: (x+y)/2 ≥ √(xy). Given P(n), split 2n numbers into two groups of n, apply P(n) to each group's mean, then P(2) to the two means: the overall mean is at least √((group means' product)) ≥ the 2n-th root of the full product. So P(n) ⇒ P(2n), and by repetition P holds for every power of two.",
  "<strong>Backward: step down one.</strong> Given P(n), prove P(n−1): adjoin an nth number equal to the arithmetic mean of the other n−1. The n-number mean then equals that same value, and P(n) rearranges to give P(n−1). So from each power of two the inequality descends to fill every gap below it.",
  "<strong>Every n is covered.</strong> Every positive integer lies between two powers of two: forward induction reaches the higher power, backward induction descends to n itself. Hence (x₁ + … + xₙ)/n ≥ ⁿ√(x₁···xₙ) for every n, with equality iff all xᵢ are equal — in particular the two-variable case √(ab) ≤ (a+b)/2."
 ],
 "mistakes": "The backward step is where this proof is usually fumbled: the adjoined nth value must be the arithmetic mean of the other n−1 numbers (not 1, and not the geometric mean) — only then does the n-variable mean collapse to the (n−1)-variable mean so the inequality can be solved for the product. Skipping the backward step leaves only powers of two proved.",
 "technique": "forward–backward induction (Cauchy)",
 "author": [
  "MN-CON-000015"
 ],
 "author_note": "Augustin-Louis Cauchy's proof, Cours d'analyse (1821), Note II, Theorem 17, pp. 457–459 (Wikipedia: 'It is essentially from Augustin Louis Cauchy and can be found in his Cours d'analyse'; Brilliant: 'We state the proof by Cauchy below', with the P(2) / P(n)⇒P(2n) / P(n)⇒P(n−1) structure).",
 "date": "1821",
 "publication_reference": [
  "MN-SRC-000042",
  "MN-SRC-000041"
 ],
 "source_url": [
  "https://brilliant.org/wiki/arithmetic-mean-geometric-mean/",
  "https://en.wikipedia.org/wiki/Inequality_of_arithmetic_and_geometric_means"
 ],
 "formalisation": null,
 "verification_status": "not_attempted",
 "human_review_status": "unreviewed",
 "status": "PROVED",
 "evidence": {
  "established_proof_in_literature": {
   "value": "present",
   "evidence_ref": "MN-SRC-000042",
   "note": "Brilliant 'Arithmetic Mean - Geometric Mean': 'We state the proof by Cauchy below' — P(2) holds, P(n)⇒P(2n), P(n)⇒P(n−1), 'known as forward-backward induction', with both steps proved in full. Wikipedia's 'Proof by Cauchy using forward–backward induction' section attributes it to Cauchy's Cours d'analyse (1821)."
  },
  "peer_reviewed_publication": {
   "value": "absent",
   "evidence_ref": null,
   "note": "Cauchy's Cours d'analyse (1821) is a book predating the modern peer-review system; the verified sources here are expositions of it, not a peer-reviewed journal publication."
  },
  "formal_lean_verification": {
   "value": "absent",
   "evidence_ref": null,
   "note": "No separate formalisation of this route is recorded; the theorem's formal verification is recorded on the main proof (MN-PRF-000025) via MN-VRF-000017 (the Mathlib weighted declaration in fact generalises this route's conclusion)."
  },
  "independent_reproduction": {
   "value": "present",
   "evidence_ref": "MN-PRF-000025",
   "note": "Independent of the square proof as a route to the general inequality: it inducts on the number of variables (forward to powers of two, backward down the gaps) instead of expanding one square. It proves the stronger n-variable statement, of which the two-variable case is P(2)."
  },
  "ai_contribution": {
   "value": "absent",
   "evidence_ref": null,
   "note": "None."
  }
 },
 "ai_contribution": {
  "ai_discovery": {
   "value": "none",
   "agent_id": null,
   "evidence_ref": null,
   "note": "Absent."
  },
  "ai_formalisation": {
   "value": "none",
   "agent_id": null,
   "evidence_ref": null,
   "note": "None recorded."
  },
  "ai_verification": {
   "value": "none",
   "agent_id": null,
   "evidence_ref": null,
   "note": "None recorded."
  }
 },
 "ancestry_logical": [
  {
   "title": "Definition — induction",
   "kind": "concept",
   "concept_id": "c-induct",
   "desc": "Cauchy's variant: prove P(2), then P(n) ⇒ P(2n) (forward, reaching every power of two) and P(n) ⇒ P(n−1) (backward, filling the gaps)."
  },
  {
   "title": "Forward step P(n) ⇒ P(2n)",
   "kind": "text",
   "desc": "Apply P(n) to each half's mean, then the two-variable case to the two means, to bound the 2n-th root of the full product."
  },
  {
   "title": "Backward step P(n) ⇒ P(n−1)",
   "kind": "text",
   "desc": "Adjoin the arithmetic mean of the n−1 numbers as an nth value; P(n) then rearranges into P(n−1)."
  },
  {
   "title": "Theorem — AM–GM inequality",
   "kind": "theorem",
   "theorem_id": "MN-THM-000015",
   "desc": "The conclusion: AM ≥ GM for every n (hence √(ab) ≤ (a+b)/2), equality iff all numbers equal."
  }
 ],
 "ancestry_historical": [
  {
   "when": "1821",
   "title": "Cauchy's Cours d'analyse proof",
   "desc": "Cauchy proves AM–GM for any number of terms by forward–backward induction (Cours d'analyse, Note II, Theorem 17, pp. 457–459) — still the standard textbook proof of the general case."
  }
 ],
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-06",
   "by": "MN-AGT-000001",
   "reason": "Cycle 20: admitted with the AM–GM Inequality (MN-THM-000015) as an independent route.",
   "changes": "Created."
  }
 ]
}
````

#### MN-PRF-000027

````json
{
 "id": "MN-PRF-000027",
 "theorem_id": "MN-THM-000016",
 "title": "The supremum proof — the main proof",
 "route_class": "main",
 "proof": [
  "<strong>Reduce to one crossing.</strong> Suppose f(a) < s < f(b) (the reversed case is symmetric, applying the argument to −f; the endpoint cases s = f(a) or s = f(b) are immediate). We find c with f(c) = s.",
  "<strong>Collect the points still below the target.</strong> Let S = {x ∈ [a, b] : f(x) < s}. S is non-empty (a ∈ S, since f(a) < s) and bounded above by b.",
  "<strong>Completeness supplies the crossing point.</strong> By completeness of ℝ, c = sup S exists — the least upper bound of S — and c ∈ [a, b]. This is the step that fails over ℚ: the supremum of a bounded set of rationals need not be rational.",
  "<strong>Continuity forces f(c) = s, from below.</strong> Points of S approach c from below (that is what supremum means), and f is below s at all of them; continuity at c gives f(c) ≤ s — the strict inequality weakens to ≤ in the limit.",
  "<strong>And from above.</strong> If f(c) < s, continuity would keep f below s on a whole interval [c, c+δ), putting points beyond c into S and contradicting c = sup S. So f(c) is not < s; with f(c) ≤ s, f(c) = s. Every intermediate value is taken."
 ],
 "mistakes": "Two classic slips: arguing from the picture ('the graph must cross') without completeness — over ℚ, f(x) = x² on [0, 2] goes from 0 to 4 yet never equals 2, so the picture alone proves nothing; and concluding f(c) < s directly from f(x) < s on S — limits only preserve weak inequalities (f(c) ≤ s), so the second, from-above argument (continuity pushing S past c) is essential.",
 "technique": "supremum / completeness argument",
 "author": [
  "MN-CON-000016"
 ],
 "author_note": "The supremum proof is the standard modern form of Bolzano's 1817 argument: Bolzano's Rein analytischer Beweis proved that between opposite-sign values a real root lies, using a greatest-lower-bound principle. UCLA's notes (Theorem 26.1) prove it via x := sup{z ∈ [a,b] : f(z) ≤ y}; Wikipedia's Proof version A is the same completeness argument.",
 "date": "1817",
 "publication_reference": [
  "MN-SRC-000044",
  "MN-SRC-000045"
 ],
 "source_url": [
  "https://www.math.ucla.edu/~biskup/131bh.1.26s/PDFs/ch26.pdf",
  "https://dml.cz/handle/10338.dmlcz/400016"
 ],
 "formalisation": "MN-FML-000017",
 "verification_status": "verified",
 "human_review_status": "unreviewed",
 "status": "PROVED",
 "evidence": {
  "established_proof_in_literature": {
   "value": "present",
   "evidence_ref": "MN-SRC-000044",
   "note": "UCLA MATH 131BH Ch. 26, Theorem 26.1: 'a continuous function on a bounded closed interval achieves all values between the values at the endpoints', proved by x := sup{z ∈ [a,b] : f(z) ≤ y} with continuity giving f(x) ≤ y and the supremum definition excluding f(x) < y. Bolzano's 1817 primary source (MN-SRC-000045) states the opposite-sign root form in its title."
  },
  "peer_reviewed_publication": {
   "value": "absent",
   "evidence_ref": null,
   "note": "Bolzano's 1817 Rein analytischer Beweis is a book (Gottlieb Haase, Prague) from before the modern peer-review system, and this record's other verified sources are lecture notes and an encyclopedia article — no peer-reviewed journal publication is claimed. Its authority is the literature record itself."
  },
  "formal_lean_verification": {
   "value": "present",
   "evidence_ref": "MN-VRF-000018",
   "note": "Formalised in Mathlib as intermediate_value_Icc (Mathlib/Topology/Order/IntermediateValue.lean:586: Icc (f a) (f b) ⊆ f '' Icc a b for f continuous on Icc a b), instantiated at ℝ in VerifyClassics.lean. Local MATHNET replay: type-checked against the Mathlib v4.36.0 pre-built cache, exit 0, standard axioms only; upstream proofs not recompiled from source."
  },
  "independent_reproduction": {
   "value": "present",
   "evidence_ref": "MN-PRF-000028",
   "note": "The bisection proof (MN-PRF-000028) reaches the crossing point by a genuinely different route — nested halving intervals converging to c instead of a single supremum — documented as a distinct proof (Remark 26.2) in the same UCLA notes. (No independent re-run of MATHNET's own Lean check exists yet — backlog MN-BL-11.)"
  },
  "ai_contribution": {
   "value": "absent",
   "evidence_ref": null,
   "note": "None in the discovery — the theorem is Bolzano's, 1817. AI formalisation of a classic like this would be translation work, not a new discovery, and none is claimed here."
  }
 },
 "ai_contribution": {
  "ai_discovery": {
   "value": "none",
   "agent_id": null,
   "evidence_ref": null,
   "note": "Absent — human discovery, 1817."
  },
  "ai_formalisation": {
   "value": "none",
   "agent_id": null,
   "evidence_ref": null,
   "note": "Formalised versions exist in Lean/Mathlib — translation of an existing result, not a new discovery."
  },
  "ai_verification": {
   "value": "evidenced",
   "agent_id": "MN-AGT-000001",
   "evidence_ref": "MN-VRF-000018",
   "note": "The local MATHNET Lean replay (VerifyClassics.lean, 6 Dec 2026) was executed by a Muse AI subagent (Banzai) — an AI-run check of existing Mathlib formalisations, not an AI discovery and not an independent human review."
  }
 },
 "ancestry_logical": [
  {
   "title": "Continuity & completeness",
   "kind": "concept",
   "concept_id": "c-cont",
   "desc": "The two ingredients: f has no jumps (continuity), and ℝ has no gaps — every bounded set has a supremum (completeness)."
  },
  {
   "title": "The set below the target",
   "kind": "text",
   "desc": "S = {x ∈ [a,b] : f(x) < s} is non-empty (a ∈ S) and bounded above by b."
  },
  {
   "title": "Supremum exists",
   "kind": "text",
   "desc": "Completeness gives c = sup S ∈ [a,b] — the boundary point where f stops being below s. Over ℚ this point can be missing."
  },
  {
   "title": "Continuity pins f(c) = s",
   "kind": "text",
   "desc": "From below, continuity gives f(c) ≤ s; from above, f(c) < s would push S past c, contradicting the supremum. Hence f(c) = s."
  },
  {
   "title": "Theorem — intermediate value theorem",
   "kind": "theorem",
   "theorem_id": "MN-THM-000016",
   "desc": "The conclusion: every s between f(a) and f(b) is f(c) for some c ∈ [a,b]."
  }
 ],
 "ancestry_historical": [
  {
   "when": "1817",
   "title": "Bolzano's analytic proof",
   "desc": "Bernard Bolzano's Rein analytischer Beweis (Gottlieb Haase, Prague, 1817) proves purely analytically that between two values giving opposite-sign results a real root lies — the first rigorous proof, resting on a least-upper-bound principle (MN-SRC-000045)."
  },
  {
   "when": "unknown",
   "title": "The modern supremum form",
   "desc": "The textbook proof via c = sup{x : f(x) < s} (UCLA MATH 131BH Theorem 26.1; Wikipedia Proof version A) is Bolzano's completeness idea in modern dress; attributions to Weierstrass are also made (UCLA notes)."
  }
 ],
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-06",
   "by": "MN-AGT-000001",
   "reason": "Cycle 20: admitted with the Intermediate Value Theorem (MN-THM-000016).",
   "changes": "Created."
  }
 ]
}
````

#### MN-PRF-000028

````json
{
 "id": "MN-PRF-000028",
 "theorem_id": "MN-THM-000016",
 "title": "The bisection proof",
 "route_class": "independent_route",
 "proof": [
  "<strong>Halve the interval, keep the crossing.</strong> Start with [a₀, b₀] = [a, b] and f(a) < s < f(b) (other cases are symmetric or immediate). Look at the midpoint m = (a₀ + b₀)/2: if f(m) = s, done; if f(m) < s, keep the right half [m, b₀]; if f(m) > s, keep the left half [a₀, m].",
  "<strong>Repeat.</strong> Each step produces [aₙ, bₙ] with f(aₙ) < s < f(bₙ) and length bₙ − aₙ = (b − a)/2ⁿ — the sign change is preserved while the interval halves. Either some midpoint hits s exactly, or the process never stops.",
  "<strong>The intervals close on one point.</strong> (aₙ) increases, (bₙ) decreases, both stay in [a, b], and bₙ − aₙ → 0 — so by completeness (bounded monotone sequences converge) both tend to a common limit c ∈ [a, b]. Over ℚ this limit could be irrational and missing from the domain.",
  "<strong>Continuity finishes it.</strong> f(aₙ) → f(c) and f(bₙ) → f(c) by continuity at c. Every f(aₙ) is < s, so f(c) ≤ s; every f(bₙ) is > s, so f(c) ≥ s. Hence f(c) = s — the strict inequalities become weak ones in the limit, and together they pin the value."
 ],
 "mistakes": "The slip to avoid is concluding f(c) < s (or > s) from one sequence alone: strict inequalities weaken to ≤ / ≥ in limits, so neither sequence settles it — both are needed, squeezing f(c) to s. A second slip is forgetting completeness: the nested intervals converge in ℝ, but over ℚ their common limit may not exist in the domain.",
 "technique": "bisection (nested intervals)",
 "author": "unknown",
 "author_note": "Standard alternative proof, documented as a distinct route in UCLA MATH 131BH Ch. 26, Remark 26.2 ('Another way to prove Theorem 26.1 would be to imitate the proof of the Bolzano-Weierstrass theorem' — recursive halving with f(a_n) ≤ y ≤ f(b_n)). It is also the basis of the bisection root-finding algorithm. No single traceable author is claimed.",
 "date": "unknown",
 "publication_reference": [
  "MN-SRC-000044"
 ],
 "source_url": [
  "https://www.math.ucla.edu/~biskup/131bh.1.26s/PDFs/ch26.pdf"
 ],
 "formalisation": null,
 "verification_status": "not_attempted",
 "human_review_status": "unreviewed",
 "status": "PROVED",
 "evidence": {
  "established_proof_in_literature": {
   "value": "present",
   "evidence_ref": "MN-SRC-000044",
   "note": "UCLA MATH 131BH Ch. 26, Remark 26.2: recursive bisection defining sequences a_n, b_n with a_n ≤ a_{n+1} ≤ b_{n+1} ≤ b_n, b_{n+1} − a_{n+1} = (1/2)(b_n − a_n) and f(a_n) ≤ y ≤ f(b_n); 'As both sequences converge to the same x ∈ [a,b], continuity of f tells us (by a Squeeze Theorem argument) that y = f(x).'"
  },
  "peer_reviewed_publication": {
   "value": "absent",
   "evidence_ref": null,
   "note": "Lecture-notes literature, not a journal publication."
  },
  "formal_lean_verification": {
   "value": "absent",
   "evidence_ref": null,
   "note": "No separate formalisation of this route is recorded; the theorem's formal verification is recorded on the main proof (MN-PRF-000027) via MN-VRF-000018."
  },
  "independent_reproduction": {
   "value": "present",
   "evidence_ref": "MN-PRF-000027",
   "note": "Independent of the supremum route: it constructs the crossing point as the common limit of nested intervals rather than as a least upper bound — a constructive approximation (the bisection algorithm) instead of a single completeness appeal, though completeness still underwrites the limit's existence."
  },
  "ai_contribution": {
   "value": "absent",
   "evidence_ref": null,
   "note": "None."
  }
 },
 "ai_contribution": {
  "ai_discovery": {
   "value": "none",
   "agent_id": null,
   "evidence_ref": null,
   "note": "Absent."
  },
  "ai_formalisation": {
   "value": "none",
   "agent_id": null,
   "evidence_ref": null,
   "note": "None recorded."
  },
  "ai_verification": {
   "value": "none",
   "agent_id": null,
   "evidence_ref": null,
   "note": "None recorded."
  }
 },
 "ancestry_logical": [
  {
   "title": "Continuity & completeness",
   "kind": "concept",
   "concept_id": "c-cont",
   "desc": "Continuity preserves the sign change in the limit; completeness makes the nested intervals converge to a point of [a,b]."
  },
  {
   "title": "Halve and keep the sign change",
   "kind": "text",
   "desc": "At each midpoint, keep the half whose endpoints still straddle s: f(aₙ) < s < f(bₙ), with length (b−a)/2ⁿ."
  },
  {
   "title": "Nested intervals converge",
   "kind": "text",
   "desc": "aₙ ↑ and bₙ ↓ with bₙ − aₙ → 0, so both converge to a common c ∈ [a,b] (completeness)."
  },
  {
   "title": "Theorem — intermediate value theorem",
   "kind": "theorem",
   "theorem_id": "MN-THM-000016",
   "desc": "The conclusion: continuity gives f(c) ≤ s and f(c) ≥ s, hence f(c) = s."
  }
 ],
 "ancestry_historical": [
  {
   "when": "unknown",
   "title": "The bisection proof",
   "desc": "Standard alternative proof by successive bisection, doubling as the bisection root-finding algorithm; documented as Remark 26.2 in UCLA's MATH 131BH notes. Date of first use unknown."
  }
 ],
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-06",
   "by": "MN-AGT-000001",
   "reason": "Cycle 20: admitted with the Intermediate Value Theorem (MN-THM-000016) as an independent route.",
   "changes": "Created."
  }
 ]
}
````

### 3.3 Formal proofs MN-FML-000015..17

#### MN-FML-000015

````json
{
 "id": "MN-FML-000015",
 "proof_id": "MN-PRF-000023",
 "lean_source": "example : ¬ Summable (fun n => 1 / n : ℕ → ℝ) := Real.not_summable_one_div_natCast",
 "mathlib_declaration": "Real.not_summable_one_div_natCast",
 "mathlib_file": "Mathlib/Analysis/PSeries.lean",
 "mathlib_line": 355,
 "mathlib_line_note": "Statement: theorem not_summable_one_div_natCast : ¬Summable (fun n => 1 / n : ℕ → ℝ) (doc comment: 'Harmonic series is not unconditionally summable.'). The companion Real.tendsto_sum_range_one_div_nat_succ_atTop, same file line 359 (doc comment: '**Divergence of the Harmonic Series**'), states Tendsto (fun n => ∑ i ∈ Finset.range n, (1 / (i + 1) : ℝ)) atTop atTop — the partial sums tend to infinity; Mathlib derives it from not_summable_one_div_natCast, which is therefore the primary declaration used here.",
 "lean_version": "4.36.0",
 "mathlib_version": "v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)",
 "dependencies": [
  "Mathlib v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)"
 ],
 "verification_logs": [
  "MN-VRF-000016"
 ],
 "verification_status": "verified",
 "axioms_used": [
  "propext",
  "Classical.choice",
  "Quot.sound"
 ],
 "author": [
  "MN-AGT-000001"
 ],
 "author_note": "Formalisation written by a Muse AI subagent (Banzai) as an application of the named Mathlib declaration — translation of an existing result, not a discovery. axioms_used is set from the direct type-check of VerifyClassics.lean (6 Dec 2026, exit 0) and corrected to the pipeline run's actual values by the mint step if they differ.",
 "date": "2026-12-06",
 "status": "FORMALLY VERIFIED",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-06",
   "by": "MN-AGT-000001",
   "reason": "Cycle 20: admitted with Divergence of the Harmonic Series (MN-THM-000014) — exact application of Real.not_summable_one_div_natCast.",
   "changes": "Created."
  }
 ]
}
````

#### MN-FML-000016

````json
{
 "id": "MN-FML-000016",
 "proof_id": "MN-PRF-000025",
 "lean_source": "example (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) : Real.sqrt (a * b) ≤ (a + b) / 2 := by\n  have h := Real.geom_mean_le_arith_mean2_weighted (w₁ := (1 : ℝ) / 2) (w₂ := (1 : ℝ) / 2) (p₁ := a) (p₂ := b) (by norm_num) (by norm_num) ha hb (by norm_num)\n  calc Real.sqrt (a * b) = a ^ ((1 : ℝ) / 2) * b ^ ((1 : ℝ) / 2) := by\n        rw [Real.sqrt_eq_rpow, Real.mul_rpow ha hb]\n    _ ≤ (1 : ℝ) / 2 * a + (1 : ℝ) / 2 * b := h\n    _ = (a + b) / 2 := by ring",
 "mathlib_declaration": "Real.geom_mean_le_arith_mean2_weighted",
 "mathlib_file": "Mathlib/Analysis/MeanInequalities.lean",
 "mathlib_line": 389,
 "mathlib_line_note": "Statement: theorem geom_mean_le_arith_mean2_weighted {w₁ w₂ p₁ p₂ : ℝ} (hw₁ : 0 ≤ w₁) (hw₂ : 0 ≤ w₂) (hp₁ : 0 ≤ p₁) (hp₂ : 0 ≤ p₂) (hw : w₁ + w₂ = 1) : p₁ ^ w₁ * p₂ ^ w₂ ≤ w₁ * p₁ + w₂ * p₂. The example proves the CLASSICAL form √(ab) ≤ (a+b)/2 from it at w₁ = w₂ = 1/2: Real.sqrt_eq_rpow (√x = x^(1/(2:ℝ)), Mathlib/Analysis/SpecialFunctions/Pow/Real.lean:990) and Real.mul_rpow ((x*y)^z = x^z * y^z for 0 ≤ x, 0 ≤ y, same file line 476) convert √(a*b) to a^(1/2) * b^(1/2), and ring closes (1/2)a + (1/2)b = (a+b)/2. The classical-form derivation compiled (Cycle 20 direct type-check, exit 0) — the weighted-form fallback was not needed. NOT the NNReal version (MeanInequalities.lean:364) and NOT the ENNReal version (line 461).",
 "lean_version": "4.36.0",
 "mathlib_version": "v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)",
 "dependencies": [
  "Mathlib v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)"
 ],
 "verification_logs": [
  "MN-VRF-000017"
 ],
 "verification_status": "verified",
 "axioms_used": [
  "propext",
  "Classical.choice",
  "Quot.sound"
 ],
 "author": [
  "MN-AGT-000001"
 ],
 "author_note": "Formalisation written by a Muse AI subagent (Banzai) as an application of the named Mathlib declaration — translation of an existing result, not a discovery. axioms_used is set from the direct type-check of VerifyClassics.lean (6 Dec 2026, exit 0) and corrected to the pipeline run's actual values by the mint step if they differ.",
 "date": "2026-12-06",
 "status": "FORMALLY VERIFIED",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-06",
   "by": "MN-AGT-000001",
   "reason": "Cycle 20: admitted with the AM–GM Inequality (MN-THM-000015) — classical √(ab) ≤ (a+b)/2 derived from Real.geom_mean_le_arith_mean2_weighted at weights 1/2, 1/2.",
   "changes": "Created."
  }
 ]
}
````

#### MN-FML-000017

````json
{
 "id": "MN-FML-000017",
 "proof_id": "MN-PRF-000027",
 "lean_source": "example {a b : ℝ} (hab : a ≤ b) {f : ℝ → ℝ} (hf : ContinuousOn f (Set.Icc a b)) : Set.Icc (f a) (f b) ⊆ f '' Set.Icc a b := intermediate_value_Icc hab hf",
 "mathlib_declaration": "intermediate_value_Icc",
 "mathlib_file": "Mathlib/Topology/Order/IntermediateValue.lean",
 "mathlib_line": 586,
 "mathlib_line_note": "Statement: theorem intermediate_value_Icc {a b : α} (hab : a ≤ b) {f : α → δ} (hf : ContinuousOn f (Icc a b)) : Icc (f a) (f b) ⊆ f '' Icc a b (doc comment: '**Intermediate Value Theorem** for continuous functions on closed intervals, case f a ≤ t ≤ f b'). The declaration is general (α a conditionally complete linear order with the order topology, δ a linear order with the order topology); the example instantiates it at ℝ → ℝ. NOT intermediate_value_Icc' (same file, line 592 — the f a ≥ t ≥ f b case) and NOT intermediate_value_uIcc (the unordered case).",
 "lean_version": "4.36.0",
 "mathlib_version": "v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)",
 "dependencies": [
  "Mathlib v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)"
 ],
 "verification_logs": [
  "MN-VRF-000018"
 ],
 "verification_status": "verified",
 "axioms_used": [
  "propext",
  "Classical.choice",
  "Quot.sound"
 ],
 "author": [
  "MN-AGT-000001"
 ],
 "author_note": "Formalisation written by a Muse AI subagent (Banzai) as an application of the named Mathlib declaration — translation of an existing result, not a discovery. axioms_used is set from the direct type-check of VerifyClassics.lean (6 Dec 2026, exit 0) and corrected to the pipeline run's actual values by the mint step if they differ.",
 "date": "2026-12-06",
 "status": "FORMALLY VERIFIED",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-06",
   "by": "MN-AGT-000001",
   "reason": "Cycle 20: admitted with the Intermediate Value Theorem (MN-THM-000016) — intermediate_value_Icc instantiated at ℝ.",
   "changes": "Created."
  }
 ]
}
````

### 3.4 Verification runs MN-VRF-000016..18

#### MN-VRF-000016

````json
{
 "id": "MN-VRF-000016",
 "formal_proof_id": "MN-FML-000015",
 "formal_proof_version": 1,
 "environment": {
  "lean_toolchain": "4.36.0",
  "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
  "manifest": "VerifyClassics.lean, SHA-256 938123ee6839583430581bbd1d3b4c6059c829bc501a743011dca20dbea89dd1",
  "worker": "local MATHNET replay, Muse AI subagent (Banzai)"
 },
 "build_result": "success",
 "axioms": [
  "propext",
  "Classical.choice",
  "Quot.sound"
 ],
 "assumptions": [],
 "log": "Cycle 20 pipeline run run-20261206T165059156430Z.json (SHA-256 893a47faef8fb2cf…): PASS, 34 checks, 0 failures. VerifyClassics.lean exit 0 in 7.8s; all 17 declarations type-checked against the Mathlib v4.36.0 pre-built cache, including the new Real.not_summable_one_div_natCast (Divergence of the Harmonic Series) with axioms [propext, Classical.choice, Quot.sound] only. Upstream proofs not recompiled from source. Run record in lean-test/runs/run-20261206T165059156430Z.json (+ latest.json, byte-identical). The run was executed by WS-A against a staged model copy carrying the new pin and formal proofs (canonical model integration is the coordinator's step); the run file itself pins the VerifyClassics SHA and the 17 declarations it verified.",
 "log_hash": "not recorded as a separate hash — see lean-test/runs/run-20261206T165059156430Z.json",
 "timestamp": "2026-12-06T16:50:59.156272+00:00",
 "worker_id": "muse-subagent-banzai",
 "duration_seconds": 7.8,
 "status": "FORMALLY VERIFIED",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-06",
   "by": "MN-AGT-000001",
   "reason": "Cycle 20: minted from the pipeline PASS run run-20261206T165059156430Z.json — the material event that admitted Divergence of the Harmonic Series (MN-THM-000014). Manual operator mint: the pipeline never mints and never edits the model (Cycle 6 structural gap, recorded honestly).",
   "changes": "Created."
  }
 ]
}
````

#### MN-VRF-000017

````json
{
 "id": "MN-VRF-000017",
 "formal_proof_id": "MN-FML-000016",
 "formal_proof_version": 1,
 "environment": {
  "lean_toolchain": "4.36.0",
  "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
  "manifest": "VerifyClassics.lean, SHA-256 938123ee6839583430581bbd1d3b4c6059c829bc501a743011dca20dbea89dd1",
  "worker": "local MATHNET replay, Muse AI subagent (Banzai)"
 },
 "build_result": "success",
 "axioms": [
  "propext",
  "Classical.choice",
  "Quot.sound"
 ],
 "assumptions": [],
 "log": "Cycle 20 pipeline run run-20261206T165059156430Z.json (SHA-256 893a47faef8fb2cf…): PASS, 34 checks, 0 failures. VerifyClassics.lean exit 0 in 7.8s; all 17 declarations type-checked against the Mathlib v4.36.0 pre-built cache, including the new Real.geom_mean_le_arith_mean2_weighted (AM–GM Inequality) with axioms [propext, Classical.choice, Quot.sound] only. Upstream proofs not recompiled from source. Run record in lean-test/runs/run-20261206T165059156430Z.json (+ latest.json, byte-identical). The run was executed by WS-A against a staged model copy carrying the new pin and formal proofs (canonical model integration is the coordinator's step); the run file itself pins the VerifyClassics SHA and the 17 declarations it verified.",
 "log_hash": "not recorded as a separate hash — see lean-test/runs/run-20261206T165059156430Z.json",
 "timestamp": "2026-12-06T16:50:59.156272+00:00",
 "worker_id": "muse-subagent-banzai",
 "duration_seconds": 7.8,
 "status": "FORMALLY VERIFIED",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-06",
   "by": "MN-AGT-000001",
   "reason": "Cycle 20: minted from the pipeline PASS run run-20261206T165059156430Z.json — the material event that admitted AM–GM Inequality (MN-THM-000015). Manual operator mint: the pipeline never mints and never edits the model (Cycle 6 structural gap, recorded honestly).",
   "changes": "Created."
  }
 ]
}
````

#### MN-VRF-000018

````json
{
 "id": "MN-VRF-000018",
 "formal_proof_id": "MN-FML-000017",
 "formal_proof_version": 1,
 "environment": {
  "lean_toolchain": "4.36.0",
  "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
  "manifest": "VerifyClassics.lean, SHA-256 938123ee6839583430581bbd1d3b4c6059c829bc501a743011dca20dbea89dd1",
  "worker": "local MATHNET replay, Muse AI subagent (Banzai)"
 },
 "build_result": "success",
 "axioms": [
  "propext",
  "Classical.choice",
  "Quot.sound"
 ],
 "assumptions": [],
 "log": "Cycle 20 pipeline run run-20261206T165059156430Z.json (SHA-256 893a47faef8fb2cf…): PASS, 34 checks, 0 failures. VerifyClassics.lean exit 0 in 7.8s; all 17 declarations type-checked against the Mathlib v4.36.0 pre-built cache, including the new intermediate_value_Icc (Intermediate Value Theorem) with axioms [propext, Classical.choice, Quot.sound] only. Upstream proofs not recompiled from source. Run record in lean-test/runs/run-20261206T165059156430Z.json (+ latest.json, byte-identical). The run was executed by WS-A against a staged model copy carrying the new pin and formal proofs (canonical model integration is the coordinator's step); the run file itself pins the VerifyClassics SHA and the 17 declarations it verified.",
 "log_hash": "not recorded as a separate hash — see lean-test/runs/run-20261206T165059156430Z.json",
 "timestamp": "2026-12-06T16:50:59.156272+00:00",
 "worker_id": "muse-subagent-banzai",
 "duration_seconds": 7.8,
 "status": "FORMALLY VERIFIED",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-06",
   "by": "MN-AGT-000001",
   "reason": "Cycle 20: minted from the pipeline PASS run run-20261206T165059156430Z.json — the material event that admitted Intermediate Value Theorem (MN-THM-000016). Manual operator mint: the pipeline never mints and never edits the model (Cycle 6 structural gap, recorded honestly).",
   "changes": "Created."
  }
 ]
}
````

### 3.5 Sources MN-SRC-000038..46

#### MN-SRC-000038

````json
{
 "id": "MN-SRC-000038",
 "type": "other",
 "title": "Wikipedia — Harmonic series (mathematics)",
 "authors": [
  "unknown"
 ],
 "publication_reference": "Wikipedia, 'Harmonic series (mathematics)' — definition, Oresme's comparison proof (∑_{n=1}^{2^k} 1/n ≥ 1 + k/2) and the integral-test proof",
 "source_url": "https://en.wikipedia.org/wiki/Zeta(1)",
 "date": "unknown",
 "peer_reviewed": "no",
 "source_party": "Wikipedia community",
 "verified_live": "2026-12-06 (fetched live, Cycle 20: statement verified — 'It is a divergent series: as more terms of the series are included in partial sums of the series, the values of these partial sums grow arbitrarily large, beyond any finite limit.'; 'The divergence of the harmonic series was first proven in 1350 by Nicole Oresme.'; comparison proof: 'for every positive integer k, ∑_{n=1}^{2^k} 1/n ≥ 1 + k/2. This is the original proof given by Nicole Oresme in around 1350.')",
 "supports_theorems": [
  "MN-THM-000014"
 ],
 "source_type": "wiki",
 "note": "Encyclopedia exposition with references (incl. Kifowit & Stamps 2006 survey of divergence proofs). Not peer-reviewed; used for the statement, Oresme's grouping proof and the 1350 attribution.",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-06",
   "by": "MN-AGT-000001",
   "reason": "Cycle 20: admitted with Divergence of the Harmonic Series (MN-THM-000014).",
   "changes": "Created."
  }
 ]
}
````

#### MN-SRC-000039

````json
{
 "id": "MN-SRC-000039",
 "type": "book",
 "title": "OpenStax Calculus, §9.3 The Divergence and Integral Tests",
 "authors": [
  "unknown"
 ],
 "publication_reference": "OpenStax, Calculus (Strang & Herman), §9.3 'The Divergence and Integral Tests' (Mathematics LibreTexts) — harmonic series proved divergent by partial sums S_{2^k} > 1 + k/2 and again by the integral test (S_k > ln(k+1))",
 "source_url": "https://math.libretexts.org/Bookshelves/Calculus/Calculus_(OpenStax)/09:_Sequences_and_Series/9.03:_The_Divergence_and_Integral_Tests",
 "date": "unknown",
 "peer_reviewed": "no",
 "source_party": "OpenStax",
 "verified_live": "2026-12-06 (fetched live, Cycle 20: 'the harmonic series ∑_{n=1}^∞ 1/n diverges'; 'we proved that the harmonic series diverges by looking at the sequence of partial sums {S_k} and showing that S_{2^k} > 1 + k/2 for all positive integers k'; integral route: S_k > ∫_1^{k+1} dx/x = ln(k+1), 'the sequence of partial sums {S_k} is unbounded. Therefore … the series ∑ 1/n also diverges.')",
 "supports_theorems": [
  "MN-THM-000014"
 ],
 "source_type": "textbook",
 "note": "University textbook treatment; the integral-comparison route (MN-PRF-000024) is documented here, independently of Oresme's grouping route.",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-06",
   "by": "MN-AGT-000001",
   "reason": "Cycle 20: admitted with Divergence of the Harmonic Series (MN-THM-000014).",
   "changes": "Created."
  }
 ]
}
````

#### MN-SRC-000040

````json
{
 "id": "MN-SRC-000040",
 "type": "other",
 "title": "Weisstein, Harmonic Series (Wolfram MathWorld)",
 "authors": [
  "Eric W. Weisstein"
 ],
 "publication_reference": "Weisstein, E. W. 'Harmonic Series.' From MathWorld — A Wolfram Resource — Oresme's block proof and the history (Mengoli 1647, Johann Bernoulli 1687, Jakob Bernoulli)",
 "source_url": "https://mathworld.wolfram.com/HarmonicSeries.html",
 "date": "unknown",
 "peer_reviewed": "no",
 "source_party": "Wolfram MathWorld / Eric W. Weisstein",
 "verified_live": "2026-12-06 (fetched live, Cycle 20: 'Divergence of the harmonic series was first demonstrated by Nicole d'Oresme (ca. 1323-1382), but was mislaid for several centuries (Havil 2003, p. 23; Derbyshire 2004, pp. 9-10). The result was proved again by Pietro Mengoli in 1647, by Johann Bernoulli in 1687, and by Jakob Bernoulli shortly thereafter'; 'Oresme's proof groups the harmonic terms by taking 2, 4, 8, 16, … terms (after the first two) and noting that each such block has a sum larger than 1/2 … and since an infinite sum of 1/2's diverges, so does the harmonic series.')",
 "supports_theorems": [
  "MN-THM-000014"
 ],
 "source_type": "other",
 "note": "Reference encyclopedia with scholarly citations; used for Oresme's proof form and the 17th-century reproofs. Not peer-reviewed.",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-06",
   "by": "MN-AGT-000001",
   "reason": "Cycle 20: admitted with Divergence of the Harmonic Series (MN-THM-000014).",
   "changes": "Created."
  }
 ]
}
````

#### MN-SRC-000041

````json
{
 "id": "MN-SRC-000041",
 "type": "other",
 "title": "Wikipedia — Inequality of arithmetic and geometric means (AM–GM inequality)",
 "authors": [
  "unknown"
 ],
 "publication_reference": "Wikipedia, 'Inequality of arithmetic and geometric means' — two-variable statement (x+y)/2 ≥ √(xy), the square proof, Euclid V.25 note, and Cauchy's forward–backward induction (Cours d'analyse, 1821, Note II Thm 17, pp. 457–459)",
 "source_url": "https://en.wikipedia.org/wiki/Inequality_of_arithmetic_and_geometric_means",
 "date": "unknown",
 "peer_reviewed": "no",
 "source_party": "Wikipedia community",
 "verified_live": "2026-12-06 (fetched live, Cycle 20: 'the AM–GM inequality, states that the arithmetic mean of a list of non-negative real numbers is greater than or equal to the geometric mean of the same list'; 'The simplest non-trivial case is for two non-negative numbers x and y, that is, (x+y)/2 ≥ √(xy) with equality if and only if x = y. This follows from the fact that the square of a real number is always non-negative'; 'The simplest case is implicit in Euclid's Elements, Book V, Proposition 25.'; Cauchy section: 'It is essentially from Augustin Louis Cauchy and can be found in his Cours d'analyse', ref: 'Cauchy, Augustin-Louis (1821). Note II, Theorem 17. Cours d'analyse … Paris. pp. 457–459.')",
 "supports_theorems": [
  "MN-THM-000015"
 ],
 "source_type": "wiki",
 "note": "Encyclopedia exposition with references; used for the statement, the square proof, the Euclid V.25 note and the Cauchy 1821 attribution. Not peer-reviewed.",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-06",
   "by": "MN-AGT-000001",
   "reason": "Cycle 20: admitted with the AM–GM Inequality (MN-THM-000015).",
   "changes": "Created."
  }
 ]
}
````

#### MN-SRC-000042

````json
{
 "id": "MN-SRC-000042",
 "type": "other",
 "title": "Brilliant Math & Science Wiki — Arithmetic Mean - Geometric Mean",
 "authors": [
  "unknown"
 ],
 "publication_reference": "Brilliant, 'Arithmetic Mean - Geometric Mean' — statement, the (√x − √y)² ≥ 0 two-variable proof, and Cauchy's forward–backward induction (P(2), P(n)⇒P(2n), P(n)⇒P(n−1))",
 "source_url": "https://brilliant.org/wiki/arithmetic-mean-geometric-mean/",
 "date": "unknown",
 "peer_reviewed": "no",
 "source_party": "Brilliant",
 "verified_live": "2026-12-06 (fetched live, Cycle 20: 'The geometric mean cannot exceed the arithmetic mean, and they will be equal if and only if all the chosen numbers are equal'; two-variable case: 'x − 2√(xy) + y ≥ 0 or (√x − √y)² ≥ 0. This is true because squares are always non-negative'; 'We state the proof by Cauchy below' — forward–backward induction: P(2) holds, P(n)⇒P(2n), P(n)⇒P(n−1), 'known as forward-backward induction'.)",
 "supports_theorems": [
  "MN-THM-000015"
 ],
 "source_type": "other",
 "note": "Independent exposition documenting both the square proof and Cauchy's induction route (MN-PRF-000026). Not peer-reviewed.",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-06",
   "by": "MN-AGT-000001",
   "reason": "Cycle 20: admitted with the AM–GM Inequality (MN-THM-000015).",
   "changes": "Created."
  }
 ]
}
````

#### MN-SRC-000043

````json
{
 "id": "MN-SRC-000043",
 "type": "other",
 "title": "Wikipedia — Intermediate value theorem",
 "authors": [
  "unknown"
 ],
 "publication_reference": "Wikipedia, 'Intermediate value theorem' — statement (Versions I–II), dependence on completeness of ℝ, supremum proof (Proof version A), Bolzano 1817",
 "source_url": "https://en.wikipedia.org/wiki/Intermediate_value_theorem",
 "date": "unknown",
 "peer_reviewed": "no",
 "source_party": "Wikipedia community",
 "verified_live": "2026-12-06 (fetched live, Cycle 20: 'if f is a continuous function whose domain contains the interval [a, b] and s is a number such that f(a) < s < f(b), then there exists some x between a and b such that f(x) = s'; 'The theorem depends on, and is equivalent to, the completeness of the real numbers'; Proof version A: 'Let S be the set of all x ∈ [a,b] such that f(x) < u … by completeness, the supremum c = sup S exists'; 'The theorem was first proved by Bernard Bolzano in 1817.')",
 "supports_theorems": [
  "MN-THM-000016"
 ],
 "source_type": "wiki",
 "note": "Encyclopedia exposition with references; used for the statement, the completeness dependence (MN-DEP-000024) and the supremum proof form. Not peer-reviewed.",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-06",
   "by": "MN-AGT-000001",
   "reason": "Cycle 20: admitted with the Intermediate Value Theorem (MN-THM-000016).",
   "changes": "Created."
  }
 ]
}
````

#### MN-SRC-000044

````json
{
 "id": "MN-SRC-000044",
 "type": "lecture_notes",
 "title": "UCLA MATH 131BH notes, Chapter 26 — Intermediate Value Theorem and Connectedness",
 "authors": [
  "unknown"
 ],
 "publication_reference": "MATH 131BH notes (UCLA), Ch. 26 'Intermediate Value Theorem and Connectedness' — Theorem 26.1 with the supremum proof (x := sup{z ∈ [a,b] : f(z) ≤ y}) and Remark 26.2, the bisection proof",
 "source_url": "https://www.math.ucla.edu/~biskup/131bh.1.26s/PDFs/ch26.pdf",
 "date": "2026",
 "peer_reviewed": "no",
 "source_party": "UCLA (MATH 131BH course notes)",
 "verified_live": "2026-12-06 (fetched live, Cycle 20: 'We start with the classical result dating back to B. Bolzano in 1817'; 'Theorem 26.1 (Intermediate Value Theorem) … a continuous function on a bounded closed interval achieves all values between the values at the endpoints'; supremum proof via x := sup{z : f(z) ≤ y}; Remark 26.2 bisection: nested intervals with f(a_n) ≤ y ≤ f(b_n) converging to a common x with f(x) = y. The notes are marked 'Preliminary version (subject to change anytime!) Typeset: April 6, 2026' — recorded honestly.)",
 "supports_theorems": [
  "MN-THM-000016"
 ],
 "source_type": "lecture_notes",
 "note": "University lecture notes documenting BOTH the supremum route (main proof) and the bisection route (MN-PRF-000028) as distinct proofs. Preliminary-version caveat recorded in verified_live.",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-06",
   "by": "MN-AGT-000001",
   "reason": "Cycle 20: admitted with the Intermediate Value Theorem (MN-THM-000016).",
   "changes": "Created."
  }
 ]
}
````

#### MN-SRC-000045

````json
{
 "id": "MN-SRC-000045",
 "type": "book",
 "title": "Bolzano, Rein analytischer Beweis … (1817)",
 "authors": [
  "MN-CON-000016"
 ],
 "publication_reference": "Bolzano, B. Rein analytischer Beweis des Lehrsatzes, dass zwischen je zwey Werthen, die ein entgegengesetztes Resultat gewähren, wenigstens eine reelle Wurzel der Gleichung liege. Prag: Gottlieb Haase, 1817 (DML-CZ record 400016) — 'Purely analytic proof of the theorem that between any two values which give results of opposite sign, there lies at least one real root of the equation'",
 "source_url": "https://dml.cz/handle/10338.dmlcz/400016",
 "date": "1817",
 "peer_reviewed": "no",
 "source_party": "Bernard Bolzano / DML-CZ (Czech Digital Mathematics Library)",
 "verified_live": "2026-12-06 (DML-CZ bibliographic record fetched live, Cycle 20: 'Bolzano, Bernard: Rein analytischer Beweis des Lehrsatzes daß zwischen je zwey Werthen, die ein entgegengesetzetes Resultat gewähren, wenigstens eine reelle Wurzel der Gleichung liege. (German). Prag: Gottlieb Haase, 1817.'; nLab 'intermediate value theorem' references, fetched live the same day: 'Early rigorous proof of the intermediate value theorem … Bernard Bolzano: Rein analytischer Beweis …, Gottlieb Haase, Prague (1817)'.)",
 "supports_theorems": [
  "MN-THM-000016"
 ],
 "source_type": "published_monograph",
 "note": "The primary source: Bolzano's 1817 analytic proof — the statement is in its title (between any two values giving opposite-sign results lies a real root). A book/academy-era publication, not a modern peer-reviewed journal article; no peer-review claim is made for it.",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-06",
   "by": "MN-AGT-000001",
   "reason": "Cycle 20: admitted with the Intermediate Value Theorem (MN-THM-000016).",
   "changes": "Created."
  }
 ]
}
````

#### MN-SRC-000046

````json
{
 "id": "MN-SRC-000046",
 "type": "book",
 "title": "Euclid, Elements, Book VI, Propositions 4, 8 and 31 (similarity; generalised Pythagoras)",
 "authors": [
  "MN-CON-000001"
 ],
 "publication_reference": "Euclid, Elements, Book VI (Heath translation, ed. D. E. Joyce): VI.4 (equiangular triangles — sides about the equal angles proportional), VI.8 (perpendicular from the right angle: the two triangles similar to the whole and to one another), VI.31 (the figure on the hypotenuse equals the sum of the similar figures on the legs — the generalised Pythagoras)",
 "source_url": "https://math.clarku.edu/~djoyce/java/elements/bookVI/propVI31.html",
 "date": "c. 300 BCE",
 "peer_reviewed": "no",
 "source_party": "Euclid / Heath-Joyce edition",
 "verified_live": "2026-12-06 (Joyce Book VI pages fetched live, Cycle 20: VI.31 statement verified verbatim — 'In right-angled triangles the figure on the side opposite the right angle equals the sum of the similar and similarly described figures on the sides containing the right angle.'; its proof: 'Draw the perpendicular AD. Then … the triangles DBA and DAC adjoining the perpendicular are similar both to the whole ABC and to one another … BC is to BA as BA is to BD … therefore the figure on BC equals the sum of the similar and similarly described figures on BA and AC.'; VI.31 Guide: 'This proposition is a generalization of I.47 where the squares in I.47 are replaced by any similar rectilinear figures.'; VI.8 Guide (Joyce mirror): 'This proposition may be used to give an alternate proof of proposition I.47 … This proposition and its corollary are used in propositions VI.13, VI.31, X.33'; VI.4 Guide: 'This proposition implies that equiangular triangles are similar, a fact proved in detail in the proof of proposition VI.8.')",
 "supports_theorems": [
  "MN-THM-000004"
 ],
 "source_type": "critical_edition",
 "note": "Closes MN-BL-07: the Book VI similarity theory that MN-PRF-000012 (the similar-triangles proof of Pythagoras) rests on is now a sourced record — VI.8 is exactly the altitude-similarity step, and VI.31 carries the similar-triangles proof of the generalised Pythagoras. VI.4/VI.8 pages were read on the Joyce mirror (webspace.ship.edu) and VI.31 at math.clarku.edu; the mirror fetch returned the Guides, the Clark page the full VI.31 text.",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-06",
   "by": "MN-AGT-000001",
   "reason": "Cycle 20: Book VI similarity source for MN-PRF-000012 (MN-BL-07 remainder).",
   "changes": "Created."
  }
 ]
}
````

### 3.6 Contributors MN-CON-000014..16

#### MN-CON-000014

````json
{
 "id": "MN-CON-000014",
 "name": "Nicole Oresme",
 "role": [
  "author"
 ],
 "affiliation": "14th century",
 "source_url": "https://mathworld.wolfram.com/HarmonicSeries.html",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-06",
   "by": "MN-AGT-000001",
   "reason": "Cycle 20: admitted with Divergence of the Harmonic Series (MN-THM-000014) — first proof of divergence, c. 1350.",
   "changes": "Created."
  }
 ]
}
````

#### MN-CON-000015

````json
{
 "id": "MN-CON-000015",
 "name": "Augustin-Louis Cauchy",
 "role": [
  "author"
 ],
 "affiliation": "early 19th century",
 "source_url": "https://en.wikipedia.org/wiki/Inequality_of_arithmetic_and_geometric_means",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-06",
   "by": "MN-AGT-000001",
   "reason": "Cycle 20: admitted with the AM–GM Inequality (MN-THM-000015) — forward–backward induction proof, Cours d'analyse (1821).",
   "changes": "Created."
  }
 ]
}
````

#### MN-CON-000016

````json
{
 "id": "MN-CON-000016",
 "name": "Bernard Bolzano",
 "role": [
  "author"
 ],
 "affiliation": "early 19th century",
 "source_url": "https://dml.cz/handle/10338.dmlcz/400016",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-06",
   "by": "MN-AGT-000001",
   "reason": "Cycle 20: admitted with the Intermediate Value Theorem (MN-THM-000016) — first rigorous proof, 1817.",
   "changes": "Created."
  }
 ]
}
````

### 3.7 Dependencies MN-DEP-000023..25 (000025 = Cycle 20b Q1)

#### MN-DEP-000023

````json
{
 "id": "MN-DEP-000023",
 "from_id": "MN-THM-000014",
 "from_kind": "theorem",
 "to_id": "c-induct",
 "to_kind": "concept",
 "relationship": "proves_using",
 "date_established": "c. 1350",
 "author": [
  "MN-CON-000014"
 ],
 "source": "MN-SRC-000038",
 "confidence": "inferred_from_source",
 "notes": "Oresme's grouping proof establishes the bound S_{2^k} ≥ 1 + k/2 for every positive integer k (Wikipedia; OpenStax: 'S_{2^k} > 1 + k/2 for all positive integers k') — proved block by block, each doubling block adding at least another 1/2, which is induction on the number of blocks. Confidence is inferred_from_source, not traced: the sources state the all-k bound and the block argument, but do not use the word 'induction' for this proof (the induction reading is MATHNET's, made explicit here).",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-06",
   "by": "MN-AGT-000001",
   "reason": "Cycle 20: admitted with Divergence of the Harmonic Series (MN-THM-000014).",
   "changes": "Created."
  }
 ]
}
````

#### MN-DEP-000024

````json
{
 "id": "MN-DEP-000024",
 "from_id": "MN-THM-000016",
 "from_kind": "theorem",
 "to_id": "c-cont",
 "to_kind": "concept",
 "relationship": "depends_on",
 "date_established": "1817",
 "author": [
  "MN-CON-000016"
 ],
 "source": "MN-SRC-000043",
 "confidence": "traced",
 "notes": "The IVT depends on both halves of c-cont: continuity of f (no jumps to skip a value) and completeness of ℝ (the supremum c = sup{x : f(x) < s} exists). Wikipedia: 'The theorem depends on, and is equivalent to, the completeness of the real numbers' and its Proof version A derives the crossing point from completeness ('by completeness, the supremum c = sup S exists'). Over ℚ the theorem fails (x² on [0,2] never equals 2) — the dependence is genuine, not decorative.",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-06",
   "by": "MN-AGT-000001",
   "reason": "Cycle 20: admitted with the Intermediate Value Theorem (MN-THM-000016).",
   "changes": "Created."
  }
 ]
}
````

#### MN-DEP-000025

````json
{
 "id": "MN-DEP-000025",
 "from_id": "MN-THM-000015",
 "from_kind": "theorem",
 "to_id": "c-induct",
 "to_kind": "concept",
 "relationship": "proves_using",
 "date_established": "1821",
 "author": [
  "MN-CON-000015"
 ],
 "source": "MN-SRC-000042",
 "confidence": "traced",
 "notes": "Route-scoped edge (Cycle 20b, Gemini Cycle 20 verdict Q1). The main proof (MN-PRF-000025, the square proof (sqrt(a)-sqrt(b))^2 >= 0) does not use induction. The recorded independent route MN-PRF-000026 -- Cauchy's forward-backward induction (Cours d'analyse, 1821, Note II Theorem 17) -- proves P(2), P(n) => P(2n) and P(n) => P(n-1), covering every n; its technique is induction throughout, and its conclusion includes the two-variable case. Brilliant states the proof in exactly this form ('We state the proof by Cauchy below' -- P(2) / P(n)=>P(2n) / P(n)=>P(n-1), 'known as forward-backward induction'). Same route-scoping pattern as MN-DEP-000011 (sqrt2 -> FTA via the unique-factorisation route MN-PRF-000006). The edge records that a recorded proof of this theorem uses induction; it does not claim the main proof does.",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-06",
   "by": "MN-AGT-000001",
   "reason": "Cycle 20b: added answering Gemini's Cycle 20 verdict Q1 — AM-GM (MN-THM-000015) rendered degree-0 although its recorded Cauchy route (MN-PRF-000026) is an induction proof.",
   "changes": "Created."
  }
 ]
}
````

### 3.8 Pathway MN-PTH-000004 (Level 4)

#### MN-PTH-000004

````json
{
 "id": "MN-PTH-000004",
 "title": "Level 4 — Real Analysis",
 "discipline": "analysis",
 "level": 4,
 "steps": [
  "MN-THM-000016"
 ],
 "prerequisites": [
  "MN-PTH-000003"
 ],
 "author": [
  "MN-CON-000001"
 ],
 "status": "PROVED",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-06",
   "by": "MN-AGT-000001",
   "reason": "Cycle 20: new Level 4 pathway for the Intermediate Value Theorem (MN-THM-000016); prerequisites chain from MN-PTH-000003 as MN-PTH-000003 chains from MN-PTH-000002.",
   "changes": "Created."
  }
 ]
}
````

### 3.9 Guided path MN-GP-000001

#### MN-GP-000001

````json
{
 "id": "MN-GP-000001",
 "title": "The Road to the Irrationality of √2",
 "lede": "Start with a square and its diagonal, and you meet a length no fraction can name. This path proves that twice: first with bare hands (even versus odd), then with the full machinery of prime factorisation — so you can see what the heavier tools buy you.",
 "steps": [
  {
   "node": "c-right",
   "note": "Begin with the definitions: what a right angle is, and what 'the square on a side' means. Everything on this path is built from these."
  },
  {
   "node": "MN-THM-000004",
   "note": "Pythagoras turns geometry into arithmetic: the diagonal of a 1×1 square has length √2 because 1² + 1² = 2. Notice the theorem is about areas — that is what makes the equation exact."
  },
  {
   "node": "c-div",
   "note": "Divisibility and parity — even versus odd — are the only tools the first proof needs. Watch how much mileage one parity fact gives."
  },
  {
   "node": "c-contra",
   "note": "Proof by contradiction: assume the fraction exists, and show the assumption destroys itself. This is the engine of the parity proof."
  },
  {
   "node": "MN-THM-000002",
   "proof": "MN-PRF-000005",
   "note": "The parity proof: √2 = a/b in lowest terms forces a and b both even — impossible. Notice the proof needs nothing beyond 'if a² is even then a is even'."
  }
 ],
 "branches": [
  {
   "title": "The same summit by the high road",
   "note": "The branch rebuilds the result from prime factorisation. It is longer, but the final step — counting how many times 2 appears — generalises to √p for every prime p at once.",
   "steps": [
    {
     "node": "MN-THM-000007",
     "note": "Bézout's Identity: the gcd of two integers is a mixture of them. This additive fact is what makes primes behave multiplicatively."
    },
    {
     "node": "MN-THM-000006",
     "note": "Euclid's Lemma: a prime dividing a product divides a factor. Notice it is exactly Bézout that powers this step."
    },
    {
     "node": "MN-THM-000005",
     "note": "The Fundamental Theorem of Arithmetic: unique prime factorisation. Uniqueness is what lets us count 'how many 2s' in a number unambiguously."
    },
    {
     "node": "MN-THM-000002",
     "proof": "MN-PRF-000006",
     "note": "The valuation proof: in a² = 2b² the prime 2 appears an even number of times on the left and an odd number on the right — impossible. No lowest-terms assumption needed."
    }
   ]
  }
 ],
 "closing": "Two routes, one summit. The parity proof is short and self-contained but works only for √2-style cases one at a time; the factorisation route costs three theorems of machinery and repays it with a single argument for every √p. That trade — effort up front, generality after — is the basic economy of mathematics.",
 "status": "PROVED",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-06",
   "by": "MN-AGT-000001",
   "reason": "Cycle 20: guided Path A admitted (Gemini Cycle 20 audit Part 2(d); zero new theorem admissions needed).",
   "changes": "Created."
  }
 ]
}
````

### 3.10 Changed existing records (Cycle 20)

#### MN-PRF-000012 (changed)

````json
{
 "id": "MN-PRF-000012",
 "theorem_id": "MN-THM-000004",
 "title": "The similar-triangles proof",
 "route_class": "independent_route",
 "proof": [
  "Drop a perpendicular from the right angle to the hypotenuse. It splits the triangle into two smaller triangles, each similar to the original. Writing the proportions out and adding gives a² + b² = c². Short and algebraic, but it rests on the theory of similarity, which Euclid only develops in Book VI — so logically it depends on more machinery than I.47, even though it reads more simply."
 ],
 "mistakes": "",
 "technique": "analytic",
 "author": "unknown",
 "author_note": "Standard proof; no single traceable author.",
 "date": "unknown",
 "publication_reference": [
  "MN-SRC-000002",
  "MN-SRC-000046"
 ],
 "source_url": [
  "https://webspace.ship.edu/mrcohe/inside-out/vu1/d_joyce/elements/bookI/propI47.html",
  "https://math.clarku.edu/~djoyce/java/elements/bookVI/propVI31.html",
  "https://webspace.ship.edu/mrcohe/inside-out/vu1/d_joyce/elements/bookVI/propVI8.html",
  "https://webspace.ship.edu/mrcohe/inside-out/vu1/d_joyce/elements/bookVI/propVI4.html"
 ],
 "formalisation": null,
 "verification_status": "not_attempted",
 "human_review_status": "unreviewed",
 "status": "PROVED",
 "evidence": {
  "established_proof_in_literature": {
   "value": "present",
   "evidence_ref": "MN-SRC-000002",
   "note": "Established in recognised literature: present (standard proof). Independent reproduction: present. A clear case where the simpler-looking route has the deeper logical ancestry."
  },
  "peer_reviewed_publication": {
   "value": "absent",
   "evidence_ref": null,
   "note": "Textbook literature, not a journal publication."
  },
  "formal_lean_verification": {
   "value": "absent",
   "evidence_ref": null,
   "note": "No separate formalisation of this route recorded; the theorem's main proof is formally verified (MN-VRF-000004)."
  },
  "independent_reproduction": {
   "value": "present",
   "evidence_ref": "MN-PRF-000010",
   "note": "Independent of Euclid's windmill route."
  },
  "ai_contribution": {
   "value": "absent",
   "evidence_ref": null,
   "note": "None."
  }
 },
 "ai_contribution": {
  "ai_discovery": {
   "value": "none",
   "agent_id": null,
   "evidence_ref": null,
   "note": "Absent."
  },
  "ai_formalisation": {
   "value": "none",
   "agent_id": null,
   "evidence_ref": null,
   "note": "None recorded."
  },
  "ai_verification": {
   "value": "none",
   "agent_id": null,
   "evidence_ref": null,
   "note": "None recorded."
  }
 },
 "ancestry_logical": [
  {
   "title": "Definition of similar triangles (Euclid, Book VI)",
   "kind": "text",
   "desc": "Euclid's Book VI theory of similarity, now sourced (MN-SRC-000046): VI.4 proves the sides about the equal angles of equiangular triangles proportional; VI.8 proves the triangles cut off by the perpendicular from the right angle are similar to the whole triangle and to one another; VI.31 uses exactly this to prove the generalised Pythagoras. Joyce's VI.8 Guide: 'This proposition may be used to give an alternate proof of proposition I.47.'"
  },
  {
   "title": "Altitude to the hypotenuse",
   "kind": "text",
   "desc": "Drops a perpendicular from the right angle."
  },
  {
   "title": "Two similarity relations",
   "kind": "text",
   "desc": "Each smaller triangle is similar to the original."
  },
  {
   "title": "Add the relations",
   "kind": "text",
   "desc": "Writing the proportions out and adding."
  },
  {
   "title": "Theorem — a² + b² = c²",
   "kind": "theorem",
   "theorem_id": "MN-THM-000004",
   "desc": "The conclusion."
  }
 ],
 "ancestry_historical": [
  {
   "when": "unknown",
   "title": "Similar-triangles proof",
   "desc": "Standard proof; date of first use unknown."
  },
  {
   "when": "c. 300 BCE",
   "title": "Euclid, Elements Book VI (VI.4, VI.8, VI.31)",
   "desc": "Book VI develops similarity: VI.4 (proportional sides in equiangular triangles), VI.8 (the altitude from the right angle creates triangles similar to the whole and to each other — the exact step this proof uses), and VI.31 (the figure on the hypotenuse equals the sum of the similar figures on the legs — the generalised Pythagoras, proved by dropping the perpendicular AD and adding the proportions). Source: MN-SRC-000046 (Joyce edition, verified live 6 Dec 2026)."
  }
 ],
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-05",
   "by": "MN-AGT-000001",
   "reason": "Initial entry in the relational model (Step 1). Formerly prose in the prototype's alternatives list; now a first-class proof record. Its reliance on Book VI similarity theory is flagged as an unmodelled dependency.",
   "changes": "Created."
  },
  {
   "version": 2,
   "date": "2026-12-06",
   "by": "MN-AGT-000001",
   "reason": "Cycle 20: Wave 2 Batch 2 admissions (Divergence of the Harmonic Series, AM-GM Inequality, Intermediate Value Theorem) with Lean verification; six-layer evidence fields (challenge logs, computational checks, Proof Journey levels); guided path to the irrationality of sqrt(2); Book VI similarity source for the similar-triangles proof of Pythagoras; Level 4 pathway. Cycle 20b: MN-DEP-000025 (AM-GM proved using induction via Cauchy route MN-PRF-000026) answering Gemini Cycle 20 verdict Q1.",
   "changes": "Changed field(s): ancestry_historical, ancestry_logical, publication_reference, source_url"
  }
 ]
}
````

#### MN-SRC-000008 (changed)

````json
{
 "id": "MN-SRC-000008",
 "type": "other",
 "title": "Mathlib v4.36.0 (Lean 4 formal mathematics library), pinned revision",
 "authors": [
  "unknown"
 ],
 "publication_reference": "Mathlib v4.36.0, commit fc4f59e577feb1a4956671bc04ac18aaaf8cd842; declarations verified live by grep against .lake/packages/mathlib/ at that revision, 5 Dec 2026 (audit §6.6, §18.8)",
 "source_url": "https://github.com/leanprover-community/mathlib4",
 "date": "2026",
 "peer_reviewed": "no",
 "source_party": "Mathlib community",
 "verified_live": "2026-12-05 (local grep at pinned rev; public per-file doc URLs not yet verified live — see model README gap note)",
 "note": "Formal source, not literature. Used as the second independent source for every theorem's PROVED status (independent formal check by a different party from the original authors) and as the evidence for dimension 3.",
 "supports_theorems": [
  "MN-THM-000001",
  "MN-THM-000002",
  "MN-THM-000003",
  "MN-THM-000004",
  "MN-THM-000005",
  "MN-THM-000006",
  "MN-THM-000007",
  "MN-THM-000008",
  "MN-THM-000009",
  "MN-THM-000010",
  "MN-THM-000011",
  "MN-THM-000012",
  "MN-THM-000013",
  "MN-THM-000014",
  "MN-THM-000015",
  "MN-THM-000016"
 ],
 "source_type": "repo",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-05",
   "by": "MN-AGT-000001",
   "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
   "changes": "Added revision_history v1 (no content change)."
  },
  {
   "version": 2,
   "date": "2026-12-06",
   "by": "MN-AGT-000001",
   "reason": "Cycle 13: admit FTA (MN-THM-000005) as theorem #5 and mint MN-VRF-000007 from the pipeline PASS run run-20261206T003638496123Z.json (23 checks, 0 failures) — closes the unmodelled unique-factorisation dependency of MN-PRF-000006 (theorem-to-theorem edge sqrt2 -> fta). Single regeneration: the two-phase staging is folded into one anchored step so the anchor's prev_* fields pin the Cycle 12 base.",
   "changes": "Changed field(s): supports_theorems"
  },
  {
   "version": 3,
   "date": "2026-12-06",
   "by": "MN-AGT-000001",
   "reason": "Cycle 14: admit Euclid's Lemma (MN-THM-000006) as theorem #6 + FTA data fixes per Gemini Cycle 14 verdict (a)1-(a)2 (VRF-000007 duration 13.3->18.1; THM-000005 dependents []->[MN-THM-000002]) + T13f prerequisites/dependents symmetry check",
   "changes": "Changed field(s): supports_theorems"
  },
  {
   "version": 4,
   "date": "2026-12-06",
   "by": "MN-AGT-000001",
   "reason": "Cycle 15: Gemini Cycle 15 verdict fixes (VRF-000008 log 23->24 checks) + Bézout's Identity admitted as theorem #7 (MN-THM-000007) with MN-VRF-000009 minted from pipeline PASS run run-20261206T013649514264Z.json",
   "changes": "Changed field(s): supports_theorems"
  },
  {
   "version": 5,
   "date": "2026-12-06",
   "by": "MN-AGT-000001",
   "reason": "Cycle 16: Fermat's Little Theorem admitted as theorem #8 (MN-THM-000008) with MN-VRF-000010 minted from pipeline PASS run run-20261206T021246938187Z.json; pre-upload fix per Gemini Cycle 17 verdict: duplicate Euler contributor record deduplicated - Leonhard Euler reuses the existing contributor record",
   "changes": "Changed field(s): supports_theorems"
  },
  {
   "version": 6,
   "date": "2026-12-06",
   "by": "MN-AGT-000001",
   "reason": "Cycle 18: re-chain from the Cycle 16 base carrying the Cycle 17 Wave 1 admissions, with the geometric-series field value corrected to match the area filter exactly (Gemini Cycle 18 verdict); the filter-option parity guard and the graph usability fixes are generator and test changes that add no model records",
   "changes": "Changed field(s): supports_theorems"
  },
  {
   "version": 7,
   "date": "2026-12-06",
   "by": "MN-AGT-000001",
   "reason": "Cycle 19: Wave 2 Batch 1 admissions (Pigeonhole Principle, Binomial Theorem, Cantor's Theorem) with Lean verification, plus pathway steps and the VerifyClassics pin update",
   "changes": "Changed field(s): supports_theorems"
  },
  {
   "version": 8,
   "date": "2026-12-06",
   "by": "MN-AGT-000001",
   "reason": "Cycle 20: Wave 2 Batch 2 admissions (Divergence of the Harmonic Series, AM-GM Inequality, Intermediate Value Theorem) with Lean verification; six-layer evidence fields (challenge logs, computational checks, Proof Journey levels); guided path to the irrationality of sqrt(2); Book VI similarity source for the similar-triangles proof of Pythagoras; Level 4 pathway. Cycle 20b: MN-DEP-000025 (AM-GM proved using induction via Cauchy route MN-PRF-000026) answering Gemini Cycle 20 verdict Q1.",
   "changes": "Changed field(s): supports_theorems"
  }
 ]
}
````

#### MN-PTH-000002 (changed)

````json
{
 "id": "MN-PTH-000002",
 "title": "Level 2 — First-Principles Reasoning",
 "discipline": "number theory",
 "level": 2,
 "steps": [
  "MN-THM-000001",
  "MN-THM-000002",
  "MN-THM-000015"
 ],
 "prerequisites": [
  "MN-PTH-000001"
 ],
 "author": [
  "MN-CON-000001"
 ],
 "status": "PROVED",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-05",
   "by": "MN-AGT-000001",
   "reason": "Initial entry in the relational model (Step 1).",
   "changes": "Created."
  },
  {
   "version": 2,
   "date": "2026-12-06",
   "by": "MN-AGT-000001",
   "reason": "Cycle 20: Wave 2 Batch 2 admissions (Divergence of the Harmonic Series, AM-GM Inequality, Intermediate Value Theorem) with Lean verification; six-layer evidence fields (challenge logs, computational checks, Proof Journey levels); guided path to the irrationality of sqrt(2); Book VI similarity source for the similar-triangles proof of Pythagoras; Level 4 pathway. Cycle 20b: MN-DEP-000025 (AM-GM proved using induction via Cauchy route MN-PRF-000026) answering Gemini Cycle 20 verdict Q1.",
   "changes": "Changed field(s): steps"
  }
 ]
}
````

#### MN-PTH-000003 (changed)

````json
{
 "id": "MN-PTH-000003",
 "title": "Level 3 — Intermediate Proof Techniques",
 "discipline": "algebra",
 "level": 3,
 "steps": [
  "MN-THM-000002",
  "MN-THM-000007",
  "MN-THM-000006",
  "MN-THM-000008",
  "MN-THM-000005",
  "MN-THM-000003",
  "MN-THM-000010",
  "MN-THM-000012",
  "MN-THM-000013",
  "MN-THM-000014"
 ],
 "prerequisites": [
  "MN-PTH-000002"
 ],
 "author": [
  "MN-CON-000001"
 ],
 "status": "PROVED",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-05",
   "by": "MN-AGT-000001",
   "reason": "Initial entry in the relational model (Step 1). Levels 4–6 do not exist yet — no pathway may point at unadmitted material.",
   "changes": "Created."
  },
  {
   "version": 2,
   "date": "2026-12-06",
   "by": "MN-AGT-000001",
   "reason": "Cycle 13: admit FTA (MN-THM-000005) as theorem #5 and mint MN-VRF-000007 from the pipeline PASS run run-20261206T003638496123Z.json (23 checks, 0 failures) — closes the unmodelled unique-factorisation dependency of MN-PRF-000006 (theorem-to-theorem edge sqrt2 -> fta). Single regeneration: the two-phase staging is folded into one anchored step so the anchor's prev_* fields pin the Cycle 12 base.",
   "changes": "Changed field(s): steps"
  },
  {
   "version": 3,
   "date": "2026-12-06",
   "by": "MN-AGT-000001",
   "reason": "Cycle 14: admit Euclid's Lemma (MN-THM-000006) as theorem #6 + FTA data fixes per Gemini Cycle 14 verdict (a)1-(a)2 (VRF-000007 duration 13.3->18.1; THM-000005 dependents []->[MN-THM-000002]) + T13f prerequisites/dependents symmetry check",
   "changes": "Changed field(s): steps"
  },
  {
   "version": 4,
   "date": "2026-12-06",
   "by": "MN-AGT-000001",
   "reason": "Cycle 15: Gemini Cycle 15 verdict fixes (VRF-000008 log 23->24 checks) + Bézout's Identity admitted as theorem #7 (MN-THM-000007) with MN-VRF-000009 minted from pipeline PASS run run-20261206T013649514264Z.json",
   "changes": "Changed field(s): steps"
  },
  {
   "version": 5,
   "date": "2026-12-06",
   "by": "MN-AGT-000001",
   "reason": "Cycle 16: Fermat's Little Theorem admitted as theorem #8 (MN-THM-000008) with MN-VRF-000010 minted from pipeline PASS run run-20261206T021246938187Z.json; pre-upload fix per Gemini Cycle 17 verdict: duplicate Euler contributor record deduplicated - Leonhard Euler reuses the existing contributor record",
   "changes": "Changed field(s): steps"
  },
  {
   "version": 6,
   "date": "2026-12-06",
   "by": "MN-AGT-000001",
   "reason": "Cycle 18: re-chain from the Cycle 16 base carrying the Cycle 17 Wave 1 admissions, with the geometric-series field value corrected to match the area filter exactly (Gemini Cycle 18 verdict); the filter-option parity guard and the graph usability fixes are generator and test changes that add no model records",
   "changes": "Changed field(s): steps"
  },
  {
   "version": 7,
   "date": "2026-12-06",
   "by": "MN-AGT-000001",
   "reason": "Cycle 19: Wave 2 Batch 1 admissions (Pigeonhole Principle, Binomial Theorem, Cantor's Theorem) with Lean verification, plus pathway steps and the VerifyClassics pin update",
   "changes": "Changed field(s): steps"
  },
  {
   "version": 8,
   "date": "2026-12-06",
   "by": "MN-AGT-000001",
   "reason": "Cycle 20: Wave 2 Batch 2 admissions (Divergence of the Harmonic Series, AM-GM Inequality, Intermediate Value Theorem) with Lean verification; six-layer evidence fields (challenge logs, computational checks, Proof Journey levels); guided path to the irrationality of sqrt(2); Book VI similarity source for the similar-triangles proof of Pythagoras; Level 4 pathway. Cycle 20b: MN-DEP-000025 (AM-GM proved using induction via Cauchy route MN-PRF-000026) answering Gemini Cycle 20 verdict Q1.",
   "changes": "Changed field(s): steps"
  }
 ]
}
````

#### environment + scope_note (changed)

````json
{
 "environment": {
  "lean_toolchain": "4.36.0",
  "lake": "5.0.0",
  "mathlib_version": "v4.36.0",
  "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
  "verify_file": "lean-test/leantest/Leantest/VerifyClassics.lean",
  "verify_file_sha256": "938123ee6839583430581bbd1d3b4c6059c829bc501a743011dca20dbea89dd1",
  "test_file_sha256": "6aba60dad63505614c2eb0abfdb2f24d1fb4f2edda94a11206a6536cb3c71e9a",
  "verification_boundary": "Type-checked locally against Mathlib v4.36.0 (fc4f59e) pre-built .olean cache with exit 0 and standard axiom closure (propext, Classical.choice, Quot.sound); upstream proofs not recompiled from source.",
  "test_file": "lean-test/Test.lean"
 },
 "scope_note": "Proven, checkable world proofs only. Sixteen classical theorems (Cycle 20: six-layer evidence model, Proof Journey Levels 0-4, guided paths). NQE Theorem 8.7 is NOT in this model (pulled out by Jake, 5 Dec 2026, awaiting human review). No conjecture, open problem or unproven claim is content here."
}
````

### 3.11 chain-anchor.json (full)

````json
{
 "anchor_version": 1,
 "model_file": "model/mathnet-model-v1.json",
 "model_sha256": "5eb9243e309a4a40aedc031d1c139abe9ae983276e4308e21a0b4fefdbf0436c",
 "chain_tip_record_id": "MN-GP-000001",
 "chain_tip_sha256": "cda8452cd2021074b94ff3e6d2d13cfed24222c17c55862958f32b5117a87c6b",
 "chain_cumulative_sha256": "a8d541dbc14007a87fa50a7fac28cdd6117472eb905b9c92a86284c2af1a44ee",
 "chain_length": 178,
 "manifest_counts": {
  "theorems": 16,
  "proofs": 28,
  "formal_proofs": 17,
  "verification_runs": 18,
  "sources": 46,
  "dependencies": 25,
  "contributors": 16,
  "pathways": 4,
  "concepts": 6,
  "ai_agents": 1,
  "guided_paths": 1
 },
 "prev_chain_tip_sha256": "5dda97330319b8711de0d80b378ef7975b80f09ee52f820607c41a799f9a6aab",
 "prev_chain_cumulative_sha256": "7d0e180b30c72941c73c8b4d86ae174731388ce3464e57d4b50fab3bbe711cb5",
 "prev_chain_length": 145,
 "tombstones_sha256": "3f7472b17ed6b2a126b620f2a385c752c673dcd3884312423954c8d50187b478",
 "environment_sha256": "cf5c98803df04d49807d470f6aef3dee2ec8b578d201c3214769691a80ac6775",
 "tombstone_count": 1,
 "tombstone_hashes": [
  "64ef62fe1cc5779b67b9c23605ceb4110d6adcd94ca72f96b8fbb1aaf3366424"
 ],
 "prev_tombstones_sha256": "3f7472b17ed6b2a126b620f2a385c752c673dcd3884312423954c8d50187b478",
 "prev_environment_sha256": "4c7f70e352c152c28359673207eea7967bcca0a748aa4db828d96ca53f429570",
 "anchored_utc": "2026-12-06T18:10:46.766094+00:00",
 "anchored_by": "MN-AGT-000001",
 "anchor_reason": "Cycle 20: Wave 2 Batch 2 admissions (Divergence of the Harmonic Series, AM-GM Inequality, Intermediate Value Theorem) with Lean verification; six-layer evidence fields (challenge logs, computational checks, Proof Journey levels); guided path to the irrationality of sqrt(2); Book VI similarity source for the similar-triangles proof of Pythagoras; Level 4 pathway. Cycle 20b: MN-DEP-000025 (AM-GM proved using induction via Cauchy route MN-PRF-000026) answering Gemini Cycle 20 verdict Q1."
}
````

## 4. Lean — VerifyClassics diff, pipeline run, pipeline diffs

### 4.1 VerifyClassics.lean diff -u vs Cycle 19 (c01fccbb… → 938123ee…)

````diff
--- a/lean-test/leantest/Leantest/VerifyClassics.lean (Cycle 19)
+++ b/lean-test/leantest/Leantest/VerifyClassics.lean (Cycle 20)
@@ -1,4 +1,4 @@
--- MATHNET Dimension 3 (strong path): Lean verification of thirteen classical theorems
+-- MATHNET Dimension 3 (strong path): Lean verification of sixteen classical theorems
 -- Project: leantest, Mathlib v4.36.0 (rev fc4f59e577feb1a4956671bc04ac18aaaf8cd842)
 -- Each `example` below is proved by `exact` applied to the exact Mathlib
 -- declaration named in the comment, so the Lean kernel must resolve and
@@ -29,6 +29,10 @@
 import Mathlib.Data.Fintype.Pigeonhole
 import Mathlib.Data.Nat.Choose.Sum
 import Mathlib.Logic.Function.Basic
+import Mathlib.Analysis.PSeries
+import Mathlib.Analysis.MeanInequalities
+import Mathlib.Analysis.SpecialFunctions.Pow.Real
+import Mathlib.Topology.Order.IntermediateValue
 
 open Finset
 
@@ -220,6 +224,66 @@
 example {α : Type*} (f : α → Set α) : ¬ Function.Surjective f :=
   Function.cantor_surjective f
 
+/- Divergence of the Harmonic Series (MN-THM-000014): the harmonic
+    series ∑ 1/n does not converge — its partial sums grow without
+    bound even though the terms tend to 0.
+    Mathlib declaration: `Real.not_summable_one_div_natCast`
+    Source: Mathlib/Analysis/PSeries.lean, line 355 (verified
+    6 Dec 2026 against rev fc4f59e; doc comment: "Harmonic series
+    is not unconditionally summable."). The companion
+    `Real.tendsto_sum_range_one_div_nat_succ_atTop`, same file
+    line 359 (doc comment: "**Divergence of the Harmonic
+    Series**"), states the partial sums tend to atTop; it is NOT
+    the declaration used — `not_summable_one_div_natCast` is the
+    primary declaration because it states non-summability
+    directly, and the tendsto form is derived from it in
+    Mathlib's own proof. -/
+example : ¬ Summable (fun n => 1 / n : ℕ → ℝ) :=
+  Real.not_summable_one_div_natCast
+
+/- AM–GM Inequality (MN-THM-000015), classical two-variable form:
+    for non-negative a b, √(a * b) ≤ (a + b) / 2. Proved here from
+    the weighted two-variable declaration at weights 1/2, 1/2:
+    a^(1/2) * b^(1/2) ≤ (1/2) * a + (1/2) * b, with
+    `Real.sqrt_eq_rpow` (√x = x^(1/2), Mathlib/Analysis/
+    SpecialFunctions/Pow/Real.lean, line 990) and `Real.mul_rpow`
+    ((x * y) ^ z = x ^ z * y ^ z for 0 ≤ x, 0 ≤ y, same file
+    line 476) converting √(a * b) to a^(1/2) * b^(1/2).
+    Mathlib declaration: `Real.geom_mean_le_arith_mean2_weighted`
+    Source: Mathlib/Analysis/MeanInequalities.lean, line 389
+    (verified 6 Dec 2026 against rev fc4f59e; statement:
+    p₁ ^ w₁ * p₂ ^ w₂ ≤ w₁ * p₁ + w₂ * p₂ given 0 ≤ w₁, 0 ≤ w₂,
+    0 ≤ p₁, 0 ≤ p₂ and w₁ + w₂ = 1). NOT the NNReal version
+    (same file, line 364) and NOT the ENNReal version (line 461). -/
+example (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) :
+    Real.sqrt (a * b) ≤ (a + b) / 2 := by
+  have h := Real.geom_mean_le_arith_mean2_weighted
+    (w₁ := (1 : ℝ) / 2) (w₂ := (1 : ℝ) / 2) (p₁ := a) (p₂ := b)
+    (by norm_num) (by norm_num) ha hb (by norm_num)
+  calc Real.sqrt (a * b) = a ^ ((1 : ℝ) / 2) * b ^ ((1 : ℝ) / 2) := by
+        rw [Real.sqrt_eq_rpow, Real.mul_rpow ha hb]
+    _ ≤ (1 : ℝ) / 2 * a + (1 : ℝ) / 2 * b := h
+    _ = (a + b) / 2 := by ring
+
+/- Intermediate Value Theorem (MN-THM-000016), real form: a
+    function continuous on [a, b] takes every value between f a
+    and f b — Set.Icc (f a) (f b) ⊆ f '' Set.Icc a b.
+    Mathlib declaration: `intermediate_value_Icc`
+    Source: Mathlib/Topology/Order/IntermediateValue.lean,
+    line 586 (verified 6 Dec 2026 against rev fc4f59e; doc
+    comment: "**Intermediate Value Theorem** for continuous
+    functions on closed intervals, case `f a ≤ t ≤ f b`").
+    The declaration is general (α a conditionally complete linear
+    order, δ a linear order with the order topology); the
+    example below instantiates it at ℝ → ℝ. NOT
+    `intermediate_value_Icc'` (same file, line 592 — the
+    f a ≥ t ≥ f b case) and NOT `intermediate_value_uIcc`
+    (the unordered case). -/
+example {a b : ℝ} (hab : a ≤ b) {f : ℝ → ℝ}
+    (hf : ContinuousOn f (Set.Icc a b)) :
+    Set.Icc (f a) (f b) ⊆ f '' Set.Icc a b :=
+  intermediate_value_Icc hab hf
+
 -- Axiom cleanliness audit (each must report only standard axioms, no sorryAx).
 #print axioms Nat.infinite_setOfPred_prime
 #print axioms irrational_sqrt_two
@@ -235,3 +299,6 @@
 #print axioms Fintype.exists_ne_map_eq_of_card_lt
 #print axioms add_pow
 #print axioms Function.cantor_surjective
+#print axioms Real.not_summable_one_div_natCast
+#print axioms Real.geom_mean_le_arith_mean2_weighted
+#print axioms intermediate_value_Icc
````

### 4.2 Pipeline run run-20261206T165059156430Z.json (full — checks + axiom map)

````json
{
  "pipeline": "MATHNET Cycle 17 \u2014 automated Lean verification (Step 2, v6)",
  "run_started_utc": "2026-12-06T16:50:48.999152+00:00",
  "run_finished_utc": "2026-12-06T16:50:59.156272+00:00",
  "result": "PASS",
  "result_kind": "pass",
  "consecutive_errors": 0,
  "consecutive_timeouts": 0,
  "escalation": null,
  "mint_decision": {
    "mint_required": false,
    "reason": "result PASS (pass) is not a status-changing verification failure; no mint."
  },
  "boundary": "Type-checked locally against Mathlib v4.36.0 (fc4f59e) pre-built .olean cache with exit 0 and standard axiom closure (propext, Classical.choice, Quot.sound); upstream proofs not recompiled from source.",
  "environment": {
    "lean_toolchain": "leanprover/lean4:v4.36.0",
    "pinned_lean_toolchain": "4.36.0",
    "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
    "pinned_mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
    "verify_file": "lean-test/leantest/Leantest/VerifyClassics.lean",
    "verify_file_sha256": "938123ee6839583430581bbd1d3b4c6059c829bc501a743011dca20dbea89dd1",
    "pinned_sha256": "938123ee6839583430581bbd1d3b4c6059c829bc501a743011dca20dbea89dd1",
    "test_file": "lean-test/Test.lean",
    "test_file_sha256": "6aba60dad63505614c2eb0abfdb2f24d1fb4f2edda94a11206a6536cb3c71e9a",
    "pinned_test_file_sha256": "6aba60dad63505614c2eb0abfdb2f24d1fb4f2edda94a11206a6536cb3c71e9a"
  },
  "verifyclassics": {
    "exit_code": 0,
    "duration_seconds": 7.8,
    "axioms": {
      "Nat.infinite_setOfPred_prime": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "irrational_sqrt_two": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "Finset.sum_range_id": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "Nat.primeFactorsList_unique": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "Nat.Prime.dvd_mul": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "Int.gcd_eq_gcd_ab": [
        "propext",
        "Quot.sound"
      ],
      "ZMod.pow_card_sub_one_eq_one": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "EuclideanGeometry.angle_add_angle_add_angle_eq_pi": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "geom_sum_eq": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "Fintype.exists_ne_map_eq_of_card_lt": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "add_pow": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "Real.not_summable_one_div_natCast": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "Real.geom_mean_le_arith_mean2_weighted": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "intermediate_value_Icc": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "Function.cantor_surjective": []
    },
    "stdout": "'Nat.infinite_setOfPred_prime' depends on axioms: [propext, Classical.choice, Quot.sound]\n'irrational_sqrt_two' depends on axioms: [propext, Classical.choice, Quot.sound]\n'Finset.sum_range_id' depends on axioms: [propext, Classical.choice, Quot.sound]\n'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two' depends on axioms: [propext,\n Classical.choice,\n Quot.sound]\n'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero' depends on axioms: [propext, Classical.choice, Quot.sound]\n'Nat.primeFactorsList_unique' depends on axioms: [propext, Classical.choice, Quot.sound]\n'Nat.Prime.dvd_mul' depends on axioms: [propext, Classical.choice, Quot.sound]\n'Int.gcd_eq_gcd_ab' depends on axioms: [propext, Quot.sound]\n'ZMod.pow_card_sub_one_eq_one' depends on axioms: [propext, Classical.choice, Quot.sound]\n'EuclideanGeometry.angle_add_angle_add_angle_eq_pi' depends on axioms: [propext, Classical.choice, Quot.sound]\n'geom_sum_eq' depends on axioms: [propext, Classical.choice, Quot.sound]\n'Fintype.exists_ne_map_eq_of_card_lt' depends on axioms: [propext, Classical.choice, Quot.sound]\n'add_pow' depends on axioms: [propext, Classical.choice, Quot.sound]\n'Function.cantor_surjective' does not depend on any axioms\n'Real.not_summable_one_div_natCast' depends on axioms: [propext, Classical.choice, Quot.sound]\n'Real.geom_mean_le_arith_mean2_weighted' depends on axioms: [propext, Classical.choice, Quot.sound]\n'intermediate_value_Icc' depends on axioms: [propext, Classical.choice, Quot.sound]\n",
    "stderr": ""
  },
  "test_lean": {
    "exit_code": 0,
    "duration_seconds": 1.3,
    "stdout": "two_plus_two : 2 + 2 = 4\nthree_dvd_twelve : 3 \u2223 12\n",
    "stderr": "",
    "axioms_probe_exit_code": 0,
    "axioms": {
      "three_dvd_twelve": [
        "propext"
      ],
      "two_plus_two": [],
      "add_comm_example": [],
      "sum_first_three": []
    },
    "axiom_reasons": {
      "two_plus_two": "rfl on a closed Nat equality \u2014 no axioms.",
      "three_dvd_twelve": "`by decide` on 3 \u2223 12: propext enters via Nat's Decidable instance for (\u2223) (decidable_of_iff), not via of_decide_eq_true (probe-verified axiom-free, Cycle 4).",
      "add_comm_example": "Nat.add_comm is a core-Lean theorem \u2014 no axioms.",
      "sum_first_three": "rfl on a closed Nat equality \u2014 no axioms."
    },
    "axiom_reasons_note": "Documentation only \u2014 the enforced gate is the per-declaration upper bound axiom_max_bounds (Cycle 8); a reason string is never evidence by itself.",
    "axiom_max_bounds": {
      "two_plus_two": [],
      "three_dvd_twelve": [
        "propext"
      ],
      "add_comm_example": [],
      "sum_first_three": []
    },
    "axioms_probe_stdout": "two_plus_two : 2 + 2 = 4\nthree_dvd_twelve : 3 \u2223 12\n'two_plus_two' does not depend on any axioms\n'three_dvd_twelve' depends on axioms: [propext]\n'add_comm_example' does not depend on any axioms\n'sum_first_three' does not depend on any axioms\n",
    "axioms_probe_stderr": ""
  },
  "checks": [
    {
      "name": "verify_file_path_resolves",
      "ok": true,
      "detail": "'lean-test/leantest/Leantest/VerifyClassics.lean' (repo-relative)"
    },
    {
      "name": "test_file_path_resolves",
      "ok": true,
      "detail": "'lean-test/Test.lean' (repo-relative)"
    },
    {
      "name": "formal_proofs_carry_lean_declarations",
      "ok": true,
      "detail": "mathlib_declaration values: ['Nat.infinite_setOfPred_prime', 'irrational_sqrt_two', 'Finset.sum_range_id', 'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two', 'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero', 'Nat.primeFactorsList_unique', 'Nat.Prime.dvd_mul', 'Int.gcd_eq_gcd_ab', 'ZMod.pow_card_sub_one_eq_one', 'EuclideanGeometry.angle_add_angle_add_angle_eq_pi', 'geom_sum_eq', 'Fintype.exists_ne_map_eq_of_card_lt', 'add_pow', 'Function.cantor_surjective', 'Real.not_summable_one_div_natCast', 'Real.geom_mean_le_arith_mean2_weighted', 'intermediate_value_Icc']"
    },
    {
      "name": "verify_file_sha256_matches_model",
      "ok": true,
      "detail": "938123ee6839\u2026 vs pinned 938123ee6839\u2026"
    },
    {
      "name": "lean_toolchain_matches_model",
      "ok": true,
      "detail": "'leanprover/lean4:v4.36.0' vs pinned 'leanprover/lean4:v4.36.0'"
    },
    {
      "name": "mathlib_rev_matches_model",
      "ok": true,
      "detail": "fc4f59e577fe\u2026 vs pinned fc4f59e577fe\u2026"
    },
    {
      "name": "test_file_sha256_matches_model",
      "ok": true,
      "detail": "6aba60dad635\u2026 vs pinned 6aba60dad635\u2026"
    },
    {
      "name": "olean_cache_present",
      "ok": true,
      "detail": "2 expected .olean files present"
    },
    {
      "name": "no_sorry_in_verify_file",
      "ok": true,
      "detail": "hits=[]"
    },
    {
      "name": "no_sorry_in_test_file",
      "ok": true,
      "detail": "hits=[]"
    },
    {
      "name": "verifyclassics_exit_0",
      "ok": true,
      "detail": "exit=0 duration=7.8s"
    },
    {
      "name": "axioms_parse",
      "ok": true,
      "detail": "parsed 17 declarations"
    },
    {
      "name": "axioms_every_declaration_has_explicit_max_bound",
      "ok": true,
      "detail": "17 declarations, all with explicit max bounds"
    },
    {
      "name": "axioms_Nat.infinite_setOfPred_prime_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']"
    },
    {
      "name": "axioms_irrational_sqrt_two_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']"
    },
    {
      "name": "axioms_Finset.sum_range_id_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']"
    },
    {
      "name": "axioms_EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']"
    },
    {
      "name": "axioms_norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']"
    },
    {
      "name": "axioms_Nat.primeFactorsList_unique_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']"
    },
    {
      "name": "axioms_Nat.Prime.dvd_mul_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']"
    },
    {
      "name": "axioms_Int.gcd_eq_gcd_ab_within_max",
      "ok": true,
      "detail": "got=['propext', 'Quot.sound'] max=['propext', 'Quot.sound']"
    },
    {
      "name": "axioms_ZMod.pow_card_sub_one_eq_one_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']"
    },
    {
      "name": "axioms_EuclideanGeometry.angle_add_angle_add_angle_eq_pi_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']"
    },
    {
      "name": "axioms_geom_sum_eq_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']"
    },
    {
      "name": "axioms_Fintype.exists_ne_map_eq_of_card_lt_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']"
    },
    {
      "name": "axioms_add_pow_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']"
    },
    {
      "name": "axioms_Function.cantor_surjective_within_max",
      "ok": true,
      "detail": "got=[] max=[]"
    },
    {
      "name": "axioms_Real.not_summable_one_div_natCast_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']"
    },
    {
      "name": "axioms_Real.geom_mean_le_arith_mean2_weighted_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']"
    },
    {
      "name": "axioms_intermediate_value_Icc_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']"
    },
    {
      "name": "axioms_all_expected_present",
      "ok": true,
      "detail": "found=17 expected=17"
    },
    {
      "name": "test_lean_exit_0",
      "ok": true,
      "detail": "exit=0 duration=1.3s"
    },
    {
      "name": "test_axioms_parse",
      "ok": true,
      "detail": "parsed 4 declarations"
    },
    {
      "name": "test_axioms_within_max",
      "ok": true,
      "detail": "axioms={'three_dvd_twelve': ['propext'], 'two_plus_two': [], 'add_comm_example': [], 'sum_first_three': []} violations={} max_bounds={'two_plus_two': [], 'three_dvd_twelve': ['propext'], 'add_comm_example': [], 'sum_first_three': []} (documented expectations, not a gate: {'two_plus_two': [], 'three_dvd_twelve': ['propext'], 'add_comm_example': [], 'sum_first_three': []})"
    }
  ],
  "failures": [],
  "infra_failures": [],
  "run_file": "run-20261206T165059156430Z.json"
}
````

### 4.3 verify_pipeline.py diff -u vs Cycle 19

````diff
--- a/lean-test/verify_pipeline.py (Cycle 19)
+++ b/lean-test/verify_pipeline.py (Cycle 20)
@@ -1,10 +1,24 @@
 #!/usr/bin/env python3
-"""MATHNET Cycle 17 — Automated Lean verification pipeline (Step 2, v6).
+"""MATHNET Cycle 20 — Automated Lean verification pipeline (Step 2, v6).
 
 Re-runs the Lean verification that underpins MATHNET Dimension 3 and
 records the run as a machine-readable log, so "Formally Verified" is
 never a hand-typed claim again.
 
+Cycle 20 changes (Gemini Cycle 19 verdict hardening item (iv),
+implemented 6 Dec 2026):
+  - Wave 2 Batch 2 admissions: EXPECTED_DECLS gains
+    Real.not_summable_one_div_natCast,
+    Real.geom_mean_le_arith_mean2_weighted and
+    intermediate_value_Icc (17 declarations).
+  - VERIFY_MAX_AXIOMS tightened from the derived
+    {decl: sorted(ALLOWED_AXIOMS)} to an EXPLICIT per-declaration
+    table whose bounds are the axiom sets actually observed in
+    the Cycle 20 direct type-check: Function.cantor_surjective
+    [] and Int.gcd_eq_gcd_ab [propext, Quot.sound] are now
+    genuinely gated — a Classical.choice regression into either
+    fails (unit-tested in test_verify_pipeline.py).
+
 Cycle 10 changes (Gemini Cycle 9 challenge, implemented 5 Dec 2026):
   - Axiom-gate hardening (d): test_axioms_within_max() no longer
     vacuously passes on an empty axiom map — an empty dict is a
@@ -206,6 +220,13 @@
     "Fintype.exists_ne_map_eq_of_card_lt",
     "add_pow",
     "Function.cantor_surjective",
+    # Cycle 20: Wave 2 Batch 2 admissions (Divergence of the
+    # Harmonic Series, AM–GM Inequality, Intermediate Value
+    # Theorem — declarations grepped at fc4f59e, examples +
+    # #print axioms in VerifyClassics.lean).
+    "Real.not_summable_one_div_natCast",
+    "Real.geom_mean_le_arith_mean2_weighted",
+    "intermediate_value_Icc",
 ]
 TEST_DECLS = [
     "two_plus_two",
@@ -255,12 +276,57 @@
     "add_comm_example": [],
     "sum_first_three": [],
 }
-# VerifyClassics.lean: today every declaration uses all three standard
-# axioms, so each max is the full allowed set — the SAME per-declaration
-# <= rule, which (unlike the old exact equality) lets a future
-# constructive Mathlib proof drop an axiom without failing the run.
-VERIFY_MAX_AXIOMS = {decl: sorted(ALLOWED_AXIOMS)
-                     for decl in EXPECTED_DECLS}
+# VerifyClassics.lean: EXPLICIT per-declaration max bounds (Cycle 20
+# tightening, Gemini Cycle 19 verdict hardening item (iv)). Each
+# bound is the axiom set ACTUALLY OBSERVED in the Cycle 20 direct
+# type-check of VerifyClassics.lean (6 Dec 2026, exit 0; output in
+# cycle20-work/ws-a/direct-lean-run.txt) — never assumed. The gate
+# remains set(got) <= set(MAX[decl]): a declaration may use FEWER
+# axioms than its bound (a future constructive Mathlib proof that
+# drops an axiom still passes), but never more. Tightening matters
+# for the two declarations that do NOT use the full standard set:
+# Function.cantor_surjective depends on NO axioms (the diagonal
+# argument is constructive) and Int.gcd_eq_gcd_ab uses
+# [propext, Quot.sound] only — under the old derived
+# full-allowed-set bounds, a Classical.choice regression into
+# either would have passed silently. The other fifteen
+# declarations were observed using all three standard axioms.
+VERIFY_MAX_AXIOMS = {
+    "Nat.infinite_setOfPred_prime":
+        ["propext", "Classical.choice", "Quot.sound"],
+    "irrational_sqrt_two":
+        ["propext", "Classical.choice", "Quot.sound"],
+    "Finset.sum_range_id":
+        ["propext", "Classical.choice", "Quot.sound"],
+    "EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two":
+        ["propext", "Classical.choice", "Quot.sound"],
+    "norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero":
+        ["propext", "Classical.choice", "Quot.sound"],
+    "Nat.primeFactorsList_unique":
+        ["propext", "Classical.choice", "Quot.sound"],
+    "Nat.Prime.dvd_mul":
+        ["propext", "Classical.choice", "Quot.sound"],
+    "Int.gcd_eq_gcd_ab":
+        ["propext", "Quot.sound"],
+    "ZMod.pow_card_sub_one_eq_one":
+        ["propext", "Classical.choice", "Quot.sound"],
+    "EuclideanGeometry.angle_add_angle_add_angle_eq_pi":
+        ["propext", "Classical.choice", "Quot.sound"],
+    "geom_sum_eq":
+        ["propext", "Classical.choice", "Quot.sound"],
+    "Fintype.exists_ne_map_eq_of_card_lt":
+        ["propext", "Classical.choice", "Quot.sound"],
+    "add_pow":
+        ["propext", "Classical.choice", "Quot.sound"],
+    "Function.cantor_surjective":
+        [],
+    "Real.not_summable_one_div_natCast":
+        ["propext", "Classical.choice", "Quot.sound"],
+    "Real.geom_mean_le_arith_mean2_weighted":
+        ["propext", "Classical.choice", "Quot.sound"],
+    "intermediate_value_Icc":
+        ["propext", "Classical.choice", "Quot.sound"],
+}
 
 ELAN_BIN = Path.home() / ".elan" / "bin"
 
@@ -710,7 +776,7 @@
         infra_failures.append(name)
         print(f"  ERROR {name} {detail}")
 
-    print("MATHNET Lean verification pipeline — Cycle 17 (Step 2, v6)")
+    print("MATHNET Lean verification pipeline — Cycle 20 (Step 2, v6)")
     started = datetime.now(timezone.utc).isoformat()
 
     # Defaults so a startup failure still produces a complete record.
````

### 4.4 test_verify_pipeline.py diff -u vs Cycle 19

````diff
--- a/lean-test/test_verify_pipeline.py (Cycle 19)
+++ b/lean-test/test_verify_pipeline.py (Cycle 20)
@@ -24,6 +24,7 @@
     TEST_DECLS,
     TEST_EXPECTED_AXIOMS,
     TEST_MAX_AXIOMS,
+    VERIFY_MAX_AXIOMS,
     boundary_from_model,
     classify_result,
     classify_subprocess_exit,
@@ -91,6 +92,17 @@
             "Classical.choice, Quot.sound]\n"
             "'add_pow' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
             "'Function.cantor_surjective' does not depend on any axioms\n"
+            # Cycle 20: fixture values for the three Wave 2 Batch 2
+            # declarations — these are the axiom sets actually
+            # observed in the Cycle 20 direct type-check of
+            # VerifyClassics.lean (6 Dec 2026, exit 0), matching
+            # the tightened VERIFY_MAX_AXIOMS bounds.
+            "'Real.not_summable_one_div_natCast' depends on axioms: [propext,\n"
+            "Classical.choice, Quot.sound]\n"
+            "'Real.geom_mean_le_arith_mean2_weighted' depends on axioms: "
+            "[propext, Classical.choice, Quot.sound]\n"
+            "'intermediate_value_Icc' depends on axioms: [propext, "
+            "Classical.choice, Quot.sound]\n"
         )
         result = parse_axioms(out)
         self.assertEqual(set(result), set(EXPECTED_DECLS))
@@ -406,15 +418,80 @@
             ["Nat.infinite_setOfPred_prime", "Some.New.Decl"])
         self.assertEqual(missing, ["Some.New.Decl"])
         self.assertNotIn("Some.New.Decl", max_map)
+        # Cycle 20: VERIFY_MAX_AXIOMS is an explicit tight-bound
+        # table (observed axiom sets), so the bound is compared
+        # as a set, not against the old derived sorted list.
         self.assertEqual(
-            max_map["Nat.infinite_setOfPred_prime"],
-            sorted(ALLOWED_AXIOMS))
+            set(max_map["Nat.infinite_setOfPred_prime"]),
+            set(ALLOWED_AXIOMS))
 
     def test_known_declarations_all_have_explicit_bounds(self):
         max_map, missing = explicit_max_bounds(EXPECTED_DECLS)
         self.assertEqual(missing, [])
         self.assertEqual(set(max_map), set(EXPECTED_DECLS))
 
+    def test_cycle20_tight_bounds_match_observed_axioms(self):
+        # Cycle 20 tightening (Gemini Cycle 19 verdict hardening
+        # item (iv)): every bound equals the axiom set observed
+        # in the Cycle 20 direct type-check (6 Dec 2026, exit 0).
+        # The two declarations below the full standard set are
+        # the load-bearing cases.
+        self.assertEqual(len(EXPECTED_DECLS), 17)
+        self.assertEqual(
+            VERIFY_MAX_AXIOMS["Function.cantor_surjective"], [])
+        self.assertEqual(
+            set(VERIFY_MAX_AXIOMS["Int.gcd_eq_gcd_ab"]),
+            {"propext", "Quot.sound"})
+        for decl in ("Real.not_summable_one_div_natCast",
+                     "Real.geom_mean_le_arith_mean2_weighted",
+                     "intermediate_value_Icc"):
+            self.assertEqual(set(VERIFY_MAX_AXIOMS[decl]),
+                             set(ALLOWED_AXIOMS))
+        # The observed axiom map itself passes the tightened gate.
+        observed = {decl: list(VERIFY_MAX_AXIOMS[decl])
+                    for decl in EXPECTED_DECLS}
+        ok, violations = test_axioms_within_max(
+            observed, VERIFY_MAX_AXIOMS)
+        self.assertTrue(ok, f"observed axioms violate bounds: {violations}")
+
+    def test_classical_choice_in_cantor_fails_tightened_gate(self):
+        # Injecting Classical.choice into Cantor's (empty) axiom
+        # set must FAIL — under the old derived full-allowed-set
+        # bounds this regression passed silently.
+        observed = {decl: list(VERIFY_MAX_AXIOMS[decl])
+                    for decl in EXPECTED_DECLS}
+        observed["Function.cantor_surjective"] = ["Classical.choice"]
+        ok, violations = test_axioms_within_max(
+            observed, VERIFY_MAX_AXIOMS)
+        self.assertFalse(ok)
+        self.assertEqual(
+            violations,
+            {"Function.cantor_surjective": ["Classical.choice"]})
+
+    def test_classical_choice_in_bezout_fails_tightened_gate(self):
+        # Bézout (Int.gcd_eq_gcd_ab) was observed at
+        # [propext, Quot.sound]; gaining Classical.choice must
+        # FAIL the tightened gate.
+        observed = {decl: list(VERIFY_MAX_AXIOMS[decl])
+                    for decl in EXPECTED_DECLS}
+        observed["Int.gcd_eq_gcd_ab"] = [
+            "propext", "Classical.choice", "Quot.sound"]
+        ok, violations = test_axioms_within_max(
+            observed, VERIFY_MAX_AXIOMS)
+        self.assertFalse(ok)
+        self.assertEqual(
+            violations,
+            {"Int.gcd_eq_gcd_ab": ["Classical.choice"]})
+
+    def test_dropping_an_axiom_still_passes_tightened_gate(self):
+        # The gate is <=, not equality: a future constructive
+        # proof that drops an axiom still passes.
+        observed = {decl: list(VERIFY_MAX_AXIOMS[decl])
+                    for decl in EXPECTED_DECLS}
+        observed["Int.gcd_eq_gcd_ab"] = ["propext"]
+        ok, _ = test_axioms_within_max(observed, VERIFY_MAX_AXIOMS)
+        self.assertTrue(ok)
+
     def test_no_silent_default_max_in_step_4(self):
         # The old VERIFY_MAX_AXIOMS.get(d, sorted(ALLOWED_AXIOMS))
         # default must not appear in the pipeline CODE (mirrors the
````

## 5. Computational checks (L5) — script + run

### 5.1 model/run_comp_checks.py (full)

````python
#!/usr/bin/env python3
"""MATHNET Cycle 20 — L5 computational instance checks.

L5 is one layer of MATHNET's 6-layer evidence model. It runs deterministic
computational tests of concrete instances / finite ranges for each theorem
and records the outcome in a SHA-pinned JSON file (comp-checks-run.json).

Honesty contract:
- L5 tests instances. It never proves a theorem. A PASS means "the claim
  held on every instance in the stated finite range", nothing more.
- Every check is a real test: it asserts the mathematical claim and raises
  AssertionError (via require()) on the first counterexample, so each check
  is capable of failing. The --self-test mode proves the harness catches
  deliberately wrong variants.
- Exact arithmetic (Python int / Fraction) is used wherever possible.
  Floating point is used only where unavoidable (angle-sum, one IVT
  instance) and is labelled with its tolerance in the output.
- Deterministic: no randomness anywhere. Same script -> same results
  (only the run timestamp changes).

Usage:
    python3 model/run_comp_checks.py             # run all checks, write JSON
    python3 model/run_comp_checks.py --self-test # verify harness catches
                                                 # wrong variants (writes
                                                 # no JSON)

Exit codes: 0 = success (main run: no FAIL; self-test: all wrong variants
caught and correct variants pass). 1 = a check failed / self-test failed.
2 = bad command-line usage.

Standard library only.
"""

import hashlib
import itertools
import json
import math
import platform
import sys
import time
from datetime import datetime, timezone
from fractions import Fraction
from pathlib import Path

SCRIPT_REL_PATH = "model/run_comp_checks.py"
OUTPUT_PATH = Path(__file__).resolve().parent / "comp-checks-run.json"

CANTOR_NOTE = (
    "Transfinite set-theoretic statement — finite instance testing is not "
    "applicable; machine-checked constructively in L3 with zero axioms."
)

NOTE_EXACT = (
    "Exact arithmetic (integers/fractions, no rounding). Finite-range "
    "instance test — it tests examples, it does not prove the theorem."
)


def require(cond, msg):
    """Raise AssertionError(msg) unless cond holds.

    Used instead of bare `assert` so checks still bite under `python3 -O`.
    """
    if not cond:
        raise AssertionError(msg)


class Result:
    """Outcome of one theorem check (status is 'pass' or 'not_applicable';

    failures are raised as AssertionError and converted by execute())."""

    def __init__(self, status, summary, detail):
        self.status = status
        self.summary = summary
        self.detail = detail


# --------------------------------------------------------------------------
# Shared helpers (independent implementations where cross-checks need them)
# --------------------------------------------------------------------------

def sieve(limit):
    """All primes <= limit, by the sieve of Eratosthenes."""
    if limit < 2:
        return []
    flags = [True] * (limit + 1)
    flags[0] = flags[1] = False
    for i in range(2, math.isqrt(limit) + 1):
        if flags[i]:
            for j in range(i * i, limit + 1, i):
                flags[j] = False
    return [i for i, f in enumerate(flags) if f]


def is_prime_trial(n):
    """Primality by direct trial division (independent of the sieve)."""
    if n < 2:
        return False
    for d in range(2, math.isqrt(n) + 1):
        if n % d == 0:
            return False
    return True


def smallest_prime_factor(n):
    """Smallest prime factor of n >= 2, by trial division."""
    for d in range(2, math.isqrt(n) + 1):
        if n % d == 0:
            return d
    return n


# --------------------------------------------------------------------------
# MN-THM-000001 — Infinitude of Primes
# --------------------------------------------------------------------------

def check_primes():
    primes = sieve(1000)
    require(len(primes) == 168,
            f"pi(1000) computed as {len(primes)}, expected 168")
    pset = set(primes)
    # Independent cross-check: sieve vs trial division on every n.
    for n in range(2, 1001):
        require(is_prime_trial(n) == (n in pset),
                f"sieve and trial division disagree on primality of {n}")

    first_six = sieve(50)[:6]  # 2, 3, 5, 7, 11, 13
    require(first_six == [2, 3, 5, 7, 11, 13],
            f"first six primes computed as {first_six}")
    euclid_lines = []
    prod = 1
    for k, p in enumerate(first_six, start=1):
        prod *= p
        big_n = prod + 1
        for q in first_six[:k]:
            require(big_n % q == 1,
                    f"Euclid number {big_n} (k={k}) unexpectedly "
                    f"divisible by earlier prime {q}")
        spf = smallest_prime_factor(big_n)
        require(big_n % spf == 0,
                f"smallest-prime-factor search failed for {big_n}")
        require(is_prime_trial(spf),
                f"factor {spf} of Euclid number {big_n} is not prime")
        require(spf not in first_six[:k],
                f"Euclid construction k={k}: prime factor {spf} of "
                f"{big_n} is already among the first {k} primes")
        euclid_lines.append(f"k={k}: {prod}+1={big_n}, new prime factor {spf}")

    return Result(
        "pass",
        "Counted exactly 168 primes up to 1,000, and checked Euclid's trick "
        "six times: multiply the first few primes together and add 1, and "
        "the result always has a brand-new prime factor.",
        "Sieve of Eratosthenes to 1,000, cross-checked against independent "
        "trial division for every n in 2..1000: pi(1000)=168. Euclid "
        "construction for k=1..6 (N = product of first k primes, +1; each N "
        "leaves remainder 1 modulo each of the first k primes, and its "
        "smallest prime factor — found by trial division and re-verified "
        "prime — is not among them): " + "; ".join(euclid_lines) + ".",
    )


# --------------------------------------------------------------------------
# MN-THM-000002 — Irrationality of sqrt(2)
# --------------------------------------------------------------------------

def check_sqrt2():
    q_max = 5000
    pairs = 0
    for q in range(1, q_max + 1):
        target = 2 * q * q
        bound = math.isqrt(target) + 1  # floor(sqrt(2)*q) + 1
        for p in range(1, bound + 1):
            pairs += 1
            if p * p == target:
                raise AssertionError(
                    f"counterexample: {p}^2 = 2*{q}^2, so sqrt(2) = {p}/{q}")
    return Result(
        "pass",
        "Checked every fraction with denominator up to 5,000: none of them "
        "squares to exactly 2.",
        f"Exhaustive exact-integer search: for every q in 1..{q_max} and "
        f"every p in 1..(floor(sqrt(2)*q)+1), verified p^2 != 2*q^2 "
        f"({pairs:,} (p,q) pairs tested). No fraction p/q with q <= "
        f"{q_max} squares to 2.",
    )


# --------------------------------------------------------------------------
# MN-THM-000003 — Sum of the First n Numbers
# --------------------------------------------------------------------------

def _sum_result(formula, n_max=10000):
    total = 0
    for n in range(0, n_max + 1):
        total += n
        require(total == formula(n),
                f"n={n}: direct sum 1+...+{n} = {total}, "
                f"formula gives {formula(n)}")
    return Result(
        "pass",
        "Added up 1+2+...+n the slow way for every n up to 10,000 and "
        "matched it against the shortcut formula n(n+1)/2 every time.",
        f"For every n in 0..{n_max}: running total computed by direct "
        f"addition equals n(n+1)/2 exactly ({n_max + 1:,} values, exact "
        f"integer arithmetic; n(n+1) is always even, so the division is "
        f"exact).",
    )


def check_sum():
    return _sum_result(lambda n: n * (n + 1) // 2)


# --------------------------------------------------------------------------
# MN-THM-000004 — Pythagorean Theorem
# --------------------------------------------------------------------------

def _dist2(p, q):
    dx = p[0] - q[0]
    dy = p[1] - q[1]
    return dx * dx + dy * dy


def check_pythagoras():
    # Part 1: Euclid-formula integer triples, m <= 50.
    triples = 0
    for m in range(2, 51):
        for n in range(1, m):
            a = m * m - n * n
            b = 2 * m * n
            c = m * m + n * n
            require(a * a + b * b == c * c,
                    f"Euclid triple m={m}, n={n}: {a}^2+{b}^2 != {c}^2")
            triples += 1

    # Part 2: rational-coordinate right triangles. Right angle at A.
    # B = A + s*(u,v), C = A + t*(-v,u). Perpendicularity is NOT assumed:
    # the dot product is recomputed from the coordinates and required to
    # be exactly 0; squared distances are recomputed from coordinates.
    scales = [Fraction(1, 2), Fraction(1), Fraction(3, 2),
              Fraction(2), Fraction(5, 3)]
    dirs = [(u, v) for u in range(-3, 4) for v in range(-3, 4)
            if not (u == 0 and v == 0)]
    offsets = [(Fraction(1, 3), Fraction(2, 5)),
               (Fraction(-2, 7), Fraction(1, 4)),
               (Fraction(5, 2), Fraction(-3, 2))]

    def verify_triangle(A, B, C, label):
        dot = ((B[0] - A[0]) * (C[0] - A[0])
               + (B[1] - A[1]) * (C[1] - A[1]))
        require(dot == 0,
                f"{label}: dot product at A is {dot}, not 0 — "
                f"triangle is not right-angled")
        require(_dist2(A, B) > 0 and _dist2(A, C) > 0,
                f"{label}: degenerate triangle")
        lhs = _dist2(A, B) + _dist2(A, C)
        rhs = _dist2(B, C)
        require(lhs == rhs,
                f"{label}: AB^2+AC^2 = {lhs} != BC^2 = {rhs}")

    rational = 0
    zero = (Fraction(0), Fraction(0))
    for (u, v) in dirs:
        for s in scales:
            for t in scales:
                B = (s * u, s * v)
                C = (-t * v, t * u)
                verify_triangle(zero, B, C, f"origin triangle u={u},v={v},"
                                            f"s={s},t={t}")
                rational += 1
    translated = 0
    for (u, v) in dirs:
        for (s, t) in [(Fraction(1), Fraction(1)),
                       (Fraction(3, 2), Fraction(5, 3))]:
            for (ox, oy) in offsets:
                A = (ox, oy)
                B = (ox + s * u, oy + s * v)
                C = (ox - t * v, oy + t * u)
                verify_triangle(A, B, C, f"translated triangle u={u},v={v},"
                                         f"s={s},t={t},offset=({ox},{oy})")
                translated += 1

    # Discrimination control: a non-right triangle must NOT satisfy the
    # equality (proves the equality test can tell right from non-right).
    A = (Fraction(0), Fraction(0))
    B = (Fraction(3), Fraction(0))
    C = (Fraction(1), Fraction(2))
    sides2 = sorted([_dist2(A, B), _dist2(A, C), _dist2(B, C)])
    require(sides2[0] + sides2[1] != sides2[2],
            "discrimination control failed: non-right triangle "
            "satisfied a^2+b^2=c^2")

    total = triples + rational + translated
    return Result(
        "pass",
        f"Checked {total:,} right-angled triangles exactly (integer "
        "side-length triples and fraction-coordinate triangles): the "
        "squares of the two shorter sides always add up to the square "
        "of the longest side, exactly.",
        f"Three exact families: (1) {triples:,} Euclid-formula integer "
        f"triples (a=m^2-n^2, b=2mn, c=m^2+n^2) for 2<=m<=50, 1<=n<m; "
        f"(2) {rational:,} rational-coordinate triangles with the right "
        f"angle at the origin (directions (u,v) in [-3,3]^2 minus (0,0), "
        f"leg scales in {{1/2, 1, 3/2, 2, 5/3}}); (3) {translated:,} "
        f"translated copies (right angle at (1/3,2/5), (-2/7,1/4) or "
        f"(5/2,-3/2)). In families (2)-(3) the right angle was certified "
        f"by an exact Fraction dot product equal to 0, recomputed from "
        f"the coordinates, and AB^2+AC^2=BC^2 verified exactly from "
        f"coordinates. Discrimination control: the non-right triangle "
        f"(0,0),(3,0),(1,2) correctly does NOT satisfy the equality.",
    )


# --------------------------------------------------------------------------
# MN-THM-000005 — Fundamental Theorem of Arithmetic
# --------------------------------------------------------------------------

def _factorise_trial(n):
    """Factorise by trial division with successive integers 2,3,4,..."""
    factors = []
    m = n
    d = 2
    while d * d <= m:
        while m % d == 0:
            factors.append(d)
            m //= d
        d += 1
    if m > 1:
        factors.append(m)
    return factors


def _spf_sieve(limit):
    """Smallest-prime-factor table built by sieving (independent method)."""
    spf = list(range(limit + 1))
    for i in range(2, math.isqrt(limit) + 1):
        if spf[i] == i:  # i is prime
            for j in range(i * i, limit + 1, i):
                if spf[j] == j:
                    spf[j] = i
    return spf


def _factorise_spf(n, spf):
    factors = []
    m = n
    while m > 1:
        p = spf[m]
        factors.append(p)
        m //= p
    return factors


def check_fta():
    limit = 10000
    spf = _spf_sieve(limit)
    for n in range(2, limit + 1):
        f1 = _factorise_trial(n)
        f2 = _factorise_spf(n, spf)
        require(f1 == f2,
                f"n={n}: trial division gives {f1}, spf-sieve gives {f2} "
                f"— factorisation not unique/consistent")
        prod = 1
        for p in f1:
            prod *= p
        require(prod == n, f"n={n}: factors {f1} multiply to {prod}")
        require(all(is_prime_trial(p) for p in f1),
                f"n={n}: factorisation {f1} contains a non-prime")
        require(f1 == sorted(f1),
                f"n={n}: factors {f1} not in nondecreasing order")
    return Result(
        "pass",
        "Checked every number up to 10,000: each one breaks into primes "
        "in exactly one way (two different factoring methods always "
        "agreed).",
        f"Every n in 2..{limit:,} factorised twice by independent methods "
        f"— (a) trial division by successive integers, (b) recursion on a "
        f"sieve-built smallest-prime-factor table — and the two "
        f"factorisations required to be identical ({limit - 1:,} numbers). "
        f"For each n also verified: factors multiply back to n, every "
        f"factor is prime (independent trial-division primality test), "
        f"and factors are in nondecreasing order.",
    )


# --------------------------------------------------------------------------
# MN-THM-000006 — Euclid's Lemma
# --------------------------------------------------------------------------

def check_euclid_lemma():
    primes = sieve(99)  # primes < 100
    require(len(primes) == 25,
            f"primes below 100 computed as {len(primes)}, expected 25")
    require(all(is_prime_trial(p) for p in primes),
            "sieve produced a non-prime below 100")
    bound = 200  # a, b in 0..199
    combos = 0
    hits = 0
    for p in primes:
        for a in range(bound):
            for b in range(bound):
                combos += 1
                if (a * b) % p == 0:
                    hits += 1
                    require(a % p == 0 or b % p == 0,
                            f"p={p}, a={a}, b={b}: p divides a*b but "
                            f"divides neither a nor b")
    require(hits > 0, "vacuous check: p|ab never occurred")
    # Discrimination control: the implication FAILS for composite modulus
    # 6 (6 | 2*3 but 6 divides neither 2 nor 3), proving the test
    # distinguishes prime from composite moduli.
    require((2 * 3) % 6 == 0 and 2 % 6 != 0 and 3 % 6 != 0,
            "discrimination control failed for composite modulus 6")
    return Result(
        "pass",
        "Checked a million combinations: whenever a prime divides a "
        "product, it always divides one of the two numbers being "
        "multiplied.",
        f"All {len(primes)} primes p<100, all a,b in 0..199: "
        f"{combos:,} (p,a,b) combinations tested exactly; in the "
        f"{hits:,} combinations where p|ab, p divided a or b every time. "
        f"Discrimination control: for composite modulus 6 the implication "
        f"correctly fails (6|2*3 but 6 divides neither 2 nor 3).",
    )


# --------------------------------------------------------------------------
# MN-THM-000007 — Bezout's Identity
# --------------------------------------------------------------------------

def _ext_gcd(a, b):
    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
        old_t, t = t, old_t - q * t
    return old_r, old_s, old_t


def check_bezout():
    bound = 300
    count = 0
    for a in range(0, bound + 1):
        for b in range(0, bound + 1):
            g, x, y = _ext_gcd(a, b)
            require(a * x + b * y == g,
                    f"a={a}, b={b}: {a}*{x}+{b}*{y} = {a * x + b * y} "
                    f"!= gcd {g}")
            require(g == math.gcd(a, b),
                    f"a={a}, b={b}: extended Euclid gcd {g} != "
                    f"math.gcd {math.gcd(a, b)}")
            if g > 0:
                require(a % g == 0 and b % g == 0,
                        f"a={a}, b={b}: gcd {g} does not divide both")
            count += 1
    return Result(
        "pass",
        "For every pair of numbers up to 300, found integers x and y "
        "(positive, negative or zero) making ax+by exactly equal to "
        "the pair's greatest common divisor.",
        f"Extended Euclidean algorithm run on all {count:,} pairs (a,b) "
        f"with 0<=a,b<={bound} (zeros included; gcd(0,0)=0 by the "
        f"standard convention). For each pair: a*x+b*y=g verified "
        f"exactly, g cross-checked against math.gcd, and g verified to "
        f"divide both a and b.",
    )


# --------------------------------------------------------------------------
# MN-THM-000008 — Fermat's Little Theorem
# --------------------------------------------------------------------------

def _fermat_result(primes, exponent_fn):
    count = 0
    for p in primes:
        e = exponent_fn(p)
        for a in range(1, p):
            r = pow(a, e, p)
            require(r == 1,
                    f"p={p}, a={a}: a^{e} mod p = {r}, expected 1")
            count += 1
    return Result(
        "pass",
        "For every prime under 500 and every a from 1 to p-1, a^(p-1) "
        "leaves remainder 1 when divided by p — checked every case.",
        f"All {len(primes)} primes p<500 (sieve, each re-verified prime "
        f"by trial division), all a in 1..p-1: pow(a, p-1, p)==1 verified "
        f"for {count:,} (p,a) pairs. Discrimination control: composite "
        f"modulus 15 correctly fails (2^14 mod 15 = 4, not 1).",
    )


def check_fermat():
    primes = sieve(499)
    require(len(primes) == 95,
            f"primes below 500 computed as {len(primes)}, expected 95")
    require(all(is_prime_trial(p) for p in primes),
            "sieve produced a non-prime below 500")
    result = _fermat_result(primes, lambda p: p - 1)
    require(pow(2, 14, 15) != 1,
            "discrimination control failed: 2^14 mod 15 == 1")
    return result


# --------------------------------------------------------------------------
# MN-THM-000009 — Sum of Angles of a Triangle (floating point)
# --------------------------------------------------------------------------

def _angle_at(p, q, r):
    """Angle PQR (at q) in radians, float, via atan2(|cross|, dot)."""
    ux, uy = p[0] - q[0], p[1] - q[1]
    vx, vy = r[0] - q[0], r[1] - q[1]
    cross = ux * vy - uy * vx
    dot = ux * vx + uy * vy
    return math.atan2(abs(cross), dot)


def check_angle_sum():
    tol = 1e-9
    triangles = []
    # Integer-coordinate family: A=(0,0), B=(a,b), C=(c,d).
    for a in range(1, 6):
        for b in range(0, 4):
            for c in range(0, 4):
                for d in range(1, 6):
                    if a * d - b * c != 0:  # exact non-degeneracy
                        triangles.append(((0, 0), (a, b), (c, d)))
    # Fraction-coordinate family: B=(a/2, b/3), C=(c/3, d/2).
    for a in range(1, 6):
        for b in range(0, 4):
            for c in range(0, 4):
                for d in range(1, 6):
                    B = (Fraction(a, 2), Fraction(b, 3))
                    C = (Fraction(c, 3), Fraction(d, 2))
                    if B[0] * C[1] - B[1] * C[0] != 0:
                        triangles.append(((Fraction(0), Fraction(0)), B, C))
    max_dev = 0.0
    for (A, B, C) in triangles:
        Af = (float(A[0]), float(A[1]))
        Bf = (float(B[0]), float(B[1]))
        Cf = (float(C[0]), float(C[1]))
        s = (_angle_at(Bf, Af, Cf) + _angle_at(Af, Bf, Cf)
             + _angle_at(Af, Cf, Bf))
        dev = abs(s - math.pi)
        if dev > max_dev:
            max_dev = dev
        require(dev < tol,
                f"triangle A={A}, B={B}, C={C}: angle sum {s!r} "
                f"deviates from pi by {dev:.3e} (>= {tol:.0e})")
    return Result(
        "pass",
        f"Measured the three angles of {len(triangles):,} triangles "
        "(floating-point measurement): they always add up to 180 degrees "
        "(π radians), to within a billionth of a radian.",
        f"{len(triangles):,} deterministic triangles (integer coordinates "
        f"A=(0,0), B=(a,b), C=(c,d) with a in 1..5, b in 0..3, c in 0..3, "
        f"d in 1..5; plus a half/third-fraction coordinate family). "
        f"Non-degeneracy (non-collinearity) certified exactly by integer/"
        f"Fraction cross products before float conversion. Angles via "
        f"atan2(|cross|, dot); largest observed |angle sum - pi| = "
        f"{max_dev:.3e} radians, required < 1e-9.",
    )


# --------------------------------------------------------------------------
# MN-THM-000010 — Sum of a Geometric Series
# --------------------------------------------------------------------------

def check_geom_sum():
    rs = [Fraction(1, 2), Fraction(2, 3), Fraction(-1, 3),
          Fraction(5, 4), Fraction(-3, 2)]
    n_max = 60
    count = 0
    for r in rs:
        partial = Fraction(0)
        power = Fraction(1)  # r^n at loop entry for current n
        for n in range(0, n_max + 1):
            formula = (1 - r ** n) / (1 - r)
            require(partial == formula,
                    f"r={r}, n={n}: partial sum {partial} != "
                    f"(1-r^n)/(1-r) = {formula}")
            partial += power
            power *= r
            count += 1
    return Result(
        "pass",
        "Added up geometric series term by term with exact fractions "
        "for five different ratios: the totals always matched the "
        "shortcut formula exactly.",
        f"Ratios r in {{1/2, 2/3, -1/3, 5/4, -3/2}}, n (number of terms) "
        f"in 0..{n_max}: term-by-term Fraction sum of r^0+...+r^(n-1) "
        f"required to equal (1-r^n)/(1-r) exactly — {count} (r,n) cases, "
        f"all exact, including negative and greater-than-1 ratios.",
    )


# --------------------------------------------------------------------------
# MN-THM-000011 — Pigeonhole Principle
# --------------------------------------------------------------------------

def _pigeonhole_exhaustive(items, boxes):
    """Require every assignment of `items` items to `boxes` boxes to
    put at least 2 items in some box. Returns assignments tested."""
    total = 0
    for assignment in itertools.product(range(boxes), repeat=items):
        total += 1
        counts = [0] * boxes
        for box in assignment:
            counts[box] += 1
        require(max(counts) >= 2,
                f"assignment {assignment} puts {items} items into "
                f"{boxes} boxes with no box holding 2+ items")
    return total


def _pigeonhole_result(items, boxes):
    total = _pigeonhole_exhaustive(items, boxes)
    return Result("pass", "", f"{total} assignments")


def check_pigeonhole():
    t1 = _pigeonhole_exhaustive(4, 3)   # 81
    t2 = _pigeonhole_exhaustive(5, 4)   # 1024
    t3 = _pigeonhole_exhaustive(6, 5)   # 15625
    require((t1, t2, t3) == (81, 1024, 15625),
            f"assignment counts {(t1, t2, t3)} != (81, 1024, 15625)")

    # Counting check at larger scale: 101 items, 100 boxes. Assign items
    # greedily to distinct boxes; after 100 items every box is used, so
    # item 101 has no unused box — a collision is forced.
    boxes = 100
    used = set()
    for item in range(boxes):
        require(item not in used, "greedy assignment reused a box")
        used.add(item)
    require(len(used) == boxes and all(b in used for b in range(boxes)),
            "counting check failed: an unused box remained for item 101")

    # Sharpness: 100 items in 100 boxes CAN avoid a collision (identity
    # assignment), so the bound items > boxes is exactly where the
    # principle starts to bite.
    identity = list(range(boxes))
    require(len(set(identity)) == boxes,
            "sharpness control failed: identity assignment collided")

    return Result(
        "pass",
        "Checked every possible way of putting 4 items into 3 boxes, "
        "5 into 4, and 6 into 5: some box always ended up with at least "
        "two items.",
        f"Exhaustive enumeration of all assignments: 4 items->3 boxes "
        f"({t1} assignments), 5->4 ({t2:,}), 6->5 ({t3:,}) — every "
        f"assignment has a box with >=2 items. Larger counting check: "
        f"101 items into 100 boxes — greedy one-per-box assignment "
        f"exhausts all 100 boxes after 100 items, leaving no unused box "
        f"for item 101. Sharpness control: 100 items into 100 boxes can "
        f"avoid collision (identity assignment), so the threshold is "
        f"exactly items > boxes.",
    )


# --------------------------------------------------------------------------
# MN-THM-000012 — Binomial Theorem
# --------------------------------------------------------------------------

def check_binomial():
    n_max = 20
    eval_pairs = [(2, 3), (-3, 5), (7, -2), (1, 1), (0, 4)]
    coeffs = [1]  # coefficients of (x+y)^0
    pascal_checks = 0
    eval_checks = 0
    for n in range(0, n_max + 1):
        expected = [math.comb(n, k) for k in range(n + 1)]
        require(coeffs == expected,
                f"n={n}: polynomial multiplication gives {coeffs}, "
                f"binomial coefficients are {expected}")
        for (x, y) in eval_pairs:
            lhs = (x + y) ** n
            rhs = sum(coeffs[k] * (x ** k) * (y ** (n - k))
                      for k in range(n + 1))
            require(lhs == rhs,
                    f"n={n}, x={x}, y={y}: (x+y)^n={lhs} != "
                    f"sum C(n,k)x^k y^(n-k)={rhs}")
            eval_checks += 1
        # Multiply by (x+y) once more; verify Pascal's recurrence on the
        # computed coefficients themselves (independent of math.comb).
        nxt = [0] * (n + 2)
        for i, c in enumerate(coeffs):
            nxt[i] += c
            nxt[i + 1] += c
        for k in range(1, n + 1):
            require(nxt[k] == coeffs[k - 1] + coeffs[k],
                    f"Pascal recurrence fails at n={n + 1}, k={k}: "
                    f"{nxt[k]} != {coeffs[k - 1]}+{coeffs[k]}")
            pascal_checks += 1
        coeffs = nxt
    return Result(
        "pass",
        "Multiplied out (x+y)^n step by step up to n=20: the "
        "coefficients always matched the binomial coefficients exactly.",
        f"Polynomial multiplication with exact integer coefficients for "
        f"n=0..{n_max}: coefficients of (x+y)^n required to equal "
        f"C(n,k) (math.comb) at every n; Pascal's recurrence "
        f"C(n+1,k)=C(n,k-1)+C(n,k) verified on the multiplied-out "
        f"coefficients themselves ({pascal_checks} recurrence checks); "
        f"numeric evaluation (x+y)^n = sum C(n,k) x^k y^(n-k) verified "
        f"exactly for (x,y) in {eval_pairs} at every n "
        f"({eval_checks} evaluations).",
    )


# --------------------------------------------------------------------------
# MN-THM-000013 — Cantor's Theorem (not applicable)
# --------------------------------------------------------------------------

def check_cantor():
    return Result(
        "not_applicable",
        "Not applicable — this theorem is about infinite sets, so "
        "testing finite examples cannot check it. It is machine-checked "
        "in the Lean layer (L3) instead.",
        "No finite instance check was run, deliberately: any finite test "
        "would test a different (finite) statement and could mislead. "
        "Coverage for this theorem comes from L1 (literature), L2 "
        "(structured proof) and L3 (Lean, zero axioms).",
    )


# --------------------------------------------------------------------------
# MN-THM-000014 — Harmonic series diverges
# --------------------------------------------------------------------------

def check_harmonic():
    k_max = 10
    n_max = 2 ** k_max  # 1024
    h_at_pow2 = {0: Fraction(0)}  # H_{2^k} snapshots, H_1 stored at k=0
    h = Fraction(0)
    for n in range(1, n_max + 1):
        h += Fraction(1, n)
        if n & (n - 1) == 0:  # n is a power of two
            k = n.bit_length() - 1
            h_at_pow2[k] = h
    block_lines = []
    for k in range(1, k_max + 1):
        block = h_at_pow2[k] - h_at_pow2[k - 1]
        terms = 2 ** (k - 1)
        smallest_term = Fraction(1, 2 ** k)
        # Every term in (2^(k-1), 2^k] is >= 1/2^k, so block >= 1/2.
        require(terms * smallest_term == Fraction(1, 2),
                f"k={k}: term-count bound arithmetic broken")
        require(block >= Fraction(1, 2),
                f"k={k}: block sum over (2^{k - 1}, 2^{k}] is {block} "
                f"< 1/2")
        require(h_at_pow2[k] >= 1 + Fraction(k, 2),
                f"k={k}: H_{{2^{k}}} = {h_at_pow2[k]} < 1 + {k}/2")
        block_lines.append(
            f"k={k}: block={float(block):.4f} (>=1/2), "
            f"H_{2 ** k}={float(h_at_pow2[k]):.4f} (>= {1 + k / 2:.1f})")
    require(h_at_pow2[k_max] > 6,
            f"H_1024 = {h_at_pow2[k_max]} should exceed 6")
    return Result(
        "pass",
        "Added up 1 + 1/2 + 1/3 + ... with exact fractions: the total "
        "passed 6 by the 1,024th term, and every doubling block added "
        "at least a half — so the total keeps growing without bound.",
        f"Exact Fraction partial sums H_n to n={n_max:,}. For each "
        f"k=1..{k_max}: block sum over n in (2^(k-1), 2^k] verified "
        f">= 1/2 exactly (the block has 2^(k-1) terms, each >= 1/2^k), "
        f"and H_{{2^k}} >= 1 + k/2 verified exactly. Decimal renderings "
        f"of the exact fractions: " + "; ".join(block_lines) + ".",
    )


# --------------------------------------------------------------------------
# MN-THM-000015 — AM-GM inequality
# --------------------------------------------------------------------------

def check_am_gm():
    values = sorted({Fraction(p, q) for p in range(0, 21)
                     for q in range(1, 21)})
    require(Fraction(0) in values and len(values) > 100,
            f"AM-GM grid degenerate: {len(values)} values")
    pairs = 0
    equality_cases = 0
    float_tol = 1e-12
    for a in values:
        for b in values:
            lhs = (a + b) * (a + b)
            rhs = 4 * a * b
            require(lhs >= rhs,
                    f"a={a}, b={b}: (a+b)^2 = {lhs} < 4ab = {rhs}")
            if a == b:
                require(lhs == rhs,
                        f"a=b={a}: equality case fails, "
                        f"(a+b)^2={lhs} != 4ab={rhs}")
                equality_cases += 1
            else:
                require(lhs > rhs,
                        f"a={a}, b={b}: expected strict inequality, "
                        f"got (a+b)^2={lhs}, 4ab={rhs}")
            # Floating-point cross-check of the square-root form.
            require(math.sqrt(float(a * b))
                    <= float(a + b) / 2 + float_tol,
                    f"a={a}, b={b}: float sqrt form violates AM-GM")
            pairs += 1
    return Result(
        "pass",
        f"Checked {pairs:,} pairs of fractions: the average of two "
        "numbers is never less than the square root of their product, "
        "with equality only when the two numbers are equal.",
        f"Exact rational grid: a,b ranging over all {len(values)} "
        f"distinct fractions p/q with 0<=p<=20, 1<=q<=20 ({pairs:,} "
        f"ordered pairs, including 0). Verified (a+b)^2 >= 4ab exactly "
        f"for every pair; equality holds exactly on the "
        f"{equality_cases} diagonal pairs a=b and is strict otherwise. "
        f"A floating-point cross-check sqrt(ab) <= (a+b)/2 "
        f"(tolerance {float_tol:.0e}) agreed on the same grid.",
    )


# --------------------------------------------------------------------------
# MN-THM-000016 — Intermediate Value Theorem
# --------------------------------------------------------------------------

def _bisect_exact(f, lo, hi, iters, label):
    """Exact rational bisection. f(lo) must be < 0 and f(hi) > 0.

    Asserts the sign change survives every iteration and that the final
    bracket width is exactly (hi-lo)/2^iters. Returns (lo, hi).
    """
    require(f(lo) < 0 and f(hi) > 0,
            f"{label}: no sign change on [{lo}, {hi}]: "
            f"f(lo)={f(lo)}, f(hi)={f(hi)}")
    width0 = hi - lo
    for i in range(iters):
        require(f(lo) < 0 and f(hi) > 0,
                f"{label}: sign change lost at iteration {i} "
                f"(lo={lo}, hi={hi})")
        mid = (lo + hi) / 2
        fm = f(mid)
        if fm == 0:
            return mid, mid  # exact rational root found
        if fm < 0:
            lo = mid
        else:
            hi = mid
    require(f(lo) < 0 and f(hi) > 0,
            f"{label}: sign change lost by the end (lo={lo}, hi={hi})")
    require(hi - lo == width0 / Fraction(2) ** iters,
            f"{label}: final width {hi - lo} != {width0}/2^{iters}")
    return lo, hi


def check_ivt():
    iters = 80
    # Instance 1: x^2 - 2 on [0, 2] — root sqrt(2), exact bisection.
    lo1, hi1 = _bisect_exact(lambda x: x * x - 2,
                             Fraction(0), Fraction(2), iters, "x^2-2")
    require(lo1 * lo1 < 2 < hi1 * hi1,
            f"x^2-2: final bracket [{lo1}, {hi1}] does not straddle "
            f"sqrt(2)")

    # Instance 2: x^3 - x - 1 on [1, 2] — exact bisection.
    lo2, hi2 = _bisect_exact(lambda x: x ** 3 - x - 1,
                             Fraction(1), Fraction(2), iters, "x^3-x-1")

    # Instance 3: cos(x) - x on [0, 1] — floating-point bisection.
    flo, fhi = 0.0, 1.0
    require(math.cos(flo) - flo > 0 and math.cos(fhi) - fhi < 0,
            "cos(x)-x: no sign change on [0, 1]")
    float_iters = 0
    for _ in range(60):
        mid = (flo + fhi) / 2
        if mid == flo or mid == fhi:
            break  # float resolution reached
        require(math.cos(flo) - flo > 0 and math.cos(fhi) - fhi < 0,
                "cos(x)-x: float sign change lost")
        fm = math.cos(mid) - mid
        if fm > 0:
            flo = mid
        elif fm < 0:
            fhi = mid
        else:
            flo = fhi = mid
            break
        float_iters += 1
    fmid = (flo + fhi) / 2
    require(fhi - flo <= 1e-15,
            f"cos(x)-x: final float bracket width {fhi - flo:.3e} "
            f"> 1e-15")
    require(math.cos(flo) - flo >= 0 >= math.cos(fhi) - fhi,
            f"cos(x)-x: final bracket [{flo!r}, {fhi!r}] does not "
            f"straddle the root")
    require(abs(math.cos(fmid) - fmid) < 1e-12,
            f"cos(x)-x: |f(mid)| = {abs(math.cos(fmid) - fmid):.3e} "
            f">= 1e-12 at mid={fmid!r}")

    # Discrimination control: a DISCONTINUOUS jump function. Bisection
    # keeps the sign change and shrinks the bracket to width 2^-80, yet
    # f is never 0 — showing the sign-change alone does not manufacture
    # a root; continuity (completeness) is essential. This is exactly
    # why L5 instance testing cannot replace the L1-L3 proof.
    def jump(x):
        return Fraction(-1) if x < Fraction(1, 2) else Fraction(1)

    jlo, jhi = Fraction(0), Fraction(1)
    for _ in range(iters):
        mid = (jlo + jhi) / 2
        if jump(mid) < 0:
            jlo = mid
        else:
            jhi = mid
    require(jhi - jlo == Fraction(1, 2) ** iters,
            "jump control: bracket width wrong")
    require(jump(jlo) == -1 and jump(jhi) == 1,
            "jump control: sign change should persist")
    require(all(jump(Fraction(k, 1000)) != 0 for k in range(1001)),
            "jump control: f unexpectedly hits 0 on the fine grid")

    return Result(
        "pass",
        "Used bisection (repeatedly halving the interval) on three "
        "example functions: each time it narrowed in on a point where "
        "the function crosses the target value, with the sign change "
        "holding at every step.",
        f"Exact rational bisection ({iters} iterations, exact sign "
        f"tests, sign change asserted at every step, final width "
        f"exactly (b-a)/2^{iters}): x^2-2 on [0,2] brackets sqrt(2) "
        f"with lo^2<2<hi^2; x^3-x-1 on [1,2] brackets its root. "
        f"Floating-point bisection: cos(x)-x on [0,1], {float_iters} "
        f"iterations to final float bracket [{flo!r}, {fhi!r}] "
        f"(width {fhi - flo:.3e}, <=1e-15; the bracket collapses to "
        f"the float fixed point where cos(x)==x exactly in double "
        f"precision), |f(mid)|={abs(math.cos(fmid) - fmid):.3e} "
        f"(<1e-12). "
        f"Discrimination control: the discontinuous jump function "
        f"(-1 below 1/2, +1 at/above 1/2) keeps its sign change under "
        f"bisection yet never equals 0 — continuity is essential, "
        f"which is why these instances test IVT but cannot prove it.",
    )


# --------------------------------------------------------------------------
# Registry: (theorem id, legacy id, check fn, honesty note)
# --------------------------------------------------------------------------

CHECKS = [
    ("MN-THM-000001", "primes", check_primes,
     "Exact arithmetic (integers, no rounding). Infinitude itself is "
     "not finitely testable; L5 verifies pi(1000)=168 and Euclid's "
     "construction on the first six primes. Instance test — not a proof."),
    ("MN-THM-000002", "sqrt2", check_sqrt2,
     "Exact arithmetic (integers, no rounding). Irrationality itself "
     "is not finitely testable; L5 verifies exhaustively that no "
     "fraction with denominator <= 5,000 squares to 2. Instance "
     "test — not a proof."),
    ("MN-THM-000003", "sum", check_sum, NOTE_EXACT),
    ("MN-THM-000004", "pythagoras", check_pythagoras,
     "Exact arithmetic (fractions/integers, no rounding); right angles "
     "certified by exact dot products recomputed from coordinates. "
     "Finite instance test — not a proof."),
    ("MN-THM-000005", "fta", check_fta, NOTE_EXACT),
    ("MN-THM-000006", "euclid-lemma", check_euclid_lemma, NOTE_EXACT),
    ("MN-THM-000007", "bezout", check_bezout, NOTE_EXACT),
    ("MN-THM-000008", "fermat", check_fermat, NOTE_EXACT),
    ("MN-THM-000009", "angle-sum", check_angle_sum,
     "Floating-point instance check (tolerance 1e-9 radians; angles "
     "via atan2). Triangle non-degeneracy certified exactly before "
     "float conversion. Finite instance test — not a proof."),
    ("MN-THM-000010", "geom-sum", check_geom_sum, NOTE_EXACT),
    ("MN-THM-000011", "pigeonhole", check_pigeonhole,
     "Exact (integer counting). Exhaustive over all assignments for "
     "4->3, 5->4 and 6->5, plus a counting check at 100 boxes and a "
     "sharpness control. Instance test — not a proof."),
    ("MN-THM-000012", "binomial", check_binomial, NOTE_EXACT),
    ("MN-THM-000013", "cantor", check_cantor, CANTOR_NOTE),
    ("MN-THM-000014", "harmonic", check_harmonic,
     "Exact arithmetic (fractions, no rounding). Divergence is a "
     "statement about all partial sums; L5 verifies the block-growth "
     "pattern (>= 1/2 per doubling) exactly for the first ten "
     "doublings. Instance test — not a proof."),
    ("MN-THM-000015", "am-gm", check_am_gm,
     "Exact arithmetic (fractions). Tested the squared form "
     "(a+b)^2 >= 4ab, which for a,b >= 0 is equivalent to "
     "sqrt(ab) <= (a+b)/2 because both sides are non-negative and "
     "squaring preserves order; a floating-point square-root "
     "cross-check (tolerance 1e-12) agreed on the same grid. Finite "
     "instance test — not a proof."),
    ("MN-THM-000016", "ivt", check_ivt,
     "Exact rational bisection for x^2-2 and x^3-x-1; floating-point "
     "bisection for cos(x)-x. Instance testing only: the theorem's "
     "proof rests on completeness of the real numbers (L1-L3); L5 "
     "tests instances and does not prove the theorem."),
]


# --------------------------------------------------------------------------
# Harness
# --------------------------------------------------------------------------

def execute(fn):
    """Run one check fn; return (status, summary, detail).

    AssertionError (a counterexample) and any unexpected exception both
    become 'fail' — a crashing check is never a pass.
    """
    try:
        r = fn()
        return r.status, r.summary, r.detail
    except AssertionError as e:
        return "fail", f"Check failed: {e}", str(e)
    except Exception as e:  # noqa: BLE001 — honestly reported as fail
        msg = f"{type(e).__name__}: {e}"
        return "fail", f"Check errored: {msg}", msg


def run_all():
    results = {}
    any_fail = False
    total_start = time.perf_counter()
    for thm_id, legacy, fn, note in CHECKS:
        start = time.perf_counter()
        status, summary, detail = execute(fn)
        elapsed = time.perf_counter() - start
        results[thm_id] = {
            "status": status,
            "summary": summary,
            "detail": detail,
            "note": note,
        }
        if status == "fail":
            any_fail = True
        print(f"{thm_id} {legacy:<14} {status.upper():<15} "
              f"({elapsed:.2f}s)")
        if status == "fail":
            print(f"    {summary}")
    total = time.perf_counter() - total_start
    print(f"Total check runtime: {total:.2f}s")
    return results, any_fail


def script_sha256():
    return hashlib.sha256(Path(__file__).resolve().read_bytes()).hexdigest()


def main_run():
    results, any_fail = run_all()
    payload = {
        "script": SCRIPT_REL_PATH,
        "script_sha256": script_sha256(),
        "run_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "python_version": platform.python_version(),
        "results": results,
    }
    OUTPUT_PATH.write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8")
    print(f"Wrote {OUTPUT_PATH}")
    print(f"script_sha256: {payload['script_sha256']}")
    n_pass = sum(1 for r in results.values() if r["status"] == "pass")
    n_na = sum(1 for r in results.values()
               if r["status"] == "not_applicable")
    n_fail = sum(1 for r in results.values() if r["status"] == "fail")
    print(f"Results: {n_pass} pass, {n_na} not_applicable, {n_fail} fail")
    return 1 if any_fail else 0


# --------------------------------------------------------------------------
# Self-test: prove the harness catches deliberately wrong variants.
# Writes NO JSON (the real run file is never touched here).
# --------------------------------------------------------------------------

def self_test():
    print("Self-test: deliberately wrong variants must be caught (FAIL),")
    print("correct variants must pass. No JSON is written in this mode.")
    ok = True

    def expect(label, fn, expected):
        nonlocal ok
        status, summary, _ = execute(fn)
        caught = (status == expected)
        ok = ok and caught
        verdict = "OK" if caught else "SELF-TEST FAILURE"
        print(f"  [{verdict}] {label}: harness reports "
              f"{status.upper()} (expected {expected.upper()})")
        if status == "fail":
            print(f"      counterexample: {summary}")

    # Correct variants must pass (harness is not simply always-fail).
    expect("sum formula n(n+1)/2 (correct)",
           lambda: _sum_result(lambda n: n * (n + 1) // 2), "pass")
    expect("Fermat exponent p-1, primes < 50 (correct)",
           lambda: _fermat_result(sieve(49), lambda p: p - 1), "pass")
    expect("pigeonhole 4 items -> 3 boxes (correct)",
           lambda: _pigeonhole_result(4, 3), "pass")

    # Deliberately wrong variants must FAIL.
    expect("sum formula n(n-1)/2 (WRONG)",
           lambda: _sum_result(lambda n: n * (n - 1) // 2), "fail")
    expect("Fermat exponent p instead of p-1 (WRONG)",
           lambda: _fermat_result(sieve(49), lambda p: p), "fail")
    expect("pigeonhole 4 items -> 4 boxes claims collision (WRONG)",
           lambda: _pigeonhole_result(4, 4), "fail")

    print("Self-test " + ("PASSED: every wrong variant was caught."
                          if ok else "FAILED."))
    return 0 if ok else 1


def main(argv):
    if argv == []:
        return main_run()
    if argv == ["--self-test"]:
        return self_test()
    print(__doc__)
    print("Usage: run_comp_checks.py [--self-test]", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
````

### 5.2 model/comp-checks-run.json (full, 2026-12-06T16:47:01Z)

````json
{
  "script": "model/run_comp_checks.py",
  "script_sha256": "3a79ee5bbe90089134bbda7b3fc18bf8a824df08e5299c07ee953b0a0f0870fe",
  "run_utc": "2026-12-06T16:47:01Z",
  "python_version": "3.12.3",
  "results": {
    "MN-THM-000001": {
      "status": "pass",
      "summary": "Counted exactly 168 primes up to 1,000, and checked Euclid's trick six times: multiply the first few primes together and add 1, and the result always has a brand-new prime factor.",
      "detail": "Sieve of Eratosthenes to 1,000, cross-checked against independent trial division for every n in 2..1000: pi(1000)=168. Euclid construction for k=1..6 (N = product of first k primes, +1; each N leaves remainder 1 modulo each of the first k primes, and its smallest prime factor — found by trial division and re-verified prime — is not among them): k=1: 2+1=3, new prime factor 3; k=2: 6+1=7, new prime factor 7; k=3: 30+1=31, new prime factor 31; k=4: 210+1=211, new prime factor 211; k=5: 2310+1=2311, new prime factor 2311; k=6: 30030+1=30031, new prime factor 59.",
      "note": "Exact arithmetic (integers, no rounding). Infinitude itself is not finitely testable; L5 verifies pi(1000)=168 and Euclid's construction on the first six primes. Instance test — not a proof."
    },
    "MN-THM-000002": {
      "status": "pass",
      "summary": "Checked every fraction with denominator up to 5,000: none of them squares to exactly 2.",
      "detail": "Exhaustive exact-integer search: for every q in 1..5000 and every p in 1..(floor(sqrt(2)*q)+1), verified p^2 != 2*q^2 (17,683,705 (p,q) pairs tested). No fraction p/q with q <= 5000 squares to 2.",
      "note": "Exact arithmetic (integers, no rounding). Irrationality itself is not finitely testable; L5 verifies exhaustively that no fraction with denominator <= 5,000 squares to 2. Instance test — not a proof."
    },
    "MN-THM-000003": {
      "status": "pass",
      "summary": "Added up 1+2+...+n the slow way for every n up to 10,000 and matched it against the shortcut formula n(n+1)/2 every time.",
      "detail": "For every n in 0..10000: running total computed by direct addition equals n(n+1)/2 exactly (10,001 values, exact integer arithmetic; n(n+1) is always even, so the division is exact).",
      "note": "Exact arithmetic (integers/fractions, no rounding). Finite-range instance test — it tests examples, it does not prove the theorem."
    },
    "MN-THM-000004": {
      "status": "pass",
      "summary": "Checked 2,713 right-angled triangles exactly (integer side-length triples and fraction-coordinate triangles): the squares of the two shorter sides always add up to the square of the longest side, exactly.",
      "detail": "Three exact families: (1) 1,225 Euclid-formula integer triples (a=m^2-n^2, b=2mn, c=m^2+n^2) for 2<=m<=50, 1<=n<m; (2) 1,200 rational-coordinate triangles with the right angle at the origin (directions (u,v) in [-3,3]^2 minus (0,0), leg scales in {1/2, 1, 3/2, 2, 5/3}); (3) 288 translated copies (right angle at (1/3,2/5), (-2/7,1/4) or (5/2,-3/2)). In families (2)-(3) the right angle was certified by an exact Fraction dot product equal to 0, recomputed from the coordinates, and AB^2+AC^2=BC^2 verified exactly from coordinates. Discrimination control: the non-right triangle (0,0),(3,0),(1,2) correctly does NOT satisfy the equality.",
      "note": "Exact arithmetic (fractions/integers, no rounding); right angles certified by exact dot products recomputed from coordinates. Finite instance test — not a proof."
    },
    "MN-THM-000005": {
      "status": "pass",
      "summary": "Checked every number up to 10,000: each one breaks into primes in exactly one way (two different factoring methods always agreed).",
      "detail": "Every n in 2..10,000 factorised twice by independent methods — (a) trial division by successive integers, (b) recursion on a sieve-built smallest-prime-factor table — and the two factorisations required to be identical (9,999 numbers). For each n also verified: factors multiply back to n, every factor is prime (independent trial-division primality test), and factors are in nondecreasing order.",
      "note": "Exact arithmetic (integers/fractions, no rounding). Finite-range instance test — it tests examples, it does not prove the theorem."
    },
    "MN-THM-000006": {
      "status": "pass",
      "summary": "Checked a million combinations: whenever a prime divides a product, it always divides one of the two numbers being multiplied.",
      "detail": "All 25 primes p<100, all a,b in 0..199: 1,000,000 (p,a,b) combinations tested exactly; in the 130,187 combinations where p|ab, p divided a or b every time. Discrimination control: for composite modulus 6 the implication correctly fails (6|2*3 but 6 divides neither 2 nor 3).",
      "note": "Exact arithmetic (integers/fractions, no rounding). Finite-range instance test — it tests examples, it does not prove the theorem."
    },
    "MN-THM-000007": {
      "status": "pass",
      "summary": "For every pair of numbers up to 300, found integers x and y (positive, negative or zero) making ax+by exactly equal to the pair's greatest common divisor.",
      "detail": "Extended Euclidean algorithm run on all 90,601 pairs (a,b) with 0<=a,b<=300 (zeros included; gcd(0,0)=0 by the standard convention). For each pair: a*x+b*y=g verified exactly, g cross-checked against math.gcd, and g verified to divide both a and b.",
      "note": "Exact arithmetic (integers/fractions, no rounding). Finite-range instance test — it tests examples, it does not prove the theorem."
    },
    "MN-THM-000008": {
      "status": "pass",
      "summary": "For every prime under 500 and every a from 1 to p-1, a^(p-1) leaves remainder 1 when divided by p — checked every case.",
      "detail": "All 95 primes p<500 (sieve, each re-verified prime by trial division), all a in 1..p-1: pow(a, p-1, p)==1 verified for 21,441 (p,a) pairs. Discrimination control: composite modulus 15 correctly fails (2^14 mod 15 = 4, not 1).",
      "note": "Exact arithmetic (integers/fractions, no rounding). Finite-range instance test — it tests examples, it does not prove the theorem."
    },
    "MN-THM-000009": {
      "status": "pass",
      "summary": "Measured the three angles of 780 triangles (floating-point measurement): they always add up to 180 degrees (π radians), to within a billionth of a radian.",
      "detail": "780 deterministic triangles (integer coordinates A=(0,0), B=(a,b), C=(c,d) with a in 1..5, b in 0..3, c in 0..3, d in 1..5; plus a half/third-fraction coordinate family). Non-degeneracy (non-collinearity) certified exactly by integer/Fraction cross products before float conversion. Angles via atan2(|cross|, dot); largest observed |angle sum - pi| = 4.441e-16 radians, required < 1e-9.",
      "note": "Floating-point instance check (tolerance 1e-9 radians; angles via atan2). Triangle non-degeneracy certified exactly before float conversion. Finite instance test — not a proof."
    },
    "MN-THM-000010": {
      "status": "pass",
      "summary": "Added up geometric series term by term with exact fractions for five different ratios: the totals always matched the shortcut formula exactly.",
      "detail": "Ratios r in {1/2, 2/3, -1/3, 5/4, -3/2}, n (number of terms) in 0..60: term-by-term Fraction sum of r^0+...+r^(n-1) required to equal (1-r^n)/(1-r) exactly — 305 (r,n) cases, all exact, including negative and greater-than-1 ratios.",
      "note": "Exact arithmetic (integers/fractions, no rounding). Finite-range instance test — it tests examples, it does not prove the theorem."
    },
    "MN-THM-000011": {
      "status": "pass",
      "summary": "Checked every possible way of putting 4 items into 3 boxes, 5 into 4, and 6 into 5: some box always ended up with at least two items.",
      "detail": "Exhaustive enumeration of all assignments: 4 items->3 boxes (81 assignments), 5->4 (1,024), 6->5 (15,625) — every assignment has a box with >=2 items. Larger counting check: 101 items into 100 boxes — greedy one-per-box assignment exhausts all 100 boxes after 100 items, leaving no unused box for item 101. Sharpness control: 100 items into 100 boxes can avoid collision (identity assignment), so the threshold is exactly items > boxes.",
      "note": "Exact (integer counting). Exhaustive over all assignments for 4->3, 5->4 and 6->5, plus a counting check at 100 boxes and a sharpness control. Instance test — not a proof."
    },
    "MN-THM-000012": {
      "status": "pass",
      "summary": "Multiplied out (x+y)^n step by step up to n=20: the coefficients always matched the binomial coefficients exactly.",
      "detail": "Polynomial multiplication with exact integer coefficients for n=0..20: coefficients of (x+y)^n required to equal C(n,k) (math.comb) at every n; Pascal's recurrence C(n+1,k)=C(n,k-1)+C(n,k) verified on the multiplied-out coefficients themselves (210 recurrence checks); numeric evaluation (x+y)^n = sum C(n,k) x^k y^(n-k) verified exactly for (x,y) in [(2, 3), (-3, 5), (7, -2), (1, 1), (0, 4)] at every n (105 evaluations).",
      "note": "Exact arithmetic (integers/fractions, no rounding). Finite-range instance test — it tests examples, it does not prove the theorem."
    },
    "MN-THM-000013": {
      "status": "not_applicable",
      "summary": "Not applicable — this theorem is about infinite sets, so testing finite examples cannot check it. It is machine-checked in the Lean layer (L3) instead.",
      "detail": "No finite instance check was run, deliberately: any finite test would test a different (finite) statement and could mislead. Coverage for this theorem comes from L1 (literature), L2 (structured proof) and L3 (Lean, zero axioms).",
      "note": "Transfinite set-theoretic statement — finite instance testing is not applicable; machine-checked constructively in L3 with zero axioms."
    },
    "MN-THM-000014": {
      "status": "pass",
      "summary": "Added up 1 + 1/2 + 1/3 + ... with exact fractions: the total passed 6 by the 1,024th term, and every doubling block added at least a half — so the total keeps growing without bound.",
      "detail": "Exact Fraction partial sums H_n to n=1,024. For each k=1..10: block sum over n in (2^(k-1), 2^k] verified >= 1/2 exactly (the block has 2^(k-1) terms, each >= 1/2^k), and H_{2^k} >= 1 + k/2 verified exactly. Decimal renderings of the exact fractions: k=1: block=0.5000 (>=1/2), H_2=1.5000 (>= 1.5); k=2: block=0.5833 (>=1/2), H_4=2.0833 (>= 2.0); k=3: block=0.6345 (>=1/2), H_8=2.7179 (>= 2.5); k=4: block=0.6629 (>=1/2), H_16=3.3807 (>= 3.0); k=5: block=0.6778 (>=1/2), H_32=4.0585 (>= 3.5); k=6: block=0.6854 (>=1/2), H_64=4.7439 (>= 4.0); k=7: block=0.6893 (>=1/2), H_128=5.4331 (>= 4.5); k=8: block=0.6912 (>=1/2), H_256=6.1243 (>= 5.0); k=9: block=0.6922 (>=1/2), H_512=6.8165 (>= 5.5); k=10: block=0.6927 (>=1/2), H_1024=7.5092 (>= 6.0).",
      "note": "Exact arithmetic (fractions, no rounding). Divergence is a statement about all partial sums; L5 verifies the block-growth pattern (>= 1/2 per doubling) exactly for the first ten doublings. Instance test — not a proof."
    },
    "MN-THM-000015": {
      "status": "pass",
      "summary": "Checked 65,536 pairs of fractions: the average of two numbers is never less than the square root of their product, with equality only when the two numbers are equal.",
      "detail": "Exact rational grid: a,b ranging over all 256 distinct fractions p/q with 0<=p<=20, 1<=q<=20 (65,536 ordered pairs, including 0). Verified (a+b)^2 >= 4ab exactly for every pair; equality holds exactly on the 256 diagonal pairs a=b and is strict otherwise. A floating-point cross-check sqrt(ab) <= (a+b)/2 (tolerance 1e-12) agreed on the same grid.",
      "note": "Exact arithmetic (fractions). Tested the squared form (a+b)^2 >= 4ab, which for a,b >= 0 is equivalent to sqrt(ab) <= (a+b)/2 because both sides are non-negative and squaring preserves order; a floating-point square-root cross-check (tolerance 1e-12) agreed on the same grid. Finite instance test — not a proof."
    },
    "MN-THM-000016": {
      "status": "pass",
      "summary": "Used bisection (repeatedly halving the interval) on three example functions: each time it narrowed in on a point where the function crosses the target value, with the sign change holding at every step.",
      "detail": "Exact rational bisection (80 iterations, exact sign tests, sign change asserted at every step, final width exactly (b-a)/2^80): x^2-2 on [0,2] brackets sqrt(2) with lo^2<2<hi^2; x^3-x-1 on [1,2] brackets its root. Floating-point bisection: cos(x)-x on [0,1], 51 iterations to final float bracket [0.7390851332151607, 0.7390851332151607] (width 0.000e+00, <=1e-15; the bracket collapses to the float fixed point where cos(x)==x exactly in double precision), |f(mid)|=0.000e+00 (<1e-12). Discrimination control: the discontinuous jump function (-1 below 1/2, +1 at/above 1/2) keeps its sign change under bisection yet never equals 0 — continuity is essential, which is why these instances test IVT but cannot prove it.",
      "note": "Exact rational bisection for x^2-2 and x^3-x-1; floating-point bisection for cos(x)-x. Instance testing only: the theorem's proof rests on completeness of the real numbers (L1-L3); L5 tests instances and does not prove the theorem."
    }
  }
}
````

## 6. Generator + guards — diffs and new modules

### 6.1 model/test_model.py diff -u vs Cycle 19 (T15–T19 + Cycle 20b T16 allowlist/pin)

````diff
--- a/model/test_model.py (Cycle 19)
+++ b/model/test_model.py (Cycle 20)
@@ -109,8 +109,9 @@
 cons = {c["id"]: c for c in m["concepts"]}
 all_ids = []
 for k in ["theorems", "proofs", "formal_proofs", "verification_runs",
-          "dependencies", "sources", "contributors", "ai_agents", "pathways"]:
-    all_ids += [r["id"] for r in m[k]]
+          "dependencies", "sources", "contributors", "ai_agents", "pathways",
+          "guided_paths"]:
+    all_ids += [r["id"] for r in m.get(k, [])]
 all_ids += list(cons)
 
 # Latest-run result, loaded early: T6b needs it (Cycle 10, Gemini
@@ -310,7 +311,10 @@
                       ("contributors", m["contributors"]),
                       ("pathways", m["pathways"]),
                       ("concepts", m["concepts"]),
-                      ("ai_agents", m["ai_agents"]))
+                      ("ai_agents", m["ai_agents"]),
+                      # Cycle 20: guided paths are the 11th
+                      # chain collection.
+                      ("guided_paths", m.get("guided_paths", [])))
 manifest = m.get("record_manifest", {})
 for key, coll in _CHAIN_COLLECTIONS:
     man = manifest.get(key, {})
@@ -761,6 +765,197 @@
       and all(_fml_decls),
       f"lean={_lean_decls} model={_fml_decls}" if not _vc_err else _vc_err)
 
+# ==== Cycle 20 additions (T15-T19) — splice before the final
+# ==== print()/fails block in test_model.py. Also: T10's
+# ==== collection list and MN_COLLECTIONS gain "guided_paths".
+
+# --- T15: challenge_log schema (L6, Cycle 20) ---
+_t15_bad = []
+for _t in m["theorems"]:
+    _cl = _t.get("challenge_log")
+    if not isinstance(_cl, dict):
+        _t15_bad.append(f"{_t['id']}: challenge_log missing")
+        continue
+    if _cl.get("log_status") not in ("open", "closed"):
+        _t15_bad.append(f"{_t['id']}: log_status "
+                        f"{_cl.get('log_status')!r}")
+    for _k in ("independent_human_reviews",
+               "open_critical_challenges"):
+        if not isinstance(_cl.get(_k), int) or _cl.get(_k) < 0:
+            _t15_bad.append(f"{_t['id']}: {_k} not a count")
+    if not isinstance(_cl.get("entries"), list):
+        _t15_bad.append(f"{_t['id']}: entries not a list")
+    # open challenges must be backed by entries on record
+    if (_cl.get("open_critical_challenges") or 0) > 0 and not any(
+            e.get("kind") == "challenge" and e.get("status") == "open"
+            for e in _cl.get("entries", [])):
+        _t15_bad.append(f"{_t['id']}: open challenges claimed with "
+                        "no open challenge entry on record")
+check("T15 challenge_log schema on every theorem (L6)",
+      not _t15_bad, "; ".join(_t15_bad[:6]))
+
+# --- T16: computational_checks consistency (L5, Cycle 20) ---
+# Cycle 20b (Gemini Cycle 20 verdict Q2/Q3): not_applicable is
+# restricted to an explicit justified allowlist, and the comp
+# script's SHA-256 is pinned here as a constant (T12e style), not
+# merely cross-checked between two editable files.
+_L5_NA_ALLOWLIST = {"MN-THM-000013"}
+_COMP_SCRIPT_SHA256_PIN = (
+    "3a79ee5bbe90089134bbda7b3fc18bf8a824df08e5299c07ee953b0a0f0870fe")
+_t16_bad = []
+try:
+    _comp_path = _repo_root / "model" / "comp-checks-run.json"
+    _script_path = _repo_root / "model" / "run_comp_checks.py"
+    _comp = json.loads(_comp_path.read_text(encoding="utf-8"))
+    _run_sha = hashlib.sha256(_comp_path.read_bytes()).hexdigest()
+    _script_sha = hashlib.sha256(_script_path.read_bytes()).hexdigest()
+    if _script_sha != _COMP_SCRIPT_SHA256_PIN:
+        _t16_bad.append("run_comp_checks.py SHA != T16 pin "
+                        "(script changed without re-pinning)")
+    if _comp.get("script_sha256") != _script_sha:
+        _t16_bad.append("run script_sha256 != run_comp_checks.py")
+    for _t in m["theorems"]:
+        _cc = _t.get("computational_checks")
+        if not isinstance(_cc, dict):
+            _t16_bad.append(f"{_t['id']}: computational_checks missing")
+            continue
+        if _cc.get("run_sha256") != _run_sha:
+            _t16_bad.append(f"{_t['id']}: run_sha256 stale")
+        if _cc.get("script_sha256") != _script_sha:
+            _t16_bad.append(f"{_t['id']}: script_sha256 stale")
+        _res = _comp.get("results", {}).get(_t["id"])
+        if _res is None:
+            _t16_bad.append(f"{_t['id']}: no run result")
+            continue
+        if _cc.get("status") != _res.get("status"):
+            _t16_bad.append(f"{_t['id']}: status != run status")
+        if _cc.get("status") == "pass" and not _cc.get("summary"):
+            _t16_bad.append(f"{_t['id']}: pass with no summary")
+        if _cc.get("status") == "not_applicable":
+            if _t["id"] not in _L5_NA_ALLOWLIST:
+                _t16_bad.append(
+                    f"{_t['id']}: not_applicable outside the "
+                    "allowlist {MN-THM-000013} (Q2 guard)")
+            if not (_cc.get("note") or "").strip():
+                _t16_bad.append(f"{_t['id']}: N/A with no note")
+            if not (_cc.get("detail") or "").strip():
+                _t16_bad.append(
+                    f"{_t['id']}: N/A with no justification "
+                    "detail")
+except OSError as _e:
+    _t16_bad.append(f"comp files unreadable: {_e}")
+check("T16 computational_checks pinned to the recorded run (L5)",
+      not _t16_bad, "; ".join(_t16_bad[:6]))
+
+# --- T17: Proof Journey levels 0-2 (Cycle 20) ---
+_t17_bad = []
+for _t in m["theorems"]:
+    _lv = _t.get("levels")
+    if not isinstance(_lv, dict):
+        _t17_bad.append(f"{_t['id']}: levels missing")
+        continue
+    for _k in ("0", "1", "2"):
+        _l = _lv.get(_k)
+        if not isinstance(_l, dict):
+            _t17_bad.append(f"{_t['id']} L{_k}: missing")
+            continue
+        if not _l.get("objectives"):
+            _t17_bad.append(f"{_t['id']} L{_k}: no objectives")
+        _steps = _l.get("steps") or []
+        if len(_steps) < 2:
+            _t17_bad.append(f"{_t['id']} L{_k}: <2 steps")
+        for _s in _steps:
+            if not _s.get("title") or not _s.get("body"):
+                _t17_bad.append(f"{_t['id']} L{_k}: step without "
+                                "title/body")
+                break
+        if not _l.get("provenance"):
+            _t17_bad.append(f"{_t['id']} L{_k}: no provenance")
+    # templated L2 must carry the main proof's step count
+    _l2 = _lv.get("2") or {}
+    if "templated" in (_l2.get("provenance") or "").lower():
+        _main = next((p for p in m["proofs"]
+                      if p["theorem_id"] == _t["id"]
+                      and p["route_class"] == "main"), None)
+        if _main and len(_l2.get("steps") or []) != len(_main["proof"]):
+            _t17_bad.append(f"{_t['id']} L2: templated but step "
+                            "count != main proof")
+check("T17 Proof Journey Levels 0-2 complete + provenance",
+      not _t17_bad, "; ".join(_t17_bad[:6]))
+
+# --- T18: guided_paths schema + reference resolution (Cycle 20) ---
+_t18_bad = []
+_gp = m.get("guided_paths")
+if not isinstance(_gp, list) or not _gp:
+    _t18_bad.append("guided_paths missing/empty")
+else:
+    _node_ids = ({t["legacy_id"] for t in m["theorems"]}
+                 | {t["id"] for t in m["theorems"]}
+                 | {c["id"] for c in m["concepts"]})
+    _prf_ids = {p["id"] for p in m["proofs"]}
+    for _g in _gp:
+        if not re.fullmatch(r"MN-GP-\d{6}", _g.get("id") or ""):
+            _t18_bad.append(f"guided path id malformed: {_g.get('id')}")
+        if not _g.get("steps"):
+            _t18_bad.append(f"{_g.get('id')}: no steps")
+        _all_steps = list(_g.get("steps") or [])
+        for _b in _g.get("branches") or []:
+            _all_steps += _b.get("steps") or []
+        for _s in _all_steps:
+            _node = _s.get("node") or _s.get("node_id") or ""
+            if _node and _node not in _node_ids:
+                _t18_bad.append(f"{_g['id']}: step node {_node!r} "
+                                "does not resolve")
+            _prf = _s.get("proof") or _s.get("proof_id") or ""
+            if _prf and _prf not in _prf_ids:
+                _t18_bad.append(f"{_g['id']}: step proof {_prf!r} "
+                                "does not resolve")
+check("T18 guided_paths resolve to model records",
+      not _t18_bad, "; ".join(_t18_bad[:6]))
+
+# --- T19: target queue disjointness + schema (Cycle 20) ---
+_t19_bad = []
+try:
+    _tq = json.loads((_repo_root / "model" / "target-queue.json")
+                     .read_text(encoding="utf-8"))
+    _entries = (_tq if isinstance(_tq, list)
+                else _tq.get("entries", []) if isinstance(_tq, dict)
+                else [])
+    _admitted = {re.sub(r"\W+", " ", t["title"].lower()).strip()
+                 for t in m["theorems"]}
+    _ranks = sorted(e.get("rank") for e in _entries)
+    if _ranks != list(range(1, len(_entries) + 1)):
+        _t19_bad.append(f"ranks not contiguous: {_ranks}")
+    for _e in _entries:
+        _norm = re.sub(r"\W+", " ",
+                       (_e.get("title") or "").lower()).strip()
+        if _norm in _admitted:
+            _t19_bad.append(f"queue entry {_e.get('title')!r} "
+                            "already admitted")
+        _cd = _e.get("candidate_declaration") or ""
+        _status = _e.get("declaration_status")
+        if _status is None:
+            if "candidate unverified" in _cd:
+                _status = "candidate-unverified"
+            elif "verified at fc4f59e" in _cd:
+                _status = "verified-at-fc4f59e"
+        if _status not in ("verified-at-fc4f59e",
+                           "candidate-unverified"):
+            _t19_bad.append(f"{_e.get('title')}: declaration_status "
+                            f"{_status!r}")
+        if _status == "verified-at-fc4f59e":
+            _has_decl = bool(_e.get("declaration") or _cd)
+            _has_loc = bool(
+                (_e.get("file") and _e.get("line"))
+                or re.search(r"Mathlib/[\w/]+\.lean:\d+", _cd))
+            if not (_has_decl and _has_loc):
+                _t19_bad.append(f"{_e.get('title')}: verified but no "
+                                "declaration/file/line")
+except OSError as _e:
+    _t19_bad.append(f"target-queue.json unreadable: {_e}")
+check("T19 target queue disjoint from admitted theorems",
+      not _t19_bad, "; ".join(_t19_bad[:6]))
+
 print()
 if fails:
     print(f"RESULT: {len(fails)} FAILING TEST(S): {fails}")
````

### 6.2 model/test_prototype.py diff -u vs Cycle 19 (R13/R16 graph-v2 geometry, R19–R24, Cycle 20b R12/R19 mirrors + R20 amber + R21 mirrorIds)

````diff
--- a/model/test_prototype.py (Cycle 19)
+++ b/model/test_prototype.py (Cycle 20)
@@ -1,5 +1,5 @@
 #!/usr/bin/env python3
-"""MATHNET generated-HTML code/data test suite — MN-BL-02 (Cycle 4, Step 3a).
+r"""MATHNET generated-HTML code/data test suite — MN-BL-02 (Cycle 4, Step 3a).
 
 Checks the GENERATED HTML FILE's data and code presence — it is NOT a
 browser/rendered-page check: it cannot see 390px layout, scroll
@@ -20,10 +20,14 @@
   R1  Theorem count matches the model, with MN- IDs matching the model.
   R2  0 quarantine matches in the page (case-insensitive):
       /\bNQE\b/, /Theorem\s+8\.7\b/, /Jensen\s+stability/,
-      /Theorem\s+8\b/. Cycle 19 integration: regex-scoped, not
+      /Theorem\s+8\b/, /Nonlinear\s+Quantum\s+Extensions/,
+      /\bThm\.?\s*8\.7\b/. Cycle 19 integration: regex-scoped, not
       bare substrings — the Research Lab lawfully contains
       classical "Jensen's inequality" and measured values like
       "78.7%", which the old substring scan would false-fail.
+      Cycle 19 live-fix (Gemini hardening): the spelled-out
+      "Nonlinear Quantum Extensions" and abbreviated "Thm 8.7"
+      bypasses are banned too.
   R3  Dependency edges: count derived from the model, every endpoint
       resolving to a theorem (legacy id) or concept id; the
       theorem->theorem edge sqrt2 -> pythagoras is present.
@@ -173,7 +177,7 @@
 # root and died with "cannot read html/model". The defaults are now
 # resolved from this file's own location, so the suite works from
 # ANY working directory.
-HTML = sys.argv[1] if len(sys.argv) > 1 else str(_HERE / "generated-prototype-v19.html")
+HTML = sys.argv[1] if len(sys.argv) > 1 else str(_HERE / "generated-prototype-v20.html")
 MODEL = sys.argv[2] if len(sys.argv) > 2 else str(_HERE / "mathnet-model-v1.json")
 
 DIM_LABELS = [
@@ -202,19 +206,44 @@
 
 
 def extract_js_array(html, var):
-    """Return the parsed JSON value of `var NAME = [...];` in the HTML.
-
-    Returns None if the declaration is absent or unparseable — the
-    caller fails a named check instead of crashing.
-    """
-    m = re.search(r"var " + re.escape(var) + r" = (\[.*?\]|\{.*?\});",
-                  html, re.S)
+    """Return the parsed JSON value of `var NAME = [...];` (or an
+    object) in the HTML. Balanced scan respecting strings and
+    escapes — Cycle 20 PROOFS entries carry level/comp text that
+    can contain '];', which truncated the old non-greedy regex.
+    Returns None if absent or unparseable."""
+    m = re.search(r"var " + re.escape(var) + r" = ", html)
     if not m:
         return None
-    try:
-        return json.loads(m.group(1))
-    except (ValueError, json.JSONDecodeError):
+    i = m.end()
+    if i >= len(html) or html[i] not in "[{":
         return None
+    depth = 0
+    in_str = False
+    esc = False
+    j = i
+    while j < len(html):
+        ch = html[j]
+        if in_str:
+            if esc:
+                esc = False
+            elif ch == "\\":
+                esc = True
+            elif ch == '"':
+                in_str = False
+        else:
+            if ch == '"':
+                in_str = True
+            elif ch in "[{":
+                depth += 1
+            elif ch in "]}":
+                depth -= 1
+                if depth == 0:
+                    try:
+                        return json.loads(html[i:j + 1])
+                    except (ValueError, json.JSONDecodeError):
+                        return None
+        j += 1
+    return None
 
 
 print(f"MATHNET generated-HTML code/data test suite — MN-BL-02 (Cycle 4)")
@@ -269,9 +298,11 @@
     # label, Theorem 8.7 / Theorem 8, and Jensen *stability*.
     _banned = {p: len(re.findall(p, html, re.I)) for p in
                (r"\bNQE\b", r"Theorem\s+8\.7\b", r"Jensen\s+stability",
-                r"Theorem\s+8\b")}
+                r"Theorem\s+8\b", r"Nonlinear\s+Quantum\s+Extensions",
+                r"\bThm\.?\s*8\.7\b")}
     check("R2 0 quarantine matches (NQE / Theorem 8.7 / Jensen "
-          "stability / Theorem 8, regex-scoped)",
+          "stability / Theorem 8 / Nonlinear Quantum Extensions / "
+          "Thm 8.7, regex-scoped)",
           all(v == 0 for v in _banned.values()), f"counts={_banned}")
 
     # --- R3: edges resolve, count derived from the model ---
@@ -279,37 +310,54 @@
                 if d["from_kind"] == "theorem" and d["to_kind"] == "theorem"]
 
     def edge_endpoints(e):
-        """(source, target) of an edge, None for any missing element.
-
-        A short or non-list edge must fail R3 as unresolved — never
-        crash the suite with IndexError (Cycle 4 break test caught
-        the first fix missing this: the unresolved comprehension
-        itself indexed e[1]).
-        """
+        """(source, target) of an edge. Cycle 20 EDGES are objects
+        {from, to, label, relationship, sourceTitle, depId}
+        (model direction: dependent -> prerequisite); the old
+        array form is still accepted so a regression to arrays
+        fails on the field checks below, not a crash."""
+        if isinstance(e, dict):
+            return (e.get("from"), e.get("to"))
         if isinstance(e, (list, tuple)):
             return (e[0] if len(e) > 0 else None,
                     e[1] if len(e) > 1 else None)
         return (None, None)
 
+    _dep_by_id = {d["id"]: d for d in model["dependencies"]}
     unresolved = []
+    _edge_bad = []
     for e in edges:
         a, b = edge_endpoints(e)
         if a not in legacy_ids | concept_ids or b not in legacy_ids | concept_ids:
             unresolved.append((a, b))
-    tt_present = any(isinstance(e, (list, tuple)) and len(e) >= 2
-                     and e[0] == "sqrt2" and e[1] == "pythagoras"
-                     for e in edges)
+        if not isinstance(e, dict):
+            _edge_bad.append(f"edge {e!r} is not an object")
+            continue
+        _d = _dep_by_id.get(e.get("depId"))
+        if _d is None:
+            _edge_bad.append(f"edge {a}->{b}: depId "
+                             f"{e.get('depId')!r} not in model")
+            continue
+        if e.get("relationship") != _d["relationship"]:
+            _edge_bad.append(f"{e.get('depId')}: relationship "
+                             f"{e.get('relationship')!r} != model "
+                             f"{_d['relationship']!r}")
+        if not e.get("label") or not e.get("sourceTitle"):
+            _edge_bad.append(f"{e.get('depId')}: label/sourceTitle "
+                             "missing")
+        _exp_from = legacy.get(_d["from_id"], _d["from_id"])
+        _exp_to = legacy.get(_d["to_id"], _d["to_id"])
+        if (a, b) != (_exp_from, _exp_to):
+            _edge_bad.append(f"{e.get('depId')}: endpoints "
+                             f"{a}->{b} != model "
+                             f"{_exp_from}->{_exp_to}")
+    tt_present = any(isinstance(e, dict)
+                     and e.get("from") == "sqrt2"
+                     and e.get("to") == "pythagoras" for e in edges)
     check("R3 edges count matches model, all endpoints resolve",
-          len(edges) == len(model["dependencies"]) and not unresolved,
+          len(edges) == len(model["dependencies"]) and not unresolved
+          and not _edge_bad,
           f"{len(edges)} edges in page, {len(model['dependencies'])} in model, "
-          f"unresolved={unresolved}")
-    # Cycle 13, Gemini Cycle 13 (d)1: the count was `== 1` until
-    # Cycle 13 — but admitting FTA adds a second theorem→theorem
-    # edge (sqrt2 -> fta), so the count is now 2 and the old
-    # equality would fail the suite on a lawful admission. The
-    # Cycle 12 log §1 Finding 6 wrongly claimed this had already
-    # been changed to >= 1; the file still had == 1 — the log was
-    # wrong, the file is the truth, and this is the correction.
+          f"unresolved={unresolved}, field errors={_edge_bad[:4]}")
     check("R3b theorem->theorem edge sqrt2 -> pythagoras present",
           tt_present and len(tt_model) >= 1,
           f"model theorem->theorem edges={len(tt_model)}")
@@ -360,7 +408,7 @@
     # --- R5: back-nav + scroll-restoration CODE present (code-presence only) ---
     needles = [
         "var detailOrigin = 'explore';",
-        "function openDetail(id, origin){",
+        "function openDetail(id, origin) {",
         "detailOrigin = origin || 'explore';",
         "showView(detailOrigin)",
         "backFromDetail",
@@ -667,7 +715,8 @@
     else:
         r11_detail.append("node not on PATH — JS syntax check falls "
                           "back to JSON data-block parse only")
-    for _var in ("PROOFS", "CONCEPTS", "EDGES", "POS", "SHORT_LABEL"):
+    for _var in ("PROOFS", "CONCEPTS", "EDGES", "POS", "SHORT_LABEL",
+                 "LAYOUT", "NODES"):
         if extract_js_array(html, _var) is None:
             r11_ok = False
             r11_detail.append(f"{_var} block does not parse as JSON")
@@ -725,25 +774,79 @@
     # Status-bar derivations, recomputed from the model exactly as
     # the generator computes them (layer mapping documented in
     # build_prototype.py step 19 + the cycle log).
+    _comp12 = json.loads((_HERE / "comp-checks-run.json")
+                         .read_text(encoding="utf-8"))
+    _src12 = {x["id"]: x for x in model["sources"]}
+    _runs12 = {v["id"]: v for v in model["verification_runs"]}
     def _layers12(t):
         _main = next(p for p in model["proofs"]
                      if p["theorem_id"] == t["id"]
                      and p["route_class"] == "main")
         _ev = _main["evidence"]
-        return [_ev["established_proof_in_literature"]["value"] == "present",
-                len(_main.get("proof") or []) >= 2,
-                _ev["formal_lean_verification"]["value"] == "present",
-                _ev["independent_reproduction"]["value"] == "present",
-                _ev["peer_reviewed_publication"]["value"] == "present"]
-    _depth12 = sum(sum(_layers12(t)) for t in model["theorems"]) / len(model["theorems"])
+        _parties = {_src12[x]["source_party"]
+                    for x in t["status_sources"] if x in _src12}
+        _fml = next((f for f in model["formal_proofs"]
+                     if f["id"] == _main.get("formalisation")), None)
+        _logs = [_runs12[r] for r in (_fml or {}).get(
+            "verification_logs", []) if r in _runs12]
+        _l3 = (_ev["formal_lean_verification"]["value"] == "present"
+               and _fml is not None
+               and _fml.get("verification_status") == "verified"
+               and bool(_logs)
+               and _logs[-1].get("build_result") == "success")
+        _cc = (_comp12.get("results") or {}).get(t["id"], {})
+        # Cycle 20b Q2 mirror: not_applicable honoured only for
+        # the allowlisted theorem with a justification note.
+        _l5 = ("present" if _cc.get("status") == "pass"
+               else "not_applicable"
+               if (_cc.get("status") == "not_applicable"
+                   and t["id"] == "MN-THM-000013"
+                   and (_cc.get("note") or "").strip())
+               else "absent")
+        _cl = t.get("challenge_log") or {}
+        _layers = {
+            "L1": _ev["established_proof_in_literature"]["value"]
+                  == "present" and len(_parties) >= 2,
+            "L2": len(_main.get("proof") or []) >= 2
+                  and bool((_main.get("mistakes") or "").strip())
+                  and len(_main.get("ancestry_logical") or []) >= 1,
+            "L3": _l3,
+            "L4": (t.get("independent_reverification") or {}).get(
+                "status") == "present",
+            "L5": _l5 == "present",
+            "L6": _cl.get("log_status") == "open",
+        }
+        _earned = (20 * _layers["L1"] + 15 * _layers["L2"]
+                   + 25 * _layers["L3"] + 20 * _layers["L4"]
+                   + 10 * _layers["L5"])
+        if _layers["L6"]:
+            if int(_cl.get("open_critical_challenges", 0)) == 0:
+                _earned += 5
+            if int(_cl.get("independent_human_reviews", 0)) >= 1:
+                _earned += 5
+        _strength = (int(_earned / 90 * 100 + 0.5)
+                     if _l5 == "not_applicable" else _earned)
+        _depth = sum(_layers.values())
+        _gate = ("NOT_ESTABLISHED"
+                 if not (_layers["L1"] and _layers["L2"]
+                         and _layers["L3"])
+                 else "UNDER_CHALLENGE"
+                 if int(_cl.get("open_critical_challenges", 0)) > 0
+                 else "ESTABLISHED")
+        return _depth, _strength, _gate
+    _stats12 = [_layers12(t) for t in model["theorems"]]
+    _depth12 = sum(x[0] for x in _stats12) / len(_stats12)
+    _strength12 = int(sum(x[1] for x in _stats12) / len(_stats12) + 0.5)
+    _est12 = sum(1 for x in _stats12 if x[2] == "ESTABLISHED")
     _last12 = max(_dt.datetime.fromisoformat(
         v["timestamp"].replace("Z", "+00:00"))
         for v in model["verification_runs"])
     _last12_s = (f"{_last12:%-d %b %Y}, {_last12:%-I}:{_last12:%M}"
                  f"{'am' if _last12.hour < 12 else 'pm'} UTC")
-    for _need in (f"<b>{_n_thm}</b> Established Proven Results",
+    for _need in (f"<b>{_est12}</b> Established Proven Results",
                   "<b>0</b> Conjectures", "<b>0</b> Open Problems",
-                  f"Average Evidence Depth: <b>{_depth12:.1f} of 5 layers</b>",
+                  f"Average Evidence Depth: <b>{_depth12:.1f} of 6 layers</b>",
+                  f"Mean Strength: <b>{_strength12}/100</b>",
                   f"Last formal verification: <b>{_last12_s}</b>"):
         if _need not in html:
             r12_ok = False
@@ -834,457 +937,258 @@
           "; ".join(r12_detail) if r12_detail else
           f"{_n_thm} theorems, {_n_form} formalised, {_n_fml} formal proofs")
 
-    # --- R13: graph geometry at default zoom (Cycle 16, live-page
-    #       fix #3; Cycle 18 extension) ---
-    # The v15 layout had the sqrt2 label + sub sitting on the bezout
-    # node circle. The suite cannot use PIL (CI runs on ubuntu-latest
-    # with no font files guaranteed), so widths are estimated with
-    # font-realistic margins: 7.0px/char for 12.5px proportional sans
-    # (the widest label measures 6.74px/char in DejaVu Sans 13px);
-    # 6.1px/char for 10px mono and 6.7px/char for 10.5px mono —
-    # monospace advance is 0.6em by definition (DejaVu Sans Mono
-    # measures 6.02px at 10px, 6.62px at 11px). (The first R13 draft
-    # used 6.5px/char for both mono sizes and false-positived on a
-    # 0.75 x 0.5px corner graze between the euclid-lemma->bezout
-    # "proved by" label and the sum sub — the PIL checker measures a
-    # real 2.6px gap there.) The offline checker (cycle16-work/
-    # verify_layout.py) measured the same layout with real DejaVu
-    # metrics and found 0 problems. Assert: every label box inside
-    # the 900x520 viewBox, no two label boxes from different nodes
-    # overlap, no label box on another node's circle, every edge label
-    # inside the viewBox and clear of node labels/circles. Cycle 18
-    # (v16 live check found edge labels overlapping each other and
-    # crossed by other lines in the crowded centre): edge-label
-    # boxes must also not overlap each other, and no edge-label box
-    # may be crossed by a DIFFERENT edge's line segment (slab-method
-    # segment/AABB test; a label's own line passes behind its halo
-    # by design and is excluded). Line-vs-circle crossings are still
-    # NOT asserted: the one remaining crossing (sqrt2->fta through
-    # bezout) is a known accepted residual — the line is drawn before
-    # the nodes, so the bezout circle covers it.
-    # Cycle 19 strengthening (the v17 live test found edge labels
-    # struck through by lines and stacked on node titles that the
-    # old metric called clean — a metric-vs-render gap): label
-    # boxes move to glyph extents (baseline -0.8em .. +0.3em)
-    # instead of the old centred approximations; every overlap /
-    # crossing test inflates boxes by a 2-unit clearance margin;
-    # and a NON-INCIDENT edge line crossing a node label/sub box
-    # is now a hard violation (lines incident to the box's own
-    # node are excluded — they necessarily pass its label zone,
-    # where the paint-order halo masks them by design). The
-    # edge-label halo CSS is asserted present.
-    _pos = extract_js_array(html, "POS")
-    _short = extract_js_array(html, "SHORT_LABEL") or {}
-    _r13_detail = []
-    _r13_ok = True
-    if not isinstance(_pos, dict) or not _pos:
-        _r13_ok = False
-        _r13_detail.append("POS block missing or not a dict")
-    else:
-        _W_LBL, _W_SUB, _W_EDGE = 7.0, 6.1, 6.7
-        # Cycle 19: glyph-extent boxes (renderer baselines: thm
-        # title y+48 @12.5px, thm sub y+63 @10px, cpt title y+30
-        # @12.5px, cpt sub y+44 @10px; extents baseline -0.8em ..
-        # +0.3em, rounded outward) + a 2-unit clearance margin
-        # on every overlap/crossing test.
-        _M = 2.0
-
-        def _ib(_b):
-            return (_b[2] - _M, _b[3] - _M, _b[4] + _M, _b[5] + _M)
-
-        def _ov(_a, _b):
-            return (_a[0] < _b[2] and _b[0] < _a[2]
-                    and _a[1] < _b[3] and _b[1] < _a[3])
-
-        if "paint-order:stroke;stroke:#020304;stroke-width:4px" not in html:
-            _r13_ok = False
-            _r13_detail.append("edge-label halo CSS missing "
-                               "(paint-order:stroke;stroke:#020304;"
-                               "stroke-width:4px)")
-        _boxes = []  # (kind, id, x0, y0, x1, y1, text)
-        _circs = []  # (id, x, y, r)
-        for _p in proofs:
-            if not isinstance(_p, dict):
-                continue
-            _pid = _p["id"]
-            _pt = _pos.get(_pid)
-            if _pt is None:
-                _r13_ok = False
-                _r13_detail.append(f"POS missing theorem {_pid}")
-                continue
-            _lab = _short.get(_pid) or _p["title"].split(" — ")[0]
-            _lw = len(_lab) * _W_LBL
-            _boxes.append(("thm-label", _pid, _pt["x"] - _lw / 2, _pt["y"] + 38,
-                           _pt["x"] + _lw / 2, _pt["y"] + 52, _lab))
-            _sw = len(_p.get("field", "")) * _W_SUB
-            _boxes.append(("thm-sub", _pid, _pt["x"] - _sw / 2, _pt["y"] + 55,
-                           _pt["x"] + _sw / 2, _pt["y"] + 66, _p.get("field", "")))
-            _circs.append((_pid, _pt["x"], _pt["y"], 30))
-        for _c in concepts:
-            if not isinstance(_c, dict):
-                continue
-            _lw = len(_c.get("label", "")) * _W_LBL
-            _boxes.append(("cpt-label", _c["id"], _c["x"] - _lw / 2, _c["y"] + 20,
-                           _c["x"] + _lw / 2, _c["y"] + 34, _c.get("label", "")))
-            _sw = len(_c.get("sub", "")) * _W_SUB
-            _boxes.append(("cpt-sub", _c["id"], _c["x"] - _sw / 2, _c["y"] + 36,
-                           _c["x"] + _sw / 2, _c["y"] + 47, _c.get("sub", "")))
-            _circs.append((_c["id"], _c["x"], _c["y"], 11))
-        for _b in _boxes:
-            if _b[2] < 0 or _b[4] > 900 or _b[3] < 0 or _b[5] > 520:
-                _r13_ok = False
-                _r13_detail.append(f"label out of viewBox: {_b[0]} {_b[1]} {_b[6]!r} "
-                                   f"x[{_b[2]:.0f},{_b[4]:.0f}] y[{_b[3]:.0f},{_b[5]:.0f}]")
-        for _i in range(len(_boxes)):
-            for _j in range(_i + 1, len(_boxes)):
-                _a, _b = _boxes[_i], _boxes[_j]
-                if _a[1] == _b[1]:
-                    continue
-                if _ov(_ib(_a), (_b[2], _b[3], _b[4], _b[5])):
-                    _r13_ok = False
-                    _r13_detail.append(f"label overlap: {_a[0]} {_a[1]} {_a[6]!r} vs "
-                                       f"{_b[0]} {_b[1]} {_b[6]!r}")
-        def _box_circle(_b, _c):
-            _cx = max(_b[0], min(_c[1], _b[2]))
-            _cy = max(_b[1], min(_c[2], _b[3]))
-            return (_cx - _c[1]) ** 2 + (_cy - _c[2]) ** 2 < _c[3] ** 2
-        for _b in _boxes:
-            for _c in _circs:
-                if _c[0] == _b[1]:
-                    continue
-                if _box_circle(_ib(_b), _c):
-                    _r13_ok = False
-                    _r13_detail.append(f"label on node: {_b[0]} {_b[1]} {_b[6]!r} "
-                                       f"overlaps node {_c[0]} r={_c[3]}")
-        # Edge labels: position from POS + e[3..5] with the renderer's
-        # defaults (frac 0.5, ox 0, oy -6); label text is e[2].
-        def _node_xy(_eid):
-            for _c in concepts:
-                if isinstance(_c, dict) and _c["id"] == _eid:
-                    return _c["x"], _c["y"]
-            _pt = _pos.get(_eid)
-            return (_pt["x"], _pt["y"]) if _pt else None
-        _edge_boxes = []  # (edge, x0, y0, x1, y1) — Cycle 18 (i)/(ii)
-        for _e in edges:
-            if not isinstance(_e, list) or len(_e) < 6:
-                continue
-            _a_xy = _node_xy(_e[0])
-            _b_xy = _node_xy(_e[1])
-            if _a_xy is None or _b_xy is None:
-                continue
-            _frac = _e[3] if isinstance(_e[3], (int, float)) else 0.5
-            _ox = _e[4] or 0
-            _oy = _e[5] if isinstance(_e[5], (int, float)) else -6
-            _lx = _a_xy[0] + (_b_xy[0] - _a_xy[0]) * _frac + _ox
-            _ly = _a_xy[1] + (_b_xy[1] - _a_xy[1]) * _frac + _oy
-            _lw = len(str(_e[2])) * _W_EDGE
-            # Glyph extents for the 10.5px edge font: baseline
-            # -0.8em .. +0.3em (Cycle 19; was +/-6 centred).
-            _eb = (_lx - _lw / 2, _ly - 9, _lx + _lw / 2, _ly + 4)
-            _edge_boxes.append((_e, _eb))
-            if _eb[0] < 0 or _eb[2] > 900 or _eb[1] < 0 or _eb[3] > 520:
-                _r13_ok = False
-                _r13_detail.append(f"edge label out of viewBox: {_e[2]!r} at ({_lx:.0f},{_ly:.0f})")
-            _ieb = (_eb[0] - _M, _eb[1] - _M, _eb[2] + _M, _eb[3] + _M)
-            for _b in _boxes:
-                if _ov(_ieb, (_b[2], _b[3], _b[4], _b[5])):
-                    _r13_ok = False
-                    _r13_detail.append(f"edge label {_e[2]!r} overlaps {_b[0]} {_b[1]} {_b[6]!r}")
-            for _c in _circs:
-                if _c[0] in (_e[0], _e[1]):
-                    continue
-                if _box_circle(_ieb, _c):
-                    _r13_ok = False
-                    _r13_detail.append(f"edge label {_e[2]!r} on node {_c[0]} r={_c[3]}")
-        # Cycle 18 (i): no two edge-label boxes overlap (the v16 live
-        # check's "uses/uses" stack — R13 never compared edge labels
-        # to each other).
-        for _i in range(len(_edge_boxes)):
-            for _j in range(_i + 1, len(_edge_boxes)):
-                _ei, _bi = _edge_boxes[_i]
-                _ej, _bj = _edge_boxes[_j]
-                if _ov((_bi[0] - _M, _bi[1] - _M, _bi[2] + _M, _bi[3] + _M), _bj):
-                    _r13_ok = False
-                    _r13_detail.append(
-                        f"edge labels overlap: {_ei[2]!r} ({_ei[0]}->{_ei[1]}) "
-                        f"vs {_ej[2]!r} ({_ej[0]}->{_ej[1]})")
-        # Cycle 18 (ii): no edge-label box is crossed by a DIFFERENT
-        # edge's line segment (slab-method segment/AABB test). The
-        # label's own line is excluded — it passes behind the label's
-        # halo by design.
-        def _seg_hits_box(_x1, _y1, _x2, _y2, _bx0, _by0, _bx1, _by1):
-            _dx, _dy = _x2 - _x1, _y2 - _y1
-            _t0, _t1 = 0.0, 1.0
-            for _p, _q in ((-_dx, _x1 - _bx0), (_dx, _bx1 - _x1),
-                           (-_dy, _y1 - _by0), (_dy, _by1 - _y1)):
-                if _p == 0:
-                    if _q < 0:
-                        return False
+    # --- R13: desktop graph geometry (Cycle 20, graph v2) ---
+    # Independent re-implementation of the layout geometry over
+    # the LAYOUT/NODES data the page ships (glyph-extent boxes +
+    # 2-unit margin, the Cycle 19 R13 discipline carried to
+    # Canvas): every label box inside the stage, no label
+    # overlaps, no label on another node's core, edge labels
+    # clear of labels/cores/each other, and zero Bezier curve
+    # crossings through foreign label boxes. Rendered title
+    # size at the real ~804px stage must stay >= 11px, and the
+    # Canvas paint order (edges -> halos -> node labels -> edge
+    # labels last, haloed) is asserted from the emitted JS.
+    _GMET = {
+        "desktop": {"w_title": 9.0, "w_sub": 7.7, "w_edge": 8.4,
+                    "thm_box": (35, 67), "cpt_box": (17, 48),
+                    "edge_box": (-11, 4),
+                    "core_r": {"theorem": 19, "concept": 11}},
+        "narrow": {"w_title": 10.1, "w_sub": 10.1, "w_edge": 10.6,
+                   "thm_box": (33, 68), "cpt_box": (15, 49),
+                   "edge_box": (-13, 5),
+                   "core_r": {"theorem": 19, "concept": 11}},
+    }
+    _layout20 = extract_js_array(html, "LAYOUT")
+    _nodes20 = extract_js_array(html, "NODES")
+    _labels20 = {}
+    for _t in model["theorems"]:
+        _ttl = _t["title"]
+        _ttl = (_ttl.split(", by ")[0] if ", by " in _ttl
+                else _ttl.split(" — ")[0])
+        _labels20[_t["legacy_id"]] = {"title": _ttl,
+                                      "sub": _t["field"]}
+    for _c in model["concepts"]:
+        _labels20[_c["id"]] = {"title": _c["label"],
+                               "sub": _c["sub"]}
+
+    def _gbox(nid, x, y, kind, m):
+        lab = _labels20[nid]
+        w = max(len(lab["title"]) * m["w_title"],
+                len(lab["sub"]) * m["w_sub"])
+        top, bottom = m["thm_box"] if kind == "theorem" \
+            else m["cpt_box"]
+        return (x - w / 2, y + top, x + w / 2, y + bottom)
+
+    def _ginflate(b):
+        return (b[0] - 2, b[1] - 2, b[2] + 2, b[3] + 2)
+
+    def _goverlap(a, b):
+        return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] \
+            and b[1] < a[3]
+
+    def _gcircle(box, cx, cy, r):
+        nx = max(box[0], min(cx, box[2]))
+        ny = max(box[1], min(cy, box[3]))
+        return (nx - cx) ** 2 + (ny - cy) ** 2 < r ** 2
+
+    def _gseg(x1, y1, x2, y2, box):
+        bx0, by0, bx1, by1 = box
+        dx, dy = x2 - x1, y2 - y1
+        t0, t1 = 0.0, 1.0
+        for pp, qq in ((-dx, x1 - bx0), (dx, bx1 - x1),
+                       (-dy, y1 - by0), (dy, by1 - y1)):
+            if pp == 0:
+                if qq < 0:
+                    return False
+            else:
+                tt = qq / pp
+                if pp < 0:
+                    t0 = max(t0, tt)
                 else:
-                    _t = _q / _p
-                    if _p < 0:
-                        _t0 = max(_t0, _t)
-                    else:
-                        _t1 = min(_t1, _t)
-                    if _t0 > _t1:
-                        return False
-            return True
-        for _e, _eb in _edge_boxes:
-            for _o in edges:
-                if not isinstance(_o, list) or len(_o) < 2 or _o is _e:
-                    continue
-                _oa = _node_xy(_o[0])
-                _ob = _node_xy(_o[1])
-                if _oa is None or _ob is None:
-                    continue
-                if _seg_hits_box(_oa[0], _oa[1], _ob[0], _ob[1],
-                                 _eb[0] - _M, _eb[1] - _M,
-                                 _eb[2] + _M, _eb[3] + _M):
-                    _r13_ok = False
-                    _r13_detail.append(
-                        f"edge label {_e[2]!r} ({_e[0]}->{_e[1]}) crossed "
-                        f"by line {_o[0]}->{_o[1]}")
-        # Cycle 19 (iii): no NON-INCIDENT edge line may cross a
-        # node label/sub box. Lines incident to the box's own
-        # node are excluded (they necessarily pass its label
-        # zone; the halo masks them by design). This is the
-        # check whose absence let the v17 live test find lines
-        # striking through node titles the old metric called
-        # clean.
-        for _b in _boxes:
-            _ibx = _ib(_b)
-            for _o in edges:
-                if not isinstance(_o, list) or len(_o) < 2:
+                    t1 = min(t1, tt)
+                if t0 > t1:
+                    return False
+        return True
+
+    def _geom20(which):
+        counts = {"a_outside": 0, "b_overlap": 0, "c_core": 0,
+                  "d_edge_label": 0, "e_edge_overlap": 0,
+                  "f_curve_crossings": 0}
+        detail = []
+        if not isinstance(_layout20, dict) \
+                or which not in _layout20:
+            counts["a_outside"] = 1
+            return counts, [f"LAYOUT.{which} missing"]
+        L = _layout20[which]
+        m = _GMET[which]
+        w, h = L["w"], L["h"]
+        nodes = L["nodes"]
+        if set(nodes) != set(_labels20):
+            counts["a_outside"] += 1
+            detail.append(f"{which} node set != model node set")
+        boxes = {nid: _gbox(nid, n["x"], n["y"], n["kind"], m)
+                 for nid, n in nodes.items() if nid in _labels20}
+        cores = [(nid, n["x"], n["y"], m["core_r"][n["kind"]])
+                 for nid, n in sorted(nodes.items())]
+        for nid in sorted(boxes):
+            b = boxes[nid]
+            if b[0] < 0 or b[2] > w or b[1] < 0 or b[3] > h:
+                counts["a_outside"] += 1
+                detail.append(f"{nid} label outside {which} stage")
+        ids = sorted(boxes)
+        for i, a in enumerate(ids):
+            for b in ids[i + 1:]:
+                if _goverlap(_ginflate(boxes[a]), boxes[b]):
+                    counts["b_overlap"] += 1
+                    detail.append(f"{a} label overlaps {b}")
+        for nid in ids:
+            ib = _ginflate(boxes[nid])
+            for (cid, cx, cy, r) in cores:
+                if cid != nid and _gcircle(ib, cx, cy, r):
+                    counts["c_core"] += 1
+                    detail.append(f"{nid} label on core {cid}")
+        eboxes = []
+        for e in L["edges"]:
+            ew = len(e["label"]) * m["w_edge"]
+            eb = (e["label_x"] - ew / 2,
+                  e["label_y"] + m["edge_box"][0],
+                  e["label_x"] + ew / 2,
+                  e["label_y"] + m["edge_box"][1])
+            eboxes.append((e, eb))
+            ieb = _ginflate(eb)
+            if eb[0] < 0 or eb[2] > w or eb[1] < 0 or eb[3] > h:
+                counts["d_edge_label"] += 1
+                detail.append(f"{e['from']}->{e['to']} label outside")
+            for nid in ids:
+                if _goverlap(ieb, boxes[nid]):
+                    counts["d_edge_label"] += 1
+                    detail.append(f"{e['from']}->{e['to']} label on {nid}")
+            for (cid, cx, cy, r) in cores:
+                if _gcircle(ieb, cx, cy, r):
+                    counts["d_edge_label"] += 1
+                    detail.append(f"{e['from']}->{e['to']} label on core {cid}")
+        for i in range(len(eboxes)):
+            for j in range(i + 1, len(eboxes)):
+                if _goverlap(_ginflate(eboxes[i][1]), eboxes[j][1]):
+                    counts["e_edge_overlap"] += 1
+                    detail.append("edge labels overlap")
+        inflated = {nid: _ginflate(b) for nid, b in boxes.items()}
+        for e in L["edges"]:
+            p0 = nodes[e["from"]]
+            p1 = nodes[e["to"]]
+            pts = []
+            for k in range(25):
+                tt = k / 24
+                mt = 1 - tt
+                pts.append((mt * mt * p0["x"] + 2 * mt * tt * e["cx"]
+                            + tt * tt * p1["x"],
+                            mt * mt * p0["y"] + 2 * mt * tt * e["cy"]
+                            + tt * tt * p1["y"]))
+            for nid in ids:
+                if nid in (e["from"], e["to"]):
                     continue
-                if _b[1] in (_o[0], _o[1]):
-                    continue
-                _oa = _node_xy(_o[0])
-                _ob = _node_xy(_o[1])
-                if _oa is None or _ob is None:
-                    continue
-                if _seg_hits_box(_oa[0], _oa[1], _ob[0], _ob[1],
-                                 _ibx[0], _ibx[1], _ibx[2], _ibx[3]):
-                    _r13_ok = False
-                    _r13_detail.append(
-                        f"line {_o[0]}->{_o[1]} crosses {_b[0]} "
-                        f"{_b[1]} {_b[6]!r}")
-    check("R13 graph geometry at default zoom (glyph-extent boxes + "
-          "2-unit margin: labels in viewBox, no label overlap, no "
-          "label on node, edge labels clear of nodes, each other "
-          "and other lines, no non-incident line through a node "
-          "label, edge-label halo present)",
-          _r13_ok,
-          "; ".join(_r13_detail) if _r13_detail else
-          f"{len(_boxes) if isinstance(_pos, dict) and _pos else 0} label boxes, "
-          f"{len(edges) if isinstance(edges, list) else 0} edge labels")
-
-    # --- R14: graph interactivity present (Cycle 16, Jake's ask) ---
-    # The old v15 HTML has none of these features, so it fails R14:
-    # hover preview data + div, edge relationship labels + sources,
-    # drag/highlight handlers. This is a code/data-presence check, not
-    # a DOM interaction test — no headless browser exists on the
-    # build VM, so the interaction logic itself is exercised by the
-    # node test in cycle16-break-scripts/break_interactivity.py,
-    # which runs the emitted dependencyChain against the real emitted
-    # EDGES/PROOFS data.
-    _TT_RELS = {"depends_on", "uses_definition", "proves_using",
-                "generalises", "specialises", "enables"}
-    r14_detail = []
-    r14_ok = True
-    for _frag in ('id="node-preview"', 'id="npv-title"', 'id="npv-plain"',
-                  'id="npv-count"', 'id="edge-info"', 'id="ei-title"',
-                  'id="ei-rel"', 'id="ei-src"',
-                  "function dependencyChain", "function showNodePreview",
-                  "function showEdgeInfo", "function startNodeDrag",
-                  "function onNodeClick", "function clearHighlight",
-                  "function hideNodePreview", "function hideEdgeInfo",
-                  "edge-hit", "getScreenCTM", "suppressClick",
-                  "mouseenter", "highlightChain",
-                  # Cycle 17: touch node drag (mouse-only drag was the
-                  # Cycle 17 verdict's honest limit) — the node
-                  # touchstart hands a Touch to startNodeDrag and the
-                  # window touchmove drives the same moveNodeDrag as
-                  # the mouse path.
-                  "startNodeDrag(ev.touches[0]",
-                  "moveNodeDrag(ev.touches[0].clientX",
-                  # Cycle 18: hover-preview placement clamp (the v16
-                  # live check found the card clipped at the graph's
-                  # left edge), mobile graph usability (MN-BL-17:
-                  # narrow default view, pinch zoom, 1:1 pan,
-                  # scroll pass-through class, panel scroll-into-
-                  # view), node tap-target hit circles, and the
-                  # node-label paint-order halo (STEP 4).
-                  "function previewPlacement",
-                  "function defaultView",
-                  "function narrowGraph",
-                  "function pinchView",
-                  "function svgPointFromRect",
-                  "graph-zoomed",
-                  "scrollIntoView",
-                  'setAttribute("class","hit")',
-                  "paint-order:stroke;stroke:#020304;stroke-width:3.5px",
-                  ".graph-stage{touch-action:pan-y}",
-                  ".graph-stage.graph-zoomed{touch-action:none}",
-                  ".node{touch-action:none}",
-                  # Cycle 18b: narrow portrait re-layout — layout
-                  # selection, narrow data blocks, viewBox switch,
-                  # stage aspect-ratio (geometry itself is R16).
-                  "function layoutFor",
-                  "function graphLayout",
-                  "var NARROW_VIEWBOX",
-                  "var NARROW_POS",
-                  "var NARROW_EDGE_POS",
-                  "var NARROW_EDGE_LABEL",
-                  'setAttribute("viewBox"',
-                  ".graph-stage{height:auto;aspect-ratio:",
-                  # Cycle 19: the three graph bugs + UX bundle.
-                  # Bug 1: zoom buttons route through zoomBy
-                  # (pinchView about the layout centre). Bug 2:
-                  # pinch divide-by-zero guards. Bug 3: narrow
-                  # default-zoom scroll no longer pans the graph.
-                  "function zoomBy",
-                  "zoomBy(1.2)",
-                  "zoomBy(1/1.2)",
-                  "pinch.d0>1",
-                  "narrowGraph() && view.k <= defaultView().k + 0.01",
-                  # Chain banner + stronger chain edges + panel
-                  # reset + wider edge hit lines.
-                  'id="chain-banner"',
-                  'id="chain-clear"',
-                  "function updateChainBanner",
-                  "Highlighting ",
-                  ".edge.chain",
-                  "stroke-width:26",
-                  "function resetPanel",
-                  # Cursor-centred wheel zoom.
-                  "addEventListener('wheel'",
-                  # Explore counter.
-                  'id="explore-count"',
-                  "'Showing '",
-                  # MN-BL-08 keyboard navigation.
-                  'setAttribute("tabindex","0")',
-                  'setAttribute("role","button")',
-                  'setAttribute("aria-label"',
-                  "'Escape'",
-                  "_focusedNodeId",
-                  # URL hash deep-linking.
-                  "function parseHash",
-                  "function applyHash",
-                  "history.replaceState",
-                  "hashchange",
-                  "#proof=",
-                  "#view=",
-                  # Copy buttons + formal statement block.
-                  "function copyText",
-                  "navigator.clipboard",
-                  "copy-btn",
-                  'id="copy-formal"',
-                  "Copy Lean statement",
-                  "formal-lean",
-                  # Builds-on / Used-by chips + ancestry links.
-                  "Builds on",
-                  "Used by",
-                  "data-goto",
-                  '"buildsOn"',
-                  '"usedBy"',
-                  "keepReturnScroll",
-                  # Cycle 19 integration: lab/ai hash patterns,
-                  # Lab filters, data-copy wiring.
-                  "#view=(universe|explore|journey|lean|lab|ai)",
-                  "#lab=(RL-",
-                  "#ai=(AI-",
-                  "function labFilter(",
-                  "lab-filter-part",
-                  "lab-filter-lean",
-                  "data-copy",
-                  "aria-current"):
+                bx = inflated[nid]
+                if any(_gseg(pts[k][0], pts[k][1], pts[k + 1][0],
+                             pts[k + 1][1], bx)
+                       for k in range(24)):
+                    counts["f_curve_crossings"] += 1
+                    detail.append(f"{e['from']}->{e['to']} crosses {nid}")
+        return counts, detail
+
+    r13_counts, r13_detail = _geom20("desktop")
+    r13_ok = all(v == 0 for v in r13_counts.values())
+    if isinstance(_nodes20, dict):
+        for _nid, _lab in _labels20.items():
+            _meta = _nodes20.get(_nid) or {}
+            if _meta.get("title") != _lab["title"] \
+                    or _meta.get("sub") != _lab["sub"]:
+                r13_ok = False
+                r13_detail.append(f"NODES {_nid} label drift")
+    else:
+        r13_ok = False
+        r13_detail.append("NODES missing")
+    if isinstance(_layout20, dict) and "desktop" in _layout20:
+        _dw = _layout20["desktop"]["w"]
+        _df = _layout20["desktop"]["fonts"]
+        _title_px = _df["title"] * 804 / _dw
+        if _title_px < 11:
+            r13_ok = False
+            r13_detail.append(f"desktop title {_title_px:.1f}px "
+                              "at 804px stage < 11px")
+    _paint = [html.find("/* 1. edges */"),
+              html.find("/* 2. node halos"),
+              html.find("/* 3. node labels"),
+              html.find("/* 4. edge labels LAST")]
+    if not (_paint[0] != -1 and _paint == sorted(_paint)):
+        r13_ok = False
+        r13_detail.append(f"canvas paint order wrong: {_paint}")
+    for _frag in ("ctx.strokeText(g.label",
+                  "ctx.strokeText(meta.title", "labelsVisible",
+                  "fitK * 1.35"):
         if _frag not in html:
-            r14_ok = False
-            r14_detail.append(f"missing: {_frag}")
-    # Cycle 17 (Gemini Cycle 17 (e)2): proofCount is derived from the
-    # model for EVERY theorem — expected_count = the number of proof
-    # records whose theorem_id is this theorem. The old hardcoded
-    # pythagoras == 3 check drifted silently the day a theorem gained
-    # or lost an alternative proof.
-    _expected_counts = {t["legacy_id"]: sum(1 for p in model["proofs"]
-                                            if p["theorem_id"] == t["id"])
-                        for t in model["theorems"]}
-    for _p in proofs:
-        if not isinstance(_p, dict):
-            continue
-        _pc = _p.get("proofCount")
-        if not isinstance(_pc, int) or _pc < 1:
-            r14_ok = False
-            r14_detail.append(f"{_p.get('id')}: proofCount missing or < 1")
-        elif _pc != _expected_counts.get(_p.get("id")):
-            r14_ok = False
-            r14_detail.append(f"{_p.get('id')}: proofCount={_pc}, expected "
-                              f"{_expected_counts.get(_p.get('id'))} from the model")
-    for _e in edges:
-        if not isinstance(_e, list) or len(_e) != 8:
-            r14_ok = False
-            r14_detail.append(f"edge {_e} does not carry source + relationship (8 elements)")
-            continue
-        if not _e[6]:
-            r14_ok = False
-            r14_detail.append(f"edge {_e[0]}->{_e[1]}: source title empty")
-        if _e[7] not in _TT_RELS:
-            r14_ok = False
-            r14_detail.append(f"edge {_e[0]}->{_e[1]}: relationship {_e[7]!r} not in §3.2.6 set")
-    # Cycle 19: Builds-on / Used-by chip data and the formal
-    # statement block are derived from the model — assert them
-    # against the model for every theorem (a chip pointing at the
-    # wrong theorem, or a stale Lean declaration, must fail here,
-    # not in front of a reader).
-    _legacy_of = {t["id"]: t["legacy_id"] for t in model["theorems"]}
-    _main_of = {t["id"]: next(p for p in model["proofs"]
-                              if p["theorem_id"] == t["id"]
-                              and p["route_class"] == "main")
-                for t in model["theorems"]}
-    _fml_of = {f["id"]: f for f in model["formal_proofs"]}
+            r13_ok = False
+            r13_detail.append(f"paint/halo fragment {_frag!r} absent")
+    check("R13 desktop graph geometry (LAYOUT glyph boxes + "
+          "2-unit margin, zero curve crossings, >=11px titles "
+          "at 804px, canvas paint order labels last)",
+          r13_ok,
+          f"counts={r13_counts}; " + "; ".join(r13_detail[:5])
+          if r13_detail else f"counts={r13_counts}")
+
+    # --- R14: graph + inspector interactivity (Cycle 20) ---
+    # Canvas-era contract: graph_v2 renderer + wiring + 7-tab
+    # inspector + Proof Journey levels + query box. Code/data
+    # presence only (the interaction logic is exercised by the
+    # Node suites in R21/R23 and live-checked by the parent).
+    r14_frags = [
+        'id="graph-canvas"', 'id="graph-mirror"', 'id="pin-path"',
+        'id="graph-preview"', 'window.MathnetGraph',
+        'pinchView', 'previewPlacement', 'pinPathLayout',
+        'hitTestNode', 'hitTestEdge', 'easeOutCubic',
+        'clampView', 'computeControl', 'graph-mirror-btn',
+        'Press Enter to inspect', "addEventListener('focus'",
+        'npv-title', 'onSelectEdge', 'edge-info', 'ei-title',
+        'chain-banner', 'chain-clear', 'edgeInChain',
+        "getElementById('zoom-in')", 'Escape',
+        '#view=(universe|explore|journey|lean|lab|ai|contribute)',
+        'data-insp-tab', 'INSPECTOR_TABS', 'data-level',
+        'data-step-mode', 'data-step-next', 'data-copy-src',
+        'Copy Lean statement', 'data-pin-path', 'mountWidget',
+        'ask-input', 'ask-btn', 'filter-technique',
+        'filter-strength', 'filter-formal', 'filter-depth',
+        'scroll-margin-top', 'data-contribute',
+        'Offer independent verification', 'Challenge this proof',
+        "setHash('#proof='", 'searchTheorems', 'applyVisibility',
+        'focusNode', 'closePinPath', 'data-goto-view',
+        'Lean Centre entry', 'data-ask-example',
+        'id="theme-toggle"', 'data-path-goto', 'data-queue-goto',
+    ]
+    r14_missing = [f for f in r14_frags if f not in html]
+    r14_detail = []
+    if r14_missing:
+        r14_detail.append(f"missing={r14_missing}")
+    for _tab in ("Plain English", "Structured Proof", "Formal",
+                 "Evidence", "Ancestry", "Computation", "History"):
+        if _tab not in html:
+            r14_detail.append(f"inspector tab {_tab!r} absent")
     for _p in proofs:
         if not isinstance(_p, dict):
             continue
-        _tid = _p.get("mnId")
-        _exp_builds = sorted(
-            _legacy_of[d["to_id"]] for d in model["dependencies"]
-            if d["from_id"] == _tid and d["to_kind"] == "theorem")
-        _got_builds = sorted(c.get("id") for c in _p.get("buildsOn", [])
-                             if not c.get("concept"))
-        if _got_builds != _exp_builds:
-            r14_ok = False
-            r14_detail.append(f"{_p.get('id')}: buildsOn theorems "
-                              f"{_got_builds} != model {_exp_builds}")
-        _exp_used = sorted(
-            _legacy_of[d["from_id"]] for d in model["dependencies"]
-            if d["to_id"] == _tid and d["from_kind"] == "theorem")
-        _got_used = sorted(c.get("id") for c in _p.get("usedBy", []))
-        if _got_used != _exp_used:
-            r14_ok = False
-            r14_detail.append(f"{_p.get('id')}: usedBy {_got_used} "
-                              f"!= model {_exp_used}")
-        _fml = _fml_of.get(_main_of[_tid].get("formalisation")) \
-            if _tid in _main_of else None
-        _formal = _p.get("formal")
-        if _fml is None:
-            if _formal is not None:
-                r14_ok = False
-                r14_detail.append(f"{_p.get('id')}: formal block "
-                                  "present but the model has no "
-                                  "formal proof for the main proof")
-        elif not isinstance(_formal, dict) \
-                or _formal.get("declaration") != _fml["mathlib_declaration"] \
-                or _formal.get("leanSource") != _fml["lean_source"] \
-                or _formal.get("file") != _fml["mathlib_file"] \
-                or _formal.get("line") != _fml["mathlib_line"]:
-            r14_ok = False
-            r14_detail.append(f"{_p.get('id')}: formal block does "
-                              "not match the model formal proof")
-    check("R14 graph interactivity present (hover preview data + div, "
-          "edge source + relationship, drag/highlight handlers)",
-          r14_ok,
-          "; ".join(r14_detail) if r14_detail else
-          f"{len(proofs)} PROOFS with proofCount, {len(edges)} EDGES with source + relationship")
+        if not isinstance(_p.get("proofCount"), int) \
+                or _p["proofCount"] < 1:
+            r14_detail.append(f"{_p.get('id')}: proofCount missing")
+        if not isinstance(_p.get("strength"), int) \
+                or not isinstance(_p.get("depth"), int):
+            r14_detail.append(f"{_p.get('id')}: strength/depth missing")
+        if set((_p.get("levels") or {}).keys()) != \
+                {"0", "1", "2", "3", "4"}:
+            r14_detail.append(f"{_p.get('id')}: levels 0-4 incomplete")
+    check("R14 graph + inspector interactivity present "
+          "(canvas, mirror keyboard list, cones, pin-path, "
+          "7 tabs, levels, query box, filters)",
+          not r14_detail,
+          "; ".join(r14_detail[:6]) if r14_detail
+          else f"{len(r14_frags)} fragments + 7 tabs + levels ok")
 
     # --- R15: field-filter parity (Cycle 18, Gemini Cycle 18 (d)1) ---
     # The geometric-series theorem shipped with field "Algebra"
@@ -1364,317 +1268,40 @@
           "; ".join(r15_detail) if r15_detail else
           f"{len(proofs)} fields, options == model fields {_opts}")
 
-    # --- R16: narrow portrait layout geometry (Cycle 18b) ---
-    # The Cycle 18 narrow view (k=1.95 centred on the desktop
-    # layout) made labels readable but cropped 11 of 15 nodes off
-    # a 390px screen. Cycle 18b gives the <=860px breakpoint its
-    # own portrait viewBox + positions (model/narrow_layout.py).
-    # R16 verifies the shipped narrow geometry the way R13
-    # verifies desktop, with narrow metrics: conservative char
-    # widths scaled from R13's (title 7.0px/char at 12.5px ->
-    # 10.1 at 18px; sub 6.1 at 10px -> 10.1 at 16.5px; edge 6.7
-    # at 10.5px -> 10.6 at 16.5px), label boxes at the narrow
-    # baselines' extents, hit circles (r=34/26) as the
-    # label-clearance circles (stricter than R13's halo radii —
-    # a label inside another node's tap target would steal its
-    # taps). Assert: every node positioned, every label box and
-    # hit circle inside the narrow viewBox (with the fit-all
-    # default view that is the all-nodes-visible proof), no
-    # label overlap, no label on another node's hit circle, edge
-    # labels inside the viewBox and clear of node labels, hit
-    # circles, endpoint cores (r=19/11), each other and other
-    # lines. Plus the shipped-CSS contract: the stage
-    # aspect-ratio equals the narrow viewBox ratio (no letterbox)
-    # and the narrow font sizes render at >=11px titles / >=10px
-    # subs and edge labels on a 390px phone (stage 348px =
-    # 390 - 40 wrap padding - 2 graph-box border). Line-vs-circle
-    # crossings are NOT asserted (the accepted residual class —
-    # lines draw before nodes, circles cover them; the Cycle 18b
-    # search reports them for the record).
-    # Cycle 19 strengthening (same metric-vs-render repair as
-    # R13): glyph-extent boxes + 2-unit margin on every overlap /
-    # crossing test; the narrow stage must NOT carry
-    # max-height:92vh (dropped so the page scrolls naturally —
-    # with the cap gone, 348/_NW is the honest rendered scale);
-    # the edge-label halo and the widened narrow node-text halo
-    # (5px) are asserted; and non-incident line-vs-node-label
-    # crossings are BOUNDED (<= 88, the verified count at 13
-    # theorems) rather than zero — in the two-column portrait
-    # layout straight edges from lower rows to the concept band
-    # must pass upper label zones, so zero is geometrically
-    # impossible; the bound is a no-regression guard and the 5px
-    # halo masks the glyphs (Cycle 20's elbow routing is the
-    # structural cure).
-    _npos = extract_js_array(html, "NARROW_POS")
-    _nvb = extract_js_array(html, "NARROW_VIEWBOX")
-    _nep = extract_js_array(html, "NARROW_EDGE_POS") or {}
-    _nlab = extract_js_array(html, "NARROW_EDGE_LABEL") or {}
-    _r16_detail = []
-    _r16_ok = True
-    if not isinstance(_npos, dict) or not _npos \
-            or not isinstance(_nvb, dict) \
-            or not isinstance(_nvb.get("w"), (int, float)) \
-            or not isinstance(_nvb.get("h"), (int, float)):
-        _r16_ok = False
-        _r16_detail.append("NARROW_POS / NARROW_VIEWBOX missing or malformed")
-    else:
-        _NW, _NH = _nvb["w"], _nvb["h"]
-        if not _NH > _NW:
-            _r16_ok = False
-            _r16_detail.append(f"narrow viewBox {_NW}x{_NH} is not portrait")
-        _W_LBL_N, _W_SUB_N, _W_EDGE_N = 10.1, 10.1, 10.6
-        # Cycle 19: glyph-extent boxes (baselines: thm title
-        # y+48 @18px, thm sub y+63 @16.5px, cpt title y+30
-        # @18px, cpt sub y+44 @16.5px; extents -0.8em..+0.3em)
-        # + 2-unit margin, mirroring narrow_layout.py.
-        _NM = 2.0
-        _N_CROSSING_BOUND = 88
-
-        def _nib(_b):
-            return (_b[2] - _NM, _b[3] - _NM, _b[4] + _NM, _b[5] + _NM)
-
-        def _nov(_a, _b):
-            return (_a[0] < _b[2] and _b[0] < _a[2]
-                    and _a[1] < _b[3] and _b[1] < _a[3])
-
-        if "max-height:92vh" in html:
-            _r16_ok = False
-            _r16_detail.append("narrow stage still carries "
-                               "max-height:92vh (Cycle 19 drops "
-                               "the cap; the rendered-size maths "
-                               "assumes it absent)")
-        if "paint-order:stroke;stroke:#020304;stroke-width:4px" not in html:
-            _r16_ok = False
-            _r16_detail.append("edge-label halo CSS missing")
-        if "font-size:18px;stroke-width:5px" not in html:
-            _r16_ok = False
-            _r16_detail.append("narrow node-text halo (5px) missing")
-        _nboxes = []  # (kind, id, x0, y0, x1, y1, text)
-        _ncircs = []  # (id, x, y, hit_r, core_r)
-        for _p in proofs:
-            if not isinstance(_p, dict):
-                continue
-            _pid = _p["id"]
-            _pt = _npos.get(_pid)
-            if _pt is None:
-                _r16_ok = False
-                _r16_detail.append(f"NARROW_POS missing theorem {_pid}")
-                continue
-            _lab = _short.get(_pid) or _p["title"].split(" — ")[0]
-            _lw = len(_lab) * _W_LBL_N
-            _nboxes.append(("thm-label", _pid, _pt["x"] - _lw / 2,
-                            _pt["y"] + 33, _pt["x"] + _lw / 2,
-                            _pt["y"] + 54, _lab))
-            _sw = len(_p.get("field", "")) * _W_SUB_N
-            _nboxes.append(("thm-sub", _pid, _pt["x"] - _sw / 2,
-                            _pt["y"] + 49, _pt["x"] + _sw / 2,
-                            _pt["y"] + 68, _p.get("field", "")))
-            _ncircs.append((_pid, _pt["x"], _pt["y"], 34, 19))
-        for _c in concepts:
-            if not isinstance(_c, dict):
-                continue
-            _pt = _npos.get(_c["id"])
-            if _pt is None:
-                _r16_ok = False
-                _r16_detail.append(f"NARROW_POS missing concept {_c['id']}")
-                continue
-            _lw = len(_c.get("label", "")) * _W_LBL_N
-            _nboxes.append(("cpt-label", _c["id"], _pt["x"] - _lw / 2,
-                            _pt["y"] + 15, _pt["x"] + _lw / 2,
-                            _pt["y"] + 36, _c.get("label", "")))
-            _sw = len(_c.get("sub", "")) * _W_SUB_N
-            _nboxes.append(("cpt-sub", _c["id"], _pt["x"] - _sw / 2,
-                            _pt["y"] + 30, _pt["x"] + _sw / 2,
-                            _pt["y"] + 49, _c.get("sub", "")))
-            _ncircs.append((_c["id"], _pt["x"], _pt["y"], 26, 11))
-        for (_cid, _cx, _cy, _hr, _cr) in _ncircs:
-            if _cx - _hr < 0 or _cx + _hr > _NW \
-                    or _cy - _hr < 0 or _cy + _hr > _NH:
-                _r16_ok = False
-                _r16_detail.append(f"narrow node circle out of viewBox: "
-                                   f"{_cid} at ({_cx},{_cy}) r={_hr}")
-        for _b in _nboxes:
-            if _b[2] < 0 or _b[4] > _NW or _b[3] < 0 or _b[5] > _NH:
-                _r16_ok = False
-                _r16_detail.append(f"narrow label out of viewBox: {_b[0]} "
-                                   f"{_b[1]} {_b[6]!r} x[{_b[2]:.0f},{_b[4]:.0f}] "
-                                   f"y[{_b[3]:.0f},{_b[5]:.0f}]")
-        for _i in range(len(_nboxes)):
-            for _j in range(_i + 1, len(_nboxes)):
-                _a, _b = _nboxes[_i], _nboxes[_j]
-                if _a[1] == _b[1]:
-                    continue
-                if _nov(_nib(_a), (_b[2], _b[3], _b[4], _b[5])):
-                    _r16_ok = False
-                    _r16_detail.append(f"narrow label overlap: {_a[0]} "
-                                       f"{_a[1]} {_a[6]!r} vs {_b[0]} "
-                                       f"{_b[1]} {_b[6]!r}")
-        def _nbox_circle(_b, _cx, _cy, _r):
-            _nx = max(_b[0], min(_cx, _b[2]))
-            _ny = max(_b[1], min(_cy, _b[3]))
-            return (_nx - _cx) ** 2 + (_ny - _cy) ** 2 < _r ** 2
-        for _b in _nboxes:
-            for (_cid, _cx, _cy, _hr, _cr) in _ncircs:
-                if _cid == _b[1]:
-                    continue
-                if _nbox_circle(_nib(_b), _cx, _cy, _hr):
-                    _r16_ok = False
-                    _r16_detail.append(f"narrow label on node: {_b[0]} "
-                                       f"{_b[1]} {_b[6]!r} overlaps node "
-                                       f"{_cid} hit r={_hr}")
-        def _nseg_hits_box(_x1, _y1, _x2, _y2, _bx0, _by0, _bx1, _by1):
-            _dx, _dy = _x2 - _x1, _y2 - _y1
-            _t0, _t1 = 0.0, 1.0
-            for _p, _q in ((-_dx, _x1 - _bx0), (_dx, _bx1 - _x1),
-                           (-_dy, _y1 - _by0), (_dy, _by1 - _y1)):
-                if _p == 0:
-                    if _q < 0:
-                        return False
-                else:
-                    _t = _q / _p
-                    if _p < 0:
-                        _t0 = max(_t0, _t)
-                    else:
-                        _t1 = min(_t1, _t)
-                    if _t0 > _t1:
-                        return False
-            return True
-        _nedge_boxes = []
-        for _e in edges:
-            if not isinstance(_e, list) or len(_e) < 6:
-                continue
-            _a = _npos.get(_e[0])
-            _b = _npos.get(_e[1])
-            if _a is None or _b is None:
-                continue
-            _ep = _nep.get(f"{_e[0]}->{_e[1]}") or [0.5, 0, -10]
-            _frac = _ep[0] if isinstance(_ep[0], (int, float)) else 0.5
-            _ox = _ep[1] or 0
-            _oy = _ep[2] if isinstance(_ep[2], (int, float)) else -10
-            _lx = _a["x"] + (_b["x"] - _a["x"]) * _frac + _ox
-            _ly = _a["y"] + (_b["y"] - _a["y"]) * _frac + _oy
-            # Narrow label text: the NARROW_EDGE_LABEL abbreviation
-            # where the generator emitted one (the 201-unit
-            # "modern telling uses" has no valid portrait
-            # placement), else the desktop e[2] text.
-            _ltxt = _nlab.get(f"{_e[0]}->{_e[1]}") or str(_e[2])
-            _lw = len(_ltxt) * _W_EDGE_N
-            # Glyph extents for the 16.5px narrow edge font:
-            # baseline -0.8em .. +0.3em (Cycle 19; was +/-10).
-            _eb = (_lx - _lw / 2, _ly - 13, _lx + _lw / 2, _ly + 5)
-            _nedge_boxes.append((_e, _eb))
-            if _eb[0] < 0 or _eb[2] > _NW or _eb[1] < 0 or _eb[3] > _NH:
-                _r16_ok = False
-                _r16_detail.append(f"narrow edge label out of viewBox: "
-                                   f"{_e[2]!r} ({_e[0]}->{_e[1]}) at "
-                                   f"({_lx:.0f},{_ly:.0f})")
-            _nieb = (_eb[0] - _NM, _eb[1] - _NM, _eb[2] + _NM, _eb[3] + _NM)
-            for _b in _nboxes:
-                if _nov(_nieb, (_b[2], _b[3], _b[4], _b[5])):
-                    _r16_ok = False
-                    _r16_detail.append(f"narrow edge label {_e[2]!r} "
-                                       f"({_e[0]}->{_e[1]}) overlaps "
-                                       f"{_b[0]} {_b[1]} {_b[6]!r}")
-            for (_cid, _cx, _cy, _hr, _cr) in _ncircs:
-                _r = _cr if _cid in (_e[0], _e[1]) else _hr
-                if _nbox_circle(_nieb, _cx, _cy, _r):
-                    _r16_ok = False
-                    _r16_detail.append(f"narrow edge label {_e[2]!r} "
-                                       f"({_e[0]}->{_e[1]}) on node "
-                                       f"{_cid} r={_r}")
-        for _i in range(len(_nedge_boxes)):
-            for _j in range(_i + 1, len(_nedge_boxes)):
-                _ei, _bi = _nedge_boxes[_i]
-                _ej, _bj = _nedge_boxes[_j]
-                if _nov((_bi[0] - _NM, _bi[1] - _NM,
-                         _bi[2] + _NM, _bi[3] + _NM), _bj):
-                    _r16_ok = False
-                    _r16_detail.append(f"narrow edge labels overlap: "
-                                       f"{_ei[2]!r} ({_ei[0]}->{_ei[1]}) "
-                                       f"vs {_ej[2]!r} "
-                                       f"({_ej[0]}->{_ej[1]})")
-        for _e, _eb in _nedge_boxes:
-            for _o in edges:
-                if not isinstance(_o, list) or len(_o) < 2 or _o is _e:
-                    continue
-                _oa = _npos.get(_o[0])
-                _ob = _npos.get(_o[1])
-                if _oa is None or _ob is None:
-                    continue
-                if _nseg_hits_box(_oa["x"], _oa["y"], _ob["x"], _ob["y"],
-                                  _eb[0] - _NM, _eb[1] - _NM,
-                                  _eb[2] + _NM, _eb[3] + _NM):
-                    _r16_ok = False
-                    _r16_detail.append(f"narrow edge label {_e[2]!r} "
-                                       f"({_e[0]}->{_e[1]}) crossed by "
-                                       f"line {_o[0]}->{_o[1]}")
-        # Cycle 19: non-incident line-vs-node-label crossings,
-        # bounded (see the header note — zero is geometrically
-        # impossible with straight portrait edges; the bound is
-        # the no-regression guard, the 5px halo masks glyphs).
-        _ncross = 0
-        for _b in _nboxes:
-            _ibx = _nib(_b)
-            for _o in edges:
-                if not isinstance(_o, list) or len(_o) < 2:
-                    continue
-                if _b[1] in (_o[0], _o[1]):
-                    continue
-                _oa = _npos.get(_o[0])
-                _ob = _npos.get(_o[1])
-                if _oa is None or _ob is None:
-                    continue
-                if _nseg_hits_box(_oa["x"], _oa["y"], _ob["x"], _ob["y"],
-                                  _ibx[0], _ibx[1], _ibx[2], _ibx[3]):
-                    _ncross += 1
-        if _ncross > _N_CROSSING_BOUND:
-            _r16_ok = False
-            _r16_detail.append(f"narrow line-vs-node-label crossings "
-                               f"{_ncross} exceed the Cycle 19 bound "
-                               f"{_N_CROSSING_BOUND}")
-        # Shipped-CSS contract: stage aspect-ratio == viewBox
-        # ratio (no letterbox) and rendered sizes at 390px.
-        _ar = re.search(r"\.graph-stage\{height:auto;aspect-ratio:"
-                        r"(\d+)/(\d+)[;}]", html)
-        if not _ar:
-            _r16_ok = False
-            _r16_detail.append("narrow .graph-stage aspect-ratio rule missing")
-        elif (int(_ar.group(1)), int(_ar.group(2))) != (_NW, _NH):
-            _r16_ok = False
-            _r16_detail.append(f"stage aspect-ratio {_ar.group(1)}/"
-                               f"{_ar.group(2)} != narrow viewBox "
-                               f"{_NW}/{_NH} — the stage would letterbox")
-        _css = re.search(r"@media \(max-width:860px\)\{\s*"
-                         r"\.node text\{font-size:([\d.]+)px[^}]*\}\s*"
-                         r"\.node \.sub\{font-size:([\d.]+)px\}\s*"
-                         r"\.edge-label\{font-size:([\d.]+)px\}", html)
-        if not _css:
-            _r16_ok = False
-            _r16_detail.append("narrow label font-size rules missing")
-        else:
-            _s390 = 348 / _NW
-            _rt = float(_css.group(1)) * _s390
-            _rs = float(_css.group(2)) * _s390
-            _re = float(_css.group(3)) * _s390
-            if _rt < 11 or _rs < 10 or _re < 10:
-                _r16_ok = False
-                _r16_detail.append(f"rendered sizes at 390px below "
-                                   f"target: titles {_rt:.2f}px "
-                                   f"(>=11), subs {_rs:.2f}px (>=10), "
-                                   f"edge labels {_re:.2f}px (>=10)")
-    check("R16 narrow portrait layout (glyph-extent boxes + 2-unit "
-          "margin: all nodes + labels in the narrow viewBox, no "
-          "overlaps, edge labels clear, line-vs-label crossings "
-          "within bound, no max-height cap, halos present, stage "
-          "aspect-ratio matches, rendered sizes at 390px)",
-          _r16_ok,
-          "; ".join(_r16_detail) if _r16_detail else
-          f"{len(_npos) if isinstance(_npos, dict) else 0} narrow "
-          f"positions, viewBox "
-          f"{_nvb.get('w') if isinstance(_nvb, dict) else '?'}x"
-          f"{_nvb.get('h') if isinstance(_nvb, dict) else '?'}, "
-          f"line-vs-label crossings {_ncross if isinstance(_npos, dict) and _npos else '?'}"
-          f" (bound 88)")
+    # --- R16: narrow portrait layout (Cycle 20) ---
+    # The narrow LAYOUT is verified exactly as R13 verifies
+    # desktop (zero hard violations — stronger than Cycle 19's
+    # <88 straight-line crossing bound), plus rendered sizes
+    # at a 350px render width (390px phone minus page padding)
+    # and the stage aspect/touch contract that keeps every
+    # node visible at fit-all without trapping page scroll.
+    r16_counts, r16_detail = _geom20("narrow")
+    r16_ok = all(v == 0 for v in r16_counts.values())
+    if isinstance(_layout20, dict) and "narrow" in _layout20:
+        _nw = _layout20["narrow"]["w"]
+        _nf = _layout20["narrow"]["fonts"]
+        for _k, _min in (("title", 11), ("sub", 10), ("edge", 10)):
+            _px = _nf[_k] * 350 / _nw
+            if _px < _min:
+                r16_ok = False
+                r16_detail.append(f"narrow {_k} {_px:.1f}px at "
+                                  f"350px < {_min}px")
+    for _frag in ("stage.style.aspectRatio",
+                  ".graph-stage.graph-zoomed{touch-action:none}",
+                  "touch-action:pan-y"):
+        if _frag not in html:
+            r16_ok = False
+            r16_detail.append(f"stage contract {_frag!r} absent")
+    if "max-height:92vh" in html:
+        r16_ok = False
+        r16_detail.append("stage max-height cap present")
+    check("R16 narrow portrait layout (zero hard geometry "
+          "violations, >=11px titles at 350px, aspect-fit "
+          "stage, scroll pass-through)",
+          r16_ok,
+          f"counts={r16_counts}; " + "; ".join(r16_detail[:5])
+          if r16_detail else f"counts={r16_counts}")
+
     # --- R17: Research Lab segregation + honesty (Cycle 19
     #       integration) ---
     # The Lab publishes Jake's own unrefereed preprints beside the
@@ -1721,6 +1348,24 @@
     if re.search(r"MN-(THM|PRF|FML|VRF|SRC|DEP|CON)-\d{6}", _lab_text):
         r17_ok = False
         r17_detail.append("lab data references an MN id")
+    # Cycle 19 live-fix (Gemini hardening): HTML-region
+    # segregation mirroring R18's _outside_ai. An RL id leaking
+    # into Universe/Explore/Journey/Lean markup, or an MN id
+    # leaking into the Lab region, must fail here. (The script
+    # hash regex literal "#lab=(RL-\d{3})" cannot match the
+    # digit regex RL-\d{3} — it contains no digits — so the
+    # plain search needs no script exclusion.)
+    _outside_lab = html.replace(_lab_region, "", 1) \
+        if _lab_region else html
+    if re.search(r"RL-\d{3}", _outside_lab):
+        r17_ok = False
+        r17_detail.append("an RL id appears outside the "
+                          "Research Lab view")
+    if re.search(r"MN-(THM|PRF|FML|VRF|SRC|DEP|CON)-\d{6}",
+                 _lab_region):
+        r17_ok = False
+        r17_detail.append("an MN id appears in the Research "
+                          "Lab view")
     _lab_ids = [i.get("id") for i in _lab_items]
     if len(_lab_ids) != len(set(_lab_ids)) or any(
             not re.fullmatch(r"RL-\d{3}", x or "") for x in _lab_ids):
@@ -1749,7 +1394,9 @@
         r17_ok = False
         r17_detail.append("nav label 'Research Lab (Unrefereed)' missing")
     for _pat in (r"\bNQE\b", r"Theorem\s+8\.7\b",
-                 r"Jensen\s+stability", r"Theorem\s+8\b"):
+                 r"Jensen\s+stability", r"Theorem\s+8\b",
+                 r"Nonlinear\s+Quantum\s+Extensions",
+                 r"\bThm\.?\s*8\.7\b"):
         if re.search(_pat, _lab_region, re.I) \
                 or re.search(_pat, _lab_text, re.I):
             r17_ok = False
@@ -1910,8 +1557,16 @@
         _kn_text = " ".join(str(_k.get("label", "")) + " "
                             + str(_k.get("value", ""))
                             for _k in _e.get("key_numbers") or [])
+        # Cycle 19 live-fix (Gemini hardening): exact-token
+        # match, not substring — "12" must not pass because
+        # key_numbers contains "2012", nor "100" because it
+        # contains "1,000,000". Tokens are compared with
+        # trailing sentence punctuation stripped on both sides
+        # ("2012." at a sentence end is the token "2012").
+        _kn_tokens = {t.rstrip(".,") for t in
+                      re.findall(r"\d[\d,.]*", _kn_text)}
         for _num in re.findall(r"\d[\d,.]*", _line):
-            if _num not in _kn_text:
+            if _num.rstrip(".,") not in _kn_tokens:
                 r18_ok = False
                 r18_detail.append(f"{_eid}: banzai_line digit {_num} "
                                   "not in key_numbers")
@@ -1988,6 +1643,547 @@
           f"{len(_ai_data)} breakthroughs, bubbles verbatim, "
           "sources linked")
 
+    # --- R19: six-layer evidence derivations (Cycle 20) ---
+    # Independent re-implementation of Gemini's Part 2(a) model:
+    # recompute every layer/strength/depth/gate from the model +
+    # pinned comp run and compare with the PROOFS data the page
+    # renders. Guards never import the code they check.
+    import hashlib as _hashlib19
+    r19_ok, r19_detail = True, []
+    try:
+        _comp19 = json.loads((_HERE / "comp-checks-run.json")
+                             .read_text(encoding="utf-8"))
+        _script_sha19 = _hashlib19.sha256(
+            (_HERE / "run_comp_checks.py").read_bytes()).hexdigest()
+        if _comp19.get("script_sha256") != _script_sha19:
+            r19_ok = False
+            r19_detail.append("comp run script SHA stale")
+        _src19 = {x["id"]: x for x in model["sources"]}
+        _runs19 = {v["id"]: v for v in model["verification_runs"]}
+        def _rhu19(x):
+            return int(x + 0.5)
+        _exp19 = {}
+        for _t in model["theorems"]:
+            _main = next(x for x in model["proofs"]
+                         if x["theorem_id"] == _t["id"]
+                         and x["route_class"] == "main")
+            _ev = _main["evidence"]
+            _parties = sorted({_src19[x]["source_party"]
+                               for x in _t["status_sources"]
+                               if x in _src19})
+            _peer = _ev["peer_reviewed_publication"]["value"] \
+                == "present"
+            _L1 = ("present" if (_ev["established_proof_in_literature"]
+                    ["value"] == "present" and len(_parties) >= 2)
+                   else "absent")
+            _L2 = ("present" if (len(_main.get("proof") or []) >= 2
+                    and (_main.get("mistakes") or "").strip()
+                    and len(_main.get("ancestry_logical") or []) >= 1)
+                   else "absent")
+            _fml = next((f for f in model["formal_proofs"]
+                         if f["id"] == _main.get("formalisation")),
+                        None)
+            _logs = [_runs19[r] for r in (_fml or {}).get(
+                "verification_logs", []) if r in _runs19]
+            _L3 = ("present" if (_ev["formal_lean_verification"]
+                    ["value"] == "present" and _fml is not None
+                    and _fml.get("verification_status") == "verified"
+                    and bool(_logs)
+                    and _logs[-1].get("build_result") == "success")
+                   else "absent")
+            _L4 = ("present" if (_t.get("independent_reverification")
+                    or {}).get("status") == "present" else "absent")
+            _cc = (_comp19.get("results") or {}).get(_t["id"], {})
+            # Cycle 20b Q2 mirror: allowlist {MN-THM-000013}.
+            _L5 = ("present" if _cc.get("status") == "pass"
+                   else "not_applicable"
+                   if (_cc.get("status") == "not_applicable"
+                       and _t["id"] == "MN-THM-000013"
+                       and (_cc.get("note") or "").strip())
+                   else "absent")
+            _cl = _t.get("challenge_log") or {}
+            _ch = int(_cl.get("open_critical_challenges", 0))
+            _rv = int(_cl.get("independent_human_reviews", 0))
+            _L6 = "present" if _cl.get("log_status") == "open" \
+                else "absent"
+            _layers = {"L1": _L1, "L2": _L2, "L3": _L3, "L4": _L4,
+                       "L5": _L5, "L6": _L6}
+            _earned = (20 * (_L1 == "present")
+                       + 15 * (_L2 == "present")
+                       + 25 * (_L3 == "present")
+                       + 20 * (_L4 == "present")
+                       + 10 * (_L5 == "present"))
+            if _L6 == "present":
+                if _ch == 0:
+                    _earned += 5
+                if _rv >= 1:
+                    _earned += 5
+            _strength = (_rhu19(_earned / 90 * 100)
+                         if _L5 == "not_applicable" else _earned)
+            _depth = sum(1 for v in _layers.values()
+                         if v == "present")
+            if not all(_layers[k] == "present"
+                       for k in ("L1", "L2", "L3")):
+                _gate = "NOT_ESTABLISHED"
+            elif _ch > 0:
+                _gate = "UNDER_CHALLENGE"
+            else:
+                _gate = "ESTABLISHED"
+            _exp19[_t["legacy_id"]] = (_layers, _strength, _depth,
+                                       _gate, _parties, _peer,
+                                       _ch, _rv)
+        if len(proofs) != len(_exp19):
+            r19_ok = False
+            r19_detail.append("proof count != model theorems")
+        for _p in proofs:
+            if not isinstance(_p, dict) or _p.get("id") not in _exp19:
+                r19_ok = False
+                r19_detail.append(f"page proof {_p.get('id')!r} "
+                                  "not in model")
+                continue
+            (_layers, _strength, _depth, _gate, _parties, _peer,
+             _ch, _rv) = _exp19[_p["id"]]
+            for _k in ("L1", "L2", "L3", "L4", "L5", "L6"):
+                _got = ((_p.get("layers") or {}).get(_k) or {}) \
+                    .get("status")
+                if _got != _layers[_k]:
+                    r19_ok = False
+                    r19_detail.append(
+                        f"{_p['id']} {_k}: page {_got!r} != "
+                        f"recomputed {_layers[_k]!r}")
+            if _p.get("strength") != _strength:
+                r19_ok = False
+                r19_detail.append(
+                    f"{_p['id']}: strength {_p.get('strength')} "
+                    f"!= {_strength}")
+            if _p.get("depth") != _depth:
+                r19_ok = False
+                r19_detail.append(
+                    f"{_p['id']}: depth {_p.get('depth')} "
+                    f"!= {_depth}")
+            if _p.get("gate") != _gate:
+                r19_ok = False
+                r19_detail.append(
+                    f"{_p['id']}: gate {_p.get('gate')} != {_gate}")
+            _l1 = (_p.get("layers") or {}).get("L1") or {}
+            if sorted(_l1.get("parties") or []) != _parties:
+                r19_ok = False
+                r19_detail.append(f"{_p['id']}: L1 parties drift")
+            if bool(_l1.get("peerReviewed")) != _peer:
+                r19_ok = False
+                r19_detail.append(f"{_p['id']}: L1 peer badge drift")
+            _l6 = (_p.get("layers") or {}).get("L6") or {}
+            if _l6.get("challenges") != _ch \
+                    or _l6.get("reviews") != _rv:
+                r19_ok = False
+                r19_detail.append(f"{_p['id']}: L6 counts drift")
+        _est19 = sum(1 for v in _exp19.values()
+                     if v[3] == "ESTABLISHED")
+        _mean_d19 = sum(v[2] for v in _exp19.values()) / len(_exp19)
+        _mean_s19 = _rhu19(sum(v[1] for v in _exp19.values())
+                           / len(_exp19))
+        _bar19 = re.search(r'<div class="status-bar".*?</div></div>',
+                           html, re.S)
+        _bar_text19 = _norm(re.sub(r"<[^>]+>", " ",
+                                   _bar19.group(0))) \
+            if _bar19 else ""
+        for _frag in (f"{_est19} Established Proven Results",
+                      "0 Conjectures", "0 Open Problems",
+                      f"Average Evidence Depth: "
+                      f"{_mean_d19:.1f} of 6 layers",
+                      f"Mean Strength: {_mean_s19}/100"):
+            if _frag not in _bar_text19:
+                r19_ok = False
+                r19_detail.append(f"status bar missing {_frag!r}")
+    except Exception as _e19:
+        r19_ok = False
+        r19_detail.append(f"{type(_e19).__name__}: {_e19}")
+    check("R19 six-layer evidence derivations recomputed "
+          "(layers, strength, depth, gate, status bar)",
+          r19_ok, "; ".join(r19_detail[:6])
+          if r19_detail else "16 theorems recomputed, bar matches")
+
+    # --- R20: Established gate integrity (Cycle 20) ---
+    r20_ok, r20_detail = True, []
+    _gate_counts = {"ESTABLISHED": 0, "UNDER_CHALLENGE": 0,
+                    "NOT_ESTABLISHED": 0}
+    for _p in proofs:
+        if not isinstance(_p, dict):
+            continue
+        _g = _p.get("gate")
+        if _g not in _gate_counts:
+            r20_ok = False
+            r20_detail.append(f"{_p.get('id')}: gate {_g!r} unknown")
+            continue
+        _gate_counts[_g] += 1
+        _lay = _p.get("layers") or {}
+        if _g == "NOT_ESTABLISHED":
+            r20_ok = False
+            r20_detail.append(f"{_p['id']}: NOT_ESTABLISHED "
+                              "rendered — generator gate failed")
+        if _g == "ESTABLISHED":
+            for _k in ("L1", "L2", "L3"):
+                if (_lay.get(_k) or {}).get("status") != "present":
+                    r20_ok = False
+                    r20_detail.append(f"{_p['id']}: ESTABLISHED "
+                                      f"with {_k} absent")
+            if ((_lay.get("L6") or {}).get("challenges") or 0) != 0:
+                r20_ok = False
+                r20_detail.append(f"{_p['id']}: ESTABLISHED with "
+                                  "open challenges")
+        if _g == "UNDER_CHALLENGE":
+            if "Under challenge" not in (_p.get("badgeLabels")
+                                         or []):
+                r20_ok = False
+                r20_detail.append(f"{_p['id']}: UNDER_CHALLENGE "
+                                  "not badged")
+            if ((_lay.get("L6") or {}).get("challenges") or 0) < 1:
+                r20_ok = False
+                r20_detail.append(f"{_p['id']}: UNDER_CHALLENGE "
+                                  "with no open challenge")
+    if "Established gate passed" not in html:
+        r20_ok = False
+        r20_detail.append("gate-passed rendering copy absent")
+    if "Under challenge" not in html:
+        r20_ok = False
+        r20_detail.append("UNDER_CHALLENGE rendering copy absent")
+    _bar20 = re.search(r"<b>(\d+)</b> Established Proven Results",
+                       html)
+    if not _bar20 or int(_bar20.group(1)) != \
+            _gate_counts["ESTABLISHED"]:
+        r20_ok = False
+        r20_detail.append("status-bar established count != "
+                          "gate count")
+    # Cycle 20b Q4: the canvas colours by gate. NODES must carry
+    # each theorem's gate (matching the proof record), and the
+    # emitted draw code must branch UNDER_CHALLENGE to amber —
+    # an UNDER_CHALLENGE node must never retain the cyan glow.
+    if isinstance(_nodes20, dict):
+        for _p in proofs:
+            if not isinstance(_p, dict):
+                continue
+            _meta20 = _nodes20.get(_p.get("id")) or {}
+            if _meta20.get("gate") != _p.get("gate"):
+                r20_ok = False
+                r20_detail.append(
+                    f"NODES {_p.get('id')}: gate "
+                    f"{_meta20.get('gate')!r} != proof gate "
+                    f"{_p.get('gate')!r}")
+    else:
+        r20_ok = False
+        r20_detail.append("NODES missing for gate-colour check")
+    for _frag20 in ("gate === 'UNDER_CHALLENGE'", "th.amber",
+                    "Under challenge (not counted as "
+                    "Established)"):
+        if _frag20 not in html:
+            r20_ok = False
+            r20_detail.append(f"amber-state fragment "
+                              f"{_frag20!r} absent")
+    check("R20 Established gate integrity in rendered data",
+          r20_ok, "; ".join(r20_detail[:6])
+          if r20_detail else f"gate counts {_gate_counts}")
+
+    # --- R21: graph structural contract + cones (Cycle 20) ---
+    r21_ok, r21_detail = True, []
+    if not isinstance(_layout20, dict) \
+            or not isinstance(_nodes20, dict):
+        r21_ok = False
+        r21_detail.append("LAYOUT/NODES missing")
+    else:
+        if set(_nodes20) != set(_labels20):
+            r21_ok = False
+            r21_detail.append("NODES set != model node set")
+        for _which in ("desktop", "narrow"):
+            _ln = _layout20.get(_which, {}).get("nodes", {})
+            if set(_ln) != set(_labels20):
+                r21_ok = False
+                r21_detail.append(f"LAYOUT.{_which} node set drift")
+            for _e in _layout20.get(_which, {}).get("edges", []):
+                if _e["from"] not in _ln or _e["to"] not in _ln:
+                    r21_ok = False
+                    r21_detail.append(f"LAYOUT.{_which} edge "
+                                      "endpoint unresolved")
+        # Foundational depths recomputed from model prerequisites.
+        _conc21 = {c["id"] for c in model["concepts"]}
+        _thm21 = {t["id"]: t for t in model["theorems"]}
+        _dep21 = {}
+        def _fdep21(tid, stack=()):
+            if tid in _dep21:
+                return _dep21[tid]
+            if tid in stack:
+                return 1
+            _ps = _thm21[tid].get("prerequisites", [])
+            _d = 1 + max([0 if x in _conc21
+                          else _fdep21(x, stack + (tid,))
+                          for x in _ps], default=0)
+            _dep21[tid] = _d
+            return _d
+        for _t in model["theorems"]:
+            _meta = _nodes20.get(_t["legacy_id"]) or {}
+            if _meta.get("mnId") != _t["id"] \
+                    or _meta.get("field") != _t["field"] \
+                    or _meta.get("depth") != _fdep21(_t["id"]):
+                r21_ok = False
+                r21_detail.append(f"NODES {_t['legacy_id']} "
+                                  "meta drift")
+        # Cones: Python BFS over page EDGES vs Node graph_v2.
+        def _bfs21(start, forward):
+            seen = {start}
+            out = []
+            queue = [start]
+            while queue:
+                cur = queue.pop(0)
+                nxt = [e["to"] if forward else e["from"]
+                       for e in edges
+                       if (e["from"] if forward else e["to"]) == cur]
+                for x in nxt:
+                    if x not in seen:
+                        seen.add(x)
+                        out.append(x)
+                        queue.append(x)
+            return sorted(out)
+        _exp_cones = {nid: {"ancestors": _bfs21(nid, True),
+                            "descendants": _bfs21(nid, False)}
+                      for nid in sorted(_labels20)}
+        import shutil as _sh21
+        import subprocess as _sp21
+        import tempfile as _tf21
+        _node21 = _sh21.which("node")
+        if not _node21:
+            r21_ok = False
+            r21_detail.append("node not on PATH for cones check")
+        else:
+            _js21 = (
+                "const G=require(process.argv[2]);"
+                "const fs=require('fs');"
+                "const edges=JSON.parse(fs.readFileSync("
+                "process.argv[3],'utf8'));"
+                "const ids=JSON.parse(fs.readFileSync("
+                "process.argv[4],'utf8'));"
+                "const out={cones:{},pins:{}};"
+                "ids.forEach(id=>{out.cones[id]=G.cones(id,edges);"
+                "out.pins[id]=G.pinPathLayout(id,edges);});"
+                # Cycle 20b Q5: mirror membership vs visibility.
+                "const posObj={};ids.forEach((id,i)=>{"
+                "posObj[id]={x:i,y:0,kind:'theorem'};});"
+                "const visObj={};ids.forEach((id,i)=>{"
+                "if(i%3!==2)visObj[id]=true;});"
+                "out.mirrors={all:G.mirrorIds(posObj,null),"
+                "filtered:G.mirrorIds(posObj,visObj),"
+                "none:G.mirrorIds(posObj,{})};"
+                "console.log(JSON.stringify(out));")
+            try:
+                with _tf21.TemporaryDirectory() as _td:
+                    _ep = Path(_td) / "edges.json"
+                    _ip = Path(_td) / "ids.json"
+                    _jp = Path(_td) / "cones.js"
+                    _ep.write_text(json.dumps(
+                        [{"from": e["from"], "to": e["to"]}
+                         for e in edges]), encoding="utf-8")
+                    _ip.write_text(json.dumps(
+                        sorted(_labels20)), encoding="utf-8")
+                    _jp.write_text(_js21, encoding="utf-8")
+                    _r21 = _sp21.run(
+                        [_node21, str(_jp),
+                         str(_HERE / "graph_v2.js"), str(_ep),
+                         str(_ip)], capture_output=True, text=True)
+                if _r21.returncode != 0:
+                    r21_ok = False
+                    r21_detail.append("node cones failed: "
+                                      + _r21.stderr[-200:])
+                else:
+                    _got21 = json.loads(_r21.stdout)
+                    for _nid, _exp in _exp_cones.items():
+                        if _got21["cones"].get(_nid) != _exp:
+                            r21_ok = False
+                            r21_detail.append(
+                                f"cones {_nid} drift")
+                        _rows = _got21["pins"].get(_nid) or []
+                        _flat = [x for row in _rows for x in row]
+                        if sorted(_flat) != sorted(
+                                _exp["ancestors"] + [_nid]):
+                            r21_ok = False
+                            r21_detail.append(
+                                f"pin rows {_nid} do not "
+                                "partition its cone")
+                        if not _rows or _nid not in _rows[-1]:
+                            r21_ok = False
+                            r21_detail.append(
+                                f"pin target {_nid} not in "
+                                "last row")
+                    # Cycle 20b Q5: mirrorIds must return exactly
+                    # the visible ids (sorted), so filtered-out
+                    # theorems leave the keyboard tab order.
+                    _sorted21 = sorted(_labels20)
+                    _exp_mirrors = {
+                        "all": _sorted21,
+                        "filtered": [x for i, x in
+                                     enumerate(_sorted21)
+                                     if i % 3 != 2],
+                        "none": [],
+                    }
+                    if _got21.get("mirrors") != _exp_mirrors:
+                        r21_ok = False
+                        r21_detail.append(
+                            "mirrorIds visibility sync drift: "
+                            f"{_got21.get('mirrors')!r}")
+            except (OSError, ValueError) as _e21:
+                r21_ok = False
+                r21_detail.append(f"cones check error: {_e21}")
+    if 'id="graph-svg"' in html:
+        r21_ok = False
+        r21_detail.append("old SVG graph still present")
+    for _frag in ("buildMirror", "graph-mirror-btn", "mirrorIds",
+                  "Object.keys(pos)", 'id="graph-canvas"'):
+        if _frag not in html:
+            r21_ok = False
+            r21_detail.append(f"structural fragment {_frag!r} absent")
+    check("R21 graph structural contract + cones vs Python BFS",
+          r21_ok, "; ".join(r21_detail[:6])
+          if r21_detail else "cones + pin rows match BFS")
+
+    # --- R22: View-in-Lean URLs (Cycle 20, MN-BL-06) ---
+    r22_ok, r22_detail = True, []
+    _REV22 = "fc4f59e577feb1a4956671bc04ac18aaaf8cd842"
+    for _f in model["formal_proofs"]:
+        _gh = (f"https://github.com/leanprover-community/mathlib4/"
+               f"blob/{_REV22}/{_f['mathlib_file']}"
+               f"#L{_f['mathlib_line']}")
+        _docs_path = _f["mathlib_file"][:-5].replace("/", ".") \
+            if _f["mathlib_file"].endswith(".lean") else ""
+        _docs = (f"https://leanprover-community.github.io/"
+                 f"mathlib4_docs/{_docs_path}.html"
+                 f"#{_f['mathlib_declaration']}")
+        if _gh not in html:
+            r22_ok = False
+            r22_detail.append(f"{_f['id']}: GitHub permalink absent")
+        if _docs not in html:
+            r22_ok = False
+            r22_detail.append(f"{_f['id']}: docs link absent")
+        if _f["id"] not in html:
+            r22_ok = False
+            r22_detail.append(f"{_f['id']}: formal id absent")
+    _queue_rows22 = html.count('class="queue-row"')
+    if _queue_rows22 != len(model["formal_proofs"]):
+        r22_ok = False
+        r22_detail.append(f"Lean queue rows {_queue_rows22} != "
+                          f"{len(model['formal_proofs'])} formal")
+    check("R22 View-in-Lean links pinned + Lean Centre queue",
+          r22_ok, "; ".join(r22_detail[:6])
+          if r22_detail else f"{_queue_rows22} queue rows, "
+          "all permalinks pinned")
+
+    # --- R23: query engine (Cycle 20) ---
+    r23_ok, r23_detail = True, []
+    if ('"Not in the current MATHNET graph — MATHNET speaks "'
+            not in html
+            or '"only from verified model records."' not in html):
+        r23_ok = False
+        r23_detail.append("refusal string absent")
+    for _frag in ("Shortest path", "Most foundational",
+                  "Weakest evidence", "Highest-value missing",
+                  "Zero-axiom", "citations"):
+        if _frag not in html:
+            r23_ok = False
+            r23_detail.append(f"query catalogue fragment {_frag!r} "
+                              "absent")
+    try:
+        _tq23 = json.loads((_HERE / "target-queue.json")
+                           .read_text(encoding="utf-8"))
+        _tq_entries23 = (_tq23 if isinstance(_tq23, list)
+                         else _tq23.get("entries", []))
+        for _e in _tq_entries23:
+            _ttl = _e["title"]
+            if _ttl not in html \
+                    and _ttl.replace("&", "&amp;") not in html:
+                r23_ok = False
+                r23_detail.append(f"target queue {_ttl!r} not "
+                                  "embedded")
+    except (OSError, ValueError, KeyError) as _e23:
+        r23_ok = False
+        r23_detail.append(f"target queue unreadable: {_e23}")
+    import shutil as _sh23
+    import subprocess as _sp23
+    _node23 = _sh23.which("node")
+    if not _node23:
+        r23_ok = False
+        r23_detail.append("node not on PATH for Node suites")
+    else:
+        for _test in ("cycle20-work/test_query_engine.js",
+                      "cycle20-work/test_widgets.js",
+                      "cycle20-work/ws-d/test_graph_v2.js"):
+            _tp = _HERE.parent / _test
+            if not _tp.exists():
+                r23_ok = False
+                r23_detail.append(f"node suite {_test} missing")
+                continue
+            _r = _sp23.run([_node23, str(_tp)],
+                           capture_output=True, text=True)
+            if _r.returncode != 0:
+                r23_ok = False
+                r23_detail.append(f"node {_test} failed: "
+                                  f"{(_r.stdout + _r.stderr)[-300:]}")
+    check("R23 query engine catalogue + Node suites + queue embed",
+          r23_ok, "; ".join(r23_detail[:6])
+          if r23_detail else "catalogue + 3 Node suites pass")
+
+    # --- R24: light-mode contrast + toggle (Cycle 20) ---
+    r24_ok, r24_detail = True, []
+    def _lum24(hexc):
+        hexc = hexc.lstrip("#")
+        rgb = [int(hexc[i:i + 2], 16) / 255 for i in (0, 2, 4)]
+        rgb = [c / 12.92 if c <= 0.03928
+               else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
+        return 0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2]
+    def _ratio24(a, b):
+        la, lb = _lum24(a), _lum24(b)
+        hi, lo = max(la, lb), min(la, lb)
+        return (hi + 0.05) / (lo + 0.05)
+    _lm24 = re.search(r'\[data-theme="light"\]\{(.*?)\}', html,
+                      re.S)
+    if not _lm24:
+        r24_ok = False
+        r24_detail.append("light theme vars absent")
+    else:
+        _vars24 = dict(re.findall(r"(--[\w-]+):\s*(#[0-9A-Fa-f]{6})",
+                                  _lm24.group(1)))
+        _pairs24 = [("--ink", "--bg"), ("--ink-dim", "--bg"),
+                    ("--ink-faint", "--bg"), ("--cyan", "--bg"),
+                    ("--silver", "--bg"), ("--ink", "--panel2"),
+                    ("--teal", "--bg"), ("--ink", "--panel"),
+                    ("--ink-dim", "--panel")]
+        for _fg, _bg in _pairs24:
+            if _fg not in _vars24 or _bg not in _vars24:
+                r24_ok = False
+                r24_detail.append(f"{_fg}/{_bg} missing")
+            elif _ratio24(_vars24[_fg], _vars24[_bg]) < 4.5:
+                r24_ok = False
+                r24_detail.append(
+                    f"{_fg} on {_bg}: "
+                    f"{_ratio24(_vars24[_fg], _vars24[_bg]):.2f} "
+                    "< 4.5")
+        for _fg, _bgc in (("--amber", "#FEF3C7"),
+                          ("--green", "#DCFCE7"),
+                          ("--red", "#FEE2E2")):
+            if _fg in _vars24 and _ratio24(_vars24[_fg], _bgc) < 4.5:
+                r24_ok = False
+                r24_detail.append(f"{_fg} chip contrast < 4.5")
+        if "#F1F5F9" not in html or "#1E293B" not in html:
+            r24_ok = False
+            r24_detail.append("light code colours absent")
+        elif _ratio24("#1E293B", "#F1F5F9") < 4.5:
+            r24_ok = False
+            r24_detail.append("code block contrast < 4.5")
+    for _frag in ('id="theme-toggle"', "mathnet-theme",
+                  "prefers-color-scheme", 'data-theme'):
+        if _frag not in html:
+            r24_ok = False
+            r24_detail.append(f"theme fragment {_frag!r} absent")
+    check("R24 light-mode WCAG AA contrast + toggle persistence",
+          r24_ok, "; ".join(r24_detail[:6])
+          if r24_detail else "all light pairs >= 4.5")
+
+
 except Exception as exc:  # the suite fails with a named check, never crashes
     check("suite_error", False, f"{type(exc).__name__}: {exc}")
````

### 6.3 model/build_prototype.py diff -u vs Cycle 19 (gate, six-layer scoring embed, Graph v2 block, query embed, light mode, Cycle 20b NODES gate + legend)

````diff
--- a/model/build_prototype.py (Cycle 19)
+++ b/model/build_prototype.py (Cycle 20)
@@ -144,11 +144,271 @@
 # so the generator works from ANY working directory.
 MODEL = str(_HERE / "mathnet-model-v1.json")
 TEMPLATE = str((_HERE / "../../../your_files/mathnet-mathematical-intelligence-network/mathnet-mathematical-intelligence-network.html").resolve())
-OUT = "generated-prototype-v19.html"
+OUT = "generated-prototype-v20.html"
 
 m = json.load(open(MODEL))
 html = open(TEMPLATE).read()
 
+# ---- Cycle 20: six-layer evidence model (Gemini audit Part 2(a)) ----
+if str(_HERE) not in sys.path:
+    sys.path.insert(0, str(_HERE))
+import evidence_layers as _el
+import graph_layout as _graph_layout
+
+_COMP_RUN = json.loads((_HERE / "comp-checks-run.json")
+                       .read_text(encoding="utf-8"))
+_COMP_SCRIPT_SHA = hashlib.sha256(
+    (_HERE / "run_comp_checks.py").read_bytes()).hexdigest()
+assert _COMP_RUN.get("script_sha256") == _COMP_SCRIPT_SHA, (
+    "comp-checks-run.json is stale: its script_sha256 does not "
+    "match model/run_comp_checks.py — re-run the checks")
+_C20_STATS_ALL = _el.collection_stats(m, _COMP_RUN)
+_STATS = _C20_STATS_ALL["per_theorem"]
+_not_est = [tid for tid, s in _STATS.items()
+            if s["gate"] == "NOT_ESTABLISHED"]
+assert not _not_est, (
+    "ESTABLISHED GATE REFUSAL (Cycle 20): theorem(s) "
+    + ", ".join(_not_est)
+    + " fail the L1+L2+L3 gate and must not render as "
+      "Established. Fix the record or withdraw the theorem; "
+      "the build refuses to ship it.")
+_MEAN_DEPTH = _C20_STATS_ALL["mean_depth"]
+_MEAN_STRENGTH = _C20_STATS_ALL["mean_strength"]
+_EST_COUNT = _C20_STATS_ALL["established"]
+_CHALLENGED = sum(1 for s in _STATS.values()
+                  if s["gate"] == "UNDER_CHALLENGE")
+
+_DEPTHS = _el.foundational_depths(m)
+
+_MATHLIB_REV = "fc4f59e577feb1a4956671bc04ac18aaaf8cd842"
+def _github_url(f):
+    return ("https://github.com/leanprover-community/mathlib4/"
+            f"blob/{_MATHLIB_REV}/{f['mathlib_file']}"
+            f"#L{f['mathlib_line']}")
+def _docs_url(f):
+    _p = f["mathlib_file"][:-5].replace("/", ".")
+    return ("https://leanprover-community.github.io/mathlib4_docs/"
+            f"{_p}.html#{f['mathlib_declaration']}")
+
+# Pilot L3 corrections (WS-C verified against fc4f59e; Gemini's
+# sqrt2 multiplicity claim was false — see cycle-20-log).
+_PILOT_L3 = {
+    "sqrt2": ("<code>irrational_sqrt_two</code> "
+              "(Mathlib/NumberTheory/Real/Irrational.lean:139) is "
+              "proved via <code>Nat.prime_two.irrational_sqrt</code> "
+              "→ <code>irrational_sqrt_natCast_iff</code>: a "
+              "natural number's square root is irrational iff the "
+              "number is not a square, and 2 is not a square. "
+              "(Mathlib also has the more general "
+              "<code>irrational_sqrt_of_multiplicity_odd</code> at "
+              ":91 — the valuation route of Level 2 — but that is "
+              "not the proof of <code>irrational_sqrt_two</code> "
+              "itself.)"),
+    "fta": ("The Mathlib statement has no <code>n ≠ 0</code> "
+            "hypothesis — a list of primes has positive product "
+            "(the empty list has product 1), so it is implied. "
+            "Uniqueness is stated as list permutation "
+            "(<code>l ~ Nat.primeFactorsList n</code>), because "
+            "the canonical factorisation is the sorted list "
+            "(<code>primeFactorsList_sorted</code>, Factors.lean:110)."),
+}
+_PILOT_L3_MISC = {
+    "sqrt2": ("<code>Irrational</code> is a proposition about a "
+              "real number (x ∉ range of the rationals, "
+              "Irrational.lean:34), not a separate type of "
+              "number."),
+    "fta": ("Expecting literal list equality "
+            "(<code>l = n.primeFactorsList</code>): an unsorted "
+            "factorisation refutes it — permutation is the "
+            "correct uniqueness statement."),
+}
+
+def _derive_levels(t, main, fml):
+    """Levels 0-4 for the page: 0-2 from the model record
+    (WS-C authored/templated), 3-4 derived from the formal
+    record (never hand-authored)."""
+    out = {}
+    for k in ("0", "1", "2"):
+        lv = (t.get("levels") or {}).get(k)
+        if lv:
+            out[k] = lv
+    if fml is not None:
+        axioms = fml.get("axioms_used") or []
+        ax_text = (", ".join(f"<code>{a}</code>" for a in axioms)
+                   if axioms else
+                   "<strong>none — zero-axiom (constructive)</strong>")
+        l3_steps = [
+            {"title": "The statement in Lean's terms",
+             "body": f"<span class=\"math\">{_esc(t['formal_statement'])}</span>",
+             "why": "The formal statement is what the machine "
+                    "actually checks — compare it with the plain "
+                    "English statement to see the formalisation "
+                    "bridge."},
+            {"title": "The Mathlib declaration",
+             "body": (f"<code>{fml['mathlib_declaration']}</code> "
+                      f"at {fml['mathlib_file']}:{fml['mathlib_line']} "
+                      f"(Mathlib v4.36.0, rev {_MATHLIB_REV[:8]}…). "
+                      "The View-in-Lean links in the Formal tab "
+                      "open the pinned source and the "
+                      "documentation."),
+             "why": "MATHNET does not re-prove Mathlib's theorems; "
+                    "it verifies that this declaration says what "
+                    "the record claims and type-checks."},
+        ]
+        pilot = _PILOT_L3.get(t["legacy_id"])
+        if pilot:
+            l3_steps.append(
+                {"title": "How Mathlib actually proves it",
+                 "body": pilot,
+                 "why": "Checked against the pinned Mathlib "
+                        "source for this cycle — the record "
+                        "describes the real proof route, not a "
+                        "plausible one."})
+        l3_steps.append(
+            {"title": "The axioms it rests on",
+             "body": f"Axioms used: {ax_text}. No <code>sorry</code>, "
+                     "no custom axioms. Type-checked locally "
+                     "against Mathlib v4.36.0 pre-built .olean "
+                     "cache, upstream proofs not recompiled from "
+                     "source.",
+             "why": "The axiom list is the fine print of the "
+                    "verification: standard axioms only, or the "
+                    "record would say so."})
+        out["3"] = {
+            "objectives": [
+                "State the theorem in Lean's exact terms",
+                "Locate the Mathlib declaration and read its "
+                "axiom footprint",
+            ],
+            "steps": l3_steps,
+            "misconceptions": _PILOT_L3_MISC.get(
+                t["legacy_id"],
+                "A Lean proof checks the formal statement, not "
+                "the English one — the bridge between them is "
+                "the formalisation, which is why MATHNET shows "
+                "both side by side."),
+            "provenance": "derived-from-formal-record",
+        }
+        _fml_runs = [v for v in m["verification_runs"]
+                     if v.get("formal_proof_id") == fml["id"]]
+        latest = (_fml_runs[-1] if _fml_runs
+                  else m["verification_runs"][-1])
+        out["4"] = {
+            "objectives": [
+                "Read the Lean code that carries the verification",
+                "Reproduce the check from the repository",
+            ],
+            "steps": [
+                {"title": "The Lean code",
+                 "body": f"<pre class=\"lvl-code\">{_esc(fml['lean_source'])}</pre>",
+                 "why": "This is the exact code the pipeline "
+                        "type-checked — nothing is paraphrased."},
+                {"title": "The axiom check",
+                 "body": (f"<code>#print axioms "
+                          f"{fml['mathlib_declaration']}</code> "
+                          f"reports: {ax_text}."),
+                 "why": "If a hidden assumption crept in, it "
+                        "would show up here."},
+                {"title": "Run it yourself",
+                 "body": ("The example lives in "
+                          "<code>lean-test/leantest/"
+                          "VerifyClassics.lean</code> in the "
+                          "MATHNET repository; "
+                          "<code>lean-test/verify_pipeline.py</code> "
+                          "type-checks it against Mathlib v4.36.0 "
+                          f"and records the run. Latest recorded "
+                          f"run: {latest['id']}, "
+                          f"{latest.get('timestamp', '')}."),
+                 "why": "Verification you cannot re-run is a "
+                        "claim, not a check."},
+            ],
+            "misconceptions": "",
+            "provenance": "derived-from-formal-record",
+        }
+    return out
+
+def _esc(s):
+    return (str(s).replace("&", "&amp;").replace("<", "&lt;")
+            .replace(">", "&gt;"))
+
+# Admission target queue (Cycle 20): loaded once here; the Lean
+# Centre queue table (step 21.8) and the query engine embed
+# (step 21.10) both read _tq_entries.
+_tq_raw = json.loads((_HERE / "target-queue.json")
+                     .read_text(encoding="utf-8"))
+_tq_entries = (_tq_raw if isinstance(_tq_raw, list)
+               else _tq_raw.get("entries", []))
+
+def _tq_decl_text(_e):
+    return (_e.get("declaration") or _e.get("candidate_declaration")
+            or "candidate — declaration not yet verified")
+
+def _tq_unlocks_text(_e):
+    _u = _e.get("unlocks", "")
+    if isinstance(_u, dict):
+        _paths = "; ".join(_u.get("paths", []))
+        _edges = _u.get("edges", "")
+        return " — ".join(x for x in (_paths, _edges) if x)
+    return str(_u)
+
+def _graph_block(layout_js, graph_js):
+    """Cycle 20 graph block: CONCEPTS + LAYOUT + NODES + object
+    EDGES (model direction: dependent -> prerequisite) + POS /
+    SHORT_LABEL compatibility + graph_v2.js + graph_wiring.js.
+    Replaces the whole Cycle 19 SVG graph block (step 21.4)."""
+    _labels = _graph_layout.resolve_labels(m, None)
+    _nodes = {}
+    for _t in m["theorems"]:
+        _lid = _t["legacy_id"]
+        _nodes[_lid] = {"title": _labels[_lid]["title"],
+                        "sub": _labels[_lid]["sub"],
+                        "kind": "theorem", "field": _t["field"],
+                        "depth": _DEPTHS[_t["id"]],
+                        # Cycle 20b Q4: the canvas colours by gate
+                        # (cyan only when ESTABLISHED; amber when
+                        # UNDER_CHALLENGE).
+                        "gate": _STATS[_t["id"]]["gate"],
+                        "mnId": _t["id"]}
+    for _c in m["concepts"]:
+        _nodes[_c["id"]] = {"title": _c["label"],
+                            "sub": _c["sub"], "kind": "concept",
+                            "field": _c["sub"], "depth": 0,
+                            "mnId": _c["id"]}
+    _dep_by_id = {d["id"]: d for d in m["dependencies"]}
+    _src_titles20 = {s["id"]: s["title"] for s in m["sources"]}
+    _edges = []
+    for (_frm, _to, _label, _dep_id) in _graph_layout.model_edges(
+            m, narrow=False):
+        _d = _dep_by_id.get(_dep_id, {})
+        _edges.append({
+            "from": _frm, "to": _to, "label": _label,
+            "relationship": _d.get("relationship", ""),
+            "sourceTitle": _src_titles20.get(
+                _d.get("source", ""), "unknown"),
+            "depId": _dep_id})
+    _layout = json.loads(layout_js)
+    _pos = {_t["legacy_id"]: {
+                "x": _layout["desktop"]["nodes"][_t["legacy_id"]]["x"],
+                "y": _layout["desktop"]["nodes"][_t["legacy_id"]]["y"]}
+            for _t in m["theorems"]}
+    _wiring = (_HERE / "graph_wiring.js").read_text(
+        encoding="utf-8")
+    return ("/* ================= GRAPH ================= */\n"
+            + concepts_js + "\n"
+            + "var LAYOUT = " + layout_js + ";\n"
+            + "var NODES = " + json.dumps(_nodes,
+                                          ensure_ascii=False)
+            + ";\n"
+            + "var EDGES = " + json.dumps(_edges,
+                                          ensure_ascii=False)
+            + ";\n"
+            + "var POS = " + json.dumps(_pos, ensure_ascii=False)
+            + ";\n"
+            + short_js + "\n"
+            + graph_js + "\n"
+            + _wiring + "\n")
+
+
 LEGACY = {}  # MN id -> legacy id (prototype keys)
 for t in m["theorems"]:
     LEGACY[t["id"]] = t["legacy_id"]
@@ -259,7 +519,79 @@
         formal = {"leanSource": _fml["lean_source"],
                   "declaration": _fml["mathlib_declaration"],
                   "file": _fml["mathlib_file"],
-                  "line": _fml["mathlib_line"]}
+                  "line": _fml["mathlib_line"],
+                  "axioms": _fml.get("axioms_used") or [],
+                  "githubUrl": _github_url(_fml),
+                  "docsUrl": _docs_url(_fml)}
+    # Cycle 20: six-layer evidence + journey + computation.
+    _st = _STATS[t["id"]]
+    _layers_js = {}
+    for _k in ("L1", "L2", "L3", "L4", "L5", "L6"):
+        _L = _st["layers"][_k]
+        _entry = {"status": _L["status"], "note": _L["note"]}
+        if _k == "L1":
+            _entry["parties"] = _L["parties"]
+            _entry["peerReviewed"] = _L["peer_reviewed"]
+        if _k == "L6":
+            _entry["reviews"] = _L["independent_human_reviews"]
+            _entry["challenges"] = _L["open_critical_challenges"]
+        _layers_js[_k] = _entry
+    _gate_reason = _st.get("gate_reason", "")
+    _badges = list(t["badges"])
+    _badge_labels = list(t["badgeLabels"])
+    if _st["gate"] == "UNDER_CHALLENGE":
+        _badges = ["challenge"] + _badges
+        _badge_labels = ["Under challenge"] + _badge_labels
+    _comp_res = _COMP_RUN["results"].get(t["id"], {})
+    _comp_js = {
+        "status": _comp_res.get("status", "absent"),
+        "summary": _comp_res.get("summary", ""),
+        "detail": _comp_res.get("detail", ""),
+        "honesty": _comp_res.get("note", ""),
+        "note": _comp_res.get("note", ""),
+        "scriptShaShort": _COMP_SCRIPT_SHA[:12],
+        "runUtc": _COMP_RUN.get("run_utc", ""),
+    }
+    _vrf_hist = []
+    _fml_id = main.get("formalisation")
+    for _v in m["verification_runs"]:
+        if _v.get("formal_proof_id") == _fml_id:
+            _vrf_hist.append({
+                "id": _v["id"],
+                "result": ("PASS" if _v.get("build_result")
+                           == "success" else _v.get("build_result",
+                                                     "")),
+                "when": (_v.get("timestamp") or "")[:10],
+                "duration": (f"{_v['duration_seconds']}s"
+                             if _v.get("duration_seconds") is not None
+                             else "—"),
+            })
+    _src_by_id = {s["id"]: s for s in m["sources"]}
+    _sources_js = []
+    for s in t["status_sources"]:
+        if s not in _src_by_id:
+            continue
+        _url = _src_by_id[s].get("source_url", "")
+        if isinstance(_url, list):
+            _url = _url[0] if _url else ""
+        _sources_js.append({
+            "id": s, "title": _src_by_id[s]["title"],
+            "party": _src_by_id[s]["source_party"],
+            "url": _url,
+            "peerReviewed": bool(_src_by_id[s].get("peer_reviewed")),
+        })
+    _formal_alt = [{
+        "id": _fa["id"], "leanSource": _fa["lean_source"],
+        "declaration": _fa["mathlib_declaration"],
+        "file": _fa["mathlib_file"], "line": _fa["mathlib_line"],
+        "axioms": _fa.get("axioms_used") or [],
+        "githubUrl": _github_url(_fa),
+        "docsUrl": _docs_url(_fa),
+    } for _fa in m["formal_proofs"]
+        if _fa.get("proof_id") == main["id"]
+        and (_fml is None or _fa["id"] != _fml["id"])]
+    _widget = {"geom-sum": "geom", "cantor": "cantor",
+               "primes": "sieve"}.get(t["legacy_id"])
     obj = {
         "id": t["legacy_id"],
         "mnId": t["id"],
@@ -273,8 +605,8 @@
         "source": source,
         "author": author,
         "when": t["date"],
-        "badges": t["badges"],
-        "badgeLabels": t["badgeLabels"],
+        "badges": _badges,
+        "badgeLabels": _badge_labels,
         "checkTag": _check_tag,
         "evidence": evidence,
         "logical": logical,
@@ -286,6 +618,15 @@
         "buildsOn": builds_on,
         "usedBy": used_by,
         "formal": formal,
+        "techniqueBucket": _el.TECHNIQUE_BUCKET[t["legacy_id"]],
+        "foundationalDepth": _DEPTHS[t["id"]],
+        "layers": _layers_js, "strength": _st["strength"],
+        "depth": _st["depth"], "gate": _st["gate"],
+        "gateReason": _gate_reason,
+        "levels": _derive_levels(t, main, _fml),
+        "compCheck": _comp_js, "vrfHistory": _vrf_hist,
+        "sources": _sources_js, "widget": _widget,
+        "formalAlt": _formal_alt,
     }
     return "  " + json.dumps(obj, ensure_ascii=False) + ","
 
@@ -342,7 +683,7 @@
 
 # ---- 2. CONCEPTS ----
 concepts_js = "var CONCEPTS = [\n" + ",\n".join(
-    "  " + json.dumps({"id": c["id"], "label": c["label"], "sub": c["sub"], "x": c["x"], "y": c["y"]}, ensure_ascii=False)
+    "  " + json.dumps({"id": c["id"], "label": c["label"], "sub": c["sub"], "definition": c.get("definition", ""), "note": c.get("note", ""), "x": c["x"], "y": c["y"]}, ensure_ascii=False)
     for c in m["concepts"]) + "\n];"
 patch_block(r"var CONCEPTS = \[", "var EDGES =", concepts_js + "\n", "CONCEPTS")
 
@@ -356,7 +697,7 @@
 # Label positions carried over from the v3 export (tuned by hand there);
 # keyed by (from, to) in emitted direction.
 EDGE_POS = {
-    ('c-contra', 'cantor'): (0.96, 0, 0),
+    ('c-contra', 'cantor'): (0.78, 34, -18),
     ('c-contra', 'pigeonhole'): (0.45, -1, 1),
     ('c-contra', 'primes'): (0.42, 0, 0),
     ('c-contra', 'sqrt2'): (0.55, 0, -5),
@@ -365,13 +706,13 @@
     ('c-div', 'fta'): (0.77, 2, -2),
     ('c-div', 'primes'): (0.23, 1, 6),
     ('c-div', 'sqrt2'): (0.24, 0, -1),
-    ('c-induct', 'binomial'): (0.02, -60, 52),
+    ('c-induct', 'binomial'): (0.0, -62, 88),
     ('c-induct', 'geom-sum'): (0.76, -1, -2),
-    ('c-induct', 'sum'): (0.96, 0, -1),
-    ('c-prime', 'fermat'): (0.02, -8, -12),
+    ('c-induct', 'sum'): (1.0, 0, -25),
+    ('c-prime', 'fermat'): (0.14, -28, -46),
     ('c-prime', 'fta'): (0.48, 1, -1),
     ('c-prime', 'primes'): (0.59, 2, -1),
-    ('c-right', 'angle-sum'): (0.76, -1, 1),
+    ('c-right', 'angle-sum'): (0.76, -27, -2),
     ('c-right', 'pythagoras'): (0.77, 0, -1),
     ('euclid-lemma', 'bezout'): (0.20, 1, -1),
     ('fermat', 'euclid-lemma'): (0.60, 1, 0),
@@ -468,6 +809,27 @@
 # Idempotent: the v5 export already carries the model-generated form.
 patch_once_idempotent('var SHORT_LABEL = { sum:"Sum of the First n Numbers" };', short_js, "SHORT_LABEL")
 
+# ---- 5b. Cycle 20: Level 4 LEVELS entry (before step 6) ----
+_l4copy = json.loads((_HERE / "level4-copy.json")
+                     .read_text(encoding="utf-8"))
+_l4_entry = (" { n:%d, name:%s, lede:%s,\n"
+             "   skills:%s,\n"
+             "   scaffold:%s,\n"
+             "   visit:%s }" % (
+                 _l4copy["n"],
+                 json.dumps(_l4copy["name"], ensure_ascii=False),
+                 json.dumps(_l4copy["lede"], ensure_ascii=False),
+                 json.dumps(_l4copy["skills"],
+                            ensure_ascii=False),
+                 json.dumps(_l4copy["scaffold"],
+                            ensure_ascii=False),
+                 json.dumps(_l4copy.get("visit", []),
+                            ensure_ascii=False)))
+html, _n4 = re.subn(r"(visit:\[[^\]]*\] \})\n\];",
+                    lambda _mo: _mo.group(1) + ",\n" + _l4_entry
+                    + "\n];", html, count=1)
+assert _n4 == 1, "C20-LEVEL4: LEVELS array end not found"
+
 # ---- 6. LEVELS visit lists: derived from model["pathways"] ----
 # The template's LEVELS entries carry pedagogical copy (name/lede/
 # skills/scaffold) that is NOT in the model — only the visit arrays
@@ -2430,12 +2792,14 @@
   .ai-src-line{font-size:.85rem}
   .flash{outline:2px solid var(--cyan);outline-offset:2px}
   @media (max-width:640px){
+    .tabs-inner{flex-wrap:nowrap;overflow-x:auto;-webkit-overflow-scrolling:touch}
+    .tab{flex:0 0 auto}
     .banzai-row{flex-direction:column}
     .speech-bubble::before{left:18px;top:-7px;transform:rotate(135deg)}
     .lab-card,.ai-card{padding:16px}
     .brand{gap:12px}
     .banzai-avatar{width:48px;height:48px}
-    .lab-card,.ai-card{scroll-margin-top:210px}
+    .lab-card,.ai-card{scroll-margin-top:180px}
   }
 """
 patch_once("</style>", _css.replace("__AVATAR_B64__", _avatar_b64) + "</style>",
@@ -2497,13 +2861,594 @@
     "});",
     "C19I-LAB-JS")
 
+# ---- 20. Cycle 19 live-fix: edge labels paint last ----
+# The v19 live inspection found desktop edge labels hidden under
+# node halos/cores: renderGraph appended edge lines + label texts
+# to the transform group BEFORE drawNode appended the node groups,
+# so halos (r=30) and cores (r=19) painted over labels sitting
+# near their target node (Cantor/Binomial showed only "pro", Sum
+# showed "pr … by"). The renderer now builds three sub-groups —
+# gEdges (lines + hit-lines), gNodes (node groups), gLabels
+# (label texts) — appended in that order, so labels always paint
+# on top; their dark halo stroke keeps them readable over lines
+# and halo rings. Edge LINES stay under the nodes exactly as
+# before, and labels gain pointer-events:none so a click on a
+# label still lands on the hit-line beneath it. R13 asserts the
+# emitted append order structurally plus incident-core clearance
+# for every edge label (five labels were nudged clear of their
+# target cores in EDGE_POS above).
+patch_once("  svg.appendChild(g);\n  var fField",
+           "  svg.appendChild(g);\n"
+           "  var gEdges = document.createElementNS(NS,\"g\"); gEdges.setAttribute(\"class\",\"g-edges\"); g.appendChild(gEdges);\n"
+           "  var gNodes = document.createElementNS(NS,\"g\"); gNodes.setAttribute(\"class\",\"g-nodes\"); g.appendChild(gNodes);\n"
+           "  var gLabels = document.createElementNS(NS,\"g\"); gLabels.setAttribute(\"class\",\"g-labels\"); g.appendChild(gLabels);\n"
+           "  var fField",
+           "C19LF-GROUPS")
+patch_once("    g.appendChild(line);",
+           "    gEdges.appendChild(line);",
+           "C19LF-LINE-GROUP")
+patch_once('    t.textContent = (L.edgePos && NARROW_EDGE_LABEL[e[0]+"->"+e[1]]) || e[2]; g.appendChild(t);',
+           '    t.textContent = (L.edgePos && NARROW_EDGE_LABEL[e[0]+"->"+e[1]]) || e[2]; gLabels.appendChild(t);',
+           "C19LF-LABEL-GROUP")
+patch_once("    g.appendChild(hit);",
+           "    gEdges.appendChild(hit);",
+           "C19LF-HIT-GROUP")
+patch_once("    g.appendChild(grp);",
+           "    gNodes.appendChild(grp);",
+           "C19LF-NODE-GROUP")
+patch_once(".edge-label{font-family:var(--mono);font-size:10.5px;fill:#9db8bf;letter-spacing:.04em;paint-order:stroke;stroke:#020304;stroke-width:4px;stroke-linejoin:round}",
+           ".edge-label{font-family:var(--mono);font-size:10.5px;fill:#9db8bf;letter-spacing:.04em;paint-order:stroke;stroke:#020304;stroke-width:4px;stroke-linejoin:round;pointer-events:none}",
+           "C19LF-LABEL-PE")
+
+# ---- 21. Cycle 20: six-layer app (Gemini audit Part 2) ----
+# 21.1 CSS + theme
+_c20_css = (_HERE / "cycle20.css").read_text(encoding="utf-8")
+patch_once("</style>", _c20_css + "\n</style>", "C20-CSS")
+patch_once('<meta name="color-scheme" content="dark" />',
+           '<meta name="color-scheme" content="dark light" />\n'
+           '<script>(function(){try{var t=localStorage.getItem('
+           '"mathnet-theme");if(t!=="light"&&t!=="dark"){'
+           't=(window.matchMedia&&window.matchMedia('
+           '"(prefers-color-scheme: light)").matches)?"light":'
+           '"dark";}document.documentElement.setAttribute('
+           '"data-theme",t);}catch(e){}})();</script>',
+           "C20-THEME-INIT")
+
+# 21.2 Status bar: six-layer derivation.
+_status20 = (
+    f'<div class="status-bar"><div class="status-inner">'
+    f'<span><b>{_EST_COUNT}</b> Established Proven Results</span>'
+    + (f'<span><b>{_CHALLENGED}</b> Under Challenge</span>'
+       if _CHALLENGED else '')
+    + f'<span><b>0</b> Conjectures</span>'
+    f'<span><b>0</b> Open Problems</span>'
+    f'<span>Average Evidence Depth: <b>{_MEAN_DEPTH:.1f} of 6 '
+    f'layers</b></span>'
+    f'<span>Mean Strength: <b>{_MEAN_STRENGTH}/100</b></span>'
+    f'<span>Last formal verification: <b>'
+    f'{_last_vrf_s}</b></span>'
+    f'</div></div>')
+html = re.sub(r'<div class="status-bar".*?</div></div>',
+              lambda _mm: _status20, html, count=1, flags=re.S)
+assert _status20 in html, "C20-STATUS: replacement failed"
+# (_last_vrf_text: the Cycle 19 derivation variable — reuse it.)
+
+# 21.3 Universe toolbar + stage + legend + labels section.
+_fields_order = []
+for _t in m["theorems"]:
+    if _t["field"] not in _fields_order:
+        _fields_order.append(_t["field"])
+_field_opts = "".join(
+    f'<option value="{_f}">{_f.replace("&", "&amp;")}</option>'
+    for _f in _fields_order)
+_buckets_present = []
+for _t in m["theorems"]:
+    _b = _el.TECHNIQUE_BUCKET[_t["legacy_id"]]
+    if _b not in _buckets_present:
+        _buckets_present.append(_b)
+_bucket_opts = "".join(f'<option value="{_b}">{_b}</option>'
+                       for _b in _buckets_present)
+_toolbar20 = (
+    '<div class="graph-toolbar">\n'
+    '          <span class="graph-search">'
+    '<input type="search" id="graph-search" '
+    'placeholder="Search theorems, people, ideas…" '
+    'aria-label="Search the graph" /></span>\n'
+    f'          <select id="filter-field" aria-label="Filter by '
+    f'area of maths">\n            <option value="all">All '
+    f'areas</option>\n            {_field_opts}\n          </select>\n'
+    f'          <select id="filter-technique" aria-label="Filter '
+    f'by proof technique">\n            <option value="all">Any '
+    f'technique</option>\n            {_bucket_opts}\n          '
+    f'</select>\n'
+    '          <select id="filter-strength" aria-label="Filter '
+    'by evidence strength">\n'
+    '            <option value="all">Any evidence strength</option>\n'
+    '            <option value="ge60">Strength ≥ 60</option>\n'
+    '            <option value="ge75">Strength ≥ 75</option>\n'
+    '            <option value="ge90">Strength ≥ 90</option>\n'
+    '            <option value="hasl5">Has computational checks '
+    '(L5)</option>\n'
+    '            <option value="hasl4">Has independent '
+    're-verification (L4)</option>\n'
+    '          </select>\n'
+    '          <select id="filter-formal" aria-label="Filter by '
+    'formalisation status">\n'
+    '            <option value="all">Any formalisation '
+    'status</option>\n'
+    '            <option value="lean">Lean verified</option>\n'
+    '            <option value="zeroaxiom">Zero-axiom '
+    'constructive</option>\n'
+    '            <option value="queued">Formalisation '
+    'queued</option>\n'
+    '          </select>\n'
+    '          <select id="filter-depth" aria-label="Filter by '
+    'foundational depth">\n'
+    '            <option value="all">Any foundational '
+    'depth</option>\n'
+    '            <option value="d1">Depth 1</option>\n'
+    '            <option value="d2">Depth 2</option>\n'
+    '            <option value="d3p">Depth 3+</option>\n'
+    '          </select>\n'
+    '          <button id="zoom-in" aria-label="Zoom in">'
+    '+ Zoom</button>\n'
+    '          <button id="zoom-out" aria-label="Zoom out">'
+    '− Zoom</button>\n'
+    '          <button id="zoom-reset">Reset view</button>\n'
+    '          <button id="pin-tree" disabled>Pin proof '
+    'tree</button>\n'
+    '          <span class="graph-count" id="graph-count" '
+    'aria-live="polite"></span>\n'
+    '        </div>\n        ')
+patch_block(r'<div class="graph-toolbar">',
+            '<div id="chain-banner"',
+            _toolbar20, "C20-TOOLBAR")
+patch_once('<svg id="graph-svg" viewBox="0 0 900 520" role="img" '
+           'aria-label="Knowledge graph of proven theorems and '
+           'the concepts they depend on"></svg>',
+           '<canvas id="graph-canvas" role="img" '
+           'aria-label="Knowledge graph of proven theorems and '
+           'the concepts they depend on"></canvas>\n'
+           '          <div id="graph-mirror" class="sr-only" '
+           'role="list" aria-label="Graph nodes (keyboard '
+           'accessible list)"></div>',
+           "C20-STAGE")
+patch_once('<div id="node-preview" class="hidden">',
+           '<div id="graph-preview" class="hidden">',
+           "C20-PREVIEW-ID")
+patch_once('        <div class="graph-legend">\n'
+           '          <span><i style="background:var(--cyan)"></i>'
+           'Established proven result</span>\n'
+           '          <span><i style="background:var(--silver)">'
+           '</i>Supporting idea / definition</span>\n'
+           '          <span>Line label = the real relationship'
+           '</span>\n        </div>',
+           '        <div class="pin-path" id="pin-path"></div>\n'
+           '        <div class="graph-legend">\n'
+           '          <span><i style="background:var(--cyan)"></i>'
+           'Established proven result</span>\n'
+           '          <span><i style="background:var(--amber)"></i>'
+           'Under challenge (not counted as Established)</span>\n'
+           '          <span><i style="background:var(--silver)">'
+           '</i>Supporting idea / definition</span>\n'
+           '          <span class="legend-cone-prereq">Bright '
+           'cone = prerequisites (what it rests on)</span>\n'
+           '          <span class="legend-cone-dep">Pale cone = '
+           'dependents (what rests on it)</span>\n'
+           '          <span>Edge labels appear on hover, when a '
+           'chain is highlighted, or when zoomed in</span>\n'
+           '        </div>',
+           "C20-LEGEND")
+patch_block(r'<aside class="side-panel" id="node-panel"',
+            '</aside>',
+            '<aside class="side-panel" id="node-panel" '
+            'aria-live="polite">\n'
+            '        <div id="inspector"></div>\n'
+            '        <div id="edge-info" class="hidden">'
+            '<div class="ei-title" id="ei-title"></div>'
+            '<div class="ei-rel" id="ei-rel"></div>'
+            '<div class="ei-src" id="ei-src"></div></div>\n'
+            '      ',
+            "C20-PANEL")
+# "How to read the checking labels" — six-layer copy, numbers
+# derived from _STATS (R19 recomputes).
+_l4_empty = sum(1 for s in _STATS.values()
+                if s["layers"]["L4"]["status"] != "present")
+_strengths = sorted({s["strength"] for s in _STATS.values()})
+_labels20 = (
+    '<h3 class="block">How to read the checking labels</h3>\n'
+    '    <div class="grid-2">\n'
+    '      <div class="prose">\n'
+    '        <p><strong>Proved is not one single thing.</strong> '
+    'Every result here carries <strong>six separate evidence '
+    'layers</strong>, never merged into one green tick: '
+    '<strong>L1</strong> a classical proof in the literature '
+    '(at least two independent sources), <strong>L2</strong> a '
+    'structured modern proof you can read step by step, '
+    '<strong>L3</strong> machine verification in Lean, '
+    '<strong>L4</strong> independent re-verification by someone '
+    'else, <strong>L5</strong> computational checks on concrete '
+    'instances, and <strong>L6</strong> an open challenge log '
+    'where anyone can dispute the proof. A theorem only glows '
+    'as Established when L1, L2 and L3 are all present and no '
+    'critical challenge is open.</p>\n'
+    '      </div>\n'
+    '      <div class="prose">\n'
+    f'        <p><strong>The gaps are shown, not hidden.</strong> '
+    f'Right now every theorem scores '
+    f'{" or ".join(str(s) for s in _strengths)} out of 100, and '
+    f'L4 is empty for {_l4_empty} of {len(_STATS)} theorems: '
+    f'nobody independent has re-verified this collection yet. '
+    f'That is exactly why the subtitle does not yet say “human '
+    f'checked” — and why every proof page carries an '
+    f'“Offer independent verification” button. AI help is '
+    f'scored separately too: discovering, formalising and '
+    f'verifying are three different achievements, and MATHNET '
+    f'never presents one as another.</p>\n'
+    '      </div>\n'
+    '    </div>\n'
+    '    <div class="ask-box" id="ask-box">\n'
+    '      <h3 class="block" style="margin-top:0">Ask MATHNET</h3>\n'
+    '      <p class="prose">Answers are computed from the '
+    'recorded graph only — no generation, no guessing. Every '
+    'answer names the records it came from.</p>\n'
+    '      <div class="ask-row">\n'
+    '        <input type="text" id="ask-input" '
+    'placeholder="e.g. What does the Fundamental Theorem of '
+    'Arithmetic depend on?" aria-label="Ask MATHNET a question '
+    'about the recorded graph" />\n'
+    '        <button class="btn" id="ask-btn">Ask</button>\n'
+    '      </div>\n'
+    '      <div class="ask-examples">\n'
+    '        <button data-ask-example="Explain Cantor\'s '
+    'Theorem at level 1">Explain Cantor\'s Theorem at level 1'
+    '</button>\n'
+    '        <button data-ask-example="Shortest path from '
+    'Pythagoras to the Fundamental Theorem of Arithmetic">'
+    'Shortest path: Pythagoras → FTA</button>\n'
+    '        <button data-ask-example="Which theorems are '
+    'most foundational?">Most foundational?</button>\n'
+    '        <button data-ask-example="Which theorems have '
+    'the weakest evidence?">Weakest evidence?</button>\n'
+    '        <button data-ask-example="Which theorems are '
+    'zero-axiom?">Zero-axiom proofs?</button>\n'
+    '        <button data-ask-example="What are the '
+    'highest-value missing theorems?">Highest-value missing '
+    'theorems?</button>\n'
+    '      </div>\n'
+    '      <div class="ask-answer" id="ask-answer" '
+    'aria-live="polite"></div>\n'
+    '    </div>\n  ')
+patch_block(r'<h3 class="block">How to read the checking labels</h3>',
+            '</section>',
+            _labels20, "C20-LABELS")
+
+# 21.4 Graph JS replacement.
+_layout = _graph_layout.compute_layout(m)
+_layout_js = json.dumps(_layout, ensure_ascii=False)
+_graph_js = (_HERE / "graph_v2.js").read_text(encoding="utf-8")
+patch_block(r"/\* =+ GRAPH =+ \*/",
+            "/* ================= EXPLORE CARDS ================= */",
+            _graph_block(_layout_js, _graph_js) + "\n\n",
+            "C20-GRAPH")
+
+# 21.5 Detail replacement + widgets.
+_widgets_js = (_HERE / "widgets.js").read_text(encoding="utf-8")
+_detail_js = (_HERE / "detail_v20.js").read_text(encoding="utf-8")
+patch_block(r"function openDetail\(id, origin\)\{",
+            "/* ================= JOURNEY ================= */",
+            _widgets_js + "\n" + _detail_js + "\n\n",
+            "C20-DETAIL")
+
+# 21.6 Explore card strength line.
+patch_once("'<p class=\"meta\">'+p.mnId+' · '+p.source+'<br>Author: '+p.author+' · '+p.when+'</p>'+",
+           "'<p class=\"meta\">'+p.mnId+' · '+p.source+'<br>Author: '+p.author+' · '+p.when+'<br>Evidence Strength '+p.strength+'/100 · Layer Depth '+p.depth+' of 6</p>'+",
+           "C20-EXPLORE-STRENGTH")
+
+# 21.7 Journey: Level 4 entry + guided paths.
+# (The n=4 LEVELS entry was inserted at step 5b,
+# before the step-6 visit derivation.)
+patch_once("Proof Journey — Levels 1 to 3",
+           "Proof Journey — Levels 1 to 4", "C20-JOURNEY-H")
+def _path_step_html(_s, _i):
+    _node = _s.get("node", "")
+    _thm = next((t for t in m["theorems"]
+                 if t["id"] == _node or t["legacy_id"] == _node),
+                None)
+    _cpt = next((c for c in m["concepts"] if c["id"] == _node),
+                None)
+    if _thm is not None:
+        _head = (f'<button class="tl-link" data-path-goto="'
+                 f'{_thm["legacy_id"]}">'
+                 f'{_esc(_thm["title"].split(" — ")[0])}</button>')
+    elif _cpt is not None:
+        _head = (f'<strong>{_esc(_cpt["label"])}</strong> '
+                 f'<span class="src-party">({_esc(_cpt["sub"])})'
+                 f'</span>')
+    else:
+        _head = f'<strong>{_esc(_node)}</strong>'
+    _prf = _s.get("proof", "")
+    _prf_txt = (f' <span class="src-party">via {_prf}</span>'
+                if _prf else "")
+    return (f'<li><span class="path-num">{_i + 1}</span>'
+            f'<div class="path-step-body">{_head}{_prf_txt}'
+            f'<p>{_esc(_s.get("note", ""))}</p></div></li>')
+_gp_html = ['<h3 class="block">Guided paths</h3>']
+for _g in m.get("guided_paths", []):
+    _gp_html.append(
+        f'<div class="guided-path" id="path-{_g["id"]}">'
+        f'<p class="field">{_g["id"]} · guided path</p>'
+        f'<h3>{_esc(_g["title"])}</h3>'
+        f'<p class="prose">{_esc(_g["lede"])}</p>'
+        '<ol class="path-steps">'
+        + "".join(_path_step_html(_s, _i)
+                  for _i, _s in enumerate(_g["steps"]))
+        + '</ol>')
+    for _b in _g.get("branches", []):
+        _gp_html.append(
+            f'<div class="path-branch">'
+            f'<h4 class="sub-block">{_esc(_b["title"])}</h4>'
+            f'<p class="prose">{_esc(_b["note"])}</p>'
+            '<ol class="path-steps">'
+            + "".join(_path_step_html(_s, _i)
+                      for _i, _s in enumerate(_b["steps"]))
+            + '</ol></div>')
+    _gp_html.append(
+        f'<p class="prose">{_esc(_g["closing"])}</p></div>')
+patch_once('<div id="levels"></div>',
+           '<div id="levels"></div>\n    ' + "\n    ".join(_gp_html),
+           "C20-GUIDED-PATHS")
+
+# 21.8 Lean Centre queue (appended to view-lean).
+_queue_rows = []
+for _t in m["theorems"]:
+    _main_t = next(p for p in m["proofs"]
+                   if p["theorem_id"] == _t["id"]
+                   and p["route_class"] == "main")
+    _fs = [_f for _f in m["formal_proofs"]
+           if _f.get("proof_id") == _main_t["id"]]
+    if not _fs:
+        _f0 = next((f for f in m["formal_proofs"]
+                    if f["id"] == _main_t.get("formalisation")),
+                   None)
+        _fs = [_f0] if _f0 is not None else []
+    if not _fs:
+        _queue_rows.append(
+            f'<tr class="queue-row"><td>{_esc(_t["title"].split(" — ")[0])}</td>'
+            f'<td colspan="4">Formalisation queued</td></tr>')
+        continue
+    for _f in _fs:
+        _ax = _f.get("axioms_used") or []
+        _ax_txt = (", ".join(_ax) if _ax else "none (zero-axiom)")
+        _state = ("Zero-axiom constructive" if not _ax
+                  else "Lean verified")
+        _runs = [v for v in m["verification_runs"]
+                 if v.get("formal_proof_id") == _f["id"]]
+        _latest = _runs[-1] if _runs else None
+        _run_txt = (f'{_latest["id"]} · '
+                    f'{(_latest.get("timestamp") or "")[:10]}'
+                    if _latest else "no run on record")
+        _queue_rows.append(
+            f'<tr class="queue-row"><td><button class="tl-link" '
+            f'data-queue-goto="{_t["legacy_id"]}">'
+            f'{_esc(_t["title"].split(" — ")[0])}</button></td>'
+            f'<td><code>{_esc(_f["mathlib_declaration"])}</code><br>'
+            f'<span class="src-party">{_esc(_f["id"])} · '
+            f'{_esc(_f["mathlib_file"])}:{_f["mathlib_line"]}'
+            f'</span></td>'
+            f'<td>{_esc(_ax_txt)}</td><td>{_esc(_run_txt)}</td>'
+            f'<td>{_state}<br><a href="{_github_url(_f)}" '
+            f'target="_blank" rel="noopener">View in Lean</a> · '
+            f'<a href="{_docs_url(_f)}" target="_blank" '
+            f'rel="noopener">Docs</a></td></tr>')
+_tq_rows = "".join(
+    f'<tr><td>{_e["rank"]}</td><td>{_esc(_e["title"])}</td>'
+    f'<td>{_esc(_tq_decl_text(_e))}</td>'
+    f'<td>{_esc(_tq_unlocks_text(_e))}</td></tr>'
+    for _e in _tq_entries)
+_queue_html = (
+    '<h3 class="block">Formalisation queue — every theorem, '
+    'its declaration, its latest run</h3>'
+    '<div class="prose" style="max-width:760px"><p>One row per '
+    'theorem in the collection. “View in Lean” opens the exact '
+    'Mathlib declaration at the pinned revision MATHNET '
+    'verified against (fc4f59e…); “Docs” opens its '
+    'documentation page.</p></div>'
+    '<table class="queue-table"><thead><tr><th>Theorem</th>'
+    '<th>Mathlib declaration</th><th>Axioms</th>'
+    '<th>Latest run</th><th>State</th></tr></thead><tbody>'
+    + "".join(_queue_rows) + '</tbody></table>'
+    '<h3 class="block">Admission queue — highest-value missing '
+    'theorems</h3>'
+    '<div class="prose" style="max-width:760px"><p>The ranked '
+    'queue of theorems MATHNET does not yet host, ordered by '
+    'what each would unlock. Nothing here is claimed as '
+    'proven by MATHNET until it passes the full admission '
+    'checklist.</p></div>'
+    '<table class="queue-table"><thead><tr><th>#</th>'
+    '<th>Theorem</th><th>Candidate declaration</th>'
+    '<th>Unlocks</th></tr></thead><tbody>'
+    + _tq_rows + '</tbody></table>')
+patch_once('<h3 class="block">What a Lean tick does — and '
+           'doesn\'t — mean</h3>',
+           _queue_html + '\n    <h3 class="block">What a Lean '
+           'tick does — and doesn\'t — mean</h3>',
+           "C20-LEAN-QUEUE")
+
+# 21.9 Contribute view + nav tab + hash regex.
+patch_once("#view=(universe|explore|journey|lean|lab|ai)",
+           "#view=(universe|explore|journey|lean|lab|ai|contribute)",
+           "C20-HASH-CONTRIBUTE")
+# Nav tab (anchor: the AI tab button added in Cycle 19):
+patch_once('<button class="tab" role="tab" aria-selected="false" '
+           'data-view="ai">AI/SI Breakthroughs</button>',
+           '<button class="tab" role="tab" aria-selected="false" '
+           'data-view="ai">AI/SI Breakthroughs</button>\n'
+           '    <button class="tab" role="tab" '
+           'aria-selected="false" data-view="contribute">'
+           'Contribute</button>',
+           "C20-NAV-CONTRIBUTE")
+patch_once("Proof Journey · Levels 1–3",
+           "Proof Journey · Levels 1–4", "C20-NAV-JOURNEY")
+# Section HTML (built from WS-C contribution-copy.md content;
+# standards paragraph verbatim; 4 templates with data-copy;
+# pipeline states; honest channel note). Anchored before the
+# DETAIL view section.
+def _contrib_card(_cid, _title, _desc, _template):
+    return (f'<div class="contrib-card" id="contrib-{_cid}">'
+            f'<h3>{_title}</h3><p>{_desc}</p>'
+            f'<pre id="tmpl-{_cid}">{_esc(_template)}</pre>'
+            f'<button class="copy-btn" data-copy="tmpl-{_cid}">'
+            f'Copy template</button></div>')
+_contribute_html = (
+    '<!-- ============ CONTRIBUTE ============ -->\n'
+    '  <section class="view" id="view-contribute" '
+    'aria-label="Contribute to MATHNET">\n'
+    '    <h2 class="section">Contribute</h2>\n'
+    '    <p class="section-sub">MATHNET Contribution '
+    'Standards — High Bar, Public Trail.</p>\n'
+    '    <div class="prose" style="max-width:760px"><p>Anyone '
+    'may propose a theorem, submit an alternative proof, '
+    'challenge an existing proof, or offer independent '
+    're-verification. Every submission is evaluated against '
+    'the same non-negotiable bar: (1) ≥2 independent, '
+    'live-verifiable literature sources; (2) honest historical '
+    'attribution (or “unknown” plainly); (3) a machine-checked '
+    'formal proof in Lean 4 / Mathlib (or Isabelle/Coq) with '
+    'zero sorryAx and standard axioms only; and (4) complete '
+    'disclosure of any AI involvement. Conjectures, open '
+    'problems, and unrefereed personal preprints do not enter '
+    'the Established collection.</p></div>\n'
+    '    <h3 class="block">Four ways to contribute</h3>\n'
+    '    <div class="contrib-grid">\n'
+    + _contrib_card(
+        "propose", "Propose a theorem",
+        "A new established result for the collection, with its "
+        "sources and formalisation identified.",
+        "MATHNET — Propose Theorem\n"
+        "Statement:\n"
+        "Independent source 1 (URL):\n"
+        "Independent source 2 (URL):\n"
+        "Mathlib declaration + commit:\n"
+        "Proposed dependencies (MN-THM / concept ids):\n"
+        "Historical attribution (or \"unknown\"):\n"
+        "AI involvement disclosure:\n")
+    + _contrib_card(
+        "alt", "Submit an alternative proof",
+        "A genuinely distinct route to a theorem already in "
+        "the collection. Alternatives keep their own ancestry "
+        "and evidence.",
+        "MATHNET — Submit Alternative Proof\n"
+        "Target theorem (MN-THM id):\n"
+        "What makes this route distinct:\n"
+        "Literature source (URL):\n"
+        "Step-by-step outline:\n"
+        "AI involvement disclosure:\n")
+    + _contrib_card(
+        "challenge", "Challenge a proof",
+        "A specific logical gap or counterexample, pinned to "
+        "an exact step. A filed challenge moves the theorem "
+        "to amber UNDER CHALLENGE until resolved.",
+        "MATHNET — Challenge a Proof\n"
+        "Target (MN-THM / MN-PRF id):\n"
+        "Exact step or line challenged:\n"
+        "The specific logical gap or counterexample:\n"
+        "AI involvement disclosure:\n")
+    + _contrib_card(
+        "verify", "Offer independent verification",
+        "The collection's biggest open gap: L4 is empty for "
+        "every theorem. An independent re-run or a second "
+        "proof assistant fills it.",
+        "MATHNET — Offer Independent Verification\n"
+        "Target formal proof (MN-FML id):\n"
+        "Verifier identity:\n"
+        "Toolchain / second proof assistant used:\n"
+        "Machine log or file (attach):\n"
+        "AI involvement disclosure:\n")
+    + '    </div>\n'
+    '    <h3 class="block">How a submission travels</h3>\n'
+    '    <ul class="pipeline-states">\n'
+    '      <li><b>PROPOSED</b> — Initial submission logged; '
+    'never shown in Established counts or the cyan graph.</li>\n'
+    '      <li><b>UNDER_REVIEW</b> — Sources and statement '
+    'checked against the Two-Source Rule and scope rules.</li>\n'
+    '      <li><b>EVIDENCE_BUILDING</b> — Lean 4 formalisation '
+    '(L3), computational checks (L5), and ancestry wiring in '
+    'progress.</li>\n'
+    '      <li><b>ESTABLISHED</b> — Generator-enforced gate '
+    'passed (L1 + L2 + L3 green, open_critical_challenges == '
+    '0); earns the cyan glow.</li>\n'
+    '      <li class="amber-state"><b>UNDER_CHALLENGE</b> — '
+    'Open critical challenge filed in L6; theorem shifts to '
+    'amber warning state until resolved.</li>\n'
+    '      <li><b>REJECTED</b> — Fails the bar; reason '
+    'recorded permanently (no silent deletion).</li>\n'
+    '    </ul>\n'
+    '    <div class="prose" style="max-width:760px"><p>'
+    '<strong>Submitting today:</strong> copy a template above '
+    'and fill it in. MATHNET’s public submission channel '
+    'opens with its public repository — until then nothing is '
+    'lost by preparing your submission now, and every '
+    'submission is judged against the standards above '
+    'whenever it arrives.</p></div>\n'
+    '  </section>\n\n  ')
+patch_once('<!-- ============ DETAIL ============ -->',
+           _contribute_html + '\n  <!-- ============ DETAIL '
+           '============ -->',
+           "C20-CONTRIBUTE-VIEW")
+# 21.10 Query engine embed + theme toggle wiring.
+_theme_js = (
+    "(function(){var b=document.getElementById('theme-toggle');"
+    "if(!b)return;function label(){b.textContent="
+    "document.documentElement.getAttribute('data-theme')"
+    "==='light'?'Dark mode':'Light mode';}label();"
+    "b.addEventListener('click',function(){var cur="
+    "document.documentElement.getAttribute('data-theme')"
+    "==='light'?'dark':'light';"
+    "document.documentElement.setAttribute('data-theme',cur);"
+    "try{localStorage.setItem('mathnet-theme',cur);}catch(e){}"
+    "label();if(window.MathnetGraph)MathnetGraph.redraw();});})();")
+_query_js = (_HERE / "query_engine.js").read_text(encoding="utf-8")
+_query_ui = (_HERE / "query_ui.js").read_text(encoding="utf-8")
+# _tq_entries was loaded in the Cycle 20 header (PART 1).
+patch_once("labFilter();",
+           "labFilter();\nvar TARGET_QUEUE = "
+           + json.dumps(_tq_entries, ensure_ascii=False)
+           + ";\n" + _query_js + "\n" + _query_ui + "\n"
+           + _theme_js,
+           "C20-QUERY-EMBED")
+# Guided-path + queue button wiring (data-path-goto /
+# data-queue-goto → openDetail with the right origin):
+patch_once("labFilter();\nvar TARGET_QUEUE",
+           "document.querySelectorAll('[data-path-goto]')"
+           ".forEach(function(b){b.addEventListener('click',"
+           "function(){openDetail(b.getAttribute("
+           "'data-path-goto'),'journey');});});\n"
+           "document.querySelectorAll('[data-queue-goto]')"
+           ".forEach(function(b){b.addEventListener('click',"
+           "function(){openDetail(b.getAttribute("
+           "'data-queue-goto'),'lean');});});\n"
+           "labFilter();\nvar TARGET_QUEUE",
+           "C20-PATH-QUEUE-WIRING")
+
+# 21.1b Theme toggle button in the header.
+patch_once('<p class="subtitle">The Mathematical Intelligence '
+           'Network</p></div></div>',
+           '<p class="subtitle">The Mathematical Intelligence '
+           'Network</p></div><button class="theme-toggle" '
+           'id="theme-toggle" aria-label="Toggle light/dark '
+           'theme">Light mode</button></div>',
+           "C20-THEME-BUTTON")
+
 open(_HERE / (OUT + ".tmp"), "w").write(html)
 print(f"WROTE {OUT}.tmp ({len(html.encode('utf-8'))} bytes; {len(html)} chars)")
 print("Checks:")
 print("  MN ids present:", sum(1 for t in m['theorems'] if t['id'] in html), f"/ {len(m['theorems'])}")
-print("  theorem->theorem edge present:", '["sqrt2","pythagoras","depends on"' in html)
+print("  theorem->theorem edge present:", '"from": "sqrt2", "to": "pythagoras"' in html)
 _banned = {p: len(re.findall(p, html, re.I)) for p in
-           (r"\bNQE\b", r"Theorem\s+8\.7\b", r"Jensen\s+stability", r"Theorem\s+8\b")}
+           (r"\bNQE\b", r"Theorem\s+8\.7\b", r"Jensen\s+stability",
+            r"Theorem\s+8\b", r"Nonlinear\s+Quantum\s+Extensions",
+            r"\bThm\.?\s*8\.7\b")}
 print("  quarantine regex counts (must be 0):", _banned)
 print("  back-nav fix present:", "detailOrigin" in html and "Back to Graph" in html)
 print("  detailOrigin occurrences:", html.count("detailOrigin"))
````

### 6.4 model/check_committed_html.py diff -u

````diff
--- a/model/check_committed_html.py (Cycle 19)
+++ b/model/check_committed_html.py (Cycle 20)
@@ -31,7 +31,7 @@
 from pathlib import Path
 
 HERE = Path(__file__).resolve().parent
-HTML = sys.argv[1] if len(sys.argv) > 1 else "generated-prototype-v19.html"
+HTML = sys.argv[1] if len(sys.argv) > 1 else "generated-prototype-v20.html"
 
 # A path given on the command line is taken as given (relative to the
 # caller's working directory, exactly as typed — the workflow passes
````

### 6.5 model/regenerate_chain.py diff -u

````diff
--- a/model/regenerate_chain.py (Cycle 19)
+++ b/model/regenerate_chain.py (Cycle 20)
@@ -89,7 +89,12 @@
 
 CHAIN_COLLECTIONS = ("theorems", "proofs", "formal_proofs",
                      "verification_runs", "sources", "dependencies",
-                     "contributors", "pathways", "concepts", "ai_agents")
+                     "contributors", "pathways", "concepts", "ai_agents",
+                     # Cycle 20: guided paths join the chain as
+                     # the 11th collection (appended last, so the
+                     # Cycle 19 chain verifies unchanged under the
+                     # extended shape — model.get(key, []) = []).
+                     "guided_paths")
 # The Cycle 6 chain covered only these four collections; the
 # pre-regeneration check verifies the existing chain in its own
 # shape before extending it.
@@ -313,7 +318,7 @@
     Returns (ok, detail, shape)."""
     ok, detail = verify_chain(model, CHAIN_COLLECTIONS)
     if ok:
-        return ok, detail, "Cycle 8 (10 collections)"
+        return ok, detail, "Cycle 20 (11 collections)"
     ok, detail = verify_chain(model, CYCLE6_COLLECTIONS)
     return ok, detail, "Cycle 6 (4 collections)"
````

### 6.6 run_all_checks.py diff -u

````diff
--- a/run_all_checks.py (Cycle 19)
+++ b/run_all_checks.py (Cycle 20)
@@ -66,10 +66,10 @@
         anchor_cmd += ["--base-model", base_model,
                        "--base-anchor", base_anchor]
     steps = [
-        ("model suite (T1-T14)", [sys.executable, "model/test_model.py"]),
+        ("model suite (T1-T19)", [sys.executable, "model/test_model.py"]),
         ("pipeline unit suite",
          [sys.executable, "lean-test/test_verify_pipeline.py"]),
-        ("generated-HTML suite (R0-R18)",
+        ("generated-HTML suite (R0-R24)",
          [sys.executable, "model/test_prototype.py"]),
         ("committed HTML freshness",
          [sys.executable, "model/check_committed_html.py"]),
````

### 6.7 model/check_anchor_history.py — unchanged vs Cycle 19 (SHA `78aad29c3688cf792e02b549dd162f63beb31123ba3822ea786504b05c59ba1e` both sides)

### 6.8 model/evidence_layers.py (new — six-layer model, gate, scoring; Cycle 20b allowlist)

````python
#!/usr/bin/env python3
"""MATHNET six-layer evidence derivation (Cycle 20).

Implements Gemini's Cycle 20 audit Part 2(a) exactly:

  L1 Classical / Literature Proof — main proof's
     established_proof_in_literature == "present" AND >= 2 distinct
     source parties among the theorem's status_sources (the T3 rule).
     A peer_reviewed_publication == "present" is shown as an L1
     sub-badge, never a hidden score bonus.
  L2 Structured Modern Proof — main proof has >= 2 steps, documented
     common misconceptions (mistakes non-empty) and a logical
     ancestry (ancestry_logical non-empty).
  L3 Machine Formal Verification — formal_lean_verification ==
     "present" AND the formal proof's latest verification run is a
     PASS (T6a/T6b/T14 bind the records; this module reads them).
  L4 Independent Re-Verification — present ONLY when the theorem
     record carries independent_reverification.status == "present"
     (an external party's attestation or a second-assistant
     formalisation). Day-1: absent for every theorem (MN-BL-11).
     A second textbook exposition is L1, never L4.
  L5 Computational Verification — the pinned run_comp_checks.py run
     (model/comp-checks-run.json) reports "pass" for the theorem.
     "not_applicable" is an allowlisted honest state (Cantor only,
     L5_NOT_APPLICABLE_ALLOWLIST below): a not_applicable claim for
     any other theorem derives absent, never a renormalised score
     (Cycle 20b, Gemini Cycle 20 verdict Q2).
  L6 Community Challenge Log — the theorem's challenge_log record:
     open with 0 unresolved critical challenges earns the layer;
     >= 1 independent human review earns the second half.

Established gate (generator-enforced): L1 + L2 + L3 present AND
L6.open_critical_challenges == 0. A theorem with open critical
challenges is UNDER_CHALLENGE (amber, not counted as Established).
A theorem failing L1/L2/L3 must not be rendered as Established at
all — the generator refuses the build.

Evidence Strength (deterministic 0-100): L1 20, L2 15, L3 25,
L4 20, L5 10, L6 5 (open, 0 challenges) + 5 (>=1 human review).
If L5 is not_applicable the score renormalises:
round_half_up(earned / 90 * 100), so transfinite theorems are
never penalised for a layer that cannot apply.

Layer Depth k/6 counts present layers (L6 counts present when the
log is open; L5 not_applicable does not count — Cantor is 4/6,
shown honestly with its not-applicable note).

This module is imported by build_prototype.py. test_prototype.py
R19 re-derives everything independently (house rule: guards never
import the code they check).
"""

LAYER_WEIGHTS = {"L1": 20, "L2": 15, "L3": 25, "L4": 20, "L5": 10,
                 "L6": 10}  # L6 = 5 + 5, see derive_layers

LAYER_NAMES = {
    "L1": "Classical / literature proof",
    "L2": "Structured modern proof",
    "L3": "Machine formal verification (Lean)",
    "L4": "Independent re-verification",
    "L5": "Computational instance checks",
    "L6": "Community challenge log",
}

# L5 not_applicable allowlist (Cycle 20b, Gemini Cycle 20 verdict
# Q2): renormalising the Evidence Strength score for a missing L5
# is honest ONLY where finite instance testing cannot apply in
# principle. The allowlist is explicit and justified per theorem;
# test_model T16 enforces the same allowlist on the model records
# and test_prototype R12/R19 mirror this derivation. Adding an
# entry requires a recorded justification here AND in the
# theorem's computational_checks note/detail.
L5_NOT_APPLICABLE_ALLOWLIST = {
    "MN-THM-000013": (
        "Transfinite set-theoretic statement: Cantor's theorem "
        "quantifies over arbitrary sets and their power sets, so "
        "no finite instance test can check it; a finite test "
        "would test a different (finite) statement. Coverage is "
        "L1 + L2 + L3 (Lean, zero axioms)."),
}

# Proof-technique filter buckets (Gemini audit Part 2(b)3). The map
# is explicit per theorem (legacy_id -> bucket) so the bucketing is
# a recorded judgement, never a keyword guess. R19 asserts every
# theorem is mapped and every bucket is in TECHNIQUE_BUCKETS.
TECHNIQUE_BUCKETS = (
    "Contradiction", "Induction", "Direct / Constructive",
    "Counting / Combinatorial", "Modular / Algebraic",
    "Geometric", "Diagonalisation",
)
TECHNIQUE_BUCKET = {
    "primes": "Direct / Constructive",      # Euclid's construction
    "sqrt2": "Contradiction",               # parity contradiction
    "sum": "Induction",
    "pythagoras": "Geometric",
    "fta": "Contradiction",                 # minimal counterexample
    "euclid-lemma": "Modular / Algebraic",  # gcd case argument
    "bezout": "Direct / Constructive",      # extended Euclid builds x,y
    "fermat": "Modular / Algebraic",        # residue permutation
    "angle-sum": "Geometric",
    "geom-sum": "Modular / Algebraic",      # telescoping algebra
    "pigeonhole": "Counting / Combinatorial",
    "binomial": "Induction",                # main route (Pascal)
    "cantor": "Diagonalisation",
    "harmonic": "Direct / Constructive",    # Oresme block bound
    "am-gm": "Direct / Constructive",       # square >= 0
    "ivt": "Direct / Constructive",         # completeness gives the point
}


def round_half_up(x):
    """Deterministic rounding matching JS Math.round for x >= 0
    (Python's round() is banker's rounding; the app and the guard
    must agree bit-for-bit)."""
    return int(x + 0.5)


def main_proof(model, theorem_id):
    return next(p for p in model["proofs"]
                if p["theorem_id"] == theorem_id
                and p["route_class"] == "main")


def source_parties(model, theorem):
    srcs = {s["id"]: s for s in model["sources"]}
    return {srcs[s]["source_party"]
            for s in theorem.get("status_sources", []) if s in srcs}


def latest_run_result(model, formal):
    """Latest verification run's build_result for the formal proof
    ("success" on a PASS), or None. Mirrors test_model T6a's
    binding: runs are found via the formal proof's
    verification_logs, latest = last in mint order."""
    runs = {v["id"]: v for v in model["verification_runs"]}
    logs = [runs[r] for r in formal.get("verification_logs", [])
            if r in runs]
    if not logs:
        return None
    return logs[-1].get("build_result")


def derive_layers(model, theorem, comp_run):
    """Six layers for one theorem. comp_run is the parsed
    comp-checks-run.json dict (or None if unavailable — L5 then
    derives absent, never present)."""
    main = main_proof(model, theorem["id"])
    ev = main["evidence"]
    layers = {}

    parties = source_parties(model, theorem)
    l1 = (ev["established_proof_in_literature"]["value"] == "present"
          and len(parties) >= 2)
    layers["L1"] = {
        "status": "present" if l1 else "absent",
        "note": ev["established_proof_in_literature"]["note"],
        "parties": sorted(parties),
        "peer_reviewed": ev["peer_reviewed_publication"]["value"]
        == "present",
        "peer_reviewed_note": ev["peer_reviewed_publication"]["note"],
    }

    steps = len(main.get("proof") or [])
    l2 = (steps >= 2
          and bool((main.get("mistakes") or "").strip())
          and len(main.get("ancestry_logical") or []) >= 1)
    layers["L2"] = {
        "status": "present" if l2 else "absent",
        "note": (f"Structured proof in {steps} steps with documented "
                 f"common misconceptions and a clickable logical "
                 f"ancestry ({len(main.get('ancestry_logical') or [])} "
                 f"entries)."),
        "steps": steps,
    }

    formal = next((f for f in model["formal_proofs"]
                   if f["id"] == main.get("formalisation")), None)
    run_result = latest_run_result(model, formal) if formal else None
    l3 = (ev["formal_lean_verification"]["value"] == "present"
          and formal is not None
          and formal.get("verification_status") == "verified"
          and run_result == "success")
    layers["L3"] = {
        "status": "present" if l3 else "absent",
        "note": ev["formal_lean_verification"]["note"],
        "declaration": formal["mathlib_declaration"] if formal else None,
        "run_result": run_result,
    }

    reverify = theorem.get("independent_reverification") or {}
    l4 = reverify.get("status") == "present"
    layers["L4"] = {
        "status": "present" if l4 else "absent",
        "note": (reverify.get("note") if l4 else
                 "Pending independent re-verification (MN-BL-11): no "
                 "external party has yet re-run the Lean verification "
                 "with a signed attestation, and no second proof "
                 "assistant formalisation is on record. A second "
                 "textbook exposition would be L1, not L4."),
    }

    comp = ((comp_run or {}).get("results") or {}).get(theorem["id"])
    if comp is None:
        layers["L5"] = {
            "status": "absent",
            "note": "No computational check run is on record for "
                    "this theorem.",
        }
    elif comp.get("status") == "not_applicable":
        if (theorem["id"] in L5_NOT_APPLICABLE_ALLOWLIST
                and (comp.get("note") or "").strip()):
            layers["L5"] = {"status": "not_applicable",
                            "note": comp.get("note", "")}
        else:
            # Unallowlisted (or unjustified) not_applicable: the
            # layer is absent and the score is NOT renormalised.
            layers["L5"] = {
                "status": "absent",
                "note": "Computational checks were marked "
                        "not_applicable without an allowlisted "
                        "justification (Cycle 20b Q2 guard); the "
                        "layer counts as absent.",
            }
    elif comp.get("status") == "pass":
        layers["L5"] = {
            "status": "present",
            "note": comp.get("summary", ""),
            "detail": comp.get("detail", ""),
            "honesty": comp.get("note", ""),
        }
    else:
        layers["L5"] = {
            "status": "absent",
            "note": "The latest computational check run did not pass "
                    "for this theorem.",
        }

    log = theorem.get("challenge_log") or {}
    challenges = int(log.get("open_critical_challenges", 0))
    reviews = int(log.get("independent_human_reviews", 0))
    layers["L6"] = {
        "status": "present" if log.get("log_status") == "open"
        else "absent",
        "open_critical_challenges": challenges,
        "independent_human_reviews": reviews,
        "entries": log.get("entries", []),
        "note": (f"Challenge log open: {reviews} independent human "
                 f"review(s), {challenges} open critical "
                 f"challenge(s)."),
    }
    return layers


def evidence_strength(layers):
    earned = 0
    if layers["L1"]["status"] == "present":
        earned += LAYER_WEIGHTS["L1"]
    if layers["L2"]["status"] == "present":
        earned += LAYER_WEIGHTS["L2"]
    if layers["L3"]["status"] == "present":
        earned += LAYER_WEIGHTS["L3"]
    if layers["L4"]["status"] == "present":
        earned += LAYER_WEIGHTS["L4"]
    if layers["L5"]["status"] == "present":
        earned += LAYER_WEIGHTS["L5"]
    if layers["L6"]["status"] == "present":
        if layers["L6"]["open_critical_challenges"] == 0:
            earned += 5
        if layers["L6"]["independent_human_reviews"] >= 1:
            earned += 5
    if layers["L5"]["status"] == "not_applicable":
        return round_half_up(earned / 90 * 100)
    return earned


def layer_depth(layers):
    return sum(1 for k in ("L1", "L2", "L3", "L4", "L5", "L6")
               if layers[k]["status"] == "present")


def established_gate(layers):
    """Returns (state, reason): state is ESTABLISHED,
    UNDER_CHALLENGE or NOT_ESTABLISHED."""
    missing = [k for k in ("L1", "L2", "L3")
               if layers[k]["status"] != "present"]
    if missing:
        return ("NOT_ESTABLISHED",
                "missing required layer(s): " + ", ".join(missing))
    if layers["L6"]["open_critical_challenges"] > 0:
        return ("UNDER_CHALLENGE",
                f"{layers['L6']['open_critical_challenges']} open "
                f"critical challenge(s) in the L6 log")
    return ("ESTABLISHED", "L1+L2+L3 present, 0 open challenges")


def foundational_depths(model):
    """depth(concept)=0; depth(t)=1+max(depth(prereq)) (Gemini
    audit Part 2(b)1). Prerequisites naming concepts count 0."""
    concepts = {c["id"] for c in model["concepts"]}
    theorems = {t["id"]: t for t in model["theorems"]}
    depth = {}

    def dep(tid, stack=()):
        if tid in depth:
            return depth[tid]
        if tid in stack:
            raise ValueError(f"prerequisite cycle at {tid}")
        t = theorems[tid]
        d = 1 + max(
            [0 if p in concepts else dep(p, stack + (tid,))
             for p in t.get("prerequisites", [])],
            default=0)
        depth[tid] = d
        return d

    return {t["id"]: dep(t["id"]) for t in model["theorems"]}


def collection_stats(model, comp_run):
    """Status-bar derivations: established count, mean depth,
    mean strength, last formal verification timestamp."""
    per = {}
    for t in model["theorems"]:
        layers = derive_layers(model, t, comp_run)
        state, reason = established_gate(layers)
        per[t["id"]] = {
            "layers": layers,
            "strength": evidence_strength(layers),
            "depth": layer_depth(layers),
            "gate": state,
            "gate_reason": reason,
        }
    n = len(per)
    established = sum(1 for v in per.values()
                      if v["gate"] == "ESTABLISHED")
    mean_depth = sum(v["depth"] for v in per.values()) / n
    mean_strength = round_half_up(
        sum(v["strength"] for v in per.values()) / n)
    return {"per_theorem": per, "established": established,
            "mean_depth": mean_depth,
            "mean_strength": mean_strength}
````

### 6.9 model/graph_layout.py (new — Graph v2 layout + geometry verification)

````python
#!/usr/bin/env python3
"""MATHNET Graph v2 deterministic layout (Cycle 20, WS-D).

Replaces the Cycle 19 hand-searched SVG positions with a build-time
deterministic layout for the Canvas 2D graph (Gemini audit Part 2(b)):

  * Desktop: field columns (canonical order), each stacking its
    theorems by foundational depth, concepts in a top band. Stage
    width is capped for legibility (title font 16 renders >= 11px
    at the real ~804px stage width while w <= 1150; content packs
    to ~900-960); height grows from content (see "Stage growth
    rule" below).
  * Narrow (<=860px): 560-wide portrait, two columns balanced by
    field, concept band packed exactly as model/narrow_layout.py
    (ascending neighbour degree, first-fit by max(label, sub) width).
  * Edges are quadratic Beziers. The control point sits at the chord
    midpoint plus a perpendicular offset of clamp(0.18*chord, 12, 90),
    bowed AWAY from the nearest non-incident node centre; a
    deterministic candidate search then re-routes the control point
    (offset magnitude/sign and along-chord shift) to minimise
    curve-vs-label crossings. Edge labels anchor on the curve
    (default t=0.5) and are placed by a deterministic candidate
    search over (t, perpendicular offset).

Determinism contract: same (model, labels) in -> byte-identical JSON
out. No randomness, no dict/set iteration order dependence: every
iteration that can affect output is over an explicitly sorted list.
All emitted coordinates are rounded to 2 decimals BEFORE
verification, so verify_geometry() checks exactly what ships (the
coordinator's R21 guard re-implements the same maths from the JSON).

Geometry model (R13 glyph-extent metrics, boxes = baseline
-0.8em..+0.3em rounded outward, 2-unit clearance margin on every
overlap/crossing test):

  Desktop fonts (logical units): title 16 @ 9.0/char,
  sub 12.5 @ 7.7/char, edge label 13 @ 8.4/char (Cycle 19 glyph
  ratios 0.56/0.61/0.64em scaled to these fonts, rounded up).
  Narrow fonts: title 18 @ 10.1/char, sub 16.5 @ 10.1/char,
  edge label 16.5 @ 10.6/char (Cycle 19 narrow sizes; titles render
  18*348/560 = 11.19px at a 390px viewport).
  Text baselines (both layouts): theorem title y+48, theorem sub
  y+63, concept title y+30, concept sub y+44; edge-label baseline =
  label_y. Core radii: theorem 19, concept 11.
  A node's label box is the COMBINED title+sub box: horizontally
  centred on the node, width = max(title width, sub width),
  vertically title-top .. sub-bottom. One combined box per node is
  used for every check (a)-(f) — stricter than Cycle 19's separate
  title/sub boxes, so a pass here implies a pass there.

verify_geometry(layout, labels) checks, per the WS-D brief:
  (a) every node label box inside the stage;
  (b) no two node label boxes overlap (2-unit margin);
  (c) no node label box intersects a foreign node core;
  (d) every edge-label box inside the stage and clear of all node
      label boxes and all node cores;
  (e) edge-label boxes pairwise non-overlapping;
  (f) curve-vs-label crossings: each Bezier sampled at 25 points
      (24 segments); count non-incident (edge, label-box) pairs
      with at least one crossing segment. The raw crossing-segment
      count is also reported (soft). Desktop target 0; narrow is
      reported honestly (two-column portrait cannot route every
      curve around every label zone).
Hard total = a+b+c+d+e+f(pairs). Soft extras (curve segments
crossing edge-label boxes, curve-vs-foreign-core touches) are
reported but not hard: edge labels paint last with a halo and node
cores paint over curves, so those are masked by draw order.

Stage sizing (desktop): width is packed by the phase-stagger rule
(see the D_* constants): adjacent columns interleave vertically
(pitch 184, phase 92) so only same-phase columns need horizontal
clearance for their widest labels. Width floor 900, legibility cap
1150 (16*804/1150 = 11.2px titles at an 804px stage). Height =
concept band + tallest column stack + margins (floor 600).
If verification still finds hard violations after routing/label
search, the stage grows in deterministic steps: stack pitch first
(+16 per step, height is free via stage aspect), then small width
budgets distributed into the pitches, never past the 1150 cap;
the best (fewest hard violations) in-cap result wins.

Edge direction: layout edges keep MODEL direction (from =
dependent, to = prerequisite), keyed by layout node ids (theorem
legacy_id, concept id). Edge label text comes from the relationship
(EDGE_LABEL) with the Cycle 19 MN-DEP-000005 special case
("modern telling uses" desktop, "modern uses" narrow).

Labels contract: `labels` maps layout node id -> {"title", "sub"}.
Theorem MN ids (t["id"]) are also accepted as keys. Missing entries
fall back to the Cycle 19 rule (SHORT_LABEL-style title split,
sub = field; concepts label/sub from the model).

CLI: python3 graph_layout.py MODEL_JSON [LABELS_JSON]
prints {"layout": ..., "report": {"desktop": ..., "narrow": ...}}
as JSON (sort_keys). Without LABELS_JSON, labels are derived from
the model by the fallback rule above.
"""
import json
import math
import sys

FIELD_ORDER = ["Number theory", "Algebra & series", "Geometry",
               "Combinatorics", "Set theory & logic", "Analysis"]

EDGE_LABEL = {"depends_on": "depends on", "uses_definition": "uses",
              "proves_using": "proved by"}
# Cycle 19 special case (see model/narrow_layout.py): the
# primes->contradiction edge carries a longer accurate label.
DEP_LABEL_DESKTOP = {"MN-DEP-000005": "modern telling uses"}
DEP_LABEL_NARROW = {"MN-DEP-000005": "modern uses"}

MARGIN = 2.0

# Per-layout metrics. Box offsets are (top, bottom) relative to the
# node centre y (edge box: relative to the label baseline).
METRICS = {
    "desktop": {
        # Title font 16 so rendered titles stay >= 11px at the
        # real ~804px stage width (16*804/w; the layout keeps
        # w <= ~1000, giving ~13px). Per-char widths are Cycle
        # 19's glyph ratios (title 0.56em, sub 0.61em, edge
        # 0.64em) scaled to these fonts, rounded up. Boxes are
        # baseline -0.8em..+0.3em rounded outward, with the
        # baselines graph_v2.js draws: theorem title +48, sub
        # +63; concept title +30, sub +44.
        "w_title": 9.0, "w_sub": 7.7, "w_edge": 8.4,
        "font_title": 16.0, "font_sub": 12.5, "font_edge": 13.0,
        "thm_box": (35, 67), "cpt_box": (17, 48),
        "edge_box": (-11, 4),
        "core_r": {"theorem": 19, "concept": 11},
    },
    "narrow": {
        "w_title": 10.1, "w_sub": 10.1, "w_edge": 10.6,
        "font_title": 18.0, "font_sub": 16.5, "font_edge": 16.5,
        "thm_box": (33, 68), "cpt_box": (15, 49),
        "edge_box": (-13, 5),
        "core_r": {"theorem": 19, "concept": 11},
    },
}

# Desktop layout constants. The stage width is the binding
# constraint (page layout caps it; height is free via aspect
# ratio), so columns are packed horizontally by a phase-stagger
# argument and the stage grows vertically first:
#   * Each field column stacks its theorems by (depth, model
#     order) at D_STACK_PITCH. Odd columns are offset by D_PHASE.
#     A node's vertical footprint is core-top (-19) to label
#     bottom (+67) = 86 units. With pitch 184 / phase 92 the two
#     interleaved grids (relative offsets +92 and -92) clear each
#     other vertically in every pairing: boxes are y-disjoint and
#     cores clear neighbouring boxes (92-19 > 67+2 and
#     -92+67 < -19-2). Pitch must be >= 2*(86+2) for this; at
#     pitch 132 the -40 offset pairing puts a core inside the
#     neighbour's label band. So adjacent columns need no
#     horizontal clearance at all.
#   * Same-phase columns (two apart) share y bands, so their
#     centres must clear each other's widest labels:
#     pitch_i + pitch_{i+1} >= halfw_i + halfw_{i+2} + 44
#     (44 = worst-case lean pair 40 + margin 4).
# That packs six fields into ~950 units at title font 16
# (~13.5px rendered at an 804px stage).
D_MIN_W, D_MIN_H = 900, 600
D_MAX_W = 1150          # legibility cap: 16*804/1150 = 11.2px
D_PITCH_MIN = 118
D_SAME_PHASE_CLEAR = 44
D_SIDE_MARGIN = 10
D_BAND_Y0 = 54          # first concept row centre y
D_BAND_PITCH = 74
D_BAND_GAP = 14
D_TOP_PAD = 49          # first theorem centre below the band
D_STACK_PITCH = 184
D_PHASE = 92
D_BOTTOM_MARGIN = 30
# x lean inside a column grows with label width, depth, dependent
# count and same-depth stack position: wide labels lean right so
# their left edge stops blocking curves from the neighbouring
# column, and deeper/prerequisite theorems sit right of shallower
# labels so their upward curves exit past the label edge. The
# same-phase pitch constraint budgets the actual lean pair.
D_DEPTH_X_STEP = 8
D_STACK_X_STEP = 6
D_LEAN_MIN, D_LEAN_MAX = -18, 34
D_DEPENDENT_X_STEP = 20

# Narrow layout constants (model/narrow_layout.py rule).
N_W = 560
N_COL_X = [175, 385]
N_ROW_PITCH = 115
N_STAGGER = 58
N_BAND_Y0 = 60
N_BAND_PITCH = 90
N_BAND_GAP = 8
N_BAND_MARGIN = 8
N_THEOREM_CLEARANCE = 100
N_BOTTOM_MARGIN = 30


# ---------------------------------------------------------------- model
def theorem_node_id(t):
    return t["legacy_id"]


def compute_depths(model):
    """Foundational depth: concept 0; theorem = 1 + max depth of its
    theorem prerequisites (no prerequisites -> 1). Memoised DFS;
    a prerequisite cycle (should not exist) yields depth 1 for the
    back-edge so the function always terminates."""
    by_id = {t["id"]: t for t in model["theorems"]}
    memo = {}

    def depth(tid, seen):
        if tid in memo:
            return memo[tid]
        if tid in seen or tid not in by_id:
            return 0
        seen = seen | {tid}
        prereqs = by_id[tid].get("prerequisites") or []
        d = 1 + max([depth(p, seen) for p in prereqs], default=0)
        memo[tid] = d
        return d

    return {t["legacy_id"]: depth(t["id"], frozenset())
            for t in model["theorems"]}


def resolve_labels(model, labels):
    """Normalise the caller's labels dict to layout node ids, with
    the Cycle 19 fallback for anything missing."""
    labels = labels or {}
    out = {}
    for t in model["theorems"]:
        nid = theorem_node_id(t)
        lab = labels.get(nid) or labels.get(t["id"])
        if lab:
            out[nid] = {"title": lab["title"], "sub": lab["sub"]}
        else:
            title = t["title"]
            if ", by " in title:
                title = title.split(", by ")[0]
            else:
                title = title.split(" — ")[0]
            out[nid] = {"title": title, "sub": t["field"]}
    for c in model["concepts"]:
        lab = labels.get(c["id"])
        if lab:
            out[c["id"]] = {"title": lab["title"], "sub": lab["sub"]}
        else:
            out[c["id"]] = {"title": c["label"], "sub": c["sub"]}
    return out


def model_edges(model, narrow=False):
    """[(from_id, to_id, label, dep_id)] in model direction
    (dependent -> prerequisite), layout node ids, sorted by
    (from, to, dep_id) for determinism."""
    legacy = {t["id"]: t["legacy_id"] for t in model["theorems"]}
    out = []
    for d in model["dependencies"]:
        frm = legacy.get(d["from_id"], d["from_id"])
        to = legacy.get(d["to_id"], d["to_id"])
        label = EDGE_LABEL.get(d["relationship"], d["relationship"])
        dep_id = d.get("id", "")
        if narrow:
            label = DEP_LABEL_NARROW.get(dep_id, label)
        else:
            label = DEP_LABEL_DESKTOP.get(dep_id, label)
        out.append((frm, to, label, dep_id))
    out.sort(key=lambda e: (e[0], e[1], e[3]))
    return out


def node_kinds(model):
    kinds = {t["legacy_id"]: "theorem" for t in model["theorems"]}
    kinds.update({c["id"]: "concept" for c in model["concepts"]})
    return kinds


# -------------------------------------------------------------- geometry
def label_width(text, per_char):
    return len(text) * per_char


def combined_box(nid, x, y, kind, labels, m):
    """(x0, y0, x1, y1) combined title+sub box for a node."""
    lab = labels[nid]
    w = max(label_width(lab["title"], m["w_title"]),
            label_width(lab["sub"], m["w_sub"]))
    top, bottom = m["thm_box"] if kind == "theorem" else m["cpt_box"]
    return (x - w / 2, y + top, x + w / 2, y + bottom)


def edge_label_box(lx, ly, label, m):
    w = label_width(label, m["w_edge"])
    top, bottom = m["edge_box"]
    return (lx - w / 2, ly + top, lx + w / 2, ly + bottom)


def inflate(box, m=MARGIN):
    return (box[0] - m, box[1] - m, box[2] + m, box[3] + m)


def boxes_overlap(a, b):
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def box_circle(box, cx, cy, r):
    nx = max(box[0], min(cx, box[2]))
    ny = max(box[1], min(cy, box[3]))
    return (nx - cx) ** 2 + (ny - cy) ** 2 < r ** 2


def seg_hits_box(x1, y1, x2, y2, box):
    """Liang-Barsky segment vs axis-aligned box (inclusive)."""
    bx0, by0, bx1, by1 = box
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


def bezier_point(p0, c, p1, t):
    mt = 1.0 - t
    return (mt * mt * p0[0] + 2 * mt * t * c[0] + t * t * p1[0],
            mt * mt * p0[1] + 2 * mt * t * c[1] + t * t * p1[1])


def bezier_segments(p0, c, p1, samples=25):
    pts = [bezier_point(p0, c, p1, i / (samples - 1))
           for i in range(samples)]
    return [(pts[i], pts[i + 1]) for i in range(samples - 1)]


def curve_crossings(p0, c, p1, boxes, limit=None, seg_limit=None):
    """(pairs, segments): boxes is {node_id: inflated box}; counts
    boxes hit by >=1 segment and total hitting segments. Boxes
    outside the curve's control-polygon bounding box are skipped
    (the curve lies inside it), as are segments whose own bounding
    box misses the label box. With `limit`, returns early once
    pairs exceeds it (routing search only); with `seg_limit`,
    also returns early once pairs == limit and segments exceeds
    seg_limit (the candidate cannot win the routing tie-break).
    The segment-box test is inlined (Liang-Barsky, same maths as
    seg_hits_box) because this is the routing search's hot loop."""
    pts = [bezier_point(p0, c, p1, i / 24) for i in range(25)]
    segs = []
    for i in range(24):
        x1, y1 = pts[i]
        x2, y2 = pts[i + 1]
        segs.append((x1, y1, x2, y2,
                     x1 if x1 < x2 else x2, y1 if y1 < y2 else y2,
                     x2 if x1 < x2 else x1, y2 if y1 < y2 else y1))
    minx = min(p0[0], c[0], p1[0])
    maxx = max(p0[0], c[0], p1[0])
    miny = min(p0[1], c[1], p1[1])
    maxy = max(p0[1], c[1], p1[1])
    pairs = 0
    seg_hits = 0
    for nid in sorted(boxes):
        bx0, by0, bx1, by1 = boxes[nid]
        if bx1 < minx or bx0 > maxx or by1 < miny or by0 > maxy:
            continue
        hits = 0
        for (x1, y1, x2, y2, sx0, sy0, sx1, sy1) in segs:
            if sx1 < bx0 or sx0 > bx1 or sy1 < by0 or sy0 > by1:
                continue
            dx, dy = x2 - x1, y2 - y1
            t0, t1 = 0.0, 1.0
            ok = True
            for p, q in ((-dx, x1 - bx0), (dx, bx1 - x1),
                         (-dy, y1 - by0), (dy, by1 - y1)):
                if p == 0:
                    if q < 0:
                        ok = False
                        break
                else:
                    t = q / p
                    if p < 0:
                        if t > t0:
                            t0 = t
                    else:
                        if t < t1:
                            t1 = t
                    if t0 > t1:
                        ok = False
                        break
            if ok:
                hits += 1
        if hits:
            pairs += 1
            seg_hits += hits
            if limit is not None and pairs > limit:
                return pairs, seg_hits
            if (limit is not None and seg_limit is not None
                    and pairs == limit and seg_hits > seg_limit):
                return pairs, seg_hits
    return pairs, seg_hits


# ------------------------------------------------------------- routing
def base_control(p0, p1, nodes_xy, incident):
    """Chord-midpoint control point bowed away from the nearest
    non-incident node centre. Offset = clamp(0.18*chord, 12, 90).
    Perp = (-dy, dx)/len. The nearest node's signed distance picks
    the side; ties (no node / exactly on the chord) bow to +perp."""
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    chord = math.hypot(dx, dy)
    if chord == 0:
        return (p0[0], p0[1] - 12.0)
    px, py = -dy / chord, dx / chord
    off = max(12.0, min(90.0, 0.18 * chord))
    best = None  # (dist, node_id, signed)
    for nid in sorted(nodes_xy):
        if nid in incident:
            continue
        nx, ny = nodes_xy[nid]
        # signed perpendicular distance of the node from the chord
        signed = (nx - p0[0]) * px + (ny - p0[1]) * py
        dist = abs(signed)
        cand = (dist, nid, signed)
        if best is None or cand < best:
            best = cand
    sign = 1.0
    if best is not None and best[2] > 0:
        sign = -1.0
    mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
    return (mx + sign * off * px, my + sign * off * py)


def route_edge(p0, p1, nodes_xy, incident, inflated_boxes,
               trial=False):
    """Deterministic control-point search: minimise non-incident
    curve-vs-label crossings. Candidates place the control point at
    p0 + s*(p1-p0) + off*perp over a fixed (s, off) grid, so curves
    can leave an endpoint sideways and thread the vertical channels
    between label boxes. Score = (crossing pairs, crossing
    segments, preference), where preference favours controls near
    the base control (midpoint, away-side offset) so clean curves
    keep the simple shape. The base control itself is always in the
    grid (s=0.5, off=base_off)."""
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    chord = math.hypot(dx, dy)
    if chord == 0:
        return (p0[0], p0[1] - 12.0)
    px, py = -dy / chord, dx / chord
    base = base_control(p0, p1, nodes_xy, incident)
    mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
    base_off = (base[0] - mx) * px + (base[1] - my) * py
    foreign = {nid: b for nid, b in inflated_boxes.items()
               if nid not in incident}
    best = None  # (pairs, seg_hits, preference, control)
    best_by_side = {}  # bow side (+1/-1) -> best candidate

    def consider(c, pref):
        nonlocal best
        limit = best[0] if best is not None else None
        # Large graphs only: stop counting segments once the
        # candidate cannot win the (pairs, segments) tie-break.
        seg_limit = (best[1] if best is not None
                     and len(foreign) > 40 else None)
        pairs, seg_hits = curve_crossings(p0, c, p1, foreign,
                                          limit=limit,
                                          seg_limit=seg_limit)
        cand = (pairs, seg_hits, pref, c)
        if best is None or cand[:3] < best[:3]:
            best = cand
        side = 1 if (c[0] - mx) * px + (c[1] - my) * py >= 0 else -1
        cur = best_by_side.get(side)
        if cur is None or cand[:3] < cur[:3]:
            best_by_side[side] = cand

    def grid(ss, offs):
        for s in ss:
            for off in offs:
                c = (p0[0] + s * dx + off * px,
                     p0[1] + s * dy + off * py)
                pref = abs(off - base_off) + abs(s - 0.5) * chord
                consider(c, pref)
                if best[0] == 0 and best[2] == 0:
                    return True
        return best[0] == 0

    # Coarse grid first (base control is its first candidate); most
    # edges are clean there and return immediately.
    if grid([0.5, 0.3, 0.7, 0.15, 0.85],
            [base_off, 0.0, 45.0, -45.0, 90.0, -90.0, 150.0, -150.0,
             230.0, -230.0, 330.0, -330.0, 450.0, -450.0]):
        return best[3]
    # Fine grid around the coarse winner.
    bc = best[3]
    bs = ((bc[0] - p0[0]) * dx + (bc[1] - p0[1]) * dy) / (chord * chord)
    boff = (bc[0] - p0[0]) * px + (bc[1] - p0[1]) * py
    fine_s = [bs + d for d in (-0.12, -0.06, 0.06, 0.12)
              if 0.03 <= bs + d <= 0.97]
    fine_o = [boff + d for d in (-70.0, -35.0, 35.0, 70.0, 130.0, -130.0)]
    if grid(fine_s, fine_o):
        return best[3]
    # Channel candidates: control points in the vertical channels
    # just beside label boxes near the chord (box edge +/- 24) and
    # midway between node columns, at a few heights (endpoints,
    # midpoint, nearest band-gap centres). These thread curves
    # through gaps the (s, off) grids can miss. Candidate count is
    # capped so 100-theorem layouts stay fast.
    gxs = set()
    lo = min(p0[0], p1[0]) - 320
    hi = max(p0[0], p1[0]) + 320
    small = len(foreign) <= 40
    for nid in sorted(foreign):
        b = foreign[nid]
        if not small:
            bcx, bcy = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
            # large graphs: only boxes near the chord line
            dist = abs((bcx - p0[0]) * px + (bcy - p0[1]) * py)
            if dist > 300:
                continue
        for gx in (b[0] - 24, b[2] + 24):
            if lo <= gx <= hi:
                gxs.add(round(gx, 2))
    xs = sorted({round(xy[0], 2) for xy in nodes_xy.values()})
    for i in range(len(xs) - 1):
        gx = (xs[i] + xs[i + 1]) / 2
        if lo <= gx <= hi:
            gxs.add(round(gx, 2))
    gys = {p0[1], my, p1[1]}
    bands = sorted({(round(b[1], 2), round(b[3], 2))
                    for b in foreign.values()})
    gaps = []
    for i in range(len(bands) - 1):
        gy = (bands[i][1] + bands[i + 1][0]) / 2
        if min(p0[1], p1[1]) - 60 <= gy <= max(p0[1], p1[1]) + 60:
            gaps.append(gy)
    gaps.sort(key=lambda gy: (abs(gy - my), gy))
    gys.update(gaps[:12] if small else gaps[:2])
    if small:
        gx_order = sorted(gxs)
    else:
        # Large graphs: nearest channels first, capped count.
        gx_order = sorted(gxs, key=lambda gx: (abs(gx - mx), gx))[:24]
    for gx in gx_order:
        for gy in sorted(gys):
            pref = 400 + abs(gx - mx) + abs(gy - my)
            consider((gx, gy), pref)
            if best[0] == 0:
                return best[3]
    if trial:
        # Descent trial scoring: coarse+fine+channel candidates
        # only. The full search below is a superset, so a trial
        # score never understates the final crossing count.
        return best[3]
    # Final fallback for stubborn edges: the dense (s, off) grid
    # (large graphs cap the offset range; the descent pass opens
    # channels by moving nodes instead of extreme bows).
    dense_offs = [base_off, 0.0, 20.0, -20.0, 45.0, -45.0, 80.0,
                  -80.0, 120.0, -120.0, 170.0, -170.0, 230.0,
                  -230.0, 300.0, -300.0, 380.0, -380.0, 470.0,
                  -470.0, 570.0, -570.0, 700.0, -700.0, 850.0,
                  -850.0, 1000.0, -1000.0]
    if small:
        dense_offs += [1150.0, -1150.0, 1300.0, -1300.0,
                       1450.0, -1450.0]
    grid([0.5, 0.35, 0.65, 0.2, 0.8, 0.1, 0.9, 0.42, 0.58,
          0.05, 0.95, 0.28, 0.72], dense_offs)
    if best[0] == 0:
        return best[3]
    # Local refinement: deterministic hill-climbing around the
    # best control point on EACH bow side (shrinking steps, fixed
    # direction order). Threading windows can be a few units wide
    # (a curve clearing a label-box corner); the grids alone step
    # over them, and the clean route may bow the other way from
    # the grid's favourite.
    seeds = []
    for side in (1, -1):
        cand = best_by_side.get(side)
        if cand is not None and cand[3] not in [s[3] for s in seeds]:
            seeds.append(cand)
    if best not in seeds:
        seeds.append(best)
    hill_steps = ((48.0, 24.0, 12.0, 6.0, 3.0) if small
                  else (48.0, 24.0, 12.0, 6.0))
    hill_rounds = 24 if small else 8
    for seed in seeds:
        cur = seed
        for step in hill_steps:
            improved = True
            rounds = 0
            while improved and rounds < hill_rounds:
                improved = False
                rounds += 1
                bc = cur[3]
                for (ddx, ddy) in ((step, 0), (-step, 0), (0, step),
                                   (0, -step), (step, step),
                                   (step, -step), (-step, step),
                                   (-step, -step)):
                    c = (bc[0] + ddx, bc[1] + ddy)
                    pairs, seg_hits = curve_crossings(
                        p0, c, p1, foreign, limit=cur[0])
                    if (pairs, seg_hits) < (cur[0], cur[1]):
                        cur = (pairs, seg_hits, cur[2], c)
                        improved = True
                        break
                if cur[0] == 0:
                    break
            if cur[0] == 0:
                break
        if cur[:3] < best[:3]:
            best = cur
        if best[0] == 0:
            return best[3]
    return best[3]


def label_candidates(p0, c, p1, dense=True, stage=None):
    """(t, x, y) label-anchor candidates ordered by preference:
    near t=0.5 and small perpendicular offsets first. Perp is the
    curve tangent's perpendicular at t, oriented to the bow side.
    When `stage`=(w, h, label_w, box_top, box_bottom) is given,
    each candidate also yields a stage-clamped variant (anchor
    shifted so the label box sits fully inside the stage) at
    slightly worse preference, so narrow-layout labels near the
    stage edge always have an in-stage option."""
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    chord = math.hypot(dx, dy) or 1.0
    mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
    bow = (c[0] - mx) * (-dy / chord) + (c[1] - my) * (dx / chord)
    bow_sign = 1.0 if bow >= 0 else -1.0
    cands = []
    if dense:
        ts = [0.5 + k * 0.025 for k in range(-14, 15)]
    else:
        ts = [0.5 + k * 0.04 for k in range(-9, 10)]
    offs = [10.0, 18.0, 4.0, 28.0, 40.0, -10.0, -18.0, -28.0,
            55.0, -40.0, 75.0, -55.0]
    for t in ts:
        pt = bezier_point(p0, c, p1, t)
        tx = 2 * (1 - t) * (c[0] - p0[0]) + 2 * t * (p1[0] - c[0])
        ty = 2 * (1 - t) * (c[1] - p0[1]) + 2 * t * (p1[1] - c[1])
        tl = math.hypot(tx, ty) or 1.0
        qx, qy = -ty / tl, tx / tl
        if qx * (-dy / chord) + qy * (dx / chord) < 0:
            qx, qy = -qx, -qy
        for off in offs:
            o = off * bow_sign
            x, y = pt[0] + o * qx, pt[1] + o * qy
            pref = abs(t - 0.5) * 100 + abs(off)
            cands.append((pref, t, x, y))
            if stage is not None:
                sw, sh, lw, btop, bbot = stage
                cx = max(lw / 2 + 1, min(sw - lw / 2 - 1, x))
                cy = max(-btop + 1, min(sh - bbot - 1, y))
                if cx != x or cy != y:
                    cands.append((pref + 0.5, t, cx, cy))
    cands.sort(key=lambda v: (v[0], v[1], v[2], v[3]))
    return [(t, x, y) for (_s, t, x, y) in cands]


def place_edge_labels(edges, nodes_xy, kinds, labels, m, w, h):
    """Place every edge label. Edges are processed hardest-first
    (widest label, then (from, to)); each takes the first candidate
    satisfying (d)+(e) against node boxes/cores and already-placed
    labels. If none satisfies, the candidate with fewest violations
    wins (counted honestly by verify_geometry). Returns
    {(from,to,dep_id): (cx, cy, label_x, label_y)} including the
    routed control points."""
    boxes = {nid: combined_box(nid, xy[0], xy[1], kinds[nid],
                               labels, m)
             for nid, xy in nodes_xy.items()}
    inflated = {nid: inflate(b) for nid, b in boxes.items()}
    cores = [(nid, xy[0], xy[1], m["core_r"][kinds[nid]])
             for nid, xy in sorted(nodes_xy.items())]
    routed = {}
    for (frm, to, label, dep_id) in edges:
        p0, p1 = nodes_xy[frm], nodes_xy[to]
        c = route_edge(p0, p1, nodes_xy, {frm, to}, inflated)
        routed[(frm, to, dep_id)] = c
    order = sorted(edges,
                   key=lambda e: (-label_width(e[2], m["w_edge"]),
                                  e[0], e[1], e[3]))
    # Soft penalty: other edges' curves crossing this label box
    # (masked by the label halo at render time, but avoided when a
    # clean candidate exists). Precompute every routed curve's
    # segments + bounding box once; the soft score is evaluated
    # for at most the first 16 hard-clean candidates per edge.
    curve_segs = {}
    curve_bbox = {}
    for (frm, to, _label, dep_id) in edges:
        key = (frm, to, dep_id)
        curve_segs[key] = bezier_segments(
            nodes_xy[frm], routed[key], nodes_xy[to])
        xs = [nodes_xy[frm][0], routed[key][0], nodes_xy[to][0]]
        ys = [nodes_xy[frm][1], routed[key][1], nodes_xy[to][1]]
        curve_bbox[key] = (min(xs), min(ys), max(xs), max(ys))
    # Y-bucket prefilters (bucket = centre-y // 64; a candidate
    # checks buckets overlapping its y-range +- 40, which covers
    # every box/core that could overlap it: max centre distance
    # for an overlap is < 30 in both metrics). Counts are exact;
    # only the scan order changes.
    box_buckets = {}
    for nid in sorted(boxes):
        b = boxes[nid]
        box_buckets.setdefault(int(((b[1] + b[3]) / 2) // 64),
                               []).append(b)
    core_buckets = {}
    for (cid, cx, cy, r) in cores:
        core_buckets.setdefault(int(cy // 64), []).append((cx, cy, r))
    placed_buckets = {}  # inflated edge-label boxes, as placed

    def _viol(lx, ly, label, cap):
        """Hard violations (d)+(e) for a candidate anchor. Early
        exit once viol exceeds cap (ranking is viol-first, so the
        candidate cannot win)."""
        eb = edge_label_box(lx, ly, label, m)
        ieb = inflate(eb)
        viol = 0
        if eb[0] < 0 or eb[2] > w or eb[1] < 0 or eb[3] > h:
            viol += 1
        lo_b = int((ieb[1] - 40) // 64)
        hi_b = int((ieb[3] + 40) // 64)
        for bk in range(lo_b, hi_b + 1):
            for b in box_buckets.get(bk, ()):
                if cap is not None and viol > cap:
                    return viol
                if boxes_overlap(ieb, b):
                    viol += 1
        for bk in range(lo_b, hi_b + 1):
            for (cx, cy, r) in core_buckets.get(bk, ()):
                if cap is not None and viol > cap:
                    return viol
                if box_circle(ieb, cx, cy, r):
                    viol += 1
        for bk in range(lo_b, hi_b + 1):
            for pb in placed_buckets.get(bk, ()):
                if cap is not None and viol > cap:
                    return viol
                if boxes_overlap(ieb, pb):
                    viol += 1
        return viol

    soft_cap = 16 if len(edges) <= 40 else 4
    out = {}
    for (frm, to, label, dep_id) in order:
        p0, p1 = nodes_xy[frm], nodes_xy[to]
        c = routed[(frm, to, dep_id)]
        best = None  # (violations, soft_crossings, index, x, y)
        soft_evals = 0
        stage_info = (w, h, label_width(label, m["w_edge"]),
                      m["edge_box"][0], m["edge_box"][1])
        for idx, (_t, lx, ly) in enumerate(
                label_candidates(p0, c, p1, dense=len(edges) <= 40,
                                 stage=stage_info)):
            cap = best[0] if best is not None else None
            viol = _viol(lx, ly, label, cap)
            if viol == 0:
                ieb = inflate(edge_label_box(lx, ly, label, m))
                soft = 0
                for key in sorted(curve_segs):
                    if key == (frm, to, dep_id):
                        continue
                    bb = curve_bbox[key]
                    if bb[2] < ieb[0] or bb[0] > ieb[2] \
                            or bb[3] < ieb[1] or bb[1] > ieb[3]:
                        continue
                    if any(seg_hits_box(a[0], a[1], b[0], b[1], ieb)
                           for (a, b) in curve_segs[key]):
                        soft += 1
                        # Later index cannot beat an equal/better
                        # hard-clean best; stop counting.
                        if best is not None and best[0] == 0 \
                                and soft >= best[1]:
                            break
                cand = (0, soft, idx, lx, ly)
                if best is None or cand < best:
                    best = cand
                soft_evals += 1
                if soft == 0 or soft_evals >= soft_cap:
                    break
                continue
            cand = (viol, 0, idx, lx, ly)
            if best is None or cand < best:
                best = cand
        if best[0] > 0:
            # Extended fallback for stubborn labels: denser t,
            # offsets to +-200, stage-clamped variants. Only
            # strictly-fewer violations win; soft is ignored
            # (hard cleanliness first).
            dx, dy = p1[0] - p0[0], p1[1] - p0[1]
            chord = math.hypot(dx, dy) or 1.0
            mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
            bow = ((c[0] - mx) * (-dy / chord)
                   + (c[1] - my) * (dx / chord))
            bow_sign = 1.0 if bow >= 0 else -1.0
            ext = []
            offs = [0.0]
            for k in range(1, 21):
                offs += [10.0 * k, -10.0 * k]
            lw = label_width(label, m["w_edge"])
            for i in range(49):
                t = 0.02 + 0.02 * i
                pt = bezier_point(p0, c, p1, t)
                tx = (2 * (1 - t) * (c[0] - p0[0])
                      + 2 * t * (p1[0] - c[0]))
                ty = (2 * (1 - t) * (c[1] - p0[1])
                      + 2 * t * (p1[1] - c[1]))
                tl = math.hypot(tx, ty) or 1.0
                qx, qy = -ty / tl, tx / tl
                if qx * (-dy / chord) + qy * (dx / chord) < 0:
                    qx, qy = -qx, -qy
                for off in offs:
                    o = off * bow_sign
                    x, y = pt[0] + o * qx, pt[1] + o * qy
                    pref = abs(t - 0.5) * 100 + abs(off)
                    ext.append((pref, t, x, y))
                    cx2 = max(lw / 2 + 1, min(w - lw / 2 - 1, x))
                    cy2 = max(-m["edge_box"][0] + 1,
                              min(h - m["edge_box"][1] - 1, y))
                    if cx2 != x or cy2 != y:
                        ext.append((pref + 0.5, t, cx2, cy2))
            ext.sort(key=lambda v: (v[0], v[1], v[2], v[3]))
            for j, (_p, _t, lx, ly) in enumerate(ext):
                viol = _viol(lx, ly, label, best[0] - 1)
                if viol < best[0]:
                    best = (viol, 0, 10000 + j, lx, ly)
                    if viol == 0:
                        break
        _v, _s, _i, lx, ly = best
        # Cycle 20 coordinator: a label outside the stage is
        # clipped at render — never acceptable. Clamp the
        # winning anchor so its box fits inside the stage
        # (only fires when every candidate violated; the clamp
        # trades a possible overlap for a visible label).
        _eb = edge_label_box(lx, ly, label, m)
        if _eb[0] < 0:
            lx += -_eb[0]
        if _eb[2] > w:
            lx -= _eb[2] - w
        if _eb[1] < 0:
            ly += -_eb[1]
        if _eb[3] > h:
            ly -= _eb[3] - h
        pb = inflate(edge_label_box(lx, ly, label, m))
        placed_buckets.setdefault(int(((pb[1] + pb[3]) / 2) // 64),
                                  []).append(pb)
        out[(frm, to, dep_id)] = (c[0], c[1], lx, ly)
    return out


# ------------------------------------------------------ desktop layout
def _desktop_once(model, labels, depths, kinds, grow_pitch, grow_w):
    """One desktop layout pass. grow_pitch adds to the stack pitch
    (vertical growth, preferred); grow_w is a total width budget
    distributed into the column pitches."""
    m = METRICS["desktop"]
    order = {t["legacy_id"]: i for i, t in enumerate(model["theorems"])}
    fields = [f for f in FIELD_ORDER
              if any(t["field"] == f for t in model["theorems"])]
    extra = sorted({t["field"] for t in model["theorems"]} - set(fields))
    fields = fields + extra
    # Within a depth group: fewer dependents first (prerequisite
    # theorems sit lower, nearer the deeper theorems that use
    # them), then narrower labels first (wide labels sit lower,
    # so curves from below exit past fewer wide boxes), then
    # model order.
    dependents = {t["legacy_id"]: 0 for t in model["theorems"]}
    _legacy = {t["id"]: t["legacy_id"] for t in model["theorems"]}
    for t in model["theorems"]:
        for p in t.get("prerequisites") or []:
            if p in _legacy:
                dependents[_legacy[p]] += 1

    def _width(nid):
        lab = labels[nid]
        return max(label_width(lab["title"], m["w_title"]),
                   label_width(lab["sub"], m["w_sub"]))

    by_field = {f: sorted(
        (t for t in model["theorems"] if t["field"] == f),
        key=lambda t: (depths[t["legacy_id"]],
                       dependents[t["legacy_id"]],
                       _width(t["legacy_id"]),
                       order[t["legacy_id"]]))
        for f in fields}

    def combined_w(nid):
        lab = labels[nid]
        return max(label_width(lab["title"], m["w_title"]),
                   label_width(lab["sub"], m["w_sub"]))

    # --- column centres by the phase-stagger packing rule.
    # x lean per theorem (computed first: the same-phase pitch
    # constraint budgets the actual lean pair). Lean grows with
    # depth, same-depth stack position and dependent count, so
    # prerequisite theorems sit right, nearer the columns their
    # dependents' curves travel through.
    lean = {}
    for f in fields:
        seen_depth = {}
        for t in by_field[f]:
            d = depths[t["legacy_id"]]
            k = seen_depth.get(d, 0)
            seen_depth[d] = k + 1
            off = (round((_width(t["legacy_id"]) - 150) / 3)
                   + (d - 1) * D_DEPTH_X_STEP
                   + dependents[t["legacy_id"]] * D_DEPENDENT_X_STEP
                   + k * D_STACK_X_STEP)
            lean[t["legacy_id"]] = max(D_LEAN_MIN, min(D_LEAN_MAX, off))
    halfw = [max((combined_w(t["legacy_id"]) for t in by_field[f]),
                 default=0) / 2 for f in fields]
    lean_r = [max([lean[t["legacy_id"]] for t in by_field[f]] + [0])
              for f in fields]
    lean_l = [-min([lean[t["legacy_id"]] for t in by_field[f]] + [0])
              for f in fields]
    n = len(fields)
    col_x = {}
    if len(model["theorems"]) > 40 and n > 1:
        # Large graphs: pair adjacent field columns on shared
        # centres. Phase-stagger packing interleaves wide labels
        # so tightly that no straight vertical corridor exists,
        # and a single quadratic Bezier cannot weave through
        # ~17 alternating label gates on a long concept edge.
        # Pairing opens a straight corridor (>= 40 units) between
        # each pair of columns at the same total width.
        pairs = [fields[i:i + 2] for i in range(0, n, 2)]
        ext_l = []
        ext_r = []
        for pf in pairs:
            lefts = []
            rights = []
            for f in pf:
                for t in by_field[f]:
                    hw = combined_w(t["legacy_id"]) / 2
                    lefts.append(hw - lean[t["legacy_id"]])
                    rights.append(hw + lean[t["legacy_id"]])
            ext_l.append(max(lefts) if lefts else 0.0)
            ext_r.append(max(rights) if rights else 0.0)
        centres = [ext_l[0] + 4]
        for k in range(1, len(pairs)):
            centres.append(centres[-1] + ext_r[k - 1] + ext_l[k]
                           + MARGIN + 40)
        w = centres[-1] + ext_r[-1] + 4
        target_w = max(D_MIN_W, w + grow_w)
        if target_w > w:
            if len(pairs) > 1:
                add = (target_w - w) / (len(pairs) - 1)
                centres = [x + i * add
                           for i, x in enumerate(centres)]
            w = target_w
        for k, pf in enumerate(pairs):
            for f in pf:
                col_x[f] = centres[k]
    else:
        pitches = [D_PITCH_MIN] * max(n - 1, 0)
        for i in range(n - 2):
            need = (halfw[i] + halfw[i + 2] + MARGIN
                    + lean_r[i] + lean_l[i + 2])
            if pitches[i] + pitches[i + 1] < need:
                pitches[i + 1] += need - (pitches[i] + pitches[i + 1])
        w = (halfw[0] + 4 + sum(pitches) + halfw[-1] + 4) \
            if n else D_MIN_W
        target_w = max(D_MIN_W, w + grow_w)
        if n > 1 and target_w > w:
            add = (target_w - w) / (n - 1)
            pitches = [p + add for p in pitches]
            w = target_w
        cx = halfw[0] + 4 if n else 0
        for i, f in enumerate(fields):
            col_x[f] = cx
            if i < n - 1:
                cx += pitches[i]

    # --- concept band: order by neighbour centroid x, first-fit rows
    neighbours = {c["id"]: [] for c in model["concepts"]}
    legacy = {t["id"]: t["legacy_id"] for t in model["theorems"]}
    for d in model["dependencies"]:
        if d["to_kind"] == "concept" and d["from_kind"] == "theorem":
            neighbours[d["to_id"]].append(legacy[d["from_id"]])
    field_of = {t["legacy_id"]: t["field"] for t in model["theorems"]}

    # Desired concept x = median neighbour theorem x (robust to
    # outlier neighbours in far columns, unlike the mean).
    thm_x = {}
    for f in fields:
        for t in by_field[f]:
            hw = combined_w(t["legacy_id"]) / 2
            thm_x[t["legacy_id"]] = max(
                hw + MARGIN,
                min(w - hw - MARGIN, col_x[f] + lean[t["legacy_id"]]))

    def centroid(cid):
        ns = neighbours[cid]
        if not ns:
            return w / 2
        xs = sorted(thm_x[n] for n in ns)
        mid = len(xs) // 2
        return xs[mid] if len(xs) % 2 else (xs[mid - 1] + xs[mid]) / 2

    c_order = {c["id"]: i for i, c in enumerate(model["concepts"])}
    deg = {cid: len(ns) for cid, ns in neighbours.items()}
    # Order by neighbour centroid; ties by degree (the most-used
    # concept gets first claim on the shared centroid), then model
    # order. Rows are first-fit by width in that order.
    concepts = sorted(model["concepts"],
                      key=lambda c: (centroid(c["id"]), -deg[c["id"]],
                                     c_order[c["id"]]))
    # Row assignment: first-fit by width AND by desired-x
    # feasibility — a concept whose centroid is already claimed
    # by an earlier concept in the row (provisional displacement
    # > 110) starts a new row instead of drifting across columns
    # (c-prime under c-div's centroid goes to row 2, above the
    # Number theory column it serves).
    rows = []
    row_w = []
    row_last = []  # (provisional x, halfw) of last concept per row
    for c in concepts:
        cw = combined_w(c["id"])
        hw = cw / 2
        want = max(D_SIDE_MARGIN + hw,
                   min(w - D_SIDE_MARGIN - hw, centroid(c["id"])))
        placed = False
        for i in range(len(rows)):
            if row_w[i] + D_BAND_GAP + cw > w - 2 * D_SIDE_MARGIN:
                continue
            lx, lhw = row_last[i]
            prov = max(want, lx + lhw + D_BAND_GAP + hw)
            if prov - want > 110:
                continue
            rows[i].append(c)
            row_w[i] += D_BAND_GAP + cw
            row_last[i] = (prov, hw)
            placed = True
            break
        if not placed:
            rows.append([c])
            row_w.append(cw)
            row_last.append((want, hw))
    # Position each row minimising total displacement from the
    # neighbour centroids subject to gap constraints: L1 isotonic
    # regression (PAVA with block medians) on y_i = x_i - prefix_i,
    # where prefix_i is the minimum centre offset from the row's
    # first concept. A left-to-right sweep would push every later
    # concept right of its column (the Cycle 20 crossing source:
    # c-induct drifted 160 units right of the Algebra column).
    pos = {}
    for i, row in enumerate(rows):
        y = D_BAND_Y0 + i * D_BAND_PITCH
        halfws = [combined_w(c["id"]) / 2 for c in row]
        desired = [max(D_SIDE_MARGIN + hw,
                       min(w - D_SIDE_MARGIN - hw, centroid(c["id"])))
                   for c, hw in zip(row, halfws)]
        prefix = [0.0]
        for j in range(1, len(row)):
            prefix.append(prefix[-1] + halfws[j - 1] + D_BAND_GAP
                          + halfws[j])
        vals = [d - p for d, p in zip(desired, prefix)]
        # PAVA: blocks of (median, count, start index)
        blocks = []
        for j, v in enumerate(vals):
            blocks.append([v, 1, j, [v]])
            while len(blocks) >= 2 and blocks[-2][0] > blocks[-1][0]:
                b = blocks.pop()
                a = blocks.pop()
                merged = sorted(a[3] + b[3])
                med = merged[len(merged) // 2] if len(merged) % 2                     else (merged[len(merged) // 2 - 1]
                          + merged[len(merged) // 2]) / 2
                blocks.append([med, a[1] + b[1], a[2], merged])
        ys = [0.0] * len(row)
        for med, cnt, start, _vals in blocks:
            for j in range(start, start + cnt):
                ys[j] = med
        xs = [ys[j] + prefix[j] for j in range(len(row))]
        # Shift the whole row into the stage bounds (gaps preserved).
        lo = D_SIDE_MARGIN + halfws[0] - xs[0]
        hi = (w - D_SIDE_MARGIN - halfws[-1]) - xs[-1]
        shift = lo if lo > 0 else (hi if hi < 0 else 0.0)
        for c, x in zip(row, xs):
            pos[c["id"]] = (x + shift, y)
    band_bottom = (D_BAND_Y0 + (len(rows) - 1) * D_BAND_PITCH
                   + m["cpt_box"][1]) if rows else D_BAND_Y0

    # --- theorem columns: sequential (depth, model order) stacks,
    # odd columns phase-offset. Depth rows are per-column ordered;
    # columns share horizontal bands via the phase stagger.
    pitch = D_STACK_PITCH + grow_pitch
    y0 = band_bottom + D_TOP_PAD
    max_y = y0
    for i, f in enumerate(fields):
        phase = D_PHASE if i % 2 == 1 else 0
        for j, t in enumerate(by_field[f]):
            hw = combined_w(t["legacy_id"]) / 2
            x = max(hw + MARGIN,
                    min(w - hw - MARGIN,
                        col_x[f] + lean[t["legacy_id"]]))
            y = y0 + phase + j * pitch
            pos[t["legacy_id"]] = (x, y)
            max_y = max(max_y, y)
    h = max(D_MIN_H, max_y + m["thm_box"][1] + D_BOTTOM_MARGIN)

    pos = _resolve_collisions(pos, kinds, labels, m, w, h)
    edges = model_edges(model, narrow=False)
    placed = place_edge_labels(edges, pos, kinds, labels, m, w, h)
    return _emit(pos, kinds, edges, placed, w, h, "desktop")


def _resolve_collisions(pos, kinds, labels, m, w, h):
    """Deterministic nudge-apart: fixed sorted order, y-first moves,
    fixed pass cap. Only moves a node when its combined label box
    (inflated) overlaps another's or hits a foreign core."""
    pos = dict(pos)
    ids = sorted(pos)
    for _pass in range(300):
        moved = False
        boxes = {nid: combined_box(nid, pos[nid][0], pos[nid][1],
                                   kinds[nid], labels, m)
                 for nid in ids}
        for i, a in enumerate(ids):
            for b in ids[i + 1:]:
                ba, bb = boxes[a], boxes[b]
                if boxes_overlap(inflate(ba), bb):
                    # move b down just past a's box (or up if no room)
                    need = (ba[3] + MARGIN) - bb[1]
                    _move(pos, b, 0, need, kinds, m, w, h)
                    boxes[b] = combined_box(b, pos[b][0], pos[b][1],
                                            kinds[b], labels, m)
                    moved = True
        for nid in ids:
            box = inflate(combined_box(nid, pos[nid][0], pos[nid][1],
                                       kinds[nid], labels, m))
            for other in ids:
                if other == nid:
                    continue
                ox, oy = pos[other]
                if box_circle(box, ox, oy, m["core_r"][kinds[other]]):
                    # shift nid's owner down past the core
                    need = (oy + m["core_r"][kinds[other]] + MARGIN) - box[1]
                    _move(pos, nid, 0, max(need, 4.0), kinds, m, w, h)
                    box = inflate(combined_box(
                        nid, pos[nid][0], pos[nid][1], kinds[nid],
                        labels, m))
                    moved = True
        if not moved:
            break
    return pos


def _move(pos, nid, dx, dy, kinds, m, w, h):
    x, y = pos[nid]
    top, bottom = m["thm_box"] if kinds[nid] == "theorem" else m["cpt_box"]
    r = m["core_r"][kinds[nid]]
    y = y + dy
    if y + bottom > h or y - r < 0:
        y = y - 2 * dy  # bounce the other way
    y = max(r + 1, min(h - bottom - 1, y))
    x = max(r + 1, min(w - r - 1, x + dx))
    pos[nid] = (x, y)


# ------------------------------------------------------- narrow layout
def _narrow_once(model, labels, depths, kinds):
    m = METRICS["narrow"]
    order = {t["legacy_id"]: i for i, t in enumerate(model["theorems"])}
    fields = [f for f in FIELD_ORDER
              if any(t["field"] == f for t in model["theorems"])]
    extra = sorted({t["field"] for t in model["theorems"]} - set(fields))
    fields = fields + extra
    # Assign whole fields to the shorter column (canonical field
    # order; ties -> column 0). Generalises narrow_layout.py's fixed
    # FIELD_COLUMN map while keeping its balance rule.
    counts = [0, 0]
    col_of_field = {}
    for f in fields:
        n = sum(1 for t in model["theorems"] if t["field"] == f)
        c = 0 if counts[0] <= counts[1] else 1
        col_of_field[f] = c
        counts[c] += n
    by_col = {0: [], 1: []}
    for t in model["theorems"]:
        by_col[col_of_field[t["field"]]].append(t)
    for c in (0, 1):
        by_col[c].sort(key=lambda t: (depths[t["legacy_id"]],
                                      order[t["legacy_id"]]))

    # Concepts: narrow_layout.py packing verbatim (ascending
    # neighbour degree, first-fit by max(label, sub) width).
    deg = {c["id"]: 0 for c in model["concepts"]}
    for d in model["dependencies"]:
        if d["to_kind"] == "concept":
            deg[d["to_id"]] += 1
    c_order = {c["id"]: i for i, c in enumerate(model["concepts"])}
    concepts = sorted(model["concepts"],
                      key=lambda c: (deg[c["id"]], c_order[c["id"]]))
    half_w = {}
    for c in concepts:
        lab = labels[c["id"]]
        half_w[c["id"]] = max(label_width(lab["title"], m["w_title"]),
                              label_width(lab["sub"], m["w_sub"])) / 2
    rows = []
    row_w = []
    for c in concepts:
        cw = 2 * half_w[c["id"]]
        placed = False
        for i in range(len(rows)):
            if row_w[i] + N_BAND_GAP + cw <= N_W - 2 * N_BAND_MARGIN:
                rows[i].append(c)
                row_w[i] += N_BAND_GAP + cw
                placed = True
                break
        if not placed:
            rows.append([c])
            row_w.append(cw)
    pos = {}
    for i, row in enumerate(rows):
        y = N_BAND_Y0 + i * N_BAND_PITCH
        cursor = N_BAND_MARGIN
        xs = {}
        for c in row:
            xs[c["id"]] = cursor + half_w[c["id"]]
            cursor += 2 * half_w[c["id"]] + N_BAND_GAP
        shift = (N_W - (cursor - N_BAND_GAP) - N_BAND_MARGIN) / 2
        for c in row:
            pos[c["id"]] = (xs[c["id"]] + shift, y)
    band_last_y = N_BAND_Y0 + (len(rows) - 1) * N_BAND_PITCH if rows else 0
    y0 = band_last_y + N_THEOREM_CLEARANCE
    max_y = y0
    for c in (0, 1):
        for i, t in enumerate(by_col[c]):
            y = y0 + i * N_ROW_PITCH + (N_STAGGER if c == 1 else 0)
            pos[t["legacy_id"]] = (N_COL_X[c], y)
            max_y = max(max_y, y)
    h = max_y + m["thm_box"][1] + N_BOTTOM_MARGIN
    edges = model_edges(model, narrow=True)
    placed = place_edge_labels(edges, pos, kinds, labels, m, N_W, h)
    return _emit(pos, kinds, edges, placed, N_W, h, "narrow")


def _emit(pos, kinds, edges, placed, w, h, which):
    m = METRICS[which]
    nodes = {}
    for nid in sorted(pos):
        nodes[nid] = {"x": round(pos[nid][0], 2),
                      "y": round(pos[nid][1], 2),
                      "kind": kinds[nid]}
    out_edges = []
    for (frm, to, label, dep_id) in edges:
        cx, cy, lx, ly = placed[(frm, to, dep_id)]
        out_edges.append({"from": frm, "to": to,
                          "cx": round(cx, 2), "cy": round(cy, 2),
                          "label_x": round(lx, 2),
                          "label_y": round(ly, 2),
                          "label": label})
    return {"w": round(w, 2), "h": round(h, 2), "nodes": nodes,
            "edges": out_edges,
            "fonts": {"title": m["font_title"], "sub": m["font_sub"],
                      "edge": m["font_edge"]},
            "core_r": dict(m["core_r"])}


# ------------------------------------------------------------ verify
def verify_geometry(layout, labels):
    """Recompute checks (a)-(f) from an emitted layout dict.
    `labels` is the resolved labels dict (layout node ids).
    Returns {"hard": int, "counts": {...}, "worst": {...},
    "soft": {...}}."""
    which = "narrow" if layout["w"] == N_W and "fonts" in layout \
        and layout["fonts"]["title"] == METRICS["narrow"]["font_title"] \
        else "desktop"
    m = METRICS[which]
    w, h = layout["w"], layout["h"]
    nodes = layout["nodes"]
    boxes = {nid: combined_box(nid, n["x"], n["y"], n["kind"],
                               labels, m)
             for nid, n in nodes.items()}
    cores = [(nid, n["x"], n["y"], m["core_r"][n["kind"]])
             for nid, n in sorted(nodes.items())]
    counts = {"a_outside": 0, "b_overlap": 0, "c_core": 0,
              "d_edge_label": 0, "e_edge_overlap": 0,
              "f_curve_crossings": 0}
    worst = {k: [] for k in counts}

    def note(key, msg):
        counts[key] += 1
        if len(worst[key]) < 5:
            worst[key].append(msg)

    for nid in sorted(boxes):
        b = boxes[nid]
        if b[0] < 0 or b[2] > w or b[1] < 0 or b[3] > h:
            note("a_outside", f"{nid} box {b} outside {w}x{h}")
    ids = sorted(boxes)
    for i, a in enumerate(ids):
        for b in ids[i + 1:]:
            if boxes_overlap(inflate(boxes[a]), boxes[b]):
                note("b_overlap", f"{a} vs {b}")
    for nid in ids:
        ib = inflate(boxes[nid])
        for (cid, cx, cy, r) in cores:
            if cid != nid and box_circle(ib, cx, cy, r):
                note("c_core", f"{nid} label on core {cid}")
    eboxes = []
    for e in layout["edges"]:
        eb = edge_label_box(e["label_x"], e["label_y"], e["label"], m)
        eboxes.append((e, eb))
        ieb = inflate(eb)
        if eb[0] < 0 or eb[2] > w or eb[1] < 0 or eb[3] > h:
            note("d_edge_label",
                 f"{e['from']}->{e['to']} {e['label']!r} outside")
        for nid in ids:
            if boxes_overlap(ieb, boxes[nid]):
                note("d_edge_label",
                     f"{e['from']}->{e['to']} {e['label']!r} on {nid}")
        for (cid, cx, cy, r) in cores:
            if box_circle(ieb, cx, cy, r):
                note("d_edge_label",
                     f"{e['from']}->{e['to']} {e['label']!r} on core {cid}")
    for i in range(len(eboxes)):
        for j in range(i + 1, len(eboxes)):
            ei, bi = eboxes[i]
            ej, bj = eboxes[j]
            if boxes_overlap(inflate(bi), bj):
                note("e_edge_overlap",
                     f"{ei['from']}->{ei['to']} vs {ej['from']}->{ej['to']}")
    inflated = {nid: inflate(b) for nid, b in boxes.items()}
    inflated_eboxes = [(oe, inflate(ob)) for (oe, ob) in eboxes]
    f_segments = 0
    soft_label_cross = 0
    soft_core_touch = 0
    for e in layout["edges"]:
        p0 = (nodes[e["from"]]["x"], nodes[e["from"]]["y"])
        p1 = (nodes[e["to"]]["x"], nodes[e["to"]]["y"])
        c = (e["cx"], e["cy"])
        # Sample the curve once (25 points -> 24 segments); the
        # segment bounding boxes are exact prefilters for the
        # Liang-Barsky test in seg_hits_box.
        segs = []
        for (a, b) in bezier_segments(p0, c, p1):
            segs.append((a, b,
                         a[0] if a[0] < b[0] else b[0],
                         a[1] if a[1] < b[1] else b[1],
                         b[0] if a[0] < b[0] else a[0],
                         b[1] if a[1] < b[1] else a[1]))
        ux0 = min(s[2] for s in segs)
        uy0 = min(s[3] for s in segs)
        ux1 = max(s[4] for s in segs)
        uy1 = max(s[5] for s in segs)

        def _hits(box):
            hits = 0
            for (a, b, sx0, sy0, sx1, sy1) in segs:
                if sx1 < box[0] or sx0 > box[2] \
                        or sy1 < box[1] or sy0 > box[3]:
                    continue
                if seg_hits_box(a[0], a[1], b[0], b[1], box):
                    hits += 1
            return hits

        pairs = 0
        for nid in ids:
            if nid in (e["from"], e["to"]):
                continue
            box = inflated[nid]
            if box[2] < ux0 or box[0] > ux1 \
                    or box[3] < uy0 or box[1] > uy1:
                continue
            hits = _hits(box)
            if hits:
                pairs += 1
                f_segments += hits
        if pairs:
            counts["f_curve_crossings"] += pairs
            if len(worst["f_curve_crossings"]) < 5:
                worst["f_curve_crossings"].append(
                    f"{e['from']}->{e['to']} crosses {pairs} label box(es)")
        # soft: this curve vs other edges' label boxes / foreign cores
        for (oe, iob) in inflated_eboxes:
            if oe is e:
                continue
            if iob[2] < ux0 or iob[0] > ux1 \
                    or iob[3] < uy0 or iob[1] > uy1:
                continue
            if _hits(iob):
                soft_label_cross += 1
        for (cid, cx, cy, r) in cores:
            if cid in (e["from"], e["to"]):
                continue
            if cx + r < ux0 or cx - r > ux1 \
                    or cy + r < uy0 or cy - r > uy1:
                continue
            if any(_seg_circle_dist(a, b, cx, cy) < r
                   for (a, b, _x0, _y0, _x1, _y1) in segs):
                soft_core_touch += 1
    hard = sum(counts.values())
    return {"hard": hard, "counts": counts, "worst": worst,
            "soft": {"f_segments": f_segments,
                     "curve_vs_edge_label": soft_label_cross,
                     "curve_vs_core": soft_core_touch},
            "stage": {"w": w, "h": h}}


def _seg_circle_dist(a, b, cx, cy):
    dx, dy = b[0] - a[0], b[1] - a[1]
    if dx == 0 and dy == 0:
        return math.hypot(cx - a[0], cy - a[1])
    t = max(0.0, min(1.0, ((cx - a[0]) * dx + (cy - a[1]) * dy)
                     / (dx * dx + dy * dy)))
    return math.hypot(cx - (a[0] + t * dx), cy - (a[1] + t * dy))


# --------------------------------------------------------------- top
def _route_all(pos, kinds, edges, labels, m):
    """Route every edge once; return (routed, inflated boxes)."""
    boxes = {nid: combined_box(nid, xy[0], xy[1], kinds[nid],
                               labels, m)
             for nid, xy in pos.items()}
    inflated = {nid: inflate(b) for nid, b in boxes.items()}
    routed = {}
    for (frm, to, label, dep_id) in edges:
        routed[(frm, to, dep_id)] = route_edge(
            pos[frm], pos[to], pos, {frm, to}, inflated)
    return routed, inflated


def _pairs_for(pos, routed, inflated, edges):
    """Crossing pairs + blocker detail from pre-routed curves.
    Single pass per edge: segments computed once, blockers
    collected directly (the descent's hot loop)."""
    total = 0
    detail = []
    for (frm, to, label, dep_id) in edges:
        c = routed[(frm, to, dep_id)]
        p0, p1 = pos[frm], pos[to]
        pts = [bezier_point(p0, c, p1, i / 24) for i in range(25)]
        minx = min(p0[0], c[0], p1[0])
        maxx = max(p0[0], c[0], p1[0])
        miny = min(p0[1], c[1], p1[1])
        maxy = max(p0[1], c[1], p1[1])
        for nid in sorted(inflated):
            if nid in (frm, to):
                continue
            bx0, by0, bx1, by1 = inflated[nid]
            if bx1 < minx or bx0 > maxx or by1 < miny or by0 > maxy:
                continue
            hit = False
            for i in range(24):
                if seg_hits_box(pts[i][0], pts[i][1],
                                pts[i + 1][0], pts[i + 1][1],
                                inflated[nid]):
                    hit = True
                    break
            if hit:
                total += 1
                detail.append((frm, to, dep_id, nid))
    return total, detail


def _edge_blockers(p0, c, p1, foreign):
    """Sorted node ids whose inflated label box the curve crosses
    (the per-edge detail behind _pairs_for)."""
    pts = [bezier_point(p0, c, p1, i / 24) for i in range(25)]
    minx = min(p0[0], c[0], p1[0])
    maxx = max(p0[0], c[0], p1[0])
    miny = min(p0[1], c[1], p1[1])
    maxy = max(p0[1], c[1], p1[1])
    out = []
    for nid in sorted(foreign):
        box = foreign[nid]
        if box[2] < minx or box[0] > maxx \
                or box[3] < miny or box[1] > maxy:
            continue
        for i in range(24):
            if seg_hits_box(pts[i][0], pts[i][1],
                            pts[i + 1][0], pts[i + 1][1], box):
                out.append(nid)
                break
    return out


def _descent(pos, kinds, edges, labels, m, w, h=None, max_iter=96,
             shifts=(-180, -140, -96, -64, -48, -32, -20, -12,
                     12, 20, 32, 48, 64, 96, 140, 180),
             yshifts=(0, -64, -48, -32, 32, 48, 64, -16, 16),
             pair_moves=True, route_budget=None):
    """Deterministic node-shift descent (Cycle 20 coordinator):
    while curves cross label boxes, shift a blocking node or a
    crossing edge's endpoint horizontally (then vertically) to
    open a channel — the automated form of Cycle 19's
    hand-tuned placement. Only strictly-improving,
    violation-free moves are kept. Incremental: a trial move
    re-routes only edges incident to the moved node or whose
    curve passes near it."""
    pos = dict(pos)
    routed, inflated = _route_all(pos, kinds, edges, labels, m)
    best_pairs, detail = _pairs_for(pos, routed, inflated, edges)
    route_calls = 0
    exhausted = False
    for _it in range(max_iter):
        if best_pairs == 0 or exhausted:
            break
        mover_set = ({d[3] for d in detail}
                     | {d[0] for d in detail}
                     | {d[1] for d in detail})
        if len(edges) > 60:
            # Large graphs: try the most-blocking nodes first
            # (deterministic tie-break by node id).
            block_count = {}
            for d in detail:
                block_count[d[3]] = block_count.get(d[3], 0) + 1
            movers = sorted(mover_set,
                            key=lambda nid: (-block_count.get(nid, 0),
                                             nid))
        else:
            movers = sorted(mover_set)
        # Per-edge crossing contributions, for incremental trial
        # scoring: a trial move only re-scores edges incident to
        # the moved node, edges it currently blocks, and edges
        # whose curve passes near its old or new label box.
        contrib = {}
        blockers = {}
        for (frm, to, _label, dep_id) in edges:
            contrib[(frm, to, dep_id)] = 0
            blockers[(frm, to, dep_id)] = []
        for d in detail:
            key = (d[0], d[1], d[2])
            contrib[key] += 1
            blockers[key].append(d[3])
        improved = False
        for nid in movers:
            x, y = pos[nid]
            r = m["core_r"][kinds[nid]]
            for dy in yshifts:
                for dx in shifts:
                    if dx == 0 and dy == 0:
                        continue
                    nx, ny = x + dx, y + dy
                    b = combined_box(nid, nx, ny, kinds[nid],
                                     labels, m)
                    if b[0] < 0 or b[2] > w or b[1] < 0:
                        continue
                    if h is not None and b[3] > h:
                        continue
                    if nx < r or nx > w - r or ny < r:
                        continue
                    if h is not None and ny > h - r:
                        continue
                    trial = dict(pos)
                    trial[nid] = (nx, ny)
                    if _label_violations(trial, kinds, labels, m,
                                         nid):
                        continue
                    # Incremental trial scoring. Only affected
                    # edges are re-scored: incident edges (scored
                    # with the new endpoint + old control first),
                    # edges whose curve passes near the moved
                    # node's old/new label box, and crossing
                    # edges whose channel x-range contains the
                    # moved box. An old control that is already
                    # clean under the trial positions stays;
                    # crossing affected edges are re-routed.
                    t_inflated = dict(inflated)
                    t_inflated[nid] = inflate(b)
                    old_box = inflated[nid]
                    new_box = t_inflated[nid]
                    affected = []
                    for (frm, to, _label, dep_id) in edges:
                        key = (frm, to, dep_id)
                        if frm == nid or to == nid:
                            affected.append(key)
                            continue
                        if nid in blockers[key]:
                            affected.append(key)
                            continue
                        c0 = routed[key]
                        q0, q1 = pos[frm], pos[to]
                        near_box = (
                            min(q0[0], c0[0], q1[0]) - 60,
                            min(q0[1], c0[1], q1[1]) - 60,
                            max(q0[0], c0[0], q1[0]) + 60,
                            max(q0[1], c0[1], q1[1]) + 60)
                        if boxes_overlap(old_box, near_box) \
                                or boxes_overlap(new_box, near_box):
                            affected.append(key)
                    trial_routed = {}
                    trial_blockers = {}
                    delta = 0
                    for key in affected:
                        frm, to, dep_id = key
                        foreign = {n2: bb for n2, bb
                                   in t_inflated.items()
                                   if n2 not in (frm, to)}
                        # Score with the old control first (exact
                        # for the moved box's effect). Re-route
                        # only incident edges and edges the moved
                        # node blocks under the trial positions;
                        # keep whichever control crosses less.
                        bl = _edge_blockers(trial[frm], routed[key],
                                            trial[to], foreign)
                        nc = routed[key]
                        # Small graphs re-route every crossing
                        # affected edge with the full search (the
                        # narrow 13-theorem descent needs the
                        # dense/hill-climb stages to thread its
                        # two crossings). Large graphs re-route
                        # only incident/blocked edges, trial
                        # effort, under the route budget.
                        if bl and (len(edges) <= 60
                                   or frm == nid or to == nid
                                   or nid in bl):
                            if route_budget is not None \
                                    and route_calls >= route_budget:
                                exhausted = True
                                break
                            route_calls += 1
                            rc = route_edge(trial[frm], trial[to],
                                            trial, {frm, to},
                                            t_inflated,
                                            trial=len(edges) > 60)
                            bl_new = _edge_blockers(
                                trial[frm], rc, trial[to], foreign)
                            if len(bl_new) < len(bl):
                                nc, bl = rc, bl_new
                        trial_routed[key] = nc
                        trial_blockers[key] = bl
                        delta += len(bl) - contrib[key]
                    if exhausted:
                        break
                    pairs = best_pairs + delta
                    if pairs < best_pairs:
                        pos = trial
                        for key in affected:
                            routed[key] = trial_routed[key]
                            blockers[key] = trial_blockers[key]
                            contrib[key] = len(trial_blockers[key])
                        inflated = t_inflated
                        best_pairs = pairs
                        detail = [(frm, to, dep_id, blk)
                                  for (frm, to, _l, dep_id) in edges
                                  for blk in blockers[(frm, to,
                                                       dep_id)]]
                        improved = True
                        break
                if improved or exhausted:
                    break
            if improved or exhausted:
                break
        if not improved or exhausted:
            break
    # Pair-move lookahead: single moves stall when clearing one
    # crossing needs two nodes to move together. Try shifting
    # (blocker, endpoint) pairs for each remaining crossing.
    if pair_moves and not exhausted and best_pairs > 0:
        for _round in range(12):
            if best_pairs == 0:
                break
            moved = False
            for (frm, to, _dep, blocker) in detail:
                for n1, n2 in ((blocker, frm), (blocker, to),
                               (frm, to)):
                    for dx1 in (-64, -40, -20, 20, 40, 64):
                        for dx2 in (-64, -40, -20, 20, 40, 64):
                            trial = dict(pos)
                            ok = True
                            for nid, dx in ((n1, dx1), (n2, dx2)):
                                x, y = trial[nid]
                                nx = x + dx
                                b = combined_box(nid, nx, y,
                                                 kinds[nid],
                                                 labels, m)
                                r = m["core_r"][kinds[nid]]
                                if b[0] < 0 or b[2] > w or b[1] < 0:
                                    ok = False
                                    break
                                if h is not None and b[3] > h:
                                    ok = False
                                    break
                                if nx < r or nx > w - r or y < r:
                                    ok = False
                                    break
                                if h is not None and y > h - r:
                                    ok = False
                                    break
                                trial[nid] = (nx, y)
                            if not ok:
                                continue
                            if _label_violations(trial, kinds,
                                                 labels, m, n1):
                                continue
                            if _label_violations(trial, kinds,
                                                 labels, m, n2):
                                continue
                            # Incremental pair scoring (Cycle 20
                            # coordinator): re-score only edges
                            # incident to either moved node,
                            # blocked by either, or passing near
                            # either old/new label box — the
                            # single-move discipline extended to
                            # two movers. Final geometry is
                            # verified exactly on emit, so the
                            # search approximation cannot ship a
                            # crossing silently.
                            t_inflated = dict(inflated)
                            for nid in (n1, n2):
                                t_inflated[nid] = inflate(
                                    combined_box(
                                        nid, trial[nid][0],
                                        trial[nid][1], kinds[nid],
                                        labels, m))
                            contrib = {}
                            blockers = {}
                            for (f2, t2, _l2, d2) in edges:
                                contrib[(f2, t2, d2)] = 0
                                blockers[(f2, t2, d2)] = []
                            for d in detail:
                                contrib[(d[0], d[1], d[2])] += 1
                                blockers[(d[0], d[1], d[2])].append(
                                    d[3])
                            affected = []
                            for (f2, t2, _l2, d2) in edges:
                                key = (f2, t2, d2)
                                if f2 in (n1, n2) or t2 in (n1, n2) \
                                        or n1 in blockers[key] \
                                        or n2 in blockers[key]:
                                    affected.append(key)
                                    continue
                                c0 = routed[key]
                                q0, q1 = pos[f2], pos[t2]
                                near_box = (
                                    min(q0[0], c0[0], q1[0]) - 60,
                                    min(q0[1], c0[1], q1[1]) - 60,
                                    max(q0[0], c0[0], q1[0]) + 60,
                                    max(q0[1], c0[1], q1[1]) + 60)
                                if any(
                                        boxes_overlap(
                                            inflated[nid], near_box)
                                        or boxes_overlap(
                                            t_inflated[nid],
                                            near_box)
                                        for nid in (n1, n2)):
                                    affected.append(key)
                            trial_routed = {}
                            trial_blockers = {}
                            delta = 0
                            for key in affected:
                                f2, t2, d2 = key
                                foreign = {n3: bb for n3, bb
                                           in t_inflated.items()
                                           if n3 not in (f2, t2)}
                                bl = _edge_blockers(
                                    trial[f2], routed[key],
                                    trial[t2], foreign)
                                nc = routed[key]
                                if bl and (len(edges) <= 60
                                           or f2 in (n1, n2)
                                           or t2 in (n1, n2)
                                           or n1 in bl
                                           or n2 in bl):
                                    if route_budget is not None \
                                            and route_calls \
                                            >= route_budget:
                                        exhausted = True
                                        break
                                    route_calls += 1
                                    rc = route_edge(
                                        trial[f2], trial[t2],
                                        trial, {f2, t2},
                                        t_inflated,
                                        trial=len(edges) > 60)
                                    bl_new = _edge_blockers(
                                        trial[f2], rc, trial[t2],
                                        foreign)
                                    if len(bl_new) < len(bl):
                                        nc, bl = rc, bl_new
                                trial_routed[key] = nc
                                trial_blockers[key] = bl
                                delta += len(bl) - contrib[key]
                            if exhausted:
                                break
                            pairs = best_pairs + delta
                            if pairs < best_pairs:
                                pos = trial
                                for key in affected:
                                    routed[key] = trial_routed[key]
                                    blockers[key] = \
                                        trial_blockers[key]
                                inflated = t_inflated
                                best_pairs = pairs
                                detail = [(f2, t2, d2, blk)
                                          for (f2, t2, _l2, d2)
                                          in edges
                                          for blk in blockers[
                                              (f2, t2, d2)]]
                                moved = True
                                break
                        if moved:
                            break
                    if moved:
                        break
                if moved:
                    break
            if not moved:
                break
    return pos


def _label_violations(pos, kinds, labels, m, moved):
    """True if moving `moved` created a label overlap or a
    label-on-core violation (verify checks (b)/(c) for it)."""
    boxes = {nid: combined_box(nid, xy[0], xy[1], kinds[nid],
                               labels, m)
             for nid, xy in pos.items()}
    mb = inflate(boxes[moved])
    mx, my = pos[moved]
    mr = m["core_r"][kinds[moved]]
    for nid in sorted(boxes):
        if nid == moved:
            continue
        if boxes_overlap(mb, boxes[nid]):
            return True
        if boxes_overlap(inflate(boxes[nid]), boxes[moved]):
            return True
        cx, cy = pos[nid]
        if box_circle(mb, cx, cy, m["core_r"][kinds[nid]]):
            return True
        if box_circle(inflate(boxes[nid]), mx, my, mr):
            return True
    return False


def compute_layout(model, labels=None):
    """Return {"desktop": {...}, "narrow": {...}} per the WS-D
    contract. Desktop grows deterministically until verify passes
    or the growth cap is hit (best result kept)."""
    labels = resolve_labels(model, labels)
    depths = compute_depths(model)
    kinds = node_kinds(model)

    def _score(rep):
        # (a-e violations, hard total): never trade label/core
        # cleanliness for fewer curve crossings.
        return (rep["hard"] - rep["counts"]["f_curve_crossings"],
                rep["hard"])

    best = None
    starts = []
    # Growth: vertical first (stack pitch — height is free via
    # stage aspect), width rarely and capped by D_MAX_W so the
    # rendered title size stays >= 11px at an 804px stage.
    # Large models take coarser steps (each step re-routes every
    # edge); the descent pass does the fine work there.
    if len(model["theorems"]) > 40:
        steps = [(0, 0), (32, 0), (96, 20), (176, 80)]
    else:
        steps = [(0, 0), (16, 0), (32, 0), (48, 0), (64, 0),
                 (80, 20), (96, 20), (112, 40), (128, 40),
                 (144, 60), (160, 60), (176, 80)]
    for (grow_pitch, grow_w) in steps:
        lay = _desktop_once(model, labels, depths, kinds,
                            grow_pitch, grow_w)
        rep = verify_geometry(lay, labels)
        if lay["w"] <= D_MAX_W and (
                best is None or _score(rep) < _score(best[1])):
            best = (lay, rep)
        if lay["w"] <= D_MAX_W:
            starts.append((_score(rep), lay))
        if rep["hard"] == 0 and lay["w"] <= D_MAX_W:
            break
    if best is None:
        # Packed width exceeded the legibility cap at every step
        # (very wide labels): keep the first step's layout rather
        # than failing; verify reports the true stage size.
        best = (lay, rep)
    desktop = best[0]
    # Multi-start node-shift descent (Cycle 20 coordinator):
    # greedy descent is path-dependent, so descend from the
    # best few grown layouts and keep the best result; grow
    # once more only if every start stalls above zero.
    edges = model_edges(model, narrow=False)
    m = METRICS["desktop"]
    starts.sort(key=lambda s: (s[0], s[1]["w"] * s[1]["h"]))
    _drep0 = verify_geometry(desktop, labels)
    _f0 = _drep0["hard"] - _score(_drep0)[0]
    if _drep0["hard"] == 0:
        starts = []  # growth already clean; descent cannot improve
    elif len(edges) > 60 and _f0 > 60:
        # Deep stacks: single-node moves cannot open channels
        # through dozens of label gates (measured: 78s of descent
        # moved f by 3 at 100 theorems). Keep the growth result
        # and report f honestly.
        starts = []
    large = len(edges) > 60
    descent_kw = {"max_iter": 48 if large else 96,
                  "pair_moves": not large,
                  "route_budget": 1200 if large else None}
    seen_pos = set()
    for _score0, start in starts[:(1 if large else 4)]:
        sig = tuple(sorted((nid, n["x"], n["y"])
                           for nid, n in start["nodes"].items()))
        if sig in seen_pos:
            continue
        seen_pos.add(sig)
        pos = {nid: (n["x"], n["y"])
               for nid, n in start["nodes"].items()}
        pos = _descent(pos, kinds, edges, labels, m, start["w"],
                       start["h"], **descent_kw)
        placed = place_edge_labels(edges, pos, kinds, labels, m,
                                   start["w"], start["h"])
        cand = _emit(pos, kinds, edges, placed, start["w"],
                     start["h"], "desktop")
        crep = verify_geometry(cand, labels)
        drep = verify_geometry(desktop, labels)
        if _score(crep) < _score(drep):
            desktop = cand
        if crep["hard"] == 0:
            break
    desktop_rep = verify_geometry(desktop, labels)
    # Large graphs: the extra growth step only helps label
    # (a-e) violations; with a-e clean it just lengthens curves.
    if desktop_rep["hard"] > 0 and (
            not large or _score(desktop_rep)[0] > 0):
        grown = _desktop_once(model, labels, depths, kinds,
                              216, 100)
        if grown["w"] <= D_MAX_W:
            pos = {nid: (n["x"], n["y"])
                   for nid, n in grown["nodes"].items()}
            pos = _descent(pos, kinds, edges, labels, m,
                           grown["w"], grown["h"], **descent_kw)
            placed = place_edge_labels(edges, pos, kinds, labels,
                                       m, grown["w"], grown["h"])
            cand = _emit(pos, kinds, edges, placed, grown["w"],
                         grown["h"], "desktop")
            if _score(verify_geometry(cand, labels)) < \
                    _score(verify_geometry(desktop, labels)):
                desktop = cand
    narrow = _narrow_once(model, labels, depths, kinds)
    # Narrow descent (small shifts; columns stay recognisable).
    # Descent only reduces curve crossings (f), so it runs only
    # when the a-e checks are already clean, and only at small
    # scale (at 100+ edges the narrow f count is reported
    # honestly instead of spending minutes shifting nodes).
    nrep = verify_geometry(narrow, labels)
    if nrep["hard"] > 0 and _score(nrep)[0] == 0 \
            and len(model["dependencies"]) <= 60:
        nedges = model_edges(model, narrow=True)
        nm = METRICS["narrow"]
        npos = {nid: (n["x"], n["y"])
                for nid, n in narrow["nodes"].items()}
        npos = _descent(npos, kinds, nedges, labels, nm, N_W,
                        narrow["h"], max_iter=24,
                        shifts=(-24, -16, -10, 10, 16, 24),
                        yshifts=(0, -16, 16, -32, 32),
                        pair_moves=False)
        nplaced = place_edge_labels(nedges, npos, kinds, labels,
                                    nm, N_W, narrow["h"])
        ncand = _emit(npos, kinds, nedges, nplaced, N_W,
                      narrow["h"], "narrow")
        crep = verify_geometry(ncand, labels)
        # Narrow keeps Cycle 19's a-e cleanliness: only accept a
        # descent result that stays a-e clean and reduces f.
        if _score(crep)[0] == 0 and _score(crep) < _score(nrep):
            narrow = ncand
    return {"desktop": desktop, "narrow": narrow}


def main(argv):
    with open(argv[1], encoding="utf-8") as fh:
        model = json.load(fh)
    labels = None
    if len(argv) > 2:
        with open(argv[2], encoding="utf-8") as fh:
            labels = json.load(fh)
    layout = compute_layout(model, labels)
    resolved = resolve_labels(model, labels)
    report = {k: verify_geometry(v, resolved)
              for k, v in layout.items()}
    json.dump({"layout": layout, "report": report,
               "depths": compute_depths(model)}, sys.stdout,
              sort_keys=True, ensure_ascii=False)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
````

### 6.10 model/graph_v2.js (new — canvas graph, mirror, cones; Cycle 20b amber + mirrorIds)

````javascript
/* ================= MATHNET Graph v2 (Cycle 20, WS-D) =================
   Canvas 2D replacement for the Cycle 19 SVG graph.

   Generator contract (see cycle20-work/ws-d/graph-v2-notes.md):
     globals:  LAYOUT  {desktop, narrow} from model/graph_layout.py
               NODES   id -> {title, sub, kind, field, depth, mnId,
                              gate (theorems: ESTABLISHED |
                              UNDER_CHALLENGE — drives node colour)}
               EDGES   [{from, to, label, relationship, sourceTitle}]
                       (from = dependent, to = prerequisite; ids are
                       layout node ids, matching LAYOUT)
     callbacks (generator-defined, all optional):
               onSelectNode(id), onSelectEdge(edge), onClear(),
               onHover(id|null, placement|null)
     DOM:      #graph-stage (container), #graph-canvas (canvas),
               #graph-mirror (sr-only a11y mirror container),
               #pin-path (Pin-a-Path container),
               #graph-preview (hover preview card; generator fills it),
               #zoom-in / #zoom-out / #zoom-reset (wired if present)

   Draw order (Cycle 19 live-fix lesson): edges -> node halos/cores
   -> node labels -> edge labels (topmost, with halo) -> focus ring.
   Edge labels show only on hover, on an active chain, or at
   zoom >= 1.35x fit-all. Colours come from CSS vars read at draw
   time, so a theme toggle only needs redraw().
   ===================================================================== */
(function(){
'use strict';

/* ---------------- pure helpers (Node-tested) ---------------- */
function clampNum(v, lo, hi){ return Math.max(lo, Math.min(hi, v)); }

function easeOutCubic(t){ t = clampNum(t, 0, 1); return 1 - Math.pow(1 - t, 3); }

/* Quadratic Bezier point. p0/c/p1 are {x, y}. */
function bezierPoint(p0, c, p1, t){
  var mt = 1 - t;
  return { x: mt*mt*p0.x + 2*mt*t*c.x + t*t*p1.x,
           y: mt*mt*p0.y + 2*mt*t*c.y + t*t*p1.y };
}

/* Sampled distance from pt to the Bezier curve (33 samples). */
function bezierDistance(p0, c, p1, pt){
  var best = Infinity, prev = bezierPoint(p0, c, p1, 0);
  for (var i = 1; i <= 32; i++){
    var cur = bezierPoint(p0, c, p1, i / 32);
    var d = segDist(prev, cur, pt);
    if (d < best) best = d;
    prev = cur;
  }
  return best;
}
function segDist(a, b, pt){
  var dx = b.x - a.x, dy = b.y - a.y;
  var len2 = dx*dx + dy*dy;
  var t = len2 === 0 ? 0 : clampNum(((pt.x-a.x)*dx + (pt.y-a.y)*dy) / len2, 0, 1);
  var px = a.x + t*dx, py = a.y + t*dy;
  return Math.hypot(pt.x - px, pt.y - py);
}

/* Pinch/wheel camera maths (ported from Cycle 19). View {x, y, k}
   maps world -> stage px: screen = world*k + (x, y). Given the view
   at gesture start (v0, k0), the stage-px point under the initial
   midpoint (u0), the stage-px point under the current midpoint (u)
   and the finger-distance ratio, return the new view keeping the
   anchored world point under the moving midpoint. k is clamped. */
function pinchView(v0, k0, u0, u, ratio, kMin, kMax){
  var k = clampNum(k0 * ratio, kMin, kMax);
  var ax = (u0.x - v0.x) / k0, ay = (u0.y - v0.y) / k0;
  return { x: u.x - k*ax, y: u.y - k*ay, k: k };
}

/* Hover-preview placement (ported from Cycle 19): prefer right of
   the node rect, flip left on overflow, then clamp fully inside the
   stage on both axes. r/st are {left, top, width, height} rects in
   the same coordinate space; cw/ch the card's measured size.
   Returns {left, top} relative to the stage. */
function previewPlacement(r, st, cw, ch){
  var margin = 8, gap = 14;
  var left = r.left - st.left + r.width + gap;
  if (left + cw > st.width - margin) left = r.left - st.left - cw - gap;
  if (left < margin) left = margin;
  if (left + cw > st.width - margin) left = Math.max(margin, st.width - margin - cw);
  var top = r.top - st.top - 8;
  if (top + ch > st.height - margin) top = st.height - margin - ch;
  if (top < margin) top = margin;
  return { left: left, top: top };
}

/* Clamp a view so the layout cannot be panned entirely off-stage:
   the stage centre must stay within the layout expanded by half
   the visible world size on each side. */
function clampView(view, layout, stageW, stageH){
  var k = view.k;
  var cx = (stageW/2 - view.x) / k, cy = (stageH/2 - view.y) / k;
  var hw = stageW / (2*k), hh = stageH / (2*k);
  cx = clampNum(cx, -hw, layout.w + hw);
  cy = clampNum(cy, -hh, layout.h + hh);
  return { x: stageW/2 - cx*k, y: stageH/2 - cy*k, k: k };
}

/* Prerequisite cone (ancestors, following from->to) and dependent
   cone (descendants, reverse), BFS, returned as sorted arrays
   excluding the node itself. */
function cones(id, edges){
  function bfs(start, next){
    var seen = {}, out = [], queue = [start];
    seen[start] = true;
    while (queue.length){
      var cur = queue.shift();
      var ns = next(cur);
      for (var i = 0; i < ns.length; i++){
        if (!seen[ns[i]]){ seen[ns[i]] = true; out.push(ns[i]); queue.push(ns[i]); }
      }
    }
    return out.sort();
  }
  var anc = bfs(id, function(cur){
    var r = [];
    for (var i = 0; i < edges.length; i++) if (edges[i].from === cur) r.push(edges[i].to);
    return r;
  });
  var desc = bfs(id, function(cur){
    var r = [];
    for (var i = 0; i < edges.length; i++) if (edges[i].to === cur) r.push(edges[i].from);
    return r;
  });
  return { ancestors: anc, descendants: desc };
}

/* Pin-a-Path layering: longest-path layers over the prerequisite
   cone of `id`. Layer 0 = sources (concepts / theorems with no
   prerequisites inside the cone); the target lands in the last
   layer. Returns rows (arrays of ids, sorted) top -> bottom. */
function pinPathLayout(id, edges){
  var cone = cones(id, edges).ancestors;
  var inCone = {}; inCone[id] = true;
  cone.forEach(function(n){ inCone[n] = true; });
  var prereqs = {};
  Object.keys(inCone).forEach(function(n){ prereqs[n] = []; });
  edges.forEach(function(e){
    if (inCone[e.from] && inCone[e.to]) prereqs[e.from].push(e.to);
  });
  var layer = {};
  function depthOf(n, seen){
    if (layer[n] !== undefined) return layer[n];
    if (seen[n]) return 0;
    seen[n] = true;
    var ps = prereqs[n] || [];
    var d = ps.length ? 1 + Math.max.apply(null, ps.map(function(p){ return depthOf(p, seen); })) : 0;
    layer[n] = d;
    return d;
  }
  Object.keys(inCone).forEach(function(n){ depthOf(n, {}); });
  var maxL = Math.max.apply(null, Object.keys(layer).map(function(n){ return layer[n]; }));
  var rows = [];
  for (var l = 0; l <= maxL; l++){
    rows.push(Object.keys(inCone).filter(function(n){ return layer[n] === l; }).sort());
  }
  return rows;
}

/* Accessibility-mirror membership (Cycle 20b Q5): the sr-only
   mirror lists exactly the currently visible nodes, sorted.
   buildMirror() creates one tabbable button per id returned
   here, so a filtered-out theorem is absent from the tab order.
   Pure so the Node suite in R21 can prove the sync. */
function mirrorIds(posObj, visSet){
  return Object.keys(posObj).sort().filter(function(id){
    return !visSet || !!visSet[id];
  });
}

/* Hit tests. nodes: id -> {x, y, kind}; core radii per layout. */
function hitTestNode(nodes, pt, k, coreR){
  var best = null, bestD = Infinity;
  Object.keys(nodes).sort().forEach(function(id){
    var n = nodes[id];
    var r = Math.max(coreR[n.kind] || 19, 22 / k);
    var d = Math.hypot(pt.x - n.x, pt.y - n.y);
    if (d <= r && d < bestD){ bestD = d; best = id; }
  });
  return best;
}
function hitTestEdge(edges, nodes, pt, k){
  var best = null, bestD = Infinity;
  var thresh = 10 / k;
  edges.forEach(function(e){
    var a = nodes[e.from], b = nodes[e.to];
    if (!a || !b) return;
    var d = bezierDistance(a, { x: e.cx, y: e.cy }, b, pt);
    if (d <= thresh && d < bestD){ bestD = d; best = e; }
  });
  return best;
}

/* Recompute a Bezier control point after a node drag: chord
   midpoint + perpendicular offset clamp(0.18*chord, 12, 90) bowed
   away from the nearest non-incident node (same rule as
   graph_layout.base_control). */
function computeControl(p0, p1, nodes, incident){
  var dx = p1.x - p0.x, dy = p1.y - p0.y;
  var chord = Math.hypot(dx, dy);
  if (chord === 0) return { x: p0.x, y: p0.y - 12 };
  var px = -dy / chord, py = dx / chord;
  var off = clampNum(0.18 * chord, 12, 90);
  var best = null;
  Object.keys(nodes).sort().forEach(function(id){
    if (incident[id]) return;
    var n = nodes[id];
    var signed = (n.x - p0.x) * px + (n.y - p0.y) * py;
    var cand = [Math.abs(signed), id, signed];
    if (best === null || cand[0] < best[0] ||
        (cand[0] === best[0] && cand[1] < best[1])) best = cand;
  });
  var sign = (best && best[2] > 0) ? -1 : 1;
  return { x: (p0.x + p1.x)/2 + sign*off*px,
           y: (p0.y + p1.y)/2 + sign*off*py };
}

var PURE = { bezierPoint: bezierPoint, bezierDistance: bezierDistance,
  pinchView: pinchView, previewPlacement: previewPlacement,
  cones: cones, pinPathLayout: pinPathLayout, mirrorIds: mirrorIds,
  hitTestNode: hitTestNode, hitTestEdge: hitTestEdge,
  easeOutCubic: easeOutCubic, clampView: clampView,
  computeControl: computeControl };
if (typeof module !== 'undefined' && module.exports){
  module.exports = PURE;
  return; /* Node: pure functions only, no DOM wiring */
}

/* ---------------- browser implementation ---------------- */
var LAYOUT = window.LAYOUT, NODES = window.NODES, EDGES = window.EDGES;
var cb = {
  selectNode: function(id){ if (window.onSelectNode) window.onSelectNode(id); },
  selectEdge: function(e){ if (window.onSelectEdge) window.onSelectEdge(e); },
  clear: function(){ if (window.onClear) window.onClear(); },
  hover: function(id, pl){ if (window.onHover) window.onHover(id, pl); }
};
var stage, canvas, ctx, mirrorEl, pinEl, previewEl;
var narrow = false, layout = null, view = { x: 0, y: 0, k: 1 }, fitK = 1;
var pos = {};            /* runtime node positions (draggable copy) */
var edgeGeom = {};       /* "from->to" -> {cx, cy, label_x, label_y, label} */
var selectedId = null, hoverId = null, hoverEdge = null, focusId = null;
var visibleSet = null;   /* null = all visible */
var anim = null;
var reducedMotion = window.matchMedia &&
  window.matchMedia('(prefers-reduced-motion: reduce)').matches;

function isNarrow(){ return window.matchMedia('(max-width: 860px)').matches; }
function stageSize(){
  var r = stage.getBoundingClientRect();
  return { w: Math.max(50, r.width), h: Math.max(50, r.height) };
}
function fitView(){
  var s = stageSize();
  var k = Math.min(s.w / layout.w, s.h / layout.h);
  fitK = k;
  return { x: (s.w - layout.w * k) / 2, y: (s.h - layout.h * k) / 2, k: k };
}
function kMin(){ return fitK * 0.5; }
function kMax(){ return fitK * 4; }
function toWorld(px, py){ return { x: (px - view.x) / view.k, y: (py - view.y) / view.k }; }
function toScreen(wx, wy){ return { x: wx * view.k + view.x, y: wy * view.k + view.y }; }

function loadLayout(){
  narrow = isNarrow();
  layout = narrow ? LAYOUT.narrow : LAYOUT.desktop;
  stage.style.aspectRatio = layout.w + ' / ' + layout.h;
  stage.style.height = 'auto';
  pos = {};
  Object.keys(layout.nodes).forEach(function(id){
    pos[id] = { x: layout.nodes[id].x, y: layout.nodes[id].y,
                kind: layout.nodes[id].kind };
  });
  edgeGeom = {};
  layout.edges.forEach(function(e){
    edgeGeom[e.from + '->' + e.to] = e;
  });
  view = fitView();
  buildMirror();
  draw();
}

function theme(){
  var cs = getComputedStyle(document.documentElement);
  function v(name, fallback){
    var val = cs.getPropertyValue(name);
    return (val && val.trim()) ? val.trim() : fallback;
  }
  return { cyan: v('--cyan', '#22d3ee'), silver: v('--silver', '#c0c8d4'),
           amber: v('--amber', '#e8c476'),
           ink: v('--ink', '#e8edf4'), bg: v('--stage-bg', '#0b1220'),
           line: v('--line', '#3a4a63'), desc: v('--desc', '#7fb2e5'),
           muted: v('--muted', '#8fa3bf') };
}

function nodeVisible(id){ return !visibleSet || !!visibleSet[id]; }
function edgeVisible(e){ return nodeVisible(e.from) && nodeVisible(e.to); }

function chainSets(){
  if (!selectedId) return null;
  var c = cones(selectedId, EDGES);
  var anc = {}, desc = {};
  c.ancestors.forEach(function(n){ anc[n] = true; });
  c.descendants.forEach(function(n){ desc[n] = true; });
  return { anc: anc, desc: desc };
}
function edgeInChain(e, sets){
  if (!sets) return false;
  var a = e.from === selectedId || sets.anc[e.from] || sets.desc[e.from];
  var b = e.to === selectedId || sets.anc[e.to] || sets.desc[e.to];
  return a && b;
}
function labelsVisible(){
  return !!(hoverId || hoverEdge || selectedId || view.k >= fitK * 1.35);
}

function draw(){
  if (!ctx || !layout) return;
  var s = stageSize();
  var dpr = window.devicePixelRatio || 1;
  if (canvas.width !== Math.round(s.w * dpr) ||
      canvas.height !== Math.round(s.h * dpr)){
    canvas.width = Math.round(s.w * dpr);
    canvas.height = Math.round(s.h * dpr);
    canvas.style.width = s.w + 'px';
    canvas.style.height = s.h + 'px';
  }
  var th = theme();
  ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  ctx.fillStyle = th.bg;
  ctx.fillRect(0, 0, s.w, s.h);
  ctx.setTransform(dpr * view.k, 0, 0, dpr * view.k,
                   dpr * view.x, dpr * view.y);
  var sets = chainSets();
  var fonts = layout.fonts;
  var coreR = layout.core_r;

  /* 1. edges */
  EDGES.forEach(function(e){
    if (!edgeVisible(e)) return;
    var g = edgeGeom[e.from + '->' + e.to];
    var a = pos[e.from], b = pos[e.to];
    if (!g || !a || !b) return;
    var inChain = edgeInChain(e, sets);
    var dim = sets && !inChain;
    ctx.beginPath();
    ctx.moveTo(a.x, a.y);
    ctx.quadraticCurveTo(g.cx, g.cy, b.x, b.y);
    ctx.strokeStyle = inChain ? th.cyan : th.line;
    ctx.globalAlpha = dim ? 0.18 : (inChain ? 0.95 : 0.55);
    ctx.lineWidth = (inChain ? 2.2 : 1.3) / view.k * fitK;
    ctx.stroke();
    ctx.globalAlpha = 1;
  });

  /* 2. node halos + cores */
  Object.keys(pos).sort().forEach(function(id){
    if (!nodeVisible(id)) return;
    var n = pos[id];
    var isThm = n.kind === 'theorem';
    var r = coreR[n.kind] || 19;
    var inAnc = sets && sets.anc[id], inDesc = sets && sets.desc[id];
    var dim = sets && id !== selectedId && !inAnc && !inDesc;
    ctx.globalAlpha = dim ? 0.25 : 1;
    if (isThm){
      /* Cycle 20b Q4: cyan is the Established glow. An
         UNDER_CHALLENGE theorem renders amber — halo, ring and
         core — and never cyan. */
      var challenged = (NODES[id] || {}).gate === 'UNDER_CHALLENGE';
      var nodeCol = challenged ? th.amber :
        (inDesc ? th.desc : th.cyan);
      var grad = ctx.createRadialGradient(n.x, n.y, r * 0.4, n.x, n.y, 30);
      grad.addColorStop(0, nodeCol);
      grad.addColorStop(1, 'transparent');
      ctx.globalAlpha *= 0.35;
      ctx.fillStyle = grad;
      ctx.beginPath(); ctx.arc(n.x, n.y, 30, 0, Math.PI * 2); ctx.fill();
      ctx.globalAlpha = dim ? 0.25 : 1;
      ctx.beginPath(); ctx.arc(n.x, n.y, r, 0, Math.PI * 2);
      ctx.fillStyle = th.bg; ctx.fill();
      ctx.strokeStyle = id === selectedId ? th.ink : nodeCol;
      ctx.lineWidth = 2 / view.k * fitK;
      ctx.stroke();
      ctx.beginPath(); ctx.arc(n.x, n.y, r * 0.35, 0, Math.PI * 2);
      ctx.fillStyle = nodeCol; ctx.fill();
    } else {
      ctx.beginPath();
      ctx.moveTo(n.x, n.y - r); ctx.lineTo(n.x + r, n.y);
      ctx.lineTo(n.x, n.y + r); ctx.lineTo(n.x - r, n.y);
      ctx.closePath();
      ctx.fillStyle = th.bg; ctx.fill();
      ctx.strokeStyle = id === selectedId ? th.ink : th.silver;
      ctx.lineWidth = 1.6 / view.k * fitK;
      ctx.stroke();
    }
    ctx.globalAlpha = 1;
  });

  /* 3. node labels (title + sub under the node; halo masks curves) */
  ctx.textAlign = 'center';
  Object.keys(pos).sort().forEach(function(id){
    if (!nodeVisible(id)) return;
    var n = pos[id], meta = NODES[id] || {};
    var isThm = n.kind === 'theorem';
    var sets2 = sets;
    var dim = sets2 && id !== selectedId && !sets2.anc[id] && !sets2.desc[id];
    ctx.globalAlpha = dim ? 0.3 : 1;
    var titleY = n.y + (isThm ? 48 : 30);
    var subY = n.y + (isThm ? 63 : 44);
    ctx.font = fonts.title + 'px sans-serif';
    ctx.lineWidth = 4 / view.k * fitK;
    ctx.strokeStyle = th.bg;
    ctx.strokeText(meta.title || id, n.x, titleY);
    ctx.fillStyle = th.ink;
    ctx.fillText(meta.title || id, n.x, titleY);
    ctx.font = fonts.sub + 'px monospace';
    ctx.strokeText(meta.sub || '', n.x, subY);
    ctx.fillStyle = th.muted;
    ctx.fillText(meta.sub || '', n.x, subY);
    ctx.globalAlpha = 1;
  });

  /* 4. edge labels LAST (never hidden under halos), with halo */
  if (labelsVisible()){
    ctx.font = fonts.edge + 'px monospace';
    EDGES.forEach(function(e){
      if (!edgeVisible(e)) return;
      var g = edgeGeom[e.from + '->' + e.to];
      if (!g) return;
      var show = view.k >= fitK * 1.35 ||
        (hoverEdge && hoverEdge.from === e.from && hoverEdge.to === e.to) ||
        (hoverId && (e.from === hoverId || e.to === hoverId)) ||
        edgeInChain(e, sets);
      if (!show) return;
      ctx.lineWidth = 4 / view.k * fitK;
      ctx.strokeStyle = th.bg;
      ctx.strokeText(g.label, g.label_x, g.label_y);
      ctx.fillStyle = th.silver;
      ctx.fillText(g.label, g.label_x, g.label_y);
    });
  }

  /* 5. keyboard focus ring */
  if (focusId && pos[focusId] && nodeVisible(focusId)){
    var fn = pos[focusId];
    var fr = (coreR[fn.kind] || 19) + 7;
    ctx.beginPath(); ctx.arc(fn.x, fn.y, fr, 0, Math.PI * 2);
    ctx.strokeStyle = th.ink;
    ctx.lineWidth = 2 / view.k * fitK;
    ctx.setLineDash([5 / view.k * fitK, 4 / view.k * fitK]);
    ctx.stroke();
    ctx.setLineDash([]);
  }
  stage.classList.toggle('graph-zoomed', view.k > fitK * 1.01);
}

/* ---------------- camera animation ---------------- */
function animateTo(target, done){
  if (anim) cancelAnimationFrame(anim);
  if (reducedMotion){ view = target; draw(); if (done) done(); return; }
  var from = { x: view.x, y: view.y, k: view.k };
  var t0 = performance.now(), dur = 300;
  function step(now){
    var t = clampNum((now - t0) / dur, 0, 1);
    var e = easeOutCubic(t);
    view = { x: from.x + (target.x - from.x) * e,
             y: from.y + (target.y - from.y) * e,
             k: from.k + (target.k - from.k) * e };
    draw();
    if (t < 1) anim = requestAnimationFrame(step);
    else { anim = null; if (done) done(); }
  }
  anim = requestAnimationFrame(step);
}
function zoomBy(f){
  var s = stageSize();
  var c = { x: s.w / 2, y: s.h / 2 };
  var target = pinchView(view, view.k, c, c, f, kMin(), kMax());
  animateTo(clampView(target, layout, s.w, s.h));
}
function resetView(){ animateTo(fitView()); }
function focusNode(id){
  var n = pos[id];
  if (!n) return;
  var s = stageSize();
  var k = clampNum(fitK * 1.6, kMin(), kMax());
  var target = clampView({ x: s.w/2 - n.x * k, y: s.h/2 - n.y * k, k: k },
                         layout, s.w, s.h);
  animateTo(target);
  selectNode(id);
}
function selectNode(id){
  selectedId = id;
  draw();
  cb.selectNode(id);
}
function clearSelection(){
  selectedId = null; hoverEdge = null;
  draw();
  cb.clear();
}

/* ---------------- visibility / filters ---------------- */
function applyVisibility(ids){
  if (!ids){ visibleSet = null; }
  else { visibleSet = {}; ids.forEach(function(id){ visibleSet[id] = true; }); }
  buildMirror();
  draw();
}
function setVisible(ids){ applyVisibility(ids); }

/* ---------------- accessibility mirror (MN-BL-08) ---------------- */
function buildMirror(){
  if (!mirrorEl) return;
  mirrorEl.innerHTML = '';
  mirrorIds(pos, visibleSet).forEach(function(id){
    var meta = NODES[id] || {};
    var btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'graph-mirror-btn';
    btn.setAttribute('data-node', id);
    var kindWord = pos[id].kind === 'theorem' ? 'Theorem' : 'Concept';
    btn.setAttribute('aria-label',
      kindWord + ': ' + (meta.title || id) + '. ' +
      (meta.field || meta.sub || '') + '. Press Enter to inspect.');
    btn.textContent = meta.title || id;
    btn.addEventListener('focus', function(){ focusId = id; draw(); });
    btn.addEventListener('blur', function(){ if (focusId === id){ focusId = null; draw(); } });
    btn.addEventListener('click', function(){ selectNode(id); });
    mirrorEl.appendChild(btn);
  });
}

/* ---------------- Pin-a-Path ---------------- */
function pinPath(id){
  if (!pinEl) return;
  var rows = pinPathLayout(id, EDGES);
  pinEl.innerHTML = '';
  pinEl.classList.remove('hidden');
  var title = document.createElement('div');
  title.className = 'pin-path-title';
  title.textContent = 'Path to ' + ((NODES[id] || {}).title || id);
  pinEl.appendChild(title);
  rows.forEach(function(row, ri){
    if (ri > 0){
      var link = document.createElement('div');
      link.className = 'pin-path-link';
      link.setAttribute('aria-hidden', 'true');
      pinEl.appendChild(link);
    }
    var rowEl = document.createElement('div');
    rowEl.className = 'pin-path-row';
    row.forEach(function(nid){
      var meta = NODES[nid] || {};
      var btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'pin-path-node' + (nid === id ? ' pin-path-target' : '');
      btn.setAttribute('data-node', nid);
      btn.textContent = meta.title || nid;
      btn.addEventListener('click', function(){ selectNode(nid); });
      rowEl.appendChild(btn);
    });
    pinEl.appendChild(rowEl);
  });
  var close = document.createElement('button');
  close.type = 'button';
  close.className = 'pin-path-close';
  close.textContent = 'Close path';
  close.addEventListener('click', closePinPath);
  pinEl.appendChild(close);
}
function closePinPath(){
  if (!pinEl) return;
  pinEl.innerHTML = '';
  pinEl.classList.add('hidden');
}

/* ---------------- pointer interaction ---------------- */
function pointerPos(e){
  var r = stage.getBoundingClientRect();
  return { x: e.clientX - r.left, y: e.clientY - r.top };
}
function initPointer(){
  var pointers = {};       /* pointerId -> stage px */
  var dragNode = null, dragMoved = 0, dragStart = null, nodeStart = null;
  var panStart = null, viewStart = null;
  var pinch = null;        /* {d0, k0, v0, u0} */
  var suppressClick = false;

  function visibleEdges(){
    return EDGES.filter(edgeVisible).map(function(e){
      var g = edgeGeom[e.from + '->' + e.to];
      return { from: e.from, to: e.to, cx: g.cx, cy: g.cy, ref: e };
    });
  }
  function refreshEdgeGeom(id){
    EDGES.forEach(function(e){
      if (e.from !== id && e.to !== id) return;
      var g = edgeGeom[e.from + '->' + e.to];
      var c = computeControl(pos[e.from], pos[e.to], pos,
                             (function(){ var o = {}; o[e.from] = true; o[e.to] = true; return o; })());
      g.cx = c.x; g.cy = c.y;
      var mid = bezierPoint(pos[e.from], c, pos[e.to], 0.5);
      g.label_x = mid.x; g.label_y = mid.y - 10;
    });
  }
  function showPreview(id, stagePt){
    if (!previewEl){ cb.hover(id, null); return; }
    var s = stageSize();
    var n = pos[id];
    var sp = toScreen(n.x, n.y);
    var r = { left: sp.x - 20, top: sp.y - 20, width: 40, height: 40 };
    var st = { left: 0, top: 0, width: s.w, height: s.h };
    previewEl.classList.remove('hidden');
    var pl = previewPlacement(r, st, previewEl.offsetWidth || 240,
                              previewEl.offsetHeight || 120);
    previewEl.style.left = pl.left + 'px';
    previewEl.style.top = pl.top + 'px';
    cb.hover(id, pl);
  }
  function hidePreview(){
    if (previewEl) previewEl.classList.add('hidden');
    cb.hover(null, null);
  }

  canvas.addEventListener('pointerdown', function(e){
    canvas.setPointerCapture(e.pointerId);
    var pt = pointerPos(e);
    pointers[e.pointerId] = pt;
    var ids = Object.keys(pointers);
    if (ids.length === 2){
      var a = pointers[ids[0]], b = pointers[ids[1]];
      var d0 = Math.hypot(a.x - b.x, a.y - b.y);
      pinch = d0 > 1 ? { d0: d0, k0: view.k,
        v0: { x: view.x, y: view.y },
        u0: { x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 } } : null;
      dragNode = null; panStart = null;
      return;
    }
    var w = toWorld(pt.x, pt.y);
    var hit = hitTestNode(visiblePos(), w, view.k, layout.core_r);
    dragStart = pt; dragMoved = 0; suppressClick = false;
    if (hit){
      dragNode = hit;
      nodeStart = { x: pos[hit].x, y: pos[hit].y };
    } else {
      panStart = pt;
      viewStart = { x: view.x, y: view.y, k: view.k };
    }
  });
  function visiblePos(){
    var out = {};
    Object.keys(pos).forEach(function(id){ if (nodeVisible(id)) out[id] = pos[id]; });
    return out;
  }
  canvas.addEventListener('pointermove', function(e){
    var pt = pointerPos(e);
    if (pointers[e.pointerId]) pointers[e.pointerId] = pt;
    var ids = Object.keys(pointers);
    if (pinch && pinch.d0 > 1 && ids.length === 2){
      var a = pointers[ids[0]], b = pointers[ids[1]];
      var d = Math.hypot(a.x - b.x, a.y - b.y);
      var u = { x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 };
      view = clampView(pinchView(pinch.v0, pinch.k0, pinch.u0, u,
                                 d / pinch.d0, kMin(), kMax()),
                       layout, stageSize().w, stageSize().h);
      draw();
      return;
    }
    if (dragNode){
      var dx = pt.x - dragStart.x, dy = pt.y - dragStart.y;
      dragMoved = Math.max(dragMoved, Math.hypot(dx, dy));
      if (dragMoved > 4) suppressClick = true;
      pos[dragNode].x = nodeStart.x + dx / view.k;
      pos[dragNode].y = nodeStart.y + dy / view.k;
      refreshEdgeGeom(dragNode);
      draw();
      return;
    }
    if (panStart){
      var pdx = pt.x - panStart.x, pdy = pt.y - panStart.y;
      if (Math.hypot(pdx, pdy) > 4) suppressClick = true;
      view = clampView({ x: viewStart.x + pdx, y: viewStart.y + pdy,
                         k: viewStart.k },
                       layout, stageSize().w, stageSize().h);
      draw();
      return;
    }
    /* hover (mouse only: no buttons pressed) */
    if (e.pointerType === 'mouse' && e.buttons === 0){
      var w = toWorld(pt.x, pt.y);
      var hit = hitTestNode(visiblePos(), w, view.k, layout.core_r);
      var eHit = hit ? null : hitTestEdge(visibleEdges(), pos, w, view.k);
      var newHover = hit || null;
      var newEdge = eHit ? eHit.ref : null;
      if (newHover !== hoverId || newEdge !== hoverEdge){
        hoverId = newHover; hoverEdge = newEdge;
        if (hoverId) showPreview(hoverId, pt); else hidePreview();
        canvas.style.cursor = (hoverId || hoverEdge) ? 'pointer' : 'grab';
        draw();
      }
    }
  });
  function endPointer(e){
    var wasPinch = !!pinch;
    delete pointers[e.pointerId];
    if (Object.keys(pointers).length < 2) pinch = null;
    if (wasPinch){ dragNode = null; panStart = null; return; }
    if (dragNode){
      if (!suppressClick) selectNode(dragNode);
      dragNode = null;
      return;
    }
    if (panStart){
      panStart = null;
      if (!suppressClick){
        var pt = pointerPos(e);
        var w = toWorld(pt.x, pt.y);
        var eHit = hitTestEdge(visibleEdges(), pos, w, view.k);
        if (eHit){ selectedId = null; draw(); cb.selectEdge(eHit.ref); }
        else clearSelection();
      }
    }
  }
  canvas.addEventListener('pointerup', endPointer);
  canvas.addEventListener('pointercancel', function(e){
    delete pointers[e.pointerId];
    pinch = null; dragNode = null; panStart = null;
  });
  canvas.addEventListener('pointerleave', function(){
    hoverId = null; hoverEdge = null; hidePreview(); draw();
  });
  canvas.addEventListener('wheel', function(e){
    e.preventDefault();
    var pt = pointerPos(e);
    var f = Math.exp(-e.deltaY * 0.0015);
    view = clampView(pinchView(view, view.k, pt, pt, f, kMin(), kMax()),
                     layout, stageSize().w, stageSize().h);
    draw();
  }, { passive: false });
  canvas.addEventListener('keydown', function(e){
    if (e.key === 'Escape') clearSelection();
  });
  document.addEventListener('keydown', function(e){
    if (e.key === 'Escape' && (selectedId || hoverEdge)) clearSelection();
  });
}

/* ---------------- init ---------------- */
function init(){
  stage = document.getElementById('graph-stage');
  canvas = document.getElementById('graph-canvas');
  if (!stage || !canvas || !LAYOUT) return;
  ctx = canvas.getContext('2d');
  mirrorEl = document.getElementById('graph-mirror');
  pinEl = document.getElementById('pin-path');
  previewEl = document.getElementById('graph-preview');
  loadLayout();
  initPointer();
  var zi = document.getElementById('zoom-in');
  var zo = document.getElementById('zoom-out');
  var zr = document.getElementById('zoom-reset');
  if (zi) zi.addEventListener('click', function(){ zoomBy(1.25); });
  if (zo) zo.addEventListener('click', function(){ zoomBy(1 / 1.25); });
  if (zr) zr.addEventListener('click', resetView);
  var wasNarrow = narrow;
  window.addEventListener('resize', function(){
    if (isNarrow() !== wasNarrow){ wasNarrow = isNarrow(); loadLayout(); }
    else { view = clampView(view, layout, stageSize().w, stageSize().h); draw(); }
  });
}
window.MathnetGraph = { init: init, redraw: draw, zoomBy: zoomBy,
  resetView: resetView, focusNode: focusNode,
  applyVisibility: applyVisibility, setVisible: setVisible,
  pinPath: pinPath, closePinPath: closePinPath, cones: cones,
  selectNode: selectNode, clearSelection: clearSelection,
  pure: PURE };
if (document.readyState === 'loading'){
  document.addEventListener('DOMContentLoaded', init);
} else { init(); }
})();
````

### 6.11 model/graph_wiring.js (new — filters/search/inspector wiring)

````javascript
/* MATHNET graph wiring (Cycle 20): connects graph_v2.js
 * (window.MathnetGraph) to the inspector, filters, search,
 * chain banner and edge panel. Globals from the generator:
 * PROOFS, CONCEPTS, EDGES (objects, model direction),
 * LAYOUT, NODES; from detail_v20.js: renderInspector;
 * from query_engine.js: searchTheorems. */
"use strict";

var selectedId = null;

function proofById(id) {
  for (var i = 0; i < PROOFS.length; i++)
    if (PROOFS[i].id === id) return PROOFS[i];
  return null;
}
function conceptById(id) {
  for (var i = 0; i < CONCEPTS.length; i++)
    if (CONCEPTS[i].id === id) return CONCEPTS[i];
  return null;
}
function graphNodeTitle(id) {
  var p = proofById(id);
  if (p) return p.title.split(" — ")[0];
  var c = conceptById(id);
  return c ? c.label : id;
}

function renderGraph() {
  if (window.MathnetGraph) MathnetGraph.redraw();
}

function updateChainBanner() {
  var banner = document.getElementById('chain-banner');
  var text = document.getElementById('chain-banner-text');
  var pinBtn = document.getElementById('pin-tree');
  if (!banner) return;
  if (selectedId) {
    text.textContent = 'Highlighting ' + graphNodeTitle(selectedId) +
      ' — bright cone: what it rests on; pale cone: what rests ' +
      'on it.';
    banner.classList.remove('hidden');
    if (pinBtn) pinBtn.disabled = false;
  } else {
    banner.classList.add('hidden');
    if (pinBtn) pinBtn.disabled = true;
  }
}

window.onSelectNode = function (id) {
  selectedId = id;
  document.getElementById('edge-info').classList.add('hidden');
  var p = proofById(id);
  if (p) renderInspector(p);
  else renderConceptInspector(conceptById(id));
  updateChainBanner();
};

window.onSelectEdge = function (edge) {
  selectedId = null;
  var box = document.getElementById('edge-info');
  document.getElementById('ei-title').textContent =
    graphNodeTitle(edge.from) + ' → ' + graphNodeTitle(edge.to);
  document.getElementById('ei-rel').textContent =
    'Relationship: ' + edge.label +
    (edge.relationship && edge.relationship !== edge.label
      ? ' (' + edge.relationship + ')' : '');
  document.getElementById('ei-src').textContent =
    'Recorded in: ' + (edge.sourceTitle || 'the model');
  box.classList.remove('hidden');
  updateChainBanner();
};

window.onClear = function () {
  selectedId = null;
  document.getElementById('edge-info').classList.add('hidden');
  renderInspector(null);
  updateChainBanner();
};

window.onHover = function (id) {
  if (!id) return;
  var p = proofById(id);
  var title = document.getElementById('npv-title');
  var plain = document.getElementById('npv-plain');
  var count = document.getElementById('npv-count');
  if (!title) return;
  if (p) {
    title.textContent = p.title.split(" — ")[0];
    plain.textContent = p.plain;
    count.textContent = p.proofCount + ' proof record' +
      (p.proofCount === 1 ? '' : 's') + ' · Evidence ' +
      p.strength + '/100 · Depth ' + p.depth + ' of 6';
  } else {
    var c = conceptById(id);
    title.textContent = c ? c.label : id;
    plain.textContent = c ? (c.definition || c.sub || '') : '';
    count.textContent = 'Supporting idea';
  }
};

function renderConceptInspector(c) {
  var panel = document.getElementById('inspector');
  if (!panel || !c) { renderInspector(null); return; }
  var usedBy = EDGES.filter(function (e) { return e.to === c.id; })
    .map(function (e) {
      return '<button class="chip" data-goto="' + e.from + '">' +
        escHTML(graphNodeTitle(e.from)) + '<span class="chip-rel">' +
        escHTML(e.label) + '</span></button>';
    }).join("");
  panel.innerHTML = '<p class="field">Supporting idea · ' +
    escHTML(c.sub) + '</p><h3>' + escHTML(c.label) + '</h3>' +
    '<p>' + escHTML(c.definition || '') + '</p>' +
    (usedBy ? '<h4 class="sub-block">Used by</h4>' +
      '<div class="chips">' + usedBy + '</div>' : '');
  panel.querySelectorAll('[data-goto]').forEach(function (b) {
    b.addEventListener('click', function () {
      openDetail(b.getAttribute('data-goto'), 'graph');
    });
  });
}

/* ---------- filters + search ---------- */
function visibleTheorems() {
  var fField = document.getElementById('filter-field').value;
  var fTech = document.getElementById('filter-technique').value;
  var fStr = document.getElementById('filter-strength').value;
  var fFormal = document.getElementById('filter-formal').value;
  var fDepth = document.getElementById('filter-depth').value;
  return PROOFS.filter(function (p) {
    if (fField !== 'all' && p.field !== fField) return false;
    if (fTech !== 'all' && p.techniqueBucket !== fTech)
      return false;
    if (fStr === 'ge60' && p.strength < 60) return false;
    if (fStr === 'ge75' && p.strength < 75) return false;
    if (fStr === 'ge90' && p.strength < 90) return false;
    if (fStr === 'hasl5' && p.layers.L5.status !== 'present')
      return false;
    if (fStr === 'hasl4' && p.layers.L4.status !== 'present')
      return false;
    if (fFormal === 'lean' && p.checkTag !== 'lean')
      return false;
    if (fFormal === 'zeroaxiom' &&
        !(p.formal && p.formal.axioms.length === 0)) return false;
    if (fFormal === 'queued' && p.checkTag === 'lean')
      return false;
    if (fDepth === 'd1' && p.foundationalDepth !== 1)
      return false;
    if (fDepth === 'd2' && p.foundationalDepth !== 2)
      return false;
    if (fDepth === 'd3p' && p.foundationalDepth < 3)
      return false;
    return true;
  });
}

function applyFilters() {
  var vis = visibleTheorems();
  var ids = vis.map(function (p) { return p.id; });
  var set = {};
  ids.forEach(function (id) { set[id] = true; });
  EDGES.forEach(function (e) {
    if (set[e.from] && conceptById(e.to)) set[e.to] = true;
  });
  if (window.MathnetGraph)
    MathnetGraph.applyVisibility(Object.keys(set));
  var count = document.getElementById('graph-count');
  if (count)
    count.textContent = 'Showing ' + vis.length + ' of ' +
      PROOFS.length + ' theorems';
}

['filter-field', 'filter-technique', 'filter-strength',
 'filter-formal', 'filter-depth'].forEach(function (fid) {
  var el = document.getElementById(fid);
  if (el) el.addEventListener('change', applyFilters);
});

var _searchEl = document.getElementById('graph-search');
if (_searchEl) {
  _searchEl.addEventListener('keydown', function (e) {
    if (e.key !== 'Enter') return;
    var hits = searchTheorems(
      { proofs: PROOFS, edges: EDGES, concepts: CONCEPTS,
        targetQueue: TARGET_QUEUE }, _searchEl.value);
    if (hits.length && window.MathnetGraph)
      MathnetGraph.focusNode(hits[0].id);
  });
}

var _clearBtn = document.getElementById('chain-clear');
if (_clearBtn) _clearBtn.addEventListener('click', function () {
  if (window.MathnetGraph) MathnetGraph.clearSelection();
});

var _pinBtn = document.getElementById('pin-tree');
if (_pinBtn) _pinBtn.addEventListener('click', function () {
  if (selectedId && window.MathnetGraph)
    MathnetGraph.pinPath(selectedId);
});

renderInspector(null);
applyFilters();
````

### 6.12 model/detail_v20.js (new — 7-tab inspector, Levels 0–4 rendering)

````javascript
/* MATHNET Cycle 20 detail + inspector rendering.
 *
 * Replaces the template's openDetail body and the Universe side
 * panel. Preserves every Cycle 19 contract: builds-on/used-by
 * chips (data-goto), formal block + Copy, clickable ancestry,
 * hash deep-linking (setHash('#proof='+id)), return-scroll
 * recording (keepReturnScroll), dynamic back label, escHTML on
 * model text that is not authored markup.
 *
 * New in Cycle 20: 7-tab inspector (Gemini audit Part 2(b)2),
 * Proof Journey Levels 0-4 with step-by-step toggle (full proof
 * is the default — steps are never hidden unless the reader asks),
 * 6-layer Evidence Trail + Evidence Strength + gate state,
 * View-in-Lean links, Computational Verification (L5), Challenge
 * Log (L6) with contribution entry points, exact-maths widgets.
 *
 * Pure HTML-string builders (Node-testable) + mount/wiring
 * functions. Globals provided by the generator/template: PROOFS,
 * EDGES, CONCEPTS, badgeHTML, statusClass, statusWord, escHTML,
 * copyText, setHash, showView, GraphV2 (graph_v2.js), WIDGETS
 * (widgets.js pure functions are inlined under those names).
 */
"use strict";

var LAYER_META = [
  ["L1", "L1 — Classical / literature proof", 20],
  ["L2", "L2 — Structured modern proof", 15],
  ["L3", "L3 — Machine formal verification (Lean)", 25],
  ["L4", "L4 — Independent re-verification", 20],
  ["L5", "L5 — Computational instance checks", 10],
  ["L6", "L6 — Community challenge log", 10]
];
var LEVEL_NAMES = ["Level 0 — Intuition", "Level 1 — Informal proof",
  "Level 2 — Rigorous proof", "Level 3 — Formal statement",
  "Level 4 — Lean code"];

function layerStatusChip(status) {
  if (status === "present")
    return '<span class="status ok">Present</span>';
  if (status === "not_applicable")
    return '<span class="status na">Not applicable</span>';
  return '<span class="status no">Absent</span>';
}

function strengthBar(p) {
  return '<div class="strength"><div class="strength-head">' +
    '<span>Evidence Strength</span><b>' + p.strength + '/100</b></div>' +
    '<div class="strength-track"><div class="strength-fill" style="width:' +
    p.strength + '%"></div></div>' +
    '<p class="strength-sub">Layer Depth ' + p.depth + ' of 6 · ' +
    (p.gate === "ESTABLISHED"
      ? "Established gate passed (L1 + L2 + L3 present, no open challenges)."
      : p.gate === "UNDER_CHALLENGE"
        ? "Under challenge — an open critical challenge is on record."
        : "Established gate not met: " + escHTML(p.gateReason) + ".") +
    '</p></div>';
}

function evidenceTrailHTML(p) {
  var rows = LAYER_META.map(function (lm) {
    var key = lm[0], L = p.layers[key] || {};
    var extra = "";
    if (key === "L1") {
      extra = '<p class="layer-extra">Independent parties: ' +
        escHTML((L.parties || []).join(", ")) + '.' +
        (L.peerReviewed
          ? ' <span class="sub-badge">Includes a peer-reviewed source</span>'
          : '') + '</p>';
    }
    if (key === "L4" && L.status !== "present") {
      extra = '<p class="layer-extra"><button class="btn ghost small" ' +
        'data-contribute="verify" data-target="' + p.mnId +
        '">Offer independent verification</button></p>';
    }
    if (key === "L6") {
      extra = '<p class="layer-extra">' +
        (L.reviews || 0) + ' independent human review(s) · ' +
        (L.challenges || 0) + ' open critical challenge(s). ' +
        '<button class="btn ghost small" data-contribute="challenge" ' +
        'data-target="' + p.mnId + '">Challenge this proof</button></p>';
    }
    return '<tr><td class="dim-name">' + lm[1] +
      '<span class="layer-weight">' + lm[2] + ' pts</span></td>' +
      '<td>' + layerStatusChip(L.status) + '</td>' +
      '<td class="note">' + escHTML(L.note || "") + extra +
      '</td></tr>';
  }).join("");
  var vrf = (p.vrfHistory || []).map(function (v) {
    return '<li><code>' + v.id + '</code> — ' + escHTML(v.result) +
      ', ' + escHTML(v.when) + ' (' + v.duration + ')</li>';
  }).join("");
  return strengthBar(p) +
    '<table class="evidence"><thead><tr><th>Evidence layer</th>' +
    '<th>Status</th><th>What the record actually shows</th></tr>' +
    '</thead><tbody>' + rows + '</tbody></table>' +
    (vrf ? '<h4 class="sub-block">Verification run history</h4>' +
      '<ul class="vrf-list">' + vrf + '</ul>' : '');
}

function formalHTML(p) {
  if (!p.formal) return '<p class="empty-note">No formal proof ' +
    'is on record for this theorem yet.</p>';
  var f = p.formal;
  var axioms = f.axioms.length
    ? f.axioms.map(function (a) { return '<code>' + escHTML(a) + '</code>'; }).join(", ")
    : '<strong>none — zero-axiom (constructive)</strong>';
  return '<div class="formal-lean"><span class="flabel">Formal statement (Lean / Mathlib)</span>' +
    '<pre id="formal-src-' + p.id + '">' + escHTML(f.leanSource) + '</pre>' +
    '<button class="copy-btn" data-copy-src="' + p.id + '">Copy Lean statement</button>' +
    '<p class="formal-src">Mathlib declaration <code>' + escHTML(f.declaration) +
    '</code> · ' + escHTML(f.file) + ':' + f.line + '</p>' +
    '<p class="formal-src">Axioms used: ' + axioms + '</p>' +
    '<p class="formal-links">' +
    '<a href="' + f.githubUrl + '" target="_blank" rel="noopener">View in Lean (pinned source)</a> · ' +
    '<a href="' + f.docsUrl + '" target="_blank" rel="noopener">Mathlib documentation</a> · ' +
    '<button class="tl-link" data-goto-view="lean">Lean Centre entry</button></p>' +
    '<p class="formal-boundary">Type-checked locally against Mathlib ' +
    'v4.36.0 pre-built .olean cache, upstream proofs not recompiled ' +
    'from source.</p></div>' + formalAltHTML(p);
}

function formalAltHTML(p) {
  return (p.formalAlt || []).map(function (a) {
    var ax = a.axioms.length
      ? a.axioms.map(function (x) {
          return '<code>' + escHTML(x) + '</code>'; }).join(", ")
      : '<strong>none — zero-axiom (constructive)</strong>';
    return '<div class="formal-lean alt-formal">' +
      '<span class="flabel">Alternative formalisation of the ' +
      'same proof (' + escHTML(a.id) + ')</span>' +
      '<pre>' + escHTML(a.leanSource) + '</pre>' +
      '<p class="formal-src">Mathlib declaration <code>' +
      escHTML(a.declaration) + '</code> · ' + escHTML(a.file) +
      ':' + a.line + '</p>' +
      '<p class="formal-src">Axioms used: ' + ax + '</p>' +
      '<p class="formal-links">' +
      '<a href="' + a.githubUrl + '" target="_blank" ' +
      'rel="noopener">View in Lean (pinned source)</a> · ' +
      '<a href="' + a.docsUrl + '" target="_blank" ' +
      'rel="noopener">Mathlib documentation</a></p></div>';
  }).join("");
}

function levelHTML(p, k, stepMode, revealed) {
  var lv = (p.levels || {})[String(k)];
  if (!lv) {
    return '<p class="empty-note">Level ' + k + ' is not yet ' +
      'authored for this theorem. The recorded proof is shown at ' +
      'Level 2.</p>';
  }
  var objs = (lv.objectives || []).map(function (o) {
    return '<li>' + escHTML(o) + '</li>';
  }).join("");
  var steps = (lv.steps || []).map(function (s, i) {
    var hidden = stepMode && i >= revealed;
    return '<li class="lvl-step' + (hidden ? ' lvl-hidden' : '') + '">' +
      '<strong>' + escHTML(s.title) + '</strong> ' + s.body +
      (s.why ? '<span class="lvl-why">Why this step? ' + s.why + '</span>' : '') +
      '</li>';
  }).join("");
  var nextBtn = (stepMode && revealed < (lv.steps || []).length)
    ? '<button class="btn ghost small" data-step-next>Show next step (' +
      revealed + ' of ' + (lv.steps || []).length + ' shown)</button>'
    : '';
  return (objs ? '<h4 class="sub-block">Learning objectives</h4><ul class="lvl-objs">' + objs + '</ul>' : '') +
    '<ol class="proof-steps lvl-steps">' + steps + '</ol>' + nextBtn +
    (lv.misconceptions
      ? '<div class="callout"><strong>Common misconception:</strong> ' +
        lv.misconceptions + '</div>' : '') +
    (lv.provenance
      ? '<p class="lvl-prov">Content provenance: ' + escHTML(lv.provenance) + '</p>' : '');
}

function journeyHTML(p, state) {
  var btns = [0, 1, 2, 3, 4].map(function (k) {
    return '<button class="lvl-btn' + (state.level === k ? ' active' : '') +
      '" data-level="' + k + '" aria-pressed="' +
      (state.level === k) + '">' + k + '</button>';
  }).join("");
  return '<div class="journey-controls">' +
    '<span class="journey-label">Proof Journey level:</span>' +
    '<div class="lvl-btns" role="group" aria-label="Proof Journey level">' +
    btns + '</div>' +
    '<span class="lvl-name">' + LEVEL_NAMES[state.level] + '</span>' +
    '<label class="step-toggle"><input type="checkbox" data-step-mode' +
    (state.stepMode ? ' checked' : '') +
    '> Step-by-step (reveal one step at a time)</label></div>' +
    '<div class="journey-body">' +
    levelHTML(p, state.level, state.stepMode, state.revealed) + '</div>';
}

function chipHTML(c) {
  var inner = escHTML(c.title) + '<span class="chip-rel">' +
    escHTML(c.rel) + '</span>';
  return c.concept
    ? '<span class="chip concept">' + inner + '</span>'
    : '<button class="chip" data-goto="' + c.id + '">' + inner + '</button>';
}

function ancestryHTML(p) {
  var logical = p.logical.map(function (s) {
    var title = escHTML(s[0]);
    if (s[1] === "theorem" && s[3] && s[3] !== p.id)
      title = '<button class="tl-link" data-goto="' + s[3] + '">' +
        escHTML(s[0]) + '</button>';
    return '<li class="' + (s[1] === "concept" ? "concept" : "") +
      '"><div class="tl-title">' + title + '</div>' +
      '<div class="tl-desc">' + escHTML(s[2]) + '</div></li>';
  }).join("");
  return '<p class="depth-line">Foundational depth: <b>' +
    p.foundationalDepth + '</b> (longest prerequisite chain below ' +
    'this theorem; concepts sit at depth 0).</p>' +
    (p.buildsOn.length
      ? '<h4 class="sub-block">Builds on</h4><div class="chips">' +
        p.buildsOn.map(chipHTML).join("") + '</div>' : '') +
    (p.usedBy.length
      ? '<h4 class="sub-block">Used by</h4><div class="chips">' +
        p.usedBy.map(chipHTML).join("") + '</div>' : '') +
    '<p><button class="btn ghost small" data-pin-path="' + p.id +
    '">Pin proof tree</button></p>' +
    '<div class="timeline"><h4>Logical dependency order</h4>' +
    '<p class="t-sub">What this proof rests on, in the order the ' +
    'argument needs it.</p><ul class="tl-list">' + logical +
    '</ul></div>';
}

function historyHTML(p) {
  var historical = p.historical.map(function (s) {
    return '<li><div class="tl-when">' + escHTML(s[0]) + '</div>' +
      '<div class="tl-title">' + escHTML(s[1]) + '</div>' +
      '<div class="tl-desc">' + escHTML(s[2]) + '</div></li>';
  }).join("");
  var srcs = (p.sources || []).map(function (s) {
    return '<li><code>' + s.id + '</code> ' +
      (s.url ? '<a href="' + s.url + '" target="_blank" rel="noopener">' +
        escHTML(s.title) + '</a>' : escHTML(s.title)) +
      ' <span class="src-party">(' + escHTML(s.party) + ')' +
      (s.peerReviewed ? ' · peer-reviewed' : '') + '</span></li>';
  }).join("");
  return '<dl class="kv"><dt>Author</dt><dd>' + escHTML(p.author) +
    '</dd><dt>Date</dt><dd>' + escHTML(p.when) + '</dd>' +
    '<dt>Primary source</dt><dd><strong>' + escHTML(p.source) +
    '</strong></dd></dl>' +
    '<div class="timeline"><h4>Historical discovery order</h4>' +
    '<p class="t-sub">When things were actually established, as ' +
    'far as the record can trace. Unknown stays unknown.</p>' +
    '<ul class="tl-list">' + historical + '</ul></div>' +
    (srcs ? '<h4 class="sub-block">Sources on record</h4>' +
      '<ul class="src-list">' + srcs + '</ul>' : '');
}

function computationHTML(p) {
  var c = p.compCheck || {};
  if (c.status === "not_applicable") {
    return '<p class="empty-note">' + escHTML(c.note || "") + '</p>';
  }
  if (c.status !== "pass") {
    return '<p class="empty-note">No passing computational check ' +
      'run is on record for this theorem.</p>';
  }
  return '<p><strong>' + escHTML(c.summary) + '</strong></p>' +
    '<p>' + escHTML(c.detail) + '</p>' +
    '<p class="comp-honesty">' + escHTML(c.honesty) + '</p>' +
    '<p class="comp-meta">Script <code>model/run_comp_checks.py</code> ' +
    '(SHA-256 ' + escHTML(c.scriptShaShort) + '…) · run ' +
    escHTML(c.runUtc) + '. Instance testing checks concrete ' +
    'cases — it supports the proof, it is not itself a proof.</p>';
}

function plainHTML(p) {
  return '<div class="formal"><span class="flabel">The statement</span>' +
    p.statement + '</div>' +
    '<div class="prose"><p>' + escHTML(p.plain) + '</p></div>' +
    '<dl class="kv"><dt>Technique</dt><dd>' + escHTML(p.technique) +
    '</dd><dt>Technique family</dt><dd>' + escHTML(p.techniqueBucket) +
    '</dd><dt>Area</dt><dd>' + escHTML(p.field) + '</dd>' +
    '<dt>Journey level</dt><dd>' + p.level + '</dd></dl>';
}

var INSPECTOR_TABS = [
  ["plain", "Plain English"], ["proof", "Structured Proof"],
  ["formal", "Formal"], ["evidence", "Evidence"],
  ["ancestry", "Ancestry"], ["computation", "Computation"],
  ["history", "History"]
];

function inspectorHTML(p, state) {
  var tabs = INSPECTOR_TABS.map(function (t) {
    return '<button class="insp-tab' +
      (state.tab === t[0] ? ' active' : '') + '" role="tab" ' +
      'aria-selected="' + (state.tab === t[0]) + '" data-insp-tab="' +
      t[0] + '">' + t[1] + '</button>';
  }).join("");
  var body = "";
  if (state.tab === "plain") body = plainHTML(p);
  else if (state.tab === "proof") body = journeyHTML(p, state);
  else if (state.tab === "formal") body = formalHTML(p);
  else if (state.tab === "evidence") body = evidenceTrailHTML(p);
  else if (state.tab === "ancestry") body = ancestryHTML(p);
  else if (state.tab === "computation") body = computationHTML(p);
  else if (state.tab === "history") body = historyHTML(p);
  return '<p class="field">' + p.mnId + ' · ' + escHTML(p.field) +
    ' · Level ' + p.level + '</p>' +
    '<h3>' + escHTML(p.title.split(" — ")[0]) + '</h3>' +
    '<div class="badges">' + badgeHTML(p) + '</div>' +
    '<div class="insp-tabs" role="tablist">' + tabs + '</div>' +
    '<div class="insp-body">' + body + '</div>' +
    '<div class="spacer"></div>' +
    '<button class="btn" data-open-detail="' + p.id +
    '">Open full proof page →</button>';
}

function detailHTML(p, state) {
  var backLabel = detailOrigin === 'graph' ? '← Back to Graph'
    : (detailOrigin === 'journey' ? '← Back to Proof Journey'
      : '← Back to Explore');
  var alts = p.alternatives.length ? p.alternatives.map(function (a) {
    return '<div class="alt-card"><h4>' + escHTML(a.name) + '</h4><p>' +
      escHTML(a.desc) + '</p>' +
      '<h3 class="block" style="margin:12px 0 6px">Its own ancestry — logical order</h3>' +
      '<div class="mini-tl">' + escHTML(a.ancestry) + '</div>' +
      '<h3 class="block" style="margin:14px 0 6px">Its own evidence</h3>' +
      '<p style="margin:0">' + escHTML(a.evidenceNote) + '</p></div>';
  }).join("") : '<div class="empty-note">No alternative proof is ' +
    'recorded for this result in this collection. That is shown ' +
    'honestly rather than filled in — if a traceable alternative ' +
    'is added later, it will get its own ancestry and evidence, ' +
    'like the others.</div>';
  var widget = p.widget
    ? '<h3 class="block">Try it — interactive check</h3>' +
      '<div class="widget" id="widget-' + p.widget + '"></div>'
    : '';
  return '<button class="back-link" id="back-btn">' + backLabel + '</button>' +
    '<div class="detail-head">' +
    '<p class="field" style="font-family:var(--mono);font-size:.72rem;letter-spacing:.16em;text-transform:uppercase;color:var(--teal)">' +
    p.mnId + ' · ' + escHTML(p.field) + ' · Proof Journey Level ' +
    p.level + ' · Evidence ' + p.strength + '/100</p>' +
    '<h2>' + escHTML(p.title) + '</h2>' +
    '<div class="badges">' + badgeHTML(p) + '</div></div>' +
    '<h3 class="block">In plain English</h3>' + plainHTML(p) +
    '<h3 class="block">Proof Journey — five levels</h3>' +
    journeyHTML(p, state) +
    '<h3 class="block">Common mistake</h3><div class="callout">' +
    p.mistakes + '</div>' + widget +
    '<h3 class="block">Evidence trail — six layers, never merged</h3>' +
    evidenceTrailHTML(p) +
    '<h3 class="block">Formal statement &amp; Lean</h3>' + formalHTML(p) +
    '<h3 class="block">Computational verification (L5)</h3>' +
    computationHTML(p) +
    '<h3 class="block">Ancestry &amp; descendants</h3>' + ancestryHTML(p) +
    '<h3 class="block">AI contribution — three different things, scored separately</h3>' +
    '<div class="grid-2"><div class="prose">' +
    '<p><strong>AI discovery</strong> (genuinely helping establish a previously unknown result):<br>' +
    escHTML(p.aiDetail.discovery) + '</p>' +
    '<p><strong>AI formalisation</strong> (translating an existing result into a formal system):<br>' +
    escHTML(p.aiDetail.formalisation) + '</p>' +
    '<p><strong>AI verification</strong> (independently checking an existing result):<br>' +
    escHTML(p.aiDetail.verification) + '</p></div>' +
    '<div class="prose"><p>These are fundamentally different achievements. A tick in one column says nothing about the others — which is exactly why MATHNET refuses to roll them into a single “AI involved” label.</p></div></div>' +
    '<h3 class="block">Historical notes &amp; sources</h3>' + historyHTML(p) +
    '<h3 class="block">Alternative proofs — preserved, not picked over</h3>' +
    '<div class="prose" style="max-width:760px"><p>There is no single “official” route to a theorem. Each alternative below keeps its <strong>own</strong> ancestry and its <strong>own</strong> evidence, so you can compare the different roads to the same truth.</p></div>' +
    alts;
}

/* ---------- state + wiring ---------- */
var detailState = { level: 2, stepMode: false, revealed: 99 };
var inspectorState = { tab: "plain", level: 0, stepMode: false,
  revealed: 99 };
var inspectorId = null;

function wireJourney(container, p, state, rerender) {
  container.querySelectorAll('[data-level]').forEach(function (b) {
    b.addEventListener('click', function () {
      state.level = parseInt(b.getAttribute('data-level'), 10);
      state.revealed = state.stepMode ? 1 : 99;
      rerender();
    });
  });
  var sm = container.querySelector('[data-step-mode]');
  if (sm) sm.addEventListener('change', function () {
    state.stepMode = sm.checked;
    state.revealed = sm.checked ? 1 : 99;
    rerender();
  });
  var nx = container.querySelector('[data-step-next]');
  if (nx) nx.addEventListener('click', function () {
    state.revealed += 1; rerender();
  });
}

function wireCommon(container, p) {
  container.querySelectorAll('[data-goto]').forEach(function (b) {
    b.addEventListener('click', function () {
      keepReturnScroll = true;
      openDetail(b.getAttribute('data-goto'), detailOrigin);
    });
  });
  container.querySelectorAll('[data-copy-src]').forEach(function (b) {
    b.addEventListener('click', function () {
      copyText(p.formal.leanSource, b);
    });
  });
  container.querySelectorAll('[data-pin-path]').forEach(function (b) {
    b.addEventListener('click', function () {
      showView('universe');
      if (window.MathnetGraph) MathnetGraph.pinPath(p.id);
      var stage = document.getElementById('graph-stage');
      if (stage) stage.scrollIntoView({ block: 'center' });
    });
  });
  container.querySelectorAll('[data-goto-view]').forEach(function (b) {
    b.addEventListener('click', function () {
      showView(b.getAttribute('data-goto-view'));
    });
  });
  container.querySelectorAll('[data-contribute]').forEach(function (b) {
    b.addEventListener('click', function () {
      showView('contribute');
      var el = document.getElementById(
        'contrib-' + b.getAttribute('data-contribute'));
      if (el) el.scrollIntoView({ block: 'start' });
    });
  });
}

function renderInspector(p) {
  inspectorId = p ? p.id : null;
  var panel = document.getElementById('inspector');
  if (!panel) return;
  if (!p) {
    panel.innerHTML = '<p class="field">Select a node</p>' +
      '<h3>Tap any glowing node</h3>' +
      '<p>The inspector will show the result in plain English, ' +
      'its proof at five levels, its six-layer evidence trail, ' +
      'and its ancestry — every claim traced to a record.</p>';
    return;
  }
  panel.innerHTML = inspectorHTML(p, inspectorState);
  panel.querySelectorAll('[data-insp-tab]').forEach(function (b) {
    b.addEventListener('click', function () {
      inspectorState.tab = b.getAttribute('data-insp-tab');
      renderInspector(p);
    });
  });
  var open = panel.querySelector('[data-open-detail]');
  if (open) open.addEventListener('click', function () {
    openDetail(p.id, 'graph');
  });
  wireJourney(panel, p, inspectorState, function () {
    renderInspector(p);
  });
  wireCommon(panel, p);
}

function openDetail(id, origin) {
  detailOrigin = origin || 'explore';
  var p = null;
  PROOFS.forEach(function (x) { if (x.id === id) p = x; });
  if (!p) return;
  selectedId = id;
  if (window.MathnetGraph) MathnetGraph.selectNode(id);
  if (!keepReturnScroll) detailReturnScroll = window.scrollY;
  keepReturnScroll = false;
  detailState = { level: 2, stepMode: false, revealed: 99 };
  var view = document.getElementById('view-detail');
  function render() {
    view.innerHTML = detailHTML(p, detailState);
    document.getElementById('back-btn').addEventListener('click',
      function () { backFromDetail = true; showView(detailOrigin); });
    wireJourney(view, p, detailState, render);
    wireCommon(view, p);
    if (p.widget) mountWidget(p.widget);
  }
  render();
  showView('detail');
  setHash('#proof=' + id);
  window.scrollTo({ top: 0 });
}

/* ---------- widgets (exact maths via widgets.js) ---------- */
function mountWidget(kind) {
  var el = document.getElementById('widget-' + kind);
  if (!el) return;
  if (kind === 'geom') mountGeomWidget(el);
  else if (kind === 'cantor') mountCantorWidget(el);
  else if (kind === 'sieve') mountSieveWidget(el);
}

function mountGeomWidget(el) {
  var ratios = [[1, 2], [1, 3], [2, 3], [-1, 2], [3, 4]];
  el.innerHTML = '<p class="widget-note">Partial sums of ' +
    '1 + r + r² + … computed with exact fractions. The closed ' +
    'form (1 − rⁿ)/(1 − r) gives the identical fraction — the ' +
    'theorem, checked live.</p>' +
    '<label>Ratio r <select id="gw-r">' +
    ratios.map(function (r, i) {
      return '<option value="' + i + '">' + r[0] + '/' + r[1] + '</option>';
    }).join("") + '</select></label>' +
    '<label>Terms n <input type="range" id="gw-n" min="1" max="20" value="5">' +
    '<span id="gw-nv">5</span></label>' +
    '<div class="widget-out" id="gw-out"></div>';
  function update() {
    var r = ratios[parseInt(el.querySelector('#gw-r').value, 10)];
    var n = parseInt(el.querySelector('#gw-n').value, 10);
    el.querySelector('#gw-nv').textContent = n;
    var s = geomPartial(r[0], r[1], n);
    var lim = geomLimit(r[0], r[1]);
    el.querySelector('#gw-out').innerHTML =
      'S<sub>' + n + '</sub> = <strong>' + fracStr(s) + '</strong> ≈ ' +
      fracDecimal(s, 6) + ' (rounded) · limit 1/(1−r) = <strong>' +
      fracStr(lim) + '</strong>';
  }
  el.querySelector('#gw-r').addEventListener('change', update);
  el.querySelector('#gw-n').addEventListener('change', update);
  el.querySelector('#gw-n').addEventListener('input', update);
  update();
}

function mountCantorWidget(el) {
  var rows = ["010101", "110010", "001100", "101010", "000111", "111000"];
  el.innerHTML = '<p class="widget-note">Six binary strings. ' +
    'Click any bit to flip it. The highlighted diagonal builds a ' +
    'seventh string that differs from row i at position i — so it ' +
    'cannot be on the list, however the list is written.</p>' +
    '<div class="cantor-grid" id="cw-grid"></div>' +
    '<div class="widget-out" id="cw-out"></div>';
  function render() {
    var anti = antiDiagonal(rows);
    var g = el.querySelector('#cw-grid');
    g.innerHTML = rows.map(function (row, i) {
      return '<div class="cantor-row">' + row.split("").map(function (b, j) {
        return '<button class="bit' + (i === j ? ' diag' : '') +
          '" data-i="' + i + '" data-j="' + j + '">' + b + '</button>';
      }).join("") + '</div>';
    }).join("") +
      '<div class="cantor-row anti">' + anti.split("").map(function (b) {
        return '<span class="bit anti-bit">' + b + '</span>';
      }).join("") + '</div>';
    g.querySelectorAll('.bit[data-i]').forEach(function (btn) {
      btn.addEventListener('click', function () {
        var i = parseInt(btn.getAttribute('data-i'), 10);
        var j = parseInt(btn.getAttribute('data-j'), 10);
        var row = rows[i].split("");
        row[j] = row[j] === '1' ? '0' : '1';
        rows[i] = row.join("");
        render();
      });
    });
    el.querySelector('#cw-out').innerHTML = 'Anti-diagonal: <strong>' +
      anti + '</strong> — differs from row 1 at position 1, row 2 ' +
      'at position 2, … row 6 at position 6. No list of binary ' +
      'strings can be complete.';
  }
  render();
}

function mountSieveWidget(el) {
  el.innerHTML = '<p class="widget-note">The sieve of ' +
    'Eratosthenes, run live: cross out multiples of each prime ' +
    'and what survives is prime. π(N) counts the primes up to N.</p>' +
    '<label>N <input type="range" id="sw-n" min="30" max="200" step="10" value="100">' +
    '<span id="sw-nv">100</span></label>' +
    '<div class="sieve-grid" id="sw-grid"></div>' +
    '<div class="widget-out" id="sw-out"></div>';
  function update() {
    var n = parseInt(el.querySelector('#sw-n').value, 10);
    el.querySelector('#sw-nv').textContent = n;
    var isP = sieve(n);
    var cells = "";
    for (var i = 2; i <= n; i++)
      cells += '<span class="sieve-cell' + (isP[i] ? ' prime' : '') +
        '">' + i + '</span>';
    el.querySelector('#sw-grid').innerHTML = cells;
    el.querySelector('#sw-out').innerHTML = 'π(' + n + ') = <strong>' +
      piCount(n) + '</strong> primes up to ' + n + '.';
  }
  el.querySelector('#sw-n').addEventListener('input', update);
  update();
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = {
    evidenceTrailHTML: evidenceTrailHTML, formalHTML: formalHTML,
    levelHTML: levelHTML, journeyHTML: journeyHTML,
    ancestryHTML: ancestryHTML, historyHTML: historyHTML,
    computationHTML: computationHTML, plainHTML: plainHTML,
    inspectorHTML: inspectorHTML, detailHTML: detailHTML,
    strengthBar: strengthBar, LAYER_META: LAYER_META
  };
}
````

### 6.13 model/query_engine.js (new — deterministic graph-AI queries)

````javascript
/* MATHNET deterministic graph-AI query engine v1 (Cycle 20).
 *
 * 100% deterministic: every answer is computed from the embedded
 * model records (PROOFS, EDGES, CONCEPTS, TARGET_QUEUE). There is
 * no text generation — answers are assembled from record fields
 * and carry the record ids they derive from (citations). A query
 * outside the catalogue gets the plain refusal:
 *   "Not in the current MATHNET graph — MATHNET speaks only from
 *    verified model records."
 *
 * Query catalogue (Gemini Cycle 20 audit Part 2(e)):
 *   1. Explain <theorem> at level <0-4>
 *   2. Shortest path from <A> to <B>
 *   3. Most foundational results
 *   4. Weakest evidence trails
 *   5. Highest-value missing theorems
 *   6. Zero-axiom / constructive proofs
 *   7. Natural-language search (tokenised + synonym table)
 *
 * Pure functions only — the generator wires the DOM. Node tests:
 * cycle20-work/test_query_engine.js.
 */
"use strict";

var REFUSAL = "Not in the current MATHNET graph — MATHNET speaks " +
  "only from verified model records.";

var CATALOGUE = [
  "Explain <theorem> at level <0–4>",
  "Shortest path from <theorem A> to <theorem B>",
  "Most foundational results",
  "Weakest evidence trails",
  "Highest-value missing theorems",
  "Zero-axiom proofs",
  "Search: <words> (or just type words, e.g. \"diagonal\")"
];

/* Curated synonym phrases -> legacy theorem id. Deterministic and
 * finite: a phrase matches only if listed here or found in the
 * record text itself. */
var SYNONYMS = {
  "unique factorisation": "fta",
  "unique factorization": "fta",
  "prime building blocks": "fta",
  "prime fingerprint": "fta",
  "no largest prime": "primes",
  "infinitely many primes": "primes",
  "infinite primes": "primes",
  "diagonal": "cantor",
  "power set": "cantor",
  "irrational": "sqrt2",
  "square root of 2": "sqrt2",
  "square root of two": "sqrt2",
  "right angle": "pythagoras",
  "hypotenuse": "pythagoras",
  "angles in a triangle": "angle-sum",
  "triangle angles": "angle-sum",
  "geometric series": "geom-sum",
  "sum 1 to n": "sum",
  "first n numbers": "sum",
  "pigeonhole": "pigeonhole",
  "binomial": "binomial",
  "pascal": "binomial",
  "harmonic": "harmonic",
  "am-gm": "am-gm",
  "am gm": "am-gm",
  "arithmetic geometric mean": "am-gm",
  "intermediate value": "ivt",
  "bezout": "bezout",
  "bézout": "bezout",
  "euclid lemma": "euclid-lemma",
  "euclid's lemma": "euclid-lemma",
  "fermat little": "fermat",
  "fermat's little": "fermat"
};

function norm(s) {
  return String(s == null ? "" : s).toLowerCase()
    .replace(/[‘’]/g, "'").replace(/\s+/g, " ").trim();
}

function tokens(s) {
  return norm(s).split(/[^a-z0-9à-ÿ√]+/).filter(function (t) {
    return t.length > 1;
  });
}

function byId(data, id) {
  for (var i = 0; i < data.proofs.length; i++)
    if (data.proofs[i].id === id) return data.proofs[i];
  return null;
}

/* Match a free-text fragment to a theorem: exact legacy id,
 * MN id, synonym phrase, or title containment. Returns the proof
 * record or null. Deterministic: longest match wins, ties break
 * by model order. */
function matchTheorem(data, frag) {
  var f = norm(frag);
  if (!f) return null;
  var i, p;
  for (i = 0; i < data.proofs.length; i++) {
    p = data.proofs[i];
    if (f === p.id || f === norm(p.mnId)) return p;
  }
  var best = null, bestLen = -1;
  Object.keys(SYNONYMS).forEach(function (phrase) {
    if (f.indexOf(phrase) !== -1 && phrase.length > bestLen) {
      var hit = byId(data, SYNONYMS[phrase]);
      if (hit) { best = hit; bestLen = phrase.length; }
    }
  });
  if (best) return best;
  for (i = 0; i < data.proofs.length; i++) {
    p = data.proofs[i];
    var title = norm(p.title.split(" — ")[0]);
    if (f.indexOf(title) !== -1 && title.length > bestLen) {
      best = p; bestLen = title.length;
    }
  }
  if (best) return best;
  /* token overlap fallback: all title tokens present in fragment */
  for (i = 0; i < data.proofs.length; i++) {
    p = data.proofs[i];
    var tt = tokens(p.title.split(" — ")[0]);
    var ft = tokens(f);
    var all = tt.every(function (t) { return ft.indexOf(t) !== -1; });
    if (all && tt.length > 0) return p;
  }
  return null;
}

/* Adjacency from EDGES. Edge direction: from = dependent,
 * to = prerequisite (model convention). prereqsOf walks
 * from->to; dependentsOf walks to->from. */
function adjacency(data) {
  var prereqs = {}, dependents = {}, edgeByPair = {};
  data.proofs.forEach(function (p) {
    prereqs[p.id] = []; dependents[p.id] = [];
  });
  data.concepts.forEach(function (c) {
    prereqs[c.id] = []; dependents[c.id] = [];
  });
  data.edges.forEach(function (e) {
    if (prereqs[e.from]) prereqs[e.from].push(e.to);
    if (dependents[e.to]) dependents[e.to].push(e.from);
    edgeByPair[e.from + ">" + e.to] = e;
  });
  return { prereqs: prereqs, dependents: dependents,
           edgeByPair: edgeByPair };
}

function bfsPath(adj, start, goal, neighbours) {
  if (start === goal) return [start];
  var prev = {}, seen = {}, queue = [start];
  seen[start] = true;
  while (queue.length) {
    var cur = queue.shift();
    var ns = (neighbours[cur] || []).slice().sort();
    for (var i = 0; i < ns.length; i++) {
      var n = ns[i];
      if (seen[n]) continue;
      seen[n] = true; prev[n] = cur;
      if (n === goal) {
        var path = [goal], c = goal;
        while (prev[c]) { c = prev[c]; path.unshift(c); }
        return path;
      }
      queue.push(n);
    }
  }
  return null;
}

function closure(adj, start, neighbours) {
  var seen = {}, out = [], queue = (neighbours[start] || []).slice();
  queue.forEach(function (n) { seen[n] = true; });
  while (queue.length) {
    var cur = queue.shift();
    out.push(cur);
    (neighbours[cur] || []).forEach(function (n) {
      if (!seen[n]) { seen[n] = true; queue.push(n); }
    });
  }
  return out;
}

function nodeTitle(data, id) {
  var p = byId(data, id);
  if (p) return p.title.split(" — ")[0];
  for (var i = 0; i < data.concepts.length; i++)
    if (data.concepts[i].id === id) return data.concepts[i].label;
  return id;
}

function nodeCitation(data, id) {
  var p = byId(data, id);
  return p ? p.mnId : id;
}

/* --- Query 1: Explain <theorem> at level k --- */
function qExplain(data, frag, level) {
  var p = matchTheorem(data, frag);
  if (!p) return null;
  var lv = (p.levels || {})[String(level)];
  var lines = [], citations = [p.mnId];
  if (!lv) {
    lines.push("Level " + level + " is not yet authored for " +
      p.title.split(" — ")[0] + ". Showing the plain-English " +
      "summary and the recorded proof instead.");
    lines.push(p.plain);
    (p.proofSteps || []).forEach(function (s, i) {
      lines.push("Step " + (i + 1) + ": " + stripTags(s));
    });
    return { kind: "explain", title: p.title.split(" — ")[0] +
      " — level " + level + " (not yet authored)",
      lines: lines, links: [{ id: p.id, label: "Open proof page" }],
      citations: citations };
  }
  (lv.objectives || []).forEach(function (o) {
    lines.push("Objective: " + o);
  });
  (lv.steps || []).forEach(function (s, i) {
    lines.push((i + 1) + ". " + s.title + " — " + stripTags(s.body));
    if (s.why) lines.push("   Why: " + stripTags(s.why));
  });
  if (lv.misconceptions)
    lines.push("Common misconception: " + stripTags(lv.misconceptions));
  return { kind: "explain",
    title: p.title.split(" — ")[0] + " — Level " + level,
    lines: lines, links: [{ id: p.id, label: "Open proof page" }],
    citations: citations };
}

function stripTags(s) {
  return String(s == null ? "" : s).replace(/<[^>]+>/g, "");
}

/* --- Query 2: Shortest path from A to B --- */
function qPath(data, fragA, fragB) {
  var a = matchTheorem(data, fragA), b = matchTheorem(data, fragB);
  if (!a || !b) return null;
  var adj = adjacency(data);
  var lines = [], citations = [a.mnId, b.mnId];
  function describe(path, label, directed) {
    var parts = [];
    for (var i = 0; i < path.length; i++) {
      parts.push(nodeTitle(data, path[i]));
      if (i < path.length - 1) {
        var e = directed
          ? adj.edgeByPair[path[i] + ">" + path[i + 1]]
          : (adj.edgeByPair[path[i] + ">" + path[i + 1]] ||
             adj.edgeByPair[path[i + 1] + ">" + path[i]]);
        if (e) {
          parts.push("—[" + (e.label || e.relationship || e.rel) + "]→");
          if (e.depId) citations.push(e.depId);
        } else parts.push("—");
      }
    }
    lines.push(label + " (" + (path.length - 1) + " step" +
      (path.length - 1 === 1 ? "" : "s") + "): " + parts.join(" "));
  }
  var directed = bfsPath(adj, a.id, b.id, adj.prereqs);
  if (directed) {
    describe(directed, "Dependency path (each step is a recorded " +
      "prerequisite edge)", true);
  } else {
    var und = {};
    Object.keys(adj.prereqs).forEach(function (k) {
      und[k] = (adj.prereqs[k] || []).concat(adj.dependents[k] || []);
    });
    var upath = bfsPath(adj, a.id, b.id, und);
    if (upath) {
      lines.push("No directed dependency path from " +
        a.title.split(" — ")[0] + " down to " +
        b.title.split(" — ")[0] + " exists in the current model.");
      describe(upath, "Shortest connection ignoring direction",
        false);
    } else {
      lines.push("No dependency path connects " +
        a.title.split(" — ")[0] + " and " +
        b.title.split(" — ")[0] + " in the current model.");
    }
  }
  return { kind: "path",
    title: "Path: " + a.title.split(" — ")[0] + " → " +
      b.title.split(" — ")[0],
    lines: lines,
    links: [{ id: a.id, label: a.title.split(" — ")[0] },
            { id: b.id, label: b.title.split(" — ")[0] }],
    citations: citations };
}

/* --- Query 3: Most foundational results --- */
function qFoundational(data) {
  var adj = adjacency(data);
  var rows = data.proofs.map(function (p) {
    var deps = closure(adj, p.id, adj.dependents)
      .filter(function (id) { return !!byId(data, id); });
    return { p: p, n: deps.length, deps: deps };
  }).sort(function (x, y) {
    return y.n - x.n || (x.p.id < y.p.id ? -1 : 1);
  });
  var lines = rows.filter(function (r) { return r.n > 0; })
    .map(function (r) {
      return r.p.title.split(" — ")[0] + " — " + r.n +
        " theorem(s) rest on it (transitively): " +
        r.deps.map(function (id) { return nodeTitle(data, id); })
          .join(", ") + ".";
    });
  if (!lines.length)
    lines.push("No theorem in the current model has recorded " +
      "dependents yet.");
  return { kind: "foundational", title: "Most foundational results",
    lines: lines,
    links: rows.filter(function (r) { return r.n > 0; })
      .map(function (r) {
        return { id: r.p.id, label: r.p.title.split(" — ")[0] };
      }),
    citations: rows.map(function (r) { return r.p.mnId; }) };
}

/* --- Query 4: Weakest evidence trails --- */
var LAYER_NAMES = {
  L1: "L1 classical/literature proof",
  L2: "L2 structured modern proof",
  L3: "L3 Lean formal verification",
  L4: "L4 independent re-verification",
  L5: "L5 computational instance checks",
  L6: "L6 community challenge log"
};

function qWeakest(data) {
  var rows = data.proofs.map(function (p) {
    var missing = [];
    ["L1", "L2", "L3", "L4", "L5", "L6"].forEach(function (k) {
      var raw = (p.layers || {})[k];
      var st = raw && typeof raw === "object" ? raw.status : raw;
      if (st === "absent") missing.push(LAYER_NAMES[k]);
      else if (st === "not_applicable")
        missing.push(LAYER_NAMES[k] + " (not applicable)");
    });
    return { p: p, missing: missing };
  }).sort(function (x, y) {
    return (x.p.strength - y.p.strength) ||
      (x.p.depth - y.p.depth) ||
      (x.p.id < y.p.id ? -1 : 1);
  });
  var lines = rows.map(function (r) {
    return r.p.title.split(" — ")[0] + " — Evidence Strength " +
      r.p.strength + "/100, Layer Depth " + r.p.depth + "/6. " +
      (r.missing.length
        ? "Missing: " + r.missing.join(", ") + "."
        : "No missing layers.");
  });
  return { kind: "weakest", title: "Weakest evidence trails",
    lines: lines,
    links: rows.map(function (r) {
      return { id: r.p.id, label: r.p.title.split(" — ")[0] };
    }),
    citations: rows.map(function (r) { return r.p.mnId; }) };
}

/* --- Query 5: Highest-value missing theorems --- */
function qMissing(data) {
  var q = (data.targetQueue || []).slice();
  var lines = q.map(function (item, i) {
    var unlocks = item.unlocksText || "";
    if (!unlocks && item.unlocks) {
      if (typeof item.unlocks === "string") unlocks = item.unlocks;
      else {
        var parts = [];
        if (item.unlocks.paths && item.unlocks.paths.length)
          parts.push(item.unlocks.paths.join("; "));
        if (item.unlocks.edges) parts.push(item.unlocks.edges);
        unlocks = parts.join(" — ");
      }
    }
    return (item.rank || (i + 1)) + ". " + item.title + " — " +
      item.statement + " Unlocks: " + unlocks;
  });
  if (!lines.length)
    lines.push("The target queue is empty.");
  lines.push("These are curation targets, not admitted results: " +
    "each must still pass the full admission bar (two independent " +
    "sources + Lean verification) before it can appear in the " +
    "Established collection.");
  return { kind: "missing", title: "Highest-value missing theorems",
    lines: lines, links: [],
    citations: q.map(function (item, i) {
      return "target queue #" + (item.rank || (i + 1));
    }) };
}

/* --- Query 6: Zero-axiom proofs --- */
function qZeroAxiom(data) {
  var hits = data.proofs.filter(function (p) {
    return p.formal && Array.isArray(p.formal.axioms) &&
      p.formal.axioms.length === 0;
  });
  var lines = hits.map(function (p) {
    return p.title.split(" — ")[0] + " — " + p.formal.declaration +
      " depends on no axioms at all (constructive).";
  });
  if (!lines.length)
    lines.push("No theorem in the current model has a zero-axiom " +
      "formal proof.");
  return { kind: "zero-axiom", title: "Zero-axiom (constructive) proofs",
    lines: lines,
    links: hits.map(function (p) {
      return { id: p.id, label: p.title.split(" — ")[0] };
    }),
    citations: hits.map(function (p) { return p.mnId; }) };
}

/* --- Query 7: Natural-language search --- */
function searchFields(p) {
  return [
    ["title", p.title],
    ["plain", p.plain],
    ["statement", p.statement],
    ["technique", p.technique],
    ["author", p.author],
    ["field", p.field],
    ["declaration", p.formal ? p.formal.declaration : ""]
  ];
}

var STOPWORDS = { what: 1, is: 1, the: 1, in: 1, of: 1, to: 1,
  a: 1, an: 1, how: 1, does: 1, do: 1, are: 1, can: 1, you: 1,
  me: 1, about: 1, for: 1, on: 1, and: 1, or: 1, by: 1,
  with: 1, from: 1, it: 1, its: 1, this: 1, that: 1 };

function qSearch(data, frag) {
  var f = norm(frag);
  var direct = matchTheorem(data, frag);
  var ftoks = tokens(frag).filter(function (t) {
    return !STOPWORDS[t];
  });
  if (!ftoks.length && !direct) return null;
  var FIELD_W = { title: 5, technique: 4, field: 3,
    declaration: 3, author: 3, statement: 1, plain: 1 };
  var scored = data.proofs.map(function (p) {
    var score = 0, matched = [];
    if (direct && direct.id === p.id) score += 100;
    Object.keys(SYNONYMS).forEach(function (phrase) {
      if (SYNONYMS[phrase] === p.id && f.indexOf(phrase) !== -1) {
        score += 50; matched.push("synonym \"" + phrase + "\"");
      }
    });
    searchFields(p).forEach(function (pair) {
      var words = tokens(pair[1]);
      var wordSet = {};
      words.forEach(function (w) { wordSet[w] = 1; });
      ftoks.forEach(function (t) {
        var hit = !!wordSet[t] || (t.length >= 4 && words.some(
          function (w) { return w.indexOf(t) === 0; }));
        if (hit) {
          score += FIELD_W[pair[0]] || 1;
          if (matched.indexOf(pair[0]) === -1) matched.push(pair[0]);
        }
      });
    });
    return { p: p, score: score, matched: matched };
  }).filter(function (r) { return r.score >= 3; })
    .sort(function (x, y) {
      return y.score - x.score || (x.p.id < y.p.id ? -1 : 1);
    });
  if (!scored.length) return null;
  var lines = scored.map(function (r) {
    return r.p.title.split(" — ")[0] + " (" + r.p.mnId + ") — " +
      "matched: " + r.matched.join(", ") + ". " + r.p.plain;
  });
  return { kind: "search", title: "Search results",
    lines: lines,
    links: scored.map(function (r) {
      return { id: r.p.id, label: r.p.title.split(" — ")[0] };
    }),
    citations: scored.map(function (r) { return r.p.mnId; }) };
}

/* --- Dispatcher --- */
function answerQuery(data, raw) {
  var q = norm(raw);
  var m;
  if (!q) return refusal();
  if ((m = /^explain (.+?) at level ([0-4])$/.exec(q)) ||
      (m = /^explain (.+?) level ([0-4])$/.exec(q))) {
    return qExplain(data, m[1], parseInt(m[2], 10)) || refusal();
  }
  if ((m = /^(?:shortest )?path from (.+?) to (.+)$/.exec(q)) ||
      (m = /^how (?:is|are) (.+?) (?:connected|related) to (.+)$/
        .exec(q))) {
    return qPath(data, m[1], m[2]) || refusal();
  }
  if (/most foundational|foundational results|most depended/.test(q))
    return qFoundational(data);
  if (/weakest|missing layers|evidence trails/.test(q))
    return qWeakest(data);
  if (/missing theorems|highest.value|what.*add next|target queue/
      .test(q))
    return qMissing(data);
  if (/zero.axiom|constructive|no axioms/.test(q))
    return qZeroAxiom(data);
  if ((m = /^search[: ]+(.+)$/.exec(q)))
    return qSearch(data, m[1]) || refusal();
  /* bare words: try explain-at-level-1 phrasing, then search */
  if ((m = /^explain (.+)$/.exec(q)))
    return qExplain(data, m[1], 1) || qSearch(data, m[1]) ||
      refusal();
  return qSearch(data, q) || refusal();
}

function refusal() {
  return { kind: "refusal", title: "Ask MATHNET",
    lines: [REFUSAL, "Try one of these:"].concat(
      CATALOGUE.map(function (c) { return "• " + c; })),
    links: [], citations: [] };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = {
    answerQuery: answerQuery, matchTheorem: matchTheorem,
    adjacency: adjacency, bfsPath: bfsPath, closure: closure,
    qExplain: qExplain, qPath: qPath, qFoundational: qFoundational,
    qWeakest: qWeakest, qMissing: qMissing,
    qZeroAxiom: qZeroAxiom, qSearch: qSearch,
    REFUSAL: REFUSAL, CATALOGUE: CATALOGUE, SYNONYMS: SYNONYMS
  };
}
````

### 6.14 model/query_ui.js (new)

````javascript
/* MATHNET Ask-box wiring (Cycle 20): DOM glue for the
 * deterministic query engine (model/query_engine.js). Answers are
 * computed from PROOFS/EDGES/CONCEPTS/TARGET_QUEUE only. */
"use strict";

function askData() {
  return { proofs: PROOFS, edges: EDGES, concepts: CONCEPTS,
    targetQueue: TARGET_QUEUE };
}

function renderAnswer(ans) {
  var box = document.getElementById('ask-answer');
  if (!box) return;
  var html = '<h4>' + escHTML(ans.title) + '</h4>';
  ans.lines.forEach(function (l) {
    html += '<p>' + escHTML(l) + '</p>';
  });
  if (ans.links && ans.links.length) {
    html += '<div class="chips">' + ans.links.map(function (l) {
      return '<button class="chip" data-ask-goto="' + l.id + '">' +
        escHTML(l.label) + '</button>';
    }).join("") + '</div>';
  }
  if (ans.citations && ans.citations.length) {
    html += '<p class="citations">Derived from records: ' +
      ans.citations.map(escHTML).join(", ") + '</p>';
  }
  box.innerHTML = html;
  box.querySelectorAll('[data-ask-goto]').forEach(function (b) {
    b.addEventListener('click', function () {
      openDetail(b.getAttribute('data-ask-goto'), 'graph');
    });
  });
}

function askSubmit(q) {
  renderAnswer(answerQuery(askData(), q));
}

(function () {
  var input = document.getElementById('ask-input');
  var btn = document.getElementById('ask-btn');
  if (!input || !btn) return;
  btn.addEventListener('click', function () { askSubmit(input.value); });
  input.addEventListener('keydown', function (e) {
    if (e.key === 'Enter') askSubmit(input.value);
  });
  document.querySelectorAll('[data-ask-example]').forEach(function (b) {
    b.addEventListener('click', function () {
      input.value = b.getAttribute('data-ask-example');
      askSubmit(input.value);
    });
  });
})();
````

### 6.15 model/widgets.js (new — interactive mini-widgets)

````javascript
/* MATHNET interactive proof mini-widgets (Cycle 20).
 * Pure maths only — every number these widgets can display is
 * computed exactly (BigInt rational arithmetic / integer sieve /
 * bit construction), so a widget can never show a wrong number.
 * Decimals are produced by exact long division and labelled
 * rounded in the UI. Node tests: cycle20-work/test_widgets.js.
 */
"use strict";

/* ---------- exact rational arithmetic (BigInt) ---------- */
function bgcd(a, b) {
  a = a < 0n ? -a : a; b = b < 0n ? -b : b;
  while (b !== 0n) { var t = a % b; a = b; b = t; }
  return a;
}
function frac(num, den) {
  num = BigInt(num); den = BigInt(den);
  if (den === 0n) throw new Error("zero denominator");
  if (den < 0n) { num = -num; den = -den; }
  var g = bgcd(num, den);
  return { n: num / g, d: den / g };
}
function fracAdd(a, b) { return frac(a.n * b.d + b.n * a.d, a.d * b.d); }
function fracMul(a, b) { return frac(a.n * b.n, a.d * b.d); }
function fracPow(a, k) {
  var r = frac(1n, 1n);
  for (var i = 0; i < k; i++) r = fracMul(r, a);
  return r;
}
function fracStr(a) {
  return a.d === 1n ? String(a.n) : String(a.n) + "/" + String(a.d);
}
/* Exact decimal expansion to `places` digits after the point,
 * rounded half-up at the last shown digit (long division on the
 * exact fraction — never a float). */
function fracDecimal(a, places) {
  var neg = a.n < 0n;
  var n = neg ? -a.n : a.n, d = a.d;
  var intPart = n / d, rem = n % d;
  var digits = [];
  for (var i = 0; i < places; i++) {
    rem *= 10n;
    digits.push(Number(rem / d));
    rem = rem % d;
  }
  /* rounding: look at the next digit */
  var next = Number((rem * 10n) / d);
  if (next >= 5) {
    var j = places - 1;
    while (j >= 0 && digits[j] === 9) { digits[j] = 0; j--; }
    if (j < 0) intPart += 1n; else digits[j] += 1;
  }
  return (neg ? "-" : "") + String(intPart) + "." +
    digits.join("");
}

/* ---------- geometric series widget ---------- */
/* S_n = sum_{i=0}^{n-1} r^i, exactly; limit 1/(1-r) for |r|<1. */
function geomPartial(rNum, rDen, n) {
  var r = frac(rNum, rDen), s = frac(0n, 1n);
  for (var i = 0; i < n; i++) s = fracAdd(s, fracPow(r, i));
  return s;
}
function geomClosedForm(rNum, rDen, n) {
  /* (1 - r^n)/(1 - r), exactly — the theorem's formula. */
  var r = frac(rNum, rDen);
  var rn = fracPow(r, n);
  var oneMinusRn = fracAdd(frac(1n, 1n), frac(-rn.n, rn.d));
  var oneMinusR = fracAdd(frac(1n, 1n), frac(-r.n, r.d));
  return frac(oneMinusRn.n * oneMinusR.d,
              oneMinusRn.d * oneMinusR.n);
}
function geomLimit(rNum, rDen) {
  var r = frac(rNum, rDen);
  var d = fracAdd(frac(1n, 1n), frac(-r.n, r.d));
  return frac(d.d, d.n);
}

/* ---------- Cantor diagonal widget ---------- */
/* rows: array of equal-length "0"/"1" strings. The anti-diagonal
 * flips bit i of row i, so it differs from every row. */
function antiDiagonal(rows) {
  var out = "";
  for (var i = 0; i < rows.length; i++)
    out += rows[i][i] === "1" ? "0" : "1";
  return out;
}
function differsAt(row, anti, i) { return row[i] !== anti[i]; }

/* ---------- prime sieve widget ---------- */
function sieve(n) {
  var isPrime = new Array(n + 1).fill(true);
  if (n >= 0) isPrime[0] = false;
  if (n >= 1) isPrime[1] = false;
  for (var p = 2; p * p <= n; p++) {
    if (isPrime[p])
      for (var m = p * p; m <= n; m += p) isPrime[m] = false;
  }
  return isPrime;
}
function piCount(n) {
  return sieve(n).filter(Boolean).length;
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = {
    frac: frac, fracAdd: fracAdd, fracMul: fracMul,
    fracPow: fracPow, fracStr: fracStr, fracDecimal: fracDecimal,
    geomPartial: geomPartial, geomClosedForm: geomClosedForm,
    geomLimit: geomLimit, antiDiagonal: antiDiagonal,
    differsAt: differsAt, sieve: sieve, piCount: piCount
  };
}
````

### 6.16 model/cycle20.css (new — Cycle 20 styles + light-mode palette)

````css
/* MATHNET Cycle 20 CSS — light mode (Gemini audit Part 2(g)
 * palette, WCAG AA verified by computation in R24) + graph v2 /
 * inspector / journey / widgets / query / contribution styles.
 * Embedded by build_prototype.py after the base stylesheet. */

/* ---------- light mode ---------- */
:root{--stage-bg:#020304}
[data-theme="light"]{
  --bg:#F7F6F2; --bg2:#F0EEE8; --panel:#FFFFFF; --panel2:#F0EEE8;
  --line:#D6D3C9; --line-soft:#E5E3DA;
  --ink:#111827; --ink-dim:#374151; --ink-faint:#4B5563;
  --silver:#475569; --cyan:#0E7490; --teal:#0F766E; --cyan-dim:#99D5E3;
  --amber:#92400E; --red:#991B1B; --green:#166534;
  --stage-bg:#F2F1EC;
}
[data-theme="light"] body{background:var(--bg);color:var(--ink)}
[data-theme="light"] header.top{background:radial-gradient(900px 300px at 20% -80px,rgba(14,116,144,.07),transparent 60%),var(--bg)}
[data-theme="light"] nav.tabs{background:rgba(247,246,242,.94)}
[data-theme="light"] .tab[aria-selected="true"]{background:rgba(14,116,144,.08)}
[data-theme="light"] .graph-box{background:var(--stage-bg)}
[data-theme="light"] .graph-stage{background:radial-gradient(700px 380px at 55% 40%,rgba(14,116,144,.06),transparent 65%),var(--stage-bg)}
[data-theme="light"] .term pre,[data-theme="light"] .formal-lean pre,[data-theme="light"] .lab-lean pre{background:#F1F5F9;color:#1E293B;border:1px solid #CBD5E1}
[data-theme="light"] ::selection{background:#BFE3EE;color:#111827}
[data-theme="light"] .badge{background:rgba(14,116,144,.07)}
[data-theme="light"] .status.ok{color:var(--green);border-color:#86C79B;background:#DCFCE7}
[data-theme="light"] .status.no{color:var(--red);border-color:#E5A3A3;background:#FEE2E2}
[data-theme="light"] .status.na{color:var(--amber);border-color:#E3C98F;background:#FEF3C7}
[data-theme="light"] .lab-banner{background:rgba(146,64,14,.07);border-color:#D9B36A}
[data-theme="light"] .speech-bubble{background:var(--panel2)}
[data-theme="light"] .chip{background:rgba(14,116,144,.05)}
.theme-toggle{margin-left:auto;background:var(--panel2);color:var(--ink);border:1px solid var(--line);border-radius:8px;padding:8px 12px;font-size:.88rem}
.theme-toggle:hover{border-color:var(--cyan-dim);color:var(--cyan)}

/* ---------- graph v2 ---------- */
.graph-stage canvas{display:block;width:100%;height:100%}
.graph-stage{cursor:grab;height:auto;min-height:320px;touch-action:pan-y}
.graph-stage.graph-zoomed{touch-action:none}
.graph-stage:active{cursor:grabbing}
.sr-only{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;border:0}
.graph-search{display:flex;gap:8px;flex-wrap:wrap}
.graph-search input[type="search"]{background:var(--panel2);color:var(--ink);border:1px solid var(--line);border-radius:8px;padding:8px 12px;font-size:.9rem;min-height:2.5rem;min-width:190px}
.graph-count{font-family:var(--mono);font-size:.78rem;color:var(--ink-dim);align-self:center}
.chain-banner{display:none;gap:10px;align-items:center;padding:8px 12px;border-bottom:1px solid var(--line-soft);background:var(--bg2);font-size:.88rem}
.chain-banner.on{display:flex}
.chain-banner .btn{margin-left:auto}
.pin-path{border-top:1px solid var(--line-soft);background:var(--bg2);padding:12px}
.pin-path:empty{display:none}
.pin-path.hidden{display:none}
.pin-path-title{margin:0 0 8px;font-family:var(--mono);font-size:.75rem;letter-spacing:.18em;text-transform:uppercase;color:var(--teal)}
.pin-path-row{display:flex;gap:8px;flex-wrap:wrap;justify-content:center;margin:6px 0}
.pin-path-node{background:var(--panel2);border:1px solid var(--cyan-dim);color:var(--ink);border-radius:999px;padding:6px 12px;font-size:.85rem}
.pin-path-target{border-color:var(--cyan);color:var(--cyan);font-weight:600}
.pin-path-link{text-align:center;color:var(--ink-faint);font-size:.8rem;line-height:1}
.pin-path-link::after{content:"↓"}
.pin-path-close{margin-top:8px;background:var(--panel2);border:1px solid var(--line);color:var(--ink-dim);border-radius:8px;padding:6px 12px;font-size:.85rem}
#graph-preview{position:absolute;z-index:5;width:280px;background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:10px 12px;box-shadow:0 6px 24px rgba(0,0,0,.45);pointer-events:none}
#graph-preview .npv-title{font-family:var(--serif);font-weight:500;font-size:1rem;line-height:1.25}
#graph-preview .npv-plain{color:var(--ink-dim);font-size:.85rem;margin-top:4px}
#graph-preview .npv-count{color:var(--ink-faint);font-family:var(--mono);font-size:.68rem;letter-spacing:.1em;text-transform:uppercase;margin-top:6px}
.legend-cone-prereq{color:var(--cyan)}
.legend-cone-dep{color:var(--silver)}

/* ---------- inspector ---------- */
.insp-tabs{display:flex;gap:4px;flex-wrap:wrap;margin:12px 0 10px;border-bottom:1px solid var(--line-soft);padding-bottom:8px}
.insp-tab{background:transparent;border:1px solid transparent;color:var(--ink-dim);border-radius:8px;padding:6px 10px;font-size:.82rem;min-height:2.2rem}
.insp-tab:hover{color:var(--ink)}
.insp-tab.active{color:var(--cyan);border-color:var(--cyan-dim);background:rgba(56,225,232,.06)}
[data-theme="light"] .insp-tab.active{background:rgba(14,116,144,.08)}
.insp-body{font-size:.94rem}
h4.sub-block{font-family:var(--mono);font-size:.72rem;letter-spacing:.18em;text-transform:uppercase;color:var(--teal);margin:18px 0 8px}
.btn.small,.btn.ghost.small{padding:5px 10px;font-size:.82rem;min-height:2rem}
.depth-line{color:var(--ink-dim);font-size:.9rem}
.src-list{list-style:none;padding:0;margin:8px 0}
.src-list li{margin:6px 0;font-size:.9rem}
.src-party{color:var(--ink-faint);font-size:.82rem}
.vrf-list{list-style:none;padding:0;margin:8px 0;font-size:.88rem;color:var(--ink-dim)}
.vrf-list li{margin:4px 0}

/* ---------- evidence trail ---------- */
.strength{margin:6px 0 14px}
.strength-head{display:flex;justify-content:space-between;font-family:var(--mono);font-size:.8rem;letter-spacing:.08em;text-transform:uppercase;color:var(--ink-dim)}
.strength-head b{color:var(--cyan);font-size:1rem}
.strength-track{height:8px;border-radius:999px;background:var(--panel2);border:1px solid var(--line-soft);overflow:hidden;margin-top:6px}
.strength-fill{height:100%;background:var(--cyan);border-radius:999px}
.strength-sub{color:var(--ink-dim);font-size:.88rem;margin:6px 0 0}
.layer-weight{display:block;font-family:var(--mono);font-size:.68rem;color:var(--ink-faint);margin-top:2px}
.layer-extra{margin:8px 0 0;font-size:.88rem;color:var(--ink-dim)}
.sub-badge{display:inline-block;border:1px solid var(--green);color:var(--green);border-radius:999px;padding:1px 8px;font-size:.72rem;font-family:var(--mono);letter-spacing:.04em}
.status.na{color:var(--amber)}
.formal-boundary{color:var(--ink-faint);font-size:.82rem;margin:8px 0 0}
.formal-links{font-size:.9rem;margin:8px 0 0}
.comp-honesty{color:var(--ink-dim);font-size:.9rem}
.comp-meta{color:var(--ink-faint);font-size:.82rem}

/* ---------- proof journey ---------- */
.journey-controls{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:10px 0 14px}
.journey-label{font-family:var(--mono);font-size:.78rem;letter-spacing:.1em;text-transform:uppercase;color:var(--ink-dim)}
.lvl-btns{display:flex;gap:4px}
.lvl-btn{width:2.3rem;height:2.3rem;border-radius:50%;background:var(--panel2);border:1px solid var(--line);color:var(--ink-dim);font-family:var(--mono)}
.lvl-btn:hover{color:var(--ink);border-color:var(--cyan-dim)}
.lvl-btn.active{background:var(--cyan);color:#04262b;border-color:var(--cyan);font-weight:700}
[data-theme="light"] .lvl-btn.active{color:#FFFFFF}
.lvl-name{font-family:var(--serif);font-size:1.05rem;color:var(--ink)}
.step-toggle{margin-left:auto;font-size:.86rem;color:var(--ink-dim);display:flex;gap:6px;align-items:center}
.lvl-objs{margin:6px 0 12px;padding-left:20px;color:var(--ink-dim)}
.lvl-steps li{margin:10px 0}
.lvl-why{display:block;color:var(--ink-dim);font-size:.9rem;margin-top:3px}
.lvl-hidden{display:none}
.lvl-prov{color:var(--ink-faint);font-size:.8rem;font-family:var(--mono);margin-top:10px}

/* ---------- widgets ---------- */
.widget{border:1px solid var(--line);border-radius:12px;background:var(--panel);padding:16px;margin:12px 0;max-width:820px}
.widget label{display:inline-flex;gap:8px;align-items:center;margin:6px 14px 6px 0;font-size:.9rem;color:var(--ink-dim)}
.widget select{background:var(--panel2);color:var(--ink);border:1px solid var(--line);border-radius:8px;padding:6px 10px}
.widget input[type="range"]{accent-color:var(--cyan)}
.widget-note{color:var(--ink-dim);font-size:.92rem;margin:0 0 10px}
.widget-out{margin-top:12px;font-size:1rem}
.cantor-grid{display:flex;flex-direction:column;gap:4px;margin:10px 0}
.cantor-row{display:flex;gap:4px}
.cantor-row.anti{margin-top:8px}
.bit{width:2.2rem;height:2.2rem;border-radius:8px;background:var(--panel2);border:1px solid var(--line);color:var(--ink);font-family:var(--mono);font-size:1rem;display:inline-flex;align-items:center;justify-content:center}
.bit.diag{border-color:var(--amber);color:var(--amber)}
.bit.anti-bit{background:rgba(56,225,232,.1);border-color:var(--cyan);color:var(--cyan);font-weight:700}
[data-theme="light"] .bit.anti-bit{background:rgba(14,116,144,.1)}
.sieve-grid{display:flex;flex-wrap:wrap;gap:3px;margin:10px 0}
.sieve-cell{font-family:var(--mono);font-size:.72rem;padding:3px 5px;border-radius:5px;background:var(--panel2);color:var(--ink-faint);min-width:2rem;text-align:center}
.sieve-cell.prime{background:rgba(56,225,232,.12);color:var(--cyan);font-weight:700}
[data-theme="light"] .sieve-cell.prime{background:rgba(14,116,144,.12)}

/* ---------- query engine ---------- */
.ask-box{border:1px solid var(--line);border-radius:12px;background:var(--panel);padding:16px;margin:18px 0}
.ask-box h3{margin-top:0}
.ask-row{display:flex;gap:8px;flex-wrap:wrap}
.ask-row input[type="text"]{flex:1;min-width:220px;background:var(--panel2);color:var(--ink);border:1px solid var(--line);border-radius:8px;padding:10px 12px;font-size:.95rem;min-height:2.5rem}
.ask-examples{display:flex;gap:6px;flex-wrap:wrap;margin-top:10px}
.ask-examples button{background:transparent;border:1px solid var(--line);color:var(--ink-dim);border-radius:999px;padding:4px 10px;font-size:.8rem;min-height:2rem}
.ask-examples button:hover{color:var(--cyan);border-color:var(--cyan-dim)}
.ask-answer{margin-top:14px;border-top:1px solid var(--line-soft);padding-top:12px}
.ask-answer h4{font-family:var(--serif);font-weight:500;font-size:1.15rem;margin:0 0 8px}
.ask-answer p{margin:6px 0;color:var(--ink-dim)}
.ask-answer .citations{font-family:var(--mono);font-size:.72rem;color:var(--ink-faint);margin-top:10px}

/* ---------- guided paths ---------- */
.guided-path{border:1px solid var(--line);border-radius:12px;background:var(--panel);padding:18px;margin:16px 0}
.guided-path h3{font-family:var(--serif);font-weight:500;font-size:1.3rem;margin:0 0 8px}
.path-steps{list-style:none;padding:0;margin:14px 0}
.path-steps li{display:flex;gap:12px;margin:12px 0;align-items:flex-start}
.path-num{flex:0 0 auto;width:1.9rem;height:1.9rem;border-radius:50%;background:var(--cyan);color:#04262b;font-weight:700;display:flex;align-items:center;justify-content:center;font-family:var(--mono)}
[data-theme="light"] .path-num{color:#FFFFFF}
.path-step-body p{margin:3px 0;color:var(--ink-dim);font-size:.93rem}
.path-branch{border-left:3px solid var(--cyan-dim);padding:4px 0 4px 14px;margin:14px 0}

/* ---------- contribution ---------- */
.contrib-grid{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:16px 0}
@media (max-width:860px){.contrib-grid{grid-template-columns:1fr}}
.contrib-card{border:1px solid var(--line);border-radius:12px;background:var(--panel);padding:16px}
.contrib-card h3{font-family:var(--serif);font-weight:500;margin:0 0 8px;font-size:1.15rem}
.contrib-card pre{background:var(--panel2);border:1px solid var(--line-soft);border-radius:8px;padding:10px;font-size:.8rem;white-space:pre-wrap;overflow-wrap:anywhere}
.pipeline-states{list-style:none;padding:0;margin:10px 0}
.pipeline-states li{margin:8px 0;padding:10px 12px;border:1px solid var(--line-soft);border-radius:10px;background:var(--panel)}
.pipeline-states b{font-family:var(--mono);font-size:.8rem;letter-spacing:.06em;color:var(--cyan)}
.pipeline-states .amber-state b{color:var(--amber)}

/* ---------- lean centre queue ---------- */
.queue-table{width:100%;border-collapse:collapse;font-size:.92rem}
.queue-table th,.queue-table td{border-bottom:1px solid var(--line-soft);padding:8px 10px;text-align:left;vertical-align:top}
.queue-table th{font-family:var(--mono);font-size:.72rem;letter-spacing:.14em;text-transform:uppercase;color:var(--teal)}
````

### 6.17 model/level4-copy.json (new — Level 4 pedagogical copy, MN-BL-10)

````json
{
 "n": 4,
 "name": "The Real Numbers & Continuity",
 "lede": "Analysis begins: what makes the real numbers complete, what continuity really says, and how limits turn 'arbitrarily close' into exact statements. The Intermediate Value Theorem is the first theorem of this level — a continuous curve cannot jump over a height.",
 "skills": [
  "Completeness: every bounded set of reals has a least upper bound",
  "Continuity in ε–δ form: small input changes, controlled output changes",
  "Limits and convergence of sequences",
  "Existence proofs: showing a point must exist without constructing it"
 ],
 "scaffold": [
  [
   "1 · Fully explained example",
   "The Intermediate Value Theorem via the least-upper-bound argument, with completeness and continuity each flagged where they are used.",
   ""
  ],
  [
   "2 · Guided proof",
   "The harmonic series diverges: Oresme's blocks, each contributing at least a half, with the block estimate narrated.",
   ""
  ],
  [
   "3 · Partially completed proof",
   "The IVT with the 'f(c) cannot be below y' half left blank for you.",
   ""
  ],
  [
   "4 · Independent proof",
   "Show a continuous function that changes sign on an interval has a root, unaided.",
   ""
  ],
  [
   "5 · Generalisation challenge",
   "Where exactly does the IVT proof break over the rationals? Exhibit the failure for x² − 2 on ℚ ∩ [1, 2].",
   ""
  ]
 ],
 "visit": [
  "ivt"
 ],
 "notes": "Copy matches the shape/voice of LEVELS n=1..3 in the generated prototype (name/lede/skills[4]/scaffold/visit). Truthful scope: Level 4's first admitted theorem is the IVT (MN-THM-000016, Cycle 20); completeness, the Archimedean property and Bolzano–Weierstrass are named as skills the level teaches toward but are not yet admitted theorems — they sit in model/target-queue.json (Path C). Harmonic divergence (MN-THM-000014) is a Level 3 pathway theorem by field placement but is used in scaffold step 2 as the level's divergence example; coordinator to confirm placement. 'visit' legacy id 'ivt' assumed for MN-THM-000016 — coordinator to confirm the legacy-id minting."
}
````

### 6.18 model/target-queue.json (new — Lean Centre queue / contribution targets)

````json
[
 {
  "rank": 1,
  "title": "Well-Ordering Principle on ℕ",
  "statement": "Every non-empty set of natural numbers has a least element.",
  "candidate_declaration": "Nat.find_spec / Nat.find_min' (Mathlib/Data/Nat/Find.lean:70,78) — Nat.find H is the least witness, verified at fc4f59e",
  "unlocks": {
   "paths": [
    "Path B (Peano → FTA)"
   ],
   "edges": "Foundation for strong induction, FTA existence (least counterexample), Bézout via least positive combination; prerequisite edge into MN-THM-000005/000007 ancestry"
  },
  "wave": "3"
 },
 {
  "rank": 2,
  "title": "Division Algorithm (Euclidean division)",
  "statement": "For integers a and b > 0 there exist unique q, r with a = bq + r and 0 ≤ r < b.",
  "candidate_declaration": "Nat.div_add_mod (Lean core; used at Mathlib/Data/Nat/ModEq.lean:53) with Nat.mod_lt; general form EuclideanDomain.div_add_mod (Mathlib/Algebra/EuclideanDomain/Defs.lean:127) — verified at fc4f59e",
  "unlocks": {
   "paths": [
    "Path B (Peano → FTA)"
   ],
   "edges": "Engine of Euclid's algorithm → Bézout (MN-THM-000007) ancestry becomes fully modelled; gcd existence"
  },
  "wave": "3"
 },
 {
  "rank": 3,
  "title": "Completeness (Least Upper Bound Property)",
  "statement": "Every non-empty set of real numbers that is bounded above has a least upper bound in ℝ.",
  "candidate_declaration": "Real.exists_isLUB (Mathlib/Algebra/Order/Archimedean/Real/Basic.lean:54) — verified at fc4f59e",
  "unlocks": {
   "paths": [
    "Path C (Building the Real Numbers)"
   ],
   "edges": "The hypothesis the IVT (MN-THM-000016) proof actually uses; prerequisite edge into IVT and Bolzano–Weierstrass; anchors concept c-cont"
  },
  "wave": "3"
 },
 {
  "rank": 4,
  "title": "Archimedean Property",
  "statement": "For every real x there is a natural number n with x < n (the naturals are unbounded in ℝ).",
  "candidate_declaration": "exists_nat_gt (Mathlib/Algebra/Order/Archimedean/Defs.lean:76) — verified at fc4f59e",
  "unlocks": {
   "paths": [
    "Path C (Building the Real Numbers)"
   ],
   "edges": "Needed for limit arguments, density of ℚ, and Bolzano–Weierstrass; pairs with Completeness to characterise ℝ"
  },
  "wave": "3"
 },
 {
  "rank": 5,
  "title": "Irrationality of √p (prime p)",
  "statement": "For every prime p, √p is irrational; more generally √n is irrational for every non-square n.",
  "candidate_declaration": "Nat.Prime.irrational_sqrt (Mathlib/NumberTheory/Real/Irrational.lean:137) and irrational_sqrt_of_multiplicity_odd (:91) — verified at fc4f59e",
  "unlocks": {
   "paths": [
    "Path A enrichment (Cycle 21, per Gemini Part 2(d))"
   ],
   "edges": "Generalises MN-THM-000002 via MN-PRF-000006's valuation route; dependent edge sqrt-p → FTA (MN-THM-000005)"
  },
  "wave": "3"
 },
 {
  "rank": 6,
  "title": "Bolzano–Weierstrass Theorem",
  "statement": "Every bounded sequence of real numbers has a convergent subsequence.",
  "candidate_declaration": "tendsto_subseq_of_bounded (Mathlib/Topology/MetricSpace/Sequences.lean:39) — verified at fc4f59e",
  "unlocks": {
   "paths": [
    "Path C (Building the Real Numbers)"
   ],
   "edges": "Capstone of Path C; depends on Completeness + Archimedean; unlocks compactness arguments in Level 4+"
  },
  "wave": "4"
 },
 {
  "rank": 7,
  "title": "Chinese Remainder Theorem",
  "statement": "For pairwise coprime moduli, a system of congruences x ≡ aᵢ (mod mᵢ) has a solution, unique modulo the product of the moduli.",
  "candidate_declaration": "Nat.chineseRemainderOfList (Mathlib/Data/Nat/ChineseRemainder.lean:67, def) with chineseRemainderOfList_modEq_unique (:102) — verified at fc4f59e",
  "unlocks": {
   "paths": [],
   "edges": "Direct descendant of Bézout (MN-THM-000007): coprime moduli combine via Bézout mixtures; strengthens the number-theory cluster around Euclid's Lemma"
  },
  "wave": "4"
 },
 {
  "rank": 8,
  "title": "Euler's Totient Theorem",
  "statement": "If gcd(a, n) = 1 then a^φ(n) ≡ 1 (mod n), where φ counts the integers ≤ n coprime to n.",
  "candidate_declaration": "Nat.ModEq.pow_totient (Mathlib/FieldTheory/Finite/Basic.lean:531) — verified at fc4f59e",
  "unlocks": {
   "paths": [],
   "edges": "Generalises Fermat's Little Theorem (MN-THM-000008, the prime case φ(p) = p−1); edge fermat → euler-totient"
  },
  "wave": "4"
 },
 {
  "rank": 9,
  "title": "Wilson's Theorem",
  "statement": "For prime p, (p−1)! ≡ −1 (mod p); conversely if (n−1)! ≡ −1 (mod n) and n ≠ 1 then n is prime.",
  "candidate_declaration": "ZMod.wilsons_lemma (Mathlib/NumberTheory/Wilson.lean:62) and prime_of_fac_equiv_neg_one (:116) — verified at fc4f59e",
  "unlocks": {
   "paths": [],
   "edges": "Companion to Fermat (MN-THM-000008) in the modular-arithmetic cluster; converse gives a primality criterion"
  },
  "wave": "4"
 },
 {
  "rank": 10,
  "title": "Cauchy–Schwarz Inequality",
  "statement": "For vectors x, y in an inner-product space, |⟪x, y⟫| ≤ ‖x‖·‖y‖, with equality iff x and y are linearly dependent.",
  "candidate_declaration": "real_inner_le_norm / abs_real_inner_le_norm (Mathlib/Analysis/InnerProductSpace/Basic.lean:478,474) — verified at fc4f59e",
  "unlocks": {
   "paths": [],
   "edges": "Descendant of AM–GM-style square arguments (MN-THM-000015) and the inner-product form of Pythagoras (MN-FML-000005); opens the geometry/analysis bridge"
  },
  "wave": "5"
 },
 {
  "rank": 11,
  "title": "Rational Root Theorem",
  "statement": "Any rational root p/q (lowest terms) of an integer polynomial divides the constant term (p) and the leading coefficient (q).",
  "candidate_declaration": "num_dvd_of_is_root / den_dvd_of_is_root (Mathlib/RingTheory/Polynomial/RationalRoot.lean:68,88) — verified at fc4f59e",
  "unlocks": {
   "paths": [],
   "edges": "Uses Euclid's Lemma (MN-THM-000006) on polynomial coefficients; gives an alternative route to √2-style irrationality results"
  },
  "wave": "5"
 },
 {
  "rank": 12,
  "title": "Euclid VI.31 (similarity proof of Pythagoras)",
  "statement": "In a right-angled triangle, the figure on the hypotenuse equals the sum of the similar figures on the other two sides (the Book VI similarity generalisation of I.47).",
  "candidate_declaration": "candidate unverified — no similar-triangles Pythagoras declaration found by grep at fc4f59e; closest formal relatives are the angle/right-angle forms already admitted (MN-FML-000004/000005)",
  "unlocks": {
   "paths": [],
   "edges": "Would model the Book VI similarity dependency currently flagged unmodelled in MN-PRF-000012's ancestry; edge pythagoras → VI.31"
  },
  "wave": "5"
 }
]
````

## 7. Proof Journey Levels 0–2 (exact JSON)

Extracted verbatim from each theorem record's `levels` field (also inside §3 theorem records; repeated here as Gemini listed them separately).

### 7.1 MN-THM-000005 — Fundamental Theorem of Arithmetic

````json
{
 "id": "MN-THM-000005",
 "levels": {
  "0": {
   "objectives": [
    "Understand primes as indivisible building blocks",
    "Grasp that every whole number ≥ 2 has a unique prime “fingerprint”"
   ],
   "steps": [
    {
     "title": "Break numbers down like Lego bricks",
     "body": "Take 12. Split it into 3 × 4, then split 4 into 2 × 2. You reach 2 × 2 × 3. None of those pieces can be split further.",
     "why": "Every composite number splits into strictly smaller pieces, so the splitting must eventually stop at primes."
    },
    {
     "title": "Try a different split",
     "body": "Start with 12 = 2 × 6, then split 6 into 2 × 3. You get 2 × 2 × 3 — the exact same bag of bricks, just in a different order.",
     "why": "It shows the surprising half of the theorem: not only do primes build every number, no two different bags of primes ever multiply to the same number."
    },
    {
     "title": "Why 1 is excluded",
     "body": "If 1 counted as a prime, 12 = 2 × 2 × 3 = 1 × 2 × 2 × 3 = 1 × 1 × 2 × 2 × 3 would destroy uniqueness.",
     "why": "That is the exact reason mathematicians exclude 1 from the primes."
    }
   ],
   "misconceptions": "Thinking 1 is prime; thinking 2 × 3 and 3 × 2 count as two different factorisations (order doesn't matter).",
   "provenance": "gemini-pilot (verified, corrections logged)"
  },
  "1": {
   "objectives": [
    "Prove existence by strong induction",
    "See why uniqueness needs Euclid's Lemma"
   ],
   "steps": [
    {
     "title": "Existence (factor tree terminates)",
     "body": "Every integer n ≥ 2 is either prime (done) or n = ab with 1 < a, b < n. By strong induction, both a and b are products of primes, so n = ab is too.",
     "why": "Strong induction lets us assume the claim for ALL smaller numbers, not just n−1."
    },
    {
     "title": "Uniqueness setup",
     "body": "Suppose n = p₁p₂···pᵣ = q₁q₂···qₛ are two prime factorisations of the smallest counterexample n.",
     "why": "Assuming a minimal counterexample lets us cancel a shared prime and reach a contradiction."
    },
    {
     "title": "Invoke Euclid's Lemma",
     "body": "Since p₁ divides q₁q₂···qₛ, Euclid's Lemma (applied repeatedly across the factors) forces p₁ ∣ qⱼ for some j. Because both p₁ and qⱼ are prime, p₁ = qⱼ.",
     "why": "This is the non-trivial heart of uniqueness — in other number systems like ℤ[√−5], 6 = 2·3 = (1+√−5)(1−√−5) breaks uniqueness because Euclid's Lemma fails there (2, 3 and 1±√−5 are each unsplittable in that ring, yet 2 divides the product (1+√−5)(1−√−5) without dividing either factor)."
    },
    {
     "title": "Cancel and finish",
     "body": "Divide both sides by p₁ = qⱼ. The smaller number n/p₁ has a unique factorisation, forcing the remaining primes to match identically. ∎",
     "why": "Completes the induction on n."
    }
   ],
   "misconceptions": "Assuming uniqueness is “obvious” without Euclid's Lemma (refuted by ℤ[√−5]).",
   "provenance": "gemini-pilot (verified, corrections logged)"
  },
  "2": {
   "objectives": [
    "State FTA as a bijection between the positive integers and finitely supported multisets of primes",
    "Trace the exact dependency chain Bézout → Euclid's Lemma → FTA"
   ],
   "steps": [
    {
     "title": "Well-ordering & existence",
     "body": "Let S = {n ≥ 2 : n has no prime factorisation}. If S ≠ ∅, its least element m cannot be prime, so m = ab with 2 ≤ a, b < m; then a, b ∉ S implies m ∉ S, contradiction.",
     "why": "Uses the Well-Ordering Principle on ℕ, equivalent to strong induction."
    },
    {
     "title": "Primality from irreducibility via Bézout",
     "body": "If p is prime and p ∣ ab with p ∤ a, then gcd(p, a) = 1. By Bézout's Identity (MN-THM-000007), px + ay = 1 for some integers x, y, so p(bx) + (ab)y = b, forcing p ∣ b (Euclid's Lemma, MN-THM-000006).",
     "why": "Bridges additive structure of ℤ to multiplicative primality."
    },
    {
     "title": "Multiset uniqueness",
     "body": "Induct on the length r of a prime list p₁···pᵣ = q₁···qₛ. Repeated application of Euclid's Lemma matches p₁ = qⱼ; cancellation in the integral domain ℤ reduces to length r − 1, proving the prime multiset is unique. ∎",
     "why": "Establishes ℤ as a Unique Factorisation Domain."
    }
   ],
   "misconceptions": "Confusing irreducible elements with prime elements (equivalent in ℤ and PIDs, distinct in general integral domains).",
   "provenance": "gemini-pilot (verified, corrections logged)"
  }
 }
}
````

### 7.2 MN-THM-000002 — Irrationality of √2

````json
{
 "id": "MN-THM-000002",
 "levels": {
  "0": {
   "objectives": [
    "See √2 as the diagonal of a 1×1 square",
    "Feel why no fraction of whole numbers can land on it exactly"
   ],
   "steps": [
    {
     "title": "The diagonal of a unit square",
     "body": "Draw a square with side 1. By Pythagoras (MN-THM-000004), the diagonal's length squared is 1² + 1² = 2, so the diagonal is √2.",
     "why": "Grounds √2 as a concrete geometric length, not an abstract symbol."
    },
    {
     "title": "Try to measure it with a tiny ruler",
     "body": "Suppose a fraction a/b in lowest terms hits √2 exactly. Then a² = 2b².",
     "why": "Lowest terms means a and b are not both even — we've already cancelled any shared factor of 2."
    },
    {
     "title": "The infinite halving trap",
     "body": "a² = 2b² forces a² to be even, so a must be even (a = 2k). Plugging back gives 4k² = 2b², so b² = 2k², forcing b to be even too! Both a and b are even — contradicting lowest terms!",
     "why": "You could keep halving a and b forever, which is impossible for positive whole numbers."
    }
   ],
   "misconceptions": "Thinking 1.41421356 or 99/70 equals √2 (those are close approximations; √2 never terminates or repeats).",
   "provenance": "gemini-pilot (verified, corrections logged)"
  },
  "1": {
   "objectives": [
    "Execute the parity lemma (a² even ⟹ a even)",
    "Complete a clean proof by contradiction"
   ],
   "steps": [
    {
     "title": "Assume rationality in lowest terms",
     "body": "Suppose √2 = a/b with a, b positive integers and gcd(a, b) = 1.",
     "why": "Every positive rational has a reduced form; if we show 2 ∣ a and 2 ∣ b, we break gcd(a, b) = 1."
    },
    {
     "title": "Square both sides",
     "body": "2 = a²/b² ⟹ a² = 2b², so a² is even.",
     "why": "Moves the equation into integers where divisibility applies."
    },
    {
     "title": "Parity lemma",
     "body": "The square of any odd integer (2m+1)² = 4m² + 4m + 1 is odd. Contrapositively, a² even ⟹ a even, so a = 2k for some integer k.",
     "why": "Rules out the possibility that an odd a could have an even square."
    },
    {
     "title": "Repeat for b",
     "body": "Substituting a = 2k gives 4k² = 2b² ⟹ b² = 2k², so b² is even, hence b is even. Thus 2 divides gcd(a, b) = 1, contradiction. ∎",
     "why": "Directly contradicts the reduced-fraction assumption."
    }
   ],
   "misconceptions": "Skipping the parity lemma (a² even ⟹ a even) without justification; thinking the same proof fails for √4 only because of arithmetic (for √4, a² = 4b² ⟹ 2 ∣ a ⟹ 4k² = 4b² ⟹ k² = b², which does NOT force 2 ∣ b!).",
   "provenance": "gemini-pilot (verified, corrections logged)"
  },
  "2": {
   "objectives": [
    "Prove √2 ∉ ℚ in 3 lines using FTA (MN-THM-000005) and p-adic valuations",
    "See why it immediately generalises to √p for every prime p"
   ],
   "steps": [
    {
     "title": "Apply FTA (MN-THM-000005)",
     "body": "For any positive integer n, let v₂(n) be the exponent of 2 in the unique prime factorisation of n. Then v₂(n²) = 2·v₂(n) is always even.",
     "why": "FTA guarantees v₂(n) is well-defined and additive: v₂(xy) = v₂(x) + v₂(y)."
    },
    {
     "title": "Compare valuations in a² = 2b²",
     "body": "Taking v₂ of both sides gives 2·v₂(a) = 1 + 2·v₂(b).",
     "why": "No coprimality or lowest-terms assumption is even needed!"
    },
    {
     "title": "Parity contradiction",
     "body": "The LHS is even and the RHS is odd, impossible in ℤ. Hence √2 ∉ ℚ. ∎",
     "why": "Replacing 2 by any prime p — or any non-square integer — proves irrationality in one stroke."
    }
   ],
   "misconceptions": "Assuming gcd(a, b) = 1 is strictly required for the FTA route (the valuation parity contradiction holds for ANY positive integers a, b).",
   "provenance": "gemini-pilot (verified, corrections logged)"
  }
 }
}
````

### 7.3 MN-THM-000014 — Divergence of the Harmonic Series

````json
{
 "id": "MN-THM-000014",
 "levels": {
  "0": {
   "objectives": [
    "Feel why adding ever-smaller pieces can still grow forever",
    "See the grouping trick: blocks that each add at least a half"
   ],
   "steps": [
    {
     "title": "Smaller and smaller pieces",
     "body": "1 + 1/2 + 1/3 + 1/4 + … The pieces shrink toward zero, so it feels like the total should settle down.",
     "why": "The intuition 'terms → 0' is true but not enough — that is the trap this theorem exposes."
    },
    {
     "title": "Group into blocks",
     "body": "Group the terms in doubling blocks: (1/3 + 1/4), (1/5 + … + 1/8), (1/9 + … + 1/16), … Each block adds up to at least 1/2.",
     "why": "Inside a block every term is at least the block's last term, and there are enough of them."
    },
    {
     "title": "Half after half, forever",
     "body": "There are infinitely many blocks, each contributing at least 1/2, so the total passes any bound you name — 10, 1000, a million.",
     "why": "Infinitely many halves cannot fit under any ceiling."
    }
   ],
   "misconceptions": "“The terms go to zero, so the sum must converge.” Terms tending to zero is necessary for convergence but not sufficient — the harmonic series is the standard counterexample.",
   "provenance": "authored from plain + main proof (Cycle 20 WS-C)"
  },
  "1": {
   "objectives": [
    "Prove divergence by Oresme's grouping",
    "Show partial sums exceed any given bound"
   ],
   "steps": [
    {
     "title": "Write the partial sums",
     "body": "Let Hₙ = 1 + 1/2 + … + 1/n. We show Hₙ grows beyond every bound.",
     "why": "Divergence means exactly this: no ceiling contains all partial sums."
    },
    {
     "title": "Group in powers of two",
     "body": "Block k consists of the terms from 1/(2^{k−1}+1) to 1/2^k: there are 2^{k−1} terms, each at least 1/2^k.",
     "why": "Grouping by powers of two makes each block easy to bound below."
    },
    {
     "title": "Each block contributes ≥ 1/2",
     "body": "Block k sums to at least 2^{k−1} × (1/2^k) = 1/2.",
     "why": "The smallest term in the block, times the number of terms, gives the bound."
    },
    {
     "title": "Exceed any bound",
     "body": "H_{2^k} ≥ 1 + k/2. Given any bound M, choose k > 2M; then H_{2^k} > M. The partial sums are unbounded, so the series diverges. ∎",
     "why": "k blocks give k halves — enough to beat any fixed M."
    }
   ],
   "misconceptions": "Concluding convergence from 1/n → 0. The correct test is whether the partial sums stay bounded — here they do not.",
   "provenance": "authored from main proof (Cycle 20 WS-C)"
  },
  "2": {
   "objectives": [
    "Prove H_{2^k} ≥ 1 + k/2 by block estimation",
    "Conclude non-summability from unbounded partial sums"
   ],
   "steps": [
    {
     "title": "Where this proof sits",
     "body": "Logical ancestry: Definition — partial sum and convergence → Block estimate (2^{k−1} terms, each ≥ 1/2^k) → Unbounded partial sums → Theorem — the harmonic series diverges. The argument is Oresme's grouping proof.",
     "why": "Shows the proof needs only the definition of divergence via partial sums and one block estimate."
    },
    {
     "title": "Step 1",
     "body": "Define Hₙ = Σ_{j=1}^{n} 1/j. The series Σ 1/j converges only if the partial sums Hₙ form a bounded (indeed convergent) sequence.",
     "why": "For series of positive terms, convergence is equivalent to boundedness of partial sums."
    },
    {
     "title": "Step 2",
     "body": "For k ≥ 1, the block Bₖ = Σ_{j=2^{k−1}+1}^{2^k} 1/j has exactly 2^{k−1} terms, and each term satisfies 1/j ≥ 1/2^k. Hence Bₖ ≥ 2^{k−1}·(1/2^k) = 1/2.",
     "why": "The uniform lower bound 1/2^k on every term of the block is the whole estimate."
    },
    {
     "title": "Step 3",
     "body": "Summing the first k blocks: H_{2^k} = 1 + Σ_{i=1}^{k} Bᵢ ≥ 1 + k/2. Given any M, choose k with 1 + k/2 > M; then H_{2^k} > M. The partial sums are unbounded, so Σ 1/n diverges (is not summable). ∎",
     "why": "Unbounded partial sums are exactly divergence for a positive-term series."
    }
   ],
   "misconceptions": "Inferring convergence from 1/n → 0. Termwise decay to zero is necessary but not sufficient; the harmonic series diverges despite 1/n → 0.",
   "provenance": "authored from Cycle 20 admission brief (Oresme grouping); no prior model record"
  }
 }
}
````

### 7.4 MN-THM-000015 — AM–GM Inequality

````json
{
 "id": "MN-THM-000015",
 "levels": {
  "0": {
   "objectives": [
    "See that the average of two positive numbers is never below their geometric mean",
    "Feel the equality case: the gap vanishes exactly when the numbers match"
   ],
   "steps": [
    {
     "title": "Two kinds of average",
     "body": "For 4 and 9: the ordinary average is 6.5; the geometric mean √(4×9) = 6. The ordinary average wins.",
     "why": "The theorem says this always happens for non-negative numbers."
    },
    {
     "title": "The gap is a square",
     "body": "The difference between the averages is half of (√a − √b)² — a square, so it can never be negative.",
     "why": "Squares are never negative: that single fact is the whole proof in embryo."
    },
    {
     "title": "When are they equal?",
     "body": "Exactly when √a = √b, i.e. when a = b. Otherwise the arithmetic mean is strictly bigger.",
     "why": "Equality holds precisely for equal inputs."
    }
   ],
   "misconceptions": "Applying the inequality to negative numbers (square roots of negatives are not real, and the statement is for a, b ≥ 0), or reversing the mean chain: the order is harmonic ≤ geometric ≤ arithmetic ≤ quadratic (RMS).",
   "provenance": "authored from plain + main proof (Cycle 20 WS-C)"
  },
  "1": {
   "objectives": [
    "Prove √(ab) ≤ (a+b)/2 from (√a − √b)² ≥ 0",
    "Determine the equality case"
   ],
   "steps": [
    {
     "title": "Start from a square",
     "body": "For a, b ≥ 0, (√a − √b)² ≥ 0, since every square of a real number is non-negative.",
     "why": "One non-negativity fact drives everything."
    },
    {
     "title": "Expand",
     "body": "(√a − √b)² = a − 2√(ab) + b ≥ 0, so a + b ≥ 2√(ab).",
     "why": "Expanding converts the square into the two means."
    },
    {
     "title": "Divide by 2",
     "body": "(a + b)/2 ≥ √(ab): the arithmetic mean is at least the geometric mean. ∎",
     "why": "Dividing by 2 puts both sides in mean form."
    },
    {
     "title": "Equality case",
     "body": "Equality holds iff (√a − √b)² = 0 iff √a = √b iff a = b.",
     "why": "The square vanishes exactly when its base does."
    }
   ],
   "misconceptions": "Forgetting the hypothesis a, b ≥ 0, or claiming equality can hold for distinct a, b.",
   "provenance": "authored from main proof (Cycle 20 WS-C)"
  },
  "2": {
   "objectives": [
    "Prove AM–GM for two non-negative reals via the square (√a − √b)²",
    "Characterise equality exactly"
   ],
   "steps": [
    {
     "title": "Where this proof sits",
     "body": "Logical ancestry: Definition — arithmetic and geometric means for a, b ≥ 0 → Squares of reals are non-negative → Expansion of (√a − √b)² → Theorem — √(ab) ≤ (a+b)/2 with equality iff a = b.",
     "why": "The proof rests on a single order fact about ℝ: squares are non-negative."
    },
    {
     "title": "Step 1",
     "body": "Let a, b ≥ 0. Then √a, √b are real and (√a − √b)² ≥ 0.",
     "why": "Non-negativity of squares is the only inequality input."
    },
    {
     "title": "Step 2",
     "body": "Expanding: a − 2√a√b + b ≥ 0. Since √a√b = √(ab) for a, b ≥ 0, this gives a + b ≥ 2√(ab), i.e. (a+b)/2 ≥ √(ab). ∎",
     "why": "The cross term of the square is exactly twice the geometric mean."
    },
    {
     "title": "Step 3",
     "body": "Equality holds iff (√a − √b)² = 0 iff √a = √b iff a = b.",
     "why": "A square is zero iff its base is zero."
    }
   ],
   "misconceptions": "Dropping the non-negativity hypothesis, or misstating the mean chain (the correct order is HM ≤ GM ≤ AM ≤ RMS).",
   "provenance": "authored from Cycle 20 admission brief ((√a−√b)² ≥ 0); no prior model record"
  }
 }
}
````

### 7.5 MN-THM-000016 — Intermediate Value Theorem

````json
{
 "id": "MN-THM-000016",
 "levels": {
  "0": {
   "objectives": [
    "See a continuous curve cannot jump over a height",
    "Feel the bisection idea: trap the crossing in ever-smaller intervals"
   ],
   "steps": [
    {
     "title": "No jumps allowed",
     "body": "Draw a curve from height 1 to height 5 without lifting your pen. Somewhere it must pass through height 3 — it cannot jump over it.",
     "why": "Continuity is exactly 'no jumps': the pen never leaves the page."
    },
    {
     "title": "Halve the trap",
     "body": "Check the midpoint's height. If it is below 3, the crossing is in the right half; if above, in the left half. Repeat: the interval trapping the crossing halves each time.",
     "why": "Bisection keeps the target height bracketed between a low point and a high point."
    },
    {
     "title": "The trap closes on a point",
     "body": "The intervals shrink to a single point c, and continuity forces the curve's height at c to be exactly 3.",
     "why": "The crossing point is where the shrinking trap closes."
    }
   ],
   "misconceptions": "Thinking the IVT 'finds' or constructs the root (it proves existence, not a formula), that it works for discontinuous functions, or that the crossing point is unique (a curve can cross many times).",
   "provenance": "authored from plain + main proof (Cycle 20 WS-C)"
  },
  "1": {
   "objectives": [
    "Prove the IVT via the least upper bound of the 'below' set",
    "Explain where completeness of ℝ enters"
   ],
   "steps": [
    {
     "title": "Set up",
     "body": "Let f be continuous on [a, b] with f(a) ≤ y ≤ f(b). Let S = {x ∈ [a, b] : f(x) ≤ y} and c = sup S (the least upper bound; it exists by completeness of ℝ).",
     "why": "c is the last point where f is still at or below y — intuitively, the crossing."
    },
    {
     "title": "f(c) cannot exceed y",
     "body": "If f(c) > y, continuity gives a whole interval left of c where f > y, so points of S stay below c − δ — contradicting c being the least upper bound.",
     "why": "Continuity spreads the value f(c) > y to a neighbourhood, pushing sup(S) down."
    },
    {
     "title": "f(c) cannot be below y",
     "body": "If f(c) < y then c < b (since f(b) ≥ y), and continuity gives points right of c with f < y, i.e. points of S beyond c — contradicting c being an upper bound.",
     "why": "Continuity spreads f(c) < y rightwards, breaking the upper bound."
    },
    {
     "title": "Conclusion",
     "body": "Both alternatives fail, so f(c) = y: the intermediate value y is attained. ∎",
     "why": "Completeness supplied c; continuity pinned its value."
    }
   ],
   "misconceptions": "Believing the IVT needs no completeness (over ℚ it fails: x² − 2 changes sign on ℚ ∩ [1, 2] with no rational root), or that it gives uniqueness.",
   "provenance": "authored from main proof (Cycle 20 WS-C)"
  },
  "2": {
   "objectives": [
    "Prove the IVT rigorously from completeness (existence of suprema) and ε–δ continuity",
    "Locate exactly where each hypothesis is used"
   ],
   "steps": [
    {
     "title": "Where this proof sits",
     "body": "Logical ancestry: Definitions — continuity and completeness (least upper bound property) → The set S = {x ∈ [a,b] : f(x) ≤ y} and c = sup S → Two ε–δ exclusions (f(c) > y and f(c) < y both impossible) → Theorem — every intermediate value is attained.",
     "why": "Completeness of ℝ provides the candidate point c; continuity alone cannot."
    },
    {
     "title": "Step 1",
     "body": "Let f : [a,b] → ℝ be continuous, f(a) ≤ y ≤ f(b). Set S = {x ∈ [a,b] : f(x) ≤ y}. S is non-empty (a ∈ S) and bounded above by b, so by completeness c := sup S exists and c ∈ [a,b].",
     "why": "The least-upper-bound property of ℝ is what makes c available."
    },
    {
     "title": "Step 2",
     "body": "Suppose f(c) > y. Let ε = f(c) − y > 0. By continuity at c there is δ > 0 with f(x) > y for all x ∈ [a,b] with |x − c| < δ. Then no point of S lies in (c − δ, c], so sup S ≤ c − δ < c (or S ∩ (c−δ, c] = ∅ forces a smaller upper bound), contradicting c = sup S. Hence f(c) ≤ y.",
     "why": "Continuity turns the strict inequality f(c) > y into a whole excluded interval, contradicting leastness of the upper bound."
    },
    {
     "title": "Step 3",
     "body": "Suppose f(c) < y. Then c ≠ b (as f(b) ≥ y), so c < b. Let ε = y − f(c) > 0; continuity gives δ > 0 with f(x) < y for x ∈ [a,b], |x − c| < δ. Points x with c < x < min(b, c + δ) lie in S, contradicting c being an upper bound of S. Hence f(c) ≥ y. Combined with Step 2, f(c) = y. ∎",
     "why": "Continuity turns f(c) < y into points of S beyond c, contradicting c being an upper bound at all."
    }
   ],
   "misconceptions": "Assuming the IVT constructs the root or gives uniqueness; assuming it holds over ℚ (it fails there — completeness is essential); applying it to discontinuous f.",
   "provenance": "authored from Cycle 20 admission brief (sup proof + bisection intuition); no prior model record"
  }
 }
}
````

## 8. Fresh suite outputs + break-proofs

All outputs captured fresh for this pack (6 Dec 2026, after the Cycle 20b rebuild). run_all_checks.txt is summarised by its step verdicts; steps 1–3 outputs follow in full.

### 8.1 run_all_checks.py step verdicts (verbatim)

````
RESULT: ALL TESTS PASS
[PASS] model suite (T1-T19)
[PASS] pipeline unit suite
RESULT: ALL CHECKS PASS
[PASS] generated-HTML suite (R0-R24)
RESULT: ALL CHECKS PASS
RESULT: FRESH — generated-prototype-v20.html matches the model and latest.json.
[PASS] committed HTML freshness
[PASS] model query
[PASS] chain verify-only
RESULT: ANCHOR HISTORY OK — anchor pins the HEAD model, continuity holds, no count decreased
[PASS] anchor history
PRE-FLIGHT OK: all 7 checks passed.
````

### 8.2 model/test_model.py output (full)

````
PASS T4a no duplicate IDs — 178 ids, 178 unique
PASS T4b every MN- reference resolves — missing: []
PASS T4c no duplicate contributor names — 16 contributors, names unique
PASS T1 every edge has a resolvable source — 25 edges, 0 without a source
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
PASS T3 two-source rule MN-THM-000011 (PROVED) — 3 independent parties: ['Mathlib community', 'University of Louisiana / Ilioaea', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000012 (PROVED) — 3 independent parties: ['Mathlib community', 'OpenStax', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000013 (PROVED) — 4 independent parties: ['Georg Cantor / Jahresbericht DMV', 'Mathlib community', 'NYU / Cian Dorr', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000014 (PROVED) — 4 independent parties: ['Mathlib community', 'OpenStax', 'Wikipedia community', 'Wolfram MathWorld / Eric W. Weisstein']
PASS T3 two-source rule MN-THM-000015 (PROVED) — 3 independent parties: ['Brilliant', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000016 (PROVED) — 4 independent parties: ['Bernard Bolzano / DML-CZ (Czech Digital Mathematics Library)', 'Mathlib community', 'UCLA (MATH 131BH course notes)', 'Wikipedia community']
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
PASS T5a MN-THM-000011 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000019 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000012 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000020 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000022 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000013 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000021 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000014 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000023 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000024 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000015 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000025 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000026 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000016 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000027 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000028 has own ancestry + 5 evidence dims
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
PASS T6a MN-PRF-000019 dim3 present has a successful run, standard axioms — run MN-VRF-000013
PASS T6a MN-PRF-000020 dim3 present has a successful run, standard axioms — run MN-VRF-000014
PASS T6a MN-PRF-000021 dim3 present has a successful run, standard axioms — run MN-VRF-000015
PASS T6a MN-PRF-000023 dim3 present has a successful run, standard axioms — run MN-VRF-000016
PASS T6a MN-PRF-000025 dim3 present has a successful run, standard axioms — run MN-VRF-000017
PASS T6a MN-PRF-000027 dim3 present has a successful run, standard axioms — run MN-VRF-000018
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
PASS T6b MN-FML-000012 (proof MN-PRF-000019) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000013 (proof MN-PRF-000020) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000014 (proof MN-PRF-000021) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000015 (proof MN-PRF-000023) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000016 (proof MN-PRF-000025) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000017 (proof MN-PRF-000027) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T7 no NQE / Theorem 8.7 as content — scope_note exclusion mention only
PASS T7b no theorem/proof record for NQE
PASS T8 AI-discovery claims require human review — bad: []
PASS T9a every status_source of MN-THM-000001 actually supports it — 5 sources all support MN-THM-000001
PASS T9a every status_source of MN-THM-000002 actually supports it — 5 sources all support MN-THM-000002
PASS T9a every status_source of MN-THM-000003 actually supports it — 4 sources all support MN-THM-000003
PASS T9a every status_source of MN-THM-000004 actually supports it — 5 sources all support MN-THM-000004
PASS T9a every status_source of MN-THM-000005 actually supports it — 4 sources all support MN-THM-000005
PASS T9a every status_source of MN-THM-000006 actually supports it — 4 sources all support MN-THM-000006
PASS T9a every status_source of MN-THM-000007 actually supports it — 4 sources all support MN-THM-000007
PASS T9a every status_source of MN-THM-000008 actually supports it — 4 sources all support MN-THM-000008
PASS T9a every status_source of MN-THM-000009 actually supports it — 3 sources all support MN-THM-000009
PASS T9a every status_source of MN-THM-000010 actually supports it — 3 sources all support MN-THM-000010
PASS T9a every status_source of MN-THM-000011 actually supports it — 3 sources all support MN-THM-000011
PASS T9a every status_source of MN-THM-000012 actually supports it — 3 sources all support MN-THM-000012
PASS T9a every status_source of MN-THM-000013 actually supports it — 4 sources all support MN-THM-000013
PASS T9a every status_source of MN-THM-000014 actually supports it — 4 sources all support MN-THM-000014
PASS T9a every status_source of MN-THM-000015 actually supports it — 3 sources all support MN-THM-000015
PASS T9a every status_source of MN-THM-000016 actually supports it — 4 sources all support MN-THM-000016
PASS T9a2 source MN-SRC-000001 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000002 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000003 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000004 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000005 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000006 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000007 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000008 supports_theorems reciprocated by each theorem's status_sources — 16 theorem(s) reciprocate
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
PASS T9a2 source MN-SRC-000031 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000032 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000033 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000034 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000035 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000036 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000037 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000038 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000039 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000040 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000041 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000042 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000043 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000044 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000045 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000046 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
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
PASS T9b verified formal proof MN-FML-000012 has a passing MN-VRF — logs=['MN-VRF-000013'] latest=success
PASS T9b verified formal proof MN-FML-000013 has a passing MN-VRF — logs=['MN-VRF-000014'] latest=success
PASS T9b verified formal proof MN-FML-000014 has a passing MN-VRF — logs=['MN-VRF-000015'] latest=success
PASS T9b verified formal proof MN-FML-000015 has a passing MN-VRF — logs=['MN-VRF-000016'] latest=success
PASS T9b verified formal proof MN-FML-000016 has a passing MN-VRF — logs=['MN-VRF-000017'] latest=success
PASS T9b verified formal proof MN-FML-000017 has a passing MN-VRF — logs=['MN-VRF-000018'] latest=success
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
PASS T9c MN-PRF-000019 formalisation belongs to this proof — formal proof MN-FML-000012 proof_id=MN-PRF-000019
PASS T9c MN-PRF-000020 formalisation belongs to this proof — formal proof MN-FML-000013 proof_id=MN-PRF-000020
PASS T9c MN-PRF-000021 formalisation belongs to this proof — formal proof MN-FML-000014 proof_id=MN-PRF-000021
PASS T9c MN-PRF-000023 formalisation belongs to this proof — formal proof MN-FML-000015 proof_id=MN-PRF-000023
PASS T9c MN-PRF-000025 formalisation belongs to this proof — formal proof MN-FML-000016 proof_id=MN-PRF-000025
PASS T9c MN-PRF-000027 formalisation belongs to this proof — formal proof MN-FML-000017 proof_id=MN-PRF-000027
PASS T10a manifest count matches theorems — manifest=16 actual=16
PASS T10b theorems ids contiguous from 1 (deletion breaks this) — ids=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016']
PASS T10a manifest count matches proofs — manifest=28 actual=28
PASS T10b proofs ids contiguous from 1 (deletion breaks this) — ids=['MN-PRF-000001', 'MN-PRF-000002', 'MN-PRF-000003', 'MN-PRF-000004', 'MN-PRF-000005', 'MN-PRF-000006', 'MN-PRF-000007', 'MN-PRF-000008', 'MN-PRF-000009', 'MN-PRF-000010', 'MN-PRF-000011', 'MN-PRF-000012', 'MN-PRF-000013', 'MN-PRF-000014', 'MN-PRF-000015', 'MN-PRF-000016', 'MN-PRF-000017', 'MN-PRF-000018', 'MN-PRF-000019', 'MN-PRF-000020', 'MN-PRF-000021', 'MN-PRF-000022', 'MN-PRF-000023', 'MN-PRF-000024', 'MN-PRF-000025', 'MN-PRF-000026', 'MN-PRF-000027', 'MN-PRF-000028']
PASS T10a manifest count matches formal_proofs — manifest=17 actual=17
PASS T10b formal_proofs ids contiguous from 1 (deletion breaks this) — ids=['MN-FML-000001', 'MN-FML-000002', 'MN-FML-000003', 'MN-FML-000004', 'MN-FML-000005', 'MN-FML-000006', 'MN-FML-000007', 'MN-FML-000008', 'MN-FML-000009', 'MN-FML-000010', 'MN-FML-000011', 'MN-FML-000012', 'MN-FML-000013', 'MN-FML-000014', 'MN-FML-000015', 'MN-FML-000016', 'MN-FML-000017']
PASS T10a manifest count matches verification_runs — manifest=18 actual=18
PASS T10b verification_runs ids contiguous from 1 (deletion breaks this) — ids=['MN-VRF-000001', 'MN-VRF-000002', 'MN-VRF-000003', 'MN-VRF-000004', 'MN-VRF-000005', 'MN-VRF-000006', 'MN-VRF-000007', 'MN-VRF-000008', 'MN-VRF-000009', 'MN-VRF-000010', 'MN-VRF-000011', 'MN-VRF-000012', 'MN-VRF-000013', 'MN-VRF-000014', 'MN-VRF-000015', 'MN-VRF-000016', 'MN-VRF-000017', 'MN-VRF-000018']
PASS T10a manifest count matches sources — manifest=46 actual=46
PASS T10b sources ids contiguous from 1 (deletion breaks this) — ids=['MN-SRC-000001', 'MN-SRC-000002', 'MN-SRC-000003', 'MN-SRC-000004', 'MN-SRC-000005', 'MN-SRC-000006', 'MN-SRC-000007', 'MN-SRC-000008', 'MN-SRC-000009', 'MN-SRC-000010', 'MN-SRC-000011', 'MN-SRC-000012', 'MN-SRC-000013', 'MN-SRC-000014', 'MN-SRC-000015', 'MN-SRC-000016', 'MN-SRC-000017', 'MN-SRC-000018', 'MN-SRC-000019', 'MN-SRC-000020', 'MN-SRC-000021', 'MN-SRC-000022', 'MN-SRC-000023', 'MN-SRC-000024', 'MN-SRC-000025', 'MN-SRC-000026', 'MN-SRC-000027', 'MN-SRC-000028', 'MN-SRC-000029', 'MN-SRC-000030', 'MN-SRC-000031', 'MN-SRC-000032', 'MN-SRC-000033', 'MN-SRC-000034', 'MN-SRC-000035', 'MN-SRC-000036', 'MN-SRC-000037', 'MN-SRC-000038', 'MN-SRC-000039', 'MN-SRC-000040', 'MN-SRC-000041', 'MN-SRC-000042', 'MN-SRC-000043', 'MN-SRC-000044', 'MN-SRC-000045', 'MN-SRC-000046']
PASS T10a manifest count matches dependencies — manifest=25 actual=25
PASS T10b dependencies ids contiguous from 1 (deletion breaks this) — ids=['MN-DEP-000001', 'MN-DEP-000002', 'MN-DEP-000003', 'MN-DEP-000004', 'MN-DEP-000005', 'MN-DEP-000006', 'MN-DEP-000007', 'MN-DEP-000008', 'MN-DEP-000009', 'MN-DEP-000010', 'MN-DEP-000011', 'MN-DEP-000012', 'MN-DEP-000013', 'MN-DEP-000014', 'MN-DEP-000015', 'MN-DEP-000016', 'MN-DEP-000017', 'MN-DEP-000018', 'MN-DEP-000019', 'MN-DEP-000020', 'MN-DEP-000021', 'MN-DEP-000022', 'MN-DEP-000023', 'MN-DEP-000024', 'MN-DEP-000025']
PASS T10a manifest count matches contributors — manifest=16 actual=16
PASS T10b contributors ids contiguous from 1 (deletion breaks this) — ids=['MN-CON-000001', 'MN-CON-000002', 'MN-CON-000003', 'MN-CON-000004', 'MN-CON-000005', 'MN-CON-000006', 'MN-CON-000007', 'MN-CON-000008', 'MN-CON-000009', 'MN-CON-000010', 'MN-CON-000011', 'MN-CON-000012', 'MN-CON-000013', 'MN-CON-000014', 'MN-CON-000015', 'MN-CON-000016']
PASS T10a manifest count matches pathways — manifest=4 actual=4
PASS T10b pathways ids contiguous from 1 (deletion breaks this) — ids=['MN-PTH-000001', 'MN-PTH-000002', 'MN-PTH-000003', 'MN-PTH-000004']
PASS T10a manifest count matches concepts — manifest=6 actual=6
PASS T10a manifest count matches ai_agents — manifest=1 actual=1
PASS T10b ai_agents ids contiguous from 1 (deletion breaks this) — ids=['MN-AGT-000001']
PASS T10a manifest count matches guided_paths — manifest=1 actual=1
PASS T10b guided_paths ids contiguous from 1 (deletion breaks this) — ids=['MN-GP-000001']
PASS T10c revision_history of MN-THM-000001 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000002 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6]
PASS T10c revision_history of MN-THM-000003 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000004 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000005 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000006 contiguous from 1 — versions=[1, 2, 3, 4]
PASS T10c revision_history of MN-THM-000007 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000008 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000009 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000010 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000011 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000012 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000013 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000014 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000015 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000016 contiguous from 1 — versions=[1]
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
PASS T10c revision_history of MN-PRF-000012 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-PRF-000013 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-PRF-000014 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000015 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000016 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000017 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000018 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000019 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000020 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000021 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000022 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000023 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000024 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000025 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000026 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000027 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000028 contiguous from 1 — versions=[1]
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
PASS T10c revision_history of MN-FML-000012 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000013 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000014 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000015 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000016 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000017 contiguous from 1 — versions=[1]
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
PASS T10c revision_history of MN-VRF-000013 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000014 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000015 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000016 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000017 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000018 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000006 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000007 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000008 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8]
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
PASS T10c revision_history of MN-SRC-000031 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000032 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000033 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000034 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000035 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000036 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000037 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000038 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000039 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000040 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000041 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000042 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000043 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000044 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000045 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000046 contiguous from 1 — versions=[1]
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
PASS T10c revision_history of MN-DEP-000020 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000021 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000022 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000023 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000024 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000025 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000006 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000007 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000008 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000009 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000010 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000011 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000012 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000013 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000014 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000015 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000016 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PTH-000001 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-PTH-000002 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-PTH-000003 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8]
PASS T10c revision_history of MN-PTH-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of c-prime contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of c-div contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of c-contra contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of c-induct contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of c-right contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of c-cont contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-AGT-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-GP-000001 contiguous from 1 — versions=[1]
PASS T10d revision_chain recomputes (hash chain over current versions) — 178 entries, 178 records
PASS T10f chain anchor matches the model (tip + cumulative tip + length + model SHA + manifest counts) — anchor tip=cda8452cd202 model tip=cda8452cd202 anchor cumulative=a8d541dbc140 current=a8d541dbc140 anchor model sha=5eb9243e309a current=5eb9243e309a
PASS T10e dated tombstone for the intentional NQE 8.7 removal — 1 tombstone(s)
PASS T10g anchor pins tombstones + environment hashes, tombstone count and per-tombstone hashes — anchor tombstones=3f7472b17ed6 current=3f7472b17ed6 anchor env=cf5c98803df0 current=cf5c98803df0 anchor count=1 actual=1 anchor tombstone_hashes=['64ef62fe'] current=['64ef62fe']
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
PASS T11a publication_reference of MN-THM-000011 resolves to MN-SRC keys with URLs — ['MN-SRC-000032', 'MN-SRC-000031']
PASS T11a publication_reference of MN-THM-000012 resolves to MN-SRC keys with URLs — ['MN-SRC-000033', 'MN-SRC-000034']
PASS T11a publication_reference of MN-THM-000013 resolves to MN-SRC keys with URLs — ['MN-SRC-000036', 'MN-SRC-000037']
PASS T11a publication_reference of MN-THM-000014 resolves to MN-SRC keys with URLs — ['MN-SRC-000038', 'MN-SRC-000039']
PASS T11a publication_reference of MN-THM-000015 resolves to MN-SRC keys with URLs — ['MN-SRC-000041', 'MN-SRC-000042']
PASS T11a publication_reference of MN-THM-000016 resolves to MN-SRC keys with URLs — ['MN-SRC-000045', 'MN-SRC-000044']
PASS T11b MN-PRF-000003 peer-reviewed 'present' backed by a qualifying source — ref=MN-SRC-000007 source_type=peer_reviewed_journal
PASS T11b MN-PRF-000021 peer-reviewed 'present' backed by a qualifying source — ref=MN-SRC-000036 source_type=peer_reviewed_journal
PASS T12a latest.json exists and parses
PASS T12b latest.json result is PASS/FAIL/ERROR — result=PASS
PASS T12c latest.json run_file exists in runs/ — run_file=run-20261206T165059156430Z.json
PASS T12d latest.json run_finished_utc is a valid ISO timestamp — run_finished_utc=2026-12-06T16:50:59.156272+00:00
PASS T12e latest.json verify_file_sha256 == model pin == on-disk file hash — latest=938123ee6839 model=938123ee6839 disk=938123ee6839
PASS T12e latest.json test_file_sha256 == model pin == on-disk file hash — latest=6aba60dad635 model=6aba60dad635 disk=6aba60dad635
PASS T12f latest.json is byte-identical to runs/<run_file> on disk — run file sha=893a47faef8f latest sha=893a47faef8f
PASS T12g latest.json OBSERVED lean_toolchain / mathlib_rev match the model pins — observed toolchain=leanprover/lean4:v4.36.0 mathlib=fc4f59e577fe pinned toolchain=4.36.0 model toolchain=4.36.0 model mathlib=fc4f59e577fe
PASS T13a theorem statements non-empty and distinct — 16 statements, 16 distinct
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
PASS T13b MN-THM-000011 author resolves to a contributor or 'unknown' — author=['MN-CON-000009', 'MN-CON-000010']
PASS T13c MN-THM-000011 date present — date=1622 (first written reference); 1834 (Dirichlet's formal treatment)
PASS T13d MN-THM-000011 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000012 author resolves to a contributor or 'unknown' — author=['MN-CON-000011', 'MN-CON-000012']
PASS T13c MN-THM-000012 date present — date=c. 1000 (first appearance); 1654 (rigorous proof)
PASS T13d MN-THM-000012 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000013 author resolves to a contributor or 'unknown' — author=['MN-CON-000013']
PASS T13c MN-THM-000013 date present — date=1891
PASS T13d MN-THM-000013 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000014 author resolves to a contributor or 'unknown' — author=['MN-CON-000014']
PASS T13c MN-THM-000014 date present — date=c. 1350
PASS T13d MN-THM-000014 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000015 author resolves to a contributor or 'unknown' — author=['MN-CON-000015']
PASS T13c MN-THM-000015 date present — date=1821 (Cauchy's general proof); two-variable case implicit in Euclid, Elements V.25
PASS T13d MN-THM-000015 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000016 author resolves to a contributor or 'unknown' — author=['MN-CON-000016']
PASS T13c MN-THM-000016 date present — date=1817
PASS T13d MN-THM-000016 statement is not another record's title/author/date — statement looks swapped with another record's title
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
PASS T13e dependency MN-DEP-000020 endpoints resolve — theorem:MN-THM-000011 -> concept:c-contra
PASS T13e dependency MN-DEP-000021 endpoints resolve — theorem:MN-THM-000012 -> concept:c-induct
PASS T13e dependency MN-DEP-000022 endpoints resolve — theorem:MN-THM-000013 -> concept:c-contra
PASS T13e dependency MN-DEP-000023 endpoints resolve — theorem:MN-THM-000014 -> concept:c-induct
PASS T13e dependency MN-DEP-000024 endpoints resolve — theorem:MN-THM-000016 -> concept:c-cont
PASS T13e dependency MN-DEP-000025 endpoints resolve — theorem:MN-THM-000015 -> concept:c-induct
PASS T13f theorem→theorem MN-DEP relationships are valid spec §3.2.6 values — 5 theorem→theorem edges, relationships valid
PASS T13g every MN-DEP relationship is a valid spec §3.2.6 value — 25 dependencies, relationships valid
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
PASS T13f MN-THM-000011 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000011 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000012 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000012 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000013 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000013 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000014 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000014 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000015 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000015 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000016 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000016 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T14 formal_proofs mathlib_declaration == VerifyClassics.lean #print axioms declarations — lean=['EuclideanGeometry.angle_add_angle_add_angle_eq_pi', 'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two', 'Finset.sum_range_id', 'Fintype.exists_ne_map_eq_of_card_lt', 'Function.cantor_surjective', 'Int.gcd_eq_gcd_ab', 'Nat.Prime.dvd_mul', 'Nat.infinite_setOfPred_prime', 'Nat.primeFactorsList_unique', 'Real.geom_mean_le_arith_mean2_weighted', 'Real.not_summable_one_div_natCast', 'ZMod.pow_card_sub_one_eq_one', 'add_pow', 'geom_sum_eq', 'intermediate_value_Icc', 'irrational_sqrt_two', 'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero'] model=['EuclideanGeometry.angle_add_angle_add_angle_eq_pi', 'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two', 'Finset.sum_range_id', 'Fintype.exists_ne_map_eq_of_card_lt', 'Function.cantor_surjective', 'Int.gcd_eq_gcd_ab', 'Nat.Prime.dvd_mul', 'Nat.infinite_setOfPred_prime', 'Nat.primeFactorsList_unique', 'Real.geom_mean_le_arith_mean2_weighted', 'Real.not_summable_one_div_natCast', 'ZMod.pow_card_sub_one_eq_one', 'add_pow', 'geom_sum_eq', 'intermediate_value_Icc', 'irrational_sqrt_two', 'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero']
PASS T15 challenge_log schema on every theorem (L6)
PASS T16 computational_checks pinned to the recorded run (L5)
PASS T17 Proof Journey Levels 0-2 complete + provenance
PASS T18 guided_paths resolve to model records
PASS T19 target queue disjoint from admitted theorems

RESULT: ALL TESTS PASS
````

### 8.3 lean-test/test_verify_pipeline.py output (full)

````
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
test_classical_choice_in_bezout_fails_tightened_gate (__main__.TestPerDeclMaxAxiomGate.test_classical_choice_in_bezout_fails_tightened_gate) ... ok
test_classical_choice_in_cantor_fails_tightened_gate (__main__.TestPerDeclMaxAxiomGate.test_classical_choice_in_cantor_fails_tightened_gate) ... ok
test_current_map_passes_max_gate (__main__.TestPerDeclMaxAxiomGate.test_current_map_passes_max_gate) ... ok
test_cycle20_tight_bounds_match_observed_axioms (__main__.TestPerDeclMaxAxiomGate.test_cycle20_tight_bounds_match_observed_axioms) ... ok
test_dropping_an_axiom_still_passes_tightened_gate (__main__.TestPerDeclMaxAxiomGate.test_dropping_an_axiom_still_passes_tightened_gate) ... ok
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
Ran 75 tests in 2.036s

OK
````

### 8.4 model/test_prototype.py output (full)

````
MATHNET generated-HTML code/data test suite — MN-BL-02 (Cycle 4)
  html=/home/hatch/workspace/commercial/mathnet/model/generated-prototype-v20.html model=/home/hatch/workspace/commercial/mathnet/model/mathnet-model-v1.json
PASS R0 PROOFS/CONCEPTS/EDGES parse as JSON — proofs=list concepts=list edges=list
PASS R1 theorem count matches the model, MN- IDs match the model — 16 proofs, mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016'], model=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016']
PASS R2 0 quarantine matches (NQE / Theorem 8.7 / Jensen stability / Theorem 8 / Nonlinear Quantum Extensions / Thm 8.7, regex-scoped) — counts={'\\bNQE\\b': 0, 'Theorem\\s+8\\.7\\b': 0, 'Jensen\\s+stability': 0, 'Theorem\\s+8\\b': 0, 'Nonlinear\\s+Quantum\\s+Extensions': 0, '\\bThm\\.?\\s*8\\.7\\b': 0}
PASS R3 edges count matches model, all endpoints resolve — 25 edges in page, 25 in model, unresolved=[], field errors=[]
PASS R3b theorem->theorem edge sqrt2 -> pythagoras present — model theorem->theorem edges=5
PASS R4 evidence 5 rows per proof, labels + values match model — 16 proofs x 5 rows, values match model
PASS R5 back-nav + scroll-restoration code present (code-presence only, not a rendering check) — 11 needles present
PASS R6 lean code-block wrapping CSS present (.term pre) (code-presence only) — rule=found
PASS R6b evidence-cell wrapping CSS present (td.note) (code-presence only) — rule=found
PASS R7 footer model counts match the model — footer=('16', '28', '25', '5', '17', '18') expected=(16, 28, 25, 5, 17, 18); 'Data model:' paragraphs=1 (must be 1)
PASS R8 LEVELS visit arrays + POS (parsed) contain all theorem legacy ids — POS ids=['am-gm', 'angle-sum', 'bezout', 'binomial', 'cantor', 'euclid-lemma', 'fermat', 'fta', 'geom-sum', 'harmonic', 'ivt', 'pigeonhole', 'primes', 'pythagoras', 'sqrt2', 'sum'] visit ids=['am-gm', 'angle-sum', 'bezout', 'binomial', 'cantor', 'euclid-lemma', 'fermat', 'fta', 'geom-sum', 'harmonic', 'ivt', 'pigeonhole', 'primes', 'pythagoras', 'sqrt2', 'sum'] legacy=['am-gm', 'angle-sum', 'bezout', 'binomial', 'cantor', 'euclid-lemma', 'fermat', 'fta', 'geom-sum', 'harmonic', 'ivt', 'pigeonhole', 'primes', 'pythagoras', 'sqrt2', 'sum']
PASS R8b no duplicate MN- IDs or proof ids — mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016']
PASS R9 footer latest Lean re-run matches latest.json exactly (result + run file + run_finished_utc + sha prefix; banner iff FAIL/ERROR with result + timestamp + wording; FAIL banner only when no proof still claims verified and no formalised proof's dim3 is still present; footer note iff not PASS) — footer shows PASS — run-20261206T165059156430Z.json (2026-12-06T16:50:59.156272+00:00, sha 938123ee6839…); banner absent with result wording; footer note absent as required for PASS
PASS R10 checkTag matches the model (lean iff formal Lean verification present, else none) — 16 proofs, checkTag derived from dim3
PASS R11 emitted JavaScript parses (node --check on <script> + JSON parse of data blocks) — node --check OK (2 script block(s))
PASS R12 hero + Lean Centre + status-bar copy derived from the model (counts, evidence depth, last verification, manifesto verbatim, avatar once, VerifyClassics examples, axiom audit, run date) — 16 theorems, 16 formalised, 17 formal proofs
PASS R13 desktop graph geometry (LAYOUT glyph boxes + 2-unit margin, zero curve crossings, >=11px titles at 804px, canvas paint order labels last) — counts={'a_outside': 0, 'b_overlap': 0, 'c_core': 0, 'd_edge_label': 0, 'e_edge_overlap': 0, 'f_curve_crossings': 0}
PASS R14 graph + inspector interactivity present (canvas, mirror keyboard list, cones, pin-path, 7 tabs, levels, query box, filters) — 56 fragments + 7 tabs + levels ok
PASS R15 field-filter parity (options derived from the model: set equality, "All areas" first, model == page, both selects agree) — 16 fields, options == model fields ['Number theory', 'Algebra & series', 'Geometry', 'Combinatorics', 'Set theory & logic', 'Analysis']
PASS R16 narrow portrait layout (zero hard geometry violations, >=11px titles at 350px, aspect-fit stage, scroll pass-through) — counts={'a_outside': 0, 'b_overlap': 0, 'c_core': 0, 'd_edge_label': 0, 'e_edge_overlap': 0, 'f_curve_crossings': 0}
PASS R17 Research Lab segregation + honesty (disjoint ids, counts exclude preprints, banner verbatim, per-item chips + statements, quarantine regexes, RL-036 failure stated) — 39 preprints, 6 with Lean bundles, 0 human-refereed
PASS R18 AI/SI Breakthroughs guards (schema, two distinct sources, status enum, sourced numbers, Banzai bubbles verbatim, segregation, no proof language) — 14 breakthroughs, bubbles verbatim, sources linked
PASS R19 six-layer evidence derivations recomputed (layers, strength, depth, gate, status bar) — 16 theorems recomputed, bar matches
PASS R20 Established gate integrity in rendered data — gate counts {'ESTABLISHED': 16, 'UNDER_CHALLENGE': 0, 'NOT_ESTABLISHED': 0}
PASS R21 graph structural contract + cones vs Python BFS — cones + pin rows match BFS
PASS R22 View-in-Lean links pinned + Lean Centre queue — 17 queue rows, all permalinks pinned
PASS R23 query engine catalogue + Node suites + queue embed — catalogue + 3 Node suites pass
PASS R24 light-mode WCAG AA contrast + toggle persistence — all light pairs >= 4.5

RESULT: ALL CHECKS PASS
````

### 8.5 Node: cycle20-work/test_query_engine.js output

````
PASS match by legacy id
PASS match by synonym
PASS match by title
PASS match unknown -> null
PASS explain fta L0 kind
PASS explain cites record
PASS explain unauthored level falls back honestly
PASS path sqrt2->bezout directed exists
PASS path cites dep records
PASS path directed-absent but undirected found (via c-contra)
PASS path truly disconnected stated honestly
PASS foundational leader is bezout or euclid-lemma
PASS foundational counts transitive
PASS weakest first is Cantor (72)
PASS weakest lists L4 missing
PASS weakest notes Cantor L5 N/A
PASS missing lists queue + honesty note
PASS zero-axiom returns Cantor only
PASS search diagonal -> cantor first
PASS search synonym -> primes
PASS unknown -> refusal
PASS deterministic output
PASS citations for: Explain fta at level 0
PASS citations for: Most foundational results
PASS citations for: Weakest evidence trails
PASS citations for: Zero-axiom proofs
PASS citations for: diagonal
PASS citations for: path from sqrt2 to bezout

28 PASS, 0 FAIL
````

### 8.6 Node: cycle20-work/test_widgets.js output

````
PASS frac reduces
PASS frac negative den
PASS fracAdd
PASS fracPow
PASS decimal 1/3
PASS decimal 2/3 rounds
PASS decimal 1/2 exact
PASS decimal 22/7
PASS decimal carry
PASS decimal negative
PASS geom partial == closed form (5 ratios x n=1..20)
PASS geom S_5 r=1/2 = 31/16
PASS geom limit r=1/2 = 2
PASS geom limit r=2/3 = 3
PASS geom limit r=-1/2 = 2/3
PASS S_20 < 2 exactly
PASS cantor anti-diagonal differs (exhaustive 3x3)
PASS cantor example
PASS pi(10)=4
PASS pi(100)=25
PASS pi(200)=46
PASS sieve marks 29 prime, 27 not
PASS sieve 0,1 not prime

23 PASS, 0 FAIL
````

### 8.7 Node: cycle20-work/ws-d/test_graph_v2.js output

````
ok   bezierPoint endpoints and midpoint
ok   bezierDistance: on-curve ~0, far point large
ok   easeOutCubic endpoints + monotonic
ok   pinchView keeps anchored world point under midpoint
ok   pinchView clamps k to [kMin,kMax]
ok   clampView pulls an off-stage view back
ok   previewPlacement: right side when room
ok   previewPlacement: flips left at right edge, clamps inside
ok   previewPlacement: bottom clamp + oversized card clamp
ok   cones(fta): ancestors include euclid-lemma + bezout, not sqrt2
ok   cones(sqrt2): prereq cone includes fta + pythagoras chain
ok   cones(bezout): descendants include euclid-lemma, fta, sqrt2, fermat
ok   pinPathLayout(sqrt2): concepts top, target bottom, chain ordered
ok   hitTestNode: core hit, touch radius, miss
ok   hitTestEdge: point on curve hits, far point misses
ok   computeControl bows away from nearest non-incident node
     desktop stage 900x1242 fonts {"edge":13,"sub":12.5,"title":16} titlePx@804 14.29 counts {"a_outside":0,"b_overlap":0,"c_core":0,"d_edge_label":0,"e_edge_overlap":0,"f_curve_crossings":0} soft {"curve_vs_core":0,"curve_vs_edge_label":12,"f_segments":0}
ok   geometry 13 (real Cycle 19 model): desktop hard == 0, titles >= 11px at 804px stage
     narrow stage 560x1038 counts {"a_outside":0,"b_overlap":0,"c_core":0,"d_edge_label":0,"e_edge_overlap":0,"f_curve_crossings":0} soft {"curve_vs_core":4,"curve_vs_edge_label":13,"f_segments":0}
ok   geometry 13 narrow: node/edge-label checks clean, crossings reported
ok   determinism: layout twice -> byte-identical JSON
     desktop stage 933.5x1322 titlePx@804 13.78 counts {"a_outside":0,"b_overlap":0,"c_core":0,"d_edge_label":0,"e_edge_overlap":0,"f_curve_crossings":0}
     narrow counts {"a_outside":0,"b_overlap":0,"c_core":0,"d_edge_label":0,"e_edge_overlap":0,"f_curve_crossings":0}
ok   geometry 16 (synthetic Cycle 20 shape): desktop hard == 0, titles >= 11px at 804px stage
skip geometry 100 (set MATHNET_GRAPH_TEST=full)

20 passed, 0 failed
````

### 8.8 cycle20-work/break_proofs20.py (full)

````python
#!/usr/bin/env python3
"""Cycle 20 break-proofs: every new guard must FAIL on a mutated
input, and the Established gate must refuse a doctored build.
Scratch files only — shipped files are never touched."""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path('/home/hatch/workspace/commercial/mathnet')
HTML = (ROOT / 'model/generated-prototype-v20.html').read_text(
    encoding='utf-8')
results = []


def check(name, ok, detail=''):
    results.append((name, ok))
    print(('PASS ' if ok else 'FAIL ') + name
          + (f' — {detail}' if detail else ''))


def run_suite(html_text):
    with tempfile.NamedTemporaryFile(
            'w', suffix='.html', delete=False,
            encoding='utf-8') as tf:
        tf.write(html_text)
        path = tf.name
    r = subprocess.run(
        [sys.executable, 'model/test_prototype.py', path],
        capture_output=True, text=True, cwd=str(ROOT))
    Path(path).unlink(missing_ok=True)
    return r.stdout + r.stderr


def mutate(old, new, label, expect_fail, count=1):
    assert old in HTML, f'mutation anchor missing: {label}'
    out = run_suite(HTML.replace(old, new, count)
                    if count > 0 else HTML.replace(old, new))
    check(label, f'FAIL {expect_fail}' in out,
          'expected FAIL not found' if f'FAIL {expect_fail}' not in out
          else 'guard fired')


mutate('"strength": 75', '"strength": 74',
       'R19 break: strength drift', 'R19')
mutate('"gate": "ESTABLISHED"', '"gate": "NOT_ESTABLISHED"',
       'R20 break: NOT_ESTABLISHED rendered', 'R20')
mutate('"depth": 4, "gate": "ESTABLISHED", "mnId": "MN-THM-000002"',
       '"depth": 2, "gate": "ESTABLISHED", "mnId": "MN-THM-000002"',
       'R21 break: NODES depth drift', 'R21')
mutate('Irrational.lean#L139', 'Irrational.lean#L140',
       'R22 break: permalink line drift', 'R22', count=0)
mutate('only from verified model records.',
       'only from verified records.',
       'R23 break: refusal text drift', 'R23')
mutate('--ink:#111827', '--ink:#9AA3B2',
       'R24 break: light ink contrast', 'R24')
mutate('"fonts": {"title": 16.0', '"fonts": {"title": 8.0',
       'R13 break: desktop title size', 'R13')
mutate('"fonts": {"title": 18.0', '"fonts": {"title": 10.0',
       'R16 break: narrow title size', 'R16')

# --- Gate refusal + UNDER_CHALLENGE renderability (scratch builds) ---
src = (ROOT / 'model/build_prototype.py').read_text(encoding='utf-8')
cut = src.index('# ---- 13. Generated-HTML test suite')
base_src = src[:cut]
model = json.loads((ROOT / 'model/mathnet-model-v1.json')
                   .read_text(encoding='utf-8'))


def scratch_build(mutated_model):
    with tempfile.TemporaryDirectory() as td:
        mp = Path(td) / 'model.json'
        mp.write_text(json.dumps(mutated_model), encoding='utf-8')
        s = base_src.replace(
            'MODEL = str(_HERE / "mathnet-model-v1.json")',
            f'MODEL = {str(mp)!r}')
        s = s.replace(
            'open(_HERE / (OUT + ".tmp"), "w").write(html)',
            f'open({str(Path(td) / "out.html")!r}, "w").write(html)')
        g = {'__file__': str(ROOT / 'model/build_prototype.py'),
             '__name__': '__main__'}
        try:
            exec(compile(s, 'build_prototype.py', 'exec'), g)
        except AssertionError as e:
            return None, str(e)
        out = Path(td) / 'out.html'
        return (out.read_text(encoding='utf-8')
                if out.exists() else ''), ''


import copy
m1 = copy.deepcopy(model)
for p in m1['proofs']:
    if (p['theorem_id'] == 'MN-THM-000001'
            and p['route_class'] == 'main'):
        p['evidence']['formal_lean_verification']['value'] = 'absent'
html1, err1 = scratch_build(m1)
check('Gate refusal: L3 absent build refused',
      html1 is None and 'ESTABLISHED GATE REFUSAL' in err1,
      err1[:120])

m2 = copy.deepcopy(model)
for t in m2['theorems']:
    if t['id'] == 'MN-THM-000013':
        t['challenge_log'] = {
            'log_status': 'open',
            'independent_human_reviews': 0,
            'open_critical_challenges': 1,
            'entries': [{'kind': 'challenge', 'status': 'open',
                         'note': 'break-proof fixture'}]}
html2, err2 = scratch_build(m2)
check('UNDER_CHALLENGE renders amber (build succeeds)',
      bool(html2) and '"Under challenge"' in html2
      and '<b>1</b> Under Challenge' in html2
      and '<b>15</b> Established Proven Results' in html2,
      err2[:120])

fails = [n for n, ok in results if not ok]
print(f'\\n{len(results) - len(fails)}/{len(results)} break-proofs pass')
sys.exit(1 if fails else 0)
````

### 8.9 break_proofs20.py output (verbatim verdict lines)

````
PASS R19 break: strength drift — guard fired
PASS R20 break: NOT_ESTABLISHED rendered — guard fired
PASS R21 break: NODES depth drift — guard fired
PASS R22 break: permalink line drift — guard fired
PASS R23 break: refusal text drift — guard fired
PASS R24 break: light ink contrast — guard fired
PASS R13 break: desktop title size — guard fired
PASS R16 break: narrow title size — guard fired
PASS Gate refusal: L3 absent build refused — ESTABLISHED GATE REFUSAL (Cycle 20): theorem(s) MN-THM-000001 fail the L1+L2+L3 gate and must not render as Established.
PASS UNDER_CHALLENGE renders amber (build succeeds)
\n10/10 break-proofs pass
````

### 8.10 cycle20-work/break_proofs20b.py (full)

````python
#!/usr/bin/env python3
"""Cycle 20b break-proofs: Gemini Cycle 20 verdict Q2-Q5 guards
must FAIL on mutated inputs. Scratch files only — shipped files
are never touched.

Q2: L5 not_applicable allowlist (T16 + evidence_layers derivation)
Q3: run_comp_checks.py SHA pin in T16 (T12e style)
Q4: UNDER_CHALLENGE amber graph state (R20 NODES gate + branch)
Q5: mirrorIds visibility sync (Node assertion + R21 fragment)
"""
import copy
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path('/home/hatch/workspace/commercial/mathnet')
HTML = (ROOT / 'model/generated-prototype-v20.html').read_text(
    encoding='utf-8')
results = []


def check(name, ok, detail=''):
    results.append((name, ok))
    print(('PASS ' if ok else 'FAIL ') + name
          + (f' — {detail}' if detail else ''))


def run_proto(html_text):
    with tempfile.NamedTemporaryFile(
            'w', suffix='.html', delete=False,
            encoding='utf-8') as tf:
        tf.write(html_text)
        path = tf.name
    r = subprocess.run(
        [sys.executable, 'model/test_prototype.py', path],
        capture_output=True, text=True, cwd=str(ROOT))
    Path(path).unlink(missing_ok=True)
    return r.stdout + r.stderr


def mutate_html(old, new, label, expect_fail, count=1):
    assert old in HTML, f'mutation anchor missing: {label}'
    out = run_proto(HTML.replace(old, new, count)
                    if count > 0 else HTML.replace(old, new))
    check(label, f'FAIL {expect_fail}' in out,
          'expected FAIL not found'
          if f'FAIL {expect_fail}' not in out else 'guard fired')


# ---------- temp tree for test_model breaks (Q2/Q3) ----------
def make_tree(td):
    td = Path(td)
    (td / 'model').mkdir(parents=True)
    (td / 'lean-test' / 'runs').mkdir(parents=True)
    (td / 'lean-test' / 'leantest').mkdir(parents=True)
    for f in ('mathnet-model-v1.json', 'chain-anchor.json',
              'comp-checks-run.json', 'run_comp_checks.py',
              'target-queue.json'):
        shutil.copyfile(ROOT / 'model' / f, td / 'model' / f)
    latest = json.loads((ROOT / 'lean-test/runs/latest.json')
                        .read_text(encoding='utf-8'))
    shutil.copyfile(ROOT / 'lean-test/runs/latest.json',
                    td / 'lean-test/runs/latest.json')
    run_file = latest.get('run_file') or latest.get('file')
    if run_file:
        src = ROOT / 'lean-test/runs' / Path(run_file).name
        if src.is_file():
            shutil.copyfile(src, td / 'lean-test/runs' / src.name)
    (td / 'lean-test' / 'leantest' / 'Leantest').mkdir(parents=True)
    shutil.copyfile(
        ROOT / 'lean-test/leantest/Leantest/VerifyClassics.lean',
        td / 'lean-test/leantest/Leantest/VerifyClassics.lean')
    shutil.copyfile(ROOT / 'lean-test/Test.lean',
                    td / 'lean-test/Test.lean')
    return td


def run_model_suite(td):
    r = subprocess.run(
        [sys.executable, str(ROOT / 'model/test_model.py'),
         str(Path(td) / 'model/mathnet-model-v1.json')],
        capture_output=True, text=True, cwd=str(ROOT))
    return r.stdout + r.stderr


def sha(b):
    return hashlib.sha256(b).hexdigest()


# Q2: set AM-GM (MN-THM-000015) to not_applicable consistently in
# model + comp run (note + detail present) — only the allowlist
# may fire.
with tempfile.TemporaryDirectory() as td:
    make_tree(td)
    td = Path(td)
    comp = json.loads((td / 'model/comp-checks-run.json')
                      .read_text(encoding='utf-8'))
    comp['results']['MN-THM-000015']['status'] = 'not_applicable'
    comp['results']['MN-THM-000015']['note'] = (
        'Break-proof fixture: unjustified N/A claim.')
    comp_bytes = (json.dumps(comp, indent=1, ensure_ascii=False)
                  + '\n').encode('utf-8')
    (td / 'model/comp-checks-run.json').write_bytes(comp_bytes)
    model = json.loads((td / 'model/mathnet-model-v1.json')
                       .read_text(encoding='utf-8'))
    for t in model['theorems']:
        t['computational_checks']['run_sha256'] = sha(comp_bytes)
        if t['id'] == 'MN-THM-000015':
            t['computational_checks']['status'] = 'not_applicable'
            t['computational_checks']['note'] = (
                'Break-proof fixture: unjustified N/A claim.')
    (td / 'model/mathnet-model-v1.json').write_text(
        json.dumps(model, indent=1, ensure_ascii=False) + '\n',
        encoding='utf-8')
    out = run_model_suite(td)
    check('Q2 break: unallowlisted not_applicable (T16)',
          'FAIL T16' in out and 'outside the allowlist' in out,
          'allowlist guard fired' if 'outside the allowlist' in out
          else 'expected allowlist FAIL not found')

# Q2 derivation: evidence_layers must not renormalise an
# unallowlisted N/A; Cantor stays not_applicable.
sys.path.insert(0, str(ROOT / 'model'))
import evidence_layers as el  # noqa: E402

model = json.loads((ROOT / 'model/mathnet-model-v1.json')
                   .read_text(encoding='utf-8'))
comp_run = json.loads((ROOT / 'model/comp-checks-run.json')
                      .read_text(encoding='utf-8'))
amgm = next(t for t in model['theorems']
            if t['id'] == 'MN-THM-000015')
fake = copy.deepcopy(comp_run)
fake['results']['MN-THM-000015'] = {
    'status': 'not_applicable', 'note': 'fixture note',
    'summary': '', 'detail': ''}
layers = el.derive_layers(model, amgm, fake)
check('Q2 break: derivation treats unallowlisted N/A as absent',
      layers['L5']['status'] == 'absent'
      and el.evidence_strength(layers) == 65,
      f"L5={layers['L5']['status']} "
      f"strength={el.evidence_strength(layers)}")
cantor = next(t for t in model['theorems']
              if t['id'] == 'MN-THM-000013')
layers_c = el.derive_layers(model, cantor, comp_run)
check('Q2 control: Cantor N/A honoured + renormalised',
      layers_c['L5']['status'] == 'not_applicable'
      and el.evidence_strength(layers_c) == 72,
      f"L5={layers_c['L5']['status']} "
      f"strength={el.evidence_strength(layers_c)}")

# Q3: tamper the comp script and update every cross-reference
# consistently — only the hardcoded T16 pin may fire.
with tempfile.TemporaryDirectory() as td:
    make_tree(td)
    td = Path(td)
    script = (td / 'model/run_comp_checks.py').read_bytes() \
        + b'\n# break-proof tamper\n'
    (td / 'model/run_comp_checks.py').write_bytes(script)
    comp = json.loads((td / 'model/comp-checks-run.json')
                      .read_text(encoding='utf-8'))
    comp['script_sha256'] = sha(script)
    comp_bytes = (json.dumps(comp, indent=1, ensure_ascii=False)
                  + '\n').encode('utf-8')
    (td / 'model/comp-checks-run.json').write_bytes(comp_bytes)
    model = json.loads((td / 'model/mathnet-model-v1.json')
                       .read_text(encoding='utf-8'))
    for t in model['theorems']:
        t['computational_checks']['script_sha256'] = sha(script)
        t['computational_checks']['run_sha256'] = sha(comp_bytes)
    (td / 'model/mathnet-model-v1.json').write_text(
        json.dumps(model, indent=1, ensure_ascii=False) + '\n',
        encoding='utf-8')
    out = run_model_suite(td)
    check('Q3 break: tampered comp script vs T16 pin',
          'FAIL T16' in out and 'SHA != T16 pin' in out,
          'pin guard fired' if 'SHA != T16 pin' in out
          else 'expected pin FAIL not found')

# Q4a: NODES gate drift vs proof gate.
mutate_html('"gate": "ESTABLISHED", "mnId": "MN-THM-000015"',
            '"gate": "UNDER_CHALLENGE", "mnId": "MN-THM-000015"',
            'Q4 break: NODES gate drift (R20)', 'R20')
# Q4b: amber branch removed from emitted draw code.
mutate_html("gate === 'UNDER_CHALLENGE'", "gate === 'NEVER'",
            'Q4 break: amber branch removed (R20)', 'R20')

# Q4c: scratch UNDER_CHALLENGE build — bar excludes it, NODES
# carries the gate, badge present (extends break_proofs20).
src = (ROOT / 'model/build_prototype.py').read_text(
    encoding='utf-8')
cut = src.index('# ---- 13. Generated-HTML test suite')
base_src = src[:cut]


def scratch_build(mutated_model):
    with tempfile.TemporaryDirectory() as td:
        mp = Path(td) / 'model.json'
        mp.write_text(json.dumps(mutated_model), encoding='utf-8')
        s = base_src.replace(
            'MODEL = str(_HERE / "mathnet-model-v1.json")',
            f'MODEL = {str(mp)!r}')
        s = s.replace(
            'open(_HERE / (OUT + ".tmp"), "w").write(html)',
            f'open({str(Path(td) / "out.html")!r}, "w").write(html)')
        g = {'__file__': str(ROOT / 'model/build_prototype.py'),
             '__name__': '__main__'}
        try:
            exec(compile(s, 'build_prototype.py', 'exec'), g)
        except AssertionError as e:
            return None, str(e)
        out = Path(td) / 'out.html'
        return (out.read_text(encoding='utf-8')
                if out.exists() else ''), ''


m2 = copy.deepcopy(model)
for t in m2['theorems']:
    if t['id'] == 'MN-THM-000013':
        t['challenge_log'] = {
            'log_status': 'open',
            'independent_human_reviews': 0,
            'open_critical_challenges': 1,
            'entries': [{'kind': 'challenge', 'status': 'open',
                         'note': 'break-proof fixture'}]}
html2, err2 = scratch_build(m2)
check('Q4 scratch: UNDER_CHALLENGE excluded + amber-gated',
      bool(html2)
      and '<b>15</b> Established Proven Results' in html2
      and '<b>1</b> Under Challenge' in html2
      and '"gate": "UNDER_CHALLENGE", "mnId": "MN-THM-000013"'
      in html2
      and "gate === 'UNDER_CHALLENGE'" in html2,
      err2[:120])

# Q5a: Node mirrorIds assertion bites on a broken copy.
with tempfile.TemporaryDirectory() as td:
    td = Path(td)
    broken = (ROOT / 'model/graph_v2.js').read_text(
        encoding='utf-8').replace(
        "return !visSet || !!visSet[id];", "return true;")
    assert broken != (ROOT / 'model/graph_v2.js').read_text(
        encoding='utf-8')
    (td / 'graph_v2_broken.js').write_text(broken,
                                           encoding='utf-8')
    js = (
        "const G=require(process.argv[2]);"
        "const pos={a:{},b:{},c:{},d:{}};"
        "const vis={a:true,c:true};"
        "const got=G.mirrorIds(pos,vis);"
        "const exp=['a','c'];"
        "if(JSON.stringify(got)!==JSON.stringify(exp)){"
        "console.error('MISMATCH '+JSON.stringify(got));"
        "process.exit(1);}"
        "console.log('OK');")
    (td / 't.js').write_text(js, encoding='utf-8')
    r_good = subprocess.run(
        ['node', str(td / 't.js'),
         str(ROOT / 'model/graph_v2.js')],
        capture_output=True, text=True)
    r_bad = subprocess.run(
        ['node', str(td / 't.js'),
         str(td / 'graph_v2_broken.js')],
        capture_output=True, text=True)
    check('Q5 break: mirrorIds Node assertion bites',
          r_good.returncode == 0 and r_bad.returncode != 0,
          f"good={r_good.returncode} broken={r_bad.returncode}")

# Q5b: mirrorIds fragment removed from shipped HTML.
mutate_html('mirrorIds', 'mirrorIdx',
            'Q5 break: mirrorIds fragment absent (R21)', 'R21',
            count=0)

fails = [n for n, ok in results if not ok]
print(f'\n{len(results) - len(fails)}/{len(results)} '
      'break-proofs pass')
sys.exit(1 if fails else 0)
````

### 8.11 break_proofs20b.py output (verbatim verdict lines)

````
PASS Q2 break: unallowlisted not_applicable (T16) — allowlist guard fired
PASS Q2 break: derivation treats unallowlisted N/A as absent — L5=absent strength=65
PASS Q2 control: Cantor N/A honoured + renormalised — L5=not_applicable strength=72
PASS Q3 break: tampered comp script vs T16 pin — pin guard fired
PASS Q4 break: NODES gate drift (R20) — guard fired
PASS Q4 break: amber branch removed (R20) — guard fired
PASS Q4 scratch: UNDER_CHALLENGE excluded + amber-gated
PASS Q5 break: mirrorIds Node assertion bites — good=0 broken=1
PASS Q5 break: mirrorIds fragment absent (R21) — guard fired
9/9 break-proofs pass
````

### 8.12 cycle20-work/stage20b.py (full — Q1 staging)

````python
#!/usr/bin/env python3
"""Cycle 20b staging: add MN-DEP-000025 (AM-GM -> c-induct).

Gemini Cycle 20 verdict Q1: MN-THM-000015 rendered as an isolated
degree-0 node. The main proof (MN-PRF-000025, the square proof)
does not use induction, but the recorded independent route
MN-PRF-000026 (Cauchy forward-backward induction, 1821) does --
its technique field and every proof step are induction. Model
precedent records route-scoped edges (MN-DEP-000011 for the sqrt2
unique-factorisation route; MN-DEP-000005 for the modern
contradiction telling), so the honest record is a proves_using
edge scoped to MN-PRF-000026.

Writes the edited model to model/mathnet-model-v1.json WITHOUT
hand-bumping anything else; regenerate_chain.py then runs once
with --previous-model cycle20-work/base-model-cycle20.json.
"""
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model" / "mathnet-model-v1.json"
BASE = ROOT / "cycle20-work" / "base-model-cycle20.json"
BASE_ANCHOR = ROOT / "cycle20-work" / "base-anchor-cycle20.json"
ANCHOR = ROOT / "model" / "chain-anchor.json"

DEP = {
    "id": "MN-DEP-000025",
    "from_id": "MN-THM-000015",
    "from_kind": "theorem",
    "to_id": "c-induct",
    "to_kind": "concept",
    "relationship": "proves_using",
    "date_established": "1821",
    "author": ["MN-CON-000015"],
    "source": "MN-SRC-000042",
    "confidence": "traced",
    "notes": (
        "Route-scoped edge (Cycle 20b, Gemini Cycle 20 verdict Q1). "
        "The main proof (MN-PRF-000025, the square proof "
        "(sqrt(a)-sqrt(b))^2 >= 0) does not use induction. The "
        "recorded independent route MN-PRF-000026 -- Cauchy's "
        "forward-backward induction (Cours d'analyse, 1821, Note "
        "II Theorem 17) -- proves P(2), P(n) => P(2n) and "
        "P(n) => P(n-1), covering every n; its technique is "
        "induction throughout, and its conclusion includes the "
        "two-variable case. Brilliant states the proof in exactly "
        "this form ('We state the proof by Cauchy below' -- "
        "P(2) / P(n)=>P(2n) / P(n)=>P(n-1), 'known as "
        "forward-backward induction'). Same route-scoping pattern "
        "as MN-DEP-000011 (sqrt2 -> FTA via the "
        "unique-factorisation route MN-PRF-000006). The edge "
        "records that a recorded proof of this theorem uses "
        "induction; it does not claim the main proof does."
    ),
    "revision_history": [{
        "version": 1,
        "date": "2026-12-06",
        "by": "MN-AGT-000001",
        "reason": ("Cycle 20b: added answering Gemini's Cycle 20 "
                   "verdict Q1 — AM-GM (MN-THM-000015) rendered "
                   "degree-0 although its recorded Cauchy route "
                   "(MN-PRF-000026) is an induction proof."),
        "changes": "Created.",
    }],
}


def main():
    shutil.copyfile(MODEL, BASE)
    shutil.copyfile(ANCHOR, BASE_ANCHOR)
    m = json.loads(MODEL.read_text(encoding="utf-8"))
    ids = {d["id"] for d in m["dependencies"]}
    if DEP["id"] in ids:
        print("STAGE20B FAIL: MN-DEP-000025 already present",
              file=sys.stderr)
        return 1
    # sanity: the route really is induction, main proof is not
    prfs = {p["id"]: p for p in m["proofs"]}
    assert prfs["MN-PRF-000026"]["theorem_id"] == "MN-THM-000015"
    assert "induction" in prfs["MN-PRF-000026"]["technique"]
    assert "induction" not in prfs["MN-PRF-000025"]["technique"]
    assert not any(d["from_id"] == "MN-THM-000015"
                   for d in m["dependencies"]), \
        "AM-GM already has an edge — Q1 premise changed"
    m["dependencies"].append(DEP)
    MODEL.write_text(json.dumps(m, indent=1, ensure_ascii=False)
                     + "\n", encoding="utf-8")
    print(f"staged: dependencies {len(ids)} -> "
          f"{len(m['dependencies'])}; base saved to {BASE}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
````


--- END OF PACK ---
