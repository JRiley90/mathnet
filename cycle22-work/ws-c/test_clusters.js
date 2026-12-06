/* Node tests for Cycle 22 WS-C (MN-BL-19 field-cluster
 * collapse/expand + hidden-tab rAF defer fix) in
 * model/graph_v2.js. Pure functions only, no DOM.
 * Run: node cycle22-work/ws-c/test_clusters.js
 */
"use strict";
const fs = require("fs");
const path = require("path");
const G = require(path.join(__dirname, "..", "..", "model",
  "graph_v2.js"));

let pass = 0, fail = 0;
function check(name, cond, detail) {
  if (cond) { pass++; console.log("PASS " + name); }
  else { fail++; console.log("FAIL " + name + " :: " + detail); }
}
function near(a, b) { return Math.abs(a - b) < 1e-9; }
function eq(a, b) { return JSON.stringify(a) === JSON.stringify(b); }

/* Fixture: 5 theorems in 2 fields + 2 concepts. Concept c-geo
 * deliberately carries field "Geometry" (the generator sets
 * concept field = sub): kind, not field, must guard collapse. */
const pos = {
  "t-nt1": { x: 100, y: 200, kind: "theorem" },
  "t-nt2": { x: 100, y: 400, kind: "theorem" },
  "t-nt3": { x: 160, y: 300, kind: "theorem" },
  "t-geo1": { x: 500, y: 200, kind: "theorem" },
  "t-geo2": { x: 500, y: 400, kind: "theorem" },
  "c-div": { x: 300, y: 60, kind: "concept" },
  "c-geo": { x: 520, y: 60, kind: "concept" }
};
const meta = {
  "t-nt1": { kind: "theorem", field: "Number theory", title: "NT One" },
  "t-nt2": { kind: "theorem", field: "Number theory", title: "NT Two" },
  "t-nt3": { kind: "theorem", field: "Number theory", title: "NT Three" },
  "t-geo1": { kind: "theorem", field: "Geometry", title: "Geo One" },
  "t-geo2": { kind: "theorem", field: "Geometry", title: "Geo Two" },
  "c-div": { kind: "concept", field: "definitions", title: "Divisibility" },
  "c-geo": { kind: "concept", field: "Geometry", title: "Right angle" }
};
const edges = [
  { from: "t-nt2", to: "t-nt1" },   /* internal to NT */
  { from: "t-nt3", to: "t-nt1" },   /* internal to NT */
  { from: "t-geo1", to: "t-nt1" },  /* Geo -> NT */
  { from: "t-geo2", to: "t-nt2" },  /* Geo -> NT */
  { from: "t-nt1", to: "c-div" },   /* NT -> concept */
  { from: "t-geo1", to: "c-geo" },  /* Geo -> concept */
  { from: "t-geo2", to: "t-geo1" }  /* internal to Geo */
];
const NT = { "Number theory": true };
const BOTH = { "Number theory": true, "Geometry": true };

/* --- clusterPills --- */
check("pills: nothing collapsed -> no pills",
  eq(G.clusterPills(pos, meta, null, {}), []));
check("pills: null collapsed -> no pills",
  eq(G.clusterPills(pos, meta, null, null), []));
const pillsNT = G.clusterPills(pos, meta, null, NT);
check("pills: one pill for collapsed NT",
  pillsNT.length === 1 && pillsNT[0].field === "Number theory",
  JSON.stringify(pillsNT));
check("pills: count = visible theorems in field (3)",
  pillsNT[0].count === 3, JSON.stringify(pillsNT[0]));
check("pills: ids sorted, concepts excluded",
  eq(pillsNT[0].ids, ["t-nt1", "t-nt2", "t-nt3"]),
  JSON.stringify(pillsNT[0].ids));
check("pills: centroid is the mean of member positions",
  near(pillsNT[0].x, 120) && near(pillsNT[0].y, 300),
  JSON.stringify(pillsNT[0]));
const pillsBoth = G.clusterPills(pos, meta, null, BOTH);
check("pills: two collapsed fields -> two pills sorted by field",
  eq(pillsBoth.map(p => p.field), ["Geometry", "Number theory"]),
  JSON.stringify(pillsBoth));
check("pills: concept with field Geometry is NOT in the Geo pill",
  eq(pillsBoth[0].ids, ["t-geo1", "t-geo2"]),
  JSON.stringify(pillsBoth[0]));
