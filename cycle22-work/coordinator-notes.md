# Cycle 22 coordinator notes

Date: 6 Dec 2026 (evening). Disk-only build; no push/deploy/Doc writes by coordinator.

## Coordinator-owned changes made before WS-A/B/C integration

- `model/evidence_layers.py`: TECHNIQUE_BUCKET additions for the five Cycle 22 legacy ids:
  well-ordering=Induction, division-algorithm=Direct / Constructive,
  completeness=Direct / Constructive, archimedean=Contradiction,
  bolzano-weierstrass=Direct / Constructive.
- `model/build_prototype.py`: output v22; Lean-core declaration URL branching
  (`declaration_home == "lean_core"` -> leanprover/lean4 blob at commit
  611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9 under `src/`); formal data now carries
  `home` and alt-FML `companion` (true iff alt lean_source equals primary lean_source);
  Level 3 derivation branches Lean core vs Mathlib wording; guided paths render
  prev/next steppers (`data-path-steps`, pure `pathStepNext`/`pathStepLabel`
  between C22-PATH-STEPPER-PURE markers) and render `link="motivates"` steps as
  "motivating link (not a dependency edge)"; Lean Centre queue labels core rows.
- `model/detail_v20.js`: formal tab labels Lean core vs Mathlib declarations and
  boundaries; alt formalisations with `companion=true` render
  "Companion declaration in the same formalisation", otherwise
  "Alternative formalisation of the same proof".
- `model/test_model.py`: T18b guided-path adjacency guard (adjacent theorem steps
  need a theorem->theorem DEP edge later->earlier or an explicit motivates marker
  with note). Verified PASS on the Cycle 21 model (Path A unchanged).
- `model/test_prototype.py`: default HTML v22; R22 branches per declaration home;
  R23 runs the Cycle 22 WS-D Node suite; R26 guards guided paths B/C, stepper pure
  transitions (extracted + Node-run), motivates rendering count, companion flag
  counts vs model, core FML set {MN-FML-000026, MN-FML-000027}, cluster/query
  fragments, WS-C cluster Node suite, and a synthetic 30-theorem geometry check
  (a-e must be 0 on desktop+narrow; f crossings reported in the PASS detail).
- `model/check_committed_html.py`, `run_all_checks.py`: v22 / R0-R26 labels.
- `model/target-queue.json`: admitted Cycle 22 five removed; re-ranked
  1 Irrationality of √p, 2 Euclid VI.31.
- `backlog.md`: MN-BL-08 marked done on v21 live keyboard evidence with the
  screen-reader limit stated plainly (no NVDA/JAWS/VoiceOver pass run).

## Core docs URL check

Search evidence (6 Dec 2026 evening) confirms Mathlib docs include Init pages
(e.g. Init.Prelude / Init.Data.Nat.Div in doc-gen4 output), so the generator's
docs pattern `mathlib4_docs/<Init.Data.Nat.Div.Basic>.html#Nat.div_add_mod` and
`mathlib4_docs/Init.Prelude.html#Nat.mod_lt` is the right shape. Parent live
check should still click one core GitHub permalink + one core docs link.

## Pending integration

WS-A bundle + stage script, WS-B Lean/pipeline/comp checks, WS-C clusters/bench.
After they land: apply staged Lean/comp files, update T16 pin, stage model from
Cycle 21 base, ONE regenerate_chain, build v22, pre-flight, break-proofs,
cycle-22-log.md, backlog MN-BL-18/19, full evidence pack + Drive Doc.

## WS-C integration (coordinator)

- WS-C landed clusters in graph_v2.js (1,687 lines) + cycle20.css;
  test_clusters 74 PASS, smoke_dom 27 PASS, regressions green.
- Coordinator wired search auto-expand + cluster counter into
  graph_wiring.js applyFilters (expandFieldsFor on _searchHits;
  counter uses clusterSummary drawn/hidden). WS-D suite still
  60 PASS after the wiring edit.
- Bench30 (21 real + 9 synthetic at run time): synth30 desktop
  a-e 0, f 0; narrow a-e 0, f 2. bench30.py auto-switches to
  26+4 once the Cycle 22 model lands — re-run at integration and
  record the 26-based numbers in the log/pack. R26 also computes
  its own synthetic-30 (26 + 4 clones) in-suite.
