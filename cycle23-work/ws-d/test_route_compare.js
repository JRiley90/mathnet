/* Node tests for the Cycle 23 (WS-D) proof route comparator
 * in model/detail_v20.js. Run:
 *   node cycle23-work/ws-d/test_route_compare.js
 * detail_v20.js reads escHTML / badgeHTML / detailOrigin as
 * globals at call time (the generator's template provides
 * them in the page); stubs below mirror the template.
 */
"use strict";
const fs = require("fs");
const path = require("path");

global.escHTML = function (s) {
  return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;")
    .replace(/>/g, "&gt;");
};
global.badgeHTML = function () { return ""; };
global.detailOrigin = "explore";

const D = require(path.join(__dirname, "..", "..", "model",
  "detail_v20.js"));

let pass = 0, fail = 0;
function check(name, cond, detail) {
  if (cond) { pass++; console.log("PASS " + name); }
  else { fail++; console.log("FAIL " + name + " :: " + detail); }
}
function count(hay, needle) {
  return hay.split(needle).length - 1;
}

const mainRoute = {
  proofId: "MN-PRF-000001", title: "Euclid's construction",
  routeClass: "main", technique: "construction",
  author: "Euclid", date: "c. 300 BCE", verified: true,
  steps: ["<strong>Start</strong> with a list.",
    "Multiply and add 1.", "Done."],
  mistakes: "Claiming N itself must be prime.",
  ancestry: ["Definition of prime", "Theorem"],
  formalId: "MN-FML-000001",
  evidenceNote: "Formal Lean verification: present"
};
const altRoute = {
  proofId: "MN-PRF-000002", title: "Euler's analytic proof",
  routeClass: "independent_route", technique: "analytic",
  author: "Leonhard Euler", date: "1737", verified: false,
  steps: ["Euler considered the sum 1/p."],
  mistakes: "", ancestry: ["Harmonic series", "Theorem"],
  formalId: null,
  evidenceNote: "Formal Lean verification: absent"
};
const variantRoute = {
  proofId: "MN-PRF-000004", title: "Modern contradiction telling",
  routeClass: "variant", technique: "contradiction",
  author: "Unknown", date: "", verified: false,
  steps: ["Suppose finitely many primes."],
  mistakes: "", ancestry: [], formalId: null, evidenceNote: ""
};

/* --- badge honesty --- */
let b = D.routeBadgeHTML(mainRoute);
check("verified route badge text", b.includes(">Lean verified<"), b);
check("verified route badge class", b.includes('class="route-badge verified"'), b);
b = D.routeBadgeHTML(altRoute);
check("literature badge exact text",
  b.includes(">Literature route · not separately formalised<"), b);
check("literature badge never says Lean verified",
  !b.includes("Lean verified"), b);
check("literature badge class", b.includes('class="route-badge literature"'), b);
check("truthy string verified does not earn badge",
  !D.routeBadgeHTML({ verified: "verified" }).includes("Lean verified"),
  D.routeBadgeHTML({ verified: "verified" }));
check("verified=1 does not earn badge",
  !D.routeBadgeHTML({ verified: 1 }).includes("Lean verified"),
  D.routeBadgeHTML({ verified: 1 }));
check("null route badge is literature",
  D.routeBadgeHTML(null).includes("not separately formalised"),
  D.routeBadgeHTML(null));

/* --- route card --- */
let card = D.renderRouteCardHTML(mainRoute, "Left route");
check("card is article with h4",
  card.startsWith('<article class="route-card">') &&
  card.includes("<h4>Euclid's construction</h4>"), card.slice(0, 200));
check("card side label", card.includes("Left route"), card);
check("card renders all steps as li",
  count(card, "<li>") === 3, card);
check("card steps keep authored markup raw",
  card.includes("<strong>Start</strong>"), card);
check("card author + date", card.includes("Euclid · c. 300 BCE"), card);
check("card technique", card.includes("Technique: construction"), card);
check("card mistakes callout",
  card.includes("Common mistake:") &&
  card.includes("Claiming N itself must be prime."), card);
