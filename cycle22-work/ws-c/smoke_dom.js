/* Stub-DOM smoke test for the browser half of model/graph_v2.js
 * (Cycle 22 WS-C). Loads the real file in a vm context with a
 * minimal fake window/document/canvas — NOT a real browser; it
 * proves init/draw/mirror/chips/pointer wiring execute without
 * errors and behave per contract. Pure logic is proven by
 * test_clusters.js.
 * Run: node cycle22-work/ws-c/smoke_dom.js
 */
"use strict";
const fs = require("fs");
const path = require("path");
const vm = require("vm");

let pass = 0, fail = 0;
function check(name, cond, detail) {
  if (cond) { pass++; console.log("PASS " + name); }
  else { fail++; console.log("FAIL " + name + " :: " + detail); }
}

/* ---------- fake DOM ---------- */
let stageW = 800, stageH = 600;
class El {
  constructor(tag) {
    this.tagName = tag; this.children = []; this.style = {};
    this.attrs = {}; this.handlers = {}; this.textContent = "";
    this.parentNode = null; this.nextSibling = null;
    const set = new Set();
    this.classList = {
      add: c => set.add(c), remove: c => set.delete(c),
      contains: c => set.has(c),
      toggle: (c, on) => { if (on) set.add(c); else set.delete(c); }
    };
    this._classes = set;
  }
  set innerHTML(v) { if (v === "") this.children = []; this._html = v; }
  get innerHTML() { return this._html || ""; }
  setAttribute(k, v) { this.attrs[k] = String(v); }
  getAttribute(k) { return this.attrs[k]; }
  addEventListener(t, fn) {
    (this.handlers[t] = this.handlers[t] || []).push(fn);
  }
  fire(t, ev) {
    (this.handlers[t] || []).forEach(fn => fn(ev || {}));
  }
  appendChild(c) { c.parentNode = this; this.children.push(c); return c; }
  insertBefore(c, ref) {
    c.parentNode = this;
    const i = this.children.indexOf(ref);
    if (i >= 0) this.children.splice(i, 0, c); else this.children.push(c);
    return c;
  }
  focus() { documentStub.activeElement = this; this.fire("focus", {}); }
  click() { this.fire("click", {}); }
  getBoundingClientRect() {
    return { width: stageW, height: stageH, left: 0, top: 0 };
  }
  setPointerCapture() {}
}
const byId = {};
function mkEl(tag, id) { const e = new El(tag); if (id) { e.id = id; byId[id] = e; } return e; }

const fillTexts = [];
const ctxStub = {
  fillStyle: "", strokeStyle: "", lineWidth: 1, globalAlpha: 1,
  font: "", textAlign: "", textBaseline: "",
  setTransform() {}, fillRect() {}, beginPath() {}, moveTo() {},
  lineTo() {}, quadraticCurveTo() {}, arcTo() {}, closePath() {},
  arc() {}, fill() {}, stroke() {},
  createRadialGradient() { return { addColorStop() {} }; },
  strokeText(t) { fillTexts.push("stroke:" + t); },
  fillText(t) { fillTexts.push(String(t)); }
};
const stageParent = new El("div");
const stage = mkEl("div", "graph-stage");
stage.parentNode = stageParent;
stageParent.children.push(stage);
const canvas = mkEl("canvas", "graph-canvas");
canvas.getContext = () => ctxStub;
canvas.width = 0; canvas.height = 0;
const mirror = mkEl("div", "graph-mirror");
const pin = mkEl("div", "pin-path");
const preview = mkEl("div", "graph-preview");
mkEl("button", "zoom-in"); mkEl("button", "zoom-out");
mkEl("button", "zoom-reset");

const documentStub = {
  readyState: "complete", hidden: false, activeElement: null,
  documentElement: new El("html"),
  getElementById: id => byId[id] || null,
  createElement: tag => new El(tag),
  createTextNode: t => ({ textContent: t }),
  addEventListener() {}
};

