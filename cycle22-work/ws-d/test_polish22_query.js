/* Node tests for Cycle 22 WS-D polish fixes:
 * FIX 1 — plural dependents phrasing in answerQuery
 *   (model/query_engine.js): "Which theorems depend on
 *   Bézout's Identity?" and friends must return dependents,
 *   not fall back to search (Gemini catch #2).
 * FIX 2 — firstVisibleHit (model/query_engine.js) + Enter
 *   handler wiring (model/graph_wiring.js): Enter focuses
 *   the first VISIBLE hit, never a filtered-out node, with
 *   the guarded WS-C expandFieldsFor hook (Gemini catch #3).
 * Fixture built from the real Cycle 21 model (21 theorems)
 * in the exact shapes the generator emits, mirroring
 * cycle21-work/ws-a/test_partA_query.js.
 * Run: node cycle22-work/ws-d/test_polish22_query.js
 */
"use strict";
const fs = require("fs");
const path = require("path");
const QE = require(path.join(__dirname, "..", "..", "model",
  "query_engine.js"));

const model = JSON.parse(fs.readFileSync(path.join(
  __dirname, "..", "base-model-cycle21.json"), "utf8"));

const LEGACY = {};
model.theorems.forEach(t => { LEGACY[t.id] = t.legacy_id; });
const contrib = {};
model.contributors.forEach(c => { contrib[c.id] = c.name; });
const srcTitles = {};
model.sources.forEach(s => { srcTitles[s.id] = s.title; });
const REL = { depends_on: "depends on", uses_definition: "uses",
  proves_using: "proved by", generalises: "generalises",
  specialises: "specialises", enables: "enables" };

const proofs = model.theorems.map(t => {
  const main = model.proofs.find(p =>
    p.theorem_id === t.id && p.route_class === "main");
  const fml = model.formal_proofs.find(f => f.id === main.formalisation);
  return {
    id: t.legacy_id, mnId: t.id, title: t.title,
    plain: t.plain, statement: t.informal_statement,
    technique: main.technique, field: t.field,
    author: Array.isArray(t.author)
      ? t.author.map(a => contrib[a] || a).join(", ")
      : (t.author === "unknown" ? "Unknown" : t.author),
    formal: fml ? { declaration: fml.mathlib_declaration,
      axioms: fml.axioms_used } : null,
    layers: { L1: "present", L2: "present", L3: "present",
      L4: "absent", L5: "present", L6: "present" },
    strength: 75, depth: 5,
    proofSteps: main.proof,
    levels: {}
  };
});
const edges = model.dependencies.map(d => ({
  from: d.from_kind === "theorem" ? LEGACY[d.from_id] : d.from_id,
  to: d.to_kind === "theorem" ? LEGACY[d.to_id] : d.to_id,
  rel: REL[d.relationship] || d.relationship,
  depId: d.id, sourceTitle: srcTitles[d.source] || ""
}));
const concepts = model.concepts.map(c => ({
  id: c.id, label: c.label, sub: c.sub, definition: c.definition }));
const data = { proofs, edges, concepts, targetQueue: [] };

let pass = 0, fail = 0;
function check(name, cond, detail) {
  if (cond) { pass++; console.log("PASS " + name); }
  else { fail++; console.log("FAIL " + name + " :: " + detail); }
}
function titleOf(id) {
  const p = proofs.find(x => x.id === id);
  return p ? p.title.split(" — ")[0] : id;
}

/* --- Fixture sanity (independent of the engine) --- */
check("fixture: 21 theorems incl. Wilson/CRT/Euler",
  proofs.length === 21 &&
  ["wilson", "crt", "euler"].every(id => titleOf(id) !== id),
  proofs.length + " proofs");
const bezoutDirect = edges.filter(e => e.to === "bezout")
  .map(e => e.from).sort();
check("fixture: Bézout direct dependents are Euclid/Wilson/CRT/Euler",
  JSON.stringify(bezoutDirect) ===
  JSON.stringify(["crt", "euclid-lemma", "euler", "wilson"]),
  JSON.stringify(bezoutDirect));

/* --- FIX 1: the exact live-test phrasing --- */
const live = QE.answerQuery(data,
  "Which theorems depend on Bézout's Identity?");
const liveText = live.lines.join(" ");
check("live phrasing -> dependents (not search)",
  live.kind === "dependents", live.kind + " :: " + liveText.slice(0, 160));
check("live phrasing names Euclid + Wilson + CRT + Euler",
  bezoutDirect.every(id => liveText.includes(titleOf(id))) &&
  liveText.includes("Euclid's Lemma") &&
  liveText.includes("Wilson's Theorem") &&
  liveText.includes("Chinese Remainder Theorem") &&
  liveText.includes("Euler's Totient Theorem"),
  liveText.slice(0, 240));
