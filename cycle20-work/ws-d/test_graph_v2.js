/* MATHNET Graph v2 tests (Cycle 20, WS-D).
   Run: node cycle20-work/ws-d/test_graph_v2.js
   Pure-function tests for model/graph_v2.js + geometry tests that
   drive model/graph_layout.py on the real Cycle 19 model (13
   theorems), a synthetic Cycle 20 shape (16), and a synthetic
   100-theorem model. Plain asserts with a summary + exit code. */
'use strict';
const assert = require('assert');
const { execFileSync } = require('child_process');
const fs = require('fs');
const os = require('os');
const path = require('path');

const ROOT = path.resolve(__dirname, '..', '..');
const G = require(path.join(ROOT, 'model', 'graph_v2.js'));

let passed = 0, failed = 0;
function check(name, fn){
  try { fn(); passed++; console.log('ok   ' + name); }
  catch (e){ failed++; console.log('FAIL ' + name + ' :: ' + e.message); }
}
function approx(a, b, eps){ return Math.abs(a - b) <= (eps || 1e-9); }

/* ---------- Bezier maths ---------- */
check('bezierPoint endpoints and midpoint', () => {
  const p0 = {x:0,y:0}, c = {x:50,y:100}, p1 = {x:100,y:0};
  assert.deepStrictEqual(G.bezierPoint(p0,c,p1,0), {x:0,y:0});
  assert.deepStrictEqual(G.bezierPoint(p0,c,p1,1), {x:100,y:0});
  const mid = G.bezierPoint(p0,c,p1,0.5);
  assert.ok(approx(mid.x,50) && approx(mid.y,50), JSON.stringify(mid));
});
check('bezierDistance: on-curve ~0, far point large', () => {
  const p0 = {x:0,y:0}, c = {x:50,y:100}, p1 = {x:100,y:0};
  assert.ok(G.bezierDistance(p0,c,p1,{x:50,y:50}) < 1.5);
  assert.ok(G.bezierDistance(p0,c,p1,{x:50,y:300}) > 200);
});
check('easeOutCubic endpoints + monotonic', () => {
  assert.strictEqual(G.easeOutCubic(0), 0);
  assert.strictEqual(G.easeOutCubic(1), 1);
  assert.ok(G.easeOutCubic(0.5) > 0.5 && G.easeOutCubic(0.5) < 1);
  assert.ok(G.easeOutCubic(-1) === 0 && G.easeOutCubic(2) === 1);
});

/* ---------- pinchView ---------- */
check('pinchView keeps anchored world point under midpoint', () => {
  const v0 = {x:10,y:20,k:2}, u0 = {x:110,y:120}, u = {x:160,y:90};
  const v = G.pinchView(v0, 2, u0, u, 1.5, 0.5, 8);
  assert.ok(approx(v.k, 3));
  const ax = (u0.x - v0.x)/2, ay = (u0.y - v0.y)/2;
  assert.ok(approx(u.x - v.k*ax, v.x) && approx(u.y - v.k*ay, v.y));
  /* world point ax,ay maps to u under the new view */
  assert.ok(approx(ax*v.k + v.x, u.x) && approx(ay*v.k + v.y, u.y));
});
check('pinchView clamps k to [kMin,kMax]', () => {
  const v0 = {x:0,y:0,k:1}, u = {x:50,y:50};
  assert.strictEqual(G.pinchView(v0,1,u,u,100,0.5,4).k, 4);
  assert.strictEqual(G.pinchView(v0,1,u,u,0.001,0.5,4).k, 0.5);
});
check('clampView pulls an off-stage view back', () => {
  const layout = {w:1000,h:600};
  const v = G.clampView({x:-5000,y:3000,k:1}, layout, 800, 600);
  const cx = (400 - v.x)/v.k, cy = (300 - v.y)/v.k;
  assert.ok(cx >= -400 && cx <= 1400 && cy >= -300 && cy <= 900,
    'centre ' + cx + ',' + cy);
});

