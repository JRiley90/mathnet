# Graph v2 — WS-D notes (MATHNET Cycle 20)

Deliverables:

- `model/graph_layout.py` — deterministic build-time layout + geometry verifier (stdlib only, importable).
- `model/graph_v2.js` — self-contained Canvas 2D graph block for the generator to embed.
- `cycle20-work/ws-d/test_graph_v2.js` — Node tests (pure functions + Python geometry via the CLI).
- This file — design decisions, computed geometry, integration contract, honest limits.

Disk-only work: no GitHub push, no deploy/share, no shared-Doc writes. `model/mathnet-model-v1.json` and `model/build_prototype.py` were not edited; the coordinator integrates these modules into the generator.

## 1. Geometry model (what verify_geometry computes)

`verify_geometry(layout, labels)` recomputes everything from an emitted layout dict plus the resolved labels dict (`layout node id -> {title, sub}`). Checks, per the WS-D brief:

- (a) every node label box inside the stage;
- (b) no two node label boxes overlap (2-unit margin);
- (c) no node label box intersects a foreign node core;
- (d) every edge-label box inside the stage, clear of all node label boxes and all node cores;
- (e) edge-label boxes pairwise non-overlapping;
- (f) curve-vs-label crossings: each quadratic Bézier sampled at 25 points (24 segments); count non-incident (edge, label-box) pairs with ≥1 crossing segment. The raw crossing-segment count is reported as soft `f_segments`.

Hard total = a+b+c+d+e+f(pairs). Two soft extras are reported but not hard, because draw order masks them: `curve_vs_edge_label` (curves under edge-label halos — edge labels paint last) and `curve_vs_core` (curves under node cores — cores paint over curves).

Glyph-extent metrics (boxes = baseline −0.8em..+0.3em, rounded outward; 2-unit clearance margin on every overlap/crossing test):

| | desktop | narrow |
|---|---|---|
| fonts (title/sub/edge) | 16 / 12.5 / 13 | 18 / 16.5 / 16.5 |
| per-char widths (title/sub/edge) | 9.0 / 7.7 / 8.4 | 10.1 / 10.1 / 10.6 |
| theorem combined box (top,bottom rel. centre) | (35, 67) | (33, 68) |
| concept combined box | (17, 48) | (15, 49) |
| edge-label box (rel. baseline) | (−11, 4) | (−13, 5) |
| core radii (theorem/concept) | 19 / 11 | 19 / 11 |

Text baselines (both layouts, and exactly what `graph_v2.js` draws): theorem title `y+48`, theorem sub `y+63`, concept title `y+30`, concept sub `y+44`; edge-label baseline = `label_y`. A node's label box is the **combined** title+sub box (width = max(title width, sub width), vertically title-top..sub-bottom), used for every check (a)–(f). That is stricter than Cycle 19's separate title/sub boxes, so a pass here implies a pass under the Cycle 19 recomputation. Desktop per-char widths are Cycle 19's glyph ratios (title 0.56em, sub 0.61em, edge 0.64em) scaled to fonts 16/12.5/13 and rounded up.

R13/R16 agreement: the emitted layout carries `fonts` and `core_r`; `graph_v2.js` reads `layout.fonts` / `layout.core_r` at draw time and uses the baselines above, so the fonts dict in the LAYOUT JSON is exactly what the canvas draws. All emitted coordinates are rounded to 2 decimals before verification, so `verify_geometry` checks what ships.

Legibility (coordinator steer): rendered title size at the real ~804px stage = `16 × 804 / w`. Width is capped at `D_MAX_W = 1150` (16×804/1150 = 11.2px); the packed layouts come out at w=900 (13 theorems, 14.29px), w=933.5 (16, 13.78px), w=1036 (100, 12.42px). Narrow titles at a 390px viewport (348px stage): `18 × 348 / 560 = 11.19px`.

## 2. Computed geometry results

