/* MATHNET deterministic graph-AI query engine v1 (Cycle 20).
 *
 * 100% deterministic: every answer is computed from the embedded
 * model records (PROOFS, EDGES, CONCEPTS, TARGET_QUEUE). There is
 * no text generation — answers are assembled from record fields
 * and carry the record ids they derive from (citations). A query
 * outside the catalogue gets the plain refusal:
 *   "Not in the current MATHNET graph — MATHNET speaks only from
 *    verified model records."
 *
 * Query catalogue (Gemini Cycle 20 audit Part 2(e)):
 *   1. Explain <theorem> at level <0-4>
 *   2. Shortest path from <A> to <B>
 *   3. Most foundational results
 *   4. Weakest evidence trails
 *   5. Highest-value missing theorems
 *   6. Zero-axiom / constructive proofs
 *   7. Natural-language search (tokenised + synonym table)
 *   8. Dependencies: "What does <theorem> depend on?" /
 *      "prerequisites of <theorem>" / "what is <theorem>
 *      built on" (Cycle 21: the Ask-box placeholder example
 *      previously fell through to search)
 *   9. Dependents: "What uses <theorem>?" / "what depends
 *      on <theorem>" / "dependents of <theorem>" /
 *      "which theorems depend on <theorem>" (Cycle 22:
 *      plural subjects + rely forms)
 *
 * Pure functions only — the generator wires the DOM. Node tests:
 * cycle20-work/test_query_engine.js.
 */
"use strict";

var REFUSAL = "Not in the current MATHNET graph — MATHNET speaks " +
  "only from verified model records.";

var CATALOGUE = [
  "Explain <theorem> at level <0–4>",
  "Shortest path from <theorem A> to <theorem B>",
  "What does <theorem> depend on?",
  "What uses <theorem>?",
  "What breaks if <theorem> is removed?",
  "Community-certified landmarks",
  "Most foundational results",
  "Weakest evidence trails",
  "Highest-value missing theorems",
  "Zero-axiom proofs",
  "Search: <words> (or just type words, e.g. \"diagonal\")"
];

/* Curated synonym phrases -> legacy theorem id. Deterministic and
 * finite: a phrase matches only if listed here or found in the
 * record text itself. */
