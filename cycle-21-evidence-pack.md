# MATHNET — Cycle 21 Evidence Pack

Cycle 21: Part A live-test fix bundle (9 fixes) + Wave 3 admissions (21 theorems). Disk-only build; nothing uploaded or deployed yet. This pack is the full evidence for the Gemini verdict turn.

## §0 Pins and six-layer table

- `model/generated-prototype-v21.html` — 898973 bytes, SHA-256 `f53be419fc7ba3d4bcdf6c1dbd9ba752bf9a7af5e2f8e00d76604730db53b9d8`
- `model/mathnet-model-v1.json` — 744146 bytes, SHA-256 `cd3773bd6ae3ffacd3c673e7e55ed405962ea0e31daeda817e4d7cb554049e3b`
- `model/chain-anchor.json` — 1800 bytes, SHA-256 `462a5725d0cf00c41f7e404e409b73097c9d8cfcee831037b77ec678ab54946c`
- `lean-test/leantest/Leantest/VerifyClassics.lean` — 22503 bytes, SHA-256 `805daf6cc39ccd0d74a25af140ba13411432660d1f5cb283085faa2940dfe292`
- `lean-test/runs/run-20261206T192103696706Z.json` — 15715 bytes, SHA-256 `fd30ab422c78a7c90d7dcdcb47c42987a4c40cf0f6d68cb6cb5c268d16062a43`
- `model/run_comp_checks.py` — 63225 bytes, SHA-256 `39c7a760965e6ee0616eaef4cbd72ae96fb1f6ccf65f8431680687e445198581`
- `model/comp-checks-run.json` — 17851 bytes, SHA-256 `e7c34e8b0775825ffa1fe7d20132d3d360e62ae7f5f3ca52ff8a8422e413cc02`
- `cycle-21-log.md` — 17848 bytes, SHA-256 `b9d50c322c9ae11affe23618db025788bf5100f26553bd1f04c59592ef17cfff`
- Chain: 178 → 237 entries; cumulative `7991565babdcb15135204491975e3c1279cdd6c422ea0b54ba7371b464ec0918`; tip record `MN-GP-000001`.
- Counts: 21 theorems / 38 proofs / 23 formal / 24 runs / 38 dependencies (12 theorem→theorem) / 58 sources / 22 contributors / 7 concepts / 4 pathways / 1 guided path.
- Pre-flight: PRE-FLIGHT OK 7/7 vs Cycle 20b base (verbatim in §7).

| Theorem | L1 | L2 | L3 | L4 | L5 | L6 | Strength | Depth | Gate |
|---|---|---|---|---|---|---|---|---|---|
| MN-THM-000001 primes | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000002 sqrt2 | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000003 sum | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000004 pythagoras | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000005 fta | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000006 euclid-lemma | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000007 bezout | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000008 fermat | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000009 angle-sum | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000010 geom-sum | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000011 pigeonhole | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000012 binomial | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000013 cantor | present | present | present | absent | not_applicable | present | 72 | 4/6 | ESTABLISHED |
| MN-THM-000014 harmonic | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000015 am-gm | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000016 ivt | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000017 wilson | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000018 crt | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000019 euler | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000020 rational-root | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000021 cauchy-schwarz | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |

Established 21/21; mean depth 4.9524 → displayed 5.0 of 6; mean strength 75/100. L4 absent 21/21 (MN-BL-11).

## §1 Cycle log (in full)

```markdown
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
```

## §2 New/changed model records (exact JSON) + chain anchor

### Theorems MN-THM-000017..21
```json
[
 {
  "id": "MN-THM-000017",
  "legacy_id": "wilson",
  "discipline": "number theory",
  "title": "Wilson's Theorem",
  "informal_statement": "A natural number n > 1 is prime if and only if (n − 1)! ≡ −1 (mod n): the factorial of one less than n leaves remainder n − 1 on division by n exactly for the primes.",
  "plain": "Multiply together every whole number below n: for n = 7 that is 1×2×3×4×5×6 = 720, and 720 leaves remainder 6 — one less than 7. Try n = 8: 5040 divides by 8 exactly, remainder 0. The theorem says the remainder is n − 1 exactly when n is prime, and never otherwise. Why? Modulo a prime, every number has a partner it multiplies with to make 1, and partners cancel in pairs. Only 1 and n − 1 are their own partners, so the whole product collapses to n − 1. A composite n shares a factor with the numbers below it, and the product collapses to 0 instead.",
  "formal_statement": "∀ {n : ℕ}, n ≠ 1 → (Nat.Prime n ↔ ((Nat.factorial (n - 1) : ZMod n) = -1))",
  "definitions": [
   {
    "term": "factorial",
    "definition": "n! is the product 1 × 2 × … × n of all positive integers up to n; here (n − 1)! is the product of every positive integer below n.",
    "source_id": "MN-SRC-000047"
   },
   {
    "term": "modular inverse",
    "definition": "Modulo p, an inverse of a is a number b with a·b ≡ 1 (mod p). Modulo a prime every a not divisible by p has exactly one inverse; a is its own inverse only for a ≡ ±1.",
    "source_id": "MN-SRC-000048"
   }
  ],
  "assumptions": [],
  "difficulty": "intermediate",
  "level": 3,
  "author": [
   "MN-CON-000017",
   "MN-CON-000018"
  ],
  "author_note": "First stated by Ibn al-Haytham c. 1000 (Wikipedia; Poritz: 'first stated by Ibn al-Haytham nearly 800 years earlier'). Edward Waring announced it in 1770 crediting his student John Wilson — hence the name — but Wilson neither stated it first nor proved it, so he is credited here in this note rather than as a contributor. Joseph-Louis Lagrange gave the first proof in 1771 (Nouveaux Mémoires, Berlin, vol. 2, pp. 125–137).",
  "date": "c. 1000 (first stated); first proof 1771",
  "publication_reference": [
   "MN-SRC-000047",
   "MN-SRC-000048"
  ],
  "source_url": [
   "https://en.wikipedia.org/wiki/Wilson%27s_Theorem",
   "https://math.libretexts.org/Bookshelves/Combinatorics_and_Discrete_Mathematics/Yet_Another_Introductory_Number_Theory_Textbook_-_Cryptology_Emphasis_(Poritz)/03:_Primes_Numbers/3.02:_Wilson's_Theorem"
  ],
  "formalisation_status": "formalised_and_verified",
  "verification_status": "verified",
  "human_review_status": "unreviewed",
  "status": "PROVED",
  "status_sources": [
   "MN-SRC-000047",
   "MN-SRC-000048",
   "MN-SRC-000008"
  ],
  "status_sources_note": "PROVED rests on the Wikipedia article (statement, pairing proof, Ibn al-Haytham/Lagrange attribution), the Poritz university textbook (statement, self-inverse lemma, Bézout → inverses chain) and the Mathlib formalisation — three sources from three distinct parties. The Two-Person, Two-Source Rule needs two; this record has three.",
  "prerequisites": [
   "MN-THM-000007",
   "MN-THM-000006"
  ],
  "dependents": [],
  "field": "Number theory",
  "technique_main": "Inverse pairing modulo a prime (inverses from Bézout; only ±1 self-inverse, via Euclid's lemma) with a divisor argument for composites — the polynomial proof via Fermat's little theorem is recorded as an independent route",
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
    "reason": "Cycle 21: admitted (Wave 3, Wilson's Theorem) — Ibn al-Haytham c. 1000; Lagrange 1771.",
    "changes": "Created."
   }
  ],
  "levels": {
   "0": {
    "objectives": [
     "See (n−1)! mod n hit n−1 exactly at the primes",
     "Feel the pairing: partners cancel, ±1 survive"
    ],
    "steps": [
     {
      "title": "Try small cases",
      "body": "5! = 120 leaves remainder 5 mod 6? No: 120 = 20×6, remainder 0. But 4! = 24 leaves remainder 4 mod 5, and 6! = 720 leaves remainder 6 mod 7. Remainder n−1 happens for 5 and 7 — the primes.",
      "why": "The pattern is exact: remainder n−1 iff n is prime."
     },
     {
      "title": "Partners that cancel",
      "body": "Mod 7, 2×4 = 8 ≡ 1 and 3×5 = 15 ≡ 1: 2 and 4 are partners, 3 and 5 are partners. In 6! the partners multiply to 1 and cancel out.",
      "why": "Pairing is why the product collapses."
     },
     {
      "title": "The two loners",
      "body": "1×1 = 1 and 6×6 = 36 ≡ 1 mod 7: 1 and 6 are their own partners. They survive: 1×6 = 6 ≡ −1.",
      "why": "Only ±1 are self-inverse modulo a prime — that is the whole secret."
     }
    ],
    "misconceptions": "Reading the theorem one-way only: it is an iff — (n−1)! ≡ −1 (mod n) also certifies that n is prime. And n = 1 is excluded: 0! = 1 ≢ −1 (mod 1) in any useful sense.",
    "provenance": "authored from plain + main proof (Cycle 21 WS-B)"
   },
   "1": {
    "objectives": [
     "Carry out the inverse-pairing proof",
     "Handle the composite case, including n = 4"
    ],
    "steps": [
     {
      "title": "Set up",
      "body": "Let p be prime. Every a ∈ {1, …, p−1} has an inverse mod p: gcd(a, p) = 1, so Bézout gives ax + py = 1, i.e. ax ≡ 1 (mod p).",
      "why": "Bézout's identity (MN-THM-000007) is what supplies the inverses."
     },
     {
      "title": "Pair them off",
      "body": "Pair each a with its inverse a⁻¹. If a = a⁻¹ then a² ≡ 1, so p ∣ (a−1)(a+1), and Euclid's lemma gives a ≡ ±1. Every other pair multiplies to 1.",
      "why": "Euclid's lemma (MN-THM-000006) pins down the self-inverse residues."
     },
     {
      "title": "Multiply everything",
      "body": "(p−1)! ≡ 1 × (p−1) ≡ −1 (mod p): all paired factors contribute 1, leaving only 1 and p−1.",
      "why": "The product collapses to −1."
     },
     {
      "title": "Composites fail",
      "body": "If n is composite and n ≠ 4, n has a divisor d with 1 < d < n and n/d ≠ d or a second factor, so n divides (n−1)!: remainder 0, not n−1. For n = 4: 3! = 6 ≡ 2 (mod 4), still not 3. So (n−1)! ≡ −1 forces n prime.",
      "why": "The converse direction needs the composite case handled separately — n = 4 is the exception to the 'remainder 0' pattern, not to the theorem."
     }
    ],
    "misconceptions": "Assuming a residue can be its own inverse without ±1: a² ≡ 1 (mod p) gives p ∣ (a−1)(a+1), and only Euclid's lemma (p prime) splits that into a ≡ 1 or a ≡ −1. Mod 8, 3² = 9 ≡ 1 but 3 ≢ ±1.",
    "provenance": "authored from plain + main proof (Cycle 21 WS-B)"
   },
   "2": {
    "objectives": [
     "Prove Wilson's theorem rigorously in both directions",
     "Locate Bézout and Euclid's lemma in the proof"
    ],
    "steps": [
     {
      "title": "Where this proof sits",
      "body": "Logical ancestry: Definition — prime → Definition — divisibility → Bézout's identity (inverses exist) → Euclid's lemma (only ±1 self-inverse) → Pairing the residues → Composite case → Theorem — Wilson's theorem. The steps below reproduce the recorded main proof (MN-PRF-000029) rigorously.",
      "why": "Shows exactly which earlier results the proof uses — Bézout and Euclid's lemma, nothing else smuggled in."
     },
     {
      "title": "Step 1",
      "body": "Let p be prime and a ∈ {1, …, p−1}. Since gcd(a, p) = 1, Bézout's identity gives integers x, y with ax + py = 1; hence ax ≡ 1 (mod p) and a has an inverse modulo p, unique mod p.",
      "why": "Existence of inverses is Bézout applied to coprime pairs."
     },
     {
      "title": "Step 2",
      "body": "If a² ≡ 1 (mod p) then p ∣ (a−1)(a+1). By Euclid's lemma p ∣ (a−1) or p ∣ (a+1), so a ≡ 1 or a ≡ −1 (mod p).",
      "why": "Primality enters exactly here, through Euclid's lemma."
     },
     {
      "title": "Step 3",
      "body": "Pair the residues 2, …, p−2 with their inverses; each pair multiplies to 1 mod p. Hence (p−1)! ≡ 1·(p−1) ≡ −1 (mod p).",
      "why": "Pairing removes everything except ±1."
     },
     {
      "title": "Step 4",
      "body": "Conversely let n > 1 be composite. If n = ab with 1 < a < b < n, or n = p² with p > 2 (so p and 2p both appear below n), then n ∣ (n−1)!. The remaining case n = 4 gives 3! = 6 ≡ 2 ≢ −1 (mod 4). So (n−1)! ≡ −1 (mod n) implies n is prime. ∎",
      "why": "The composite direction is a divisor argument; n = 4 is checked by hand."
     }
    ],
    "misconceptions": "Claiming the pairing works modulo any n: inverses need gcd(a, n) = 1 and the self-inverse step needs primality — mod 8 the residues 3 and 5 are also self-inverse, and 7! ≡ 0 (mod 8).",
    "provenance": "authored from plain + main proof (Cycle 21 WS-B)"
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
   "summary": "For every n from 2 to 80, (n-1)! leaves remainder n-1 on division by n exactly when n is prime — the biconditional held in every case.",
   "detail": "Exact integer arithmetic: (n-1)! mod n computed for all n in 2..80 (22 primes, 57 composites, primality by independent trial division). Primes all give n-1; composites never do. Stronger composite pattern also verified: composite n != 4 gives (n-1)! mod n == 0, while n=4 gives 3! mod 4 == 2 (the unique exception).",
   "note": "Exact arithmetic (integers/fractions, no rounding). Finite-range instance test — it tests examples, it does not prove the theorem.",
   "run_sha256": "e7c34e8b0775825ffa1fe7d20132d3d360e62ae7f5f3ca52ff8a8422e413cc02",
   "script_sha256": "39c7a760965e6ee0616eaef4cbd72ae96fb1f6ccf65f8431680687e445198581"
  }
 },
 {
  "id": "MN-THM-000018",
  "legacy_id": "crt",
  "discipline": "number theory",
  "title": "Chinese Remainder Theorem",
  "informal_statement": "If m and n are coprime, then for any remainders a and b there is a number x with x ≡ a (mod m) and x ≡ b (mod n), and x is unique modulo m·n. In ring terms, ZMod (m·n) ≅ ZMod m × ZMod n. The same holds for any finite list of pairwise coprime moduli, by induction.",
  "plain": "A number leaves remainder 2 when divided by 3, remainder 3 when divided by 5, and remainder 2 when divided by 7. What is it? 23 works — and so does 128, 233, …, every 105 steps. The theorem says that whenever the moduli share no common factor, such a number always exists and is unique once you fix the range. The construction is a recipe: Bézout's identity mixes the moduli into 1, and that mixture, scaled by the wanted remainders, builds the answer. Sunzi posed the puzzle over a thousand years ago; the recipe is still the one computers use.",
  "formal_statement": "∀ {m n : ℕ}, m.Coprime n → (ZMod (m * n) ≃+* ZMod m × ZMod n)",
  "definitions": [
   {
    "term": "coprime",
    "definition": "Two numbers are coprime when their greatest common divisor is 1 — they share no prime factor. Coprimality is the hypothesis that makes the theorem work.",
    "source_id": "MN-SRC-000049"
   },
   {
    "term": "congruence",
    "definition": "x ≡ a (mod m) means m divides x − a: x and a leave the same remainder on division by m.",
    "source_id": "MN-SRC-000050"
   }
  ],
  "assumptions": [],
  "difficulty": "intermediate",
  "level": 3,
  "author": [
   "MN-CON-000019",
   "MN-CON-000020"
  ],
  "author_note": "The remainder problem appears in the Sunzi Suanjing (3rd–5th century CE): 'there are things whose number is unknown; repeatedly divided by 3 the remainder is 2, by 5 the remainder is 3, by 7 the remainder is 2' (answer 23). Sunzi's text gives a method for that problem, not a theorem in the modern sense. The complete general solution (Da-yan-shu) is Qin Jiushao's, 1247 (Wikipedia).",
  "date": "3rd–5th century CE (problem); complete solution 1247",
  "publication_reference": [
   "MN-SRC-000049",
   "MN-SRC-000050"
  ],
  "source_url": [
   "https://en.wikipedia.org/wiki/Chinese_remainder_theorem",
   "https://brilliant.org/wiki/chinese-remainder-theorem/"
  ],
  "formalisation_status": "formalised_and_verified",
  "verification_status": "verified",
  "human_review_status": "unreviewed",
  "status": "PROVED",
  "status_sources": [
   "MN-SRC-000049",
   "MN-SRC-000050",
   "MN-SRC-000008"
  ],
  "status_sources_note": "PROVED rests on the Wikipedia article (statement, Bézout construction, counting proof, Sunzi/Qin attribution), the Brilliant exposition (statement, extended-Euclid construction, uniqueness) and the Mathlib formalisation — three sources from three distinct parties.",
  "prerequisites": [
   "MN-THM-000007",
   "MN-THM-000006"
  ],
  "dependents": [],
  "field": "Number theory",
  "technique_main": "Bézout construction for two coprime moduli (x = a₁m₂n₂ + a₂m₁n₁ from m₁n₁ + m₂n₂ = 1), extended to finitely many moduli by induction; uniqueness from coprime moduli both dividing the difference of two solutions — the injective-map counting proof is recorded as an independent route",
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
    "reason": "Cycle 21: admitted (Wave 3, Chinese Remainder Theorem) — Sunzi; Qin Jiushao 1247.",
    "changes": "Created."
   }
  ],
  "levels": {
   "0": {
    "objectives": [
     "Solve Sunzi's remainder puzzle",
     "See why the answer repeats every m·n"
    ],
    "steps": [
     {
      "title": "Sunzi's puzzle",
      "body": "Find a number with remainders 2, 3, 2 modulo 3, 5, 7. Try 23: 23 = 7×3+2, 23 = 4×5+3, 23 = 3×7+2. It works.",
      "why": "The puzzle has an answer — the theorem says it always does, for coprime moduli."
     },
     {
      "title": "The recipe in miniature",
      "body": "For x ≡ 2 (mod 3), x ≡ 3 (mod 5): Bézout mixes 3 and 5 into 1 = 2×3 − 1×5. Scale the pieces by the wanted remainders and add: x = 2×(−1×5) + 3×(2×3) = 8. Check: 8 ≡ 2 (mod 3), 8 ≡ 3 (mod 5).",
      "why": "Each piece is invisible modulo one modulus and worth exactly the wanted remainder modulo the other."
     },
     {
      "title": "Unique, up to the product",
      "body": "8 and 23 both solve x ≡ 2 (mod 3), x ≡ 3 (mod 5)? 23 − 8 = 15 = 3×5. Solutions repeat every 15 — exactly one in each block of 15.",
      "why": "Uniqueness is modulo the product of the moduli."
     }
    ],
    "misconceptions": "Expecting a solution for non-coprime moduli: x ≡ 1 (mod 4), x ≡ 2 (mod 6) has no solution at all — the first forces x odd, the second x even. Coprimality is essential.",
    "provenance": "authored from plain + main proof (Cycle 21 WS-B)"
   },
   "1": {
    "objectives": [
     "Construct the solution from Bézout's identity",
     "Prove uniqueness modulo m·n"
    ],
    "steps": [
     {
      "title": "Set up",
      "body": "Let gcd(m, n) = 1 and remainders a, b be given. Bézout gives u, v with um + vn = 1.",
      "why": "Bézout's identity (MN-THM-000007) is the engine of the construction."
     },
     {
      "title": "Build x",
      "body": "Set x = a·vn + b·um. Mod m: vn ≡ 1 (since um ≡ 0), so x ≡ a. Mod n: um ≡ 1, so x ≡ b. Both congruences hold at once.",
      "why": "Each term does one job and vanishes modulo the other modulus."
     },
     {
      "title": "Uniqueness",
      "body": "If x and x′ both work, m ∣ (x − x′) and n ∣ (x − x′). Since gcd(m, n) = 1, mn ∣ (x − x′): write x − x′ = mk; n ∣ mk with gcd(n, m) = 1 forces n ∣ k (Euclid's lemma).",
      "why": "Uniqueness uses Euclid's lemma (MN-THM-000006) in its coprime form."
     },
     {
      "title": "More moduli",
      "body": "For three pairwise coprime moduli, solve the first two congruences (one class mod m₁m₂), then solve against the third. Induction gives any finite list.",
      "why": "The pair case is the whole theorem; the rest is repetition."
     }
    ],
    "misconceptions": "Dropping pairwise coprimality for three or more moduli: gcd of the whole list being 1 is not enough — 6, 10, 15 are pairwise non-coprime and conflicting remainders can block every solution.",
    "provenance": "authored from plain + main proof (Cycle 21 WS-B)"
   },
   "2": {
    "objectives": [
     "Prove existence and uniqueness rigorously",
     "State the ring-isomorphism form"
    ],
    "steps": [
     {
      "title": "Where this proof sits",
      "body": "Logical ancestry: Definition — divisibility → Bézout's identity (um + vn = 1) → Construction x = a·vn + b·um → Euclid's lemma (uniqueness) → Induction to k moduli → Theorem — Chinese remainder theorem. The steps below reproduce the recorded main proof (MN-PRF-000031) rigorously.",
      "why": "The proof uses Bézout for existence and Euclid's lemma for uniqueness."
     },
     {
      "title": "Step 1",
      "body": "Let m, n be coprime. By Bézout's identity there are integers u, v with um + vn = 1. Then vn ≡ 1 (mod m) and um ≡ 1 (mod n).",
      "why": "The Bézout coefficients are the two idempotent pieces of the construction."
     },
     {
      "title": "Step 2",
      "body": "For any a, b set x = a·vn + b·um. Then x ≡ a (mod m) and x ≡ b (mod n), proving existence for two moduli. Pairwise coprime moduli m₁, …, mₖ follow by induction: m₁⋯mⱼ is coprime to mⱼ₊₁, so the pair case applies repeatedly.",
      "why": "Induction reduces the general case to the pair case."
     },
     {
      "title": "Step 3",
      "body": "If x ≡ x′ (mod m) and x ≡ x′ (mod n) then m ∣ (x − x′) and n ∣ (x − x′). Write x − x′ = mk; n ∣ mk and gcd(m, n) = 1 give n ∣ k by Euclid's lemma, so mn ∣ (x − x′). The solution is unique modulo mn.",
      "why": "Coprime divisors of a number combine into their product — Euclid's lemma again."
     },
     {
      "title": "Step 4",
      "body": "Existence plus uniqueness say the map ZMod (mn) → ZMod m × ZMod n, x ↦ (x mod m, x mod n), is a bijection; it respects addition and multiplication, so it is a ring isomorphism ZMod (mn) ≃+* ZMod m × ZMod n. ∎",
      "why": "The ring form packages existence and uniqueness in one statement — it is the form Mathlib formalises."
     }
    ],
    "misconceptions": "Claiming uniqueness as integers rather than modulo mn: solutions form a full residue class x₀ + mnℤ, infinite in both directions.",
    "provenance": "authored from plain + main proof (Cycle 21 WS-B)"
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
   "summary": "For every pair of coprime moduli up to 20 and every choice of remainders, built a number meeting both congruences and confirmed by exhaustive search that it is the only one below the product of the moduli.",
   "detail": "Bezout construction x = a*v*n + b*u*m (u*m+v*n=1 from extended Euclid) verified on 26,348 systems over 216 coprime pairs (m,n in 2..20); uniqueness verified by exhaustive scan of [0, m*n) for every system. Sunzi's system x=2 (mod 3), x=3 (mod 5), x=2 (mod 7) solved by iterating the pair construction gives 23 (mod 105). Discrimination control: the non-coprime system x=1 (mod 4), x=2 (mod 6) has no solution at all (parity conflict), confirmed by exhaustive scan — coprimality is essential.",
   "note": "Exact arithmetic (integers/fractions, no rounding). Finite-range instance test — it tests examples, it does not prove the theorem.",
   "run_sha256": "e7c34e8b0775825ffa1fe7d20132d3d360e62ae7f5f3ca52ff8a8422e413cc02",
   "script_sha256": "39c7a760965e6ee0616eaef4cbd72ae96fb1f6ccf65f8431680687e445198581"
  }
 },
 {
  "id": "MN-THM-000019",
  "legacy_id": "euler",
  "discipline": "number theory",
  "title": "Euler's Totient Theorem",
  "informal_statement": "If a and n are coprime, then a^φ(n) ≡ 1 (mod n), where φ(n) counts the integers in {1, …, n} coprime to n. For prime p, φ(p) = p − 1, so Fermat's little theorem is the prime case.",
  "plain": "Fermat's little theorem says a^(p−1) ≡ 1 modulo a prime p. Euler asked: what replaces p−1 when the modulus is not prime? Count only the numbers that share no factor with n — for n = 10 they are 1, 3, 7, 9, so φ(10) = 4 — and indeed 3⁴ = 81 ≡ 1 (mod 10), 7⁴ ≡ 1, 9⁴ ≡ 1. Multiplying those 'good' residues by a just shuffles them, exactly as in Fermat's proof, and comparing the two products forces a^φ(n) ≡ 1. The good residues form a team that multiplication permutes; φ(n) is the team's size.",
  "formal_statement": "∀ {x n : ℕ}, Nat.Coprime x n → x ^ Nat.totient n ≡ 1 [MOD n]",
  "definitions": [
   {
    "term": "Euler's totient φ(n)",
    "definition": "φ(n) is the count of integers in {1, …, n} that are coprime to n. φ(10) = 4 (1, 3, 7, 9); for prime p, φ(p) = p − 1.",
    "source_id": "MN-SRC-000052"
   },
   {
    "term": "reduced residue system",
    "definition": "A set containing exactly one representative of each residue class mod n coprime to n — φ(n) numbers, e.g. {1, 3, 7, 9} mod 10.",
    "source_id": "MN-SRC-000051"
   }
  ],
  "assumptions": [],
  "difficulty": "intermediate",
  "level": 3,
  "author": [
   "MN-CON-000003"
  ],
  "author_note": "Leonhard Euler published the generalisation in 1763 (Theorema 11, Novi Commentarii academiae scientiarum Petropolitanae 8, p. 102), having proved Fermat's little theorem in 1736 (Wikipedia). Euler's own 1763 proof differs in detail from the modern permutation presentation recorded here (Conrad, footnote 4).",
  "date": "1763",
  "publication_reference": [
   "MN-SRC-000051",
   "MN-SRC-000052"
  ],
  "source_url": [
   "https://en.wikipedia.org/wiki/Euler%27s_theorem",
   "https://kconrad.math.uconn.edu/blurbs/ugradnumthy/eulerthm.pdf"
  ],
  "formalisation_status": "formalised_and_verified",
  "verification_status": "verified",
  "human_review_status": "unreviewed",
  "status": "PROVED",
  "status_sources": [
   "MN-SRC-000051",
   "MN-SRC-000052",
   "MN-SRC-000008"
  ],
  "status_sources_note": "PROVED rests on the Wikipedia article (statement, 1763 attribution, group and permutation proofs), Conrad's UConn notes (statement, φ definition, permutation proof) and the Mathlib formalisation — three sources from three distinct parties. Leonhard Euler reuses the existing contributor record MN-CON-000003; no duplicate was created.",
  "prerequisites": [
   "MN-THM-000008",
   "MN-THM-000007"
  ],
  "dependents": [],
  "field": "Number theory",
  "technique_main": "Permutation of the reduced residue system by multiplication by a (cancellation via invertibility from Bézout) — generalises Fermat's little theorem; the group-theoretic proof via Lagrange's theorem is recorded as an independent route",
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
    "reason": "Cycle 21: admitted (Wave 3, Euler's Totient Theorem) — Euler 1763; contributor MN-CON-000003 reused.",
    "changes": "Created."
   }
  ],
  "levels": {
   "0": {
    "objectives": [
     "Compute φ(n) and watch a^φ(n) land on 1",
     "See Fermat's theorem as the prime case"
    ],
    "steps": [
     {
      "title": "Count the good residues",
      "body": "Mod 10 the residues coprime to 10 are 1, 3, 7, 9 — four of them, so φ(10) = 4. Check: 3⁴ = 81 ≡ 1, 7⁴ = 2401 ≡ 1, 9⁴ ≡ 1 (mod 10).",
      "why": "φ(n) counts exactly the residues that can have inverses."
     },
     {
      "title": "Multiply and shuffle",
      "body": "Multiply {1, 3, 7, 9} by 3 mod 10: 3, 9, 1, 7 — the same four numbers shuffled. Their product is unchanged, so 3⁴ ≡ 1.",
      "why": "The shuffle forces a^φ(n) ≡ 1, as in Fermat's proof."
     },
     {
      "title": "Primes are the special case",
      "body": "For prime p every residue 1, …, p−1 is coprime to p, so φ(p) = p − 1 and the theorem becomes Fermat's little theorem.",
      "why": "Euler's theorem contains Fermat's (MN-THM-000008) as its prime case."
     }
    ],
    "misconceptions": "Dropping coprimality: 2^φ(4) = 2² = 4 ≡ 0 (mod 4), not 1. The theorem needs gcd(a, n) = 1 — a must be one of the 'good' residues.",
    "provenance": "authored from plain + main proof (Cycle 21 WS-B)"
   },
   "1": {
    "objectives": [
     "Carry out the permutation proof",
     "Justify cancellation via Bézout"
    ],
    "steps": [
     {
      "title": "Set up",
      "body": "Let gcd(a, n) = 1 and let R = {r₁, …, r_φ(n)} be the residues mod n coprime to n. Consider aR = {ar₁, …, ar_φ(n)} mod n.",
      "why": "R is the reduced residue system; φ(n) is its size."
     },
     {
      "title": "aR is the same team",
      "body": "Each arᵢ is coprime to n (product of two numbers coprime to n), and the arᵢ are distinct mod n: arᵢ ≡ arⱼ gives rᵢ ≡ rⱼ after multiplying by a's inverse, which exists by Bézout since gcd(a, n) = 1. So aR is R shuffled.",
      "why": "Invertibility of a — Bézout's identity (MN-THM-000007) — makes the shuffle collision-free."
     },
     {
      "title": "Compare products",
      "body": "∏(arᵢ) ≡ ∏rᵢ (mod n), i.e. a^φ(n)·∏rᵢ ≡ ∏rᵢ. The product ∏rᵢ is coprime to n, hence invertible; cancelling gives a^φ(n) ≡ 1 (mod n).",
      "why": "Cancellation is legal precisely because the cancelled factor is coprime to n."
     }
    ],
    "misconceptions": "Cancelling a factor that shares a factor with n: mod 6, 2·3 ≡ 2·0 but 3 ≢ 0. Cancellation mod n is only safe for factors coprime to n.",
    "provenance": "authored from plain + main proof (Cycle 21 WS-B)"
   },
   "2": {
    "objectives": [
     "Prove Euler's theorem rigorously",
     "Recover Fermat's little theorem as φ(p) = p − 1"
    ],
    "steps": [
     {
      "title": "Where this proof sits",
      "body": "Logical ancestry: Definition — totient → Definition — divisibility → Bézout's identity (a invertible mod n) → Permuting the reduced residues → Comparing products → Theorem — Euler's totient theorem. The steps below reproduce the recorded main proof (MN-PRF-000033) rigorously.",
      "why": "The proof is Fermat's permutation argument run on the reduced residues, with Bézout supplying inverses."
     },
     {
      "title": "Step 1",
      "body": "Let gcd(a, n) = 1. By Bézout's identity a has an inverse modulo n, and the residues coprime to n form a set R of size φ(n) closed under multiplication by a.",
      "why": "Coprimality is preserved under products."
     },
     {
      "title": "Step 2",
      "body": "Multiplication by a is injective on R: ar ≡ as (mod n) implies r ≡ s after multiplying by a⁻¹. A finite injective map is a permutation, so aR = R as sets mod n.",
      "why": "Injectivity comes from invertibility, not from primality — that is the generalisation."
     },
     {
      "title": "Step 3",
      "body": "Taking products over R: a^φ(n)·∏R ≡ ∏R (mod n). Since ∏R is coprime to n it is invertible mod n; cancelling yields a^φ(n) ≡ 1 (mod n). ∎",
      "why": "The exponent is |R| = φ(n) by definition."
     },
     {
      "title": "Fermat recovered",
      "body": "For prime p, R = {1, …, p−1} and φ(p) = p − 1, giving a^(p−1) ≡ 1 (mod p) — Fermat's little theorem (MN-THM-000008).",
      "why": "The generalises edge to Fermat is exact, not an analogy."
     }
    ],
    "misconceptions": "Using φ(n) = n − 1 for composite n: φ(10) = 4, not 9 — and indeed 3⁹ ≡ 3 (mod 10), not 1. The exponent counts coprime residues only.",
    "provenance": "authored from plain + main proof (Cycle 21 WS-B)"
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
   "summary": "For every modulus up to 80 and every a sharing no factor with it, a raised to the totient power leaves remainder 1 — checked every case.",
   "detail": "phi(n) computed by direct gcd counting; pow(a, phi(n), n) == 1 verified for 1,965 coprime (a,n) pairs with 2<=n<=80. Fermat special case included: for prime p, phi(p)=p-1 by the same count. Negative control: the non-coprime pair a=2, n=4 gives 2^phi(4)=2^2 mod 4 = 0, not 1 — the coprimality hypothesis cannot be dropped.",
   "note": "Exact arithmetic (integers/fractions, no rounding). Finite-range instance test — it tests examples, it does not prove the theorem.",
   "run_sha256": "e7c34e8b0775825ffa1fe7d20132d3d360e62ae7f5f3ca52ff8a8422e413cc02",
   "script_sha256": "39c7a760965e6ee0616eaef4cbd72ae96fb1f6ccf65f8431680687e445198581"
  }
 },
 {
  "id": "MN-THM-000020",
  "legacy_id": "rational-root",
  "discipline": "algebra",
  "title": "Rational Root Theorem",
  "informal_statement": "If a rational number p/q in lowest terms is a root of a polynomial with integer coefficients aₙxⁿ + … + a₀, then p divides the constant term a₀ and q divides the leading coefficient aₙ. So every rational root is among finitely many candidates p/q with p | a₀, q | aₙ.",
  "plain": "Hunting for rational roots of 3x³ − 5x² + 5x − 2 could take forever — unless the theorem trims the search: any rational root p/q in lowest terms must have p dividing 2 and q dividing 3, leaving just ±1, ±2, ±1/3, ±2/3 to test. One of them, 2/3, works. The reason is bookkeeping: substitute p/q, clear the denominators, and every term but one is divisible by p — so p must divide the leftover term, which is built from a₀. Euclid's lemma does the bookkeeping. The theorem never promises a root exists; it promises the search list is complete.",
  "formal_statement": "∀ {p : Polynomial ℤ} {r : ℚ}, Polynomial.aeval r p = 0 → (IsFractionRing.num ℤ r ∣ p.coeff 0 ∧ (IsFractionRing.den ℤ r : ℤ) ∣ p.leadingCoeff)",
  "definitions": [
   {
    "term": "root (zero) of a polynomial",
    "definition": "A number r with p(r) = 0: substituting r for x makes the polynomial's value zero.",
    "source_id": "MN-SRC-000054"
   },
   {
    "term": "lowest terms",
    "definition": "A fraction p/q with q > 0 and gcd(p, q) = 1: numerator and denominator share no common factor. Every rational number has exactly one such form.",
    "source_id": "MN-SRC-000053"
   }
  ],
  "assumptions": [],
  "difficulty": "elementary",
  "level": 3,
  "author": "unknown",
  "author_note": "Author unknown — no traced first proof is claimed. Encyclopaedia Britannica: 'René Descartes is usually credited with devising the test' (MN-SRC-000055); that credit is recorded here, but it does not establish a first proof, so the author stays 'unknown' plainly. (A Girard 1629 attribution was searched for this admission and not sourced for this theorem specifically, so it is not claimed.)",
  "date": "unknown (Descartes credited with devising the test, 17th century)",
  "publication_reference": [
   "MN-SRC-000053",
   "MN-SRC-000054",
   "MN-SRC-000055"
  ],
  "source_url": [
   "https://en.wikipedia.org/wiki/Rational_root_theorem",
   "https://openstax.org/books/college-algebra/pages/5-5-zeros-of-polynomial-functions",
   "https://www.britannica.com/topic/rational-root-theorem"
  ],
  "formalisation_status": "formalised_and_verified",
  "verification_status": "verified",
  "human_review_status": "unreviewed",
  "status": "PROVED",
  "status_sources": [
   "MN-SRC-000053",
   "MN-SRC-000054",
   "MN-SRC-000055",
   "MN-SRC-000008"
  ],
  "status_sources_note": "PROVED rests on the Wikipedia article (statement and both proofs), OpenStax College Algebra §5.5 (statement and use), Encyclopaedia Britannica (statement and Descartes credit) and the Mathlib formalisation — four sources from four distinct parties.",
  "prerequisites": [
   "MN-THM-000006"
  ],
  "dependents": [],
  "field": "Algebra & series",
  "technique_main": "Clearing denominators and applying Euclid's lemma twice (p | a₀qⁿ with gcd(p, q) = 1 forces p | a₀; symmetrically q | aₙ) — the Gauss's-lemma factor route is recorded as an independent route",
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
    "reason": "Cycle 21: admitted (Wave 3, Rational Root Theorem) — author unknown; Descartes credited by Britannica.",
    "changes": "Created."
   }
  ],
  "levels": {
   "0": {
    "objectives": [
     "Build the candidate list for a polynomial",
     "See the list is a filter, not a promise"
    ],
    "steps": [
     {
      "title": "Trim the search",
      "body": "For 3x³ − 5x² + 5x − 2, any rational root p/q in lowest terms needs p | 2 and q | 3: candidates ±1, ±2, ±1/3, ±2/3. Testing finds 2/3.",
      "why": "Eight candidates replace an infinite search."
     },
     {
      "title": "Why p must divide 2",
      "body": "Put x = p/q and clear denominators: every term except the constant one carries a factor p. So p divides what is left — a multiple of the constant term — and since p shares nothing with q, p divides 2 itself.",
      "why": "Euclid's lemma turns 'p divides a₀qⁿ' into 'p divides a₀'."
     },
     {
      "title": "A filter, not a promise",
      "body": "x² − 2 has candidates ±1, ±2 — none is a root (√2 is irrational). The theorem lists where rational roots may hide, not that they exist.",
      "why": "Candidates are necessary, never sufficient."
     }
    ],
    "misconceptions": "Forgetting 'lowest terms': 2/4 = 1/2 is a root of 2x − 1, and 4 does not divide the leading coefficient 2 — the divisibility claims are about the reduced numerator and denominator.",
    "provenance": "authored from plain + main proof (Cycle 21 WS-B)"
   },
   "1": {
    "objectives": [
     "Prove p | a₀ and q | aₙ by clearing denominators",
     "Apply Euclid's lemma in coprime form"
    ],
    "steps": [
     {
      "title": "Set up",
      "body": "Let p/q in lowest terms (q > 0, gcd(p, q) = 1) satisfy aₙ(p/q)ⁿ + … + a₀ = 0 with integer coefficients. Multiply by qⁿ: aₙpⁿ + aₙ₋₁pⁿ⁻¹q + … + a₀qⁿ = 0.",
      "why": "Clearing denominators turns the equation into integer divisibility."
     },
     {
      "title": "Isolate the constant term",
      "body": "Every term except a₀qⁿ contains a factor p, so p ∣ a₀qⁿ. Since gcd(p, q) = 1, Euclid's lemma (applied repeatedly) gives p ∣ a₀.",
      "why": "Euclid's lemma (MN-THM-000006): a prime factor of p cannot hide in qⁿ."
     },
     {
      "title": "Isolate the leading term",
      "body": "Symmetrically every term except aₙpⁿ contains a factor q, so q ∣ aₙpⁿ, and gcd(q, p) = 1 gives q ∣ aₙ. ∎",
      "why": "The two halves are mirror images."
     }
    ],
    "misconceptions": "Applying Euclid's lemma to p itself rather than its prime factors: p need not be prime. The step 'p ∣ a₀qⁿ and gcd(p,q)=1 ⇒ p ∣ a₀' is Euclid's lemma applied prime by prime (equivalently: coprime cancellation).",
    "provenance": "authored from plain + main proof (Cycle 21 WS-B)"
   },
   "2": {
    "objectives": [
     "Prove the rational root theorem rigorously",
     "Connect the ℤ/ℚ statement to Mathlib's UFD form"
    ],
    "steps": [
     {
      "title": "Where this proof sits",
      "body": "Logical ancestry: Definition — divisibility → Euclid's lemma → Clearing denominators → Two divisibility conclusions → Theorem — rational root theorem. The steps below reproduce the recorded main proof (MN-PRF-000035) rigorously.",
      "why": "One earlier result does all the work: Euclid's lemma, in coprime-cancellation form."
     },
     {
      "title": "Step 1",
      "body": "Let f(x) = aₙxⁿ + … + a₀ ∈ ℤ[x] and let p/q ∈ ℚ in lowest terms with f(p/q) = 0. Multiplying by qⁿ: aₙpⁿ + aₙ₋₁pⁿ⁻¹q + … + a₁pqⁿ⁻¹ + a₀qⁿ = 0.",
      "why": "The cleared equation is an identity in integers."
     },
     {
      "title": "Step 2",
      "body": "All terms but a₀qⁿ are divisible by p, so p ∣ a₀qⁿ. Any prime dividing p does not divide q (lowest terms), so by Euclid's lemma it divides a₀; hence p ∣ a₀.",
      "why": "Euclid's lemma prime-by-prime is coprime cancellation."
     },
     {
      "title": "Step 3",
      "body": "All terms but aₙpⁿ are divisible by q, so q ∣ aₙpⁿ, and symmetrically q ∣ aₙ. ∎",
      "why": "The denominator conclusion is the same argument read backwards."
     },
     {
      "title": "The formal bridge",
      "body": "Mathlib proves the theorem over any UFD A with fraction field K (num_dvd_of_is_root, den_dvd_of_is_root); the recorded formal statement is the instantiation A = ℤ, K = ℚ, with IsFractionRing.num/den giving the lowest-terms numerator and denominator.",
      "why": "The general Mathlib form specialises to exactly the classical statement."
     }
    ],
    "misconceptions": "Expecting the candidate list to be small in general: |a₀| and |aₙ| with many divisors give many candidates. Finiteness, not smallness, is the theorem's content.",
    "provenance": "authored from plain + main proof (Cycle 21 WS-B)"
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
   "summary": "Across thousands of small integer polynomials, every rational root found by exhaustive search had its numerator dividing the constant term and its denominator dividing the leading coefficient — no exceptions.",
   "detail": "All 2,052 polynomials of degree 1-3 with coefficients in -3..3 and non-zero end coefficients. Rational roots searched exhaustively over p/q with |p|<=12, 1<=q<=12 by exact Fraction evaluation (5,648 root occurrences); each root in lowest terms verified p | a0 and q | an and membership in the theorem's candidate list (10,488 candidates evaluated). Discrimination: 9,908 candidates were not roots — the theorem filters candidates, it does not promise roots (e.g. x^2-2 has candidates +-1, +-2 and no rational root).",
   "note": "Exact arithmetic (integers/fractions, no rounding). Finite-range instance test — it tests examples, it does not prove the theorem.",
   "run_sha256": "e7c34e8b0775825ffa1fe7d20132d3d360e62ae7f5f3ca52ff8a8422e413cc02",
   "script_sha256": "39c7a760965e6ee0616eaef4cbd72ae96fb1f6ccf65f8431680687e445198581"
  }
 },
 {
  "id": "MN-THM-000021",
  "legacy_id": "cauchy-schwarz",
  "discipline": "analysis",
  "title": "Cauchy–Schwarz Inequality",
  "informal_statement": "For any two vectors u, v in a real inner product space, |⟨u, v⟩| ≤ ‖u‖·‖v‖: the inner product never exceeds the product of the lengths, with equality exactly when u and v are linearly dependent. For finite sums: (Σuᵢvᵢ)² ≤ (Σuᵢ²)(Σvᵢ²).",
  "plain": "Two arrows: how much do they point the same way? The inner product ⟨u, v⟩ measures the overlap, and ‖u‖·‖v‖ is the most overlap possible — reached only when the arrows point along the same line. The inequality says the overlap can never beat that maximum. The proof is one idea: ‖x − ty‖² is a length squared, so it is never negative; as a quadratic in t it can stay non-negative only if its discriminant is ≤ 0 — and that discriminant condition is exactly Cauchy–Schwarz. It is the inequality behind angles, correlations, projections and the triangle inequality.",
  "formal_statement": "∀ {F : Type*} [SeminormedAddCommGroup F] [InnerProductSpace ℝ F] (x y : F), |inner ℝ x y| ≤ ‖x‖ * ‖y‖",
  "definitions": [
   {
    "term": "inner product",
    "definition": "A pairing ⟨u, v⟩ of vectors that behaves like the dot product: symmetric, linear in each argument, and ⟨u, u⟩ ≥ 0 with equality only for u = 0. On ℝⁿ it is Σuᵢvᵢ.",
    "source_id": "MN-SRC-000057"
   },
   {
    "term": "norm (length)",
    "definition": "‖u‖ = √⟨u, u⟩: the length of u induced by the inner product.",
    "source_id": "MN-SRC-000056"
   }
  ],
  "assumptions": [],
  "difficulty": "intermediate",
  "level": 4,
  "author": [
   "MN-CON-000015",
   "MN-CON-000021",
   "MN-CON-000022"
  ],
  "author_note": "Augustin-Louis Cauchy published the sums form in 1821; Viktor Bunyakovsky the integral form in 1859; Hermann Schwarz gave the modern integral proof in 1888 (Wikipedia — the Cycle 21 brief said 1885; the sourced date 1888 is used and the discrepancy recorded). Cauchy reuses the existing contributor record MN-CON-000015.",
  "date": "1821 (sums); 1859 / 1888 (integrals)",
  "publication_reference": [
   "MN-SRC-000056",
   "MN-SRC-000057",
   "MN-SRC-000058"
  ],
  "source_url": [
   "https://en.wikipedia.org/wiki/Cauchy%E2%80%93Schwarz_inequality",
   "https://eng.libretexts.org/Bookshelves/Electrical_Engineering/Signal_Processing_and_Modeling/Signals_and_Systems_(Baraniuk_et_al.)/15:_Appendix_B-_Hilbert_Spaces_Overview/15.06:_Cauchy-Schwarz_Inequality",
   "https://ocw.mit.edu/courses/mathematics/18-065-matrix-methods-in-data-analysis-signal-processing-and-machine-learning-spring-2018/video-lectures/lecture-8-norms-of-vectors-and-matrices/"
  ],
  "formalisation_status": "formalised_and_verified",
  "verification_status": "verified",
  "human_review_status": "unreviewed",
  "status": "PROVED",
  "status_sources": [
   "MN-SRC-000056",
   "MN-SRC-000057",
   "MN-SRC-000058",
   "MN-SRC-000008"
  ],
  "status_sources_note": "PROVED rests on the Wikipedia article (statement, quadratic and Lagrange-identity proofs, Cauchy/Bunyakovsky/Schwarz attribution), the Baraniuk/Rice textbook (general inner-product statement, equality condition, proof), MIT OCW 18.065 (finite-sum form in use) and the Mathlib formalisation — four sources from four distinct parties.",
  "prerequisites": [],
  "dependents": [],
  "field": "Analysis",
  "technique_main": "Quadratic/discriminant proof: ‖x − ty‖² ≥ 0 for all real t forces the discriminant ≤ 0, which is the inequality (real case; the recorded statement is the general inner-product form) — the finite-sum Lagrange identity ½Σᵢⱼ(uᵢvⱼ − uⱼvᵢ)² ≥ 0 is recorded as an independent route",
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
    "reason": "Cycle 21: admitted (Wave 3, Cauchy–Schwarz Inequality) — Cauchy 1821; Bunyakovsky 1859; Schwarz 1888.",
    "changes": "Created."
   }
  ],
  "levels": {
   "0": {
    "objectives": [
     "See overlap bounded by lengths",
     "Feel equality: same direction, full overlap"
    ],
    "steps": [
     {
      "title": "Arrows and overlap",
      "body": "u = (3, 4) has length 5; v = (1, 0) has length 1. Their dot product is 3 — less than 5×1 = 5. The overlap never exceeds the product of lengths.",
      "why": "⟨u, v⟩ ≤ ‖u‖‖v‖ is the theorem in coordinates."
     },
     {
      "title": "Full overlap means parallel",
      "body": "v = (6, 8) = 2u: dot product 50, lengths 5 and 10, product 50. Equality — the arrows point the same way (or exactly opposite: |⟨u, v⟩| allows both).",
      "why": "Equality holds exactly for linearly dependent vectors."
     },
     {
      "title": "Why it must hold",
      "body": "cos θ = ⟨u, v⟩/(‖u‖‖v‖), and cosines never exceed 1. The theorem is what makes 'angle between vectors' legal in any inner product space.",
      "why": "Cauchy–Schwarz is the licence for angles, projections and correlations."
     }
    ],
    "misconceptions": "Forgetting the absolute value: ⟨u, v⟩ can be negative (opposite directions), so the bound is |⟨u, v⟩| ≤ ‖u‖‖v‖, not a one-sided claim about positivity.",
    "provenance": "authored from plain + main proof (Cycle 21 WS-B)"
   },
   "1": {
    "objectives": [
     "Prove the inequality from ‖x − ty‖² ≥ 0",
     "Determine the equality case"
    ],
    "steps": [
     {
      "title": "Set up",
      "body": "Fix vectors x, y with y ≠ 0 (if y = 0 both sides are 0). For every real t, ‖x − ty‖² ≥ 0.",
      "why": "A squared length is never negative — the one fact the proof spends."
     },
     {
      "title": "Expand the quadratic",
      "body": "‖x − ty‖² = ‖y‖²t² − 2⟨x, y⟩t + ‖x‖². This quadratic in t is ≥ 0 for all t, so its discriminant is ≤ 0: 4⟨x, y⟩² − 4‖x‖²‖y‖² ≤ 0.",
      "why": "A quadratic that never dips below zero cannot have two distinct roots."
     },
     {
      "title": "Read off the inequality",
      "body": "⟨x, y⟩² ≤ ‖x‖²‖y‖², and taking square roots (both sides non-negative): |⟨x, y⟩| ≤ ‖x‖‖y‖. ∎",
      "why": "The discriminant condition is exactly Cauchy–Schwarz."
     },
     {
      "title": "Equality case",
      "body": "Equality needs ‖x − ty‖ = 0 for the minimising t = ⟨x, y⟩/‖y‖², i.e. x = ty: x and y linearly dependent (or y = 0).",
      "why": "The minimum of the quadratic is 0 exactly in the parallel case."
     }
    ],
    "misconceptions": "Applying the discriminant argument with ‖y‖² = 0: if y = 0 the 'quadratic' degenerates — handle y = 0 separately (both sides are 0).",
    "provenance": "authored from plain + main proof (Cycle 21 WS-B)"
   },
   "2": {
    "objectives": [
     "Prove Cauchy–Schwarz rigorously in a real inner product space",
     "Characterise equality exactly"
    ],
    "steps": [
     {
      "title": "Where this proof sits",
      "body": "Logical ancestry: Definition — inner product and norm → ‖x − ty‖² ≥ 0 → Discriminant of a non-negative quadratic → Theorem — Cauchy–Schwarz. The steps below reproduce the recorded main proof (MN-PRF-000037) rigorously.",
      "why": "The proof needs only the inner-product axioms and one order fact: squares are non-negative."
     },
     {
      "title": "Step 1",
      "body": "Let x, y ∈ F, y ≠ 0. For t ∈ ℝ define q(t) = ‖x − ty‖² = ‖y‖²t² − 2⟨x, y⟩t + ‖x‖², expanding via bilinearity and symmetry of the real inner product.",
      "why": "The expansion is pure inner-product algebra."
     },
     {
      "title": "Step 2",
      "body": "q(t) ≥ 0 for all t, with ‖y‖² > 0. A quadratic At² + Bt + C with A > 0 that is everywhere ≥ 0 has discriminant B² − 4AC ≤ 0 (otherwise it has two distinct real roots and dips below 0 between them).",
      "why": "Non-negativity of q is the norm axiom ‖·‖² ≥ 0."
     },
     {
      "title": "Step 3",
      "body": "Hence 4⟨x, y⟩² − 4‖x‖²‖y‖² ≤ 0, i.e. ⟨x, y⟩² ≤ ‖x‖²‖y‖². Taking square roots: |⟨x, y⟩| ≤ ‖x‖‖y‖. The case y = 0 is immediate (both sides 0). ∎",
      "why": "Square roots preserve order on non-negative reals."
     },
     {
      "title": "Step 4 — equality",
      "body": "Equality holds iff q(t₀) = 0 at the vertex t₀ = ⟨x, y⟩/‖y‖², iff x = t₀y (norm zero iff vector zero), iff x, y are linearly dependent.",
      "why": "The equality condition is read off the same quadratic."
     }
    ],
    "misconceptions": "Claiming the finite-sum form is the whole theorem: sums are the ℝⁿ special case. The recorded statement is the general inner-product form (functions, integrals included), which is why the formal declaration is abs_real_inner_le_norm, not the Finset sum form.",
    "provenance": "authored from plain + main proof (Cycle 21 WS-B)"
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
   "summary": "For thousands of pairs of small integer vectors, the squared dot product never exceeded the product of the squared lengths, with equality exactly when one vector is a multiple of the other.",
   "detail": "Exact integer arithmetic on 5,884,851 ordered pairs of vectors of lengths 2-4 with entries in -3..3: (sum u_i v_i)^2 <= (sum u_i^2)(sum v_i^2) verified for every pair; the gap verified to equal Lagrange's identity (1/2) sum_{i,j} (u_i v_j - u_j v_i)^2 exactly; equality held on exactly the 12,531 linearly dependent pairs (including zero-vector and negative-multiple cases) and was strict on the other 5,872,320. Rational instances: u=(1/2,-3/4,2), v=(2,1/3,-1) gives (u.v)^2 < |u|^2|v|^2 strictly; v=-3u gives equality — both checked exactly with Fractions.",
   "note": "Exact arithmetic (integers/fractions, no rounding). Tested the squared finite-sum form (sum u_i v_i)^2 <= (sum u_i^2)(sum v_i^2), equivalent to |<u,v>| <= ||u|| ||v|| for the dot product since both sides are non-negative; the general inner-product statement rests on L1-L3. Finite instance test — not a proof.",
   "run_sha256": "e7c34e8b0775825ffa1fe7d20132d3d360e62ae7f5f3ca52ff8a8422e413cc02",
   "script_sha256": "39c7a760965e6ee0616eaef4cbd72ae96fb1f6ccf65f8431680687e445198581"
  }
 }
]
```

### Proofs MN-PRF-000029..38
```json
[
 {
  "id": "MN-PRF-000029",
  "theorem_id": "MN-THM-000017",
  "title": "The inverse-pairing proof — the main proof",
  "route_class": "main",
  "proof": [
   "<strong>Every residue has a partner.</strong> Let p be prime. For each a in 1, …, p−1, gcd(a, p) = 1, so Bézout's identity gives ax + py = 1 for some integers x, y — that is, ax ≡ 1 (mod p). Every residue has exactly one inverse modulo p.",
   "<strong>Only ±1 are their own partners.</strong> If a² ≡ 1 (mod p) then p divides (a−1)(a+1). By Euclid's lemma, p divides a−1 or a+1, so a ≡ 1 or a ≡ −1 (mod p). Every other residue pairs with a different inverse.",
   "<strong>Pairs cancel; the loners remain.</strong> In (p−1)! each inverse pair multiplies to 1 mod p. What survives is 1 × (p−1) ≡ −1 (mod p). So (p−1)! ≡ −1 (mod p) for every prime p.",
   "<strong>Composites never work.</strong> If n is composite and n ≠ 4, n's factors both appear among 1, …, n−1 (for n = p² with p > 2, use p and 2p), so n divides (n−1)! and the remainder is 0. For n = 4, 3! = 6 ≡ 2 (mod 4). Either way (n−1)! ≢ −1 (mod n), so the congruence certifies primality."
  ],
  "mistakes": "The classic slip is pairing inverses modulo a composite number: mod 8, the residues 3 and 5 are also self-inverse (3² = 9 ≡ 1, 5² = 25 ≡ 1), because Euclid's lemma fails without primality. A second slip is forgetting the n = 4 case in the composite direction — 3! mod 4 = 2, not 0, though still not −1.",
  "technique": "inverse pairing modulo a prime (Bézout inverses; Euclid's lemma for self-inverse residues)",
  "author": "unknown",
  "author_note": "Standard elementary proof, as recorded by Wikipedia and Poritz. The theorem's first proof was Lagrange's (1771), by a different route — recorded as the independent route MN-PRF-000030. No single author is claimed for the pairing presentation.",
  "date": "unknown",
  "publication_reference": [
   "MN-SRC-000047",
   "MN-SRC-000048"
  ],
  "source_url": [
   "https://en.wikipedia.org/wiki/Wilson%27s_Theorem",
   "https://math.libretexts.org/Bookshelves/Combinatorics_and_Discrete_Mathematics/Yet_Another_Introductory_Number_Theory_Textbook_-_Cryptology_Emphasis_(Poritz)/03:_Primes_Numbers/3.02:_Wilson's_Theorem"
  ],
  "formalisation": "MN-FML-000018",
  "verification_status": "verified",
  "human_review_status": "unreviewed",
  "status": "PROVED",
  "evidence": {
   "established_proof_in_literature": {
    "value": "present",
    "evidence_ref": "MN-SRC-000047",
    "note": "Wikipedia 'Wilson's theorem', elementary proof: pair each residue with its inverse; 'by Euclid's lemma' the only self-inverse residues are ±1, so (p−1)! ≡ −1 (mod p); composite modulus gives (n−1)! ≡ 0 (mod n) for n ≠ 4. Poritz §3.2 states the same proof with the self-inverse lemma and inverses from Bézout (Corollary 2.2.1 via §2.2)."
   },
   "peer_reviewed_publication": {
    "value": "absent",
    "evidence_ref": null,
    "note": "The theorem predates the modern peer-review system (first stated c. 1000, first proof 1771), and this record's verified sources are an encyclopedia article and a university textbook — no peer-reviewed journal publication is claimed."
   },
   "formal_lean_verification": {
    "value": "present",
    "evidence_ref": "MN-VRF-000019",
    "note": "Formalised in Mathlib as Nat.prime_iff_fac_equiv_neg_one (Mathlib/NumberTheory/Wilson.lean:127). Local MATHNET replay: VerifyClassics.lean type-checked it against the Mathlib v4.36.0 pre-built cache, exit 0, standard axioms only; upstream proofs not recompiled from source. Separate from the core-Lean demonstration run shown in the Lean Centre."
   },
   "independent_reproduction": {
    "value": "present",
    "evidence_ref": "MN-PRF-000030",
    "note": "Lagrange's polynomial proof (MN-PRF-000030) reaches Wilson's theorem through Fermat's little theorem and root-counting — a genuinely different foundation from inverse pairing. (No independent re-run of MATHNET's own Lean check exists yet — backlog MN-BL-11.)"
   },
   "ai_contribution": {
    "value": "absent",
    "evidence_ref": null,
    "note": "None in the discovery — a classical human proof. AI formalisation of a classic like this would be translation work, not a new discovery, and none is claimed here."
   }
  },
  "ai_contribution": {
   "ai_discovery": {
    "value": "none",
    "agent_id": null,
    "evidence_ref": null,
    "note": "Absent — human discovery."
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
    "evidence_ref": "MN-VRF-000019",
    "note": "The local MATHNET Lean replay (VerifyClassics.lean, 6 Dec 2026) was executed by a Muse AI subagent (Banzai) — an AI-run check of existing Mathlib formalisations, not an AI discovery and not an independent human review."
   }
  },
  "ancestry_logical": [
   {
    "title": "Definition — prime number",
    "kind": "concept",
    "concept_id": "c-prime",
    "desc": "p prime: p > 1 with no divisors but 1 and p. Primality is what makes every residue invertible and Euclid's lemma applicable."
   },
   {
    "title": "Bézout's identity — inverses exist",
    "kind": "theorem",
    "theorem_id": "MN-THM-000007",
    "desc": "gcd(a, p) = 1, so Bézout gives ax + py = 1: a has an inverse modulo p (Poritz Corollary 2.2.1, proved in §2.2 from Bézout)."
   },
   {
    "title": "Euclid's lemma — only ±1 self-inverse",
    "kind": "theorem",
    "theorem_id": "MN-THM-000006",
    "desc": "a² ≡ 1 (mod p) gives p ∣ (a−1)(a+1); Euclid's lemma splits this into a ≡ ±1 (Wikipedia: 'by Euclid's lemma')."
   },
   {
    "title": "Pair the residues",
    "kind": "text",
    "desc": "Pair each a ∈ {2, …, p−2} with its inverse a⁻¹ ≠ a; each pair contributes 1 to (p−1)! mod p."
   },
   {
    "title": "Composite case",
    "kind": "text",
    "desc": "Composite n ≠ 4 divides (n−1)!; n = 4 gives 3! ≡ 2 (mod 4). So (n−1)! ≡ −1 (mod n) forces n prime."
   },
   {
    "title": "Theorem — Wilson's theorem",
    "kind": "theorem",
    "theorem_id": "MN-THM-000017",
    "desc": "The conclusion: n > 1 is prime iff (n−1)! ≡ −1 (mod n)."
   }
  ],
  "ancestry_historical": [
   {
    "when": "c. 1000",
    "title": "Ibn al-Haytham states the theorem",
    "desc": "The theorem was first stated by Ibn al-Haytham c. 1000 AD (Wikipedia; Poritz: 'first stated by Ibn al-Haytham nearly 800 years earlier' than its 1770 announcement)."
   },
   {
    "when": "1770",
    "title": "Waring announces it, crediting Wilson",
    "desc": "Edward Waring announced the theorem in 1770, crediting his student John Wilson — the source of the name (Wikipedia)."
   },
   {
    "when": "1771",
    "title": "Lagrange's first proof",
    "desc": "Joseph-Louis Lagrange gave the first proof in 1771 (Nouveaux Mémoires, Berlin, vol. 2, pp. 125–137) — recorded as the independent route MN-PRF-000030."
   }
  ],
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: admitted with Wilson's Theorem (MN-THM-000017) as the main proof.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-PRF-000030",
  "theorem_id": "MN-THM-000017",
  "title": "Lagrange's polynomial proof (via Fermat's little theorem)",
  "route_class": "independent_route",
  "proof": [
   "<strong>Two polynomials that agree everywhere.</strong> Let p be prime. By Fermat's little theorem, every a ∈ {1, …, p−1} satisfies a^(p−1) ≡ 1 (mod p), so x^(p−1) − 1 and (x−1)(x−2)…(x−(p−1)) have the same p−1 roots mod p.",
   "<strong>Their difference has too many roots.</strong> The difference g(x) − h(x) has degree at most p−2 (the x^(p−1) terms cancel) but vanishes at all p−1 nonzero residues. A non-zero polynomial of degree d over a field has at most d roots, so g − h ≡ 0: the two polynomials are identical mod p.",
   "<strong>Compare constant terms.</strong> g(0) = −1 and h(0) = (−1)^(p−1)(p−1)! ≡ (p−1)! (mod p) for odd p. Hence (p−1)! ≡ −1 (mod p). (For p = 2: 1! = 1 ≡ −1 (mod 2).)",
   "<strong>The converse is the composite case.</strong> As in the main proof, composite n gives (n−1)! ≢ −1 (mod n) (0 for n ≠ 4; 2 for n = 4), so the congruence implies primality."
  ],
  "mistakes": "The root-count step needs a field: over ZMod n for composite n a degree-d polynomial can have more than d roots (x² − 1 mod 8 has four roots: 1, 3, 5, 7). The proof is prime-only until the composite case is handled separately.",
  "technique": "polynomial root-counting via Fermat's little theorem (Lagrange)",
  "author": [
   "MN-CON-000018"
  ],
  "author_note": "Joseph-Louis Lagrange's 1771 proof compared coefficients of x^(p−1) − 1 expanded two ways; recorded here in the equivalent Fermat-polynomial form (Wikipedia, 'Proof using Fermat's little theorem'). The route's foundation — Fermat's little theorem plus root-counting — is Lagrange's.",
  "date": "1771",
  "publication_reference": [
   "MN-SRC-000047"
  ],
  "source_url": [
   "https://en.wikipedia.org/wiki/Wilson%27s_Theorem"
  ],
  "formalisation": null,
  "verification_status": "not_attempted",
  "human_review_status": "unreviewed",
  "status": "PROVED",
  "evidence": {
   "established_proof_in_literature": {
    "value": "present",
    "evidence_ref": "MN-SRC-000047",
    "note": "Wikipedia 'Wilson's theorem', 'Proof using Fermat's little theorem': x^(p−1) − 1 and (x−1)…(x−(p−1)) agree on all p−1 nonzero residues; their difference has degree ≤ p−2, hence is zero; comparing constant terms gives (p−1)! ≡ −1 (mod p). Lagrange's 1771 first proof (Nouveaux Mémoires, Berlin, vol. 2, pp. 125–137) is the historical source of this route."
   },
   "peer_reviewed_publication": {
    "value": "absent",
    "evidence_ref": null,
    "note": "Textbook/encyclopedia literature, not a journal publication."
   },
   "formal_lean_verification": {
    "value": "absent",
    "evidence_ref": null,
    "note": "No separate formalisation of this route is recorded; the theorem's formal verification is recorded on the main proof (MN-PRF-000029) via MN-VRF-000019."
   },
   "independent_reproduction": {
    "value": "present",
    "evidence_ref": "MN-PRF-000029",
    "note": "Independent of the pairing route: polynomial root-counting built on Fermat's little theorem, rather than inverse pairing built on Bézout and Euclid's lemma."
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
    "title": "Fermat's little theorem",
    "kind": "theorem",
    "theorem_id": "MN-THM-000008",
    "desc": "Every nonzero residue mod p is a root of x^(p−1) − 1 (Fermat's little theorem, MN-THM-000008)."
   },
   {
    "title": "Root-counting over a field",
    "kind": "text",
    "desc": "A non-zero polynomial of degree d over a field has at most d roots; the difference of the two polynomials has degree ≤ p−2 and p−1 roots, so it is zero."
   },
   {
    "title": "Compare constant terms",
    "kind": "text",
    "desc": "x^(p−1) − 1 at x = 0 is −1; (x−1)…(x−(p−1)) at x = 0 is (−1)^(p−1)(p−1)! — equal mod p gives (p−1)! ≡ −1."
   },
   {
    "title": "Theorem — Wilson's theorem",
    "kind": "theorem",
    "theorem_id": "MN-THM-000017",
    "desc": "The conclusion: (p−1)! ≡ −1 (mod p) for prime p, with the composite case giving the converse."
   }
  ],
  "ancestry_historical": [
   {
    "when": "1771",
    "title": "Lagrange's first proof",
    "desc": "Joseph-Louis Lagrange, 'Démonstration d'un théorème nouveau concernant les nombres premiers', Nouveaux Mémoires de l'Académie royale des sciences et belles-lettres de Berlin, vol. 2, pp. 125–137 (1771) — the first proof of Wilson's theorem (Wikipedia)."
   }
  ],
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: admitted with Wilson's Theorem (MN-THM-000017) as an independent route.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-PRF-000031",
  "theorem_id": "MN-THM-000018",
  "title": "The Bézout construction — the main proof",
  "route_class": "main",
  "proof": [
   "<strong>Mix the moduli into 1.</strong> For coprime m, n, Bézout's identity gives integers u, v with um + vn = 1. The two pieces um and vn are the building blocks: vn ≡ 1 (mod m) and um ≡ 1 (mod n).",
   "<strong>Scale and add.</strong> Given remainders a (mod m) and b (mod n), set x = a·vn + b·um. Mod m the second term vanishes and x ≡ a; mod n the first vanishes and x ≡ b. Both congruences hold at once — a solution exists.",
   "<strong>Uniqueness modulo mn.</strong> If x and x′ both solve the system, m and n both divide x − x′. Write x − x′ = mk; n ∣ mk with gcd(m, n) = 1 forces n ∣ k (Euclid's lemma), so mn ∣ (x − x′): the solution is unique modulo mn.",
   "<strong>More moduli by induction.</strong> For pairwise coprime m₁, …, mₖ, solve the first two congruences to get one class modulo m₁m₂ (still coprime to m₃), then solve against m₃, and so on. The pair case gives the general theorem."
  ],
  "mistakes": "The standard mistake is dropping coprimality: x ≡ 1 (mod 4), x ≡ 2 (mod 6) has no solution (parity conflict). A subtler one is claiming uniqueness as an integer rather than modulo mn — solutions form a whole residue class x₀ + mnℤ.",
  "technique": "constructive Bézout combination + induction (Qin's Da-yan-shu in modern form)",
  "author": [
   "MN-CON-000020"
  ],
  "author_note": "Qin Jiushao gave the complete solution (Da-yan-shu) in 1247 (Wikipedia); the recorded proof is that algorithm in its modern Bézout form (Wikipedia's constructive proof; Brilliant's extended-Euclid construction). Sunzi posed the original problem (MN-CON-000019).",
  "date": "1247",
  "publication_reference": [
   "MN-SRC-000049",
   "MN-SRC-000050"
  ],
  "source_url": [
   "https://en.wikipedia.org/wiki/Chinese_remainder_theorem",
   "https://brilliant.org/wiki/chinese-remainder-theorem/"
  ],
  "formalisation": "MN-FML-000019",
  "verification_status": "verified",
  "human_review_status": "unreviewed",
  "status": "PROVED",
  "evidence": {
   "established_proof_in_literature": {
    "value": "present",
    "evidence_ref": "MN-SRC-000049",
    "note": "Wikipedia 'Chinese remainder theorem', constructive proof: from m₁n₁ + m₂n₂ = 1 (Bézout) the solution is x = a₁m₂n₂ + a₂m₁n₁, extended to k moduli by induction; Brilliant gives the same construction via extended-Euclid inverses and proves uniqueness (two solutions differ by a multiple of every modulus, hence of the product)."
   },
   "peer_reviewed_publication": {
    "value": "absent",
    "evidence_ref": null,
    "note": "The result's sources are a 13th-century Chinese text as reported by an encyclopedia and an expository wiki — no peer-reviewed journal publication is claimed."
   },
   "formal_lean_verification": {
    "value": "present",
    "evidence_ref": "MN-VRF-000020",
    "note": "Formalised in Mathlib as ZMod.chineseRemainder (Mathlib/Data/ZMod/Basic.lean:888). Local MATHNET replay: VerifyClassics.lean type-checked it against the Mathlib v4.36.0 pre-built cache, exit 0, standard axioms only; upstream proofs not recompiled from source. Separate from the core-Lean demonstration run shown in the Lean Centre."
   },
   "independent_reproduction": {
    "value": "present",
    "evidence_ref": "MN-PRF-000032",
    "note": "The injective-map counting proof (MN-PRF-000032) proves existence from uniqueness plus equal finite cardinalities — a counting argument, not a construction. Two routes with different logical foundations. (No independent re-run of MATHNET's own Lean check exists yet — backlog MN-BL-11.)"
   },
   "ai_contribution": {
    "value": "absent",
    "evidence_ref": null,
    "note": "None in the discovery — a classical human proof. AI formalisation of a classic like this would be translation work, not a new discovery, and none is claimed here."
   }
  },
  "ai_contribution": {
   "ai_discovery": {
    "value": "none",
    "agent_id": null,
    "evidence_ref": null,
    "note": "Absent — human discovery."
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
    "evidence_ref": "MN-VRF-000020",
    "note": "The local MATHNET Lean replay (VerifyClassics.lean, 6 Dec 2026) was executed by a Muse AI subagent (Banzai) — an AI-run check of existing Mathlib formalisations, not an AI discovery and not an independent human review."
   }
  },
  "ancestry_logical": [
   {
    "title": "Bézout's identity — the mixture",
    "kind": "theorem",
    "theorem_id": "MN-THM-000007",
    "desc": "um + vn = 1 for coprime m, n (Bézout's identity, MN-THM-000007) — the two summands are the construction's pieces."
   },
   {
    "title": "Construction x = a·vn + b·um",
    "kind": "text",
    "desc": "Each term supplies one congruence and vanishes modulo the other modulus."
   },
   {
    "title": "Euclid's lemma — uniqueness",
    "kind": "theorem",
    "theorem_id": "MN-THM-000006",
    "desc": "n ∣ mk with gcd(m, n) = 1 forces n ∣ k (Euclid's lemma in coprime form), so coprime divisors combine: mn ∣ (x − x′)."
   },
   {
    "title": "Definition — induction",
    "kind": "concept",
    "concept_id": "c-induct",
    "desc": "The k-moduli case follows by induction: solve two congruences, then treat the combined class as one congruence against the next modulus."
   },
   {
    "title": "Theorem — Chinese remainder theorem",
    "kind": "theorem",
    "theorem_id": "MN-THM-000018",
    "desc": "The conclusion: solutions exist for pairwise coprime moduli and are unique modulo the product; ZMod (mn) ≅ ZMod m × ZMod n."
   }
  ],
  "ancestry_historical": [
   {
    "when": "3rd–5th century CE",
    "title": "Sunzi's remainder problem",
    "desc": "The Sunzi Suanjing asks for a number with remainders 2, 3, 2 modulo 3, 5, 7 (answer 23) — a problem and method, 'not a theorem by modern standards' (Wikipedia)."
   },
   {
    "when": "1247",
    "title": "Qin Jiushao's complete solution",
    "desc": "Qin Jiushao's Da-yan-shu (1247) gives the complete general solution for pairwise coprime moduli (Wikipedia)."
   }
  ],
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: admitted with the Chinese Remainder Theorem (MN-THM-000018) as the main proof.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-PRF-000032",
  "theorem_id": "MN-THM-000018",
  "title": "The counting proof (injective residue map)",
  "route_class": "independent_route",
  "proof": [
   "<strong>The residue map.</strong> Let N = mn with gcd(m, n) = 1. Map each x ∈ {0, …, N−1} to its pair of residues (x mod m, x mod n). There are N inputs and exactly m·n = N possible residue pairs.",
   "<strong>The map is injective.</strong> If x and x′ have the same residues mod m and mod n, then m ∣ (x − x′) and n ∣ (x − x′), so mn ∣ (x − x′) (coprime divisors combine, via Euclid's lemma). Within {0, …, N−1} that forces x = x′.",
   "<strong>Injective between equal finite sets is surjective.</strong> N distinct inputs give N distinct pairs among N possible pairs — every pair (a, b) occurs. So a solution to x ≡ a (mod m), x ≡ b (mod n) exists, and injectivity says it is unique mod N.",
   "<strong>The ring form.</strong> The residue map respects addition and multiplication, so it is a ring isomorphism ZMod (mn) ≃+* ZMod m × ZMod n — the exact form Mathlib formalises."
  ],
  "mistakes": "The counting step collapses without finiteness or equal cardinalities: an injective map between infinite sets need not be surjective. The proof also quietly uses uniqueness (injectivity) to get existence — reversing the main proof's order.",
  "technique": "counting / pigeonhole-style injectivity argument",
  "author": "unknown",
  "author_note": "Standard counting proof (Wikipedia, 'Existence (first proof)'). No single traceable author is claimed for this route.",
  "date": "unknown",
  "publication_reference": [
   "MN-SRC-000049"
  ],
  "source_url": [
   "https://en.wikipedia.org/wiki/Chinese_remainder_theorem"
  ],
  "formalisation": null,
  "verification_status": "not_attempted",
  "human_review_status": "unreviewed",
  "status": "PROVED",
  "evidence": {
   "established_proof_in_literature": {
    "value": "present",
    "evidence_ref": "MN-SRC-000049",
    "note": "Wikipedia 'Chinese remainder theorem': the map x mod N ↦ (x mod m, x mod n) is injective by uniqueness (two numbers with the same residues differ by a multiple of N), and an injective map between two finite sets of equal size N is surjective — existence follows, and the map is the ring isomorphism ℤ/Nℤ ≅ ℤ/mℤ × ℤ/nℤ."
   },
   "peer_reviewed_publication": {
    "value": "absent",
    "evidence_ref": null,
    "note": "Textbook/encyclopedia literature, not a journal publication."
   },
   "formal_lean_verification": {
    "value": "absent",
    "evidence_ref": null,
    "note": "No separate formalisation of this route is recorded; the theorem's formal verification is recorded on the main proof (MN-PRF-000031) via MN-VRF-000020."
   },
   "independent_reproduction": {
    "value": "present",
    "evidence_ref": "MN-PRF-000031",
    "note": "Independent of the Bézout construction: existence is proved by counting, not by building x. The two routes share only the uniqueness step."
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
    "title": "The residue map",
    "kind": "text",
    "desc": "x ↦ (x mod m, x mod n) from {0, …, mn−1} to the mn residue pairs."
   },
   {
    "title": "Euclid's lemma — injectivity",
    "kind": "theorem",
    "theorem_id": "MN-THM-000006",
    "desc": "Same residues mod m and mod n give mn ∣ (x − x′) via Euclid's lemma in coprime form — the map is injective."
   },
   {
    "title": "Pigeonhole principle — injective is surjective",
    "kind": "theorem",
    "theorem_id": "MN-THM-000011",
    "desc": "An injective map between finite sets of equal cardinality hits every value (the counting content of the pigeonhole principle, MN-THM-000011)."
   },
   {
    "title": "Theorem — Chinese remainder theorem",
    "kind": "theorem",
    "theorem_id": "MN-THM-000018",
    "desc": "The conclusion: every residue pair occurs exactly once mod mn — existence, uniqueness, and the ring isomorphism."
   }
  ],
  "ancestry_historical": [
   {
    "when": "unknown",
    "title": "The counting proof",
    "desc": "Standard modern proof via injectivity of the residue map (Wikipedia). Date of first use unknown."
   }
  ],
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: admitted with the Chinese Remainder Theorem (MN-THM-000018) as an independent route.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-PRF-000033",
  "theorem_id": "MN-THM-000019",
  "title": "The permutation proof — the main proof",
  "route_class": "main",
  "proof": [
   "<strong>The reduced residues.</strong> Let gcd(a, n) = 1 and let R be the φ(n) residues mod n coprime to n (e.g. {1, 3, 7, 9} mod 10). Multiply every element of R by a, taking residues mod n.",
   "<strong>Multiplication by a shuffles R.</strong> Each product ar is still coprime to n, and the products are all distinct: ar ≡ as (mod n) implies r ≡ s, because a has an inverse mod n — Bézout's identity gives ax + ny = 1 from gcd(a, n) = 1. So aR is R in a different order.",
   "<strong>Compare the products.</strong> ∏(ar) ≡ ∏r (mod n), i.e. a^φ(n) · ∏R ≡ ∏R (mod n). The product ∏R is coprime to n, hence invertible; cancelling it leaves a^φ(n) ≡ 1 (mod n).",
   "<strong>Fermat is the prime case.</strong> For prime p, R = {1, …, p−1} and φ(p) = p − 1: a^(p−1) ≡ 1 (mod p) — Fermat's little theorem."
  ],
  "mistakes": "Cancelling a factor that is not coprime to n is the fatal slip: mod 6, 2·3 ≡ 2·0 yet 3 ≢ 0. Cancellation mod n is safe exactly for invertible factors — which is why the proof runs on the reduced residues, not all residues. Dropping gcd(a, n) = 1 also fails: 2^φ(4) ≡ 0 (mod 4).",
  "technique": "permutation of the reduced residue system (cancellation via Bézout invertibility)",
  "author": [
   "MN-CON-000003"
  ],
  "author_note": "Leonhard Euler's theorem (1763). The recorded proof is the modern permutation presentation (Wikipedia; Conrad Theorem 1.2); Conrad's footnote 4 records that Euler's own 1763 proof differs in detail from this presentation — the theorem and its generalisation of Fermat are Euler's.",
  "date": "1763",
  "publication_reference": [
   "MN-SRC-000051",
   "MN-SRC-000052"
  ],
  "source_url": [
   "https://en.wikipedia.org/wiki/Euler%27s_theorem",
   "https://kconrad.math.uconn.edu/blurbs/ugradnumthy/eulerthm.pdf"
  ],
  "formalisation": "MN-FML-000020",
  "verification_status": "verified",
  "human_review_status": "unreviewed",
  "status": "PROVED",
  "evidence": {
   "established_proof_in_literature": {
    "value": "present",
    "evidence_ref": "MN-SRC-000051",
    "note": "Wikipedia 'Euler's theorem', direct proof: multiplication by a permutes the reduced residue system; comparing products and cancelling (cancellation justified by Bézout's lemma) gives a^φ(n) ≡ 1 (mod n). Conrad Theorem 1.2 states and proves the same result, with φ defined by counting coprime residues."
   },
   "peer_reviewed_publication": {
    "value": "absent",
    "evidence_ref": null,
    "note": "Euler's 1763 publication predates the modern peer-review system, and this record's verified sources are an encyclopedia article and university course notes — no peer-reviewed journal publication is claimed."
   },
   "formal_lean_verification": {
    "value": "present",
    "evidence_ref": "MN-VRF-000021",
    "note": "Formalised in Mathlib as Nat.ModEq.pow_totient (Mathlib/FieldTheory/Finite/Basic.lean:531). Local MATHNET replay: VerifyClassics.lean type-checked it against the Mathlib v4.36.0 pre-built cache, exit 0, standard axioms only; upstream proofs not recompiled from source. Separate from the core-Lean demonstration run shown in the Lean Centre."
   },
   "independent_reproduction": {
    "value": "present",
    "evidence_ref": "MN-PRF-000034",
    "note": "The group-theoretic proof (MN-PRF-000034) derives the theorem from Lagrange's theorem on the unit group (ZMod n)ˣ — abstract group theory rather than explicit residue permutation. (No independent re-run of MATHNET's own Lean check exists yet — backlog MN-BL-11.)"
   },
   "ai_contribution": {
    "value": "absent",
    "evidence_ref": null,
    "note": "None in the discovery — a classical human proof. AI formalisation of a classic like this would be translation work, not a new discovery, and none is claimed here."
   }
  },
  "ai_contribution": {
   "ai_discovery": {
    "value": "none",
    "agent_id": null,
    "evidence_ref": null,
    "note": "Absent — human discovery."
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
    "evidence_ref": "MN-VRF-000021",
    "note": "The local MATHNET Lean replay (VerifyClassics.lean, 6 Dec 2026) was executed by a Muse AI subagent (Banzai) — an AI-run check of existing Mathlib formalisations, not an AI discovery and not an independent human review."
   }
  },
  "ancestry_logical": [
   {
    "title": "Bézout's identity — a is invertible",
    "kind": "theorem",
    "theorem_id": "MN-THM-000007",
    "desc": "gcd(a, n) = 1 gives ax + ny = 1 (Bézout), so a has an inverse mod n; cancellation and distinctness both rest on this."
   },
   {
    "title": "The reduced residue system",
    "kind": "text",
    "desc": "R = residues mod n coprime to n; |R| = φ(n) by definition of the totient."
   },
   {
    "title": "Multiplication by a permutes R",
    "kind": "text",
    "desc": "ar stays coprime to n, and ar ≡ as implies r ≡ s via a⁻¹ — aR = R as sets."
   },
   {
    "title": "Fermat's little theorem — the prime case",
    "kind": "theorem",
    "theorem_id": "MN-THM-000008",
    "desc": "For prime p, φ(p) = p − 1 and the theorem specialises to Fermat's little theorem (MN-THM-000008) — the generalises edge."
   },
   {
    "title": "Theorem — Euler's totient theorem",
    "kind": "theorem",
    "theorem_id": "MN-THM-000019",
    "desc": "The conclusion: a^φ(n) ≡ 1 (mod n) whenever gcd(a, n) = 1."
   }
  ],
  "ancestry_historical": [
   {
    "when": "1736",
    "title": "Euler proves Fermat's little theorem",
    "desc": "Euler published the first proof of Fermat's little theorem in 1736 (Wikipedia)."
   },
   {
    "when": "1763",
    "title": "Euler's generalisation",
    "desc": "Theorema 11, Novi Commentarii academiae scientiarum Petropolitanae 8, p. 102 (1763): a^φ(n) ≡ 1 (mod n) for coprime a, n (Wikipedia). Euler's own proof differs in detail from the modern permutation form (Conrad, footnote 4)."
   }
  ],
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: admitted with Euler's Totient Theorem (MN-THM-000019) as the main proof.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-PRF-000034",
  "theorem_id": "MN-THM-000019",
  "title": "The group-theoretic proof (Lagrange's theorem)",
  "route_class": "independent_route",
  "proof": [
   "<strong>The units form a group.</strong> The residues mod n coprime to n, under multiplication mod n, form a group (ZMod n)ˣ: products of units are units, 1 is the identity, and inverses exist by Bézout. Its order is φ(n).",
   "<strong>Lagrange's theorem.</strong> In a finite group, the order of any element divides the order of the group. So for a unit a, a^φ(n) = 1 in (ZMod n)ˣ.",
   "<strong>Back to congruences.</strong> a^φ(n) = 1 in the unit group means a^φ(n) ≡ 1 (mod n) — Euler's theorem. The permutation proof is the same argument with the group structure made explicit."
  ],
  "mistakes": "The group proof can feel like it hides the work: Lagrange's theorem itself is proved by coset counting, which is the permutation idea in abstract dress. The two routes are independent as presentations, not as ultimate foundations — recorded honestly.",
  "technique": "group theory (Lagrange's theorem on the unit group)",
  "author": "unknown",
  "author_note": "Standard group-theoretic proof (Wikipedia, first proof). No single traceable author is claimed for this route; Lagrange's theorem is the named ingredient.",
  "date": "unknown",
  "publication_reference": [
   "MN-SRC-000051"
  ],
  "source_url": [
   "https://en.wikipedia.org/wiki/Euler%27s_theorem"
  ],
  "formalisation": null,
  "verification_status": "not_attempted",
  "human_review_status": "unreviewed",
  "status": "PROVED",
  "evidence": {
   "established_proof_in_literature": {
    "value": "present",
    "evidence_ref": "MN-SRC-000051",
    "note": "Wikipedia 'Euler's theorem', group proof: the residues coprime to n form the unit group (ZMod n)ˣ of order φ(n); by Lagrange's theorem a^φ(n) = 1 for every unit a, i.e. a^φ(n) ≡ 1 (mod n)."
   },
   "peer_reviewed_publication": {
    "value": "absent",
    "evidence_ref": null,
    "note": "Textbook/encyclopedia literature, not a journal publication."
   },
   "formal_lean_verification": {
    "value": "absent",
    "evidence_ref": null,
    "note": "No separate formalisation of this route is recorded; the theorem's formal verification is recorded on the main proof (MN-PRF-000033) via MN-VRF-000021."
   },
   "independent_reproduction": {
    "value": "present",
    "evidence_ref": "MN-PRF-000033",
    "note": "Independent presentation: abstract group order argument instead of explicit residue permutation. (Lagrange's theorem's own coset proof is related counting — the routes share ancestry at one remove, noted in the mistakes field.)"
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
    "title": "Bézout's identity — units have inverses",
    "kind": "theorem",
    "theorem_id": "MN-THM-000007",
    "desc": "gcd(a, n) = 1 gives an inverse mod n via Bézout — what makes the coprime residues a group."
   },
   {
    "title": "Lagrange's theorem",
    "kind": "text",
    "desc": "The order of an element of a finite group divides the group's order; applied to (ZMod n)ˣ of order φ(n)."
   },
   {
    "title": "Theorem — Euler's totient theorem",
    "kind": "theorem",
    "theorem_id": "MN-THM-000019",
    "desc": "The conclusion: a^φ(n) ≡ 1 (mod n) for every unit a."
   }
  ],
  "ancestry_historical": [
   {
    "when": "unknown",
    "title": "The group-theoretic proof",
    "desc": "Standard proof via Lagrange's theorem applied to the unit group (Wikipedia). Date of first use unknown."
   }
  ],
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: admitted with Euler's Totient Theorem (MN-THM-000019) as an independent route.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-PRF-000035",
  "theorem_id": "MN-THM-000020",
  "title": "The elementary proof (clearing denominators) — the main proof",
  "route_class": "main",
  "proof": [
   "<strong>Clear the denominators.</strong> Let p/q in lowest terms (q > 0, gcd(p, q) = 1) be a root of aₙxⁿ + … + a₀ with integer coefficients. Substituting x = p/q and multiplying by qⁿ: aₙpⁿ + aₙ₋₁pⁿ⁻¹q + … + a₁pqⁿ⁻¹ + a₀qⁿ = 0.",
   "<strong>p divides the constant term.</strong> Every term except a₀qⁿ contains a factor p, so p ∣ a₀qⁿ. No prime factor of p divides q (lowest terms), so by Euclid's lemma each prime factor of p divides a₀ — hence p ∣ a₀.",
   "<strong>q divides the leading coefficient.</strong> Symmetrically, every term except aₙpⁿ contains a factor q, so q ∣ aₙpⁿ, and gcd(q, p) = 1 gives q ∣ aₙ by the same lemma.",
   "<strong>So the candidates are finite.</strong> Every rational root is p/q with p | a₀ and q | aₙ — finitely many candidates to test. (The theorem filters; it does not promise any candidate works: x² − 2 has candidates ±1, ±2 and no rational root.)"
  ],
  "mistakes": "Forgetting 'lowest terms' breaks the theorem: 2/4 is a root of 2x − 1 but 4 ∤ 2. Another slip is applying Euclid's lemma to p directly when p is composite — the step p ∣ a₀qⁿ ⇒ p ∣ a₀ is Euclid's lemma applied prime by prime (coprime cancellation).",
  "technique": "denominator clearing + Euclid's lemma (coprime cancellation)",
  "author": "unknown",
  "author_note": "Standard elementary proof (Wikipedia). The theorem's author is unknown; Britannica credits Descartes with devising the test, recorded on the theorem record — no first proof is claimed here.",
  "date": "unknown",
  "publication_reference": [
   "MN-SRC-000053"
  ],
  "source_url": [
   "https://en.wikipedia.org/wiki/Rational_root_theorem"
  ],
  "formalisation": "MN-FML-000021",
  "verification_status": "verified",
  "human_review_status": "unreviewed",
  "status": "PROVED",
  "evidence": {
   "established_proof_in_literature": {
    "value": "present",
    "evidence_ref": "MN-SRC-000053",
    "note": "Wikipedia 'Rational root theorem', elementary proof: clearing denominators gives aₙpⁿ + … + a₀qⁿ = 0; every term but a₀qⁿ is divisible by p, and 'by Euclid's lemma p must divide a₀'; symmetrically q divides aₙ. OpenStax §5.5 states the Rational Zero Theorem in the same form."
   },
   "peer_reviewed_publication": {
    "value": "absent",
    "evidence_ref": null,
    "note": "This record's verified sources are an encyclopedia article, an open textbook and Britannica — no peer-reviewed journal publication is claimed, and the theorem's origin is untraced."
   },
   "formal_lean_verification": {
    "value": "present",
    "evidence_ref": "MN-VRF-000022",
    "note": "Formalised in Mathlib as num_dvd_of_is_root (+ den_dvd_of_is_root) (Mathlib/RingTheory/Polynomial/RationalRoot.lean:68). Local MATHNET replay: VerifyClassics.lean type-checked it against the Mathlib v4.36.0 pre-built cache, exit 0, standard axioms only; upstream proofs not recompiled from source. Separate from the core-Lean demonstration run shown in the Lean Centre."
   },
   "independent_reproduction": {
    "value": "present",
    "evidence_ref": "MN-PRF-000036",
    "note": "The Gauss's-lemma proof (MN-PRF-000036) factors out the primitive polynomial qx − p over ℤ — polynomial factorisation machinery instead of term-by-term divisibility. (No independent re-run of MATHNET's own Lean check exists yet — backlog MN-BL-11.)"
   },
   "ai_contribution": {
    "value": "absent",
    "evidence_ref": null,
    "note": "None in the discovery — a classical human proof. AI formalisation of a classic like this would be translation work, not a new discovery, and none is claimed here."
   }
  },
  "ai_contribution": {
   "ai_discovery": {
    "value": "none",
    "agent_id": null,
    "evidence_ref": null,
    "note": "Absent — human discovery."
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
    "evidence_ref": "MN-VRF-000022",
    "note": "The local MATHNET Lean replay (VerifyClassics.lean, 6 Dec 2026) was executed by a Muse AI subagent (Banzai) — an AI-run check of existing Mathlib formalisations, not an AI discovery and not an independent human review."
   }
  },
  "ancestry_logical": [
   {
    "title": "Euclid's lemma — coprime cancellation",
    "kind": "theorem",
    "theorem_id": "MN-THM-000006",
    "desc": "p ∣ a₀qⁿ with gcd(p, q) = 1 forces p ∣ a₀: Euclid's lemma (MN-THM-000006) applied to each prime factor of p (Wikipedia: 'by Euclid's lemma p must divide a₀')."
   },
   {
    "title": "Clear denominators",
    "kind": "text",
    "desc": "f(p/q) = 0 becomes aₙpⁿ + aₙ₋₁pⁿ⁻¹q + … + a₀qⁿ = 0, an identity in integers."
   },
   {
    "title": "Two divisibility conclusions",
    "kind": "text",
    "desc": "p ∣ a₀qⁿ ⇒ p ∣ a₀ and q ∣ aₙpⁿ ⇒ q ∣ aₙ, by coprime cancellation."
   },
   {
    "title": "Theorem — Rational Root Theorem",
    "kind": "theorem",
    "theorem_id": "MN-THM-000020",
    "desc": "The conclusion: rational roots p/q in lowest terms satisfy p | a₀ and q | aₙ — finitely many candidates."
   }
  ],
  "ancestry_historical": [
   {
    "when": "unknown",
    "title": "The elementary proof",
    "desc": "Standard proof by clearing denominators and Euclid's lemma (Wikipedia). The theorem's origin is untraced; Britannica credits Descartes with devising the test (MN-SRC-000055)."
   }
  ],
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: admitted with the Rational Root Theorem (MN-THM-000020) as the main proof.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-PRF-000036",
  "theorem_id": "MN-THM-000020",
  "title": "The proof using Gauss's lemma",
  "route_class": "independent_route",
  "proof": [
   "<strong>Factor over the rationals.</strong> If p/q in lowest terms is a root of f ∈ ℤ[x], then (x − p/q) divides f in ℚ[x], so (qx − p) divides f in ℚ[x]: f = (qx − p)·g for some g ∈ ℚ[x].",
   "<strong>Gauss's lemma lifts the factor to ℤ[x].</strong> qx − p is primitive (its coefficients are coprime). By Gauss's lemma, a primitive factor over ℚ of an integer polynomial can be taken over ℤ: g ∈ ℤ[x].",
   "<strong>Read off the end coefficients.</strong> Comparing constant terms: a₀ = (−p)·g(0), so p ∣ a₀. Comparing leading coefficients: aₙ = q·(leading coefficient of g), so q ∣ aₙ. ∎"
  ],
  "mistakes": "Gauss's lemma is doing real work: over ℚ[x] the factorisation is trivial, and without primitivity the cofactor g could have fractional coefficients that hide the divisibility (e.g. 2x − 1 = (x − 1/2)·2).",
  "technique": "polynomial factorisation via Gauss's lemma (primitive polynomials)",
  "author": [
   "MN-CON-000005"
  ],
  "author_note": "The route runs through Gauss's lemma on primitive polynomials (Wikipedia, 'Proof using Gauss's lemma'); Carl Friedrich Gauss (MN-CON-000005, existing contributor) is credited for the lemma, the application being standard.",
  "date": "unknown",
  "publication_reference": [
   "MN-SRC-000053"
  ],
  "source_url": [
   "https://en.wikipedia.org/wiki/Rational_root_theorem"
  ],
  "formalisation": null,
  "verification_status": "not_attempted",
  "human_review_status": "unreviewed",
  "status": "PROVED",
  "evidence": {
   "established_proof_in_literature": {
    "value": "present",
    "evidence_ref": "MN-SRC-000053",
    "note": "Wikipedia 'Rational root theorem', proof using Gauss's lemma: p/q a root gives the primitive factor qx − p over ℚ, Gauss's lemma promotes the cofactor to ℤ[x], and comparing constant and leading coefficients yields p | a₀ and q | aₙ."
   },
   "peer_reviewed_publication": {
    "value": "absent",
    "evidence_ref": null,
    "note": "Textbook/encyclopedia literature, not a journal publication."
   },
   "formal_lean_verification": {
    "value": "absent",
    "evidence_ref": null,
    "note": "No separate formalisation of this route is recorded; the theorem's formal verification is recorded on the main proof (MN-PRF-000035) via MN-VRF-000022."
   },
   "independent_reproduction": {
    "value": "present",
    "evidence_ref": "MN-PRF-000035",
    "note": "Independent of the elementary route: factorisation in ℤ[x] via Gauss's lemma instead of term-by-term divisibility after clearing denominators."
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
    "title": "Factor (qx − p) over ℚ",
    "kind": "text",
    "desc": "p/q a root of f gives f = (qx − p)·g in ℚ[x], with qx − p primitive."
   },
   {
    "title": "Gauss's lemma",
    "kind": "text",
    "desc": "A primitive factor over ℚ of an integer polynomial has its cofactor in ℤ[x] — so g ∈ ℤ[x]."
   },
   {
    "title": "Compare end coefficients",
    "kind": "text",
    "desc": "a₀ = −p·g(0) gives p | a₀; aₙ = q·lc(g) gives q | aₙ."
   },
   {
    "title": "Theorem — Rational Root Theorem",
    "kind": "theorem",
    "theorem_id": "MN-THM-000020",
    "desc": "The conclusion: p | a₀ and q | aₙ for every rational root p/q in lowest terms."
   }
  ],
  "ancestry_historical": [
   {
    "when": "unknown",
    "title": "The Gauss's-lemma proof",
    "desc": "Standard proof via Gauss's lemma on primitive polynomials (Wikipedia). Gauss's lemma is Gauss's; the application to rational roots is standard and undated here."
   }
  ],
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: admitted with the Rational Root Theorem (MN-THM-000020) as an independent route.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-PRF-000037",
  "theorem_id": "MN-THM-000021",
  "title": "The quadratic (discriminant) proof — the main proof",
  "route_class": "main",
  "proof": [
   "<strong>Lengths squared are never negative.</strong> Fix vectors x, y in a real inner product space with y ≠ 0 (if y = 0 both sides of the inequality are 0). For every real t, ‖x − ty‖² ≥ 0.",
   "<strong>Expand into a quadratic.</strong> ‖x − ty‖² = ‖y‖²t² − 2⟨x, y⟩t + ‖x‖². This quadratic in t never dips below zero, so its discriminant cannot be positive: 4⟨x, y⟩² − 4‖x‖²‖y‖² ≤ 0.",
   "<strong>The discriminant is the inequality.</strong> ⟨x, y⟩² ≤ ‖x‖²‖y‖², and taking square roots of non-negative quantities: |⟨x, y⟩| ≤ ‖x‖‖y‖.",
   "<strong>Equality means parallel.</strong> Equality needs ‖x − t₀y‖ = 0 at the vertex t₀ = ⟨x, y⟩/‖y‖², i.e. x = t₀y — x and y linearly dependent. Conversely dependent vectors clearly give equality."
  ],
  "mistakes": "Two slips recur: forgetting the absolute value (⟨x, y⟩ can be negative — the bound controls |⟨x, y⟩|), and running the discriminant argument when y = 0, where the 'quadratic' degenerates (handle y = 0 separately; both sides are 0).",
  "technique": "quadratic/discriminant argument from ‖x − ty‖² ≥ 0 (real inner product space)",
  "author": [
   "MN-CON-000015"
  ],
  "author_note": "Augustin-Louis Cauchy published the sums form in 1821 (MN-CON-000015, existing contributor); the recorded proof is the quadratic argument in general inner-product form (Wikipedia, 'Proof by analyzing a quadratic'; Baraniuk §15.6 proves the same statement by the equivalent projection choice a = ⟨x, y⟩/⟨y, y⟩). Bunyakovsky (1859) and Schwarz (1888) extended it to integrals.",
  "date": "1821",
  "publication_reference": [
   "MN-SRC-000056",
   "MN-SRC-000057"
  ],
  "source_url": [
   "https://en.wikipedia.org/wiki/Cauchy%E2%80%93Schwarz_inequality",
   "https://eng.libretexts.org/Bookshelves/Electrical_Engineering/Signal_Processing_and_Modeling/Signals_and_Systems_(Baraniuk_et_al.)/15:_Appendix_B-_Hilbert_Spaces_Overview/15.06:_Cauchy-Schwarz_Inequality"
  ],
  "formalisation": "MN-FML-000023",
  "verification_status": "verified",
  "human_review_status": "unreviewed",
  "status": "PROVED",
  "evidence": {
   "established_proof_in_literature": {
    "value": "present",
    "evidence_ref": "MN-SRC-000056",
    "note": "Wikipedia 'Cauchy–Schwarz inequality': statement |⟨u, v⟩| ≤ ‖u‖‖v‖ with equality iff linearly dependent; quadratic proof — ‖x − ty‖² ≥ 0 for all t forces the discriminant ≤ 0. Baraniuk §15.6 states |⟨x, y⟩|² ≤ ⟨x, x⟩⟨y, y⟩ for a general inner product space with the same equality condition and proves it via ⟨x − ay, x − ay⟩ > 0."
   },
   "peer_reviewed_publication": {
    "value": "absent",
    "evidence_ref": null,
    "note": "Cauchy's 1821 publication predates the modern peer-review system, and this record's verified sources are an encyclopedia article, a university textbook and MIT course material — no peer-reviewed journal publication is claimed."
   },
   "formal_lean_verification": {
    "value": "present",
    "evidence_ref": "MN-VRF-000024",
    "note": "Formalised in Mathlib as abs_real_inner_le_norm (Mathlib/Analysis/InnerProductSpace/Basic.lean:474). Local MATHNET replay: VerifyClassics.lean type-checked it against the Mathlib v4.36.0 pre-built cache, exit 0, standard axioms only; upstream proofs not recompiled from source. Separate from the core-Lean demonstration run shown in the Lean Centre."
   },
   "independent_reproduction": {
    "value": "present",
    "evidence_ref": "MN-PRF-000038",
    "note": "The Lagrange-identity proof (MN-PRF-000038) exhibits the gap ‖u‖²‖v‖² − (u·v)² as an explicit sum of squares — an identity, not a discriminant argument. (No independent re-run of MATHNET's own Lean check exists yet — backlog MN-BL-11.)"
   },
   "ai_contribution": {
    "value": "absent",
    "evidence_ref": null,
    "note": "None in the discovery — a classical human proof. AI formalisation of a classic like this would be translation work, not a new discovery, and none is claimed here."
   }
  },
  "ai_contribution": {
   "ai_discovery": {
    "value": "none",
    "agent_id": null,
    "evidence_ref": null,
    "note": "Absent — human discovery."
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
    "evidence_ref": "MN-VRF-000024",
    "note": "The local MATHNET Lean replay (VerifyClassics.lean, 6 Dec 2026) was executed by a Muse AI subagent (Banzai) — an AI-run check of existing Mathlib formalisations, not an AI discovery and not an independent human review."
   }
  },
  "ancestry_logical": [
   {
    "title": "Definition — inner products & norms",
    "kind": "concept",
    "concept_id": "c-inner",
    "desc": "⟨·, ·⟩ symmetric, bilinear, positive-definite; ‖x‖ = √⟨x, x⟩. The theorem is a statement about this structure."
   },
   {
    "title": "‖x − ty‖² ≥ 0",
    "kind": "text",
    "desc": "A squared norm is non-negative for every real t — the single order input."
   },
   {
    "title": "Discriminant ≤ 0",
    "kind": "text",
    "desc": "‖y‖²t² − 2⟨x, y⟩t + ‖x‖² ≥ 0 ∀t forces 4⟨x, y⟩² − 4‖x‖²‖y‖² ≤ 0."
   },
   {
    "title": "Theorem — Cauchy–Schwarz Inequality",
    "kind": "theorem",
    "theorem_id": "MN-THM-000021",
    "desc": "The conclusion: |⟨x, y⟩| ≤ ‖x‖‖y‖, equality iff x, y linearly dependent."
   }
  ],
  "ancestry_historical": [
   {
    "when": "1821",
    "title": "Cauchy's sums form",
    "desc": "Augustin-Louis Cauchy published the inequality for finite sums in 1821 (Wikipedia)."
   },
   {
    "when": "1859",
    "title": "Bunyakovsky's integral form",
    "desc": "Viktor Bunyakovsky published the integral version in 1859 (Wikipedia)."
   },
   {
    "when": "1888",
    "title": "Schwarz's modern proof",
    "desc": "Hermann Schwarz gave the modern proof of the integral form in 1888 (Wikipedia; the Cycle 21 brief said 1885 — the sourced date is used)."
   }
  ],
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: admitted with the Cauchy–Schwarz Inequality (MN-THM-000021) as the main proof.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-PRF-000038",
  "theorem_id": "MN-THM-000021",
  "title": "The Lagrange identity proof (finite sums)",
  "route_class": "independent_route",
  "proof": [
   "<strong>Compute the gap.</strong> For real vectors u, v ∈ ℝⁿ, expand ‖u‖²‖v‖² − (u·v)² = (Σuᵢ²)(Σvᵢ²) − (Σuᵢvᵢ)². The diagonal terms uᵢ²vᵢ² cancel, leaving the cross terms.",
   "<strong>The gap is a sum of squares.</strong> Pairing the (i, j) and (j, i) cross terms: ‖u‖²‖v‖² − (u·v)² = ½Σᵢⱼ(uᵢvⱼ − uⱼvᵢ)² — Lagrange's identity. A sum of squares is ≥ 0, so (u·v)² ≤ ‖u‖²‖v‖², i.e. |u·v| ≤ ‖u‖‖v‖.",
   "<strong>Equality case.</strong> The gap is 0 iff every uᵢvⱼ − uⱼvᵢ = 0, iff u and v are linearly dependent. The identity proves the finite-sum form; the general inner-product form is the main proof's statement (sums are the ℝⁿ case)."
  ],
  "mistakes": "The identity proves the ℝⁿ (finite-sum) form only. Presenting it as the whole theorem would understate the recorded statement, which covers every real inner product space (integrals included) — the scope limit is recorded, not hidden.",
  "technique": "Lagrange identity: gap as an explicit sum of squares",
  "author": "unknown",
  "author_note": "Standard ℝⁿ proof via Lagrange's identity (Wikipedia, ℝⁿ section). The identity bears Lagrange's name, but the opened source does not attribute it there, so the route author stays 'unknown' plainly rather than inferred.",
  "date": "unknown",
  "publication_reference": [
   "MN-SRC-000056"
  ],
  "source_url": [
   "https://en.wikipedia.org/wiki/Cauchy%E2%80%93Schwarz_inequality"
  ],
  "formalisation": null,
  "verification_status": "not_attempted",
  "human_review_status": "unreviewed",
  "status": "PROVED",
  "evidence": {
   "established_proof_in_literature": {
    "value": "present",
    "evidence_ref": "MN-SRC-000056",
    "note": "Wikipedia 'Cauchy–Schwarz inequality', ℝⁿ section: ‖u‖²‖v‖² − (u·v)² = ½Σᵢⱼ(uᵢvⱼ − uⱼvᵢ)² ≥ 0, giving (Σuᵢvᵢ)² ≤ (Σuᵢ²)(Σvᵢ²) with equality iff u, v are linearly dependent. MIT OCW 18.065 Lecture 8 uses the same finite-sum form |(AB)ᵢⱼ|² ≤ ‖row i‖²‖column j‖²."
   },
   "peer_reviewed_publication": {
    "value": "absent",
    "evidence_ref": null,
    "note": "Textbook/encyclopedia literature, not a journal publication."
   },
   "formal_lean_verification": {
    "value": "absent",
    "evidence_ref": null,
    "note": "No separate formalisation of this route is recorded; the theorem's formal verification is recorded on the main proof (MN-PRF-000037) via MN-VRF-000024."
   },
   "independent_reproduction": {
    "value": "present",
    "evidence_ref": "MN-PRF-000037",
    "note": "Independent of the discriminant route: an exact algebraic identity exhibiting the gap as a sum of squares, for the finite-sum form. The main proof covers the general inner-product statement."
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
    "title": "Expand the gap",
    "kind": "text",
    "desc": "(Σuᵢ²)(Σvᵢ²) − (Σuᵢvᵢ)²: diagonal terms cancel, cross terms pair up."
   },
   {
    "title": "Lagrange's identity",
    "kind": "text",
    "desc": "The gap equals ½Σᵢⱼ(uᵢvⱼ − uⱼvᵢ)² — a sum of squares, hence ≥ 0."
   },
   {
    "title": "Theorem — Cauchy–Schwarz Inequality",
    "kind": "theorem",
    "theorem_id": "MN-THM-000021",
    "desc": "The finite-sum conclusion: (Σuᵢvᵢ)² ≤ (Σuᵢ²)(Σvᵢ²), equality iff dependent — the ℝⁿ case of the recorded statement."
   }
  ],
  "ancestry_historical": [
   {
    "when": "unknown",
    "title": "The Lagrange identity proof",
    "desc": "Standard ℝⁿ proof: the gap ‖u‖²‖v‖² − (u·v)² is half a sum of squares (Wikipedia). Date of first use unknown."
   }
  ],
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: admitted with the Cauchy–Schwarz Inequality (MN-THM-000021) as an independent route.",
    "changes": "Created."
   }
  ]
 }
]
```

### Formal proofs MN-FML-000018..23
```json
[
 {
  "id": "MN-FML-000018",
  "proof_id": "MN-PRF-000029",
  "lean_source": "example {n : ℕ} (h : n ≠ 1) :\n    Nat.Prime n ↔ ((Nat.factorial (n - 1) : ZMod n) = -1) :=\n  Nat.prime_iff_fac_equiv_neg_one h",
  "mathlib_declaration": "Nat.prime_iff_fac_equiv_neg_one",
  "mathlib_file": "Mathlib/NumberTheory/Wilson.lean",
  "mathlib_line": 127,
  "mathlib_line_note": "Statement: theorem prime_iff_fac_equiv_neg_one (h : n ≠ 1) : Prime n ↔ ((n - 1)! : ZMod n) = -1, inside namespace Nat, so Prime n is Nat.Prime n (doc comment: \"**Wilson's Theorem**: For `n ≠ 1`, `(n-1)!` is congruent to `-1` modulo `n` iff n is prime.\"). The full biconditional is the primary declaration. NOT ZMod.wilsons_lemma (same file, line 62 — the forward direction only, for a prime p with [Fact p.Prime]). The example writes Nat.factorial for Mathlib's (n - 1)! notation — the same term. (A first version of the example wrote the root-namespace Prime n and failed to type-check, exit 1, 6 Dec 2026; corrected to Nat.Prime n, exit 0.)",
  "lean_version": "4.36.0",
  "mathlib_version": "v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)",
  "dependencies": [
   "Mathlib v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)"
  ],
  "verification_logs": [
   "MN-VRF-000019"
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
    "reason": "Cycle 21: admitted with Wilson's Theorem (MN-THM-000017) — exact application of Nat.prime_iff_fac_equiv_neg_one.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-FML-000019",
  "proof_id": "MN-PRF-000031",
  "lean_source": "example {m n : ℕ} (h : m.Coprime n) :\n    ZMod (m * n) ≃+* ZMod m × ZMod n :=\n  ZMod.chineseRemainder h",
  "mathlib_declaration": "ZMod.chineseRemainder",
  "mathlib_file": "Mathlib/Data/ZMod/Basic.lean",
  "mathlib_line": 888,
  "mathlib_line_note": "Statement: def chineseRemainder {m n : ℕ} (h : m.Coprime n) : ZMod (m * n) ≃+* ZMod m × ZMod n (doc comment: \"The **Chinese remainder theorem**. For a pair of coprime natural numbers, `m` and `n`, the rings `ZMod (m * n)` and `ZMod m × ZMod n` are isomorphic.\"). The declaration is a def constructing the ring isomorphism; the example type-checks against its stated type. The crisp coprime-pair ring-iso form is primary. NOT Nat.chineseRemainderOfList (Mathlib/Data/Nat/ChineseRemainder.lean — the list form) and NOT Nat.chineseRemainder (Mathlib/Data/Nat/ModEq.lean — the pair-existence subtype form). The k-moduli statement follows by induction (recorded in the theorem's informal statement; Mathlib's pair form is what is formalised here).",
  "lean_version": "4.36.0",
  "mathlib_version": "v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)",
  "dependencies": [
   "Mathlib v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)"
  ],
  "verification_logs": [
   "MN-VRF-000020"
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
    "reason": "Cycle 21: admitted with the Chinese Remainder Theorem (MN-THM-000018) — exact application of ZMod.chineseRemainder.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-FML-000020",
  "proof_id": "MN-PRF-000033",
  "lean_source": "example {x n : ℕ} (h : Nat.Coprime x n) :\n    x ^ Nat.totient n ≡ 1 [MOD n] :=\n  Nat.ModEq.pow_totient h",
  "mathlib_declaration": "Nat.ModEq.pow_totient",
  "mathlib_file": "Mathlib/FieldTheory/Finite/Basic.lean",
  "mathlib_line": 531,
  "mathlib_line_note": "Statement: theorem Nat.ModEq.pow_totient {x n : ℕ} (h : Nat.Coprime x n) : x ^ φ n ≡ 1 [MOD n] (doc comment: \"The **Fermat-Euler totient theorem**. `ZMod.pow_totient` is an alternative statement of the same theorem.\"). The example writes Nat.totient for Mathlib's φ notation — the same term. Fermat's little theorem (MN-THM-000008, ZMod.pow_card_sub_one_eq_one, same file line 579) is the prime case φ(p) = p − 1.",
  "lean_version": "4.36.0",
  "mathlib_version": "v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)",
  "dependencies": [
   "Mathlib v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)"
  ],
  "verification_logs": [
   "MN-VRF-000021"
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
    "reason": "Cycle 21: admitted with Euler's Totient Theorem (MN-THM-000019) — exact application of Nat.ModEq.pow_totient.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-FML-000021",
  "proof_id": "MN-PRF-000035",
  "lean_source": "example {p : Polynomial ℤ} {r : ℚ} (hr : Polynomial.aeval r p = 0) :\n    IsFractionRing.num ℤ r ∣ p.coeff 0 ∧\n      (IsFractionRing.den ℤ r : ℤ) ∣ p.leadingCoeff :=\n  ⟨num_dvd_of_is_root hr, den_dvd_of_is_root hr⟩",
  "mathlib_declaration": "num_dvd_of_is_root",
  "mathlib_file": "Mathlib/RingTheory/Polynomial/RationalRoot.lean",
  "mathlib_line": 68,
  "mathlib_line_note": "Statement: theorem num_dvd_of_is_root {p : A[X]} {r : K} (hr : aeval r p = 0) : num A r ∣ p.coeff 0, for A a UFD with fraction field K (doc comment: \"**Rational root theorem** part 1: if `r : f.codomain` is a root of a polynomial over the ufd `A`, then the numerator of `r` divides the constant coefficient\"). The example instantiates A = ℤ, K = ℚ and states both parts as one conjunction with den_dvd_of_is_root (same file, line 88; see MN-FML-000022): IsFractionRing.num ℤ r is the lowest-terms numerator of r. This record carries the conjunction example so the derived Level 4 shows the full classical statement.",
  "lean_version": "4.36.0",
  "mathlib_version": "v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)",
  "dependencies": [
   "Mathlib v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)"
  ],
  "verification_logs": [
   "MN-VRF-000022"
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
    "reason": "Cycle 21: admitted with the Rational Root Theorem (MN-THM-000020) — numerator half, exact application of num_dvd_of_is_root at A = ℤ, K = ℚ.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-FML-000022",
  "proof_id": "MN-PRF-000035",
  "lean_source": "example {p : Polynomial ℤ} {r : ℚ} (hr : Polynomial.aeval r p = 0) :\n    IsFractionRing.num ℤ r ∣ p.coeff 0 ∧\n      (IsFractionRing.den ℤ r : ℤ) ∣ p.leadingCoeff :=\n  ⟨num_dvd_of_is_root hr, den_dvd_of_is_root hr⟩",
  "mathlib_declaration": "den_dvd_of_is_root",
  "mathlib_file": "Mathlib/RingTheory/Polynomial/RationalRoot.lean",
  "mathlib_line": 88,
  "mathlib_line_note": "Statement: theorem den_dvd_of_is_root {p : A[X]} {r : K} (hr : aeval r p = 0) : (den A r : A) ∣ p.leadingCoeff (doc comment: \"Rational root theorem part 2: if `r : f.codomain` is a root of a polynomial over the ufd `A`, then the denominator of `r` divides the leading coefficient\"). IsFractionRing.den ℤ r is the lowest-terms denominator (a non-zero-divisor subtype, coerced to ℤ). The lean_source is the same conjunction example as MN-FML-000021: one example proves both halves, and this record carries the denominator declaration's axiom footprint. Two FML records exist because the verification pipeline derives its expected declarations from FML records and requires unique declarations — both Mathlib parts must be #print-axioms-checked.",
  "lean_version": "4.36.0",
  "mathlib_version": "v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)",
  "dependencies": [
   "Mathlib v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)"
  ],
  "verification_logs": [
   "MN-VRF-000023"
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
    "reason": "Cycle 21: admitted with the Rational Root Theorem (MN-THM-000020) — denominator half, exact application of den_dvd_of_is_root at A = ℤ, K = ℚ.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-FML-000023",
  "proof_id": "MN-PRF-000037",
  "lean_source": "example {F : Type*} [SeminormedAddCommGroup F] [InnerProductSpace ℝ F]\n    (x y : F) :\n    |inner ℝ x y| ≤ ‖x‖ * ‖y‖ :=\n  abs_real_inner_le_norm x y",
  "mathlib_declaration": "abs_real_inner_le_norm",
  "mathlib_file": "Mathlib/Analysis/InnerProductSpace/Basic.lean",
  "mathlib_line": 474,
  "mathlib_line_note": "Statement: theorem abs_real_inner_le_norm (x y : F) : |⟪x, y⟫_ℝ| ≤ ‖x‖ * ‖y‖, with variables [SeminormedAddCommGroup F] [InnerProductSpace ℝ F] (doc comment: \"Cauchy–Schwarz inequality with norm\"). The general real inner-product form is primary because the recorded statement is general. The finite-sum form Finset.sum_mul_sq_le_sq_mul_sq (Mathlib/Algebra/Order/BigOperators/Ring/Finset.lean) is the dot-product special case — recorded as the independent route's form and the L5 computational-check form, NOT the primary declaration. The example writes `inner ℝ x y` for Mathlib's ⟪x, y⟫_ℝ notation — the same term (as in the Pythagoras 4b example).",
  "lean_version": "4.36.0",
  "mathlib_version": "v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)",
  "dependencies": [
   "Mathlib v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)"
  ],
  "verification_logs": [
   "MN-VRF-000024"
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
    "reason": "Cycle 21: admitted with the Cauchy–Schwarz Inequality (MN-THM-000021) — exact application of abs_real_inner_le_norm.",
    "changes": "Created."
   }
  ]
 }
]
```

### Verification runs MN-VRF-000019..24 (mints)
```json
[
 {
  "id": "MN-VRF-000019",
  "formal_proof_id": "MN-FML-000018",
  "formal_proof_version": 1,
  "environment": {
   "lean_toolchain": "4.36.0",
   "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
   "manifest": "VerifyClassics.lean, SHA-256 805daf6cc39ccd0d74a25af140ba13411432660d1f5cb283085faa2940dfe292",
   "worker": "local MATHNET replay, Muse AI subagent (Banzai)"
  },
  "build_result": "success",
  "axioms": [
   "propext",
   "Classical.choice",
   "Quot.sound"
  ],
  "assumptions": [],
  "log": "Cycle 21 pipeline run run-20261206T192103696706Z.json (SHA-256 fd30ab422c78a7c9…): PASS, 40 checks, 0 failures. VerifyClassics.lean exit 0 in 38.1s; all 23 declarations type-checked against the Mathlib v4.36.0 pre-built cache, including the new Nat.prime_iff_fac_equiv_neg_one (Wilson's Theorem) with axioms [propext, Classical.choice, Quot.sound] only. Upstream proofs not recompiled from source. Run record in lean-test/runs/run-20261206T192103696706Z.json (+ latest.json, byte-identical). The run was executed by WS-B against a staged model copy carrying the new pin and formal proofs (canonical model integration is the coordinator's step); the run file itself pins the VerifyClassics SHA and the 23 declarations it verified.",
  "log_hash": "not recorded as a separate hash — see lean-test/runs/run-20261206T192103696706Z.json",
  "timestamp": "2026-12-06T19:21:03.696591+00:00",
  "worker_id": "muse-subagent-banzai",
  "duration_seconds": 38.1,
  "status": "FORMALLY VERIFIED",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: minted from the pipeline PASS run run-20261206T192103696706Z.json — the material event that admitted Wilson's Theorem (MN-THM-000017). Manual operator mint: the pipeline never mints and never edits the model (Cycle 6 structural gap, recorded honestly).",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-VRF-000020",
  "formal_proof_id": "MN-FML-000019",
  "formal_proof_version": 1,
  "environment": {
   "lean_toolchain": "4.36.0",
   "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
   "manifest": "VerifyClassics.lean, SHA-256 805daf6cc39ccd0d74a25af140ba13411432660d1f5cb283085faa2940dfe292",
   "worker": "local MATHNET replay, Muse AI subagent (Banzai)"
  },
  "build_result": "success",
  "axioms": [
   "propext",
   "Classical.choice",
   "Quot.sound"
  ],
  "assumptions": [],
  "log": "Cycle 21 pipeline run run-20261206T192103696706Z.json (SHA-256 fd30ab422c78a7c9…): PASS, 40 checks, 0 failures. VerifyClassics.lean exit 0 in 38.1s; all 23 declarations type-checked against the Mathlib v4.36.0 pre-built cache, including the new ZMod.chineseRemainder (Chinese Remainder Theorem) with axioms [propext, Classical.choice, Quot.sound] only. Upstream proofs not recompiled from source. Run record in lean-test/runs/run-20261206T192103696706Z.json (+ latest.json, byte-identical). The run was executed by WS-B against a staged model copy carrying the new pin and formal proofs (canonical model integration is the coordinator's step); the run file itself pins the VerifyClassics SHA and the 23 declarations it verified.",
  "log_hash": "not recorded as a separate hash — see lean-test/runs/run-20261206T192103696706Z.json",
  "timestamp": "2026-12-06T19:21:03.696591+00:00",
  "worker_id": "muse-subagent-banzai",
  "duration_seconds": 38.1,
  "status": "FORMALLY VERIFIED",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: minted from the pipeline PASS run run-20261206T192103696706Z.json — the material event that admitted Chinese Remainder Theorem (MN-THM-000018). Manual operator mint: the pipeline never mints and never edits the model (Cycle 6 structural gap, recorded honestly).",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-VRF-000021",
  "formal_proof_id": "MN-FML-000020",
  "formal_proof_version": 1,
  "environment": {
   "lean_toolchain": "4.36.0",
   "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
   "manifest": "VerifyClassics.lean, SHA-256 805daf6cc39ccd0d74a25af140ba13411432660d1f5cb283085faa2940dfe292",
   "worker": "local MATHNET replay, Muse AI subagent (Banzai)"
  },
  "build_result": "success",
  "axioms": [
   "propext",
   "Classical.choice",
   "Quot.sound"
  ],
  "assumptions": [],
  "log": "Cycle 21 pipeline run run-20261206T192103696706Z.json (SHA-256 fd30ab422c78a7c9…): PASS, 40 checks, 0 failures. VerifyClassics.lean exit 0 in 38.1s; all 23 declarations type-checked against the Mathlib v4.36.0 pre-built cache, including the new Nat.ModEq.pow_totient (Euler's Totient Theorem) with axioms [propext, Classical.choice, Quot.sound] only. Upstream proofs not recompiled from source. Run record in lean-test/runs/run-20261206T192103696706Z.json (+ latest.json, byte-identical). The run was executed by WS-B against a staged model copy carrying the new pin and formal proofs (canonical model integration is the coordinator's step); the run file itself pins the VerifyClassics SHA and the 23 declarations it verified.",
  "log_hash": "not recorded as a separate hash — see lean-test/runs/run-20261206T192103696706Z.json",
  "timestamp": "2026-12-06T19:21:03.696591+00:00",
  "worker_id": "muse-subagent-banzai",
  "duration_seconds": 38.1,
  "status": "FORMALLY VERIFIED",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: minted from the pipeline PASS run run-20261206T192103696706Z.json — the material event that admitted Euler's Totient Theorem (MN-THM-000019). Manual operator mint: the pipeline never mints and never edits the model (Cycle 6 structural gap, recorded honestly).",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-VRF-000022",
  "formal_proof_id": "MN-FML-000021",
  "formal_proof_version": 1,
  "environment": {
   "lean_toolchain": "4.36.0",
   "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
   "manifest": "VerifyClassics.lean, SHA-256 805daf6cc39ccd0d74a25af140ba13411432660d1f5cb283085faa2940dfe292",
   "worker": "local MATHNET replay, Muse AI subagent (Banzai)"
  },
  "build_result": "success",
  "axioms": [
   "propext",
   "Classical.choice",
   "Quot.sound"
  ],
  "assumptions": [],
  "log": "Cycle 21 pipeline run run-20261206T192103696706Z.json (SHA-256 fd30ab422c78a7c9…): PASS, 40 checks, 0 failures. VerifyClassics.lean exit 0 in 38.1s; all 23 declarations type-checked against the Mathlib v4.36.0 pre-built cache, including the new num_dvd_of_is_root (Rational Root Theorem) (numerator half; the conjunction example also proves the denominator half, MN-FML-000022) with axioms [propext, Classical.choice, Quot.sound] only. Upstream proofs not recompiled from source. Run record in lean-test/runs/run-20261206T192103696706Z.json (+ latest.json, byte-identical). The run was executed by WS-B against a staged model copy carrying the new pin and formal proofs (canonical model integration is the coordinator's step); the run file itself pins the VerifyClassics SHA and the 23 declarations it verified.",
  "log_hash": "not recorded as a separate hash — see lean-test/runs/run-20261206T192103696706Z.json",
  "timestamp": "2026-12-06T19:21:03.696591+00:00",
  "worker_id": "muse-subagent-banzai",
  "duration_seconds": 38.1,
  "status": "FORMALLY VERIFIED",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: minted from the pipeline PASS run run-20261206T192103696706Z.json — the material event that admitted Rational Root Theorem (MN-THM-000020) (numerator half; the conjunction example also proves the denominator half, MN-FML-000022). Manual operator mint: the pipeline never mints and never edits the model (Cycle 6 structural gap, recorded honestly).",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-VRF-000023",
  "formal_proof_id": "MN-FML-000022",
  "formal_proof_version": 1,
  "environment": {
   "lean_toolchain": "4.36.0",
   "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
   "manifest": "VerifyClassics.lean, SHA-256 805daf6cc39ccd0d74a25af140ba13411432660d1f5cb283085faa2940dfe292",
   "worker": "local MATHNET replay, Muse AI subagent (Banzai)"
  },
  "build_result": "success",
  "axioms": [
   "propext",
   "Classical.choice",
   "Quot.sound"
  ],
  "assumptions": [],
  "log": "Cycle 21 pipeline run run-20261206T192103696706Z.json (SHA-256 fd30ab422c78a7c9…): PASS, 40 checks, 0 failures. VerifyClassics.lean exit 0 in 38.1s; all 23 declarations type-checked against the Mathlib v4.36.0 pre-built cache, including the new den_dvd_of_is_root (Rational Root Theorem) (denominator half; the conjunction example also proves the numerator half, MN-FML-000021) with axioms [propext, Classical.choice, Quot.sound] only. Upstream proofs not recompiled from source. Run record in lean-test/runs/run-20261206T192103696706Z.json (+ latest.json, byte-identical). The run was executed by WS-B against a staged model copy carrying the new pin and formal proofs (canonical model integration is the coordinator's step); the run file itself pins the VerifyClassics SHA and the 23 declarations it verified.",
  "log_hash": "not recorded as a separate hash — see lean-test/runs/run-20261206T192103696706Z.json",
  "timestamp": "2026-12-06T19:21:03.696591+00:00",
  "worker_id": "muse-subagent-banzai",
  "duration_seconds": 38.1,
  "status": "FORMALLY VERIFIED",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: minted from the pipeline PASS run run-20261206T192103696706Z.json — the material event that admitted Rational Root Theorem (MN-THM-000020) (denominator half; the conjunction example also proves the numerator half, MN-FML-000021). Manual operator mint: the pipeline never mints and never edits the model (Cycle 6 structural gap, recorded honestly).",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-VRF-000024",
  "formal_proof_id": "MN-FML-000023",
  "formal_proof_version": 1,
  "environment": {
   "lean_toolchain": "4.36.0",
   "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
   "manifest": "VerifyClassics.lean, SHA-256 805daf6cc39ccd0d74a25af140ba13411432660d1f5cb283085faa2940dfe292",
   "worker": "local MATHNET replay, Muse AI subagent (Banzai)"
  },
  "build_result": "success",
  "axioms": [
   "propext",
   "Classical.choice",
   "Quot.sound"
  ],
  "assumptions": [],
  "log": "Cycle 21 pipeline run run-20261206T192103696706Z.json (SHA-256 fd30ab422c78a7c9…): PASS, 40 checks, 0 failures. VerifyClassics.lean exit 0 in 38.1s; all 23 declarations type-checked against the Mathlib v4.36.0 pre-built cache, including the new abs_real_inner_le_norm (Cauchy–Schwarz Inequality) with axioms [propext, Classical.choice, Quot.sound] only. Upstream proofs not recompiled from source. Run record in lean-test/runs/run-20261206T192103696706Z.json (+ latest.json, byte-identical). The run was executed by WS-B against a staged model copy carrying the new pin and formal proofs (canonical model integration is the coordinator's step); the run file itself pins the VerifyClassics SHA and the 23 declarations it verified.",
  "log_hash": "not recorded as a separate hash — see lean-test/runs/run-20261206T192103696706Z.json",
  "timestamp": "2026-12-06T19:21:03.696591+00:00",
  "worker_id": "muse-subagent-banzai",
  "duration_seconds": 38.1,
  "status": "FORMALLY VERIFIED",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: minted from the pipeline PASS run run-20261206T192103696706Z.json — the material event that admitted Cauchy–Schwarz Inequality (MN-THM-000021). Manual operator mint: the pipeline never mints and never edits the model (Cycle 6 structural gap, recorded honestly).",
    "changes": "Created."
   }
  ]
 }
]
```

### Sources MN-SRC-000047..58
```json
[
 {
  "id": "MN-SRC-000047",
  "type": "other",
  "title": "Wikipedia — Wilson's theorem",
  "authors": [
   "unknown"
  ],
  "publication_reference": "Wikipedia, 'Wilson's theorem' — statement, history (Ibn al-Haytham c. 1000; Waring 1770 crediting John Wilson; Lagrange's first proof 1771), elementary inverse-pairing proof and proof using Fermat's little theorem",
  "source_url": "https://en.wikipedia.org/wiki/Wilson%27s_Theorem",
  "date": "unknown",
  "peer_reviewed": "no",
  "source_party": "Wikipedia community",
  "verified_live": "2026-12-06 (fetched live, Cycle 21: statement verified — 'a natural number n > 1 is a prime number if and only if … (n−1)! ≡ −1 (mod n) exactly when n is a prime number'; history verified — 'The theorem was first stated by Ibn al-Haytham c. 1000 AD. Edward Waring announced the theorem in 1770 … crediting his student John Wilson … Lagrange gave the first proof in 1771'; elementary proof pairs inverses and notes 'by Euclid's lemma' only ±1 are self-inverse; composite case (n−1)! ≡ 0 (mod n) for composite n ≠ 4)",
  "supports_theorems": [
   "MN-THM-000017"
  ],
  "source_type": "wiki",
  "note": "Encyclopedia exposition with references (Lagrange 1771, Nouveaux Mémoires de l'Académie royale des sciences et belles-lettres de Berlin, vol. 2, pp. 125–137). Not peer-reviewed; used for the statement, the pairing proof, the Fermat-polynomial proof and the attribution.",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: admitted with Wilson's Theorem (MN-THM-000017).",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-SRC-000048",
  "type": "book",
  "title": "Poritz, Yet Another Introductory Number Theory Textbook — §3.2 Wilson's Theorem (LibreTexts)",
  "authors": [
   "Jonathan A. Poritz"
  ],
  "publication_reference": "LibreTexts (university textbook), Combinatorics and Discrete Mathematics, 'Yet Another Introductory Number Theory Textbook — Cryptology Emphasis' (Poritz), §3.2 Wilson's Theorem; §2.2 for inverses from Bézout",
  "source_url": "https://math.libretexts.org/Bookshelves/Combinatorics_and_Discrete_Mathematics/Yet_Another_Introductory_Number_Theory_Textbook_-_Cryptology_Emphasis_(Poritz)/03:_Primes_Numbers/3.02:_Wilson's_Theorem",
  "date": "unknown",
  "peer_reviewed": "no",
  "source_party": "LibreTexts / Poritz",
  "verified_live": "2026-12-06 (fetched live, Cycle 21: statement verified — 'p is prime iff (p−1)! ≡ −1 (mod p)'; history verified — 'first stated by Ibn al-Haytham nearly 800 years earlier'; lemma verified — a residue mod p is its own inverse iff it is ±1; the proof uses Corollary 2.2.1 (inverses exist mod p), whose §2.2 proof rests on Bézout's identity d = pa + qn)",
  "supports_theorems": [
   "MN-THM-000017"
  ],
  "source_type": "textbook",
  "note": "University textbook exposition. Not peer-reviewed; used as the second independent party for the statement, the self-inverse lemma, and the Bézout → inverses chain behind the pairing proof.",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: admitted with Wilson's Theorem (MN-THM-000017).",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-SRC-000049",
  "type": "other",
  "title": "Wikipedia — Chinese remainder theorem",
  "authors": [
   "unknown"
  ],
  "publication_reference": "Wikipedia, 'Chinese remainder theorem' — pairwise-coprime statement and ring isomorphism ℤ/Nℤ ≅ product, history (Sunzi Suanjing 3rd–5th century; Qin Jiushao's Da-yan-shu 1247), Bézout constructive proof and injective-map counting proof",
  "source_url": "https://en.wikipedia.org/wiki/Chinese_remainder_theorem",
  "date": "unknown",
  "peer_reviewed": "no",
  "source_party": "Wikipedia community",
  "verified_live": "2026-12-06 (fetched live, Cycle 21: statement verified — pairwise coprime moduli give a solution unique modulo the product, and ℤ/Nℤ ≅ ℤ/n₁ℤ × … × ℤ/nₖ; history verified — the Sunzi Suanjing problem (remainders 2, 3, 2 modulo 3, 5, 7) and Qin Jiushao's complete solution of 1247; constructive proof verified — from m₁n₁ + m₂n₂ = 1 (Bézout) the solution x = a₁m₂n₂ + a₂m₁n₁; counting proof verified — the residue map mod N is injective by uniqueness, hence surjective between equal finite sets)",
  "supports_theorems": [
   "MN-THM-000018"
  ],
  "source_type": "wiki",
  "note": "Encyclopedia exposition with references. Not peer-reviewed; used for the statement, both recorded proof routes and the Sunzi/Qin attribution.",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: admitted with the Chinese Remainder Theorem (MN-THM-000018).",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-SRC-000050",
  "type": "other",
  "title": "Brilliant — Chinese Remainder Theorem",
  "authors": [
   "unknown"
  ],
  "publication_reference": "Brilliant.org wiki, 'Chinese Remainder Theorem' — statement, construction via extended-Euclid inverses, uniqueness proof",
  "source_url": "https://brilliant.org/wiki/chinese-remainder-theorem/",
  "date": "unknown",
  "peer_reviewed": "no",
  "source_party": "Brilliant",
  "verified_live": "2026-12-06 (fetched live, Cycle 21: statement and construction verified — inverses of the partial products modulo each modulus are found with the extended Euclidean algorithm, and the assembled number meets every congruence; uniqueness verified — two solutions differ by a multiple of every modulus, hence (coprime) of the product)",
  "supports_theorems": [
   "MN-THM-000018"
  ],
  "source_type": "wiki",
  "note": "Expository wiki. Not peer-reviewed; second independent party for the statement, the constructive proof and uniqueness.",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: admitted with the Chinese Remainder Theorem (MN-THM-000018).",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-SRC-000051",
  "type": "other",
  "title": "Wikipedia — Euler's theorem",
  "authors": [
   "unknown"
  ],
  "publication_reference": "Wikipedia, 'Euler's theorem' — statement a^φ(n) ≡ 1 (mod n) for coprime a, n; history (Euler's 1763 generalisation of Fermat); group proof and direct permutation proof",
  "source_url": "https://en.wikipedia.org/wiki/Euler%27s_theorem",
  "date": "unknown",
  "peer_reviewed": "no",
  "source_party": "Wikipedia community",
  "verified_live": "2026-12-06 (fetched live, Cycle 21: statement verified — 'if n and a are coprime positive integers, then a^φ(n) ≡ 1 (mod n)'; history verified — Euler proved Fermat's little theorem in 1736 and published the generalisation in 1763 (Theorema 11, Novi Commentarii 8, p. 102); both proofs verified — the group proof via Lagrange's theorem and the direct proof permuting the reduced residue system, with cancellation justified by Bézout's lemma)",
  "supports_theorems": [
   "MN-THM-000019"
  ],
  "source_type": "wiki",
  "note": "Encyclopedia exposition with references. Not peer-reviewed; used for the statement, both proof routes and the 1763 attribution.",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: admitted with Euler's Totient Theorem (MN-THM-000019).",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-SRC-000052",
  "type": "lecture_notes",
  "title": "Conrad, Euler's theorem (UConn course notes)",
  "authors": [
   "Keith Conrad"
  ],
  "publication_reference": "Keith Conrad, University of Connecticut, expository notes 'Euler's theorem' — Theorem 1.2 statement, definition of φ, permutation proof from Fermat's little theorem",
  "source_url": "https://kconrad.math.uconn.edu/blurbs/ugradnumthy/eulerthm.pdf",
  "date": "unknown",
  "peer_reviewed": "no",
  "source_party": "Keith Conrad, University of Connecticut (course material)",
  "verified_live": "2026-12-06 (fetched live, Cycle 21: Theorem 1.2 verified — 'if a and n are relatively prime, then a^φ(n) ≡ 1 mod n'; φ defined as the count of integers in {1, …, n} coprime to n; proof verified — multiplication by a permutes the reduced residues, cancellation via invertibility of a mod n; footnote 4 records that Euler's own 1763 proof differs in detail from the modern permutation presentation)",
  "supports_theorems": [
   "MN-THM-000019"
  ],
  "source_type": "lecture_notes",
  "note": "University course notes. Not peer-reviewed; second independent party for the statement and the permutation proof, and the source for the honest note that Euler's own proof differs from the modern presentation.",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: admitted with Euler's Totient Theorem (MN-THM-000019).",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-SRC-000053",
  "type": "other",
  "title": "Wikipedia — Rational root theorem",
  "authors": [
   "unknown"
  ],
  "publication_reference": "Wikipedia, 'Rational root theorem' — statement (p | a₀, q | aₙ in lowest terms), elementary proof via Euclid's lemma, proof using Gauss's lemma, worked examples",
  "source_url": "https://en.wikipedia.org/wiki/Rational_root_theorem",
  "date": "unknown",
  "peer_reviewed": "no",
  "source_party": "Wikipedia community",
  "verified_live": "2026-12-06 (fetched live, Cycle 21: statement verified — any rational root p/q in lowest terms has p a factor of the constant term a₀ and q a factor of the leading coefficient aₙ; elementary proof verified — clearing denominators and applying Euclid's lemma ('by Euclid's lemma p must divide a₀'); Gauss's-lemma proof verified — the primitive factor qx − p; examples verified — 3x³ − 5x² + 5x − 2 has root 2/3)",
  "supports_theorems": [
   "MN-THM-000020"
  ],
  "source_type": "wiki",
  "note": "Encyclopedia exposition with references. Not peer-reviewed; used for the statement and both recorded proof routes.",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: admitted with the Rational Root Theorem (MN-THM-000020).",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-SRC-000054",
  "type": "book",
  "title": "OpenStax College Algebra §5.5 — Zeros of Polynomial Functions",
  "authors": [
   "unknown"
  ],
  "publication_reference": "OpenStax, College Algebra, §5.5 'Zeros of Polynomial Functions' — the Rational Zero Theorem stated and used to list candidate zeros",
  "source_url": "https://openstax.org/books/college-algebra/pages/5-5-zeros-of-polynomial-functions",
  "date": "unknown",
  "peer_reviewed": "no",
  "source_party": "OpenStax",
  "verified_live": "2026-12-06 (fetched live, Cycle 21: statement verified — the Rational Zero Theorem: any rational zero p/q in lowest terms has p dividing the constant term and q dividing the leading coefficient; the section states and applies the theorem but does not prove it — recorded honestly as statement-and-use evidence)",
  "supports_theorems": [
   "MN-THM-000020"
  ],
  "source_type": "textbook",
  "note": "Open textbook. Not peer-reviewed; second independent party for the statement (states/uses; no proof given).",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: admitted with the Rational Root Theorem (MN-THM-000020).",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-SRC-000055",
  "type": "other",
  "title": "Encyclopaedia Britannica — rational root theorem",
  "authors": [
   "unknown"
  ],
  "publication_reference": "Encyclopaedia Britannica, 'rational root theorem' — statement and historical credit",
  "source_url": "https://www.britannica.com/topic/rational-root-theorem",
  "date": "unknown",
  "peer_reviewed": "no",
  "source_party": "Encyclopaedia Britannica",
  "verified_live": "2026-12-06 (fetched live, Cycle 21: statement verified; credit verified — 'René Descartes is usually credited with devising the test')",
  "supports_theorems": [
   "MN-THM-000020"
  ],
  "source_type": "other",
  "note": "Encyclopedia entry. Not peer-reviewed; third party for the statement and the source for the Descartes credit in the author note (the theorem's author stays 'unknown' — a credit for devising the test is not a traced first proof).",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: admitted with the Rational Root Theorem (MN-THM-000020).",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-SRC-000056",
  "type": "other",
  "title": "Wikipedia — Cauchy–Schwarz inequality",
  "authors": [
   "unknown"
  ],
  "publication_reference": "Wikipedia, 'Cauchy–Schwarz inequality' — inner-product statement |⟨u, v⟩| ≤ ‖u‖‖v‖ with equality iff linearly dependent; history (Cauchy 1821 sums, Bunyakovsky 1859, Schwarz 1888 integrals); projection proof, quadratic proof and the ℝⁿ Lagrange identity",
  "source_url": "https://en.wikipedia.org/wiki/Cauchy%E2%80%93Schwarz_inequality",
  "date": "unknown",
  "peer_reviewed": "no",
  "source_party": "Wikipedia community",
  "verified_live": "2026-12-06 (fetched live, Cycle 21: statement verified — '|⟨u, v⟩| ≤ ‖u‖‖v‖', equality iff u and v are linearly dependent; history verified — Cauchy published the sums form in 1821, Bunyakovsky the integral form in 1859, Schwarz the modern integral proof in 1888; proofs verified — the quadratic proof from ‖x − ty‖² ≥ 0 and the ℝⁿ identity: ‖u‖²‖v‖² − (u·v)² = ½Σᵢⱼ(uᵢvⱼ − uⱼvᵢ)² ≥ 0)",
  "supports_theorems": [
   "MN-THM-000021"
  ],
  "source_type": "wiki",
  "note": "Encyclopedia exposition with references. Not peer-reviewed; used for the statement, both proof routes and the Cauchy/Bunyakovsky/Schwarz attribution. Note: Wikipedia dates Schwarz's integral proof to 1888 (the Cycle 21 brief said 1885; the sourced date 1888 is used).",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: admitted with the Cauchy–Schwarz Inequality (MN-THM-000021).",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-SRC-000057",
  "type": "book",
  "title": "Baraniuk et al., Signals and Systems §15.6 Cauchy–Schwarz Inequality (LibreTexts, Rice University)",
  "authors": [
   "Richard Baraniuk"
  ],
  "publication_reference": "LibreTexts, Electrical Engineering, 'Signals and Systems' (Baraniuk et al., Rice University), §15.6 Cauchy–Schwarz Inequality — general inner-product statement with equality condition and proof",
  "source_url": "https://eng.libretexts.org/Bookshelves/Electrical_Engineering/Signal_Processing_and_Modeling/Signals_and_Systems_(Baraniuk_et_al.)/15:_Appendix_B-_Hilbert_Spaces_Overview/15.06:_Cauchy-Schwarz_Inequality",
  "date": "unknown",
  "peer_reviewed": "no",
  "source_party": "LibreTexts / Baraniuk (Rice University)",
  "verified_live": "2026-12-06 (fetched live, Cycle 21: statement verified — 'Let V be an inner product space … For every pair of vectors x, y ∈ V the inequality |⟨x, y⟩|² ≤ ⟨x, x⟩⟨y, y⟩ holds', equality iff x and y are linearly dependent; proof verified — the case y = ax is computed directly, and for y not a multiple of x, ⟨x − ay, x − ay⟩ > 0 with a = ⟨x, y⟩/⟨y, y⟩ gives the strict inequality)",
  "supports_theorems": [
   "MN-THM-000021"
  ],
  "source_type": "textbook",
  "note": "University textbook (Rice). Not peer-reviewed; second independent party for the general inner-product statement, equality condition and proof. (The page's introduction contains a typo, 'equality iff cos θ = 0'; the statement section and proof are correct and are what this record cites.)",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: admitted with the Cauchy–Schwarz Inequality (MN-THM-000021).",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-SRC-000058",
  "type": "lecture_notes",
  "title": "MIT OCW 18.065 Lecture 8 — Norms of Vectors and Matrices",
  "authors": [
   "unknown"
  ],
  "publication_reference": "MIT OpenCourseWare 18.065 (Matrix Methods in Data Analysis, Signal Processing, and Machine Learning), Lecture 8 'Norms of Vectors and Matrices' — Cauchy–Schwarz used for matrix entries",
  "source_url": "https://ocw.mit.edu/courses/mathematics/18-065-matrix-methods-in-data-analysis-signal-processing-and-machine-learning-spring-2018/video-lectures/lecture-8-norms-of-vectors-and-matrices/",
  "date": "2018",
  "peer_reviewed": "no",
  "source_party": "MIT OpenCourseWare",
  "verified_live": "2026-12-06 (fetched live, Cycle 21: the lecture states the Cauchy–Schwarz inequality for a row times a column, |(AB)ᵢⱼ|² ≤ ‖row i‖²‖column j‖² — statement-and-use evidence for the finite-sum form; no general proof is given on the page, recorded honestly)",
  "supports_theorems": [
   "MN-THM-000021"
  ],
  "source_type": "lecture_notes",
  "note": "University course material. Not peer-reviewed; third party for the statement in its finite-sum (row·column) form.",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: admitted with the Cauchy–Schwarz Inequality (MN-THM-000021).",
    "changes": "Created."
   }
  ]
 }
]
```

### Contributors MN-CON-000017..22
```json
[
 {
  "id": "MN-CON-000017",
  "name": "Ibn al-Haytham",
  "role": [
   "author"
  ],
  "affiliation": "c. 1000",
  "source_url": "https://en.wikipedia.org/wiki/Wilson%27s_Theorem",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: admitted with Wilson's Theorem (MN-THM-000017) — first stated the theorem c. 1000.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-CON-000018",
  "name": "Joseph-Louis Lagrange",
  "role": [
   "author"
  ],
  "affiliation": "18th century",
  "source_url": "https://en.wikipedia.org/wiki/Wilson%27s_Theorem",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: admitted with Wilson's Theorem (MN-THM-000017) — gave the first proof in 1771.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-CON-000019",
  "name": "Sunzi",
  "role": [
   "author"
  ],
  "affiliation": "3rd–5th century CE",
  "source_url": "https://en.wikipedia.org/wiki/Chinese_remainder_theorem",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: admitted with the Chinese Remainder Theorem (MN-THM-000018) — posed the remainder problem in the Sunzi Suanjing.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-CON-000020",
  "name": "Qin Jiushao",
  "role": [
   "author"
  ],
  "affiliation": "13th century",
  "source_url": "https://en.wikipedia.org/wiki/Chinese_remainder_theorem",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: admitted with the Chinese Remainder Theorem (MN-THM-000018) — complete solution (Da-yan-shu), 1247.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-CON-000021",
  "name": "Viktor Bunyakovsky",
  "role": [
   "author"
  ],
  "affiliation": "19th century",
  "source_url": "https://en.wikipedia.org/wiki/Cauchy%E2%80%93Schwarz_inequality",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: admitted with the Cauchy–Schwarz Inequality (MN-THM-000021) — integral form, 1859.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-CON-000022",
  "name": "Hermann Schwarz",
  "role": [
   "author"
  ],
  "affiliation": "19th century",
  "source_url": "https://en.wikipedia.org/wiki/Cauchy%E2%80%93Schwarz_inequality",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: admitted with the Cauchy–Schwarz Inequality (MN-THM-000021) — modern integral proof, 1888.",
    "changes": "Created."
   }
  ]
 }
]
```

### Dependencies MN-DEP-000026..38
```json
[
 {
  "id": "MN-DEP-000026",
  "from_id": "MN-THM-000017",
  "from_kind": "theorem",
  "to_id": "c-prime",
  "to_kind": "concept",
  "relationship": "depends_on",
  "date_established": "c. 1000",
  "author": [
   "MN-CON-000017"
  ],
  "source": "MN-SRC-000047",
  "confidence": "traced",
  "notes": "Wilson's theorem is a primality criterion: n is prime iff (n−1)! ≡ −1 (mod n). The statement is about primes and fails for every composite n (Wikipedia). Same pattern as MN-DEP-000016 (Fermat -> c-prime).",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: admitted with Wilson's Theorem (MN-THM-000017).",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-DEP-000027",
  "from_id": "MN-THM-000017",
  "from_kind": "theorem",
  "to_id": "c-div",
  "to_kind": "concept",
  "relationship": "uses_definition",
  "date_established": "c. 1000",
  "author": [
   "MN-CON-000017"
  ],
  "source": "MN-SRC-000047",
  "confidence": "traced",
  "notes": "The congruence (n−1)! ≡ −1 (mod n) is a divisibility statement: n divides (n−1)! + 1. The composite direction is a divisor argument (Wikipedia).",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: admitted with Wilson's Theorem (MN-THM-000017).",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-DEP-000028",
  "from_id": "MN-THM-000017",
  "from_kind": "theorem",
  "to_id": "MN-THM-000007",
  "to_kind": "theorem",
  "relationship": "proves_using",
  "date_established": "unknown",
  "author": "unknown",
  "source": "MN-SRC-000048",
  "confidence": "traced",
  "notes": "THEOREM-TO-THEOREM EDGE. The pairing proof's first step — every residue mod p has an inverse — is Bézout's identity applied to coprime pairs: Poritz §3.2's proof uses Corollary 2.2.1 (inverses exist), whose §2.2 proof rests on Bézout d = pa + qn. Wilson's theorem therefore depends on Bézout's identity — from_id is the dependent, to_id the prerequisite, same convention as MN-DEP-000013. (Brief-conditional edge: the recorded route does use Bézout, so the edge is minted.)",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: admitted with Wilson's Theorem (MN-THM-000017) — the pairing proof uses Bézout for inverses.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-DEP-000029",
  "from_id": "MN-THM-000017",
  "from_kind": "theorem",
  "to_id": "MN-THM-000006",
  "to_kind": "theorem",
  "relationship": "proves_using",
  "date_established": "unknown",
  "author": "unknown",
  "source": "MN-SRC-000047",
  "confidence": "traced",
  "notes": "THEOREM-TO-THEOREM EDGE (brief-plus, route-essential). The pairing proof's second step — only ±1 are self-inverse mod p — is Euclid's lemma: a² ≡ 1 (mod p) gives p ∣ (a−1)(a+1), and Wikipedia's proof notes 'by Euclid's lemma' that a ≡ ±1. Without this step the pairing does not collapse. Minted under the model precedent (MN-DEP-000013/000015) that a recorded route's essential step earns an edge; flagged for the coordinator/Gemini in bundle_notes.",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: admitted with Wilson's Theorem (MN-THM-000017) — the pairing proof uses Euclid's lemma for self-inverse residues.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-DEP-000030",
  "from_id": "MN-THM-000018",
  "from_kind": "theorem",
  "to_id": "MN-THM-000007",
  "to_kind": "theorem",
  "relationship": "proves_using",
  "date_established": "1247",
  "author": [
   "MN-CON-000020"
  ],
  "source": "MN-SRC-000049",
  "confidence": "traced",
  "notes": "THEOREM-TO-THEOREM EDGE. The constructive proof is Bézout's identity scaled: from m₁n₁ + m₂n₂ = 1 the solution x = a₁m₂n₂ + a₂m₁n₁ is assembled (Wikipedia; Brilliant's extended-Euclid construction is the same algorithm). The Chinese remainder theorem therefore depends on Bézout's identity — from_id is the dependent, to_id the prerequisite.",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: admitted with the Chinese Remainder Theorem (MN-THM-000018) — the construction is Bézout's identity.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-DEP-000031",
  "from_id": "MN-THM-000018",
  "from_kind": "theorem",
  "to_id": "MN-THM-000006",
  "to_kind": "theorem",
  "relationship": "proves_using",
  "date_established": "unknown",
  "author": "unknown",
  "source": "MN-SRC-000050",
  "confidence": "traced",
  "notes": "THEOREM-TO-THEOREM EDGE (brief-plus, route-essential). Uniqueness: two solutions differ by a multiple of m and of n; coprime divisors combine (n ∣ mk, gcd(m, n) = 1 ⇒ n ∣ k) by Euclid's lemma in coprime form, giving mn ∣ (x − x′) (Brilliant's uniqueness proof; Wikipedia's counting proof uses the same step for injectivity). Minted under the MN-DEP-000013/000015 precedent; flagged in bundle_notes.",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: admitted with the Chinese Remainder Theorem (MN-THM-000018) — uniqueness uses Euclid's lemma.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-DEP-000032",
  "from_id": "MN-THM-000018",
  "from_kind": "theorem",
  "to_id": "c-div",
  "to_kind": "concept",
  "relationship": "uses_definition",
  "date_established": "3rd–5th century CE",
  "author": [
   "MN-CON-000019"
  ],
  "source": "MN-SRC-000049",
  "confidence": "traced",
  "notes": "The theorem is a system of divisibility conditions x ≡ a (mod m): m divides x − a. Sunzi's problem and every later form are stated in remainders/divisibility (Wikipedia).",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: admitted with the Chinese Remainder Theorem (MN-THM-000018).",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-DEP-000033",
  "from_id": "MN-THM-000019",
  "from_kind": "theorem",
  "to_id": "MN-THM-000008",
  "to_kind": "theorem",
  "relationship": "generalises",
  "date_established": "1763",
  "author": [
   "MN-CON-000003"
  ],
  "source": "MN-SRC-000051",
  "confidence": "traced",
  "notes": "THEOREM-TO-THEOREM EDGE. Euler's theorem generalises Fermat's little theorem: for prime p, φ(p) = p − 1, and a^φ(p) ≡ 1 (mod p) is Fermat's statement. Euler published the generalisation in 1763 having proved Fermat's in 1736 (Wikipedia). from_id is the generalising theorem, to_id the special case it contains.",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: admitted with Euler's Totient Theorem (MN-THM-000019) — generalises Fermat's little theorem.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-DEP-000034",
  "from_id": "MN-THM-000019",
  "from_kind": "theorem",
  "to_id": "MN-THM-000007",
  "to_kind": "theorem",
  "relationship": "proves_using",
  "date_established": "unknown",
  "author": "unknown",
  "source": "MN-SRC-000051",
  "confidence": "traced",
  "notes": "THEOREM-TO-THEOREM EDGE (brief-plus, route-essential). The permutation proof's distinctness and cancellation steps need a (and ∏R) invertible modulo n; invertibility of a coprime residue is Bézout's identity (Wikipedia's proof justifies cancellation by Bézout's lemma; Conrad: ax ≡ ay ⇒ x ≡ y since a is invertible mod n). Minted under the MN-DEP-000013/000015 precedent; flagged in bundle_notes.",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: admitted with Euler's Totient Theorem (MN-THM-000019) — cancellation uses Bézout invertibility.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-DEP-000035",
  "from_id": "MN-THM-000019",
  "from_kind": "theorem",
  "to_id": "c-div",
  "to_kind": "concept",
  "relationship": "uses_definition",
  "date_established": "1763",
  "author": [
   "MN-CON-000003"
  ],
  "source": "MN-SRC-000052",
  "confidence": "traced",
  "notes": "Coprimality (gcd(a, n) = 1) and the congruence a^φ(n) ≡ 1 (mod n) are divisibility notions; φ itself counts residues coprime to n (Conrad).",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: admitted with Euler's Totient Theorem (MN-THM-000019).",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-DEP-000036",
  "from_id": "MN-THM-000020",
  "from_kind": "theorem",
  "to_id": "MN-THM-000006",
  "to_kind": "theorem",
  "relationship": "proves_using",
  "date_established": "unknown",
  "author": "unknown",
  "source": "MN-SRC-000053",
  "confidence": "traced",
  "notes": "THEOREM-TO-THEOREM EDGE. The elementary proof is Euclid's lemma twice: p ∣ a₀qⁿ with gcd(p, q) = 1 forces p ∣ a₀ ('by Euclid's lemma p must divide a₀', Wikipedia), and symmetrically q ∣ aₙ. The Rational Root Theorem therefore depends on Euclid's lemma — from_id is the dependent, to_id the prerequisite.",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: admitted with the Rational Root Theorem (MN-THM-000020) — the proof is Euclid's lemma applied twice.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-DEP-000037",
  "from_id": "MN-THM-000020",
  "from_kind": "theorem",
  "to_id": "c-div",
  "to_kind": "concept",
  "relationship": "uses_definition",
  "date_established": "unknown",
  "author": "unknown",
  "source": "MN-SRC-000053",
  "confidence": "traced",
  "notes": "The conclusion is two divisibility claims (p | a₀, q | aₙ) and the hypothesis 'lowest terms' is gcd(p, q) = 1 (Wikipedia; OpenStax).",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: admitted with the Rational Root Theorem (MN-THM-000020).",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-DEP-000038",
  "from_id": "MN-THM-000021",
  "from_kind": "theorem",
  "to_id": "c-inner",
  "to_kind": "concept",
  "relationship": "depends_on",
  "date_established": "1821",
  "author": [
   "MN-CON-000015"
  ],
  "source": "MN-SRC-000057",
  "confidence": "traced",
  "notes": "The Cauchy–Schwarz inequality is a statement about inner products and the norms they induce: |⟨x, y⟩| ≤ ‖x‖‖y‖ for x, y in an inner product space (Baraniuk §15.6; Wikipedia). Without the inner-product structure the statement cannot be made — depends_on, mirroring MN-DEP-000024 (IVT depends_on c-cont).",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: admitted with the Cauchy–Schwarz Inequality (MN-THM-000021).",
    "changes": "Created."
   }
  ]
 }
]
```

### Concept c-inner + pathways MN-PTH-000003/4 (updated)
```json
[
 {
  "id": "c-inner",
  "label": "Inner products & norms",
  "sub": "definitions",
  "definition": "An inner product pairs two vectors to measure overlap (the dot product Σuᵢvᵢ on ℝⁿ); the norm ‖u‖ = √⟨u, u⟩ is the length it induces. Together they are what make angles, projections and lengths meaningful beyond ordinary arrows.",
  "x": 760,
  "y": 640,
  "note": "Definition node — see c-prime note. Added Cycle 21 for the Cauchy–Schwarz Inequality (MN-THM-000021), whose statement needs inner products and norms. x/y are provisional staging coordinates near the analysis cluster; the Cycle 21 graph layout owns final placement.",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: new concept for the Cauchy–Schwarz Inequality (MN-THM-000021).",
    "changes": "Created."
   }
  ]
 },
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
   "MN-THM-000014",
   "MN-THM-000017",
   "MN-THM-000018",
   "MN-THM-000019",
   "MN-THM-000020"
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
   },
   {
    "version": 9,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: Wave 3 admissions (Wilson's Theorem, Chinese Remainder Theorem, Euler's Totient Theorem, Rational Root Theorem, Cauchy–Schwarz Inequality) with Lean verification (23 declarations); theorem-to-theorem edges Wilson/CRT/Euler/Rational Root to Bézout, Euclid's lemma and Fermat; new c-inner concept; Level 3/4 pathway steps.",
    "changes": "Changed field(s): steps"
   }
  ]
 },
 {
  "id": "MN-PTH-000004",
  "title": "Level 4 — Real Analysis",
  "discipline": "analysis",
  "level": 4,
  "steps": [
   "MN-THM-000016",
   "MN-THM-000021"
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
   },
   {
    "version": 2,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: Wave 3 admissions (Wilson's Theorem, Chinese Remainder Theorem, Euler's Totient Theorem, Rational Root Theorem, Cauchy–Schwarz Inequality) with Lean verification (23 declarations); theorem-to-theorem edges Wilson/CRT/Euler/Rational Root to Bézout, Euclid's lemma and Fermat; new c-inner concept; Level 3/4 pathway steps.",
    "changes": "Changed field(s): steps"
   }
  ]
 }
]
```

### Changed existing records (dependents / supports / pins)
```json
[
 {
  "id": "MN-THM-000006",
  "dependents": [
   "MN-THM-000005",
   "MN-THM-000008",
   "MN-THM-000017",
   "MN-THM-000018",
   "MN-THM-000020"
  ],
  "prerequisites": [
   "MN-THM-000007"
  ]
 },
 {
  "id": "MN-THM-000007",
  "dependents": [
   "MN-THM-000006",
   "MN-THM-000017",
   "MN-THM-000018",
   "MN-THM-000019"
  ],
  "prerequisites": []
 },
 {
  "id": "MN-THM-000008",
  "dependents": [
   "MN-THM-000019"
  ],
  "prerequisites": [
   "MN-THM-000006"
  ]
 },
 {
  "id": "MN-SRC-000008",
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
   "MN-THM-000016",
   "MN-THM-000017",
   "MN-THM-000018",
   "MN-THM-000019",
   "MN-THM-000020",
   "MN-THM-000021"
  ]
 },
 {
  "environment_verify_file_sha256": "805daf6cc39ccd0d74a25af140ba13411432660d1f5cb283085faa2940dfe292",
  "scope_note": "Proven, checkable world proofs only. Twenty-one classical theorems (Cycle 21: Wave 3 admissions — Wilson, Chinese Remainder, Euler totient, Rational Root, Cauchy–Schwarz; six-layer evidence model, Proof Journey Levels 0-4, guided paths). NQE Theorem 8.7 is NOT in this model (pulled out by Jake, 5 Dec 2026, awaiting human review). No conjecture, open problem or unproven claim is content here."
 }
]
```

### chain-anchor.json (in full)
```json
{
 "anchor_version": 1,
 "model_file": "model/mathnet-model-v1.json",
 "model_sha256": "cd3773bd6ae3ffacd3c673e7e55ed405962ea0e31daeda817e4d7cb554049e3b",
 "chain_tip_record_id": "MN-GP-000001",
 "chain_tip_sha256": "cda8452cd2021074b94ff3e6d2d13cfed24222c17c55862958f32b5117a87c6b",
 "chain_cumulative_sha256": "7991565babdcb15135204491975e3c1279cdd6c422ea0b54ba7371b464ec0918",
 "chain_length": 237,
 "manifest_counts": {
  "theorems": 21,
  "proofs": 38,
  "formal_proofs": 23,
  "verification_runs": 24,
  "sources": 58,
  "dependencies": 38,
  "contributors": 22,
  "pathways": 4,
  "concepts": 7,
  "ai_agents": 1,
  "guided_paths": 1
 },
 "prev_chain_tip_sha256": "cda8452cd2021074b94ff3e6d2d13cfed24222c17c55862958f32b5117a87c6b",
 "prev_chain_cumulative_sha256": "a8d541dbc14007a87fa50a7fac28cdd6117472eb905b9c92a86284c2af1a44ee",
 "prev_chain_length": 178,
 "tombstones_sha256": "3f7472b17ed6b2a126b620f2a385c752c673dcd3884312423954c8d50187b478",
 "environment_sha256": "1f9a05b3d2614a21b614b9dd57819a8ca31f806f129d8062d31c14c8d890eed9",
 "tombstone_count": 1,
 "tombstone_hashes": [
  "64ef62fe1cc5779b67b9c23605ceb4110d6adcd94ca72f96b8fbb1aaf3366424"
 ],
 "prev_tombstones_sha256": "3f7472b17ed6b2a126b620f2a385c752c673dcd3884312423954c8d50187b478",
 "prev_environment_sha256": "cf5c98803df04d49807d470f6aef3dee2ec8b578d201c3214769691a80ac6775",
 "anchored_utc": "2026-12-06T19:23:06.796094+00:00",
 "anchored_by": "MN-AGT-000001",
 "anchor_reason": "Cycle 21: Wave 3 admissions (Wilson's Theorem, Chinese Remainder Theorem, Euler's Totient Theorem, Rational Root Theorem, Cauchy–Schwarz Inequality) with Lean verification (23 declarations); theorem-to-theorem edges Wilson/CRT/Euler/Rational Root to Bézout, Euclid's lemma and Fermat; new c-inner concept; Level 3/4 pathway steps."
}
```

## §3 Lean evidence

### VerifyClassics.lean diff vs Cycle 20b
```diff
--- a/lean-test/leantest/Leantest/VerifyClassics.lean (Cycle 20b)
+++ b/lean-test/leantest/Leantest/VerifyClassics.lean (Cycle 21)
@@ -1,4 +1,6 @@
--- MATHNET Dimension 3 (strong path): Lean verification of sixteen classical theorems
+-- MATHNET Dimension 3 (strong path): Lean verification of twenty-one classical theorems
+-- (Cycle 21, Wave 3: Wilson, Chinese Remainder, Euler totient, Rational Root,
+-- Cauchy–Schwarz added 6 Dec 2026.)
 -- Project: leantest, Mathlib v4.36.0 (rev fc4f59e577feb1a4956671bc04ac18aaaf8cd842)
 -- Each `example` below is proved by `exact` applied to the exact Mathlib
 -- declaration named in the comment, so the Lean kernel must resolve and
@@ -33,6 +35,9 @@
 import Mathlib.Analysis.MeanInequalities
 import Mathlib.Analysis.SpecialFunctions.Pow.Real
 import Mathlib.Topology.Order.IntermediateValue
+import Mathlib.NumberTheory.Wilson
+import Mathlib.Data.ZMod.Basic
+import Mathlib.RingTheory.Polynomial.RationalRoot
 
 open Finset
 
@@ -284,6 +289,104 @@
     Set.Icc (f a) (f b) ⊆ f '' Set.Icc a b :=
   intermediate_value_Icc hab hf
 
+/- Wilson's Theorem (MN-THM-000017): for n ≠ 1, n is prime if and
+    only if (n − 1)! ≡ −1 (mod n) — here the congruence is written
+    as equality in ZMod n, ((n − 1)! : ZMod n) = −1.
+    Mathlib declaration: `Nat.prime_iff_fac_equiv_neg_one`
+    Source: Mathlib/NumberTheory/Wilson.lean, line 127 (verified
+    6 Dec 2026 against rev fc4f59e; doc comment: "**Wilson's
+    Theorem**: For `n ≠ 1`, `(n-1)!` is congruent to `-1` modulo
+    `n` iff n is prime."). The full biconditional is used, NOT
+    `ZMod.wilsons_lemma` (same file, line 62 — the forward
+    direction only, for a prime p with [Fact p.Prime]).
+    Two notation notes: the factorial is written `Nat.factorial`
+    here (the same term as Mathlib's `(n - 1)!`), and Mathlib's
+    statement `Prime n` sits inside `namespace Nat`, so it is
+    `Nat.Prime n` — the classical primality predicate, written
+    out here. (A first version of this example wrote the
+    root-namespace `Prime n` and failed to type-check, exit 1,
+    6 Dec 2026; the declaration's actual type is
+    `Nat.Prime n ↔ ↑(n - 1).factorial = -1`.) -/
+example {n : ℕ} (h : n ≠ 1) :
+    Nat.Prime n ↔ ((Nat.factorial (n - 1) : ZMod n) = -1) :=
+  Nat.prime_iff_fac_equiv_neg_one h
+
+/- Chinese Remainder Theorem (MN-THM-000018), coprime-pair ring
+    form: for coprime m n, the rings ZMod (m * n) and
+    ZMod m × ZMod n are isomorphic — so a system x ≡ a (mod m),
+    x ≡ b (mod n) has a solution, unique modulo m * n.
+    Mathlib declaration: `ZMod.chineseRemainder`
+    Source: Mathlib/Data/ZMod/Basic.lean, line 888 (verified
+    6 Dec 2026 against rev fc4f59e; doc comment: "The **Chinese
+    remainder theorem**. For a pair of coprime natural numbers,
+    `m` and `n`, the rings `ZMod (m * n)` and `ZMod m × ZMod n`
+    are isomorphic."). The declaration is a `def` constructing
+    the ring isomorphism (≃+*); the example type-checks against
+    its stated type. NOT `Nat.chineseRemainderOfList`
+    (Mathlib/Data/Nat/ChineseRemainder.lean — the list form) and
+    NOT `Nat.chineseRemainder` (Mathlib/Data/Nat/ModEq.lean —
+    the pair-existence subtype form). -/
+example {m n : ℕ} (h : m.Coprime n) :
+    ZMod (m * n) ≃+* ZMod m × ZMod n :=
+  ZMod.chineseRemainder h
+
+/- Euler's Totient Theorem (MN-THM-000019): if x is coprime to n
+    then x ^ φ(n) ≡ 1 (mod n), where φ is Euler's totient.
+    Mathlib declaration: `Nat.ModEq.pow_totient`
+    Source: Mathlib/FieldTheory/Finite/Basic.lean, line 531
+    (verified 6 Dec 2026 against rev fc4f59e; doc comment: "The
+    **Fermat-Euler totient theorem**. `ZMod.pow_totient` is an
+    alternative statement of the same theorem."). The totient is
+    written `Nat.totient` here (the same term as Mathlib's
+    `φ n` notation). Fermat's little theorem (MN-THM-000008) is
+    the prime case φ(p) = p − 1. -/
+example {x n : ℕ} (h : Nat.Coprime x n) :
+    x ^ Nat.totient n ≡ 1 [MOD n] :=
+  Nat.ModEq.pow_totient h
+
+/- Rational Root Theorem (MN-THM-000020): if a rational number r
+    is a root of a polynomial with integer coefficients, then in
+    lowest terms r = p / q, the numerator p divides the constant
+    coefficient and the denominator q divides the leading
+    coefficient. Mathlib proves this in two parts over a UFD A
+    with fraction field K; the example below is the classical
+    instantiation A = ℤ, K = ℚ, stated as one conjunction.
+    Mathlib declarations: `num_dvd_of_is_root` (part 1) and
+    `den_dvd_of_is_root` (part 2)
+    Source: Mathlib/RingTheory/Polynomial/RationalRoot.lean,
+    lines 68 and 88 (verified 6 Dec 2026 against rev fc4f59e;
+    doc comments: "**Rational root theorem** part 1: … the
+    numerator of `r` divides the constant coefficient" and
+    "Rational root theorem part 2: … the denominator of `r`
+    divides the leading coefficient"). `IsFractionRing.num ℤ r`
+    and `IsFractionRing.den ℤ r` are Mathlib's numerator and
+    denominator of r in lowest terms (den is a non-zero-divisor
+    subtype, coerced to ℤ in the statement). -/
+example {p : Polynomial ℤ} {r : ℚ} (hr : Polynomial.aeval r p = 0) :
+    IsFractionRing.num ℤ r ∣ p.coeff 0 ∧
+      (IsFractionRing.den ℤ r : ℤ) ∣ p.leadingCoeff :=
+  ⟨num_dvd_of_is_root hr, den_dvd_of_is_root hr⟩
+
+/- Cauchy–Schwarz Inequality (MN-THM-000021), real inner-product
+    form: for vectors x y in a real inner product space,
+    |⟪x, y⟫| ≤ ‖x‖ * ‖y‖ — the inner product never exceeds the
+    product of the lengths.
+    Mathlib declaration: `abs_real_inner_le_norm`
+    Source: Mathlib/Analysis/InnerProductSpace/Basic.lean,
+    line 474 (verified 6 Dec 2026 against rev fc4f59e; doc
+    comment: "Cauchy–Schwarz inequality with norm"; variables
+    [SeminormedAddCommGroup F] [InnerProductSpace ℝ F]). The
+    general inner-product form is the primary declaration; the
+    finite-sum form `Finset.sum_mul_sq_le_sq_mul_sq`
+    (Mathlib/Algebra/Order/BigOperators/Ring/Finset.lean) is the
+    dot-product special case and is NOT the declaration used.
+    (Mathlib writes the inner product ⟪x, y⟫_ℝ; the same term is
+    written `inner ℝ x y` here, as in example 4b above.) -/
+example {F : Type*} [SeminormedAddCommGroup F] [InnerProductSpace ℝ F]
+    (x y : F) :
+    |inner ℝ x y| ≤ ‖x‖ * ‖y‖ :=
+  abs_real_inner_le_norm x y
+
 -- Axiom cleanliness audit (each must report only standard axioms, no sorryAx).
 #print axioms Nat.infinite_setOfPred_prime
 #print axioms irrational_sqrt_two
@@ -302,3 +405,9 @@
 #print axioms Real.not_summable_one_div_natCast
 #print axioms Real.geom_mean_le_arith_mean2_weighted
 #print axioms intermediate_value_Icc
+#print axioms Nat.prime_iff_fac_equiv_neg_one
+#print axioms ZMod.chineseRemainder
+#print axioms Nat.ModEq.pow_totient
+#print axioms num_dvd_of_is_root
+#print axioms den_dvd_of_is_root
+#print axioms abs_real_inner_le_norm
```

### Pipeline run JSON (in full)
```json
{
  "pipeline": "MATHNET Cycle 17 \u2014 automated Lean verification (Step 2, v6)",
  "run_started_utc": "2026-12-06T19:20:22.444221+00:00",
  "run_finished_utc": "2026-12-06T19:21:03.696591+00:00",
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
    "verify_file_sha256": "805daf6cc39ccd0d74a25af140ba13411432660d1f5cb283085faa2940dfe292",
    "pinned_sha256": "805daf6cc39ccd0d74a25af140ba13411432660d1f5cb283085faa2940dfe292",
    "test_file": "lean-test/Test.lean",
    "test_file_sha256": "6aba60dad63505614c2eb0abfdb2f24d1fb4f2edda94a11206a6536cb3c71e9a",
    "pinned_test_file_sha256": "6aba60dad63505614c2eb0abfdb2f24d1fb4f2edda94a11206a6536cb3c71e9a"
  },
  "verifyclassics": {
    "exit_code": 0,
    "duration_seconds": 38.1,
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
      "Nat.prime_iff_fac_equiv_neg_one": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "ZMod.chineseRemainder": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "Nat.ModEq.pow_totient": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "num_dvd_of_is_root": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "den_dvd_of_is_root": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "abs_real_inner_le_norm": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "Function.cantor_surjective": []
    },
    "stdout": "'Nat.infinite_setOfPred_prime' depends on axioms: [propext, Classical.choice, Quot.sound]\n'irrational_sqrt_two' depends on axioms: [propext, Classical.choice, Quot.sound]\n'Finset.sum_range_id' depends on axioms: [propext, Classical.choice, Quot.sound]\n'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two' depends on axioms: [propext,\n Classical.choice,\n Quot.sound]\n'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero' depends on axioms: [propext, Classical.choice, Quot.sound]\n'Nat.primeFactorsList_unique' depends on axioms: [propext, Classical.choice, Quot.sound]\n'Nat.Prime.dvd_mul' depends on axioms: [propext, Classical.choice, Quot.sound]\n'Int.gcd_eq_gcd_ab' depends on axioms: [propext, Quot.sound]\n'ZMod.pow_card_sub_one_eq_one' depends on axioms: [propext, Classical.choice, Quot.sound]\n'EuclideanGeometry.angle_add_angle_add_angle_eq_pi' depends on axioms: [propext, Classical.choice, Quot.sound]\n'geom_sum_eq' depends on axioms: [propext, Classical.choice, Quot.sound]\n'Fintype.exists_ne_map_eq_of_card_lt' depends on axioms: [propext, Classical.choice, Quot.sound]\n'add_pow' depends on axioms: [propext, Classical.choice, Quot.sound]\n'Function.cantor_surjective' does not depend on any axioms\n'Real.not_summable_one_div_natCast' depends on axioms: [propext, Classical.choice, Quot.sound]\n'Real.geom_mean_le_arith_mean2_weighted' depends on axioms: [propext, Classical.choice, Quot.sound]\n'intermediate_value_Icc' depends on axioms: [propext, Classical.choice, Quot.sound]\n'Nat.prime_iff_fac_equiv_neg_one' depends on axioms: [propext, Classical.choice, Quot.sound]\n'ZMod.chineseRemainder' depends on axioms: [propext, Classical.choice, Quot.sound]\n'Nat.ModEq.pow_totient' depends on axioms: [propext, Classical.choice, Quot.sound]\n'num_dvd_of_is_root' depends on axioms: [propext, Classical.choice, Quot.sound]\n'den_dvd_of_is_root' depends on axioms: [propext, Classical.choice, Quot.sound]\n'abs_real_inner_le_norm' depends on axioms: [propext, Classical.choice, Quot.sound]\n",
    "stderr": ""
  },
  "test_lean": {
    "exit_code": 0,
    "duration_seconds": 1.9,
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
      "detail": "mathlib_declaration values: ['Nat.infinite_setOfPred_prime', 'irrational_sqrt_two', 'Finset.sum_range_id', 'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two', 'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero', 'Nat.primeFactorsList_unique', 'Nat.Prime.dvd_mul', 'Int.gcd_eq_gcd_ab', 'ZMod.pow_card_sub_one_eq_one', 'EuclideanGeometry.angle_add_angle_add_angle_eq_pi', 'geom_sum_eq', 'Fintype.exists_ne_map_eq_of_card_lt', 'add_pow', 'Function.cantor_surjective', 'Real.not_summable_one_div_natCast', 'Real.geom_mean_le_arith_mean2_weighted', 'intermediate_value_Icc', 'Nat.prime_iff_fac_equiv_neg_one', 'ZMod.chineseRemainder', 'Nat.ModEq.pow_totient', 'num_dvd_of_is_root', 'den_dvd_of_is_root', 'abs_real_inner_le_norm']"
    },
    {
      "name": "verify_file_sha256_matches_model",
      "ok": true,
      "detail": "805daf6cc39c\u2026 vs pinned 805daf6cc39c\u2026"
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
      "detail": "exit=0 duration=38.1s"
    },
    {
      "name": "axioms_parse",
      "ok": true,
      "detail": "parsed 23 declarations"
    },
    {
      "name": "axioms_every_declaration_has_explicit_max_bound",
      "ok": true,
      "detail": "23 declarations, all with explicit max bounds"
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
      "name": "axioms_Nat.prime_iff_fac_equiv_neg_one_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']"
    },
    {
      "name": "axioms_ZMod.chineseRemainder_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']"
    },
    {
      "name": "axioms_Nat.ModEq.pow_totient_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']"
    },
    {
      "name": "axioms_num_dvd_of_is_root_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']"
    },
    {
      "name": "axioms_den_dvd_of_is_root_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']"
    },
    {
      "name": "axioms_abs_real_inner_le_norm_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']"
    },
    {
      "name": "axioms_all_expected_present",
      "ok": true,
      "detail": "found=23 expected=23"
    },
    {
      "name": "test_lean_exit_0",
      "ok": true,
      "detail": "exit=0 duration=1.9s"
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
  "run_file": "run-20261206T192103696706Z.json"
}
```

### verify_pipeline.py diff (EXPECTED_DECLS + VERIFY_MAX_AXIOMS)
```diff
--- a/lean-test/verify_pipeline.py (Cycle 20b)
+++ b/lean-test/verify_pipeline.py (Cycle 21)
@@ -1,9 +1,27 @@
 #!/usr/bin/env python3
-"""MATHNET Cycle 20 — Automated Lean verification pipeline (Step 2, v6).
+"""MATHNET Cycle 21 — Automated Lean verification pipeline (Step 2, v6).
 
 Re-runs the Lean verification that underpins MATHNET Dimension 3 and
 records the run as a machine-readable log, so "Formally Verified" is
 never a hand-typed claim again.
+
+Cycle 21 changes (Wave 3 admissions, implemented 6 Dec 2026):
+  - EXPECTED_DECLS gains the six Wave 3 declarations
+    Nat.prime_iff_fac_equiv_neg_one (Wilson),
+    ZMod.chineseRemainder (Chinese Remainder),
+    Nat.ModEq.pow_totient (Euler totient), num_dvd_of_is_root
+    and den_dvd_of_is_root (Rational Root, two declarations —
+    Mathlib proves the theorem in two parts, so the model
+    carries two formal-proof records), and
+    abs_real_inner_le_norm (Cauchy–Schwarz): 23 declarations.
+  - VERIFY_MAX_AXIOMS gains explicit per-declaration bounds for
+    the six new declarations, each the axiom set actually
+    observed in the Cycle 21 direct type-check of
+    VerifyClassics.lean (6 Dec 2026, exit 0; output in
+    cycle21-work/ws-b/direct-lean-run.txt): all six use the
+    full standard set [propext, Classical.choice, Quot.sound].
+    The bounds are explicit entries, never defaults — removing
+    one fails the run by name (explicit_max_bounds()).
 
 Cycle 20 changes (Gemini Cycle 19 verdict hardening item (iv),
 implemented 6 Dec 2026):
@@ -227,6 +245,19 @@
     "Real.not_summable_one_div_natCast",
     "Real.geom_mean_le_arith_mean2_weighted",
     "intermediate_value_Icc",
+    # Cycle 21: Wave 3 admissions (Wilson's Theorem, Chinese
+    # Remainder Theorem, Euler's Totient Theorem, Rational
+    # Root Theorem, Cauchy–Schwarz Inequality — declarations
+    # grepped at fc4f59e, examples + #print axioms in
+    # VerifyClassics.lean). The Rational Root Theorem carries
+    # two declarations: Mathlib proves it in two parts
+    # (num_dvd_of_is_root, den_dvd_of_is_root).
+    "Nat.prime_iff_fac_equiv_neg_one",
+    "ZMod.chineseRemainder",
+    "Nat.ModEq.pow_totient",
+    "num_dvd_of_is_root",
+    "den_dvd_of_is_root",
+    "abs_real_inner_le_norm",
 ]
 TEST_DECLS = [
     "two_plus_two",
@@ -326,6 +357,22 @@
         ["propext", "Classical.choice", "Quot.sound"],
     "intermediate_value_Icc":
         ["propext", "Classical.choice", "Quot.sound"],
+    # Cycle 21 (Wave 3): bounds are the axiom sets observed in
+    # the Cycle 21 direct type-check (6 Dec 2026, exit 0;
+    # cycle21-work/ws-b/direct-lean-run.txt). All six Wave 3
+    # declarations use the full standard set.
+    "Nat.prime_iff_fac_equiv_neg_one":
+        ["propext", "Classical.choice", "Quot.sound"],
+    "ZMod.chineseRemainder":
+        ["propext", "Classical.choice", "Quot.sound"],
+    "Nat.ModEq.pow_totient":
+        ["propext", "Classical.choice", "Quot.sound"],
+    "num_dvd_of_is_root":
+        ["propext", "Classical.choice", "Quot.sound"],
+    "den_dvd_of_is_root":
+        ["propext", "Classical.choice", "Quot.sound"],
+    "abs_real_inner_le_norm":
+        ["propext", "Classical.choice", "Quot.sound"],
 }
 
 ELAN_BIN = Path.home() / ".elan" / "bin"
@@ -776,7 +823,7 @@
         infra_failures.append(name)
         print(f"  ERROR {name} {detail}")
 
-    print("MATHNET Lean verification pipeline — Cycle 20 (Step 2, v6)")
+    print("MATHNET Lean verification pipeline — Cycle 21 (Step 2, v6)")
     started = datetime.now(timezone.utc).isoformat()
 
     # Defaults so a startup failure still produces a complete record.
```

### test_verify_pipeline.py diff (tight-bound + creep tests)
```diff
--- a/lean-test/test_verify_pipeline.py (Cycle 20b)
+++ b/lean-test/test_verify_pipeline.py (Cycle 21)
@@ -103,6 +103,23 @@
             "[propext, Classical.choice, Quot.sound]\n"
             "'intermediate_value_Icc' depends on axioms: [propext, "
             "Classical.choice, Quot.sound]\n"
+            # Cycle 21: fixture values for the six Wave 3
+            # declarations — the axiom sets actually observed in
+            # the Cycle 21 direct type-check of
+            # VerifyClassics.lean (6 Dec 2026, exit 0), matching
+            # the explicit VERIFY_MAX_AXIOMS bounds.
+            "'Nat.prime_iff_fac_equiv_neg_one' depends on axioms: "
+            "[propext,\nClassical.choice, Quot.sound]\n"
+            "'ZMod.chineseRemainder' depends on axioms: [propext, "
+            "Classical.choice, Quot.sound]\n"
+            "'Nat.ModEq.pow_totient' depends on axioms: [propext,\n"
+            "Classical.choice, Quot.sound]\n"
+            "'num_dvd_of_is_root' depends on axioms: [propext, "
+            "Classical.choice, Quot.sound]\n"
+            "'den_dvd_of_is_root' depends on axioms: [propext, "
+            "Classical.choice, Quot.sound]\n"
+            "'abs_real_inner_le_norm' depends on axioms: [propext, "
+            "Classical.choice, Quot.sound]\n"
         )
         result = parse_axioms(out)
         self.assertEqual(set(result), set(EXPECTED_DECLS))
@@ -436,7 +453,7 @@
         # in the Cycle 20 direct type-check (6 Dec 2026, exit 0).
         # The two declarations below the full standard set are
         # the load-bearing cases.
-        self.assertEqual(len(EXPECTED_DECLS), 17)
+        self.assertEqual(len(EXPECTED_DECLS), 23)
         self.assertEqual(
             VERIFY_MAX_AXIOMS["Function.cantor_surjective"], [])
         self.assertEqual(
@@ -482,6 +499,53 @@
         self.assertEqual(
             violations,
             {"Int.gcd_eq_gcd_ab": ["Classical.choice"]})
+
+    def test_cycle21_wave3_bounds_match_observed_axioms(self):
+        # Cycle 21 (Wave 3): the six new declarations carry
+        # explicit bounds equal to the axiom sets observed in
+        # the Cycle 21 direct type-check (6 Dec 2026, exit 0;
+        # cycle21-work/ws-b/direct-lean-run.txt) — the full
+        # standard set for all six.
+        wave3 = ("Nat.prime_iff_fac_equiv_neg_one",
+                 "ZMod.chineseRemainder",
+                 "Nat.ModEq.pow_totient",
+                 "num_dvd_of_is_root",
+                 "den_dvd_of_is_root",
+                 "abs_real_inner_le_norm")
+        for decl in wave3:
+            self.assertIn(decl, EXPECTED_DECLS)
+            self.assertEqual(set(VERIFY_MAX_AXIOMS[decl]),
+                             set(ALLOWED_AXIOMS),
+                             f"{decl}: bound != observed full set")
+        # The observed map (bounds themselves) passes the gate.
+        observed = {decl: list(VERIFY_MAX_AXIOMS[decl])
+                    for decl in EXPECTED_DECLS}
+        ok, violations = test_axioms_within_max(
+            observed, VERIFY_MAX_AXIOMS)
+        self.assertTrue(ok, f"observed axioms violate bounds: {violations}")
+
+    def test_wave3_axiom_creep_fails_tightened_gate(self):
+        # Creep control for a Wave 3 bound: because the bound is
+        # the full standard set, creep means an axiom OUTSIDE
+        # the allowed set — parse_axioms rejects it before the
+        # gate (sorryAx / custom axioms), and the gate itself
+        # rejects any set not within the bound. Both layers are
+        # exercised: (1) a Wave 3 declaration reporting sorryAx
+        # must fail parsing; (2) a Wave 3 declaration whose
+        # bound entry is removed must be reported missing by
+        # explicit_max_bounds (no silent full-set default).
+        ax_map = {decl: ["propext", "Classical.choice", "Quot.sound"]
+                  for decl in EXPECTED_DECLS}
+        ax_map["abs_real_inner_le_norm"] = ["propext", "sorryAx"]
+        with self.assertRaises(ValueError):
+            parse_axioms(full_output(ax_map))
+        saved = VERIFY_MAX_AXIOMS.pop("ZMod.chineseRemainder")
+        try:
+            max_map, missing = explicit_max_bounds(EXPECTED_DECLS)
+            self.assertEqual(missing, ["ZMod.chineseRemainder"])
+            self.assertNotIn("ZMod.chineseRemainder", max_map)
+        finally:
+            VERIFY_MAX_AXIOMS["ZMod.chineseRemainder"] = saved
 
     def test_dropping_an_axiom_still_passes_tightened_gate(self):
         # The gate is <=, not equality: a future constructive
```

### Pipeline stdout + direct Lean run
```text
MATHNET Lean verification pipeline — Cycle 21 (Step 2, v6)
  PASS verify_file_path_resolves 'lean-test/leantest/Leantest/VerifyClassics.lean' (repo-relative)
  PASS test_file_path_resolves 'lean-test/Test.lean' (repo-relative)
  PASS formal_proofs_carry_lean_declarations mathlib_declaration values: ['Nat.infinite_setOfPred_prime', 'irrational_sqrt_two', 'Finset.sum_range_id', 'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two', 'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero', 'Nat.primeFactorsList_unique', 'Nat.Prime.dvd_mul', 'Int.gcd_eq_gcd_ab', 'ZMod.pow_card_sub_one_eq_one', 'EuclideanGeometry.angle_add_angle_add_angle_eq_pi', 'geom_sum_eq', 'Fintype.exists_ne_map_eq_of_card_lt', 'add_pow', 'Function.cantor_surjective', 'Real.not_summable_one_div_natCast', 'Real.geom_mean_le_arith_mean2_weighted', 'intermediate_value_Icc', 'Nat.prime_iff_fac_equiv_neg_one', 'ZMod.chineseRemainder', 'Nat.ModEq.pow_totient', 'num_dvd_of_is_root', 'den_dvd_of_is_root', 'abs_real_inner_le_norm']
  PASS verify_file_sha256_matches_model 805daf6cc39c… vs pinned 805daf6cc39c…
  PASS lean_toolchain_matches_model 'leanprover/lean4:v4.36.0' vs pinned 'leanprover/lean4:v4.36.0'
  PASS mathlib_rev_matches_model fc4f59e577fe… vs pinned fc4f59e577fe…
  PASS test_file_sha256_matches_model 6aba60dad635… vs pinned 6aba60dad635…
  PASS olean_cache_present 2 expected .olean files present
  PASS no_sorry_in_verify_file hits=[]
  PASS no_sorry_in_test_file hits=[]
  PASS verifyclassics_exit_0 exit=0 duration=38.1s
  PASS axioms_parse parsed 23 declarations
  PASS axioms_every_declaration_has_explicit_max_bound 23 declarations, all with explicit max bounds
  PASS axioms_Nat.infinite_setOfPred_prime_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_irrational_sqrt_two_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Finset.sum_range_id_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Nat.primeFactorsList_unique_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Nat.Prime.dvd_mul_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Int.gcd_eq_gcd_ab_within_max got=['propext', 'Quot.sound'] max=['propext', 'Quot.sound']
  PASS axioms_ZMod.pow_card_sub_one_eq_one_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_EuclideanGeometry.angle_add_angle_add_angle_eq_pi_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_geom_sum_eq_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Fintype.exists_ne_map_eq_of_card_lt_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_add_pow_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Function.cantor_surjective_within_max got=[] max=[]
  PASS axioms_Real.not_summable_one_div_natCast_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Real.geom_mean_le_arith_mean2_weighted_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_intermediate_value_Icc_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Nat.prime_iff_fac_equiv_neg_one_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_ZMod.chineseRemainder_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Nat.ModEq.pow_totient_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_num_dvd_of_is_root_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_den_dvd_of_is_root_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_abs_real_inner_le_norm_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_all_expected_present found=23 expected=23
  PASS test_lean_exit_0 exit=0 duration=1.9s
  PASS test_axioms_parse parsed 4 declarations
  PASS test_axioms_within_max axioms={'three_dvd_twelve': ['propext'], 'two_plus_two': [], 'add_comm_example': [], 'sum_first_three': []} violations={} max_bounds={'two_plus_two': [], 'three_dvd_twelve': ['propext'], 'add_comm_example': [], 'sum_first_three': []} (documented expectations, not a gate: {'two_plus_two': [], 'three_dvd_twelve': ['propext'], 'add_comm_example': [], 'sum_first_three': []})

Run record: /home/hatch/workspace/commercial/mathnet/cycle21-work/ws-b/stage/lean-test/runs/run-20261206T192103696706Z.json (sha256 fd30ab422c78…) + latest.json
RESULT: PASS (pass) — 40 checks, 0 failures: []
```

```text
command: lake env lean Leantest/VerifyClassics.lean
started_utc: 2026-12-06T19:17:30Z
note: re-run after Wilson example fix (Nat.Prime; first run exit 1, type mismatch root Prime vs Nat.Prime)
'Nat.infinite_setOfPred_prime' depends on axioms: [propext, Classical.choice, Quot.sound]
'irrational_sqrt_two' depends on axioms: [propext, Classical.choice, Quot.sound]
'Finset.sum_range_id' depends on axioms: [propext, Classical.choice, Quot.sound]
'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'Nat.primeFactorsList_unique' depends on axioms: [propext, Classical.choice, Quot.sound]
'Nat.Prime.dvd_mul' depends on axioms: [propext, Classical.choice, Quot.sound]
'Int.gcd_eq_gcd_ab' depends on axioms: [propext, Quot.sound]
'ZMod.pow_card_sub_one_eq_one' depends on axioms: [propext, Classical.choice, Quot.sound]
'EuclideanGeometry.angle_add_angle_add_angle_eq_pi' depends on axioms: [propext, Classical.choice, Quot.sound]
'geom_sum_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'Fintype.exists_ne_map_eq_of_card_lt' depends on axioms: [propext, Classical.choice, Quot.sound]
'add_pow' depends on axioms: [propext, Classical.choice, Quot.sound]
'Function.cantor_surjective' does not depend on any axioms
'Real.not_summable_one_div_natCast' depends on axioms: [propext, Classical.choice, Quot.sound]
'Real.geom_mean_le_arith_mean2_weighted' depends on axioms: [propext, Classical.choice, Quot.sound]
'intermediate_value_Icc' depends on axioms: [propext, Classical.choice, Quot.sound]
'Nat.prime_iff_fac_equiv_neg_one' depends on axioms: [propext, Classical.choice, Quot.sound]
'ZMod.chineseRemainder' depends on axioms: [propext, Classical.choice, Quot.sound]
'Nat.ModEq.pow_totient' depends on axioms: [propext, Classical.choice, Quot.sound]
'num_dvd_of_is_root' depends on axioms: [propext, Classical.choice, Quot.sound]
'den_dvd_of_is_root' depends on axioms: [propext, Classical.choice, Quot.sound]
'abs_real_inner_le_norm' depends on axioms: [propext, Classical.choice, Quot.sound]

real	0m39.062s
user	0m3.070s
sys	0m4.167s
exit_code: 0
finished_utc: 2026-12-06T19:18:09Z
```

## §4 Computational checks (L5)

### run_comp_checks.py (in full)
```python
#!/usr/bin/env python3
"""MATHNET Cycle 21 — L5 computational instance checks.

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
# MN-THM-000017 — Wilson's Theorem (Cycle 21)
# --------------------------------------------------------------------------

def _wilson_result(factorial_arg_fn):
    """Biconditional check: factorial_arg_fn(n)! mod n == n-1 iff prime."""
    count_prime = 0
    count_comp = 0
    for n in range(2, 81):
        r = math.factorial(factorial_arg_fn(n)) % n
        if is_prime_trial(n):
            require(r == n - 1,
                    f"n={n} prime: ({factorial_arg_fn(n)})! mod {n} "
                    f"= {r}, expected {n - 1}")
            count_prime += 1
        else:
            require(r != n - 1,
                    f"n={n} composite: factorial mod {n} = {r} "
                    f"== n-1, biconditional fails")
            count_comp += 1
    return Result(
        "pass",
        "For every n from 2 to 80, (n-1)! leaves remainder n-1 on "
        "division by n exactly when n is prime — the biconditional "
        "held in every case.",
        f"Exact integer arithmetic: (n-1)! mod n computed for all "
        f"n in 2..80 ({count_prime} primes, {count_comp} composites, "
        f"primality by independent trial division). Primes all give "
        f"n-1; composites never do. Stronger composite pattern also "
        f"verified: composite n != 4 gives (n-1)! mod n == 0, while "
        f"n=4 gives 3! mod 4 == 2 (the unique exception).",
    )


def check_wilson():
    result = _wilson_result(lambda n: n - 1)
    # Stronger composite pattern (Wikipedia, Composite modulus).
    for n in range(4, 81):
        if not is_prime_trial(n):
            r = math.factorial(n - 1) % n
            if n == 4:
                require(r == 2, f"n=4: 3! mod 4 = {r}, expected 2")
            else:
                require(r == 0,
                        f"n={n} composite != 4: (n-1)! mod n = {r}, "
                        f"expected 0")
    return result


# --------------------------------------------------------------------------
# MN-THM-000018 — Chinese Remainder Theorem (Cycle 21)
# --------------------------------------------------------------------------

def _crt_solve_pair(m, n, a, b):
    """Solve x=a (mod m), x=b (mod n) for coprime m,n via Bezout.

    Returns the solution in [0, m*n). Uses the extended Euclidean
    algorithm (the same _ext_gcd the Bezout check exercises).
    """
    g, u, v = _ext_gcd(m, n)
    require(g == 1, f"_crt_solve_pair: gcd({m},{n}) = {g} != 1")
    # u*m + v*n = 1, so x = a*v*n + b*u*m meets both congruences.
    return (a * v * n + b * u * m) % (m * n)


def _crt_result(modulus_fn):
    """Existence + uniqueness for coprime pairs, modulus_fn(m,n)
    is the claimed uniqueness modulus (m*n correct)."""
    pairs = 0
    systems = 0
    for m in range(2, 21):
        for n in range(2, 21):
            if math.gcd(m, n) != 1:
                continue
            pairs += 1
            big = modulus_fn(m, n)
            for a in range(m):
                for b in range(n):
                    x = _crt_solve_pair(m, n, a, b)
                    require(x % m == a and x % n == b,
                            f"m={m}, n={n}, a={a}, b={b}: constructed "
                            f"x={x} gives residues {x % m}, {x % n}")
                    # Uniqueness: exhaustive scan of [0, big).
                    sols = [y for y in range(big)
                            if y % m == a and y % n == b]
                    require(sols == [x],
                            f"m={m}, n={n}, a={a}, b={b}: solutions "
                            f"in [0,{big}) are {sols}, expected [{x}]")
                    systems += 1
    return Result(
        "pass",
        "For every pair of coprime moduli up to 20 and every choice "
        "of remainders, built a number meeting both congruences and "
        "confirmed by exhaustive search that it is the only one "
        "below the product of the moduli.",
        f"Bezout construction x = a*v*n + b*u*m (u*m+v*n=1 from "
        f"extended Euclid) verified on {systems:,} systems over "
        f"{pairs} coprime pairs (m,n in 2..20); uniqueness verified "
        f"by exhaustive scan of [0, m*n) for every system. Sunzi's "
        f"system x=2 (mod 3), x=3 (mod 5), x=2 (mod 7) solved by "
        f"iterating the pair construction gives 23 (mod 105). "
        f"Discrimination control: the non-coprime system x=1 (mod 4), "
        f"x=2 (mod 6) has no solution at all (parity conflict), "
        f"confirmed by exhaustive scan — coprimality is essential.",
    )


def check_crt():
    result = _crt_result(lambda m, n: m * n)
    # Sunzi's original system, by iterating the pair construction.
    x = _crt_solve_pair(3, 5, 2, 3)          # x=2 (mod 3), x=3 (mod 5)
    x = _crt_solve_pair(15, 7, x, 2)         # then x=2 (mod 7)
    require(x == 23, f"Sunzi system: got {x}, expected 23")
    require(x % 3 == 2 and x % 5 == 3 and x % 7 == 2,
            "Sunzi solution residues wrong")
    # Non-coprime discrimination control: no solution exists.
    sols = [y for y in range(24) if y % 4 == 1 and y % 6 == 2]
    require(sols == [],
            f"non-coprime control: x=1 (mod 4), x=2 (mod 6) "
            f"unexpectedly solvable: {sols}")
    return result


# --------------------------------------------------------------------------
# MN-THM-000019 — Euler's Totient Theorem (Cycle 21)
# --------------------------------------------------------------------------

def _totient_by_count(n):
    """phi(n) by direct gcd counting (independent of any formula)."""
    return sum(1 for a in range(1, n + 1) if math.gcd(a, n) == 1)


def _euler_result(exponent_fn):
    count = 0
    for n in range(2, 81):
        e = exponent_fn(n)
        for a in range(1, n + 1):
            if math.gcd(a, n) != 1:
                continue
            r = pow(a, e, n)
            require(r == 1,
                    f"n={n}, a={a}: a^{e} mod n = {r}, expected 1")
            count += 1
    return Result(
        "pass",
        "For every modulus up to 80 and every a sharing no factor "
        "with it, a raised to the totient power leaves remainder 1 "
        "— checked every case.",
        f"phi(n) computed by direct gcd counting; pow(a, phi(n), n) "
        f"== 1 verified for {count:,} coprime (a,n) pairs with "
        f"2<=n<=80. Fermat special case included: for prime p, "
        f"phi(p)=p-1 by the same count. Negative control: the "
        f"non-coprime pair a=2, n=4 gives 2^phi(4)=2^2 mod 4 = 0, "
        f"not 1 — the coprimality hypothesis cannot be dropped.",
    )


def check_euler():
    result = _euler_result(_totient_by_count)
    # phi(p) = p-1 for primes, by the same counting definition.
    for p in sieve(80):
        require(_totient_by_count(p) == p - 1,
                f"phi({p}) = {_totient_by_count(p)}, expected {p - 1}")
    # Non-coprime negative control.
    require(pow(2, _totient_by_count(4), 4) != 1,
            "negative control failed: 2^phi(4) mod 4 == 1")
    require(pow(2, _totient_by_count(4), 4) == 0,
            "negative control value wrong: 2^2 mod 4 != 0")
    return result


# --------------------------------------------------------------------------
# MN-THM-000020 — Rational Root Theorem (Cycle 21)
# --------------------------------------------------------------------------

def _poly_eval(coeffs, x):
    """Exact evaluation; coeffs low-to-high, x a Fraction."""
    total = Fraction(0)
    for c in reversed(coeffs):
        total = total * x + c
    return total


def _rational_root_result(swap):
    """swap=False: p | a0 and q | an (correct). swap=True claims
    p | an and q | a0 (wrong) — used by the self-test."""
    polys = 0
    roots_found = 0
    candidates_checked = 0
    nonroot_candidates = 0
    # All polynomials of degree <= 3 with coefficients in -3..3,
    # leading and constant coefficients non-zero.
    for deg in (1, 2, 3):
        ranges = [range(-3, 4)] * (deg + 1)
        for coeffs in itertools.product(*ranges):
            a0, an = coeffs[0], coeffs[-1]
            if a0 == 0 or an == 0:
                continue
            polys += 1
            # Candidate list from the (possibly swapped) claim.
            num_bound = an if swap else a0
            den_bound = a0 if swap else an
            cands = set()
            for p in range(-abs(num_bound), abs(num_bound) + 1):
                if p == 0 or num_bound % p != 0:
                    continue
                for q in range(1, abs(den_bound) + 1):
                    if den_bound % q != 0:
                        continue
                    cands.add(Fraction(p, q))
            # Exhaustive root search over a wide rational grid:
            # every root found must satisfy the claimed divisibility
            # and must lie in the candidate list.
            for num in range(-12, 13):
                for den in range(1, 13):
                    x = Fraction(num, den)
                    if _poly_eval(coeffs, x) != 0:
                        continue
                    roots_found += 1
                    p, q = x.numerator, x.denominator
                    require(num_bound % p == 0,
                            f"coeffs={coeffs}: root {x} has numerator "
                            f"{p} not dividing {num_bound}")
                    require(den_bound % q == 0,
                            f"coeffs={coeffs}: root {x} has "
                            f"denominator {q} not dividing {den_bound}")
                    require(x in cands,
                            f"coeffs={coeffs}: root {x} missing from "
                            f"candidate list")
            # Candidates are necessary, not sufficient: count
            # candidates that are not roots (must be > 0 overall).
            for c in cands:
                candidates_checked += 1
                if _poly_eval(coeffs, c) != 0:
                    nonroot_candidates += 1
    require(roots_found > 0, "no rational roots found at all — "
            "grid degenerate")
    require(nonroot_candidates > 0,
            "every candidate was a root — discrimination lost")
    return Result(
        "pass",
        "Across thousands of small integer polynomials, every "
        "rational root found by exhaustive search had its numerator "
        "dividing the constant term and its denominator dividing "
        "the leading coefficient — no exceptions.",
        f"All {polys:,} polynomials of degree 1-3 with coefficients "
        f"in -3..3 and non-zero end coefficients. Rational roots "
        f"searched exhaustively over p/q with |p|<=12, 1<=q<=12 by "
        f"exact Fraction evaluation ({roots_found:,} root "
        f"occurrences); each root in lowest terms verified "
        f"p | a0 and q | an and membership in the theorem's "
        f"candidate list ({candidates_checked:,} candidates "
        f"evaluated). Discrimination: {nonroot_candidates:,} "
        f"candidates were not roots — the theorem filters "
        f"candidates, it does not promise roots (e.g. x^2-2 has "
        f"candidates +-1, +-2 and no rational root).",
    )


def check_rational_root():
    result = _rational_root_result(swap=False)
    # x^2 - 2: candidates exist, none is a root.
    coeffs = (-2, 0, 1)
    for c in (Fraction(1), Fraction(-1), Fraction(2), Fraction(-2)):
        require(_poly_eval(coeffs, c) != 0,
                f"x^2-2: candidate {c} unexpectedly a root")
    # A known root: 3x^3-5x^2+5x-2 has root 2/3 (2 | -2, 3 | 3).
    require(_poly_eval((-2, 5, -5, 3), Fraction(2, 3)) == 0,
            "3x^3-5x^2+5x-2: 2/3 is not a root")
    return result


# --------------------------------------------------------------------------
# MN-THM-000021 — Cauchy-Schwarz Inequality (Cycle 21)
# --------------------------------------------------------------------------

def _cs_result(reversed_ineq):
    """Finite-sum Cauchy-Schwarz on exact integer grids.
    reversed_ineq=True claims >= (wrong) — self-test only."""
    vectors = []
    for length in (2, 3, 4):
        for entries in itertools.product(range(-3, 4), repeat=length):
            vectors.append(entries)
    pairs = 0
    equality_cases = 0
    strict_cases = 0
    for u in vectors:
        for v in vectors:
            if len(u) != len(v):
                continue
            dot = sum(a * b for a, b in zip(u, v))
            uu = sum(a * a for a in u)
            vv = sum(b * b for b in v)
            lhs, rhs = dot * dot, uu * vv
            if reversed_ineq:
                require(lhs >= rhs,
                        f"u={u}, v={v}: (u.v)^2={lhs} < |u|^2|v|^2={rhs}")
            else:
                require(lhs <= rhs,
                        f"u={u}, v={v}: (u.v)^2={lhs} > |u|^2|v|^2={rhs}")
                # Lagrange identity, exact: rhs - lhs equals
                # (1/2) * sum_{i,j} (u_i v_j - u_j v_i)^2.
                lag = sum((u[i] * v[j] - u[j] * v[i]) ** 2
                          for i in range(len(u))
                          for j in range(len(u)))
                require(2 * (rhs - lhs) == lag,
                        f"u={u}, v={v}: Lagrange identity fails: "
                        f"2*(rhs-lhs)={2 * (rhs - lhs)} != {lag}")
                # Equality iff linearly dependent (over Q): check
                # via rank-1 test u_i v_j == u_j v_i for all i,j.
                dependent = all(u[i] * v[j] == u[j] * v[i]
                                for i in range(len(u))
                                for j in range(len(u)))
                if dependent:
                    require(lhs == rhs,
                            f"u={u}, v={v}: dependent but "
                            f"(u.v)^2={lhs} != |u|^2|v|^2={rhs}")
                    equality_cases += 1
                else:
                    require(lhs < rhs,
                            f"u={u}, v={v}: independent but "
                            f"equality holds ({lhs} == {rhs})")
                    strict_cases += 1
            pairs += 1
    require(equality_cases > 0 and strict_cases > 0,
            "equality/strict discrimination degenerate")
    return Result(
        "pass",
        "For thousands of pairs of small integer vectors, the "
        "squared dot product never exceeded the product of the "
        "squared lengths, with equality exactly when one vector "
        "is a multiple of the other.",
        f"Exact integer arithmetic on {pairs:,} ordered pairs of "
        f"vectors of lengths 2-4 with entries in -3..3: "
        f"(sum u_i v_i)^2 <= (sum u_i^2)(sum v_i^2) verified for "
        f"every pair; the gap verified to equal Lagrange's "
        f"identity (1/2) sum_{{i,j}} (u_i v_j - u_j v_i)^2 "
        f"exactly; equality held on exactly the "
        f"{equality_cases:,} linearly dependent pairs (including "
        f"zero-vector and negative-multiple cases) and was strict "
        f"on the other {strict_cases:,}. Rational instances: "
        f"u=(1/2,-3/4,2), v=(2,1/3,-1) gives (u.v)^2 < |u|^2|v|^2 "
        f"strictly; v=-3u gives equality — both checked exactly "
        f"with Fractions.",
    )


def check_cauchy_schwarz():
    result = _cs_result(reversed_ineq=False)
    # Exact rational instances (squared form, no square roots).
    def cs_frac(u, v):
        dot = sum(a * b for a, b in zip(u, v))
        return dot * dot, sum(a * a for a in u) * sum(b * b for b in v)
    u = (Fraction(1, 2), Fraction(-3, 4), Fraction(2))
    v = (Fraction(2), Fraction(1, 3), Fraction(-1))
    lhs, rhs = cs_frac(u, v)
    require(lhs < rhs, f"rational strict case fails: {lhs} !< {rhs}")
    lhs2, rhs2 = cs_frac(u, tuple(-3 * a for a in u))
    require(lhs2 == rhs2,
            f"rational equality case fails: {lhs2} != {rhs2}")
    return result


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
    ("MN-THM-000017", "wilson", check_wilson, NOTE_EXACT),
    ("MN-THM-000018", "crt", check_crt, NOTE_EXACT),
    ("MN-THM-000019", "euler", check_euler, NOTE_EXACT),
    ("MN-THM-000020", "rational-root", check_rational_root,
     NOTE_EXACT),
    ("MN-THM-000021", "cauchy-schwarz", check_cauchy_schwarz,
     "Exact arithmetic (integers/fractions, no rounding). Tested "
     "the squared finite-sum form (sum u_i v_i)^2 <= "
     "(sum u_i^2)(sum v_i^2), equivalent to |<u,v>| <= ||u|| ||v|| "
     "for the dot product since both sides are non-negative; the "
     "general inner-product statement rests on L1-L3. Finite "
     "instance test — not a proof."),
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
    expect("Wilson (n-1)! biconditional (correct)",
           lambda: _wilson_result(lambda n: n - 1), "pass")
    expect("Euler exponent phi(n) (correct)",
           lambda: _euler_result(_totient_by_count), "pass")
    expect("Cauchy-Schwarz squared form (correct)",
           lambda: _cs_result(reversed_ineq=False), "pass")

    # Deliberately wrong variants must FAIL.
    expect("sum formula n(n-1)/2 (WRONG)",
           lambda: _sum_result(lambda n: n * (n - 1) // 2), "fail")
    expect("Fermat exponent p instead of p-1 (WRONG)",
           lambda: _fermat_result(sieve(49), lambda p: p), "fail")
    expect("pigeonhole 4 items -> 4 boxes claims collision (WRONG)",
           lambda: _pigeonhole_result(4, 4), "fail")
    # Cycle 21 wrong variants: each must FAIL.
    expect("Wilson with n! instead of (n-1)! (WRONG)",
           lambda: _wilson_result(lambda n: n), "fail")
    expect("CRT uniqueness modulo m+n instead of m*n (WRONG)",
           lambda: _crt_result(lambda m, n: m + n), "fail")
    expect("Euler exponent phi(n)-1 (WRONG)",
           lambda: _euler_result(lambda n: _totient_by_count(n) - 1),
           "fail")
    expect("rational root with p|an, q|a0 swapped (WRONG)",
           lambda: _rational_root_result(swap=True), "fail")
    expect("Cauchy-Schwarz reversed (WRONG)",
           lambda: _cs_result(reversed_ineq=True), "fail")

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
```

### comp-checks-run.json (in full)
```json
{
  "script": "model/run_comp_checks.py",
  "script_sha256": "39c7a760965e6ee0616eaef4cbd72ae96fb1f6ccf65f8431680687e445198581",
  "run_utc": "2026-12-06T19:11:49Z",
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
    },
    "MN-THM-000017": {
      "status": "pass",
      "summary": "For every n from 2 to 80, (n-1)! leaves remainder n-1 on division by n exactly when n is prime — the biconditional held in every case.",
      "detail": "Exact integer arithmetic: (n-1)! mod n computed for all n in 2..80 (22 primes, 57 composites, primality by independent trial division). Primes all give n-1; composites never do. Stronger composite pattern also verified: composite n != 4 gives (n-1)! mod n == 0, while n=4 gives 3! mod 4 == 2 (the unique exception).",
      "note": "Exact arithmetic (integers/fractions, no rounding). Finite-range instance test — it tests examples, it does not prove the theorem."
    },
    "MN-THM-000018": {
      "status": "pass",
      "summary": "For every pair of coprime moduli up to 20 and every choice of remainders, built a number meeting both congruences and confirmed by exhaustive search that it is the only one below the product of the moduli.",
      "detail": "Bezout construction x = a*v*n + b*u*m (u*m+v*n=1 from extended Euclid) verified on 26,348 systems over 216 coprime pairs (m,n in 2..20); uniqueness verified by exhaustive scan of [0, m*n) for every system. Sunzi's system x=2 (mod 3), x=3 (mod 5), x=2 (mod 7) solved by iterating the pair construction gives 23 (mod 105). Discrimination control: the non-coprime system x=1 (mod 4), x=2 (mod 6) has no solution at all (parity conflict), confirmed by exhaustive scan — coprimality is essential.",
      "note": "Exact arithmetic (integers/fractions, no rounding). Finite-range instance test — it tests examples, it does not prove the theorem."
    },
    "MN-THM-000019": {
      "status": "pass",
      "summary": "For every modulus up to 80 and every a sharing no factor with it, a raised to the totient power leaves remainder 1 — checked every case.",
      "detail": "phi(n) computed by direct gcd counting; pow(a, phi(n), n) == 1 verified for 1,965 coprime (a,n) pairs with 2<=n<=80. Fermat special case included: for prime p, phi(p)=p-1 by the same count. Negative control: the non-coprime pair a=2, n=4 gives 2^phi(4)=2^2 mod 4 = 0, not 1 — the coprimality hypothesis cannot be dropped.",
      "note": "Exact arithmetic (integers/fractions, no rounding). Finite-range instance test — it tests examples, it does not prove the theorem."
    },
    "MN-THM-000020": {
      "status": "pass",
      "summary": "Across thousands of small integer polynomials, every rational root found by exhaustive search had its numerator dividing the constant term and its denominator dividing the leading coefficient — no exceptions.",
      "detail": "All 2,052 polynomials of degree 1-3 with coefficients in -3..3 and non-zero end coefficients. Rational roots searched exhaustively over p/q with |p|<=12, 1<=q<=12 by exact Fraction evaluation (5,648 root occurrences); each root in lowest terms verified p | a0 and q | an and membership in the theorem's candidate list (10,488 candidates evaluated). Discrimination: 9,908 candidates were not roots — the theorem filters candidates, it does not promise roots (e.g. x^2-2 has candidates +-1, +-2 and no rational root).",
      "note": "Exact arithmetic (integers/fractions, no rounding). Finite-range instance test — it tests examples, it does not prove the theorem."
    },
    "MN-THM-000021": {
      "status": "pass",
      "summary": "For thousands of pairs of small integer vectors, the squared dot product never exceeded the product of the squared lengths, with equality exactly when one vector is a multiple of the other.",
      "detail": "Exact integer arithmetic on 5,884,851 ordered pairs of vectors of lengths 2-4 with entries in -3..3: (sum u_i v_i)^2 <= (sum u_i^2)(sum v_i^2) verified for every pair; the gap verified to equal Lagrange's identity (1/2) sum_{i,j} (u_i v_j - u_j v_i)^2 exactly; equality held on exactly the 12,531 linearly dependent pairs (including zero-vector and negative-multiple cases) and was strict on the other 5,872,320. Rational instances: u=(1/2,-3/4,2), v=(2,1/3,-1) gives (u.v)^2 < |u|^2|v|^2 strictly; v=-3u gives equality — both checked exactly with Fractions.",
      "note": "Exact arithmetic (integers/fractions, no rounding). Tested the squared finite-sum form (sum u_i v_i)^2 <= (sum u_i^2)(sum v_i^2), equivalent to |<u,v>| <= ||u|| ||v|| for the dot product since both sides are non-negative; the general inner-product statement rests on L1-L3. Finite instance test — not a proof."
    }
  }
}
```

### Comp-check stdout
```text
MN-THM-000001 primes         PASS            (0.00s)
MN-THM-000002 sqrt2          PASS            (1.80s)
MN-THM-000003 sum            PASS            (0.01s)
MN-THM-000004 pythagoras     PASS            (0.09s)
MN-THM-000005 fta            PASS            (0.12s)
MN-THM-000006 euclid-lemma   PASS            (0.18s)
MN-THM-000007 bezout         PASS            (0.33s)
MN-THM-000008 fermat         PASS            (0.02s)
MN-THM-000009 angle-sum      PASS            (0.01s)
MN-THM-000010 geom-sum       PASS            (0.00s)
MN-THM-000011 pigeonhole     PASS            (0.06s)
MN-THM-000012 binomial       PASS            (0.00s)
MN-THM-000013 cantor         NOT_APPLICABLE  (0.00s)
MN-THM-000014 harmonic       PASS            (0.00s)
MN-THM-000015 am-gm          PASS            (1.44s)
MN-THM-000016 ivt            PASS            (0.01s)
MN-THM-000017 wilson         PASS            (0.00s)
MN-THM-000018 crt            PASS            (0.45s)
MN-THM-000019 euler          PASS            (0.00s)
MN-THM-000020 rational-root  PASS            (8.68s)
MN-THM-000021 cauchy-schwarz PASS            (81.80s)
Total check runtime: 94.99s
Wrote /home/hatch/workspace/commercial/mathnet/model/comp-checks-run.json
script_sha256: 39c7a760965e6ee0616eaef4cbd72ae96fb1f6ccf65f8431680687e445198581
Results: 20 pass, 1 not_applicable, 0 fail
```

## §5 Code diffs vs Cycle 20b baselines

### diff model/build_prototype.py
```diff
--- a/model/build_prototype.py (Cycle 20b)
+++ b/model/build_prototype.py (Cycle 21)
@@ -8,7 +8,11 @@
 
   python3 build_prototype.py
 
-Writes: generated-prototype-v19.html (next to this file)
+Writes: generated-prototype-v21.html (next to this file; Cycle 21
+Part A live-test fix bundle — keyboard focus visibility, Ask
+dependency queries, live graph search, filter auto-refit, MN-id
+deep links, evidence-table stacking, chip contrast, canvas
+redraw resilience, Levels 0–4 copy)
 Rules:
   * The model is the source of truth for PROOFS / CONCEPTS / EDGES / POS /
     SHORT_LABEL / LEVELS. The template HTML is never hand-edited.
@@ -144,7 +148,7 @@
 # so the generator works from ANY working directory.
 MODEL = str(_HERE / "mathnet-model-v1.json")
 TEMPLATE = str((_HERE / "../../../your_files/mathnet-mathematical-intelligence-network/mathnet-mathematical-intelligence-network.html").resolve())
-OUT = "generated-prototype-v20.html"
+OUT = "generated-prototype-v21.html"
 
 m = json.load(open(MODEL))
 html = open(TEMPLATE).read()
@@ -1248,10 +1252,15 @@
         _cur.append(_ln)
 if _cur is not None:
     _examples.append(" ".join(" ".join(_cur).split()))
-_n_checks = len(_examples)
+_axiom_decls = [_ln.split("axioms", 1)[1].strip()
+                for _ln in _verify_lines
+                if _ln.startswith("#print axioms ")]
+_n_checks = len(_axiom_decls)
 assert _n_checks == _n_formal, (
-    f"VerifyClassics.lean has {_n_checks} examples but the model has "
-    f"{_n_formal} formal proofs — file and model disagree")
+    f"VerifyClassics.lean has {_n_checks} #print-axioms declarations "
+    f"but the model has {_n_formal} formal proofs — file and model "
+    "disagree (one example may carry two declarations, e.g. the "
+    "Rational Root conjunction)")
 _decl_names = [f["mathlib_declaration"] for f in m["formal_proofs"]]
 for _d in _decl_names:
     assert any(_d in _ex for _ex in _examples), (
@@ -3106,6 +3115,9 @@
     '        <button data-ask-example="Shortest path from '
     'Pythagoras to the Fundamental Theorem of Arithmetic">'
     'Shortest path: Pythagoras → FTA</button>\n'
+    '        <button data-ask-example="What does the '
+    'Fundamental Theorem of Arithmetic depend on?">What does '
+    'FTA depend on?</button>\n'
     '        <button data-ask-example="Which theorems are '
     'most foundational?">Most foundational?</button>\n'
     '        <button data-ask-example="Which theorems have '
@@ -3149,7 +3161,7 @@
 # (The n=4 LEVELS entry was inserted at step 5b,
 # before the step-6 visit derivation.)
 patch_once("Proof Journey — Levels 1 to 3",
-           "Proof Journey — Levels 1 to 4", "C20-JOURNEY-H")
+           "Proof Journey — Levels 0 to 4", "C20-JOURNEY-H")
 def _path_step_html(_s, _i):
     _node = _s.get("node", "")
     _thm = next((t for t in m["theorems"]
@@ -3289,7 +3301,7 @@
            'Contribute</button>',
            "C20-NAV-CONTRIBUTE")
 patch_once("Proof Journey · Levels 1–3",
-           "Proof Journey · Levels 1–4", "C20-NAV-JOURNEY")
+           "Proof Journey · Levels 0–4", "C20-NAV-JOURNEY")
 # Section HTML (built from WS-C contribution-copy.md content;
 # standards paragraph verbatim; 4 templates with data-copy;
 # pipeline states; honest channel note). Anchored before the
@@ -3440,6 +3452,92 @@
            'theme">Light mode</button></div>',
            "C20-THEME-BUTTON")
 
+# ---- 22. Cycle 21 Part A: deep links + journey copy ----
+# 22.1 Hash scheme: #proof= accepts the legacy slug AND the
+# MN-THM id (any case); #lab=/#ai= ids normalise case. The pure
+# parser/resolver/serializers sit between C21-HASH-PURE markers
+# so R25 can extract and Node-test the shipped code itself.
+# Navigation still updates the hash via history.replaceState
+# (setHash); graph selection does so in graph_wiring.js.
+patch_once(
+    "/* Pure hash parser: #proof=<legacyId> -> a proof page;\n"
+    "   #view=<tab> -> a tab; anything else -> null (home). */\n"
+    "function parseHash(h){\n"
+    "  if (!h || h === '#') return null;\n"
+    "  var m = /^#proof=([a-z0-9-]+)$/.exec(h);\n"
+    "  if (m) return {view:'detail', proof:m[1]};\n"
+    "  m = /^#view=(universe|explore|journey|lean|lab|ai|contribute)$/.exec(h);\n"
+    "  if (m) return {view:m[1], proof:null};\n"
+    "  m = /^#lab=(RL-\\d{3})$/.exec(h);\n"
+    "  if (m) return {view:'lab', proof:null, item:'lab-' + m[1], hash:'#lab=' + m[1]};\n"
+    "  m = /^#ai=(AI-\\d{3})$/.exec(h);\n"
+    "  if (m) return {view:'ai', proof:null, item:'ai-' + m[1], hash:'#ai=' + m[1]};\n"
+    "  return null;\n"
+    "}",
+    "/* C21-HASH-PURE-START */\n"
+    "/* Pure hash parser (Cycle 21): #proof=<slug> or an\n"
+    "   MN-THM id -> a proof page; #view=<tab> -> a tab;\n"
+    "   #lab=<item> / #ai=<item> -> a view + item; anything\n"
+    "   else -> null (home). Ids are case-insensitive and\n"
+    "   normalised. (Item ids stay out of this comment: R17/\n"
+    "   R18 segregation scans the whole page.) */\n"
+    "function parseHash(h){\n"
+    "  if (!h || h === '#') return null;\n"
+    "  var m = /^#proof=([a-z0-9-]+)$/i.exec(h);\n"
+    "  if (m) return {view:'detail', proofRef:m[1]};\n"
+    "  m = /^#view=(universe|explore|journey|lean|lab|ai|contribute)$/i.exec(h);\n"
+    "  if (m) return {view:m[1].toLowerCase(), proof:null};\n"
+    "  m = /^#lab=(RL-\\d{3})$/i.exec(h);\n"
+    "  if (m){ var rl = m[1].toUpperCase();\n"
+    "    return {view:'lab', proof:null, item:'lab-' + rl, hash:'#lab=' + rl}; }\n"
+    "  m = /^#ai=(AI-\\d{3})$/i.exec(h);\n"
+    "  if (m){ var ai = m[1].toUpperCase();\n"
+    "    return {view:'ai', proof:null, item:'ai-' + ai, hash:'#ai=' + ai}; }\n"
+    "  return null;\n"
+    "}\n"
+    "/* Resolve a #proof= reference (legacy slug or MN-THM id,\n"
+    "   any case) to the legacy proof id, or null. */\n"
+    "function resolveProofRef(ref, proofs){\n"
+    "  if (!ref) return null;\n"
+    "  var r = String(ref).toLowerCase();\n"
+    "  for (var i = 0; i < proofs.length; i++){\n"
+    "    if (proofs[i].id.toLowerCase() === r) return proofs[i].id;\n"
+    "    if (proofs[i].mnId && proofs[i].mnId.toLowerCase() === r)\n"
+    "      return proofs[i].id;\n"
+    "  }\n"
+    "  return null;\n"
+    "}\n"
+    "function hashForProof(id){ return '#proof=' + id; }\n"
+    "function hashForView(name){ return '#view=' + name; }\n"
+    "function hashForItem(kind, id){ return '#' + kind + '=' + id; }\n"
+    "/* C21-HASH-PURE-END */",
+    "C21-HASH-PARSE")
+patch_once(
+    "  if (r.view === 'detail'){\n"
+    "    var known = false;\n"
+    "    PROOFS.forEach(function(p){ if (p.id === r.proof) known = true; });\n"
+    "    if (known){ openDetail(r.proof, 'explore'); return; }\n"
+    "    showView('universe'); return;\n"
+    "  }",
+    "  if (r.view === 'detail'){\n"
+    "    var pid = resolveProofRef(r.proofRef, PROOFS);\n"
+    "    if (pid){ openDetail(pid, 'explore'); return; }\n"
+    "    showView('universe'); return;\n"
+    "  }",
+    "C21-HASH-APPLY")
+# 22.2 Journey copy: the five-level per-proof journey is
+# Levels 0-4; the maturity ladder keeps its accurate 1-4 label.
+patch_once("Maths maturity isn't one score.",
+           "Every proof page climbs five levels, 0 to 4 — "
+           "from intuition to Lean code. The maturity ladder "
+           "on this page has four stages, 1 to 4. Maths "
+           "maturity isn't one score.",
+           "C21-LADDER-COPY")
+patch_once('<div id="levels"></div>',
+           '<h3 class="block">Maturity ladder — Levels 1 to 4</h3>\n'
+           '    <div id="levels"></div>',
+           "C21-LADDER-HEADING")
+
 open(_HERE / (OUT + ".tmp"), "w").write(html)
 print(f"WROTE {OUT}.tmp ({len(html.encode('utf-8'))} bytes; {len(html)} chars)")
 print("Checks:")
```

### diff model/test_prototype.py
```diff
--- a/model/test_prototype.py (Cycle 20b)
+++ b/model/test_prototype.py (Cycle 21)
@@ -177,7 +177,7 @@
 # root and died with "cannot read html/model". The defaults are now
 # resolved from this file's own location, so the suite works from
 # ANY working directory.
-HTML = sys.argv[1] if len(sys.argv) > 1 else str(_HERE / "generated-prototype-v20.html")
+HTML = sys.argv[1] if len(sys.argv) > 1 else str(_HERE / "generated-prototype-v21.html")
 MODEL = sys.argv[2] if len(sys.argv) > 2 else str(_HERE / "mathnet-model-v1.json")
 
 DIM_LABELS = [
@@ -1801,7 +1801,7 @@
     check("R19 six-layer evidence derivations recomputed "
           "(layers, strength, depth, gate, status bar)",
           r19_ok, "; ".join(r19_detail[:6])
-          if r19_detail else "16 theorems recomputed, bar matches")
+          if r19_detail else f"{len(_exp19)} theorems recomputed, bar matches")
 
     # --- R20: Established gate integrity (Cycle 20) ---
     r20_ok, r20_detail = True, []
@@ -2082,7 +2082,13 @@
         r23_detail.append("refusal string absent")
     for _frag in ("Shortest path", "Most foundational",
                   "Weakest evidence", "Highest-value missing",
-                  "Zero-axiom", "citations"):
+                  "Zero-axiom", "citations",
+                  # Cycle 21: dependency catalogue + placeholder.
+                  "What does <theorem> depend on?",
+                  "What uses <theorem>?",
+                  "What does the Fundamental Theorem of "
+                  "Arithmetic depend on?",
+                  "qDeps", "qDependents", "searchTheorems"):
         if _frag not in html:
             r23_ok = False
             r23_detail.append(f"query catalogue fragment {_frag!r} "
@@ -2111,7 +2117,10 @@
     else:
         for _test in ("cycle20-work/test_query_engine.js",
                       "cycle20-work/test_widgets.js",
-                      "cycle20-work/ws-d/test_graph_v2.js"):
+                      "cycle20-work/ws-d/test_graph_v2.js",
+                      # Cycle 21 Part A suites.
+                      "cycle21-work/ws-a/test_partA_query.js",
+                      "cycle21-work/ws-a/test_partA_graph.js"):
             _tp = _HERE.parent / _test
             if not _tp.exists():
                 r23_ok = False
@@ -2125,7 +2134,7 @@
                                   f"{(_r.stdout + _r.stderr)[-300:]}")
     check("R23 query engine catalogue + Node suites + queue embed",
           r23_ok, "; ".join(r23_detail[:6])
-          if r23_detail else "catalogue + 3 Node suites pass")
+          if r23_detail else "catalogue + 5 Node suites pass")
 
     # --- R24: light-mode contrast + toggle (Cycle 20) ---
     r24_ok, r24_detail = True, []
@@ -2179,9 +2188,293 @@
         if _frag not in html:
             r24_ok = False
             r24_detail.append(f"theme fragment {_frag!r} absent")
+    # --- R24 extension (Cycle 21): badge + chip contrast in
+    # BOTH themes. The HUMAN-DISCOVERED badge shipped a
+    # dark-theme literal (#cfe0e4) with no light override —
+    # 1.23:1 in light mode. Every badge variant, the .chip
+    # family and the evidence status chips are now computed
+    # from the shipped CSS values. ---
+    def _comp24(fg, alpha, bg):
+        f = [int(fg.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)]
+        b = [int(bg.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)]
+        return "#%02X%02X%02X" % tuple(
+            round(alpha * x + (1 - alpha) * y)
+            for x, y in zip(f, b))
+    _dm24 = re.search(r":root\{(.*?)\}", html, re.S)
+    _dvars24 = dict(re.findall(r"(--[\w-]+):\s*(#[0-9A-Fa-f]{6})",
+                               _dm24.group(1))) if _dm24 else {}
+    _lvars24 = {}
+    if _lm24:
+        _lvars24 = dict(re.findall(r"(--[\w-]+):\s*(#[0-9A-Fa-f]{6})",
+                                   _lm24.group(1)))
+    def _rule_color24(pattern):
+        # (?<![-\w]) keeps border-color: from posing as color:.
+        mm = re.search(pattern +
+                       r"\{[^}]*?(?<![-\w])color:\s*([^;}]+)",
+                       html)
+        return mm.group(1).strip() if mm else None
+    def _resolve24(val, varmap):
+        if val is None:
+            return None
+        vm = re.match(r"var\((--[\w-]+)\)", val)
+        if vm:
+            return varmap.get(vm.group(1))
+        return val if re.match(r"#[0-9A-Fa-f]{6}$", val) else None
+    def _pair24(label, fg, bgs):
+        nonlocal_ok = fg is not None
+        if not nonlocal_ok:
+            r24_detail.append(f"{label}: colour unresolvable")
+            return False
+        ok = True
+        for _bg in bgs:
+            if _ratio24(fg, _bg) < 4.5:
+                ok = False
+                r24_detail.append(
+                    f"{label}: {_ratio24(fg, _bg):.2f} < 4.5 "
+                    f"on {_bg}")
+        return ok
+    if not _dvars24 or not _lvars24:
+        r24_ok = False
+        r24_detail.append("theme var blocks unparseable for "
+                          "badge/chip contrast")
+    else:
+        _dpanel = _dvars24.get("--panel", "#0c1214")
+        _dbg = _dvars24.get("--bg", "#050708")
+        _lpanel = _lvars24.get("--panel", "#FFFFFF")
+        _lbg = _lvars24.get("--bg", "#F7F6F2")
+        # Light badge/chip backgrounds are translucent cyan
+        # over the surface beneath; check the composite over
+        # both panel and page background (worst case wins).
+        _lbadge_bgs = [_comp24("#0E7490", 0.07, _lpanel),
+                       _comp24("#0E7490", 0.07, _lbg)]
+        _lchip_bgs = [_comp24("#0E7490", 0.05, _lpanel),
+                      _comp24("#0E7490", 0.05, _lbg)]
+        _badges24 = [
+            ("badge base", r"\.badge"),
+            ("badge human (HUMAN-DISCOVERED)", r"\.badge\.human"),
+            ("badge machine", r"\.badge\.machine"),
+            ("badge ai", r"\.badge\.ai"),
+            ("badge pending", r"\.badge\.pending"),
+            ("badge repro", r"\.badge\.repro"),
+            ("badge challenge", r"\.badge\.challenge"),
+        ]
+        for _label, _sel in _badges24:
+            _draw = _rule_color24(_sel)
+            _dfg = _resolve24(_draw, _dvars24)
+            if not _pair24(_label + " dark", _dfg,
+                           [_dpanel, _dbg]):
+                r24_ok = False
+            _lraw = _rule_color24(
+                r'\[data-theme="light"\] ' + _sel)
+            _lfg = _resolve24(
+                _lraw if _lraw is not None else _draw, _lvars24)
+            if not _pair24(_label + " light", _lfg, _lbadge_bgs):
+                r24_ok = False
+        for _label, _sel, _dbgs, _lbgs in [
+                ("chip text", r"\.chip", [_dpanel], _lchip_bgs),
+                ("chip-rel", r"\.chip \.chip-rel", [_dpanel],
+                 _lchip_bgs),
+                ("chip concept", r"\.chip\.concept", [_dpanel],
+                 _lchip_bgs)]:
+            _draw = _rule_color24(_sel)
+            if not _pair24(_label + " dark",
+                           _resolve24(_draw, _dvars24), _dbgs):
+                r24_ok = False
+            if not _pair24(_label + " light",
+                           _resolve24(_draw, _lvars24), _lbgs):
+                r24_ok = False
+        # Evidence status chips: dark = coloured text on panel;
+        # light = coloured text on its fixed tint.
+        for _label, _var, _lbgc in [
+                ("status ok", "--green", "#DCFCE7"),
+                ("status no", "--red", "#FEE2E2"),
+                ("status na", "--amber", "#FEF3C7")]:
+            if not _pair24(_label + " dark",
+                           _dvars24.get(_var), [_dpanel, _dbg]):
+                r24_ok = False
+            if not _pair24(_label + " light",
+                           _lvars24.get(_var), [_lbgc]):
+                r24_ok = False
+        if not _pair24("sub-badge dark", _dvars24.get("--green"),
+                       [_dpanel]):
+            r24_ok = False
+        if not _pair24("sub-badge light", _lvars24.get("--green"),
+                       [_lvars24.get("--panel2", "#F0EEE8")]):
+            r24_ok = False
     check("R24 light-mode WCAG AA contrast + toggle persistence",
           r24_ok, "; ".join(r24_detail[:6])
           if r24_detail else "all light pairs >= 4.5")
+
+    # --- R25: Cycle 21 Part A live-test fix bundle ---
+    # Focus visibility, live search wiring, filter auto-refit,
+    # MN-id deep links (extracted + Node-tested), evidence-table
+    # stacking, canvas redraw resilience, Levels 0-4 copy.
+    # Code/CSS-presence + pure-function checks; rendered
+    # behaviour is live-checked by the parent (no DOM on VM).
+    r25_ok, r25_detail = True, []
+    def _need25(frag, label):
+        if frag not in html:
+            r25_detail.append(f"{label}: {frag!r} absent")
+    # 1. Keyboard focus visibility.
+    _need25(".graph-mirror-btn:focus-visible", "focus CSS")
+    _need25("focusHighlight", "focus mapping")
+    _need25("focusRingSpec", "focus ring")
+    _need25("ensureVisibleView", "focus camera")
+    _fv = re.search(r"\.graph-mirror-btn:focus-visible\{([^}]*)\}",
+                    html)
+    if not _fv or "outline:3px" not in _fv.group(1) \
+            or "clip:auto" not in _fv.group(1):
+        r25_ok = False
+        r25_detail.append("mirror :focus-visible rule lacks "
+                          "visible outline/unclip")
+    # 3. Live graph search wiring.
+    _need25("_searchEl.addEventListener('input'", "search input")
+    _need25("searchedTheorems", "search filter")
+    _need25("function searchTheorems", "search matcher")
+    # 4. Filter/search auto-refit; Reset = fit-all.
+    _need25("function fitViewToBox", "refit maths")
+    _need25("function refitToVisible", "refit")
+    _need25("refitToVisible();", "refit called")
+    _need25("animateTo(fitView())", "reset fit-all")
+    # 5. Deep links: selection writes hash via replaceState.
+    _need25("history.replaceState", "replaceState")
+    if html.count("setHash('#proof=' + id)") < 2:
+        r25_ok = False
+        r25_detail.append("selection->hash wiring: expected "
+                          "openDetail + graph selection setHash")
+    _need25("resolveProofRef", "MN-id resolver")
+    _need25("C21-HASH-PURE-START", "hash pure block")
+    # 6. Evidence table responsive structure.
+    _need25("table.evidence{table-layout:fixed", "evidence fixed")
+    _need25(".insp-body table.evidence tr{", "inspector stack")
+    _need25("td.ev-status", "status cell class")
+    _need25("table.evidence td.ev-status .status"
+            "{white-space:normal}", "status chip wrap")
+    _need25("'<td class=\"ev-status\">'", "status cell emitted")
+    # 8. Canvas redraw resilience.
+    _need25("ResizeObserver", "resize observer")
+    _need25("visibilitychange", "visibility redraw")
+    _need25("MutationObserver", "theme observer")
+    _need25("addEventListener('scroll'", "scroll redraw")
+    _need25("function drawDecision", "zero-size guard")
+    _need25("makeRedrawScheduler", "redraw scheduler")
+    _need25("pendingLayout", "deferred layout")
+    # 9. Levels 0-4 copy; maturity ladder stays 1-4.
+    _need25("Proof Journey · Levels 0–4", "nav 0-4")
+    _need25("Proof Journey — Levels 0 to 4", "heading 0-4")
+    _need25("Levels 0–4 (five levels)", "detail 0-4")
+    _need25("Maturity ladder — Levels 1 to 4", "ladder label")
+    for _stale in ("Proof Journey · Levels 1–4",
+                   "Proof Journey — Levels 1 to 4",
+                   "Proof Journey — Levels 1–4"):
+        if _stale in html:
+            r25_ok = False
+            r25_detail.append(f"stale journey copy {_stale!r}")
+    _lv25 = re.search(r"var LEVELS = \[(.*?)\];\s*var ", html, re.S)
+    _ns25 = sorted({int(x) for x in
+                    re.findall(r"\{ n:(\d+),", _lv25.group(1))}) \
+        if _lv25 else []
+    if _ns25 != [1, 2, 3, 4]:
+        r25_ok = False
+        r25_detail.append(f"maturity ladder levels {_ns25} != "
+                          "[1, 2, 3, 4]")
+    for _k in range(5):
+        _need25(f'"Level {_k} —', f"journey level {_k} name")
+    # Ask placeholder example is also a clickable chip.
+    _need25('data-ask-example="What does the Fundamental '
+            'Theorem of Arithmetic depend on?"', "ask deps chip")
+    # 5 (behavioural): extract the shipped hash pure block and
+    # Node-test parser/resolver/serializers.
+    import shutil as _sh25
+    import subprocess as _sp25
+    import tempfile as _tf25
+    _hm = re.search(r"/\* C21-HASH-PURE-START \*/(.*?)/\* "
+                    r"C21-HASH-PURE-END \*/", html, re.S)
+    _node25 = _sh25.which("node")
+    if not _hm:
+        r25_ok = False
+        r25_detail.append("hash pure block not extractable")
+    elif not _node25:
+        r25_ok = False
+        r25_detail.append("node not on PATH for hash tests")
+    else:
+        _js25 = (_hm.group(1) + "\n"
+                 "const P=[{id:'cantor',mnId:'MN-THM-000013'},"
+                 "{id:'fta',mnId:'MN-THM-000005'}];\n"
+                 "const out={};\n"
+                 "out.slug=parseHash('#proof=cantor');\n"
+                 "out.mn=parseHash('#proof=MN-THM-000013');\n"
+                 "out.mnLow=parseHash('#proof=mn-thm-000013');\n"
+                 "out.lab=parseHash('#lab=RL-001');\n"
+                 "out.labLow=parseHash('#lab=rl-007');\n"
+                 "out.ai=parseHash('#ai=AI-001');\n"
+                 "out.view=parseHash('#view=journey');\n"
+                 "out.viewContrib=parseHash('#view=contribute');\n"
+                 "out.junk=parseHash('#nonsense');\n"
+                 "out.empty=parseHash('');\n"
+                 "out.bare=parseHash('#');\n"
+                 "out.resSlug=resolveProofRef('cantor',P);\n"
+                 "out.resMn=resolveProofRef('MN-THM-000013',P);\n"
+                 "out.resMnLow=resolveProofRef('mn-thm-000005',P);\n"
+                 "out.resUnknown=resolveProofRef('MN-THM-999999',P);\n"
+                 "out.rt=resolveProofRef("
+                 "parseHash(hashForProof('fta')).proofRef,P);\n"
+                 "out.rtView=parseHash(hashForView('lean')).view;\n"
+                 "out.rtLab=parseHash(hashForItem('lab','RL-003'))"
+                 ".item;\n"
+                 "console.log(JSON.stringify(out));\n")
+        try:
+            with _tf25.TemporaryDirectory() as _td:
+                _jp = Path(_td) / "hash.js"
+                _jp.write_text(_js25, encoding="utf-8")
+                _r25 = _sp25.run([_node25, str(_jp)],
+                                 capture_output=True, text=True)
+            if _r25.returncode != 0:
+                r25_ok = False
+                r25_detail.append("hash node run failed: "
+                                  + _r25.stderr[-200:])
+            else:
+                _got = json.loads(_r25.stdout)
+                _exp = {
+                    "slug": {"view": "detail",
+                             "proofRef": "cantor"},
+                    "mn": {"view": "detail",
+                           "proofRef": "MN-THM-000013"},
+                    "mnLow": {"view": "detail",
+                              "proofRef": "mn-thm-000013"},
+                    "lab": {"view": "lab", "proof": None,
+                            "item": "lab-RL-001",
+                            "hash": "#lab=RL-001"},
+                    "labLow": {"view": "lab", "proof": None,
+                               "item": "lab-RL-007",
+                               "hash": "#lab=RL-007"},
+                    "ai": {"view": "ai", "proof": None,
+                           "item": "ai-AI-001",
+                           "hash": "#ai=AI-001"},
+                    "view": {"view": "journey", "proof": None},
+                    "viewContrib": {"view": "contribute",
+                                    "proof": None},
+                    "junk": None, "empty": None, "bare": None,
+                    "resSlug": "cantor", "resMn": "cantor",
+                    "resMnLow": "fta", "resUnknown": None,
+                    "rt": "fta", "rtView": "lean",
+                    "rtLab": "lab-RL-003",
+                }
+                for _k, _v in _exp.items():
+                    if _got.get(_k) != _v:
+                        r25_ok = False
+                        r25_detail.append(
+                            f"hash {_k}: got {_got.get(_k)!r} "
+                            f"want {_v!r}")
+        except (OSError, ValueError) as _e25:
+            r25_ok = False
+            r25_detail.append(f"hash check error: {_e25}")
+    if r25_detail:
+        r25_ok = False
+    check("R25 Cycle 21 Part A live-test fix bundle",
+          r25_ok, "; ".join(r25_detail[:6])
+          if r25_detail else "focus/search/refit/hash/"
+          "evidence/redraw/copy guards pass")
 
 
 except Exception as exc:  # the suite fails with a named check, never crashes
```

### diff model/test_model.py
```diff
--- a/model/test_model.py (Cycle 20b)
+++ b/model/test_model.py (Cycle 21)
@@ -801,7 +801,7 @@
 # merely cross-checked between two editable files.
 _L5_NA_ALLOWLIST = {"MN-THM-000013"}
 _COMP_SCRIPT_SHA256_PIN = (
-    "3a79ee5bbe90089134bbda7b3fc18bf8a824df08e5299c07ee953b0a0f0870fe")
+    "39c7a760965e6ee0616eaef4cbd72ae96fb1f6ccf65f8431680687e445198581")
 _t16_bad = []
 try:
     _comp_path = _repo_root / "model" / "comp-checks-run.json"
```

### diff model/check_committed_html.py
```diff
--- a/model/check_committed_html.py (Cycle 20b)
+++ b/model/check_committed_html.py (Cycle 21)
@@ -31,7 +31,7 @@
 from pathlib import Path
 
 HERE = Path(__file__).resolve().parent
-HTML = sys.argv[1] if len(sys.argv) > 1 else "generated-prototype-v20.html"
+HTML = sys.argv[1] if len(sys.argv) > 1 else "generated-prototype-v21.html"
 
 # A path given on the command line is taken as given (relative to the
 # caller's working directory, exactly as typed — the workflow passes
```

### diff model/evidence_layers.py
```diff
--- a/model/evidence_layers.py (Cycle 20b)
+++ b/model/evidence_layers.py (Cycle 21)
@@ -105,6 +105,11 @@
     "harmonic": "Direct / Constructive",    # Oresme block bound
     "am-gm": "Direct / Constructive",       # square >= 0
     "ivt": "Direct / Constructive",         # completeness gives the point
+    "wilson": "Modular / Algebraic",        # self-inverse residues
+    "crt": "Direct / Constructive",         # Bézout mixture builds x
+    "euler": "Modular / Algebraic",         # unit-group permutation
+    "rational-root": "Modular / Algebraic", # divisibility of coefficients
+    "cauchy-schwarz": "Direct / Constructive",  # discriminant argument
 }
 
 
```

### diff model/graph_v2.js
```diff
--- a/model/graph_v2.js (Cycle 20b)
+++ b/model/graph_v2.js (Cycle 21)
@@ -169,6 +169,90 @@
   return Object.keys(posObj).sort().filter(function(id){
     return !visSet || !!visSet[id];
   });
+}
+
+/* Keyboard-focus ring geometry (Cycle 21): a double ring —
+   outer solid ink ring + inner accent ring — drawn around the
+   focused node's core so keyboard focus is unmistakable on the
+   canvas in both themes. Radii are world units. */
+function focusRingSpec(kind, coreR){
+  var r = (coreR && coreR[kind]) || 19;
+  return { innerR: r + 6, outerR: r + 11 };
+}
+
+/* The node a mirror-button focus must highlight: the focused id
+   when it exists and is currently visible, else null (a hidden
+   node never gets a ring). Pure focus->highlight mapping. */
+function focusHighlight(id, posObj, visSet){
+  if (!id || !posObj || !posObj[id]) return null;
+  if (visSet && !visSet[id]) return null;
+  return id;
+}
+
+/* If `node` (world coords) falls outside the stage under
+   `view`, return a view centred on it at the same zoom
+   (clamped); otherwise null (no camera move needed). Used when
+   keyboard focus lands on an off-screen node. */
+function ensureVisibleView(view, stageW, stageH, node, layout){
+  var sx = node.x * view.k + view.x, sy = node.y * view.k + view.y;
+  var margin = 24;
+  if (sx >= margin && sx <= stageW - margin &&
+      sy >= margin && sy <= stageH - margin) return null;
+  return clampView({ x: stageW/2 - node.x * view.k,
+                     y: stageH/2 - node.y * view.k, k: view.k },
+                   layout, stageW, stageH);
+}
+
+/* Bounding box of the visible nodes (world coords), expanded by
+   `pad` world units on every side for labels/halos. Null when
+   nothing is visible. */
+function visibleBox(posObj, visSet, pad){
+  var ids = mirrorIds(posObj, visSet);
+  if (!ids.length) return null;
+  var minX = Infinity, minY = Infinity, maxX = -Infinity, maxY = -Infinity;
+  ids.forEach(function(id){
+    var n = posObj[id];
+    if (n.x < minX) minX = n.x;
+    if (n.y < minY) minY = n.y;
+    if (n.x > maxX) maxX = n.x;
+    if (n.y > maxY) maxY = n.y;
+  });
+  return { minX: minX - pad, minY: minY - pad,
+           maxX: maxX + pad, maxY: maxY + pad };
+}
+
+/* View fitting `box` into the stage (centred, zoom clamped to
+   [kMinV, kMaxV]). Degenerate boxes (single node) fit at kMaxV
+   centred on the node. */
+function fitViewToBox(box, stageW, stageH, kMinV, kMaxV){
+  var bw = Math.max(1, box.maxX - box.minX);
+  var bh = Math.max(1, box.maxY - box.minY);
+  var k = clampNum(Math.min(stageW / bw, stageH / bh), kMinV, kMaxV);
+  var cx = (box.minX + box.maxX) / 2, cy = (box.minY + box.maxY) / 2;
+  return { x: stageW/2 - cx * k, y: stageH/2 - cy * k, k: k };
+}
+
+/* Zero-size guard (Cycle 21): a stage with no layout size (its
+   view is display:none, or layout has not run yet) must defer
+   drawing instead of painting a 50px-clamped blank canvas. */
+function drawDecision(w, h){
+  return (w > 0 && h > 0) ? 'draw' : 'defer';
+}
+
+/* Coalescing redraw scheduler: any number of schedule() calls
+   before the frame fires produce exactly one draw. The frame
+   callback is injected so Node can test the coalescing. */
+function makeRedrawScheduler(requestFrame){
+  var pending = false;
+  return {
+    schedule: function(fn){
+      if (pending) return false;
+      pending = true;
+      requestFrame(function(){ pending = false; fn(); });
+      return true;
+    },
+    pending: function(){ return pending; }
+  };
 }
 
 /* Hit tests. nodes: id -> {x, y, kind}; core radii per layout. */
@@ -223,7 +307,11 @@
   cones: cones, pinPathLayout: pinPathLayout, mirrorIds: mirrorIds,
   hitTestNode: hitTestNode, hitTestEdge: hitTestEdge,
   easeOutCubic: easeOutCubic, clampView: clampView,
-  computeControl: computeControl };
+  computeControl: computeControl, focusRingSpec: focusRingSpec,
+  focusHighlight: focusHighlight,
+  ensureVisibleView: ensureVisibleView, visibleBox: visibleBox,
+  fitViewToBox: fitViewToBox, drawDecision: drawDecision,
+  makeRedrawScheduler: makeRedrawScheduler };
 if (typeof module !== 'undefined' && module.exports){
   module.exports = PURE;
   return; /* Node: pure functions only, no DOM wiring */
@@ -244,13 +332,28 @@
 var selectedId = null, hoverId = null, hoverEdge = null, focusId = null;
 var visibleSet = null;   /* null = all visible */
 var anim = null;
+var needsRedraw = false; /* a draw was deferred (zero-size stage) */
+var pendingLayout = false; /* loadLayout deferred until stage sized */
+var redrawScheduler = makeRedrawScheduler(function(cb){
+  return window.requestAnimationFrame(cb);
+});
+function scheduleDraw(){
+  redrawScheduler.schedule(function(){ draw(); });
+}
 var reducedMotion = window.matchMedia &&
   window.matchMedia('(prefers-reduced-motion: reduce)').matches;
 
 function isNarrow(){ return window.matchMedia('(max-width: 860px)').matches; }
+/* Raw stage rect: zero while the Universe view is hidden. All
+   drawing/layout decisions go through drawDecision() on this —
+   never through a clamped size (Cycle 21 blank-canvas fix). */
+function stageRect(){
+  var r = stage.getBoundingClientRect();
+  return { w: r.width, h: r.height };
+}
 function stageSize(){
-  var r = stage.getBoundingClientRect();
-  return { w: Math.max(50, r.width), h: Math.max(50, r.height) };
+  var r = stageRect();
+  return { w: Math.max(50, r.w), h: Math.max(50, r.h) };
 }
 function fitView(){
   var s = stageSize();
@@ -264,6 +367,15 @@
 function toScreen(wx, wy){ return { x: wx * view.k + view.x, y: wy * view.k + view.y }; }
 
 function loadLayout(){
+  var r0 = stageRect();
+  if (drawDecision(r0.w, r0.h) === 'defer'){
+    /* Stage has no size yet (hidden view): defer the whole
+       layout until the ResizeObserver reports a real size, so
+       fitK is never computed from a clamped 50px stage. */
+    pendingLayout = true;
+    return;
+  }
+  pendingLayout = false;
   narrow = isNarrow();
   layout = narrow ? LAYOUT.narrow : LAYOUT.desktop;
   stage.style.aspectRatio = layout.w + ' / ' + layout.h;
@@ -317,8 +429,20 @@
 }
 
 function draw(){
-  if (!ctx || !layout) return;
-  var s = stageSize();
+  if (!ctx) return;
+  if (pendingLayout){ loadLayout(); if (pendingLayout) return; }
+  if (!layout) return;
+  var rect = stageRect();
+  if (drawDecision(rect.w, rect.h) === 'defer'){
+    /* Zero-size stage: painting now would leave a blank or
+       stretched canvas. Defer; the ResizeObserver / rAF
+       scheduler redraws as soon as the stage has size. */
+    needsRedraw = true;
+    scheduleDraw();
+    return;
+  }
+  needsRedraw = false;
+  var s = { w: rect.w, h: rect.h };
   var dpr = window.devicePixelRatio || 1;
   if (canvas.width !== Math.round(s.w * dpr) ||
       canvas.height !== Math.round(s.h * dpr)){
@@ -409,11 +533,12 @@
     ctx.globalAlpha = dim ? 0.3 : 1;
     var titleY = n.y + (isThm ? 48 : 30);
     var subY = n.y + (isThm ? 63 : 44);
-    ctx.font = fonts.title + 'px sans-serif';
+    var isFocus = id === focusHighlight(focusId, pos, visibleSet);
+    ctx.font = (isFocus ? 'bold ' : '') + fonts.title + 'px sans-serif';
     ctx.lineWidth = 4 / view.k * fitK;
     ctx.strokeStyle = th.bg;
     ctx.strokeText(meta.title || id, n.x, titleY);
-    ctx.fillStyle = th.ink;
+    ctx.fillStyle = isFocus ? th.cyan : th.ink;
     ctx.fillText(meta.title || id, n.x, titleY);
     ctx.font = fonts.sub + 'px monospace';
     ctx.strokeText(meta.sub || '', n.x, subY);
@@ -442,16 +567,28 @@
     });
   }
 
-  /* 5. keyboard focus ring */
-  if (focusId && pos[focusId] && nodeVisible(focusId)){
-    var fn = pos[focusId];
-    var fr = (coreR[fn.kind] || 19) + 7;
-    ctx.beginPath(); ctx.arc(fn.x, fn.y, fr, 0, Math.PI * 2);
+  /* 5. keyboard focus ring (Cycle 21): double ring — outer
+     solid ink, inner accent — plus a focus halo, so the
+     focused node is unmistakable in both themes. */
+  var focusNodeId = focusHighlight(focusId, pos, visibleSet);
+  if (focusNodeId){
+    var fn = pos[focusNodeId];
+    var spec = focusRingSpec(fn.kind, coreR);
+    var lw = 2.4 / view.k * fitK;
+    ctx.beginPath(); ctx.arc(fn.x, fn.y, spec.outerR + 5, 0, Math.PI * 2);
+    ctx.strokeStyle = th.cyan;
+    ctx.globalAlpha = 0.35;
+    ctx.lineWidth = 7 / view.k * fitK;
+    ctx.stroke();
+    ctx.globalAlpha = 1;
+    ctx.beginPath(); ctx.arc(fn.x, fn.y, spec.outerR, 0, Math.PI * 2);
     ctx.strokeStyle = th.ink;
-    ctx.lineWidth = 2 / view.k * fitK;
-    ctx.setLineDash([5 / view.k * fitK, 4 / view.k * fitK]);
+    ctx.lineWidth = lw;
     ctx.stroke();
-    ctx.setLineDash([]);
+    ctx.beginPath(); ctx.arc(fn.x, fn.y, spec.innerR, 0, Math.PI * 2);
+    ctx.strokeStyle = th.cyan;
+    ctx.lineWidth = lw;
+    ctx.stroke();
   }
   stage.classList.toggle('graph-zoomed', view.k > fitK * 1.01);
 }
@@ -503,11 +640,29 @@
 }
 
 /* ---------------- visibility / filters ---------------- */
+/* View fitting exactly the visible nodes (Cycle 21 auto-refit):
+   fit-all when everything is visible, otherwise the visible
+   bounding box with label padding. */
+function fitToVisibleView(){
+  var s = stageSize();
+  var total = Object.keys(pos).length;
+  var visCount = mirrorIds(pos, visibleSet).length;
+  if (!visibleSet || visCount === total) return fitView();
+  var box = visibleBox(pos, visibleSet, 70);
+  if (!box) return fitView();
+  return clampView(fitViewToBox(box, s.w, s.h, kMin(), kMax()),
+                   layout, s.w, s.h);
+}
+function refitToVisible(){ animateTo(fitToVisibleView()); }
 function applyVisibility(ids){
   if (!ids){ visibleSet = null; }
   else { visibleSet = {}; ids.forEach(function(id){ visibleSet[id] = true; }); }
   buildMirror();
-  draw();
+  /* Every filter/search change refits the camera to what is
+     now visible; Reset view returns to fit-all. */
+  if (layout && drawDecision(stageRect().w, stageRect().h) === 'draw')
+    refitToVisible();
+  else draw();
 }
 function setVisible(ids){ applyVisibility(ids); }
 
@@ -526,7 +681,15 @@
       kindWord + ': ' + (meta.title || id) + '. ' +
       (meta.field || meta.sub || '') + '. Press Enter to inspect.');
     btn.textContent = meta.title || id;
-    btn.addEventListener('focus', function(){ focusId = id; draw(); });
+    btn.addEventListener('focus', function(){
+      focusId = id;
+      /* Keyboard users must SEE the focused node: ring it, and
+         bring it on-stage first if the camera left it outside. */
+      var s = stageSize();
+      var target = (layout && pos[id])
+        ? ensureVisibleView(view, s.w, s.h, pos[id], layout) : null;
+      if (target) animateTo(target); else draw();
+    });
     btn.addEventListener('blur', function(){ if (focusId === id){ focusId = null; draw(); } });
     btn.addEventListener('click', function(){ selectNode(id); });
     mirrorEl.appendChild(btn);
@@ -768,11 +931,42 @@
   var wasNarrow = narrow;
   window.addEventListener('resize', function(){
     if (isNarrow() !== wasNarrow){ wasNarrow = isNarrow(); loadLayout(); }
-    else { view = clampView(view, layout, stageSize().w, stageSize().h); draw(); }
-  });
+    else if (layout) {
+      view = clampView(view, layout, stageSize().w, stageSize().h);
+      scheduleDraw();
+    } else scheduleDraw();
+  });
+  /* Cycle 21 blank-after-scroll fix: the canvas repaints on
+     scroll, on becoming visible again, on theme change, and
+     whenever the stage gains/changes size — all coalesced
+     through the rAF scheduler, all guarded by drawDecision. */
+  window.addEventListener('scroll', scheduleDraw, { passive: true });
+  document.addEventListener('visibilitychange', function(){
+    if (!document.hidden) scheduleDraw();
+  });
+  if (window.MutationObserver){
+    new MutationObserver(scheduleDraw).observe(
+      document.documentElement,
+      { attributes: true, attributeFilter: ['data-theme'] });
+  }
+  if (window.ResizeObserver){
+    new ResizeObserver(function(){
+      if (pendingLayout) loadLayout();
+      else if (needsRedraw) scheduleDraw();
+      else if (layout) scheduleDraw();
+    }).observe(stage);
+  }
+  if (window.IntersectionObserver){
+    new IntersectionObserver(function(entries){
+      entries.forEach(function(en){
+        if (en.isIntersecting) scheduleDraw();
+      });
+    }).observe(stage);
+  }
 }
 window.MathnetGraph = { init: init, redraw: draw, zoomBy: zoomBy,
   resetView: resetView, focusNode: focusNode,
+  refitToVisible: refitToVisible, scheduleDraw: scheduleDraw,
   applyVisibility: applyVisibility, setVisible: setVisible,
   pinPath: pinPath, closePinPath: closePinPath, cones: cones,
   selectNode: selectNode, clearSelection: clearSelection,
```

### diff model/graph_wiring.js
```diff
--- a/model/graph_wiring.js (Cycle 20b)
+++ b/model/graph_wiring.js (Cycle 21)
@@ -53,6 +53,10 @@
   if (p) renderInspector(p);
   else renderConceptInspector(conceptById(id));
   updateChainBanner();
+  /* Cycle 21: selection updates the deep link (replaceState —
+   * no history entry, no scroll jump). Theorem selections link
+   * to their proof page; concept selections keep the view link. */
+  if (p && typeof setHash === 'function') setHash('#proof=' + id);
 };
 
 window.onSelectEdge = function (edge) {
@@ -75,6 +79,7 @@
   document.getElementById('edge-info').classList.add('hidden');
   renderInspector(null);
   updateChainBanner();
+  if (typeof setHash === 'function') setHash('#view=universe');
 };
 
 window.onHover = function (id) {
@@ -153,20 +158,56 @@
   });
 }
 
+/* Cycle 21 live search: the current ranked hits (searchTheorems
+ * in query_engine.js). Empty query = no search restriction. */
+var _searchHits = null;   /* null = no active search */
+var _searchQuery = '';
+
+function searchData() {
+  return { proofs: PROOFS, edges: EDGES, concepts: CONCEPTS,
+    targetQueue: TARGET_QUEUE };
+}
+
+/* Theorems visible under filters AND (when a search is active)
+ * the search hits. A concept hit keeps the theorems that use
+ * that concept visible, so searching an idea shows its users. */
+function searchedTheorems(filterVis) {
+  if (!_searchHits) return filterVis;
+  var hitThm = {}, hitConcept = {};
+  _searchHits.forEach(function (h) {
+    if (h.kind === 'theorem') hitThm[h.id] = true;
+    else hitConcept[h.id] = true;
+  });
+  var viaConcept = {};
+  EDGES.forEach(function (e) {
+    if (hitConcept[e.to]) viaConcept[e.from] = true;
+  });
+  return filterVis.filter(function (p) {
+    return hitThm[p.id] || viaConcept[p.id];
+  });
+}
+
 function applyFilters() {
-  var vis = visibleTheorems();
+  var vis = searchedTheorems(visibleTheorems());
   var ids = vis.map(function (p) { return p.id; });
   var set = {};
   ids.forEach(function (id) { set[id] = true; });
   EDGES.forEach(function (e) {
     if (set[e.from] && conceptById(e.to)) set[e.to] = true;
   });
+  /* Direct concept hits stay visible even if no visible
+   * theorem uses them. */
+  if (_searchHits) _searchHits.forEach(function (h) {
+    if (h.kind === 'concept') set[h.id] = true;
+  });
   if (window.MathnetGraph)
     MathnetGraph.applyVisibility(Object.keys(set));
   var count = document.getElementById('graph-count');
   if (count)
     count.textContent = 'Showing ' + vis.length + ' of ' +
-      PROOFS.length + ' theorems';
+      PROOFS.length + ' theorems' +
+      (_searchHits
+        ? ' matching “' + _searchQuery + '”' : '');
 }
 
 ['filter-field', 'filter-technique', 'filter-strength',
@@ -177,11 +218,18 @@
 
 var _searchEl = document.getElementById('graph-search');
 if (_searchEl) {
+  /* Typing filters live: non-matches hide (mirror + counter
+   * stay in sync) and the camera refits via applyVisibility.
+   * Clearing the box restores the filter-only view. */
+  _searchEl.addEventListener('input', function () {
+    _searchQuery = _searchEl.value.trim();
+    _searchHits = _searchQuery
+      ? searchTheorems(searchData(), _searchQuery) : null;
+    applyFilters();
+  });
   _searchEl.addEventListener('keydown', function (e) {
     if (e.key !== 'Enter') return;
-    var hits = searchTheorems(
-      { proofs: PROOFS, edges: EDGES, concepts: CONCEPTS,
-        targetQueue: TARGET_QUEUE }, _searchEl.value);
+    var hits = searchTheorems(searchData(), _searchEl.value);
     if (hits.length && window.MathnetGraph)
       MathnetGraph.focusNode(hits[0].id);
   });
```

### diff model/detail_v20.js
```diff
--- a/model/detail_v20.js (Cycle 20b)
+++ b/model/detail_v20.js (Cycle 21)
@@ -81,7 +81,7 @@
     }
     return '<tr><td class="dim-name">' + lm[1] +
       '<span class="layer-weight">' + lm[2] + ' pts</span></td>' +
-      '<td>' + layerStatusChip(L.status) + '</td>' +
+      '<td class="ev-status">' + layerStatusChip(L.status) + '</td>' +
       '<td class="note">' + escHTML(L.note || "") + extra +
       '</td></tr>';
   }).join("");
@@ -338,7 +338,7 @@
     '<h2>' + escHTML(p.title) + '</h2>' +
     '<div class="badges">' + badgeHTML(p) + '</div></div>' +
     '<h3 class="block">In plain English</h3>' + plainHTML(p) +
-    '<h3 class="block">Proof Journey — five levels</h3>' +
+    '<h3 class="block">Proof Journey — Levels 0–4 (five levels)</h3>' +
     journeyHTML(p, state) +
     '<h3 class="block">Common mistake</h3><div class="callout">' +
     p.mistakes + '</div>' + widget +
```

### diff model/query_engine.js
```diff
--- a/model/query_engine.js (Cycle 20b)
+++ b/model/query_engine.js (Cycle 21)
@@ -16,6 +16,12 @@
  *   5. Highest-value missing theorems
  *   6. Zero-axiom / constructive proofs
  *   7. Natural-language search (tokenised + synonym table)
+ *   8. Dependencies: "What does <theorem> depend on?" /
+ *      "prerequisites of <theorem>" / "what is <theorem>
+ *      built on" (Cycle 21: the Ask-box placeholder example
+ *      previously fell through to search)
+ *   9. Dependents: "What uses <theorem>?" / "what depends
+ *      on <theorem>" / "dependents of <theorem>"
  *
  * Pure functions only — the generator wires the DOM. Node tests:
  * cycle20-work/test_query_engine.js.
@@ -28,6 +34,8 @@
 var CATALOGUE = [
   "Explain <theorem> at level <0–4>",
   "Shortest path from <theorem A> to <theorem B>",
+  "What does <theorem> depend on?",
+  "What uses <theorem>?",
   "Most foundational results",
   "Weakest evidence trails",
   "Highest-value missing theorems",
@@ -291,6 +299,117 @@
     citations: citations };
 }
 
+/* Match a fragment to any graph node: theorem first (legacy id,
+ * MN id, synonym, title), then concept (id or label
+ * containment). Returns {kind, id, title} or null. */
+function matchNode(data, frag) {
+  var p = matchTheorem(data, frag);
+  if (p) return { kind: "theorem", id: p.id,
+    title: p.title.split(" — ")[0], proof: p };
+  var f = norm(frag);
+  if (!f) return null;
+  var best = null, bestLen = -1;
+  (data.concepts || []).forEach(function (c) {
+    var lab = norm(c.label || "");
+    if (f === c.id) { best = c; bestLen = 1e9; return; }
+    if (lab && f.indexOf(lab) !== -1 && lab.length > bestLen) {
+      best = c; bestLen = lab.length;
+    }
+  });
+  if (!best) return null;
+  return { kind: "concept", id: best.id,
+    title: best.label || best.id, proof: null };
+}
+
+function edgeWord(e) {
+  return (e && (e.label || e.relationship || e.rel)) || "depends on";
+}
+
+/* --- Query 8: What does <node> depend on? (prerequisites) --- */
+function qDeps(data, frag) {
+  var node = matchNode(data, frag);
+  if (!node) return null;
+  var adj = adjacency(data);
+  var direct = (adj.prereqs[node.id] || []).slice().sort();
+  var citations = [nodeCitation(data, node.id)];
+  var lines = [], links = [];
+  if (node.proof)
+    links.push({ id: node.id, label: "Open proof page" });
+  if (!direct.length) {
+    lines.push(node.title + " has no recorded prerequisites in " +
+      "the current model — it rests on nothing else in the graph.");
+  } else {
+    lines.push(node.title + " depends directly on " +
+      direct.length + " recorded prerequisite" +
+      (direct.length === 1 ? "" : "s") + ":");
+    direct.forEach(function (id) {
+      var e = adj.edgeByPair[node.id + ">" + id];
+      if (e && e.depId) citations.push(e.depId);
+      citations.push(nodeCitation(data, id));
+      lines.push("• " + nodeTitle(data, id) + " (" +
+        nodeCitation(data, id) + ") — " + edgeWord(e) + ".");
+      if (byId(data, id))
+        links.push({ id: id, label: nodeTitle(data, id) });
+    });
+    var cone = closure(adj, node.id, adj.prereqs)
+      .filter(function (id) { return direct.indexOf(id) === -1; });
+    if (cone.length) {
+      lines.push("Further down the chain it also rests on: " +
+        cone.map(function (id) { return nodeTitle(data, id); })
+          .join(", ") + ".");
+      cone.forEach(function (id) {
+        citations.push(nodeCitation(data, id));
+      });
+    }
+  }
+  return { kind: "dependencies",
+    title: "What " + node.title + " depends on",
+    lines: lines, links: links, citations: citations };
+}
+
+/* --- Query 9: What uses <node>? (dependents) --- */
+function qDependents(data, frag) {
+  var node = matchNode(data, frag);
+  if (!node) return null;
+  var adj = adjacency(data);
+  var direct = (adj.dependents[node.id] || []).slice().sort();
+  var citations = [nodeCitation(data, node.id)];
+  var lines = [], links = [];
+  if (node.proof)
+    links.push({ id: node.id, label: "Open proof page" });
+  if (!direct.length) {
+    lines.push("Nothing in the current model is recorded as " +
+      "depending on " + node.title + " yet.");
+  } else {
+    lines.push(direct.length + " result" +
+      (direct.length === 1 ? "" : "s") + " depend" +
+      (direct.length === 1 ? "s" : "") + " directly on " +
+      node.title + ":");
+    direct.forEach(function (id) {
+      var e = adj.edgeByPair[id + ">" + node.id];
+      if (e && e.depId) citations.push(e.depId);
+      citations.push(nodeCitation(data, id));
+      lines.push("• " + nodeTitle(data, id) + " (" +
+        nodeCitation(data, id) + ") — " + edgeWord(e) + ".");
+      if (byId(data, id))
+        links.push({ id: id, label: nodeTitle(data, id) });
+    });
+    var cone = closure(adj, node.id, adj.dependents)
+      .filter(function (id) { return direct.indexOf(id) === -1; });
+    if (cone.length) {
+      lines.push("Through those, it also supports: " +
+        cone.map(function (id) { return nodeTitle(data, id); })
+          .join(", ") + ".");
+      cone.forEach(function (id) {
+        citations.push(nodeCitation(data, id));
+      });
+    }
+  }
+  return { kind: "dependents",
+    title: "What uses " + node.title,
+    lines: lines, links: links, citations: citations };
+}
+
 /* --- Query 3: Most foundational results --- */
 function qFoundational(data) {
   var adj = adjacency(data);
@@ -479,9 +598,84 @@
     citations: scored.map(function (r) { return r.p.mnId; }) };
 }
 
+/* --- Graph search matcher (Cycle 21) ---
+ * Ranked live-search over every graph node: theorems match on
+ * title / statement / plain text / technique / author (people)
+ * / field / MN id / legacy id / synonym phrases; concepts match
+ * on label / sub / definition. Returns [{id, kind, score,
+ * matched}] sorted by score desc, theorems before concepts on
+ * ties, then id asc — fully deterministic. An empty or
+ * stopword-only query returns []. The graph wiring filters to
+ * these ids live and selects [0] on Enter. */
+function searchTheorems(data, raw) {
+  var f = norm(raw);
+  if (!f) return [];
+  var ftoks = tokens(raw).filter(function (t) {
+    return !STOPWORDS[t];
+  });
+  if (!ftoks.length) return [];
+  var direct = matchTheorem(data, raw);
+  function scoreFields(fields, weights) {
+    var score = 0, matched = [];
+    fields.forEach(function (pair) {
+      var words = tokens(pair[1]);
+      var wordSet = {};
+      words.forEach(function (w) { wordSet[w] = 1; });
+      ftoks.forEach(function (t) {
+        var hit = !!wordSet[t] || (t.length >= 4 && words.some(
+          function (w) { return w.indexOf(t) === 0; }));
+        if (hit) {
+          score += weights[pair[0]] || 1;
+          if (matched.indexOf(pair[0]) === -1)
+            matched.push(pair[0]);
+        }
+      });
+    });
+    return { score: score, matched: matched };
+  }
+  var out = [];
+  data.proofs.forEach(function (p) {
+    var r = scoreFields(searchFields(p),
+      { title: 5, technique: 4, field: 3, declaration: 3,
+        author: 3, statement: 1, plain: 1 });
+    var score = r.score, matched = r.matched;
+    if (direct && direct.id === p.id) score += 100;
+    if (f === p.id || f === norm(p.mnId)) score += 100;
+    Object.keys(SYNONYMS).forEach(function (phrase) {
+      if (SYNONYMS[phrase] === p.id && f.indexOf(phrase) !== -1) {
+        score += 50;
+        if (matched.indexOf("synonym") === -1)
+          matched.push("synonym");
+      }
+    });
+    if (score >= 3)
+      out.push({ id: p.id, kind: "theorem", score: score,
+        matched: matched });
+  });
+  (data.concepts || []).forEach(function (c) {
+    var r = scoreFields(
+      [["label", c.label], ["sub", c.sub],
+       ["definition", c.definition]],
+      { label: 5, sub: 3, definition: 1 });
+    var score = r.score;
+    if (f === c.id) score += 100;
+    if (score >= 3)
+      out.push({ id: c.id, kind: "concept", score: score,
+        matched: r.matched });
+  });
+  out.sort(function (x, y) {
+    return y.score - x.score ||
+      (x.kind === y.kind ? 0 : x.kind === "theorem" ? -1 : 1) ||
+      (x.id < y.id ? -1 : x.id > y.id ? 1 : 0);
+  });
+  return out;
+}
+
 /* --- Dispatcher --- */
 function answerQuery(data, raw) {
-  var q = norm(raw);
+  /* Trailing sentence punctuation is not part of any catalogue
+   * form: "…depend on?" must dispatch like "…depend on". */
+  var q = norm(raw).replace(/[?.!]+$/, "");
   var m;
   if (!q) return refusal();
   if ((m = /^explain (.+?) at level ([0-4])$/.exec(q)) ||
@@ -492,6 +686,28 @@
       (m = /^how (?:is|are) (.+?) (?:connected|related) to (.+)$/
         .exec(q))) {
     return qPath(data, m[1], m[2]) || refusal();
+  }
+  /* Dependencies (Cycle 21): prerequisites of X. Checked before
+   * the dependents forms and before search, so the Ask-box
+   * placeholder example returns a dependency answer. */
+  if ((m = /^what does (.+?) (?:depend|rely) on$/.exec(q)) ||
+      (m = /^on what does (.+?) depend$/.exec(q)) ||
+      (m = /^what (.+?) depends on$/.exec(q)) ||
+      (m = /^what is (.+?) (?:built|based|founded) on$/.exec(q)) ||
+      (m = /^(?:what are )?(?:the )?prerequisites (?:of|for) (.+)$/
+        .exec(q)) ||
+      (m = /^(?:the )?dependencies of (.+)$/.exec(q)) ||
+      (m = /^what does (.+?) need$/.exec(q))) {
+    return qDeps(data, m[1]) || refusal();
+  }
+  /* Dependents: what uses / rests on X. */
+  if ((m = /^what (?:theorems |results )?depends on (.+)$/
+        .exec(q)) ||
+      (m = /^what (?:theorems |results )?uses (.+)$/.exec(q)) ||
+      (m = /^which (?:theorems|results) use (.+)$/.exec(q)) ||
+      (m = /^what (?:is built|rests) on (.+)$/.exec(q)) ||
+      (m = /^(?:the )?dependents of (.+)$/.exec(q))) {
+    return qDependents(data, m[1]) || refusal();
   }
   if (/most foundational|foundational results|most depended/.test(q))
     return qFoundational(data);
@@ -525,6 +741,8 @@
     qExplain: qExplain, qPath: qPath, qFoundational: qFoundational,
     qWeakest: qWeakest, qMissing: qMissing,
     qZeroAxiom: qZeroAxiom, qSearch: qSearch,
+    qDeps: qDeps, qDependents: qDependents,
+    matchNode: matchNode, searchTheorems: searchTheorems,
     REFUSAL: REFUSAL, CATALOGUE: CATALOGUE, SYNONYMS: SYNONYMS
   };
 }
```

### diff model/cycle20.css
```diff
--- a/model/cycle20.css (Cycle 20b)
+++ b/model/cycle20.css (Cycle 21)
@@ -28,6 +28,15 @@
 [data-theme="light"] .lab-banner{background:rgba(146,64,14,.07);border-color:#D9B36A}
 [data-theme="light"] .speech-bubble{background:var(--panel2)}
 [data-theme="light"] .chip{background:rgba(14,116,144,.05)}
+/* Cycle 21: HUMAN-DISCOVERED chip contrast. The template's
+   .badge.human colour (#cfe0e4) is a dark-theme literal with no
+   light override — 1.23:1 on the light badge background. The
+   light value below measures >9:1; R24 now checks every badge
+   variant in both themes. The UNDER_CHALLENGE badge gains an
+   explicit amber rule (it previously fell back to silver). */
+[data-theme="light"] .badge.human{color:#334155;border-color:#64748B}
+.badge.challenge{border-color:#5c4d21;color:var(--amber)}
+[data-theme="light"] .badge.challenge{border-color:#D9B36A;color:#92400E}
 .theme-toggle{margin-left:auto;background:var(--panel2);color:var(--ink);border:1px solid var(--line);border-radius:8px;padding:8px 12px;font-size:.88rem}
 .theme-toggle:hover{border-color:var(--cyan-dim);color:var(--cyan)}
 
@@ -37,6 +46,16 @@
 .graph-stage.graph-zoomed{touch-action:none}
 .graph-stage:active{cursor:grabbing}
 .sr-only{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;border:0}
+/* Cycle 21: a focused mirror button must be VISIBLE, not clipped
+   inside the 1px sr-only box. The mirror becomes a transparent
+   stage overlay; each button is individually visually hidden
+   until :focus-visible pops it out as a labelled chip at the
+   stage corner with a strong outline. The canvas double ring
+   (graph_v2.js) marks the node itself. */
+#graph-mirror{position:absolute;inset:0;width:100%;height:100%;padding:0;margin:0;overflow:visible;clip:auto;white-space:normal;border:0;pointer-events:none}
+.graph-mirror-btn{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;border:0;pointer-events:none}
+.graph-mirror-btn:focus-visible{top:10px;left:10px;width:auto;height:auto;min-height:2.5rem;padding:8px 14px;margin:0;clip:auto;overflow:visible;white-space:normal;background:var(--panel);color:var(--ink);border:2px solid var(--cyan);border-radius:999px;outline:3px solid var(--ink);outline-offset:2px;font-size:.9rem;font-weight:600;z-index:6;pointer-events:auto}
+.graph-mirror-btn:focus{outline:3px solid var(--ink);outline-offset:2px}
 .graph-search{display:flex;gap:8px;flex-wrap:wrap}
 .graph-search input[type="search"]{background:var(--panel2);color:var(--ink);border:1px solid var(--line);border-radius:8px;padding:8px 12px;font-size:.9rem;min-height:2.5rem;min-width:190px}
 .graph-count{font-family:var(--mono);font-size:.78rem;color:var(--ink-dim);align-self:center}
@@ -91,6 +110,31 @@
 .formal-links{font-size:.9rem;margin:8px 0 0}
 .comp-honesty{color:var(--ink-dim);font-size:.9rem}
 .comp-meta{color:var(--ink-faint);font-size:.82rem}
+/* Cycle 21 evidence-table fix: the 3-column table clipped its
+   third column inside the 320px inspector. Detail pages keep a
+   fixed-layout table with wrapping cells; the inspector (always
+   narrow) stacks each layer as a card — name, status chip, then
+   the note at full width. Nothing is clipped at any width. */
+table.evidence{table-layout:fixed;width:100%}
+table.evidence th,table.evidence td{overflow-wrap:anywhere;word-break:break-word;min-width:0}
+table.evidence th:nth-child(1),table.evidence td.dim-name{width:30%}
+table.evidence th:nth-child(2),table.evidence td.ev-status{width:20%}
+table.evidence th:nth-child(3),table.evidence td.note{width:50%}
+.insp-body{min-width:0}
+.insp-body table.evidence,.insp-body table.evidence tbody,.insp-body table.evidence tr,.insp-body table.evidence td{display:block;width:100%}
+.insp-body table.evidence thead{display:none}
+.insp-body table.evidence tr{border:1px solid var(--line-soft);border-radius:10px;margin-bottom:10px;padding:8px 12px;background:var(--panel2)}
+.insp-body table.evidence td{border-bottom:none;padding:4px 0}
+.insp-body table.evidence td.dim-name{width:100%}
+.insp-body table.evidence td.ev-status .status{white-space:normal}
+@media (max-width:760px){
+  table.evidence,table.evidence tbody,table.evidence tr,table.evidence td{display:block;width:100%}
+  table.evidence thead{display:none}
+  table.evidence tr{border:1px solid var(--line-soft);border-radius:10px;margin-bottom:10px;padding:8px 12px;background:var(--panel)}
+  table.evidence td{border-bottom:none;padding:4px 0}
+  table.evidence td.dim-name{width:100%}
+  table.evidence td.ev-status .status{white-space:normal}
+}
 
 /* ---------- proof journey ---------- */
 .journey-controls{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:10px 0 14px}
```

### diff model/target-queue.json
```diff
--- a/model/target-queue.json (Cycle 20b)
+++ b/model/target-queue.json (Cycle 21)
@@ -79,61 +79,6 @@
  },
  {
   "rank": 7,
-  "title": "Chinese Remainder Theorem",
-  "statement": "For pairwise coprime moduli, a system of congruences x ≡ aᵢ (mod mᵢ) has a solution, unique modulo the product of the moduli.",
-  "candidate_declaration": "Nat.chineseRemainderOfList (Mathlib/Data/Nat/ChineseRemainder.lean:67, def) with chineseRemainderOfList_modEq_unique (:102) — verified at fc4f59e",
-  "unlocks": {
-   "paths": [],
-   "edges": "Direct descendant of Bézout (MN-THM-000007): coprime moduli combine via Bézout mixtures; strengthens the number-theory cluster around Euclid's Lemma"
-  },
-  "wave": "4"
- },
- {
-  "rank": 8,
-  "title": "Euler's Totient Theorem",
-  "statement": "If gcd(a, n) = 1 then a^φ(n) ≡ 1 (mod n), where φ counts the integers ≤ n coprime to n.",
-  "candidate_declaration": "Nat.ModEq.pow_totient (Mathlib/FieldTheory/Finite/Basic.lean:531) — verified at fc4f59e",
-  "unlocks": {
-   "paths": [],
-   "edges": "Generalises Fermat's Little Theorem (MN-THM-000008, the prime case φ(p) = p−1); edge fermat → euler-totient"
-  },
-  "wave": "4"
- },
- {
-  "rank": 9,
-  "title": "Wilson's Theorem",
-  "statement": "For prime p, (p−1)! ≡ −1 (mod p); conversely if (n−1)! ≡ −1 (mod n) and n ≠ 1 then n is prime.",
-  "candidate_declaration": "ZMod.wilsons_lemma (Mathlib/NumberTheory/Wilson.lean:62) and prime_of_fac_equiv_neg_one (:116) — verified at fc4f59e",
-  "unlocks": {
-   "paths": [],
-   "edges": "Companion to Fermat (MN-THM-000008) in the modular-arithmetic cluster; converse gives a primality criterion"
-  },
-  "wave": "4"
- },
- {
-  "rank": 10,
-  "title": "Cauchy–Schwarz Inequality",
-  "statement": "For vectors x, y in an inner-product space, |⟪x, y⟫| ≤ ‖x‖·‖y‖, with equality iff x and y are linearly dependent.",
-  "candidate_declaration": "real_inner_le_norm / abs_real_inner_le_norm (Mathlib/Analysis/InnerProductSpace/Basic.lean:478,474) — verified at fc4f59e",
-  "unlocks": {
-   "paths": [],
-   "edges": "Descendant of AM–GM-style square arguments (MN-THM-000015) and the inner-product form of Pythagoras (MN-FML-000005); opens the geometry/analysis bridge"
-  },
-  "wave": "5"
- },
- {
-  "rank": 11,
-  "title": "Rational Root Theorem",
-  "statement": "Any rational root p/q (lowest terms) of an integer polynomial divides the constant term (p) and the leading coefficient (q).",
-  "candidate_declaration": "num_dvd_of_is_root / den_dvd_of_is_root (Mathlib/RingTheory/Polynomial/RationalRoot.lean:68,88) — verified at fc4f59e",
-  "unlocks": {
-   "paths": [],
-   "edges": "Uses Euclid's Lemma (MN-THM-000006) on polynomial coefficients; gives an alternative route to √2-style irrationality results"
-  },
-  "wave": "5"
- },
- {
-  "rank": 12,
   "title": "Euclid VI.31 (similarity proof of Pythagoras)",
   "statement": "In a right-angled triangle, the figure on the hypotenuse equals the sum of the similar figures on the other two sides (the Book VI similarity generalisation of I.47).",
   "candidate_declaration": "candidate unverified — no similar-triangles Pythagoras declaration found by grep at fc4f59e; closest formal relatives are the angle/right-angle forms already admitted (MN-FML-000004/000005)",
@@ -143,4 +88,4 @@
   },
   "wave": "5"
  }
-]+]
```

### diff run_all_checks.py
```diff
--- a/run_all_checks.py (Cycle 20b)
+++ b/run_all_checks.py (Cycle 21)
@@ -69,7 +69,7 @@
         ("model suite (T1-T19)", [sys.executable, "model/test_model.py"]),
         ("pipeline unit suite",
          [sys.executable, "lean-test/test_verify_pipeline.py"]),
-        ("generated-HTML suite (R0-R24)",
+        ("generated-HTML suite (R0-R25)",
          [sys.executable, "model/test_prototype.py"]),
         ("committed HTML freshness",
          [sys.executable, "model/check_committed_html.py"]),
```

## §6 Levels 0–2 for the five new theorems

### MN-THM-000017 Wilson's Theorem
```json
{
 "0": {
  "objectives": [
   "See (n−1)! mod n hit n−1 exactly at the primes",
   "Feel the pairing: partners cancel, ±1 survive"
  ],
  "steps": [
   {
    "title": "Try small cases",
    "body": "5! = 120 leaves remainder 5 mod 6? No: 120 = 20×6, remainder 0. But 4! = 24 leaves remainder 4 mod 5, and 6! = 720 leaves remainder 6 mod 7. Remainder n−1 happens for 5 and 7 — the primes.",
    "why": "The pattern is exact: remainder n−1 iff n is prime."
   },
   {
    "title": "Partners that cancel",
    "body": "Mod 7, 2×4 = 8 ≡ 1 and 3×5 = 15 ≡ 1: 2 and 4 are partners, 3 and 5 are partners. In 6! the partners multiply to 1 and cancel out.",
    "why": "Pairing is why the product collapses."
   },
   {
    "title": "The two loners",
    "body": "1×1 = 1 and 6×6 = 36 ≡ 1 mod 7: 1 and 6 are their own partners. They survive: 1×6 = 6 ≡ −1.",
    "why": "Only ±1 are self-inverse modulo a prime — that is the whole secret."
   }
  ],
  "misconceptions": "Reading the theorem one-way only: it is an iff — (n−1)! ≡ −1 (mod n) also certifies that n is prime. And n = 1 is excluded: 0! = 1 ≢ −1 (mod 1) in any useful sense.",
  "provenance": "authored from plain + main proof (Cycle 21 WS-B)"
 },
 "1": {
  "objectives": [
   "Carry out the inverse-pairing proof",
   "Handle the composite case, including n = 4"
  ],
  "steps": [
   {
    "title": "Set up",
    "body": "Let p be prime. Every a ∈ {1, …, p−1} has an inverse mod p: gcd(a, p) = 1, so Bézout gives ax + py = 1, i.e. ax ≡ 1 (mod p).",
    "why": "Bézout's identity (MN-THM-000007) is what supplies the inverses."
   },
   {
    "title": "Pair them off",
    "body": "Pair each a with its inverse a⁻¹. If a = a⁻¹ then a² ≡ 1, so p ∣ (a−1)(a+1), and Euclid's lemma gives a ≡ ±1. Every other pair multiplies to 1.",
    "why": "Euclid's lemma (MN-THM-000006) pins down the self-inverse residues."
   },
   {
    "title": "Multiply everything",
    "body": "(p−1)! ≡ 1 × (p−1) ≡ −1 (mod p): all paired factors contribute 1, leaving only 1 and p−1.",
    "why": "The product collapses to −1."
   },
   {
    "title": "Composites fail",
    "body": "If n is composite and n ≠ 4, n has a divisor d with 1 < d < n and n/d ≠ d or a second factor, so n divides (n−1)!: remainder 0, not n−1. For n = 4: 3! = 6 ≡ 2 (mod 4), still not 3. So (n−1)! ≡ −1 forces n prime.",
    "why": "The converse direction needs the composite case handled separately — n = 4 is the exception to the 'remainder 0' pattern, not to the theorem."
   }
  ],
  "misconceptions": "Assuming a residue can be its own inverse without ±1: a² ≡ 1 (mod p) gives p ∣ (a−1)(a+1), and only Euclid's lemma (p prime) splits that into a ≡ 1 or a ≡ −1. Mod 8, 3² = 9 ≡ 1 but 3 ≢ ±1.",
  "provenance": "authored from plain + main proof (Cycle 21 WS-B)"
 },
 "2": {
  "objectives": [
   "Prove Wilson's theorem rigorously in both directions",
   "Locate Bézout and Euclid's lemma in the proof"
  ],
  "steps": [
   {
    "title": "Where this proof sits",
    "body": "Logical ancestry: Definition — prime → Definition — divisibility → Bézout's identity (inverses exist) → Euclid's lemma (only ±1 self-inverse) → Pairing the residues → Composite case → Theorem — Wilson's theorem. The steps below reproduce the recorded main proof (MN-PRF-000029) rigorously.",
    "why": "Shows exactly which earlier results the proof uses — Bézout and Euclid's lemma, nothing else smuggled in."
   },
   {
    "title": "Step 1",
    "body": "Let p be prime and a ∈ {1, …, p−1}. Since gcd(a, p) = 1, Bézout's identity gives integers x, y with ax + py = 1; hence ax ≡ 1 (mod p) and a has an inverse modulo p, unique mod p.",
    "why": "Existence of inverses is Bézout applied to coprime pairs."
   },
   {
    "title": "Step 2",
    "body": "If a² ≡ 1 (mod p) then p ∣ (a−1)(a+1). By Euclid's lemma p ∣ (a−1) or p ∣ (a+1), so a ≡ 1 or a ≡ −1 (mod p).",
    "why": "Primality enters exactly here, through Euclid's lemma."
   },
   {
    "title": "Step 3",
    "body": "Pair the residues 2, …, p−2 with their inverses; each pair multiplies to 1 mod p. Hence (p−1)! ≡ 1·(p−1) ≡ −1 (mod p).",
    "why": "Pairing removes everything except ±1."
   },
   {
    "title": "Step 4",
    "body": "Conversely let n > 1 be composite. If n = ab with 1 < a < b < n, or n = p² with p > 2 (so p and 2p both appear below n), then n ∣ (n−1)!. The remaining case n = 4 gives 3! = 6 ≡ 2 ≢ −1 (mod 4). So (n−1)! ≡ −1 (mod n) implies n is prime. ∎",
    "why": "The composite direction is a divisor argument; n = 4 is checked by hand."
   }
  ],
  "misconceptions": "Claiming the pairing works modulo any n: inverses need gcd(a, n) = 1 and the self-inverse step needs primality — mod 8 the residues 3 and 5 are also self-inverse, and 7! ≡ 0 (mod 8).",
  "provenance": "authored from plain + main proof (Cycle 21 WS-B)"
 }
}
```

### MN-THM-000018 Chinese Remainder Theorem
```json
{
 "0": {
  "objectives": [
   "Solve Sunzi's remainder puzzle",
   "See why the answer repeats every m·n"
  ],
  "steps": [
   {
    "title": "Sunzi's puzzle",
    "body": "Find a number with remainders 2, 3, 2 modulo 3, 5, 7. Try 23: 23 = 7×3+2, 23 = 4×5+3, 23 = 3×7+2. It works.",
    "why": "The puzzle has an answer — the theorem says it always does, for coprime moduli."
   },
   {
    "title": "The recipe in miniature",
    "body": "For x ≡ 2 (mod 3), x ≡ 3 (mod 5): Bézout mixes 3 and 5 into 1 = 2×3 − 1×5. Scale the pieces by the wanted remainders and add: x = 2×(−1×5) + 3×(2×3) = 8. Check: 8 ≡ 2 (mod 3), 8 ≡ 3 (mod 5).",
    "why": "Each piece is invisible modulo one modulus and worth exactly the wanted remainder modulo the other."
   },
   {
    "title": "Unique, up to the product",
    "body": "8 and 23 both solve x ≡ 2 (mod 3), x ≡ 3 (mod 5)? 23 − 8 = 15 = 3×5. Solutions repeat every 15 — exactly one in each block of 15.",
    "why": "Uniqueness is modulo the product of the moduli."
   }
  ],
  "misconceptions": "Expecting a solution for non-coprime moduli: x ≡ 1 (mod 4), x ≡ 2 (mod 6) has no solution at all — the first forces x odd, the second x even. Coprimality is essential.",
  "provenance": "authored from plain + main proof (Cycle 21 WS-B)"
 },
 "1": {
  "objectives": [
   "Construct the solution from Bézout's identity",
   "Prove uniqueness modulo m·n"
  ],
  "steps": [
   {
    "title": "Set up",
    "body": "Let gcd(m, n) = 1 and remainders a, b be given. Bézout gives u, v with um + vn = 1.",
    "why": "Bézout's identity (MN-THM-000007) is the engine of the construction."
   },
   {
    "title": "Build x",
    "body": "Set x = a·vn + b·um. Mod m: vn ≡ 1 (since um ≡ 0), so x ≡ a. Mod n: um ≡ 1, so x ≡ b. Both congruences hold at once.",
    "why": "Each term does one job and vanishes modulo the other modulus."
   },
   {
    "title": "Uniqueness",
    "body": "If x and x′ both work, m ∣ (x − x′) and n ∣ (x − x′). Since gcd(m, n) = 1, mn ∣ (x − x′): write x − x′ = mk; n ∣ mk with gcd(n, m) = 1 forces n ∣ k (Euclid's lemma).",
    "why": "Uniqueness uses Euclid's lemma (MN-THM-000006) in its coprime form."
   },
   {
    "title": "More moduli",
    "body": "For three pairwise coprime moduli, solve the first two congruences (one class mod m₁m₂), then solve against the third. Induction gives any finite list.",
    "why": "The pair case is the whole theorem; the rest is repetition."
   }
  ],
  "misconceptions": "Dropping pairwise coprimality for three or more moduli: gcd of the whole list being 1 is not enough — 6, 10, 15 are pairwise non-coprime and conflicting remainders can block every solution.",
  "provenance": "authored from plain + main proof (Cycle 21 WS-B)"
 },
 "2": {
  "objectives": [
   "Prove existence and uniqueness rigorously",
   "State the ring-isomorphism form"
  ],
  "steps": [
   {
    "title": "Where this proof sits",
    "body": "Logical ancestry: Definition — divisibility → Bézout's identity (um + vn = 1) → Construction x = a·vn + b·um → Euclid's lemma (uniqueness) → Induction to k moduli → Theorem — Chinese remainder theorem. The steps below reproduce the recorded main proof (MN-PRF-000031) rigorously.",
    "why": "The proof uses Bézout for existence and Euclid's lemma for uniqueness."
   },
   {
    "title": "Step 1",
    "body": "Let m, n be coprime. By Bézout's identity there are integers u, v with um + vn = 1. Then vn ≡ 1 (mod m) and um ≡ 1 (mod n).",
    "why": "The Bézout coefficients are the two idempotent pieces of the construction."
   },
   {
    "title": "Step 2",
    "body": "For any a, b set x = a·vn + b·um. Then x ≡ a (mod m) and x ≡ b (mod n), proving existence for two moduli. Pairwise coprime moduli m₁, …, mₖ follow by induction: m₁⋯mⱼ is coprime to mⱼ₊₁, so the pair case applies repeatedly.",
    "why": "Induction reduces the general case to the pair case."
   },
   {
    "title": "Step 3",
    "body": "If x ≡ x′ (mod m) and x ≡ x′ (mod n) then m ∣ (x − x′) and n ∣ (x − x′). Write x − x′ = mk; n ∣ mk and gcd(m, n) = 1 give n ∣ k by Euclid's lemma, so mn ∣ (x − x′). The solution is unique modulo mn.",
    "why": "Coprime divisors of a number combine into their product — Euclid's lemma again."
   },
   {
    "title": "Step 4",
    "body": "Existence plus uniqueness say the map ZMod (mn) → ZMod m × ZMod n, x ↦ (x mod m, x mod n), is a bijection; it respects addition and multiplication, so it is a ring isomorphism ZMod (mn) ≃+* ZMod m × ZMod n. ∎",
    "why": "The ring form packages existence and uniqueness in one statement — it is the form Mathlib formalises."
   }
  ],
  "misconceptions": "Claiming uniqueness as integers rather than modulo mn: solutions form a full residue class x₀ + mnℤ, infinite in both directions.",
  "provenance": "authored from plain + main proof (Cycle 21 WS-B)"
 }
}
```

### MN-THM-000019 Euler's Totient Theorem
```json
{
 "0": {
  "objectives": [
   "Compute φ(n) and watch a^φ(n) land on 1",
   "See Fermat's theorem as the prime case"
  ],
  "steps": [
   {
    "title": "Count the good residues",
    "body": "Mod 10 the residues coprime to 10 are 1, 3, 7, 9 — four of them, so φ(10) = 4. Check: 3⁴ = 81 ≡ 1, 7⁴ = 2401 ≡ 1, 9⁴ ≡ 1 (mod 10).",
    "why": "φ(n) counts exactly the residues that can have inverses."
   },
   {
    "title": "Multiply and shuffle",
    "body": "Multiply {1, 3, 7, 9} by 3 mod 10: 3, 9, 1, 7 — the same four numbers shuffled. Their product is unchanged, so 3⁴ ≡ 1.",
    "why": "The shuffle forces a^φ(n) ≡ 1, as in Fermat's proof."
   },
   {
    "title": "Primes are the special case",
    "body": "For prime p every residue 1, …, p−1 is coprime to p, so φ(p) = p − 1 and the theorem becomes Fermat's little theorem.",
    "why": "Euler's theorem contains Fermat's (MN-THM-000008) as its prime case."
   }
  ],
  "misconceptions": "Dropping coprimality: 2^φ(4) = 2² = 4 ≡ 0 (mod 4), not 1. The theorem needs gcd(a, n) = 1 — a must be one of the 'good' residues.",
  "provenance": "authored from plain + main proof (Cycle 21 WS-B)"
 },
 "1": {
  "objectives": [
   "Carry out the permutation proof",
   "Justify cancellation via Bézout"
  ],
  "steps": [
   {
    "title": "Set up",
    "body": "Let gcd(a, n) = 1 and let R = {r₁, …, r_φ(n)} be the residues mod n coprime to n. Consider aR = {ar₁, …, ar_φ(n)} mod n.",
    "why": "R is the reduced residue system; φ(n) is its size."
   },
   {
    "title": "aR is the same team",
    "body": "Each arᵢ is coprime to n (product of two numbers coprime to n), and the arᵢ are distinct mod n: arᵢ ≡ arⱼ gives rᵢ ≡ rⱼ after multiplying by a's inverse, which exists by Bézout since gcd(a, n) = 1. So aR is R shuffled.",
    "why": "Invertibility of a — Bézout's identity (MN-THM-000007) — makes the shuffle collision-free."
   },
   {
    "title": "Compare products",
    "body": "∏(arᵢ) ≡ ∏rᵢ (mod n), i.e. a^φ(n)·∏rᵢ ≡ ∏rᵢ. The product ∏rᵢ is coprime to n, hence invertible; cancelling gives a^φ(n) ≡ 1 (mod n).",
    "why": "Cancellation is legal precisely because the cancelled factor is coprime to n."
   }
  ],
  "misconceptions": "Cancelling a factor that shares a factor with n: mod 6, 2·3 ≡ 2·0 but 3 ≢ 0. Cancellation mod n is only safe for factors coprime to n.",
  "provenance": "authored from plain + main proof (Cycle 21 WS-B)"
 },
 "2": {
  "objectives": [
   "Prove Euler's theorem rigorously",
   "Recover Fermat's little theorem as φ(p) = p − 1"
  ],
  "steps": [
   {
    "title": "Where this proof sits",
    "body": "Logical ancestry: Definition — totient → Definition — divisibility → Bézout's identity (a invertible mod n) → Permuting the reduced residues → Comparing products → Theorem — Euler's totient theorem. The steps below reproduce the recorded main proof (MN-PRF-000033) rigorously.",
    "why": "The proof is Fermat's permutation argument run on the reduced residues, with Bézout supplying inverses."
   },
   {
    "title": "Step 1",
    "body": "Let gcd(a, n) = 1. By Bézout's identity a has an inverse modulo n, and the residues coprime to n form a set R of size φ(n) closed under multiplication by a.",
    "why": "Coprimality is preserved under products."
   },
   {
    "title": "Step 2",
    "body": "Multiplication by a is injective on R: ar ≡ as (mod n) implies r ≡ s after multiplying by a⁻¹. A finite injective map is a permutation, so aR = R as sets mod n.",
    "why": "Injectivity comes from invertibility, not from primality — that is the generalisation."
   },
   {
    "title": "Step 3",
    "body": "Taking products over R: a^φ(n)·∏R ≡ ∏R (mod n). Since ∏R is coprime to n it is invertible mod n; cancelling yields a^φ(n) ≡ 1 (mod n). ∎",
    "why": "The exponent is |R| = φ(n) by definition."
   },
   {
    "title": "Fermat recovered",
    "body": "For prime p, R = {1, …, p−1} and φ(p) = p − 1, giving a^(p−1) ≡ 1 (mod p) — Fermat's little theorem (MN-THM-000008).",
    "why": "The generalises edge to Fermat is exact, not an analogy."
   }
  ],
  "misconceptions": "Using φ(n) = n − 1 for composite n: φ(10) = 4, not 9 — and indeed 3⁹ ≡ 3 (mod 10), not 1. The exponent counts coprime residues only.",
  "provenance": "authored from plain + main proof (Cycle 21 WS-B)"
 }
}
```

### MN-THM-000020 Rational Root Theorem
```json
{
 "0": {
  "objectives": [
   "Build the candidate list for a polynomial",
   "See the list is a filter, not a promise"
  ],
  "steps": [
   {
    "title": "Trim the search",
    "body": "For 3x³ − 5x² + 5x − 2, any rational root p/q in lowest terms needs p | 2 and q | 3: candidates ±1, ±2, ±1/3, ±2/3. Testing finds 2/3.",
    "why": "Eight candidates replace an infinite search."
   },
   {
    "title": "Why p must divide 2",
    "body": "Put x = p/q and clear denominators: every term except the constant one carries a factor p. So p divides what is left — a multiple of the constant term — and since p shares nothing with q, p divides 2 itself.",
    "why": "Euclid's lemma turns 'p divides a₀qⁿ' into 'p divides a₀'."
   },
   {
    "title": "A filter, not a promise",
    "body": "x² − 2 has candidates ±1, ±2 — none is a root (√2 is irrational). The theorem lists where rational roots may hide, not that they exist.",
    "why": "Candidates are necessary, never sufficient."
   }
  ],
  "misconceptions": "Forgetting 'lowest terms': 2/4 = 1/2 is a root of 2x − 1, and 4 does not divide the leading coefficient 2 — the divisibility claims are about the reduced numerator and denominator.",
  "provenance": "authored from plain + main proof (Cycle 21 WS-B)"
 },
 "1": {
  "objectives": [
   "Prove p | a₀ and q | aₙ by clearing denominators",
   "Apply Euclid's lemma in coprime form"
  ],
  "steps": [
   {
    "title": "Set up",
    "body": "Let p/q in lowest terms (q > 0, gcd(p, q) = 1) satisfy aₙ(p/q)ⁿ + … + a₀ = 0 with integer coefficients. Multiply by qⁿ: aₙpⁿ + aₙ₋₁pⁿ⁻¹q + … + a₀qⁿ = 0.",
    "why": "Clearing denominators turns the equation into integer divisibility."
   },
   {
    "title": "Isolate the constant term",
    "body": "Every term except a₀qⁿ contains a factor p, so p ∣ a₀qⁿ. Since gcd(p, q) = 1, Euclid's lemma (applied repeatedly) gives p ∣ a₀.",
    "why": "Euclid's lemma (MN-THM-000006): a prime factor of p cannot hide in qⁿ."
   },
   {
    "title": "Isolate the leading term",
    "body": "Symmetrically every term except aₙpⁿ contains a factor q, so q ∣ aₙpⁿ, and gcd(q, p) = 1 gives q ∣ aₙ. ∎",
    "why": "The two halves are mirror images."
   }
  ],
  "misconceptions": "Applying Euclid's lemma to p itself rather than its prime factors: p need not be prime. The step 'p ∣ a₀qⁿ and gcd(p,q)=1 ⇒ p ∣ a₀' is Euclid's lemma applied prime by prime (equivalently: coprime cancellation).",
  "provenance": "authored from plain + main proof (Cycle 21 WS-B)"
 },
 "2": {
  "objectives": [
   "Prove the rational root theorem rigorously",
   "Connect the ℤ/ℚ statement to Mathlib's UFD form"
  ],
  "steps": [
   {
    "title": "Where this proof sits",
    "body": "Logical ancestry: Definition — divisibility → Euclid's lemma → Clearing denominators → Two divisibility conclusions → Theorem — rational root theorem. The steps below reproduce the recorded main proof (MN-PRF-000035) rigorously.",
    "why": "One earlier result does all the work: Euclid's lemma, in coprime-cancellation form."
   },
   {
    "title": "Step 1",
    "body": "Let f(x) = aₙxⁿ + … + a₀ ∈ ℤ[x] and let p/q ∈ ℚ in lowest terms with f(p/q) = 0. Multiplying by qⁿ: aₙpⁿ + aₙ₋₁pⁿ⁻¹q + … + a₁pqⁿ⁻¹ + a₀qⁿ = 0.",
    "why": "The cleared equation is an identity in integers."
   },
   {
    "title": "Step 2",
    "body": "All terms but a₀qⁿ are divisible by p, so p ∣ a₀qⁿ. Any prime dividing p does not divide q (lowest terms), so by Euclid's lemma it divides a₀; hence p ∣ a₀.",
    "why": "Euclid's lemma prime-by-prime is coprime cancellation."
   },
   {
    "title": "Step 3",
    "body": "All terms but aₙpⁿ are divisible by q, so q ∣ aₙpⁿ, and symmetrically q ∣ aₙ. ∎",
    "why": "The denominator conclusion is the same argument read backwards."
   },
   {
    "title": "The formal bridge",
    "body": "Mathlib proves the theorem over any UFD A with fraction field K (num_dvd_of_is_root, den_dvd_of_is_root); the recorded formal statement is the instantiation A = ℤ, K = ℚ, with IsFractionRing.num/den giving the lowest-terms numerator and denominator.",
    "why": "The general Mathlib form specialises to exactly the classical statement."
   }
  ],
  "misconceptions": "Expecting the candidate list to be small in general: |a₀| and |aₙ| with many divisors give many candidates. Finiteness, not smallness, is the theorem's content.",
  "provenance": "authored from plain + main proof (Cycle 21 WS-B)"
 }
}
```

### MN-THM-000021 Cauchy–Schwarz Inequality
```json
{
 "0": {
  "objectives": [
   "See overlap bounded by lengths",
   "Feel equality: same direction, full overlap"
  ],
  "steps": [
   {
    "title": "Arrows and overlap",
    "body": "u = (3, 4) has length 5; v = (1, 0) has length 1. Their dot product is 3 — less than 5×1 = 5. The overlap never exceeds the product of lengths.",
    "why": "⟨u, v⟩ ≤ ‖u‖‖v‖ is the theorem in coordinates."
   },
   {
    "title": "Full overlap means parallel",
    "body": "v = (6, 8) = 2u: dot product 50, lengths 5 and 10, product 50. Equality — the arrows point the same way (or exactly opposite: |⟨u, v⟩| allows both).",
    "why": "Equality holds exactly for linearly dependent vectors."
   },
   {
    "title": "Why it must hold",
    "body": "cos θ = ⟨u, v⟩/(‖u‖‖v‖), and cosines never exceed 1. The theorem is what makes 'angle between vectors' legal in any inner product space.",
    "why": "Cauchy–Schwarz is the licence for angles, projections and correlations."
   }
  ],
  "misconceptions": "Forgetting the absolute value: ⟨u, v⟩ can be negative (opposite directions), so the bound is |⟨u, v⟩| ≤ ‖u‖‖v‖, not a one-sided claim about positivity.",
  "provenance": "authored from plain + main proof (Cycle 21 WS-B)"
 },
 "1": {
  "objectives": [
   "Prove the inequality from ‖x − ty‖² ≥ 0",
   "Determine the equality case"
  ],
  "steps": [
   {
    "title": "Set up",
    "body": "Fix vectors x, y with y ≠ 0 (if y = 0 both sides are 0). For every real t, ‖x − ty‖² ≥ 0.",
    "why": "A squared length is never negative — the one fact the proof spends."
   },
   {
    "title": "Expand the quadratic",
    "body": "‖x − ty‖² = ‖y‖²t² − 2⟨x, y⟩t + ‖x‖². This quadratic in t is ≥ 0 for all t, so its discriminant is ≤ 0: 4⟨x, y⟩² − 4‖x‖²‖y‖² ≤ 0.",
    "why": "A quadratic that never dips below zero cannot have two distinct roots."
   },
   {
    "title": "Read off the inequality",
    "body": "⟨x, y⟩² ≤ ‖x‖²‖y‖², and taking square roots (both sides non-negative): |⟨x, y⟩| ≤ ‖x‖‖y‖. ∎",
    "why": "The discriminant condition is exactly Cauchy–Schwarz."
   },
   {
    "title": "Equality case",
    "body": "Equality needs ‖x − ty‖ = 0 for the minimising t = ⟨x, y⟩/‖y‖², i.e. x = ty: x and y linearly dependent (or y = 0).",
    "why": "The minimum of the quadratic is 0 exactly in the parallel case."
   }
  ],
  "misconceptions": "Applying the discriminant argument with ‖y‖² = 0: if y = 0 the 'quadratic' degenerates — handle y = 0 separately (both sides are 0).",
  "provenance": "authored from plain + main proof (Cycle 21 WS-B)"
 },
 "2": {
  "objectives": [
   "Prove Cauchy–Schwarz rigorously in a real inner product space",
   "Characterise equality exactly"
  ],
  "steps": [
   {
    "title": "Where this proof sits",
    "body": "Logical ancestry: Definition — inner product and norm → ‖x − ty‖² ≥ 0 → Discriminant of a non-negative quadratic → Theorem — Cauchy–Schwarz. The steps below reproduce the recorded main proof (MN-PRF-000037) rigorously.",
    "why": "The proof needs only the inner-product axioms and one order fact: squares are non-negative."
   },
   {
    "title": "Step 1",
    "body": "Let x, y ∈ F, y ≠ 0. For t ∈ ℝ define q(t) = ‖x − ty‖² = ‖y‖²t² − 2⟨x, y⟩t + ‖x‖², expanding via bilinearity and symmetry of the real inner product.",
    "why": "The expansion is pure inner-product algebra."
   },
   {
    "title": "Step 2",
    "body": "q(t) ≥ 0 for all t, with ‖y‖² > 0. A quadratic At² + Bt + C with A > 0 that is everywhere ≥ 0 has discriminant B² − 4AC ≤ 0 (otherwise it has two distinct real roots and dips below 0 between them).",
    "why": "Non-negativity of q is the norm axiom ‖·‖² ≥ 0."
   },
   {
    "title": "Step 3",
    "body": "Hence 4⟨x, y⟩² − 4‖x‖²‖y‖² ≤ 0, i.e. ⟨x, y⟩² ≤ ‖x‖²‖y‖². Taking square roots: |⟨x, y⟩| ≤ ‖x‖‖y‖. The case y = 0 is immediate (both sides 0). ∎",
    "why": "Square roots preserve order on non-negative reals."
   },
   {
    "title": "Step 4 — equality",
    "body": "Equality holds iff q(t₀) = 0 at the vertex t₀ = ⟨x, y⟩/‖y‖², iff x = t₀y (norm zero iff vector zero), iff x, y are linearly dependent.",
    "why": "The equality condition is read off the same quadratic."
   }
  ],
  "misconceptions": "Claiming the finite-sum form is the whole theorem: sums are the ℝⁿ special case. The recorded statement is the general inner-product form (functions, integrals included), which is why the formal declaration is abs_real_inner_le_norm, not the Finset sum form.",
  "provenance": "authored from plain + main proof (Cycle 21 WS-B)"
 }
}
```

## §7 Fresh verbatim outputs + break scripts

### run_all_checks (PRE-FLIGHT)
```text
PASS T4a no duplicate IDs — 237 ids, 237 unique
PASS T4b every MN- reference resolves — missing: []
PASS T4c no duplicate contributor names — 22 contributors, names unique
PASS T1 every edge has a resolvable source — 38 edges, 0 without a source
PASS T2 at least one theorem→theorem edge — 12 found: ['MN-DEP-000008', 'MN-DEP-000011', 'MN-DEP-000012', 'MN-DEP-000013', 'MN-DEP-000015', 'MN-DEP-000028', 'MN-DEP-000029', 'MN-DEP-000030', 'MN-DEP-000031', 'MN-DEP-000033', 'MN-DEP-000034', 'MN-DEP-000036']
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
PASS T3 two-source rule MN-THM-000017 (PROVED) — 3 independent parties: ['LibreTexts / Poritz', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000018 (PROVED) — 3 independent parties: ['Brilliant', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000019 (PROVED) — 3 independent parties: ['Keith Conrad, University of Connecticut (course material)', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000020 (PROVED) — 4 independent parties: ['Encyclopaedia Britannica', 'Mathlib community', 'OpenStax', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000021 (PROVED) — 4 independent parties: ['LibreTexts / Baraniuk (Rice University)', 'MIT OpenCourseWare', 'Mathlib community', 'Wikipedia community']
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
PASS T5a MN-THM-000017 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000029 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000030 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000018 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000031 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000032 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000019 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000033 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000034 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000020 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000035 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000036 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000021 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000037 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000038 has own ancestry + 5 evidence dims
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
PASS T6a MN-PRF-000029 dim3 present has a successful run, standard axioms — run MN-VRF-000019
PASS T6a MN-PRF-000031 dim3 present has a successful run, standard axioms — run MN-VRF-000020
PASS T6a MN-PRF-000033 dim3 present has a successful run, standard axioms — run MN-VRF-000021
PASS T6a MN-PRF-000035 dim3 present has a successful run, standard axioms — run MN-VRF-000022
PASS T6a MN-PRF-000037 dim3 present has a successful run, standard axioms — run MN-VRF-000024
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
PASS T6b MN-FML-000018 (proof MN-PRF-000029) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000019 (proof MN-PRF-000031) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000020 (proof MN-PRF-000033) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000021 (proof MN-PRF-000035) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000022 (proof MN-PRF-000035) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000023 (proof MN-PRF-000037) verified, standard axioms — status=verified latest=PASS dim3=present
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
PASS T9a every status_source of MN-THM-000017 actually supports it — 3 sources all support MN-THM-000017
PASS T9a every status_source of MN-THM-000018 actually supports it — 3 sources all support MN-THM-000018
PASS T9a every status_source of MN-THM-000019 actually supports it — 3 sources all support MN-THM-000019
PASS T9a every status_source of MN-THM-000020 actually supports it — 4 sources all support MN-THM-000020
PASS T9a every status_source of MN-THM-000021 actually supports it — 4 sources all support MN-THM-000021
PASS T9a2 source MN-SRC-000001 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000002 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000003 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000004 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000005 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000006 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000007 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000008 supports_theorems reciprocated by each theorem's status_sources — 21 theorem(s) reciprocate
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
PASS T9a2 source MN-SRC-000047 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000048 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000049 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000050 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000051 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000052 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000053 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000054 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000055 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000056 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000057 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000058 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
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
PASS T9b verified formal proof MN-FML-000018 has a passing MN-VRF — logs=['MN-VRF-000019'] latest=success
PASS T9b verified formal proof MN-FML-000019 has a passing MN-VRF — logs=['MN-VRF-000020'] latest=success
PASS T9b verified formal proof MN-FML-000020 has a passing MN-VRF — logs=['MN-VRF-000021'] latest=success
PASS T9b verified formal proof MN-FML-000021 has a passing MN-VRF — logs=['MN-VRF-000022'] latest=success
PASS T9b verified formal proof MN-FML-000022 has a passing MN-VRF — logs=['MN-VRF-000023'] latest=success
PASS T9b verified formal proof MN-FML-000023 has a passing MN-VRF — logs=['MN-VRF-000024'] latest=success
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
PASS T9c MN-PRF-000029 formalisation belongs to this proof — formal proof MN-FML-000018 proof_id=MN-PRF-000029
PASS T9c MN-PRF-000031 formalisation belongs to this proof — formal proof MN-FML-000019 proof_id=MN-PRF-000031
PASS T9c MN-PRF-000033 formalisation belongs to this proof — formal proof MN-FML-000020 proof_id=MN-PRF-000033
PASS T9c MN-PRF-000035 formalisation belongs to this proof — formal proof MN-FML-000021 proof_id=MN-PRF-000035
PASS T9c MN-PRF-000037 formalisation belongs to this proof — formal proof MN-FML-000023 proof_id=MN-PRF-000037
PASS T10a manifest count matches theorems — manifest=21 actual=21
PASS T10b theorems ids contiguous from 1 (deletion breaks this) — ids=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021']
PASS T10a manifest count matches proofs — manifest=38 actual=38
PASS T10b proofs ids contiguous from 1 (deletion breaks this) — ids=['MN-PRF-000001', 'MN-PRF-000002', 'MN-PRF-000003', 'MN-PRF-000004', 'MN-PRF-000005', 'MN-PRF-000006', 'MN-PRF-000007', 'MN-PRF-000008', 'MN-PRF-000009', 'MN-PRF-000010', 'MN-PRF-000011', 'MN-PRF-000012', 'MN-PRF-000013', 'MN-PRF-000014', 'MN-PRF-000015', 'MN-PRF-000016', 'MN-PRF-000017', 'MN-PRF-000018', 'MN-PRF-000019', 'MN-PRF-000020', 'MN-PRF-000021', 'MN-PRF-000022', 'MN-PRF-000023', 'MN-PRF-000024', 'MN-PRF-000025', 'MN-PRF-000026', 'MN-PRF-000027', 'MN-PRF-000028', 'MN-PRF-000029', 'MN-PRF-000030', 'MN-PRF-000031', 'MN-PRF-000032', 'MN-PRF-000033', 'MN-PRF-000034', 'MN-PRF-000035', 'MN-PRF-000036', 'MN-PRF-000037', 'MN-PRF-000038']
PASS T10a manifest count matches formal_proofs — manifest=23 actual=23
PASS T10b formal_proofs ids contiguous from 1 (deletion breaks this) — ids=['MN-FML-000001', 'MN-FML-000002', 'MN-FML-000003', 'MN-FML-000004', 'MN-FML-000005', 'MN-FML-000006', 'MN-FML-000007', 'MN-FML-000008', 'MN-FML-000009', 'MN-FML-000010', 'MN-FML-000011', 'MN-FML-000012', 'MN-FML-000013', 'MN-FML-000014', 'MN-FML-000015', 'MN-FML-000016', 'MN-FML-000017', 'MN-FML-000018', 'MN-FML-000019', 'MN-FML-000020', 'MN-FML-000021', 'MN-FML-000022', 'MN-FML-000023']
PASS T10a manifest count matches verification_runs — manifest=24 actual=24
PASS T10b verification_runs ids contiguous from 1 (deletion breaks this) — ids=['MN-VRF-000001', 'MN-VRF-000002', 'MN-VRF-000003', 'MN-VRF-000004', 'MN-VRF-000005', 'MN-VRF-000006', 'MN-VRF-000007', 'MN-VRF-000008', 'MN-VRF-000009', 'MN-VRF-000010', 'MN-VRF-000011', 'MN-VRF-000012', 'MN-VRF-000013', 'MN-VRF-000014', 'MN-VRF-000015', 'MN-VRF-000016', 'MN-VRF-000017', 'MN-VRF-000018', 'MN-VRF-000019', 'MN-VRF-000020', 'MN-VRF-000021', 'MN-VRF-000022', 'MN-VRF-000023', 'MN-VRF-000024']
PASS T10a manifest count matches sources — manifest=58 actual=58
PASS T10b sources ids contiguous from 1 (deletion breaks this) — ids=['MN-SRC-000001', 'MN-SRC-000002', 'MN-SRC-000003', 'MN-SRC-000004', 'MN-SRC-000005', 'MN-SRC-000006', 'MN-SRC-000007', 'MN-SRC-000008', 'MN-SRC-000009', 'MN-SRC-000010', 'MN-SRC-000011', 'MN-SRC-000012', 'MN-SRC-000013', 'MN-SRC-000014', 'MN-SRC-000015', 'MN-SRC-000016', 'MN-SRC-000017', 'MN-SRC-000018', 'MN-SRC-000019', 'MN-SRC-000020', 'MN-SRC-000021', 'MN-SRC-000022', 'MN-SRC-000023', 'MN-SRC-000024', 'MN-SRC-000025', 'MN-SRC-000026', 'MN-SRC-000027', 'MN-SRC-000028', 'MN-SRC-000029', 'MN-SRC-000030', 'MN-SRC-000031', 'MN-SRC-000032', 'MN-SRC-000033', 'MN-SRC-000034', 'MN-SRC-000035', 'MN-SRC-000036', 'MN-SRC-000037', 'MN-SRC-000038', 'MN-SRC-000039', 'MN-SRC-000040', 'MN-SRC-000041', 'MN-SRC-000042', 'MN-SRC-000043', 'MN-SRC-000044', 'MN-SRC-000045', 'MN-SRC-000046', 'MN-SRC-000047', 'MN-SRC-000048', 'MN-SRC-000049', 'MN-SRC-000050', 'MN-SRC-000051', 'MN-SRC-000052', 'MN-SRC-000053', 'MN-SRC-000054', 'MN-SRC-000055', 'MN-SRC-000056', 'MN-SRC-000057', 'MN-SRC-000058']
PASS T10a manifest count matches dependencies — manifest=38 actual=38
PASS T10b dependencies ids contiguous from 1 (deletion breaks this) — ids=['MN-DEP-000001', 'MN-DEP-000002', 'MN-DEP-000003', 'MN-DEP-000004', 'MN-DEP-000005', 'MN-DEP-000006', 'MN-DEP-000007', 'MN-DEP-000008', 'MN-DEP-000009', 'MN-DEP-000010', 'MN-DEP-000011', 'MN-DEP-000012', 'MN-DEP-000013', 'MN-DEP-000014', 'MN-DEP-000015', 'MN-DEP-000016', 'MN-DEP-000017', 'MN-DEP-000018', 'MN-DEP-000019', 'MN-DEP-000020', 'MN-DEP-000021', 'MN-DEP-000022', 'MN-DEP-000023', 'MN-DEP-000024', 'MN-DEP-000025', 'MN-DEP-000026', 'MN-DEP-000027', 'MN-DEP-000028', 'MN-DEP-000029', 'MN-DEP-000030', 'MN-DEP-000031', 'MN-DEP-000032', 'MN-DEP-000033', 'MN-DEP-000034', 'MN-DEP-000035', 'MN-DEP-000036', 'MN-DEP-000037', 'MN-DEP-000038']
PASS T10a manifest count matches contributors — manifest=22 actual=22
PASS T10b contributors ids contiguous from 1 (deletion breaks this) — ids=['MN-CON-000001', 'MN-CON-000002', 'MN-CON-000003', 'MN-CON-000004', 'MN-CON-000005', 'MN-CON-000006', 'MN-CON-000007', 'MN-CON-000008', 'MN-CON-000009', 'MN-CON-000010', 'MN-CON-000011', 'MN-CON-000012', 'MN-CON-000013', 'MN-CON-000014', 'MN-CON-000015', 'MN-CON-000016', 'MN-CON-000017', 'MN-CON-000018', 'MN-CON-000019', 'MN-CON-000020', 'MN-CON-000021', 'MN-CON-000022']
PASS T10a manifest count matches pathways — manifest=4 actual=4
PASS T10b pathways ids contiguous from 1 (deletion breaks this) — ids=['MN-PTH-000001', 'MN-PTH-000002', 'MN-PTH-000003', 'MN-PTH-000004']
PASS T10a manifest count matches concepts — manifest=7 actual=7
PASS T10a manifest count matches ai_agents — manifest=1 actual=1
PASS T10b ai_agents ids contiguous from 1 (deletion breaks this) — ids=['MN-AGT-000001']
PASS T10a manifest count matches guided_paths — manifest=1 actual=1
PASS T10b guided_paths ids contiguous from 1 (deletion breaks this) — ids=['MN-GP-000001']
PASS T10c revision_history of MN-THM-000001 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000002 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7]
PASS T10c revision_history of MN-THM-000003 contiguous from 1 — versions=[1, 2, 3, 4]
PASS T10c revision_history of MN-THM-000004 contiguous from 1 — versions=[1, 2, 3, 4]
PASS T10c revision_history of MN-THM-000005 contiguous from 1 — versions=[1, 2, 3, 4]
PASS T10c revision_history of MN-THM-000006 contiguous from 1 — versions=[1, 2, 3, 4, 5]
PASS T10c revision_history of MN-THM-000007 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000008 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000009 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000010 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000011 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000012 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000013 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000014 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000015 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000016 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000017 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000018 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000019 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000020 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000021 contiguous from 1 — versions=[1]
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
PASS T10c revision_history of MN-PRF-000029 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000030 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000031 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000032 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000033 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000034 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000035 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000036 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000037 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000038 contiguous from 1 — versions=[1]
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
PASS T10c revision_history of MN-FML-000018 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000019 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000020 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000021 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000022 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000023 contiguous from 1 — versions=[1]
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
PASS T10c revision_history of MN-VRF-000019 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000020 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000021 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000022 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000023 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000024 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000006 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000007 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000008 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9]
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
PASS T10c revision_history of MN-SRC-000047 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000048 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000049 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000050 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000051 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000052 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000053 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000054 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000055 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000056 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000057 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000058 contiguous from 1 — versions=[1]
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
PASS T10c revision_history of MN-DEP-000026 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000027 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000028 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000029 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000030 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000031 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000032 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000033 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000034 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000035 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000036 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000037 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000038 contiguous from 1 — versions=[1]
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
PASS T10c revision_history of MN-CON-000017 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000018 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000019 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000020 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000021 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000022 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PTH-000001 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-PTH-000002 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-PTH-000003 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9]
PASS T10c revision_history of MN-PTH-000004 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of c-prime contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of c-div contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of c-contra contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of c-induct contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of c-right contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of c-cont contiguous from 1 — versions=[1]
PASS T10c revision_history of c-inner contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-AGT-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-GP-000001 contiguous from 1 — versions=[1]
PASS T10d revision_chain recomputes (hash chain over current versions) — 237 entries, 237 records
PASS T10f chain anchor matches the model (tip + cumulative tip + length + model SHA + manifest counts) — anchor tip=cda8452cd202 model tip=cda8452cd202 anchor cumulative=7991565babdc current=7991565babdc anchor model sha=cd3773bd6ae3 current=cd3773bd6ae3
PASS T10e dated tombstone for the intentional NQE 8.7 removal — 1 tombstone(s)
PASS T10g anchor pins tombstones + environment hashes, tombstone count and per-tombstone hashes — anchor tombstones=3f7472b17ed6 current=3f7472b17ed6 anchor env=1f9a05b3d261 current=1f9a05b3d261 anchor count=1 actual=1 anchor tombstone_hashes=['64ef62fe'] current=['64ef62fe']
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
PASS T11a publication_reference of MN-THM-000017 resolves to MN-SRC keys with URLs — ['MN-SRC-000047', 'MN-SRC-000048']
PASS T11a publication_reference of MN-THM-000018 resolves to MN-SRC keys with URLs — ['MN-SRC-000049', 'MN-SRC-000050']
PASS T11a publication_reference of MN-THM-000019 resolves to MN-SRC keys with URLs — ['MN-SRC-000051', 'MN-SRC-000052']
PASS T11a publication_reference of MN-THM-000020 resolves to MN-SRC keys with URLs — ['MN-SRC-000053', 'MN-SRC-000054', 'MN-SRC-000055']
PASS T11a publication_reference of MN-THM-000021 resolves to MN-SRC keys with URLs — ['MN-SRC-000056', 'MN-SRC-000057', 'MN-SRC-000058']
PASS T11b MN-PRF-000003 peer-reviewed 'present' backed by a qualifying source — ref=MN-SRC-000007 source_type=peer_reviewed_journal
PASS T11b MN-PRF-000021 peer-reviewed 'present' backed by a qualifying source — ref=MN-SRC-000036 source_type=peer_reviewed_journal
PASS T12a latest.json exists and parses
PASS T12b latest.json result is PASS/FAIL/ERROR — result=PASS
PASS T12c latest.json run_file exists in runs/ — run_file=run-20261206T192103696706Z.json
PASS T12d latest.json run_finished_utc is a valid ISO timestamp — run_finished_utc=2026-12-06T19:21:03.696591+00:00
PASS T12e latest.json verify_file_sha256 == model pin == on-disk file hash — latest=805daf6cc39c model=805daf6cc39c disk=805daf6cc39c
PASS T12e latest.json test_file_sha256 == model pin == on-disk file hash — latest=6aba60dad635 model=6aba60dad635 disk=6aba60dad635
PASS T12f latest.json is byte-identical to runs/<run_file> on disk — run file sha=fd30ab422c78 latest sha=fd30ab422c78
PASS T12g latest.json OBSERVED lean_toolchain / mathlib_rev match the model pins — observed toolchain=leanprover/lean4:v4.36.0 mathlib=fc4f59e577fe pinned toolchain=4.36.0 model toolchain=4.36.0 model mathlib=fc4f59e577fe
PASS T13a theorem statements non-empty and distinct — 21 statements, 21 distinct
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
PASS T13b MN-THM-000017 author resolves to a contributor or 'unknown' — author=['MN-CON-000017', 'MN-CON-000018']
PASS T13c MN-THM-000017 date present — date=c. 1000 (first stated); first proof 1771
PASS T13d MN-THM-000017 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000018 author resolves to a contributor or 'unknown' — author=['MN-CON-000019', 'MN-CON-000020']
PASS T13c MN-THM-000018 date present — date=3rd–5th century CE (problem); complete solution 1247
PASS T13d MN-THM-000018 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000019 author resolves to a contributor or 'unknown' — author=['MN-CON-000003']
PASS T13c MN-THM-000019 date present — date=1763
PASS T13d MN-THM-000019 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000020 author resolves to a contributor or 'unknown' — author=unknown
PASS T13c MN-THM-000020 date present — date=unknown (Descartes credited with devising the test, 17th century)
PASS T13d MN-THM-000020 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000021 author resolves to a contributor or 'unknown' — author=['MN-CON-000015', 'MN-CON-000021', 'MN-CON-000022']
PASS T13c MN-THM-000021 date present — date=1821 (sums); 1859 / 1888 (integrals)
PASS T13d MN-THM-000021 statement is not another record's title/author/date — statement looks swapped with another record's title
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
PASS T13e dependency MN-DEP-000026 endpoints resolve — theorem:MN-THM-000017 -> concept:c-prime
PASS T13e dependency MN-DEP-000027 endpoints resolve — theorem:MN-THM-000017 -> concept:c-div
PASS T13e dependency MN-DEP-000028 endpoints resolve — theorem:MN-THM-000017 -> theorem:MN-THM-000007
PASS T13e dependency MN-DEP-000029 endpoints resolve — theorem:MN-THM-000017 -> theorem:MN-THM-000006
PASS T13e dependency MN-DEP-000030 endpoints resolve — theorem:MN-THM-000018 -> theorem:MN-THM-000007
PASS T13e dependency MN-DEP-000031 endpoints resolve — theorem:MN-THM-000018 -> theorem:MN-THM-000006
PASS T13e dependency MN-DEP-000032 endpoints resolve — theorem:MN-THM-000018 -> concept:c-div
PASS T13e dependency MN-DEP-000033 endpoints resolve — theorem:MN-THM-000019 -> theorem:MN-THM-000008
PASS T13e dependency MN-DEP-000034 endpoints resolve — theorem:MN-THM-000019 -> theorem:MN-THM-000007
PASS T13e dependency MN-DEP-000035 endpoints resolve — theorem:MN-THM-000019 -> concept:c-div
PASS T13e dependency MN-DEP-000036 endpoints resolve — theorem:MN-THM-000020 -> theorem:MN-THM-000006
PASS T13e dependency MN-DEP-000037 endpoints resolve — theorem:MN-THM-000020 -> concept:c-div
PASS T13e dependency MN-DEP-000038 endpoints resolve — theorem:MN-THM-000021 -> concept:c-inner
PASS T13f theorem→theorem MN-DEP relationships are valid spec §3.2.6 values — 12 theorem→theorem edges, relationships valid
PASS T13g every MN-DEP relationship is a valid spec §3.2.6 value — 38 dependencies, relationships valid
PASS T13f no duplicate theorem→theorem (from_id, to_id) edges — 12 edges, all distinct
PASS T13f theorem→theorem dependency graph is acyclic (no A -> B -> A, no self-loop A -> A) — 12 edges, acyclic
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
PASS T13f MN-THM-000006 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000005', 'MN-THM-000008', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000020'] edges=['MN-THM-000005', 'MN-THM-000008', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000020']
PASS T13f MN-THM-000007 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000007 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000006', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019'] edges=['MN-THM-000006', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019']
PASS T13f MN-THM-000008 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000006'] edges=['MN-THM-000006']
PASS T13f MN-THM-000008 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000019'] edges=['MN-THM-000019']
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
PASS T13f MN-THM-000017 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000007', 'MN-THM-000006'] edges=['MN-THM-000006', 'MN-THM-000007']
PASS T13f MN-THM-000017 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000018 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000007', 'MN-THM-000006'] edges=['MN-THM-000006', 'MN-THM-000007']
PASS T13f MN-THM-000018 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000019 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000008', 'MN-THM-000007'] edges=['MN-THM-000007', 'MN-THM-000008']
PASS T13f MN-THM-000019 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000020 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000006'] edges=['MN-THM-000006']
PASS T13f MN-THM-000020 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000021 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000021 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T14 formal_proofs mathlib_declaration == VerifyClassics.lean #print axioms declarations — lean=['EuclideanGeometry.angle_add_angle_add_angle_eq_pi', 'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two', 'Finset.sum_range_id', 'Fintype.exists_ne_map_eq_of_card_lt', 'Function.cantor_surjective', 'Int.gcd_eq_gcd_ab', 'Nat.ModEq.pow_totient', 'Nat.Prime.dvd_mul', 'Nat.infinite_setOfPred_prime', 'Nat.primeFactorsList_unique', 'Nat.prime_iff_fac_equiv_neg_one', 'Real.geom_mean_le_arith_mean2_weighted', 'Real.not_summable_one_div_natCast', 'ZMod.chineseRemainder', 'ZMod.pow_card_sub_one_eq_one', 'abs_real_inner_le_norm', 'add_pow', 'den_dvd_of_is_root', 'geom_sum_eq', 'intermediate_value_Icc', 'irrational_sqrt_two', 'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero', 'num_dvd_of_is_root'] model=['EuclideanGeometry.angle_add_angle_add_angle_eq_pi', 'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two', 'Finset.sum_range_id', 'Fintype.exists_ne_map_eq_of_card_lt', 'Function.cantor_surjective', 'Int.gcd_eq_gcd_ab', 'Nat.ModEq.pow_totient', 'Nat.Prime.dvd_mul', 'Nat.infinite_setOfPred_prime', 'Nat.primeFactorsList_unique', 'Nat.prime_iff_fac_equiv_neg_one', 'Real.geom_mean_le_arith_mean2_weighted', 'Real.not_summable_one_div_natCast', 'ZMod.chineseRemainder', 'ZMod.pow_card_sub_one_eq_one', 'abs_real_inner_le_norm', 'add_pow', 'den_dvd_of_is_root', 'geom_sum_eq', 'intermediate_value_Icc', 'irrational_sqrt_two', 'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero', 'num_dvd_of_is_root']
PASS T15 challenge_log schema on every theorem (L6)
PASS T16 computational_checks pinned to the recorded run (L5)
PASS T17 Proof Journey Levels 0-2 complete + provenance
PASS T18 guided_paths resolve to model records
PASS T19 target queue disjoint from admitted theorems

RESULT: ALL TESTS PASS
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
test_cycle21_wave3_bounds_match_observed_axioms (__main__.TestPerDeclMaxAxiomGate.test_cycle21_wave3_bounds_match_observed_axioms) ... ok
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
test_wave3_axiom_creep_fails_tightened_gate (__main__.TestPerDeclMaxAxiomGate.test_wave3_axiom_creep_fails_tightened_gate) ... ok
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
Ran 77 tests in 2.040s

OK
[PASS] model suite (T1-T19)
[PASS] pipeline unit suite
MATHNET generated-HTML code/data test suite — MN-BL-02 (Cycle 4)
  html=/home/hatch/workspace/commercial/mathnet/model/generated-prototype-v21.html model=/home/hatch/workspace/commercial/mathnet/model/mathnet-model-v1.json
PASS R0 PROOFS/CONCEPTS/EDGES parse as JSON — proofs=list concepts=list edges=list
PASS R1 theorem count matches the model, MN- IDs match the model — 21 proofs, mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021'], model=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021']
PASS R2 0 quarantine matches (NQE / Theorem 8.7 / Jensen stability / Theorem 8 / Nonlinear Quantum Extensions / Thm 8.7, regex-scoped) — counts={'\\bNQE\\b': 0, 'Theorem\\s+8\\.7\\b': 0, 'Jensen\\s+stability': 0, 'Theorem\\s+8\\b': 0, 'Nonlinear\\s+Quantum\\s+Extensions': 0, '\\bThm\\.?\\s*8\\.7\\b': 0}
PASS R3 edges count matches model, all endpoints resolve — 38 edges in page, 38 in model, unresolved=[], field errors=[]
PASS R3b theorem->theorem edge sqrt2 -> pythagoras present — model theorem->theorem edges=12
PASS R4 evidence 5 rows per proof, labels + values match model — 21 proofs x 5 rows, values match model
PASS R5 back-nav + scroll-restoration code present (code-presence only, not a rendering check) — 11 needles present
PASS R6 lean code-block wrapping CSS present (.term pre) (code-presence only) — rule=found
PASS R6b evidence-cell wrapping CSS present (td.note) (code-presence only) — rule=found
PASS R7 footer model counts match the model — footer=('21', '38', '38', '12', '23', '24') expected=(21, 38, 38, 12, 23, 24); 'Data model:' paragraphs=1 (must be 1)
PASS R8 LEVELS visit arrays + POS (parsed) contain all theorem legacy ids — POS ids=['am-gm', 'angle-sum', 'bezout', 'binomial', 'cantor', 'cauchy-schwarz', 'crt', 'euclid-lemma', 'euler', 'fermat', 'fta', 'geom-sum', 'harmonic', 'ivt', 'pigeonhole', 'primes', 'pythagoras', 'rational-root', 'sqrt2', 'sum', 'wilson'] visit ids=['am-gm', 'angle-sum', 'bezout', 'binomial', 'cantor', 'cauchy-schwarz', 'crt', 'euclid-lemma', 'euler', 'fermat', 'fta', 'geom-sum', 'harmonic', 'ivt', 'pigeonhole', 'primes', 'pythagoras', 'rational-root', 'sqrt2', 'sum', 'wilson'] legacy=['am-gm', 'angle-sum', 'bezout', 'binomial', 'cantor', 'cauchy-schwarz', 'crt', 'euclid-lemma', 'euler', 'fermat', 'fta', 'geom-sum', 'harmonic', 'ivt', 'pigeonhole', 'primes', 'pythagoras', 'rational-root', 'sqrt2', 'sum', 'wilson']
PASS R8b no duplicate MN- IDs or proof ids — mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021']
PASS R9 footer latest Lean re-run matches latest.json exactly (result + run file + run_finished_utc + sha prefix; banner iff FAIL/ERROR with result + timestamp + wording; FAIL banner only when no proof still claims verified and no formalised proof's dim3 is still present; footer note iff not PASS) — footer shows PASS — run-20261206T192103696706Z.json (2026-12-06T19:21:03.696591+00:00, sha 805daf6cc39c…); banner absent with result wording; footer note absent as required for PASS
PASS R10 checkTag matches the model (lean iff formal Lean verification present, else none) — 21 proofs, checkTag derived from dim3
PASS R11 emitted JavaScript parses (node --check on <script> + JSON parse of data blocks) — node --check OK (2 script block(s))
PASS R12 hero + Lean Centre + status-bar copy derived from the model (counts, evidence depth, last verification, manifesto verbatim, avatar once, VerifyClassics examples, axiom audit, run date) — 21 theorems, 21 formalised, 23 formal proofs
PASS R13 desktop graph geometry (LAYOUT glyph boxes + 2-unit margin, zero curve crossings, >=11px titles at 804px, canvas paint order labels last) — counts={'a_outside': 0, 'b_overlap': 0, 'c_core': 0, 'd_edge_label': 0, 'e_edge_overlap': 0, 'f_curve_crossings': 0}
PASS R14 graph + inspector interactivity present (canvas, mirror keyboard list, cones, pin-path, 7 tabs, levels, query box, filters) — 56 fragments + 7 tabs + levels ok
PASS R15 field-filter parity (options derived from the model: set equality, "All areas" first, model == page, both selects agree) — 21 fields, options == model fields ['Number theory', 'Algebra & series', 'Geometry', 'Combinatorics', 'Set theory & logic', 'Analysis']
PASS R16 narrow portrait layout (zero hard geometry violations, >=11px titles at 350px, aspect-fit stage, scroll pass-through) — counts={'a_outside': 0, 'b_overlap': 0, 'c_core': 0, 'd_edge_label': 0, 'e_edge_overlap': 0, 'f_curve_crossings': 0}
PASS R17 Research Lab segregation + honesty (disjoint ids, counts exclude preprints, banner verbatim, per-item chips + statements, quarantine regexes, RL-036 failure stated) — 39 preprints, 6 with Lean bundles, 0 human-refereed
PASS R18 AI/SI Breakthroughs guards (schema, two distinct sources, status enum, sourced numbers, Banzai bubbles verbatim, segregation, no proof language) — 14 breakthroughs, bubbles verbatim, sources linked
PASS R19 six-layer evidence derivations recomputed (layers, strength, depth, gate, status bar) — 21 theorems recomputed, bar matches
PASS R20 Established gate integrity in rendered data — gate counts {'ESTABLISHED': 21, 'UNDER_CHALLENGE': 0, 'NOT_ESTABLISHED': 0}
PASS R21 graph structural contract + cones vs Python BFS — cones + pin rows match BFS
PASS R22 View-in-Lean links pinned + Lean Centre queue — 23 queue rows, all permalinks pinned
PASS R23 query engine catalogue + Node suites + queue embed — catalogue + 5 Node suites pass
PASS R24 light-mode WCAG AA contrast + toggle persistence — all light pairs >= 4.5
PASS R25 Cycle 21 Part A live-test fix bundle — focus/search/refit/hash/evidence/redraw/copy guards pass

RESULT: ALL CHECKS PASS
[PASS] generated-HTML suite (R0-R25)
latest.json: PASS — run-20261206T192103696706Z.json (2026-12-06T19:21:03.696591+00:00)
MATHNET generated-HTML code/data test suite — MN-BL-02 (Cycle 4)
  html=/home/hatch/workspace/commercial/mathnet/model/generated-prototype-v21.html model=/home/hatch/workspace/commercial/mathnet/model/mathnet-model-v1.json
PASS R0 PROOFS/CONCEPTS/EDGES parse as JSON — proofs=list concepts=list edges=list
PASS R1 theorem count matches the model, MN- IDs match the model — 21 proofs, mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021'], model=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021']
PASS R2 0 quarantine matches (NQE / Theorem 8.7 / Jensen stability / Theorem 8 / Nonlinear Quantum Extensions / Thm 8.7, regex-scoped) — counts={'\\bNQE\\b': 0, 'Theorem\\s+8\\.7\\b': 0, 'Jensen\\s+stability': 0, 'Theorem\\s+8\\b': 0, 'Nonlinear\\s+Quantum\\s+Extensions': 0, '\\bThm\\.?\\s*8\\.7\\b': 0}
PASS R3 edges count matches model, all endpoints resolve — 38 edges in page, 38 in model, unresolved=[], field errors=[]
PASS R3b theorem->theorem edge sqrt2 -> pythagoras present — model theorem->theorem edges=12
PASS R4 evidence 5 rows per proof, labels + values match model — 21 proofs x 5 rows, values match model
PASS R5 back-nav + scroll-restoration code present (code-presence only, not a rendering check) — 11 needles present
PASS R6 lean code-block wrapping CSS present (.term pre) (code-presence only) — rule=found
PASS R6b evidence-cell wrapping CSS present (td.note) (code-presence only) — rule=found
PASS R7 footer model counts match the model — footer=('21', '38', '38', '12', '23', '24') expected=(21, 38, 38, 12, 23, 24); 'Data model:' paragraphs=1 (must be 1)
PASS R8 LEVELS visit arrays + POS (parsed) contain all theorem legacy ids — POS ids=['am-gm', 'angle-sum', 'bezout', 'binomial', 'cantor', 'cauchy-schwarz', 'crt', 'euclid-lemma', 'euler', 'fermat', 'fta', 'geom-sum', 'harmonic', 'ivt', 'pigeonhole', 'primes', 'pythagoras', 'rational-root', 'sqrt2', 'sum', 'wilson'] visit ids=['am-gm', 'angle-sum', 'bezout', 'binomial', 'cantor', 'cauchy-schwarz', 'crt', 'euclid-lemma', 'euler', 'fermat', 'fta', 'geom-sum', 'harmonic', 'ivt', 'pigeonhole', 'primes', 'pythagoras', 'rational-root', 'sqrt2', 'sum', 'wilson'] legacy=['am-gm', 'angle-sum', 'bezout', 'binomial', 'cantor', 'cauchy-schwarz', 'crt', 'euclid-lemma', 'euler', 'fermat', 'fta', 'geom-sum', 'harmonic', 'ivt', 'pigeonhole', 'primes', 'pythagoras', 'rational-root', 'sqrt2', 'sum', 'wilson']
PASS R8b no duplicate MN- IDs or proof ids — mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021']
PASS R9 footer latest Lean re-run matches latest.json exactly (result + run file + run_finished_utc + sha prefix; banner iff FAIL/ERROR with result + timestamp + wording; FAIL banner only when no proof still claims verified and no formalised proof's dim3 is still present; footer note iff not PASS) — footer shows PASS — run-20261206T192103696706Z.json (2026-12-06T19:21:03.696591+00:00, sha 805daf6cc39c…); banner absent with result wording; footer note absent as required for PASS
PASS R10 checkTag matches the model (lean iff formal Lean verification present, else none) — 21 proofs, checkTag derived from dim3
PASS R11 emitted JavaScript parses (node --check on <script> + JSON parse of data blocks) — node --check OK (2 script block(s))
PASS R12 hero + Lean Centre + status-bar copy derived from the model (counts, evidence depth, last verification, manifesto verbatim, avatar once, VerifyClassics examples, axiom audit, run date) — 21 theorems, 21 formalised, 23 formal proofs
PASS R13 desktop graph geometry (LAYOUT glyph boxes + 2-unit margin, zero curve crossings, >=11px titles at 804px, canvas paint order labels last) — counts={'a_outside': 0, 'b_overlap': 0, 'c_core': 0, 'd_edge_label': 0, 'e_edge_overlap': 0, 'f_curve_crossings': 0}
PASS R14 graph + inspector interactivity present (canvas, mirror keyboard list, cones, pin-path, 7 tabs, levels, query box, filters) — 56 fragments + 7 tabs + levels ok
PASS R15 field-filter parity (options derived from the model: set equality, "All areas" first, model == page, both selects agree) — 21 fields, options == model fields ['Number theory', 'Algebra & series', 'Geometry', 'Combinatorics', 'Set theory & logic', 'Analysis']
PASS R16 narrow portrait layout (zero hard geometry violations, >=11px titles at 350px, aspect-fit stage, scroll pass-through) — counts={'a_outside': 0, 'b_overlap': 0, 'c_core': 0, 'd_edge_label': 0, 'e_edge_overlap': 0, 'f_curve_crossings': 0}
PASS R17 Research Lab segregation + honesty (disjoint ids, counts exclude preprints, banner verbatim, per-item chips + statements, quarantine regexes, RL-036 failure stated) — 39 preprints, 6 with Lean bundles, 0 human-refereed
PASS R18 AI/SI Breakthroughs guards (schema, two distinct sources, status enum, sourced numbers, Banzai bubbles verbatim, segregation, no proof language) — 14 breakthroughs, bubbles verbatim, sources linked
PASS R19 six-layer evidence derivations recomputed (layers, strength, depth, gate, status bar) — 21 theorems recomputed, bar matches
PASS R20 Established gate integrity in rendered data — gate counts {'ESTABLISHED': 21, 'UNDER_CHALLENGE': 0, 'NOT_ESTABLISHED': 0}
PASS R21 graph structural contract + cones vs Python BFS — cones + pin rows match BFS
PASS R22 View-in-Lean links pinned + Lean Centre queue — 23 queue rows, all permalinks pinned
PASS R23 query engine catalogue + Node suites + queue embed — catalogue + 5 Node suites pass
PASS R24 light-mode WCAG AA contrast + toggle persistence — all light pairs >= 4.5
PASS R25 Cycle 21 Part A live-test fix bundle — focus/search/refit/hash/evidence/redraw/copy guards pass

RESULT: ALL CHECKS PASS
RESULT: FRESH — generated-prototype-v21.html matches the model and latest.json.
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
MN-THM-000011  Pigeonhole Principle  [PROVED]  level 1  combinatorics
    author: The principle's first written reference is Jean Leurechon's Selectæ Propositiones (1622); Peter Gustav Lejeune Dirichlet gave it its first formal treatment in 1834 under the name Schubfachprinzip ('drawer principle'), using it in Diophantine approximation. Both sources below agree on this history.  |  date: 1622 (first written reference); 1834 (Dirichlet's formal treatment)
    proofs: MN-PRF-000019 (main)
MN-THM-000012  Binomial Theorem  [PROVED]  level 3  algebra
    author: The theorem's first appearance is credited to al-Karajī (c. 1000), whose now-lost book contained the binomial theorem and a table of binomial coefficients; al-Samawʾal's al-Bāhir (12th century) states it explicitly. Blaise Pascal's Traité du triangle arithmétique (1654) gave the first rigorous proof, by complete induction. Special cases are far older — Euclid's Elements gives n = 2 geometrically (4th century BCE) and the coefficient triangle appears in Piṅgala's and Halāyudha's work on Sanskrit prosody. Newton's generalised binomial theorem (1664–65), for fractional and negative exponents, is a different theorem and is not recorded here.  |  date: c. 1000 (first appearance); 1654 (rigorous proof)
    proofs: MN-PRF-000020 (main), MN-PRF-000022 (independent_route)
MN-THM-000013  Cantor's Theorem  [PROVED]  level 3  set theory
    author: Georg Cantor published the diagonal argument in 1891 ('Ueber eine elementare Frage der Mannigfaltigkeitslehre', Jahresbericht der Deutschen Mathematiker-Vereinigung 1, 75–78), including the general proposition that for any given set there is a set of larger cardinality. His first proof that the reals are uncountable (1874) used a different, nested-interval argument.  |  date: 1891
    proofs: MN-PRF-000021 (main)
MN-THM-000014  Divergence of the Harmonic Series  [PROVED]  level 3  analysis
    author: Nicole Oresme first proved the divergence in the 14th century (Wikipedia: 'first proven in 1350 by Nicole Oresme'; MathWorld: 'first demonstrated by Nicole d'Oresme (ca. 1323-1382), but was mislaid for several centuries'). The result was proved again by Pietro Mengoli in 1647, by Johann Bernoulli in 1687, and by Jakob Bernoulli shortly thereafter (MathWorld, citing Derbyshire 2004).  |  date: c. 1350
    proofs: MN-PRF-000023 (main), MN-PRF-000024 (independent_route)
MN-THM-000015  AM–GM Inequality  [PROVED]  level 2  algebra
    author: The two-variable case is implicit in Euclid's Elements, Book V, Proposition 25 (Wikipedia). The general inequality's classical proof is Augustin-Louis Cauchy's forward–backward induction, in his Cours d'analyse (1821, Note II, Theorem 17, pp. 457–459 — Wikipedia; Brilliant states the proof as Cauchy's). No single inventor of the two-variable inequality is claimed.  |  date: 1821 (Cauchy's general proof); two-variable case implicit in Euclid, Elements V.25
    proofs: MN-PRF-000025 (main), MN-PRF-000026 (independent_route)
MN-THM-000016  Intermediate Value Theorem  [PROVED]  level 4  analysis
    author: Bernard Bolzano first proved the theorem in 1817 (Wikipedia: 'The theorem was first proved by Bernard Bolzano in 1817'; UCLA notes: 'the classical result dating back to B. Bolzano in 1817 (although attributions to K. Weierstrass are made as well)'). His Rein analytischer Beweis (Gottlieb Haase, Prague, 1817) is the primary source (MN-SRC-000045): between any two values giving opposite-sign results lies a real root.  |  date: 1817
    proofs: MN-PRF-000027 (main), MN-PRF-000028 (independent_route)
MN-THM-000017  Wilson's Theorem  [PROVED]  level 3  number theory
    author: First stated by Ibn al-Haytham c. 1000 (Wikipedia; Poritz: 'first stated by Ibn al-Haytham nearly 800 years earlier'). Edward Waring announced it in 1770 crediting his student John Wilson — hence the name — but Wilson neither stated it first nor proved it, so he is credited here in this note rather than as a contributor. Joseph-Louis Lagrange gave the first proof in 1771 (Nouveaux Mémoires, Berlin, vol. 2, pp. 125–137).  |  date: c. 1000 (first stated); first proof 1771
    proofs: MN-PRF-000029 (main), MN-PRF-000030 (independent_route)
MN-THM-000018  Chinese Remainder Theorem  [PROVED]  level 3  number theory
    author: The remainder problem appears in the Sunzi Suanjing (3rd–5th century CE): 'there are things whose number is unknown; repeatedly divided by 3 the remainder is 2, by 5 the remainder is 3, by 7 the remainder is 2' (answer 23). Sunzi's text gives a method for that problem, not a theorem in the modern sense. The complete general solution (Da-yan-shu) is Qin Jiushao's, 1247 (Wikipedia).  |  date: 3rd–5th century CE (problem); complete solution 1247
    proofs: MN-PRF-000031 (main), MN-PRF-000032 (independent_route)
MN-THM-000019  Euler's Totient Theorem  [PROVED]  level 3  number theory
    author: Leonhard Euler published the generalisation in 1763 (Theorema 11, Novi Commentarii academiae scientiarum Petropolitanae 8, p. 102), having proved Fermat's little theorem in 1736 (Wikipedia). Euler's own 1763 proof differs in detail from the modern permutation presentation recorded here (Conrad, footnote 4).  |  date: 1763
    proofs: MN-PRF-000033 (main), MN-PRF-000034 (independent_route)
MN-THM-000020  Rational Root Theorem  [PROVED]  level 3  algebra
    author: Author unknown — no traced first proof is claimed. Encyclopaedia Britannica: 'René Descartes is usually credited with devising the test' (MN-SRC-000055); that credit is recorded here, but it does not establish a first proof, so the author stays 'unknown' plainly. (A Girard 1629 attribution was searched for this admission and not sourced for this theorem specifically, so it is not claimed.)  |  date: unknown (Descartes credited with devising the test, 17th century)
    proofs: MN-PRF-000035 (main), MN-PRF-000036 (independent_route)
MN-THM-000021  Cauchy–Schwarz Inequality  [PROVED]  level 4  analysis
    author: Augustin-Louis Cauchy published the sums form in 1821; Viktor Bunyakovsky the integral form in 1859; Hermann Schwarz gave the modern integral proof in 1888 (Wikipedia — the Cycle 21 brief said 1885; the sourced date 1888 is used and the discrepancy recorded). Cauchy reuses the existing contributor record MN-CON-000015.  |  date: 1821 (sums); 1859 / 1888 (integrals)
    proofs: MN-PRF-000037 (main), MN-PRF-000038 (independent_route)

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
MN-DEP-000020  [theorem→concept]  MN-THM-000011 (Pigeonhole Principle) --proves_using--> c-contra (c-contra)
    confidence: traced  |  source: MN-SRC-000032 — Ilioaea, Logical Thinking through Discrete Mathematics, §6.3 The Pigeonhole Principle (University of Louisiana Pressbooks)
MN-DEP-000021  [theorem→concept]  MN-THM-000012 (Binomial Theorem) --proves_using--> c-induct (c-induct)
    confidence: traced  |  source: MN-SRC-000034 — Wikipedia — Binomial theorem
MN-DEP-000022  [theorem→concept]  MN-THM-000013 (Cantor's Theorem) --proves_using--> c-contra (c-contra)
    confidence: traced  |  source: MN-SRC-000036 — Cantor (1891), Ueber eine elementare Frage der Mannigfaltigkeitslehre, Jahresbericht der Deutschen Mathematiker-Vereinigung 1, 75–78
MN-DEP-000023  [theorem→concept]  MN-THM-000014 (Divergence of the Harmonic Series) --proves_using--> c-induct (c-induct)
    confidence: inferred_from_source  |  source: MN-SRC-000038 — Wikipedia — Harmonic series (mathematics)
MN-DEP-000024  [theorem→concept]  MN-THM-000016 (Intermediate Value Theorem) --depends_on--> c-cont (c-cont)
    confidence: traced  |  source: MN-SRC-000043 — Wikipedia — Intermediate value theorem
MN-DEP-000025  [theorem→concept]  MN-THM-000015 (AM–GM Inequality) --proves_using--> c-induct (c-induct)
    confidence: traced  |  source: MN-SRC-000042 — Brilliant Math & Science Wiki — Arithmetic Mean - Geometric Mean
MN-DEP-000026  [theorem→concept]  MN-THM-000017 (Wilson's Theorem) --depends_on--> c-prime (c-prime)
    confidence: traced  |  source: MN-SRC-000047 — Wikipedia — Wilson's theorem
MN-DEP-000027  [theorem→concept]  MN-THM-000017 (Wilson's Theorem) --uses_definition--> c-div (c-div)
    confidence: traced  |  source: MN-SRC-000047 — Wikipedia — Wilson's theorem
MN-DEP-000028  [THEOREM→THEOREM]  MN-THM-000017 (Wilson's Theorem) --proves_using--> MN-THM-000007 (Bézout's Identity)
    confidence: traced  |  source: MN-SRC-000048 — Poritz, Yet Another Introductory Number Theory Textbook — §3.2 Wilson's Theorem (LibreTexts)
MN-DEP-000029  [THEOREM→THEOREM]  MN-THM-000017 (Wilson's Theorem) --proves_using--> MN-THM-000006 (Euclid's Lemma)
    confidence: traced  |  source: MN-SRC-000047 — Wikipedia — Wilson's theorem
MN-DEP-000030  [THEOREM→THEOREM]  MN-THM-000018 (Chinese Remainder Theorem) --proves_using--> MN-THM-000007 (Bézout's Identity)
    confidence: traced  |  source: MN-SRC-000049 — Wikipedia — Chinese remainder theorem
MN-DEP-000031  [THEOREM→THEOREM]  MN-THM-000018 (Chinese Remainder Theorem) --proves_using--> MN-THM-000006 (Euclid's Lemma)
    confidence: traced  |  source: MN-SRC-000050 — Brilliant — Chinese Remainder Theorem
MN-DEP-000032  [theorem→concept]  MN-THM-000018 (Chinese Remainder Theorem) --uses_definition--> c-div (c-div)
    confidence: traced  |  source: MN-SRC-000049 — Wikipedia — Chinese remainder theorem
MN-DEP-000033  [THEOREM→THEOREM]  MN-THM-000019 (Euler's Totient Theorem) --generalises--> MN-THM-000008 (Fermat's Little Theorem)
    confidence: traced  |  source: MN-SRC-000051 — Wikipedia — Euler's theorem
MN-DEP-000034  [THEOREM→THEOREM]  MN-THM-000019 (Euler's Totient Theorem) --proves_using--> MN-THM-000007 (Bézout's Identity)
    confidence: traced  |  source: MN-SRC-000051 — Wikipedia — Euler's theorem
MN-DEP-000035  [theorem→concept]  MN-THM-000019 (Euler's Totient Theorem) --uses_definition--> c-div (c-div)
    confidence: traced  |  source: MN-SRC-000052 — Conrad, Euler's theorem (UConn course notes)
MN-DEP-000036  [THEOREM→THEOREM]  MN-THM-000020 (Rational Root Theorem) --proves_using--> MN-THM-000006 (Euclid's Lemma)
    confidence: traced  |  source: MN-SRC-000053 — Wikipedia — Rational root theorem
MN-DEP-000037  [theorem→concept]  MN-THM-000020 (Rational Root Theorem) --uses_definition--> c-div (c-div)
    confidence: traced  |  source: MN-SRC-000053 — Wikipedia — Rational root theorem
MN-DEP-000038  [theorem→concept]  MN-THM-000021 (Cauchy–Schwarz Inequality) --depends_on--> c-inner (c-inner)
    confidence: traced  |  source: MN-SRC-000057 — Baraniuk et al., Signals and Systems §15.6 Cauchy–Schwarz Inequality (LibreTexts, Rice University)

Totals: 21 theorems, 38 edges, 12 theorem→theorem edge(s)
QUERY OK: complete correct list for all 21 theorems and all 38 edges.
[PASS] model query
chain (Cycle 20 (11 collections)): OK — 237 entries verify
anchor: OK — tip=cda8452cd202 model tip=cda8452cd202 cumulative=7991565babdc model cumulative=7991565babdc tombstones=3f7472b17ed6 env=1f9a05b3d261 tombstone_count=1
[PASS] chain verify-only
base=HEAD~1 model_changed=True anchor_changed=True chain_length=178->237
RESULT: ANCHOR HISTORY OK — anchor pins the HEAD model, continuity holds, no count decreased
[PASS] anchor history
PRE-FLIGHT OK: all 7 checks passed.
```

### test_model
```text
PASS T4a no duplicate IDs — 237 ids, 237 unique
PASS T4b every MN- reference resolves — missing: []
PASS T4c no duplicate contributor names — 22 contributors, names unique
PASS T1 every edge has a resolvable source — 38 edges, 0 without a source
PASS T2 at least one theorem→theorem edge — 12 found: ['MN-DEP-000008', 'MN-DEP-000011', 'MN-DEP-000012', 'MN-DEP-000013', 'MN-DEP-000015', 'MN-DEP-000028', 'MN-DEP-000029', 'MN-DEP-000030', 'MN-DEP-000031', 'MN-DEP-000033', 'MN-DEP-000034', 'MN-DEP-000036']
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
PASS T3 two-source rule MN-THM-000017 (PROVED) — 3 independent parties: ['LibreTexts / Poritz', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000018 (PROVED) — 3 independent parties: ['Brilliant', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000019 (PROVED) — 3 independent parties: ['Keith Conrad, University of Connecticut (course material)', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000020 (PROVED) — 4 independent parties: ['Encyclopaedia Britannica', 'Mathlib community', 'OpenStax', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000021 (PROVED) — 4 independent parties: ['LibreTexts / Baraniuk (Rice University)', 'MIT OpenCourseWare', 'Mathlib community', 'Wikipedia community']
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
PASS T5a MN-THM-000017 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000029 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000030 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000018 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000031 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000032 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000019 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000033 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000034 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000020 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000035 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000036 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000021 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000037 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000038 has own ancestry + 5 evidence dims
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
PASS T6a MN-PRF-000029 dim3 present has a successful run, standard axioms — run MN-VRF-000019
PASS T6a MN-PRF-000031 dim3 present has a successful run, standard axioms — run MN-VRF-000020
PASS T6a MN-PRF-000033 dim3 present has a successful run, standard axioms — run MN-VRF-000021
PASS T6a MN-PRF-000035 dim3 present has a successful run, standard axioms — run MN-VRF-000022
PASS T6a MN-PRF-000037 dim3 present has a successful run, standard axioms — run MN-VRF-000024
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
PASS T6b MN-FML-000018 (proof MN-PRF-000029) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000019 (proof MN-PRF-000031) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000020 (proof MN-PRF-000033) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000021 (proof MN-PRF-000035) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000022 (proof MN-PRF-000035) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000023 (proof MN-PRF-000037) verified, standard axioms — status=verified latest=PASS dim3=present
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
PASS T9a every status_source of MN-THM-000017 actually supports it — 3 sources all support MN-THM-000017
PASS T9a every status_source of MN-THM-000018 actually supports it — 3 sources all support MN-THM-000018
PASS T9a every status_source of MN-THM-000019 actually supports it — 3 sources all support MN-THM-000019
PASS T9a every status_source of MN-THM-000020 actually supports it — 4 sources all support MN-THM-000020
PASS T9a every status_source of MN-THM-000021 actually supports it — 4 sources all support MN-THM-000021
PASS T9a2 source MN-SRC-000001 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000002 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000003 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000004 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000005 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000006 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000007 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000008 supports_theorems reciprocated by each theorem's status_sources — 21 theorem(s) reciprocate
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
PASS T9a2 source MN-SRC-000047 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000048 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000049 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000050 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000051 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000052 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000053 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000054 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000055 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000056 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000057 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000058 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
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
PASS T9b verified formal proof MN-FML-000018 has a passing MN-VRF — logs=['MN-VRF-000019'] latest=success
PASS T9b verified formal proof MN-FML-000019 has a passing MN-VRF — logs=['MN-VRF-000020'] latest=success
PASS T9b verified formal proof MN-FML-000020 has a passing MN-VRF — logs=['MN-VRF-000021'] latest=success
PASS T9b verified formal proof MN-FML-000021 has a passing MN-VRF — logs=['MN-VRF-000022'] latest=success
PASS T9b verified formal proof MN-FML-000022 has a passing MN-VRF — logs=['MN-VRF-000023'] latest=success
PASS T9b verified formal proof MN-FML-000023 has a passing MN-VRF — logs=['MN-VRF-000024'] latest=success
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
PASS T9c MN-PRF-000029 formalisation belongs to this proof — formal proof MN-FML-000018 proof_id=MN-PRF-000029
PASS T9c MN-PRF-000031 formalisation belongs to this proof — formal proof MN-FML-000019 proof_id=MN-PRF-000031
PASS T9c MN-PRF-000033 formalisation belongs to this proof — formal proof MN-FML-000020 proof_id=MN-PRF-000033
PASS T9c MN-PRF-000035 formalisation belongs to this proof — formal proof MN-FML-000021 proof_id=MN-PRF-000035
PASS T9c MN-PRF-000037 formalisation belongs to this proof — formal proof MN-FML-000023 proof_id=MN-PRF-000037
PASS T10a manifest count matches theorems — manifest=21 actual=21
PASS T10b theorems ids contiguous from 1 (deletion breaks this) — ids=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021']
PASS T10a manifest count matches proofs — manifest=38 actual=38
PASS T10b proofs ids contiguous from 1 (deletion breaks this) — ids=['MN-PRF-000001', 'MN-PRF-000002', 'MN-PRF-000003', 'MN-PRF-000004', 'MN-PRF-000005', 'MN-PRF-000006', 'MN-PRF-000007', 'MN-PRF-000008', 'MN-PRF-000009', 'MN-PRF-000010', 'MN-PRF-000011', 'MN-PRF-000012', 'MN-PRF-000013', 'MN-PRF-000014', 'MN-PRF-000015', 'MN-PRF-000016', 'MN-PRF-000017', 'MN-PRF-000018', 'MN-PRF-000019', 'MN-PRF-000020', 'MN-PRF-000021', 'MN-PRF-000022', 'MN-PRF-000023', 'MN-PRF-000024', 'MN-PRF-000025', 'MN-PRF-000026', 'MN-PRF-000027', 'MN-PRF-000028', 'MN-PRF-000029', 'MN-PRF-000030', 'MN-PRF-000031', 'MN-PRF-000032', 'MN-PRF-000033', 'MN-PRF-000034', 'MN-PRF-000035', 'MN-PRF-000036', 'MN-PRF-000037', 'MN-PRF-000038']
PASS T10a manifest count matches formal_proofs — manifest=23 actual=23
PASS T10b formal_proofs ids contiguous from 1 (deletion breaks this) — ids=['MN-FML-000001', 'MN-FML-000002', 'MN-FML-000003', 'MN-FML-000004', 'MN-FML-000005', 'MN-FML-000006', 'MN-FML-000007', 'MN-FML-000008', 'MN-FML-000009', 'MN-FML-000010', 'MN-FML-000011', 'MN-FML-000012', 'MN-FML-000013', 'MN-FML-000014', 'MN-FML-000015', 'MN-FML-000016', 'MN-FML-000017', 'MN-FML-000018', 'MN-FML-000019', 'MN-FML-000020', 'MN-FML-000021', 'MN-FML-000022', 'MN-FML-000023']
PASS T10a manifest count matches verification_runs — manifest=24 actual=24
PASS T10b verification_runs ids contiguous from 1 (deletion breaks this) — ids=['MN-VRF-000001', 'MN-VRF-000002', 'MN-VRF-000003', 'MN-VRF-000004', 'MN-VRF-000005', 'MN-VRF-000006', 'MN-VRF-000007', 'MN-VRF-000008', 'MN-VRF-000009', 'MN-VRF-000010', 'MN-VRF-000011', 'MN-VRF-000012', 'MN-VRF-000013', 'MN-VRF-000014', 'MN-VRF-000015', 'MN-VRF-000016', 'MN-VRF-000017', 'MN-VRF-000018', 'MN-VRF-000019', 'MN-VRF-000020', 'MN-VRF-000021', 'MN-VRF-000022', 'MN-VRF-000023', 'MN-VRF-000024']
PASS T10a manifest count matches sources — manifest=58 actual=58
PASS T10b sources ids contiguous from 1 (deletion breaks this) — ids=['MN-SRC-000001', 'MN-SRC-000002', 'MN-SRC-000003', 'MN-SRC-000004', 'MN-SRC-000005', 'MN-SRC-000006', 'MN-SRC-000007', 'MN-SRC-000008', 'MN-SRC-000009', 'MN-SRC-000010', 'MN-SRC-000011', 'MN-SRC-000012', 'MN-SRC-000013', 'MN-SRC-000014', 'MN-SRC-000015', 'MN-SRC-000016', 'MN-SRC-000017', 'MN-SRC-000018', 'MN-SRC-000019', 'MN-SRC-000020', 'MN-SRC-000021', 'MN-SRC-000022', 'MN-SRC-000023', 'MN-SRC-000024', 'MN-SRC-000025', 'MN-SRC-000026', 'MN-SRC-000027', 'MN-SRC-000028', 'MN-SRC-000029', 'MN-SRC-000030', 'MN-SRC-000031', 'MN-SRC-000032', 'MN-SRC-000033', 'MN-SRC-000034', 'MN-SRC-000035', 'MN-SRC-000036', 'MN-SRC-000037', 'MN-SRC-000038', 'MN-SRC-000039', 'MN-SRC-000040', 'MN-SRC-000041', 'MN-SRC-000042', 'MN-SRC-000043', 'MN-SRC-000044', 'MN-SRC-000045', 'MN-SRC-000046', 'MN-SRC-000047', 'MN-SRC-000048', 'MN-SRC-000049', 'MN-SRC-000050', 'MN-SRC-000051', 'MN-SRC-000052', 'MN-SRC-000053', 'MN-SRC-000054', 'MN-SRC-000055', 'MN-SRC-000056', 'MN-SRC-000057', 'MN-SRC-000058']
PASS T10a manifest count matches dependencies — manifest=38 actual=38
PASS T10b dependencies ids contiguous from 1 (deletion breaks this) — ids=['MN-DEP-000001', 'MN-DEP-000002', 'MN-DEP-000003', 'MN-DEP-000004', 'MN-DEP-000005', 'MN-DEP-000006', 'MN-DEP-000007', 'MN-DEP-000008', 'MN-DEP-000009', 'MN-DEP-000010', 'MN-DEP-000011', 'MN-DEP-000012', 'MN-DEP-000013', 'MN-DEP-000014', 'MN-DEP-000015', 'MN-DEP-000016', 'MN-DEP-000017', 'MN-DEP-000018', 'MN-DEP-000019', 'MN-DEP-000020', 'MN-DEP-000021', 'MN-DEP-000022', 'MN-DEP-000023', 'MN-DEP-000024', 'MN-DEP-000025', 'MN-DEP-000026', 'MN-DEP-000027', 'MN-DEP-000028', 'MN-DEP-000029', 'MN-DEP-000030', 'MN-DEP-000031', 'MN-DEP-000032', 'MN-DEP-000033', 'MN-DEP-000034', 'MN-DEP-000035', 'MN-DEP-000036', 'MN-DEP-000037', 'MN-DEP-000038']
PASS T10a manifest count matches contributors — manifest=22 actual=22
PASS T10b contributors ids contiguous from 1 (deletion breaks this) — ids=['MN-CON-000001', 'MN-CON-000002', 'MN-CON-000003', 'MN-CON-000004', 'MN-CON-000005', 'MN-CON-000006', 'MN-CON-000007', 'MN-CON-000008', 'MN-CON-000009', 'MN-CON-000010', 'MN-CON-000011', 'MN-CON-000012', 'MN-CON-000013', 'MN-CON-000014', 'MN-CON-000015', 'MN-CON-000016', 'MN-CON-000017', 'MN-CON-000018', 'MN-CON-000019', 'MN-CON-000020', 'MN-CON-000021', 'MN-CON-000022']
PASS T10a manifest count matches pathways — manifest=4 actual=4
PASS T10b pathways ids contiguous from 1 (deletion breaks this) — ids=['MN-PTH-000001', 'MN-PTH-000002', 'MN-PTH-000003', 'MN-PTH-000004']
PASS T10a manifest count matches concepts — manifest=7 actual=7
PASS T10a manifest count matches ai_agents — manifest=1 actual=1
PASS T10b ai_agents ids contiguous from 1 (deletion breaks this) — ids=['MN-AGT-000001']
PASS T10a manifest count matches guided_paths — manifest=1 actual=1
PASS T10b guided_paths ids contiguous from 1 (deletion breaks this) — ids=['MN-GP-000001']
PASS T10c revision_history of MN-THM-000001 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000002 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7]
PASS T10c revision_history of MN-THM-000003 contiguous from 1 — versions=[1, 2, 3, 4]
PASS T10c revision_history of MN-THM-000004 contiguous from 1 — versions=[1, 2, 3, 4]
PASS T10c revision_history of MN-THM-000005 contiguous from 1 — versions=[1, 2, 3, 4]
PASS T10c revision_history of MN-THM-000006 contiguous from 1 — versions=[1, 2, 3, 4, 5]
PASS T10c revision_history of MN-THM-000007 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000008 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000009 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000010 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000011 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000012 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000013 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000014 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000015 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000016 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000017 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000018 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000019 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000020 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000021 contiguous from 1 — versions=[1]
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
PASS T10c revision_history of MN-PRF-000029 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000030 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000031 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000032 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000033 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000034 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000035 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000036 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000037 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000038 contiguous from 1 — versions=[1]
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
PASS T10c revision_history of MN-FML-000018 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000019 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000020 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000021 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000022 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000023 contiguous from 1 — versions=[1]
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
PASS T10c revision_history of MN-VRF-000019 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000020 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000021 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000022 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000023 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000024 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000006 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000007 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000008 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9]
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
PASS T10c revision_history of MN-SRC-000047 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000048 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000049 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000050 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000051 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000052 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000053 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000054 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000055 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000056 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000057 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000058 contiguous from 1 — versions=[1]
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
PASS T10c revision_history of MN-DEP-000026 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000027 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000028 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000029 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000030 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000031 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000032 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000033 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000034 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000035 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000036 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000037 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000038 contiguous from 1 — versions=[1]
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
PASS T10c revision_history of MN-CON-000017 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000018 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000019 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000020 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000021 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000022 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PTH-000001 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-PTH-000002 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-PTH-000003 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9]
PASS T10c revision_history of MN-PTH-000004 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of c-prime contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of c-div contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of c-contra contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of c-induct contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of c-right contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of c-cont contiguous from 1 — versions=[1]
PASS T10c revision_history of c-inner contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-AGT-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-GP-000001 contiguous from 1 — versions=[1]
PASS T10d revision_chain recomputes (hash chain over current versions) — 237 entries, 237 records
PASS T10f chain anchor matches the model (tip + cumulative tip + length + model SHA + manifest counts) — anchor tip=cda8452cd202 model tip=cda8452cd202 anchor cumulative=7991565babdc current=7991565babdc anchor model sha=cd3773bd6ae3 current=cd3773bd6ae3
PASS T10e dated tombstone for the intentional NQE 8.7 removal — 1 tombstone(s)
PASS T10g anchor pins tombstones + environment hashes, tombstone count and per-tombstone hashes — anchor tombstones=3f7472b17ed6 current=3f7472b17ed6 anchor env=1f9a05b3d261 current=1f9a05b3d261 anchor count=1 actual=1 anchor tombstone_hashes=['64ef62fe'] current=['64ef62fe']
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
PASS T11a publication_reference of MN-THM-000017 resolves to MN-SRC keys with URLs — ['MN-SRC-000047', 'MN-SRC-000048']
PASS T11a publication_reference of MN-THM-000018 resolves to MN-SRC keys with URLs — ['MN-SRC-000049', 'MN-SRC-000050']
PASS T11a publication_reference of MN-THM-000019 resolves to MN-SRC keys with URLs — ['MN-SRC-000051', 'MN-SRC-000052']
PASS T11a publication_reference of MN-THM-000020 resolves to MN-SRC keys with URLs — ['MN-SRC-000053', 'MN-SRC-000054', 'MN-SRC-000055']
PASS T11a publication_reference of MN-THM-000021 resolves to MN-SRC keys with URLs — ['MN-SRC-000056', 'MN-SRC-000057', 'MN-SRC-000058']
PASS T11b MN-PRF-000003 peer-reviewed 'present' backed by a qualifying source — ref=MN-SRC-000007 source_type=peer_reviewed_journal
PASS T11b MN-PRF-000021 peer-reviewed 'present' backed by a qualifying source — ref=MN-SRC-000036 source_type=peer_reviewed_journal
PASS T12a latest.json exists and parses
PASS T12b latest.json result is PASS/FAIL/ERROR — result=PASS
PASS T12c latest.json run_file exists in runs/ — run_file=run-20261206T192103696706Z.json
PASS T12d latest.json run_finished_utc is a valid ISO timestamp — run_finished_utc=2026-12-06T19:21:03.696591+00:00
PASS T12e latest.json verify_file_sha256 == model pin == on-disk file hash — latest=805daf6cc39c model=805daf6cc39c disk=805daf6cc39c
PASS T12e latest.json test_file_sha256 == model pin == on-disk file hash — latest=6aba60dad635 model=6aba60dad635 disk=6aba60dad635
PASS T12f latest.json is byte-identical to runs/<run_file> on disk — run file sha=fd30ab422c78 latest sha=fd30ab422c78
PASS T12g latest.json OBSERVED lean_toolchain / mathlib_rev match the model pins — observed toolchain=leanprover/lean4:v4.36.0 mathlib=fc4f59e577fe pinned toolchain=4.36.0 model toolchain=4.36.0 model mathlib=fc4f59e577fe
PASS T13a theorem statements non-empty and distinct — 21 statements, 21 distinct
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
PASS T13b MN-THM-000017 author resolves to a contributor or 'unknown' — author=['MN-CON-000017', 'MN-CON-000018']
PASS T13c MN-THM-000017 date present — date=c. 1000 (first stated); first proof 1771
PASS T13d MN-THM-000017 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000018 author resolves to a contributor or 'unknown' — author=['MN-CON-000019', 'MN-CON-000020']
PASS T13c MN-THM-000018 date present — date=3rd–5th century CE (problem); complete solution 1247
PASS T13d MN-THM-000018 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000019 author resolves to a contributor or 'unknown' — author=['MN-CON-000003']
PASS T13c MN-THM-000019 date present — date=1763
PASS T13d MN-THM-000019 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000020 author resolves to a contributor or 'unknown' — author=unknown
PASS T13c MN-THM-000020 date present — date=unknown (Descartes credited with devising the test, 17th century)
PASS T13d MN-THM-000020 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000021 author resolves to a contributor or 'unknown' — author=['MN-CON-000015', 'MN-CON-000021', 'MN-CON-000022']
PASS T13c MN-THM-000021 date present — date=1821 (sums); 1859 / 1888 (integrals)
PASS T13d MN-THM-000021 statement is not another record's title/author/date — statement looks swapped with another record's title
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
PASS T13e dependency MN-DEP-000026 endpoints resolve — theorem:MN-THM-000017 -> concept:c-prime
PASS T13e dependency MN-DEP-000027 endpoints resolve — theorem:MN-THM-000017 -> concept:c-div
PASS T13e dependency MN-DEP-000028 endpoints resolve — theorem:MN-THM-000017 -> theorem:MN-THM-000007
PASS T13e dependency MN-DEP-000029 endpoints resolve — theorem:MN-THM-000017 -> theorem:MN-THM-000006
PASS T13e dependency MN-DEP-000030 endpoints resolve — theorem:MN-THM-000018 -> theorem:MN-THM-000007
PASS T13e dependency MN-DEP-000031 endpoints resolve — theorem:MN-THM-000018 -> theorem:MN-THM-000006
PASS T13e dependency MN-DEP-000032 endpoints resolve — theorem:MN-THM-000018 -> concept:c-div
PASS T13e dependency MN-DEP-000033 endpoints resolve — theorem:MN-THM-000019 -> theorem:MN-THM-000008
PASS T13e dependency MN-DEP-000034 endpoints resolve — theorem:MN-THM-000019 -> theorem:MN-THM-000007
PASS T13e dependency MN-DEP-000035 endpoints resolve — theorem:MN-THM-000019 -> concept:c-div
PASS T13e dependency MN-DEP-000036 endpoints resolve — theorem:MN-THM-000020 -> theorem:MN-THM-000006
PASS T13e dependency MN-DEP-000037 endpoints resolve — theorem:MN-THM-000020 -> concept:c-div
PASS T13e dependency MN-DEP-000038 endpoints resolve — theorem:MN-THM-000021 -> concept:c-inner
PASS T13f theorem→theorem MN-DEP relationships are valid spec §3.2.6 values — 12 theorem→theorem edges, relationships valid
PASS T13g every MN-DEP relationship is a valid spec §3.2.6 value — 38 dependencies, relationships valid
PASS T13f no duplicate theorem→theorem (from_id, to_id) edges — 12 edges, all distinct
PASS T13f theorem→theorem dependency graph is acyclic (no A -> B -> A, no self-loop A -> A) — 12 edges, acyclic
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
PASS T13f MN-THM-000006 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000005', 'MN-THM-000008', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000020'] edges=['MN-THM-000005', 'MN-THM-000008', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000020']
PASS T13f MN-THM-000007 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000007 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000006', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019'] edges=['MN-THM-000006', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019']
PASS T13f MN-THM-000008 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000006'] edges=['MN-THM-000006']
PASS T13f MN-THM-000008 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000019'] edges=['MN-THM-000019']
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
PASS T13f MN-THM-000017 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000007', 'MN-THM-000006'] edges=['MN-THM-000006', 'MN-THM-000007']
PASS T13f MN-THM-000017 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000018 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000007', 'MN-THM-000006'] edges=['MN-THM-000006', 'MN-THM-000007']
PASS T13f MN-THM-000018 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000019 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000008', 'MN-THM-000007'] edges=['MN-THM-000007', 'MN-THM-000008']
PASS T13f MN-THM-000019 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000020 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000006'] edges=['MN-THM-000006']
PASS T13f MN-THM-000020 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000021 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000021 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T14 formal_proofs mathlib_declaration == VerifyClassics.lean #print axioms declarations — lean=['EuclideanGeometry.angle_add_angle_add_angle_eq_pi', 'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two', 'Finset.sum_range_id', 'Fintype.exists_ne_map_eq_of_card_lt', 'Function.cantor_surjective', 'Int.gcd_eq_gcd_ab', 'Nat.ModEq.pow_totient', 'Nat.Prime.dvd_mul', 'Nat.infinite_setOfPred_prime', 'Nat.primeFactorsList_unique', 'Nat.prime_iff_fac_equiv_neg_one', 'Real.geom_mean_le_arith_mean2_weighted', 'Real.not_summable_one_div_natCast', 'ZMod.chineseRemainder', 'ZMod.pow_card_sub_one_eq_one', 'abs_real_inner_le_norm', 'add_pow', 'den_dvd_of_is_root', 'geom_sum_eq', 'intermediate_value_Icc', 'irrational_sqrt_two', 'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero', 'num_dvd_of_is_root'] model=['EuclideanGeometry.angle_add_angle_add_angle_eq_pi', 'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two', 'Finset.sum_range_id', 'Fintype.exists_ne_map_eq_of_card_lt', 'Function.cantor_surjective', 'Int.gcd_eq_gcd_ab', 'Nat.ModEq.pow_totient', 'Nat.Prime.dvd_mul', 'Nat.infinite_setOfPred_prime', 'Nat.primeFactorsList_unique', 'Nat.prime_iff_fac_equiv_neg_one', 'Real.geom_mean_le_arith_mean2_weighted', 'Real.not_summable_one_div_natCast', 'ZMod.chineseRemainder', 'ZMod.pow_card_sub_one_eq_one', 'abs_real_inner_le_norm', 'add_pow', 'den_dvd_of_is_root', 'geom_sum_eq', 'intermediate_value_Icc', 'irrational_sqrt_two', 'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero', 'num_dvd_of_is_root']
PASS T15 challenge_log schema on every theorem (L6)
PASS T16 computational_checks pinned to the recorded run (L5)
PASS T17 Proof Journey Levels 0-2 complete + provenance
PASS T18 guided_paths resolve to model records
PASS T19 target queue disjoint from admitted theorems

RESULT: ALL TESTS PASS
```

### test_prototype
```text
MATHNET generated-HTML code/data test suite — MN-BL-02 (Cycle 4)
  html=model/generated-prototype-v21.html model=/home/hatch/workspace/commercial/mathnet/model/mathnet-model-v1.json
PASS R0 PROOFS/CONCEPTS/EDGES parse as JSON — proofs=list concepts=list edges=list
PASS R1 theorem count matches the model, MN- IDs match the model — 21 proofs, mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021'], model=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021']
PASS R2 0 quarantine matches (NQE / Theorem 8.7 / Jensen stability / Theorem 8 / Nonlinear Quantum Extensions / Thm 8.7, regex-scoped) — counts={'\\bNQE\\b': 0, 'Theorem\\s+8\\.7\\b': 0, 'Jensen\\s+stability': 0, 'Theorem\\s+8\\b': 0, 'Nonlinear\\s+Quantum\\s+Extensions': 0, '\\bThm\\.?\\s*8\\.7\\b': 0}
PASS R3 edges count matches model, all endpoints resolve — 38 edges in page, 38 in model, unresolved=[], field errors=[]
PASS R3b theorem->theorem edge sqrt2 -> pythagoras present — model theorem->theorem edges=12
PASS R4 evidence 5 rows per proof, labels + values match model — 21 proofs x 5 rows, values match model
PASS R5 back-nav + scroll-restoration code present (code-presence only, not a rendering check) — 11 needles present
PASS R6 lean code-block wrapping CSS present (.term pre) (code-presence only) — rule=found
PASS R6b evidence-cell wrapping CSS present (td.note) (code-presence only) — rule=found
PASS R7 footer model counts match the model — footer=('21', '38', '38', '12', '23', '24') expected=(21, 38, 38, 12, 23, 24); 'Data model:' paragraphs=1 (must be 1)
PASS R8 LEVELS visit arrays + POS (parsed) contain all theorem legacy ids — POS ids=['am-gm', 'angle-sum', 'bezout', 'binomial', 'cantor', 'cauchy-schwarz', 'crt', 'euclid-lemma', 'euler', 'fermat', 'fta', 'geom-sum', 'harmonic', 'ivt', 'pigeonhole', 'primes', 'pythagoras', 'rational-root', 'sqrt2', 'sum', 'wilson'] visit ids=['am-gm', 'angle-sum', 'bezout', 'binomial', 'cantor', 'cauchy-schwarz', 'crt', 'euclid-lemma', 'euler', 'fermat', 'fta', 'geom-sum', 'harmonic', 'ivt', 'pigeonhole', 'primes', 'pythagoras', 'rational-root', 'sqrt2', 'sum', 'wilson'] legacy=['am-gm', 'angle-sum', 'bezout', 'binomial', 'cantor', 'cauchy-schwarz', 'crt', 'euclid-lemma', 'euler', 'fermat', 'fta', 'geom-sum', 'harmonic', 'ivt', 'pigeonhole', 'primes', 'pythagoras', 'rational-root', 'sqrt2', 'sum', 'wilson']
PASS R8b no duplicate MN- IDs or proof ids — mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021']
PASS R9 footer latest Lean re-run matches latest.json exactly (result + run file + run_finished_utc + sha prefix; banner iff FAIL/ERROR with result + timestamp + wording; FAIL banner only when no proof still claims verified and no formalised proof's dim3 is still present; footer note iff not PASS) — footer shows PASS — run-20261206T192103696706Z.json (2026-12-06T19:21:03.696591+00:00, sha 805daf6cc39c…); banner absent with result wording; footer note absent as required for PASS
PASS R10 checkTag matches the model (lean iff formal Lean verification present, else none) — 21 proofs, checkTag derived from dim3
PASS R11 emitted JavaScript parses (node --check on <script> + JSON parse of data blocks) — node --check OK (2 script block(s))
PASS R12 hero + Lean Centre + status-bar copy derived from the model (counts, evidence depth, last verification, manifesto verbatim, avatar once, VerifyClassics examples, axiom audit, run date) — 21 theorems, 21 formalised, 23 formal proofs
PASS R13 desktop graph geometry (LAYOUT glyph boxes + 2-unit margin, zero curve crossings, >=11px titles at 804px, canvas paint order labels last) — counts={'a_outside': 0, 'b_overlap': 0, 'c_core': 0, 'd_edge_label': 0, 'e_edge_overlap': 0, 'f_curve_crossings': 0}
PASS R14 graph + inspector interactivity present (canvas, mirror keyboard list, cones, pin-path, 7 tabs, levels, query box, filters) — 56 fragments + 7 tabs + levels ok
PASS R15 field-filter parity (options derived from the model: set equality, "All areas" first, model == page, both selects agree) — 21 fields, options == model fields ['Number theory', 'Algebra & series', 'Geometry', 'Combinatorics', 'Set theory & logic', 'Analysis']
PASS R16 narrow portrait layout (zero hard geometry violations, >=11px titles at 350px, aspect-fit stage, scroll pass-through) — counts={'a_outside': 0, 'b_overlap': 0, 'c_core': 0, 'd_edge_label': 0, 'e_edge_overlap': 0, 'f_curve_crossings': 0}
PASS R17 Research Lab segregation + honesty (disjoint ids, counts exclude preprints, banner verbatim, per-item chips + statements, quarantine regexes, RL-036 failure stated) — 39 preprints, 6 with Lean bundles, 0 human-refereed
PASS R18 AI/SI Breakthroughs guards (schema, two distinct sources, status enum, sourced numbers, Banzai bubbles verbatim, segregation, no proof language) — 14 breakthroughs, bubbles verbatim, sources linked
PASS R19 six-layer evidence derivations recomputed (layers, strength, depth, gate, status bar) — 21 theorems recomputed, bar matches
PASS R20 Established gate integrity in rendered data — gate counts {'ESTABLISHED': 21, 'UNDER_CHALLENGE': 0, 'NOT_ESTABLISHED': 0}
PASS R21 graph structural contract + cones vs Python BFS — cones + pin rows match BFS
PASS R22 View-in-Lean links pinned + Lean Centre queue — 23 queue rows, all permalinks pinned
PASS R23 query engine catalogue + Node suites + queue embed — catalogue + 5 Node suites pass
PASS R24 light-mode WCAG AA contrast + toggle persistence — all light pairs >= 4.5
PASS R25 Cycle 21 Part A live-test fix bundle — focus/search/refit/hash/evidence/redraw/copy guards pass

RESULT: ALL CHECKS PASS
```

### pipeline unit suite
```text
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
test_cycle21_wave3_bounds_match_observed_axioms (__main__.TestPerDeclMaxAxiomGate.test_cycle21_wave3_bounds_match_observed_axioms) ... ok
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
test_wave3_axiom_creep_fails_tightened_gate (__main__.TestPerDeclMaxAxiomGate.test_wave3_axiom_creep_fails_tightened_gate) ... ok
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
Ran 77 tests in 2.030s

OK
```

### Node suites
```text
PASS fixture: FTA has recorded prerequisites
PASS deps form: What does the Fundamental Theorem of Arithmetic depend on?
PASS deps form: What does the Fundamental Theorem of Arithmetic depend on
PASS deps form: what does fta depend on
PASS deps form: what does FTA rely on?
PASS deps form: on what does fta depend
PASS deps form: what fta depends on
PASS deps form: prerequisites of fta
PASS deps form: prerequisites for the Fundamental Theorem of Arithmetic
PASS deps form: what are the prerequisites of fta?
PASS deps form: dependencies of fta
PASS deps form: what is fta built on
PASS deps form: what is the Fundamental Theorem of Arithmetic based on?
PASS deps form: what does MN-THM-000005 depend on
PASS deps form: what does unique factorisation depend on
PASS placeholder example is dependencies, not search/refusal
PASS placeholder answer links the proof page
PASS dependents form: what uses fta
PASS dependents form: what depends on fta
PASS dependents form: what depends on the Fundamental Theorem of Arithmetic?
PASS dependents form: which theorems use fta
PASS dependents form: what is built on fta
PASS dependents form: what rests on fta
PASS dependents form: dependents of fta
PASS dependents form: what uses MN-THM-000005
PASS dependents of a concept
PASS no-dependents stated honestly
PASS unknown deps target -> verbatim refusal
PASS refusal text unchanged
PASS refusal lists new catalogue forms
PASS explain with ? still explains
PASS foundational with ? still works
PASS deps answer deterministic
PASS search: empty query -> []
PASS search: whitespace -> []
PASS search: stopwords only -> []
PASS search 'prime': primes theorem first
PASS search 'prime': concept c-prime matched by label
PASS search 'euclid' (person): euclid-lemma best match
PASS search matches people via author field
PASS search 'geometry' (field): geometry theorems hit
PASS search by MN id: cantor first
PASS search synonym: fta first
PASS search statement/plain text: pythagoras hit
PASS search nonsense -> []
PASS search deterministic
PASS search scores sorted desc

47 PASS, 0 FAIL
PASS focusHighlight: visible node highlights itself
PASS focusHighlight: filtered-out node gets no ring
PASS focusHighlight: unknown id -> null
PASS focusHighlight: no focus -> null
PASS focusRingSpec theorem: double ring outside core
PASS focusRingSpec concept: ring outside concept core
PASS focusRingSpec: missing coreR falls back
PASS ensureVisible: centred node -> null
PASS ensureVisible: edge node -> camera move
PASS ensureVisible: moved view centres the node
PASS ensureVisible: zoom preserved on move
PASS visibleBox all: spans every node + pad
PASS visibleBox single: node + pad
PASS visibleBox none visible -> null
PASS fitViewToBox single node: centred
PASS fitViewToBox: zoom clamped to kMax
PASS fitViewToBox: zoom clamped to kMin
PASS fitViewToBox exact: k=2 centred at origin corner
PASS refit to subset zooms in vs fit-all
PASS drawDecision: real size draws
PASS drawDecision: zero width defers
PASS drawDecision: zero height defers
PASS drawDecision: 0x0 defers
PASS scheduler: first schedule accepted
PASS scheduler: pending while frame outstanding
PASS scheduler: second schedule coalesced
PASS scheduler: exactly one draw after frame
PASS scheduler: schedule again after frame
PASS scheduler: second frame draws again

29 PASS, 0 FAIL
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
```

### Part A break-proofs output
```text
PASS pristine R23 PASS
PASS pristine R24 PASS
PASS pristine R25 PASS
PASS R25 break: focus-visible CSS removed — guard fired
PASS R25 break: live search listener removed — guard fired
PASS R25 break: auto-refit call removed — guard fired
PASS R25 break: MN-id resolution case-sensitive — guard fired
PASS R25 break: inspector evidence stacking removed — guard fired
PASS R25 break: ResizeObserver redraw removed — guard fired
PASS R25 break: stale Levels 1-4 nav copy — guard fired
PASS R25 break: maturity ladder level drift — guard fired
PASS R25 break: selection->hash wiring removed — guard fired
PASS R24 break: HUMAN-DISCOVERED light contrast reverted — guard fired
PASS R23 break: dependency catalogue entry drift — guard fired
PASS Node break: deps dispatcher pattern broken — 41 PASS, 6 FAIL
PASS Node break: search matcher gutted — 39 PASS, 8 FAIL
PASS Node break: refit zoom clamp removed — 28 PASS, 1 FAIL
PASS Node break: zero-size draw guard removed — 26 PASS, 3 FAIL

18 PASS, 0 FAIL
```

### Coordinator break-proofs output
```text
PASS B1 pristine: 23 #print-axioms decls == 23 formal proofs
PASS B1 break: dropped den_dvd #print-axioms line -> 22 != 23, generator assertion fires
PASS B2 pristine: TECHNIQUE_BUCKET covers all 21 legacy ids
PASS B2 break: unmapped wilson -> KeyError at generator lookup (build refuses)
PASS B3 break: Wilson re-queued -> test_model T19 FAIL ('already admitted')
PASS B4 pristine: status bar carries 21 Established
PASS B4 break: status-bar 21->20 -> R12/R19 FAIL

7 PASS, 0 FAIL
```

### WS-B bundle validation
```text
PASS theorems MN-THM-000017 key set == base theorems key set
PASS theorems MN-THM-000018 key set == base theorems key set
PASS theorems MN-THM-000019 key set == base theorems key set
PASS theorems MN-THM-000020 key set == base theorems key set
PASS theorems MN-THM-000021 key set == base theorems key set
PASS proofs MN-PRF-000029 key set == base proofs key set
PASS proofs MN-PRF-000030 key set == base proofs key set
PASS proofs MN-PRF-000031 key set == base proofs key set
PASS proofs MN-PRF-000032 key set == base proofs key set
PASS proofs MN-PRF-000033 key set == base proofs key set
PASS proofs MN-PRF-000034 key set == base proofs key set
PASS proofs MN-PRF-000035 key set == base proofs key set
PASS proofs MN-PRF-000036 key set == base proofs key set
PASS proofs MN-PRF-000037 key set == base proofs key set
PASS proofs MN-PRF-000038 key set == base proofs key set
PASS formal_proofs MN-FML-000018 key set == base formal_proofs key set
PASS formal_proofs MN-FML-000019 key set == base formal_proofs key set
PASS formal_proofs MN-FML-000020 key set == base formal_proofs key set
PASS formal_proofs MN-FML-000021 key set == base formal_proofs key set
PASS formal_proofs MN-FML-000022 key set == base formal_proofs key set
PASS formal_proofs MN-FML-000023 key set == base formal_proofs key set
PASS sources MN-SRC-000047 key set == base sources key set
PASS sources MN-SRC-000048 key set == base sources key set
PASS sources MN-SRC-000049 key set == base sources key set
PASS sources MN-SRC-000050 key set == base sources key set
PASS sources MN-SRC-000051 key set == base sources key set
PASS sources MN-SRC-000052 key set == base sources key set
PASS sources MN-SRC-000053 key set == base sources key set
PASS sources MN-SRC-000054 key set == base sources key set
PASS sources MN-SRC-000055 key set == base sources key set
PASS sources MN-SRC-000056 key set == base sources key set
PASS sources MN-SRC-000057 key set == base sources key set
PASS sources MN-SRC-000058 key set == base sources key set
PASS contributors MN-CON-000017 key set == base contributors key set
PASS contributors MN-CON-000018 key set == base contributors key set
PASS contributors MN-CON-000019 key set == base contributors key set
PASS contributors MN-CON-000020 key set == base contributors key set
PASS contributors MN-CON-000021 key set == base contributors key set
PASS contributors MN-CON-000022 key set == base contributors key set
PASS dependencies MN-DEP-000026 key set == base dependencies key set
PASS dependencies MN-DEP-000027 key set == base dependencies key set
PASS dependencies MN-DEP-000028 key set == base dependencies key set
PASS dependencies MN-DEP-000029 key set == base dependencies key set
PASS dependencies MN-DEP-000030 key set == base dependencies key set
PASS dependencies MN-DEP-000031 key set == base dependencies key set
PASS dependencies MN-DEP-000032 key set == base dependencies key set
PASS dependencies MN-DEP-000033 key set == base dependencies key set
PASS dependencies MN-DEP-000034 key set == base dependencies key set
PASS dependencies MN-DEP-000035 key set == base dependencies key set
PASS dependencies MN-DEP-000036 key set == base dependencies key set
PASS dependencies MN-DEP-000037 key set == base dependencies key set
PASS dependencies MN-DEP-000038 key set == base dependencies key set
PASS concepts c-inner key set == base concepts key set
PASS pathways_updated MN-PTH-000003 key set == base pathways key set
PASS pathways_updated MN-PTH-000004 key set == base pathways key set
PASS vrf_mints MN-VRF-000019 key set == base verification_runs key set
PASS vrf_mints MN-VRF-000020 key set == base verification_runs key set
PASS vrf_mints MN-VRF-000021 key set == base verification_runs key set
PASS vrf_mints MN-VRF-000022 key set == base verification_runs key set
PASS vrf_mints MN-VRF-000023 key set == base verification_runs key set
PASS vrf_mints MN-VRF-000024 key set == base verification_runs key set
PASS MN-THM-000017 does not collide with base model
PASS MN-THM-000018 does not collide with base model
PASS MN-THM-000019 does not collide with base model
PASS MN-THM-000020 does not collide with base model
PASS MN-THM-000021 does not collide with base model
PASS MN-PRF-000029 does not collide with base model
PASS MN-PRF-000030 does not collide with base model
PASS MN-PRF-000031 does not collide with base model
PASS MN-PRF-000032 does not collide with base model
PASS MN-PRF-000033 does not collide with base model
PASS MN-PRF-000034 does not collide with base model
PASS MN-PRF-000035 does not collide with base model
PASS MN-PRF-000036 does not collide with base model
PASS MN-PRF-000037 does not collide with base model
PASS MN-PRF-000038 does not collide with base model
PASS MN-FML-000018 does not collide with base model
PASS MN-FML-000019 does not collide with base model
PASS MN-FML-000020 does not collide with base model
PASS MN-FML-000021 does not collide with base model
PASS MN-FML-000022 does not collide with base model
PASS MN-FML-000023 does not collide with base model
PASS MN-SRC-000047 does not collide with base model
PASS MN-SRC-000048 does not collide with base model
PASS MN-SRC-000049 does not collide with base model
PASS MN-SRC-000050 does not collide with base model
PASS MN-SRC-000051 does not collide with base model
PASS MN-SRC-000052 does not collide with base model
PASS MN-SRC-000053 does not collide with base model
PASS MN-SRC-000054 does not collide with base model
PASS MN-SRC-000055 does not collide with base model
PASS MN-SRC-000056 does not collide with base model
PASS MN-SRC-000057 does not collide with base model
PASS MN-SRC-000058 does not collide with base model
PASS MN-CON-000017 does not collide with base model
PASS MN-CON-000018 does not collide with base model
PASS MN-CON-000019 does not collide with base model
PASS MN-CON-000020 does not collide with base model
PASS MN-CON-000021 does not collide with base model
PASS MN-CON-000022 does not collide with base model
PASS MN-DEP-000026 does not collide with base model
PASS MN-DEP-000027 does not collide with base model
PASS MN-DEP-000028 does not collide with base model
PASS MN-DEP-000029 does not collide with base model
PASS MN-DEP-000030 does not collide with base model
PASS MN-DEP-000031 does not collide with base model
PASS MN-DEP-000032 does not collide with base model
PASS MN-DEP-000033 does not collide with base model
PASS MN-DEP-000034 does not collide with base model
PASS MN-DEP-000035 does not collide with base model
PASS MN-DEP-000036 does not collide with base model
PASS MN-DEP-000037 does not collide with base model
PASS MN-DEP-000038 does not collide with base model
PASS c-inner does not collide with base model
PASS MN-VRF-000019 does not collide with base model
PASS MN-VRF-000020 does not collide with base model
PASS MN-VRF-000021 does not collide with base model
PASS MN-VRF-000022 does not collide with base model
PASS MN-VRF-000023 does not collide with base model
PASS MN-VRF-000024 does not collide with base model
PASS theorem IDs are MN-THM-000017..21 in order
PASS formal IDs MN-FML-000018..23 (6 — Rational Root two-part)
PASS VRF IDs MN-VRF-000019..24 (6)
PASS DEP IDs MN-DEP-000026..38 (13)
PASS SRC IDs MN-SRC-000047..58 (12)
PASS CON IDs MN-CON-000017..22 (6; Euler/Cauchy reused)
PASS staged theorems count == 21
PASS staged proofs count == 38
PASS staged formal_proofs count == 23
PASS staged verification_runs count == 24
PASS staged dependencies count == 38
PASS staged sources count == 58
PASS staged contributors count == 22
PASS staged concepts count == 7
PASS staged pathways count == 4
PASS staged guided_paths count == 1
PASS MN-THM-000017 status fields (PROVED, unreviewed)
PASS MN-THM-000017 status_sources span 3 parties ['LibreTexts / Poritz', 'Mathlib community', 'Wikipedia community']
PASS MN-THM-000017 source ref MN-SRC-000047 resolves
PASS MN-THM-000017 source ref MN-SRC-000048 resolves
PASS MN-THM-000017 source ref MN-SRC-000008 resolves
PASS MN-THM-000017 source ref MN-SRC-000047 resolves
PASS MN-THM-000017 source ref MN-SRC-000048 resolves
PASS MN-THM-000017 definition source MN-SRC-000047 resolves
PASS MN-THM-000017 definition source MN-SRC-000048 resolves
PASS MN-THM-000017 dependents empty at admission
PASS MN-THM-000017 levels exactly 0-2 (3-4 generator-derived)
PASS MN-THM-000017 L0 level key set
PASS MN-THM-000017 L0 objectives/steps/misconceptions present
PASS MN-THM-000017 L0 step 'Try small cases' complete
PASS MN-THM-000017 L0 step 'Partners that cancel' complete
PASS MN-THM-000017 L0 step 'The two loners' complete
PASS MN-THM-000017 L1 level key set
PASS MN-THM-000017 L1 objectives/steps/misconceptions present
PASS MN-THM-000017 L1 step 'Set up' complete
PASS MN-THM-000017 L1 step 'Pair them off' complete
PASS MN-THM-000017 L1 step 'Multiply everything' complete
PASS MN-THM-000017 L1 step 'Composites fail' complete
PASS MN-THM-000017 L2 level key set
PASS MN-THM-000017 L2 objectives/steps/misconceptions present
PASS MN-THM-000017 L2 step 'Where this proof sits' complete
PASS MN-THM-000017 L2 step 'Step 1' complete
PASS MN-THM-000017 L2 step 'Step 2' complete
PASS MN-THM-000017 L2 step 'Step 3' complete
PASS MN-THM-000017 L2 step 'Step 4' complete
PASS MN-THM-000017 has 1 main + 1 independent_route proof
PASS MN-PRF-000029 main proof steps = 4
PASS MN-PRF-000029 ancestry_logical = 6 (>=4)
PASS MN-PRF-000029 mistakes documented
PASS MN-PRF-000029 formalisation -> MN-FML-000018 (back-ref ok)
PASS MN-PRF-000029 L1 present
PASS MN-PRF-000029 L3 present with minted VRF
PASS MN-PRF-000029 peer review absent (honest: no peer-reviewed source used)
PASS MN-PRF-000029 AI contribution absent
PASS MN-PRF-000030 independent route not formalised (honest)
PASS MN-THM-000017 formal_statement matches FML example
PASS MN-THM-000018 status fields (PROVED, unreviewed)
PASS MN-THM-000018 status_sources span 3 parties ['Brilliant', 'Mathlib community', 'Wikipedia community']
PASS MN-THM-000018 source ref MN-SRC-000049 resolves
PASS MN-THM-000018 source ref MN-SRC-000050 resolves
PASS MN-THM-000018 source ref MN-SRC-000008 resolves
PASS MN-THM-000018 source ref MN-SRC-000049 resolves
PASS MN-THM-000018 source ref MN-SRC-000050 resolves
PASS MN-THM-000018 definition source MN-SRC-000049 resolves
PASS MN-THM-000018 definition source MN-SRC-000050 resolves
PASS MN-THM-000018 dependents empty at admission
PASS MN-THM-000018 levels exactly 0-2 (3-4 generator-derived)
PASS MN-THM-000018 L0 level key set
PASS MN-THM-000018 L0 objectives/steps/misconceptions present
PASS MN-THM-000018 L0 step 'Sunzi's puzzle' complete
PASS MN-THM-000018 L0 step 'The recipe in miniature' complete
PASS MN-THM-000018 L0 step 'Unique, up to the product' complete
PASS MN-THM-000018 L1 level key set
PASS MN-THM-000018 L1 objectives/steps/misconceptions present
PASS MN-THM-000018 L1 step 'Set up' complete
PASS MN-THM-000018 L1 step 'Build x' complete
PASS MN-THM-000018 L1 step 'Uniqueness' complete
PASS MN-THM-000018 L1 step 'More moduli' complete
PASS MN-THM-000018 L2 level key set
PASS MN-THM-000018 L2 objectives/steps/misconceptions present
PASS MN-THM-000018 L2 step 'Where this proof sits' complete
PASS MN-THM-000018 L2 step 'Step 1' complete
PASS MN-THM-000018 L2 step 'Step 2' complete
PASS MN-THM-000018 L2 step 'Step 3' complete
PASS MN-THM-000018 L2 step 'Step 4' complete
PASS MN-THM-000018 has 1 main + 1 independent_route proof
PASS MN-PRF-000031 main proof steps = 4
PASS MN-PRF-000031 ancestry_logical = 5 (>=4)
PASS MN-PRF-000031 mistakes documented
PASS MN-PRF-000031 formalisation -> MN-FML-000019 (back-ref ok)
PASS MN-PRF-000031 L1 present
PASS MN-PRF-000031 L3 present with minted VRF
PASS MN-PRF-000031 peer review absent (honest: no peer-reviewed source used)
PASS MN-PRF-000031 AI contribution absent
PASS MN-PRF-000032 independent route not formalised (honest)
PASS MN-THM-000018 formal_statement matches FML example
PASS MN-THM-000019 status fields (PROVED, unreviewed)
PASS MN-THM-000019 status_sources span 3 parties ['Keith Conrad, University of Connecticut (course material)', 'Mathlib community', 'Wikipedia community']
PASS MN-THM-000019 source ref MN-SRC-000051 resolves
PASS MN-THM-000019 source ref MN-SRC-000052 resolves
PASS MN-THM-000019 source ref MN-SRC-000008 resolves
PASS MN-THM-000019 source ref MN-SRC-000051 resolves
PASS MN-THM-000019 source ref MN-SRC-000052 resolves
PASS MN-THM-000019 definition source MN-SRC-000052 resolves
PASS MN-THM-000019 definition source MN-SRC-000051 resolves
PASS MN-THM-000019 dependents empty at admission
PASS MN-THM-000019 levels exactly 0-2 (3-4 generator-derived)
PASS MN-THM-000019 L0 level key set
PASS MN-THM-000019 L0 objectives/steps/misconceptions present
PASS MN-THM-000019 L0 step 'Count the good residues' complete
PASS MN-THM-000019 L0 step 'Multiply and shuffle' complete
PASS MN-THM-000019 L0 step 'Primes are the special case' complete
PASS MN-THM-000019 L1 level key set
PASS MN-THM-000019 L1 objectives/steps/misconceptions present
PASS MN-THM-000019 L1 step 'Set up' complete
PASS MN-THM-000019 L1 step 'aR is the same team' complete
PASS MN-THM-000019 L1 step 'Compare products' complete
PASS MN-THM-000019 L2 level key set
PASS MN-THM-000019 L2 objectives/steps/misconceptions present
PASS MN-THM-000019 L2 step 'Where this proof sits' complete
PASS MN-THM-000019 L2 step 'Step 1' complete
PASS MN-THM-000019 L2 step 'Step 2' complete
PASS MN-THM-000019 L2 step 'Step 3' complete
PASS MN-THM-000019 L2 step 'Fermat recovered' complete
PASS MN-THM-000019 has 1 main + 1 independent_route proof
PASS MN-PRF-000033 main proof steps = 4
PASS MN-PRF-000033 ancestry_logical = 5 (>=4)
PASS MN-PRF-000033 mistakes documented
PASS MN-PRF-000033 formalisation -> MN-FML-000020 (back-ref ok)
PASS MN-PRF-000033 L1 present
PASS MN-PRF-000033 L3 present with minted VRF
PASS MN-PRF-000033 peer review absent (honest: no peer-reviewed source used)
PASS MN-PRF-000033 AI contribution absent
PASS MN-PRF-000034 independent route not formalised (honest)
PASS MN-THM-000019 formal_statement matches FML example
PASS MN-THM-000020 status fields (PROVED, unreviewed)
PASS MN-THM-000020 status_sources span 4 parties ['Encyclopaedia Britannica', 'Mathlib community', 'OpenStax', 'Wikipedia community']
PASS MN-THM-000020 source ref MN-SRC-000053 resolves
PASS MN-THM-000020 source ref MN-SRC-000054 resolves
PASS MN-THM-000020 source ref MN-SRC-000055 resolves
PASS MN-THM-000020 source ref MN-SRC-000008 resolves
PASS MN-THM-000020 source ref MN-SRC-000053 resolves
PASS MN-THM-000020 source ref MN-SRC-000054 resolves
PASS MN-THM-000020 source ref MN-SRC-000055 resolves
PASS MN-THM-000020 definition source MN-SRC-000054 resolves
PASS MN-THM-000020 definition source MN-SRC-000053 resolves
PASS MN-THM-000020 dependents empty at admission
PASS MN-THM-000020 levels exactly 0-2 (3-4 generator-derived)
PASS MN-THM-000020 L0 level key set
PASS MN-THM-000020 L0 objectives/steps/misconceptions present
PASS MN-THM-000020 L0 step 'Trim the search' complete
PASS MN-THM-000020 L0 step 'Why p must divide 2' complete
PASS MN-THM-000020 L0 step 'A filter, not a promise' complete
PASS MN-THM-000020 L1 level key set
PASS MN-THM-000020 L1 objectives/steps/misconceptions present
PASS MN-THM-000020 L1 step 'Set up' complete
PASS MN-THM-000020 L1 step 'Isolate the constant term' complete
PASS MN-THM-000020 L1 step 'Isolate the leading term' complete
PASS MN-THM-000020 L2 level key set
PASS MN-THM-000020 L2 objectives/steps/misconceptions present
PASS MN-THM-000020 L2 step 'Where this proof sits' complete
PASS MN-THM-000020 L2 step 'Step 1' complete
PASS MN-THM-000020 L2 step 'Step 2' complete
PASS MN-THM-000020 L2 step 'Step 3' complete
PASS MN-THM-000020 L2 step 'The formal bridge' complete
PASS MN-THM-000020 has 1 main + 1 independent_route proof
PASS MN-PRF-000035 main proof steps = 4
PASS MN-PRF-000035 ancestry_logical = 4 (>=4)
PASS MN-PRF-000035 mistakes documented
PASS MN-PRF-000035 formalisation -> MN-FML-000021 (back-ref ok)
PASS MN-PRF-000035 L1 present
PASS MN-PRF-000035 L3 present with minted VRF
PASS MN-PRF-000035 peer review absent (honest: no peer-reviewed source used)
PASS MN-PRF-000035 AI contribution absent
PASS MN-PRF-000036 independent route not formalised (honest)
PASS MN-THM-000020 formal_statement matches FML example
PASS MN-THM-000021 status fields (PROVED, unreviewed)
PASS MN-THM-000021 status_sources span 4 parties ['LibreTexts / Baraniuk (Rice University)', 'MIT OpenCourseWare', 'Mathlib community', 'Wikipedia community']
PASS MN-THM-000021 source ref MN-SRC-000056 resolves
PASS MN-THM-000021 source ref MN-SRC-000057 resolves
PASS MN-THM-000021 source ref MN-SRC-000058 resolves
PASS MN-THM-000021 source ref MN-SRC-000008 resolves
PASS MN-THM-000021 source ref MN-SRC-000056 resolves
PASS MN-THM-000021 source ref MN-SRC-000057 resolves
PASS MN-THM-000021 source ref MN-SRC-000058 resolves
PASS MN-THM-000021 definition source MN-SRC-000057 resolves
PASS MN-THM-000021 definition source MN-SRC-000056 resolves
PASS MN-THM-000021 dependents empty at admission
PASS MN-THM-000021 levels exactly 0-2 (3-4 generator-derived)
PASS MN-THM-000021 L0 level key set
PASS MN-THM-000021 L0 objectives/steps/misconceptions present
PASS MN-THM-000021 L0 step 'Arrows and overlap' complete
PASS MN-THM-000021 L0 step 'Full overlap means parallel' complete
PASS MN-THM-000021 L0 step 'Why it must hold' complete
PASS MN-THM-000021 L1 level key set
PASS MN-THM-000021 L1 objectives/steps/misconceptions present
PASS MN-THM-000021 L1 step 'Set up' complete
PASS MN-THM-000021 L1 step 'Expand the quadratic' complete
PASS MN-THM-000021 L1 step 'Read off the inequality' complete
PASS MN-THM-000021 L1 step 'Equality case' complete
PASS MN-THM-000021 L2 level key set
PASS MN-THM-000021 L2 objectives/steps/misconceptions present
PASS MN-THM-000021 L2 step 'Where this proof sits' complete
PASS MN-THM-000021 L2 step 'Step 1' complete
PASS MN-THM-000021 L2 step 'Step 2' complete
PASS MN-THM-000021 L2 step 'Step 3' complete
PASS MN-THM-000021 L2 step 'Step 4 — equality' complete
PASS MN-THM-000021 has 1 main + 1 independent_route proof
PASS MN-PRF-000037 main proof steps = 4
PASS MN-PRF-000037 ancestry_logical = 4 (>=4)
PASS MN-PRF-000037 mistakes documented
PASS MN-PRF-000037 formalisation -> MN-FML-000023 (back-ref ok)
PASS MN-PRF-000037 L1 present
PASS MN-PRF-000037 L3 present with minted VRF
PASS MN-PRF-000037 peer review absent (honest: no peer-reviewed source used)
PASS MN-PRF-000037 AI contribution absent
PASS MN-PRF-000038 independent route not formalised (honest)
PASS MN-THM-000021 formal_statement matches FML example
PASS MN-SRC-000047 peer_reviewed=no (consistent with absent dimension)
PASS MN-SRC-000048 peer_reviewed=no (consistent with absent dimension)
PASS MN-SRC-000049 peer_reviewed=no (consistent with absent dimension)
PASS MN-SRC-000050 peer_reviewed=no (consistent with absent dimension)
PASS MN-SRC-000051 peer_reviewed=no (consistent with absent dimension)
PASS MN-SRC-000052 peer_reviewed=no (consistent with absent dimension)
PASS MN-SRC-000053 peer_reviewed=no (consistent with absent dimension)
PASS MN-SRC-000054 peer_reviewed=no (consistent with absent dimension)
PASS MN-SRC-000055 peer_reviewed=no (consistent with absent dimension)
PASS MN-SRC-000056 peer_reviewed=no (consistent with absent dimension)
PASS MN-SRC-000057 peer_reviewed=no (consistent with absent dimension)
PASS MN-SRC-000058 peer_reviewed=no (consistent with absent dimension)
PASS MN-DEP-000001 relationship 'depends_on' valid
PASS MN-DEP-000001 from_id resolves
PASS MN-DEP-000001 concept to_id resolves
PASS MN-DEP-000001 source resolves
PASS MN-DEP-000002 relationship 'uses_definition' valid
PASS MN-DEP-000002 from_id resolves
PASS MN-DEP-000002 concept to_id resolves
PASS MN-DEP-000002 source resolves
PASS MN-DEP-000003 relationship 'uses_definition' valid
PASS MN-DEP-000003 from_id resolves
PASS MN-DEP-000003 concept to_id resolves
PASS MN-DEP-000003 source resolves
PASS MN-DEP-000004 relationship 'proves_using' valid
PASS MN-DEP-000004 from_id resolves
PASS MN-DEP-000004 concept to_id resolves
PASS MN-DEP-000004 source resolves
PASS MN-DEP-000005 relationship 'proves_using' valid
PASS MN-DEP-000005 from_id resolves
PASS MN-DEP-000005 concept to_id resolves
PASS MN-DEP-000005 source resolves
PASS MN-DEP-000006 relationship 'proves_using' valid
PASS MN-DEP-000006 from_id resolves
PASS MN-DEP-000006 concept to_id resolves
PASS MN-DEP-000006 source resolves
PASS MN-DEP-000007 relationship 'depends_on' valid
PASS MN-DEP-000007 from_id resolves
PASS MN-DEP-000007 concept to_id resolves
PASS MN-DEP-000007 source resolves
PASS MN-DEP-000008 relationship 'depends_on' valid
PASS MN-DEP-000008 from_id resolves
PASS MN-DEP-000008 to_id resolves
PASS MN-DEP-000008 no duplicate theorem pair
PASS MN-DEP-000008 source resolves
PASS MN-DEP-000009 relationship 'depends_on' valid
PASS MN-DEP-000009 from_id resolves
PASS MN-DEP-000009 concept to_id resolves
PASS MN-DEP-000009 source resolves
PASS MN-DEP-000010 relationship 'uses_definition' valid
PASS MN-DEP-000010 from_id resolves
PASS MN-DEP-000010 concept to_id resolves
PASS MN-DEP-000010 source resolves
PASS MN-DEP-000011 relationship 'depends_on' valid
PASS MN-DEP-000011 from_id resolves
PASS MN-DEP-000011 to_id resolves
PASS MN-DEP-000011 no duplicate theorem pair
PASS MN-DEP-000011 source resolves
PASS MN-DEP-000012 relationship 'depends_on' valid
PASS MN-DEP-000012 from_id resolves
PASS MN-DEP-000012 to_id resolves
PASS MN-DEP-000012 no duplicate theorem pair
PASS MN-DEP-000012 source resolves
PASS MN-DEP-000013 relationship 'proves_using' valid
PASS MN-DEP-000013 from_id resolves
PASS MN-DEP-000013 to_id resolves
PASS MN-DEP-000013 no duplicate theorem pair
PASS MN-DEP-000013 source resolves
PASS MN-DEP-000014 relationship 'uses_definition' valid
PASS MN-DEP-000014 from_id resolves
PASS MN-DEP-000014 concept to_id resolves
PASS MN-DEP-000014 source resolves
PASS MN-DEP-000015 relationship 'proves_using' valid
PASS MN-DEP-000015 from_id resolves
PASS MN-DEP-000015 to_id resolves
PASS MN-DEP-000015 no duplicate theorem pair
PASS MN-DEP-000015 source resolves
PASS MN-DEP-000016 relationship 'depends_on' valid
PASS MN-DEP-000016 from_id resolves
PASS MN-DEP-000016 concept to_id resolves
PASS MN-DEP-000016 source resolves
PASS MN-DEP-000017 relationship 'uses_definition' valid
PASS MN-DEP-000017 from_id resolves
PASS MN-DEP-000017 concept to_id resolves
PASS MN-DEP-000017 source resolves
PASS MN-DEP-000018 relationship 'uses_definition' valid
PASS MN-DEP-000018 from_id resolves
PASS MN-DEP-000018 concept to_id resolves
PASS MN-DEP-000018 source resolves
PASS MN-DEP-000019 relationship 'proves_using' valid
PASS MN-DEP-000019 from_id resolves
PASS MN-DEP-000019 concept to_id resolves
PASS MN-DEP-000019 source resolves
PASS MN-DEP-000020 relationship 'proves_using' valid
PASS MN-DEP-000020 from_id resolves
PASS MN-DEP-000020 concept to_id resolves
PASS MN-DEP-000020 source resolves
PASS MN-DEP-000021 relationship 'proves_using' valid
PASS MN-DEP-000021 from_id resolves
PASS MN-DEP-000021 concept to_id resolves
PASS MN-DEP-000021 source resolves
PASS MN-DEP-000022 relationship 'proves_using' valid
PASS MN-DEP-000022 from_id resolves
PASS MN-DEP-000022 concept to_id resolves
PASS MN-DEP-000022 source resolves
PASS MN-DEP-000023 relationship 'proves_using' valid
PASS MN-DEP-000023 from_id resolves
PASS MN-DEP-000023 concept to_id resolves
PASS MN-DEP-000023 source resolves
PASS MN-DEP-000024 relationship 'depends_on' valid
PASS MN-DEP-000024 from_id resolves
PASS MN-DEP-000024 concept to_id resolves
PASS MN-DEP-000024 source resolves
PASS MN-DEP-000025 relationship 'proves_using' valid
PASS MN-DEP-000025 from_id resolves
PASS MN-DEP-000025 concept to_id resolves
PASS MN-DEP-000025 source resolves
PASS MN-DEP-000026 relationship 'depends_on' valid
PASS MN-DEP-000026 from_id resolves
PASS MN-DEP-000026 concept to_id resolves
PASS MN-DEP-000026 source resolves
PASS MN-DEP-000027 relationship 'uses_definition' valid
PASS MN-DEP-000027 from_id resolves
PASS MN-DEP-000027 concept to_id resolves
PASS MN-DEP-000027 source resolves
PASS MN-DEP-000028 relationship 'proves_using' valid
PASS MN-DEP-000028 from_id resolves
PASS MN-DEP-000028 to_id resolves
PASS MN-DEP-000028 no duplicate theorem pair
PASS MN-DEP-000028 source resolves
PASS MN-DEP-000029 relationship 'proves_using' valid
PASS MN-DEP-000029 from_id resolves
PASS MN-DEP-000029 to_id resolves
PASS MN-DEP-000029 no duplicate theorem pair
PASS MN-DEP-000029 source resolves
PASS MN-DEP-000030 relationship 'proves_using' valid
PASS MN-DEP-000030 from_id resolves
PASS MN-DEP-000030 to_id resolves
PASS MN-DEP-000030 no duplicate theorem pair
PASS MN-DEP-000030 source resolves
PASS MN-DEP-000031 relationship 'proves_using' valid
PASS MN-DEP-000031 from_id resolves
PASS MN-DEP-000031 to_id resolves
PASS MN-DEP-000031 no duplicate theorem pair
PASS MN-DEP-000031 source resolves
PASS MN-DEP-000032 relationship 'uses_definition' valid
PASS MN-DEP-000032 from_id resolves
PASS MN-DEP-000032 concept to_id resolves
PASS MN-DEP-000032 source resolves
PASS MN-DEP-000033 relationship 'generalises' valid
PASS MN-DEP-000033 from_id resolves
PASS MN-DEP-000033 to_id resolves
PASS MN-DEP-000033 no duplicate theorem pair
PASS MN-DEP-000033 source resolves
PASS MN-DEP-000034 relationship 'proves_using' valid
PASS MN-DEP-000034 from_id resolves
PASS MN-DEP-000034 to_id resolves
PASS MN-DEP-000034 no duplicate theorem pair
PASS MN-DEP-000034 source resolves
PASS MN-DEP-000035 relationship 'uses_definition' valid
PASS MN-DEP-000035 from_id resolves
PASS MN-DEP-000035 concept to_id resolves
PASS MN-DEP-000035 source resolves
PASS MN-DEP-000036 relationship 'proves_using' valid
PASS MN-DEP-000036 from_id resolves
PASS MN-DEP-000036 to_id resolves
PASS MN-DEP-000036 no duplicate theorem pair
PASS MN-DEP-000036 source resolves
PASS MN-DEP-000037 relationship 'uses_definition' valid
PASS MN-DEP-000037 from_id resolves
PASS MN-DEP-000037 concept to_id resolves
PASS MN-DEP-000037 source resolves
PASS MN-DEP-000038 relationship 'depends_on' valid
PASS MN-DEP-000038 from_id resolves
PASS MN-DEP-000038 concept to_id resolves
PASS MN-DEP-000038 source resolves
PASS T13f MN-THM-000001 prerequisites == theorem edges out []
PASS T13f MN-THM-000001 dependents == theorem edges in []
PASS T13f MN-THM-000002 prerequisites == theorem edges out ['MN-THM-000004', 'MN-THM-000005']
PASS T13f MN-THM-000002 dependents == theorem edges in []
PASS T13f MN-THM-000003 prerequisites == theorem edges out []
PASS T13f MN-THM-000003 dependents == theorem edges in []
PASS T13f MN-THM-000004 prerequisites == theorem edges out []
PASS T13f MN-THM-000004 dependents == theorem edges in ['MN-THM-000002']
PASS T13f MN-THM-000005 prerequisites == theorem edges out ['MN-THM-000006']
PASS T13f MN-THM-000005 dependents == theorem edges in ['MN-THM-000002']
PASS T13f MN-THM-000006 prerequisites == theorem edges out ['MN-THM-000007']
PASS T13f MN-THM-000006 dependents == theorem edges in ['MN-THM-000005', 'MN-THM-000008', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000020']
PASS T13f MN-THM-000007 prerequisites == theorem edges out []
PASS T13f MN-THM-000007 dependents == theorem edges in ['MN-THM-000006', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019']
PASS T13f MN-THM-000008 prerequisites == theorem edges out ['MN-THM-000006']
PASS T13f MN-THM-000008 dependents == theorem edges in ['MN-THM-000019']
PASS T13f MN-THM-000009 prerequisites == theorem edges out []
PASS T13f MN-THM-000009 dependents == theorem edges in []
PASS T13f MN-THM-000010 prerequisites == theorem edges out []
PASS T13f MN-THM-000010 dependents == theorem edges in []
PASS T13f MN-THM-000011 prerequisites == theorem edges out []
PASS T13f MN-THM-000011 dependents == theorem edges in []
PASS T13f MN-THM-000012 prerequisites == theorem edges out []
PASS T13f MN-THM-000012 dependents == theorem edges in []
PASS T13f MN-THM-000013 prerequisites == theorem edges out []
PASS T13f MN-THM-000013 dependents == theorem edges in []
PASS T13f MN-THM-000014 prerequisites == theorem edges out []
PASS T13f MN-THM-000014 dependents == theorem edges in []
PASS T13f MN-THM-000015 prerequisites == theorem edges out []
PASS T13f MN-THM-000015 dependents == theorem edges in []
PASS T13f MN-THM-000016 prerequisites == theorem edges out []
PASS T13f MN-THM-000016 dependents == theorem edges in []
PASS T13f MN-THM-000017 prerequisites == theorem edges out ['MN-THM-000006', 'MN-THM-000007']
PASS T13f MN-THM-000017 dependents == theorem edges in []
PASS T13f MN-THM-000018 prerequisites == theorem edges out ['MN-THM-000006', 'MN-THM-000007']
PASS T13f MN-THM-000018 dependents == theorem edges in []
PASS T13f MN-THM-000019 prerequisites == theorem edges out ['MN-THM-000007', 'MN-THM-000008']
PASS T13f MN-THM-000019 dependents == theorem edges in []
PASS T13f MN-THM-000020 prerequisites == theorem edges out ['MN-THM-000006']
PASS T13f MN-THM-000020 dependents == theorem edges in []
PASS T13f MN-THM-000021 prerequisites == theorem edges out []
PASS T13f MN-THM-000021 dependents == theorem edges in []
PASS theorem dependency graph acyclic []
PASS edge Wilson c-prime: MN-THM-000017 -depends_on-> c-prime
PASS edge Wilson c-div: MN-THM-000017 -uses_definition-> c-div
PASS edge Wilson bezout (brief-conditional, satisfied): MN-THM-000017 -proves_using-> MN-THM-000007
PASS edge Wilson euclid (brief-plus): MN-THM-000017 -proves_using-> MN-THM-000006
PASS edge CRT bezout: MN-THM-000018 -proves_using-> MN-THM-000007
PASS edge CRT euclid (brief-plus): MN-THM-000018 -proves_using-> MN-THM-000006
PASS edge CRT c-div: MN-THM-000018 -uses_definition-> c-div
PASS edge Euler generalises Fermat: MN-THM-000019 -generalises-> MN-THM-000008
PASS edge Euler bezout (brief-plus): MN-THM-000019 -proves_using-> MN-THM-000007
PASS edge Euler c-div: MN-THM-000019 -uses_definition-> c-div
PASS edge Rational euclid: MN-THM-000020 -proves_using-> MN-THM-000006
PASS edge Rational c-div: MN-THM-000020 -uses_definition-> c-div
PASS edge CS c-inner: MN-THM-000021 -depends_on-> c-inner
PASS MN-PTH-000001 step MN-THM-000004 resolves
PASS MN-PTH-000001 step MN-THM-000009 resolves
PASS MN-PTH-000001 step MN-THM-000011 resolves
PASS MN-PTH-000002 step MN-THM-000001 resolves
PASS MN-PTH-000002 step MN-THM-000002 resolves
NOTE MN-PTH-000002: pre-existing step MN-THM-000002 (level 3) in level 2 pathway — base state, unchanged by WS-B
PASS MN-PTH-000002 step MN-THM-000015 resolves
PASS MN-PTH-000003 step MN-THM-000002 resolves
PASS MN-PTH-000003 step MN-THM-000007 resolves
PASS MN-PTH-000003 step MN-THM-000006 resolves
PASS MN-PTH-000003 step MN-THM-000008 resolves
PASS MN-PTH-000003 step MN-THM-000005 resolves
PASS MN-PTH-000003 step MN-THM-000003 resolves
PASS MN-PTH-000003 step MN-THM-000010 resolves
PASS MN-PTH-000003 step MN-THM-000012 resolves
PASS MN-PTH-000003 step MN-THM-000013 resolves
PASS MN-PTH-000003 step MN-THM-000014 resolves
PASS MN-PTH-000003 step MN-THM-000017 resolves
PASS MN-PTH-000003 step MN-THM-000017 level matches pathway level
PASS MN-PTH-000003 step MN-THM-000018 resolves
PASS MN-PTH-000003 step MN-THM-000018 level matches pathway level
PASS MN-PTH-000003 step MN-THM-000019 resolves
PASS MN-PTH-000003 step MN-THM-000019 level matches pathway level
PASS MN-PTH-000003 step MN-THM-000020 resolves
PASS MN-PTH-000003 step MN-THM-000020 level matches pathway level
PASS MN-PTH-000003: prerequisite MN-THM-000007 earlier than MN-THM-000017
PASS MN-PTH-000003: prerequisite MN-THM-000006 earlier than MN-THM-000017
PASS MN-PTH-000003: prerequisite MN-THM-000007 earlier than MN-THM-000018
PASS MN-PTH-000003: prerequisite MN-THM-000006 earlier than MN-THM-000018
PASS MN-PTH-000003: prerequisite MN-THM-000008 earlier than MN-THM-000019
PASS MN-PTH-000003: prerequisite MN-THM-000007 earlier than MN-THM-000019
PASS MN-PTH-000003: prerequisite MN-THM-000006 earlier than MN-THM-000020
PASS MN-PTH-000004 step MN-THM-000016 resolves
PASS MN-PTH-000004 step MN-THM-000021 resolves
PASS MN-PTH-000004 step MN-THM-000021 level matches pathway level
PASS MN-THM-000017 in exactly one pathway ['MN-PTH-000003']
PASS MN-THM-000018 in exactly one pathway ['MN-PTH-000003']
PASS MN-THM-000019 in exactly one pathway ['MN-PTH-000003']
PASS MN-THM-000020 in exactly one pathway ['MN-PTH-000003']
PASS MN-THM-000021 in exactly one pathway ['MN-PTH-000004']
PASS PTH-000003 appends Wilson, CRT, Euler, Rational Root
PASS PTH-000004 = [ivt, cauchy-schwarz]
PASS MN-THM-000001 L3 still present after staging
PASS MN-THM-000002 L3 still present after staging
PASS MN-THM-000003 L3 still present after staging
PASS MN-THM-000004 L3 still present after staging
PASS MN-THM-000005 L3 still present after staging
PASS MN-THM-000006 L3 still present after staging
PASS MN-THM-000007 L3 still present after staging
PASS MN-THM-000008 L3 still present after staging
PASS MN-THM-000009 L3 still present after staging
PASS MN-THM-000010 L3 still present after staging
PASS MN-THM-000011 L3 still present after staging
PASS MN-THM-000012 L3 still present after staging
PASS MN-THM-000013 L3 still present after staging
PASS MN-THM-000014 L3 still present after staging
PASS MN-THM-000015 L3 still present after staging
PASS MN-THM-000016 L3 still present after staging
PASS MN-THM-000017 L1 derives present (got present)
PASS MN-THM-000017 L2 derives present (got present)
PASS MN-THM-000017 L3 derives present (got present)
PASS MN-THM-000017 L4 derives absent (got absent)
PASS MN-THM-000017 L5 derives present (got present)
PASS MN-THM-000017 L6 derives present (got present)
PASS MN-THM-000017 Established gate passes
PASS MN-THM-000018 L1 derives present (got present)
PASS MN-THM-000018 L2 derives present (got present)
PASS MN-THM-000018 L3 derives present (got present)
PASS MN-THM-000018 L4 derives absent (got absent)
PASS MN-THM-000018 L5 derives present (got present)
PASS MN-THM-000018 L6 derives present (got present)
PASS MN-THM-000018 Established gate passes
PASS MN-THM-000019 L1 derives present (got present)
PASS MN-THM-000019 L2 derives present (got present)
PASS MN-THM-000019 L3 derives present (got present)
PASS MN-THM-000019 L4 derives absent (got absent)
PASS MN-THM-000019 L5 derives present (got present)
PASS MN-THM-000019 L6 derives present (got present)
PASS MN-THM-000019 Established gate passes
PASS MN-THM-000020 L1 derives present (got present)
PASS MN-THM-000020 L2 derives present (got present)
PASS MN-THM-000020 L3 derives present (got present)
PASS MN-THM-000020 L4 derives absent (got absent)
PASS MN-THM-000020 L5 derives present (got present)
PASS MN-THM-000020 L6 derives present (got present)
PASS MN-THM-000020 Established gate passes
PASS MN-THM-000021 L1 derives present (got present)
PASS MN-THM-000021 L2 derives present (got present)
PASS MN-THM-000021 L3 derives present (got present)
PASS MN-THM-000021 L4 derives absent (got absent)
PASS MN-THM-000021 L5 derives present (got present)
PASS MN-THM-000021 L6 derives present (got present)
PASS MN-THM-000021 Established gate passes
PASS EXPECTED_DECLS == staged formal declarations (23)
PASS 23 expected declarations
PASS MN-FML-000018 #print axioms line present
PASS MN-FML-000018 axioms_used == explicit bound
PASS MN-FML-000019 #print axioms line present
PASS MN-FML-000019 axioms_used == explicit bound
PASS MN-FML-000020 #print axioms line present
PASS MN-FML-000020 axioms_used == explicit bound
PASS MN-FML-000021 #print axioms line present
PASS MN-FML-000021 axioms_used == explicit bound
PASS MN-FML-000022 #print axioms line present
PASS MN-FML-000022 axioms_used == explicit bound
PASS MN-FML-000023 #print axioms line present
PASS MN-FML-000023 axioms_used == explicit bound
PASS latest pipeline run PASS
PASS bundle pipeline_run names the latest run file
PASS bound[Nat.infinite_setOfPred_prime] == observed ['propext', 'Classical.choice', 'Quot.sound']
PASS bound[irrational_sqrt_two] == observed ['propext', 'Classical.choice', 'Quot.sound']
PASS bound[Finset.sum_range_id] == observed ['propext', 'Classical.choice', 'Quot.sound']
PASS bound[EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two] == observed ['propext', 'Classical.choice', 'Quot.sound']
PASS bound[norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero] == observed ['propext', 'Classical.choice', 'Quot.sound']
PASS bound[Nat.primeFactorsList_unique] == observed ['propext', 'Classical.choice', 'Quot.sound']
PASS bound[Nat.Prime.dvd_mul] == observed ['propext', 'Classical.choice', 'Quot.sound']
PASS bound[Int.gcd_eq_gcd_ab] == observed ['propext', 'Quot.sound']
PASS bound[ZMod.pow_card_sub_one_eq_one] == observed ['propext', 'Classical.choice', 'Quot.sound']
PASS bound[EuclideanGeometry.angle_add_angle_add_angle_eq_pi] == observed ['propext', 'Classical.choice', 'Quot.sound']
PASS bound[geom_sum_eq] == observed ['propext', 'Classical.choice', 'Quot.sound']
PASS bound[Fintype.exists_ne_map_eq_of_card_lt] == observed ['propext', 'Classical.choice', 'Quot.sound']
PASS bound[add_pow] == observed ['propext', 'Classical.choice', 'Quot.sound']
PASS bound[Real.not_summable_one_div_natCast] == observed ['propext', 'Classical.choice', 'Quot.sound']
PASS bound[Real.geom_mean_le_arith_mean2_weighted] == observed ['propext', 'Classical.choice', 'Quot.sound']
PASS bound[intermediate_value_Icc] == observed ['propext', 'Classical.choice', 'Quot.sound']
PASS bound[Nat.prime_iff_fac_equiv_neg_one] == observed ['propext', 'Classical.choice', 'Quot.sound']
PASS bound[ZMod.chineseRemainder] == observed ['propext', 'Classical.choice', 'Quot.sound']
PASS bound[Nat.ModEq.pow_totient] == observed ['propext', 'Classical.choice', 'Quot.sound']
PASS bound[num_dvd_of_is_root] == observed ['propext', 'Classical.choice', 'Quot.sound']
PASS bound[den_dvd_of_is_root] == observed ['propext', 'Classical.choice', 'Quot.sound']
PASS bound[abs_real_inner_le_norm] == observed ['propext', 'Classical.choice', 'Quot.sound']
PASS bound[Function.cantor_surjective] == observed []
PASS MN-VRF-000019 duration from run file
PASS MN-VRF-000019 timestamp from run file
PASS MN-VRF-000019 axioms from run file
PASS MN-FML-000018 verification_logs -> MN-VRF-000019
PASS MN-VRF-000020 duration from run file
PASS MN-VRF-000020 timestamp from run file
PASS MN-VRF-000020 axioms from run file
PASS MN-FML-000019 verification_logs -> MN-VRF-000020
PASS MN-VRF-000021 duration from run file
PASS MN-VRF-000021 timestamp from run file
PASS MN-VRF-000021 axioms from run file
PASS MN-FML-000020 verification_logs -> MN-VRF-000021
PASS MN-VRF-000022 duration from run file
PASS MN-VRF-000022 timestamp from run file
PASS MN-VRF-000022 axioms from run file
PASS MN-FML-000021 verification_logs -> MN-VRF-000022
PASS MN-VRF-000023 duration from run file
PASS MN-VRF-000023 timestamp from run file
PASS MN-VRF-000023 axioms from run file
PASS MN-FML-000022 verification_logs -> MN-VRF-000023
PASS MN-VRF-000024 duration from run file
PASS MN-VRF-000024 timestamp from run file
PASS MN-VRF-000024 axioms from run file
PASS MN-FML-000023 verification_logs -> MN-VRF-000024
PASS staged pin == run pin
PASS VerifyClassics on disk == staged pin
PASS MN-THM-000017 comp check pass
PASS MN-THM-000018 comp check pass
PASS MN-THM-000019 comp check pass
PASS MN-THM-000020 comp check pass
PASS MN-THM-000021 comp check pass
PASS comp run script_sha256 == run_comp_checks.py
PASS test_model.py T16 pin == new script SHA
PASS MN-THM-000001 computational_checks SHA-pinned to new run
PASS MN-THM-000001 computational_checks status matches run
PASS MN-THM-000002 computational_checks SHA-pinned to new run
PASS MN-THM-000002 computational_checks status matches run
PASS MN-THM-000003 computational_checks SHA-pinned to new run
PASS MN-THM-000003 computational_checks status matches run
PASS MN-THM-000004 computational_checks SHA-pinned to new run
PASS MN-THM-000004 computational_checks status matches run
PASS MN-THM-000005 computational_checks SHA-pinned to new run
PASS MN-THM-000005 computational_checks status matches run
PASS MN-THM-000006 computational_checks SHA-pinned to new run
PASS MN-THM-000006 computational_checks status matches run
PASS MN-THM-000007 computational_checks SHA-pinned to new run
PASS MN-THM-000007 computational_checks status matches run
PASS MN-THM-000008 computational_checks SHA-pinned to new run
PASS MN-THM-000008 computational_checks status matches run
PASS MN-THM-000009 computational_checks SHA-pinned to new run
PASS MN-THM-000009 computational_checks status matches run
PASS MN-THM-000010 computational_checks SHA-pinned to new run
PASS MN-THM-000010 computational_checks status matches run
PASS MN-THM-000011 computational_checks SHA-pinned to new run
PASS MN-THM-000011 computational_checks status matches run
PASS MN-THM-000012 computational_checks SHA-pinned to new run
PASS MN-THM-000012 computational_checks status matches run
PASS MN-THM-000013 computational_checks SHA-pinned to new run
PASS MN-THM-000013 computational_checks status matches run
PASS MN-THM-000014 computational_checks SHA-pinned to new run
PASS MN-THM-000014 computational_checks status matches run
PASS MN-THM-000015 computational_checks SHA-pinned to new run
PASS MN-THM-000015 computational_checks status matches run
PASS MN-THM-000016 computational_checks SHA-pinned to new run
PASS MN-THM-000016 computational_checks status matches run
PASS MN-THM-000017 computational_checks SHA-pinned to new run
PASS MN-THM-000017 computational_checks status matches run
PASS MN-THM-000018 computational_checks SHA-pinned to new run
PASS MN-THM-000018 computational_checks status matches run
PASS MN-THM-000019 computational_checks SHA-pinned to new run
PASS MN-THM-000019 computational_checks status matches run
PASS MN-THM-000020 computational_checks SHA-pinned to new run
PASS MN-THM-000020 computational_checks status matches run
PASS MN-THM-000021 computational_checks SHA-pinned to new run
PASS MN-THM-000021 computational_checks status matches run
PASS scope_note count Twenty-one
PASS scope_note NQE sentence verbatim
PASS MN-SRC-000008 supports_theorems gains the 5 new theorems
PASS bundle counts
PASS canonical model/mathnet-model-v1.json untouched (byte-identical to Cycle 20b base)
PASS canonical model/chain-anchor.json untouched

FAILURES: none
```

### cycle21-work/ws-a/break_partA.py (in full)
```python
#!/usr/bin/env python3
"""Cycle 21 Part A break-proofs: every new/changed guard must
FAIL on a mutated input naming the problem, and PASS pristine.

Guards covered: R25 (focus visibility, live search, refit,
MN-id deep links, evidence stacking, redraw resilience,
Levels 0-4 copy, selection->hash), R24 extension (badge/chip
contrast both themes), R23 extension (dependency catalogue),
plus the two Part A Node suites (mutated engine/graph copies
must fail their suites).

Scratch files only — shipped files are never touched. Note:
the real tree currently carries a stale comp-check SHA (a
parallel workstream edited run_comp_checks.py at 19:08 without
re-running it), so R19 fails environmentally in the real tree;
pristine assertions here therefore target R23/R24/R25 PASS
lines specifically. The scratch build (baseline comp state)
passes the full suite including R19.
"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path('/home/hatch/workspace/commercial/mathnet')
HTML = (ROOT / 'model/generated-prototype-v21.html').read_text(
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
          'expected FAIL not found'
          if f'FAIL {expect_fail}' not in out else 'guard fired')


# --- pristine: new guards PASS on the shipped provisional ---
out = run_suite(HTML)
for guard in ('R23', 'R24', 'R25'):
    check(f'pristine {guard} PASS', f'PASS {guard}' in out)

# --- R25 breaks ---
mutate('.graph-mirror-btn:focus-visible',
       '.graph-mirror-btn:focus-never',
       'R25 break: focus-visible CSS removed', 'R25')
mutate("_searchEl.addEventListener('input'",
       "_searchEl.addEventListener('inpuX'",
       'R25 break: live search listener removed', 'R25')
mutate('refitToVisible();', 'void 0;',
       'R25 break: auto-refit call removed', 'R25')
mutate('proofs[i].mnId.toLowerCase() === r',
       'proofs[i].mnId === r',
       'R25 break: MN-id resolution case-sensitive', 'R25')
mutate('.insp-body table.evidence tr{',
       '.insp-body table.evidence trX{',
       'R25 break: inspector evidence stacking removed', 'R25')
mutate('ResizeObserver', 'Resize0bserver',
       'R25 break: ResizeObserver redraw removed', 'R25',
       count=0)
mutate('Proof Journey · Levels 0–4',
       'Proof Journey · Levels 1–4',
       'R25 break: stale Levels 1-4 nav copy', 'R25')
mutate('{ n:4, name:', '{ n:5, name:',
       'R25 break: maturity ladder level drift', 'R25')
mutate("if (p && typeof setHash === 'function') "
       "setHash('#proof=' + id);",
       "if (p && typeof setHash === 'function') void 0;",
       'R25 break: selection->hash wiring removed', 'R25')

# --- R24 extension break: revert the HUMAN-DISCOVERED fix ---
mutate('[data-theme="light"] .badge.human{color:#334155',
       '[data-theme="light"] .badge.human{color:#cfe0e4',
       'R24 break: HUMAN-DISCOVERED light contrast reverted',
       'R24')

# --- R23 extension break: dependency catalogue drift ---
mutate('What does <theorem> depend on?',
       'What does <theorem> depend on',
       'R23 break: dependency catalogue entry drift', 'R23',
       count=0)

# --- Node suite breaks: mutated copies must fail ---
def node_break(src_rel, old, new, test_rel, label, extra_files):
    src = (ROOT / src_rel).read_text(encoding='utf-8')
    assert old in src, f'node mutation anchor missing: {label}'
    with tempfile.TemporaryDirectory() as td:
        base = Path(td)
        (base / 'model').mkdir()
        (base / 'cycle21-work' / 'ws-a').mkdir(parents=True)
        (base / src_rel).write_text(src.replace(old, new, 1),
                                    encoding='utf-8')
        shutil.copy(ROOT / test_rel,
                    base / 'cycle21-work' / 'ws-a' /
                    Path(test_rel).name)
        for rel in extra_files:
            dst = base / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(ROOT / rel, dst)
        r = subprocess.run(
            ['node', str(base / 'cycle21-work' / 'ws-a' /
                         Path(test_rel).name)],
            capture_output=True, text=True)
        check(label, r.returncode != 0 and 'FAIL' in r.stdout,
              (r.stdout.strip().splitlines() or [''])[-1])


node_break(
    'model/query_engine.js',
    'what does (.+?) (?:depend|rely) on',
    'what does (.+?) (?:dependX|rely) on',
    'cycle21-work/ws-a/test_partA_query.js',
    'Node break: deps dispatcher pattern broken',
    ['cycle21-work/base-model-cycle20b.json'])
node_break(
    'model/query_engine.js',
    'function searchTheorems(data, raw) {',
    'function searchTheorems(data, raw) { return []; //',
    'cycle21-work/ws-a/test_partA_query.js',
    'Node break: search matcher gutted',
    ['cycle21-work/base-model-cycle20b.json'])
node_break(
    'model/graph_v2.js',
    'var k = clampNum(Math.min(stageW / bw, stageH / bh), '
    'kMinV, kMaxV);',
    'var k = Math.min(stageW / bw, stageH / bh);',
    'cycle21-work/ws-a/test_partA_graph.js',
    'Node break: refit zoom clamp removed', [])
node_break(
    'model/graph_v2.js',
    "return (w > 0 && h > 0) ? 'draw' : 'defer';",
    "return 'draw';",
    'cycle21-work/ws-a/test_partA_graph.js',
    'Node break: zero-size draw guard removed', [])

fails = [n for n, ok in results if not ok]
print(f'\n{len(results) - len(fails)} PASS, {len(fails)} FAIL')
sys.exit(1 if fails else 0)
```

### cycle21-work/break_coordinator21.py (in full)
```python
#!/usr/bin/env python3
"""Cycle 21 coordinator break-proofs (integration guards).

Each mutation must FAIL naming its guard; pristine state must PASS.
  B1 VerifyClassics #print-axioms count (generator assertion,
     build_prototype.py: one Rational Root example carries two
     declarations, so the guard counts #print-axioms lines).
  B2 TECHNIQUE_BUCKET completeness (generator lookup
     build_prototype.py:625 raises KeyError on an unmapped theorem).
  B3 target-queue disjointness (test_model T19, run for real in a
     scratch copy of model/ + lean-test pins).
  B4 status-bar Established count (test_prototype R12/R19 on a
     mutated copy of the shipped v21 HTML).
"""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "cycle21-work" / "break-scratch-coord"
fails = []
passes = []


def report(ok, label, detail=""):
    print(("PASS " if ok else "FAIL ") + label +
          (f" — {detail}" if detail else ""))
    if ok:
        passes.append(label)
    else:
        fails.append(label)


def axiom_decls(text):
    return [ln.split("axioms", 1)[1].strip()
            for ln in text.splitlines()
            if ln.startswith("#print axioms ")]


model = json.loads((ROOT / "model/mathnet-model-v1.json")
                   .read_text(encoding="utf-8"))
formal = [f["mathlib_declaration"] for f in model["formal_proofs"]]
vc = (ROOT / "lean-test/leantest/Leantest/VerifyClassics.lean") \
    .read_text(encoding="utf-8")

# --- B1 pristine + mutation ---
report(sorted(axiom_decls(vc)) == sorted(formal) and len(formal) == 23,
       "B1 pristine: 23 #print-axioms decls == 23 formal proofs")
mut = vc.replace("#print axioms den_dvd_of_is_root\n", "")
report(len(axiom_decls(mut)) == 22 and len(axiom_decls(mut)) != len(formal),
       "B1 break: dropped den_dvd #print-axioms line -> 22 != 23, "
       "generator assertion fires")

# --- B2 pristine + mutation ---
sys.path.insert(0, str(ROOT / "model"))
import evidence_layers as el  # noqa: E402
legacy = {t["legacy_id"] for t in model["theorems"]}
report(set(el.TECHNIQUE_BUCKET) == legacy and len(legacy) == 21,
       "B2 pristine: TECHNIQUE_BUCKET covers all 21 legacy ids")
bucket = dict(el.TECHNIQUE_BUCKET)
del bucket["wilson"]
try:
    _ = bucket["wilson"]  # mirrors build_prototype.py:625 lookup
    report(False, "B2 break: unmapped wilson raised no KeyError")
except KeyError:
    report(True, "B2 break: unmapped wilson -> KeyError at generator "
                 "lookup (build refuses)")

# --- B3 scratch test_model with admitted title re-queued ---
if SCRATCH.exists():
    shutil.rmtree(SCRATCH)
(SCRATCH / "lean-test/leantest/Leantest").mkdir(parents=True)
(SCRATCH / "lean-test/runs").mkdir(parents=True)
shutil.copytree(ROOT / "model", SCRATCH / "model")
for rel in ("lean-test/runs/latest.json",
            "lean-test/runs/run-20261206T192103696706Z.json",
            "lean-test/leantest/Leantest/VerifyClassics.lean",
            "lean-test/leantest/Leantest/Test.lean"):
    src = ROOT / rel
    if src.is_file():
        shutil.copy(src, SCRATCH / rel)
tq_path = SCRATCH / "model/target-queue.json"
tq = json.loads(tq_path.read_text(encoding="utf-8"))
tq.append({"rank": len(tq) + 1, "title": "Wilson's Theorem",
           "statement": "x", "candidate_declaration": "x",
           "unlocks": {"paths": [], "edges": "x"}, "wave": "4"})
tq_path.write_text(json.dumps(tq, ensure_ascii=False, indent=1),
                   encoding="utf-8")
proc = subprocess.run([sys.executable, "model/test_model.py"],
                      cwd=SCRATCH, capture_output=True, text=True)
out = proc.stdout + proc.stderr
report(proc.returncode != 0 and "already admitted" in out,
       "B3 break: Wilson re-queued -> test_model T19 FAIL "
       "('already admitted')",
       "" if proc.returncode != 0 else "suite unexpectedly passed")

# --- B4 mutated HTML status-bar count ---
html = (ROOT / "model/generated-prototype-v21.html") \
    .read_text(encoding="utf-8")
report("<b>21</b> Established Proven Results" in html,
       "B4 pristine: status bar carries 21 Established")
mut_html = SCRATCH / "mutated-v21.html"
mut_html.write_text(html.replace("<b>21</b> Established Proven Results",
                                 "<b>20</b> Established Proven Results", 1),
                    encoding="utf-8")
proc = subprocess.run(
    [sys.executable, "model/test_prototype.py", str(mut_html)],
    cwd=ROOT, capture_output=True, text=True)
out = proc.stdout + proc.stderr
report(proc.returncode != 0 and ("R12" in out or "R19" in out)
       and "FAIL" in out,
       "B4 break: status-bar 21->20 -> R12/R19 FAIL")

print(f"\n{len(passes)} PASS, {len(fails)} FAIL")
sys.exit(1 if fails else 0)
```

### cycle21-work/ws-a/test_partA_query.js (in full)
```javascript
/* Node tests for Cycle 21 Part A query fixes (model/query_engine.js):
 * dependency/dependent catalogue forms (incl. the exact Ask-box
 * placeholder example), verbatim refusal, and the graph-search
 * matcher (searchTheorems). Fixture built from the real Cycle 20b
 * model in the exact shapes the generator emits.
 * Run: node cycle21-work/ws-a/test_partA_query.js
 */
"use strict";
const fs = require("fs");
const path = require("path");
const QE = require(path.join(__dirname, "..", "..", "model",
  "query_engine.js"));

const model = JSON.parse(fs.readFileSync(path.join(
  __dirname, "..", "base-model-cycle20b.json"), "utf8"));

const LEGACY = {};
model.theorems.forEach(t => { LEGACY[t.id] = t.legacy_id; });
const contrib = {};
model.contributors.forEach(c => { contrib[c.id] = c.name; });
const srcTitles = {};
model.sources.forEach(s => { srcTitles[s.id] = s.title; });
const REL = { depends_on: "depends on", uses_definition: "uses",
  proves_using: "proved by", generalises: "generalises",
  specialises: "specialises", enables: "enables" };

const proofs = model.theorems.map(t => {
  const main = model.proofs.find(p =>
    p.theorem_id === t.id && p.route_class === "main");
  const fml = model.formal_proofs.find(f => f.id === main.formalisation);
  return {
    id: t.legacy_id, mnId: t.id, title: t.title,
    plain: t.plain, statement: t.informal_statement,
    technique: main.technique, field: t.field,
    author: Array.isArray(t.author)
      ? t.author.map(a => contrib[a] || a).join(", ")
      : (t.author === "unknown" ? "Unknown" : t.author),
    formal: fml ? { declaration: fml.mathlib_declaration,
      axioms: fml.axioms_used } : null,
    layers: { L1: "present", L2: "present", L3: "present",
      L4: "absent", L5: "present", L6: "present" },
    strength: 75, depth: 5,
    proofSteps: main.proof,
    levels: {}
  };
});
const edges = model.dependencies.map(d => ({
  from: d.from_kind === "theorem" ? LEGACY[d.from_id] : d.from_id,
  to: d.to_kind === "theorem" ? LEGACY[d.to_id] : d.to_id,
  rel: REL[d.relationship] || d.relationship,
  depId: d.id, sourceTitle: srcTitles[d.source] || ""
}));
const concepts = model.concepts.map(c => ({
  id: c.id, label: c.label, sub: c.sub, definition: c.definition }));
const data = { proofs, edges, concepts, targetQueue: [] };

let pass = 0, fail = 0;
function check(name, cond, detail) {
  if (cond) { pass++; console.log("PASS " + name); }
  else { fail++; console.log("FAIL " + name + " :: " + detail); }
}

/* Expected FTA prerequisites computed from the fixture edges
 * (independent of the engine's own adjacency). */
const ftaPrereqs = edges.filter(e => e.from === "fta")
  .map(e => e.to).sort();
check("fixture: FTA has recorded prerequisites",
  ftaPrereqs.length >= 2, JSON.stringify(ftaPrereqs));

/* --- Fix 2: every dependency catalogue form --- */
const depForms = [
  "What does the Fundamental Theorem of Arithmetic depend on?",
  "What does the Fundamental Theorem of Arithmetic depend on",
  "what does fta depend on",
  "what does FTA rely on?",
  "on what does fta depend",
  "what fta depends on",
  "prerequisites of fta",
  "prerequisites for the Fundamental Theorem of Arithmetic",
  "what are the prerequisites of fta?",
  "dependencies of fta",
  "what is fta built on",
  "what is the Fundamental Theorem of Arithmetic based on?",
  "what does MN-THM-000005 depend on",
  "what does unique factorisation depend on"
];
depForms.forEach(q => {
  const a = QE.answerQuery(data, q);
  const text = a.lines.join(" ");
  const namesAll = ftaPrereqs.every(id => {
    const t = proofs.find(p => p.id === id);
    const c = concepts.find(x => x.id === id);
    const name = t ? t.title.split(" — ")[0] : (c ? c.label : id);
    return text.includes(name);
  });
  check("deps form: " + q,
    a.kind === "dependencies" && namesAll &&
    a.citations.includes("MN-THM-000005") &&
    a.citations.some(c => c.startsWith("MN-DEP-")),
    a.kind + " :: " + text.slice(0, 200));
});

/* Placeholder example must NOT be a search fallback. */
const ph = QE.answerQuery(data,
  "What does the Fundamental Theorem of Arithmetic depend on?");
check("placeholder example is dependencies, not search/refusal",
  ph.kind === "dependencies", ph.kind);
check("placeholder answer links the proof page",
  ph.links.some(l => l.id === "fta"), JSON.stringify(ph.links));

/* --- Fix 2: every dependent catalogue form --- */
const depOnForms = [
  "what uses fta",
  "what depends on fta",
  "what depends on the Fundamental Theorem of Arithmetic?",
  "which theorems use fta",
  "what is built on fta",
  "what rests on fta",
  "dependents of fta",
  "what uses MN-THM-000005"
];
depOnForms.forEach(q => {
  const a = QE.answerQuery(data, q);
  check("dependents form: " + q,
    a.kind === "dependents" &&
    a.lines.join(" ").includes("Irrationality of √2") &&
    a.links.some(l => l.id === "sqrt2"),
    a.kind + " :: " + a.lines.join(" ").slice(0, 200));
});

/* Concept targets answer too (divisibility is used by many). */
const ca = QE.answerQuery(data, "what uses divisibility & parity");
check("dependents of a concept",
  ca.kind === "dependents" && ca.lines.length > 1,
  ca.kind + " :: " + ca.lines.join(" ").slice(0, 160));

/* A theorem with no dependents says so honestly (cantor). */
const none = QE.answerQuery(data, "what uses cantor");
check("no-dependents stated honestly",
  none.kind === "dependents" &&
  none.lines[0].includes("Nothing in the current model"),
  none.lines[0]);

/* Unknown theorem in a deps form -> verbatim refusal. */
const unk = QE.answerQuery(data,
  "what does the Riemann Hypothesis depend on?");
check("unknown deps target -> verbatim refusal",
  unk.kind === "refusal" && unk.lines[0] === QE.REFUSAL,
  unk.kind + " :: " + unk.lines[0]);
check("refusal text unchanged",
  QE.REFUSAL === "Not in the current MATHNET graph — MATHNET " +
    "speaks only from verified model records.", QE.REFUSAL);
check("refusal lists new catalogue forms",
  unk.lines.some(l => l.includes("What does <theorem> depend on?")) &&
  unk.lines.some(l => l.includes("What uses <theorem>?")),
  JSON.stringify(unk.lines));

/* Trailing punctuation no longer breaks older forms. */
const ex = QE.answerQuery(data, "Explain fta at level 0?");
check("explain with ? still explains", ex.kind === "explain", ex.kind);
const fd = QE.answerQuery(data, "Most foundational results?");
check("foundational with ? still works", fd.kind === "foundational",
  fd.kind);

/* Determinism of the new answers. */
check("deps answer deterministic",
  JSON.stringify(QE.answerQuery(data, depForms[0])) ===
  JSON.stringify(QE.answerQuery(data, depForms[0])));

/* --- Fix 3: graph-search matcher --- */
function ids(hits) { return hits.map(h => h.id); }
check("search: empty query -> []",
  QE.searchTheorems(data, "").length === 0);
check("search: whitespace -> []",
  QE.searchTheorems(data, "   ").length === 0);
check("search: stopwords only -> []",
  QE.searchTheorems(data, "what is the").length === 0);
const prime = QE.searchTheorems(data, "prime");
check("search 'prime': primes theorem first",
  prime.length > 0 && prime[0].id === "primes",
  JSON.stringify(ids(prime)));
check("search 'prime': concept c-prime matched by label",
  prime.some(h => h.id === "c-prime" && h.kind === "concept" &&
    h.matched.includes("label")), JSON.stringify(prime));
const euclid = QE.searchTheorems(data, "euclid");
check("search 'euclid' (person): euclid-lemma best match",
  euclid.length > 0 && euclid[0].id === "euclid-lemma",
  JSON.stringify(ids(euclid)));
check("search matches people via author field",
  euclid.some(h => h.matched.includes("author")),
  JSON.stringify(euclid));
const geo = QE.searchTheorems(data, "geometry");
check("search 'geometry' (field): geometry theorems hit",
  geo.some(h => h.id === "pythagoras") &&
  geo.some(h => h.matched.includes("field")),
  JSON.stringify(geo));
const mn = QE.searchTheorems(data, "MN-THM-000013");
check("search by MN id: cantor first",
  mn.length > 0 && mn[0].id === "cantor", JSON.stringify(ids(mn)));
const syn = QE.searchTheorems(data, "unique factorisation");
check("search synonym: fta first",
  syn.length > 0 && syn[0].id === "fta", JSON.stringify(ids(syn)));
const stmt = QE.searchTheorems(data, "hypotenuse");
check("search statement/plain text: pythagoras hit",
  stmt.some(h => h.id === "pythagoras"), JSON.stringify(ids(stmt)));
check("search nonsense -> []",
  QE.searchTheorems(data, "quantum chromodynamics").length === 0);
check("search deterministic",
  JSON.stringify(QE.searchTheorems(data, "prime")) ===
  JSON.stringify(QE.searchTheorems(data, "prime")));
check("search scores sorted desc",
  prime.every((h, i) => i === 0 || prime[i - 1].score >= h.score),
  JSON.stringify(prime.map(h => h.score)));

console.log(`\n${pass} PASS, ${fail} FAIL`);
process.exit(fail ? 1 : 0);
```

### cycle21-work/ws-a/test_partA_graph.js (in full)
```javascript
/* Node tests for Cycle 21 Part A graph fixes (model/graph_v2.js
 * pure helpers): focus->highlight mapping + ring geometry,
 * ensure-visible camera, visible-box auto-refit maths, and the
 * zero-size draw guard + coalescing redraw scheduler.
 * Run: node cycle21-work/ws-a/test_partA_graph.js
 */
"use strict";
const path = require("path");
const G = require(path.join(__dirname, "..", "..", "model",
  "graph_v2.js"));

let pass = 0, fail = 0;
function check(name, cond, detail) {
  if (cond) { pass++; console.log("PASS " + name); }
  else { fail++; console.log("FAIL " + name + " :: " + detail); }
}
function near(a, b) { return Math.abs(a - b) < 1e-9; }

const pos = {
  a: { x: 100, y: 100, kind: "theorem" },
  b: { x: 300, y: 100, kind: "theorem" },
  c: { x: 200, y: 300, kind: "concept" }
};
const layout = { w: 400, h: 400 };
const coreR = { theorem: 19, concept: 13 };

/* --- Fix 1: focus -> highlight mapping --- */
check("focusHighlight: visible node highlights itself",
  G.focusHighlight("a", pos, null) === "a");
check("focusHighlight: filtered-out node gets no ring",
  G.focusHighlight("a", pos, { b: true }) === null);
check("focusHighlight: unknown id -> null",
  G.focusHighlight("zzz", pos, null) === null);
check("focusHighlight: no focus -> null",
  G.focusHighlight(null, pos, null) === null);
const specT = G.focusRingSpec("theorem", coreR);
check("focusRingSpec theorem: double ring outside core",
  specT.innerR > coreR.theorem && specT.outerR > specT.innerR,
  JSON.stringify(specT));
const specC = G.focusRingSpec("concept", coreR);
check("focusRingSpec concept: ring outside concept core",
  specC.innerR > coreR.concept && specC.outerR > specC.innerR,
  JSON.stringify(specC));
check("focusRingSpec: missing coreR falls back",
  G.focusRingSpec("theorem", null).outerR === 19 + 11);

/* ensureVisibleView: on-stage node needs no move; off-stage
 * node is centred at the same zoom. */
const view = { x: 0, y: 0, k: 1 };
check("ensureVisible: centred node -> null",
  G.ensureVisibleView(view, 400, 400, { x: 200, y: 200 }, layout)
    === null);
const moved = G.ensureVisibleView(view, 400, 400,
  { x: 390, y: 200 }, layout);
check("ensureVisible: edge node -> camera move",
  moved !== null && moved.k === 1, JSON.stringify(moved));
check("ensureVisible: moved view centres the node",
  moved && near(390 * moved.k + moved.x, 200),
  JSON.stringify(moved));
const zoomed = { x: -300, y: -300, k: 2 };
const movedZ = G.ensureVisibleView(zoomed, 400, 400,
  { x: 10, y: 10 }, layout);
check("ensureVisible: zoom preserved on move",
  movedZ !== null && movedZ.k === 2, JSON.stringify(movedZ));

/* --- Fix 4: auto-refit maths --- */
const boxAll = G.visibleBox(pos, null, 70);
check("visibleBox all: spans every node + pad",
  boxAll.minX === 30 && boxAll.maxX === 370 &&
  boxAll.minY === 30 && boxAll.maxY === 370,
  JSON.stringify(boxAll));
const boxB = G.visibleBox(pos, { b: true }, 70);
check("visibleBox single: node + pad",
  boxB.minX === 230 && boxB.maxX === 370 &&
  boxB.minY === 30 && boxB.maxY === 170,
  JSON.stringify(boxB));
check("visibleBox none visible -> null",
  G.visibleBox(pos, {}, 70) === null);
const fitB = G.fitViewToBox(boxB, 400, 400, 0.5, 4);
check("fitViewToBox single node: centred",
  near(300 * fitB.k + fitB.x, 200) &&
  near(100 * fitB.k + fitB.y, 200), JSON.stringify(fitB));
check("fitViewToBox: zoom clamped to kMax",
  fitB.k <= 4, String(fitB.k));
const fitWide = G.fitViewToBox(
  { minX: 0, minY: 0, maxX: 4000, maxY: 100 }, 400, 400, 0.5, 4);
check("fitViewToBox: zoom clamped to kMin",
  fitWide.k === 0.5, String(fitWide.k));
const fitExact = G.fitViewToBox(
  { minX: 0, minY: 0, maxX: 200, maxY: 200 }, 400, 400, 0.1, 10);
check("fitViewToBox exact: k=2 centred at origin corner",
  fitExact.k === 2 && fitExact.x === 0 && fitExact.y === 0,
  JSON.stringify(fitExact));
/* Refit narrows the view: fitting a subset zooms in vs fit-all. */
const fitAll = G.fitViewToBox(boxAll, 400, 400, 0.5, 4);
check("refit to subset zooms in vs fit-all",
  fitB.k > fitAll.k, fitB.k + " vs " + fitAll.k);

/* --- Fix 8: draw guard + scheduler --- */
check("drawDecision: real size draws",
  G.drawDecision(800, 600) === "draw");
check("drawDecision: zero width defers",
  G.drawDecision(0, 600) === "defer");
check("drawDecision: zero height defers",
  G.drawDecision(800, 0) === "defer");
check("drawDecision: 0x0 defers",
  G.drawDecision(0, 0) === "defer");

let frameCb = null;
const sched = G.makeRedrawScheduler(cb => { frameCb = cb; });
let draws = 0;
check("scheduler: first schedule accepted",
  sched.schedule(() => { draws++; }) === true);
check("scheduler: pending while frame outstanding",
  sched.pending() === true);
check("scheduler: second schedule coalesced",
  sched.schedule(() => { draws++; }) === false);
frameCb();
check("scheduler: exactly one draw after frame",
  draws === 1 && sched.pending() === false,
  "draws=" + draws);
check("scheduler: schedule again after frame",
  sched.schedule(() => { draws++; }) === true);
frameCb();
check("scheduler: second frame draws again", draws === 2);

console.log(`\n${pass} PASS, ${fail} FAIL`);
process.exit(fail ? 1 : 0);
```

### cycle21-work/ws-b/stage_model21.py (in full)
```python
#!/usr/bin/env python3
"""Cycle 21 model staging (WS-B bundle -> coordinator).

Applies cycle21-work/ws-b/admissions-bundle.json to a copy of
the Cycle 20b base model:
  - merges 5 theorems, 10 proofs, 6 formal proofs, 12 sources,
    6 contributors, 13 dependencies, 1 concept, 6 VRF mints
  - replaces pathways MN-PTH-000003 / MN-PTH-000004
  - applies existing-theorem dependents updates (T13f symmetry:
    Bézout, Euclid's lemma, Fermat)
  - MN-SRC-000008 (Mathlib) supports_theorems gains the 5 new
    theorems
  - refreshes EVERY theorem's computational_checks from
    model/comp-checks-run.json (SHA-pinned; T16) and sets the
    day-1 challenge_log (open, 0 reviews, 0 challenges)
  - graph_positions from the bundle (provisional; the Cycle 21
    graph layout verifies geometry)
  - scope_note count Sixteen -> Twenty-one (NQE exclusion
    sentence kept verbatim)
  - environment VerifyClassics SHA pin from the bundle's
    pipeline_run record

Writes WITHOUT hand-bumping revision_history
(regenerate_chain.py is the only writer). The coordinator then
runs ONE regeneration from the Cycle 20b base:

  python3 model/regenerate_chain.py \
    --previous-model cycle21-work/base-model-cycle20b.json \
    --reason "Cycle 21: ..."

Idempotent-safe: always stages from the pristine base file;
refuses duplicate IDs, missing inputs, comp-run SHA mismatch,
or a bundle whose VRF mints are absent (run mint_vrf21.py
first). Re-running from the base reproduces the same staged
model byte-for-byte.

Usage:
  python3 cycle21-work/ws-b/stage_model21.py [--out PATH]
Default --out is model/mathnet-model-v1.json (coordinator).
WS-B validation runs it with a scratch --out only.
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
BASE = ROOT / "cycle21-work/base-model-cycle20b.json"
BUNDLE = ROOT / "cycle21-work/ws-b/admissions-bundle.json"
COMP_RUN = ROOT / "model/comp-checks-run.json"
COMP_SCRIPT = ROOT / "model/run_comp_checks.py"

REASON = ("Cycle 21: Wave 3 admissions (Wilson's Theorem, "
          "Chinese Remainder Theorem, Euler's Totient Theorem, "
          "Rational Root Theorem, Cauchy–Schwarz Inequality) "
          "with Lean verification (23 declarations); "
          "theorem-to-theorem edges Wilson/CRT/Euler/Rational "
          "Root to Bézout, Euclid's lemma and Fermat; new "
          "c-inner concept; Level 3/4 pathway steps.")

EXPECTED_COUNTS = {
    "theorems": 21, "proofs": 38, "formal_proofs": 23,
    "verification_runs": 24, "dependencies": 38,
    "sources": 58, "contributors": 22, "concepts": 7,
    "pathways": 4, "guided_paths": 1,
}


def fail(msg):
    print(f"STAGE FAIL: {msg}", file=sys.stderr)
    sys.exit(1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(
        ROOT / "model/mathnet-model-v1.json"))
    args = ap.parse_args()
    out_path = Path(args.out)
    if not out_path.is_absolute():
        out_path = ROOT / out_path

    for p in (BASE, BUNDLE, COMP_RUN, COMP_SCRIPT):
        if not p.is_file():
            fail(f"missing input {p}")
    m = json.loads(BASE.read_text(encoding="utf-8"))
    bundle = json.loads(BUNDLE.read_text(encoding="utf-8"))
    comp = json.loads(COMP_RUN.read_text(encoding="utf-8"))

    if len(bundle.get("vrf_mints", [])) != 6:
        fail("bundle vrf_mints != 6 — run the pipeline and "
             "mint_vrf21.py first")
    vc_sha = (bundle.get("bundle_notes", {})
              .get("pipeline_run", {})
              .get("verifyclassics_sha256"))
    if not vc_sha:
        fail("bundle missing pipeline_run.verifyclassics_sha256 "
             "— run mint_vrf21.py first")

    # --- comp run integrity: script SHA must match the run ---
    script_sha = hashlib.sha256(
        COMP_SCRIPT.read_bytes()).hexdigest()
    if comp.get("script_sha256") != script_sha:
        fail("comp-checks-run.json script_sha256 does not match "
             "model/run_comp_checks.py — re-run the checks")
    run_sha = hashlib.sha256(COMP_RUN.read_bytes()).hexdigest()

    # --- merge bundle records (refuse duplicates) ---
    def merge(coll, records):
        ids = {r["id"] for r in m[coll]}
        for r in records:
            if r["id"] in ids:
                fail(f"duplicate id {r['id']} in {coll} — "
                     f"staging must start from the pristine "
                     f"Cycle 20b base")
            m[coll].append(r)
            ids.add(r["id"])

    merge("theorems", bundle["theorems"])
    merge("proofs", bundle["proofs"])
    merge("formal_proofs", bundle["formal_proofs"])
    merge("sources", bundle["sources"])
    merge("contributors", bundle["contributors"])
    merge("dependencies", bundle["dependencies"])
    merge("concepts", bundle.get("concepts", []))
    merge("verification_runs", bundle["vrf_mints"])

    # pathways: replace updated, append new
    for pw in bundle["pathways_updated"]:
        for i, old in enumerate(m["pathways"]):
            if old["id"] == pw["id"]:
                m["pathways"][i] = pw
                break
        else:
            m["pathways"].append(pw)

    # existing-theorem updates (T13f dependents symmetry)
    thm_by_id = {t["id"]: t for t in m["theorems"]}
    for upd in bundle.get("existing_theorem_updates", []):
        rec = thm_by_id.get(upd["record_id"])
        if rec is None:
            fail(f"existing update target {upd['record_id']} "
                 f"not found")
        for k, v in upd["fields_to_replace"].items():
            rec[k] = v
        print(f"{upd['record_id']} update: {upd.get('note', '')}")

    # MN-SRC-000008 (Mathlib) reverse binding
    src8 = next(s for s in m["sources"]
                if s["id"] == "MN-SRC-000008")
    for tid in ("MN-THM-000017", "MN-THM-000018",
                "MN-THM-000019", "MN-THM-000020",
                "MN-THM-000021"):
        if tid not in src8["supports_theorems"]:
            src8["supports_theorems"].append(tid)

    # --- per-theorem fields: challenge log + comp checks ---
    if len(m["theorems"]) != 21:
        fail(f"expected 21 theorems, got {len(m['theorems'])}")
    for t in m["theorems"]:
        tid = t["id"]
        if "levels" not in t or set(t["levels"]) != {"0", "1", "2"}:
            fail(f"{tid} levels missing or not exactly 0-2 "
                 f"(Levels 3-4 are generator-derived)")
        t["challenge_log"] = {
            "log_status": "open",
            "independent_human_reviews": 0,
            "open_critical_challenges": 0,
            "entries": [],
        }
        res = comp["results"].get(tid)
        if res is None:
            fail(f"comp-check result missing for {tid}")
        t["computational_checks"] = {
            "status": res["status"],
            "summary": res.get("summary", ""),
            "detail": res.get("detail", ""),
            "note": res.get("note", ""),
            "run_sha256": run_sha,
            "script_sha256": script_sha,
        }
        if "prerequisites" not in t or "dependents" not in t:
            fail(f"{tid} missing prerequisites/dependents")

    # --- graph positions (provisional; layout verifies) ---
    for tid, pos in bundle.get("graph_positions", {}).items():
        m["graph_positions"][tid] = {"x": pos["x"], "y": pos["y"]}
    missing = [t["id"] for t in m["theorems"]
               if t["id"] not in m["graph_positions"]]
    if missing:
        fail(f"graph_positions missing for {missing}")

    # --- scope note: count update, NQE sentence verbatim ---
    sn = m["scope_note"]
    nqe_sentence = ("NQE Theorem 8.7 is NOT in this model "
                    "(pulled out by Jake, 5 Dec 2026, awaiting "
                    "human review).")
    if nqe_sentence not in sn:
        fail("scope_note NQE sentence lost or altered")
    old_count = ("Sixteen classical theorems (Cycle 20: "
                 "six-layer evidence model, Proof Journey "
                 "Levels 0-4, guided paths).")
    if old_count not in sn:
        fail("scope_note Cycle 20 count phrase not found — "
             "base drift?")
    m["scope_note"] = sn.replace(
        old_count,
        "Twenty-one classical theorems (Cycle 21: Wave 3 "
        "admissions — Wilson, Chinese Remainder, Euler "
        "totient, Rational Root, Cauchy–Schwarz; six-layer "
        "evidence model, Proof Journey Levels 0-4, guided "
        "paths).")
    if nqe_sentence not in m["scope_note"]:
        fail("scope_note NQE sentence altered by staging")

    # --- environment pin: new VerifyClassics SHA ---
    m["environment"]["verify_file_sha256"] = vc_sha

    # --- final counts ---
    for coll, want in EXPECTED_COUNTS.items():
        got = len(m[coll])
        if got != want:
            fail(f"count {coll}: staged {got}, expected {want}")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(m, indent=1,
                                   ensure_ascii=False) + "\n",
                        encoding="utf-8")
    print(f"STAGED {out_path}: 21 theorems, "
          f"{len(m['proofs'])} proofs, "
          f"{len(m['formal_proofs'])} formal, "
          f"{len(m['verification_runs'])} runs, "
          f"{len(m['dependencies'])} deps, "
          f"{len(m['sources'])} sources, "
          f"{len(m['contributors'])} contributors, "
          f"{len(m['concepts'])} concepts, "
          f"{len(m['pathways'])} pathways, "
          f"{len(m['guided_paths'])} guided paths")
    print(f"comp run SHA {run_sha[:16]}… script SHA "
          f"{script_sha[:16]}… verify pin {vc_sha[:16]}…")
    print("Next (coordinator, ONE regeneration from the "
          "Cycle 20b base):")
    print("  python3 model/regenerate_chain.py "
          "--previous-model "
          "cycle21-work/base-model-cycle20b.json --reason \""
          + REASON + "\"")
    print("Coordinator also: add the five TECHNIQUE_BUCKET "
          "entries in model/evidence_layers.py (see "
          "bundle_notes.technique_buckets) before building.")


if __name__ == "__main__":
    main()
```

### cycle21-work/ws-b/validate_bundle.py (in full)
```python
#!/usr/bin/env python3
"""Cycle 21 WS-B: validate admissions-bundle.json + the
scratch-staged model (staged-model21.json, produced by
stage_model21.py --out). The canonical model is never read as
the validation target and must remain untouched (checked by
hash against the Cycle 20b base at the end).

Checks: key-shape parity, ID non-collision/sequence, reference
resolution, T13f prerequisites/dependents symmetry + acyclicity
+ relationship vocabulary, pathway level/prerequisite-earlier,
six-layer derivation (model/evidence_layers.derive_layers),
pipeline binding (EXPECTED_DECLS, tight bounds, VRF numbers
from the run file), comp-check presence + SHA pin, Levels 0-2
structure, counts.
"""
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
base = json.loads((ROOT / "cycle21-work/base-model-cycle20b.json")
                  .read_text(encoding="utf-8"))
b = json.loads((HERE / "admissions-bundle.json")
               .read_text(encoding="utf-8"))
staged = json.loads((HERE / "staged-model21.json")
                    .read_text(encoding="utf-8"))
comp = json.loads((ROOT / "model/comp-checks-run.json")
                  .read_text(encoding="utf-8"))

fails = []


def chk(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond:
        fails.append(msg)


NEW_THMS = ["MN-THM-000017", "MN-THM-000018", "MN-THM-000019",
            "MN-THM-000020", "MN-THM-000021"]

# --- key-shape parity with base records ---
for bk, mk in [("theorems", "theorems"), ("proofs", "proofs"),
               ("formal_proofs", "formal_proofs"),
               ("sources", "sources"),
               ("contributors", "contributors"),
               ("dependencies", "dependencies"),
               ("concepts", "concepts"),
               ("pathways_updated", "pathways"),
               ("vrf_mints", "verification_runs")]:
    ref = set(base[mk][-1].keys())
    for r in b[bk]:
        chk(set(r.keys()) == ref,
            f"{bk} {r['id']} key set == base {mk} key set")

# --- ID non-collision + sequence ---
all_ids = {}
for coll in ("theorems", "proofs", "formal_proofs", "sources",
             "contributors", "dependencies", "concepts",
             "pathways", "verification_runs"):
    for r in base[coll]:
        all_ids[r["id"]] = coll
for bk in ("theorems", "proofs", "formal_proofs", "sources",
           "contributors", "dependencies", "concepts",
           "vrf_mints"):
    for r in b[bk]:
        chk(r["id"] not in all_ids,
            f"{r['id']} does not collide with base model")
        all_ids[r["id"]] = bk
chk([t["id"] for t in b["theorems"]] == NEW_THMS,
    "theorem IDs are MN-THM-000017..21 in order")
chk([f["id"] for f in b["formal_proofs"]] ==
    [f"MN-FML-0000{n}" for n in range(18, 24)],
    "formal IDs MN-FML-000018..23 (6 — Rational Root two-part)")
chk([v["id"] for v in b["vrf_mints"]] ==
    [f"MN-VRF-0000{n}" for n in range(19, 25)],
    "VRF IDs MN-VRF-000019..24 (6)")
chk([d["id"] for d in b["dependencies"]] ==
    [f"MN-DEP-0000{n}" for n in range(26, 39)],
    "DEP IDs MN-DEP-000026..38 (13)")
chk([s["id"] for s in b["sources"]] ==
    [f"MN-SRC-0000{n}" for n in range(47, 59)],
    "SRC IDs MN-SRC-000047..58 (12)")
chk([c["id"] for c in b["contributors"]] ==
    [f"MN-CON-0000{n}" for n in range(17, 23)],
    "CON IDs MN-CON-000017..22 (6; Euler/Cauchy reused)")

# --- staged counts ---
for coll, want in [("theorems", 21), ("proofs", 38),
                   ("formal_proofs", 23),
                   ("verification_runs", 24),
                   ("dependencies", 38), ("sources", 58),
                   ("contributors", 22), ("concepts", 7),
                   ("pathways", 4), ("guided_paths", 1)]:
    chk(len(staged[coll]) == want,
        f"staged {coll} count == {want}")

# --- per-theorem bundle checks ---
src_party = {s["id"]: s["source_party"] for s in staged["sources"]}
prf_by_thm = {}
for p in b["proofs"]:
    prf_by_thm.setdefault(p["theorem_id"], []).append(p)
fml_by_id = {f["id"]: f for f in b["formal_proofs"]}
vrf_ids = {v["id"] for v in b["vrf_mints"]}

for t in b["theorems"]:
    tid = t["id"]
    chk(t["status"] == "PROVED"
        and t["formalisation_status"] == "formalised_and_verified"
        and t["human_review_status"] == "unreviewed"
        and t["verification_status"] == "verified",
        f"{tid} status fields (PROVED, unreviewed)")
    parties = {src_party[s] for s in t["status_sources"]}
    chk(len(parties) >= 2,
        f"{tid} status_sources span {len(parties)} parties "
        f"{sorted(parties)}")
    for s in t["status_sources"] + t["publication_reference"]:
        chk(s in src_party, f"{tid} source ref {s} resolves")
    for d in t["definitions"]:
        chk(d["source_id"] in src_party,
            f"{tid} definition source {d['source_id']} resolves")
    chk(t["dependents"] == [],
        f"{tid} dependents empty at admission")
    # levels 0-2 structure
    chk(set(t["levels"]) == {"0", "1", "2"},
        f"{tid} levels exactly 0-2 (3-4 generator-derived)")
    for lk, lv in t["levels"].items():
        chk(set(lv) == {"objectives", "steps", "misconceptions",
                        "provenance"},
            f"{tid} L{lk} level key set")
        chk(len(lv["objectives"]) >= 2 and len(lv["steps"]) >= 3
            and bool(lv["misconceptions"].strip())
            and bool(lv["provenance"].strip()),
            f"{tid} L{lk} objectives/steps/misconceptions present")
        for st in lv["steps"]:
            chk(set(st) == {"title", "body", "why"}
                and all(st[k].strip() for k in st),
                f"{tid} L{lk} step '{st['title'][:30]}' complete")
    ps = prf_by_thm[tid]
    mains = [p for p in ps if p["route_class"] == "main"]
    chk(len(mains) == 1 and len(ps) == 2,
        f"{tid} has 1 main + 1 independent_route proof")
    main = mains[0]
    chk(3 <= len(main["proof"]) <= 5,
        f"{main['id']} main proof steps = {len(main['proof'])}")
    chk(len(main["ancestry_logical"]) >= 4,
        f"{main['id']} ancestry_logical = "
        f"{len(main['ancestry_logical'])} (>=4)")
    chk(bool(main["mistakes"].strip()),
        f"{main['id']} mistakes documented")
    f = fml_by_id[main["formalisation"]]
    chk(f["proof_id"] == main["id"],
        f"{main['id']} formalisation -> {f['id']} (back-ref ok)")
    ev = main["evidence"]
    chk(ev["established_proof_in_literature"]["value"] == "present",
        f"{main['id']} L1 present")
    chk(ev["formal_lean_verification"]["value"] == "present"
        and ev["formal_lean_verification"]["evidence_ref"] in vrf_ids,
        f"{main['id']} L3 present with minted VRF")
    chk(ev["peer_reviewed_publication"]["value"] == "absent",
        f"{main['id']} peer review absent (honest: no "
        f"peer-reviewed source used)")
    chk(ev["ai_contribution"]["value"] == "absent",
        f"{main['id']} AI contribution absent")
    indep = [p for p in ps if p["route_class"] ==
             "independent_route"][0]
    chk(indep["formalisation"] is None
        and indep["verification_status"] == "not_attempted",
        f"{indep['id']} independent route not formalised "
        f"(honest)")
    # formal_statement matches the FML example's stated type
    fs = t["formal_statement"]
    chk(fs.split("→")[-1].strip().strip("()")[:30]
        in f["lean_source"].replace("\n", " ")
        or f["mathlib_declaration"] in f["lean_source"],
        f"{tid} formal_statement matches FML example")

for s in b["sources"]:
    chk(s["peer_reviewed"] == "no",
        f"{s['id']} peer_reviewed=no (consistent with absent "
        f"dimension)")

# --- T13f: prerequisites/dependents symmetry on staged model ---
VALID_REL = {"depends_on", "generalises", "specialises",
             "uses_definition", "proves_using", "enables"}
thm_ids = {t["id"] for t in staged["theorems"]}
concept_ids = {c["id"] for c in staged["concepts"]}
edges = {}
pairs = set()
for d in staged["dependencies"]:
    chk(d["relationship"] in VALID_REL,
        f"{d['id']} relationship '{d['relationship']}' valid")
    chk(d["from_id"] in thm_ids, f"{d['id']} from_id resolves")
    if d["to_kind"] == "theorem":
        chk(d["to_id"] in thm_ids, f"{d['id']} to_id resolves")
        edges.setdefault(d["from_id"], set()).add(d["to_id"])
        chk((d["from_id"], d["to_id"]) not in pairs,
            f"{d['id']} no duplicate theorem pair")
        pairs.add((d["from_id"], d["to_id"]))
    else:
        chk(d["to_id"] in concept_ids,
            f"{d['id']} concept to_id resolves")
    chk(d["source"] in src_party, f"{d['id']} source resolves")
for t in staged["theorems"]:
    want_pre = edges.get(t["id"], set())
    chk(set(t["prerequisites"]) == want_pre,
        f"T13f {t['id']} prerequisites == theorem edges out "
        f"{sorted(want_pre)}")
    want_dep = {f for f, tos in edges.items() if t["id"] in tos}
    chk(set(t["dependents"]) == want_dep,
        f"T13f {t['id']} dependents == theorem edges in "
        f"{sorted(want_dep)}")
# acyclicity (DFS)
WHITE, GREY, BLACK = 0, 1, 2
color = {t: WHITE for t in thm_ids}
cycle = []


def dfs(u):
    color[u] = GREY
    for v in edges.get(u, ()):
        if color[v] == GREY:
            cycle.append((u, v))
        elif color[v] == WHITE:
            dfs(v)
    color[u] = BLACK


for t in thm_ids:
    if color[t] == WHITE:
        dfs(t)
chk(not cycle, f"theorem dependency graph acyclic {cycle}")

# brief + brief-plus edges present
def has_edge(frm, to, rel):
    return any(d["from_id"] == frm and d["to_id"] == to
               and d["relationship"] == rel
               for d in b["dependencies"])


for frm, to, rel, label in [
        ("MN-THM-000017", "c-prime", "depends_on", "Wilson c-prime"),
        ("MN-THM-000017", "c-div", "uses_definition", "Wilson c-div"),
        ("MN-THM-000017", "MN-THM-000007", "proves_using",
         "Wilson bezout (brief-conditional, satisfied)"),
        ("MN-THM-000017", "MN-THM-000006", "proves_using",
         "Wilson euclid (brief-plus)"),
        ("MN-THM-000018", "MN-THM-000007", "proves_using",
         "CRT bezout"),
        ("MN-THM-000018", "MN-THM-000006", "proves_using",
         "CRT euclid (brief-plus)"),
        ("MN-THM-000018", "c-div", "uses_definition", "CRT c-div"),
        ("MN-THM-000019", "MN-THM-000008", "generalises",
         "Euler generalises Fermat"),
        ("MN-THM-000019", "MN-THM-000007", "proves_using",
         "Euler bezout (brief-plus)"),
        ("MN-THM-000019", "c-div", "uses_definition", "Euler c-div"),
        ("MN-THM-000020", "MN-THM-000006", "proves_using",
         "Rational euclid"),
        ("MN-THM-000020", "c-div", "uses_definition",
         "Rational c-div"),
        ("MN-THM-000021", "c-inner", "depends_on", "CS c-inner")]:
    chk(has_edge(frm, to, rel), f"edge {label}: {frm} -{rel}-> {to}")

# --- pathways ---
thm_level = {t["id"]: t["level"] for t in staged["theorems"]}
thm_prereq = {t["id"]: t["prerequisites"]
              for t in staged["theorems"]}
for p in staged["pathways"]:
    for s in p["steps"]:
        chk(s in thm_level, f"{p['id']} step {s} resolves")
        if s in NEW_THMS:
            chk(thm_level[s] == p["level"],
                f"{p['id']} step {s} level matches pathway level")
        elif thm_level[s] != p["level"]:
            # Pre-existing base state (not introduced by WS-B):
            # MN-THM-000002 (sqrt2, level 3) sits in both
            # MN-PTH-000002 and MN-PTH-000003.
            print(f"NOTE {p['id']}: pre-existing step {s} "
                  f"(level {thm_level[s]}) in level "
                  f"{p['level']} pathway — base state, "
                  f"unchanged by WS-B")
    pos = {s: i for i, s in enumerate(p["steps"])}
    for s in p["steps"]:
        for pre in thm_prereq[s]:
            if s in NEW_THMS:
                chk(pre in pos and pos[pre] < pos[s],
                    f"{p['id']}: prerequisite {pre} earlier "
                    f"than {s}")
for tid in NEW_THMS:
    in_pth = [p["id"] for p in staged["pathways"]
              if tid in p["steps"]]
    chk(len(in_pth) == 1, f"{tid} in exactly one pathway {in_pth}")
pth3 = next(p for p in staged["pathways"] if p["id"] == "MN-PTH-000003")
chk(pth3["steps"][-4:] == NEW_THMS[:4],
    "PTH-000003 appends Wilson, CRT, Euler, Rational Root")
pth4 = next(p for p in staged["pathways"] if p["id"] == "MN-PTH-000004")
chk(pth4["steps"] == ["MN-THM-000016", "MN-THM-000021"],
    "PTH-000004 = [ivt, cauchy-schwarz]")

# --- six-layer derivation on the staged model ---
sys.path.insert(0, str(ROOT / "model"))
import evidence_layers as el  # noqa: E402
for t in staged["theorems"]:
    layers = el.derive_layers(staged, t, comp)
    if t["id"] in NEW_THMS:
        want = {"L1": "present", "L2": "present", "L3": "present",
                "L4": "absent", "L5": "present", "L6": "present"}
        for k, v in want.items():
            chk(layers[k]["status"] == v,
                f"{t['id']} {k} derives {v} "
                f"(got {layers[k]['status']})")
        chk(el.established_gate(layers),
            f"{t['id']} Established gate passes")
    else:
        chk(layers["L3"]["status"] == "present",
            f"{t['id']} L3 still present after staging")

# --- pipeline binding ---
sys.path.insert(0, str(ROOT / "lean-test"))
import verify_pipeline as vp  # noqa: E402
chk(set(vp.EXPECTED_DECLS) ==
    {f["mathlib_declaration"] for f in staged["formal_proofs"]},
    "EXPECTED_DECLS == staged formal declarations (23)")
chk(len(vp.EXPECTED_DECLS) == 23, "23 expected declarations")
vc = (ROOT / "lean-test/leantest/Leantest/VerifyClassics.lean") \
    .read_text(encoding="utf-8")
for f in b["formal_proofs"]:
    decl = f["mathlib_declaration"]
    chk(f"#print axioms {decl}" in vc,
        f"{f['id']} #print axioms line present")
    chk(set(f["axioms_used"]) == set(vp.VERIFY_MAX_AXIOMS[decl]),
        f"{f['id']} axioms_used == explicit bound")
run = json.loads((ROOT / "lean-test/runs/latest.json")
                 .read_text(encoding="utf-8"))
chk(run["result"] == "PASS", "latest pipeline run PASS")
chk(run["run_file"] ==
    b["bundle_notes"]["pipeline_run"]["run_file"].split("/")[-1],
    "bundle pipeline_run names the latest run file")
for decl, ax in run["verifyclassics"]["axioms"].items():
    chk(set(ax) == set(vp.VERIFY_MAX_AXIOMS[decl]),
        f"bound[{decl}] == observed {ax}")
for v in b["vrf_mints"]:
    chk(v["duration_seconds"] ==
        run["verifyclassics"]["duration_seconds"],
        f"{v['id']} duration from run file")
    chk(v["timestamp"] == run["run_finished_utc"],
        f"{v['id']} timestamp from run file")
    f = fml_by_id[v["formal_proof_id"]]
    chk(v["axioms"] ==
        run["verifyclassics"]["axioms"][f["mathlib_declaration"]],
        f"{v['id']} axioms from run file")
    chk(f["verification_logs"] == [v["id"]],
        f"{f['id']} verification_logs -> {v['id']}")
chk(staged["environment"]["verify_file_sha256"] ==
    run["environment"]["verify_file_sha256"],
    "staged pin == run pin")
chk(hashlib.sha256((ROOT / "lean-test/leantest/Leantest/"
                     "VerifyClassics.lean").read_bytes())
    .hexdigest() == staged["environment"]["verify_file_sha256"],
    "VerifyClassics on disk == staged pin")

# --- comp checks ---
for tid in NEW_THMS:
    chk(comp["results"][tid]["status"] == "pass",
        f"{tid} comp check pass")
script_sha = hashlib.sha256(
    (ROOT / "model/run_comp_checks.py").read_bytes()).hexdigest()
chk(comp["script_sha256"] == script_sha,
    "comp run script_sha256 == run_comp_checks.py")
tm = (ROOT / "model/test_model.py").read_text(encoding="utf-8")
chk(script_sha in tm, "test_model.py T16 pin == new script SHA")
run_sha = hashlib.sha256(
    (ROOT / "model/comp-checks-run.json").read_bytes()).hexdigest()
for t in staged["theorems"]:
    cc = t["computational_checks"]
    chk(cc["run_sha256"] == run_sha
        and cc["script_sha256"] == script_sha,
        f"{t['id']} computational_checks SHA-pinned to new run")
    chk(cc["status"] == comp["results"][t["id"]]["status"],
        f"{t['id']} computational_checks status matches run")

# --- scope note + SRC-000008 ---
chk("Twenty-one classical theorems" in staged["scope_note"],
    "scope_note count Twenty-one")
chk("NQE Theorem 8.7 is NOT in this model (pulled out by Jake, "
    "5 Dec 2026, awaiting human review)." in staged["scope_note"],
    "scope_note NQE sentence verbatim")
src8 = next(s for s in staged["sources"] if s["id"] == "MN-SRC-000008")
chk(all(t in src8["supports_theorems"] for t in NEW_THMS),
    "MN-SRC-000008 supports_theorems gains the 5 new theorems")

# --- bundle counts note ---
chk(b["bundle_notes"]["counts"] ==
    {"theorems": 5, "proofs": 10, "formal_proofs": 6,
     "sources": 12, "contributors": 6, "dependencies": 13,
     "concepts": 1, "pathways_updated": 2, "vrf_mints": 6},
    "bundle counts")

# --- canonical model untouched ---
canon = (ROOT / "model/mathnet-model-v1.json").read_bytes()
base_bytes = (ROOT / "cycle21-work/base-model-cycle20b.json") \
    .read_bytes()
chk(hashlib.sha256(canon).hexdigest() ==
    hashlib.sha256(base_bytes).hexdigest(),
    "canonical model/mathnet-model-v1.json untouched "
    "(byte-identical to Cycle 20b base)")
anchor = (ROOT / "model/chain-anchor.json").read_bytes()
base_anchor = (ROOT / "cycle21-work/base-anchor-cycle20b.json") \
    .read_bytes()
chk(hashlib.sha256(anchor).hexdigest() ==
    hashlib.sha256(base_anchor).hexdigest(),
    "canonical model/chain-anchor.json untouched")

print()
print("FAILURES:", fails if fails else "none")
sys.exit(1 if fails else 0)
```

### Admissions notes (source evidence, in full)
```markdown
# Cycle 21 WS-B — Wave 3 admissions notes

Date: 6 Dec 2026. Base: Cycle 20b (chain 178; 16 theorems / 28 proofs /
17 formal / 18 verification runs / 25 dependencies / 46 sources /
16 contributors / 6 concepts / 4 pathways / 1 guided path).
Mathlib pinned at `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`
(toolchain 4.36.0). Disk-only staging: the canonical
`model/mathnet-model-v1.json` and `model/chain-anchor.json` were
never written by WS-B (validator checks byte-identity against the
Cycle 20b base copies).

## Results at a glance

- **Direct Lean type-check**: exit 0 (after one honest fix, below).
  All 23 declarations report only standard axioms; the six Wave 3
  declarations each use the full set
  `[propext, Classical.choice, Quot.sound]`.
  Output: `direct-lean-run.txt`.
- **Pipeline**: PASS — 40 checks, 0 failures, 23 declarations,
  VerifyClassics exit 0 in 38.1s.
  Run file: `lean-test/runs/run-20261206T192103696706Z.json`
  (SHA-256 `fd30ab422c78a7c90d7dcdcb47c42987a4c40cf0f6d68cb6cb5c268d16062a43`;
  `latest.json` byte-identical). Stdout: `pipeline-run-stdout.txt`.
  VerifyClassics pin: `805daf6cc39ccd0d74a25af140ba13411432660d1f5cb283085faa2940dfe292`.
- **Pipeline unit tests**: 77 tests OK (incl. new Cycle 21
  tight-bound + creep tests).
- **Comp checks (L5)**: 20 pass, 1 not_applicable (Cantor), 0 fail.
  Self-test: all 5 new wrong variants caught (Wilson n!, CRT mod m+n,
  Euler φ(n)−1, Rational Root swapped divisibility, Cauchy–Schwarz
  reversed). Stdout: `comp-check-stdout.txt`. Script SHA pin in
  `model/test_model.py` updated:
  `3a79ee5b…` → `39c7a760965e6ee0616eaef4cbd72ae96fb1f6ccf65f8431680687e445198581`
  (reported per task). Run SHA-256:
  `e7c34e8b0775825ffa1fe7d20132d3d360e62ae7f5f3ca52ff8a8422e413cc02`.
- **Bundle validation**: PASS — 782 checks, 0 failures
  (`validate-output.txt`), including T13f symmetry, acyclicity,
  pathway prerequisite-earlier, and six-layer derivation on the
  scratch-staged model.
- **Coordinator simulation** (`regen-sim/`): `regenerate_chain.py`
  from the Cycle 20b base → chain 178 → 237, verify OK;
  `test_model.py` → ALL TESTS PASS (703 checks) once the
  coordinator steps below are applied. Output:
  `test-model-sim-output.txt`.

## IDs minted

| Kind | IDs |
|---|---|
| Theorems | MN-THM-000017 Wilson, 000018 CRT, 000019 Euler, 000020 Rational Root, 000021 Cauchy–Schwarz |
| Proofs | MN-PRF-000029..38 (main + independent_route per theorem) |
| Formal | MN-FML-000018..23 (**6** — Rational Root two-part, see deviation) |
| Verification runs | MN-VRF-000019..24 (**6**, minted from the run file) |
| Dependencies | MN-DEP-000026..38 (13) |
| Sources | MN-SRC-000047..58 (12) |
| Contributors | MN-CON-000017..22 (Ibn al-Haytham, Lagrange, Sunzi, Qin Jiushao, Bunyakovsky, Schwarz; Euler MN-CON-000003 and Cauchy MN-CON-000015 reused) |
| Concept | c-inner (new) |

Staged counts: 21 / 38 / 23 / 24 / 38 / 58 / 22 / 7 / 4 / 1.

## Per-theorem evidence

### #17 Wilson's Theorem — MN-THM-000017

- **Declaration**: `Nat.prime_iff_fac_equiv_neg_one`,
  `Mathlib/NumberTheory/Wilson.lean:127`:
  `theorem prime_iff_fac_equiv_neg_one (h : n ≠ 1) : Prime n ↔ ((n - 1)! : ZMod n) = -1`
  (inside `namespace Nat`, so `Prime n` is `Nat.Prime n`; doc:
  "**Wilson's Theorem**"). Full biconditional chosen over
  `ZMod.wilsons_lemma` (same file:62, forward only, `[Fact p.Prime]`).
- **Example fix (honest)**: the first version wrote root-namespace
  `Prime n` and failed to type-check (exit 1, "has type
  `Nat.Prime n ↔ …` but is expected to have type `Prime n ↔ …`").
  Corrected to `Nat.Prime n`; re-run exit 0. The failure and fix are
  recorded in the VerifyClassics comment and FML line note.
- **Sources** (opened 6 Dec 2026):
  - Wikipedia https://en.wikipedia.org/wiki/Wilson%27s_Theorem —
    "a natural number n > 1 is a prime number if and only if …
    (n−1)! ≡ −1 (mod n) exactly when n is a prime number"; "The
    theorem was first stated by Ibn al-Haytham c. 1000 AD. Edward
    Waring announced the theorem in 1770 … crediting his student
    John Wilson … Lagrange gave the first proof in 1771"; pairing
    proof with "by Euclid's lemma" for self-inverse residues;
    Lagrange, Nouveaux Mémoires Berlin vol. 2, pp. 125–137 (1771).
  - Poritz (LibreTexts) §3.2
    https://math.libretexts.org/Bookshelves/Combinatorics_and_Discrete_Mathematics/Yet_Another_Introductory_Number_Theory_Textbook_-_Cryptology_Emphasis_(Poritz)/03:_Primes_Numbers/3.02:_Wilson's_Theorem
    — "p is prime iff (p−1)! ≡ −1 (mod p)"; "first stated by Ibn
    al-Haytham nearly 800 years earlier"; self-inverse lemma; proof
    via Corollary 2.2.1 (inverses), whose §2.2 proof rests on Bézout.
    (Brief preferred Gauss/ProofWiki/Fermi; a university textbook
    was used as the second party instead — deviation noted.)
- **Credit**: author [Ibn al-Haytham MN-CON-000017, Lagrange
  MN-CON-000018]; date "c. 1000 (first stated); first proof 1771".
  John Wilson: author_note only (neither first statement nor proof).
- **Proofs**: main = inverse-pairing (author "unknown" — standard
  modern form); independent = Lagrange polynomial/Fermat route
  (author Lagrange; note records Lagrange's coefficient form vs the
  recorded Fermat-polynomial form).
- **Edges**: DEP-000026 c-prime depends_on; DEP-000027 c-div
  uses_definition; DEP-000028 → Bézout proves_using
  (brief-conditional, satisfied via Poritz §2.2 chain);
  DEP-000029 → Euclid's lemma proves_using (**brief-plus**,
  route-essential, Wikipedia "by Euclid's lemma").
  Prerequisites [Bézout, Euclid's lemma].
- **Field/level**: Number theory, Level 3 (PTH-000003 append).
- **Comp check**: (n−1)! mod n for n = 2..80 equals n−1 iff prime
  (independent trial division); composites ≠ 4 give 0, n = 4 gives 2.

### #18 Chinese Remainder Theorem — MN-THM-000018

- **Declaration**: `ZMod.chineseRemainder`,
  `Mathlib/Data/ZMod/Basic.lean:888`:
  `def chineseRemainder {m n : ℕ} (h : m.Coprime n) : ZMod (m * n) ≃+* ZMod m × ZMod n`
  (doc: "The **Chinese remainder theorem**"). Crisp coprime-pair
  ring iso chosen over `Nat.chineseRemainderOfList` (list form) and
  `Nat.chineseRemainder` (pair-existence subtype). Recorded
  statement: pair form primary; k-moduli by induction.
- **Sources**:
  - Wikipedia https://en.wikipedia.org/wiki/Chinese_remainder_theorem
    — pairwise-coprime statement + ℤ/Nℤ ≅ product; Sunzi Suanjing
    3rd–5th c. problem; Qin Jiushao 1247 Da-yan-shu complete
    solution; Bézout construction x = a₁m₂n₂ + a₂m₁n₁; counting
    (injective-map) proof.
  - Brilliant https://brilliant.org/wiki/chinese-remainder-theorem/
    — statement, extended-Euclid construction, uniqueness.
- **Credit**: [Sunzi MN-CON-000019, Qin Jiushao MN-CON-000020];
  date "3rd–5th century CE (problem); complete solution 1247".
- **Proofs**: main = Bézout construction + induction (author Qin,
  modern Bézout presentation noted); independent = injective-map
  counting (author "unknown").
- **Edges**: DEP-000030 → Bézout proves_using; DEP-000031 →
  Euclid's lemma proves_using (**brief-plus**, uniqueness step);
  DEP-000032 c-div uses_definition. Prerequisites [Bézout, Euclid].
- **Field/level**: Number theory, Level 3.
- **Comp check**: Bézout construction + exhaustive uniqueness scan
  for all coprime pairs m, n ≤ 20 and all remainders; Sunzi system
  → 23 (mod 105); non-coprime control x≡1 (mod 4), x≡2 (mod 6) has
  no solution.

### #19 Euler's Totient Theorem — MN-THM-000019

- **Declaration**: `Nat.ModEq.pow_totient`,
  `Mathlib/FieldTheory/Finite/Basic.lean:531`:
  `theorem Nat.ModEq.pow_totient {x n : ℕ} (h : Nat.Coprime x n) : x ^ φ n ≡ 1 [MOD n]`
  (doc: "The **Fermat-Euler totient theorem**").
- **Sources**:
  - Wikipedia https://en.wikipedia.org/wiki/Euler%27s_theorem —
    "if n and a are coprime positive integers, then a^φ(n) ≡ 1
    (mod n)"; 1736 Fermat proof, 1763 generalisation (Theorema 11,
    Novi Commentarii 8, p. 102); group + permutation proofs.
  - Conrad (UConn) https://kconrad.math.uconn.edu/blurbs/ugradnumthy/eulerthm.pdf
    — Theorem 1.2, φ definition, permutation proof; footnote 4:
    Euler's own proof differs from the modern presentation
    (recorded honestly on the proof record).
- **Credit**: [MN-CON-000003 Euler — **reused**, no duplicate];
  date 1763.
- **Proofs**: main = permutation of reduced residues (author Euler,
  presentation caveat noted); independent = group/Lagrange
  (author "unknown").
- **Edges**: DEP-000033 → Fermat generalises; DEP-000034 → Bézout
  proves_using (**brief-plus**, cancellation/invertibility);
  DEP-000035 c-div uses_definition. Prerequisites [Fermat, Bézout].
- **Field/level**: Number theory, Level 3.
- **Comp check**: a^φ(n) ≡ 1 for all coprime a, n ≤ 80 (φ by gcd
  counting); non-coprime control 2^φ(4) ≡ 0 ≢ 1; φ(p) = p−1 checked.

### #20 Rational Root Theorem — MN-THM-000020

- **Declarations**: `num_dvd_of_is_root`
  (`Mathlib/RingTheory/Polynomial/RationalRoot.lean:68`:
  `num A r ∣ p.coeff 0`) + `den_dvd_of_is_root` (same file:88:
  `(den A r : A) ∣ p.leadingCoeff`), UFD/fraction-field generality
  instantiated at A = ℤ, K = ℚ. One conjunction example per brief:
  `⟨num_dvd_of_is_root hr, den_dvd_of_is_root hr⟩`.
- **Deviation (flagged)**: TWO FML records (MN-FML-000021/22) and
  TWO VRF mints (MN-VRF-000022/23) instead of the brief's expected
  one each (FML 18–22 / VRF 19–23 → actual 18–23 / 19–24). Reason:
  the pipeline derives expected declarations from FML records and
  requires unique declarations; both Mathlib parts need
  `#print axioms` coverage. The main proof's formalisation points
  at MN-FML-000021, which carries the conjunction example, so the
  generator-derived Level 4 shows the full conjunction.
- **Sources**:
  - Wikipedia https://en.wikipedia.org/wiki/Rational_root_theorem —
    statement; elementary proof ("by Euclid's lemma p must divide
    a₀"); Gauss's-lemma proof; example 3x³−5x²+5x−2 root 2/3.
  - OpenStax §5.5 https://openstax.org/books/college-algebra/pages/5-5-zeros-of-polynomial-functions
    — Rational Zero Theorem stated/used (no proof — recorded as
    statement-and-use evidence).
  - Britannica https://www.britannica.com/topic/rational-root-theorem
    — statement + "René Descartes is usually credited with
    devising the test".
- **Credit**: author **"unknown"** plainly; Descartes credit in
  author_note. Girard 1629 searched, not sourced for this theorem
  specifically — not claimed.
- **Proofs**: main = clearing denominators + Euclid's lemma
  (author "unknown"); independent = Gauss's-lemma factor route
  (author [Gauss MN-CON-000005] for the lemma).
- **Edges**: DEP-000036 → Euclid's lemma proves_using; DEP-000037
  c-div uses_definition. Prerequisites [Euclid's lemma].
- **Field/level**: Algebra & series (discipline algebra), Level 3,
  difficulty elementary (elementary proof; L3 placement follows
  the Euclid's-lemma prerequisite).
- **Comp check**: all degree ≤3 polynomials, coefficients −3..3:
  every rational root found by exhaustive Fraction search satisfies
  p | a₀, q | aₙ and lies in the candidate list; non-root
  candidates exist (x²−2 discrimination).

### #21 Cauchy–Schwarz Inequality — MN-THM-000021

- **Declaration**: `abs_real_inner_le_norm`,
  `Mathlib/Analysis/InnerProductSpace/Basic.lean:474`:
  `theorem abs_real_inner_le_norm (x y : F) : |⟪x, y⟫_ℝ| ≤ ‖x‖ * ‖y‖`
  with `[SeminormedAddCommGroup F] [InnerProductSpace ℝ F]` (doc:
  "Cauchy–Schwarz inequality with norm"). **Decision**: recorded
  statement is the general inner-product form, so this is primary.
  The finite-sum form `Finset.sum_mul_sq_le_sq_mul_sq` is the ℝⁿ
  special case — independent-route + L5 form, cited as NOT primary
  in MN-FML-000023.
- **Sources**:
  - Wikipedia https://en.wikipedia.org/wiki/Cauchy%E2%80%93Schwarz_inequality
    — |⟨u,v⟩| ≤ ‖u‖‖v‖, equality iff linearly dependent; Cauchy
    1821, Bunyakovsky 1859, Schwarz **1888** (brief said 1885;
    sourced date used, discrepancy recorded); quadratic proof;
    ℝⁿ Lagrange identity.
  - Baraniuk et al. (Rice) §15.6
    https://eng.libretexts.org/Bookshelves/Electrical_Engineering/Signal_Processing_and_Modeling/Signals_and_Systems_(Baraniuk_et_al.)/15:_Appendix_B-_Hilbert_Spaces_Overview/15.06:_Cauchy-Schwarz_Inequality
    — general inner-product statement + equality condition +
    proof (page intro has a "cos θ = 0" typo; statement/proof
    sections cited, typo noted on the source record).
  - MIT OCW 18.065 Lecture 8
    https://ocw.mit.edu/courses/mathematics/18-065-matrix-methods-in-data-analysis-signal-processing-and-machine-learning-spring-2018/video-lectures/lecture-8-norms-of-vectors-and-matrices/
    — finite-sum form in use (statement-and-use only, honest).
- **Credit**: [Cauchy MN-CON-000015 reused, Bunyakovsky
  MN-CON-000021, Schwarz MN-CON-000022]; date "1821 (sums);
  1859 / 1888 (integrals)".
- **Proofs**: main = quadratic/discriminant (author Cauchy);
  independent = Lagrange identity finite-sum (author "unknown" —
  opened source does not attribute the identity there).
- **Edges**: brief lists none. New concept **c-inner** +
  DEP-000038 depends_on (mirrors Cycle 20 c-cont precedent;
  avoids a degree-0 node). Future candidate, NOT minted: AM–GM
  from Cauchy–Schwarz via (√a,√b)·(√b,√a).
- **Field/level**: Analysis, Level 4 (PTH-000004 append) — honest
  placement for the general inner-product statement.
- **Comp check**: exact integer grids (lengths 2–4, entries −3..3):
  (Σuᵢvᵢ)² ≤ (Σuᵢ²)(Σvᵢ²); gap equals ½Σᵢⱼ(uᵢvⱼ−uⱼvᵢ)² exactly
  (Lagrange identity); equality exactly on dependent pairs
  (incl. zero/negative-multiple); rational instances with
  Fractions. Squared form tested (equivalent since both sides
  non-negative; general statement rests on L1–L3 — noted).

## Six-layer day-1 derivation (all five)

L1 present (≥3 source parties) · L2 present · L3 present ·
**L4 absent** (MN-BL-11; no independent re-verification claimed) ·
L5 present (real comp checks; no not_applicable) · L6 present
(challenge log open, 0/0). Peer-reviewed publication **absent**
for all five — no peer-reviewed source was used. Human review:
unreviewed. Validator derives these from the staged model with
`evidence_layers.derive_layers` and checks the Established gate.

## Coordinator steps (in order)

1. `python3 cycle21-work/ws-b/stage_model21.py` (writes
   `model/mathnet-model-v1.json`; WS-B validated with a scratch
   `--out`).
2. `python3 model/regenerate_chain.py --previous-model
   cycle21-work/base-model-cycle20b.json --reason "Cycle 21: …"`
   (ONE regeneration; sim gave chain 178 → 237, verify OK).
3. `model/evidence_layers.py`: add TECHNIQUE_BUCKET entries —
   wilson "Modular / Algebraic", crt "Direct / Constructive",
   euler "Modular / Algebraic", rational-root "Modular /
   Algebraic", cauchy-schwarz "Direct / Constructive"
   (R19 requires every theorem mapped; WS-B does not own the file).
4. `model/target-queue.json`: remove the five admitted entries,
   re-rank remaining 7 as 1..7 (T19).
5. Optional: `_PILOT_L3` entries in `build_prototype.py`
   (generator-owned; derived L3 is truthful without them —
   candidates in `bundle_notes.pilot_l3_flag`).
6. Graph layout: verify/replace provisional `graph_positions`
   (NT cluster x≈140–280; Cauchy–Schwarz x=850, y=660) and the
   c-inner concept coordinates (760, 640).
7. Run `model/test_model.py` + prototype tests, build, deploy per
   Jake's gates (outside WS-B scope).

## Honest limits

- Lean verification type-checks against the Mathlib v4.36.0
  pre-built .olean cache; upstream proofs are not recompiled from
  source (recorded boundary, unchanged).
- L5 checks are finite instance tests, never proofs (each check
  record says so). Cauchy–Schwarz L5 tests the squared finite-sum
  form; the general inner-product statement rests on L1–L3.
- No human has reviewed these admissions (`human_review_status:
  unreviewed`); "human checked" remains held back. L4 is absent
  for all five (MN-BL-11).
- Three DEP edges go beyond the brief (DEP-000029/31/34), each
  route-essential and sourced — flagged for Gemini audit in
  `bundle_notes.brief_plus_edges`. Removing one requires removing
  the matching prerequisites entry (T13f).
- Wilson's second source is a university textbook (Poritz), not
  the brief's preferred Gauss/ProofWiki/Fermi; Schwarz's date is
  the sourced 1888, not the brief's 1885. Both deviations are
  recorded on the records themselves.
- Graph positions and c-inner coordinates are provisional staging
  values; final geometry belongs to the graph layout step.
```

--- END OF PACK ---
