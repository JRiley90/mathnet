/* MATHNET graph wiring (Cycle 20): connects graph_v2.js
 * (window.MathnetGraph) to the inspector, filters, search,
 * chain banner and edge panel. Globals from the generator:
 * PROOFS, CONCEPTS, EDGES (objects, model direction),
 * LAYOUT, NODES; from detail_v20.js: renderInspector;
 * from query_engine.js: searchTheorems. */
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

function applyFilters() {
  var vis = visibleTheorems();
  var ids = vis.map(function (p) { return p.id; });
  var set = {};
  ids.forEach(function (id) { set[id] = true; });
  EDGES.forEach(function (e) {
    if (set[e.from] && conceptById(e.to)) set[e.to] = true;
  });
  if (window.MathnetGraph)
    MathnetGraph.applyVisibility(Object.keys(set));
  var count = document.getElementById('graph-count');
  if (count)
    count.textContent = 'Showing ' + vis.length + ' of ' +
      PROOFS.length + ' theorems';
}

['filter-field', 'filter-technique', 'filter-strength',
 'filter-formal', 'filter-depth'].forEach(function (fid) {
  var el = document.getElementById(fid);
  if (el) el.addEventListener('change', applyFilters);
});

var _searchEl = document.getElementById('graph-search');
if (_searchEl) {
  _searchEl.addEventListener('keydown', function (e) {
    if (e.key !== 'Enter') return;
    var hits = searchTheorems(
      { proofs: PROOFS, edges: EDGES, concepts: CONCEPTS,
        targetQueue: TARGET_QUEUE }, _searchEl.value);
    if (hits.length && window.MathnetGraph)
      MathnetGraph.focusNode(hits[0].id);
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