var SYNONYMS = {
  "unique factorisation": "fta",
  "unique factorization": "fta",
  "prime building blocks": "fta",
  "prime fingerprint": "fta",
  "no largest prime": "primes",
  "infinitely many primes": "primes",
  "infinite primes": "primes",
  "diagonal": "cantor",
  "power set": "cantor",
  "irrational": "sqrt2",
  "square root of 2": "sqrt2",
  "square root of two": "sqrt2",
  "right angle": "pythagoras",
  "hypotenuse": "pythagoras",
  "angles in a triangle": "angle-sum",
  "triangle angles": "angle-sum",
  "geometric series": "geom-sum",
  "sum 1 to n": "sum",
  "first n numbers": "sum",
  "pigeonhole": "pigeonhole",
  "binomial": "binomial",
  "pascal": "binomial",
  "harmonic": "harmonic",
  "am-gm": "am-gm",
  "am gm": "am-gm",
  "arithmetic geometric mean": "am-gm",
  "intermediate value": "ivt",
  "bezout": "bezout",
  "bézout": "bezout",
  "euclid lemma": "euclid-lemma",
  "euclid's lemma": "euclid-lemma",
  "fermat little": "fermat",
  "fermat's little": "fermat",
  /* Cycle 24 Increment 3 (app-review Proposal 2): aliases
   * for the 18 Cycle 21-23 theorems, incl. unaccented forms
   * ("poincare", "bezout" above) and nicknames ("sandwich
   * theorem"). Longest-phrase matching in matchTheorem keeps
   * specific phrases ahead of generic ones. */
  "square root of p": "sqrt-p",
  "prime square root": "sqrt-p",
  "irrationality of √p": "sqrt-p",
  "wilson": "wilson",
  "wilson's theorem": "wilson",
  "chinese remainder": "crt",
  "crt": "crt",
  "euler totient": "euler",
  "totient": "euler",
  "rational root": "rational-root",
  "cauchy schwarz": "cauchy-schwarz",
  "cauchy-schwarz": "cauchy-schwarz",
  "well ordering": "well-ordering",
  "well-ordering": "well-ordering",
  "division algorithm": "division-algorithm",
  "euclidean division": "division-algorithm",
  "completeness": "completeness",
  "least upper bound": "completeness",
  "archimedean": "archimedean",
  "bolzano weierstrass": "bolzano-weierstrass",
  "bolzano-weierstrass": "bolzano-weierstrass",
  "rolle": "rolle",
  "mean value": "mvt",
  "mvt": "mvt",
  "squeeze": "squeeze",
  "sandwich theorem": "squeeze",
  "extreme value": "evt",
  "riemann": "riemann-hypothesis",
  "riemann hypothesis": "riemann-hypothesis",
  "quadratic reciprocity": "quadratic-reciprocity",
  "sum of two squares": "sum-two-squares",
  "four squares": "four-squares",
  "lagrange four square": "four-squares",
  "fermat's last theorem for n = 4": "flt-four",
  "fermat last theorem n = 4": "flt-four",
  "flt n = 4": "flt-four",
  "taylor": "taylor-remainder",
  "taylor remainder": "taylor-remainder",
  "exponential limit": "exp-limit",
  "heine cantor": "heine-cantor",
  "heine-cantor": "heine-cantor",
  "banach fixed point": "banach-fixed-point",
  "banach": "banach-fixed-point",
  "fermat last": "fermat-last-theorem",
  "fermat's last": "fermat-last-theorem",
  "flt": "fermat-last-theorem",
  "lagrange group": "lagrange-group",
  "fundamental theorem of algebra": "fundamental-theorem-of-algebra",
  "cayley hamilton": "cayley-hamilton",
  "cayley-hamilton": "cayley-hamilton",
  "rank nullity": "rank-nullity",
  "rank-nullity": "rank-nullity",
  "schroeder bernstein": "schroeder-bernstein",
  "schroeder-bernstein": "schroeder-bernstein",
  "schröder bernstein": "schroeder-bernstein",
  "schröder-bernstein": "schroeder-bernstein",
  "schroder–bernstein": "schroeder-bernstein",
  "thales": "thales-theorem",
  "weil": "weil-conjectures",
  "weil conjectures": "weil-conjectures",
  "deligne": "weil-conjectures",
  "poincare": "poincare-conjecture-3d",
  "poincaré": "poincare-conjecture-3d",
  "3-sphere": "poincare-conjecture-3d",
  /* Cycle 24 Increment 3 Batch A six. */
  "fundamental theorem of calculus": "fundamental-theorem-of-calculus",
  "ftc": "fundamental-theorem-of-calculus",
  "euler product": "euler-product",
  "euler's product": "euler-product",
  "basel": "basel-problem",
  "basel problem": "basel-problem",
  "prime reciprocals": "prime-reciprocals",
  "sum of prime reciprocals": "prime-reciprocals",
  "chebyshev": "chebyshev-bounds",
  "bertrand": "bertrand",
  "bertrand's postulate": "bertrand",
  /* Cycle 24 Increment 4: PNT + Dirichlet. */
  "prime number theorem": "prime-number-theorem",
  "pnt": "prime-number-theorem",
  "how many primes": "prime-number-theorem",
  "prime counting": "prime-number-theorem",
  "hadamard": "prime-number-theorem",
  "de la vallée poussin": "prime-number-theorem",
  "de la vallee poussin": "prime-number-theorem",
  "dirichlet": "dirichlet-theorem",
  "dirichlet's theorem": "dirichlet-theorem",
  "primes in arithmetic progressions": "dirichlet-theorem",
  "arithmetic progressions": "dirichlet-theorem",
  "primes in ap": "dirichlet-theorem",
  "pnt in ap": "dirichlet-theorem",
  /* v42 world-24 aliases (incl. unaccented forms). */
  "jensen": "jensen-inequality",
  "jensen's inequality": "jensen-inequality",
  "holder": "holder-inequality",
  "holder's inequality": "holder-inequality",
  "hölder": "holder-inequality",
  "minkowski": "minkowski-inequality",
  "bessel": "bessel-inequality",
  "spectral theorem": "spectral-theorem-hermitian",
  "hermitian": "spectral-theorem-hermitian",
  "hall's marriage": "halls-marriage-theorem",
  "halls marriage": "halls-marriage-theorem",
  "inclusion exclusion": "inclusion-exclusion",
  "inclusion-exclusion": "inclusion-exclusion",
  "mobius": "mobius-inversion",
  "möbius": "mobius-inversion",
  "mobius inversion": "mobius-inversion",
  "handshaking": "handshaking-lemma",
  "young's inequality": "youngs-inequality-products",
  "law of cosines": "law-of-cosines",
  "cosine rule": "law-of-cosines",
  "gauss's lemma": "gauss-lemma-primitive-product",
  "primitive polynomial": "gauss-lemma-primitive-product",
  "determinant multiplicativity": "determinant-multiplicativity",
  "det(mn)": "determinant-multiplicativity",
  "de moivre": "de-moivre-theorem",
  "bayes": "bayes-theorem",
  "bayes' theorem": "bayes-theorem",
  "markov": "markov-inequality",
  "chebyshev's inequality": "chebyshev-inequality",
  "variance bound": "chebyshev-inequality",
  "liouville": "liouville-theorem-complex",
  "eisenstein": "eisenstein-criterion",
  "eisenstein's criterion": "eisenstein-criterion",
  "vieta": "vieta-formulas",
  "orbit stabilizer": "orbit-stabilizer",
  "orbit-stabilizer": "orbit-stabilizer",
  "burnside": "burnside-lemma",
  "sylow": "sylow-first-existence",
  "abel summation": "abel-summation",
  "summation by parts": "abel-summation",
  /* v45 Core12 aliases. Specific phrases must outrank the
   * generic ones above ("banach", "irrational", "minkowski")
   * that also occur inside these theorems' full titles;
   * longest-phrase matching in matchTheorem does that. */
  "halting problem": "halting-problem-undecidability",
  "halting": "halting-problem-undecidability",
  "abel–ruffini": "abel-ruffini-criterion-one-direction",
  "abel-ruffini": "abel-ruffini-criterion-one-direction",
  "abel ruffini": "abel-ruffini-criterion-one-direction",
  "galois correspondence": "galois-correspondence",
  "fundamental theorem of galois theory": "galois-correspondence",
  "galois theory": "galois-correspondence",
  "central limit theorem": "central-limit-theorem-iid",
  "central limit": "central-limit-theorem-iid",
  "strong law of large numbers": "strong-law-of-large-numbers",
  "strong law": "strong-law-of-large-numbers",
  "hahn–banach": "hahn-banach-normed-extension",
  "hahn-banach": "hahn-banach-normed-extension",
  "hahn banach": "hahn-banach-normed-extension",
  "stone–weierstrass": "stone-weierstrass-real",
  "stone-weierstrass": "stone-weierstrass-real",
  "stone weierstrass": "stone-weierstrass-real",
  "tychonoff's theorem": "tychonoff-product-compactness",
  "tychonoff": "tychonoff-product-compactness",
  "holomorphic ⇒ analytic": "holomorphic-implies-analytic",
  "holomorphic implies analytic": "holomorphic-implies-analytic",
  "holomorphic": "holomorphic-implies-analytic",
  "stirling's formula": "stirling-formula",
  "stirling": "stirling-formula",
  "irrationality of π": "irrationality-of-pi",
  "irrationality of pi": "irrationality-of-pi",
  "minkowski's convex body": "minkowski-convex-body",
  "minkowski convex body": "minkowski-convex-body",
  "convex body theorem": "minkowski-convex-body"
};