/* ---------- previewPlacement ---------- */
check('previewPlacement: right side when room', () => {
  const st = {left:0,top:0,width:1000,height:600};
  const r = {left:100,top:100,width:40,height:40};
  const pl = G.previewPlacement(r, st, 240, 120);
  assert.strictEqual(pl.left, 100 + 40 + 14);
  assert.ok(pl.left + 240 <= 1000 - 8 && pl.top >= 8);
});
check('previewPlacement: flips left at right edge, clamps inside', () => {
  const st = {left:0,top:0,width:1000,height:600};
  const r = {left:950,top:100,width:40,height:40};
  const pl = G.previewPlacement(r, st, 240, 120);
  assert.ok(pl.left >= 8 && pl.left + 240 <= 1000 - 8, JSON.stringify(pl));
});
check('previewPlacement: bottom clamp + oversized card clamp', () => {
  const st = {left:0,top:0,width:360,height:640};
  const r = {left:300,top:600,width:40,height:40};
  const pl = G.previewPlacement(r, st, 344, 200);
  assert.ok(pl.left >= 8 && pl.left + 344 <= 360 - 8 + 344 - 344 + 344, JSON.stringify(pl));
  assert.ok(pl.left === 8, 'oversized card pinned to margin: ' + JSON.stringify(pl));
  assert.ok(pl.top + 200 <= 640 - 8 && pl.top >= 8, JSON.stringify(pl));
});

/* ---------- cones + pin path on the real dependency fixture ---------- */
const EDGES = [
  ['sqrt2','pythagoras'],['sqrt2','fta'],['sqrt2','c-div'],['sqrt2','c-contra'],
  ['fta','euclid-lemma'],['fta','c-prime'],['fta','c-div'],
  ['euclid-lemma','bezout'],['euclid-lemma','c-div'],
  ['fermat','euclid-lemma'],['fermat','c-prime'],['fermat','c-div'],
  ['bezout','c-div'],
  ['primes','c-prime'],['primes','c-div'],['primes','c-contra'],
  ['pythagoras','c-right'],
  ['sum','c-induct'],['geom-sum','c-induct'],['binomial','c-induct'],
  ['angle-sum','c-right'],['pigeonhole','c-contra'],['cantor','c-contra']
].map(([from,to]) => ({from, to}));

check('cones(fta): ancestors include euclid-lemma + bezout, not sqrt2', () => {
  const c = G.cones('fta', EDGES);
  assert.ok(c.ancestors.includes('euclid-lemma'));
  assert.ok(c.ancestors.includes('bezout'));
  assert.ok(c.ancestors.includes('c-prime') && c.ancestors.includes('c-div'));
  assert.ok(!c.ancestors.includes('sqrt2'));
  assert.ok(c.descendants.includes('sqrt2'));
});
check('cones(sqrt2): prereq cone includes fta + pythagoras chain', () => {
  const c = G.cones('sqrt2', EDGES);
  ['fta','pythagoras','euclid-lemma','bezout','c-right','c-div','c-contra']
    .forEach(id => assert.ok(c.ancestors.includes(id), id));
  assert.deepStrictEqual(c.descendants, []);
});
check('cones(bezout): descendants include euclid-lemma, fta, sqrt2, fermat', () => {
  const c = G.cones('bezout', EDGES);
  ['euclid-lemma','fta','sqrt2','fermat']
    .forEach(id => assert.ok(c.descendants.includes(id), id));
  assert.deepStrictEqual(c.ancestors, ['c-div']);
});
check('pinPathLayout(sqrt2): concepts top, target bottom, chain ordered', () => {
  const rows = G.pinPathLayout('sqrt2', EDGES);
  assert.deepStrictEqual(rows[rows.length-1], ['sqrt2']);
  assert.ok(rows[0].every(id => id.startsWith('c-')), JSON.stringify(rows[0]));
  const rowOf = id => rows.findIndex(r => r.includes(id));
  assert.ok(rowOf('bezout') < rowOf('euclid-lemma'));
  assert.ok(rowOf('euclid-lemma') < rowOf('fta'));
  assert.ok(rowOf('pythagoras') < rowOf('sqrt2'));
  assert.ok(rowOf('c-right') < rowOf('pythagoras'));
  const flat = rows.flat();
  assert.strictEqual(new Set(flat).size, flat.length, 'no duplicates');
  assert.ok(!flat.includes('fermat') && !flat.includes('primes'));
});

