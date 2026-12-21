/* MATHNET Revamp U1 shell: lazy island mounters, search
 * keys, More sheet/popover, ticker + trust strip wiring,
 * route notices and realm routing (Gemini U1 rulings
 * Q1-Q12). All six secondary-view islands are external lazy
 * assets (v42 shell ceiling) fetched on first mount.
 * mountView is async for external islands: it shows an
 * honest loading state, parses exactly once, fails loud
 * inside that view only (Q7/Q8), and runs any done
 * callback after mount/failure so anchor deep links wait
 * for the content instead of scrolling to nothing. */
window.__islandParseCount = 0;
var MOUNT_EXPECT = __MOUNT_EXPECT_JSON__;
var MOUNTED = {};
var ISLAND_FOR = {};
var ISLAND_ASSET = {
  lab: "assets/island-lab-v42.json",
  ai: "assets/island-ai-v42.json",
  learn: "assets/island-learn-v42.json",
  lean: "assets/island-lean-v42.json",
  journey: "assets/island-journey-v42.json",
  contribute: "assets/island-contribute-v42.json"
};
var MOUNT_WAITERS = {};
var MOUNT_WANT_COMPLETE = {};
function mountDone(name, ok) {
  var waiters = MOUNT_WAITERS[name] || [];
  delete MOUNT_WAITERS[name];
  waiters.forEach(function (fn) {
    try { fn(ok); } catch (e) { /* waiter fault stays local */ }
  });
}
function queueMountDone(name, done) {
  if (typeof done !== "function") return;
  (MOUNT_WAITERS[name] = MOUNT_WAITERS[name] || []).push(done);
}
var SECONDARY_VIEWS = ["journey", "learn", "lean", "lab",
                       "ai", "contribute"];

function mountFail(name, err) {
  MOUNTED[name] = "failed";
  var sec = document.getElementById("view-" + name);
  if (!sec) return;
  sec.textContent = "";
  var box = document.createElement("div");
  box.className = "mount-fail";
  box.setAttribute("role", "alert");
  var msg = document.createElement("p");
  msg.textContent = "This section could not load (" +
    (err && err.message ? err.message : String(err)) +
    "). The rest of MATHNET is unaffected — the evidence " +
    "records themselves are unchanged. Please reload; if " +
    "it persists, the fault is in this build, not your device.";
  box.appendChild(msg);
  var reloadBtn = document.createElement("button");
  reloadBtn.type = "button";
  reloadBtn.className = "btn";
  reloadBtn.textContent = "Reload";
  reloadBtn.addEventListener("click", function () {
    window.location.reload();
  });
  var homeBtn = document.createElement("button");
  homeBtn.type = "button";
  homeBtn.className = "btn";
  homeBtn.textContent = "Return to Universe";
  homeBtn.addEventListener("click", function () {
    showView("universe");
  });
  var resetBtn = document.createElement("button");
  resetBtn.type = "button";
  resetBtn.className = "btn";
  resetBtn.textContent = "Reset local preferences";
  resetBtn.addEventListener("click", function () {
    try {
      if (window.MathnetPrefs && MathnetPrefs.reset)
        MathnetPrefs.reset();
    } catch (e) { /* reload still helps */ }
    window.location.reload();
  });
  box.appendChild(reloadBtn);
  box.appendChild(homeBtn);
  box.appendChild(resetBtn);
  sec.appendChild(box);
}

function wireView(name, sec) {
  if (name === "lab") {
    var part = document.getElementById("lab-filter-part");
    var lean = document.getElementById("lab-filter-lean");
    if (part) part.addEventListener("change", labFilter);
    if (lean) lean.addEventListener("change", labFilter);
    labFilter();
    wireTermCopy(sec);
  }
  if (name === "lean") {
    wireTermCopy(sec);
    wireDataCopy(sec);
    wireQueueGoto(sec);
  }
  if (name === "journey") {
    renderLevels();
    if (window.MathnetPrefs && MathnetPrefs.refreshProgressPills)
      MathnetPrefs.refreshProgressPills();
    initPathSteppers();
    wirePathGoto(sec);
  }
  if (name === "learn") wireLearn(sec);
  if (name === "contribute") wireDataCopy(sec);
  if (name === "ai") wireDataCopy(sec);
}