function norm(s) {
  return String(s == null ? "" : s).toLowerCase()
    .replace(/[‘’]/g, "'").replace(/\s+/g, " ").trim();
}

function tokens(s) {
  return norm(s).split(/[^a-z0-9à-ÿ√]+/).filter(function (t) {
    return t.length > 1;
  });
}

function byId(data, id) {
  for (var i = 0; i < data.proofs.length; i++)
    if (data.proofs[i].id === id) return data.proofs[i];
  return null;
}

/* Match a free-text fragment to a theorem: exact legacy id,
 * MN id, synonym phrase, or title containment. Returns the proof
 * record or null. Deterministic: longest match wins, ties break
 * by model order. */
function matchTheorem(data, frag) {
  var f = norm(frag);
  if (!f) return null;
  var i, p;
  for (i = 0; i < data.proofs.length; i++) {
    p = data.proofs[i];
    if (f === p.id || f === norm(p.mnId)) return p;
  }
  /* Longest match wins across BOTH synonym phrases and full
   * titles: a generic synonym occurring inside another
   * theorem's title ("banach" in the Strong Law's
   * "Banach-valued form", "irrational" in "Irrationality of
   * π", "minkowski" in "Minkowski's Convex Body Theorem")
   * must not hijack a query that carries that full title.
   * Ties keep the curated synonym. */
  var best = null, bestLen = -1;
  Object.keys(SYNONYMS).forEach(function (phrase) {
    if (f.indexOf(phrase) !== -1 && phrase.length > bestLen) {
      var hit = byId(data, SYNONYMS[phrase]);
      if (hit) { best = hit; bestLen = phrase.length; }
    }
  });
  for (i = 0; i < data.proofs.length; i++) {
    p = data.proofs[i];
    var title = norm(p.title.split(" — ")[0]);
    if (f.indexOf(title) !== -1 && title.length > bestLen) {
      best = p; bestLen = title.length;
    }
  }
  if (best) return best;
  /* token overlap fallback: all title tokens present in fragment */
  for (i = 0; i < data.proofs.length; i++) {
    p = data.proofs[i];
    var tt = tokens(p.title.split(" — ")[0]);
    var ft = tokens(f);
    var all = tt.every(function (t) { return ft.indexOf(t) !== -1; });
    if (all && tt.length > 0) return p;
  }
  return null;
}

/* Adjacency from EDGES. Edge direction: from = dependent,
 * to = prerequisite (model convention). prereqsOf walks
 * from->to; dependentsOf walks to->from. */
function adjacency(data) {
  var _qidx = (typeof window !== "undefined" && window.MATHNET_INDEX) ? window.MATHNET_INDEX : null;
  if (_qidx && typeof EDGES !== "undefined" && data && data.edges === EDGES && _qidx.adjOut && _qidx.adjIn){
    var _edgeByPair = {};
    data.edges.forEach(function (e) { _edgeByPair[e.from + ">" + e.to] = e; });
    return { prereqs: _qidx.adjOut, dependents: _qidx.adjIn, edgeByPair: _edgeByPair };
  }
  var prereqs = {}, dependents = {}, edgeByPair = {};
  data.proofs.forEach(function (p) {
    prereqs[p.id] = []; dependents[p.id] = [];
  });
  data.concepts.forEach(function (c) {
    prereqs[c.id] = []; dependents[c.id] = [];
  });
  data.edges.forEach(function (e) {
    if (prereqs[e.from] && prereqs[e.from].indexOf(e.to) === -1) prereqs[e.from].push(e.to);
    if (dependents[e.to] && dependents[e.to].indexOf(e.from) === -1) dependents[e.to].push(e.from);
    edgeByPair[e.from + ">" + e.to] = e;
  });
  Object.keys(prereqs).forEach(function (k) { prereqs[k].sort(); dependents[k].sort(); });
  return { prereqs: prereqs, dependents: dependents,
           edgeByPair: edgeByPair };
}

function bfsPath(adj, start, goal, neighbours) {
  if (start === goal) return [start];
  var prev = {}, seen = {}, queue = [start];
  seen[start] = true;
  while (queue.length) {
    var cur = queue.shift();
    var ns = (neighbours[cur] || []).slice().sort();
    for (var i = 0; i < ns.length; i++) {
      var n = ns[i];
      if (seen[n]) continue;
      seen[n] = true; prev[n] = cur;
      if (n === goal) {
        var path = [goal], c = goal;
        while (prev[c]) { c = prev[c]; path.unshift(c); }
        return path;
      }
      queue.push(n);
    }
  }
  return null;
}

function closure(adj, start, neighbours) {
  var seen = {}, out = [], queue = (neighbours[start] || []).slice();
  queue.forEach(function (n) { seen[n] = true; });
  while (queue.length) {
    var cur = queue.shift();
    out.push(cur);
    (neighbours[cur] || []).forEach(function (n) {
      if (!seen[n]) { seen[n] = true; queue.push(n); }
    });
  }
  return out;
}

function nodeTitle(data, id) {
  var p = byId(data, id);
  if (p) return p.title.split(" — ")[0];
  for (var i = 0; i < data.concepts.length; i++)
    if (data.concepts[i].id === id) return data.concepts[i].label;
  return id;
}

function nodeCitation(data, id) {
  var p = byId(data, id);
  return p ? p.mnId : id;
}