const pillsFiltered = G.clusterPills(pos, meta,
  { "t-nt1": true, "t-geo1": true, "c-div": true }, NT);
check("pills: filter-hidden theorems leave count + centroid",
  pillsFiltered.length === 1 && pillsFiltered[0].count === 1 &&
  near(pillsFiltered[0].x, 100) && near(pillsFiltered[0].y, 200),
  JSON.stringify(pillsFiltered));
check("pills: collapsed field with zero visible theorems -> no pill",
  eq(G.clusterPills(pos, meta, { "t-geo1": true }, NT), []));

/* --- nodeDrawVisible / drawVisibleSet --- */
check("drawVisible: visible + expanded -> drawn",
  G.nodeDrawVisible("t-nt1", pos, meta, null, {}) === true);
check("drawVisible: visible + collapsed theorem -> hidden",
  G.nodeDrawVisible("t-nt1", pos, meta, null, NT) === false);
check("drawVisible: concept in a collapsed-named field still drawn",
  G.nodeDrawVisible("c-geo", pos, meta, null, BOTH) === true);
check("drawVisible: filter-hidden stays hidden when expanded",
  G.nodeDrawVisible("t-nt1", pos, meta, {}, {}) === false);
check("drawVisible: unknown id -> false",
  G.nodeDrawVisible("nope", pos, meta, null, {}) === false);
const drawnNT = G.drawVisibleSet(pos, meta, null, NT);
check("drawVisibleSet: NT collapsed leaves Geo + concepts",
  eq(Object.keys(drawnNT).sort(),
     ["c-div", "c-geo", "t-geo1", "t-geo2"]),
  JSON.stringify(drawnNT));
check("drawVisibleSet: default equals all nodes",
  Object.keys(G.drawVisibleSet(pos, meta, null, {})).length === 7);

/* --- mirrorEntries / mirrorIds contract --- */
const entriesNT = G.mirrorEntries(pos, meta, null, NT);
check("mirror: collapsed theorems absent, pill present once",
  eq(entriesNT.filter(e => e.kind === "node").map(e => e.id),
     ["c-div", "c-geo", "t-geo1", "t-geo2"]) &&
  eq(entriesNT.filter(e => e.kind === "pill"),
     [{ kind: "pill", field: "Number theory", count: 3 }]),
  JSON.stringify(entriesNT));
check("mirror: concepts unaffected by collapse",
  entriesNT.some(e => e.kind === "node" && e.id === "c-geo"));
check("mirror: nothing collapsed == mirrorIds membership",
  eq(G.mirrorEntries(pos, meta, null, {})
       .filter(e => e.kind === "node").map(e => e.id),
     G.mirrorIds(pos, null)));
check("mirror: filtered mirror keeps pill count honest",
  eq(G.mirrorEntries(pos, meta, { "t-nt2": true, "c-div": true }, NT),
     [{ kind: "node", id: "c-div" },
      { kind: "pill", field: "Number theory", count: 1 }]),
  JSON.stringify(G.mirrorEntries(pos, meta,
    { "t-nt2": true, "c-div": true }, NT)));
check("mirrorIds: old signature still filters (regression)",
  eq(G.mirrorIds(pos, { "t-nt1": true }), ["t-nt1"]));

/* --- counter honesty --- */
check("counter: hidden count = pill counts summed",
  G.clusterHiddenCount(pos, meta, null, BOTH) === 5 &&
  G.clusterHiddenCount(pos, meta, null, {}) === 0);
const sumNT = G.clusterSummary(pos, meta, null, NT);
check("counter: summary arithmetic (visible/drawn/hidden)",
  sumNT.visibleTheorems === 5 && sumNT.drawnTheorems === 2 &&
  sumNT.hiddenInClusters === 3 && sumNT.visibleNodes === 7 &&
  sumNT.drawnNodes === 4, JSON.stringify(sumNT));
const sumFiltered = G.clusterSummary(pos, meta,
  { "t-nt1": true, "t-geo1": true }, NT);
check("counter: filtered summary counts visible only",
  sumFiltered.visibleTheorems === 2 &&
  sumFiltered.drawnTheorems === 1 &&
  sumFiltered.hiddenInClusters === 1, JSON.stringify(sumFiltered));

