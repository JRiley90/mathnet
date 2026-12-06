# MATHNET Cycle 22 — build log

Cycle 22 (6 Dec 2026, evening): Path B + Path C admissions
(21 → 26 theorems), Guided Paths B and C with stepping,
MN-BL-19 field-cluster graph scaling with a synthetic-30
benchmark, and Gemini's three Cycle 21 polish catches plus
the companion-label cosmetic. Disk-only build under Jake's
blanket approval (6 Dec 2026 ~3:47pm); no push, deploy, or
shared-Doc write in this build — the parent handles the
Gemini verdict turn, upload, CI, live check, and deploy.

## 1. Mandate and audit read

Gemini's Cycle 21 verdict (PASS — CLEARED FOR UPLOAD) and
Cycle 22 audit §(e) were read from the shared Doc export
(`cycle22-work/shared-doc-export.txt`, lines 1522+): Path B
prep (#22 Well-Ordering, #23 Division Algorithm → Guided
Path B), Path C prep (#24 Completeness, #25 Archimedean,
#26 Bolzano–Weierstrass → Guided Path C), MN-BL-19 next step
(field-cluster collapse/expand + 30-theorem synthetic
benchmark), three polish catches + the Rational Root
companion label. Every declaration claim was verified
against the pinned Mathlib (fc4f59e) by grep + Lean `#check`
/ `#print axioms`; every source was opened live. Where
Gemini and disk disagreed, disk won (see §2 deviations).

Coordinator declaration decisions (verified on disk):
`Nat.find_spec` (Find.lean:70, axioms []) + `Nat.find_min'`
(:78, []) for Well-Ordering; `Nat.div_add_mod` (Lean core
Init/Data/Nat/Div/Basic.lean:241, [propext]) + `Nat.mod_lt`
(Init/Prelude.lean:2418, []) for the Division Algorithm —
the EuclideanDomain route is closed at ℕ (no
`EuclideanDomain ℕ` instance; synthInstanceFailed), so the
two core FMLs carry `declaration_home: "lean_core"` and
their View-in-Lean links point at leanprover/lean4
(commit 611c117b) under `src/`; `Real.exists_isLUB`
(Archimedean/Real/Basic.lean:54), `exists_nat_gt`
(Archimedean/Defs.lean:76 at ℝ), `tendsto_subseq_of_bounded`
(MetricSpace/Sequences.lean:39 at ℝ).

## 2. Admissions (21 → 26)

All five passed the full Admission Checklist: ≥2
independent source parties opened live with quoted text,
exact declaration/file/line at fc4f59e (core at toolchain
611c117b), structured main + independent-route proofs,
Levels 0–4 authored truthfully (3–4 generator-derived),
six-layer derivation with real L5 instance checks, Lean
pipeline PASS, MN-VRF mints, one regeneration.

- **#22 Well-Ordering Principle on ℕ** (MN-THM-000022,
  Set theory & logic, Level 2). Author "unknown" plainly —
  a classical property of ℕ equivalent to induction; no
  traced first proof claimed. Sources: Wikipedia +
  Brilliant. Main proof: induction ⇒ well-ordering by
  contradiction; independent route: the `Nat.find`
  least-witness construction (the formalisation route).
  FML-000024/25 share one conjunction example; both
  zero-axiom. Edges: c-induct proves_using, c-contra
  proves_using.
- **#23 Division Algorithm** (MN-THM-000023, Number
  theory, Level 2). Author "unknown" plainly; Euclid
  Elements VII note (anthyphairesis VII.1–2 verified live;
  VII.30 rests on Book VII gcd machinery indirectly — the
  stronger VII.30 claim was softened, source wins).
  Sources: Wikipedia (Euclidean division) + OU notes (PDF
  opened live, no fallback needed). Main proof:
  well-ordering (least element of {r : ∃q, m = nq + r});
  independent: strong induction on m. The Lean example
  proves existence + uniqueness from `Nat.div_add_mod` +
  `Nat.mod_lt` with core auxiliaries `Nat.div_eq_of_lt_le`,
  `Nat.mul_add_mod`, `Nat.mod_eq_of_lt` named (no omega).
  Edges: Well-Ordering proves_using (new theorem→theorem),
  c-div uses_definition, c-induct proves_using
  (route-scoped); Bézout gains prerequisite Division
  Algorithm (DEP-000050).