check("card ancestry joined",
  card.includes("Definition of prime → Theorem"), card);
check("card formal note",
  card.includes("Formalised as <code>MN-FML-000001</code> — see Formal tab"),
  card);
card = D.renderRouteCardHTML(altRoute);
check("alt card has no formal note", !card.includes("Formalised as"), card);
check("alt card no mistakes callout when empty",
  !card.includes("Common mistake"), card);
check("alt card evidence note",
  card.includes("Its own evidence: Formal Lean verification: absent"), card);

/* --- escaping --- */
const evil = {
  proofId: "X", title: "<script>alert(1)</script>",
  routeClass: "independent_route", technique: "<b>tech</b>",
  author: "<img src=x>", date: "2026", verified: false,
  steps: ["safe <strong>step</strong>"],
  mistakes: "watch <em>out</em> & <careful>",
  ancestry: ["<b>A</b>"], formalId: null, evidenceNote: "<i>ev</i>"
};
card = D.renderRouteCardHTML(evil);
check("title escaped", !card.includes("<script>") &&
  card.includes("&lt;script&gt;"), card);
check("author escaped", !card.includes("<img") &&
  card.includes("&lt;img"), card);
check("technique escaped", card.includes("&lt;b&gt;tech&lt;/b&gt;"), card);
check("mistakes escaped", card.includes("&lt;em&gt;out&lt;/em&gt;") &&
  card.includes("&amp;"), card);
check("ancestry escaped", card.includes("&lt;b&gt;A&lt;/b&gt;"), card);
check("evidence escaped", card.includes("&lt;i&gt;ev&lt;/i&gt;"), card);
check("steps still raw by design",
  card.includes("safe <strong>step</strong>"), card);

/* --- routesForCompare --- */
let rs = D.routesForCompare({ routes: [altRoute, mainRoute] });
check("main moved first", rs[0].routeClass === "main" &&
  rs[1].routeClass === "independent_route", JSON.stringify(rs.map(r => r.routeClass)));
rs = D.routesForCompare({ routes: [mainRoute, altRoute, variantRoute] });
check("model order preserved", rs.map(r => r.proofId).join(",") ===
  "MN-PRF-000001,MN-PRF-000002,MN-PRF-000004", JSON.stringify(rs));
rs = D.routesForCompare({ routes: [null, { title: 5, steps: [] },
  { title: "no steps" }, { title: "ok", steps: ["s", 42, null] }] });
check("malformed routes filtered", rs.length === 1 && rs[0].title === "ok",
  JSON.stringify(rs));
check("non-string steps filtered", rs[0].steps.length === 1, JSON.stringify(rs[0]));
check("author defaults to Unknown", rs[0].author === "Unknown", rs[0].author);
check("routes absent -> []", D.routesForCompare({}).length === 0);
check("routes non-array -> []", D.routesForCompare({ routes: "x" }).length === 0);
check("null proof -> []", D.routesForCompare(null).length === 0);

/* --- comparator HTML --- */
check("single route -> no comparator",
  D.renderRouteCompareHTML({ routes: [mainRoute] }) === "");
check("no routes -> no comparator",
  D.renderRouteCompareHTML({ proofSteps: ["x"], alternatives: [] }) === "");
let cmp = D.renderRouteCompareHTML(
  { routes: [mainRoute, variantRoute, altRoute] });
check("comparator section + aria-label",
  cmp.includes('class="route-compare"') &&
  cmp.includes('aria-label="Compare proof routes side by side"'), cmp.slice(0, 300));
check("two selects with aria-labels",
  cmp.includes('aria-label="Left proof route"') &&
  cmp.includes('aria-label="Right proof route"'), cmp);
check("grid aria-live polite", cmp.includes('aria-live="polite"'), cmp);
check("grid pre-filled with two cards",
  count(cmp, '<article class="route-card">') === 2, cmp);
check("default left is main",
  cmp.includes('<option value="0" selected>Euclid'), cmp);
