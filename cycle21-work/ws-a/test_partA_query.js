/* Node tests for Cycle 21 Part A query fixes (model/query_engine.js):
 * dependency/dependent catalogue forms (incl. the exact Ask-box
 * placeholder example), verbatim refusal, and the graph-search
 * matcher (searchTheorems). Fixture built from the real Cycle 20b
 * model in the exact shapes the generator emits.
 * Run: node cycle21-work/ws-a/test_partA_query.js
 */
"use strict";
const fs = require("fs");
const path = require("path");
const QE = require(path.join(__dirname, "..", "..", "model",
  "query_engine.js"));

const model = JSON.parse(fs.readFileSync(path.join(
  __dirname, "..", "base-model-cycle20b.json"), "utf8"));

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

/* Expected FTA prerequisites computed from the fixture edges
 * (independent of the engine's own adjacency). */
const ftaPrereqs = edges.filter(e => e.from === "fta")
  .map(e => e.to).sort();
check("fixture: FTA has recorded prerequisites",
  ftaPrereqs.length >= 2, JSON.stringify(ftaPrereqs));

/* --- Fix 2: every dependency catalogue form --- */
const depForms = [
  "What does the Fundamental Theorem of Arithmetic depend on?",
  "What does the Fundamental Theorem of Arithmetic depend on",
  "what does fta depend on",
  "what does FTA rely on?",
  "on what does fta depend",
  "what fta depends on",
  "prerequisites of fta",
  "prerequisites for the Fundamental Theorem of Arithmetic",
  "what are the prerequisites of fta?",
  "dependencies of fta",
  "what is fta built on",
  "what is the Fundamental Theorem of Arithmetic based on?",
  "what does MN-THM-000005 depend on",
  "what does unique factorisation depend on"
];
depForms.forEach(q => {
  const a = QE.answerQuery(data, q);
  const text = a.lines.join(" ");
  const namesAll = ftaPrereqs.every(id => {
    const t = proofs.find(p => p.id === id);
    const c = concepts.find(x => x.id === id);
    const name = t ? t.title.split(" — ")[0] : (c ? c.label : id);
    return text.includes(name);
  });
  check("deps form: " + q,
    a.kind === "dependencies" && namesAll &&
    a.citations.includes("MN-THM-000005") &&
    a.citations.some(c => c.startsWith("MN-DEP-")),
    a.kind + " :: " + text.slice(0, 200));
});

/* Placeholder example must NOT be a search fallback. */
const ph = QE.answerQuery(data,
  "What does the Fundamental Theorem of Arithmetic depend on?");
check("placeholder example is dependencies, not search/refusal",
  ph.kind === "dependencies", ph.kind);
check("placeholder answer links the proof page",
  ph.links.some(l => l.id === "fta"), JSON.stringify(ph.links));

/* --- Fix 2: every dependent catalogue form --- */
const depOnForms = [
  "what uses fta",
  "what depends on fta",
  "what depends on the Fundamental Theorem of Arithmetic?",
  "which theorems use fta",
  "what is built on fta",
  "what rests on fta",
  "dependents of fta",
  "what uses MN-THM-000005"
];
depOnForms.forEach(q => {
  const a = QE.answerQuery(data, q);
  check("dependents form: " + q,
    a.kind === "dependents" &&
    a.lines.join(" ").includes("Irrationality of √2") &&
    a.links.some(l => l.id === "sqrt2"),
    a.kind + " :: " + a.lines.join(" ").slice(0, 200));
});

/* Concept targets answer too (divisibility is used by many). */
const ca = QE.answerQuery(data, "what uses divisibility & parity");
check("dependents of a concept",
  ca.kind === "dependents" && ca.lines.length > 1,
  ca.kind + " :: " + ca.lines.join(" ").slice(0, 160));

/* A theorem with no dependents says so honestly (cantor). */
const none = QE.answerQuery(data, "what uses cantor");
check("no-dependents stated honestly",
  none.kind === "dependents" &&
  none.lines[0].includes("Nothing in the current model"),
  none.lines[0]);

