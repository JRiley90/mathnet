/* Cycle 23 WS-C DOM smoke for the knockout simulator +
 * collapse-all/expand-all. Adapts the Cycle 22 live-fix
 * init-order harness stub (cycle22-work/livefix/
 * test_init_order.js): the graph block is extracted from a
 * synthetic HTML (v22 bytes with the CURRENT graph_v2.js
 * spliced in verbatim — the coordinator's rebuild does the
 * same splice) and evaluated against a minimal DOM stub.
 * Proves DOM/state behaviour only; no pixel rendering exists
 * on this VM — the live re-test remains the authority.
 *
 * Run: node cycle23-work/ws-c/smoke_knockout_dom.js [html]
 * (defaults to /tmp/mathnet-wsc-smoke.html if present, else
 * builds it from model/generated-prototype-v22.html)
 */
"use strict";
const fs = require("fs");
const path = require("path");
const vm = require("vm");

const ROOT = path.join(__dirname, "..", "..");
let HTML_PATH = process.argv[2];
if (!HTML_PATH) {
  HTML_PATH = "/tmp/mathnet-wsc-smoke.html";
  const html = fs.readFileSync(path.join(ROOT, "model",
    "generated-prototype-v22.html"), "utf8");
  const oldG = fs.readFileSync(path.join(__dirname, "baseline",
    "graph_v2.js"), "utf8");
  const newG = fs.readFileSync(path.join(ROOT, "model",
    "graph_v2.js"), "utf8");
  if (!html.includes(oldG))
    throw new Error("baseline graph_v2.js not verbatim in v22 HTML");
  fs.writeFileSync(HTML_PATH, html.replace(oldG, newG, 1));
}
const html = fs.readFileSync(HTML_PATH, "utf8");

let pass = 0, fail = 0;
function check(name, cond, detail) {
  if (cond) { pass++; console.log("PASS " + name); }
  else { fail++; console.log("FAIL " + name + " :: " + detail); }
}

function extractBalanced(src, marker) {
  const i = src.indexOf(marker);
  if (i < 0) throw new Error("marker not found: " + marker);
  let j = i + marker.length;
  while (src[j] === " " || src[j] === "\t") j++;
  const open = src[j], close = open === "[" ? "]" : "}";
  let depth = 0, inStr = false, esc = false;
  for (let k = j; k < src.length; k++) {
    const c = src[k];
    if (inStr) {
      if (esc) esc = false;
      else if (c === "\\") esc = true;
      else if (c === '"') inStr = false;
      continue;
    }
    if (c === '"') inStr = true;
    else if (c === open) depth++;
    else if (c === close) { depth--; if (depth === 0)
      return src.slice(j, k + 1); }
  }
  throw new Error("unbalanced: " + marker);
}
const PROOFS = JSON.parse(extractBalanced(html, "var PROOFS ="));
const TARGET_QUEUE = JSON.parse(
  extractBalanced(html, "var TARGET_QUEUE ="));
const gStart = html.indexOf("/* ================= GRAPH =================");
const gEnd = html.indexOf("/* ================= EXPLORE CARDS =================");
const graphBlock = html.slice(gStart, gEnd);
const fields = [...new Set(PROOFS.map(p => p.field))].sort();

