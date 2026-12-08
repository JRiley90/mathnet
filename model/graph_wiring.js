/* MATHNET graph wiring (Cycle 20): connects graph_v2.js
 * (window.MathnetGraph) to the inspector, filters, search,
 * chain banner and edge panel. Globals from the generator:
 * PROOFS, CONCEPTS, EDGES (objects, model direction),
 * LAYOUT, NODES; from detail_v20.js: renderInspector;
 * from query_engine.js: searchTheorems, firstVisibleHit. */
"use strict";

var selectedId = null;

function proofById(id) {
  for (var i = 0; i < PROOFS.length; i++)
    if (PROOFS[i].id === id) return PROOFS[i];
  return null;
}
function conceptById(id) {
  for (var i = 0; i < CONCEPTS.length; i++)
    if (CONCEPTS[i].id === id) return CONCEPTS[i];
  return null;
}
function graphNodeTitle(id) {
  var p = proofById(id);
  if (p) return p.title.split(" — ")[0];
  var c = conceptById(id);
  return c ? c.label : id;
}

function renderGraph() {
  if (window.MathnetGraph) MathnetGraph.redraw();
}

function updateChainBanner() {
  var banner = document.getElementById('chain-banner');
  var text = document.getElementById('chain-banner-text');
  var pinBtn = document.getElementById('pin-tree');
  if (!banner) return;
  if (selectedId) {
    text.textContent = 'Highlighting ' + graphNodeTitle(selectedId) +
      ' — bright cone: what it rests on; pale cone: what rests ' +
      'on it.';
    banner.classList.remove('hidden');
    if (pinBtn) pinBtn.disabled = false;
  } else {
    banner.classList.add('hidden');
    if (pinBtn) pinBtn.disabled = true;
  }
}

window.onSelectNode = function (id) {
  selectedId = id;
  document.getElementById('edge-info').classList.add('hidden');
  var p = proofById(id);
  if (p) renderInspector(p);
  else renderConceptInspector(conceptById(id));
  updateChainBanner();
  /* Cycle 21: selection updates the deep link (replaceState —
   * no history entry, no scroll jump). Theorem selections link
   * to their proof page; concept selections keep the view link. */
  if (p && typeof setHash === 'function') setHash('#proof=' + id);
};

window.onSelectEdge = function (edge) {
  selectedId = null;
  var box = document.getElementById('edge-info');
  document.getElementById('ei-title').textContent =
    graphNodeTitle(edge.from) + ' → ' + graphNodeTitle(edge.to);
  document.getElementById('ei-rel').textContent =
    'Relationship: ' + edge.label +
    (edge.relationship && edge.relationship !== edge.label
      ? ' (' + edge.relationship + ')' : '');
  document.getElementById('ei-src').textContent =
    'Recorded in: ' + (edge.sourceTitle || 'the model');
  box.classList.remove('hidden');
  updateChainBanner();
};

window.onClear = function () {
  selectedId = null;
  document.getElementById('edge-info').classList.add('hidden');
  renderInspector(null);
  updateChainBanner();
  if (typeof setHash === 'function') setHash('#view=universe');
};

window.onHover = function (id) {
  if (!id) return;
  var p = proofById(id);
  var title = document.getElementById('npv-title');
  var plain = document.getElementById('npv-plain');
  var count = document.getElementById('npv-count');
  if (!title) return;
  if (p) {
    title.textContent = p.title.split(" — ")[0];
    plain.textContent = p.plain;
    count.textContent = p.proofCount + ' proof record' +
      (p.proofCount === 1 ? '' : 's') + ' · Evidence ' +
      p.strength + '/100 · Depth ' + p.depth + ' of 6';
  } else {
    var c = conceptById(id);
    title.textContent = c ? c.label : id;
    plain.textContent = c ? (c.definition || c.sub || '') : '';
    count.textContent = 'Supporting idea';
  }
};

function renderConceptInspector(c) {
  var panel = document.getElementById('inspector');
  if (!panel || !c) { renderInspector(null); return; }
  var usedBy = EDGES.filter(function (e) { return e.to === c.id; })
    .map(function (e) {
      return '<button class="chip" data-goto="' + e.from + '">' +
        escHTML(graphNodeTitle(e.from)) + '<span class="chip-rel">' +
        escHTML(e.label) + '</span></button>';
    }).join("");
  panel.innerHTML = '<p class="field">Supporting idea · ' +
    escHTML(c.sub) + '</p><h3>' + escHTML(c.label) + '</h3>' +
    '<p>' + escHTML(c.definition || '') + '</p>' +
    (usedBy ? '<h4 class="sub-block">Used by</h4>' +
      '<div class="chips">' + usedBy + '</div>' : '');
  panel.querySelectorAll('[data-goto]').forEach(function (b) {
    b.addEventListener('click', function () {
      openDetail(b.getAttribute('data-goto'), 'graph');
    });
  });
}

