/* Node tests for Cycle 23 WS-C (dependency knockout simulator
 * + collapse-all/expand-all) in model/graph_v2.js.
 *
 * blastRadius() is checked two ways:
 *   1. against expected-blast.json — Python-recomputed from
 *      model/mathnet-model-v1.json by gen_expected.py (rerun
 *      that script after Cycle 23 admissions land);
 *   2. against the coordinator-verified 26-theorem regression
 *      pins below (Cycle 23 admissions WILL change these —
 *      update the pins and regenerate expected-blast.json in
 *      the same change; the coordinator's R28a recomputes
 *      from the final model independently).
 * Run: node cycle23-work/ws-c/test_knockout.js
 */
"use strict";
const fs = require("fs");
const path = require("path");
const G = require(path.join(__dirname, "..", "..", "model",
  "graph_v2.js"));

let pass = 0, fail = 0;
function check(name, cond, detail) {
  if (cond) { pass++; console.log("PASS " + name); }
  else { fail++; console.log("FAIL " + name + " :: " + detail); }
}
function eq(a, b) { return JSON.stringify(a) === JSON.stringify(b); }

/* Build the generator's node/edge view from the live model,
 * exactly as build_prototype.py does: theorem legacy ids,
 * concept ids (field = sub), dependencies mapped MN-THM ->
 * legacy (graph_layout.model_edges). */
const model = JSON.parse(fs.readFileSync(path.join(__dirname,
  "..", "..", "model", "mathnet-model-v1.json"), "utf8"));
const legacy = {};
model.theorems.forEach(t => { legacy[t.id] = t.legacy_id; });
const nodesMeta = {};
model.theorems.forEach(t => {
  nodesMeta[t.legacy_id] = { kind: "theorem", field: t.field,
    title: t.title };
});
model.concepts.forEach(c => {
  nodesMeta[c.id] = { kind: "concept", field: c.sub, title: c.label };
});
const edges = model.dependencies.map(d => ({
  from: legacy[d.from_id] || d.from_id,
  to: legacy[d.to_id] || d.to_id
}));

const expected = JSON.parse(fs.readFileSync(path.join(__dirname,
  "expected-blast.json"), "utf8"));

/* --- 1. JS == Python-recomputed expectations --- */
Object.keys(expected.probes).forEach(root => {
  const want = expected.probes[root];
  const got = G.blastRadius(root, edges, nodesMeta);
  check("blast " + root + ": exists", !!got, "null");
  if (!got) return;
  check("blast " + root + ": direct", eq(got.direct, want.direct),
    JSON.stringify(got.direct) + " != " + JSON.stringify(want.direct));
  check("blast " + root + ": indirect",
    eq(got.indirect, want.indirect),
    JSON.stringify(got.indirect) + " != " +
    JSON.stringify(want.indirect));
  check("blast " + root + ": affectedSet",
    eq(got.affectedSet, want.affectedSet),
    JSON.stringify(got.affectedSet));
  check("blast " + root + ": counts",
    got.affectedCount === want.affectedCount &&
    got.directCount === want.directCount &&
    got.indirectCount === want.indirectCount &&
    got.survivingCount === want.survivingCount,
    JSON.stringify(got));
  check("blast " + root + ": fields",
    eq(got.affectedFields, want.affectedFields),
    JSON.stringify(got.affectedFields));
  check("blast " + root + ": sorted output",
    eq(got.direct, got.direct.slice().sort()) &&
    eq(got.indirect, got.indirect.slice().sort()) &&
    eq(got.affectedFields, got.affectedFields.slice().sort()),
    "unsorted");
});

/* --- 2. Coordinator-verified 26-theorem regression pins ---
 * CURRENT model only. Cycle 23 admissions (sqrt-p, Rolle,
 * MVT, Squeeze, EVT...) change these sets: regenerate
 * expected-blast.json and update these pins together. */
const bez = G.blastRadius("bezout", edges, nodesMeta);
check("pin bezout direct",
  eq(bez.direct, ["crt", "euclid-lemma", "euler", "wilson"]),
  JSON.stringify(bez.direct));
check("pin bezout indirect",
  eq(bez.indirect, ["fermat", "fermat-last-theorem", "fta", "rational-root", "sqrt-p", "sqrt2"]),
  JSON.stringify(bez.indirect));