check("live phrasing links all four dependents",
  bezoutDirect.every(id => live.links.some(l => l.id === id)),
  JSON.stringify(live.links));
check("live phrasing cites Bézout + dep records",
  live.citations.includes("MN-THM-000007") &&
  live.citations.some(c => c.startsWith("MN-DEP-")),
  JSON.stringify(live.citations));

const ftaPlural = QE.answerQuery(data,
  "what theorems depend on the Fundamental Theorem of Arithmetic");
check("FTA plural phrasing -> dependents",
  ftaPlural.kind === "dependents", ftaPlural.kind);
check("FTA plural phrasing includes Irrationality of √2",
  ftaPlural.lines.join(" ").includes("Irrationality of √2") &&
  ftaPlural.links.some(l => l.id === "sqrt2"),
  ftaPlural.lines.join(" ").slice(0, 200));

/* Every plural form named in the Cycle 22 brief. */
const pluralForms = [
  "which theorems depend on bezout",
  "what theorems depend on bezout",
  "which results depend on bezout",
  "what results depend on bezout",
  "which theorems use bezout",
  "which results use bezout",
  "what theorems use bezout",
  "what results use bezout",
  "which theorems rely on bezout",
  "what theorems rely on bezout"
];
pluralForms.forEach(q => {
  const a = QE.answerQuery(data, q);
  check("plural form: " + q,
    a.kind === "dependents" &&
    a.lines.join(" ").includes("Euclid's Lemma"),
    a.kind + " :: " + a.lines.join(" ").slice(0, 160));
});

/* Singular and pre-Cycle-22 forms still work. */
const singularForms = [
  "what depends on bezout",
  "what uses bezout",
  "what theorems depends on bezout",
  "what theorems uses bezout",
  "what is built on bezout",
  "what rests on bezout",
  "dependents of bezout",
  "which results rely on bezout"
];
singularForms.forEach(q => {
  const a = QE.answerQuery(data, q);
  check("singular/legacy form: " + q,
    a.kind === "dependents" &&
    a.lines.join(" ").includes("Euclid's Lemma"),
    a.kind + " :: " + a.lines.join(" ").slice(0, 160));
});

/* No shadowing: dependencies phrasing still wins. */
const noShadow = [
  ["what does bezout depend on", "Divisibility & parity"],
  ["What does the Fundamental Theorem of Arithmetic depend on?",
    "Euclid's Lemma"],
  ["what does euclid-lemma rely on", "Bézout's Identity"],
  ["what fta depends on", "Euclid's Lemma"]
];
noShadow.forEach(pair => {
  const a = QE.answerQuery(data, pair[0]);
  check("no shadowing (dependencies): " + pair[0],
    a.kind === "dependencies" &&
    a.lines.join(" ").includes(pair[1]),
    a.kind + " :: " + a.lines.join(" ").slice(0, 160));
});

const bang = QE.answerQuery(data,
  "Which theorems depend on Bézout's Identity!");
check("trailing ! still dispatches to dependents",
  bang.kind === "dependents", bang.kind);

/* Refusal stays byte-identical. */
const gib = QE.answerQuery(data, "flibberty gibbet quantum banana");
check("gibberish -> refusal",
  gib.kind === "refusal" && gib.lines[0] === QE.REFUSAL,
  gib.kind + " :: " + gib.lines[0]);
check("refusal string byte-identical",
  QE.REFUSAL === "Not in the current MATHNET graph — MATHNET " +
    "speaks only from verified model records.", QE.REFUSAL);
const unkPlural = QE.answerQuery(data,
  "which theorems depend on the Riemann Hypothesis?");
check("plural form, unknown target -> refusal (not search)",
  unkPlural.kind === "refusal" && unkPlural.lines[0] === QE.REFUSAL,
  unkPlural.kind + " :: " + unkPlural.lines[0]);
const unkUse = QE.answerQuery(data,
  "what theorems use the Riemann Hypothesis");
check("plural use form, unknown target -> refusal",
  unkUse.kind === "refusal", unkUse.kind);

check("live phrasing answer deterministic",
  JSON.stringify(QE.answerQuery(data,
    "Which theorems depend on Bézout's Identity?")) ===
  JSON.stringify(live));

/* --- FIX 2: firstVisibleHit (pure) --- */
check("firstVisibleHit exported",
  typeof QE.firstVisibleHit === "function", typeof QE.firstVisibleHit);