- **#24 Completeness of ℝ / LUB** (MN-THM-000024,
  Analysis, Level 4). Credit: Bolzano 1817 (MN-CON-000016
  reused), Dedekind 1872 (MN-CON-000023 new), Cantor 1872
  (MN-CON-000013 reused); Bertrand 1849 cut anticipation
  noted, author list unchanged. Sources: Wikipedia LUB +
  LibreTexts Dumas §8.5 (brief URL 404'd live; corrected
  §8.5 URL opened — substitution recorded on SRC-000064).
  Main proof: Dedekind cut boundary (no Archimedean
  dependence — avoids a cycle with #25); independent:
  Cauchy-sequence route (Mathlib's actual route, recorded
  honestly on the FML: `exists_isLUB` via CauSeq uses the
  Archimedean instance proved first — no circularity).
  Edge: c-cont depends_on; IVT gains prerequisites
  Completeness + Archimedean (DEP-000051/52).
- **#25 Archimedean Property** (MN-THM-000025, Analysis,
  Level 4). Credit: Eudoxus c. 4th century BCE
  (MN-CON-000024), Archimedes c. 225 BCE (MN-CON-000025;
  within the live-verified lifespan c. 287–212 BCE, Axiom
  V verified live); Stolz naming recorded as "in the
  1880s" per the opened source (1883 not asserted).
  Sources: Wikipedia + LibreTexts Zakon §2.5. Main proof:
  from completeness (sup ℕ by contradiction);
  independent: construction route. Edges: Completeness
  proves_using (new theorem→theorem), c-contra
  proves_using.
- **#26 Bolzano–Weierstrass** (MN-THM-000026, Analysis,
  Level 4). Credit: Bolzano 1817 (reused), Weierstrass
  1860s (MN-CON-000026 new; consistent with the sourced
  "some fifty years later" than 1817). Sources: Wikipedia
  + LibreTexts Boman §7.3 (opened within Chapter 7).
  Main proof: bisection nested intervals (completeness +
  Archimedean); independent: monotone subsequence (peak
  argument + bounded monotone convergence). Edges:
  Completeness proves_using, Archimedean proves_using,
  c-cont depends_on.