check("default right is first independent_route (index 2)",
  cmp.includes('<option value="2" selected>Euler'), cmp);
check("right card is the independent route",
  cmp.includes("Right route") && cmp.includes("Euler's analytic proof"), cmp);
check("comparator honest intro",
  cmp.includes("only a route marked"), cmp);
cmp = D.renderRouteCompareHTML({ routes: [mainRoute, variantRoute] });
check("no independent route -> right defaults to index 1",
  cmp.includes('<option value="1" selected>Modern'), cmp);
check("option titles escaped",
  D.renderRouteCompareHTML({ routes: [mainRoute, evil] })
    .includes("&lt;script&gt;"), "option escape");

/* --- selection swap logic --- */
let s = D.nextRouteSelection({ left: 0, right: 2 }, "left", 2);
check("left picks right's route -> swap", s.left === 2 && s.right === 0,
  JSON.stringify(s));
s = D.nextRouteSelection({ left: 0, right: 2 }, "right", 0);
check("right picks left's route -> swap", s.left === 2 && s.right === 0,
  JSON.stringify(s));
s = D.nextRouteSelection({ left: 0, right: 2 }, "left", 1);
check("normal left pick", s.left === 1 && s.right === 2, JSON.stringify(s));
s = D.nextRouteSelection({ left: 0, right: 2 }, "right", 1);
check("normal right pick", s.left === 0 && s.right === 1, JSON.stringify(s));
s = D.nextRouteSelection({ left: 0, right: 2 }, "left", -1);
check("negative idx ignored", s.left === 0 && s.right === 2, JSON.stringify(s));
s = D.nextRouteSelection({ left: 0, right: 2 }, "left", 1.5);
check("fractional idx ignored", s.left === 0 && s.right === 2, JSON.stringify(s));
s = D.nextRouteSelection({ left: 0, right: 2 }, "left", "1");
check("string idx ignored", s.left === 0 && s.right === 2, JSON.stringify(s));
s = D.nextRouteSelection({ left: 0, right: 2 }, "middle", 1);
check("unknown side ignored", s.left === 0 && s.right === 2, JSON.stringify(s));
s = D.nextRouteSelection({ left: 0, right: 2 }, "left", 0);
check("re-picking own route is a no-op swap",
  s.left === 0 && s.right === 2, JSON.stringify(s));

/* --- journey / inspector / ancestry integration --- */
function fixtureP(routes) {
  return {
    id: "primes", mnId: "MN-THM-000001",
    title: "Infinitude of Primes — there are infinitely many",
    field: "Number theory", level: 2, strength: 75, depth: 5,
    gate: "ESTABLISHED", gateReason: "",
    statement: "<p>There are infinitely many primes.</p>",
    plain: "Primes never run out.", technique: "construction",
    techniqueBucket: "construction", mistakes: "N must be prime.",
    author: "Euclid", when: "c. 300 BCE", source: "Elements",
    layers: { L1: { status: "present", note: "n", parties: ["Euclid"] },
      L2: { status: "present", note: "n" },
      L3: { status: "present", note: "n" },
      L4: { status: "absent", note: "n" },
      L5: { status: "present", note: "n" },
      L6: { status: "present", note: "n", reviews: 0, challenges: 0 } },
    levels: {}, formal: null, formalAlt: [],
    compCheck: { status: "absent" },
    logical: [["Definition of prime", "concept", "d", "c-prime"]],
    historical: [], sources: [], buildsOn: [], usedBy: [],
    foundationalDepth: 1, vrfHistory: [], widget: null,
    aiDetail: { discovery: "d", formalisation: "f", verification: "v" },
    alternatives: [{ name: "Legacy alt", desc: "first step",
      ancestry: "A → B", evidenceNote: "dims" }],
    proofSteps: mainRoute.steps, routes: routes
  };
}
const p3 = fixtureP([mainRoute, altRoute, variantRoute]);
const jState = { level: 2, stepMode: false, revealed: 99 };
let j = D.journeyHTML(p3, jState);
check("journey gains comparator below body",
  j.includes('class="route-compare"') &&
  j.indexOf('class="journey-body"') < j.indexOf('class="route-compare"'),
  j.slice(0, 200));