/* --- Query 1: Explain <theorem> at level k --- */
function qExplain(data, frag, level) {
  var p = matchTheorem(data, frag);
  if (!p) return null;
  var lv = (p.levels || {})[String(level)];
  var lines = [], citations = [p.mnId];
  if (!lv) {
    lines.push("Level " + level + " is not yet authored for " +
      p.title.split(" — ")[0] + ". Showing the plain-English " +
      "summary and the recorded proof instead.");
    lines.push(p.plain);
    (p.proofSteps || []).forEach(function (s, i) {
      lines.push("Step " + (i + 1) + ": " + stripTags(s));
    });
    return { kind: "explain", title: p.title.split(" — ")[0] +
      " — level " + level + " (not yet authored)",
      lines: lines, links: [{ id: p.id, label: "Open proof page" }],
      citations: citations };
  }
  (lv.objectives || []).forEach(function (o) {
    lines.push("Objective: " + o);
  });
  (lv.steps || []).forEach(function (s, i) {
    lines.push((i + 1) + ". " + s.title + " — " + stripTags(s.body));
    if (s.why) lines.push("   Why: " + stripTags(s.why));
  });
  if (lv.misconceptions)
    lines.push("Common misconception: " + stripTags(lv.misconceptions));
  return { kind: "explain",
    title: p.title.split(" — ")[0] + " — Level " + level,
    lines: lines, links: [{ id: p.id, label: "Open proof page" }],
    citations: citations };
}

function stripTags(s) {
  return String(s == null ? "" : s).replace(/<[^>]+>/g, "");
}

/* --- Query 2: Shortest path from A to B --- */
function qPath(data, fragA, fragB) {
  var a = matchTheorem(data, fragA), b = matchTheorem(data, fragB);
  if (!a || !b) return null;
  var adj = adjacency(data);
  var lines = [], citations = [a.mnId, b.mnId];
  function describe(path, label, directed) {
    var parts = [];
    for (var i = 0; i < path.length; i++) {
      parts.push(nodeTitle(data, path[i]));
      if (i < path.length - 1) {
        var e = directed
          ? adj.edgeByPair[path[i] + ">" + path[i + 1]]
          : (adj.edgeByPair[path[i] + ">" + path[i + 1]] ||
             adj.edgeByPair[path[i + 1] + ">" + path[i]]);
        if (e) {
          parts.push("—[" + (e.label || e.relationship || e.rel) + "]→");
          if (e.depId) citations.push(e.depId);
        } else parts.push("—");
      }
    }
    lines.push(label + " (" + (path.length - 1) + " step" +
      (path.length - 1 === 1 ? "" : "s") + "): " + parts.join(" "));
  }
  var directed = bfsPath(adj, a.id, b.id, adj.prereqs);
  if (directed) {
    describe(directed, "Dependency path (each step is a recorded " +
      "prerequisite edge)", true);
  } else {
    var und = {};
    Object.keys(adj.prereqs).forEach(function (k) {
      und[k] = (adj.prereqs[k] || []).concat(adj.dependents[k] || []);
    });
    var upath = bfsPath(adj, a.id, b.id, und);
    if (upath) {
      lines.push("No directed dependency path from " +
        a.title.split(" — ")[0] + " down to " +
        b.title.split(" — ")[0] + " exists in the current model.");
      describe(upath, "Shortest connection ignoring direction",
        false);
    } else {
      lines.push("No dependency path connects " +
        a.title.split(" — ")[0] + " and " +
        b.title.split(" — ")[0] + " in the current model.");
    }
  }
  return { kind: "path",
    title: "Path: " + a.title.split(" — ")[0] + " → " +
      b.title.split(" — ")[0],
    lines: lines,
    links: [{ id: a.id, label: a.title.split(" — ")[0] },
            { id: b.id, label: b.title.split(" — ")[0] }],
    citations: citations };
}

/* Match a fragment to any graph node: theorem first (legacy id,
 * MN id, synonym, title), then concept (id or label
 * containment). Returns {kind, id, title} or null. */
function matchNode(data, frag) {
  var p = matchTheorem(data, frag);
  if (p) return { kind: "theorem", id: p.id,
    title: p.title.split(" — ")[0], proof: p };
  var f = norm(frag);
  if (!f) return null;
  var best = null, bestLen = -1;
  (data.concepts || []).forEach(function (c) {
    var lab = norm(c.label || "");
    if (f === c.id) { best = c; bestLen = 1e9; return; }
    if (lab && f.indexOf(lab) !== -1 && lab.length > bestLen) {
      best = c; bestLen = lab.length;
    }
  });
  if (!best) return null;
  return { kind: "concept", id: best.id,
    title: best.label || best.id, proof: null };
}

function edgeWord(e) {
  return (e && (e.label || e.relationship || e.rel)) || "depends on";
}

/* --- Query 8: What does <node> depend on? (prerequisites) --- */
function qDeps(data, frag) {
  var node = matchNode(data, frag);
  if (!node) return null;
  var adj = adjacency(data);
  var direct = (adj.prereqs[node.id] || []).slice().sort();
  var citations = [nodeCitation(data, node.id)];
  var lines = [], links = [];
  if (node.proof)
    links.push({ id: node.id, label: "Open proof page" });
  if (!direct.length) {
    lines.push(node.title + " has no recorded prerequisites in " +
      "the current model — it rests on nothing else in the graph.");
  } else {
    lines.push(node.title + " depends directly on " +
      direct.length + " recorded prerequisite" +
      (direct.length === 1 ? "" : "s") + ":");
    direct.forEach(function (id) {
      var e = adj.edgeByPair[node.id + ">" + id];
      if (e && e.depId) citations.push(e.depId);
      citations.push(nodeCitation(data, id));
      lines.push("• " + nodeTitle(data, id) + " (" +
        nodeCitation(data, id) + ") — " + edgeWord(e) + ".");
      if (byId(data, id))
        links.push({ id: id, label: nodeTitle(data, id) });
    });
    var cone = closure(adj, node.id, adj.prereqs)
      .filter(function (id) { return direct.indexOf(id) === -1; });
    if (cone.length) {
      lines.push("Further down the chain it also rests on: " +
        cone.map(function (id) { return nodeTitle(data, id); })
          .join(", ") + ".");
      cone.forEach(function (id) {
        citations.push(nodeCitation(data, id));
      });
    }
  }
  return { kind: "dependencies",
    title: "What " + node.title + " depends on",
    lines: lines, links: links, citations: citations };
}

