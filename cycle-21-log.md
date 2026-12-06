# MATHNET Cycle 21 Log — Part A live-test fixes + Wave 3 admissions

Date: 6 Dec 2026 (evening). Coordinator build, disk-only.
Jake's blanket approval (6 Dec ~3:47pm) covers this build and
the Lean toolchain run. No GitHub push, artifact build/share,
deploy, or shared-Doc write was made in this cycle; the parent
handles the Gemini verdict turn, upload, CI, live check and
deploy.

## 1. Outcome

- Prototype: `model/generated-prototype-v21.html` —
  **898,973 bytes, SHA-256
  `f53be419fc7ba3d4bcdf6c1dbd9ba752bf9a7af5e2f8e00d76604730db53b9d8`**,
  generator-shipped (never hand-edited); the generator's
  internal suite passes on the shipped output.
- Counts: **21 theorems / 38 proofs / 23 formal proofs / 24
  verification runs / 38 dependencies (12 theorem→theorem) /
  58 sources / 22 contributors / 7 concepts / 4 pathways /
  1 guided path.**
- Chain: **178 → 237 entries**, ONE regeneration from the
  Cycle 20b base (`cycle21-work/base-model-cycle20b.json`);
  cumulative `7991565babdcb15135204491975e3c1279cdd6c422ea0b54ba7371b464ec0918`;
  model SHA `cd3773bd6ae3ffacd3c673e7e55ed405962ea0e31daeda817e4d7cb554049e3b`;
  anchor SHA `462a5725d0cf00c41f7e404e409b73097c9d8cfcee831037b77ec678ab54946c`.
- Six-layer status bar truth: **21 Established Proven Results ·
  0 Conjectures · 0 Open Problems · Average Evidence Depth:
  5.0 of 6 layers · Mean Strength 75/100 · Last formal
  verification: 6 Dec 2026, 7:21pm UTC** (mean depth
  104/21 = 4.952 → 5.0; mean strength 1572/21 = 74.857 → 75;
  recomputed by R19 for all 21 theorems). "Human checked"
  still held back: L4 independent re-verification is 0/21
  (MN-BL-11) and every `human_review_status` is unreviewed.
- Pre-flight: **PRE-FLIGHT OK 7/7** vs the Cycle 20b base
  (model T1–T19: 703 PASS; pipeline unit suite: 77 tests OK;
  generated-HTML R0–R25: 29 PASS; committed-HTML freshness;
  model query; chain verify-only; anchor history).

## 2. Part A — live-test fix bundle (WS-A)

All nine fixes implemented in the generator/JS/CSS, guarded,
and break-proven (`cycle21-work/ws-a/break_partA.py` 18/18;
Node suites `test_partA_query.js` 47 PASS, `test_partA_graph.js`
29 PASS; Cycle 20 Node regressions 28/28, 23/23, 20/20).

1. **Keyboard focus visibility.** Canvas double ring (outer ink
   + inner accent + halo) and bold accent label for the focused
   node (`model/graph_v2.js:570`); pure `focusHighlight` /
   `focusRingSpec` / `ensureVisibleView` (:178/:186/:196) centre
   off-stage nodes. The mirror is now a stage overlay whose
   buttons stay individually clipped until `:focus-visible`
   pops the focused one out as a labelled chip with a 3px
   outline (`model/cycle20.css:57`) — the old 1px `sr-only`
   box clipped focus entirely. R25 guards the wiring.
2. **Ask dependencies.** `qDeps`/`qDependents`/`matchNode`
   (`model/query_engine.js:305`) cover "what does X depend/rely
   on", "on what does X depend", "what X depends on", "what is
   X built/based/founded on", "prerequisites of/for X",
   "dependencies of X", "what does X need", and dependents
   forms ("what uses/depends on X", "which theorems use X",
   "what is built/rests on X", "dependents of X"). Trailing
   "?" is stripped — the placeholder example "What does the
   Fundamental Theorem of Arithmetic depend on?" previously
   fell through to search; it now returns direct prerequisites
   with edge words + MN-DEP citations + transitive cone, and
   is also a clickable chip (`model/build_prototype.py:3113`).
   Refusal string byte-identical.