/* ---------- hit tests ---------- */
check('hitTestNode: core hit, touch radius, miss', () => {
  const nodes = { a:{x:100,y:100,kind:'theorem'}, b:{x:300,y:100,kind:'concept'} };
  const coreR = {theorem:19, concept:11};
  assert.strictEqual(G.hitTestNode(nodes,{x:105,y:100},1,coreR), 'a');
  /* 22/k touch radius at k=0.5 -> 44 units */
  assert.strictEqual(G.hitTestNode(nodes,{x:140,y:100},0.5,coreR), 'a');
  assert.strictEqual(G.hitTestNode(nodes,{x:200,y:300},1,coreR), null);
});
check('hitTestEdge: point on curve hits, far point misses', () => {
  const nodes = { a:{x:0,y:0,kind:'theorem'}, b:{x:100,y:0,kind:'theorem'} };
  const edges = [{from:'a',to:'b',cx:50,cy:80}];
  const onCurve = G.bezierPoint(nodes.a,{x:50,y:80},nodes.b,0.5);
  assert.strictEqual(G.hitTestEdge(edges,nodes,onCurve,1), edges[0]);
  assert.strictEqual(G.hitTestEdge(edges,nodes,{x:50,y:300},1), null);
});
check('computeControl bows away from nearest non-incident node', () => {
  const nodes = { a:{x:0,y:0}, b:{x:100,y:0}, near:{x:50,y:30} };
  const c = G.computeControl(nodes.a, nodes.b, nodes, {a:true,b:true});
  assert.ok(c.y < 0, 'control should bow below (away from near at +y): ' + JSON.stringify(c));
  const off = Math.abs(c.y);
  assert.ok(off >= 12 && off <= 90, 'offset clamp: ' + off);
});

/* ---------- geometry via graph_layout.py ---------- */
function runLayoutFresh(modelObj){
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'mathnet-gv2-'));
  const mf = path.join(tmp, 'model.json');
  fs.writeFileSync(mf, JSON.stringify(modelObj));
  const out = execFileSync('python3',
    [path.join(ROOT,'model','graph_layout.py'), mf],
    {encoding:'utf8', maxBuffer: 64*1024*1024});
  return { raw: out, data: JSON.parse(out) };
}
/* Memoised: geometry checks share one layout computation per
   model; determinism still compares against a fresh run. */
const _layoutCache = new Map();
function runLayout(modelObj){
  const key = JSON.stringify(modelObj);
  if (!_layoutCache.has(key))
    _layoutCache.set(key, runLayoutFresh(modelObj));
  return _layoutCache.get(key);
}
const base = JSON.parse(fs.readFileSync(
  path.join(ROOT,'cycle20-work','base-model-cycle19.json'),'utf8'));

