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
   -> node labels -> edge labels (topmost, with halo) -> focus ring.
   Edge labels show only on hover, on an active chain, or at
   zoom >= 1.35x fit-all. Colours come from CSS vars read at draw
   time, so a theme toggle only needs redraw().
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
  makeRedrawScheduler: makeRedrawScheduler };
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
  hover: function(id, pl){ if (window.onHover) window.onHover(id, pl); }
};
var stage, canvas, ctx, mirrorEl, pinEl, previewEl;
var narrow = false, layout = null, view = { x: 0, y: 0, k: 1 }, fitK = 1;
var pos = {};            /* runtime node positions (draggable copy) */
var edgeGeom = {};       /* "from->to" -> {cx, cy, label_x, label_y, label} */
var selectedId = null, hoverId = null, hoverEdge = null, focusId = null;
var visibleSet = null;   /* null = all visible */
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
  draw();
}

function theme(){
  var cs = getComputedStyle(document.documentElement);
  function v(name, fallback){
    var val = cs.getPropertyValue(name);
    return (val && val.trim()) ? val.trim() : fallback;
  }
  return { cyan: v('--cyan', '#22d3ee'), silver: v('--silver', '#c0c8d4'),
           amber: v('--amber', '#e8c476'),
           ink: v('--ink', '#e8edf4'), bg: v('--stage-bg', '#0b1220'),
           line: v('--line', '#3a4a63'), desc: v('--desc', '#7fb2e5'),
           muted: v('--muted', '#8fa3bf') };
}

