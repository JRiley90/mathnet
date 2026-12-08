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
    var banner = document.getElementById("boot-banner");
    if (!banner) {
      banner = document.createElement("div");
      banner.id = "boot-banner";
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
    banner.textContent =
      "MATHNET hit a startup problem in step '" + step + "': " +
      (err && err.message ? err.message : String(err)) +
      ". Some parts of the page may not work — the evidence " +
      "records themselves are unaffected. Please reload; if " +
      "it persists, the fault is in this build, not your device.";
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
  ["cards", "graph-stage", "graph-count", "explore-count",
   "theme-toggle", "ask-input", "ask-btn", "inspector",
   "view-universe", "view-explore", "view-detail",
   "search-input", "search-field", "lab-filter-part",
   "lab-filter-lean", "wow-strip"].forEach(function (id) {
    bootAssert(document.getElementById(id),
      "required DOM node #" + id + " missing");
  });
  /* Freeze the record data: rendering and interaction
   * read records, never mutate them (interaction state
   * lives in detailState / prefs / graph pos copies). */
  [PROOFS, CONCEPTS, EDGES].forEach(function (arr) {
    arr.forEach(function (rec) {
      if (rec && typeof rec === "object") Object.freeze(rec);
    });
    Object.freeze(arr);
  });
});

MATHNET_BOOT.register("hydrate", function () {
  var theme = document.documentElement.getAttribute("data-theme");
  bootAssert(theme === "dark" || theme === "light",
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
  ["filter-field", "filter-technique", "search-field"]
    .forEach(function (id) {
      var el = document.getElementById(id);
      bootAssert(el && typeof el.value === "string",
        "filter control #" + id + " not hydrated");
    });
});

MATHNET_BOOT.register("indexes", function () {
  var byId = {}, byMnId = {}, buildsOn = {}, usedBy = {},
    searchHay = {};
  PROOFS.forEach(function (p) {
    byId[p.id] = p;
    byMnId[p.mnId] = p;
    buildsOn[p.id] = [];
    usedBy[p.id] = [];
    searchHay[p.id] = (p.title + " " + p.field + " " +
      p.statement + " " + p.plain + " " + p.technique +
      " " + p.source).toLowerCase();
  });
  EDGES.forEach(function (e) {
    /* EDGES are emitted concept->theorem for the renderer;
     * theorem->theorem edges keep dependency direction. */
    if (buildsOn[e.to] && byId[e.from]) buildsOn[e.to].push(e.from);
    if (usedBy[e.from] && byId[e.to]) usedBy[e.from].push(e.to);
  });
  bootAssert(Object.keys(byId).length === PROOFS.length,
    "byId index size mismatch");
  bootAssert(Object.keys(searchHay).length === PROOFS.length,
    "search index size mismatch");
  window.MATHNET_INDEX = Object.freeze({
    byId: byId, byMnId: byMnId, buildsOn: buildsOn,
    usedBy: usedBy, searchHay: searchHay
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
  renderCards();
  var cards = document.getElementById("cards")
    .querySelectorAll(".card").length;
  bootAssert(cards === PROOFS.length,
    "Explore rendered " + cards + " cards, expected " +
    PROOFS.length);
  labFilter();
  var labCount = document.getElementById("lab-count").textContent;
  bootAssert(/^Showing \d+ of \d+ preprints/.test(labCount),
    "Lab counter not live after render: " + labCount);
  initPathSteppers();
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