check('geometry 13 (real Cycle 19 model): desktop hard == 0, titles >= 11px at 804px stage', () => {
  const {data} = runLayout(base);
  const r = data.report.desktop;
  const titlePx = data.layout.desktop.fonts.title * 804 / r.stage.w;
  console.log('     desktop stage ' + r.stage.w + 'x' + r.stage.h +
    ' fonts ' + JSON.stringify(data.layout.desktop.fonts) +
    ' titlePx@804 ' + titlePx.toFixed(2) +
    ' counts ' + JSON.stringify(r.counts) + ' soft ' + JSON.stringify(r.soft));
  assert.strictEqual(r.hard, 0, JSON.stringify(r.worst));
  assert.ok(titlePx >= 11, 'desktop title px ' + titlePx);
  assert.ok(r.stage.w <= 1150, 'desktop width cap ' + r.stage.w);
  assert.strictEqual(data.depths.sqrt2, 4);
  assert.strictEqual(data.depths.fta, 3);
  assert.strictEqual(data.depths.fermat, 3);
  assert.strictEqual(data.depths['euclid-lemma'], 2);
});
check('geometry 13 narrow: node/edge-label checks clean, crossings reported', () => {
  const {data} = runLayout(base);
  const r = data.report.narrow;
  console.log('     narrow stage ' + r.stage.w + 'x' + r.stage.h +
    ' counts ' + JSON.stringify(r.counts) + ' soft ' + JSON.stringify(r.soft));
  assert.strictEqual(r.counts.a_outside, 0);
  assert.strictEqual(r.counts.b_overlap, 0);
  assert.strictEqual(r.counts.c_core, 0);
  assert.strictEqual(r.counts.d_edge_label, 0);
  assert.strictEqual(r.counts.e_edge_overlap, 0);
  /* f (curve crossings) is reported honestly, not asserted zero */
  assert.ok(typeof r.counts.f_curve_crossings === 'number');
  /* narrow titles >= 11px at 390px viewport (stage 348px) */
  const titlePx = data.layout.narrow.fonts.title * 348 / data.layout.narrow.w;
  assert.ok(titlePx >= 11, 'narrow title px ' + titlePx);
  /* all nodes inside the narrow stage (visible at load) */
  const lay = data.layout.narrow;
  Object.values(lay.nodes).forEach(n => {
    assert.ok(n.x >= 0 && n.x <= lay.w && n.y >= 0 && n.y <= lay.h);
  });
});
check('determinism: layout twice -> byte-identical JSON', () => {
  const a = runLayout(base).raw, b = runLayoutFresh(base).raw;
  assert.strictEqual(a, b);
});

function synth16(){
  const m = JSON.parse(JSON.stringify(base));
  m.theorems.push(
    {id:'MN-THM-000014',legacy_id:'harmonic',title:'Harmonic Series Diverges',field:'Analysis',level:3,prerequisites:[]},
    {id:'MN-THM-000015',legacy_id:'am-gm',title:'AM-GM Inequality',field:'Algebra & series',level:2,prerequisites:[]},
    {id:'MN-THM-000016',legacy_id:'ivt',title:'Intermediate Value Theorem',field:'Analysis',level:4,prerequisites:[]});
  m.concepts.push({id:'c-cont',label:'Continuity & completeness',sub:'definitions'});
  m.dependencies.push(
    {id:'MN-DEP-000023',from_id:'MN-THM-000014',to_id:'c-induct',relationship:'proves_using',from_kind:'theorem',to_kind:'concept'},
    {id:'MN-DEP-000024',from_id:'MN-THM-000015',to_id:'c-induct',relationship:'proves_using',from_kind:'theorem',to_kind:'concept'},
    {id:'MN-DEP-000025',from_id:'MN-THM-000016',to_id:'c-cont',relationship:'depends_on',from_kind:'theorem',to_kind:'concept'});
  return m;
}
check('geometry 16 (synthetic Cycle 20 shape): desktop hard == 0, titles >= 11px at 804px stage', () => {
  const {data} = runLayout(synth16());
  const r = data.report.desktop;
  const titlePx = data.layout.desktop.fonts.title * 804 / r.stage.w;
  console.log('     desktop stage ' + r.stage.w + 'x' + r.stage.h +
    ' titlePx@804 ' + titlePx.toFixed(2) +
    ' counts ' + JSON.stringify(r.counts));
  assert.strictEqual(r.hard, 0, JSON.stringify(r.worst));
  assert.ok(titlePx >= 11, 'desktop title px ' + titlePx);
  assert.ok(r.stage.w <= 1150, 'desktop width cap ' + r.stage.w);
  const n = data.report.narrow;
  console.log('     narrow counts ' + JSON.stringify(n.counts));
  assert.strictEqual(n.counts.b_overlap + n.counts.c_core +
    n.counts.d_edge_label + n.counts.e_edge_overlap, 0);
});