/* ---- minimal DOM stub (adapted from the R27 harness) ---- */
function makeCtx() {
  const grad = { addColorStop() {} };
  const base = { createRadialGradient: () => grad,
    createLinearGradient: () => grad,
    measureText: () => ({ width: 0 }) };
  return new Proxy(base, {
    get(t, k) { return k in t ? t[k] : () => {}; },
    set(t, k, v) { t[k] = v; return true; },
  });
}
let elSeq = 0;
function makeElement(tag, doc) {
  const el = { _seq: elSeq++, tagName: tag.toUpperCase(),
    children: [], parentNode: null, attributes: {}, listeners: {},
    _classes: new Set(), style: {}, disabled: false, value: "",
    offsetWidth: 240, offsetHeight: 120, _text: "",
    _rect: { width: 0, height: 0, left: 0, top: 0 },
    width: 0, height: 0, hidden: false };
  Object.defineProperty(el, "className", {
    get() { return [...el._classes].join(" "); },
    set(v) { el._classes = new Set(String(v).split(/\s+/)
      .filter(Boolean)); } });
  el.classList = {
    add(c) { el._classes.add(c); },
    remove(c) { el._classes.delete(c); },
    contains(c) { return el._classes.has(c); },
    toggle(c, force) {
      const on = force === undefined ? !el._classes.has(c) : !!force;
      if (on) el._classes.add(c); else el._classes.delete(c);
      return on; } };
  Object.defineProperty(el, "textContent", {
    get() { return el._text + el.children.map(
      c => (c && c.textContent) || "").join(""); },
    set(v) { el._text = String(v); el.children = []; } });
  Object.defineProperty(el, "innerHTML", {
    get() { return el._html || ""; },
    set(v) { el._html = String(v);
      if (v === "") { el.children = []; el._text = ""; } } });
  Object.defineProperty(el, "isConnected", {
    get() { let n = el;
      while (n) { if (n === doc.documentElement) return true;
        n = n.parentNode; } return false; } });
  Object.defineProperty(el, "nextSibling", {
    get() { if (!el.parentNode) return null;
      const sibs = el.parentNode.children;
      const i = sibs.indexOf(el);
      return i >= 0 && i + 1 < sibs.length ? sibs[i + 1] : null; } });
  el.setAttribute = (k, v) => { el.attributes[k] = String(v); };
  el.getAttribute = k => (k in el.attributes ? el.attributes[k] : null);
  el.appendChild = child => {
    if (child.parentNode) {
      const i = child.parentNode.children.indexOf(child);
      if (i >= 0) child.parentNode.children.splice(i, 1); }
    child.parentNode = el; el.children.push(child); return child; };
  el.insertBefore = (child, ref) => {
    if (child.parentNode) {
      const i = child.parentNode.children.indexOf(child);
      if (i >= 0) child.parentNode.children.splice(i, 1); }
    child.parentNode = el;
    const i = ref ? el.children.indexOf(ref) : -1;
    if (i >= 0) el.children.splice(i, 0, child);
    else el.children.push(child);
    return child; };
  el.addEventListener = (t, fn) => {
    (el.listeners[t] = el.listeners[t] || []).push(fn); };
  el.dispatch = (t, ev) => {
    (el.listeners[t] || []).slice().forEach(fn => fn(ev || {})); };
  el.querySelectorAll = () => [];
  el.getBoundingClientRect = () => el._rect;
  el.focus = () => { doc.activeElement = el; el.dispatch("focus", {}); };
  el.click = () => el.dispatch("click", {});
  el.setPointerCapture = () => {};
  if (tag === "canvas") el.getContext = () => doc._ctx;
  return el;
}
function findById(root, id) {
  if (!root) return null;
  if (root.attributes && root.attributes.id === id) return root;
  if (root.id === id) return root;
  for (const c of root.children || []) {
    const hit = findById(c, id);
    if (hit) return hit;
  }
  return null;
}
function walk(root, fn) {
  fn(root);
  (root.children || []).forEach(c => walk(c, fn));
}