j = D.journeyHTML(fixtureP([mainRoute]), jState);
check("single-route journey has no comparator",
  !j.includes("route-compare"), j.slice(0, 200));
let insp = D.inspectorHTML(p3,
  { tab: "proof", level: 2, stepMode: false, revealed: 99 });
check("inspector proof tab shows comparator",
  insp.includes('class="route-compare"'), insp.slice(0, 200));
check("inspector has knockout button",
  insp.includes('data-knockout="primes"') &&
  insp.includes("Simulate removal (what breaks?)"), insp.slice(-400));
let anc = D.ancestryHTML(p3);
check("ancestry has knockout next to pin",
  anc.includes('data-pin-path="primes"') &&
  anc.includes('data-knockout="primes"'), anc.slice(0, 400));

/* --- detail alt migration --- */
let alts = D.detailAltHTML(p3);
check("detail alts render route cards with full steps",
  alts.includes("Euler considered the sum 1/p.") &&
  alts.includes("Suppose finitely many primes."), alts.slice(0, 300));
check("detail alts exclude main route",
  !alts.includes("Euclid's construction"), alts.slice(0, 300));
check("detail alt cards carry literature badge",
  count(alts, "not separately formalised") === 2, alts);
const pLegacy = fixtureP(undefined);
alts = D.detailAltHTML(pLegacy);
check("legacy fallback renders alternatives cards",
  alts.includes('class="alt-card"') && alts.includes("Legacy alt"),
  alts.slice(0, 200));
alts = D.detailAltHTML(fixtureP([mainRoute]));
check("single-route detail alt honest empty note",
  alts.includes("No alternative proof is"), alts.slice(0, 200));
let det = D.detailHTML(p3, jState);
check("detail page includes comparator + alt cards",
  det.includes('class="route-compare"') &&
  det.includes("Euler considered the sum 1/p."), det.slice(0, 200));

/* --- wiring (fake DOM) --- */
function fakeSelect(side, value) {
  return {
    _side: side, value: String(value), _handler: null,
    getAttribute(k) { return k === "data-rc-select" ? this._side : null; },
    addEventListener(ev, fn) { if (ev === "change") this._handler = fn; }
  };
}
const grid = { innerHTML: "" };
const leftSel = fakeSelect("left", 0);
const rightSel = fakeSelect("right", 1);
const fakeContainer = {
  querySelectorAll(sel) {
    return sel === "[data-rc-select]" ? [leftSel, rightSel] : [];
  },
  querySelector(sel) { return sel === "[data-rc-grid]" ? grid : null; }
};
D.wireRouteCompare(fakeContainer, p3);
check("wire paints initial pair (main left, Euler right)",
  grid.innerHTML.includes("Euclid's construction") &&
  grid.innerHTML.includes("Euler's analytic proof"), grid.innerHTML.slice(0, 300));
rightSel.value = "0"; rightSel._handler();
check("picking left's route on right swaps sides",
  leftSel.value === "1" && rightSel.value === "0" &&
  grid.innerHTML.indexOf("Euler's analytic proof") <
    grid.innerHTML.indexOf("Euclid's construction"),
  leftSel.value + "/" + rightSel.value);
leftSel.value = "2"; leftSel._handler();
check("normal left change repaints",
  leftSel.value === "2" && rightSel.value === "0" &&
  grid.innerHTML.includes("Modern contradiction telling"),
  leftSel.value + "/" + rightSel.value);
D.wireRouteCompare(null, p3);
D.wireRouteCompare(fakeContainer, fixtureP([mainRoute]));
check("wire guards null container / single route", true, "");
check("knockout wiring guards setKnockout",
  fs.readFileSync(path.join(__dirname, "..", "..", "model",
    "detail_v20.js"), "utf8").includes('typeof MathnetGraph.setKnockout === "function"'));