const hits = [
  { id: "primes", kind: "theorem", score: 10 },
  { id: "wilson", kind: "theorem", score: 9 },
  { id: "c-prime", kind: "concept", score: 5 }
];
check("firstVisibleHit: first hit when all visible (map)",
  QE.firstVisibleHit(hits,
    { primes: true, wilson: true, "c-prime": true }) === hits[0]);
check("firstVisibleHit: skips hidden first hit",
  QE.firstVisibleHit(hits,
    { wilson: true, "c-prime": true }) === hits[1]);
check("firstVisibleHit: skips multiple hidden hits",
  QE.firstVisibleHit(hits, { "c-prime": true }) === hits[2]);
check("firstVisibleHit: null when none visible (empty map)",
  QE.firstVisibleHit(hits, {}) === null);
check("firstVisibleHit: null when visible set lacks every hit",
  QE.firstVisibleHit(hits, { cantor: true }) === null);
check("firstVisibleHit: null for empty hits",
  QE.firstVisibleHit([], { primes: true }) === null);
check("firstVisibleHit: null for missing hits",
  QE.firstVisibleHit(null, { primes: true }) === null &&
  QE.firstVisibleHit(undefined, { primes: true }) === null);
check("firstVisibleHit: Set visibleIds works",
  QE.firstVisibleHit(hits, new Set(["wilson"])) === hits[1]);
check("firstVisibleHit: array visibleIds works",
  QE.firstVisibleHit(hits, ["c-prime"]) === hits[2]);
check("firstVisibleHit: null visibleIds = unrestricted (first hit)",
  QE.firstVisibleHit(hits, null) === hits[0] &&
  QE.firstVisibleHit(hits, undefined) === hits[0]);
check("firstVisibleHit: returns the hit object itself",
  QE.firstVisibleHit(hits, { wilson: true }).score === 9);
check("firstVisibleHit: visible concept hit is pickable",
  QE.firstVisibleHit(hits, { "c-prime": true }).kind === "concept");
check("firstVisibleHit: bare string hits tolerated",
  QE.firstVisibleHit(["a", "b"], { b: true }) === "b");

/* Integration with the real search matcher. */
const primeHits = QE.searchTheorems(data, "prime");
check("integration: 'prime' search returns hits to filter",
  primeHits.length >= 2, JSON.stringify(primeHits.map(h => h.id)));
const withoutFirst = {};
primeHits.slice(1).forEach(h => { withoutFirst[h.id] = true; });
check("integration: first hit filtered out -> second hit picked",
  QE.firstVisibleHit(primeHits, withoutFirst) === primeHits[1]);
check("integration: everything filtered out -> null",
  QE.firstVisibleHit(primeHits, {}) === null);
const allHitIds = {};
primeHits.forEach(h => { allHitIds[h.id] = true; });
check("integration: all hits visible -> top hit picked",
  QE.firstVisibleHit(primeHits, allHitIds) === primeHits[0]);

/* --- FIX 2: Enter-handler wiring (source checks; the
 * wiring file needs a DOM, so behaviour is covered by the
 * pure tests above + coordinator live test) --- */
const wiring = fs.readFileSync(path.join(
  __dirname, "..", "..", "model", "graph_wiring.js"), "utf8");
check("wiring: Enter uses firstVisibleHit(hits, currentVisibleIds())",
  wiring.includes("firstVisibleHit(hits, currentVisibleIds())"));
check("wiring: old focusNode(hits[0].id) gone",
  !wiring.includes("focusNode(hits[0].id)"));
check("wiring: focus goes to the picked target",
  wiring.includes("MathnetGraph.focusNode(target.id || target)"));
check("wiring: no visible target -> no focus call (guard return)",
  /if \(!target\) return;/.test(wiring));
check("wiring: currentVisibleIds + visibleIdSetFor defined",
  wiring.includes("function currentVisibleIds()") &&
  wiring.includes("function visibleIdSetFor(vis)") &&
  wiring.includes("var set = visibleIdSetFor(vis);"));
const expandIdx = wiring.indexOf(
  "typeof MathnetGraph.expandFieldsFor === 'function'");
const focusIdx = wiring.indexOf(
  "MathnetGraph.focusNode(target.id || target)");
check("wiring: expandFieldsFor typeof-guarded, before focusing",
  expandIdx !== -1 && focusIdx !== -1 && expandIdx < focusIdx &&
  wiring.includes("MathnetGraph.expandFieldsFor(hits.map("),
  "expand@" + expandIdx + " focus@" + focusIdx);

console.log(`\n${pass} PASS, ${fail} FAIL`);
process.exit(fail ? 1 : 0);
