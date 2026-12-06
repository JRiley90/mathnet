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
  "fermat's little": "fermat"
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
  var best = null, bestLen = -1;
  Object.keys(SYNONYMS).forEach(function (phrase) {
    if (f.indexOf(phrase) !== -1 && phrase.length > bestLen) {
      var hit = byId(data, SYNONYMS[phrase]);
      if (hit) { best = hit; bestLen = phrase.length; }
    }
  });
  if (best) return best;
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
  var prereqs = {}, dependents = {}, edgeByPair = {};
  data.proofs.forEach(function (p) {
    prereqs[p.id] = []; dependents[p.id] = [];
  });
  data.concepts.forEach(function (c) {
    prereqs[c.id] = []; dependents[c.id] = [];
  });
  data.edges.forEach(function (e) {
    if (prereqs[e.from]) prereqs[e.from].push(e.to);
    if (dependents[e.to]) dependents[e.to].push(e.from);
    edgeByPair[e.from + ">" + e.to] = e;
  });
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

/* --- Dispatcher --- */
function answerQuery(data, raw) {
  var q = norm(raw);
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
    qExplain: qExplain, qPath: qPath, qFoundational: qFoundational,
    qWeakest: qWeakest, qMissing: qMissing,
    qZeroAxiom: qZeroAxiom, qSearch: qSearch,
    REFUSAL: REFUSAL, CATALOGUE: CATALOGUE, SYNONYMS: SYNONYMS
  };
}