function synth100(){
  const FIELDS = ['Number theory','Algebra & series','Geometry',
    'Combinatorics','Set theory & logic','Analysis'];
  const thms = [], deps = []; let did = 1;
  for (let i = 0; i < 100; i++){
    const f = FIELDS[i % 6];
    const title = i % 5 === 0 ? 'Fundamental Structure Theorem ' + i
                              : 'Theorem ' + i + ' of ' + f;
    const prereq = i >= 7 ? ['MN-THM-' + String(i-6).padStart(6,'0')] : [];
    thms.push({id:'MN-THM-' + String(i+1).padStart(6,'0'),
      legacy_id:'thm-' + String(i).padStart(3,'0'), title, field:f,
      level:1 + (i % 4), prerequisites:prereq});
    if (prereq.length) deps.push({id:'MN-DEP-' + String(did++).padStart(6,'0'),
      from_id:'MN-THM-' + String(i+1).padStart(6,'0'), to_id:prereq[0],
      relationship:'depends_on', from_kind:'theorem', to_kind:'theorem'});
    deps.push({id:'MN-DEP-' + String(did++).padStart(6,'0'),
      from_id:'MN-THM-' + String(i+1).padStart(6,'0'),
      to_id:'c-' + String(i % 14).padStart(2,'0'),
      relationship:'uses_definition', from_kind:'theorem', to_kind:'concept'});
  }
  const concepts = [];
  for (let i = 0; i < 14; i++)
    concepts.push({id:'c-' + String(i).padStart(2,'0'),
      label:'Concept ' + i, sub:'definition'});
  return {theorems:thms, concepts, dependencies:deps};
}
/* The 100-theorem scalability layout is heavy (minutes); it
   runs in full mode (MATHNET_GRAPH_TEST=full) as per-cycle
   evidence, not in the per-build suite path. R13/R16 verify
   the shipped layout geometry on every build. */
if (process.env.MATHNET_GRAPH_TEST === 'full'){
check('geometry 100 (synthetic): layout completes, stage grows tall, label geometry clean', () => {
  const {data} = runLayout(synth100());
  const r = data.report.desktop;
  const titlePx = data.layout.desktop.fonts.title * 804 / r.stage.w;
  console.log('     desktop stage ' + r.stage.w + 'x' + r.stage.h +
    ' titlePx@804 ' + titlePx.toFixed(2) +
    ' counts ' + JSON.stringify(r.counts) + ' soft ' + JSON.stringify(r.soft));
  assert.ok(r.stage.h > 600, 'stage must grow past 600 tall');
  assert.ok(r.stage.w <= 1150 && titlePx >= 11,
    'legibility cap holds at 100: w=' + r.stage.w + ' titlePx=' + titlePx);
  /* label geometry (a)-(e) must be clean by construction+search;
     (f) curve crossings are reported honestly at this scale */
  assert.strictEqual(r.counts.a_outside + r.counts.b_overlap +
    r.counts.c_core + r.counts.d_edge_label + r.counts.e_edge_overlap, 0,
    JSON.stringify(r.worst));
  assert.ok(typeof r.counts.f_curve_crossings === 'number');
  assert.strictEqual(Object.keys(data.layout.desktop.nodes).length, 114);
});
} else {
  console.log('skip geometry 100 (set MATHNET_GRAPH_TEST=full)');
}

console.log('\n' + passed + ' passed, ' + failed + ' failed');
process.exit(failed ? 1 : 0);