/* ---------- fixtures (same shape as test_clusters.js) ---------- */
function layoutFixture() {
  const nodes = {
    "t-nt1": { x: 100, y: 200, kind: "theorem" },
    "t-nt2": { x: 100, y: 400, kind: "theorem" },
    "t-nt3": { x: 160, y: 300, kind: "theorem" },
    "t-geo1": { x: 500, y: 200, kind: "theorem" },
    "t-geo2": { x: 500, y: 400, kind: "theorem" },
    "c-div": { x: 300, y: 60, kind: "concept" },
    "c-geo": { x: 520, y: 60, kind: "concept" }
  };
  const pairs = [["t-nt2", "t-nt1"], ["t-nt3", "t-nt1"],
    ["t-geo1", "t-nt1"], ["t-geo2", "t-nt2"], ["t-nt1", "c-div"],
    ["t-geo1", "c-geo"], ["t-geo2", "t-geo1"]];
  const edges = pairs.map(([f, t]) => ({
    from: f, to: t, cx: (nodes[f].x + nodes[t].x) / 2,
    cy: (nodes[f].y + nodes[t].y) / 2 - 30,
    label_x: (nodes[f].x + nodes[t].x) / 2,
    label_y: (nodes[f].y + nodes[t].y) / 2,
    label: "depends on"
  }));
  return { w: 640, h: 500, nodes, edges,
           fonts: { title: 16, sub: 12.5, edge: 13 },
           core_r: { theorem: 19, concept: 11 } };
}
const NODES = {
  "t-nt1": { title: "NT One", sub: "Number theory", kind: "theorem", field: "Number theory", gate: "ESTABLISHED" },
  "t-nt2": { title: "NT Two", sub: "Number theory", kind: "theorem", field: "Number theory", gate: "ESTABLISHED" },
  "t-nt3": { title: "NT Three", sub: "Number theory", kind: "theorem", field: "Number theory", gate: "ESTABLISHED" },
  "t-geo1": { title: "Geo One", sub: "Geometry", kind: "theorem", field: "Geometry", gate: "ESTABLISHED" },
  "t-geo2": { title: "Geo Two", sub: "Geometry", kind: "theorem", field: "Geometry", gate: "ESTABLISHED" },
  "c-div": { title: "Divisibility", sub: "definitions", kind: "concept", field: "definitions" },
  "c-geo": { title: "Right angle", sub: "definitions", kind: "concept", field: "definitions" }
};
const EDGES = layoutFixture().edges.map(e => ({
  from: e.from, to: e.to, label: "depends on",
  relationship: "depends_on", sourceTitle: "fixture"
}));

let rafQueued = 0;
const calls = { select: [], clear: 0, hover: [] };
const windowStub = {
  LAYOUT: { desktop: layoutFixture(), narrow: layoutFixture() },
  NODES, EDGES,
  matchMedia: q => ({ matches: q.indexOf("reduced-motion") !== -1 }),
  requestAnimationFrame: () => { rafQueued++; return rafQueued; },
  cancelAnimationFrame() {},
  addEventListener() {},
  devicePixelRatio: 1,
  onSelectNode: id => calls.select.push(id),
  onClear: () => { calls.clear++; },
  onHover: id => calls.hover.push(id),
  onSelectEdge() {}
};
const sandbox = {
  window: windowStub, document: documentStub, console,
  performance: { now: () => Date.now() },
  getComputedStyle: () => ({ getPropertyValue: () => "#aabbcc" }),
  MutationObserver: class { observe() {} },
  ResizeObserver: class { observe() {} },
  IntersectionObserver: class { observe() {} }
};
sandbox.window.document = documentStub;
vm.createContext(sandbox);
const src = fs.readFileSync(path.join(__dirname, "..", "..",
  "model", "graph_v2.js"), "utf8");
vm.runInContext(src, sandbox, { filename: "graph_v2.js" });
const G = windowStub.MathnetGraph;

function mirrorBtns() { return mirror.children; }
function chipBtns() {
  const el = stageParent.children.find(
    c => c.className === "graph-clusters");
  return el ? el.children.filter(c => c.tagName === "button") : [];
}
function chip(field) {
  return chipBtns().find(b => b.getAttribute("data-field") === field);
}

/* ---------- init ---------- */
check("init: MathnetGraph API present",
  G && typeof G.toggleField === "function" &&
  typeof G.expandFieldsFor === "function" &&
  typeof G.clusterHiddenCount === "function");
check("init: mirror lists all 7 nodes, no pills",
  mirrorBtns().length === 7 &&
  mirrorBtns().every(b => b.getAttribute("data-node")),
  "n=" + mirrorBtns().length);
check("init: clusters container inserted after stage with 2 chips",
  chipBtns().length === 2 &&
  chipBtns().every(b => b.getAttribute("aria-pressed") === "false"),
  "chips=" + chipBtns().length);
check("init: draw painted node titles, no pill text",
  fillTexts.includes("NT One") &&
  !fillTexts.some(t => t.indexOf("theorems") !== -1));
check("init: default collapsed state empty, hidden count 0",
  JSON.stringify(G.getCollapsedFields()) === "{}" &&
  G.clusterHiddenCount() === 0);

/* ---------- collapse via API ---------- */
fillTexts.length = 0;
check("toggle: collapse NT returns true",
  G.toggleField("Number theory") === true);
check("toggle: getCollapsedFields reports NT",
  G.getCollapsedFields()["Number theory"] === true);
const pillBtn = mirrorBtns().find(b => b.getAttribute("data-field"));
check("mirror: pill button with exact aria-label present",
  pillBtn && pillBtn.getAttribute("aria-label") ===
  "Field cluster: Number theory, 3 theorems collapsed. " +
  "Press Enter to expand.",
  pillBtn && pillBtn.getAttribute("aria-label"));
check("mirror: collapsed nodes gone (4 nodes + 1 pill)",
  mirrorBtns().length === 5 &&
  !mirrorBtns().some(b => b.getAttribute("data-node") === "t-nt1"));
check("chips: NT chip pressed, Geo chip not",
  chip("Number theory").getAttribute("aria-pressed") === "true" &&
  chip("Geometry").getAttribute("aria-pressed") === "false");