function buildPage() {
  let clock = 0, rafSeq = 0;
  const rafQueue = new Map(), roCallbacks = [], docListeners = {};
  const doc = { readyState: "loading", hidden: false,
    activeElement: null, _ctx: makeCtx() };
  doc.documentElement = makeElement("html", doc);
  const body = makeElement("body", doc);
  doc.documentElement.appendChild(body);
  doc.body = body;
  doc.createElement = tag => makeElement(tag, doc);
  doc.createTextNode = t => ({ nodeType: 3,
    textContent: String(t), parentNode: null, children: [] });
  doc.getElementById = id => findById(doc.documentElement, id);
  doc.addEventListener = (t, fn) => {
    (docListeners[t] = docListeners[t] || []).push(fn); };
  function el(tag, id, parent, cls) {
    const e = makeElement(tag, doc);
    if (id) { e.id = id; e.attributes.id = id; }
    if (cls) e.className = cls;
    if (parent) parent.appendChild(e);
    return e;
  }
  const wrap = el("div", null, body, "graph-wrap");
  const toolbar = el("div", null, wrap, "graph-toolbar");
  ["filter-field", "filter-technique", "filter-strength",
   "filter-formal", "filter-depth"].forEach(id => {
    el("select", id, toolbar).value = "all"; });
  el("button", "zoom-in", toolbar);
  el("button", "zoom-out", toolbar);
  el("button", "zoom-reset", toolbar);
  el("button", "pin-tree", toolbar).disabled = true;
  el("span", "graph-count", toolbar, "graph-count");
  el("input", "graph-search", toolbar).value = "";
  el("button", "chain-clear", toolbar);
  const banner = el("div", "chain-banner", wrap, "hidden");
  el("span", "chain-banner-text", banner);
  const stage = el("div", "graph-stage", wrap, "graph-stage");
  stage._rect = { width: 1200, height: 800, left: 0, top: 0 };
  const canvas = el("canvas", "graph-canvas", stage);
  el("div", "graph-mirror", stage, "sr-only");
  el("div", "graph-preview", wrap, "hidden");
  el("span", "npv-title", wrap);
  el("span", "npv-plain", wrap);
  el("span", "npv-count", wrap);
  el("div", "pin-path", wrap);
  el("div", "inspector", wrap);
  const edgeInfo = el("div", "edge-info", wrap, "hidden");
  el("div", "ei-title", edgeInfo);
  el("div", "ei-rel", edgeInfo);
  el("div", "ei-src", edgeInfo);
  const qe = require(path.join(ROOT, "model", "query_engine.js"));
  const sandbox = { console, document: doc, PROOFS, TARGET_QUEUE,
    renderInspector() {},
    escHTML: s => String(s).replace(/&/g, "&amp;")
      .replace(/</g, "&lt;").replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;"),
    setHash() {}, openDetail() {},
    searchTheorems: qe.searchTheorems,
    firstVisibleHit: qe.firstVisibleHit,
    matchMedia: q => ({ matches: false, addEventListener() {} }),
    requestAnimationFrame(cb) {
      const id = ++rafSeq; rafQueue.set(id, cb); return id; },
    cancelAnimationFrame(id) { rafQueue.delete(id); },
    devicePixelRatio: 1, performance: { now: () => clock },
    getComputedStyle: () => ({ getPropertyValue: () => "" }),
    ResizeObserver: class {
      constructor(cb) { roCallbacks.push(cb); } observe() {} },
    addEventListener() {} };
  sandbox.window = sandbox;
  vm.createContext(sandbox);
  function flushRAF() {
    let frames = 0;
    while (rafQueue.size && frames < 500) {
      const cbs = [...rafQueue.values()]; rafQueue.clear();
      clock += 16; cbs.forEach(cb => cb(clock)); frames++;
    }
    if (rafQueue.size) throw new Error("rAF spin");
  }
  function byClass(cls) {
    const out = [];
    walk(doc.documentElement, e => {
      if (e._classes && e._classes.has(cls)) out.push(e); });
    return out;
  }
  return { sandbox, doc, stage, canvas, flushRAF, byClass,
    evalGraph() { vm.runInContext(graphBlock, sandbox); },
    fireDOMContentLoaded() {
      doc.readyState = "interactive";
      (docListeners["DOMContentLoaded"] || []).slice()
        .forEach(fn => fn({}));
      doc.readyState = "complete"; flushRAF(); },
    fireDocKey(key) {
      (docListeners["keydown"] || []).slice()
        .forEach(fn => fn({ key, stopPropagation() {} }));
      flushRAF(); },
    counter() {
      const c = doc.getElementById("graph-count");
      return c ? c.textContent : "(missing)"; },
    mirrorBtn(id) {
      const m = doc.getElementById("graph-mirror");
      return m ? m.children.find(
        c => c.getAttribute && c.getAttribute("data-node") === id)
        : null; } };
}