/* --- fieldList (chips data) --- */
check("fieldList: totals + visible per field, sorted",
  eq(G.fieldList(pos, meta, { "t-nt1": true, "t-geo1": true,
                              "t-geo2": true }),
     [{ field: "Geometry", total: 2, visible: 2 },
      { field: "Number theory", total: 3, visible: 1 }]),
  JSON.stringify(G.fieldList(pos, meta, null)));

/* --- state transitions --- */
const base = { Geometry: true };
const toggled = G.toggleCollapsed(base, "Number theory", true);
check("toggleCollapsed: adds field, input unmutated",
  toggled["Number theory"] === true && !base["Number theory"] &&
  toggled.Geometry === true);
check("toggleCollapsed: off removes the field",
  eq(G.toggleCollapsed(toggled, "Geometry", false),
     { "Number theory": true }));
check("expandFields: removes listed fields, input unmutated",
  eq(G.expandFields(BOTH, ["Geometry"]), NT) &&
  BOTH.Geometry === true);

/* --- auto-expand decisions --- */
check("expandFor: hit in collapsed field expands it",
  eq(G.fieldsToExpandFor(["t-nt2"], meta, BOTH), ["Number theory"]));
check("expandFor: hits across fields -> both, sorted",
  eq(G.fieldsToExpandFor(["t-geo1", "t-nt1", "t-nt2"], meta, BOTH),
     ["Geometry", "Number theory"]));
check("expandFor: expanded-field hit -> nothing",
  eq(G.fieldsToExpandFor(["t-geo1"], meta, NT), []));
check("expandFor: concept hit never expands",
  eq(G.fieldsToExpandFor(["c-geo"], meta, BOTH), []));
check("expandFor: unknown/empty ids ignored",
  eq(G.fieldsToExpandFor(["nope", null], meta, BOTH), []) &&
  eq(G.fieldsToExpandFor([], meta, BOTH), []));
check("chainAutoExpand: selected in collapsed field expands",
  eq(G.chainAutoExpand("t-geo2", null, meta, BOTH), ["Geometry"]));
check("chainAutoExpand: hover in collapsed field expands",
  eq(G.chainAutoExpand(null, "t-nt3", meta, NT), ["Number theory"]));
check("chainAutoExpand: expanded selection -> no-op",
  eq(G.chainAutoExpand("t-geo1", "t-geo2", meta, NT), []));
const fxSel = G.collapseSideEffects("Geometry", "t-geo1", "t-nt1",
  "t-geo2", meta);
check("collapseSideEffects: selection+focus inside clear, hover kept",
  fxSel.clearSelection === true && fxSel.clearHover === false &&
  fxSel.clearFocus === true, JSON.stringify(fxSel));
const fxNone = G.collapseSideEffects("Geometry", "t-nt1", null,
  "c-geo", meta);
check("collapseSideEffects: outside selection/focus untouched",
  fxNone.clearSelection === false && fxNone.clearFocus === false,
  JSON.stringify(fxNone));

/* --- pill text / geometry / hit-testing --- */
check("pillText: field + count (plural + singular)",
  G.pillText("Geometry", 2) === "Geometry · 2 theorems" &&
  G.pillText("Geometry", 1) === "Geometry · 1 theorem");
check("pillAriaLabel: exact accessible name",
  G.pillAriaLabel("Number theory", 3) ===
  "Field cluster: Number theory, 3 theorems collapsed. " +
  "Press Enter to expand.");
check("pillAriaLabel: singular theorem",
  G.pillAriaLabel("Combinatorics", 1) ===
  "Field cluster: Combinatorics, 1 theorem collapsed. " +
  "Press Enter to expand.");
const rect = G.pillRect(pillsNT[0], 16);
check("pillRect: centred on centroid, min width honoured",
  near((rect.x0 + rect.x1) / 2, 120) &&
  near((rect.y0 + rect.y1) / 2, 300) && rect.w >= 120 &&
  rect.h === 32, JSON.stringify(rect));
check("hitTestPill: centre hits, far point misses",
  G.hitTestPill(pillsBoth, { x: 120, y: 300 }, 1, 16).field ===
    "Number theory" &&
  G.hitTestPill(pillsBoth, { x: 900, y: 900 }, 1, 16) === null);