check("pin bezout count/surviving",
  bez.affectedCount === 10 && bez.survivingCount === 23,
  JSON.stringify(bez));
const comp = G.blastRadius("completeness", edges, nodesMeta);
check("pin completeness",
  eq(comp.direct, ["archimedean", "bolzano-weierstrass", "evt", "ivt", "rolle", "squeeze"]) &&
  eq(comp.indirect, ["mvt"]) && comp.affectedCount === 7, JSON.stringify(comp));
check("pin cantor count 0",
  G.blastRadius("cantor", edges, nodesMeta).affectedCount === 0, "");
check("pin well-ordering count 12",
  G.blastRadius("well-ordering", edges, nodesMeta)
    .affectedCount === 12, "");
check("pin c-contra count 23",
  G.blastRadius("c-contra", edges, nodesMeta).affectedCount === 23,
  "");
const cdiv = G.blastRadius("c-div", edges, nodesMeta);
check("pin c-div count 14, direct 11, indirect euclid-lemma+FLT+RH",
  cdiv.affectedCount === 14 && cdiv.directCount === 11 &&
  eq(cdiv.indirect, ["euclid-lemma", "fermat-last-theorem", "riemann-hypothesis"]) &&
  ["primes", "fta", "sqrt2"].every(id => cdiv.direct.includes(id)),
  JSON.stringify(cdiv));

/* --- 3. Root kinds and unknown root --- */
check("unknown root -> null",
  G.blastRadius("no-such-node", edges, nodesMeta) === null, "");
check("null root -> null",
  G.blastRadius(null, edges, nodesMeta) === null, "");
check("concept root survivingCount excludes no root theorem",
  cdiv.survivingCount === 20 && cdiv.rootKind === "concept",
  JSON.stringify(cdiv));
check("theorem root survivingCount excludes the root",
  bez.survivingCount ===
    model.theorems.length - bez.affectedCount - 1, "");
check("cantor surviving = total - 1",
  G.blastRadius("cantor", edges, nodesMeta).survivingCount ===
    model.theorems.length - 1, "");

/* --- 4. BFS traverses concepts, counts only theorems --- */
const synMeta = {
  "t-root": { kind: "theorem", field: "F1" },
  "c-mid": { kind: "concept", field: "defs" },
  "t-far": { kind: "theorem", field: "F2" },
  "t-near": { kind: "theorem", field: "F1" },
  "t-free": { kind: "theorem", field: "F2" }
};
const synEdges = [
  { from: "t-near", to: "t-root" },
  { from: "c-mid", to: "t-root" },   /* concept on the chain */
  { from: "t-far", to: "c-mid" },
  { from: "t-free", to: "c-mid" }    /* free also reaches root via c-mid */
];
const syn = G.blastRadius("t-root", synEdges, synMeta);
check("synthetic: concept traversed, not counted",
  eq(syn.direct, ["t-near"]) &&
  eq(syn.indirect, ["t-far", "t-free"]) &&
  syn.affectedCount === 3 && syn.survivingCount === 0,
  JSON.stringify(syn));
check("synthetic: distances through concept = 2",
  syn.affectedSet["t-far"] === 2 && syn.affectedSet["t-near"] === 1,
  JSON.stringify(syn.affectedSet));
check("synthetic: fields from affected theorems only",
  eq(syn.affectedFields, ["F1", "F2"]), JSON.stringify(syn));

/* --- 5. Painting classes --- */
check("nodeClass root", G.knockoutNodeClass("bezout", bez, "bezout",
  nodesMeta) === "root", "");
check("nodeClass affected", G.knockoutNodeClass("crt", bez, "bezout",
  nodesMeta) === "affected", "");
check("nodeClass survivor", G.knockoutNodeClass("cantor", bez,
  "bezout", nodesMeta) === "survivor", "");
check("nodeClass concept", G.knockoutNodeClass("c-div", bez, "bezout",
  nodesMeta) === "concept", "");
check("nodeClass concept root", G.knockoutNodeClass("c-div", cdiv,
  "c-div", nodesMeta) === "root", "");