const p = buildPage();
p.evalGraph();
p.fireDOMContentLoaded();
const G = p.sandbox.MathnetGraph;
check("API present", !!G && typeof G.setKnockout === "function" &&
  typeof G.setAllFieldsCollapsed === "function", typeof G);

const controls = p.doc.getElementById("knockout-controls");
const bannerEl = p.doc.getElementById("knockout-banner");
check("controls+banner created and connected",
  !!controls && controls.isConnected && !!bannerEl &&
  bannerEl.isConnected, "");
check("banner role=status aria-live",
  bannerEl.getAttribute("role") === "status" &&
  bannerEl.getAttribute("aria-live") === "polite", "");
check("banner hidden before simulation", bannerEl.hidden === true, "");
const simBtn = p.byClass("knockout-btn")
  .find(b => !b._classes.has("knockout-exit"));
const exitBtn = p.byClass("knockout-exit")[0];
check("simulate button disabled with hint when nothing selected",
  simBtn.disabled === true &&
  p.byClass("knockout-hint")[0].textContent ===
    "Select a node first.", simBtn.disabled);

/* Collapse NT, then knock out bezout: auto-expand must fire. */
G.setFieldCollapsed("Number theory", true);
check("NT collapsed", G.getCollapsedFields()["Number theory"] === true,
  JSON.stringify(G.getCollapsedFields()));
G.selectNode("cantor");
check("simulate enabled after selection", simBtn.disabled === false, "");
const br = G.setKnockout("bezout");
p.flushRAF();
check("setKnockout returns blast radius 8",
  !!br && br.affectedCount === 8, JSON.stringify(br));
check("auto-expand opened Number theory",
  !G.getCollapsedFields()["Number theory"],
  JSON.stringify(G.getCollapsedFields()));
check("getKnockout root", G.getKnockout().root === "bezout", "");
const title = p.sandbox.NODES.bezout.title;
const wantText = "Knockout simulation — " + title +
  ": in MATHNET's recorded proofs, 8 theorem(s) depend on it " +
  "(4 direct, 4 indirect); 17 other theorems remain unaffected. " +
  "Independent proof routes outside the recorded chain may still exist.";
check("banner visible with exact text",
  bannerEl.hidden === false &&
  p.byClass("knockout-banner-text")[0].textContent === wantText,
  p.byClass("knockout-banner-text")[0].textContent);
check("banner heading scoped",
  p.byClass("knockout-banner-head")[0].textContent ===
    "Dependency knockout — recorded-graph impact", "");
check("mirror affected suffix on crt",
  (p.mirrorBtn("crt").getAttribute("aria-label") || "")
    .includes("(affected by knockout simulation)"),
  p.mirrorBtn("crt").getAttribute("aria-label"));
check("mirror root suffix on bezout",
  (p.mirrorBtn("bezout").getAttribute("aria-label") || "")
    .includes("(knockout simulation root)"), "");
check("mirror survivor has no knockout suffix",
  !(p.mirrorBtn("cantor").getAttribute("aria-label") || "")
    .includes("knockout"), "");
check("root selected by setKnockout (sim button = Exit)",
  simBtn.textContent === "Exit simulation" &&
  simBtn.getAttribute("aria-pressed") === "true", simBtn.textContent);

/* Selecting another node keeps the simulation. */
G.selectNode("cantor");
p.flushRAF();
check("selection change keeps knockout",
  !!G.getKnockout() && G.getKnockout().root === "bezout", "");
check("banner still visible", bannerEl.hidden === false, "");

/* First Escape (document path) exits knockout only. */
p.fireDocKey("Escape");
check("first Escape exits knockout", G.getKnockout() === null, "");
check("selection survives first Escape (sim still enabled)",
  simBtn.disabled === false && simBtn.textContent ===
    "Simulate removal", simBtn.textContent + "/" + simBtn.disabled);