All numbers below are `verify_geometry` output on the emitted layout (recomputed independently in the test run; the coordinator's R13/R16 guards re-derive the same checks from the LAYOUT JSON).

### 13 theorems (real Cycle 19 model, 18 nodes, 22 edges)

| layout | stage | fonts | title px | hard | a | b | c | d | e | f | soft (f_seg / curve-vs-edge-label / curve-vs-core) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| desktop | 900×1242 | 16/12.5/13 | 14.29 @804px | **0** | 0 | 0 | 0 | 0 | 0 | 0 | 0 / 12 / 0 |
| narrow | 560×1038 | 18/16.5/16.5 | 11.19 @348px | **0** | 0 | 0 | 0 | 0 | 0 | 0 | 0 / 13 / 4 |

Foundational depths recomputed by the layout module match the brief: sqrt2=4, fta=fermat=3, euclid-lemma=2, all other theorems 1, concepts 0. Narrow f=0 is reached by the narrow node-shift descent (it moves `c-div` from (395.1, 150) to (381.1, 198); the pre-descent Cycle 19-rule narrow layout has f=2: `fermat->c-prime`, `primes->c-prime`).

### 16 theorems (synthetic Cycle 20 shape: +harmonic, +am-gm, +ivt, +c-cont; 22 nodes, 25 edges)

| layout | stage | fonts | title px | hard | a | b | c | d | e | f | soft |
|---|---|---|---|---|---|---|---|---|---|---|---|
| desktop | 933.5×1322 | 16/12.5/13 | 13.78 @804px | **0** | 0 | 0 | 0 | 0 | 0 | 0 | 0 / 20 / 0 |
| narrow | 560×1358 | 18/16.5/16.5 | 11.19 @348px | **0** | 0 | 0 | 0 | 0 | 0 | 0 | 0 / 15 / 2 |

Desktop reaches hard=0 at growth step (pitch +16): at base pitch one crossing remains (`sum->c-induct` over the `geom-sum` label box); the +16 pitch step clears it. Narrow verifies clean at 16 with no descent needed (22 nodes total with c-cont).

### 100 theorems (synthetic stress: 114 nodes, 193 edges, max depth 15)

| layout | stage | fonts | title px | hard | a | b | c | d | e | f | soft |
|---|---|---|---|---|---|---|---|---|---|---|---|
| desktop | 1036×6544 | 16/12.5/13 | 12.42 @804px | 405 | 0 | 0 | 0 | 0 | 0 | 405 | 431 / 664 / 58 |
| narrow | 560×6131 | 18/16.5/16.5 | 11.19 @348px | 336 | 0 | 0 | 0 | 0 | 0 | 336 | 386 / 578 / 100 |

Label geometry (a)–(e) is clean at 100 on both layouts; the stage grows tall (height is free via stage aspect) and width stays under the 1150 legibility cap. f is reported honestly: 405 desktop / 336 narrow crossing pairs. Why f cannot reach 0 in this fixture: the synthetic titles are 280–306 units wide, stacks are ~17 rows deep, and all 14 concepts have neighbours spread across every field pair, so the concept band clusters at the centre. A single quadratic Bézier cannot thread ~17 alternating label gates on a long concept edge — exiting a deep stack requires the curve to reach a 40-unit corridor within ~25 units of vertical travel and then hold that corridor past every row above; the exit-gate arithmetic (measured during development) shows the threading window closes for the widest boxes. Node-shift descent was measured to be ineffective at this scale (78s of descent moved f by 3, 411→408), so for large graphs with f>60 the layout keeps the best growth result and reports f instead of spending minutes shifting nodes. The real MATHNET graph (16 theorems, stacks ≤6 rows) is hard=0 on both layouts; the 100-node fixture is an adversarial stress shape, not a prediction for the shipped graph.

### Determinism

Same (model, labels) in → byte-identical JSON out. No randomness; every iteration that can affect output is over an explicitly sorted list; coordinates rounded to 2 decimals before verification. Evidence: the test suite runs the 13-theorem layout twice and asserts byte-identical stdout; the 16-theorem CLI output was also run twice during development with identical SHA-256 (`cfbbc62e6278dcc47d1a56f4ec557c2cfce7b316a694b74f485228e55fd8f316`).

### Test evidence

- `node --check model/graph_v2.js` and `node --check cycle20-work/ws-d/test_graph_v2.js` — clean.
- `node cycle20-work/ws-d/test_graph_v2.js` — 20 passed, 0 failed (100-theorem geometry skipped; set `MATHNET_GRAPH_TEST=full`).
- `MATHNET_GRAPH_TEST=full node cycle20-work/ws-d/test_graph_v2.js` — 21 passed, 0 failed (~65s; the 100-theorem layout takes ~60s of that).

## 3. Layout design decisions

### Desktop (≤40 theorems): phase-stagger packing

- Field columns in canonical order (Number theory, Algebra & series, Geometry, Combinatorics, Set theory & logic, Analysis; any extra fields appended sorted). Each column stacks its theorems by (depth, dependents ascending, label width ascending, model order) — prerequisite theorems sit lower, nearer the deeper theorems that use them, and wide labels sit lower so curves from below exit past fewer wide boxes.
- Stack pitch 184, odd columns phase-offset by 92. A node's vertical footprint is core-top (−19) to label-bottom (+67) = 86 units; pitch 184 / phase 92 makes the two interleaved grids clear each other vertically in every pairing (relative offsets ±92: boxes y-disjoint and cores clear neighbouring boxes), so adjacent columns need no horizontal clearance. Only same-phase columns (two apart) need centre clearance for their widest labels plus the actual lean pair. This packs six fields into ~900–960 units at title font 16.
- Per-theorem x lean inside its column: `clamp(round((width−150)/3) + (depth−1)*8 + dependents*20 + k*6, −18, 34)` where k is the index within (field, depth). Wide labels lean right so their left edge stops blocking neighbouring-column curves; the same-phase pitch constraint budgets the actual lean pair.
- Concept band (top, depth 0): desired x = **median** neighbour theorem x (robust to outlier neighbours in far columns). Order by (desired x, −degree, model order). Row assignment is first-fit by width **and** desired-x feasibility (provisional displacement >110 starts a new row instead of drifting across columns). Per-row positions minimise total displacement from desired x subject to gap constraints (L1 isotonic regression / PAVA with block medians) — a left-to-right sweep pushed `c-induct` ~160 units right of the Algebra column and was the main Cycle 20 crossing source.

### Desktop (>40 theorems): pair-aligned columns

Adjacent field columns are paired on shared centres, opening a straight ≥40-unit vertical corridor between each pair at the same total width. Phase-stagger packing interleaves wide labels so tightly that no straight corridor exists; pairing is what keeps (a)–(e) clean and f as low as it is at 100 (411→405 with growth, vs 480 for stagger packing at base pitch).

### Stage growth rule

Width floor 900, legibility cap 1150. Height = concept band + tallest stack + margins (floor 600) — height is free because the stage aspect follows the layout. If verification still finds hard violations after routing/label search, the stage grows in deterministic steps, stack pitch first (+16 per step), then small width budgets distributed into the pitches, never past the cap: small models `(0,0),(16,0),(32,0),(48,0),(64,0),(80,20),(96,20),(112,40),(128,40),(144,60),(160,60),(176,80)`; large models take coarser steps `(0,0),(32,0),(96,20),(176,80)`. The best in-cap result wins, scored lexicographically by (a–e violations, hard total) so label/core cleanliness is never traded for fewer curve crossings. A node-shift descent (below) then runs from the best few grown layouts (small models) or the best one (large, route-budgeted, skipped when f>60 as measured ineffective there).

### Narrow (≤860px)

Cycle 19's rule (`model/narrow_layout.py`), generalised: whole fields assigned greedily to the shorter of two columns in canonical field order (ties → column 0); within a column, order by (depth, model order); column x = [175, 385], row pitch 115, stagger 58. Concept band packing is Cycle 19's verbatim: ascending neighbour degree, first-fit by max(label, sub) width, centred rows (row y0 60, pitch 90, gap 8, margin 8). Height from rows; all nodes inside the stage at load (check (a) + explicit node-in-stage assertion in tests). A small-shift descent (x ±10/16/24, y 0/±16/±32) runs only when (a)–(e) are already clean and dependencies ≤60, and its result is accepted only if it stays (a)–(e) clean and reduces f.

### Edge routing

- Base control: chord midpoint + perpendicular offset `clamp(0.18×chord, 12, 90)`, bowed **away** from the nearest non-incident node centre (signed perpendicular distance; ties by sorted node id; on-chord/no-node bows to +perp). `graph_v2.js` `computeControl` implements the identical rule for node-drag re-routing.
- Deterministic control search minimising (crossing pairs, crossing segments, preference for the base control): coarse (s, off) grid → fine grid around the winner → channel candidates (control points beside label-box edges and between node columns, at endpoint/midpoint/band-gap heights) → dense (s, off) grid → hill-climbing on each bow side (steps 48/24/12/6/3, fixed direction order). Large graphs cap channel candidates, dense offsets (≤1000) and hill-climb rounds; small graphs keep the full search (the narrow 13-theorem descent needs the dense/hill-climb stages).
- Edge labels: edges processed hardest-first (widest label, then (from, to, dep_id)); candidates over (t, perpendicular offset) ordered by preference (near t=0.5, small offsets first), plus stage-clamped variants so labels near the stage edge always have an in-stage option, plus an extended fallback (t step 0.02, offsets to ±200) for stubborn labels. Hard violations counted with early exit; a soft penalty (other curves crossing the label box) is evaluated for the first few hard-clean candidates. A final clamp guarantees no label box sits outside the stage (clipped labels are never acceptable).
- Node-shift descent: while curves cross label boxes, shift a blocking node or a crossing edge's endpoint (fixed shift lists, fixed order) to open a channel; only strictly-improving, label-violation-free moves are kept. Trial scoring is incremental (only incident/blocked/near edges re-scored, old controls kept when already clean). Small graphs also get a pair-move lookahead. This is the automated form of Cycle 19's hand-tuned placement.

### Labels contract

`compute_layout(model, labels=None)`. `labels` maps layout node id → `{title, sub}`; theorem MN ids (`t["id"]`) are also accepted as keys. Missing entries fall back to the Cycle 19 rule (title split at `, by ` / ` — `, sub = field; concepts use model `label`/`sub`). Layout node ids: theorems use `legacy_id`, concepts use concept `id`. Layout edges keep model direction (from = dependent, to = prerequisite) with label text from the relationship (`depends_on`→"depends on", `uses_definition`→"uses", `proves_using`→"proved by"; `MN-DEP-000005` special case "modern telling uses" desktop / "modern uses" narrow, as Cycle 19).

CLI: `python3 model/graph_layout.py MODEL_JSON [LABELS_JSON]` prints `{"layout": ..., "report": {"desktop": ..., "narrow": ...}, "depths": ...}` as JSON (sort_keys).

## 4. Integration contract (generator → graph_v2.js)

The generator embeds `model/graph_v2.js` and must provide, before it runs:

### Globals (on `window`)

- `LAYOUT` — `{desktop, narrow}` from `graph_layout.compute_layout`. Each layout: `{w, h, nodes: {id: {x, y, kind}}, edges: [{from, to, cx, cy, label_x, label_y, label}], fonts: {title, sub, edge}, core_r: {theorem, concept}}`. `cx, cy` is the quadratic Bézier control point; `label_x, label_y` is the edge-label anchor (baseline, text centred).
- `NODES` — `id -> {title, sub, kind, field, depth, mnId}`. `title`/`sub` are drawn under the node and used in mirror aria-labels; `field` is used in the aria-label (falls back to `sub`).
- `EDGES` — `[{from, to, label, relationship, sourceTitle}]`, from = dependent, to = prerequisite, ids are layout node ids matching `LAYOUT`. Edge geometry (control/label anchor) is looked up from `LAYOUT` by `from->to`, so every `EDGES` pair needs a matching `LAYOUT` edge.

### Callbacks (generator-defined functions on `window`, all optional)

- `onSelectNode(id)` — node selected (canvas click, mirror button, Pin-a-Path button, `focusNode`, `selectNode` API).
- `onSelectEdge(edge)` — edge clicked; `edge` is the `EDGES` element.
- `onClear()` — selection cleared (empty-canvas click, Escape, `clearSelection` API).
- `onHover(id|null, placement|null)` — hover changed; `placement` is `{left, top}` in stage-relative px for `#graph-preview` (already applied to the element's style by the graph code when the element exists). The generator fills the preview card's content.

### DOM ids

- `#graph-stage` (container; the code sets its `aspect-ratio` from the active layout and toggles a `graph-zoomed` class when zoomed past fit-all), `#graph-canvas` (canvas) — both required, plus `LAYOUT`, or init no-ops.
- `#graph-mirror` — sr-only accessibility mirror container; the code builds one `<button class="graph-mirror-btn" data-node="…">` per visible node with aria-label `Theorem: <title>. <field>. Press Enter to inspect.` (Concept equivalent). Focus draws a visible focus ring on the canvas; click/Enter/Space selects; Escape clears. The mirror is rebuilt on visibility changes. Style `.graph-mirror-btn` sr-only in generator CSS.
- `#pin-path` — Pin-a-Path container; the code builds `.pin-path-title`, `.pin-path-row` / `.pin-path-node` buttons (`.pin-path-target` on the target), `.pin-path-link` separators and a `.pin-path-close` button; toggles the `hidden` class.
- `#graph-preview` — hover preview card; the code positions it (using its `offsetWidth/offsetHeight`, defaulting 240×120) and toggles `hidden`; the generator owns its content and styling.
- `#zoom-in`, `#zoom-out`, `#zoom-reset` — wired if present (zoom ×1.25 / ÷1.25 about stage centre, reset fit-all).

### CSS variables (read via `getComputedStyle` on every draw)

`--cyan` (theorems/ancestors), `--silver` (concepts, edge labels), `--ink` (titles, selected stroke, focus ring), `--stage-bg` (stage background + label halos), `--line` (non-chain edges), `--desc` (descendant cone), `--muted` (subs). Each has a dark-theme fallback in code. A theme toggle only needs `MathnetGraph.redraw()`.

### API (`window.MathnetGraph`)

`init`, `redraw`, `zoomBy(f)`, `resetView()`, `focusNode(id)` (animated camera to node + select), `applyVisibility(ids)` / `setVisible(ids)` (null = all visible; non-visible nodes and their incident edges are not drawn and leave the mirror), `pinPath(id)`, `closePinPath()`, `cones(id, edges)` → `{ancestors, descendants}` (sorted arrays, BFS both directions), `selectNode(id)`, `clearSelection()`, `pure` (the pure-function set). The generator owns filter/search logic and passes visible id sets in; the graph owns rendering.

Pure functions (also `module.exports` under Node): `bezierPoint`, `bezierDistance` (33-sample), `pinchView`, `previewPlacement`, `cones`, `pinPathLayout` (longest-path layering, rows top→bottom, target last), `hitTestNode` (radius `max(core_r, 22/k)`), `hitTestEdge` (sampled distance ≤ `10/k`), `easeOutCubic`, `clampView`, `computeControl`.

### Behaviour the generator can rely on

- Layout switch at `max-width: 860px` (matchMedia), on resize; fit-all default view; camera `{x, y, k}` with `kMin = fitK×0.5`, `kMax = fitK×4`.
- HiDPI: canvas backing store scaled by `devicePixelRatio` on every draw.
- Wheel zoom centred on cursor; two-pointer pinch (guarded `d0 > 1`, no divide-by-zero); pan drag; node drag with pointer capture and >4px click suppression; node drag re-routes incident edges via `computeControl` and resets their label anchors to curve-midpoint −10y (runtime only — build-time geometry guarantees describe the undragged layout).
- Animated camera 300ms `easeOutCubic`; instant under `prefers-reduced-motion`.
- Draw order: edges → node halos/cores → node labels → edge labels (topmost, halo via strokeText) → focus ring. Edge labels show only for hovered edge/node, active-chain edges, or zoom `k ≥ fitK×1.35`.
- Highlight: selected node → prerequisite cone cyan, dependent cone `--desc` silver-blue, rest dimmed; chain edges stronger.
- Hover preview placement is Cycle 19's measured clamp (`previewPlacement`: right, flip left, clamp inside stage with 8px margin).
- Edge click → `onSelectEdge`; empty click / Escape → clear. Node click selects (drag >4px suppresses the click).

## 5. Honest limits

- **No DOM/browser test ran on this VM.** Evidence is: Node pure-function tests (16 checks: Bézier maths, pinchView anchor invariance + k clamping, previewPlacement clamps incl. oversized card, cones on the real dependency fixture, pinPathLayout layering, hit tests, computeControl bow/clamp), Python geometry tests at 13/16/100, determinism checks, and `node --check` syntax validation. Canvas rendering, pointer/pinch handling, theme-toggle redraw, mirror focus behaviour and the 390px narrow presentation still need a live browser check by the coordinator (desktop + phone, light + dark theme).
- f>0 at the synthetic 100-theorem scale (405 desktop / 336 narrow crossing pairs) with (a)–(e) clean — see §2 for why single-quadratic routing cannot thread that fixture's deep stacks. The shipped 16-theorem graph is hard=0 on both layouts.
- Soft counts are nonzero at every scale (curves pass under edge-label halos and node cores); they are masked by draw order and reported, not hidden.
- The layout module's runtime is ~6s at 13 theorems, ~2s at 16, ~60s at 100 (build-time only; the shipped graph is 16).
- `graph_layout.py` trusts the model shape in the brief (`theorems` with `legacy_id`/`prerequisites`, `concepts` with `label`/`sub`, `dependencies` with `from_kind`/`to_kind`). A prerequisite cycle cannot hang depth computation (back-edges yield depth 0), but cyclic models are outside the MATHNET contract.
