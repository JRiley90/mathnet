/* MATHNET Cycle 22 live-fix — init-order harness (R27).
 *
 * Reproduces, in Node, the exact script-eval order of the
 * shipped page: the graph block (LAYOUT/NODES/EDGES +
 * graph_v2.js + graph_wiring.js) is extracted VERBATIM from
 * the generated HTML and evaluated against a minimal DOM stub
 * with document.readyState === 'loading', so graph_v2 defers
 * init to DOMContentLoaded exactly as in the browser, while
 * the wiring's trailing applyFilters() runs immediately.
 *
 * What this proves (the Cycle 22 live defects):
 *   1. The counter reads "Showing N of N theorems" immediately
 *      after script eval (pre-init) — never "Showing 0".
 *   2. After DOMContentLoaded + layout load, the counter,
 *      cluster chips and keyboard mirror are all consistent
 *      with NO user interaction, and the onClusterChange
 *      refresh callback fired.
 *   3. Cluster chips are CONNECTED to the document (the
 *      pre-init detached-container defect is gone).
 *   4. Chip/pill toggles refresh the counter immediately
 *      (Gemini Cycle 23 catch), search auto-expands a
 *      collapsed cluster, filters update chip counts.
 *   5. The deferred-layout path (zero-size stage at init)
 *      keeps the counter honest and builds connected chips
 *      once the stage gains size.
 *
 * What this cannot prove: pixel rendering, real canvas
 * rasterisation, real layout sizes, pointer hit-testing on
 * the canvas (the mirror pill button exercises the same
 * toggleField path; canvas pointer maths is pure-tested in
 * the cluster suite). No DOM exists on this VM; the parent
 * live re-test remains the rendering authority.
 *
 * Run: node cycle22-work/livefix/test_init_order.js [html]
 * Exit 0 = all assertions pass; exit 1 = named failures.
 */
"use strict";
const fs = require("fs");
const path = require("path");
const vm = require("vm");

const HTML_PATH = process.argv[2] ||
  path.join(__dirname, "..", "..", "model",
            "generated-prototype-v22.html");
const html = fs.readFileSync(HTML_PATH, "utf8");

let pass = 0, fail = 0;
function check(name, cond, detail) {
  if (cond) { pass++; console.log("PASS " + name); }
  else { fail++; console.log("FAIL " + name + " :: " + detail); }
}