function nodeVisible(id){ return !visibleSet || !!visibleSet[id]; }
function edgeVisible(e){ return nodeVisible(e.from) && nodeVisible(e.to); }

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
       stretched canvas. Defer; the ResizeObserver / rAF
       scheduler redraws as soon as the stage has size. */
    needsRedraw = true;
    scheduleDraw();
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
  ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  ctx.fillStyle = th.bg;
  ctx.fillRect(0, 0, s.w, s.h);
  ctx.setTransform(dpr * view.k, 0, 0, dpr * view.k,
                   dpr * view.x, dpr * view.y);
  var sets = chainSets();
  var fonts = layout.fonts;
  var coreR = layout.core_r;

  /* 1. edges */
  EDGES.forEach(function(e){
    if (!edgeVisible(e)) return;
    var g = edgeGeom[e.from + '->' + e.to];
    var a = pos[e.from], b = pos[e.to];
    if (!g || !a || !b) return;
    var inChain = edgeInChain(e, sets);
    var dim = sets && !inChain;
    ctx.beginPath();
    ctx.moveTo(a.x, a.y);
    ctx.quadraticCurveTo(g.cx, g.cy, b.x, b.y);
    ctx.strokeStyle = inChain ? th.cyan : th.line;
    ctx.globalAlpha = dim ? 0.18 : (inChain ? 0.95 : 0.55);
    ctx.lineWidth = (inChain ? 2.2 : 1.3) / view.k * fitK;
    ctx.stroke();
    ctx.globalAlpha = 1;
  });

  /* 2. node halos + cores */
  Object.keys(pos).sort().forEach(function(id){
    if (!nodeVisible(id)) return;
    var n = pos[id];
    var isThm = n.kind === 'theorem';
    var r = coreR[n.kind] || 19;
    var inAnc = sets && sets.anc[id], inDesc = sets && sets.desc[id];
    var dim = sets && id !== selectedId && !inAnc && !inDesc;
    ctx.globalAlpha = dim ? 0.25 : 1;
    if (isThm){
      /* Cycle 20b Q4: cyan is the Established glow. An
         UNDER_CHALLENGE theorem renders amber — halo, ring and
         core — and never cyan. */
      var challenged = (NODES[id] || {}).gate === 'UNDER_CHALLENGE';
      var nodeCol = challenged ? th.amber :
        (inDesc ? th.desc : th.cyan);
      var grad = ctx.createRadialGradient(n.x, n.y, r * 0.4, n.x, n.y, 30);
      grad.addColorStop(0, nodeCol);
      grad.addColorStop(1, 'transparent');
      ctx.globalAlpha *= 0.35;
      ctx.fillStyle = grad;
      ctx.beginPath(); ctx.arc(n.x, n.y, 30, 0, Math.PI * 2); ctx.fill();
      ctx.globalAlpha = dim ? 0.25 : 1;
      ctx.beginPath(); ctx.arc(n.x, n.y, r, 0, Math.PI * 2);
      ctx.fillStyle = th.bg; ctx.fill();
      ctx.strokeStyle = id === selectedId ? th.ink : nodeCol;
      ctx.lineWidth = 2 / view.k * fitK;
      ctx.stroke();
      ctx.beginPath(); ctx.arc(n.x, n.y, r * 0.35, 0, Math.PI * 2);
      ctx.fillStyle = nodeCol; ctx.fill();
    } else {
      ctx.beginPath();
      ctx.moveTo(n.x, n.y - r); ctx.lineTo(n.x + r, n.y);
      ctx.lineTo(n.x, n.y + r); ctx.lineTo(n.x - r, n.y);
      ctx.closePath();
      ctx.fillStyle = th.bg; ctx.fill();
      ctx.strokeStyle = id === selectedId ? th.ink : th.silver;
      ctx.lineWidth = 1.6 / view.k * fitK;
      ctx.stroke();
    }
    ctx.globalAlpha = 1;
  });

  /* 3. node labels (title + sub under the node; halo masks curves) */
  ctx.textAlign = 'center';
  Object.keys(pos).sort().forEach(function(id){
    if (!nodeVisible(id)) return;
    var n = pos[id], meta = NODES[id] || {};
    var isThm = n.kind === 'theorem';
    var sets2 = sets;
    var dim = sets2 && id !== selectedId && !sets2.anc[id] && !sets2.desc[id];
    ctx.globalAlpha = dim ? 0.3 : 1;
    var titleY = n.y + (isThm ? 48 : 30);
    var subY = n.y + (isThm ? 63 : 44);
    var isFocus = id === focusHighlight(focusId, pos, visibleSet);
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

  /* 4. edge labels LAST (never hidden under halos), with halo */
  if (labelsVisible()){
    ctx.font = fonts.edge + 'px monospace';
    EDGES.forEach(function(e){
      if (!edgeVisible(e)) return;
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
  var focusNodeId = focusHighlight(focusId, pos, visibleSet);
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
  stage.classList.toggle('graph-zoomed', view.k > fitK * 1.01);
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
  selectedId = id;
  draw();
  cb.selectNode(id);
}
function clearSelection(){
  selectedId = null; hoverEdge = null;
  draw();
  cb.clear();
}

/* ---------------- visibility / filters ---------------- */
/* View fitting exactly the visible nodes (Cycle 21 auto-refit):
   fit-all when everything is visible, otherwise the visible
   bounding box with label padding. */
function fitToVisibleView(){
  var s = stageSize();
  var total = Object.keys(pos).length;
  var visCount = mirrorIds(pos, visibleSet).length;
  if (!visibleSet || visCount === total) return fitView();
  var box = visibleBox(pos, visibleSet, 70);
  if (!box) return fitView();
  return clampView(fitViewToBox(box, s.w, s.h, kMin(), kMax()),
                   layout, s.w, s.h);
}
function refitToVisible(){ animateTo(fitToVisibleView()); }
function applyVisibility(ids){
  if (!ids){ visibleSet = null; }
  else { visibleSet = {}; ids.forEach(function(id){ visibleSet[id] = true; }); }
  buildMirror();
  /* Every filter/search change refits the camera to what is
     now visible; Reset view returns to fit-all. */
  if (layout && drawDecision(stageRect().w, stageRect().h) === 'draw')
    refitToVisible();
  else draw();
}
function setVisible(ids){ applyVisibility(ids); }

/* ---------------- accessibility mirror (MN-BL-08) ---------------- */
function buildMirror(){
  if (!mirrorEl) return;
  mirrorEl.innerHTML = '';
  mirrorIds(pos, visibleSet).forEach(function(id){
    var meta = NODES[id] || {};
    var btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'graph-mirror-btn';
    btn.setAttribute('data-node', id);
    var kindWord = pos[id].kind === 'theorem' ? 'Theorem' : 'Concept';
    btn.setAttribute('aria-label',
      kindWord + ': ' + (meta.title || id) + '. ' +
      (meta.field || meta.sub || '') + '. Press Enter to inspect.');
    btn.textContent = meta.title || id;
    btn.addEventListener('focus', function(){
      focusId = id;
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
  });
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
  var panStart = null, viewStart = null;
  var pinch = null;        /* {d0, k0, v0, u0} */
  var suppressClick = false;

  function visibleEdges(){
    return EDGES.filter(edgeVisible).map(function(e){
      var g = edgeGeom[e.from + '->' + e.to];
      return { from: e.from, to: e.to, cx: g.cx, cy: g.cy, ref: e };
    });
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
    var hit = hitTestNode(visiblePos(), w, view.k, layout.core_r);
    dragStart = pt; dragMoved = 0; suppressClick = false;
    if (hit){
      dragNode = hit;
      nodeStart = { x: pos[hit].x, y: pos[hit].y };
    } else {
      panStart = pt;
      viewStart = { x: view.x, y: view.y, k: view.k };
    }
  });
  function visiblePos(){
    var out = {};
    Object.keys(pos).forEach(function(id){ if (nodeVisible(id)) out[id] = pos[id]; });
    return out;
  }
  canvas.addEventListener('pointermove', function(e){
    var pt = pointerPos(e);
    if (pointers[e.pointerId]) pointers[e.pointerId] = pt;
    var ids = Object.keys(pointers);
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
      var hit = hitTestNode(visiblePos(), w, view.k, layout.core_r);
      var eHit = hit ? null : hitTestEdge(visibleEdges(), pos, w, view.k);
      var newHover = hit || null;
      var newEdge = eHit ? eHit.ref : null;
      if (newHover !== hoverId || newEdge !== hoverEdge){
        hoverId = newHover; hoverEdge = newEdge;
        if (hoverId) showPreview(hoverId, pt); else hidePreview();
        canvas.style.cursor = (hoverId || hoverEdge) ? 'pointer' : 'grab';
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
        var eHit = hitTestEdge(visibleEdges(), pos, w, view.k);
        if (eHit){ selectedId = null; draw(); cb.selectEdge(eHit.ref); }
        else clearSelection();
      }
    }
  }
  canvas.addEventListener('pointerup', endPointer);
  canvas.addEventListener('pointercancel', function(e){
    delete pointers[e.pointerId];
    pinch = null; dragNode = null; panStart = null;
  });
  canvas.addEventListener('pointerleave', function(){
    hoverId = null; hoverEdge = null; hidePreview(); draw();
  });
  canvas.addEventListener('wheel', function(e){
    e.preventDefault();
    var pt = pointerPos(e);
    var f = Math.exp(-e.deltaY * 0.0015);
    view = clampView(pinchView(view, view.k, pt, pt, f, kMin(), kMax()),
                     layout, stageSize().w, stageSize().h);
    draw();
  }, { passive: false });
  canvas.addEventListener('keydown', function(e){
    if (e.key === 'Escape') clearSelection();
  });
  document.addEventListener('keydown', function(e){
    if (e.key === 'Escape' && (selectedId || hoverEdge)) clearSelection();
  });
}

/* ---------------- init ---------------- */
function init(){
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
    if (!document.hidden) scheduleDraw();
  });
  if (window.MutationObserver){
    new MutationObserver(scheduleDraw).observe(
      document.documentElement,
      { attributes: true, attributeFilter: ['data-theme'] });
  }
  if (window.ResizeObserver){
    new ResizeObserver(function(){
      if (pendingLayout) loadLayout();
      else if (needsRedraw) scheduleDraw();
      else if (layout) scheduleDraw();
    }).observe(stage);
  }
  if (window.IntersectionObserver){
    new IntersectionObserver(function(entries){
      entries.forEach(function(en){
        if (en.isIntersecting) scheduleDraw();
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
  pure: PURE };
if (document.readyState === 'loading'){
  document.addEventListener('DOMContentLoaded', init);
} else { init(); }
})();