/* --- Query 9: What uses <node>? (dependents) --- */
function qDependents(data, frag) {
  var node = matchNode(data, frag);
  if (!node) return null;
  var adj = adjacency(data);
  var direct = (adj.dependents[node.id] || []).slice().sort();
  var citations = [nodeCitation(data, node.id)];
  var lines = [], links = [];
  if (node.proof)
    links.push({ id: node.id, label: "Open proof page" });
  if (!direct.length) {
    lines.push("Nothing in the current model is recorded as " +
      "depending on " + node.title + " yet.");
  } else {
    lines.push(direct.length + " result" +
      (direct.length === 1 ? "" : "s") + " depend" +
      (direct.length === 1 ? "s" : "") + " directly on " +
      node.title + ":");
    direct.forEach(function (id) {
      var e = adj.edgeByPair[id + ">" + node.id];
      if (e && e.depId) citations.push(e.depId);
      citations.push(nodeCitation(data, id));
      lines.push("• " + nodeTitle(data, id) + " (" +
        nodeCitation(data, id) + ") — " + edgeWord(e) + ".");
      if (byId(data, id))
        links.push({ id: id, label: nodeTitle(data, id) });
    });
    var cone = closure(adj, node.id, adj.dependents)
      .filter(function (id) { return direct.indexOf(id) === -1; });
    if (cone.length) {
      lines.push("Through those, it also supports: " +
        cone.map(function (id) { return nodeTitle(data, id); })
          .join(", ") + ".");
      cone.forEach(function (id) {
        citations.push(nodeCitation(data, id));
      });
    }
  }
  return { kind: "dependents",
    title: "What uses " + node.title,
    lines: lines, links: links, citations: citations };
}

/* --- Query 3: Most foundational results --- */
function qFoundational(data) {
  var adj = adjacency(data);
  var rows = data.proofs.map(function (p) {
    var deps = closure(adj, p.id, adj.dependents)
      .filter(function (id) { return !!byId(data, id); });
    return { p: p, n: deps.length, deps: deps };
  }).sort(function (x, y) {
    return y.n - x.n || (x.p.id < y.p.id ? -1 : 1);
  });
  var lines = rows.filter(function (r) { return r.n > 0; })
    .map(function (r) {
      return r.p.title.split(" — ")[0] + " — " + r.n +
        " theorem(s) rest on it (transitively): " +
        r.deps.map(function (id) { return nodeTitle(data, id); })
          .join(", ") + ".";
    });
  if (!lines.length)
    lines.push("No theorem in the current model has recorded " +
      "dependents yet.");
  return { kind: "foundational", title: "Most foundational results",
    lines: lines,
    links: rows.filter(function (r) { return r.n > 0; })
      .map(function (r) {
        return { id: r.p.id, label: r.p.title.split(" — ")[0] };
      }),
    citations: rows.map(function (r) { return r.p.mnId; }) };
}

/* --- Query 4: Weakest evidence trails --- */
var LAYER_NAMES = {
  L1: "L1 classical/literature proof",
  L2: "L2 structured modern proof",
  L3: "L3 Lean formal verification",
  L4: "L4 independent re-verification",
  L5: "L5 computational instance checks",
  L6: "L6 community challenge log"
};

function qWeakest(data) {
  var rows = data.proofs.map(function (p) {
    var missing = [];
    ["L1", "L2", "L3", "L4", "L5", "L6"].forEach(function (k) {
      var raw = (p.layers || {})[k];
      var st = raw && typeof raw === "object" ? raw.status : raw;
      if (st === "absent") missing.push(LAYER_NAMES[k]);
      else if (st === "not_applicable")
        missing.push(LAYER_NAMES[k] + " (not applicable)");
    });
    return { p: p, missing: missing };
  }).sort(function (x, y) {
    return (x.p.strength - y.p.strength) ||
      (x.p.depth - y.p.depth) ||
      (x.p.id < y.p.id ? -1 : 1);
  });
  var lines = rows.map(function (r) {
    return r.p.title.split(" — ")[0] + " — Evidence Strength " +
      r.p.strength + "/100, Layer Depth " + r.p.depth + "/6. " +
      (r.missing.length
        ? "Missing: " + r.missing.join(", ") + "."
        : "No missing layers.");
  });
  return { kind: "weakest", title: "Weakest evidence trails",
    lines: lines,
    links: rows.map(function (r) {
      return { id: r.p.id, label: r.p.title.split(" — ")[0] };
    }),
    citations: rows.map(function (r) { return r.p.mnId; }) };
}

/* --- Query 5: Highest-value missing theorems --- */
function qMissing(data) {
  var q = (data.targetQueue || []).slice();
  var lines = q.map(function (item, i) {
    var unlocks = item.unlocksText || "";
    if (!unlocks && item.unlocks) {
      if (typeof item.unlocks === "string") unlocks = item.unlocks;
      else {
        var parts = [];
        if (item.unlocks.paths && item.unlocks.paths.length)
          parts.push(item.unlocks.paths.join("; "));
        if (item.unlocks.edges) parts.push(item.unlocks.edges);
        unlocks = parts.join(" — ");
      }
    }
    return (item.rank || (i + 1)) + ". " + item.title + " — " +
      item.statement + " Unlocks: " + unlocks;
  });
  if (!lines.length)
    lines.push("The target queue is empty.");
  lines.push("These are curation targets, not admitted results: " +
    "each must still pass the full admission bar (two independent " +
    "sources + Lean verification) before it can appear in the " +
    "Established collection.");
  return { kind: "missing", title: "Highest-value missing theorems",
    lines: lines, links: [],
    citations: q.map(function (item, i) {
      return "target queue #" + (item.rank || (i + 1));
    }) };
}

