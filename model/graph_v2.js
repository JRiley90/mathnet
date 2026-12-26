/* ================= MATHNET Graph v2 (Cycle 20, WS-D) =================
   Canvas 2D replacement for the Cycle 19 SVG graph.

   Generator contract (see cycle20-work/ws-d/graph-v2-notes.md):
     globals:  LAYOUT  {desktop, narrow} from model/graph_layout.py
               NODES   id -> {title, sub, kind, field, depth, mnId,
                              gate (theorems: ESTABLISHED |
                              UNDER_CHALLENGE — drives node colour)}
               EDGES   [{from, to, label, relationship, sourceTitle}]
                       (from = dependent, to = prerequisite; ids are
                       layout node ids, matching LAYOUT)
     callbacks (generator-defined, all optional):
               onSelectNode(id), onSelectEdge(edge), onClear(),
               onHover(id|null, placement|null)
     DOM:      #graph-stage (container), #graph-canvas (canvas),
               #graph-mirror (sr-only a11y mirror container),
               #pin-path (Pin-a-Path container),
               #graph-preview (hover preview card; generator fills it),
               #zoom-in / #zoom-out / #zoom-reset (wired if present)

   Draw order (Cycle 19 live-fix lesson): edges -> node halos/cores
   -> node labels -> cluster pills -> edge labels (topmost, with
   halo) -> focus ring. Edge labels show only on hover, on an
   active chain, or at zoom >= 1.35x fit-all. Colours come from
   CSS vars read at draw time, so a theme toggle only needs
   redraw().

   Cycle 22 (MN-BL-19): field-cluster collapse/expand. A collapsed
   field's visible theorems hide behind one pill at their centroid;
   incident edges aggregate to the pill centre (alpha 0.35, no
   labels); the mirror lists drawn nodes + pill buttons; legend
   chips (#graph-clusters, created by JS after the stage) toggle
   fields; selection/search auto-expand via expandFieldsFor().
   Default all-expanded: painting is unchanged until a collapse.

   Cycle 23: dependency knockout simulator (blastRadius over
   recorded dependents; banner + controls JS-created after
   the stage; knockout painting takes precedence over chain
   dimming; first Escape exits the simulation) and
   Collapse all / Expand all cluster buttons
   (setAllFieldsCollapsed, one clusterChange notification).
   ===================================================================== */