L5 computational checks (all exact arithmetic, each with
wrong-variant self-tests that must fail): least-witness
search over decidable predicates (#22); exhaustive
m<600, n<60 division + uniqueness enumeration (#23);
Fraction bisection maintaining lo²<2≤hi² with exact
width 2^-k, finite-set sup=max, {1−1/n} sup=1 witnesses
(#24); Fraction Archimedean witnesses n=floor(x)+1 with
minimality + ε-form (#25); exact rational subsequence
extraction with tail bounds + peak-argument monotone
extraction (#26 — the honesty note states finite
computation exercises the extraction algorithm and bounds
on instances and does not verify the infinitary
statement). Run: 25 pass, 1 not_applicable (Cantor,
allowlist unchanged), 0 fail; the 21 pre-existing results
byte-identical to Cycle 21. T16 pin updated to script
SHA e108ce65….

Lean: VerifyClassics.lean now 30 declarations (SHA
21ad3aba… after coordinator reformatted four examples to
the bundle `lean_source` texts verbatim — Cycle 21
verbatim precedent; WS-B's single-line forms were
token-identical but not verbatim). Direct type-check
exit 0. Pipeline PASS 47 checks, 0 failures
(run-20261206T200617200749Z.json, VerifyClassics 52.3s).
Observed axioms: find_spec [], find_min' [], div_add_mod
[propext], mod_lt [], exists_isLUB / exists_nat_gt /
tendsto_subseq_of_bounded full standard set; explicit
VERIFY_MAX_AXIOMS bounds set from observation, with
Classical.choice-creep unit tests for the three
zero-axiom declarations. WS-B found and fixed a real
pipeline bug: `parse_axioms`' `[^']+` regex silently
dropped the primed name `Nat.find_min'`; the pattern now
allows prime-separated segments. Pipeline unit suite:
83 pass. Mints MN-VRF-000025..31 (core-toolchain sentence
on the two DivAlg mints).

Six-layer derivation: each new theorem L1/L2/L3/L5/L6
present, L4 absent, strength 75, depth 5/6, gate
ESTABLISHED. Collection: 26/26 Established, mean depth
5.0 of 6, mean strength 75/100. L4 remains 0/26
(MN-BL-11); "human checked" still held back.

## 3. Guided paths B + C

- **MN-GP-000002 "From Peano Axioms to FTA"**:
  c-induct → Well-Ordering → Division Algorithm → Bézout
  → Euclid's Lemma → FTA. Every adjacent theorem pair is
  backed by a real theorem→theorem edge (DivAlg→WO,
  Bézout→DivAlg new, Euclid→Bézout, FTA→Euclid).
- **MN-GP-000003 "Building the Real Numbers"**:
  √2 → Completeness → Archimedean → IVT →
  Bolzano–Weierstrass. Two joints are narrative, not
  dependencies (Completeness after √2; BW after IVT) and
  are marked `link: "motivates"` in the model, rendered
  distinctly ("motivating link (not a dependency edge)"),
  and explained in words in the step notes.

Both render in the Journey tab with prev/next stepping:
per-path Previous/Next buttons follow the path order, the
current step is highlighted (cyan outline), an aria-live
"Step k of n" status tracks position, and the step's own
theorem button opens the detail view. The transition
logic (`pathStepNext`/`pathStepLabel`) is pure and
Node-tested from the shipped HTML by R26. New guard T18b:
adjacent theorem steps must have a theorem→theorem edge
later→earlier or an explicit motivates marker with an
explanatory note (Path A passes unchanged).

Pathways: MN-PTH-000002 appends Well-Ordering, Division
Algorithm; MN-PTH-000004 reordered to [Completeness,
Archimedean, IVT, Bolzano–Weierstrass, Cauchy–Schwarz]
(topological under IVT's new prerequisites).

## 4. Graph scalability (MN-BL-19)

Field-cluster collapse/expand shipped in graph_v2.js:
each field column can collapse into one pill ("N
theorems", visible count follows filters); the keyboard
mirror lists drawn nodes only plus one pill button per
collapsed field ("Field cluster: <Field>, N theorems
collapsed. Press Enter to expand."); concepts never
collapse; edges incident to collapsed theorems aggregate
to the pill centre (alpha 0.35, no aggregated labels,
pill→pill bundles deduplicated); selection/hover/focus
inside a collapsing field clears rather than going
invisible, and select/focus auto-expand first; search
auto-expands clusters containing hits (wired in
graph_wiring applyFilters + the Enter handler); the
counter reports drawn theorems with "(Y in collapsed
clusters)" when Y>0. Default: all expanded — painting is
unchanged until a collapse. Chips are native buttons
(aria-pressed) in a JS-created `#graph-clusters` bar after
the stage. Pure cluster logic Node-tested (74 PASS) +
stub-DOM smoke (27 PASS); contrast computed ≥4.5:1 both
themes for chip/pill text.

Geometry (bench30.py, 26 real + 4 synthetic): shipped-26
real baseline hard violations 0 on desktop and narrow,
(f)=0 both (stage 991×2554 / 560×2163; titles 12.98px /
11.19px). Synthetic-30: (a)–(e) 0 on both layouts; (f)
desktop 0, narrow 2 (stage 1025×1978 / 560×2336). R26's
own in-suite synthetic-30 (26 + 4 clones of real
theorems) reports f=0/0. The narrow f=2 at synthetic-30
is the first non-zero crossing count; clusters are the
mitigation path. MN-BL-19 stays in progress (routed
inter-cluster bundles + synthetic-100 f=405 residue).

## 5. Polish fixes

1. **Hidden-tab rAF spin** (graph_v2.js): draw()'s defer
   branch no longer calls scheduleDraw(); it sets
   needsRedraw via the pure drawDeferAction()
   ({schedule:false, needsRedraw:true}). Node tests prove
   zero frames queued across repeated zero-size draws and
   exactly one after observer reschedule; a source-shape
   guard asserts draw() contains no scheduleDraw(.
2. **Plural dependents** (query_engine.js): "which/what
   theorems/results depend/rely on X" and "use X" forms
   now return the dependents answer, incl. the exact
   live-test phrasing "Which theorems depend on Bézout's
   Identity?" → Euclid's Lemma, Wilson, CRT, Euler
   Totient. Dependencies branch still checked first (no
   shadowing); refusal string byte-identical. WS-D suite
   60 PASS.
3. **Enter first-visible-hit** (graph_wiring.js +
   query_engine.js firstVisibleHit): Enter focuses the
   first search hit present in the currently visible set;
   no visible hit → no focus jump. Expand hook runs
   before focusing.
4. **Companion label** (generator + detail_v20.js): an
   alt FML whose lean_source equals the primary's renders
   "Companion declaration in the same formalisation"
   (Rational Root FML-000022, Well-Ordering FML-000025,
   Division Algorithm FML-000027); genuinely distinct
   formalisations keep "Alternative formalisation of the
   same proof". R26 asserts the companion flag counts
   against the model exactly.

Build-fix note: the first v22 build failed R2 (Dumas
"Theorem 8.3" matched the bare-8 quarantine pattern) and
R13 (paint-order comment renamed by the cluster rework).
R2's bare-8 pattern now carries a (?![.\d]) guard with an
in-guard self-test (bare "Theorem 8" and "Theorem 8.7"
still banned; "Theorem 8.3" lawful); R13's paint-order
fragments now assert the real order edges → halos/cores
→ node labels → cluster pills → edge labels → focus
ring. Both fixes are break-proven (§7).

## 6. Regeneration + build

Staged from the Cycle 21 base (stage_model22.py; counts
26/48/30/31/52/68/26/7/4/3; theorem→theorem edges
12 → 19). ONE regenerate_chain: chain 237 → 296 entries;
changed = 21 theorems' computational_checks refresh +
Bézout/IVT prerequisites + MN-SRC-000008 supports +
PTH-000002/000004 steps; added = 5 THM, 10 PRF, 7 FML,
7 VRF, 14 DEP, 10 SRC, 4 CON, 2 GP. Cumulative
c0b1afa15c81…; model SHA 315097499dd2…; anchor SHA
6119d780ddab…. Scope note Twenty-one → Twenty-six with
the NQE sentence verbatim.

v22 built by the generator (never hand-edited):
generated-prototype-v22.html, 1,055,660 bytes, SHA-256
c2ba876fac7e…. Pre-flight vs Cycle 21 base:
PRE-FLIGHT OK — all 7 checks passed (model suite 866
PASS incl. T18b; generated-HTML suite R0–R26 PASS;
pipeline unit suite 83 pass; committed-HTML FRESH;
anchor history OK). Verbatim outputs in pack §7.

## 7. Guards + break-proofs

New/changed guards: T18b (guided-path adjacency), R22
(per-home View-in-Lean URLs; core FMLs must resolve to
lean4 core permalinks), R26 (guided paths B/C + stepper
transitions extracted and Node-run, motivates rendering
count, companion flag counts, core FML set, cluster
fragments + WS-C Node suite, defer no-schedule, Enter
visible-hit fragments, synthetic-30 a-e=0), R2 self-test,
R13 paint order incl. pills. Break-proofs
(cycle22-work/breakproofs/run_breakproofs.py, output in
pack §7): T18b motivates removal, R22 core-home swap,
R26 companion flip, R26 stepper clamp break, R26 cluster
hook rename, R2 Theorem 8.7 injection, R13 paint marker
rename, WS-D singular-only regex, WS-D blind Enter,
WS-C defer-schedules mutation — each must fail its named
guard, with byte-identical restore SHA-verified.

## 8. Backlog

- MN-BL-08 → done: v21 live keyboard walk verified
  (focus chip + double ring, Enter opens, Escape clears);
  screen-reader limit stated (no NVDA/JAWS/VoiceOver
  pass run; mirror/aria contract code- + Node-verified).
- MN-BL-19 → in progress as earned: clusters shipped,
  shipped-26 geometry hard 0 incl. f=0, synthetic-30
  a-e 0 with narrow f=2; routed bundles + synthetic-100
  residue remain.
- MN-BL-18 → 26/100+; target queue re-ranked (1 √p,
  2 Euclid VI.31).

## 9. Honest limits

- No DOM/render test on this VM: cluster collapse/expand,
  stepper behaviour, Ask plural phrasing, Enter
  visible-only, companion labels, and core View-in-Lean
  permalinks are code- + Node- + stub-DOM-verified; the
  parent live check (desktop + 390px) is owed before
  deploy, including one core GitHub permalink + one core
  docs link click.
- L4 independent re-verification 0/26 (MN-BL-11);
  human_review_status unreviewed throughout; "human
  checked" held back.
- Lean type-checks against the pre-built .olean cache
  (core declarations against the Lean 4.36.0 toolchain,
  commit 611c117b); upstream proofs not recompiled.
- L5 checks exercise instances (for #24–26, finite
  rational instances of infinitary statements) — stated
  in each check's honesty note, never presented as
  verifying the full statement.
- Pill width uses a 0.62×fontPx/char estimate shared by
  painting and hit-testing; real-font overflow is
  theoretically possible for very long field names
  (current fields are short).
- R26's in-suite synthetic-30 adds ~2 minutes to
  test_prototype (layout descent); accepted for an
  in-guard benchmark.

## 10. Cycle 22 live-fix (6 Dec 2026, evening — disk only)

The v22 live interaction test (deployed 6 Dec ~8:55pm)
returned 6 PASS / 4 FAIL. Three FAILs were real defects;
one was a test-brief error. This section records the
fixes, all disk-only (no push, no deploy) pending Gemini
re-verification. Model JSON untouched (no record changes,
no regeneration): model SHA 31509749…, anchor 6119d780…,
chain 296 cumulative c0b1afa15c81 — unchanged.

### 10.1 Findings and root causes

1. **Counter "Showing 0 of 26 theorems" on fresh load —
   REAL BUG, parent diagnosis CONFIRMED and reproduced.**
   graph_wiring.js calls applyFilters() at script-eval
   time; graph_v2.js defers init to DOMContentLoaded
   (readyState "loading" during parsing). The pre-init
   applyFilters() called clusterSummary() over an empty
   `pos`, derived drawnTheorems = 0, printed it, and
   nothing re-ran the counter after init. Reproduced
   exactly in the Node init-order harness against the
   pre-fix HTML ("Showing 0 of 26 theorems" pre- and
   post-DOMContentLoaded; corrects only on search/filter
   interaction — matching the live observation).
2. **Cluster chips not found live — REAL DEFECT (not a
   tester miss), root cause found.** The same pre-init
   applyFilters() → applyVisibility() → buildClusterChips()
   → ensureClustersEl() created #graph-clusters while
   `stage` was still undefined, cached the DETACHED div in
   `clustersEl`, and every later buildClusterChips() built
   chips into that never-inserted element. Chips were
   therefore absent from the document at every viewport.
   The harness reproduces it: pre-fix, getElementById
   ('graph-clusters') is absent and chip count is 0 after
   init. Secondary: even with attachment fixed, chips
   built before a deferred layout load would have needed
   the post-layout rebuild — loadLayout already rebuilds
   them, and the fix makes that rebuild land in the
   document.
3. **Lean core docs link 404 — REAL BUG, wider than
   reported.** _docs_url built dot-form paths
   (Init.Data.Nat.Div.Basic.html) for ALL declarations.
   Verified live 6 Dec 2026: dot-form URLs 404 for Init
   AND Mathlib modules alike; doc-gen4 serves slash paths
   (Init/Data/Nat/Div/Basic.html#Nat.div_add_mod,
   Init/Prelude.html#Nat.mod_lt,
   Mathlib/Data/Nat/Factors.html#Nat.primeFactorsList_unique
   all serve). lean-lang.org/doc/api/… 404s for these
   paths. So every docs link in v22 was broken; the live
   test clicked the core one. The pinned GitHub source
   links were and are correct.
4. **Guided Path B "6 steps" — NOT A BUG.** Path B is
   designed as Induction concept → Well-Ordering →
   Division Algorithm → Bézout → Euclid's Lemma → FTA
   (6 steps, Step 1 = c-induct), exactly as Gemini's
   verdict describes. No change; the re-test brief should
   expect 6 steps with Step 1 the Induction concept.

### 10.2 Fixes (one consistent refresh path)

- graph_v2.js: `cb.clusterChange()` notification fired at
  the end of every state change that alters drawn counts
  — successful loadLayout(), applyVisibility(),
  setFieldCollapsed(), expandFieldsFor() (when fields
  changed). `clusterSummaryNow()` returns null before the
  first layout exists (no honest drawn count pre-init).
  `ensureClustersEl()` re-attaches the container whenever
  it is disconnected and the stage exists.
- graph_wiring.js: counter derivation extracted to
  `refreshGraphCount()` (falls back to the filter-visible
  count while clusterSummary is null, so the counter is
  never wrong at any instant); `window.onClusterChange`
  refreshes it; applyFilters() ends with the same refresh.
  Net effect: counter + chips + mirror are consistent
  immediately after init with no user interaction, and
  chip/pill toggles + search auto-expand refresh the
  "(Y in collapsed clusters)" text at once (Gemini Cycle
  23 catch (a), folded in).
- build_prototype.py: `_docs_url` emits slash paths for
  both homes (Mathlib/…, Init/…); queue copy states the
  docs site is unpinned and "View in Lean" is the
  version-exact link; detail_v20.js labels the docs link
  "documentation (online)".
- Gemini catch (b): T18b no longer resets `_prev_thm`
  across concept steps — ThmA → concept → ThmB is
  adjacency-checked (tt edge or motivates), AND each
  intervening concept step must be a real prerequisite
  concept of the following theorem (theorem→concept
  edge), unless that theorem step is motivates-marked;
  trailing concept steps fail. All three shipped paths
  pass unchanged ((√2, Pythagoras) is a real tt edge;
  √2→c-div/c-contra, Pythagoras→c-right,
  Well-Ordering→c-induct concept edges all exist).
- Gemini catch (c): R2 bare-8 lookahead tightened
  `(?![.\d])` → `(?!\.\d|\d)` in R2 and R17: sentence-
  final "Theorem 8." is now banned; Dumas "Theorem 8.3"
  and "Theorem 81" still pass; 8.7 stays banned by its
  own pattern. Self-test extended to all five cases.

### 10.3 Guards + break-proofs

- **R27 (new)**: source-shape pins for the refresh
  contract (callback definition, refreshGraphCount,
  pre-init null, isConnected re-attach, exactly 4
  cb.clusterChange() call sites, graph sources embedded
  verbatim) + runs the Node init-order harness
  (cycle22-work/livefix/test_init_order.js), which
  evaluates the shipped graph block verbatim in browser
  eval order against a DOM stub: 32 assertions over
  pre-init counter, post-init counter/chips/mirror,
  callback firing, chip toggle, search auto-expand,
  filter chip counts, pill expand, deferred-layout
  (zero-size stage → ResizeObserver completion), narrow
  layout. Against the pre-fix HTML the harness fails 24
  assertions naming the live defects (counter 0, chips
  absent) while search/filter counter assertions pass —
  exactly the live signature.
- **R22 (extended)**: exact slash-form docs URL asserted
  per formal proof with per-home root check (Mathlib/ vs
  Init/); every mathlib4_docs URL in the page swept
  against the strict slash pattern; dot-form banned
  outright.
- **R2/R17**: tightened pattern + 5-case self-test.
- **T18b**: strengthened as above.
- Break-proofs (cycle22-work/livefix/
  breakproofs_livefix.py; mutations on scratch copies,
  canonical SHAs verified unchanged): harness mutations
  (toggle-refresh, re-attach, readiness, loadLayout
  notification, callback removal) each fail naming the
  defect; R22 catches core + Mathlib dot-form regressions
  naming the FML; R2 bans "Theorem 8."/"Theorem 8.7" and
  passes "Theorem 8.3"/"Theorem 81" controls; T18b: the
  OLD rule passes the Well-Ordering → c-div → Bézout
  bypass (proving Gemini's catch), the new rule fails it,
  plus unbacked concept bridge (c-cont before √2),
  trailing concept, and direct swap all fail naming the
  defect; R27 catches renamed callback + removed call
  site. All controls pass.
- PRE-FLIGHT OK 7/7 vs the Cycle 21 base; all 8 Node
  suites pass (query 28, widgets 23, graph_v2 20,
  Part A query 47, Part A graph 29, polish22 60,
  clusters 74, init-order 32).
- Rebuilt v22: 1,058,385 bytes, SHA-256
  1fe43e937b91c46cad46265328421800a0db3d21393e557044be1af14c62282c
  (was 1,055,660 / c2ba876f…).

### 10.4 Honest limits + re-test owed

- The init-order harness proves DOM-state consistency
  (counter text, chip presence/connection/counts, mirror
  membership, callback firing) in browser eval order. It
  cannot prove pixel rendering, real canvas painting,
  real layout sizes, or canvas pointer hit-testing (the
  mirror pill button exercises the same toggleField path;
  canvas pill hit maths is pure-tested in the cluster
  suite). The parent live re-test remains the rendering
  authority and must check: counter on fresh load (expect
  "Showing 26 of 26 theorems" with no interaction), chips
  below the stage (6 fields) + collapse/expand + counter
  "(9 in collapsed clusters)" for Number theory, search
  auto-expand from a collapsed cluster, Lean core docs
  link landing on Nat.div_add_mod (and one Mathlib docs
  link), cluster-toggle counter refresh with no filter
  interaction, Guided Path B showing 6 steps (Step 1 =
  Induction concept).
- Docs links are unpinned (mathlib4_docs tracks the
  latest toolchain); the pinned GitHub permalinks remain
  the version-exact references and are labelled as such.
- L4 0/26 (MN-BL-11) unchanged; nothing in this fix
  touches evidence claims.