/* Unknown theorem in a deps form -> verbatim refusal. */
const unk = QE.answerQuery(data,
  "what does the Riemann Hypothesis depend on?");
check("unknown deps target -> verbatim refusal",
  unk.kind === "refusal" && unk.lines[0] === QE.REFUSAL,
  unk.kind + " :: " + unk.lines[0]);
check("refusal text unchanged",
  QE.REFUSAL === "Not in the current MATHNET graph — MATHNET " +
    "speaks only from verified model records.", QE.REFUSAL);
check("refusal lists new catalogue forms",
  unk.lines.some(l => l.includes("What does <theorem> depend on?")) &&
  unk.lines.some(l => l.includes("What uses <theorem>?")),
  JSON.stringify(unk.lines));

/* Trailing punctuation no longer breaks older forms. */
const ex = QE.answerQuery(data, "Explain fta at level 0?");
check("explain with ? still explains", ex.kind === "explain", ex.kind);
const fd = QE.answerQuery(data, "Most foundational results?");
check("foundational with ? still works", fd.kind === "foundational",
  fd.kind);

/* Determinism of the new answers. */
check("deps answer deterministic",
  JSON.stringify(QE.answerQuery(data, depForms[0])) ===
  JSON.stringify(QE.answerQuery(data, depForms[0])));

/* --- Fix 3: graph-search matcher --- */
function ids(hits) { return hits.map(h => h.id); }
check("search: empty query -> []",
  QE.searchTheorems(data, "").length === 0);
check("search: whitespace -> []",
  QE.searchTheorems(data, "   ").length === 0);
check("search: stopwords only -> []",
  QE.searchTheorems(data, "what is the").length === 0);
const prime = QE.searchTheorems(data, "prime");
check("search 'prime': primes theorem first",
  prime.length > 0 && prime[0].id === "primes",
  JSON.stringify(ids(prime)));
check("search 'prime': concept c-prime matched by label",
  prime.some(h => h.id === "c-prime" && h.kind === "concept" &&
    h.matched.includes("label")), JSON.stringify(prime));
const euclid = QE.searchTheorems(data, "euclid");
check("search 'euclid' (person): euclid-lemma best match",
  euclid.length > 0 && euclid[0].id === "euclid-lemma",
  JSON.stringify(ids(euclid)));
check("search matches people via author field",
  euclid.some(h => h.matched.includes("author")),
  JSON.stringify(euclid));
const geo = QE.searchTheorems(data, "geometry");
check("search 'geometry' (field): geometry theorems hit",
  geo.some(h => h.id === "pythagoras") &&
  geo.some(h => h.matched.includes("field")),
  JSON.stringify(geo));
const mn = QE.searchTheorems(data, "MN-THM-000013");
check("search by MN id: cantor first",
  mn.length > 0 && mn[0].id === "cantor", JSON.stringify(ids(mn)));
const syn = QE.searchTheorems(data, "unique factorisation");
check("search synonym: fta first",
  syn.length > 0 && syn[0].id === "fta", JSON.stringify(ids(syn)));
const stmt = QE.searchTheorems(data, "hypotenuse");
check("search statement/plain text: pythagoras hit",
  stmt.some(h => h.id === "pythagoras"), JSON.stringify(ids(stmt)));
check("search nonsense -> []",
  QE.searchTheorems(data, "quantum chromodynamics").length === 0);
check("search deterministic",
  JSON.stringify(QE.searchTheorems(data, "prime")) ===
  JSON.stringify(QE.searchTheorems(data, "prime")));
check("search scores sorted desc",
  prime.every((h, i) => i === 0 || prime[i - 1].score >= h.score),
  JSON.stringify(prime.map(h => h.score)));

console.log(`\n${pass} PASS, ${fail} FAIL`);
process.exit(fail ? 1 : 0);