/* --- Query 6: Zero-axiom proofs --- */
function qZeroAxiom(data) {
  var hits = data.proofs.filter(function (p) {
    return p.formal && Array.isArray(p.formal.axioms) &&
      p.formal.axioms.length === 0;
  });
  var lines = hits.map(function (p) {
    return p.title.split(" — ")[0] + " — " + p.formal.declaration +
      " depends on no axioms at all (constructive).";
  });
  if (!lines.length)
    lines.push("No theorem in the current model has a zero-axiom " +
      "formal proof.");
  return { kind: "zero-axiom", title: "Zero-axiom (constructive) proofs",
    lines: lines,
    links: hits.map(function (p) {
      return { id: p.id, label: p.title.split(" — ")[0] };
    }),
    citations: hits.map(function (p) { return p.mnId; }) };
}

/* --- Query 7: Natural-language search --- */
function searchFields(p) {
  return [
    ["title", p.title],
    ["plain", p.plain],
    ["statement", p.statement],
    ["technique", p.technique],
    ["author", p.author],
    ["field", p.field],
    ["declaration", p.formal ? p.formal.declaration : ""]
  ];
}

var STOPWORDS = { what: 1, is: 1, the: 1, in: 1, of: 1, to: 1,
  a: 1, an: 1, how: 1, does: 1, do: 1, are: 1, can: 1, you: 1,
  me: 1, about: 1, for: 1, on: 1, and: 1, or: 1, by: 1,
  with: 1, from: 1, it: 1, its: 1, this: 1, that: 1 };

function qSearch(data, frag) {
  var f = norm(frag);
  var direct = matchTheorem(data, frag);
  var ftoks = tokens(frag).filter(function (t) {
    return !STOPWORDS[t];
  });
  if (!ftoks.length && !direct) return null;
  var FIELD_W = { title: 5, technique: 4, field: 3,
    declaration: 3, author: 3, statement: 1, plain: 1 };
  var scored = data.proofs.map(function (p) {
    var score = 0, matched = [];
    if (direct && direct.id === p.id) score += 100;
    Object.keys(SYNONYMS).forEach(function (phrase) {
      if (SYNONYMS[phrase] === p.id && f.indexOf(phrase) !== -1) {
        score += 50; matched.push("synonym \"" + phrase + "\"");
      }
    });
    searchFields(p).forEach(function (pair) {
      var words = tokens(pair[1]);
      var wordSet = {};
      words.forEach(function (w) { wordSet[w] = 1; });
      ftoks.forEach(function (t) {
        var hit = !!wordSet[t] || (t.length >= 4 && words.some(
          function (w) { return w.indexOf(t) === 0; }));
        if (hit) {
          score += FIELD_W[pair[0]] || 1;
          if (matched.indexOf(pair[0]) === -1) matched.push(pair[0]);
        }
      });
    });
    return { p: p, score: score, matched: matched };
  }).filter(function (r) { return r.score >= 3; })
    .sort(function (x, y) {
      return y.score - x.score || (x.p.id < y.p.id ? -1 : 1);
    });
  if (!scored.length) return null;
  var lines = scored.map(function (r) {
    return r.p.title.split(" — ")[0] + " (" + r.p.mnId + ") — " +
      "matched: " + r.matched.join(", ") + ". " + r.p.plain;
  });
  return { kind: "search", title: "Search results",
    lines: lines,
    links: scored.map(function (r) {
      return { id: r.p.id, label: r.p.title.split(" — ")[0] };
    }),
    citations: scored.map(function (r) { return r.p.mnId; }) };
}

/* --- Graph search matcher (Cycle 21) ---
 * Ranked live-search over every graph node: theorems match on
 * title / statement / plain text / technique / author (people)
 * / field / MN id / legacy id / synonym phrases; concepts match
 * on label / sub / definition. Returns [{id, kind, score,
 * matched}] sorted by score desc, theorems before concepts on
 * ties, then id asc — fully deterministic. An empty or
 * stopword-only query returns []. The graph wiring filters to
 * these ids live and selects [0] on Enter. */
function searchTheorems(data, raw) {
  var f = norm(raw);
  if (!f) return [];
  var ftoks = tokens(raw).filter(function (t) {
    return !STOPWORDS[t];
  });
  if (!ftoks.length) return [];
  var direct = matchTheorem(data, raw);
  function scoreFields(fields, weights) {
    var score = 0, matched = [];
    fields.forEach(function (pair) {
      var words = tokens(pair[1]);
      var wordSet = {};
      words.forEach(function (w) { wordSet[w] = 1; });
      ftoks.forEach(function (t) {
        var hit = !!wordSet[t] || (t.length >= 4 && words.some(
          function (w) { return w.indexOf(t) === 0; }));
        if (hit) {
          score += weights[pair[0]] || 1;
          if (matched.indexOf(pair[0]) === -1)
            matched.push(pair[0]);
        }
      });
    });
    return { score: score, matched: matched };
  }
  var out = [];
  data.proofs.forEach(function (p) {
    var r = scoreFields(searchFields(p),
      { title: 5, technique: 4, field: 3, declaration: 3,
        author: 3, statement: 1, plain: 1 });
    var score = r.score, matched = r.matched;
    if (direct && direct.id === p.id) score += 100;
    if (f === p.id || f === norm(p.mnId)) score += 100;
    Object.keys(SYNONYMS).forEach(function (phrase) {
      if (SYNONYMS[phrase] === p.id && f.indexOf(phrase) !== -1) {
        score += 50;
        if (matched.indexOf("synonym") === -1)
          matched.push("synonym");
      }
    });
    if (score >= 3)
      out.push({ id: p.id, kind: "theorem", score: score,
        matched: matched });
  });
  (data.concepts || []).forEach(function (c) {
    var r = scoreFields(
      [["label", c.label], ["sub", c.sub],
       ["definition", c.definition]],
      { label: 5, sub: 3, definition: 1 });
    var score = r.score;
    if (f === c.id) score += 100;
    if (score >= 3)
      out.push({ id: c.id, kind: "concept", score: score,
        matched: r.matched });
  });
  out.sort(function (x, y) {
    return y.score - x.score ||
      (x.kind === y.kind ? 0 : x.kind === "theorem" ? -1 : 1) ||
      (x.id < y.id ? -1 : x.id > y.id ? 1 : 0);
  });
  return out;
}

