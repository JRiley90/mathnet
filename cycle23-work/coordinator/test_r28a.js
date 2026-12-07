/* R28a harness (Cycle 23 coordinator): shipped blastRadius vs
 * Python-recomputed model BFS.
 * Usage: node test_r28a.js <html> <expected.json>
 * expected.json: {rootId: {direct:[], indirect:[],
 *   affectedCount, survivingCount}} computed by R28a in
 * test_prototype.py from the model. The PURE code under test
 * is model/graph_v2.js — R27 pins that file verbatim inside
 * the shipped HTML, so testing the file tests the shipped
 * bytes. NODES/EDGES are parsed from the shipped HTML itself.
 */
"use strict";
const fs = require("fs");
const path = require("path");
const htmlPath = process.argv[2];
const expectedPath = process.argv[3];
const G = require(path.join(__dirname, "..", "..", "model",
  "graph_v2.js"));
const html = fs.readFileSync(htmlPath, "utf8");
function extractVar(name) {
  const m = new RegExp("var " + name + " = (\\{[\\s\\S]*?\\}|\\[[\\s\\S]*?\\]);")
    .exec(html);
  if (!m) throw new Error("var " + name + " not found in HTML");
  return JSON.parse(m[1]);
}
const NODES = extractVar("NODES");
const EDGES = extractVar("EDGES");
const expected = JSON.parse(fs.readFileSync(expectedPath, "utf8"));
let fail = 0;
function eq(a, b) { return JSON.stringify(a) === JSON.stringify(b); }
Object.keys(expected).forEach(root => {
  const want = expected[root];
  const got = G.blastRadius(root, EDGES, NODES);
  if (!got) { console.log("FAIL blast " + root + ": null"); fail++; return; }
  const checks = [
    ["direct", eq(got.direct, want.direct),
     JSON.stringify(got.direct) + " != " + JSON.stringify(want.direct)],
    ["indirect", eq(got.indirect, want.indirect),
     JSON.stringify(got.indirect) + " != " + JSON.stringify(want.indirect)],
    ["affectedCount", got.affectedCount === want.affectedCount,
     got.affectedCount + " != " + want.affectedCount],
    ["survivingCount", got.survivingCount === want.survivingCount,
     got.survivingCount + " != " + want.survivingCount],
  ];
  checks.forEach(([name, ok, detail]) => {
    if (ok) console.log("PASS blast " + root + " " + name);
    else { console.log("FAIL blast " + root + " " + name + " :: " + detail); fail++; }
  });
});
if (G.blastRadius("no-such-node", EDGES, NODES) !== null) {
  console.log("FAIL blast unknown root: expected null"); fail++;
} else console.log("PASS blast unknown root null");
console.log(fail ? ("R28A FAILURES: " + fail) : "R28A ALL PASS");
process.exit(fail ? 1 : 0);