(function(){
'use strict';

/* ---------------- pure helpers (Node-tested) ---------------- */
function clampNum(v, lo, hi){ return Math.max(lo, Math.min(hi, v)); }

function easeOutCubic(t){ t = clampNum(t, 0, 1); return 1 - Math.pow(1 - t, 3); }

/* Quadratic Bezier point. p0/c/p1 are {x, y}. */
function bezierPoint(p0, c, p1, t){
  var mt = 1 - t;
  return { x: mt*mt*p0.x + 2*mt*t*c.x + t*t*p1.x,
           y: mt*mt*p0.y + 2*mt*t*c.y + t*t*p1.y };
}

/* Sampled distance from pt to the Bezier curve (33 samples). */
function bezierDistance(p0, c, p1, pt){
  var best = Infinity, prev = bezierPoint(p0, c, p1, 0);
  for (var i = 1; i <= 32; i++){
    var cur = bezierPoint(p0, c, p1, i / 32);
    var d = segDist(prev, cur, pt);
    if (d < best) best = d;
    prev = cur;
  }
  return best;
}
function segDist(a, b, pt){
  var dx = b.x - a.x, dy = b.y - a.y;
  var len2 = dx*dx + dy*dy;
  var t = len2 === 0 ? 0 : clampNum(((pt.x-a.x)*dx + (pt.y-a.y)*dy) / len2, 0, 1);
  var px = a.x + t*dx, py = a.y + t*dy;
  return Math.hypot(pt.x - px, pt.y - py);
}

/* Pinch/wheel camera maths (ported from Cycle 19). View {x, y, k}
   maps world -> stage px: screen = world*k + (x, y). Given the view
   at gesture start (v0, k0), the stage-px point under the initial
   midpoint (u0), the stage-px point under the current midpoint (u)
   and the finger-distance ratio, return the new view keeping the
   anchored world point under the moving midpoint. k is clamped. */
function pinchView(v0, k0, u0, u, ratio, kMin, kMax){
  var k = clampNum(k0 * ratio, kMin, kMax);
  var ax = (u0.x - v0.x) / k0, ay = (u0.y - v0.y) / k0;
  return { x: u.x - k*ax, y: u.y - k*ay, k: k };
}

/* Hover-preview placement (ported from Cycle 19): prefer right of
   the node rect, flip left on overflow, then clamp fully inside the
   stage on both axes. r/st are {left, top, width, height} rects in
   the same coordinate space; cw/ch the card's measured size.
   Returns {left, top} relative to the stage. */
function previewPlacement(r, st, cw, ch){
  var margin = 8, gap = 14;
  var left = r.left - st.left + r.width + gap;
  if (left + cw > st.width - margin) left = r.left - st.left - cw - gap;
  if (left < margin) left = margin;
  if (left + cw > st.width - margin) left = Math.max(margin, st.width - margin - cw);
  var top = r.top - st.top - 8;
  if (top + ch > st.height - margin) top = st.height - margin - ch;
  if (top < margin) top = margin;
  return { left: left, top: top };
}

/* Clamp a view so the layout cannot be panned entirely off-stage:
   the stage centre must stay within the layout expanded by half
   the visible world size on each side. */
function clampView(view, layout, stageW, stageH){
  var k = view.k;
  var cx = (stageW/2 - view.x) / k, cy = (stageH/2 - view.y) / k;
  var hw = stageW / (2*k), hh = stageH / (2*k);
  cx = clampNum(cx, -hw, layout.w + hw);
  cy = clampNum(cy, -hh, layout.h + hh);
  return { x: stageW/2 - cx*k, y: stageH/2 - cy*k, k: k };
}

/* Prerequisite cone (ancestors, following from->to) and dependent
   cone (descendants, reverse), BFS, returned as sorted arrays
   excluding the node itself. */
function cones(id, edges){
  var _idx = (typeof window !== "undefined" && window.MATHNET_INDEX) ? window.MATHNET_INDEX : null;
  if (_idx && typeof EDGES !== "undefined" && edges === EDGES && _idx.anc && _idx.desc){
    return { ancestors: (_idx.anc[id] || []).map(function(e){ return e[0]; }).sort(),
             descendants: (_idx.desc[id] || []).map(function(e){ return e[0]; }).sort() };
  }
  function bfs(start, next){
    var seen = {}, out = [], queue = [start];
    seen[start] = true;
    while (queue.length){
      var cur = queue.shift();
      var ns = next(cur);
      for (var i = 0; i < ns.length; i++){
        if (!seen[ns[i]]){ seen[ns[i]] = true; out.push(ns[i]); queue.push(ns[i]); }
      }
    }
    return out.sort();
  }
  var anc = bfs(id, function(cur){
    var r = [];
    for (var i = 0; i < edges.length; i++) if (edges[i].from === cur) r.push(edges[i].to);
    return r;
  });
  var desc = bfs(id, function(cur){
    var r = [];
    for (var i = 0; i < edges.length; i++) if (edges[i].to === cur) r.push(edges[i].from);
    return r;
  });
  return { ancestors: anc, descendants: desc };
}

/* Pin-a-Path layering: longest-path layers over the prerequisite
   cone of `id`. Layer 0 = sources (concepts / theorems with no
   prerequisites inside the cone); the target lands in the last
   layer. Returns rows (arrays of ids, sorted) top -> bottom. */
function pinPathLayout(id, edges){
  var cone = cones(id, edges).ancestors;
  var inCone = {}; inCone[id] = true;
  cone.forEach(function(n){ inCone[n] = true; });
  var prereqs = {};
  Object.keys(inCone).forEach(function(n){ prereqs[n] = []; });
  edges.forEach(function(e){
    if (inCone[e.from] && inCone[e.to]) prereqs[e.from].push(e.to);
  });
  var layer = {};
  function depthOf(n, seen){
    if (layer[n] !== undefined) return layer[n];
    if (seen[n]) return 0;
    seen[n] = true;
    var ps = prereqs[n] || [];
    var d = ps.length ? 1 + Math.max.apply(null, ps.map(function(p){ return depthOf(p, seen); })) : 0;
    layer[n] = d;
    return d;
  }
  Object.keys(inCone).forEach(function(n){ depthOf(n, {}); });
  var maxL = Math.max.apply(null, Object.keys(layer).map(function(n){ return layer[n]; }));
  var rows = [];
  for (var l = 0; l <= maxL; l++){
    rows.push(Object.keys(inCone).filter(function(n){ return layer[n] === l; }).sort());
  }
  return rows;
}

/* Accessibility-mirror membership (Cycle 20b Q5): the sr-only
   mirror lists exactly the currently visible nodes, sorted.
   buildMirror() creates one tabbable button per id returned
   here, so a filtered-out theorem is absent from the tab order.
   Pure so the Node suite in R21 can prove the sync. */
function mirrorIds(posObj, visSet){
  return Object.keys(posObj).sort().filter(function(id){
    return !visSet || !!visSet[id];
  });
}

/* Keyboard-focus ring geometry (Cycle 21): a double ring —
   outer solid ink ring + inner accent ring — drawn around the
   focused node's core so keyboard focus is unmistakable on the
   canvas in both themes. Radii are world units. */
function focusRingSpec(kind, coreR){
  var r = (coreR && coreR[kind]) || 19;
  return { innerR: r + 6, outerR: r + 11 };
}

/* The node a mirror-button focus must highlight: the focused id
   when it exists and is currently visible, else null (a hidden
   node never gets a ring). Pure focus->highlight mapping. */
function focusHighlight(id, posObj, visSet){
  if (!id || !posObj || !posObj[id]) return null;
  if (visSet && !visSet[id]) return null;
  return id;
}

/* If `node` (world coords) falls outside the stage under
   `view`, return a view centred on it at the same zoom
   (clamped); otherwise null (no camera move needed). Used when
   keyboard focus lands on an off-screen node. */
function ensureVisibleView(view, stageW, stageH, node, layout){
  var sx = node.x * view.k + view.x, sy = node.y * view.k + view.y;
  var margin = 24;
  if (sx >= margin && sx <= stageW - margin &&
      sy >= margin && sy <= stageH - margin) return null;
  return clampView({ x: stageW/2 - node.x * view.k,
                     y: stageH/2 - node.y * view.k, k: view.k },
                   layout, stageW, stageH);
}

/* Bounding box of the visible nodes (world coords), expanded by
   `pad` world units on every side for labels/halos. Null when
   nothing is visible. */
function visibleBox(posObj, visSet, pad){
  var ids = mirrorIds(posObj, visSet);
  if (!ids.length) return null;
  var minX = Infinity, minY = Infinity, maxX = -Infinity, maxY = -Infinity;
  ids.forEach(function(id){
    var n = posObj[id];
    if (n.x < minX) minX = n.x;
    if (n.y < minY) minY = n.y;
    if (n.x > maxX) maxX = n.x;
    if (n.y > maxY) maxY = n.y;
  });
  return { minX: minX - pad, minY: minY - pad,
           maxX: maxX + pad, maxY: maxY + pad };
}

/* View fitting `box` into the stage (centred, zoom clamped to
   [kMinV, kMaxV]). Degenerate boxes (single node) fit at kMaxV
   centred on the node. */
function fitViewToBox(box, stageW, stageH, kMinV, kMaxV){
  var bw = Math.max(1, box.maxX - box.minX);
  var bh = Math.max(1, box.maxY - box.minY);
  var k = clampNum(Math.min(stageW / bw, stageH / bh), kMinV, kMaxV);
  var cx = (box.minX + box.maxX) / 2, cy = (box.minY + box.maxY) / 2;
  return { x: stageW/2 - cx * k, y: stageH/2 - cy * k, k: k };
}

/* Zero-size guard (Cycle 21): a stage with no layout size (its
   view is display:none, or layout has not run yet) must defer
   drawing instead of painting a 50px-clamped blank canvas. */
function drawDecision(w, h){
  return (w > 0 && h > 0) ? 'draw' : 'defer';
}

/* Defer-path action (Cycle 22, Gemini catch #1): a deferred draw
   must NOT queue another animation frame — while the stage stays
   zero-size (hidden tab / display:none view) that spins rAF
   forever. The draw is only marked pending; the ResizeObserver,
   IntersectionObserver and visibilitychange handlers already
   reschedule as soon as the stage can paint again. Pure so the
   Node suite can prove no frame is queued from the defer path. */
function drawDeferAction(){
  return { schedule: false, needsRedraw: true };
}

/* Coalescing redraw scheduler: any number of schedule() calls
   before the frame fires produce exactly one draw. The frame
   callback is injected so Node can test the coalescing. */
function makeRedrawScheduler(requestFrame){
  var pending = false;
  return {
    schedule: function(fn){
      if (pending) return false;
      pending = true;
      requestFrame(function(){ pending = false; fn(); });
      return true;
    },
    pending: function(){ return pending; }
  };
}

/* ---------------- field-cluster collapse (Cycle 22, MN-BL-19) ----
   A collapsed field hides its visible theorem nodes behind one
   pill at their centroid; concepts never collapse. State is a
   plain {field: true} map (absent/false = expanded; the default
   {} changes nothing). Every function here is pure: pos is
   id -> {x, y, kind}, nodesMeta is id -> {kind, field, ...}
   (the generator's NODES; concepts carry field = sub, so the
   theorem test is on kind, never on field presence),
   visibleSet is null (all visible) or id -> true. */

function nodeKindOf(id, pos, nodesMeta){
  var meta = (nodesMeta && nodesMeta[id]) || {};
  if (meta.kind) return meta.kind;
  return (pos && pos[id] && pos[id].kind) || null;
}
function fieldOfNode(id, nodesMeta){
  var meta = (nodesMeta && nodesMeta[id]) || {};
  return meta.field || null;
}
function _clusterVisible(id, visibleSet){
  return !visibleSet || !!visibleSet[id];
}
function _isCollapsedTheorem(id, pos, nodesMeta, collapsedFields){
  if (!collapsedFields) return false;
  if (nodeKindOf(id, pos, nodesMeta) !== 'theorem') return false;
  var f = fieldOfNode(id, nodesMeta);
  return !!(f && collapsedFields[f]);
}

/* A node is drawn iff it passes the filter/search visibility
   AND is not a theorem inside a collapsed field. */
function nodeDrawVisible(id, pos, nodesMeta, visibleSet, collapsedFields){
  if (!pos || !pos[id]) return false;
  if (!_clusterVisible(id, visibleSet)) return false;
  return !_isCollapsedTheorem(id, pos, nodesMeta, collapsedFields);
}
function drawVisibleSet(pos, nodesMeta, visibleSet, collapsedFields){
  var out = {};
  Object.keys(pos || {}).forEach(function(id){
    if (nodeDrawVisible(id, pos, nodesMeta, visibleSet, collapsedFields))
      out[id] = true;
  });
  return out;
}

/* One pill per collapsed field that has at least one visible
   theorem: centroid of those theorems, their sorted ids, and
   the visible count. Sorted by field name for determinism. */
function clusterPills(pos, nodesMeta, visibleSet, collapsedFields){
  var byField = {};
  Object.keys(pos || {}).sort().forEach(function(id){
    if (!_clusterVisible(id, visibleSet)) return;
    if (!_isCollapsedTheorem(id, pos, nodesMeta, collapsedFields)) return;
    var f = fieldOfNode(id, nodesMeta);
    if (!byField[f]) byField[f] = [];
    byField[f].push(id);
  });
  return Object.keys(byField).sort().map(function(f){
    var ids = byField[f];
    var sx = 0, sy = 0;
    ids.forEach(function(id){ sx += pos[id].x; sy += pos[id].y; });
    return { field: f, x: sx / ids.length, y: sy / ids.length,
             count: ids.length, ids: ids.slice() };
  });
}

/* Mirror membership with clusters (Cycle 22): the sr-only mirror
   lists exactly what is drawn — drawn nodes sorted by id, then
   one pill entry per collapsed field sorted by field. With
   nothing collapsed this is exactly mirrorIds(). mirrorIds()
   itself keeps its old signature for existing callers/tests. */
function mirrorEntries(pos, nodesMeta, visibleSet, collapsedFields){
  var entries = Object.keys(pos || {}).sort().filter(function(id){
    return nodeDrawVisible(id, pos, nodesMeta, visibleSet, collapsedFields);
  }).map(function(id){ return { kind: 'node', id: id }; });
  clusterPills(pos, nodesMeta, visibleSet, collapsedFields)
    .forEach(function(p){
      entries.push({ kind: 'pill', field: p.field, count: p.count });
    });
  return entries;
}

/* Counter honesty: visible theorems hidden inside collapsed
   clusters, and the full visible/drawn arithmetic the wiring
   needs for "Showing X of N theorems (Y in collapsed
   clusters)" (X = drawnTheorems). */
function clusterHiddenCount(pos, nodesMeta, visibleSet, collapsedFields){
  var n = 0;
  clusterPills(pos, nodesMeta, visibleSet, collapsedFields)
    .forEach(function(p){ n += p.count; });
  return n;
}
function clusterSummary(pos, nodesMeta, visibleSet, collapsedFields){
  var visibleTheorems = 0, drawnTheorems = 0;
  var visibleNodes = 0, drawnNodes = 0;
  Object.keys(pos || {}).forEach(function(id){
    if (!_clusterVisible(id, visibleSet)) return;
    visibleNodes++;
    var drawn = nodeDrawVisible(id, pos, nodesMeta, visibleSet,
                                collapsedFields);
    if (drawn) drawnNodes++;
    if (nodeKindOf(id, pos, nodesMeta) === 'theorem'){
      visibleTheorems++;
      if (drawn) drawnTheorems++;
    }
  });
  return { visibleTheorems: visibleTheorems,
           drawnTheorems: drawnTheorems,
           hiddenInClusters: visibleTheorems - drawnTheorems,
           visibleNodes: visibleNodes, drawnNodes: drawnNodes };
}

/* Fields present among the theorems, with total and currently
   visible counts — the legend-chip data. Sorted by field. */
function fieldList(pos, nodesMeta, visibleSet){
  var byField = {};
  Object.keys(pos || {}).sort().forEach(function(id){
    if (nodeKindOf(id, pos, nodesMeta) !== 'theorem') return;
    var f = fieldOfNode(id, nodesMeta);
    if (!f) return;
    if (!byField[f]) byField[f] = { field: f, total: 0, visible: 0 };
    byField[f].total++;
    if (_clusterVisible(id, visibleSet)) byField[f].visible++;
  });
  return Object.keys(byField).sort().map(function(f){ return byField[f]; });
}

/* Immutable collapse-state transitions (inputs never mutated). */
function toggleCollapsed(collapsedFields, field, on){
  var out = {};
  Object.keys(collapsedFields || {}).forEach(function(f){
    if (collapsedFields[f]) out[f] = true;
  });
  if (on) out[field] = true; else delete out[field];
  return out;
}
function expandFields(collapsedFields, fields){
  var out = toggleCollapsed(collapsedFields, null, false);
  (fields || []).forEach(function(f){ delete out[f]; });
  return out;
}

/* Collapse-all / expand-all transitions (Cycle 23, Build E):
   collapseAllFields maps every field to collapsed; the
   all-collapsed / none-collapsed summary drives the two
   buttons' disabled states. Pure, inputs never mutated. */
function collapseAllFields(fields){
  var out = {};
  (fields || []).forEach(function(f){ if (f) out[f] = true; });
  return out;
}
function allCollapsedState(fields, collapsedFields){
  var list = fields || [];
  var collapsed = 0;
  list.forEach(function(f){
    if (collapsedFields && collapsedFields[f]) collapsed++;
  });
  return { total: list.length, collapsed: collapsed,
           allCollapsed: list.length > 0 && collapsed === list.length,
           noneCollapsed: collapsed === 0 };
}

/* Collapsed fields that contain any of `ids` (theorems only) —
   the search/selection auto-expand decision. Sorted, deduped. */
function fieldsToExpandFor(ids, nodesMeta, collapsedFields){
  var found = {};
  (ids || []).forEach(function(id){
    if (!id || !collapsedFields) return;
    var meta = (nodesMeta && nodesMeta[id]) || {};
    if (meta.kind && meta.kind !== 'theorem') return;
    var f = fieldOfNode(id, nodesMeta);
    if (f && collapsedFields[f]) found[f] = true;
  });
  return Object.keys(found).sort();
}
/* Chain auto-expand: the selected/hover node must never be
   invisible, so its field expands. (Cone members in other
   collapsed fields stay collapsed; their pills highlight.) */
function chainAutoExpand(selectedId, hoverId, nodesMeta, collapsedFields){
  return fieldsToExpandFor([selectedId, hoverId], nodesMeta,
                           collapsedFields);
}
/* Collapsing a field that holds the selection/hover/focus
   clears that state instead of leaving it invisible. */
function collapseSideEffects(field, selectedId, hoverId, focusId,
                             nodesMeta){
  function inside(id){
    return !!id && fieldOfNode(id, nodesMeta) === field &&
      (!nodesMeta[id] || !nodesMeta[id].kind ||
       nodesMeta[id].kind === 'theorem');
  }
  return { clearSelection: inside(selectedId),
           clearHover: inside(hoverId),
           clearFocus: inside(focusId) };
}

/* Pill text + accessible name. */
function pillText(field, count){
  return field + ' · ' + count + (count === 1 ? ' theorem' : ' theorems');
}
function pillAriaLabel(field, count){
  return 'Field cluster: ' + field + ', ' + count +
    (count === 1 ? ' theorem' : ' theorems') +
    ' collapsed. Press Enter to expand.';
}
/* Pill geometry (world units): a stadium centred on the pill
   centroid, wide enough for the pill text at `fontPx` (the
   layout title font) with padding; the canvas draws exactly
   this rect, so hit-testing and painting cannot disagree. */
function pillRect(pill, fontPx){
  var fp = fontPx || 16;
  var w = Math.max(120, pillText(pill.field, pill.count).length *
                   fp * 0.62 + 32);
  var h = fp * 2;
  return { x0: pill.x - w / 2, y0: pill.y - h / 2,
           x1: pill.x + w / 2, y1: pill.y + h / 2,
           w: w, h: h, cx: pill.x, cy: pill.y };
}
function hitTestPill(pills, pt, k, fontPx){
  var inflate = Math.max(3, 8 / (k || 1));
  var best = null, bestD = Infinity;
  (pills || []).forEach(function(p){
    var r = pillRect(p, fontPx);
    if (pt.x < r.x0 - inflate || pt.x > r.x1 + inflate ||
        pt.y < r.y0 - inflate || pt.y > r.y1 + inflate) return;
    var d = Math.hypot(pt.x - p.x, pt.y - p.y);
    if (d < bestD){ bestD = d; best = p; }
  });
  return best;
}
function pillFocusHighlight(field, pills){
  if (!field) return null;
  var found = null;
  (pills || []).forEach(function(p){ if (p.field === field) found = p; });
  return found;
}

/* Resolve an edge's drawn endpoints: a collapsed theorem
   endpoint resolves to its pill centre (aggregated); an edge
   with both ends in the same pill is internal (not drawn).
   Resolution goes through pills[].ids, with a nodesMeta field
   fallback. Null when an endpoint cannot be resolved. */
function edgeEndpoints(e, pos, pills, collapsedFields, nodesMeta){
  var pillById = {}, pillByField = {};
  (pills || []).forEach(function(p){
    pillByField[p.field] = p;
    (p.ids || []).forEach(function(id){ pillById[id] = p; });
  });
  function resolve(id){
    if (pillById[id]) return { pill: pillById[id] };
    if (nodesMeta && collapsedFields){
      var f = fieldOfNode(id, nodesMeta);
      if (f && collapsedFields[f] && pillByField[f] &&
          nodeKindOf(id, pos, nodesMeta) === 'theorem')
        return { pill: pillByField[f] };
    }
    if (pos && pos[id]) return { node: pos[id] };
    return null;
  }
  var a = resolve(e.from), b = resolve(e.to);
  if (!a || !b) return null;
  function pt(r){ return r.pill ? { x: r.pill.x, y: r.pill.y }
                                : { x: r.node.x, y: r.node.y }; }
  function key(r, id){ return r.pill ? 'pill:' + r.pill.field : id; }
  var fromKey = key(a, e.from), toKey = key(b, e.to);
  var aggregated = !!(a.pill || b.pill);
  return { from: pt(a), to: pt(b), fromKey: fromKey, toKey: toKey,
           aggregated: aggregated,
           internal: aggregated && fromKey === toKey };
}

/* Drawn edge bundles: visible edges grouped by resolved
   endpoint pair, so N theorem edges between two collapsed
   fields draw as one pill->pill bundle (count = N, refs keep
   the original edges for chain tests). Internal edges (both
   ends in one pill) and filter-hidden edges are excluded.
   Sorted by (fromKey, toKey). */
function aggregatedEdges(edges, pos, nodesMeta, visibleSet,
                         collapsedFields){
  var pills = clusterPills(pos, nodesMeta, visibleSet, collapsedFields);
  var byKey = {};
  (edges || []).forEach(function(e){
    if (!_clusterVisible(e.from, visibleSet) ||
        !_clusterVisible(e.to, visibleSet)) return;
    var ep = edgeEndpoints(e, pos, pills, collapsedFields, nodesMeta);
    if (!ep || ep.internal) return;
    var k = ep.fromKey + '\n' + ep.toKey;
    if (!byKey[k]){
      byKey[k] = { fromKey: ep.fromKey, toKey: ep.toKey,
                   from: ep.from, to: ep.to,
                   aggregated: ep.aggregated, count: 0, refs: [] };
    }
    byKey[k].count++;
    byKey[k].refs.push(e);
  });
  return Object.keys(byKey).sort().map(function(k){ return byKey[k]; });
}

/* Cycle 24 Increment 3 (app-review Proposal 4, MN-BL-19):
   concept-link hierarchy for the 40-node graph. A bundle is
   a concept bundle when every recorded edge in it points at
   a concept node (theorem -> concept). Concept edges paint
   at alpha 0.30, theorem -> theorem edges at 0.62 (plain)
   or 0.35 (aggregated pill bundles, already de-emphasised).
   The Concept-links toggle (default ON, so load-time
   geometry is the full graph) removes concept nodes, their
   edges and their labels from the drawn set. Pure helpers
   so the Node suite pins the exact alphas. */
function isConceptNode(id, nodesMeta){
  var meta = (nodesMeta || {})[id];
  return !!meta && meta.kind === 'concept';
}
function bundleIsConcept(bundle, nodesMeta){
  var refs = (bundle && bundle.refs) || [];
  if (!refs.length) return false;
  return refs.every(function(e){ return isConceptNode(e.to, nodesMeta); });
}
function conceptEdgeAlpha(isConcept, aggregated){
  if (isConcept) return 0.30;
  return aggregated ? 0.35 : 0.62;
}
function withoutConcepts(bundles, nodesMeta){
  return (bundles || []).filter(function(b){
    return !bundleIsConcept(b, nodesMeta) &&
      !isConceptNode(b.fromKey, nodesMeta) &&
      !isConceptNode(b.toKey, nodesMeta);
  });
}
function drawnSetWithoutConcepts(drawnSet, nodesMeta){
  var out = {};
  Object.keys(drawnSet || {}).forEach(function(id){
    if (!isConceptNode(id, nodesMeta)) out[id] = true;
  });
  return out;
}

/* Fields whose pill contains at least one chain member
   (selected + cones), for pill chain-highlighting. */
function chainPillFields(pills, chainIdSet){
  if (!chainIdSet) return [];
  var out = [];
  (pills || []).forEach(function(p){
    var hit = (p.ids || []).some(function(id){ return !!chainIdSet[id]; });
    if (hit) out.push(p.field);
  });
  return out.sort();
}

/* ---- Theme Increment (Cycle 24, Gemini "Verified Matrix
   Observatory" spec Rank 2): canvas palette + pure paint
   decisions. CANVAS_THEME hex/rgba values are the spec's
   Rank 2 constants, except the light rain alphas (fix
   pass 3, RSI-12 redesign): the spec/fix-pass-2 light
   rain alphas (0.06/0.10) passed luminance-ratio maths
   yet were not perceptible in live captures, so light
   rain is 0.20/0.32, derived from 390px capture
   evidence and pinned by the R35 capture-based
   perceptibility gate (pixel sampling of the rendered
   stage), not by CR maths alone. Dark rain is 0.11/0.22
   (Gemini Fix A1, 9 Dec 2026): the prior dark alphas
   (0.048/0.095) measured ghost-faint in capture — the
   same defect class as the failed light 0.06/0.10 — so
   both light 0.20/0.32 and dark 0.11/0.22 were
   calibrated from 390×480 capture evidence under
   RSI-12 and are pinned by honest perceptibility
   floors in the R35 gate (sabotage proof R35-27b).
   theme() below still reads the
   CSS tokens for the semantic colours so CSS and canvas can
   never drift apart. Pure helpers are Node-tested in R34. */
var CANVAS_THEME = {
  dark: {
    bg: "#101216", bgCenter: "#181C22",
    gridMinor: "rgba(76,201,214,0.035)",
    gridMajor: "rgba(76,201,214,0.075)",
    rainGlyph: "rgba(76,201,214,0.11)",
    rainHead: "rgba(76,201,214,0.22)",
    cyan: "#4CC9D6", cyanFill: "#181C22",
    cyanHalo: "rgba(76,201,214,0.22)",
    phosphor: "#4CC9D6", silver: "#D1CCC4",
    silverFill: "#181C22",
    amber: "#E6A835", amberHalo: "rgba(230,168,53,0.24)",
    red: "#F87171", ink: "#EDE8DF", inkDim: "#D1CCC4",
    desc: "#4CC9D6", line: "#2B303B",
    edgeThm: "rgba(76,201,214,0.62)",
    edgeCon: "rgba(209,204,196,0.30)",
    edgeBundle: "rgba(76,201,214,0.35)",
    labelHalo: "#101216"
  },
  light: {
    bg: "#101216", bgCenter: "#181C22",
    gridMinor: "rgba(76,201,214,0.04)",
    gridMajor: "rgba(76,201,214,0.11)",
    rainGlyph: "rgba(76,201,214,0.20)",
    rainHead: "rgba(76,201,214,0.32)",
    cyan: "#4CC9D6", cyanFill: "#181C22",
    cyanHalo: "rgba(76,201,214,0.17)",
    phosphor: "#4CC9D6", silver: "#D1CCC4",
    silverFill: "#181C22",
    amber: "#E6A835", amberHalo: "rgba(230,168,53,0.20)",
    red: "#F87171", ink: "#EDE8DF", inkDim: "#D1CCC4",
    desc: "#4CC9D6", line: "#2B303B",
    edgeThm: "rgba(76,201,214,0.62)",
    edgeCon: "rgba(209,204,196,0.30)",
    edgeBundle: "rgba(76,201,214,0.35)",
    labelHalo: "#101216"
  }
};
/* Proof-symbol rain alphabet: ONLY symbols from MATHNET's
   own glossary (spec (c)1) — no decorative gibberish. */
var RAIN_SYMBOLS = ["\u2200","\u2203","\u22A2","\u220E","\u03B6",
  "\u03C0","\u2211","\u220F","\u2208","\u2115","\u2124","\u211A",
  "\u211D","\u2102","\u2192","\u2194","\u221A","\u221E","\u2264",
  "\u2261","\u039B","\u03B8","\u03C8","\u03C6"];
/* 6-layer evidence micro-arc states for one theorem node.
   layers: {L1..L6: "present"|"absent"|"not_applicable"}.
   L3 present paints phosphor (Lean PASS); other present
   layers paint cyan; an UNDER_CHALLENGE gate paints every
   present segment amber; not_applicable paints a dashed
   silver segment; absent leaves the faint track only. */
function evidenceArcSegments(layers, gate){
  var keys = ["L1","L2","L3","L4","L5","L6"];
  return keys.map(function(k){
    var st = layers ? layers[k] : "absent";
    if (st === "not_applicable") return { key: k, state: "na" };
    if (st !== "present") return { key: k, state: "off" };
    if (gate === "UNDER_CHALLENGE") return { key: k, state: "warn" };
    return { key: k, state: k === "L3" ? "lean" : "on" };
  });
}
/* Atmosphere loop gate (Cycle 22 zero-spin contract): the
   rain/pulse/reveal rAF loop runs only while the document
   is visible, the stage can paint, reduced-motion is off,
   and either Atmosphere is on or the one-shot reveal is
   active. Pure so R34 pins every stop condition. */
function atmoShouldRun(s){
  if (!s || s.hidden || s.defer || s.reducedMotion) return false;
  return !!(s.atmosphere || s.revealActive);
}
/* Touch scroll intent (fix pass 2, live-check scroll trap):
   a one-finger touch drag whose vertical travel dominates is
   a page-scroll gesture, never a graph pan — at every zoom
   level. Pure so R35 pins the threshold; the pointer
   handlers apply it whenever Move mode is off (the CSS
   touch-action:pan-y lets the browser take the scroll over
   natively, and this guard covers environments where the
   takeover does not fire). */
function scrollIntent(dx, dy){
  return Math.abs(dy) > 6 && Math.abs(dy) > Math.abs(dx);
}
/* Deduction pulse phase: 0.35 cycles/sec, seeded per edge
   so beads do not march in lockstep. */
function pulsePhase(nowMs, seed){
  var ph = (nowMs / 1000) * 0.35 + (seed || 0);
  return ph - Math.floor(ph);
}
/* First-visit scanline reveal: nodes at or above the scan
   line are locked on; below it they sit dimmed. */
function revealAlpha(screenY, scanY){
  return screenY <= scanY ? 1 : 0.15;
}
/* Deterministic rain column parameters (seeded, stateless:
   the head position derives from the clock, so any draw()
   renders the correct frame with no accumulated state). */
function rainColumn(c, nowMs, stageH){
  var seed = (c * 2654435761) % 1000 / 1000;
  /* 30-54 px/s: visibly falling at normal viewing (the
     9 Dec live re-check measured the old 10-20 px/s as
     near-static over 2s pixel comparisons). R35 pins the
     mean fall speed above a perceptible floor. */
  var speed = 30 + seed * 24;
  var span = stageH + 180;
  var headY = ((nowMs / 1000) * speed + seed * 997) % span - 90;
  return { seed: seed, speed: speed, headY: headY };
}

/* Bounding box of everything drawn (drawn node centres + pill
   rects), expanded by `pad`. With nothing collapsed this is
   exactly visibleBox(). Null when nothing is drawn. */
function drawnBox(pos, nodesMeta, visibleSet, collapsedFields, pad,
                  fontPx){
  var minX = Infinity, minY = Infinity, maxX = -Infinity, maxY = -Infinity;
  var any = false;
  Object.keys(pos || {}).forEach(function(id){
    if (!nodeDrawVisible(id, pos, nodesMeta, visibleSet, collapsedFields))
      return;
    any = true;
    var n = pos[id];
    if (n.x < minX) minX = n.x;
    if (n.y < minY) minY = n.y;
    if (n.x > maxX) maxX = n.x;
    if (n.y > maxY) maxY = n.y;
  });
  clusterPills(pos, nodesMeta, visibleSet, collapsedFields)
    .forEach(function(p){
      var r = pillRect(p, fontPx);
      any = true;
      if (r.x0 < minX) minX = r.x0;
      if (r.y0 < minY) minY = r.y0;
      if (r.x1 > maxX) maxX = r.x1;
      if (r.y1 > maxY) maxY = r.y1;
    });
  if (!any) return null;
  return { minX: minX - pad, minY: minY - pad,
           maxX: maxX + pad, maxY: maxY + pad };
}

/* ---------------- dependency knockout (Cycle 23, Build 1) -----
   "What rests on this, in the recorded graph?" blastRadius()
   BFSes DEPENDENTS of the root (edges reversed: e.from depends
   on e.to, so dependents of X are edges with to === X). The
   BFS traverses every node (theorems and concepts alike, so a
   chain theorem -> concept -> theorem is still followed), but
   only THEOREMS count as affected: a concept is a definition,
   not a proof that rests on the root. Root may be a theorem
   or a concept. Unknown root -> null. Output is deterministic
   (sorted ids, sorted fields). survivingCount excludes the
   root itself when the root is a theorem. The simulation is
   about MATHNET's recorded proof chains only: an affected
   theorem is one whose recorded proof route passes through
   the root — never a claim about the theorem's truth. */
function blastRadius(rootId, edges, nodesMeta){
  if (!rootId || !nodesMeta || !nodesMeta[rootId]) return null;
  var _bidx = (typeof window !== "undefined" && window.MATHNET_INDEX) ? window.MATHNET_INDEX : null;
  if (_bidx && typeof EDGES !== "undefined" && edges === EDGES && _bidx.desc){
    var dist = {}; dist[rootId] = 0;
    (_bidx.desc[rootId] || []).forEach(function(e){ dist[e[0]] = e[1]; });
    var direct = [], indirect = [], affectedSet = {};
    var fieldSet = {}, totalTheorems = 0;
    Object.keys(nodesMeta).forEach(function(id){
      if (nodesMeta[id] && nodesMeta[id].kind === 'theorem') totalTheorems++;
    });
    Object.keys(dist).sort().forEach(function(id){
      if (id === rootId) return;
      var meta = nodesMeta[id] || {};
      if (meta.kind !== 'theorem') return;
      affectedSet[id] = dist[id];
      if (dist[id] === 1) direct.push(id); else indirect.push(id);
      var f = fieldOfNode(id, nodesMeta);
      if (f) fieldSet[f] = true;
    });
    var rootKind = (nodesMeta[rootId] || {}).kind || null;
    var affectedCount = direct.length + indirect.length;
    return { root: rootId, rootKind: rootKind,
             direct: direct, indirect: indirect,
             affectedSet: affectedSet,
             affectedCount: affectedCount,
             directCount: direct.length,
             indirectCount: indirect.length,
             survivingCount: totalTheorems - affectedCount -
               (rootKind === 'theorem' ? 1 : 0),
             affectedFields: Object.keys(fieldSet).sort() };
  }
  var dependents = {};
  (edges || []).forEach(function(e){
    if (!dependents[e.to]) dependents[e.to] = [];
    dependents[e.to].push(e.from);
  });
  var dist = {};
  dist[rootId] = 0;
  var queue = [rootId];
  while (queue.length){
    var cur = queue.shift();
    var next = (dependents[cur] || []).slice().sort();
    for (var i = 0; i < next.length; i++){
      if (dist[next[i]] === undefined){
        dist[next[i]] = dist[cur] + 1;
        queue.push(next[i]);
      }
    }
  }
  var direct = [], indirect = [], affectedSet = {};
  var fieldSet = {}, totalTheorems = 0;
  Object.keys(nodesMeta).forEach(function(id){
    if (nodesMeta[id] && nodesMeta[id].kind === 'theorem')
      totalTheorems++;
  });
  Object.keys(dist).sort().forEach(function(id){
    if (id === rootId) return;
    var meta = nodesMeta[id] || {};
    if (meta.kind !== 'theorem') return; /* concepts: traversed, not counted */
    affectedSet[id] = dist[id];
    if (dist[id] === 1) direct.push(id); else indirect.push(id);
    var f = fieldOfNode(id, nodesMeta);
    if (f) fieldSet[f] = true;
  });
  var rootKind = (nodesMeta[rootId] || {}).kind || null;
  var affectedCount = direct.length + indirect.length;
  return { root: rootId, rootKind: rootKind,
           direct: direct, indirect: indirect,
           affectedSet: affectedSet,
           affectedCount: affectedCount,
           directCount: direct.length,
           indirectCount: indirect.length,
           survivingCount: totalTheorems - affectedCount -
             (rootKind === 'theorem' ? 1 : 0),
           affectedFields: Object.keys(fieldSet).sort() };
}

/* Knockout painting classes (pure; draw() and the Node suite
   share these decisions so painting cannot drift from tests).
   Node: 'root' | 'affected' (theorem in the blast radius) |
   'concept' (a concept other than the root — concepts are
   prerequisites, never affected) | 'survivor' (theorem
   outside the radius). nodesMeta is optional; without it a
   non-affected non-root node reads 'survivor' (kind unknown).
   With no active simulation (br null) every node is
   'survivor'/'concept' by kind and painting is unchanged. */
function knockoutNodeClass(id, br, rootId, nodesMeta){
  if (br && id === rootId) return 'root';
  if (br && br.affectedSet && br.affectedSet[id] !== undefined)
    return 'affected';
  var kind = nodesMeta && nodesMeta[id] ? nodesMeta[id].kind : null;
  return kind === 'concept' ? 'concept' : 'survivor';
}
/* Edge: 'affected' when both endpoints sit inside
   affected+root (the recorded chain through the root);
   'dim' when the edge leaves that set toward an unaffected
   prerequisite (drawn, but muted); 'normal' otherwise. */
function knockoutEdgeClass(edge, br){
  if (!br || !edge) return 'normal';
  function inside(id){
    return id === br.root ||
      (br.affectedSet && br.affectedSet[id] !== undefined);
  }
  if (inside(edge.from) && inside(edge.to)) return 'affected';
  if (inside(edge.from)) return 'dim';
  return 'normal';
}

/* Hit tests. nodes: id -> {x, y, kind}; core radii per layout. */
function hitTestNode(nodes, pt, k, coreR){
  var best = null, bestD = Infinity;
  Object.keys(nodes).sort().forEach(function(id){
    var n = nodes[id];
    var r = Math.max(coreR[n.kind] || 19, 22 / k);
    var d = Math.hypot(pt.x - n.x, pt.y - n.y);
    if (d <= r && d < bestD){ bestD = d; best = id; }
  });
  return best;
}
function hitTestEdge(edges, nodes, pt, k){
  var best = null, bestD = Infinity;
  var thresh = 10 / k;
  edges.forEach(function(e){
    var a = nodes[e.from], b = nodes[e.to];
    if (!a || !b) return;
    var d = bezierDistance(a, { x: e.cx, y: e.cy }, b, pt);
    if (d <= thresh && d < bestD){ bestD = d; best = e; }
  });
  return best;
}

/* Recompute a Bezier control point after a node drag: chord
   midpoint + perpendicular offset clamp(0.18*chord, 12, 90) bowed
   away from the nearest non-incident node (same rule as
   graph_layout.base_control). */
function computeControl(p0, p1, nodes, incident){
  var dx = p1.x - p0.x, dy = p1.y - p0.y;
  var chord = Math.hypot(dx, dy);
  if (chord === 0) return { x: p0.x, y: p0.y - 12 };
  var px = -dy / chord, py = dx / chord;
  var off = clampNum(0.18 * chord, 12, 90);
  var best = null;
  Object.keys(nodes).sort().forEach(function(id){
    if (incident[id]) return;
    var n = nodes[id];
    var signed = (n.x - p0.x) * px + (n.y - p0.y) * py;
    var cand = [Math.abs(signed), id, signed];
    if (best === null || cand[0] < best[0] ||
        (cand[0] === best[0] && cand[1] < best[1])) best = cand;
  });
  var sign = (best && best[2] > 0) ? -1 : 1;
  return { x: (p0.x + p1.x)/2 + sign*off*px,
           y: (p0.y + p1.y)/2 + sign*off*py };
}

var PURE = { bezierPoint: bezierPoint, bezierDistance: bezierDistance,
  pinchView: pinchView, previewPlacement: previewPlacement,
  cones: cones, pinPathLayout: pinPathLayout, mirrorIds: mirrorIds,
  hitTestNode: hitTestNode, hitTestEdge: hitTestEdge,
  easeOutCubic: easeOutCubic, clampView: clampView,
  computeControl: computeControl, focusRingSpec: focusRingSpec,
  focusHighlight: focusHighlight,
  ensureVisibleView: ensureVisibleView, visibleBox: visibleBox,
  fitViewToBox: fitViewToBox, drawDecision: drawDecision,
  makeRedrawScheduler: makeRedrawScheduler,
  drawDeferAction: drawDeferAction,
  nodeKindOf: nodeKindOf, fieldOfNode: fieldOfNode,
  nodeDrawVisible: nodeDrawVisible, drawVisibleSet: drawVisibleSet,
  clusterPills: clusterPills, mirrorEntries: mirrorEntries,
  clusterHiddenCount: clusterHiddenCount,
  clusterSummary: clusterSummary, fieldList: fieldList,
  toggleCollapsed: toggleCollapsed, expandFields: expandFields,
  collapseAllFields: collapseAllFields,
  allCollapsedState: allCollapsedState,
  blastRadius: blastRadius,
  knockoutNodeClass: knockoutNodeClass,
  knockoutEdgeClass: knockoutEdgeClass,
  fieldsToExpandFor: fieldsToExpandFor,
  chainAutoExpand: chainAutoExpand,
  collapseSideEffects: collapseSideEffects,
  pillText: pillText, pillAriaLabel: pillAriaLabel,
  pillRect: pillRect, hitTestPill: hitTestPill,
  pillFocusHighlight: pillFocusHighlight,
  edgeEndpoints: edgeEndpoints, aggregatedEdges: aggregatedEdges,
  chainPillFields: chainPillFields, drawnBox: drawnBox,
  isConceptNode: isConceptNode, bundleIsConcept: bundleIsConcept,
  conceptEdgeAlpha: conceptEdgeAlpha,
  withoutConcepts: withoutConcepts,
  drawnSetWithoutConcepts: drawnSetWithoutConcepts,
  CANVAS_THEME: CANVAS_THEME, RAIN_SYMBOLS: RAIN_SYMBOLS,
  evidenceArcSegments: evidenceArcSegments,
  atmoShouldRun: atmoShouldRun, scrollIntent: scrollIntent,
  pulsePhase: pulsePhase,
  revealAlpha: revealAlpha, rainColumn: rainColumn };
if (typeof module !== 'undefined' && module.exports){
  module.exports = PURE;
  return; /* Node: pure functions only, no DOM wiring */
}

/* ---------------- browser implementation ---------------- */
var LAYOUT = window.LAYOUT, NODES = window.NODES, EDGES = window.EDGES;
var cb = {
  selectNode: function(id){ if (window.onSelectNode) window.onSelectNode(id); },
  selectEdge: function(e){ if (window.onSelectEdge) window.onSelectEdge(e); },
  clear: function(){ if (window.onClear) window.onClear(); },
  hover: function(id, pl){ if (window.onHover) window.onHover(id, pl); },
  /* Cycle 22 live-fix: every state change that alters the drawn
     counts (layout load, visibility change, cluster toggle or
     auto-expand) notifies the wiring, which refreshes the
     "Showing X of N" counter immediately — one refresh path,
     no stale counter waiting for the next filter event. */
  clusterChange: function(){
    if (window.onClusterChange) window.onClusterChange();
  }
};
var stage, canvas, ctx, mirrorEl, pinEl, previewEl;
var narrow = false, layout = null, view = { x: 0, y: 0, k: 1 }, fitK = 1;
var pos = {};            /* runtime node positions (draggable copy) */
var edgeGeom = {};       /* "from->to" -> {cx, cy, label_x, label_y, label} */
var selectedId = null, hoverId = null, hoverEdge = null, focusId = null;
var visibleSet = null;   /* null = all visible */
/* Cycle 22 field clusters (MN-BL-19): {field: true} = collapsed.
   Default {} = all expanded, so geometry/behaviour at the
   current theorem count is unchanged until a user collapses. */
var collapsedFields = {};
/* Cycle 24 Increment 3 (Proposal 4): concept links shown by
   default; the toolbar toggle hides concept nodes, edges and
   labels so the theorem DAG reads cleanly at 40+ nodes. */
var showConcepts = true;
/* Fix pass 2: Move-graph mode. Off (default) = page-scroll-
   first: one-finger vertical touch scrolls the page at every
   zoom level, horizontal touch pans, pinch zooms, taps
   select. On = the stage captures touch (touch-action:none)
   for full pan + node drag. Toggled by #graph-move. */
var moveMode = false;
function setMoveMode(on){
  moveMode = !!on;
  if (stage) stage.classList.toggle('graph-moving', moveMode);
  var btn = document.getElementById('graph-move');
  if (btn) btn.setAttribute('aria-pressed',
    moveMode ? 'true' : 'false');
}
function getMoveMode(){ return moveMode; }
var hoverPillField = null, focusPillField = null;
var clustersEl = null, chipBtns = {}, allBtns = {};
/* Cycle 23 dependency knockout: the simulated-removed node
   and its blast radius (null = no simulation). Knockout is
   independent of the selection cone: selecting another node
   while a simulation runs changes the inspector only. When
   both are active, knockout painting wins for node/edge
   alphas and edge dashing (see draw()); the chain cone keeps
   its colour tint on descendants. */
var knockoutId = null, knockoutBR = null;
var knockoutControlsEl = null, knockoutBannerEl = null;
var knockoutSimBtn = null, knockoutHintEl = null;
var knockoutBannerTextEl = null, knockoutExitBtn = null;
var pendingChipFocus = null, pendingFocusField = null;
var anim = null;
var needsRedraw = false; /* a draw was deferred (zero-size stage) */
var pendingLayout = false; /* loadLayout deferred until stage sized */
var redrawScheduler = makeRedrawScheduler(function(cb){
  return window.requestAnimationFrame(cb);
});
function scheduleDraw(){
  redrawScheduler.schedule(function(){ draw(); });
}
var reducedMotion = window.matchMedia &&
  window.matchMedia('(prefers-reduced-motion: reduce)').matches;

function isNarrow(){ return window.matchMedia('(max-width: 860px)').matches; }
/* Raw stage rect: zero while the Universe view is hidden. All
   drawing/layout decisions go through drawDecision() on this —
   never through a clamped size (Cycle 21 blank-canvas fix). */
function stageRect(){
  var r = stage.getBoundingClientRect();
  return { w: r.width, h: r.height };
}
function stageSize(){
  var r = stageRect();
  return { w: Math.max(50, r.w), h: Math.max(50, r.h) };
}
function fitView(){
  var s = stageSize();
  var k = Math.min(s.w / layout.w, s.h / layout.h);
  fitK = k;
  return { x: (s.w - layout.w * k) / 2, y: (s.h - layout.h * k) / 2, k: k };
}
function kMin(){ return fitK * 0.5; }
function kMax(){ return fitK * 4; }
function toWorld(px, py){ return { x: (px - view.x) / view.k, y: (py - view.y) / view.k }; }
function toScreen(wx, wy){ return { x: wx * view.k + view.x, y: wy * view.k + view.y }; }

function loadLayout(){
  var r0 = stageRect();
  if (drawDecision(r0.w, r0.h) === 'defer'){
    /* Stage has no size yet (hidden view): defer the whole
       layout until the ResizeObserver reports a real size, so
       fitK is never computed from a clamped 50px stage. */
    pendingLayout = true;
    return;
  }
  pendingLayout = false;
  narrow = isNarrow();
  layout = narrow ? LAYOUT.narrow : LAYOUT.desktop;
  stage.style.aspectRatio = layout.w + ' / ' + layout.h;
  stage.style.height = 'auto';
  pos = {};
  Object.keys(layout.nodes).forEach(function(id){
    pos[id] = { x: layout.nodes[id].x, y: layout.nodes[id].y,
                kind: layout.nodes[id].kind };
  });
  edgeGeom = {};
  layout.edges.forEach(function(e){
    edgeGeom[e.from + '->' + e.to] = e;
  });
  view = fitView();
  buildMirror();
  buildClusterChips();
  updateKnockoutUI(); /* controls/banner exist from first paint */
  draw();
  /* Cycle 22 live-fix: the layout just became real (pos is
     populated), so the drawn counts changed — refresh the
     counter now instead of leaving the pre-init value on
     screen until the next filter/search interaction. */
  cb.clusterChange();
}

function theme(){
  var cs = getComputedStyle(document.documentElement);
  function v(name, fallback){
    var val = cs.getPropertyValue(name);
    return (val && val.trim()) ? val.trim() : fallback;
  }
  /* Theme Increment: semantic colours still read the CSS
     tokens (single source of truth); atmosphere-only values
     (grid, rain, fills, descendant tint) come from the
     spec's CANVAS_THEME constants for the active theme. */
  var name = document.documentElement.getAttribute('data-theme')
    === 'light' ? 'light' : 'dark';
  var ct = CANVAS_THEME[name];
  return { name: name, ct: ct,
           cyan: v('--plate-cyan', ct.cyan), silver: v('--plate-silver', ct.silver),
           amber: v('--plate-amber', ct.amber),
           red: v('--alert', ct.red),
           phosphor: v('--plate-cyan', ct.phosphor),
           ink: v('--plate-ink', ct.ink), bg: v('--plate', ct.bg),
           line: v('--plate-border', ct.line), desc: ct.desc,
           muted: v('--plate-silver', ct.inkDim) };
}

/* ---- Theme Increment atmosphere machinery ----
   Paint Step 0 (vignette + proof-symbol rain in screen
   space, coordinate grid tile in world space) sits strictly
   behind edges/nodes/labels. The rAF loop obeys the Cycle
   22 zero-spin contract via atmoShouldRun(): it stops the
   moment the document hides, the stage defers (0x0), the
   Atmosphere toggle goes off, or reduced-motion applies.
   No shadow-blur anywhere: node halos are pre-baked
   offscreen stamps, the grid is a cached 200px tile. */
var atmosphereOn = true;
var atmoRaf = null;
var revealState = { active: false, t0: 0, t: 1 };
var _gridTileCache = {};
var _vignetteCache = { key: "", grad: null };
var _haloStamps = {};

function hexToRgba(hex, a){
  var h = String(hex || "").replace("#", "");
  if (h.length !== 6) return hexToRgba(CANVAS_THEME.dark.cyan, a);
  return "rgba(" + parseInt(h.slice(0, 2), 16) + "," +
    parseInt(h.slice(2, 4), 16) + "," +
    parseInt(h.slice(4, 6), 16) + "," + a + ")";
}
function getHaloStamp(colour){
  if (_haloStamps[colour]) return _haloStamps[colour];
  var c = document.createElement('canvas');
  c.width = 64; c.height = 64;
  var g = c.getContext('2d');
  var grad = g.createRadialGradient(32, 32, 4, 32, 32, 32);
  grad.addColorStop(0, hexToRgba(colour, 0.35));
  grad.addColorStop(1, hexToRgba(colour, 0));
  g.fillStyle = grad;
  g.fillRect(0, 0, 64, 64);
  _haloStamps[colour] = c;
  return c;
}
function getGridPattern(th){
  var hit = _gridTileCache[th.name];
  if (hit) return hit;
  var tile = document.createElement('canvas');
  tile.width = 200; tile.height = 200;
  var g = tile.getContext('2d');
  g.lineWidth = 1;
  g.strokeStyle = th.ct.gridMinor;
  g.beginPath();
  [40, 80, 120, 160].forEach(function(o){
    g.moveTo(o + 0.5, 0); g.lineTo(o + 0.5, 200);
    g.moveTo(0, o + 0.5); g.lineTo(200, o + 0.5);
  });
  g.stroke();
  g.strokeStyle = th.ct.gridMajor;
  g.beginPath();
  g.moveTo(0.5, 0); g.lineTo(0.5, 200);
  g.moveTo(0, 0.5); g.lineTo(200, 0.5);
  /* "+" crosshair at the major intersection (tile corners
     wrap, so draw all four). */
  [[0, 0], [200, 0], [0, 200], [200, 200]].forEach(function(pt){
    g.moveTo(pt[0] - 3, pt[1]); g.lineTo(pt[0] + 3, pt[1]);
    g.moveTo(pt[0], pt[1] - 3); g.lineTo(pt[0], pt[1] + 3);
  });
  g.stroke();
  var pat = ctx.createPattern(tile, 'repeat');
  _gridTileCache[th.name] = pat;
  return pat;
}
function paintStep0(s, th, nowMs){
  /* Screen space: stage background + radial vignette +
     proof-symbol rain (Step 0, behind everything). */
  ctx.fillStyle = th.bg;
  ctx.fillRect(0, 0, s.w, s.h);
  var key = th.name + ":" + Math.round(s.w) + "x" + Math.round(s.h);
  if (_vignetteCache.key !== key){
    var grad = ctx.createRadialGradient(
      s.w / 2, s.h / 2, 0, s.w / 2, s.h / 2,
      Math.max(s.w, s.h) * 0.75);
    grad.addColorStop(0, th.ct.bgCenter);
    grad.addColorStop(1, th.ct.bg);
    _vignetteCache = { key: key, grad: grad };
  }
  ctx.fillStyle = _vignetteCache.grad;
  ctx.fillRect(0, 0, s.w, s.h);
  if (!atmosphereOn || reducedMotion) return;
  ctx.font = '12px monospace';
  ctx.textAlign = 'center';
  var cols = 16;
  for (var c = 0; c < cols; c++){
    var col = rainColumn(c, nowMs, s.h);
    var x = (c + 0.5) * s.w / cols + (col.seed - 0.5) * 18;
    var step = Math.floor(col.headY / 16);
    for (var i = 0; i < 8; i++){
      var y = col.headY - i * 16;
      if (y < -12 || y > s.h + 12) continue;
      var gi = ((col.seed * 997 | 0) + step - i) % RAIN_SYMBOLS.length;
      if (gi < 0) gi += RAIN_SYMBOLS.length;
      ctx.fillStyle = i === 0 ? th.ct.rainHead : th.ct.rainGlyph;
      ctx.fillText(RAIN_SYMBOLS[gi], x, y);
    }
  }
}
function paintGrid(s, th){
  /* World space (called after the world transform is set):
     the cached 200-unit tile repeats across the visible
     world rect, so the lattice is coordinate-anchored. */
  var x0 = -view.x / view.k, y0 = -view.y / view.k;
  var w = s.w / view.k, h = s.h / view.k;
  ctx.fillStyle = getGridPattern(th);
  ctx.fillRect(x0, y0, w, h);
}
function revealScanY(s){
  return revealState.t * s.h;
}
function finishReveal(){
  if (!revealState.active) return;
  revealState.active = false;
  revealState.t = 1;
  if (window.onRevealDone) window.onRevealDone();
  scheduleDraw();
}
function startReveal(){
  if (reducedMotion || revealState.active) return;
  revealState = { active: true, t0: performance.now(), t: 0 };
  kickAtmo();
}
var atmoDrawErrors = 0;
function atmoTick(){
  atmoRaf = null;
  var r = stageRect();
  var run = atmoShouldRun({
    atmosphere: atmosphereOn, reducedMotion: reducedMotion,
    hidden: document.hidden,
    defer: drawDecision(r.w, r.h) === 'defer',
    revealActive: revealState.active });
  if (!run){
    /* Zero-spin: a deferred stage records its redraw debt
       exactly like draw() does; ResizeObserver /
       IntersectionObserver / visibilitychange re-kick on return. */
        if (drawDecision(r.w, r.h) === 'defer')
      needsRedraw = drawDeferAction().needsRedraw;
    return;
  }
  if (revealState.active){
    revealState.t = clampNum(
      (performance.now() - revealState.t0) / 850, 0, 1);
    if (revealState.t >= 1){ finishReveal(); }
  }
  /* The loop must survive a draw() exception, but never
     spin on one (Gemini audit 9 Dec, blocker 3): atmoRaf
     is cleared BEFORE try; a clean draw resets the
     consecutive-error counter; the finally re-kick fires
     ONLY when atmoShouldRun(...) is still true AND
     fewer than 3 consecutive draw() errors have occurred
     — a persistently throwing draw (e.g. lost canvas
     context) stops after 3 frames instead of storming
     at 60fps, and the zero-spin contract holds. The
     exception still propagates as a page error. */
  try {
    draw();
    atmoDrawErrors = 0;
  } catch (e) {
    atmoDrawErrors++;
    throw e;
  } finally {
    var r2 = stageRect();
    if (atmoDrawErrors < 3 && atmoShouldRun({
      atmosphere: atmosphereOn, reducedMotion: reducedMotion,
      hidden: document.hidden,
      defer: drawDecision(r2.w, r2.h) === 'defer',
      revealActive: revealState.active })) kickAtmo();
  }
}
function kickAtmo(){
  if (atmoRaf !== null || !ctx) return;
  var r = stageRect();
  if (!atmoShouldRun({
    atmosphere: atmosphereOn, reducedMotion: reducedMotion,
    hidden: document.hidden,
    defer: drawDecision(r.w, r.h) === 'defer',
    revealActive: revealState.active })) return;
  atmoRaf = requestAnimationFrame(atmoTick);
}
function setAtmosphere(on){
  atmosphereOn = !!on;
  if (atmosphereOn) kickAtmo();
  else scheduleDraw(); /* repaint once without the rain */
}
function getAtmosphere(){ return atmosphereOn; }

function nodeVisible(id){ return !visibleSet || !!visibleSet[id]; }
function edgeVisible(e){
  if (!nodeVisible(e.from) || !nodeVisible(e.to)) return false;
  /* Concept links off: concept edges (and their labels and
     hit targets) leave with their nodes. */
  if (!showConcepts && isConceptNode(e.to, NODES)) return false;
  return true;
}
/* Cluster-aware drawn state (Cycle 22). nodeVisible stays the
   filter/search test; nodeDrawn additionally hides collapsed
   theorems behind their pill. */
function nodeDrawn(id){
  return nodeDrawVisible(id, pos, NODES, visibleSet, collapsedFields);
}
function currentPills(){
  return clusterPills(pos, NODES, visibleSet, collapsedFields);
}
function currentDrawnSet(){
  var set = drawVisibleSet(pos, NODES, visibleSet, collapsedFields);
  return showConcepts ? set : drawnSetWithoutConcepts(set, NODES);
}
function setShowConcepts(on){
  showConcepts = !!on;
  if (!showConcepts) {
    if (selectedId && isConceptNode(selectedId, NODES)) selectedId = null;
    if (hoverId && isConceptNode(hoverId, NODES)) hoverId = null;
    if (knockoutId && isConceptNode(knockoutId, NODES)) knockoutId = null;
  }
  /* Drawn counts changed: refresh through applyVisibility,
     the single counter-refresh path (R27 contract), keeping
     the current filter set. */
  applyVisibility(visibleSet ? Object.keys(visibleSet) : null);
}
function clusterHiddenCountNow(){
  return clusterHiddenCount(pos, NODES, visibleSet, collapsedFields);
}
function clusterSummaryNow(){
  /* Cycle 22 live-fix: before the first layout load, pos is
     empty and a summary over it would read "0 drawn" — a lie
     the wiring must never print. Return null until a layout
     exists; the wiring falls back to its filter-visible
     count, and loadLayout's clusterChange notification
     refines the counter the moment real positions exist. */
  if (!layout) return null;
  return clusterSummary(pos, NODES, visibleSet, collapsedFields);
}
function roundRectPath(c, x, y, w, h, r){
  r = Math.min(r, w / 2, h / 2);
  c.beginPath();
  c.moveTo(x + r, y);
  c.lineTo(x + w - r, y);
  c.arcTo(x + w, y, x + w, y + r, r);
  c.lineTo(x + w, y + h - r);
  c.arcTo(x + w, y + h, x + w - r, y + h, r);
  c.lineTo(x + r, y + h);
  c.arcTo(x, y + h, x, y + h - r, r);
  c.lineTo(x, y + r);
  c.arcTo(x, y, x + r, y, r);
  c.closePath();
}

function chainSets(){
  if (!selectedId) return null;
  var c = cones(selectedId, EDGES);
  var anc = {}, desc = {};
  c.ancestors.forEach(function(n){ anc[n] = true; });
  c.descendants.forEach(function(n){ desc[n] = true; });
  return { anc: anc, desc: desc };
}
function edgeInChain(e, sets){
  if (!sets) return false;
  var a = e.from === selectedId || sets.anc[e.from] || sets.desc[e.from];
  var b = e.to === selectedId || sets.anc[e.to] || sets.desc[e.to];
  return a && b;
}
function labelsVisible(){
  return !!(hoverId || hoverEdge || selectedId || view.k >= fitK * 1.35);
}

function draw(){
  if (!ctx) return;
  if (pendingLayout){ loadLayout(); if (pendingLayout) return; }
  if (!layout) return;
  var rect = stageRect();
  if (drawDecision(rect.w, rect.h) === 'defer'){
    /* Zero-size stage: painting now would leave a blank or
       stretched canvas. Defer WITHOUT queueing another frame
       (Cycle 22, Gemini catch #1: re-scheduling here spins rAF
       for as long as the stage stays zero-size). The
       ResizeObserver, IntersectionObserver and
       visibilitychange handlers already reschedule the moment
       the stage can paint again; needsRedraw records the debt. */
    needsRedraw = drawDeferAction().needsRedraw;
    return;
  }
  needsRedraw = false;
  var s = { w: rect.w, h: rect.h };
  var dpr = window.devicePixelRatio || 1;
  if (canvas.width !== Math.round(s.w * dpr) ||
      canvas.height !== Math.round(s.h * dpr)){
    canvas.width = Math.round(s.w * dpr);
    canvas.height = Math.round(s.h * dpr);
    canvas.style.width = s.w + 'px';
    canvas.style.height = s.h + 'px';
  }
  var th = theme();
  var nowMs = performance.now();
  ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  /* Paint Step 0 (Theme Increment): vignette + proof-symbol
     rain in screen space, then the coordinate grid tile in
     world space — all strictly behind edges and nodes. */
  paintStep0(s, th, nowMs);
  ctx.setTransform(dpr * view.k, 0, 0, dpr * view.k,
                   dpr * view.x, dpr * view.y);
  paintGrid(s, th);
  var scanY = revealState.active ? revealScanY(s) : null;
  var sets = chainSets();
  var fonts = layout.fonts;
  var coreR = layout.core_r;

  /* Cycle 22 clusters: pills, the drawn set, and edge bundles
     (aggregated edges resolve to pill centres). With nothing
     collapsed, bundles are exactly the visible edges and the
     drawn set is the visible set, so painting is unchanged. */
  var pills = currentPills();
  var drawnSet = currentDrawnSet();
  var bundles = aggregatedEdges(EDGES, pos, NODES, visibleSet,
                                collapsedFields);
  if (!showConcepts) bundles = withoutConcepts(bundles, NODES);
  var aggKeys = {};
  bundles.forEach(function(b){
    if (b.aggregated) b.refs.forEach(function(e){
      aggKeys[e.from + '->' + e.to] = true;
    });
  });
  var chainIds = null, chainPills = {};
  if (sets){
    chainIds = {};
    chainIds[selectedId] = true;
    Object.keys(sets.anc).forEach(function(n){ chainIds[n] = true; });
    Object.keys(sets.desc).forEach(function(n){ chainIds[n] = true; });
    chainPillFields(pills, chainIds).forEach(function(f){
      chainPills[f] = true;
    });
  }
  /* Obstacles for aggregated-edge routing: drawn nodes + pills. */
  var obstacles = {};
  Object.keys(drawnSet).forEach(function(id){ obstacles[id] = pos[id]; });
  pills.forEach(function(p){
    obstacles['pill:' + p.field] = { x: p.x, y: p.y };
  });

  /* 1. edges (bundles: plain edges keep their routed geometry;
     aggregated bundles draw pill-centre to endpoint at alpha
     0.35 with no labels — chain state brightens/dims them).
     Cycle 23 knockout precedence: while a simulation runs,
     edge painting is knockout-driven and chain dimming is
     suppressed — affected-chain edges (both endpoints inside
     affected+root, per knockoutEdgeClass over the bundle's
     refs, so aggregated bundles light up when any ref is on
     the recorded chain) paint dashed amber; edges leaving
     the set toward unaffected prerequisites paint dimmed;
     all other edges paint at standard alpha. */
  bundles.forEach(function(b){
    var inChain = !!sets && b.refs.some(function(e){
      return edgeInChain(e, sets);
    });
    var dim = sets && !inChain;
    var koClass = null;
    if (knockoutBR){
      koClass = 'normal';
      b.refs.forEach(function(e){
        var c = knockoutEdgeClass(e, knockoutBR);
        if (c === 'affected') koClass = 'affected';
        else if (c === 'dim' && koClass === 'normal') koClass = 'dim';
      });
    }
    var ctrl;
    if (!b.aggregated){
      var g = edgeGeom[b.refs[0].from + '->' + b.refs[0].to];
      if (!g) return;
      ctrl = { x: g.cx, y: g.cy };
    } else {
      var incident = {};
      incident[b.fromKey] = true;
      incident[b.toKey] = true;
      ctrl = computeControl(b.from, b.to, obstacles, incident);
    }
    ctx.beginPath();
    ctx.moveTo(b.from.x, b.from.y);
    ctx.quadraticCurveTo(ctrl.x, ctrl.y, b.to.x, b.to.y);
    if (koClass === 'affected'){
      ctx.strokeStyle = th.amber;
      ctx.globalAlpha = 0.95;
      ctx.lineWidth = 2.2 / view.k * fitK;
      ctx.setLineDash([7 / view.k * fitK, 5 / view.k * fitK]);
    } else if (koClass === 'dim'){
      ctx.strokeStyle = th.line;
      ctx.globalAlpha = 0.3;
      ctx.lineWidth = (b.aggregated ? 1.6 : 1.3) / view.k * fitK;
    } else if (koClass === 'normal'){
      ctx.strokeStyle = th.line;
      ctx.globalAlpha = conceptEdgeAlpha(
        bundleIsConcept(b, NODES), b.aggregated);
      ctx.lineWidth = (b.aggregated ? 1.6 : 1.3) / view.k * fitK;
    } else {
      ctx.strokeStyle = inChain ? th.cyan : th.line;
      /* Proposal 4 hierarchy: concept edges 0.30, theorem
         edges 0.62 (aggregated 0.35); chain state still
         brightens/dims on top. */
      ctx.globalAlpha = b.aggregated
        ? (sets ? (inChain ? 0.9 : 0.15)
                : conceptEdgeAlpha(bundleIsConcept(b, NODES), true))
        : (dim ? 0.18 : (inChain ? 0.95
                : conceptEdgeAlpha(bundleIsConcept(b, NODES), false)));
      ctx.lineWidth = (inChain ? 2.2 : (b.aggregated ? 1.6 : 1.3)) /
        view.k * fitK;
    }
    ctx.stroke();
    ctx.setLineDash([]);
    ctx.globalAlpha = 1;
    /* Theme Increment deduction pulse: one phosphor bead
       glides prerequisite -> dependent along each chain
       edge (0.35 cycles/sec) while Atmosphere is on. */
    if (inChain && !koClass && atmosphereOn && !reducedMotion){
      var seed = ((Math.abs(b.from.x * 7 + b.to.y * 13) % 100) / 100);
      var pt = bezierPoint(b.to, ctrl, b.from,
                           pulsePhase(nowMs, seed));
      ctx.beginPath();
      ctx.arc(pt.x, pt.y, 2.2 / view.k * fitK, 0, Math.PI * 2);
      ctx.fillStyle = th.phosphor;
      ctx.globalAlpha = 0.95;
      ctx.fill();
      ctx.globalAlpha = 1;
    }
  });

  /* Cycle 23 knockout concept rule: a concept that is a
     direct prerequisite of the root or of an affected theorem
     stays at full strength (it is part of the recorded chain
     being examined); other concepts dim with the survivors. */
  var koConceptKeep = {};
  if (knockoutBR){
    EDGES.forEach(function(e){
      if (knockoutEdgeClass(e, knockoutBR) !== 'normal')
        koConceptKeep[e.to] = true;
    });
  }
  function koNodeAlpha(id, koClass){
    if (koClass === 'root' || koClass === 'affected') return 1;
    if (koClass === 'concept') return koConceptKeep[id] ? 1 : 0.65;
    return 0.65; /* survivor */
  }

  /* 2. node halos + cores (drawn nodes only: collapsed
     theorems are represented by their pill, step 3b).
     Knockout precedence: while a simulation runs, node alpha
     is knockout-driven (root/affected 1, survivors 0.65 —
     never the chain's 0.25) and the descendant colour tint
     is suppressed so amber affected marking cannot clash. */
  Object.keys(pos).sort().forEach(function(id){
    if (!drawnSet[id]) return;
    var n = pos[id];
    var isThm = n.kind === 'theorem';
    var r = coreR[n.kind] || 19;
    var inAnc = sets && sets.anc[id], inDesc = sets && sets.desc[id];
    var dim = sets && id !== selectedId && !inAnc && !inDesc;
    var koClass = knockoutBR
      ? knockoutNodeClass(id, knockoutBR, knockoutId, NODES) : null;
    var baseAlpha = koClass ? koNodeAlpha(id, koClass)
                            : (dim ? 0.25 : 1);
    /* Theme Increment reveal: below the scanline the
       universe is still locking on (dimmed); above it, full. */
    if (scanY !== null)
      baseAlpha *= revealAlpha(toScreen(n.x, n.y).y, scanY);
    ctx.globalAlpha = baseAlpha;
    if (isThm){
      /* Cycle 20b Q4: cyan is the Established glow. An
         UNDER_CHALLENGE theorem renders amber — halo, ring and
         core — and never cyan. */
      var meta = NODES[id] || {};
      var challenged = meta.gate === 'UNDER_CHALLENGE';
      var nodeCol = challenged ? th.amber :
        (!koClass && inDesc ? th.desc : th.cyan);
      /* Pre-baked halo stamp (one drawImage; no per-frame
         gradient or shadowBlur — 60fps at 100+ nodes). */
      ctx.drawImage(getHaloStamp(nodeCol), n.x - 30, n.y - 30, 60, 60);
      ctx.globalAlpha = baseAlpha;
      ctx.beginPath(); ctx.arc(n.x, n.y, r, 0, Math.PI * 2);
      ctx.fillStyle = th.ct.cyanFill; ctx.fill();
      ctx.strokeStyle = id === selectedId ? th.ink : nodeCol;
      ctx.lineWidth = 2 / view.k * fitK;
      ctx.stroke();
      ctx.beginPath(); ctx.arc(n.x, n.y, r * 0.35, 0, Math.PI * 2);
      ctx.fillStyle = nodeCol; ctx.fill();
      /* 6-layer evidence micro-arc (r + 4): six 50-degree
         segments, L3 phosphor, present cyan, challenged
         amber, not-applicable dashed silver, absent track. */
      var segs = evidenceArcSegments(meta.layers, meta.gate);
      var arcR = r + 4;
      ctx.lineWidth = 2.2 / view.k * fitK;
      for (var si = 0; si < 6; si++){
        var a0 = -Math.PI / 2 + si * Math.PI / 3 + 0.0873;
        var a1 = a0 + 0.8727;
        ctx.beginPath(); ctx.arc(n.x, n.y, arcR, a0, a1);
        ctx.strokeStyle = th.line;
        ctx.globalAlpha = baseAlpha * 0.55;
        ctx.stroke();
        var st = segs[si].state;
        if (st !== 'off'){
          ctx.beginPath(); ctx.arc(n.x, n.y, arcR, a0, a1);
          ctx.strokeStyle = st === 'lean' ? th.phosphor
            : st === 'warn' ? th.amber
            : st === 'na' ? th.silver : th.cyan;
          if (st === 'na')
            ctx.setLineDash([2 / view.k * fitK, 2 / view.k * fitK]);
          ctx.globalAlpha = baseAlpha;
          ctx.stroke();
          ctx.setLineDash([]);
        }
      }
      ctx.globalAlpha = baseAlpha;
      /* Community-certified landmark orbital ring (r + 8). */
      if (meta.community){
        ctx.beginPath(); ctx.arc(n.x, n.y, r + 8, 0, Math.PI * 2);
        ctx.strokeStyle = th.cyan;
        ctx.globalAlpha = baseAlpha * 0.55;
        ctx.lineWidth = 1.4 / view.k * fitK;
        ctx.setLineDash([4 / view.k * fitK, 4 / view.k * fitK]);
        ctx.stroke();
        ctx.setLineDash([]);
        /* Reveal ripple around landmarks in the last fifth. */
        if (revealState.active && revealState.t > 0.8){
          var rp = (revealState.t - 0.8) / 0.2;
          ctx.beginPath();
          ctx.arc(n.x, n.y, r + 8 + rp * 20, 0, Math.PI * 2);
          ctx.globalAlpha = baseAlpha * (1 - rp) * 0.6;
          ctx.stroke();
        }
        ctx.globalAlpha = baseAlpha;
      }
    } else {
      ctx.beginPath();
      ctx.moveTo(n.x, n.y - r); ctx.lineTo(n.x + r, n.y);
      ctx.lineTo(n.x, n.y + r); ctx.lineTo(n.x - r, n.y);
      ctx.closePath();
      ctx.fillStyle = th.ct.silverFill; ctx.fill();
      ctx.strokeStyle = id === selectedId ? th.ink : th.silver;
      ctx.lineWidth = 1.6 / view.k * fitK;
      ctx.stroke();
      /* Faceted inner diamond (shape-based accessibility). */
      var ir = r * 0.55;
      ctx.beginPath();
      ctx.moveTo(n.x, n.y - ir); ctx.lineTo(n.x + ir, n.y);
      ctx.lineTo(n.x, n.y + ir); ctx.lineTo(n.x - ir, n.y);
      ctx.closePath();
      ctx.globalAlpha = baseAlpha * 0.55;
      ctx.stroke();
      ctx.globalAlpha = baseAlpha;
    }
    /* Knockout marking (Cycle 23): the root takes a dashed
       red ring (theorem circle and concept diamond alike);
       an affected theorem takes a solid amber ring plus an
       amber-tinted core. Marking never claims the theorem
       itself is in doubt — it marks recorded dependence. */
    if (koClass === 'root'){
      ctx.globalAlpha = 1;
      ctx.beginPath(); ctx.arc(n.x, n.y, r + 7, 0, Math.PI * 2);
      ctx.strokeStyle = th.red;
      ctx.lineWidth = 2.4 / view.k * fitK;
      ctx.setLineDash([6 / view.k * fitK, 4 / view.k * fitK]);
      ctx.stroke();
      ctx.setLineDash([]);
    } else if (koClass === 'affected'){
      ctx.globalAlpha = 1;
      ctx.beginPath(); ctx.arc(n.x, n.y, r + 5, 0, Math.PI * 2);
      ctx.strokeStyle = th.amber;
      ctx.lineWidth = 2.2 / view.k * fitK;
      ctx.stroke();
      ctx.globalAlpha = 0.55;
      ctx.beginPath(); ctx.arc(n.x, n.y, r * 0.62, 0, Math.PI * 2);
      ctx.fillStyle = th.amber; ctx.fill();
    }
    ctx.globalAlpha = 1;
  });

  /* 3. node labels (title + sub under the node; halo masks curves) */
  ctx.textAlign = 'center';
  Object.keys(pos).sort().forEach(function(id){
    if (!drawnSet[id]) return;
    var n = pos[id], meta = NODES[id] || {};
    var isThm = n.kind === 'theorem';
    var sets2 = sets;
    var dim = sets2 && id !== selectedId && !sets2.anc[id] && !sets2.desc[id];
    /* Knockout precedence (Cycle 23): survivor labels sit at
       0.65, root/affected labels at full strength. */
    ctx.globalAlpha = knockoutBR
      ? koNodeAlpha(id, knockoutNodeClass(id, knockoutBR,
                                          knockoutId, NODES))
      : (dim ? 0.3 : 1);
    var titleY = n.y + (isThm ? 48 : 30);
    var subY = n.y + (isThm ? 63 : 44);
    var isFocus = id === focusHighlight(focusId, pos, drawnSet);
    ctx.font = (isFocus ? 'bold ' : '') + fonts.title + 'px sans-serif';
    ctx.lineWidth = 4 / view.k * fitK;
    ctx.strokeStyle = th.bg;
    ctx.strokeText(meta.title || id, n.x, titleY);
    ctx.fillStyle = isFocus ? th.cyan : th.ink;
    ctx.fillText(meta.title || id, n.x, titleY);
    ctx.font = fonts.sub + 'px monospace';
    ctx.strokeText(meta.sub || '', n.x, subY);
    ctx.fillStyle = th.muted;
    ctx.fillText(meta.sub || '', n.x, subY);
    ctx.globalAlpha = 1;
  });

  /* 3b. cluster pills (Cycle 22): stadium at the field
     centroid, silver/ink styling, ink text on the stage
     background; chain-touched pills take the cyan ring,
     chain-dimmed pills fade with their cone. The fill masks
     curves passing behind the pill. */
  pills.forEach(function(p){
    var r = pillRect(p, fonts.title);
    var dimPill = sets && !chainPills[p.field];
    /* Knockout (Cycle 23): a pill holding affected theorems
       (possible only if the user re-collapses a field during
       a simulation — setKnockout auto-expands affected
       fields) takes the amber ring at full strength; other
       pills dim with the survivors at 0.65. */
    var pillAffected = !!knockoutBR && (p.ids || []).some(function(id){
      return knockoutBR.affectedSet[id] !== undefined ||
        id === knockoutId;
    });
    ctx.globalAlpha = knockoutBR ? (pillAffected ? 1 : 0.65)
                                 : (dimPill ? 0.3 : 1);
    roundRectPath(ctx, r.x0, r.y0, r.w, r.h, r.h / 2);
    ctx.fillStyle = th.ct.silverFill;
    ctx.fill();
    /* Top specular highlight line (frosted capsule). */
    ctx.beginPath();
    ctx.moveTo(r.x0 + r.h / 2, r.y0 + 1.5);
    ctx.lineTo(r.x0 + r.w - r.h / 2, r.y0 + 1.5);
    ctx.strokeStyle = th.ct.cyanHalo;
    ctx.lineWidth = 1 / view.k * fitK;
    ctx.stroke();
    var hot = hoverPillField === p.field || focusPillField === p.field;
    ctx.strokeStyle = pillAffected ? th.amber :
      ((hot || (sets && chainPills[p.field])) ? th.cyan : th.silver);
    ctx.lineWidth = (hot ? 2.4 : 1.8) / view.k * fitK;
    ctx.stroke();
    ctx.font = 'bold ' + fonts.title + 'px sans-serif';
    ctx.textBaseline = 'middle';
    ctx.fillStyle = th.ink;
    ctx.fillText(pillText(p.field, p.count), p.x, p.y + 1);
    ctx.textBaseline = 'alphabetic';
    ctx.globalAlpha = 1;
  });

  /* 4. edge labels LAST (never hidden under halos), with halo.
     Aggregated edges never carry labels (Cycle 22). */
  if (labelsVisible()){
    ctx.font = fonts.edge + 'px monospace';
    EDGES.forEach(function(e){
      if (!edgeVisible(e)) return;
      if (aggKeys[e.from + '->' + e.to]) return;
      var g = edgeGeom[e.from + '->' + e.to];
      if (!g) return;
      var show = view.k >= fitK * 1.35 ||
        (hoverEdge && hoverEdge.from === e.from && hoverEdge.to === e.to) ||
        (hoverId && (e.from === hoverId || e.to === hoverId)) ||
        edgeInChain(e, sets);
      if (!show) return;
      ctx.lineWidth = 4 / view.k * fitK;
      ctx.strokeStyle = th.bg;
      ctx.strokeText(g.label, g.label_x, g.label_y);
      ctx.fillStyle = th.silver;
      ctx.fillText(g.label, g.label_x, g.label_y);
    });
  }

  /* 5. keyboard focus ring (Cycle 21): double ring — outer
     solid ink, inner accent — plus a focus halo, so the
     focused node is unmistakable in both themes. */
  var focusNodeId = focusHighlight(focusId, pos, drawnSet);
  if (focusNodeId){
    var fn = pos[focusNodeId];
    var spec = focusRingSpec(fn.kind, coreR);
    var lw = 2.4 / view.k * fitK;
    ctx.beginPath(); ctx.arc(fn.x, fn.y, spec.outerR + 5, 0, Math.PI * 2);
    ctx.strokeStyle = th.cyan;
    ctx.globalAlpha = 0.35;
    ctx.lineWidth = 7 / view.k * fitK;
    ctx.stroke();
    ctx.globalAlpha = 1;
    ctx.beginPath(); ctx.arc(fn.x, fn.y, spec.outerR, 0, Math.PI * 2);
    ctx.strokeStyle = th.ink;
    ctx.lineWidth = lw;
    ctx.stroke();
    ctx.beginPath(); ctx.arc(fn.x, fn.y, spec.innerR, 0, Math.PI * 2);
    ctx.strokeStyle = th.cyan;
    ctx.lineWidth = lw;
    ctx.stroke();
  }
  /* 5b. pill focus ring (Cycle 22): the same double-ring
     language as node focus, as rounded rects around the pill. */
  var focusPill = pillFocusHighlight(focusPillField, pills);
  if (focusPill){
    var pr = pillRect(focusPill, fonts.title);
    var plw = 2.4 / view.k * fitK;
    roundRectPath(ctx, pr.x0 - 11, pr.y0 - 11, pr.w + 22, pr.h + 22,
                  (pr.h + 22) / 2);
    ctx.strokeStyle = th.cyan;
    ctx.globalAlpha = 0.35;
    ctx.lineWidth = 7 / view.k * fitK;
    ctx.stroke();
    ctx.globalAlpha = 1;
    roundRectPath(ctx, pr.x0 - 6, pr.y0 - 6, pr.w + 12, pr.h + 12,
                  (pr.h + 12) / 2);
    ctx.strokeStyle = th.ink;
    ctx.lineWidth = plw;
    ctx.stroke();
    roundRectPath(ctx, pr.x0 - 2, pr.y0 - 2, pr.w + 4, pr.h + 4,
                  (pr.h + 4) / 2);
    ctx.strokeStyle = th.cyan;
    ctx.lineWidth = plw;
    ctx.stroke();
  }
  /* Step 5c (Theme Increment reveal): the lattice scanline
     itself, in screen space, above the locked-on universe. */
  if (scanY !== null){
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    var sg = ctx.createLinearGradient(0, 0, s.w, 0);
    sg.addColorStop(0, 'transparent');
    sg.addColorStop(0.5, th.phosphor);
    sg.addColorStop(1, 'transparent');
    ctx.globalAlpha = 0.5;
    ctx.fillStyle = sg;
    ctx.fillRect(0, scanY - 1, s.w, 2);
    ctx.globalAlpha = 1;
  }
  stage.classList.toggle('graph-zoomed', view.k > fitK * 1.01);
  kickAtmo();
}

/* ---------------- camera animation ---------------- */
function animateTo(target, done){
  if (anim) cancelAnimationFrame(anim);
  if (reducedMotion){ view = target; draw(); if (done) done(); return; }
  var from = { x: view.x, y: view.y, k: view.k };
  var t0 = performance.now(), dur = 300;
  function step(now){
    var t = clampNum((now - t0) / dur, 0, 1);
    var e = easeOutCubic(t);
    view = { x: from.x + (target.x - from.x) * e,
             y: from.y + (target.y - from.y) * e,
             k: from.k + (target.k - from.k) * e };
    draw();
    if (t < 1) anim = requestAnimationFrame(step);
    else { anim = null; if (done) done(); }
  }
  anim = requestAnimationFrame(step);
}
function zoomBy(f){
  var s = stageSize();
  var c = { x: s.w / 2, y: s.h / 2 };
  var target = pinchView(view, view.k, c, c, f, kMin(), kMax());
  animateTo(clampView(target, layout, s.w, s.h));
}
function resetView(){ animateTo(fitView()); }
function focusNode(id){
  expandFieldsFor([id]); /* never focus an invisible node */
  var n = pos[id];
  if (!n) return;
  var s = stageSize();
  var k = clampNum(fitK * 1.6, kMin(), kMax());
  var target = clampView({ x: s.w/2 - n.x * k, y: s.h/2 - n.y * k, k: k },
                         layout, s.w, s.h);
  animateTo(target);
  selectNode(id);
}
function selectNode(id){
  /* Cycle 22 chain auto-expand (chainAutoExpand decision): a
     selection inside a collapsed field expands that field
     first — the selection must never be invisible. */
  expandFieldsFor([id]);
  selectedId = id;
  draw();
  updateKnockoutUI(); /* Simulate button follows the selection */
  cb.selectNode(id);
}
function clearSelection(){
  selectedId = null; hoverEdge = null;
  draw();
  updateKnockoutUI();
  cb.clear();
}

/* ---------------- visibility / filters ---------------- */
/* View fitting exactly the visible nodes (Cycle 21 auto-refit):
   fit-all when everything is visible, otherwise the visible
   bounding box with label padding. */
function fitToVisibleView(){
  var s = stageSize();
  var total = Object.keys(pos).length;
  /* Cycle 22: fit what is DRAWN (drawn nodes + pill rects).
     With nothing collapsed drawnBox === visibleBox and the
     drawn count is the visible count, so this is the Cycle 21
     behaviour unchanged. */
  var drawnCount = Object.keys(currentDrawnSet()).length;
  if (drawnCount === total) return fitView();
  var box = drawnBox(pos, NODES, visibleSet, collapsedFields, 70,
                     layout ? layout.fonts.title : 16);
  if (!box) return fitView();
  return clampView(fitViewToBox(box, s.w, s.h, kMin(), kMax()),
                   layout, s.w, s.h);
}
function refitToVisible(){ animateTo(fitToVisibleView()); }
function applyVisibility(ids){
  if (!ids){ visibleSet = null; }
  else { visibleSet = {}; ids.forEach(function(id){ visibleSet[id] = true; }); }
  buildMirror();
  buildClusterChips(); /* chip visible-counts follow filters */
  /* Every filter/search change refits the camera to what is
     now visible; Reset view returns to fit-all. */
  if (layout && drawDecision(stageRect().w, stageRect().h) === 'draw')
    refitToVisible();
  else draw();
  cb.clusterChange(); /* drawn counts changed: refresh counter */
}
function setVisible(ids){ applyVisibility(ids); }

/* ---------------- field clusters (Cycle 22, MN-BL-19) ---------- */
function hidePreviewCard(){
  if (previewEl) previewEl.classList.add('hidden');
  cb.hover(null, null);
}
function setFieldCollapsed(field, on){
  collapsedFields = toggleCollapsed(collapsedFields, field, on);
  var mustClear = false;
  if (on){
    /* Selection/hover/focus inside the collapsing field clear
       rather than going invisible behind the pill. */
    var fx = collapseSideEffects(field, selectedId, hoverId,
                                 focusId, NODES);
    if (fx.clearHover){ hoverId = null; hoverEdge = null;
                         hidePreviewCard(); }
    if (fx.clearFocus) focusId = null;
    if (hoverPillField === field) hoverPillField = null;
    mustClear = fx.clearSelection;
  } else {
    if (focusPillField === field) focusPillField = null;
    if (hoverPillField === field) hoverPillField = null;
  }
  buildMirror();
  buildClusterChips();
  if (mustClear) clearSelection(); else draw();
  /* Cycle 22 live-fix (Gemini Cycle 23 catch): a chip/pill
     toggle changes the drawn counts, so the "(Y in collapsed
     clusters)" counter refreshes immediately, not on the
     next filter/search event. */
  cb.clusterChange();
  return !!collapsedFields[field];
}
function toggleField(field){
  return setFieldCollapsed(field, !collapsedFields[field]);
}
function getCollapsedFields(){
  var out = {};
  Object.keys(collapsedFields).forEach(function(f){
    if (collapsedFields[f]) out[f] = true;
  });
  return out;
}
/* Expand every collapsed field containing any of `ids`.
   Search wiring (WS-D/coordinator): after computing search
   hits, call MathnetGraph.expandFieldsFor(hitIds) so a hit
   inside a collapsed field becomes visible. Returns the
   fields expanded ([] when nothing changed). */
function expandFieldsFor(ids){
  var fields = fieldsToExpandFor(ids || [], NODES, collapsedFields);
  if (!fields.length) return fields;
  collapsedFields = expandFields(collapsedFields, fields);
  fields.forEach(function(f){
    if (focusPillField === f) focusPillField = null;
    if (hoverPillField === f) hoverPillField = null;
  });
  buildMirror();
  buildClusterChips();
  draw();
  cb.clusterChange(); /* auto-expand changed the drawn counts */
  return fields;
}

/* ---------------- dependency knockout (Cycle 23, Build 1) -----
   setKnockout(id) simulates removing a node from the recorded
   graph: it computes the blast radius, auto-expands every
   field holding the root or an affected theorem (so nothing
   affected hides behind a pill), selects the root so the
   inspector and banner agree, and shows the banner. The
   simulation is independent of selection afterwards:
   clicking another node changes the inspector only and the
   knockout stays until Exit/Escape. Escape exits the
   simulation first; only a second Escape clears selection
   (existing behaviour preserved — see initPointer). The
   inspector's "Simulate removal" button (WS-D) calls
   MathnetGraph.setKnockout(id) directly. */
function setKnockout(id){
  var br = blastRadius(id, EDGES, NODES);
  if (!br) return null;
  knockoutId = id;
  knockoutBR = br;
  expandFieldsFor([id].concat(br.direct, br.indirect));
  selectNode(id); /* inspector shows the root; draw paints knockout */
  buildMirror();  /* affected suffixes in mirror labels */
  updateKnockoutUI();
  scheduleDraw();
  return br;
}
function clearKnockout(){
  if (!knockoutId) return false;
  knockoutId = null;
  knockoutBR = null;
  buildMirror();
  updateKnockoutUI();
  scheduleDraw();
  return true;
}
function getKnockout(){
  return knockoutBR; /* {root, direct, indirect, ...} or null */
}

/* Knockout DOM: #knockout-controls and #knockout-banner are
   created by JS after the stage (like #graph-clusters; the
   generator emits no containers). The banner is role=status
   so screen readers announce the simulation result. */
function ensureKnockoutEls(){
  if (!knockoutControlsEl){
    knockoutControlsEl = document.getElementById('knockout-controls');
    if (!knockoutControlsEl){
      knockoutControlsEl = document.createElement('div');
      knockoutControlsEl.id = 'knockout-controls';
      knockoutControlsEl.className = 'knockout-controls';
      knockoutControlsEl.setAttribute('role', 'group');
      knockoutControlsEl.setAttribute('aria-label',
        'Dependency knockout simulation');
      var lab = document.createElement('span');
      lab.className = 'knockout-controls-label';
      lab.textContent = 'Dependency knockout:';
      knockoutControlsEl.appendChild(lab);
      knockoutSimBtn = document.createElement('button');
      knockoutSimBtn.type = 'button';
      knockoutSimBtn.className = 'knockout-btn';
      knockoutSimBtn.textContent = 'Simulate removal';
      knockoutSimBtn.setAttribute('aria-pressed', 'false');
      knockoutSimBtn.addEventListener('click', function(){
        if (knockoutId && (!selectedId || selectedId === knockoutId)){
          clearKnockout();
        } else if (selectedId){
          setKnockout(selectedId);
        }
      });
      knockoutControlsEl.appendChild(knockoutSimBtn);
      knockoutHintEl = document.createElement('span');
      knockoutHintEl.className = 'knockout-hint';
      knockoutControlsEl.appendChild(knockoutHintEl);
    }
  }
  if (!knockoutBannerEl){
    knockoutBannerEl = document.getElementById('knockout-banner');
    if (!knockoutBannerEl){
      knockoutBannerEl = document.createElement('div');
      knockoutBannerEl.id = 'knockout-banner';
      knockoutBannerEl.className = 'knockout-banner';
      knockoutBannerEl.setAttribute('role', 'status');
      knockoutBannerEl.setAttribute('aria-live', 'polite');
      var head = document.createElement('span');
      head.className = 'knockout-banner-head';
      head.textContent = 'Dependency knockout — recorded-graph impact';
      knockoutBannerEl.appendChild(head);
      knockoutBannerTextEl = document.createElement('span');
      knockoutBannerTextEl.className = 'knockout-banner-text';
      knockoutBannerEl.appendChild(knockoutBannerTextEl);
      knockoutExitBtn = document.createElement('button');
      knockoutExitBtn.type = 'button';
      knockoutExitBtn.className = 'knockout-btn knockout-exit';
      knockoutExitBtn.textContent = 'Exit simulation';
      knockoutExitBtn.addEventListener('click', function(){
        clearKnockout();
        if (knockoutSimBtn) knockoutSimBtn.focus();
      });
      knockoutBannerEl.appendChild(knockoutExitBtn);
    }
  }
  /* Re-attach after the clusters bar when detached (same
     pre-init guard as ensureClustersEl). */
  if (stage && stage.parentNode){
    var anchor = (clustersEl && clustersEl.isConnected)
      ? clustersEl : stage;
    if (!knockoutControlsEl.isConnected)
      anchor.parentNode.insertBefore(knockoutControlsEl,
                                     anchor.nextSibling);
    if (!knockoutBannerEl.isConnected)
      knockoutControlsEl.parentNode.insertBefore(knockoutBannerEl,
        knockoutControlsEl.nextSibling);
  }
}
function updateKnockoutUI(){
  ensureKnockoutEls();
  if (!knockoutControlsEl) return;
  var rootSelected = !!knockoutId && selectedId === knockoutId;
  if (knockoutSimBtn){
    knockoutSimBtn.disabled = !selectedId && !knockoutId;
    knockoutSimBtn.textContent = rootSelected
      ? 'Exit simulation' : 'Simulate removal';
    knockoutSimBtn.setAttribute('aria-pressed',
      knockoutId ? 'true' : 'false');
    knockoutSimBtn.setAttribute('aria-label', rootSelected
      ? 'Exit the knockout simulation'
      : 'Simulate removal of the selected node from the recorded graph');
  }
  if (knockoutHintEl){
    knockoutHintEl.textContent = knockoutId
      ? 'Simulating removal of ' +
        ((NODES[knockoutId] || {}).title || knockoutId) +
        (rootSelected ? '' : ' — select it again to exit, or ' +
          'select another node and simulate its removal instead.')
      : (selectedId ? '' : 'Select a node first.');
  }
  if (knockoutBannerEl && knockoutBannerTextEl){
    if (knockoutBR){
      var br = knockoutBR;
      var title = (NODES[br.root] || {}).title || br.root;
      knockoutBannerTextEl.textContent =
        'Knockout simulation — ' + title +
        ": in MATHNET's recorded proofs, " + br.affectedCount +
        ' theorem(s) depend on it (' + br.directCount +
        ' direct, ' + br.indirectCount + ' indirect); ' +
        br.survivingCount +
        ' other theorems remain unaffected. ' +
        'Independent proof routes outside the recorded chain may still exist.';
      knockoutBannerEl.hidden = false;
    } else {
      knockoutBannerTextEl.textContent = '';
      knockoutBannerEl.hidden = true;
    }
  }
}

/* Collapse all / expand all (Cycle 23, Build E): one state
   transition for every field, reusing the per-field
   collapseSideEffects decisions (selection/hover/focus inside
   a collapsing field clear rather than going invisible), one
   mirror+chips rebuild, one draw, and exactly one
   cb.clusterChange() notification. */
function setAllFieldsCollapsed(on){
  var fields = fieldList(pos, NODES, visibleSet).map(function(f){
    return f.field;
  });
  var mustClear = false;
  if (on){
    collapsedFields = collapseAllFields(fields);
    fields.forEach(function(field){
      var fx = collapseSideEffects(field, selectedId, hoverId,
                                   focusId, NODES);
      if (fx.clearHover){ hoverId = null; hoverEdge = null;
                           hidePreviewCard(); }
      if (fx.clearFocus) focusId = null;
      if (fx.clearSelection) mustClear = true;
    });
    hoverPillField = null;
  } else {
    collapsedFields = {};
    focusPillField = null;
    hoverPillField = null;
  }
  buildMirror();
  buildClusterChips();
  if (mustClear) clearSelection(); else draw();
  updateKnockoutUI();
  /* Cycle 23 (Build E): collapse-all/expand-all changes the
     drawn counts, so the counter refreshes through the same
     single path. This is the fifth cb.clusterChange() call
     site (coordinator re-pins the R27 count to 5). */
  cb.clusterChange();
  return getCollapsedFields();
}

/* Legend chips: one toggle button per field. The generator
   emits no cluster container, so graph_v2.js creates
   #graph-clusters once and inserts it directly after the
   stage element (an in-stage overlay would cover canvas
   nodes and intercept drags). Styling: cycle20.css
   .graph-clusters / .cluster-chip. */
function ensureClustersEl(){
  if (!clustersEl){
    clustersEl = document.getElementById('graph-clusters');
    if (!clustersEl){
      clustersEl = document.createElement('div');
      clustersEl.id = 'graph-clusters';
      clustersEl.className = 'graph-clusters';
      clustersEl.setAttribute('role', 'group');
      clustersEl.setAttribute('aria-label', 'Field clusters');
    }
  }
  /* Cycle 22 live-fix: the wiring's first applyFilters() runs
     before init (script-eval order), when `stage` is still
     undefined — the container created then is detached, and
     caching it without re-attaching left the chips built
     into an element that was never on the page. Re-attach
     whenever the container is not in the document and the
     stage exists. */
  if (stage && stage.parentNode && !clustersEl.isConnected)
    stage.parentNode.insertBefore(clustersEl, stage.nextSibling);
  return clustersEl;
}
function buildClusterChips(){
  var el = ensureClustersEl();
  if (!el || !layout) return;
  el.innerHTML = '';
  chipBtns = {};
  var lab = document.createElement('span');
  lab.className = 'graph-clusters-label';
  lab.textContent = 'Field clusters:';
  el.appendChild(lab);
  fieldList(pos, NODES, visibleSet).forEach(function(f){
    var on = !!collapsedFields[f.field];
    var btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'cluster-chip';
    btn.setAttribute('data-field', f.field);
    btn.setAttribute('aria-pressed', on ? 'true' : 'false');
    btn.setAttribute('aria-label',
      (on ? 'Expand ' : 'Collapse ') + f.field + ' cluster, ' +
      f.visible + ' of ' + f.total + ' theorems visible');
    var name = document.createElement('span');
    name.className = 'cluster-chip-name';
    name.textContent = f.field + ' · ' + f.visible;
    var st = document.createElement('span');
    st.className = 'cluster-chip-state';
    st.textContent = on ? 'collapsed' : 'expanded';
    btn.appendChild(name);
    btn.appendChild(document.createTextNode(' '));
    btn.appendChild(st);
    btn.addEventListener('click', function(){
      pendingChipFocus = f.field; /* focus survives the rebuild */
      toggleField(f.field);
    });
    chipBtns[f.field] = btn;
    el.appendChild(btn);
  });
  /* Collapse all / expand all (Cycle 23, Build E): one
     transition for every field. Disabled when the state is
     already reached; focus survives the rebuild via the
     pendingChipFocus ids 'collapse-all'/'expand-all' — after
     a collapse-all the Collapse button disables itself, so
     focus lands on its sibling instead of being lost. */
  var fieldsNow = fieldList(pos, NODES, visibleSet).map(function(f){
    return f.field;
  });
  var allState = allCollapsedState(fieldsNow, collapsedFields);
  allBtns = {};
  [['collapse-all', 'Collapse all', true, allState.allCollapsed],
   ['expand-all', 'Expand all', false, allState.noneCollapsed]
  ].forEach(function(spec){
    var b = document.createElement('button');
    b.type = 'button';
    b.className = 'cluster-chip cluster-all';
    b.setAttribute('data-all', spec[2] ? 'collapse' : 'expand');
    b.setAttribute('aria-label',
      (spec[2] ? 'Collapse all field clusters'
               : 'Expand all field clusters'));
    b.textContent = spec[1];
    b.disabled = spec[3];
    b.addEventListener('click', function(){
      pendingChipFocus = spec[0];
      setAllFieldsCollapsed(spec[2]);
    });
    allBtns[spec[0]] = b;
    el.appendChild(b);
  });
  if (pendingChipFocus){
    var pending = pendingChipFocus;
    pendingChipFocus = null;
    var target = chipBtns[pending] || allBtns[pending];
    if (target && target.disabled){
      target = pending === 'collapse-all'
        ? allBtns['expand-all'] : allBtns['collapse-all'];
    }
    if (target && !target.disabled) target.focus();
  }
}

/* ---------------- accessibility mirror (MN-BL-08) ----------------
   Cycle 22: membership comes from mirrorEntries() — drawn
   nodes plus one pill button per collapsed field — so the
   tab order always matches what is painted. */
function buildMirror(){
  if (!mirrorEl) return;
  mirrorEl.innerHTML = '';
  var firstBtnByField = {};
  mirrorEntries(pos, NODES, visibleSet, collapsedFields)
    .forEach(function(en){
      /* Concept links off: concepts leave the keyboard list
         with the canvas. */
      if (!showConcepts && en.kind === 'node' &&
          isConceptNode(en.id, NODES)) return;
      var btn = document.createElement('button');
      btn.type = 'button';
      if (en.kind === 'pill'){
        btn.className = 'graph-mirror-btn graph-mirror-pill';
        btn.setAttribute('data-field', en.field);
        btn.setAttribute('aria-label',
          pillAriaLabel(en.field, en.count));
        btn.textContent = pillText(en.field, en.count);
        btn.addEventListener('focus', function(){
          focusPillField = en.field;
          focusId = null;
          var pill = pillFocusHighlight(en.field, currentPills());
          var s = stageSize();
          var target = (layout && pill)
            ? ensureVisibleView(view, s.w, s.h,
                                { x: pill.x, y: pill.y }, layout)
            : null;
          if (target) animateTo(target); else draw();
        });
        btn.addEventListener('blur', function(){
          if (focusPillField === en.field){
            focusPillField = null; draw();
          }
        });
        btn.addEventListener('click', function(){
          pendingFocusField = en.field; /* land on a revealed node */
          toggleField(en.field);
        });
        mirrorEl.appendChild(btn);
        return;
      }
      var id = en.id;
      var meta = NODES[id] || {};
      btn.className = 'graph-mirror-btn';
      btn.setAttribute('data-node', id);
      var kindWord = pos[id].kind === 'theorem' ? 'Theorem' : 'Concept';
      /* Knockout (Cycle 23): the mirror announces simulation
         state — affected theorems carry the suffix, the root
         is named as the simulated removal. */
      var koSuffix = '';
      if (knockoutBR){
        if (id === knockoutId)
          koSuffix = ' (knockout simulation root)';
        else if (knockoutBR.affectedSet[id] !== undefined)
          koSuffix = ' (affected by knockout simulation)';
      }
      btn.setAttribute('aria-label',
        kindWord + ': ' + (meta.title || id) + '. ' +
        (meta.field || meta.sub || '') + koSuffix +
        '. Press Enter to inspect.');
      btn.textContent = meta.title || id;
      btn.addEventListener('focus', function(){
        focusId = id;
        focusPillField = null;
        /* Keyboard users must SEE the focused node: ring it, and
           bring it on-stage first if the camera left it outside. */
        var s = stageSize();
        var target = (layout && pos[id])
          ? ensureVisibleView(view, s.w, s.h, pos[id], layout) : null;
        if (target) animateTo(target); else draw();
      });
      btn.addEventListener('blur', function(){ if (focusId === id){ focusId = null; draw(); } });
      btn.addEventListener('click', function(){ selectNode(id); });
      mirrorEl.appendChild(btn);
      var f = fieldOfNode(id, NODES);
      if (f && !firstBtnByField[f]) firstBtnByField[f] = btn;
    });
  if (pendingFocusField){
    var targetBtn = firstBtnByField[pendingFocusField];
    pendingFocusField = null;
    if (targetBtn) targetBtn.focus();
  }
}

/* ---------------- Pin-a-Path ---------------- */
function pinPath(id){
  if (!pinEl) return;
  var rows = pinPathLayout(id, EDGES);
  pinEl.innerHTML = '';
  pinEl.classList.remove('hidden');
  var title = document.createElement('div');
  title.className = 'pin-path-title';
  title.textContent = 'Path to ' + ((NODES[id] || {}).title || id);
  pinEl.appendChild(title);
  rows.forEach(function(row, ri){
    if (ri > 0){
      var link = document.createElement('div');
      link.className = 'pin-path-link';
      link.setAttribute('aria-hidden', 'true');
      pinEl.appendChild(link);
    }
    var rowEl = document.createElement('div');
    rowEl.className = 'pin-path-row';
    row.forEach(function(nid){
      var meta = NODES[nid] || {};
      var btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'pin-path-node' + (nid === id ? ' pin-path-target' : '');
      btn.setAttribute('data-node', nid);
      btn.textContent = meta.title || nid;
      btn.addEventListener('click', function(){ selectNode(nid); });
      rowEl.appendChild(btn);
    });
    pinEl.appendChild(rowEl);
  });
  var close = document.createElement('button');
  close.type = 'button';
  close.className = 'pin-path-close';
  close.textContent = 'Close path';
  close.addEventListener('click', closePinPath);
  pinEl.appendChild(close);
}
function closePinPath(){
  if (!pinEl) return;
  pinEl.innerHTML = '';
  pinEl.classList.add('hidden');
}

/* ---------------- pointer interaction ---------------- */
function pointerPos(e){
  var r = stage.getBoundingClientRect();
  return { x: e.clientX - r.left, y: e.clientY - r.top };
}
function initPointer(){
  var pointers = {};       /* pointerId -> stage px */
  var dragNode = null, dragMoved = 0, dragStart = null, nodeStart = null;
  var pillDown = null;     /* field whose pill the press started on */
  var panStart = null, viewStart = null;
  var pinch = null;        /* {d0, k0, v0, u0} */
  var suppressClick = false;

  function visibleEdges(){
    /* Hit-testable edges: plain (non-aggregated) bundles only.
       An aggregated bundle stands for several relationships,
       so it is not selectable as a single edge. */
    var out = [];
    aggregatedEdges(EDGES, pos, NODES, visibleSet, collapsedFields)
      .forEach(function(b){
        if (b.aggregated) return;
        b.refs.forEach(function(e){
          var g = edgeGeom[e.from + '->' + e.to];
          if (g) out.push({ from: e.from, to: e.to,
                            cx: g.cx, cy: g.cy, ref: e });
        });
      });
    return out;
  }
  function refreshEdgeGeom(id){
    EDGES.forEach(function(e){
      if (e.from !== id && e.to !== id) return;
      var g = edgeGeom[e.from + '->' + e.to];
      var c = computeControl(pos[e.from], pos[e.to], pos,
                             (function(){ var o = {}; o[e.from] = true; o[e.to] = true; return o; })());
      g.cx = c.x; g.cy = c.y;
      var mid = bezierPoint(pos[e.from], c, pos[e.to], 0.5);
      g.label_x = mid.x; g.label_y = mid.y - 10;
    });
  }
  function showPreview(id, stagePt){
    if (!previewEl){ cb.hover(id, null); return; }
    var s = stageSize();
    var n = pos[id];
    var sp = toScreen(n.x, n.y);
    var r = { left: sp.x - 20, top: sp.y - 20, width: 40, height: 40 };
    var st = { left: 0, top: 0, width: s.w, height: s.h };
    previewEl.classList.remove('hidden');
    var pl = previewPlacement(r, st, previewEl.offsetWidth || 240,
                              previewEl.offsetHeight || 120);
    previewEl.style.left = pl.left + 'px';
    previewEl.style.top = pl.top + 'px';
    cb.hover(id, pl);
  }
  function hidePreview(){
    if (previewEl) previewEl.classList.add('hidden');
    cb.hover(null, null);
  }

  canvas.addEventListener('pointerdown', function(e){
    canvas.setPointerCapture(e.pointerId);
    var pt = pointerPos(e);
    pt.type = e.pointerType;
    pt.scrolling = false;
    pointers[e.pointerId] = pt;
    var ids = Object.keys(pointers);
    if (ids.length === 2){
      var a = pointers[ids[0]], b = pointers[ids[1]];
      var d0 = Math.hypot(a.x - b.x, a.y - b.y);
      pinch = d0 > 1 ? { d0: d0, k0: view.k,
        v0: { x: view.x, y: view.y },
        u0: { x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 } } : null;
      dragNode = null; panStart = null;
      return;
    }
    var w = toWorld(pt.x, pt.y);
    var hit = hitTestNode(drawnPos(), w, view.k, layout.core_r);
    dragStart = pt; dragMoved = 0; suppressClick = false;
    pillDown = null;
    if (hit){
      dragNode = hit;
      nodeStart = { x: pos[hit].x, y: pos[hit].y };
    } else {
      /* Pill press: pan tracking still applies, so a drag pans
         and only a clean click toggles the field. */
      var pillHit = hitTestPill(currentPills(), w, view.k,
                                layout.fonts.title);
      if (pillHit) pillDown = pillHit.field;
      panStart = pt;
      viewStart = { x: view.x, y: view.y, k: view.k };
    }
  });
  function drawnPos(){
    /* Hit-testing sees drawn nodes only: a collapsed theorem
       can never be grabbed, hovered or selected. */
    var out = {};
    Object.keys(pos).forEach(function(id){ if (nodeDrawn(id)) out[id] = pos[id]; });
    return out;
  }
  canvas.addEventListener('pointermove', function(e){
    var pt = pointerPos(e);
    if (pointers[e.pointerId]){
      pt.type = pointers[e.pointerId].type;
      pt.scrolling = pointers[e.pointerId].scrolling;
      pointers[e.pointerId] = pt;
    }
    var ids = Object.keys(pointers);
    /* Page-scroll escape (fix pass 2): a single touch drag
       with vertical intent belongs to the page scroll, not
       the graph — unless Move mode is on. The browser
       normally takes the gesture over under
       touch-action:pan-y and fires pointercancel; this guard
       covers the rest, so a zoomed graph can never trap the
       scroll. Two-pointer pinch is exempt (handled below). */
    if (ids.length === 1 && pt.type === 'touch' && !moveMode &&
        (dragNode || panStart)){
      var startPt = dragNode ? dragStart : panStart;
      if (pt.scrolling ||
          scrollIntent(pt.x - startPt.x, pt.y - startPt.y)){
        pt.scrolling = true;
        dragNode = null; panStart = null; pillDown = null;
        suppressClick = true;
        return;
      }
    }
    if (pinch && pinch.d0 > 1 && ids.length === 2){
      var a = pointers[ids[0]], b = pointers[ids[1]];
      var d = Math.hypot(a.x - b.x, a.y - b.y);
      var u = { x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 };
      view = clampView(pinchView(pinch.v0, pinch.k0, pinch.u0, u,
                                 d / pinch.d0, kMin(), kMax()),
                       layout, stageSize().w, stageSize().h);
      draw();
      return;
    }
    if (dragNode){
      var dx = pt.x - dragStart.x, dy = pt.y - dragStart.y;
      dragMoved = Math.max(dragMoved, Math.hypot(dx, dy));
      if (dragMoved > 4) suppressClick = true;
      pos[dragNode].x = nodeStart.x + dx / view.k;
      pos[dragNode].y = nodeStart.y + dy / view.k;
      refreshEdgeGeom(dragNode);
      draw();
      return;
    }
    if (panStart){
      var pdx = pt.x - panStart.x, pdy = pt.y - panStart.y;
      if (Math.hypot(pdx, pdy) > 4) suppressClick = true;
      view = clampView({ x: viewStart.x + pdx, y: viewStart.y + pdy,
                         k: viewStart.k },
                       layout, stageSize().w, stageSize().h);
      draw();
      return;
    }
    /* hover (mouse only: no buttons pressed) */
    if (e.pointerType === 'mouse' && e.buttons === 0){
      var w = toWorld(pt.x, pt.y);
      var hit = hitTestNode(drawnPos(), w, view.k, layout.core_r);
      var pillHit = hit ? null
        : hitTestPill(currentPills(), w, view.k, layout.fonts.title);
      var eHit = (hit || pillHit) ? null
        : hitTestEdge(visibleEdges(), pos, w, view.k);
      var newHover = hit || null;
      var newEdge = eHit ? eHit.ref : null;
      var newPill = pillHit ? pillHit.field : null;
      if (newHover !== hoverId || newEdge !== hoverEdge ||
          newPill !== hoverPillField){
        hoverId = newHover; hoverEdge = newEdge;
        hoverPillField = newPill;
        if (hoverId) showPreview(hoverId, pt); else hidePreview();
        canvas.style.cursor = (hoverId || hoverEdge || hoverPillField)
          ? 'pointer' : 'grab';
        draw();
      }
    }
  });
  function endPointer(e){
    var wasPinch = !!pinch;
    delete pointers[e.pointerId];
    if (Object.keys(pointers).length < 2) pinch = null;
    if (wasPinch){ dragNode = null; panStart = null; return; }
    if (dragNode){
      if (!suppressClick) selectNode(dragNode);
      dragNode = null;
      return;
    }
    if (panStart){
      panStart = null;
      if (!suppressClick){
        var pt = pointerPos(e);
        var w = toWorld(pt.x, pt.y);
        var pillUp = pillDown
          ? hitTestPill(currentPills(), w, view.k, layout.fonts.title)
          : null;
        if (pillUp && pillUp.field === pillDown){
          toggleField(pillDown); /* clean pill click expands */
        } else {
          var eHit = hitTestEdge(visibleEdges(), pos, w, view.k);
          if (eHit){ selectedId = null; draw(); updateKnockoutUI();
                     cb.selectEdge(eHit.ref); }
          else clearSelection();
        }
      }
      pillDown = null;
    }
  }
  canvas.addEventListener('pointerup', endPointer);
  canvas.addEventListener('pointercancel', function(e){
    delete pointers[e.pointerId];
    pinch = null; dragNode = null; panStart = null; pillDown = null;
  });
  canvas.addEventListener('pointerleave', function(){
    hoverId = null; hoverEdge = null; hoverPillField = null;
    hidePreview(); draw();
  });
  canvas.addEventListener('wheel', function(e){
    e.preventDefault();
    var pt = pointerPos(e);
    var f = Math.exp(-e.deltaY * 0.0015);
    view = clampView(pinchView(view, view.k, pt, pt, f, kMin(), kMax()),
                     layout, stageSize().w, stageSize().h);
    draw();
  }, { passive: false });
  /* Escape semantics (Cycle 23): the first Escape exits an
     active knockout simulation; only with no simulation
     running does Escape clear the selection (the pre-existing
     behaviour, preserved). The canvas handler stops
     propagation when it consumes the key for the knockout,
     so the document handler cannot also clear the selection
     on the same press. */
  canvas.addEventListener('keydown', function(e){
    if (e.key !== 'Escape') return;
    if (clearKnockout()){ e.stopPropagation(); return; }
    clearSelection();
  });
  document.addEventListener('keydown', function(e){
    if (e.key !== 'Escape') return;
    if (clearKnockout()) return;
    if (selectedId || hoverEdge) clearSelection();
  });
}

/* ---------------- init ---------------- */
var initDone = false;
function init(){
  /* Idempotent: a second init would double-wire every
     listener (fix pass 2 — a double-fired toggle cancels
     itself). DOMContentLoaded fires once per document;
     this guard keeps that contract structural. */
  if (initDone) return;
  initDone = true;
  stage = document.getElementById('graph-stage');
  canvas = document.getElementById('graph-canvas');
  if (!stage || !canvas || !LAYOUT) return;
  ctx = canvas.getContext('2d');
  mirrorEl = document.getElementById('graph-mirror');
  pinEl = document.getElementById('pin-path');
  previewEl = document.getElementById('graph-preview');
  loadLayout();
  initPointer();
  var zi = document.getElementById('zoom-in');
  var zo = document.getElementById('zoom-out');
  var zr = document.getElementById('zoom-reset');
  if (zi) zi.addEventListener('click', function(){ zoomBy(1.25); });
  if (zo) zo.addEventListener('click', function(){ zoomBy(1 / 1.25); });
  if (zr) zr.addEventListener('click', resetView);
  var gm = document.getElementById('graph-move');
  if (gm) gm.addEventListener('click', function(){
    setMoveMode(!moveMode);
  });
  var wasNarrow = narrow;
  window.addEventListener('resize', function(){
    if (isNarrow() !== wasNarrow){ wasNarrow = isNarrow(); loadLayout(); }
    else if (layout) {
      view = clampView(view, layout, stageSize().w, stageSize().h);
      scheduleDraw();
    } else scheduleDraw();
  });
  /* Cycle 21 blank-after-scroll fix: the canvas repaints on
     scroll, on becoming visible again, on theme change, and
     whenever the stage gains/changes size — all coalesced
     through the rAF scheduler, all guarded by drawDecision. */
  window.addEventListener('scroll', scheduleDraw, { passive: true });
  document.addEventListener('visibilitychange', function(){
    if (!document.hidden){ scheduleDraw(); kickAtmo(); }
  });
  /* bfcache restore (Gemini audit 9 Dec, blocker 3): a
     mobile back/forward-cache restore fires pageshow
     without visibilitychange — re-kick the atmosphere
     loop so the rain resumes after restore too. */
  window.addEventListener('pageshow', kickAtmo);
  /* Reveal is interruptible at 0ms: any tap or key finishes
     it so power users never wait (spec (f)1). */
  stage.addEventListener('pointerdown', finishReveal);
  window.addEventListener('keydown', finishReveal);
  window.addEventListener('wheel', finishReveal, { passive: true });
  kickAtmo();
  if (window.MutationObserver){
    new MutationObserver(function(){ scheduleDraw(); kickAtmo(); }).observe(
      document.documentElement,
      { attributes: true, attributeFilter: ['data-theme'] });
  }
  if (window.ResizeObserver){
    new ResizeObserver(function(){
      if (pendingLayout) loadLayout();
      else if (needsRedraw) scheduleDraw();
      else if (layout) scheduleDraw();
      /* Rain-resume fix (9 Dec live re-check): the observer
         return paths re-kick the atmosphere loop directly,
         not only via draw()'s trailing kick — resume must
         not depend on a single synchronous kick evaluated
         at view-switch time. */
      kickAtmo();
    }).observe(stage);
  }
  if (window.IntersectionObserver){
    new IntersectionObserver(function(entries){
      entries.forEach(function(en){
        if (en.isIntersecting){ scheduleDraw(); kickAtmo(); }
      });
    }).observe(stage);
  }
}
window.MathnetGraph = { init: init, redraw: draw, zoomBy: zoomBy,
  resetView: resetView, focusNode: focusNode,
  refitToVisible: refitToVisible, scheduleDraw: scheduleDraw,
  applyVisibility: applyVisibility, setVisible: setVisible,
  pinPath: pinPath, closePinPath: closePinPath, cones: cones,
  selectNode: selectNode, clearSelection: clearSelection,
  /* Cycle 22 field clusters (MN-BL-19) */
  setFieldCollapsed: setFieldCollapsed, toggleField: toggleField,
  getCollapsedFields: getCollapsedFields,
  expandFieldsFor: expandFieldsFor,
  /* Cycle 23: collapse-all/expand-all + dependency knockout.
     The inspector's "Simulate removal" button calls
     setKnockout(id); getKnockout() returns the blast radius
     object ({root, direct, indirect, affectedSet,
     affectedCount, directCount, indirectCount,
     survivingCount, affectedFields, rootKind}) or null. */
  setAllFieldsCollapsed: setAllFieldsCollapsed,
  setKnockout: setKnockout, clearKnockout: clearKnockout,
  getKnockout: getKnockout,
  /* Cycle 24 Increment 3 (Proposal 4): concept-link toggle. */
  setShowConcepts: setShowConcepts,
  /* Theme Increment: atmosphere + first-visit reveal. */
  setAtmosphere: setAtmosphere, getAtmosphere: getAtmosphere,
  startReveal: startReveal, kickAtmo: kickAtmo,
  /* Fix pass 2: Move-graph toggle (page-scroll-first). */
  setMoveMode: setMoveMode, getMoveMode: getMoveMode,
  clusterHiddenCount: clusterHiddenCountNow,
  clusterSummary: clusterSummaryNow,
  pure: PURE };
if (document.readyState === 'loading'){
  document.addEventListener('DOMContentLoaded', init);
} else { init(); }
})();
