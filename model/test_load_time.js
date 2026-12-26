/* MATHNET R35 — load-time execution guard (Cycle 24 Theme
 * live-check fix pass).
 *
 * The v28 live check failed on a script-order regression
 * (renderCards() ran before LAYER_META was assigned) that
 * every static guard missed because none of them executed
 * the page. This harness executes the shipped page for
 * real: it extracts every <script> block from the
 * generated HTML verbatim, builds a DOM from the shipped
 * markup, and evaluates the scripts in browser order
 * (readyState 'loading' -> DOMContentLoaded -> load)
 * against a dependency-free DOM stub in Node's vm.
 *
 * Assertions: zero pageerrors/console errors on load;
 * Explore renders one card per PROOFS entry, each with a
 * real 6-pip evidence meter (L3 lean pips counted against
 * PROOFS data); the counter text is exact; every tab
 * switches views; the theme toggle flips data-theme and
 * persists it; the three wow actions complete (landmark
 * inspector on the evidence tab, Bézout knockout banner,
 * beginner detail page); wow dismissal persists across a
 * reload; the Matrix atmosphere loop stops when the stage
 * is deferred and resumes on return (canvas draw calls
 * counted, rAF queue observed).
 *
 * Honest limit: the DOM stub asserts state and wiring,
 * never pixels — canvas rasterisation, real layout sizes
 * and pointer hit-testing remain the live check's job.
 *
 * Run: node model/test_load_time.js <html> <expectedProofs>
 * Exit 0 = all assertions pass; exit 1 = named failures.
 */
"use strict";
const fs = require("fs");
const path = require("path");
const vm = require("vm");
const os = require("os");
/* LOADMAX (RSI-39 perf attribution): sample the
 * machine's 1-minute load average throughout the
 * measurement window; the maximum proves whether
 * the window was quiet (load1max < cores). A
 * step-start stamp cannot prove in-window quiet. */
let loadMax1 = 0;
function sampleLoad() {
  try {
    const l = os.loadavg()[0];
    if (l > loadMax1) loadMax1 = l;
  } catch (e) { /* load unavailable: stays 0 */ }
}
sampleLoad();

const HTML_PATH = process.argv[2];
const EXPECTED = parseInt(process.argv[3] || "0", 10);
if (!HTML_PATH || !EXPECTED) {
  console.log("FAIL harness-args :: usage: test_load_time.js <html> <expectedProofs>");
  process.exit(1);
}
const html = fs.readFileSync(HTML_PATH, "utf8");

let pass = 0, fail = 0;
function check(name, cond, detail) {
  if (cond) { pass++; console.log("PASS " + name); }
  else { fail++; console.log("FAIL " + name + " :: " + detail); }
}

/* ================= tiny HTML parser ================= */
const VOID = new Set(["area", "base", "br", "col", "embed", "hr",
  "img", "input", "link", "meta", "source", "track", "wbr"]);
function decodeEntities(s) {
  if (!String(s).includes("&")) return String(s);
  return String(s)
    .replace(/&#x([0-9a-fA-F]+);/g, (_, h) => String.fromCodePoint(parseInt(h, 16)))
    .replace(/&#(\d+);/g, (_, d) => String.fromCodePoint(parseInt(d, 10)))
    .replace(/&quot;/g, '"').replace(/&#39;|&apos;/g, "'")
    .replace(/&lt;/g, "<").replace(/&gt;/g, ">")
    .replace(/&nbsp;/g, "\u00A0").replace(/&amp;/g, "&");
}
function parseAttrs(str) {
  const attrs = {};
  const re = /([^\s=\/>]+)(?:\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s>]+)))?/g;
  let m;
  while ((m = re.exec(str))) {
    const v = m[2] !== undefined ? m[2] : (m[3] !== undefined ? m[3] : (m[4] !== undefined ? m[4] : ""));
    attrs[m[1].toLowerCase()] = decodeEntities(v);
  }
  return attrs;
}
function parseFragment(doc, src, root) {
  const tokenRe = /<!--[\s\S]*?-->|<[^>]+>|[^<]+/g;
  const stack = [root];
  let m;
  while ((m = tokenRe.exec(src))) {
    const tok = m[0];
    if (tok.startsWith("<!--")) continue;
    if (tok[0] !== "<") {
      const t = doc.createTextNode(decodeEntities(tok));
      stack[stack.length - 1].appendChild(t);
      continue;
    }
    const tm = /^<\s*(\/?)\s*([a-zA-Z][\w:-]*)([\s\S]*?)(\/?)>$/.exec(tok);
    if (!tm) continue;
    const closing = tm[1] === "/";
    const tag = tm[2].toLowerCase();
    const selfClose = tm[4] === "/" || VOID.has(tag);
    if (closing) {
      for (let i = stack.length - 1; i > 0; i--) {
        if (stack[i].tagName === tag.toUpperCase()) { stack.length = i; break; }
      }
      continue;
    }
    const el = doc.createElement(tag);
    const attrs = parseAttrs(tm[3] || "");
    for (const k of Object.keys(attrs)) el.setAttribute(k, attrs[k]);
    stack[stack.length - 1].appendChild(el);
    if (!selfClose) stack.push(el);
  }
  return root;
}

/* ================= selector engine ================= */
function parseCompound(s) {
  const c = { tag: null, id: null, classes: [], attrs: [] };
  const re = /([a-zA-Z][\w-]*)|#([\w-]+)|\.([\w-]+)|\[([^\]=^*$~|]+)(?:([~|^$*]?=)"([^"]*)")?\]/g;
  let m, consumed = "";
  while ((m = re.exec(s))) {
    consumed += m[0];
    if (m[1]) c.tag = m[1].toUpperCase();
    else if (m[2]) c.id = m[2];
    else if (m[3]) c.classes.push(m[3]);
    else if (m[4]) c.attrs.push({ name: m[4].trim().toLowerCase(), op: m[5] || null, val: m[6] || "" });
  }
  return consumed === s ? c : null;
}
function matchCompound(el, c) {
  if (!el || el.nodeType !== 1) return false;
  if (c.tag && el.tagName !== c.tag) return false;
  if (c.id && el.getAttribute("id") !== c.id) return false;
  for (const cl of c.classes) if (!el.classList.contains(cl)) return false;
  for (const a of c.attrs) {
    const v = el.getAttribute(a.name);
    if (v === null) return false;
    if (a.op === "=" && v !== a.val) return false;
    if (a.op === "^=" && !v.startsWith(a.val)) return false;
    if (a.op === "$=" && !v.endsWith(a.val)) return false;
    if (a.op === "*=" && !v.includes(a.val)) return false;
    if (a.op === "~=" && !v.split(/\s+/).includes(a.val)) return false;
    if (a.op === "|=" && v !== a.val && !v.startsWith(a.val + "-")) return false;
  }
  return true;
}
function parseSelector(sel) {
  return sel.split(",").map(group => {
    const parts = [];
    let combinator = "descendant";
    for (const piece of group.trim().split(/\s+/)) {
      if (piece === ">") { combinator = "child"; continue; }
      if (!piece) continue;
      // handle "a>b" without spaces
      const sub = piece.split(">");
      sub.forEach((sp, i) => {
        if (!sp) return;
        parts.push({ compound: parseCompound(sp), combinator: i > 0 ? "child" : combinator });
        combinator = "descendant";
      });
    }
    return parts;
  }).filter(g => g.length && g.every(p => p.compound));
}
function descendants(el, out) {
  for (const ch of el.childNodes) {
    if (ch.nodeType === 1) { out.push(ch); descendants(ch, out); }
  }
  return out;
}
const _selCache = new Map();
function queryAll(root, sel) {
  let groups = _selCache.get(sel);
  if (!groups) { groups = parseSelector(sel); _selCache.set(sel, groups); }
  const all = descendants(root, []);
  const out = [];
  // Fast path: single compound selector (the common
  // case) matches directly without chain walking.
  if (groups.length === 1 && groups[0].length === 1) {
    const c = groups[0][0].compound;
    for (const el of all) if (matchCompound(el, c)) out.push(el);
    return out;
  }
  for (const el of all) {
    for (const parts of groups) {
      if (matchChain(el, parts, root)) { out.push(el); break; }
    }
  }
  return out;
}
function matchChain(el, parts, root) {
  let idx = parts.length - 1;
  if (!matchCompound(el, parts[idx].compound)) return false;
  let cur = el;
  while (idx > 0) {
    const comb = parts[idx].combinator;
    idx--;
    if (comb === "child") {
      cur = cur.parentNode;
      if (!cur || cur === root.parentNode || !matchCompound(cur, parts[idx].compound)) return false;
    } else {
      let anc = cur.parentNode, found = null;
      while (anc && anc !== root.parentNode) {
        if (matchCompound(anc, parts[idx].compound)) { found = anc; break; }
        if (anc === root) break;
        anc = anc.parentNode;
      }
      if (!found) return false;
      cur = found;
    }
  }
  return true;
}

