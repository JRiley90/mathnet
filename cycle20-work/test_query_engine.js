/* Node tests for model/query_engine.js (Cycle 20).
 * Fixture is built from the real Cycle 19 model + synthetic
 * layer/level fields in the exact shape the generator emits, so
 * the engine is exercised against production data shapes.
 * Run: node cycle20-work/test_query_engine.js
 */
"use strict";
const fs = require("fs");
const path = require("path");
const QE = require(path.join(__dirname, "..", "model", "query_engine.js"));

const model = JSON.parse(fs.readFileSync(path.join(
  __dirname, "base-model-cycle19.json"), "utf8"));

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
  const cantor = t.id === "MN-THM-000013";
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
      L4: "absent", L5: cantor ? "not_applicable" : "present",
      L6: "present" },
    strength: cantor ? 72 : 75, depth: cantor ? 4 : 5,
    proofSteps: main.proof,
    levels: t.legacy_id === "fta" ? {
      "0": { objectives: ["Primes are building blocks."],
        steps: [{ title: "Break 12 down",
          body: "12 = 2 x 2 x 3.", why: "Splitting must stop." }],
        misconceptions: "Thinking 1 is prime." }
    } : {}
  };
});
const edges = model.dependencies.map(d => ({
  from: d.from_kind === "theorem" ? LEGACY[d.from_id] : d.from_id,
  to: d.to_kind === "theorem" ? LEGACY[d.to_id] : d.to_id,
  rel: REL[d.relationship] || d.relationship,
  depId: d.id, sourceTitle: srcTitles[d.source] || ""
}));
const concepts = model.concepts.map(c => ({ id: c.id, label: c.label }));
const data = { proofs, edges, concepts,
  targetQueue: [{ id: "TQ-001", title: "Division Algorithm",
    statement: "a = bq + r.", unlocksText: "Path B." }] };

let pass = 0, fail = 0;
function check(name, cond, detail) {
  if (cond) { pass++; console.log("PASS " + name); }
  else { fail++; console.log("FAIL " + name + " :: " + detail); }
}

/* matchTheorem */
check("match by legacy id", QE.matchTheorem(data, "fta").id === "fta");
check("match by synonym", QE.matchTheorem(data, "unique factorisation").id === "fta");
check("match by title", QE.matchTheorem(data, "irrationality of √2").id === "sqrt2");
check("match unknown -> null", QE.matchTheorem(data, "riemann hypothesis") === null);

/* Explain */
let a = QE.answerQuery(data, "Explain fta at level 0");
check("explain fta L0 kind", a.kind === "explain" && a.lines.join(" ").includes("Break 12 down"), JSON.stringify(a.lines));
check("explain cites record", a.citations.includes("MN-THM-000005"));
a = QE.answerQuery(data, "Explain cantor at level 2");
check("explain unauthored level falls back honestly",
  a.kind === "explain" && a.lines[0].includes("not yet authored"), a.lines[0]);

/* Path */
a = QE.answerQuery(data, "Shortest path from sqrt2 to bezout");
check("path sqrt2->bezout directed exists",
  a.kind === "path" && a.lines[0].includes("Dependency path"), JSON.stringify(a.lines));
check("path cites dep records", a.citations.some(c => c.startsWith("MN-DEP-")));
a = QE.answerQuery(data, "path from cantor to pythagoras");
check("path directed-absent but undirected found (via c-contra)",
  a.lines[0].includes("No directed dependency path") &&
  a.lines[1].includes("ignoring direction"), JSON.stringify(a.lines));
a = QE.answerQuery(data, "path from cantor to geom-sum");
check("path truly disconnected stated honestly",
  a.lines.join(" ").includes("No dependency path connects"), JSON.stringify(a.lines));

/* Foundational: bezout/euclid-lemma/fta lead (Gemini's claim) */
a = QE.answerQuery(data, "Most foundational results");
const first = a.lines[0];
check("foundational leader is bezout or euclid-lemma",
  /Bézout|Euclid/.test(first), first);
check("foundational counts transitive",
  a.lines.some(l => l.includes("Bézout") && /[3-9] theorem/.test(l)),
  JSON.stringify(a.lines));

/* Weakest: Cantor first (72 < 75), L4 missing everywhere */
a = QE.answerQuery(data, "Weakest evidence trails");
check("weakest first is Cantor (72)",
  a.lines[0].includes("Cantor") && a.lines[0].includes("72/100"), a.lines[0]);
check("weakest lists L4 missing", a.lines[0].includes("L4 independent re-verification"));
check("weakest notes Cantor L5 N/A", a.lines[0].includes("not applicable"));

/* Missing */
a = QE.answerQuery(data, "Highest-value missing theorems");
check("missing lists queue + honesty note",
  a.lines[0].includes("Division Algorithm") &&
  a.lines[a.lines.length - 1].includes("not admitted results"));

/* Zero-axiom: Cantor only */
a = QE.answerQuery(data, "Zero-axiom proofs");
check("zero-axiom returns Cantor only",
  a.links.length === 1 && a.links[0].id === "cantor", JSON.stringify(a.links));

/* Search */
a = QE.answerQuery(data, "diagonal");
check("search diagonal -> cantor first",
  a.kind === "search" && a.links[0].id === "cantor", JSON.stringify(a.links));
a = QE.answerQuery(data, "search: no largest prime");
check("search synonym -> primes", a.links[0].id === "primes");
a = QE.answerQuery(data, "quantum chromodynamics");
check("unknown -> refusal", a.kind === "refusal" &&
  a.lines[0] === QE.REFUSAL, a.lines[0]);

/* Determinism */
const r1 = JSON.stringify(QE.answerQuery(data, "Weakest evidence trails"));
const r2 = JSON.stringify(QE.answerQuery(data, "Weakest evidence trails"));
check("deterministic output", r1 === r2);

/* Every non-refusal answer carries citations */
["Explain fta at level 0", "Most foundational results",
 "Weakest evidence trails", "Zero-axiom proofs", "diagonal",
 "path from sqrt2 to bezout"].forEach(q => {
  const ans = QE.answerQuery(data, q);
  check("citations for: " + q, ans.citations.length > 0,
    JSON.stringify(ans.citations));
});

console.log(`\n${pass} PASS, ${fail} FAIL`);
process.exit(fail ? 1 : 0);