/* --- First visible search hit (Cycle 22) ---
 * Enter in the graph search box focuses the best hit that
 * is actually visible under the current filters + search,
 * never a filtered-out node. Pure: hits are searchTheorems
 * results ({id, ...}); visibleIds may be an id->true map
 * (the graph_wiring set), a Set, or an array of ids. A
 * null/undefined visibleIds means "no restriction
 * recorded" and counts every hit as visible (mirrors
 * graph_v2's focusHighlight null convention). Returns the
 * hit object, or null when there is no visible hit. */
function firstVisibleHit(hits, visibleIds) {
  if (!hits || !hits.length) return null;
  function isVisible(id) {
    if (visibleIds == null) return true;
    if (typeof visibleIds.has === "function")
      return visibleIds.has(id);
    if (Array.isArray(visibleIds))
      return visibleIds.indexOf(id) !== -1;
    return !!visibleIds[id];
  }
  for (var i = 0; i < hits.length; i++) {
    var hit = hits[i];
    var id = hit && typeof hit === "object" ? hit.id : hit;
    if (id != null && isVisible(id)) return hit;
  }
  return null;
}

/* --- Dispatcher --- */
/* --- Query 10 (Cycle 24 Inc 3): community-certified landmarks ---
 * Lists the theorems whose Lean verification is community
 * certification rather than MATHNET's local pipeline, with
 * the not-type-checked-locally and no-human-reading boundary
 * stated verbatim. Derived from the embedded formal basis,
 * so the list can never drift from the records. */
function qLandmarks(data) {
  var hits = data.proofs.filter(function (p) {
    return p.formal && p.formal.basis === "community_certification";
  });
  var lines = [], citations = [], links = [];
  if (!hits.length) {
    lines.push("No community-certified landmarks are currently " +
      "in the model: every formal proof is type-checked by " +
      "MATHNET's local pipeline.");
    return { kind: "landmarks",
      title: "Community-certified landmarks",
      lines: lines, links: links, citations: citations };
  }
  lines.push(hits.length + " landmark" +
    (hits.length === 1 ? " is" : "s are") +
    " community-certified — verified externally by " +
    "independent multi-kernel replays and statement " +
    "comparators, not type-checked locally by MATHNET's " +
    "pipeline:");
  hits.forEach(function (p) {
    lines.push("• " + p.title.split(" — ")[0] + " (" + p.mnId +
      ", strength " + p.strength + "/100, depth " + p.depth +
      "/6)");
    citations.push(p.mnId);
    links.push({ id: p.id, label: p.title.split(" — ")[0] });
  });
  lines.push("Machine re-verification is not a human reading: " +
    "no human has read these formalisations end-to-end for " +
    "MATHNET, and independent human reviews in L6 remain 0 — " +
    "which is why the collection is never labelled " +
    "“human checked”. Each landmark's Formal tab links the " +
    "external proof repository and names the certifying " +
    "parties and kernels.");
  return { kind: "landmarks",
    title: "Community-certified landmarks",
    lines: lines, links: links, citations: citations };
}

/* --- Query 11 (Cycle 24 Inc 3): knockout blast radius ---
 * "What breaks if X is removed?" — the Ask-box face of the
 * graph's knockout simulator. Transitive dependents over the
 * recorded edges (closure over adj.dependents); only
 * theorems count as affected, exactly as blastRadius counts
 * them, so the two surfaces can never disagree. */
function qKnockout(data, frag) {
  var node = matchNode(data, frag);
  if (!node) return null;
  var adj = adjacency(data);
  var affected = closure(adj, node.id, adj.dependents)
    .filter(function (id) { return !!byId(data, id); });
  var directSet = {};
  (adj.dependents[node.id] || []).forEach(function (id) {
    if (byId(data, id)) directSet[id] = true;
  });
  var direct = affected.filter(function (id) {
    return !!directSet[id];
  }).sort();
  var indirect = affected.filter(function (id) {
    return !directSet[id];
  }).sort();
  var citations = [nodeCitation(data, node.id)];
  affected.forEach(function (id) {
    citations.push(nodeCitation(data, id));
  });
  var lines = [], links = [];
  if (node.proof)
    links.push({ id: node.id, label: "Open proof page" });
  var name = nodeTitle(data, node.id);
  if (!affected.length) {
    lines.push("In MATHNET's recorded proofs, no theorem " +
      "rests on " + name + ": removing it breaks no recorded " +
      "proof chain.");
  } else {
    lines.push("In MATHNET's recorded proofs, " +
      affected.length + " theorem" +
      (affected.length === 1 ? " rests" : "s rest") + " on " +
      name + " (" + direct.length + " directly, " +
      indirect.length + " through chains). Removing it " +
      "would break those recorded routes:");
    direct.forEach(function (id) {
      lines.push("• " + nodeTitle(data, id) + " (direct)");
      links.push({ id: id, label: nodeTitle(data, id) });
    });
    indirect.forEach(function (id) {
      lines.push("• " + nodeTitle(data, id) + " (through a chain)");
      links.push({ id: id, label: nodeTitle(data, id) });
    });
  }
  lines.push("This is about MATHNET's recorded proof chains, " +
    "never about the theorems' truth. Independent proof " +
    "routes outside the recorded chain may still exist.");
  return { kind: "knockout",
    title: "What breaks if " + name + " is removed?",
    lines: lines, links: links, citations: citations,
    affectedCount: affected.length,
    directCount: direct.length,
    indirectCount: indirect.length };
}