/* ================= DOM stub ================= */
function makeCtx(canvas, counters) {
  const grad = { addColorStop() {} };
  const base = {
    canvas,
    measureText(t) {
      const fs = parseFloat((String(base.font || "").match(/([\d.]+)px/) || [])[1]) || 11;
      return { width: String(t).length * fs * 0.64 };
    },
    createLinearGradient() { return grad; },
    createRadialGradient() { return grad; },
    createPattern() { return {}; },
    getImageData(x, y, w, h) { return { data: new Uint8ClampedArray(Math.max(0, w * h * 4)), width: w, height: h }; },
  };
  return new Proxy(base, {
    get(t, k) {
      if (k in t) return t[k];
      return function () { counters.calls++; counters[k] = (counters[k] || 0) + 1; };
    },
    set(t, k, v) { t[k] = v; return true; },
  });
}
let elSeq = 0;
function makeElement(doc, tag) {
  const el = {
    _seq: elSeq++, nodeType: 1, tagName: String(tag).toUpperCase(),
    childNodes: [], parentNode: null, attributes: {}, listeners: {},
    _classes: new Set(), style: {}, disabled: false, hidden: false,
    checked: false, _value: undefined, _html: null,
    offsetWidth: 240, offsetHeight: 120, width: 0, height: 0,
    _rect: { width: 800, height: 400, left: 0, top: 0, right: 800, bottom: 400, x: 0, y: 0 },
    _ctx: null, ownerDocument: doc,
  };
  el.style.setProperty = function (k, v) { el.style[k] = v; };
  el.style.removeProperty = function (k) { delete el.style[k]; };
  el.style.getPropertyValue = function (k) { return el.style[k] || ""; };
  Object.defineProperty(el, "children", {
    get() { return el.childNodes.filter(n => n.nodeType === 1); },
  });
  Object.defineProperty(el, "className", {
    get() { return [...el._classes].join(" "); },
    set(v) {
      el._classes = new Set(String(v).split(/\s+/).filter(Boolean));
      el.attributes["class"] = String(v);
    },
  });
  el.classList = {
    add(...cs) { cs.forEach(c => el._classes.add(c)); el.attributes["class"] = [...el._classes].join(" "); },
    remove(...cs) { cs.forEach(c => el._classes.delete(c)); el.attributes["class"] = [...el._classes].join(" "); },
    contains(c) { return el._classes.has(c); },
    toggle(c, force) {
      const on = force === undefined ? !el._classes.has(c) : !!force;
      if (on) el._classes.add(c); else el._classes.delete(c);
      el.attributes["class"] = [...el._classes].join(" ");
      return on;
    },
  };
  Object.defineProperty(el, "textContent", {
    get() {
      let s = "";
      for (const n of el.childNodes) s += n.nodeType === 3 ? n.text : n.textContent;
      return s;
    },
    set(v) { el.childNodes = []; el._html = null; if (v !== "") el.appendChild(doc.createTextNode(String(v))); },
  });
  Object.defineProperty(el, "innerHTML", {
    get() { return el._html !== null ? el._html : el.childNodes.map(serializeNode).join(""); },
    set(v) {
      el._html = String(v);
      el.childNodes = [];
      if (el._html) parseFragment(doc, el._html, el);
    },
  });
  Object.defineProperty(el, "isConnected", {
    get() { let n = el; while (n) { if (n === doc.documentElement) return true; n = n.parentNode; } return false; },
  });
  Object.defineProperty(el, "nextSibling", {
    get() {
      if (!el.parentNode) return null;
      const s = el.parentNode.childNodes; const i = s.indexOf(el);
      return i >= 0 && i + 1 < s.length ? s[i + 1] : null;
    },
  });
  Object.defineProperty(el, "firstChild", { get() { return el.childNodes[0] || null; } });
  Object.defineProperty(el, "value", {
    get() {
      if (el._value !== undefined) return el._value;
      if (el.tagName === "SELECT") {
        const opts = el.children.filter(c => c.tagName === "OPTION");
        const sel = opts.find(o => o.getAttribute("selected") !== null) || opts[0];
        return sel ? (sel.getAttribute("value") !== null ? sel.getAttribute("value") : sel.textContent) : "";
      }
      return el.getAttribute("value") || "";
    },
    set(v) { el._value = String(v); },
  });
  Object.defineProperty(el, "options", {
    get() { return el.children.filter(c => c.tagName === "OPTION"); },
  });
  Object.defineProperty(el, "selectedIndex", {
    get() {
      const opts = el.options;
      const v = el.value;
      const i = opts.findIndex(o =>
        (o.getAttribute("value") !== null ? o.getAttribute("value") : o.textContent) === v);
      return i >= 0 ? i : 0;
    },
    set(i) {
      const opts = el.options;
      if (opts[i]) el._value = opts[i].getAttribute("value") !== null
        ? opts[i].getAttribute("value") : opts[i].textContent;
    },
  });
  Object.defineProperty(el, "id", {
    get() { return el.getAttribute("id") || ""; },
    set(v) { el.setAttribute("id", v); },
  });
  el.dataset = new Proxy({}, {
    get(_, k) {
      const name = "data-" + String(k).replace(/[A-Z]/g, c => "-" + c.toLowerCase());
      const v = el.getAttribute(name); return v === null ? undefined : v;
    },
    set(_, k, v) {
      const name = "data-" + String(k).replace(/[A-Z]/g, c => "-" + c.toLowerCase());
      el.setAttribute(name, v); return true;
    },
  });
  el.setAttribute = (k, v) => {
    k = String(k).toLowerCase(); el.attributes[k] = String(v);
    if (k === "class") el._classes = new Set(String(v).split(/\s+/).filter(Boolean));
    if (k === "hidden") el.hidden = true;
    if (k === "checked") el.checked = true;
    doc._notifyAttr(el, k);
  };
  el.getAttribute = k => {
    k = String(k).toLowerCase();
    return k in el.attributes ? el.attributes[k] : null;
  };
  el.removeAttribute = k => {
    k = String(k).toLowerCase(); delete el.attributes[k];
    if (k === "hidden") el.hidden = false;
    if (k === "checked") el.checked = false;
  };
  el.hasAttribute = k => String(k).toLowerCase() in el.attributes;
  el.appendChild = child => {
    if (child.parentNode) child.parentNode.removeChild(child);
    child.parentNode = el; el.childNodes.push(child); return child;
  };
  el.insertBefore = (child, ref) => {
    if (child.parentNode) child.parentNode.removeChild(child);
    child.parentNode = el;
    const i = ref ? el.childNodes.indexOf(ref) : -1;
    if (i >= 0) el.childNodes.splice(i, 0, child); else el.childNodes.push(child);
    return child;
  };
  el.removeChild = child => {
    const i = el.childNodes.indexOf(child);
    if (i >= 0) el.childNodes.splice(i, 1);
    child.parentNode = null; return child;
  };
  el.replaceChild = (nw, old) => { el.insertBefore(nw, old); el.removeChild(old); return old; };
  el.append = (...nodes) => { nodes.forEach(n => el.appendChild(typeof n === "string" ? doc.createTextNode(n) : n)); };
  el.remove = () => { if (el.parentNode) el.parentNode.removeChild(el); };
  el.contains = other => { let n = other; while (n) { if (n === el) return true; n = n.parentNode; } return false; };
  el.addEventListener = (t, fn) => { (el.listeners[t] = el.listeners[t] || []).push(fn); };
  el.removeEventListener = (t, fn) => {
    const a = el.listeners[t] || []; const i = a.indexOf(fn); if (i >= 0) a.splice(i, 1);
  };
  el.dispatchEvent = ev => doc._dispatch(el, ev);
  el.click = () => doc._dispatch(el, { type: "click" });
  el.focus = () => { doc.activeElement = el; doc._dispatch(el, { type: "focus" }); };
  el.blur = () => { doc._dispatch(el, { type: "blur" }); };
  el.select = () => {};
  el.setSelectionRange = () => {};
  el.scrollIntoView = () => {
    el._scrolledIntoView = (el._scrolledIntoView || 0) + 1;
  };
  el.scrollTo = () => {};
  el.setPointerCapture = () => {};
  el.releasePointerCapture = () => {};
  el.getBoundingClientRect = () => el._rect;
  el.querySelectorAll = sel => queryAll(el, sel);
  el.querySelector = sel => queryAll(el, sel)[0] || null;
  el.matches = sel => parseSelector(sel).some(parts => matchChain(el, parts, doc.documentElement));
  el.closest = sel => {
    let n = el;
    while (n && n.nodeType === 1) { if (el.matches.call(n, sel)) return n; n = n.parentNode; }
    return null;
  };
  if (el.tagName === "CANVAS") {
    el.getContext = () => {
      if (!el._ctx) el._ctx = makeCtx(el, doc._ctxCounters);
      return el._ctx;
    };
    el.toDataURL = () => "data:image/png;base64,";
  }
  return el;
}
function serializeNode(n) {
  if (n.nodeType === 3) return n.text;
  const attrs = Object.keys(n.attributes).map(k => ` ${k}="${n.attributes[k]}"`).join("");
  return `<${n.tagName.toLowerCase()}${attrs}>` + n.childNodes.map(serializeNode).join("") + `</${n.tagName.toLowerCase()}>`;
}
function makeDocument() {
  const doc = {
    nodeType: 9, readyState: "loading", hidden: false, activeElement: null,
    listeners: {}, _ctxCounters: { calls: 0 }, _moInstances: [],
    _dispatch(target, ev) {
      ev = ev || {};
      ev.type = ev.type || "click";
      ev.target = ev.target || target;
      ev.preventDefault = ev.preventDefault || function () { ev.defaultPrevented = true; };
      ev.stopPropagation = ev.stopPropagation || function () { ev._stopped = true; };
      ev.stopImmediatePropagation = ev.stopImmediatePropagation || function () { ev._stopped = true; };
      let node = target;
      const path = [];
      while (node) { path.push(node); node = node.parentNode; }
      // A real event path contains the document once; when
      // the target IS the document (DOMContentLoaded), the
      // loop above already pushed it — pushing again would
      // double-fire every document listener (fix pass 2:
      // double-wired graph init toggled Move mode twice).
      if (path[path.length - 1] !== doc) path.push(doc);
      for (const n of path) {
        ev.currentTarget = n;
        const fns = (n.listeners && n.listeners[ev.type]) || [];
        for (const fn of fns.slice()) {
          try { fn.call(n, ev); } catch (e) { doc._pageerrors.push(ev.type + " handler: " + (e && e.message) + " @ " + String(e && e.stack || "").split("\n")[1]); }
        }
        if (ev._stopped) break;
      }
      return !ev.defaultPrevented;
    },
    _notifyAttr(el, name) {
      for (const mo of doc._moInstances) {
        if (mo._targets.has(el)) {
          try { mo._cb([{ type: "attributes", attributeName: name, target: el }], mo); }
          catch (e) { doc._pageerrors.push("MutationObserver: " + (e && e.message)); }
        }
      }
    },
    _pageerrors: [],
  };
  doc.createElement = tag => makeElement(doc, tag);
  doc.createElementNS = (ns, tag) => makeElement(doc, tag);
  doc.createTextNode = text => ({ nodeType: 3, text: String(text), parentNode: null });
  doc.documentElement = makeElement(doc, "html");
  doc.head = makeElement(doc, "head");
  doc.body = makeElement(doc, "body");
  doc.documentElement.appendChild(doc.head);
  doc.documentElement.appendChild(doc.body);
  doc.getElementById = id => {
    const all = descendants(doc.documentElement, []);
    return all.find(e => e.getAttribute("id") === id) || null;
  };
  doc.querySelectorAll = sel => queryAll(doc.documentElement, sel);
  doc.querySelector = sel => queryAll(doc.documentElement, sel)[0] || null;
  doc.addEventListener = (t, fn) => { (doc.listeners[t] = doc.listeners[t] || []).push(fn); };
  doc.removeEventListener = (t, fn) => {
    const a = doc.listeners[t] || []; const i = a.indexOf(fn); if (i >= 0) a.splice(i, 1);
  };
  doc.dispatchEvent = ev => doc._dispatch(doc, ev);
  doc.execCommand = () => true;
  doc.createDocumentFragment = () => {
    const f = makeElement(doc, "fragment"); f.nodeType = 11; return f;
  };
  return doc;
}

/* ================= page loader ================= */
function extractScripts(src) {
  const out = [];
  const re = /<script>([\s\S]*?)<\/script>/g;
  let m;
  while ((m = re.exec(src))) out.push(m[1]);
  return out;
}
function loadPage(storageMap, initialHash, htmlOverride, fetchOverride) {
  const perf = {};
  const t0 = Date.now();
  const doc = makeDocument();
  const pageHtml = htmlOverride || html;
  // U1: inert JSON islands are stripped from the markup
  // parse (their payload text must never become DOM) and
  // re-injected as script elements carrying the raw JSON
  // text, exactly as a browser exposes them.
  const islands = [];
  const islandRe = /<script type="application\/json" id="(data-[^"]+)">([\s\S]*?)<\/script>/g;
  let im;
  while ((im = islandRe.exec(pageHtml))) islands.push({ id: im[1], text: im[2] });
  const markup = pageHtml
    .replace(/<script>[\s\S]*?<\/script>/g, "")
    .replace(/<script type="application\/json" id="data-[^"]+">[\s\S]*?<\/script>/g, "")
    .replace(/<style[\s\S]*?<\/style>/g, "");
  parseFragment(doc, markup, doc.documentElement);
  // Re-parent: parser built its own html/head/body under documentElement; normalise.
  const parsedHtml = doc.documentElement.children.find(e => e.tagName === "HTML");
  if (parsedHtml) {
    const body = parsedHtml.children.find(e => e.tagName === "BODY");
    const head = parsedHtml.children.find(e => e.tagName === "HEAD");
    if (body) { doc.body = body; }
    if (head) { doc.head = head; }
    for (const k of Object.keys(parsedHtml.attributes)) doc.documentElement.setAttribute(k, parsedHtml.attributes[k]);
    // move parsed html children up so documentElement is the root html element
    doc.documentElement.childNodes = [];
    for (const ch of parsedHtml.childNodes.slice()) doc.documentElement.appendChild(ch);
  }
  for (const isl of islands) {
    const el = doc.createElement("script");
    el.setAttribute("type", "application/json");
    el.setAttribute("id", isl.id);
    el.textContent = isl.text;
    doc.body.appendChild(el);
  }
  perf.parseMs = Date.now() - t0;
  sampleLoad();
  const stage = doc.getElementById("graph-stage");
  if (stage) stage._rect = { width: 1000, height: 600, left: 0, top: 0, right: 1000, bottom: 600, x: 0, y: 0 };

  const clipboardWrites = [];
  const fetchCalls = [];
  let clock = 0;
  let rafSeq = 0;
  const rafQueue = new Map();
  const timers = [];
  let timerSeq = 0;
  const roInstances = [], ioInstances = [];
  const consoleErrors = [];
  const localStorage = {
    getItem(k) { return storageMap.has(k) ? storageMap.get(k) : null; },
    setItem(k, v) { storageMap.set(String(k), String(v)); },
    removeItem(k) { storageMap.delete(String(k)); },
    clear() { storageMap.clear(); },
    key(i) { return [...storageMap.keys()][i] || null; },
    get length() { return storageMap.size; },
  };
  const winListeners = {};
  const sandbox = {
    console: {
      log() {}, info() {}, warn() {}, debug() {},
      error(...a) { consoleErrors.push(a.map(String).join(" ")); },
    },
    document: doc,
    localStorage, sessionStorage: localStorage,
    navigator: { userAgent: "R35-Node", clipboard: { writeText: t => { clipboardWrites.push(String(t)); return Promise.resolve(); } } },
    location: { hash: initialHash || "", href: "https://mathnet.test/" + (initialHash || ""), pathname: "/", search: "", protocol: "https:", reload() {}, assign() {}, replace() {} },
    history: {
      replaceState(st, t, url) { if (typeof url === "string" && url.startsWith("#")) sandbox.location.hash = url; },
      pushState(st, t, url) { if (typeof url === "string" && url.startsWith("#")) sandbox.location.hash = url; },
      back() {}, forward() {},
    },
    performance: { now: () => clock },
    requestAnimationFrame(cb) { const id = ++rafSeq; rafQueue.set(id, cb); return id; },
    cancelAnimationFrame(id) { rafQueue.delete(id); },
    setTimeout(cb, ms, ...args) {
      const id = ++timerSeq;
      timers.push({ id, cb, due: clock + (ms || 0), args, interval: 0 });
      return id;
    },
    clearTimeout(id) { const i = timers.findIndex(t => t.id === id); if (i >= 0) timers.splice(i, 1); },
    setInterval(cb, ms, ...args) {
      const id = ++timerSeq;
      timers.push({ id, cb, due: clock + (ms || 0), args, interval: ms || 0 });
      return id;
    },
    clearInterval(id) { const i = timers.findIndex(t => t.id === id); if (i >= 0) timers.splice(i, 1); },
    matchMedia(q) {
      return {
        matches: /prefers-color-scheme:\s*light/.test(q) ? false : false,
        media: q, addEventListener() {}, removeEventListener() {}, addListener() {}, removeListener() {},
      };
    },
    ResizeObserver: class {
      constructor(cb) { this._cb = cb; this._targets = new Set(); roInstances.push(this); }
      observe(el) { this._targets.add(el); }
      unobserve(el) { this._targets.delete(el); }
      disconnect() { this._targets.clear(); }
    },
    IntersectionObserver: class {
      constructor(cb) { this._cb = cb; this._targets = new Set(); ioInstances.push(this); }
      observe(el) { this._targets.add(el); }
      unobserve(el) { this._targets.delete(el); }
      disconnect() { this._targets.clear(); }
    },
    MutationObserver: class {
      constructor(cb) { this._cb = cb; this._targets = new Set(); doc._moInstances.push(this); }
      observe(el) { this._targets.add(el); }
      disconnect() { this._targets.clear(); }
      takeRecords() { return []; }
    },
    getComputedStyle(el) {
      const vars = {};
      const styleText = [...pageHtml.matchAll(/<style[^>]*>([\s\S]*?)<\/style>/g)]
        .map(m => m[1]).join("\n").replace(/@media print\{[\s\S]*?\n\}/g, "");
      const theme = doc.documentElement.getAttribute("data-theme");
      const collect = re => {
        for (const m of styleText.matchAll(re)) {
          for (const v of m[1].matchAll(/(--[\w-]+):\s*([^;]+);/g)) vars[v[1]] = v[2].trim();
        }
      };
      collect(/:root\{([^}]*)\}/g);
      if (theme === "light") collect(/\[data-theme="light"\]\{([^}]*)\}/g);
      return new Proxy({}, {
        get: (t, k) => (k === "getPropertyValue"
          ? name => (el === doc.documentElement ? (vars[name] || "") : "")
          : (vars[k] || "")),
      });
    },
    Event: class { constructor(type, opts) { this.type = type; Object.assign(this, opts || {}); } },
    CustomEvent: class { constructor(type, opts) { this.type = type; this.detail = (opts || {}).detail; } },
    KeyboardEvent: class { constructor(type, opts) { this.type = type; Object.assign(this, opts || {}); } },
    MouseEvent: class { constructor(type, opts) { this.type = type; Object.assign(this, opts || {}); } },
    URL: { createObjectURL: () => "blob:r35", revokeObjectURL() {} },
    Blob: class { constructor() {} },
    fetch(url) {
      fetchCalls.push(String(url));
      if (fetchOverride) {
        const over = fetchOverride(String(url));
        if (over) return over;
      }
      // v42 external islands + lazy assets: serve from the
      // HTML file's directory, exactly as a static host would.
      const file = path.join(path.dirname(path.resolve(HTML_PATH)),
                             String(url).split("?")[0]);
      // Synchronous local read (static-host cache model):
      // async threadpool reads flaked under CPU saturation
      // (fetch pending past 900 harness frames); parse and
      // mount costs remain inside the measured timers.
      try {
        const text = fs.readFileSync(file, "utf8");
        return Promise.resolve({ ok: true, status: 200,
          json: () => Promise.resolve(JSON.parse(text)),
          text: () => Promise.resolve(text) });
      } catch (e) {
        return Promise.resolve({ ok: false, status: 404,
          json: () => Promise.reject(new Error("404")),
          text: () => Promise.resolve("") });
      }
    },
    devicePixelRatio: 1,
    innerWidth: parseInt(process.env.MATHNET_VIEWPORT || "1280", 10), innerHeight: 800,
    scrollTo() {}, alert() {},
    addEventListener(t, fn) { (winListeners[t] = winListeners[t] || []).push(fn); },
    removeEventListener(t, fn) {
      const a = winListeners[t] || []; const i = a.indexOf(fn); if (i >= 0) a.splice(i, 1);
    },
    dispatchEvent(ev) {
      for (const fn of (winListeners[ev.type] || []).slice()) {
        try { fn.call(sandbox, ev); } catch (e) { doc._pageerrors.push("window " + ev.type + ": " + (e && e.message)); }
      }
      return true;
    },
  };
  sandbox.window = sandbox;
  sandbox.self = sandbox;
  sandbox.globalThis = sandbox;
  vm.createContext(sandbox);

  function pumpFrames(n) {
    for (let f = 0; f < n; f++) {
      clock += 16.7;
      // due timers first
      let guard = 0;
      while (guard++ < 500) {
        const due = timers.filter(t => t.due <= clock).sort((a, b) => a.due - b.due)[0];
        if (!due) break;
        if (due.interval) due.due = clock + due.interval;
        else timers.splice(timers.indexOf(due), 1);
        try { due.cb(...due.args); } catch (e) { doc._pageerrors.push("timer: " + (e && e.message)); }
      }
      const cbs = [...rafQueue.values()];
      rafQueue.clear();
      for (const cb of cbs) {
        try { cb(clock); } catch (e) { doc._pageerrors.push("rAF: " + (e && e.message)); }
      }
      if (!rafQueue.size && !timers.length) {
        // still advance clock for any time-based logic; continue requested frames cheaply
      }
    }
  }
  function fireObservers() {
    for (const ro of roInstances) {
      if (!ro._targets.size) continue;
      const entries = [...ro._targets].map(el => ({ target: el, contentRect: el.getBoundingClientRect() }));
      try { ro._cb(entries, ro); } catch (e) { doc._pageerrors.push("ResizeObserver: " + (e && e.message)); }
    }
    for (const io of ioInstances) {
      if (!io._targets.size) continue;
      const entries = [...io._targets].map(el => {
        const r = el.getBoundingClientRect();
        return { target: el, isIntersecting: r.width > 0 && r.height > 0, intersectionRatio: r.width > 0 ? 1 : 0, boundingClientRect: r };
      });
      try { io._cb(entries, io); } catch (e) { doc._pageerrors.push("IntersectionObserver: " + (e && e.message)); }
    }
  }
  function fireWindow(type) {
    for (const fn of (winListeners[type] || []).slice()) {
      try { fn.call(sandbox, { type, target: sandbox }); }
      catch (e) { doc._pageerrors.push("window " + type + ": " + (e && e.message)); }
    }
  }

  const scripts = extractScripts(pageHtml);
  for (const src of scripts) {
    try { vm.runInContext(src, sandbox, { filename: "shipped-script.js" }); }
    catch (e) { doc._pageerrors.push("script eval: " + (e && e.message)); }
  }
  perf.evalMs = Date.now() - t0;
  doc.readyState = "interactive";
  doc._dispatch(doc, { type: "DOMContentLoaded" });
  fireWindow("DOMContentLoaded");
  doc.readyState = "complete";
  fireWindow("load");
  fireObservers();
  // Graph first paint: frames until the canvas has drawn.
  perf.firstPaintMs = null;
  for (let f = 0; f < 30; f++) {
    pumpFrames(1);
    if (doc._ctxCounters.calls > 0) { perf.firstPaintMs = Date.now() - t0; break; }
  }
  pumpFrames(70); // > 850ms reveal + settle
  perf.settleMs = Date.now() - t0;

  return {
    sandbox, doc, pumpFrames, fireObservers, fireWindow, perf,
    clipboardWrites, fetchCalls,
    fire(el, type, props) { return doc._dispatch(el, Object.assign({ type }, props || {})); },
    pageerrors: doc._pageerrors, consoleErrors,
    drawCalls: () => doc._ctxCounters.calls,
    pendingRaf: () => rafQueue.size,
  };
}

