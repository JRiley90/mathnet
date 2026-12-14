/* MATHNET on-device preferences (Theme Increment, Cycle 24).
 *
 * Spec (e)6: localStorage key "mathnet_prefs_v1" — 100%
 * private, zero network/cookies. Persists theme, atmosphere,
 * showConcepts, defaultLevel, collapsedFields, visitedIds,
 * wowDismissed and seenReveal. Every storage access is
 * try/catch wrapped: in incognito or a sandboxed iframe the
 * app runs on defaults with zero console errors.
 *
 * The theme also mirrors to the legacy "mathnet-theme" key
 * the <head> bootstrap reads before first paint, so a stored
 * theme applies with no flash and no behaviour change for
 * returning visitors.
 *
 * Pure helpers (sanitizePrefs / mergePrefs) are Node-tested
 * in R34; the browser half only wires them to the DOM.
 */
"use strict";

var PREFS_KEY = "mathnet_prefs_v1";
var WOW_KEY = "mathnet-wow-dismissed";
var PREFS_DEFAULTS = {
  theme: null,            /* null = Monograph Paper light default */
  themeExplicit: false,   /* true only after user toggles (v31) */
  atmosphere: false,
  atmosphereSet: false,   /* true once the user toggles it */
  showConcepts: true,
  defaultLevel: 2,
  collapsedFields: [],
  visitedIds: [],
  wowDismissed: false,
  seenReveal: false,
  tickerCollapsed: false
};

function sanitizePrefs(raw) {
  var out = {};
  var src = (raw && typeof raw === "object") ? raw : {};
  out.theme = (src.theme === "light" || src.theme === "dark")
    ? src.theme : null;
  out.themeExplicit = src.themeExplicit === true;
  if (!out.themeExplicit) out.theme = null;
  out.atmosphere = src.atmosphere !== false;
  out.atmosphereSet = src.atmosphereSet === true;
  out.showConcepts = src.showConcepts !== false;
  var lvl = parseInt(src.defaultLevel, 10);
  out.defaultLevel = (isFinite(lvl) && lvl >= 0 && lvl <= 4)
    ? lvl : PREFS_DEFAULTS.defaultLevel;
  function strList(v) {
    if (!Array.isArray(v)) return [];
    var seen = {}, list = [];
    v.forEach(function (x) {
      if (typeof x === "string" && x && !seen[x]) {
        seen[x] = true; list.push(x);
      }
    });
    return list;
  }
  out.collapsedFields = strList(src.collapsedFields);
  out.visitedIds = strList(src.visitedIds);
  out.wowDismissed = src.wowDismissed === true;
  out.seenReveal = src.seenReveal === true;
  out.tickerCollapsed = src.tickerCollapsed === true;
  return out;
}