/* ---------- filters + search ---------- */
function visibleTheorems() {
  var fField = document.getElementById('filter-field').value;
  var fTech = document.getElementById('filter-technique').value;
  var fStr = document.getElementById('filter-strength').value;
  var fFormal = document.getElementById('filter-formal').value;
  var fDepth = document.getElementById('filter-depth').value;
  return PROOFS.filter(function (p) {
    if (fField !== 'all' && p.field !== fField) return false;
    if (fTech !== 'all' && p.techniqueBucket !== fTech)
      return false;
    if (fStr === 'ge60' && p.strength < 60) return false;
    if (fStr === 'ge75' && p.strength < 75) return false;
    if (fStr === 'ge90' && p.strength < 90) return false;
    if (fStr === 'hasl5' && p.layers.L5.status !== 'present')
      return false;
    if (fStr === 'hasl4' && p.layers.L4.status !== 'present')
      return false;
    if (fFormal === 'lean' && p.checkTag !== 'lean')
      return false;
    if (fFormal === 'zeroaxiom' &&
        !(p.formal && p.formal.axioms.length === 0)) return false;
    if (fFormal === 'queued' && p.checkTag === 'lean')
      return false;
    if (fDepth === 'd1' && p.foundationalDepth !== 1)
      return false;
    if (fDepth === 'd2' && p.foundationalDepth !== 2)
      return false;
    if (fDepth === 'd3p' && p.foundationalDepth < 3)
      return false;
    return true;
  });
}

/* Cycle 21 live search: the current ranked hits (searchTheorems
 * in query_engine.js). Empty query = no search restriction. */
var _searchHits = null;   /* null = no active search */
var _searchQuery = '';

function searchData() {
  return { proofs: PROOFS, edges: EDGES, concepts: CONCEPTS,
    targetQueue: TARGET_QUEUE };
}

/* Theorems visible under filters AND (when a search is active)
 * the search hits. A concept hit keeps the theorems that use
 * that concept visible, so searching an idea shows its users. */
function searchedTheorems(filterVis) {
  if (!_searchHits) return filterVis;
  var hitThm = {}, hitConcept = {};
  _searchHits.forEach(function (h) {
    if (h.kind === 'theorem') hitThm[h.id] = true;
    else hitConcept[h.id] = true;
  });
  var viaConcept = {};
  EDGES.forEach(function (e) {
    if (hitConcept[e.to]) viaConcept[e.from] = true;
  });
  return filterVis.filter(function (p) {
    return hitThm[p.id] || viaConcept[p.id];
  });
}

/* Visible node id set for a visible-theorem list: those
 * theorems, the concepts they use, and direct concept hits
 * (which stay visible even if no visible theorem uses
 * them) — the exact set applyFilters passes to
 * applyVisibility. */
function visibleIdSetFor(vis) {
  var set = {};
  vis.forEach(function (p) { set[p.id] = true; });
  EDGES.forEach(function (e) {
    if (set[e.from] && conceptById(e.to)) set[e.to] = true;
  });
  if (_searchHits) _searchHits.forEach(function (h) {
    if (h.kind === 'concept') set[h.id] = true;
  });
  return set;
}

/* Current visible node ids under filters + active search
 * (Cycle 22: the Enter handler focuses the first hit in
 * this set, via firstVisibleHit in query_engine.js). */
function currentVisibleIds() {
  return visibleIdSetFor(searchedTheorems(visibleTheorems()));
}

/* The "Showing X of N theorems" counter, derived from the
 * current filter/search state and — once the graph has a
 * layout — its cluster summary (drawn vs hidden-in-cluster
 * counts). Cycle 22 live-fix: before the graph initialises,
 * clusterSummary() returns null (no layout yet, so no honest
 * drawn count exists) and the counter falls back to the
 * filter-visible count instead of printing the pre-init
 * "Showing 0 of N" the live test caught. The graph calls
 * window.onClusterChange after every layout load, visibility
 * change and cluster toggle, so this counter is refreshed
 * through one path and is never stale. */