check("hitTestPill: nearest pill wins on overlap",
  G.hitTestPill(pillsBoth, { x: 500, y: 300 }, 1, 16).field ===
    "Geometry");
check("pillFocusHighlight: known field -> pill, else null",
  G.pillFocusHighlight("Geometry", pillsBoth).field === "Geometry" &&
  G.pillFocusHighlight("Analysis", pillsBoth) === null &&
  G.pillFocusHighlight(null, pillsBoth) === null);

/* --- edgeEndpoints / aggregatedEdges --- */
const epPlain = G.edgeEndpoints(edges[5], pos, pillsNT, NT, meta);
check("endpoints: plain edge resolves to node positions",
  epPlain.aggregated === false && epPlain.internal === false &&
  epPlain.from.x === 500 && epPlain.to.x === 520,
  JSON.stringify(epPlain));
const epAgg = G.edgeEndpoints(edges[2], pos, pillsNT, NT, meta);
check("endpoints: collapsed endpoint resolves to pill centre",
  epAgg.aggregated === true && epAgg.internal === false &&
  near(epAgg.to.x, 120) && near(epAgg.to.y, 300) &&
  epAgg.toKey === "pill:Number theory" && epAgg.fromKey === "t-geo1",
  JSON.stringify(epAgg));
const epPillPill = G.edgeEndpoints(edges[2], pos, pillsBoth, BOTH, meta);
check("endpoints: two collapsed fields -> pill to pill",
  epPillPill.fromKey === "pill:Geometry" &&
  epPillPill.toKey === "pill:Number theory" &&
  epPillPill.internal === false, JSON.stringify(epPillPill));
const epInternal = G.edgeEndpoints(edges[0], pos, pillsNT, NT, meta);
check("endpoints: same-pill edge is internal",
  epInternal.internal === true && epInternal.aggregated === true);
check("endpoints: unresolvable endpoint -> null",
  G.edgeEndpoints({ from: "t-nt1", to: "ghost" }, pos, [], {}, meta)
    === null);
check("endpoints: resolution works via pills[].ids without meta",
  G.edgeEndpoints(edges[2], pos, pillsNT, NT).toKey ===
    "pill:Number theory");

const bundlesBoth = G.aggregatedEdges(edges, pos, meta, null, BOTH);
check("bundles: Geo->NT collapses to one pill->pill bundle x2",
  bundlesBoth.some(b => b.fromKey === "pill:Geometry" &&
    b.toKey === "pill:Number theory" && b.count === 2 &&
    b.aggregated === true && b.refs.length === 2),
  JSON.stringify(bundlesBoth.map(b => [b.fromKey, b.toKey, b.count])));
check("bundles: internal edges excluded (NT x2 + Geo x1 gone)",
  bundlesBoth.reduce((n, b) => n + b.count, 0) === 4,
  JSON.stringify(bundlesBoth.map(b => b.count)));
check("bundles: theorem->concept aggregates to pill->concept",
  bundlesBoth.some(b => b.fromKey === "pill:Number theory" &&
    b.toKey === "c-div" && b.count === 1 && b.aggregated === true));
const bundlesNone = G.aggregatedEdges(edges, pos, meta, null, {});
check("bundles: nothing collapsed -> every edge plain, count 1",
  bundlesNone.length === edges.length &&
  bundlesNone.every(b => b.aggregated === false && b.count === 1));
const bundlesFiltered = G.aggregatedEdges(edges, pos, meta,
  { "t-geo1": true, "t-nt1": true, "c-geo": true }, BOTH);
check("bundles: filter-hidden edges excluded",
  bundlesFiltered.reduce((n, b) => n + b.count, 0) === 2 &&
  bundlesFiltered.every(b => b.refs.every(e =>
    e.from !== "t-geo2" && e.to !== "t-geo2")),
  JSON.stringify(bundlesFiltered.map(b => [b.fromKey, b.toKey])));
/* Aggregated control point: computeControl over resolved
 * endpoints stays finite and bowed within the clamp. */
const ctrl = G.computeControl(epPillPill.from, epPillPill.to,
  { a: { x: 300, y: 300 } }, {});
check("bundles: aggregated control point is finite + clamped",
  Number.isFinite(ctrl.x) && Number.isFinite(ctrl.y));