/* Progressive island mounting (U1 perf fix, 10 Dec):
 * a single innerHTML assignment of a 50-195KB island
 * blocks the tab switch for 100-200ms on constrained
 * CPUs. Island payloads split at card boundaries and
 * stream in over animation frames: first chunk paints
 * immediately, the rest follow within a few frames.
 * Wiring + the MOUNT_EXPECT count assert run on
 * completion; anchor routing completes the mount
 * synchronously (completeMount) before scrolling. */
var CHUNK_SPLIT = {
  lab: /(?=<article class="lab-card)/,
  ai: /(?=<article class="ai-card)/,
  lean: /(?=<div class="term")/,
  journey: /(?=<div class="guided-path)/,
  learn: /(?=<section[^>]*id="learn-part)/
};
var MOUNTING = {};

function finishMount(name, sec) {
  try {
    var st0 = MOUNTING[name];
    if (st0 && st0.flush) {
      sec.removeEventListener("change", st0.flush, true);
      sec.removeEventListener("input", st0.flush, true);
      sec.removeEventListener("click", st0.flush, true);
    }
    wireView(name, sec);
    var exp = MOUNT_EXPECT[name];
    if (exp) {
      var found = sec.querySelectorAll(exp.sel).length;
      if (found !== exp.count)
        throw new Error(name + " mounted " + found +
          " elements matching " + exp.sel +
          ", expected " + exp.count);
    }
    MOUNTED[name] = "ok";
    delete MOUNTING[name];
    mountDone(name, true);
    return true;
  } catch (e) {
    delete MOUNTING[name];
    mountFail(name, e);
    mountDone(name, false);
    return false;
  }
}

function appendChunkHtml(sec, html) {
  if (!html) return;
  var tmp = document.createElement("div");
  tmp.innerHTML = html;
  while (tmp.firstChild) sec.appendChild(tmp.firstChild);
}

function mountNextChunk(name) {
  var st = MOUNTING[name];
  if (!st) return;
  var end = Math.min(st.idx + st.size, st.parts.length);
  var html = "";
  for (var i = st.idx; i < end; i++) html += st.parts[i];
  st.idx = end;
  appendChunkHtml(st.sec, html);
  if (st.idx >= st.parts.length) finishMount(name, st.sec);
  else requestAnimationFrame(function () {
    mountNextChunk(name);
  });
}

function completeMount(name, done) {
  if (MOUNTED[name] === "ok") {
    if (typeof done === "function") done(true);
    return true;
  }
  if (MOUNTED[name] === "failed") {
    if (typeof done === "function") done(false);
    return false;
  }
  var st = MOUNTING[name];
  if (!st) {
    /* External island still fetching: complete synchronously
     * when the payload lands, then run the waiter. */
    MOUNT_WANT_COMPLETE[name] = true;
    queueMountDone(name, done);
    return false;
  }
  queueMountDone(name, done);
  var html = "";
  for (var i = st.idx; i < st.parts.length; i++)
    html += st.parts[i];
  st.idx = st.parts.length;
  appendChunkHtml(st.sec, html);
  return finishMount(name, st.sec);
}
window.completeMount = completeMount;

function mountPayload(name, sec, payload, sync) {
  var split = CHUNK_SPLIT[name];
  if (!split || sync || MOUNT_WANT_COMPLETE[name]) {
    delete MOUNT_WANT_COMPLETE[name];
    sec.innerHTML = payload;
    return finishMount(name, sec);
  }
  var parts = payload.split(split);
  if (parts.length <= 2) {
    sec.innerHTML = payload;
    return finishMount(name, sec);
  }
  var cards = parts.length - 1;
  var first = Math.min(2, cards);
  var size = Math.max(1, Math.ceil((cards - first) / 6));
  sec.innerHTML = parts[0] +
    parts.slice(1, 1 + first).join("");
  MOUNTING[name] = { sec: sec, parts: parts,
                     idx: 1 + first, size: size };
  MOUNTED[name] = "mounting";
  /* Mid-stream interaction flush (Fix U1-2b): any
   * filter/search/button interaction inside the view
   * before streaming finishes completes the mount
   * synchronously, so no control ever operates on a
   * half-mounted card list. Capture phase: the flush
   * (and finishMount wiring) runs before the target
   * handlers; finishMount removes these listeners. */
  var flush = function () { completeMount(name); };
  MOUNTING[name].flush = flush;
  sec.addEventListener("change", flush, true);
  sec.addEventListener("input", flush, true);
  sec.addEventListener("click", flush, true);
  requestAnimationFrame(function () {
    mountNextChunk(name);
  });
  return true;
}

function mountView(name, sync, done) {
  if (name === "browse") name = "explore";
  if (MOUNTED[name] === "ok") {
    if (typeof done === "function") done(true);
    return true;
  }
  if (MOUNTED[name] === "failed") {
    if (typeof done === "function") done(false);
    return false;
  }
  if (MOUNTING[name] || MOUNTED[name] === "fetching") {
    queueMountDone(name, done);
    if (sync) MOUNT_WANT_COMPLETE[name] = true;
    return sync ? completeMount(name) : true;
  }
  var sec = document.getElementById("view-" + name);
  if (!sec) {
    if (typeof done === "function") done(false);
    return false;
  }
  try {
    if (name === "explore") {
      renderCards();
      var got = sec.querySelectorAll(".card").length;
      if (got !== MOUNT_EXPECT.explore.count)
        throw new Error("Browse rendered " + got +
          " cards, expected " + MOUNT_EXPECT.explore.count);
      MOUNTED[name] = "ok";
      if (typeof done === "function") done(true);
      return true;
    }
    if (ISLAND_ASSET[name]) {
      MOUNTED[name] = "fetching";
      if (sync) MOUNT_WANT_COMPLETE[name] = true;
      queueMountDone(name, done);
      sec.innerHTML = '<p class="mount-loading" role="status">' +
        "Loading this section\u2026</p>";
      var asset = ISLAND_ASSET[name];
      (typeof fetch === "function"
        ? fetch(asset)
        : Promise.reject(new Error("no fetch")))
        .then(function (r) {
          if (!r.ok) throw new Error(asset + " HTTP " + r.status);
          return r.json();
        })
        .then(function (payload) {
          window.__islandParseCount++;
          if (typeof payload !== "string")
            throw new Error("island asset " + asset +
              " payload is not a string");
          mountPayload(name, sec, payload, sync);
        })
        .catch(function (err) {
          mountFail(name, err);
          mountDone(name, false);
        });
      return true;
    }
    if (ISLAND_FOR[name]) {
      var isl = document.getElementById(ISLAND_FOR[name]);
      if (!isl)
        throw new Error("missing island " + ISLAND_FOR[name]);
      window.__islandParseCount++;
      var payload = JSON.parse(isl.textContent);
      if (typeof payload !== "string")
        throw new Error("island " + ISLAND_FOR[name] +
          " payload is not a string");
      queueMountDone(name, done);
      return mountPayload(name, sec, payload, sync);
    }
    MOUNTED[name] = "ok";
    if (typeof done === "function") done(true);
    return true;
  } catch (e) {
    mountFail(name, e);
    mountDone(name, false);
    if (typeof done === "function" && !MOUNT_WAITERS[name])
      done(false);
    return false;
  }
}
window.mountView = mountView;

/* Anchor ownership: which lazy view holds an element id,
 * by the id prefixes the generator emits. The router
 * mounts that view before scrolling (zero dead hashes). */
function anchorOwnerView(aid) {
  if (/^lean-RL-/i.test(aid)) return "lab";
  if (/^lab-/i.test(aid)) return "lab";
  if (/^ai-/i.test(aid)) return "ai";
  if (/^learn-/i.test(aid)) return "learn";
  if (/^(levels|path-|journey-)/i.test(aid)) return "journey";
  if (/^(contrib-|tmpl-)/i.test(aid)) return "contribute";
  if (/^lean-/i.test(aid)) return "lean";
  return null;
}

function hideRouteNotice() {
  var n = document.getElementById("route-notice");
  if (n) { n.hidden = true; n.textContent = ""; }
}

function showRouteNotice(message, keepView) {
  if (!keepView) showView("universe");
  var n = document.getElementById("route-notice");
  if (!n) return;
  n.textContent = "";
  var p = document.createElement("p");
  p.textContent = message;
  n.appendChild(p);
  var searchBtn = document.createElement("button");
  searchBtn.type = "button";
  searchBtn.className = "btn";
  searchBtn.textContent = "Search proofs";
  searchBtn.addEventListener("click", function () {
    hideRouteNotice();
    showView("explore");
    var s = document.getElementById("search-input");
    if (s) s.focus();
  });
  var homeBtn = document.createElement("button");
  homeBtn.type = "button";
  homeBtn.className = "btn";
  homeBtn.textContent = "Universe Home";
  homeBtn.addEventListener("click", function () {
    hideRouteNotice();
    showView("universe");
  });
  n.appendChild(searchBtn);
  n.appendChild(homeBtn);
  n.hidden = false;
  n.scrollIntoView();
}

function focusGraphStage() {
  var stage = document.getElementById("graph-stage");
  if (!stage) return;
  stage.scrollIntoView();
  stage.setAttribute("tabindex", "-1");
  stage.focus({ preventScroll: true });
}

function focusAsk() {
  var box = document.getElementById("ask-box");
  if (box) box.scrollIntoView();
  var input = document.getElementById("ask-input");
  if (input) input.focus({ preventScroll: true });
}

var REALM_FIELDS = {
  "number-theory": "Number theory",
  "number theory": "Number theory",
  "algebra-series": "Algebra & series",
  "algebra & series": "Algebra & series",
  "algebra": "Algebra & series",
  "analysis": "Analysis",
  "geometry": "Geometry",
  "combinatorics": "Combinatorics",
  "set-theory-logic": "Set theory & logic",
  "set theory & logic": "Set theory & logic",
  "set theory": "Set theory & logic",
  "logic": "Set theory & logic"
};

function applyRealm(realm) {
  var key = String(realm == null ? "" : realm)
    .trim().toLowerCase();
  var field = REALM_FIELDS[key] || "all";
  var sel = document.getElementById("search-field");
  if (sel) sel.value = field;
  renderCards();
}

/* Search keys (Q3): "/" and Ctrl/Cmd+K focus the active
 * view's search box; a view with no search box routes to
 * Browse. "/" never steals focus from a typing context. */
function focusSearch() {
  var active = document.querySelector(".view.active");
  if (active && active.id === "view-universe") {
    var g = document.getElementById("graph-search");
    if (g) { g.focus(); return; }
  }
  if (active && active.id === "view-explore") {
    var s0 = document.getElementById("search-input");
    if (s0) { s0.focus(); return; }
  }
  showView("explore");
  var s = document.getElementById("search-input");
  if (s) s.focus();
}

document.addEventListener("keydown", function (ev) {
  var t = ev.target;
  var tag = t && t.tagName ? String(t.tagName).toLowerCase() : "";
  var typing = tag === "input" || tag === "textarea" ||
    tag === "select" || !!(t && t.isContentEditable);
  if ((ev.ctrlKey || ev.metaKey) &&
      (ev.key === "k" || ev.key === "K")) {
    ev.preventDefault();
    focusSearch();
    return;
  }
  if (ev.key === "/" && !typing && !ev.ctrlKey &&
      !ev.metaKey && !ev.altKey) {
    ev.preventDefault();
    focusSearch();
  }
  if (ev.key === "Escape") closeMore();
});

function closeMore() {
  ["more-popover", "more-sheet"].forEach(function (id) {
    var el = document.getElementById(id);
    if (el) el.hidden = true;
  });
  ["more-btn", "more-btn-mobile"].forEach(function (id) {
    var b = document.getElementById(id);
    if (b) b.setAttribute("aria-expanded", "false");
  });
}

function toggleMore(panelId, btnId) {
  var panel = document.getElementById(panelId);
  var btn = document.getElementById(btnId);
  if (!panel) return;
  var willOpen = panel.hidden;
  closeMore();
  panel.hidden = !willOpen;
  if (btn) btn.setAttribute("aria-expanded",
    willOpen ? "true" : "false");
}

(function wireShell() {
  var pill = document.getElementById("search-pill");
  if (pill) pill.addEventListener("click", focusSearch);
  var icon = document.getElementById("search-icon-btn");
  if (icon) icon.addEventListener("click", focusSearch);
  var moreBtn = document.getElementById("more-btn");
  if (moreBtn) moreBtn.addEventListener("click", function (ev) {
    ev.stopPropagation();
    toggleMore("more-popover", "more-btn");
  });
  var moreMobile = document.getElementById("more-btn-mobile");
  if (moreMobile)
    moreMobile.addEventListener("click", function (ev) {
      ev.stopPropagation();
      toggleMore("more-sheet", "more-btn-mobile");
    });
  document.querySelectorAll(".more-item").forEach(function (item) {
    item.addEventListener("click", function () {
      var action = item.getAttribute("data-action");
      closeMore();
      if (action === "ask") {
        showView("universe");
        focusAsk();
        setHash("#view=ask");
        return;
      }
      if (action === "reset") {
        var footerBtn = document.getElementById("reset-prefs");
        if (footerBtn) footerBtn.click();
        else if (window.MathnetPrefs && MathnetPrefs.reset)
          MathnetPrefs.reset();
        return;
      }
      var view = item.getAttribute("data-view");
      if (view) showView(view);
    });
  });
  document.addEventListener("click", function (ev) {
    var t = ev.target;
    var inPanel = t && t.closest &&
      (t.closest("#more-popover") || t.closest("#more-sheet"));
    if (!inPanel) closeMore();
  });
  var toggle = document.getElementById("ticker-toggle");
  var tickerText = document.getElementById("ticker-text");
  function applyTicker(collapsed) {
    if (tickerText) tickerText.hidden = !!collapsed;
    if (toggle) {
      toggle.setAttribute("aria-expanded",
        collapsed ? "false" : "true");
      toggle.textContent = collapsed ? "Show telemetry" : "Hide";
    }
  }
  if (toggle) {
    var collapsed = false;
    try {
      collapsed = !!(window.MathnetPrefs &&
        MathnetPrefs.get().tickerCollapsed);
    } catch (e) { collapsed = false; }
    applyTicker(collapsed);
    toggle.addEventListener("click", function () {
      collapsed = !collapsed;
      applyTicker(collapsed);
      try {
        if (window.MathnetPrefs)
          MathnetPrefs.set({ tickerCollapsed: collapsed });
      } catch (e) { /* in-memory only */ }
    });
  }
  var strip = document.getElementById("trust-strip");
  var detail = document.getElementById("trust-detail");
  if (strip && detail) {
    strip.addEventListener("click", function () {
      var open = detail.hidden;
      detail.hidden = !open;
      strip.setAttribute("aria-expanded",
        open ? "true" : "false");
    });
  }
})();