/* v45a: only the explain forms reach qExplain, the sole
   lazy-field reader (levels/proofSteps). Kept beside the
   dispatch below so the gate cannot drift from it. */
function queryNeedsEstablishedDetail(raw) {
  return /^explain /.test(norm(raw).replace(/[?.!]+$/, ""));
}

function answerQuery(data, raw) {
  /* Trailing sentence punctuation is not part of any catalogue
   * form: "…depend on?" must dispatch like "…depend on". */
  var q = norm(raw).replace(/[?.!]+$/, "");
  var m;
  if (!q) return refusal();
  if ((m = /^explain (.+?) at level ([0-4])$/.exec(q)) ||
      (m = /^explain (.+?) level ([0-4])$/.exec(q))) {
    return qExplain(data, m[1], parseInt(m[2], 10)) || refusal();
  }
  if ((m = /^(?:shortest )?path from (.+?) to (.+)$/.exec(q)) ||
      (m = /^how (?:is|are) (.+?) (?:connected|related) to (.+)$/
        .exec(q))) {
    return qPath(data, m[1], m[2]) || refusal();
  }
  /* Dependencies (Cycle 21): prerequisites of X. Checked before
   * the dependents forms and before search, so the Ask-box
   * placeholder example returns a dependency answer. */
  if ((m = /^what does (.+?) (?:depend|rely) on$/.exec(q)) ||
      (m = /^on what does (.+?) depend$/.exec(q)) ||
      (m = /^what (.+?) depends on$/.exec(q)) ||
      (m = /^what is (.+?) (?:built|based|founded) on$/.exec(q)) ||
      (m = /^(?:what are )?(?:the )?prerequisites (?:of|for) (.+)$/
        .exec(q)) ||
      (m = /^(?:the )?dependencies of (.+)$/.exec(q)) ||
      (m = /^what does (.+?) need$/.exec(q))) {
    return qDeps(data, m[1]) || refusal();
  }
  /* Dependents: what uses / rests on X. Cycle 22: plural
   * subjects take the base verb ("which theorems depend
   * on X", "what results use X") and rely forms count too.
   * The dependencies branch above runs first and has a
   * different shape ("what does X depend on"), so these
   * forms cannot shadow it. */
  if ((m = /^(?:what|which) (?:theorems |results )?(?:depend(?:s)?|rely|relies) on (.+)$/
        .exec(q)) ||
      (m = /^(?:what|which) (?:theorems |results )?(?:use|uses) (.+)$/
        .exec(q)) ||
      (m = /^what (?:is built|rests) on (.+)$/.exec(q)) ||
      (m = /^(?:the )?dependents of (.+)$/.exec(q))) {
    return qDependents(data, m[1]) || refusal();
  }
  /* Knockout (Cycle 24 Inc 3): blast radius of removing a
   * node from the recorded graph. */
  if ((m = /^what (?:breaks|loses support) if (.+?)(?: is removed)?$/
        .exec(q)) ||
      (m = /^what happens if (.+?) is removed$/.exec(q)) ||
      (m = /^knockout (.+)$/.exec(q))) {
    return qKnockout(data, m[1]) || refusal();
  }
  /* Community-certified landmarks (Cycle 24 Inc 3). */
  if (/community[ -]certified|landmarks/.test(q))
    return qLandmarks(data);
  if (/most foundational|foundational results|most depended/.test(q))
    return qFoundational(data);
  if (/weakest|missing layers|evidence trails/.test(q))
    return qWeakest(data);
  if (/missing theorems|highest.value|what.*add next|target queue/
      .test(q))
    return qMissing(data);
  if (/zero.axiom|constructive|no axioms/.test(q))
    return qZeroAxiom(data);
  if ((m = /^search[: ]+(.+)$/.exec(q)))
    return qSearch(data, m[1]) || refusal();
  /* bare words: try explain-at-level-1 phrasing, then search */
  if ((m = /^explain (.+)$/.exec(q)))
    return qExplain(data, m[1], 1) || qSearch(data, m[1]) ||
      refusal();
  return qSearch(data, q) || refusal();
}

function refusal() {
  return { kind: "refusal", title: "Ask MATHNET",
    lines: [REFUSAL, "Try one of these:"].concat(
      CATALOGUE.map(function (c) { return "• " + c; })),
    links: [], citations: [] };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = {
    answerQuery: answerQuery, matchTheorem: matchTheorem,
    adjacency: adjacency, bfsPath: bfsPath, closure: closure,
    qExplain: qExplain, queryNeedsEstablishedDetail: queryNeedsEstablishedDetail,
    qPath: qPath, qFoundational: qFoundational,
    qWeakest: qWeakest, qMissing: qMissing,
    qZeroAxiom: qZeroAxiom, qSearch: qSearch,
    qDeps: qDeps, qDependents: qDependents,
    qLandmarks: qLandmarks, qKnockout: qKnockout,
    matchNode: matchNode, searchTheorems: searchTheorems,
    firstVisibleHit: firstVisibleHit,
    REFUSAL: REFUSAL, CATALOGUE: CATALOGUE, SYNONYMS: SYNONYMS
  };
}
