"use strict";
const fs = require("fs");
const path = require("path");
const QE = require(path.join(__dirname, "..", "..", "model", "query_engine.js"));
const html = fs.readFileSync(path.join(__dirname, "..", "base-prototype-v22.html"), "utf8");
function extractVar(name) {
  const marker = "var " + name + " = ";
  const start = html.indexOf(marker);
  if (start < 0) throw new Error("not found " + name);
  let i = start + marker.length;
  // find first [ or {
  while (html[i] !== "[" && html[i] !== "{") i++;
  const open = html[i];
  const close = open === "[" ? "]" : "}";
  let depth = 0, inStr = false, esc = false;
  for (let j = i; j < html.length; j++) {
    const c = html[j];
    if (inStr) { if (esc) esc = false; else if (c === "\\") esc = true; else if (c === '"') inStr = false; continue; }
    if (c === '"') { inStr = true; continue; }
    if (c === open) depth++;
    else if (c === close) { depth--; if (depth === 0) { return JSON.parse(html.slice(i, j + 1)); } }
  }
  throw new Error("unterminated " + name);
}
const PROOFS = extractVar("PROOFS");
const CONCEPTS = extractVar("CONCEPTS");
const EDGES = extractVar("EDGES");
let TARGET_QUEUE = [];
try { TARGET_QUEUE = extractVar("TARGET_QUEUE"); } catch (e) { console.log("TARGET_QUEUE extract:", e.message); }
console.log("PROOFS:", PROOFS.length, "CONCEPTS:", CONCEPTS.length, "EDGES:", EDGES.length, "TARGET_QUEUE:", TARGET_QUEUE.length);
console.log("sample proof keys:", Object.keys(PROOFS[0]).join(","));
const fta = PROOFS.find(p => p.id === "fta");
console.log("fta levels keys:", fta ? Object.keys(fta.levels || {}) : "NO FTA");
console.log("fta formal:", JSON.stringify(fta && fta.formal && {declaration: fta.formal.declaration, axioms: fta.formal.axioms}));
const data = { proofs: PROOFS, edges: EDGES, concepts: CONCEPTS, targetQueue: TARGET_QUEUE };
const queries = [
  "What does the Fundamental Theorem of Arithmetic depend on?",
  "Which theorems depend on Bézout's Identity?",
  "Zero-axiom proofs",
  "Explain fta at level 0",
  // extra controls
  "Which theorems are zero-axiom?",
  "Explain Cantor's Theorem at level 1",
  "What does Bézout's Identity depend on?",
  "Explain fta at level 4",
  "Explain fta at level 3",
  "riemann hypothesis"
];
for (const q of queries) {
  const a = QE.answerQuery(data, q);
  console.log("\n===== QUERY: " + q + " =====");
  console.log("kind:", a.kind, "| title:", a.title);
  console.log("citations:", JSON.stringify(a.citations));
  console.log("links:", JSON.stringify(a.links));
  a.lines.forEach((l, i) => console.log(" line" + (i+1) + ": " + l.slice(0, 600)));
}
console.log("\n===== matchTheorem controls =====");
for (const frag of ["fta", "FTA", "fundamental theorem of arithmetic", "bézout's identity", "bezout"]) {
  const p = QE.matchTheorem(data, frag);
  console.log(JSON.stringify(frag), "->", p ? (p.id + " " + p.mnId) : "null");
}
