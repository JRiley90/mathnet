/* MATHNET Monograph Phase 1 (v30): Archive catalogue
 * filtering/sorting + figure slot. Deterministic, no network. */
(function () {
  "use strict";
  var rows = Array.prototype.slice.call(
    document.querySelectorAll("[data-cat-row]"));
  if (!rows.length) return;
  var q = document.getElementById("cat-q");
  var field = document.getElementById("cat-field");
  var basis = document.getElementById("cat-basis");
  var sort = document.getElementById("cat-sort");
  var count = document.getElementById("cat-count");
  var tbody = document.getElementById("cat-body");
  function apply() {
    var needle = (q && q.value || "").toLowerCase();
    var shown = 0;
    rows.forEach(function (r) {
      var ok = (!needle ||
          r.getAttribute("data-search").indexOf(needle) >= 0) &&
        (!field.value || r.getAttribute("data-field") === field.value) &&
        (!basis.value || r.getAttribute("data-basis") === basis.value);
      r.style.display = ok ? "" : "none";
      if (ok) shown += 1;
    });
    if (count) count.textContent =
      shown + " of " + rows.length + " theorems";
  }
  function resort() {
    var key = sort.value;
    rows.slice().sort(function (a, b) {
      if (key === "strength")
        return (+b.getAttribute("data-strength")) -
          (+a.getAttribute("data-strength"));
      if (key === "depth")
        return (+b.getAttribute("data-depth")) -
          (+a.getAttribute("data-depth"));
      if (key === "field")
        return a.getAttribute("data-field").localeCompare(
          b.getAttribute("data-field")) ||
          a.getAttribute("data-id").localeCompare(
            b.getAttribute("data-id"));
      return a.getAttribute("data-id").localeCompare(
        b.getAttribute("data-id"));
    }).forEach(function (r) { tbody.appendChild(r); });
  }
  [q, field, basis].forEach(function (el) {
    if (el) el.addEventListener("input", apply);
    if (el) el.addEventListener("change", apply);
  });
  if (sort) sort.addEventListener("change", function () {
    resort(); apply();
  });
  rows.forEach(function (r) {
    var btn = r.querySelector("[data-cat-open]");
    if (btn) btn.addEventListener("click", function () {
      if (typeof openDetail === "function")
        openDetail(r.getAttribute("data-legacy"), "universe");
    });
  });
  apply();
})();
/* v42: FIGURES registry is a lazy asset (critical-path
 * ceiling), fetched on first detail open; slots fill async
 * and fail honest (labelled unavailable, never silent). */
var _figuresState = "idle"; /* idle|loading|ok|failed */
function _figureEntry(p) {
  var reg = (typeof FIGURES !== "undefined") ? FIGURES : [];
  var f = null;
  reg.forEach(function (x) {
    if (x.theorem_legacy_id === p.id) f = x;
  });
  return f;
}
function _figureInner(f) {
  var prov = f.provenance_type === "illustrative"
    ? "Illustrative diagram — not a formal proof"
    : "Deterministic figure — " + f.verified_by;
  return f.svg + '<figcaption>' + escHTML(f.caption) +
    '<span class="fig-prov">' + escHTML(prov) +
    '</span></figcaption>';
}
function _fillFigureSlots() {
  document.querySelectorAll("[data-fig-slot]").forEach(
    function (slot) {
      var f = _figureEntry(
        { id: slot.getAttribute("data-fig-slot") });
      if (f) slot.innerHTML = _figureInner(f);
      else if (_figuresState === "failed")
        slot.innerHTML = "<figcaption>Figure unavailable " +
          "(asset failed to load).</figcaption>";
    });
}
function _ensureFigures() {
  if (_figuresState !== "idle") return;
  _figuresState = "loading";
  (typeof fetch === "function"
    ? fetch(FIGURES_ASSET)
    : Promise.reject(new Error("no fetch")))
    .then(function (r) {
      if (!r.ok) throw new Error(FIGURES_ASSET + " HTTP " + r.status);
      return r.json();
    })
    .then(function (data) {
      if (!Array.isArray(data))
        throw new Error("figures asset is not a list");
      FIGURES = data;
      _figuresState = "ok";
      _fillFigureSlots();
    })
    .catch(function () {
      _figuresState = "failed";
      _fillFigureSlots();
    });
}
function figureHTML(p) {
  var f = _figureEntry(p);
  if (f)
    return '<figure class="mono-fig">' + _figureInner(f) +
      '</figure>';
  _ensureFigures();
  if (_figuresState === "failed")
    return '<figure class="mono-fig" data-fig-slot="' + p.id +
      '"><figcaption>Figure unavailable ' +
      '(asset failed to load).</figcaption></figure>';
  return '<figure class="mono-fig" data-fig-slot="' + p.id +
    '"><figcaption>Loading figure\u2026</figcaption></figure>';
}

/* Phase 4 print-paper: expand closed <details> for print, restore
 * afterwards. Outside the catalogue IIFE (which returns early when
 * no catalogue rows exist) so theorem pages always get it. */
(function () {
  var opened = [];
  window.addEventListener("beforeprint", function () {
    opened = Array.prototype.slice.call(
      document.querySelectorAll("details:not([open])"));
    opened.forEach(function (d) { d.open = true; });
  });
  window.addEventListener("afterprint", function () {
    opened.forEach(function (d) { d.open = false; });
    opened = [];
  });
})();