check("nodeClass no sim -> survivor/concept by kind",
  G.knockoutNodeClass("crt", null, null, nodesMeta) === "survivor" &&
  G.knockoutNodeClass("c-div", null, null, nodesMeta) === "concept",
  "");
check("nodeClass without meta falls back to survivor",
  G.knockoutNodeClass("crt", bez, "bezout") === "affected" &&
  G.knockoutNodeClass("cantor", bez, "bezout") === "survivor", "");
check("edgeClass affected (crt->bezout)",
  G.knockoutEdgeClass({ from: "crt", to: "bezout" }, bez) ===
    "affected", "");
check("edgeClass affected (fta->euclid-lemma, both in set)",
  G.knockoutEdgeClass({ from: "fta", to: "euclid-lemma" }, bez) ===
    "affected", "");
check("edgeClass dim (affected -> outside prerequisite)",
  G.knockoutEdgeClass({ from: "sqrt2", to: "c-div" }, bez) === "dim",
  "");
check("edgeClass dim (root -> its prerequisite)",
  G.knockoutEdgeClass({ from: "bezout", to: "division-algorithm" },
    bez) === "dim", "");
check("edgeClass normal (survivor edge)",
  G.knockoutEdgeClass({ from: "cantor", to: "c-contra" }, bez) ===
    "normal", "");
check("edgeClass no sim -> normal",
  G.knockoutEdgeClass({ from: "crt", to: "bezout" }, null) ===
    "normal", "");

/* --- 6. Collapse-all pure transitions --- */
const fields = ["Analysis", "Number theory", "Geometry"];
check("collapseAllFields maps all true",
  eq(G.collapseAllFields(fields),
    { "Analysis": true, "Number theory": true, "Geometry": true }),
  JSON.stringify(G.collapseAllFields(fields)));
check("collapseAllFields empty", eq(G.collapseAllFields([]), {}), "");
check("allCollapsedState none",
  eq(G.allCollapsedState(fields, {}),
    { total: 3, collapsed: 0, allCollapsed: false,
      noneCollapsed: true }), "");
check("allCollapsedState some",
  eq(G.allCollapsedState(fields, { "Analysis": true }),
    { total: 3, collapsed: 1, allCollapsed: false,
      noneCollapsed: false }), "");
check("allCollapsedState all",
  G.allCollapsedState(fields, G.collapseAllFields(fields))
    .allCollapsed === true, "");
check("allCollapsedState no fields -> not allCollapsed",
  G.allCollapsedState([], {}).allCollapsed === false, "");
check("collapseAllFields does not mutate input fields list",
  eq(fields, ["Analysis", "Number theory", "Geometry"]), "");

/* --- 7. Source-shape pins (banner honesty + R27 impact) --- */
const src = fs.readFileSync(path.join(__dirname, "..", "..",
  "model", "graph_v2.js"), "utf8");
check("banner caveat verbatim in source",
  src.includes("Independent proof routes outside the recorded " +
    "chain may still exist."), "");
check("banner heading scoped",
  src.includes("Dependency knockout — recorded-graph impact"), "");
check("banner sentence shape",
  src.includes("theorem(s) depend on it (") &&
  src.includes("other theorems remain unaffected."), "");
check("no 'disproved' wording anywhere in graph source",
  !/disproved/i.test(src), "");
check("MathnetGraph exposes knockout API",
  src.includes("setKnockout: setKnockout") &&
  src.includes("clearKnockout: clearKnockout") &&
  src.includes("getKnockout: getKnockout") &&
  src.includes("setAllFieldsCollapsed: setAllFieldsCollapsed"), "");
check("mirror affected suffix",
  src.includes("(affected by knockout simulation)"), "");
/* R27 pinned exactly 4 cb.clusterChange() sites at Cycle 22.
 * Build E adds the fifth (setAllFieldsCollapsed); the
 * coordinator re-pins R27 to 5. This test documents the new
 * count so the change is never silent. */
const ccSites = (src.match(/cb\.clusterChange\(\);/g) || []).length;
check("cb.clusterChange() sites = 5 (R27 re-pin due)",
  ccSites === 5, "count=" + ccSites);

console.log("\n" + pass + " passed, " + fail + " failed");
process.exit(fail ? 1 : 0);