/* ---------- extract shipped code verbatim ---------- */
function extractBalanced(src, marker) {
  const i = src.indexOf(marker);
  if (i < 0) throw new Error("marker not found: " + marker);
  let j = i + marker.length;
  while (src[j] === " " || src[j] === "\t") j++;
  const open = src[j];
  const close = open === "[" ? "]" : "}";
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
const proofsJson = extractBalanced(html, "var PROOFS =");
const tqJson = extractBalanced(html, "var TARGET_QUEUE =");
const gStart = html.indexOf("/* ================= GRAPH =================");
const gEnd = html.indexOf("/* ================= EXPLORE CARDS =================");
if (gStart < 0 || gEnd < 0 || gEnd <= gStart)
  throw new Error("graph block markers not found");
const graphBlock = html.slice(gStart, gEnd);
const PROOFS = JSON.parse(proofsJson);
const TARGET_QUEUE = JSON.parse(tqJson);
const N_THM = PROOFS.length;
const fields = [...new Set(PROOFS.map(p => p.field))].sort();
const ntCount = PROOFS.filter(p => p.field === "Number theory").length;
const anCount = PROOFS.filter(p => p.field === "Analysis").length;

/* ---------- minimal DOM stub ---------- */
function makeCtx() {
  const grad = { addColorStop() {} };
  const base = {
    createRadialGradient() { return grad; },
    createLinearGradient() { return grad; },
    measureText() { return { width: 0 }; },
  };
  /* Any other canvas method is a no-op; property writes land
     on the target. The harness asserts DOM/counter state,
     never pixels. */
  return new Proxy(base, {
    get(t, k) {
      if (k in t) return t[k];
      return () => {};
    },
    set(t, k, v) { t[k] = v; return true; },
  });
}
let elSeq = 0;
function makeElement(tag, doc) {
  const el = {
    _seq: elSeq++, tagName: tag.toUpperCase(), children: [],
    parentNode: null, attributes: {}, listeners: {},
    _classes: new Set(), style: {}, disabled: false,
    value: "", offsetWidth: 240, offsetHeight: 120,
    _text: "", _rect: { width: 0, height: 0, left: 0, top: 0 },
    width: 0, height: 0,
  };
  Object.defineProperty(el, "className", {
    get() { return [...el._classes].join(" "); },
    set(v) { el._classes = new Set(String(v).split(/\s+/).filter(Boolean)); },
  });
  el.classList = {
    add(c) { el._classes.add(c); },
    remove(c) { el._classes.delete(c); },
    contains(c) { return el._classes.has(c); },
    toggle(c, force) {
      const on = force === undefined ? !el._classes.has(c) : !!force;
      if (on) el._classes.add(c); else el._classes.delete(c);
      return on;
    },
  };
  Object.defineProperty(el, "textContent", {
    get() {
      return el._text + el.children.map(
        c => (c && c.textContent) || "").join("");
    },
    set(v) { el._text = String(v); el.children = []; },
  });
  Object.defineProperty(el, "innerHTML", {
    get() { return el._html || ""; },
    set(v) {
      el._html = String(v);
      if (v === "") { el.children = []; el._text = ""; }
    },
  });
  Object.defineProperty(el, "isConnected", {
    get() {
      let n = el;
      while (n) { if (n === doc.documentElement) return true;
                  n = n.parentNode; }
      return false;
    },
  });
  Object.defineProperty(el, "nextSibling", {
    get() {
      if (!el.parentNode) return null;
      const sibs = el.parentNode.children;
      const i = sibs.indexOf(el);
      return i >= 0 && i + 1 < sibs.length ? sibs[i + 1] : null;
    },
  });
  el.setAttribute = (k, v) => { el.attributes[k] = String(v); };
  el.getAttribute = k => (k in el.attributes ? el.attributes[k] : null);
  el.appendChild = child => {
    if (child.parentNode) {
      const i = child.parentNode.children.indexOf(child);
      if (i >= 0) child.parentNode.children.splice(i, 1);
    }
    child.parentNode = el; el.children.push(child); return child;
  };
  el.insertBefore = (child, ref) => {
    if (child.parentNode) {
      const i = child.parentNode.children.indexOf(child);
      if (i >= 0) child.parentNode.children.splice(i, 1);
    }
    child.parentNode = el;
    const i = ref ? el.children.indexOf(ref) : -1;
    if (i >= 0) el.children.splice(i, 0, child);
    else el.children.push(child);
    return child;
  };
  el.addEventListener = (t, fn) => {
    (el.listeners[t] = el.listeners[t] || []).push(fn);
  };
  el.dispatch = (t, ev) => {
    (el.listeners[t] || []).slice().forEach(fn => fn(ev || {}));
  };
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

/* ---------- page builder ---------- */
function buildPage(opts) {
  const narrow = !!opts.narrow;
  const stageRect = opts.stageRect;
  let clock = 0;
  const rafQueue = new Map();
  let rafSeq = 0;
  const roCallbacks = [];
  const docListeners = {};
  const doc = {
    readyState: "loading", hidden: false, activeElement: null,
    _ctx: makeCtx(),
  };
  doc.documentElement = makeElement("html", doc);
  const body = makeElement("body", doc);
  doc.documentElement.appendChild(body);
  doc.body = body;
  doc.createElement = tag => makeElement(tag, doc);
  doc.createTextNode = t => ({ nodeType: 3, textContent: String(t),
                                parentNode: null, children: [] });
  doc.getElementById = id => findById(doc.documentElement, id);
  doc.addEventListener = (t, fn) => {
    (docListeners[t] = docListeners[t] || []).push(fn);
  };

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
    const s = el("select", id, toolbar); s.value = "all";
  });
  el("button", "zoom-in", toolbar);
  el("button", "zoom-out", toolbar);
  el("button", "zoom-reset", toolbar);
  const pinBtn = el("button", "pin-tree", toolbar);
  pinBtn.disabled = true;
  el("span", "graph-count", toolbar, "graph-count");
  const search = el("input", "graph-search", toolbar);
  search.value = "";
  el("button", "chain-clear", toolbar);
  const banner = el("div", "chain-banner", wrap, "hidden");
  el("span", "chain-banner-text", banner);
  const stage = el("div", "graph-stage", wrap, "graph-stage");
  stage._rect = { width: stageRect.w, height: stageRect.h,
                  left: 0, top: 0 };
  el("canvas", "graph-canvas", stage);
  el("div", "graph-mirror", stage, "sr-only");
  el("div", "graph-preview", wrap, "hidden");
  el("span", "npv-title", wrap);
  el("span", "npv-plain", wrap);
  el("span", "npv-count", wrap);
  el("div", "pin-path", wrap);
  el("div", "graph-legend", wrap, "graph-legend");
  el("div", "inspector", wrap);
  const edgeInfo = el("div", "edge-info", wrap, "hidden");
  el("div", "ei-title", edgeInfo);
  el("div", "ei-rel", edgeInfo);
  el("div", "ei-src", edgeInfo);

  const qe = require(path.join(__dirname, "..", "..", "model",
                               "query_engine.js"));
  const sandbox = {
    console, document: doc,
    PROOFS, TARGET_QUEUE,
    renderInspector() {},
    escHTML(s) {
      return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;")
        .replace(/>/g, "&gt;").replace(/"/g, "&quot;");
    },
    setHash() {}, openDetail() {},
    searchTheorems: qe.searchTheorems,
    firstVisibleHit: qe.firstVisibleHit,
    matchMedia(q) {
      /* Theme Increment: reduced-motion is ON in this
         harness. It asserts init-order DOM/counter state,
         never animation; RM is a supported environment
         and stops the atmosphere rAF loop deterministically
         (flushRAF's spin guard stays meaningful). */
      return { matches: /prefers-reduced-motion/.test(q) ||
                 (narrow && /max-width: 860px/.test(q)),
               addEventListener() {} };
    },
    requestAnimationFrame(cb) {
      const id = ++rafSeq; rafQueue.set(id, cb); return id;
    },
    cancelAnimationFrame(id) { rafQueue.delete(id); },
    devicePixelRatio: 1,
    performance: { now: () => clock },
    getComputedStyle: () => ({ getPropertyValue: () => "" }),
    ResizeObserver: class {
      constructor(cb) { roCallbacks.push(cb); }
      observe() {}
    },
    addEventListener() {},
  };
  sandbox.window = sandbox;
  vm.createContext(sandbox);

  function flushRAF() {
    let frames = 0;
    while (rafQueue.size && frames < 500) {
      const cbs = [...rafQueue.values()];
      rafQueue.clear();
      clock += 16;
      cbs.forEach(cb => cb(clock));
      frames++;
    }
    if (rafQueue.size)
      throw new Error("rAF queue never drained (spin?)");
  }
  function fireDOMContentLoaded() {
    doc.readyState = "interactive";
    (docListeners["DOMContentLoaded"] || []).slice()
      .forEach(fn => fn({}));
    doc.readyState = "complete";
    flushRAF();
  }
  function fireResizeObserver() {
    roCallbacks.slice().forEach(cb => cb([]));
    flushRAF();
  }
  function counter() {
    const c = doc.getElementById("graph-count");
    return c ? c.textContent : "(missing)";
  }
  function chips() {
    // Field chips only: Cycle 23 added Collapse all / Expand
    // all buttons sharing the .cluster-chip class but carrying
    // data-all instead of data-field (and no count span).
    const out = [];
    walk(doc.documentElement, e => {
      if (e._classes && e._classes.has("cluster-chip") &&
          e.getAttribute("data-field")) out.push(e);
    });
    return out;
  }
  function chipFor(field) {
    return chips().find(c => c.getAttribute("data-field") === field);
  }
  function mirrorButtons() {
    const m = doc.getElementById("graph-mirror");
    return m ? m.children.filter(
      c => c._classes && c._classes.has("graph-mirror-btn")) : [];
  }
  return { sandbox, doc, stage, flushRAF, fireDOMContentLoaded,
           fireResizeObserver, counter, chips, chipFor,
           mirrorButtons,
           evalGraph() { vm.runInContext(graphBlock, sandbox); } };
}

const FULL = "Showing " + N_THM + " of " + N_THM + " theorems";

/* ---------- Scenario A: desktop, stage sized at init ---------- */
(function scenarioA() {
  const p = buildPage({ narrow: false,
                        stageRect: { w: 1200, h: 800 } });
  p.evalGraph();
  check("A1 counter correct pre-init (no 'Showing 0')",
        p.counter() === FULL, "counter=" + p.counter());
  let calls = 0;
  const orig = p.sandbox.onClusterChange;
  check("A1b wiring defines onClusterChange",
        typeof orig === "function", typeof orig);
  p.sandbox.onClusterChange = () => { calls++; orig(); };
  p.fireDOMContentLoaded();
  check("A2 onClusterChange fired on layout load", calls >= 1,
        "calls=" + calls);
  check("A2 counter correct after init, no interaction",
        p.counter() === FULL, "counter=" + p.counter());
  const clustersEl = p.doc.getElementById("graph-clusters");
  check("A3 clusters container connected to document",
        !!clustersEl && clustersEl.isConnected,
        clustersEl ? "disconnected" : "absent");
  const chips = p.chips();
  check("A3 one chip per field", chips.length === fields.length,
        "chips=" + chips.length + " fields=" + fields.length);
  let sum = 0, allExpanded = true;
  chips.forEach(c => {
    const name = c.children.find(
      x => x._classes && x._classes.has("cluster-chip-name"));
    const m = name && /· (\d+)$/.exec(name.textContent);
    sum += m ? parseInt(m[1], 10) : -999;
    if (c.getAttribute("aria-pressed") !== "false")
      allExpanded = false;
  });
  check("A3 chip counts sum to theorem total", sum === N_THM,
        "sum=" + sum);
  check("A3 all chips expanded by default", allExpanded, "");
  const mirror = p.mirrorButtons();
  const nConcepts = p.sandbox.CONCEPTS.length;
  check("A4 mirror lists every node after init",
        mirror.length === N_THM + nConcepts,
        "mirror=" + mirror.length);

  /* collapse Number theory via its chip */
  const before = calls;
  const ntChip = p.chipFor("Number theory");
  check("A5 Number theory chip exists to click", !!ntChip,
        "chip absent (container disconnected?)");
  if (ntChip) ntChip.click();
  p.flushRAF();
  check("A5 chip toggle fires onClusterChange", calls > before,
        "calls " + before + " -> " + calls);
  check("A5 counter refreshes immediately on chip toggle",
        p.counter() === "Showing " + (N_THM - ntCount) + " of " +
          N_THM + " theorems (" + ntCount +
          " in collapsed clusters)",
        "counter=" + p.counter());
  check("A5 chip pressed state",
        !!p.chipFor("Number theory") &&
        p.chipFor("Number theory").getAttribute("aria-pressed")
          === "true", "");
  const mirror2 = p.mirrorButtons();
  const pills = mirror2.filter(
    b => b._classes.has("graph-mirror-pill"));
  check("A5 mirror swaps collapsed theorems for one pill",
        mirror2.length === N_THM - ntCount + nConcepts + 1 &&
        pills.length === 1 &&
        pills[0].getAttribute("data-field") === "Number theory",
        "mirror=" + mirror2.length + " pills=" + pills.length);

  /* search auto-expands the collapsed cluster */
  const search = p.doc.getElementById("graph-search");
  search.value = "Bézout";
  search.dispatch("input", {});
  p.flushRAF();
  check("A6 search auto-expands collapsed cluster",
        !!p.chipFor("Number theory") &&
        p.chipFor("Number theory").getAttribute("aria-pressed")
          === "false", "");
  check("A6 counter shows search state",
        p.counter().includes("matching “Bézout”"),
        "counter=" + p.counter());
  check("A6 mirror contains the hit",
        p.mirrorButtons().some(
          b => b.getAttribute("data-node") === "bezout"), "");
  search.value = "";
  search.dispatch("input", {});
  p.flushRAF();
  check("A6 clearing search restores full counter",
        p.counter() === FULL, "counter=" + p.counter());

  /* filter updates counter + chip counts */
  const ff = p.doc.getElementById("filter-field");
  ff.value = "Analysis";
  ff.dispatch("change", {});
  p.flushRAF();
  check("A7 filter counter",
        p.counter() === "Showing " + anCount + " of " + N_THM +
          " theorems", "counter=" + p.counter());
  const anChip = p.chipFor("Analysis");
  const anName = anChip && anChip.children.find(
    x => x._classes && x._classes.has("cluster-chip-name"));
  check("A7 chip visible-count follows filter",
        !!anName && anName.textContent.endsWith("· " + anCount),
        anName ? anName.textContent : "chip absent");
  ff.value = "all";
  ff.dispatch("change", {});
  p.flushRAF();
  check("A7 clearing filter restores counter",
        p.counter() === FULL, "counter=" + p.counter());

  /* mirror pill click expands again */
  const ntChip2 = p.chipFor("Number theory");
  if (ntChip2) ntChip2.click();
  p.flushRAF();
  const pill = p.mirrorButtons().find(
    b => b._classes.has("graph-mirror-pill"));
  check("A8 pill present before expand", !!pill, "");
  if (pill) pill.click();
  p.flushRAF();
  check("A8 pill click expands + counter refreshes",
        p.counter() === FULL &&
        !!p.chipFor("Number theory") &&
        p.chipFor("Number theory").getAttribute("aria-pressed")
          === "false",
        "counter=" + p.counter());
})();

/* ---------- Scenario B: deferred layout (zero-size stage) ---- */
(function scenarioB() {
  const p = buildPage({ narrow: false,
                        stageRect: { w: 0, h: 0 } });
  p.evalGraph();
  check("B1 counter honest pre-init with hidden stage",
        p.counter() === FULL, "counter=" + p.counter());
  let calls = 0;
  const orig = p.sandbox.onClusterChange;
  p.sandbox.onClusterChange = () => { calls++; orig(); };
  p.fireDOMContentLoaded();
  check("B2 counter honest while layout deferred",
        p.counter() === FULL, "counter=" + p.counter());
  check("B2 no connected chips while stage has no size",
        p.chips().length === 0, "chips=" + p.chips().length);
  p.stage._rect = { width: 1200, height: 800, left: 0, top: 0 };
  p.fireResizeObserver();
  check("B3 layout completion fires onClusterChange",
        calls >= 1, "calls=" + calls);
  const clustersEl = p.doc.getElementById("graph-clusters");
  check("B3 chips connected after stage gains size",
        !!clustersEl && clustersEl.isConnected &&
        p.chips().length === fields.length,
        "chips=" + p.chips().length);
  check("B3 counter + mirror consistent after deferred layout",
        p.counter() === FULL &&
        p.mirrorButtons().length ===
          N_THM + p.sandbox.CONCEPTS.length,
        "counter=" + p.counter());
})();

/* ---------- Scenario C: narrow layout ---------- */
(function scenarioC() {
  const p = buildPage({ narrow: true,
                        stageRect: { w: 390, h: 700 } });
  p.evalGraph();
  check("C1 narrow counter correct pre-init",
        p.counter() === FULL, "counter=" + p.counter());
  p.fireDOMContentLoaded();
  check("C2 narrow counter + chips after init",
        p.counter() === FULL &&
        p.chips().length === fields.length,
        "counter=" + p.counter() + " chips=" + p.chips().length);
  const ntChipC = p.chipFor("Number theory");
  if (ntChipC) ntChipC.click();
  p.flushRAF();
  check("C3 narrow collapse refreshes counter",
        p.counter() === "Showing " + (N_THM - ntCount) + " of " +
          N_THM + " theorems (" + ntCount +
          " in collapsed clusters)",
        "counter=" + p.counter());
})();

console.log("\nRESULT: " + pass + " passed, " + fail + " failed");
process.exit(fail ? 1 : 0);
