/* MATHNET deterministic boot (Cycle 24 Theme live-check
 * fix pass; Gemini 100x review Step 1).
 *
 * The v28 live failure was a script-order regression:
 * load-time executions (renderCards, applyHash, labFilter)
 * ran ad-hoc during script eval, before every var they
 * read had been assigned, and the throw silently killed
 * the rest of the script block. This module replaces
 * ad-hoc ordering with a single deterministic boot:
 *
 *   MATHNET_BOOT.run() on DOMContentLoaded executes the
 *   steps below in explicit order. Listener *registration*
 *   still happens at eval (closures only, no execution
 *   dependency); every load-time *execution* runs here,
 *   after the whole script has been evaluated, with an
 *   assertion gate between steps. A failed assertion
 *   stops the boot and shows a visible banner naming the
 *   step — never a silent dead page.
 *
 * Steps: data (parse + freeze + required nodes) ->
 * hydrate (theme tokens + prefs + filter state) ->
 * indexes (adjacency + search) -> mount (renderer) ->
 * render (Explore cards, Lab filter, path steppers) ->
 * route (hash deep-link).
 *
 * The pure core (createBoot) is Node-tested in R35; the
 * browser half wires it to the page.
 */
"use strict";

/* ---------- pure core (Node-testable) ---------- */
function createBoot(onFail) {
  var steps = [];
  var log = [];
  var ran = false;
  function register(name, fn) {
    steps.push({ name: name, fn: fn });
  }
  function run() {
    if (ran) return log.length === steps.length;
    ran = true;
    for (var i = 0; i < steps.length; i++) {
      try {
        steps[i].fn();
        log.push(steps[i].name);
      } catch (e) {
        if (onFail) onFail(steps[i].name, e);
        return false;
      }
    }
    return true;
  }
  return {
    register: register,
    run: run,
    log: log,
    stepNames: function () {
      return steps.map(function (s) { return s.name; });
    }
  };
}

function bootAssert(cond, msg) {
  if (!cond) throw new Error(msg);
}

/* ---------- browser half ---------- */
function showBootBanner(step, err) {
  window.MATHNET_BOOT_OK = false;
  try {
    var banner = document.getElementById("boot-fail-banner");
    if (!banner) {
      banner = document.createElement("div");
      banner.id = "boot-fail-banner";
      banner.setAttribute("role", "alert");
      banner.style.cssText =
        "background:#5b1414;color:#ffe9e9;padding:14px 18px;" +
        "font:600 15px/1.5 system-ui,sans-serif;" +
        "border-bottom:3px solid #ff7b7b;position:relative;" +
        "z-index:9999";
      if (document.body && document.body.firstChild)
        document.body.insertBefore(banner, document.body.firstChild);
      else if (document.body) document.body.appendChild(banner);
    }
    banner.textContent = "";
    var msg = document.createElement("span");
    msg.textContent =
      "MATHNET hit a startup problem in step '" + step + "': " +
      (err && err.message ? err.message : String(err)) +
      ". Some parts of the page may not work — the evidence " +
      "records themselves are unaffected. Please reload; if " +
      "it persists, the fault is in this build, not your device.";
    banner.appendChild(msg);
    var actions = document.createElement("span");
    actions.className = "boot-fail-actions";
    var reloadBtn = document.createElement("button");
    reloadBtn.type = "button";
    reloadBtn.textContent = "Reload";
    reloadBtn.addEventListener("click", function () {
      window.location.reload();
    });
    var resetBtn = document.createElement("button");
    resetBtn.type = "button";
    resetBtn.textContent = "Reset local preferences";
    resetBtn.addEventListener("click", function () {
      try {
        if (window.MathnetPrefs && MathnetPrefs.reset)
          MathnetPrefs.reset();
        else {
          window.localStorage.removeItem("mathnet_prefs_v1");
          window.localStorage.removeItem("mathnet-wow-dismissed");
          window.localStorage.removeItem("mathnet-theme");
        }
      } catch (e) { /* storage unavailable: reload still helps */ }
      window.location.reload();
    });
    actions.appendChild(reloadBtn);
    actions.appendChild(resetBtn);
    banner.appendChild(actions);
    banner.hidden = false;
  } catch (e) { /* banner is best-effort; boot state is set */ }
  if (window.console && console.error)
    console.error("MATHNET_BOOT failed at step '" + step + "':", err);
}

