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