3. **Live graph search.** Found broken: `graph_wiring.js`
   called a non-existent `searchTheorems` (Enter threw). New
   ranked pure matcher (`model/query_engine.js:610`) matches
   title/statement/plain/technique/author/field/MN-id/synonyms
   + concepts by label/sub/definition. The `input` event
   filters live (`model/graph_wiring.js:224`): non-matches
   hide, mirror + counter stay in sync ("Showing X of 21
   theorems matching …"), concept hits keep their
   user-theorems visible; Enter selects the best match.
4. **Filter auto-refit.** Pure `visibleBox`/`fitViewToBox`
   (`model/graph_v2.js:209`); every `applyVisibility` refits
   to visible nodes; Reset returns fit-all.
5. **Deep links.** `#proof=` accepts slug and `MN-THM-000013`
   (any case) via `resolveProofRef`; `#lab=RL-001` /
   `#ai=AI-001` case-normalised; `#view=…` incl. contribute.
   Pure block between `C21-HASH-PURE` markers
   (`model/build_prototype.py:3453`) is extracted from the
   shipped HTML and Node-tested by R25 (18 cases incl.
   round-trips). Selection and clear update the hash via
   `replaceState` (`model/graph_wiring.js:59`). Honest limit:
   the hash lives in the artifact iframe document; whether the
   muse.ai wrapper URL propagates it cannot be verified
   from this VM — parent live check.
6. **Evidence table.** The 320px inspector clipped the third
   column. Detail view: `table-layout:fixed` 30/20/50 + wrap;
   inspector: always stacked layer cards; ≤760px detail
   stacks too (`model/cycle20.css:113`); status cell classed
   `ev-status` (`model/detail_v20.js:84`), chip wraps.
7. **HUMAN-DISCOVERED contrast.** Root cause:
   `.badge.human{color:#cfe0e4}` with no light override =
   1.23:1 in light mode. Fixed to `#334155` = 9.39:1
   (`model/cycle20.css:37`); explicit `.badge.challenge`
   amber added. R24 extended to compute every badge variant,
   chip family, status chips and sub-badge in both themes
   from the shipped CSS — all ≥4.5:1.
8. **Canvas blank-after-scroll.** `drawDecision` zero-size
   guard + deferred layout (`pendingLayout`) + coalescing rAF
   scheduler (`model/graph_v2.js:238`); redraw on
   scroll/resize/`visibilitychange`/`data-theme`
   MutationObserver/ResizeObserver/IntersectionObserver
   (:934). Pure guard + scheduler Node-tested; R25 guards.
9. **Levels copy.** Nav + heading → "Proof Journey · Levels
   0–4"; detail heading "Levels 0–4 (five levels)"; Journey
   intro distinguishes per-proof Levels 0–4 from the maturity
   ladder, which keeps its accurate "Maturity ladder — Levels
   1 to 4" heading (R25 asserts both + stale-string absence).

## 3. Part B — Wave 3 admissions (WS-B)

Five theorems admitted via the full Admission Checklist.
Declarations grepped at pinned Mathlib `fc4f59e`; ≥2
independent source parties opened live per theorem (12 new
sources MN-SRC-000047..58, quotes recorded in
`cycle21-work/ws-b/admissions-notes.md` and each record's
`verified_live`). Levels 0–2 authored; Levels 3–4
generator-derived from the exact formal statements. Six-layer
day-1 for all five: L1/L2/L3/L5/L6 present, **L4 absent**
(MN-BL-11), peer review absent (no peer-reviewed source used),
human review unreviewed, strength 75, depth 5/6, gate
ESTABLISHED.

| # | Theorem | Declaration (fc4f59e) | Credit | Edges |
|---|---|---|---|---|
| 17 | Wilson MN-THM-000017 | `Nat.prime_iff_fac_equiv_neg_one` Wilson.lean:127 (full biconditional; `ZMod.wilsons_lemma` forward-only rejected) | Ibn al-Haytham c.1000 + Lagrange 1771 (Wilson/Waring 1770 note-only) | c-prime depends_on, c-div uses_definition, →Bézout proves_using, →Euclid's lemma proves_using |
| 18 | CRT MN-THM-000018 | `ZMod.chineseRemainder` Data/ZMod/Basic.lean:888 (coprime-pair ring iso) | Sunzi 3rd–5th c. + Qin Jiushao 1247 | →Bézout proves_using, →Euclid's lemma proves_using, c-div uses_definition |
| 19 | Euler MN-THM-000019 | `Nat.ModEq.pow_totient` FieldTheory/Finite/Basic.lean:531 | Euler 1763 (**MN-CON-000003 reused**, no duplicate) | →Fermat generalises, →Bézout proves_using, c-div uses_definition |
| 20 | Rational Root MN-THM-000020 | `num_dvd_of_is_root`:68 + `den_dvd_of_is_root`:88 RationalRoot.lean, one conjunction example at ℤ/ℚ | **"unknown"** plainly (Descartes credit in note; Girard 1629 searched, unsourced for this theorem, not claimed) | →Euclid's lemma proves_using, c-div uses_definition |
| 21 | Cauchy–Schwarz MN-THM-000021 | `abs_real_inner_le_norm` InnerProductSpace/Basic.lean:474 (general inner-product form primary; Finset sum form = independent route + L5 form, cited NOT primary) | Cauchy 1821 (reused) + Bunyakovsky 1859 + Schwarz **1888** (sourced date; brief said 1885) | new concept c-inner depends_on |

IDs minted: THM 17–21 · PRF 29–38 · FML 18–23 · VRF 19–24 ·
DEP 26–38 · SRC 47–58 · CON 17–22 · concept c-inner.
Pathways: PTH-000003 appends Wilson/CRT/Euler/Rational Root
(prerequisites all earlier in the pathway); PTH-000004
(Level 4) appends Cauchy–Schwarz (Field Analysis, Level 4 —
the general inner-product statement's honest placement).

**Lean.** Direct type-check exit 0 after one honest fix (first
run exit 1: example wrote root `Prime n`, the declaration's
type is `Nat.Prime n`; failure recorded in the file comment +
FML note). Pipeline **PASS, 40 checks, 0 failures, 23
declarations**; run
`lean-test/runs/run-20261206T192103696706Z.json` (SHA
`fd30ab42…`, latest.json byte-identical), VerifyClassics
38.1s, pin `805daf6c…`. All six Wave 3 declarations:
axioms `[propext, Classical.choice, Quot.sound]` = explicit
`VERIFY_MAX_AXIOMS` bounds. Pipeline unit tests 77 OK (new
tight-bound + creep tests).

**Comp checks (L5).** Real exact-arithmetic checks for all
five (Wilson biconditional n=2..80 incl. n=4 exception; CRT
Bézout construction + exhaustive uniqueness + Sunzi 23 +
non-coprime no-solution control; Euler congruences n≤80 +
non-coprime negative control; Rational Root divisibility over
all degree ≤3 polynomials with coefficients −3..3 + x²−2
discrimination; Cauchy–Schwarz squared form + Lagrange
identity + equality/strict discrimination). Run: **20 pass,
1 not_applicable (Cantor), 0 fail**; all 5 wrong variants
caught by the self-test. Script SHA pin in `test_model.py`
updated to `39c7a760…`.

**Bundle validation.** `cycle21-work/ws-b/validate_bundle.py`:
**PASS, 782 checks, 0 failures** (key parity, IDs, T13f
symmetry, acyclicity, pathway rules, six-layer derivation,
pipeline binding, canonical-untouched hashes at staging time).

### Deviations (flagged for Gemini audit)

1. **Rational Root carries two FML + two VRF records** (FML
   18–23, VRF 19–24; six each, not five). Mathlib proves the
   theorem in two declarations and the pipeline requires
   unique FML declarations with #print-axioms coverage for
   both parts. The brief's "one conjunction example" is
   honoured: a single example proves the conjunction, carried
   by both records; the main proof's formalisation points at
   MN-FML-000021 so derived Level 4 shows the conjunction.
   Coordinator consequence: the generator's VerifyClassics
   guard now counts `#print axioms` declarations (23), not
   `example` statements (22) — see §4.
2. **Three brief-plus theorem→theorem edges** beyond the
   brief's lists, each route-essential and sourced under the
   MN-DEP-000013/000015/000025 precedent: MN-DEP-000029
   Wilson→Euclid's lemma, MN-DEP-000031 CRT→Euclid's lemma,
   MN-DEP-000034 Euler→Bézout. Removing any one requires
   also removing the corresponding prerequisites entry (T13f
   symmetry). The brief's conditional Wilson→Bézout edge
   (MN-DEP-000028) is minted because the recorded route uses
   Bézout (Poritz §3.2 via Corollary 2.2.1/§2.2).
3. **Cauchy–Schwarz concept edge.** The brief lists no edges;
   to avoid a degree-0 node a new concept c-inner ("Inner
   products & norms", Cycle 20 c-cont precedent) is added
   with MN-DEP-000038 depends_on. A future AM–GM→CS route is
   recorded in the bundle notes, NOT minted (no recorded
   route uses it).
4. **Schwarz date 1888** (Wikipedia-sourced) replaces the
   brief's 1885; recorded on MN-THM-000021 + MN-SRC-000056.
5. **Wilson second source** is Poritz/LibreTexts (brief
   preferred Gauss/ProofWiki/Fermi); deviation noted in
   `admissions-notes.md`. Wilson has no contributor record:
   he neither stated it first nor proved it; Waring's 1770
   announcement crediting Wilson is in the author_note.

## 4. Coordinator integration

- `model/evidence_layers.py`: TECHNIQUE_BUCKET += wilson /
  crt / euler / rational-root (Modular / Algebraic) +
  cauchy-schwarz (Direct / Constructive). Break-proven: an
  unmapped theorem raises KeyError at the generator lookup
  (`cycle21-work/break_coordinator21.py` B2).
- `model/target-queue.json`: five admitted entries removed,
  remaining seven re-ranked 1..7 (Well-Ordering, Division
  Algorithm, Completeness, Archimedean, √p, Bolzano–
  Weierstrass, Euclid VI.31). T19 break-proven (B3: re-queuing
  Wilson fails test_model with "already admitted").
- `model/build_prototype.py`: VerifyClassics guard counts
  `#print axioms` declarations (23) instead of `example`
  statements (22), with the Rational Root conjunction named
  in the assertion. Break-proven (B1: dropping one
  #print-axioms line → 22 ≠ 23). Status-bar count guard
  break-proven (B4: 21→20 fails R12/R19). Coordinator
  break-proofs: **7 PASS, 0 FAIL**.
- `model/check_committed_html.py`: default output v20 → v21.
- `model/test_prototype.py`: R19 success message now reports
  the recomputed theorem count (was hardcoded "16").
- `run_all_checks.py`: suite label R0-R24 → R0-R25.
- Staging: `cycle21-work/ws-b/stage_model21.py` applied to
  the canonical model (always stages from the pristine
  Cycle 20b base; refreshes every theorem's
  computational_checks from the new comp run; MN-SRC-000008
  supports_theorems gains the five; environment VerifyClassics
  pin updated; scope_note count Sixteen → Twenty-one with the
  NQE exclusion sentence verbatim), then ONE
  `regenerate_chain --previous-model
  cycle21-work/base-model-cycle20b.json`: chain 178 → 237,
  verify OK. Record diff: 19 changed (16 theorems'
  computational_checks + 3 dependents updates, MN-SRC-000008,
  PTH-000003/4), 59 added, 0 removed.
- Graph geometry at 21 theorems: **hard violations 0 on both
  layouts** (R13 desktop counts all zero; R16 narrow counts
  all zero incl. zero curve crossings). Field clusters absorb
  the five new nodes + c-inner without guard changes.

## 5. Verification summary

- `run_all_checks.py --base-model
  cycle21-work/base-model-cycle20b.json --base-anchor
  cycle21-work/base-anchor-cycle20b.json` →
  **PRE-FLIGHT OK: all 7 checks passed** (verbatim output in
  the pack §8).
- test_model: **703 PASS, ALL TESTS PASS**. test_prototype:
  **29 PASS, ALL CHECKS PASS (R0–R25)**. Pipeline unit suite:
  **77 tests OK**. Node suites: Part A query 47/47, Part A
  graph 29/29, Cycle 20 query 28/28, widgets 23/23, graph_v2
  20/20.
- Break-proofs: Part A 18/18, coordinator 7/7, WS-B bundle
  validation 782/782 (pre-integration scratch), comp-check
  wrong-variant self-test 5/5 caught, pipeline creep tests
  in the 77-test unit suite.
- Honest limits: no DOM/browser test on this VM — rendered
  behaviour (focus chip/ring, live search, refit animation,
  hash load incl. iframe wrapper propagation, evidence
  stacking at 320px/phone, canvas repaint after
  scroll/tab-switch/theme toggle, light-theme badge
  legibility) is the parent's live check; MN-BL-08 stays in
  progress until then. Lean checks run against the pre-built
  .olean cache (upstream not recompiled from source). L5 is
  instance testing only (Cauchy–Schwarz tests the squared
  finite-sum form). Synthetic-100 graph crossings residue
  (405) unchanged — MN-BL-19 stays in progress.

## 6. Push manifest for the parent (disk-only build)

Changed/new files the parent should push (build from this
list + a changed-files sweep, not memory):
model/mathnet-model-v1.json, model/chain-anchor.json,
model/generated-prototype-v21.html, model/build_prototype.py,
model/test_model.py, model/test_prototype.py,
model/check_committed_html.py, model/evidence_layers.py,
model/graph_v2.js, model/graph_wiring.js, model/detail_v20.js,
model/query_engine.js, model/cycle20.css,
model/run_comp_checks.py, model/comp-checks-run.json,
model/target-queue.json, run_all_checks.py, backlog.md,
cycle-21-log.md, cycle-21-evidence-pack.md,
lean-test/verify_pipeline.py, lean-test/test_verify_pipeline.py,
lean-test/leantest/Leantest/VerifyClassics.lean,
lean-test/runs/run-20261206T192103696706Z.json,
lean-test/runs/latest.json,
cycle21-work/base-model-cycle20b.json,
cycle21-work/base-anchor-cycle20b.json,
cycle21-work/break_coordinator21.py,
cycle21-work/ws-a/test_partA_query.js,
cycle21-work/ws-a/test_partA_graph.js,
cycle21-work/ws-a/break_partA.py,
cycle21-work/ws-b/admissions-bundle.json,
cycle21-work/ws-b/admissions-notes.md,
cycle21-work/ws-b/stage_model21.py,
cycle21-work/ws-b/validate_bundle.py,
cycle21-work/ws-b/validate-output.txt,
cycle21-work/ws-b/pipeline-run-stdout.txt,
cycle21-work/ws-b/comp-check-stdout.txt,
cycle21-work/ws-b/direct-lean-run.txt,
cycle21-work/pack-outputs21/*.txt. (Split pushes if the
snapshot exceeds the MCP size limit, core first — Cycle 20
lesson.)

## 7. Next steps (parent)

1. Gemini verdict on the Cycle 21 pack Doc (challenge: Part A
   fixes incl. focus/search/refit/hash honesty; Wave 3
   admissions incl. the two-FML deviation + three brief-plus
   edges + c-inner; generator axiom-count guard change;
   geometry at 21).
2. On PASS: upload once (manifest §6) → CI green → live
   check (desktop + 390px: focus chip/ring, live search,
   refit/Reset, deep links incl. iframe hash propagation,
   evidence stacking, canvas repaint, light badges, Ask
   placeholder question, one View-in-Lean permalink click,
   keyboard walk for MN-BL-08) → deploy v21 on Jake's
   standing approval.
3. Cycle 22 candidates: Guided Path B admissions
   (Well-Ordering + Division Algorithm), Path C admissions
   (Completeness + Archimedean + Bolzano–Weierstrass),
   Irrationality of √p; L4 remains blocked (MN-BL-11) pending
   external replay/second-kernel attestation.