function refreshGraphCount() {
  var count = document.getElementById('graph-count');
  if (!count) return;
  var vis = searchedTheorems(visibleTheorems());
  var drawn = vis.length, hidden = 0;
  if (window.MathnetGraph &&
      typeof MathnetGraph.clusterSummary === 'function') {
    var s = MathnetGraph.clusterSummary();
    if (s) {
      drawn = s.drawnTheorems;
      hidden = s.hiddenInClusters;
    }
  }
  count.textContent = 'Showing ' + drawn + ' of ' +
    PROOFS.length + ' theorems' +
    (hidden ? ' (' + hidden + ' in collapsed clusters)' : '') +
    (_searchHits
      ? ' matching “' + _searchQuery + '”' : '');
  refreshGraphEmpty(drawn);
}

/* Theme Increment (spec (d)4): a filtered-to-zero graph
 * gets a named empty-state card (active filters listed,
 * one-tap reset) — never a blank canvas. */
function activeFilterSummary() {
  var parts = [];
  var labels = {
    'filter-field': 'Field', 'filter-technique': 'Technique',
    'filter-strength': 'Evidence strength',
    'filter-formal': 'Formalisation',
    'filter-depth': 'Foundational depth'
  };
  Object.keys(labels).forEach(function (fid) {
    var el = document.getElementById(fid);
    if (el && el.value !== 'all') {
      var txt = el.options[el.selectedIndex]
        ? el.options[el.selectedIndex].textContent : el.value;
      parts.push(labels[fid] + ': ' + txt);
    }
  });
  if (_searchHits) parts.push('Search: “' + _searchQuery + '”');
  return parts;
}
function refreshGraphEmpty(drawn) {
  var box = document.getElementById('graph-empty');
  if (!box) return;
  var parts = activeFilterSummary();
  if (drawn === 0 && parts.length) {
    var txt = document.getElementById('graph-empty-filters');
    if (txt) txt.textContent =
      '0 theorems match ' + parts.join(' + ') + '.';
    box.hidden = false;
  } else {
    box.hidden = true;
  }
}
function resetAllGraphFilters() {
  ['filter-field', 'filter-technique', 'filter-strength',
   'filter-formal', 'filter-depth'].forEach(function (fid) {
    var el = document.getElementById(fid);
    if (el) el.value = 'all';
  });
  var search = document.getElementById('graph-search');
  if (search) search.value = '';
  _searchQuery = '';
  _searchHits = null;
  applyFilters();
}

window.onClusterChange = function () {
  refreshGraphCount();
};

function applyFilters() {
  var vis = searchedTheorems(visibleTheorems());
  var set = visibleIdSetFor(vis);
  /* Cycle 22 (MN-BL-19): a search hit inside a collapsed field
   * cluster auto-expands that cluster, so matches are never
   * hidden by collapse state. Guarded — absent is safe. */
  if (_searchHits && window.MathnetGraph &&
      typeof MathnetGraph.expandFieldsFor === 'function')
    MathnetGraph.expandFieldsFor(_searchHits.map(function (h) {
      return h.id;
    }));
  if (window.MathnetGraph)
    MathnetGraph.applyVisibility(Object.keys(set));
  refreshGraphCount();
}

['filter-field', 'filter-technique', 'filter-strength',
 'filter-formal', 'filter-depth'].forEach(function (fid) {
  var el = document.getElementById(fid);
  if (el) el.addEventListener('change', applyFilters);
});

/* Cycle 24 Increment 3 (app-review Proposal 4): Concept
 * links toggle — checked by default so the graph loads with
 * the full geometry; unchecking hides concept nodes, edges
 * and labels via MathnetGraph.setShowConcepts. */
var _toggleConcepts = document.getElementById('toggle-concepts');
if (_toggleConcepts) {
  _toggleConcepts.addEventListener('change', function () {
    if (window.MathnetGraph &&
        typeof MathnetGraph.setShowConcepts === 'function')
      MathnetGraph.setShowConcepts(_toggleConcepts.checked);
    if (window.MathnetPrefs) MathnetPrefs.set(
      { showConcepts: _toggleConcepts.checked });
  });
}

/* Theme Increment: Atmosphere toggle (proof-symbol rain +
 * deduction pulses). Persisted on-device; reduced-motion
 * default-off is applied by prefsInit. */