var MATHNET_BOOT = null;
if (typeof window !== "undefined" &&
    typeof document !== "undefined") {
MATHNET_BOOT = createBoot(showBootBanner);
window.MATHNET_BOOT = MATHNET_BOOT;
window.MATHNET_BOOT_OK = false;
window.MATHNET_BOOT_LOG = MATHNET_BOOT.log;

MATHNET_BOOT.register("data", function () {
  bootAssert(typeof PROOFS !== "undefined" &&
    Array.isArray(PROOFS) && PROOFS.length > 0,
    "PROOFS data missing");
  bootAssert(typeof CONCEPTS !== "undefined" &&
    Array.isArray(CONCEPTS), "CONCEPTS data missing");
  bootAssert(typeof EDGES !== "undefined" &&
    Array.isArray(EDGES), "EDGES data missing");
  bootAssert(typeof NODES !== "undefined" && NODES &&
    typeof NODES === "object", "NODES data missing");
  var thmNodes = Object.keys(NODES).filter(function (k) {
    return NODES[k] && NODES[k].kind === "theorem";
  }).length;
  bootAssert(thmNodes === PROOFS.length,
    "NODES theorem count " + thmNodes + " != PROOFS " +
    PROOFS.length);
  bootAssert(typeof LAYER_META !== "undefined" &&
    Array.isArray(LAYER_META) && LAYER_META.length === 6,
    "LAYER_META evidence layers missing");
  bootAssert(typeof LEVEL_NAMES !== "undefined" &&
    Array.isArray(LEVEL_NAMES) && LEVEL_NAMES.length === 5,
    "LEVEL_NAMES missing");
  ["cards", "graph-stage", "graph-count",
"ask-input", "ask-btn", "inspector",
   "view-universe", "view-explore", "view-detail",
   "view-journey", "view-learn", "view-lean", "view-lab",
   "view-ai", "view-contribute", "search-input",
   "search-field", "explore-count", "wow-strip",
   /* v42: all U1 islands are external lazy assets
    * (fetched on first mount, zero boot fetch). */
   ].forEach(function (id) {
    bootAssert(document.getElementById(id),
      "required DOM node #" + id + " missing");
  });
  /* Freeze the record data: rendering and interaction
   * read records, never mutate them (interaction state
   * lives in detailState / prefs / graph pos copies). */
  Object.freeze(PROOFS); /* v45: array frozen, records unfrozen until lazy detail merge (loader freezes records) */
  [CONCEPTS, EDGES].forEach(function (arr) {
    arr.forEach(function (rec) {
      if (rec && typeof rec === "object") Object.freeze(rec);
    });
    Object.freeze(arr);
  });
});

MATHNET_BOOT.register("hydrate", function () {
  var theme = document.documentElement.getAttribute("data-theme");
  bootAssert(theme === "light" && !document.getElementById("theme-toggle"),
    "data-theme not hydrated (got " + theme + ")");
  var cs = window.getComputedStyle(document.documentElement);
  ["--bg", "--panel", "--cyan", "--phosphor", "--amber",
   "--red", "--ink"].forEach(function (tok) {
    bootAssert(cs.getPropertyValue(tok).trim() !== "",
      "theme token " + tok + " missing in " + theme + " theme");
  });
  bootAssert(window.MathnetPrefs &&
    typeof MathnetPrefs.get === "function",
    "MathnetPrefs missing");
  var prefs = MathnetPrefs.get();
  var wow = document.getElementById("wow-strip");
  bootAssert(wow.hidden === !!prefs.wowDismissed,
    "wow strip visibility does not match stored prefs");
  ["filter-field", "filter-technique"]
    .forEach(function (id) {
      var el = document.getElementById(id);
      bootAssert(el && typeof el.value === "string",
        "filter control #" + id + " not hydrated");
    });
});

MATHNET_BOOT.register("indexes", function () {
  var byId = {}, byMnId = {}, buildsOn = {}, usedBy = {},
    searchHay = {};
  var allIds = [];
  PROOFS.forEach(function (p) {
    byId[p.id] = p;
    byMnId[p.mnId] = p;
    buildsOn[p.id] = [];
    usedBy[p.id] = [];
    allIds.push(p.id);
    searchHay[p.id] = (p.title + " " + p.field + " " +
      p.statement + " " + p.plain + " " + p.technique +
      " " + p.source).toLowerCase();
  });
  CONCEPTS.forEach(function (c) { allIds.push(c.id); });
  EDGES.forEach(function (e) {
    if (buildsOn[e.to] && byId[e.from]) buildsOn[e.to].push(e.from);
    if (usedBy[e.from] && byId[e.to]) usedBy[e.from].push(e.to);
  });
  var adjOut = {}, adjIn = {};
  allIds.forEach(function (id) { adjOut[id] = []; adjIn[id] = []; });
  EDGES.forEach(function (e) {
    if (adjOut[e.from]) adjOut[e.from].push(e.to);
    if (adjIn[e.to]) adjIn[e.to].push(e.from);
  });
  allIds.forEach(function (id) {
    adjOut[id] = Array.from(new Set(adjOut[id])).sort();
    adjIn[id] = Array.from(new Set(adjIn[id])).sort();
  });
  function bfsCone(start, nextMap) {
    var dist = {}, queue = [start];
    dist[start] = 0;
    while (queue.length) {
      var cur = queue.shift();
      (nextMap[cur] || []).forEach(function (n) {
        if (dist[n] === undefined) {
          dist[n] = dist[cur] + 1;
          queue.push(n);
        }
      });
    }
    return Object.keys(dist).filter(function (id) {
      return id !== start;
    }).map(function (id) { return [id, dist[id]]; })
      .sort(function (a, b) {
        return a[1] - b[1] || (a[0] < b[0] ? -1 : a[0] > b[0] ? 1 : 0);
      });
  }
  var anc = {}, desc = {}, depth = {};
  allIds.forEach(function (id) {
    anc[id] = bfsCone(id, adjOut);
    desc[id] = bfsCone(id, adjIn);
  });
  var conceptSet = {};
  CONCEPTS.forEach(function (c) { conceptSet[c.id] = true; });
  function depthOf(id, seen) {
    if (depth[id] !== undefined) return depth[id];
    if (conceptSet[id]) { depth[id] = 0; return 0; }
    if (seen[id]) return 0;
    seen[id] = true;
    var prereqs = (adjOut[id] || []).filter(function (x) {
      return !conceptSet[x];
    });
    var d = prereqs.length === 0 ? 1 :
      1 + Math.max.apply(null, prereqs.map(function (x) {
        return depthOf(x, seen);
      }));
    depth[id] = d;
    return d;
  }
  allIds.forEach(function (id) { depthOf(id, {}); });
  function eraOf(when) {
    var txt = String(when || "");
    var bce = txt.match(/(\d+)\s*BCE/i);
    if (bce) return "ancient";
    var cent = txt.match(/(\d+)(?:st|nd|rd|th)[\u2013\-](\d+)(?:st|nd|rd|th)\s*century\s*CE/i);
    var year = null;
    if (cent) year = parseInt(cent[1], 10) * 100;
    else {
      var ym = txt.match(/\b(\d{3,4})\b/);
      if (ym) year = parseInt(ym[1], 10);
      else {
        var cm = txt.match(/(\d+)(?:st|nd|rd|th)\s*century/i);
        if (cm) year = parseInt(cm[1], 10) * 100;
      }
    }
    if (year === null) return "unknown";
    if (year <= 500) return "ancient";
    if (year <= 1600) return "medieval";
    if (year <= 1800) return "early-modern";
    if (year <= 1900) return "modern";
    return "contemporary";
  }
  function idxTokens(txt) {
    return String(txt == null ? "" : txt).toLowerCase()
      .replace(/[\u2018\u2019]/g, "'").replace(/\s+/g, " ").trim()
      .split(/[^a-z0-9\u00e0-\u00ff\u221a]+/)
      .filter(function (t) { return t.length > 1; });
  }
  var facets = { field: {}, difficulty: {}, era: {}, layer: {}, gate: {} };
  ["L1", "L2", "L3", "L4", "L5", "L6"].forEach(function (L) {
    facets.layer[L] = {};
  });
  var tokenIndex = {};
  PROOFS.forEach(function (p) {
    // PROOFS entries are frozen by the data step, so the
    // era lives in the facet index, not on the record.
    var era = eraOf(p.when);
    function post(map, key) {
      if (!map[key]) map[key] = [];
      map[key].push(p.id);
    }
    post(facets.field, p.field);
    post(facets.difficulty, String(p.level));
    post(facets.era, era);
    post(facets.gate, p.gate);
    ["L1", "L2", "L3", "L4", "L5", "L6"].forEach(function (L) {
      var st = (p.layers && p.layers[L] && p.layers[L].status) || "absent";
      post(facets.layer[L], st);
    });
    var seenTok = {};
    idxTokens([p.title, p.field, p.statement, p.plain,
      p.technique, p.discipline || ""].join(" "))
      .forEach(function (t) {
        if (seenTok[t]) return;
        seenTok[t] = true;
        post(tokenIndex, t);
      });
  });
  Object.keys(tokenIndex).forEach(function (t) {
    tokenIndex[t] = Array.from(new Set(tokenIndex[t])).sort();
  });
  var tokenList = Object.keys(tokenIndex).sort();
  bootAssert(Object.keys(byId).length === PROOFS.length,
    "byId index size mismatch");
  bootAssert(Object.keys(searchHay).length === PROOFS.length,
    "search index size mismatch");
  bootAssert(tokenList.length > 0, "token index empty");
  window.MATHNET_INDEX = Object.freeze({
    byId: byId, byMnId: byMnId, buildsOn: buildsOn,
    usedBy: usedBy, searchHay: searchHay,
    adjOut: adjOut, adjIn: adjIn, anc: anc, desc: desc,
    depth: depth, facets: facets,
    tokenIndex: tokenIndex, tokenList: tokenList,
    NODE_MAP: byId, PREREQ_MAP: adjOut, DEP_MAP: adjIn,
    ANCESTOR_CONE: anc, DESCENDANT_CONE: desc,
    SEARCH_CORPUS: searchHay
  });
});

MATHNET_BOOT.register("mount", function () {
  bootAssert(window.MathnetGraph &&
    typeof MathnetGraph.redraw === "function",
    "MathnetGraph renderer missing");
  var stage = document.getElementById("graph-stage");
  bootAssert(stage.querySelector("canvas"),
    "graph canvas not mounted");
  applyFilters();
  renderInspector(null);
  var count = document.getElementById("graph-count").textContent;
  bootAssert(/Showing \d+ of \d+ theorems/.test(count),
    "graph counter not live after mount: " + count);
});

MATHNET_BOOT.register("render", function () {
  var cards = document.getElementById("cards");
  bootAssert(cards && cards.children.length === 0,
    "Explore cards must stay unrendered until first Browse mount");
  ["view-journey", "view-learn", "view-lean", "view-lab",
   "view-ai", "view-contribute"].forEach(function (id) {
    var el = document.getElementById(id);
    bootAssert(el && el.children.length === 0,
      "secondary view #" + id + " must stay unmounted at boot");
  });
  bootAssert(typeof window.mountView === "function",
    "mountView registry missing");
  bootAssert(window.__islandParseCount === 0,
    "island parsed before first mount");
});

MATHNET_BOOT.register("route", function () {
  applyHash();
  var active = document.querySelectorAll(".view.active").length;
  bootAssert(active === 1,
    "exactly one view must be active after routing, got " +
    active);
});

function mathnetBootRun() {
  if (MATHNET_BOOT.run()) {
    window.MATHNET_BOOT_OK = true;
    document.documentElement.setAttribute("data-boot", "ok");
  }
}
if (document.readyState === "loading") {
  document.addEventListener("DOMContentLoaded", mathnetBootRun);
} else { mathnetBootRun(); }
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { createBoot: createBoot, bootAssert: bootAssert };
}