function mergePrefs(base, patch) {
  var merged = {};
  var b = sanitizePrefs(base);
  Object.keys(b).forEach(function (k) { merged[k] = b[k]; });
  if (patch && typeof patch === "object") {
    Object.keys(patch).forEach(function (k) {
      if (Object.prototype.hasOwnProperty.call(PREFS_DEFAULTS, k))
        merged[k] = patch[k];
    });
  }
  return sanitizePrefs(merged);
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = {
    PREFS_KEY: PREFS_KEY, PREFS_DEFAULTS: PREFS_DEFAULTS,
    sanitizePrefs: sanitizePrefs, mergePrefs: mergePrefs
  };
} else {
  /* ---------------- browser half ---------------- */
  var _prefsCache = null;
  function prefsRead() {
    if (_prefsCache) return _prefsCache;
    var raw = null;
    try {
      var txt = window.localStorage.getItem(PREFS_KEY);
      if (txt) raw = JSON.parse(txt);
    } catch (e) { raw = null; }
    /* Wow-dismissal hardening (9 Dec live re-check, item
       5; Gemini audit blocker 3): decide mirror
       precedence from the RAW parsed JSON BEFORE
       sanitizePrefs fills defaults. Older-schema valid
       JSON (e.g. {"theme":"dark"}) has no wowDismissed
       key at all — hasOwnProperty distinguishes "key
       absent" (mirror honoured) from an explicit
       wowDismissed:false (prefs value stands). */
    var rawHasWow = !!(raw && typeof raw === "object" &&
      Object.prototype.hasOwnProperty.call(raw, "wowDismissed"));
    _prefsCache = sanitizePrefs(raw);
    try {
      if ((!rawHasWow || !_prefsCache.wowDismissed) &&
          window.localStorage.getItem(WOW_KEY) === "1")
        _prefsCache.wowDismissed = true;
    } catch (e) { /* storage unavailable: prefs value stands */ }
    return _prefsCache;
  }
  function prefsWrite(next) {
    _prefsCache = sanitizePrefs(next);
    try {
      window.localStorage.setItem(PREFS_KEY,
        JSON.stringify(_prefsCache));
    } catch (e) { /* storage unavailable: run on cache */ }
    /* The wow mirror write sits in its OWN try/catch
       (Gemini audit blocker 3): a prefs-JSON write
       failure must never prevent the mirror write. */
    try {
      if (_prefsCache.wowDismissed)
        window.localStorage.setItem(WOW_KEY, "1");
      else
        window.localStorage.removeItem(WOW_KEY);
    } catch (e) { /* storage unavailable: run on cache */ }
    return _prefsCache;
  }
  function prefsSet(patch) {
    return prefsWrite(mergePrefs(prefsRead(), patch));
  }
  function refreshProgressPills() {
    var total = (typeof PROOFS !== "undefined")
      ? PROOFS.length : 0;
    var seen = prefsRead().visitedIds.length;
    ["explore-progress", "journey-progress"].forEach(
      function (id) {
        var el = document.getElementById(id);
        if (!el) return;
        el.innerHTML = "Explored <b>" + seen + "</b> of " +
          total + " proven theorems" +
          (seen ? " — progress is stored only on this device."
                : " — open any proof page to start.");
      });
  }
  window.MathnetPrefs = {
    get: prefsRead,
    set: prefsSet,
    reset: function () {
      /* Each key cleared in its own try/catch so one
         failing removal cannot strand the wow mirror. */
      try { window.localStorage.removeItem(PREFS_KEY); }
      catch (e) { /* nothing stored: nothing to clear */ }
      try { window.localStorage.removeItem("mathnet-theme"); }
      catch (e) { /* nothing stored: nothing to clear */ }
      try { window.localStorage.removeItem(WOW_KEY); }
      catch (e) { /* nothing stored: nothing to clear */ }
      _prefsCache = sanitizePrefs(null);
      return _prefsCache;
    },
    markVisited: function (mnId) {
      if (!mnId) return;
      var cur = prefsRead();
      if (cur.visitedIds.indexOf(mnId) !== -1) return;
      prefsSet({ visitedIds: cur.visitedIds.concat([mnId]) });
      refreshProgressPills();
      if (typeof renderCards === "function") renderCards();
    },
    isVisited: function (mnId) {
      return prefsRead().visitedIds.indexOf(mnId) !== -1;
    },
    refreshProgressPills: refreshProgressPills
  };
  window.onRevealDone = function () {
    prefsSet({ seenReveal: true });
  };

  function prefsInit() {
    var p = prefsRead();
    var reduced = window.matchMedia &&
      window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    /* Theme: prefs mirror wins when set (head script already
       applied mathnet-theme pre-paint; keep the two in sync). */
    var themeNow = (p.themeExplicit && p.theme) ? p.theme : "light";
    document.documentElement.setAttribute("data-theme", themeNow);
    if (p.themeExplicit && p.theme) {
      try { window.localStorage.setItem("mathnet-theme-v31", p.theme); }
      catch (e) { /* storage unavailable */ }
    }
    var tb = document.getElementById("theme-toggle");
    if (tb) tb.textContent =
      themeNow === "light" ? "Dark mode" : "Light mode";
    /* Atmosphere: stored choice wins; otherwise ON unless
       reduced-motion (spec (c)1(ii)). */
    var atmo = p.atmosphereSet ? p.atmosphere : false;
    var atmoBox = document.getElementById("toggle-atmosphere");
    if (atmoBox) atmoBox.checked = atmo;
    if (window.MathnetGraph &&
        typeof MathnetGraph.setAtmosphere === "function")
      MathnetGraph.setAtmosphere(atmo);
    /* Concept links + collapsed fields restore. */
    var cc = document.getElementById("toggle-concepts");
    if (cc) cc.checked = p.showConcepts;
    if (window.MathnetGraph) {
      if (typeof MathnetGraph.setShowConcepts === "function")
        MathnetGraph.setShowConcepts(p.showConcepts);
      if (typeof MathnetGraph.setFieldCollapsed === "function")
        p.collapsedFields.forEach(function (f) {
          MathnetGraph.setFieldCollapsed(f, true);
        });
    }
    /* Wow strip visibility. */
    var wow = document.getElementById("wow-strip");
    if (wow) wow.hidden = p.wowDismissed;
    refreshProgressPills();
    /* Footer reset: clears stored prefs and restores the
       defaults live (theme follows the system next load). */
    var resetBtn = document.getElementById("reset-prefs");
    if (resetBtn) resetBtn.addEventListener("click", function () {
      window.MathnetPrefs.reset();
      var atmo = !reduced;
      if (atmoBox) atmoBox.checked = atmo;
      if (window.MathnetGraph) {
        if (typeof MathnetGraph.setAtmosphere === "function")
          MathnetGraph.setAtmosphere(atmo);
        if (typeof MathnetGraph.setShowConcepts === "function")
          MathnetGraph.setShowConcepts(true);
        if (typeof MathnetGraph.setAllFieldsCollapsed === "function")
          MathnetGraph.setAllFieldsCollapsed(false);
      }
      if (cc) cc.checked = true;
      if (wow) wow.hidden = false;
      refreshProgressPills();
      if (typeof renderCards === "function") renderCards();
    });
    /* First-visit lattice reveal (once, interruptible). */
    if (!p.seenReveal && !reduced && window.MathnetGraph &&
        typeof MathnetGraph.startReveal === "function")
      MathnetGraph.startReveal();
    else if (!p.seenReveal && reduced)
      prefsSet({ seenReveal: true });
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", prefsInit);
  } else { prefsInit(); }
}