var _toggleAtmo = document.getElementById('toggle-atmosphere');
if (_toggleAtmo) {
  _toggleAtmo.addEventListener('change', function () {
    if (window.MathnetGraph &&
        typeof MathnetGraph.setAtmosphere === 'function')
      MathnetGraph.setAtmosphere(_toggleAtmo.checked);
    if (window.MathnetPrefs) MathnetPrefs.set(
      { atmosphere: _toggleAtmo.checked, atmosphereSet: true });
  });
}

/* Theme Increment: persist collapsed fields whenever the
 * drawn counts change (cluster chips live in graph_v2; the
 * clusterChange notification is the single refresh path). */
var _origClusterChange = window.onClusterChange;
window.onClusterChange = function () {
  if (_origClusterChange) _origClusterChange();
  if (window.MathnetPrefs && window.MathnetGraph &&
      typeof MathnetGraph.getCollapsedFields === 'function') {
    var cf = MathnetGraph.getCollapsedFields();
    MathnetPrefs.set({ collapsedFields: Object.keys(cf) });
  }
};

/* Theme Increment wow strip (spec (f)2): three one-click
 * first-session actions + remembered dismissal. */
var _wowLandmark = document.getElementById('wow-landmark');
if (_wowLandmark) _wowLandmark.addEventListener('click',
  function () {
    if (!window.MathnetGraph) return;
    if (typeof inspectorState !== 'undefined')
      inspectorState.tab = 'evidence';
    MathnetGraph.focusNode('riemann-hypothesis');
    MathnetGraph.selectNode('riemann-hypothesis');
  });
var _wowKnockout = document.getElementById('wow-knockout');
if (_wowKnockout) _wowKnockout.addEventListener('click',
  function () {
    if (!window.MathnetGraph) return;
    MathnetGraph.setKnockout('bezout');
    MathnetGraph.focusNode('bezout');
  });
var _wowBeginner = document.getElementById('wow-beginner');
if (_wowBeginner) _wowBeginner.addEventListener('click',
  function () {
    openDetail('sqrt2', 'journey', 0);
  });
var _wowDismiss = document.getElementById('wow-dismiss');
if (_wowDismiss) _wowDismiss.addEventListener('click',
  function () {
    var strip = document.getElementById('wow-strip');
    if (strip) strip.hidden = true;
    if (window.MathnetPrefs) MathnetPrefs.set(
      { wowDismissed: true });
  });
var _graphEmptyReset = document.getElementById('graph-empty-reset');
if (_graphEmptyReset) _graphEmptyReset.addEventListener('click',
  resetAllGraphFilters);

var _searchEl = document.getElementById('graph-search');
if (_searchEl) {
  /* Typing filters live: non-matches hide (mirror + counter
   * stay in sync) and the camera refits via applyVisibility.
   * Clearing the box restores the filter-only view. */
  _searchEl.addEventListener('input', function () {
    _searchQuery = _searchEl.value.trim();
    _searchHits = _searchQuery
      ? searchTheorems(searchData(), _searchQuery) : null;
    applyFilters();
  });
  _searchEl.addEventListener('keydown', function (e) {
    if (e.key !== 'Enter') return;
    if (!window.MathnetGraph) return;
    var hits = searchTheorems(searchData(), _searchEl.value);
    /* Cycle 22: focus the first hit visible under the
     * current filters + search; if none is visible, do
     * nothing rather than jumping to a hidden node. */
    var target = firstVisibleHit(hits, currentVisibleIds());
    if (!target) return;
    /* Auto-expand hook (WS-C): open any collapsed field
     * clusters holding hits before focusing, when the
     * graph provides it. Guarded — absent is safe. */
    if (typeof MathnetGraph.expandFieldsFor === 'function')
      MathnetGraph.expandFieldsFor(hits.map(function (h) {
        return h.id;
      }));
    MathnetGraph.focusNode(target.id || target);
  });
}

var _clearBtn = document.getElementById('chain-clear');
if (_clearBtn) _clearBtn.addEventListener('click', function () {
  if (window.MathnetGraph) MathnetGraph.clearSelection();
});

var _pinBtn = document.getElementById('pin-tree');
if (_pinBtn) _pinBtn.addEventListener('click', function () {
  if (selectedId && window.MathnetGraph)
    MathnetGraph.pinPath(selectedId);
});

renderInspector(null);
applyFilters();