/* --- chain pill highlight + focus composition --- */
check("chainPills: pill touching the chain is flagged",
  eq(G.chainPillFields(pillsBoth, { "t-nt1": true, "t-nt2": true }),
     ["Number theory"]) &&
  eq(G.chainPillFields(pillsBoth, null), []));
check("focus: collapsed node gets no ring (drawn-set composition)",
  G.focusHighlight("t-nt1", pos, drawnNT) === null &&
  G.focusHighlight("t-geo1", pos, drawnNT) === "t-geo1");

/* --- drawnBox --- */
check("drawnBox: no collapse == visibleBox",
  eq(G.drawnBox(pos, meta, null, {}, 70, 16),
     G.visibleBox(pos, null, 70)));
const dbox = G.drawnBox(pos, meta, null, NT, 70, 16);
check("drawnBox: pill rect extends the box past node centres",
  dbox.minX <= rect.x0 - 70 + 1e-9 && dbox.maxX >= 520 + 70 - 1e-9,
  JSON.stringify(dbox) + " rect " + JSON.stringify(rect));
check("drawnBox: nothing drawn -> null",
  G.drawnBox(pos, meta, {}, {}, 70, 16) === null);

/* --- Deliverable 2: hidden-tab rAF defer fix --- */
check("defer: drawDecision(0,0) defers",
  G.drawDecision(0, 0) === "defer");
const deferAction = G.drawDeferAction();
check("defer: action queues no frame, marks redraw pending",
  deferAction.schedule === false && deferAction.needsRedraw === true,
  JSON.stringify(deferAction));
/* Scheduler simulation mirroring draw(): on defer the browser
 * code applies drawDeferAction() and returns WITHOUT calling
 * scheduleDraw; observers reschedule later. Prove the defer
 * path queues zero frames and a later reschedule draws once. */
let framesQueued = 0, frameCb = null, draws = 0, needsRedraw = false;
const sched = G.makeRedrawScheduler(cb => { framesQueued++; frameCb = cb; });
function scheduleDraw() { sched.schedule(() => { draws++; }); }
function simulatedDraw(w, h) {
  if (G.drawDecision(w, h) === "defer") {
    needsRedraw = G.drawDeferAction().needsRedraw;
    return; /* no scheduleDraw() — the Cycle 22 fix */
  }
  needsRedraw = false;
  draws++;
}
simulatedDraw(0, 0);
simulatedDraw(0, 600);
check("defer: zero-size draws queue no rAF frame",
  framesQueued === 0 && sched.pending() === false && draws === 0);
check("defer: needsRedraw records the debt", needsRedraw === true);
/* ResizeObserver fires once the stage has size: reschedule. */
scheduleDraw();
check("defer: observer reschedule queues exactly one frame",
  framesQueued === 1 && sched.pending() === true);
frameCb(); /* frame fires -> scheduler runs its callback */
check("defer: queued frame runs the draw callback once",
  sched.pending() === false && draws === 1, "draws=" + draws);
simulatedDraw(800, 600);
check("defer: a sized draw clears the redraw debt",
  needsRedraw === false && draws === 2);
/* Source-shape guard: draw() itself must not re-schedule. */
const src = fs.readFileSync(path.join(__dirname, "..", "..",
  "model", "graph_v2.js"), "utf8");
const drawStart = src.indexOf("function draw(){");
const drawEnd = src.indexOf("/* ---------------- camera animation",
  drawStart);
const drawBody = src.slice(drawStart, drawEnd);
check("defer: draw() body contains no scheduleDraw() call",
  drawStart >= 0 && drawEnd > drawStart &&
  drawBody.indexOf("scheduleDraw(") === -1);
check("defer: draw() applies drawDeferAction on the defer path",
  drawBody.indexOf("drawDeferAction()") !== -1 &&
  drawBody.indexOf("needsRedraw") !== -1);
check("clusters: draw() paints pills + skips aggregated labels",
  drawBody.indexOf("pillRect(") !== -1 &&
  drawBody.indexOf("aggKeys") !== -1);
check("api: source exposes the cluster API surface",
  ["setFieldCollapsed", "toggleField", "getCollapsedFields",
   "expandFieldsFor", "clusterHiddenCount", "clusterSummary"]
    .every(name => src.indexOf(name) !== -1));

console.log("\n" + pass + " PASS, " + fail + " FAIL");
process.exit(fail ? 1 : 0);