/* ================= assertions ================= */
async function main() {
  const storage = new Map();
  const page = loadPage(storage);
  await new Promise(r => setImmediate(r));
  const { sandbox, doc } = page;
  const perf = { ...page.perf };
  const byId = id => doc.getElementById(id);
  // v42: external island mounts are async (fetch on first
  // mount). settle() flushes microtasks/file reads and pumps
  // frames until no view is fetching/mounting.
  // v45a: the first detail/inspector/Ask-explain open is
  // gated on ensureEstablishedDetail() (lazy
  // established-detail asset); settle() must also wait
  // that promise out, or card/chip/detail checks read the
  // loading placeholder (or crash on lazy fields). A
  // failed load clears __estDetailPromise, so settle()
  // still exits and the error state is what gets checked.
  async function settle(pg) {
    for (let i = 0; i < 900; i++) {
      await new Promise(r => setImmediate(r));
      pg.pumpFrames(2);
      const states = Object.values(pg.sandbox.MOUNTED || {});
      const detailPending = !!pg.sandbox.__estDetailPromise &&
        !pg.sandbox.__estDetailLoaded;
      if (!states.includes("fetching") &&
          !states.includes("mounting") &&
          !detailPending) break;
    }
    await new Promise(r => setImmediate(r));
    pg.pumpFrames(2);
  }
  const text = el => (el ? el.textContent : "");
  const titleFrag = p => String(p.title || "").slice(0, 14);

  /* ---- Phase A: first load, before any interaction ---- */
  check("load-no-pageerror", page.pageerrors.length === 0,
    page.pageerrors.slice(0, 3).join(" | "));
  check("load-no-console-error", page.consoleErrors.length === 0,
    page.consoleErrors.slice(0, 3).join(" | "));
  const proofs = sandbox.PROOFS || [];
  check("proofs-count", proofs.length === EXPECTED,
    `PROOFS.length=${proofs.length} expected ${EXPECTED}`);
  const h1 = doc.querySelector("h1");
  check("first-load-heading",
    !!h1 && text(h1).includes("MATHNET") &&
    doc.body.textContent.includes("The Mathematical Intelligence Network"),
    `h1=${JSON.stringify(text(h1))}`);
  const railBtns0 = doc.querySelectorAll(".rail-nav .nav-btn");
  const bottomBtns0 = doc.querySelectorAll(".bottom-bar .nav-btn");
  check("first-load-tabs",
    railBtns0.length === 13 && bottomBtns0.length === 13 &&
    railBtns0.every(t => text(t).trim().length > 0) &&
    bottomBtns0.map(t => text(t).trim()).join("/") ===
      "Archive/Browse/Dependency Graph/Proof Journeys/Ask MATHNET/Verification/Research LabUnrefereed/Briefings/SI Facts/Mathlib Index/Learn/Submit a proof/Settings / Reset Prefs" &&
    railBtns0.map(t => text(t).trim()).join("/") ===
      bottomBtns0.map(t => text(t).trim()).join("/"),
    `rail=${railBtns0.length} bottom=${bottomBtns0.length} labels=${bottomBtns0.map(t => text(t).trim()).join("/")}`);
  const controls0 = ["search-input", "search-field",
    "graph-search", "filter-field", "filter-technique",
    "toggle-atmosphere", "toggle-concepts", "zoom-in", "zoom-out",
    "zoom-reset", "ask-input", "ask-btn", "search-pill",
    "search-icon-btn", "ticker",
    "ticker-toggle", "trust-strip", "route-notice",
    "wow-strip", "wow-landmark", "wow-knockout",
    "wow-beginner", "wow-dismiss", "graph-count", "explore-count",
    "cards", "inspector", "graph-stage"];
  const missing0 = controls0.filter(id => !byId(id));
  check("first-load-controls", missing0.length === 0,
    "missing: " + missing0.join(","));
  check("first-load-wow-visible",
    !!byId("wow-strip") && byId("wow-strip").hidden === false,
    `wow-strip.hidden=${byId("wow-strip") && byId("wow-strip").hidden}`);
  check("first-load-graph-counter",
    text(byId("graph-count")) === `Showing ${EXPECTED} of ${EXPECTED} theorems`,
    `graph-count=${JSON.stringify(text(byId("graph-count")))}`);
  const cardsBox = byId("cards");
  const lazySecs = ["view-journey", "view-learn", "view-lean",
    "view-lab", "view-ai", "view-contribute"];
  check("lazy-zero-at-boot",
    !!cardsBox && cardsBox.children.length === 0 &&
    lazySecs.every(id => byId(id) && byId(id).children.length === 0) &&
    sandbox.__islandParseCount === 0 &&
    page.fetchCalls.length === 0,
    `cards=${cardsBox && cardsBox.children.length} parseCount=${sandbox.__islandParseCount} fetches=${page.fetchCalls.length} secs=${lazySecs.map(id => id + ":" + (byId(id) ? byId(id).children.length : "missing")).join(",")}`);
  const browseBtn0 = doc.querySelector('[data-view="explore"]');
  if (browseBtn0) browseBtn0.click();
  page.pumpFrames(2);
  const cards = cardsBox ? cardsBox.querySelectorAll(".card") : [];
  check("explore-cards-rendered", cards.length === EXPECTED,
    `cards=${cards.length} expected ${EXPECTED}`);
  const pips = cardsBox ? cardsBox.querySelectorAll(".ev-pip") : [];
  check("explore-pips-real", pips.length === EXPECTED * 6,
    `pips=${pips.length} expected ${EXPECTED * 6} (degraded fallback renders 1 pip per card)`);
  const wantLean = proofs.filter(p => p.layers && p.layers.L3 &&
    p.layers.L3.status === "present" && p.gate === "ESTABLISHED").length;
  const leanPips = cardsBox ? cardsBox.querySelectorAll(".ev-pip.lean") : [];
  check("explore-pips-lean", leanPips.length === wantLean,
    `lean pips=${leanPips.length} expected ${wantLean} from PROOFS data`);
  check("explore-counter-text",
    text(byId("explore-count")) === `Showing ${EXPECTED} of ${EXPECTED} theorems`,
    `explore-count=${JSON.stringify(text(byId("explore-count")))}`);
  check("status-counter",
    doc.body.textContent.includes(`${EXPECTED} Established`),
    `body text lacks "${EXPECTED} Established"`);
  check("boot-pipeline-ok",
    sandbox.MATHNET_BOOT_OK === true &&
    JSON.stringify(sandbox.MATHNET_BOOT_LOG) ===
      JSON.stringify(["data", "hydrate", "indexes", "mount", "render", "route"]) &&
    doc.documentElement.getAttribute("data-boot") === "ok" &&
    !byId("boot-fail-banner"),
    `ok=${sandbox.MATHNET_BOOT_OK} log=${JSON.stringify(sandbox.MATHNET_BOOT_LOG)} banner=${!!byId("boot-fail-banner")}`);
  // R40-IDX: emit the boot indexes now (they are boot
  // truth, frozen above) so a later harness failure can
  // never starve the Python recomputation of INDEXJSON.
  {
    const idx0 = sandbox.MATHNET_INDEX || {};
    console.log("INDEXJSON " + JSON.stringify({
      adjOut: idx0.adjOut, adjIn: idx0.adjIn, anc: idx0.anc,
      desc: idx0.desc, depth: idx0.depth, facets: idx0.facets,
      tokenIndex: idx0.tokenIndex, tokenList: idx0.tokenList,
    }));
  }
  check("boot-indexes-frozen",
    !!sandbox.MATHNET_INDEX &&
    Object.keys(sandbox.MATHNET_INDEX.searchHay).length === EXPECTED &&
    Object.keys(sandbox.MATHNET_INDEX.byMnId).length === EXPECTED &&
    Object.isFrozen(sandbox.PROOFS),
    `index=${!!sandbox.MATHNET_INDEX} frozen=${Object.isFrozen(sandbox.PROOFS || [])}`);
  // Every theorem chip button anywhere must name a real record;
  // concept chips are spans, never dead buttons.
  const badChips = doc.querySelectorAll("button[data-goto]")
    .filter(b => !proofs.some(p => p.id === b.getAttribute("data-goto")));
  check("chip-targets-real", badChips.length === 0,
    "button[data-goto] with unknown target: " +
    badChips.map(b => b.getAttribute("data-goto")).join(","));

  /* ---- Phase B: controls respond ---- */
  // Tabs (timed, Fix U1-2a): first-chunk time is the
  // synchronous click dispatch (first chunk painted);
  // full-mount time pumps frames until the streamed
  // mount completes (all chunks + wiring + MOUNT_EXPECT
  // count assert). tabSwitchMaxMs keeps the 120ms hard
  // spec on the first-chunk boundary; the full mount is
  // asserted separately (<=350ms, R40) — never hidden
  // past the timer.
  let tabSwitchMaxMs = 0, tabSwitchFullMountMs = 0;
  let tabsOk = true, tabDetail = "";
  let fullMountOk = true, fullMountDetail = "";
  async function timeTabSwitch(view, clickFn) {
    const t0 = Date.now();
    clickFn();
    // v42 external islands: first-paint time is the tab
    // switch response — honest loading placeholder or first
    // content chunk, whichever paints first. The island
    // fetch + parse + full mount is timed separately below
    // (tabSwitchFullMountMs, never hidden past the timer).
    let firstMs = null;
    for (let i = 0; i < 900; i++) {
      const st = sandbox.MOUNTED && sandbox.MOUNTED[view];
      const el = byId("view-" + view);
      const loading = el && el.querySelector(".mount-loading");
      if (loading || st === "mounting" || st === "ok" ||
          st === "failed" || !st) {
        firstMs = Date.now() - t0; break;
      }
      await new Promise(r => setImmediate(r));
      page.pumpFrames(1);
    }
    if (firstMs === null) firstMs = Date.now() - t0;
    let frames = 0;
    while (frames < 900 &&
           !(sandbox.MOUNTED && sandbox.MOUNTED[view] === "ok") &&
           !(sandbox.MOUNTED && sandbox.MOUNTED[view] === "failed")) {
      await new Promise(r => setImmediate(r));
      page.pumpFrames(1); frames++;
    }
    const fullMs = Date.now() - t0;
    tabSwitchMaxMs = Math.max(tabSwitchMaxMs, firstMs);
    tabSwitchFullMountMs = Math.max(tabSwitchFullMountMs, fullMs);
    const viewEl = byId("view-" + view);
    const exp = sandbox.MOUNT_EXPECT && sandbox.MOUNT_EXPECT[view];
    const mountedOk = !!(sandbox.MOUNTED &&
      sandbox.MOUNTED[view] === "ok");
    const countOk = !exp || (!!viewEl &&
      viewEl.querySelectorAll(exp.sel).length === exp.count);
    if (!mountedOk || !countOk) {
      fullMountOk = false;
      fullMountDetail = `${view}: mounted=${sandbox.MOUNTED && sandbox.MOUNTED[view]} count=${exp && viewEl ? viewEl.querySelectorAll(exp.sel).length : "n/a"}/${exp ? exp.count : "n/a"} frames=${frames}`;
    }
    return viewEl;
  }
  const navDests = ["universe", "lean", "learn"];
  for (const view of navDests) {
    const tab = doc.querySelector(
      `.rail-nav .nav-btn[data-view="${view}"]`);
    const viewEl = await timeTabSwitch(view, () => { if (tab) tab.click(); });
    if (!tab || !viewEl || !viewEl.classList.contains("active") ||
        tab.getAttribute("aria-current") !== "page") {
      tabsOk = false; tabDetail = `nav ${view} did not activate its view`; break;
    }
  }
  // Mid-stream re-entrancy + interaction flush (Fix
  // U1-2b): Lab streams over ~6 frames. Switch away and
  // back mid-stream, then fire a filter change before
  // streaming finishes — the mount must complete
  // synchronously (no double-append, no orphan rAF, no
  // false MOUNT_EXPECT failure, filter applied to the
  // full list).
  if (tabsOk) {
    const labItem0 = doc.querySelector(
      '.rail-nav .nav-btn[data-view="lab"]');
    if (labItem0) labItem0.click();
    for (let i = 0; i < 900 &&
         !(sandbox.MOUNTED && sandbox.MOUNTED.lab === "mounting") &&
         !(sandbox.MOUNTED && sandbox.MOUNTED.lab === "ok") &&
         !(sandbox.MOUNTED && sandbox.MOUNTED.lab === "failed"); i++) {
      await new Promise(r => setImmediate(r));
      page.pumpFrames(1);
    }
    const midState = sandbox.MOUNTED && sandbox.MOUNTED.lab;
    const midCards = doc.querySelectorAll(".lab-card").length;
    const uniTab0 = doc.querySelector(
      '.rail-nav .nav-btn[data-view="universe"]');
    if (uniTab0) uniTab0.click();
    page.pumpFrames(1);
    if (labItem0) labItem0.click();
    page.pumpFrames(1);
    const labPart0 = byId("lab-filter-part");
    let flushOk = false, flushDetail = "";
    if (labPart0) {
      labPart0.value = "2";
      page.fire(labPart0, "change");
      // No frames pumped: flush must be synchronous.
      const cardsNow = doc.querySelectorAll(".lab-card");
      const want2 = cardsNow.filter(
        c => c.getAttribute("data-part") === "2").length;
      const vis2 = cardsNow.filter(
        c => !c.classList.contains("hidden")).length;
      flushOk = sandbox.MOUNTED.lab === "ok" &&
        cardsNow.length === 123 && vis2 === want2 &&
        text(byId("lab-count")).startsWith(`Showing ${want2} of `);
      flushDetail = `mid=${midState}/${midCards} mounted=${sandbox.MOUNTED.lab} cards=${cardsNow.length} vis=${vis2} want=${want2}`;
      labPart0.value = "all";
      page.fire(labPart0, "change");
      page.pumpFrames(3);
      const cardsAfter = doc.querySelectorAll(".lab-card").length;
      flushOk = flushOk && cardsAfter === 123 &&
        sandbox.MOUNTED.lab === "ok" &&
        page.pageerrors.length === 0;
      flushDetail += ` after=${cardsAfter} errors=${page.pageerrors.length}`;
    }
    check("midstream-reentry-flush",
      midState === "mounting" && midCards > 0 && midCards < 123 &&
      flushOk, flushDetail);
  }
  const railDests = ["explore", "journey", "lab", "ai", "contribute"];
  if (tabsOk) {
    for (const view of railDests) {
      const item = doc.querySelector(
        `.rail-nav .nav-btn[data-view="${view}"]`);
      const viewEl = await timeTabSwitch(view, () => { if (item) item.click(); });
      if (!item || !viewEl || !viewEl.classList.contains("active") ||
          item.getAttribute("aria-current") !== "page") {
        tabsOk = false; tabDetail = `rail ${view} did not activate its view`; break;
      }
    }
  }
  perf.tabSwitchMaxMs = tabSwitchMaxMs;
  perf.tabSwitchFirstChunkMs = tabSwitchMaxMs;
  perf.tabSwitchFullMountMs = tabSwitchFullMountMs;
  check("tab-full-mount", fullMountOk, fullMountDetail);
  sampleLoad();
  check("tabs-switch", tabsOk, tabDetail);
  check("every-destination-2taps",
    tabsOk && page.pageerrors.length === 0 &&
    doc.querySelectorAll(".lab-card").length === 123 &&
    doc.querySelectorAll(".ai-card").length >= 1 &&
    doc.querySelectorAll(".guided-path").length === 3 &&
    doc.querySelectorAll(".contrib-card").length === 4,
    `lab=${doc.querySelectorAll(".lab-card").length} ai=${doc.querySelectorAll(".ai-card").length} paths=${doc.querySelectorAll(".guided-path").length} contrib=${doc.querySelectorAll(".contrib-card").length} errors=${page.pageerrors.slice(0, 2).join(" | ")}`);
  const universeTab = doc.querySelector('.rail-nav .nav-btn[data-view="universe"]');
  const exploreTab = doc.querySelector('[data-view="explore"]');
  if (universeTab) universeTab.click();
  page.pumpFrames(5);

  // Sealed Archive: permanent bone shell, no dead toggle.
  check("sealed-no-theme-toggle", !byId("theme-toggle") && doc.documentElement.getAttribute("data-theme") === "light", `toggle=${!!byId("theme-toggle")} theme=${doc.documentElement.getAttribute("data-theme")}`);
  {
    const cs = () => sandbox.getComputedStyle(doc.documentElement);
    const tok = n => cs().getPropertyValue(n);
    const atmoBox0 = byId("toggle-atmosphere");
    if (atmoBox0 && !atmoBox0.checked) { atmoBox0.checked = true; page.fire(atmoBox0, "change"); }
    const draws0 = page.drawCalls(); page.pumpFrames(10);
    check("sealed-bone-plate-capture", tok("--bg") === "#F4EFE6" && tok("--cyan") === "#0E5B6B" && tok("--seal") === "#B52A1C" && tok("--plate") === "#101216" && tok("--plate-cyan") === "#4CC9D6" && page.drawCalls() > draws0, `bg=${tok("--bg")} plate=${tok("--plate")} draws ${draws0}->${page.drawCalls()}`);
  }
  // Atmosphere + concept toggles.
  const atmoBox = byId("toggle-atmosphere");
  if (atmoBox) { atmoBox.checked = false; page.fire(atmoBox, "change"); }
  page.pumpFrames(10);
  const atmoOff = sandbox.MathnetGraph &&
    sandbox.MathnetGraph.getAtmosphere() === false && page.pendingRaf() === 0;
  if (atmoBox) { atmoBox.checked = true; page.fire(atmoBox, "change"); }
  page.pumpFrames(5);
  check("atmosphere-toggle",
    !!atmoBox && atmoOff && sandbox.MathnetGraph.getAtmosphere() === true,
    `offState=${atmoOff} onState=${sandbox.MathnetGraph && sandbox.MathnetGraph.getAtmosphere()}`);
  const concBox = byId("toggle-concepts");
  const drawsBeforeConc = page.drawCalls();
  if (concBox) { concBox.checked = false; page.fire(concBox, "change"); }
  page.pumpFrames(5);
  const concPrefs = JSON.parse(storage.get("mathnet_prefs_v1") || "{}");
  if (concBox) { concBox.checked = true; page.fire(concBox, "change"); }
  page.pumpFrames(3);
  check("concepts-toggle",
    !!concBox && concPrefs.showConcepts === false && page.drawCalls() > drawsBeforeConc,
    `prefs.showConcepts=${concPrefs.showConcepts} draws ${drawsBeforeConc}->${page.drawCalls()}`);

  // Zoom buttons drive the zoomed (touch-capture) state.
  const stage = byId("graph-stage");
  if (byId("zoom-in")) byId("zoom-in").click();
  page.pumpFrames(5);
  const zoomedOn = !!stage && stage.classList.contains("graph-zoomed");
  if (byId("zoom-reset")) byId("zoom-reset").click();
  page.pumpFrames(40); // resetView animates to the fit view
  check("zoom-controls",
    zoomedOn && !!stage && !stage.classList.contains("graph-zoomed"),
    `zoomed after zoom-in=${zoomedOn} after reset=${stage && stage.classList.contains("graph-zoomed")}`);

  // Graph field filter + search narrow the counter exactly.
  const fields = [...new Set(proofs.map(p => p.field))];
  const fieldSel = byId("filter-field");
  let graphFilterOk = !!fieldSel, graphFilterDetail = "";
  for (const f of fields) {
    fieldSel.value = f; page.fire(fieldSel, "change"); page.pumpFrames(3);
    const want = proofs.filter(p => p.field === f).length;
    const got = text(byId("graph-count"));
    if (!got.startsWith(`Showing ${want} of ${EXPECTED} theorems`)) {
      graphFilterOk = false; graphFilterDetail = `field ${f}: counter=${JSON.stringify(got)} want ${want}`; break;
    }
  }
  if (fieldSel) { fieldSel.value = "all"; page.fire(fieldSel, "change"); page.pumpFrames(3); }
  check("graph-field-filter", graphFilterOk, graphFilterDetail);
  const gSearch = byId("graph-search");
  if (gSearch) { gSearch.value = "cantor"; page.fire(gSearch, "input"); }
  page.pumpFrames(3);
  const searchCounter = text(byId("graph-count"));
  const searchShown = parseInt((/Showing (\d+) of/.exec(searchCounter) || [])[1] || "-1", 10);
  if (gSearch) { gSearch.value = ""; page.fire(gSearch, "input"); }
  page.pumpFrames(3);
  check("graph-search-filter",
    !!gSearch && searchShown >= 1 && searchShown < EXPECTED &&
    text(byId("graph-count")) === `Showing ${EXPECTED} of ${EXPECTED} theorems`,
    `search counter=${JSON.stringify(searchCounter)} cleared=${JSON.stringify(text(byId("graph-count")))}`);

  // Explore search + field filters file items correctly.
  const hay = p => (p.title + " " + p.field + " " + p.statement + " " +
    p.plain + " " + p.technique + " " + p.source).toLowerCase();
  const sInput = byId("search-input");
  const wantCantor = proofs.filter(p => hay(p).includes("cantor")).length;
  const searchT0 = Date.now();
  if (sInput) { sInput.value = "cantor"; page.fire(sInput, "input"); }
  perf.searchLatencyMs = Date.now() - searchT0;
  sampleLoad();
  page.pumpFrames(2);
  const cantorCards = cardsBox.querySelectorAll(".card").length;
  check("explore-search-filter",
    !!sInput && cantorCards === wantCantor &&
    text(byId("explore-count")) === `Showing ${wantCantor} of ${EXPECTED} theorems`,
    `cards=${cantorCards} want=${wantCantor} counter=${JSON.stringify(text(byId("explore-count")))}`);
  if (sInput) { sInput.value = ""; page.fire(sInput, "input"); }
  const sField = byId("search-field");
  let exploreFilterOk = !!sField, exploreFilterDetail = "";
  for (const f of fields) {
    sField.value = f; page.fire(sField, "change"); page.pumpFrames(2);
    const want = proofs.filter(p => p.field === f).length;
    const got = cardsBox.querySelectorAll(".card").length;
    const filed = cardsBox.querySelectorAll(".card").every(c =>
      text(c).includes("· Level") && proofs.some(p =>
        p.field === f && text(c).includes(p.mnId)));
    if (got !== want || !filed) {
      exploreFilterOk = false;
      exploreFilterDetail = `field ${f}: cards=${got} want=${want} filed=${filed}`; break;
    }
  }
  if (sField) { sField.value = "all"; page.fire(sField, "change"); page.pumpFrames(2); }
  check("explore-field-filter", exploreFilterOk, exploreFilterDetail);
  // Reset button restores the full list.
  if (sInput) { sInput.value = "zzqqx-no-match"; page.fire(sInput, "input"); }
  page.pumpFrames(2);
  const resetBtn = byId("cards-reset");
  if (resetBtn) resetBtn.click();
  page.pumpFrames(2);
  check("explore-reset",
    !!resetBtn && cardsBox.querySelectorAll(".card").length === EXPECTED &&
    sInput.value === "",
    `cards=${cardsBox.querySelectorAll(".card").length} search=${JSON.stringify(sInput.value)}`);

  // Lab filters file preprints correctly.
  const labCards = doc.querySelectorAll(".lab-card");
  const labPart = byId("lab-filter-part"), labLean = byId("lab-filter-lean");
  let labOk = labCards.length > 0 && !!labPart && !!labLean, labDetail = `labCards=${labCards.length}`;
  if (labOk) {
    for (const v of ["1", "2", "3"]) {
      labPart.value = v; page.fire(labPart, "change"); page.pumpFrames(2);
      const want = labCards.filter(c => c.getAttribute("data-part") === v).length;
      const visible = labCards.filter(c => !c.classList.contains("hidden"));
      if (visible.length !== want ||
          !visible.every(c => c.getAttribute("data-part") === v) ||
          !text(byId("lab-count")).startsWith(`Showing ${want} of `)) {
        labOk = false; labDetail = `part ${v}: visible=${visible.length} want=${want}`; break;
      }
    }
    if (labOk) {
      labPart.value = "all"; page.fire(labPart, "change");
      labLean.value = "compiled"; page.fire(labLean, "change"); page.pumpFrames(2);
      const want = labCards.filter(c => c.getAttribute("data-lean") === "compiled").length;
      const visible = labCards.filter(c => !c.classList.contains("hidden"));
      if (visible.length !== want) { labOk = false; labDetail = `lean compiled: visible=${visible.length} want=${want}`; }
      labLean.value = "all"; page.fire(labLean, "change"); page.pumpFrames(2);
    }
  }
  check("lab-filters", labOk, labDetail);

  // Ask MATHNET answers from records, refuses honestly.
  const askInput = byId("ask-input"), askBtn = byId("ask-btn"), askBox = byId("ask-answer");
  function ask(q) {
    askInput.value = q; askBtn.click(); page.pumpFrames(2);
    return askBox;
  }
  let askOk = !!askInput && !!askBtn && !!askBox, askDetail = "";
  if (askOk) {
    const a1 = ask("What does the Fundamental Theorem of Arithmetic depend on?");
    if (!text(a1).includes("Fundamental Theorem of Arithmetic") ||
        !text(a1).includes("Derived from records:") ||
        a1.querySelector(".ask-refusal")) {
      askOk = false; askDetail = "FTA dependency answer missing record derivation";
    }
  }
  if (askOk) {
    const a2 = ask("pnt");
    if (!text(a2).includes("Prime Number Theorem") || a2.querySelector(".ask-refusal")) {
      askOk = false; askDetail = "pnt alias did not resolve to the PNT record";
    }
  }
  if (askOk) {
    const a3 = ask("zzqqx blorp nonsense");
    const starter = a3.querySelector("[data-ask-starter]");
    if (!a3.querySelector(".ask-refusal") || !starter) {
      askOk = false; askDetail = "nonsense query did not refuse with starters";
    } else {
      starter.click(); page.pumpFrames(2);
      if (askBox.querySelector(".ask-refusal")) {
        askOk = false; askDetail = "starter click still refused";
      }
    }
  }
  check("ask-answers-from-records", askOk, askDetail);
  // Ask link lands on its record.
  let askGotoOk = false, askGotoDetail = "no ask-goto chip rendered";
  if (askInput && askBtn) {
    const a4 = ask("What does the Fundamental Theorem of Arithmetic depend on?");
    const chip = a4.querySelector("[data-ask-goto]");
    if (chip) {
      const target = proofs.find(p => p.id === chip.getAttribute("data-ask-goto"));
      chip.click(); await settle(page); page.pumpFrames(3);
      const dv = byId("view-detail");
      askGotoOk = !!target && !!dv && dv.classList.contains("active") &&
        text(dv).includes(titleFrag(target));
      askGotoDetail = `target=${chip.getAttribute("data-ask-goto")} landed=${askGotoOk}`;
    }
  }
  check("ask-link-lands", askGotoOk, askGotoDetail);
  if (universeTab) universeTab.click();
  page.pumpFrames(3);

  /* ---- Phase C: every card + every link lands ---- */
  if (exploreTab) exploreTab.click();
  page.pumpFrames(2);
  let detailOpenMaxMs = 0;
  let cardSweepOk = true, cardSweepDetail = "";
  let chipsVerified = 0, chipsBad = [];
  const detailView = byId("view-detail");
  for (const p of proofs) {
    const card = cardsBox.querySelectorAll(".card")
      .find(c => text(c).includes(p.mnId));
    const btn = card && card.querySelector("button");
    if (!btn) { cardSweepOk = false; cardSweepDetail = `no card button for ${p.mnId}`; break; }
    const t0 = Date.now();
    btn.click(); await settle(page); page.pumpFrames(2);
    detailOpenMaxMs = Math.max(detailOpenMaxMs, Date.now() - t0);
    if (!detailView.classList.contains("active") ||
        !text(detailView).includes(titleFrag(p)) ||
        !text(detailView).includes(p.mnId)) {
      cardSweepOk = false; cardSweepDetail = `card ${p.mnId} did not open its record`; break;
    }
    // Click-verify every theorem chip on this record.
    const chipTargets = [...new Set(detailView.querySelectorAll("button[data-goto]")
      .map(b => b.getAttribute("data-goto")))];
    for (const targetId of chipTargets) {
      const target = proofs.find(x => x.id === targetId);
      if (!target) { chipsBad.push(`${p.id}->${targetId} (unknown)`); continue; }
      sandbox.openDetail(p.id, "explore");
      await settle(page); page.pumpFrames(1);
      const chip = detailView.querySelectorAll("button[data-goto]")
        .find(b => b.getAttribute("data-goto") === targetId);
      if (!chip) { chipsBad.push(`${p.id}->${targetId} (chip vanished)`); continue; }
      chip.click(); await settle(page); page.pumpFrames(2);
      if (detailView.classList.contains("active") &&
          text(detailView).includes(titleFrag(target)) &&
          text(detailView).includes(target.mnId)) chipsVerified++;
      else chipsBad.push(`${p.id}->${targetId}`);
    }
    if (exploreTab) exploreTab.click();
    page.pumpFrames(1);
  }
  perf.detailOpenMaxMs = detailOpenMaxMs;
  sampleLoad();
  check("every-card-opens-its-record", cardSweepOk, cardSweepDetail);
  check("every-chip-link-lands",
    chipsBad.length === 0 && chipsVerified >= 40,
    `verified=${chipsVerified} bad=${chipsBad.slice(0, 4).join(",")}`);
  // Learn + journey links land.
  let learnOk = true, learnDetail = "", learnCount = 0;
  for (const b of doc.querySelectorAll("[data-learn-goto]")) {
    const ref = b.getAttribute("data-learn-goto");
    const target = proofs.find(p => p.id === ref || p.mnId === ref);
    if (!target) { learnOk = false; learnDetail = `unknown learn target ${b.getAttribute("data-learn-goto")}`; break; }
    b.click(); await settle(page); page.pumpFrames(2); learnCount++;
    if (!detailView.classList.contains("active") || !text(detailView).includes(titleFrag(target))) {
      learnOk = false; learnDetail = `learn link to ${target.id} did not land`; break;
    }
  }
  check("learn-links-land", learnOk && learnCount > 0,
    `count=${learnCount} ${learnDetail}`);
  let pathOk = true, pathDetail = "", pathCount = 0;
  for (const b of doc.querySelectorAll("[data-path-goto]")) {
    const target = proofs.find(p => p.id === b.getAttribute("data-path-goto"));
    if (!target) { pathOk = false; pathDetail = `unknown path target ${b.getAttribute("data-path-goto")}`; break; }
    b.click(); await settle(page); page.pumpFrames(2); pathCount++;
    if (!detailView.classList.contains("active") || !text(detailView).includes(titleFrag(target))) {
      pathOk = false; pathDetail = `path link to ${target.id} did not land`; break;
    }
  }
  check("journey-links-land", pathOk && pathCount > 0,
    `count=${pathCount} ${pathDetail}`);

  // Detail controls: levels, step mode, copy citation.
  sandbox.openDetail("sqrt2", "explore");
  await settle(page); page.pumpFrames(2);
  const lvl4 = detailView.querySelector('[data-level="4"]');
  if (lvl4) lvl4.click();
  page.pumpFrames(2);
  const lvlOk = !!lvl4 && text(detailView).includes("Lean 4 Code (L4)");
  const citeBtn = detailView.querySelector("[data-copy-citation]");
  if (citeBtn) citeBtn.click();
  await new Promise(r => setImmediate(r));
  page.pumpFrames(2);
  const citeOk = !!citeBtn && page.clipboardWrites.some(w => w.includes("MN-THM"));
  check("detail-controls",
    lvlOk && citeOk,
    `level4=${lvlOk} citationCopied=${citeOk} writes=${page.clipboardWrites.length}`);

  // Monograph Phase 1: Archive catalogue renders 42 rows,
  // facets filter, row opens its record; no observatory.
  const catRows = doc.querySelectorAll("[data-cat-row]");
  check("mono-catalogue",
    catRows.length === EXPECTED && !byId("obs-canvas") &&
    !!byId("cat-q") && !!byId("cat-field"),
    `rows=${catRows.length}`);
  const catQ = byId("cat-q");
  if (catQ) { catQ.value = "riemann"; page.fire(catQ, "input"); }
  const visRows = catRows.filter(
    r => r.style.display !== "none").length;
  check("mono-catalogue-filter", visRows >= 1 && visRows < EXPECTED,
    `visible=${visRows}`);
  if (catQ) { catQ.value = ""; page.fire(catQ, "input"); }
  const firstRowBtn = catRows.length &&
    catRows[0].querySelector("[data-cat-open]");
  if (firstRowBtn) firstRowBtn.click();
  await settle(page); page.pumpFrames(3);
  check("mono-catalogue-open",
    detailView.classList.contains("active"),
    `detail active=${detailView.classList.contains("active")}`);
  sandbox.openDetail("bezout", "universe");
  await settle(page); page.pumpFrames(3);
  const dvText = text(detailView);
  const bigIdx = dvText.indexOf("The Big Idea");
  const formalIdx = dvText.indexOf("Formal statement");
  check("u2-sheet",
    bigIdx >= 0 && formalIdx >= 0 &&
    !!detailView.querySelector("[data-trust-pill]") &&
    !!detailView.querySelector(".depth-dial") &&
    !!detailView.querySelector("[data-knockout-local]") &&
    dvText.includes("Independent proof routes outside the recorded chain may still exist"),
    `big=${bigIdx} formal=${formalIdx}`);
  const watchSlot = detailView.querySelector("[data-watch-slot]");
  check("u2-watch-empty",
    !!watchSlot && watchSlot.hidden === true &&
    !detailView.querySelector(".watch-card"),
    `slot=${!!watchSlot} hidden=${watchSlot && watchSlot.hidden}`);
  const symBtn = detailView.querySelector(".sym");
  let symOk = !symBtn;
  if (symBtn) { symBtn.click(); page.pumpFrames(2);
    const pop = detailView.querySelector(".sym-pop");
    symOk = !!pop && pop.hidden === false && text(pop).length > 10; }
  check("u2-decoder", symOk, `sym=${!!symBtn}`);

  // Wow actions (existing contract).
  if (universeTab) universeTab.click();
  page.pumpFrames(3);
  const errBefore = page.pageerrors.length;
  const wowLandmark = byId("wow-landmark");
  if (wowLandmark) wowLandmark.click();
  await settle(page); page.pumpFrames(5);
  const inspector = byId("inspector");
  check("wow-landmark",
    !!wowLandmark && page.pageerrors.length === errBefore &&
    sandbox.selectedId === "riemann-hypothesis" &&
    sandbox.inspectorState && sandbox.inspectorState.tab === "evidence" &&
    !!inspector && text(inspector).includes("Riemann"),
    `selectedId=${sandbox.selectedId} tab=${sandbox.inspectorState && sandbox.inspectorState.tab} errors=${page.pageerrors.slice(errBefore).join(" | ")}`);
  const wowKnockout = byId("wow-knockout");
  if (wowKnockout) wowKnockout.click();
  page.pumpFrames(5);
  const banner = byId("knockout-banner");
  check("wow-knockout",
    !!wowKnockout && page.pageerrors.length === errBefore &&
    !!banner && banner.hidden === false && text(banner).includes("Bézout"),
    `banner=${banner ? "hidden=" + banner.hidden + " text=" + JSON.stringify(text(banner).slice(0, 80)) : "missing"} errors=${page.pageerrors.slice(errBefore).join(" | ")}`);
  const wowBeginner = byId("wow-beginner");
  if (wowBeginner) wowBeginner.click();
  await settle(page); page.pumpFrames(5);
  const sqrt2 = proofs.find(p => p.id === "sqrt2") || {};
  check("wow-beginner",
    !!wowBeginner && page.pageerrors.length === errBefore &&
    !!detailView && detailView.classList.contains("active") &&
    text(detailView).includes(titleFrag(sqrt2)),
    `detail active=${detailView && detailView.classList.contains("active")} errors=${page.pageerrors.slice(errBefore).join(" | ")}`);
  if (universeTab) universeTab.click();
  page.pumpFrames(5);

  // Generic sweep: every button/input/select responds without error.
  const sweepErr0 = page.pageerrors.length;
  const sweepBad = [];
  const allButtons = doc.querySelectorAll("button");
  for (const b of allButtons) {
    const before = page.pageerrors.length;
    try { b.click(); } catch (e) { page.pageerrors.push("sweep click: " + (e && e.message)); }
    page.pumpFrames(1);
    if (page.pageerrors.length > before) {
      sweepBad.push((b.getAttribute("id") || b.className || text(b).slice(0, 24)) +
        ": " + page.pageerrors[before]);
    }
    if (sweepBad.length >= 5) break;
  }
  for (const inp of doc.querySelectorAll("input, select")) {
    const before = page.pageerrors.length;
    page.fire(inp, inp.tagName === "SELECT" ? "change" : "input");
    page.pumpFrames(1);
    if (page.pageerrors.length > before) {
      sweepBad.push((inp.getAttribute("id") || inp.tagName) + ": " + page.pageerrors[before]);
    }
    if (sweepBad.length >= 5) break;
  }
  await settle(page); // flush gated detail/inspector renders
  check("every-control-responds",
    sweepBad.length === 0 && page.pageerrors.length === sweepErr0,
    `buttons=${allButtons.length} bad=${sweepBad.join(" | ")}`);
  if (universeTab) universeTab.click();
  page.pumpFrames(3);

  // Keyboard focus reaches controls.
  const focusTargets = [...doc.querySelectorAll(".nav-btn"),
    byId("search-input"), byId("graph-search"),
    byId("wow-landmark"), byId("zoom-in")].filter(Boolean);
  let focusOk = focusTargets.length >= 8, focusDetail = `targets=${focusTargets.length}`;
  for (const el of focusTargets) {
    el.focus();
    if (doc.activeElement !== el) {
      focusOk = false;
      focusDetail = `focus did not land on ${el.getAttribute("id") || el.className}`;
      break;
    }
  }
  const mirrorBtn = doc.querySelector(".graph-mirror-btn, .graph-mirror-pill");
  if (mirrorBtn) {
    mirrorBtn.focus();
    if (doc.activeElement !== mirrorBtn) { focusOk = false; focusDetail = "graph mirror control not focusable"; }
  }
  check("keyboard-focus-reachable", focusOk, focusDetail);

  // Atmosphere lifecycle + phone scroll-gesture safety.
  // Rendered-width section sweep: all 13 nav items work; plate controls exist.
  {
    const btns13 = doc.querySelectorAll(".bottom-bar .nav-btn");
    let ok13 = btns13.length === 13; const seen13 = [];
    for (const btn of btns13) {
      const view = btn.getAttribute("data-view");
      const action = btn.getAttribute("data-action");
      const label = text(btn).trim();
      if (view) {
        await timeTabSwitch(view, () => btn.click());
        const el = byId("view-" + view);
        const active = !!(el && el.classList.contains("active"));
        seen13.push(label + ":" + (active ? "active" : "inactive"));
        if (!active) ok13 = false;
      } else if (btn.hasAttribute("data-fullmap-btn")) {
        btn.click(); page.pumpFrames(3);
        const ok = !!byId("graph-stage");
        seen13.push(label + ":" + (ok ? "graph-stage" : "missing")); if (!ok) ok13 = false;
      } else if (action === "ask") {
        btn.click(); page.pumpFrames(3);
        const ok = !!byId("ask-input");
        seen13.push(label + ":" + (ok ? "ask-ready" : "missing")); if (!ok) ok13 = false;
      } else if (action === "reset") {
        seen13.push(label + ":present-not-clicked");
      } else { seen13.push(label + ":unknown"); ok13 = false; }
    }
    const plateControls = ["zoom-in","zoom-out","zoom-reset","graph-search"].filter(id => byId(id));
    check(`rendered-${sandbox.innerWidth}-13-sections-plate-controls`, ok13 && plateControls.length === 4 && page.pageerrors.length === 0, seen13.join(",") + " plate=" + plateControls.join(",") + " errors=" + page.pageerrors.slice(0,2).join("|"));
  }
  const drawsAtStart = page.drawCalls();
  check("atmosphere-draws", drawsAtStart > 0, `drawCalls=${drawsAtStart}`);
  if (exploreTab) exploreTab.click();
  if (stage) stage._rect = { width: 0, height: 0, left: 0, top: 0, right: 0, bottom: 0, x: 0, y: 0 };
  page.fireObservers();
  page.pumpFrames(15);
  check("atmosphere-zero-spin-deferred", page.pendingRaf() === 0,
    `pending rAF while deferred=${page.pendingRaf()}`);
  const drawsWhenDeferred = page.drawCalls();
  // Fix pass 2: showView('universe') itself must re-kick the
  // atmosphere (explicit kickAtmo), before any observer
  // fires. Stage rect is restored first (activation lays the
  // stage out synchronously in a real browser).
  if (stage) stage._rect = { width: 1000, height: 600, left: 0, top: 0, right: 1000, bottom: 600, x: 0, y: 0 };
  if (universeTab) universeTab.click();
  check("showview-kicks-atmosphere", page.pendingRaf() > 0,
    `pendingRaf right after universe tab click=${page.pendingRaf()}`);
  page.fireObservers();
  page.pumpFrames(15);
  check("atmosphere-resumes",
    page.drawCalls() > drawsWhenDeferred && page.pendingRaf() > 0,
    `draws deferred=${drawsWhenDeferred} after return=${page.drawCalls()} pendingRaf=${page.pendingRaf()}`);
  // Fix pass 3 (RSI-11 recorded-interaction evidence):
  // rain must resume after a visibility hide/show cycle
  // (document.hidden true -> false + visibilitychange),
  // not only after tab switches.
  {
    doc.hidden = true;
    page.fire(doc, "visibilitychange");
    page.pumpFrames(10);
    const drawsHidden = page.drawCalls();
    doc.hidden = false;
    page.fire(doc, "visibilitychange");
    page.pumpFrames(15);
    check("rain-resumes-after-visibility",
      page.drawCalls() > drawsHidden && page.pendingRaf() > 0,
      `draws hidden=${drawsHidden} after show=${page.drawCalls()} pendingRaf=${page.pendingRaf()}`);
  }
  // Rain-resume fix (9 Dec live re-check, item 3): motion
  // must SUSTAIN after a tab return under adverse
  // orderings, not merely draw once. Ordering modelled:
  // Universe tab clicked while the stage rect is still
  // 0-size (synchronous kick evaluated pre-layout), rect
  // restored afterwards, and NO observer delivery — only
  // the next-frame kick retry can restart the loop.
  // Sustained motion = draw calls keep growing across
  // two consecutive 30-frame windows with a live rAF.
  {
    if (exploreTab) exploreTab.click();
    if (stage) stage._rect = { width: 0, height: 0, left: 0, top: 0, right: 0, bottom: 0, x: 0, y: 0 };
    page.fireObservers();
    page.pumpFrames(10);
    const zeroSpin = page.pendingRaf() === 0;
    if (universeTab) universeTab.click();
    if (stage) stage._rect = { width: 1000, height: 600, left: 0, top: 0, right: 1000, bottom: 600, x: 0, y: 0 };
    page.pumpFrames(30);
    const callsWinA = page.drawCalls();
    const rafWinA = page.pendingRaf();
    page.pumpFrames(30);
    const callsWinB = page.drawCalls();
    const rafWinB = page.pendingRaf();
    check("rain-motion-resumes-after-tab-return",
      zeroSpin && callsWinB > callsWinA && rafWinA > 0 && rafWinB > 0,
      `zeroSpin=${zeroSpin} callsA=${callsWinA} callsB=${callsWinB} rafA=${rafWinA} rafB=${rafWinB}`);
  }
  // Rain fall speed must be perceptible (9 Dec live
  // re-check run 2: old 10-20px/s measured near-static).
  // Pure rainColumn: mean descent over 1s across the 16
  // columns (mod span) must clear 24px/s, slowest column
  // 20px/s.
  {
    const rc = sandbox.MathnetGraph && sandbox.MathnetGraph.pure &&
      sandbox.MathnetGraph.pure.rainColumn;
    let speedOk = false, speedDetail = "rainColumn missing";
    if (rc) {
      const span = 480 + 180;
      const speeds = [];
      for (let c = 0; c < 16; c++) {
        const y0 = rc(c, 100000, 480).headY;
        const y1 = rc(c, 101000, 480).headY;
        speeds.push(((y1 - y0) % span + span) % span);
      }
      const mean = speeds.reduce((a, b) => a + b, 0) / speeds.length;
      const min = Math.min(...speeds);
      speedOk = mean >= 24 && min >= 20;
      speedDetail = `mean=${mean.toFixed(1)}px/s min=${min.toFixed(1)}px/s`;
    }
    check("rain-fall-speed-perceptible", speedOk, speedDetail);
  }
  // Gemini audit blocker 3 (RSI-21 proxies): execute the
  // recovery branches the tab-return ordering does not —
  // (a) ResizeObserver/IntersectionObserver return-path
  // kick with NO tab click, (b) pageshow (bfcache) kick,
  // (c) atmoTick draw-error recovery + 3-error storm cap.
  {
    if (exploreTab) exploreTab.click();
    if (stage) stage._rect = { width: 0, height: 0, left: 0, top: 0, right: 0, bottom: 0, x: 0, y: 0 };
    page.fireObservers();
    page.pumpFrames(10);
    const zeroSpinObs = page.pendingRaf() === 0;
    const drawsObs0 = page.drawCalls();
    if (stage) stage._rect = { width: 1000, height: 600, left: 0, top: 0, right: 1000, bottom: 600, x: 0, y: 0 };
    page.fireObservers(); // observer return path ONLY — no tab click
    page.pumpFrames(30);
    check("rain-resumes-on-observer-return",
      zeroSpinObs && page.drawCalls() > drawsObs0 && page.pendingRaf() > 0,
      `zeroSpin=${zeroSpinObs} draws ${drawsObs0}->${page.drawCalls()} pendingRaf=${page.pendingRaf()}`);
  }
  {
    if (exploreTab) exploreTab.click();
    if (stage) stage._rect = { width: 0, height: 0, left: 0, top: 0, right: 0, bottom: 0, x: 0, y: 0 };
    page.fireObservers();
    page.pumpFrames(10);
    const zeroSpinPs = page.pendingRaf() === 0;
    const drawsPs0 = page.drawCalls();
    if (stage) stage._rect = { width: 1000, height: 600, left: 0, top: 0, right: 1000, bottom: 600, x: 0, y: 0 };
    page.fireWindow("pageshow"); // bfcache restore ONLY — no observers, no tab click
    page.pumpFrames(30);
    check("rain-resumes-on-pageshow",
      zeroSpinPs && page.drawCalls() > drawsPs0 && page.pendingRaf() > 0,
      `zeroSpin=${zeroSpinPs} draws ${drawsPs0}->${page.drawCalls()} pendingRaf=${page.pendingRaf()}`);
    if (universeTab) universeTab.click();
    page.pumpFrames(5);
  }
  {
    const cv = stage ? stage.querySelector("canvas") : null;
    const ctx2d = cv ? cv.getContext("2d") : null;
    let recOk = false, recDetail = "canvas ctx missing";
    let capOk = false, capDetail = "canvas ctx missing";
    if (ctx2d) {
      const origFillText = ctx2d.fillText;
      // One transient draw() throw: loop must recover.
      let throwsLeft = 1;
      ctx2d.fillText = function (...a) {
        if (throwsLeft-- > 0) throw new Error("injected draw fault");
        return origFillText.apply(this, a);
      };
      const errRec0 = page.pageerrors.length;
      const drawsRec0 = page.drawCalls();
      page.pumpFrames(15);
      recOk = page.pageerrors.length > errRec0 &&
        page.drawCalls() > drawsRec0 && page.pendingRaf() > 0;
      recDetail = `errors +${page.pageerrors.length - errRec0} draws ${drawsRec0}->${page.drawCalls()} pendingRaf=${page.pendingRaf()}`;
      // Persistent draw() throw: storm cap stops the loop
      // after 3 consecutive errors (no 60fps exception storm).
      ctx2d.fillText = function () { throw new Error("injected draw fault"); };
      const errCap0 = page.pageerrors.length;
      page.pumpFrames(12);
      const errDelta = page.pageerrors.length - errCap0;
      capOk = page.pendingRaf() === 0 && errDelta >= 1 && errDelta <= 5;
      capDetail = `rAF errors +${errDelta} over 12 frames pendingRaf=${page.pendingRaf()}`;
      ctx2d.fillText = origFillText;
      page.fireWindow("pageshow"); // revive for later checks
      page.pumpFrames(10);
    }
    check("atmo-recovers-after-one-draw-error", recOk, recDetail);
    check("atmo-storm-cap-stops-after-3-errors", capOk, capDetail);
  }
  // Frame cost with the atmosphere running.
  const frameT0 = Date.now();
  page.pumpFrames(60);
  perf.frameAvgMs = (Date.now() - frameT0) / 60;
  // Scroll gesture: pointercancel (browser takes the vertical
  // scroll under touch-action:pan-y) must clear pan state so a
  // later move cannot drag the graph or throw.
  if (atmoBox) { atmoBox.checked = false; page.fire(atmoBox, "change"); }
  page.pumpFrames(10);
  const canvas = stage ? stage.querySelector("canvas") : null;
  let scrollOk = !!canvas, scrollDetail = "no canvas";
  if (canvas) {
    const errB = page.pageerrors.length;
    page.fire(canvas, "pointerdown", { pointerId: 7, clientX: 120, clientY: 120, pointerType: "touch", buttons: 1 });
    page.fire(canvas, "pointermove", { pointerId: 7, clientX: 122, clientY: 190, pointerType: "touch", buttons: 1 });
    page.fire(canvas, "pointercancel", { pointerId: 7, clientX: 122, clientY: 190, pointerType: "touch", buttons: 0 });
    page.pumpFrames(3);
    const drawsAfterCancel = page.drawCalls();
    page.fire(canvas, "pointermove", { pointerId: 7, clientX: 122, clientY: 320, pointerType: "touch", buttons: 1 });
    page.pumpFrames(3);
    scrollOk = page.pageerrors.length === errB &&
      page.drawCalls() === drawsAfterCancel;
    scrollDetail = `draws after cancel=${drawsAfterCancel} after stray move=${page.drawCalls()} errors=${page.pageerrors.slice(errB).join(" | ")}`;
  }
  check("phone-scroll-gesture-safe", scrollOk, scrollDetail);

  // Zoomed-state scroll escape (fix pass 2): with the graph
  // zoomed, a vertical one-finger touch drag starting on the
  // canvas must NOT pan/drag the graph (the page scroll owns
  // it); a horizontal drag still pans; pinch still zooms;
  // the Move-graph toggle captures touch for full pan.
  if (canvas && stage) {
    // The every-control sweep above clicks graph-move too;
    // pin the starting state explicitly (page-scroll-first).
    sandbox.MathnetGraph.setMoveMode(false);
    if (byId("zoom-in")) byId("zoom-in").click();
    page.pumpFrames(5);
    const zoomedNow = stage.classList.contains("graph-zoomed");
    const errZ = page.pageerrors.length;
    // Pan/drag draws are synchronous in the pointer
    // handlers, so measure them without pumping frames:
    // a still-running camera animation would otherwise
    // pollute the counts. settle() drains animations and
    // queued redraws before each measurement.
    const touchDrag = (id, x0, y0, x1, y1) => {
      page.fire(canvas, "pointerdown", { pointerId: id, clientX: x0, clientY: y0, pointerType: "touch", buttons: 1 });
      page.fire(canvas, "pointermove", { pointerId: id, clientX: (x0 + x1) / 2, clientY: (y0 + y1) / 2, pointerType: "touch", buttons: 1 });
      page.fire(canvas, "pointermove", { pointerId: id, clientX: x1, clientY: y1, pointerType: "touch", buttons: 1 });
      page.fire(canvas, "pointerup", { pointerId: id, clientX: x1, clientY: y1, pointerType: "touch", buttons: 0 });
    };
    const settle = () => {
      for (let i = 0; i < 90 && page.pendingRaf() > 0; i++) {
        page.pumpFrames(1);
      }
    };
    settle();
    let d0 = page.drawCalls();
    touchDrag(21, 300, 400, 304, 160); // vertical: page scroll owns it
    const vertDraws = page.drawCalls() - d0;
    settle();
    d0 = page.drawCalls();
    touchDrag(22, 300, 300, 520, 306); // horizontal: graph pans
    const horizDraws = page.drawCalls() - d0;
    check("zoomed-scroll-escape",
      zoomedNow && vertDraws === 0 && horizDraws > 0 &&
      page.pageerrors.length === errZ,
      `zoomed=${zoomedNow} verticalDragDraws=${vertDraws} horizontalDragDraws=${horizDraws} errors=${page.pageerrors.slice(errZ).join(" | ")}`);
    // Pinch still zooms while page-scroll-first.
    settle();
    d0 = page.drawCalls();
    page.fire(canvas, "pointerdown", { pointerId: 31, clientX: 400, clientY: 300, pointerType: "touch", buttons: 1 });
    page.fire(canvas, "pointerdown", { pointerId: 32, clientX: 500, clientY: 300, pointerType: "touch", buttons: 1 });
    page.fire(canvas, "pointermove", { pointerId: 32, clientX: 580, clientY: 300, pointerType: "touch", buttons: 1 });
    page.fire(canvas, "pointerup", { pointerId: 32, clientX: 580, clientY: 300, pointerType: "touch", buttons: 0 });
    page.fire(canvas, "pointerup", { pointerId: 31, clientX: 400, clientY: 300, pointerType: "touch", buttons: 0 });
    check("pinch-zoom-still-works",
      page.drawCalls() > d0 && page.pageerrors.length === errZ,
      `pinchDraws=${page.drawCalls() - d0} errors=${page.pageerrors.slice(errZ).join(" | ")}`);
    // Move toggle captures touch: vertical drag now pans.
    const moveBtn = byId("graph-move");
    if (moveBtn) moveBtn.click();
    page.pumpFrames(2);
    const moveOn = stage.classList.contains("graph-moving") &&
      !!moveBtn && moveBtn.getAttribute("aria-pressed") === "true" &&
      sandbox.MathnetGraph.getMoveMode() === true;
    settle();
    d0 = page.drawCalls();
    touchDrag(23, 300, 400, 304, 160);
    const moveVertDraws = page.drawCalls() - d0;
    if (moveBtn) moveBtn.click();
    page.pumpFrames(2);
    const moveOff = !stage.classList.contains("graph-moving") &&
      !!moveBtn && moveBtn.getAttribute("aria-pressed") === "false" &&
      sandbox.MathnetGraph.getMoveMode() === false;
    settle();
    d0 = page.drawCalls();
    touchDrag(24, 300, 400, 304, 160);
    const offVertDraws = page.drawCalls() - d0;
    check("move-graph-toggle",
      moveOn && moveVertDraws > 0 && moveOff && offVertDraws === 0 &&
      page.pageerrors.length === errZ,
      `moveOn=${moveOn} moveVerticalDraws=${moveVertDraws} moveOff=${moveOff} offVerticalDraws=${offVertDraws} errors=${page.pageerrors.slice(errZ).join(" | ")}`);
    if (byId("zoom-reset")) byId("zoom-reset").click();
    page.pumpFrames(40);
  }
  if (atmoBox) { atmoBox.checked = true; page.fire(atmoBox, "change"); }
  page.pumpFrames(5);

  // Wow dismissal + persistence across reload.
  const strip = byId("wow-strip");
  const wowDismiss = byId("wow-dismiss");
  if (wowDismiss) wowDismiss.click();
  page.pumpFrames(3);
  let prefs = {};
  try { prefs = JSON.parse(storage.get("mathnet_prefs_v1") || "{}"); } catch (e) { /* asserted below */ }
  check("wow-dismiss",
    !!strip && strip.hidden === true && prefs.wowDismissed === true,
    `strip.hidden=${strip && strip.hidden} prefs.wowDismissed=${prefs.wowDismissed}`);
  const page2 = loadPage(storage);
  await new Promise(r => setImmediate(r));
  const strip2 = page2.doc.getElementById("wow-strip");
  const cards2 = page2.doc.getElementById("cards");
  const browse2 = page2.doc.querySelector(
    '.rail-nav .nav-btn[data-view="explore"]');
  if (browse2) browse2.click();
  page2.pumpFrames(2);
  check("reload-dismissal-persists",
    page2.pageerrors.length === 0 && !!strip2 && strip2.hidden === true &&
    page2.doc.querySelectorAll("[data-cat-row]").length === EXPECTED,
    `errors=${page2.pageerrors.slice(0, 2).join(" | ")} strip.hidden=${strip2 && strip2.hidden} cards=${cards2 ? cards2.querySelectorAll(".card").length : "missing"}`);
  // Wow-dismissal hardening (9 Dec live re-check, item
  // 5): dismissal must survive a corrupt/older prefs
  // JSON via the dedicated mirror key, and the dismiss
  // write must set that mirror key.
  check("wow-dismiss-mirror-key",
    storage.get("mathnet-wow-dismissed") === "1",
    `mirror=${storage.get("mathnet-wow-dismissed")}`);
  {
    const corrupt = new Map(storage);
    corrupt.set("mathnet_prefs_v1", "{corrupt-json");
    const pageW = loadPage(corrupt);
    await new Promise(r => setImmediate(r));
    const strip3 = pageW.doc.getElementById("wow-strip");
    check("wow-dismissal-survives-corrupt-prefs",
      pageW.pageerrors.length === 0 && !!strip3 && strip3.hidden === true,
      `errors=${pageW.pageerrors.slice(0, 2).join(" | ")} strip.hidden=${strip3 && strip3.hidden}`);
  }
  // Gemini audit blocker 3: older-schema VALID JSON with
  // no wowDismissed key ({"theme":"dark"}) — the mirror
  // key must be honoured via the raw hasOwnProperty
  // check, and without the mirror the strip must show
  // (proving the mirror, not the theme, hides it).
  {
    const older = new Map(storage);
    older.set("mathnet_prefs_v1", '{"theme":"dark"}');
    // Snapshot the no-mirror variant BEFORE loading the
    // mirror page: that load rewrites the prefs JSON in
    // its map (reveal completion persists seenReveal),
    // which would smuggle wowDismissed:true across.
    const olderNoMirror = new Map(older);
    olderNoMirror.delete("mathnet-wow-dismissed");
    const pageO = loadPage(older);
    await new Promise(r => setImmediate(r));
    const stripO = pageO.doc.getElementById("wow-strip");
    const pageO2 = loadPage(olderNoMirror);
    await new Promise(r => setImmediate(r));
    const stripO2 = pageO2.doc.getElementById("wow-strip");
    check("wow-dismissal-survives-older-schema-prefs",
      pageO.pageerrors.length === 0 && !!stripO && stripO.hidden === true &&
      pageO2.pageerrors.length === 0 && !!stripO2 && stripO2.hidden === false,
      `withMirror strip.hidden=${stripO && stripO.hidden} errors=${pageO.pageerrors.slice(0, 2).join(" | ")}; noMirror strip.hidden=${stripO2 && stripO2.hidden} errors=${pageO2.pageerrors.slice(0, 2).join(" | ")}`);
  }
  // Gemini audit blocker 3: resetPrefs() must clear the
  // mathnet-wow-dismissed mirror so the strip reappears
  // on the next load (spec (e)6 clean clearance).
  {
    const rst = new Map(storage);
    const pageR = loadPage(rst);
    await new Promise(r => setImmediate(r));
    pageR.sandbox.MathnetPrefs.reset();
    const cleared = !rst.has("mathnet-wow-dismissed") &&
      !rst.has("mathnet_prefs_v1");
    const pageR2 = loadPage(rst);
    await new Promise(r => setImmediate(r));
    const stripR = pageR2.doc.getElementById("wow-strip");
    check("reset-prefs-clears-wow-mirror",
      cleared && pageR2.pageerrors.length === 0 &&
      !!stripR && stripR.hidden === false,
      `cleared=${cleared} mirror=${rst.get("mathnet-wow-dismissed")} strip.hidden=${stripR && stripR.hidden} errors=${pageR2.pageerrors.slice(0, 2).join(" | ")}`);
  }

  /* ---- Phase D: deep links ---- */
  async function deepLink(hash, wantView, wantText) {
    const pg = loadPage(new Map(), hash);
    await settle(pg);
    const v = pg.doc.getElementById("view-" + wantView);
    const ok = pg.pageerrors.length === 0 && !!v &&
      v.classList.contains("active") &&
      (!wantText || v.textContent.includes(wantText));
    return { ok, detail: `hash=${hash} view=${wantView} errors=${pg.pageerrors.slice(0, 2).join(" | ")}` };
  }
  const pnt = proofs.find(p => p.mnId === "MN-THM-000041") || {};
  const dlResults = [];
  dlResults.push(await deepLink("#proof=MN-THM-000041", "detail", titleFrag(pnt)));
  dlResults.push(await deepLink("#proof=sqrt2", "detail", titleFrag(sqrt2)));
  dlResults.push(await deepLink("#view=explore", "explore", null));
  dlResults.push(await deepLink("#view=journey", "journey", null));
  dlResults.push(await deepLink("#lab=RL-001", "lab", null));
  dlResults.push(await deepLink("#ai=AI-001", "ai", null));
  dlResults.push(await deepLink("#proof=no-such-record", "universe", null));
  dlResults.push(await deepLink("#view=browse", "explore", null));
  dlResults.push(await deepLink("#view=map", "universe", null));
  dlResults.push(await deepLink("#view=ask", "universe", null));
  dlResults.push(await deepLink("#view=graph", "universe", null));
  dlResults.push(await deepLink("#realm=number-theory", "explore", null));
  dlResults.push(await deepLink("#realm=Algebra%20%26%20series", "explore", null));
  dlResults.push(await deepLink("#realm=no-such-realm", "explore", null));
  const dlBad = dlResults.filter(r => !r.ok);
  check("deep-links-land", dlBad.length === 0,
    dlBad.map(r => r.detail).join(" | "));
  // hashchange routing on the live page.
  sandbox.location.hash = "#view=journey";
  page.fireWindow("hashchange");
  page.pumpFrames(2);
  check("hashchange-routes",
    !!byId("view-journey") && byId("view-journey").classList.contains("active"),
    `journey active=${byId("view-journey") && byId("view-journey").classList.contains("active")}`);

  // Anchor-aware router (fix pass 2): element-id hashes
  // scroll to the element (activating its owning view) and
  // never reroute to Universe; unknown anchors keep the
  // Universe fallback.
  {
    const pgA = loadPage(new Map(), "#ai-src-AI-001-primary");
    await settle(pgA);
    const elA = pgA.doc.getElementById("ai-src-AI-001-primary");
    const vAi = pgA.doc.getElementById("view-ai");
    const vUni = pgA.doc.getElementById("view-universe");
    check("anchor-hash-scrolls-not-reroutes",
      pgA.pageerrors.length === 0 && !!elA &&
      (elA._scrolledIntoView || 0) >= 1 &&
      !!vAi && vAi.classList.contains("active") &&
      !!vUni && !vUni.classList.contains("active") &&
      pgA.sandbox.location.hash === "#ai-src-AI-001-primary",
      `errors=${pgA.pageerrors.slice(0, 2).join(" | ")} scrolled=${elA && elA._scrolledIntoView} aiActive=${vAi && vAi.classList.contains("active")} universeActive=${vUni && vUni.classList.contains("active")} hash=${pgA.sandbox.location.hash}`);
    // Same on the live page via hashchange (in-page anchor
    // click): journey is active; the AI source anchor must
    // activate AI and scroll, not jump to Universe.
    sandbox.location.hash = "#ai-src-AI-002-corroborating";
    page.fireWindow("hashchange");
    await settle(page);
    const elB = byId("ai-src-AI-002-corroborating");
    check("anchor-hashchange-scrolls",
      !!elB && (elB._scrolledIntoView || 0) >= 1 &&
      !!byId("view-ai") && byId("view-ai").classList.contains("active") &&
      sandbox.location.hash === "#ai-src-AI-002-corroborating",
      `scrolled=${elB && elB._scrolledIntoView} aiActive=${byId("view-ai") && byId("view-ai").classList.contains("active")} hash=${sandbox.location.hash}`);
    const pgU = loadPage(new Map(), "#no-such-anchor-xyz");
    await settle(pgU);
    const vU = pgU.doc.getElementById("view-universe");
    check("unknown-anchor-fallback",
      pgU.pageerrors.length === 0 && !!vU &&
      vU.classList.contains("active"),
      `errors=${pgU.pageerrors.slice(0, 2).join(" | ")} universeActive=${vU && vU.classList.contains("active")}`);
  }

  // U1 hash-route specifics: map focuses the stage, ask
  // focuses the Ask input, realm pre-filters Browse, an
  // unknown proof shows the friendly notice.
  {
    const pgM = loadPage(new Map(), "#view=map");
    await new Promise(r => setImmediate(r));
    check("hash-route-map",
      pgM.pageerrors.length === 0 &&
      pgM.doc.getElementById("view-universe").classList.contains("active") &&
      pgM.doc.activeElement === pgM.doc.getElementById("graph-stage"),
      `errors=${pgM.pageerrors.slice(0, 2).join(" | ")} focus=${pgM.doc.activeElement && pgM.doc.activeElement.getAttribute("id")}`);
    const pgK = loadPage(new Map(), "#view=ask");
    await new Promise(r => setImmediate(r));
    check("hash-route-ask",
      pgK.pageerrors.length === 0 &&
      pgK.doc.getElementById("view-universe").classList.contains("active") &&
      pgK.doc.activeElement === pgK.doc.getElementById("ask-input"),
      `errors=${pgK.pageerrors.slice(0, 2).join(" | ")} focus=${pgK.doc.activeElement && pgK.doc.activeElement.getAttribute("id")}`);
    const pgR = loadPage(new Map(), "#realm=geometry");
    await new Promise(r => setImmediate(r));
    const wantGeom = proofs.filter(p => p.field === "Geometry").length;
    check("hash-route-realm",
      pgR.pageerrors.length === 0 &&
      pgR.doc.getElementById("search-field").value === "Geometry" &&
      pgR.doc.querySelectorAll("#cards .card").length === wantGeom,
      `field=${pgR.doc.getElementById("search-field").value} cards=${pgR.doc.querySelectorAll("#cards .card").length} want=${wantGeom}`);
    const pgN = loadPage(new Map(), "#proof=no-such-record");
    await new Promise(r => setImmediate(r));
    const notice = pgN.doc.getElementById("route-notice");
    check("hash-route-unknown-proof-notice",
      pgN.pageerrors.length === 0 && !!notice &&
      notice.hidden === false &&
      notice.textContent.includes("No proven record matches") &&
      notice.textContent.includes("Search proofs") &&
      notice.textContent.includes("Universe Home"),
      `notice hidden=${notice && notice.hidden} text=${notice && JSON.stringify(notice.textContent.slice(0, 80))}`);
  }

  // U1 search keys: "/" and Ctrl+K focus the active
  // view's search; "/" never steals from a typing field.
  {
    if (universeTab) universeTab.click();
    page.pumpFrames(2);
    page.fire(doc.body, "keydown", { key: "/" });
    const slashOk = doc.activeElement === byId("graph-search");
    page.fire(doc.body, "keydown", { key: "k", ctrlKey: true });
    const ctrlkOk = doc.activeElement === byId("graph-search");
    const gs = byId("graph-search");
    if (gs) gs.focus();
    page.fire(gs, "keydown", { key: "/" });
    const noSteal = doc.activeElement === gs;
    if (exploreTab) exploreTab.click();
    page.pumpFrames(2);
    page.fire(doc.body, "keydown", { key: "/" });
    const browseOk = doc.activeElement === byId("search-input");
    check("search-keys",
      slashOk && ctrlkOk && noSteal && browseOk &&
      page.pageerrors.filter(e => !e.includes("injected draw fault")).length === 0,
      `slash=${slashOk} ctrlk=${ctrlkOk} noSteal=${noSteal} browse=${browseOk} errors=${page.pageerrors.slice(0, 2).join(" | ")}`);
  }

  // U1 ticker/trust equality + collapse persistence.
  {
    const meanD = proofs.reduce((a, p) => a + p.depth, 0) / proofs.length;
    const meanS = Math.round(proofs.reduce((a, p) => a + p.strength, 0) / proofs.length);
    const tickText = text(byId("ticker-text"));
    const stripText = text(byId("trust-strip"));
    const detailText = text(byId("trust-detail"));
    check("ticker-equality",
      tickText.includes(`${EXPECTED} Established`) &&
      tickText.includes(`Depth ${meanD.toFixed(1)}/6`) &&
      tickText.includes(`Strength ${meanS}/100`) &&
      tickText.includes("Last Lean check:") &&
      stripText.includes(`${EXPECTED} proven`) &&
      detailText.includes("Last formal verification:") &&
      detailText.includes(`Mean Strength: ${meanS}/100`),
      `ticker=${JSON.stringify(tickText.slice(0, 120))}`);
    const strip = byId("trust-strip"), tDetail = byId("trust-detail");
    const trustBefore = tDetail ? tDetail.hidden : null;
    if (strip) strip.click();
    const trustMid = tDetail ? tDetail.hidden : null;
    if (strip) strip.click();
    check("trust-strip-expand",
      !!tDetail && trustMid !== trustBefore &&
      tDetail.hidden === trustBefore,
      `before=${trustBefore} mid=${trustMid} after=${tDetail && tDetail.hidden}`);
    const tStore = new Map();
    const pgT1 = loadPage(tStore);
    await new Promise(r => setImmediate(r));
    const tog1 = pgT1.doc.getElementById("ticker-toggle");
    if (tog1) tog1.click();
    // Null-guarded so a pre-U1 build (no ticker) records the
    // FAIL and still reaches the PERF emission — the v28
    // timing baseline needs the same instrument (Q6 parity).
    const tickEl1 = pgT1.doc.getElementById("ticker-text");
    const collapsed1 = !!tickEl1 && tickEl1.hidden === true;
    const pgT2 = loadPage(tStore);
    await new Promise(r => setImmediate(r));
    const tickEl2 = pgT2.doc.getElementById("ticker-text");
    check("ticker-collapse-persists",
      collapsed1 &&
      !!tickEl2 && tickEl2.hidden === true &&
      pgT2.pageerrors.length === 0,
      `collapsed=${collapsed1} reloadedHidden=${tickEl2 && tickEl2.hidden}`);
    // Restore affordance (Fix U1-2c): collapsing leaves a
    // visible keyboard-accessible "Show telemetry" button
    // (native <button>, aria-expanded=false) that restores
    // the ticker — never a Reset-Prefs-only path.
    const tog2 = pgT2.doc.getElementById("ticker-toggle");
    const restoreLabel = tog2 ? text(tog2) : "";
    const restoreExpanded = tog2 ?
      tog2.getAttribute("aria-expanded") : null;
    if (tog2) tog2.click();
    const restored = !!tickEl2 && tickEl2.hidden === false &&
      !!tog2 && text(tog2) === "Hide" &&
      tog2.getAttribute("aria-expanded") === "true";
    check("ticker-restore-affordance",
      !!tog2 && tog2.tagName === "BUTTON" &&
      restoreLabel === "Show telemetry" &&
      restoreExpanded === "false" && restored &&
      pgT2.pageerrors.length === 0,
      `label=${JSON.stringify(restoreLabel)} expanded=${restoreExpanded} restored=${restored}`);
  }

  // U1 corrupt/missing island isolation (Q8; v42 external
  // asset): a missing Lab island asset (404) fails loud
  // inside Lab only; healthy views keep working and the
  // banner persists on revisit.
  {
    const pgC = loadPage(new Map(), "#view=lab", null, url =>
      url.includes("island-lab-v45")
        ? Promise.resolve({ ok: false, status: 404,
            json: () => Promise.reject(new Error("404")),
            text: () => Promise.resolve("") })
        : null);
    await settle(pgC);
    const labSec = pgC.doc.getElementById("view-lab");
    const failBox = labSec ? labSec.querySelector(".mount-fail") : null;
    const uniBtn = pgC.doc.querySelector(
      '.rail-nav .nav-btn[data-view="universe"]');
    if (uniBtn) uniBtn.click();
    pgC.pumpFrames(2);
    const uniOk = pgC.doc.getElementById("view-universe")
      .classList.contains("active") &&
      pgC.doc.getElementById("graph-count").textContent
        .includes(`Showing ${EXPECTED} of ${EXPECTED}`);
    const labItem = pgC.doc.querySelector(
      '.rail-nav .nav-btn[data-view="lab"]');
    if (labItem) labItem.click();
    await settle(pgC);
    const stillFail = !!labSec.querySelector(".mount-fail");
    check("corrupt-island-isolation",
      !!failBox && failBox.textContent.includes("could not load") &&
      uniOk && stillFail && pgC.pageerrors.length === 0,
      `failBox=${!!failBox} uniOk=${uniOk} stillFail=${stillFail} errors=${pgC.pageerrors.slice(0, 2).join(" | ")}`);
  }

  // Boot failure path: a missing required node must surface
  // the visible banner, not a silent dead page.
  const brokenHtml = html.replace('id="cards"', 'id="cards-x"');
  const page3 = loadPage(new Map(), "", brokenHtml);
  await new Promise(r => setImmediate(r));
  const banner3 = page3.doc.getElementById("boot-fail-banner");
  check("boot-failure-banner",
    page3.sandbox.MATHNET_BOOT_OK === false &&
    !!banner3 && banner3.hidden === false &&
    banner3.textContent.includes("step 'data'") &&
    banner3.textContent.includes("Reload") &&
    banner3.textContent.includes("Reset local preferences") &&
    page3.pageerrors.length === 0,
    `ok=${page3.sandbox.MATHNET_BOOT_OK} banner=${banner3 ? JSON.stringify(banner3.textContent.slice(0, 90)) : "missing"} errors=${page3.pageerrors.slice(0, 2).join(" | ")}`);


  // v34 Q3 executed sandboxed-iframe test: window.self !==
  // window.top, window.print throws if invoked. Clicking
  // Study Sheet / Print must mount the populated sheet with
  // iframe guidance + working Copy + Close/Esc dismiss,
  // invoke print zero times, and throw zero errors.
  {
    let printCalls = 0;
    sandbox.top = { embedded: true };
    sandbox.print = () => {
      printCalls += 1;
      throw new Error("print blocked in iframe");
    };
    const errorsBefore = page.pageerrors.length;
    sandbox.openDetail("weil-conjectures", "explore");
    await settle(page); page.pumpFrames(2);
    const detailView = byId("view-detail");
    const sheetBtn = detailView
      ? detailView.querySelector("[data-study-sheet]") : null;
    let mounted = false, guidance = false, copied = false,
      closed = false, escClosed = false, liveOk = false;
    if (sheetBtn) {
      page.fire(sheetBtn, "click");
      page.pumpFrames(1);
      const wrap = detailView.querySelector("[data-study-wrap]");
      mounted = !!wrap && wrap.hidden === false &&
        wrap.innerHTML.includes("Weil") &&
        wrap.innerHTML.includes("Copy Study Sheet");
      guidance = !!wrap && wrap.innerHTML.includes(
        "Embedded view blocks automatic print dialogs");
      const copyBtn = wrap
        ? wrap.querySelector("[data-study-copy]") : null;
      const writesBefore = page.clipboardWrites.length;
      if (copyBtn) {
        page.fire(copyBtn, "click");
        await new Promise(r => setImmediate(r));
        copied = page.clipboardWrites.length > writesBefore &&
          page.clipboardWrites[page.clipboardWrites.length - 1]
            .includes("MN-THM-000051");
      }
      const live = wrap
        ? wrap.querySelector("[data-study-live]") : null;
      liveOk = !!live &&
        live.getAttribute("aria-live") === "polite" &&
        live.textContent.includes("copied");
      const closeBtn = wrap
        ? wrap.querySelector("[data-study-close]") : null;
      if (closeBtn) {
        page.fire(closeBtn, "click");
        closed = wrap.hidden === true;
      }
      // reopen + Esc dismiss
      page.fire(sheetBtn, "click");
      page.pumpFrames(1);
      if (wrap && wrap.hidden === false) {
        page.fire(wrap, "keydown", { key: "Escape" });
        escClosed = wrap.hidden === true;
      }
    }
    check("study-sheet-iframe",
      !!sheetBtn && mounted && guidance && copied && liveOk &&
        closed && escClosed && printCalls === 0 &&
        page.pageerrors.length === errorsBefore,
      `btn=${!!sheetBtn} mounted=${mounted} guidance=${guidance} copied=${copied} live=${liveOk} closed=${closed} esc=${escClosed} printCalls=${printCalls} newErrors=${page.pageerrors.length - errorsBefore}`);
    delete sandbox.top;
    delete sandbox.print;
  }

  // The atmo error-injection checks above deliberately
  // throw inside draw(); those exact injected faults are
  // the only pageerrors allowed — anything else fails.
  const unexpectedErrors = page.pageerrors.filter(
    e => !e.includes("injected draw fault"));
  check("no-pageerrors-throughout", unexpectedErrors.length === 0,
    unexpectedErrors.slice(0, 3).join(" | "));

  // R40-IDX parity: INDEXJSON was emitted at boot (above);
  // prove the query-engine fallback (index deleted) agrees
  // with the delegated path.
  {
    let parityOk = false, parityDetail = "";
    try {
      const data = { proofs: sandbox.PROOFS,
                     concepts: sandbox.CONCEPTS,
                     edges: sandbox.EDGES };
      const withIdx = sandbox.adjacency(data);
      const saved = sandbox.MATHNET_INDEX;
      sandbox.MATHNET_INDEX = undefined;
      const without = sandbox.adjacency(data);
      sandbox.MATHNET_INDEX = saved;
      parityOk = JSON.stringify(withIdx.prereqs) ===
        JSON.stringify(without.prereqs) &&
        JSON.stringify(withIdx.dependents) ===
          JSON.stringify(without.dependents);
      parityDetail = `with=${Object.keys(withIdx.prereqs || {}).length} without=${Object.keys(without.prereqs || {}).length}`;
    } catch (e) {
      parityDetail = "parity threw: " + (e && e.message);
    }
    check("index-fallback-parity", parityOk, parityDetail);
  }
  sampleLoad();
  perf.loadMax1 = Math.round(loadMax1 * 100) / 100;
  console.log(`LOADMAX load1max=${perf.loadMax1.toFixed(2)} cores=${os.cpus().length}`);
  console.log("PERF " + JSON.stringify(perf));
  console.log(`R35 load-time: ${pass} pass, ${fail} fail`);
  process.exitCode = fail ? 1 : 0;
}
main().catch(e => {
  console.log("FAIL harness-crash :: " + (e && e.stack || e));
  process.exit(1);
});