check("counter: hidden 3, summary drawn 2 of 5 visible",
  G.clusterHiddenCount() === 3 &&
  G.clusterSummary().drawnTheorems === 2 &&
  G.clusterSummary().visibleTheorems === 5);
check("draw: pill text painted, collapsed titles not painted",
  fillTexts.includes("Number theory · 3 theorems") &&
  !fillTexts.includes("NT One") && fillTexts.includes("Geo One"),
  fillTexts.slice(0, 12).join("|"));

/* ---------- selection auto-expand ---------- */
G.selectNode("t-nt2");
check("select: selecting a collapsed theorem auto-expands its field",
  JSON.stringify(G.getCollapsedFields()) === "{}" &&
  calls.select[calls.select.length - 1] === "t-nt2");
check("select: mirror restored to 7 nodes",
  mirrorBtns().length === 7);

/* ---------- collapse clears selection ---------- */
G.selectNode("t-geo1");
const clearsBefore = calls.clear;
G.setFieldCollapsed("Geometry", true);
check("collapse: hiding the selection clears it (onClear fired)",
  calls.clear === clearsBefore + 1 &&
  G.getCollapsedFields().Geometry === true);

/* ---------- pill button expands + focus lands on node ---------- */
const geoPill = mirrorBtns().find(
  b => b.getAttribute("data-field") === "Geometry");
geoPill.click();
check("pill button: click expands the field",
  !G.getCollapsedFields().Geometry);
check("pill button: focus lands on first revealed node button",
  documentStub.activeElement &&
  documentStub.activeElement.getAttribute("data-node") === "t-geo1",
  documentStub.activeElement &&
  documentStub.activeElement.getAttribute("data-node"));

/* ---------- chip click + focus restore ---------- */
chip("Number theory").click();
check("chip: click collapses NT",
  G.getCollapsedFields()["Number theory"] === true);
check("chip: focus restored to the rebuilt chip",
  documentStub.activeElement &&
  documentStub.activeElement.getAttribute("data-field") ===
    "Number theory");

/* ---------- search auto-expand API ---------- */
check("expandFieldsFor: concept id expands nothing",
  JSON.stringify(G.expandFieldsFor(["c-div"])) === "[]");
check("expandFieldsFor: theorem hit expands its field",
  JSON.stringify(G.expandFieldsFor(["t-nt3"])) ===
    '["Number theory"]' &&
  JSON.stringify(G.getCollapsedFields()) === "{}");

/* ---------- canvas pill hover + click ---------- */
G.setFieldCollapsed("Number theory", true);
/* fit view: k = min(800/640, 600/500) = 1.2, x = 16, y = 0;
 * NT pill centre world (120,300) -> screen (160,360). */
canvas.fire("pointermove", { pointerId: 9, pointerType: "mouse",
  buttons: 0, clientX: 160, clientY: 360 });
check("canvas: hovering the pill sets pointer cursor",
  canvas.style.cursor === "pointer", canvas.style.cursor);
canvas.fire("pointerdown", { pointerId: 1, pointerType: "mouse",
  buttons: 1, clientX: 160, clientY: 360 });
canvas.fire("pointerup", { pointerId: 1, pointerType: "mouse",
  buttons: 0, clientX: 160, clientY: 360 });
check("canvas: clean pill click expands the field",
  JSON.stringify(G.getCollapsedFields()) === "{}",
  JSON.stringify(G.getCollapsedFields()));
/* Collapsed-node click must not select: collapse NT, click the
 * old t-nt1 spot (world 100,200 -> screen 136,240; inside pill
 * rect? pill centre (120,300) h=32 -> y 284..316 world; 200 is
 * outside, so this is an empty-canvas click -> clear). */
G.setFieldCollapsed("Number theory", true);
const selectsBefore = calls.select.length;
canvas.fire("pointerdown", { pointerId: 2, pointerType: "mouse",
  buttons: 1, clientX: 136, clientY: 240 });
canvas.fire("pointerup", { pointerId: 2, pointerType: "mouse",
  buttons: 0, clientX: 136, clientY: 240 });
check("canvas: collapsed node spot never selects the hidden node",
  calls.select.length === selectsBefore &&
  G.getCollapsedFields()["Number theory"] === true);

/* ---------- zero-size defer queues no frame ---------- */
stageW = 0; stageH = 0;
const rafBefore = rafQueued;
G.redraw();
G.redraw();
check("defer: zero-size redraws queue no animation frame",
  rafQueued === rafBefore, "raf " + rafBefore + "->" + rafQueued);
stageW = 800; stageH = 600;
fillTexts.length = 0;
G.redraw();
check("defer: sized redraw paints again",
  fillTexts.length > 0);

/* ---------- pin path still builds ---------- */
G.pinPath("t-nt2");
check("pinPath: builds rows without error", pin.children.length > 2);

console.log("\n" + pass + " PASS, " + fail + " FAIL");
process.exit(fail ? 1 : 0);