/* --- real model integration (contract derivation) --- */
const model = JSON.parse(fs.readFileSync(path.join(__dirname,
  "..", "..", "model", "mathnet-model-v1.json"), "utf8"));
const contrib = {};
model.contributors.forEach(c => { contrib[c.id] = c.name; });
const fmlById = {};
model.formal_proofs.forEach(f => { fmlById[f.id] = f; });
const DIM_LABELS = {
  established_proof_in_literature: "Established literature proof",
  peer_reviewed_publication: "Peer-reviewed publication",
  formal_lean_verification: "Formal Lean verification",
  independent_reproduction: "Independent reproduction",
  ai_contribution: "AI contribution"
};
function deriveRoutes(tid) {
  const recs = model.proofs.filter(r => r.theorem_id === tid)
    .sort((a, b) => (a.route_class === "main" ? 0 : 1) -
      (b.route_class === "main" ? 0 : 1));
  return recs.map(r => {
    const f = fmlById[r.formalisation];
    return {
      proofId: r.id, title: r.title, routeClass: r.route_class,
      technique: r.technique,
      author: Array.isArray(r.author)
        ? r.author.map(a => contrib[a] || a).join(", ")
        : (r.author === "unknown" ? "Unknown" : r.author),
      date: r.date,
      verified: r.verification_status === "verified" && !!f &&
        f.verification_status === "verified",
      steps: r.proof, mistakes: r.mistakes || "",
      ancestry: r.ancestry_logical.map(a => a.title),
      formalId: r.formalisation || null,
      evidenceNote: Object.entries(r.evidence)
        .map(([k, v]) => DIM_LABELS[k] + ": " + v.value).join("; ")
    };
  });
}
const multi = model.theorems.filter(t =>
  model.proofs.filter(r => r.theorem_id === t.id).length >= 2);
check("23 theorems have >=2 routes (coordinator count)",
  multi.length === 23, String(multi.length));
check("61 total proof records", model.proofs.length === 61,
  String(model.proofs.length));
const primesRoutes = deriveRoutes("MN-THM-000001");
check("primes has 4 routes main-first",
  primesRoutes.length === 4 && primesRoutes[0].routeClass === "main",
  JSON.stringify(primesRoutes.map(r => r.routeClass)));
check("primes main verified, alts not",
  primesRoutes[0].verified === true &&
  primesRoutes.slice(1).every(r => r.verified === false),
  JSON.stringify(primesRoutes.map(r => r.verified)));
const primesCmp = D.renderRouteCompareHTML({ routes: primesRoutes });
check("primes comparator renders 2 cards",
  count(primesCmp, '<article class="route-card">') === 2, primesCmp.slice(0, 200));
check("primes comparator left card Lean verified",
  primesCmp.includes(">Lean verified<"), primesCmp.slice(0, 400));
check("primes comparator right card literature",
  primesCmp.includes("not separately formalised"), primesCmp.slice(0, 400));
let allOk = true, allDetail = "";
model.theorems.forEach(t => {
  const routes = deriveRoutes(t.id);
  const html = D.renderRouteCompareHTML({ routes });
  if (routes.length >= 2 && !html.includes("route-compare")) {
    allOk = false; allDetail = t.id + " missing comparator";
  }
  if (routes.length < 2 && html !== "") {
    allOk = false; allDetail = t.id + " unexpected comparator";
  }
  routes.forEach(r => {
    const c = D.renderRouteCardHTML(r);
    if (r.verified !== c.includes(">Lean verified<")) {
      allOk = false; allDetail = r.proofId + " badge mismatch";
    }
    if (count(c, "<li>") !== r.steps.length) {
      allOk = false; allDetail = r.proofId + " step count mismatch";
    }
  });
});
check("all 26 theorems: comparator + badge + step counts", allOk, allDetail);

console.log(`\n${pass} PASS, ${fail} FAIL`);
process.exit(fail ? 1 : 0);