check("banner hidden after Escape", bannerEl.hidden === true, "");
check("mirror suffix gone after exit",
  !(p.mirrorBtn("crt").getAttribute("aria-label") || "")
    .includes("knockout"), "");
p.fireDocKey("Escape");
check("second Escape clears selection (sim disabled)",
  simBtn.disabled === true, "");

/* Canvas Escape path consumes the key for the knockout. */
G.setKnockout("c-div");
p.flushRAF();
check("concept knockout works (11 affected)",
  G.getKnockout().affectedCount === 11, "");
let stopped = false;
p.canvas.dispatch("keydown", { key: "Escape",
  stopPropagation() { stopped = true; } });
p.flushRAF();
check("canvas Escape exits knockout + stops propagation",
  G.getKnockout() === null && stopped === true, "");

/* Exit button returns focus to Simulate. */
G.setKnockout("completeness");
p.flushRAF();
exitBtn.click();
p.flushRAF();
check("exit button clears knockout", G.getKnockout() === null, "");
check("focus returns to Simulate after Exit",
  p.doc.activeElement === simBtn, "");

/* Unknown root is a no-op. */
check("setKnockout unknown -> null, no state change",
  G.setKnockout("nope") === null && G.getKnockout() === null, "");

/* Collapse all / expand all. */
let ccCalls = 0;
const origCC = p.sandbox.onClusterChange;
p.sandbox.onClusterChange = () => { ccCalls++; origCC(); };
G.selectNode("bezout");
const collapseBtn = p.byClass("cluster-all")
  .find(b => b.getAttribute("data-all") === "collapse");
const expandBtn = p.byClass("cluster-all")
  .find(b => b.getAttribute("data-all") === "expand");
check("all-buttons present, expand disabled initially",
  !!collapseBtn && !!expandBtn && expandBtn.disabled === true &&
  collapseBtn.disabled === false, "");
collapseBtn.click();
p.flushRAF();
const collapsed = G.getCollapsedFields();
check("collapse-all collapses every field",
  fields.every(f => collapsed[f]), JSON.stringify(collapsed));
check("collapse-all fired clusterChange exactly once",
  ccCalls === 1, "calls=" + ccCalls);
check("counter reports hidden-in-clusters",
  /in collapsed clusters/.test(p.counter()), p.counter());
check("selection cleared when its field collapsed",
  simBtn.disabled === true, "");
const collapseBtn2 = p.byClass("cluster-all")
  .find(b => b.getAttribute("data-all") === "collapse");
const expandBtn2 = p.byClass("cluster-all")
  .find(b => b.getAttribute("data-all") === "expand");
check("collapse-all disabled, expand-all enabled after collapse",
  collapseBtn2.disabled === true && expandBtn2.disabled === false,
  "");
check("focus moved to expand-all (collapse-all disabled)",
  p.doc.activeElement === expandBtn2, "");
expandBtn2.click();
p.flushRAF();
check("expand-all restores all fields",
  Object.keys(G.getCollapsedFields()).length === 0,
  JSON.stringify(G.getCollapsedFields()));
check("counter back to full",
  p.counter() === "Showing " + PROOFS.length + " of " +
    PROOFS.length + " theorems", p.counter());

/* Knockout + collapse-all interaction: simulation survives,
 * affected fields re-expand on a fresh setKnockout. */
G.setKnockout("bezout");
p.flushRAF();
G.setAllFieldsCollapsed(true);
p.flushRAF();
check("knockout survives collapse-all",
  !!G.getKnockout() && G.getKnockout().root === "bezout", "");
G.setKnockout("bezout");
p.flushRAF();
check("re-setKnockout re-expands affected fields",
  !G.getCollapsedFields()["Number theory"] &&
  !G.getCollapsedFields()["Algebra & series"],
  JSON.stringify(G.getCollapsedFields()));
G.clearKnockout();
G.setAllFieldsCollapsed(false);
p.flushRAF();

console.log("\n" + pass + " passed, " + fail + " failed");
process.exit(fail ? 1 : 0);
