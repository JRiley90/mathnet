# WS-C Cycle 23 — knockout simulator + collapse-all/expand-all

## Files changed (owned only)
- `model/graph_v2.js` (1721 → 2218 lines)
- `model/cycle20.css` (232 → 264 lines; graph/cluster sections only)
- `model/graph_wiring.js` — **unchanged** (no wiring change needed;
  counter path untouched, inspector button is WS-D's call into
  `MathnetGraph.setKnockout`)
- New: `cycle23-work/ws-c/{gen_expected.py, expected-blast.json,
  test_knockout.js, smoke_knockout_dom.js, notes.md}`,
  baselines in `cycle23-work/ws-c/baseline/` (SHA-256:
  graph_v2 221feb67…, graph_wiring be24497f…, cycle20.css d8f2389b…)

## API surface
Pure (Node-exported via PURE, also `MathnetGraph.pure`):
- `blastRadius(rootId, edges, nodesMeta)` → `{root, rootKind,
  direct, indirect, affectedSet{id:dist}, affectedCount,
  directCount, indirectCount, survivingCount, affectedFields}`
  or `null` for unknown root. BFS over dependents; concepts
  traversed, only theorems counted; sorted deterministic output.
- `knockoutNodeClass(id, br, rootId[, nodesMeta])` →
  `root|affected|concept|survivor` (nodesMeta optional; without
  it non-affected non-root = `survivor`).
- `knockoutEdgeClass(edge, br)` → `affected|dim|normal`.
- `collapseAllFields(fields)` → `{field:true}` map;
  `allCollapsedState(fields, collapsedFields)` →
  `{total, collapsed, allCollapsed, noneCollapsed}`.

Browser (`window.MathnetGraph`):
- `setKnockout(id)` → blast radius or `null`. Auto-expands
  root+affected fields, selects root, rebuilds mirror, shows
  banner. **WS-D inspector button: call this.**
- `clearKnockout()` → bool. `getKnockout()` → blast radius or null.
- `setAllFieldsCollapsed(on)` → collapsed-fields map.
- DOM (JS-created after stage/clusters): `#knockout-controls`
  (Simulate removal toggle + hint), `#knockout-banner`
  (role=status, aria-live=polite, heading "Dependency knockout —
  recorded-graph impact", exact spec sentence incl. verbatim
  caveat, Exit simulation button). Collapse/Expand all buttons
  in `#graph-clusters` (`.cluster-chip.cluster-all`,
  `data-all="collapse|expand"`).

## Design decisions
- **Selection**: setKnockout selects the root (inspector + banner
  agree). Afterwards knockout is independent: selecting another
  node changes inspector only; simulation persists. Simulate
  button toggles: root selected (or nothing selected) → exit;
  other node selected → switch root to it.
- **Painting precedence**: while a simulation runs, knockout wins
  over chain-cone painting — node alphas (root/affected 1,
  survivors 0.65, never chain 0.25), descendant colour tint
  suppressed, edge painting fully knockout-driven (affected =
  dashed amber via bundle refs, dim = alpha 0.3, normal =
  standard alpha). Concepts that are direct prerequisites of
  root/affected stay alpha 1; other concepts 0.65. Root: dashed
  red ring (`--red` exists in both themes; added to `theme()`),
  concept root gets the same ring around its diamond. Affected:
  solid amber ring + amber-tinted core. Pills: unaffected stay;
  a pill holding affected theorems (user re-collapsed mid-sim)
  gets an amber ring. Focus ring still paints last (step 5).
- **Escape**: first Escape exits knockout only (canvas handler
  stopPropagation so the document handler can't also clear
  selection on the same press); second Escape = pre-existing
  clear-selection behaviour, preserved on both paths.
- **Collapse-all focus**: pendingChipFocus ids `collapse-all` /
  `expand-all`; after collapse-all the Collapse button disables
  itself, so focus lands on Expand all instead of being lost.
- **Knockout + collapse-all**: simulation survives; selection
  clears if its field collapses (existing collapseSideEffects
  path); re-calling setKnockout re-expands affected fields.
- Mirror: affected theorems get ` (affected by knockout
  simulation)` aria suffix, root gets ` (knockout simulation
  root)`; mirror rebuilt on set/clear.

## R27 impact (coordinator action)
`cb.clusterChange();` sites: **4 → 5**. Before: loadLayout,
applyVisibility, setFieldCollapsed, expandFieldsFor. New 5th:
`setAllFieldsCollapsed` (line 1685) — fires exactly once per
collapse-all/expand-all. Re-pin R27's `!= 4` to 5.
R27 harness (`test_init_order.js`) drift on new bytes: 5 failures,
all chip-count assumptions — `chips()` counts `.cluster-chip`
(6 fields + 2 all-buttons = 8) and the A3 count-sum parse breaks
on all-buttons (no count span). Fix: filter chips by
`data-field` in the harness (A3/B3/C2). All other 27 assertions
pass unchanged on the spliced new graph.

## Tests (all run on VM)
- `node cycle23-work/ws-c/test_knockout.js` — **85 pass**:
  JS blastRadius == Python-recomputed `expected-blast.json`
  (gen_expected.py from model JSON) for bezout/completeness/
  cantor/well-ordering/c-contra/c-div; coordinator 26-theorem
  pins (bezout 8 = direct crt/euclid-lemma/euler/wilson +
  indirect fermat/fta/rational-root/sqrt2; completeness 3;
  cantor 0; well-ordering 10; c-contra 17; c-div 11 direct 10
  indirect euclid-lemma); unknown root null; concept-root
  surviving counts; synthetic concept-traversal; painting
  classes; collapse-all transitions; source-shape pins (caveat
  verbatim, no "disproved", clusterChange sites = 5).
- `node cycle23-work/ws-c/smoke_knockout_dom.js` — **39 pass**
  (DOM-stub smoke on v22 HTML with new graph_v2 spliced
  verbatim): controls/banner creation + exact banner text,
  auto-expand, mirror suffixes, selection independence, Escape
  two-step on document + canvas paths, Exit focus return,
  collapse-all counter/focus/disabled states, knockout ×
  collapse-all interaction.
- Existing suites: `cycle22-work/ws-c/test_clusters.js` 74 pass,
  `cycle20-work/ws-d/test_graph_v2.js` 20 pass,
  `cycle21-work/ws-a/test_partA_graph.js` 29 pass.
  `node --check` clean on both edited JS files.
- R27 harness on spliced bytes: 27 pass / 5 fail (chip-count
  drift above; coordinator updates harness + R27 pin, then R28a
  recomputes blast sets from the final admitted model —
  regenerate `expected-blast.json` via gen_expected.py and
  update the 26-theorem pins in test_knockout.js §2 then).

## Honest limits
No pixel rendering on this VM: canvas painting (dash patterns,
ring radii, alphas) is verified by code path + DOM-stub state
assertions only; the live re-test remains the rendering
authority. CSS contrast computed (all text ≥4.5:1 both themes:
banner ink/bg2 17.03/15.29, head amber/bg2 11.70/6.11, button
ink/panel2 15.69/15.29, hover amber/panel2 10.77/6.11, label
teal/panel2 9.65/4.72).
