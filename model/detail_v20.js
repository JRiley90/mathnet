/* MATHNET Cycle 20 detail + inspector rendering.
 *
 * Replaces the template's openDetail body and the Universe side
 * panel. Preserves every Cycle 19 contract: builds-on/used-by
 * chips (data-goto), formal block + Copy, clickable ancestry,
 * hash deep-linking (setHash('#proof='+id)), return-scroll
 * recording (keepReturnScroll), dynamic back label, escHTML on
 * model text that is not authored markup.
 *
 * New in Cycle 20: 7-tab inspector (Gemini audit Part 2(b)2),
 * Proof Journey Levels 0-4 with step-by-step toggle (full proof
 * is the default — steps are never hidden unless the reader asks),
 * 6-layer Evidence Trail + Evidence Strength + gate state,
 * View-in-Lean links, Computational Verification (L5), Challenge
 * Log (L6) with contribution entry points, exact-maths widgets.
 *
 * Pure HTML-string builders (Node-testable) + mount/wiring
 * functions. Globals provided by the generator/template: PROOFS,
 * EDGES, CONCEPTS, badgeHTML, statusClass, statusWord, escHTML,
 * copyText, setHash, showView, GraphV2 (graph_v2.js), WIDGETS
 * (widgets.js pure functions are inlined under those names).
 */
"use strict";

var LAYER_META = [
  ["L1", "L1 — Classical / literature proof", 20],
  ["L2", "L2 — Structured modern proof", 15],
  ["L3", "L3 — Machine formal verification (Lean)", 25],
  ["L4", "L4 — Independent re-verification", 20],
  ["L5", "L5 — Computational instance checks", 10],
  ["L6", "L6 — Community challenge log", 10]
];
var LEVEL_NAMES = ["Plain English (L0)", "Clear Proof (L1)",
  "University (L2)", "Formal Spec (L3)", "Lean 4 Code (L4)"];

function layerStatusChip(status) {
  if (status === "present")
    return '<span class="status ok">Present</span>';
  if (status === "not_applicable")
    return '<span class="status na">Not applicable</span>';
  return '<span class="status no">Absent</span>';
}

/* Theme Increment: 6-pip evidence meter (spec (d)2).
 * One pip per layer L1..L6: present = cyan (L3 = phosphor,
 * the Lean PASS colour), under-challenge gate = amber,
 * not-applicable = dashed hollow, absent = faint track.
 * Pure + Node-tested in R34; the aria-label spells the
 * layers out so the meter is never colour-only. */
/* Cycle 24 load-order fix: LAYER_META is emitted by the
 * generator BEFORE the Explore cards section (renderCards()
 * runs at page load and calls evPipsHTML), but evPipsHTML
 * must never abort the whole script if an ordering slip
 * ever leaves it unassigned — degrade to a label-only
 * meter (no pips) instead of throwing. R35 pins both the
 * emission order and the rendered pip count. */
function layerMetaSafe() {
  return (typeof LAYER_META !== "undefined" &&
    Array.isArray(LAYER_META) && LAYER_META.length)
    ? LAYER_META : null;
}

function evPipsHTML(p) {
  var layers = (p && p.layers) || {};
  var meta = layerMetaSafe();
  if (!meta) {
    return '<span class="ev-pips" role="img" aria-label="' +
      "Evidence layers unavailable\">" +
      '<span class="ev-pip na"></span></span>' +
      '<span class="ev-pips-label">' + p.strength +
      "/100 \u00B7 " + p.depth + "/6</span>";
  }
  var names = [];
  var pips = meta.map(function (lm) {
    var key = lm[0];
    var st = (layers[key] || {}).status || "absent";
    var cls = "ev-pip";
    var word = "absent";
    if (st === "not_applicable") { cls += " na"; word = "not applicable"; }
    else if (st === "present") {
      word = "present";
      if (p.gate === "UNDER_CHALLENGE") cls += " warn";
      else if (key === "L3") { cls += " lean"; word = "present (Lean)"; }
      else cls += " on";
    }
    names.push(key + " " + word);
    return '<span class="' + cls + '" title="' + key + ": " +
      word + '"></span>';
  }).join("");
  return '<span class="ev-pips" role="img" aria-label="' +
    "Evidence layers: " + names.join(", ") + '">' + pips +
    '</span><span class="ev-pips-label">' + p.strength +
    "/100 \u00B7 " + p.depth + "/6</span>";
}

function strengthBar(p) {
  return '<div class="strength"><div class="strength-head">' +
    '<span>Evidence Strength</span><b>' + p.strength + '/100</b></div>' +
    '<div class="strength-track"><div class="strength-fill" style="width:' +
    p.strength + '%"></div></div>' +
    '<p class="strength-sub">' + evPipsHTML(p) + '<br>Layer Depth ' + p.depth + ' of 6 · ' +
    (p.gate === "ESTABLISHED"
      ? "Established gate passed (L1 + L2 + L3 present, no open challenges)."
      : p.gate === "UNDER_CHALLENGE"
        ? "Under challenge — an open critical challenge is on record."
        : "Established gate not met: " + escHTML(p.gateReason) + ".") +
    '</p></div>';
}

function evidenceTrailHTML(p) {
  var meta = layerMetaSafe() || [["L1", "L1", 20],
    ["L2", "L2", 15], ["L3", "L3", 25], ["L4", "L4", 20],
    ["L5", "L5", 10], ["L6", "L6", 10]];
  var rows = meta.map(function (lm) {
    var key = lm[0], L = p.layers[key] || {};
    var extra = "";
    if (key === "L1") {
      extra = '<p class="layer-extra">Independent parties: ' +
        escHTML((L.parties || []).join(", ")) + '.' +
        (L.peerReviewed
          ? ' <span class="sub-badge">Includes a peer-reviewed source</span>'
          : '') + '</p>';
    }
    if (key === "L4" && L.status !== "present") {
      extra = '<p class="layer-extra"><button class="btn ghost small" ' +
        'data-contribute="verify" data-target="' + p.mnId +
        '">Offer independent verification</button></p>';
    }
    if (key === "L6") {
      extra = '<p class="layer-extra">' +
        (L.reviews || 0) + ' independent human review(s) · ' +
        (L.challenges || 0) + ' open critical challenge(s). ' +
        '<button class="btn ghost small" data-contribute="challenge" ' +
        'data-target="' + p.mnId + '">Challenge this proof</button></p>';
    }
    return '<tr><td class="dim-name">' + lm[1] +
      '<span class="layer-weight">' + lm[2] + ' pts</span></td>' +
      '<td class="ev-status">' + layerStatusChip(L.status) + '</td>' +
      '<td class="note">' + escHTML(L.note || "") + extra +
      '</td></tr>';
  }).join("");
  var vrf = (p.vrfHistory || []).map(function (v) {
    return '<li><code>' + v.id + '</code> — ' + escHTML(v.result) +
      ', ' + escHTML(v.when) + ' (' + v.duration + ')</li>';
  }).join("");
  return strengthBar(p) +
    '<table class="evidence"><thead><tr><th>Evidence layer</th>' +
    '<th>Status</th><th>What the record actually shows</th></tr>' +
    '</thead><tbody>' + rows + '</tbody></table>' +
    (vrf ? '<h4 class="sub-block">Verification run history</h4>' +
      '<ul class="vrf-list">' + vrf + '</ul>' : '');
}

function formalHTML(p) {
  if (!p.formal) return '<p class="empty-note">No formal proof ' +
    'is on record for this theorem yet.</p>';
  var f = p.formal;
  var core = f.home === 'lean_core';
  var homeLabel = core ? 'Lean core' : 'Mathlib';
  var community = f.basis === 'community_certification';
  var boundary = community
    ? 'Community-certified formal proof: MATHNET did not ' +
      'type-check this proof locally. It was verified by the ' +
      'parties named below (export-format compilation checked ' +
      'by multiple independent kernels, standard axioms only, ' +
      'against Mathlib\'s vetted statement). The statement ' +
      'declaration linked here is Mathlib\'s; the proof itself ' +
      'lives in the external repository linked below.'
    : core
    ? 'Type-checked locally against Lean 4.36.0 core ' +
      '(commit 611c117b…) with the Mathlib v4.36.0 pre-built ' +
      '.olean cache, upstream proofs not recompiled from source.'
    : 'Type-checked locally against Mathlib v4.36.0 pre-built ' +
      '.olean cache, upstream proofs not recompiled from source.';
  var certHTML = '';
  if (community && f.certification) {
    var c = f.certification;
    certHTML = '<div class="formal-cert"><span class="flabel">' +
      'Community certification</span><ul>' +
      '<li>Certifying parties: ' +
      escHTML((c.parties || []).join('; ')) + '</li>' +
      '<li>Certified: ' + escHTML(c.certified_on || '') + '</li>' +
      '<li>Kernel checks: ' +
      escHTML((c.kernels || []).join('; ')) + '</li>' +
      '<li>Statement comparator check (proved statement = ' +
      'Mathlib\'s vetted statement): ' +
      (c.comparator_statement_check ? 'yes' : 'no') + '</li>' +
      (f.externalProofUrl
        ? '<li>External proof repository: <a href="' +
          f.externalProofUrl + '" target="_blank" ' +
          'rel="noopener">' + escHTML(f.externalProofUrl) +
          '</a></li>' : '') +
      '</ul></div>';
  }
  var axioms = f.axioms.length
    ? f.axioms.map(function (a) { return '<code>' + escHTML(a) + '</code>'; }).join(", ")
    : '<strong>none — zero-axiom (constructive)</strong>';
  return '<div class="formal-lean"><span class="flabel">Formal statement (Lean / Mathlib)</span>' +
    '<pre id="formal-src-' + p.id + '">' + escHTML(f.leanSource) + '</pre>' +
    '<button class="copy-btn" data-copy-src="' + p.id + '">Copy Lean statement</button>' +
    '<p class="formal-src">' + homeLabel + ' declaration <code>' + escHTML(f.declaration) +
    '</code> · ' + escHTML(f.file) + ':' + f.line + '</p>' +
    '<p class="formal-src">Axioms used: ' + axioms + '</p>' +
    '<p class="formal-links">' +
    '<a href="' + f.githubUrl + '" target="_blank" rel="noopener">View in Lean (pinned source)</a> · ' +
    (f.docsUrl
      ? '<a href="' + f.docsUrl + '" target="_blank" rel="noopener">' + homeLabel + ' documentation (online)</a> · '
      : 'statement held in Mathlib\u2019s Wanted list \u2014 no documentation page exists for Wanted statements · ') +
    '<button class="tl-link" data-goto-view="lean">Lean Centre entry</button></p>' +
    '<p class="formal-boundary">' + boundary + '</p>' + certHTML +
    '</div>' + formalAltHTML(p);
}

function formalAltHTML(p) {
  return (p.formalAlt || []).map(function (a) {
    var ax = a.axioms.length
      ? a.axioms.map(function (x) {
          return '<code>' + escHTML(x) + '</code>'; }).join(", ")
      : '<strong>none — zero-axiom (constructive)</strong>';
    var homeLabel = a.home === 'lean_core' ? 'Lean core' : 'Mathlib';
    var label = a.companion
      ? 'Companion declaration in the same formalisation'
      : 'Alternative formalisation of the same proof';
    return '<div class="formal-lean alt-formal">' +
      '<span class="flabel">' + label +
      ' (' + escHTML(a.id) + ')</span>' +
      '<pre>' + escHTML(a.leanSource) + '</pre>' +
      '<p class="formal-src">' + homeLabel + ' declaration <code>' +
      escHTML(a.declaration) + '</code> · ' + escHTML(a.file) +
      ':' + a.line + '</p>' +
      '<p class="formal-src">Axioms used: ' + ax + '</p>' +
      '<p class="formal-links">' +
      '<a href="' + a.githubUrl + '" target="_blank" ' +
      'rel="noopener">View in Lean (pinned source)</a> · ' +
      '<a href="' + a.docsUrl + '" target="_blank" ' +
      'rel="noopener">' + homeLabel +
      ' documentation (online)</a></p></div>';
  }).join("");
}


/* ---------- U2 Symbol Decoder (spec 2.4) ----------
 * GLOSSARY_DECODER is emitted by the generator from
 * learn_guide.GLOSSARY (verified entries only): key ->
 * [name, read_aloud, meaning]. decoderWrap turns symbol
 * occurrences in proof text (L1-L3) into dotted-underline
 * buttons; tapping one opens a non-blocking popover with
 * the glossary entry and a route into Learn. Text inside
 * tags/attributes is never touched. */
var _decoderKeys = null;
function decoderKeys() {
  if (_decoderKeys) return _decoderKeys;
  var map = (typeof GLOSSARY_DECODER !== "undefined")
    ? GLOSSARY_DECODER : {};
  _decoderKeys = Object.keys(map).filter(function (k) {
    return k && /[^A-Za-z0-9 ]/.test(k);
  }).sort(function (a, b) { return b.length - a.length; });
  return _decoderKeys;
}
function _escRe(t) {
  return t.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
}
var _decoderRe = null;
function decoderWrap(html) {
  var keys = decoderKeys();
  if (!keys.length || typeof html !== "string") return html;
  if (!_decoderRe)
    _decoderRe = new RegExp(
      "(" + keys.map(_escRe).join("|") + ")", "g");
  var seen = {};
  return html.split(/(<[^>]+>)/g).map(function (part) {
    if (!part || part.charAt(0) === "<") return part;
    return part.replace(_decoderRe, function (m) {
      if (seen[m]) return m;
      seen[m] = 1;
      var e = GLOSSARY_DECODER[m];
      var label = e ? e[0] : m;
      return '<button class="sym" data-sym="' +
        escHTML(m) + '" aria-label="Symbol: ' +
        escHTML(label) + '">' + m + '</button>';
    });
  }).join("");
}
function wireDecoder(container) {
  if (!container || !container.querySelectorAll) return;
  var pop = container.querySelector(".sym-pop");
  container.querySelectorAll("[data-sym]").forEach(function (b) {
    b.addEventListener("click", function () {
      var key = b.getAttribute("data-sym");
      var e = (typeof GLOSSARY_DECODER !== "undefined")
        ? GLOSSARY_DECODER[key] : null;
      if (!e || !pop) return;
      pop.innerHTML = '<strong>' + escHTML(key) + ' — ' +
        escHTML(e[0]) + '</strong><span class="sym-read">Read: ' +
        escHTML(e[1]) + '</span><p>' + escHTML(e[2]) + '</p>' +
        '<button class="btn ghost small" data-goto-view="learn">' +
        'Open the Symbol Decoder in Learn</button>' +
        '<button class="sym-close" aria-label="Close symbol help">' +
        '×</button>';
      pop.hidden = false;
      var learn = pop.querySelector("[data-goto-view]");
      if (learn) learn.addEventListener("click", function () {
        showView("learn");
      });
      var close = pop.querySelector(".sym-close");
      if (close) close.addEventListener("click", function () {
        pop.hidden = true;
      });
    });
  });
}

function levelHTML(p, k, stepMode, revealed) {
  var lv = (p.levels || {})[String(k)];
  if (!lv) {
    return '<p class="empty-note">Level ' + k + ' is not yet ' +
      'authored for this theorem. The recorded proof is shown at ' +
      'Level 2.</p>';
  }
  var objs = (lv.objectives || []).map(function (o) {
    return '<li>' + escHTML(o) + '</li>';
  }).join("");
  var steps = (lv.steps || []).map(function (s, i) {
    var hidden = stepMode && i >= revealed;
    var body = k >= 1 ? decoderWrap(s.body) : s.body;
    var why = s.why ? (k >= 1 ? decoderWrap(s.why) : s.why) : '';
    return '<li class="lvl-step' + (hidden ? ' lvl-hidden' : '') + '">' +
      '<strong>' + escHTML(s.title) + '</strong> ' + body +
      (why ? '<span class="lvl-why">Why this step? ' + why + '</span>' : '') +
      '</li>';
  }).join("");
  var nextBtn = (stepMode && revealed < (lv.steps || []).length)
    ? '<button class="btn ghost small" data-step-next>Show next step (' +
      revealed + ' of ' + (lv.steps || []).length + ' shown)</button>'
    : '';
  return (objs ? '<h4 class="sub-block">Learning objectives</h4><ul class="lvl-objs">' + objs + '</ul>' : '') +
    '<ol class="proof-steps lvl-steps">' + steps + '</ol>' + nextBtn +
    (lv.misconceptions
      ? '<div class="callout"><strong>Common misconception:</strong> ' +
        lv.misconceptions + '</div>' : '') +
    (lv.provenance
      ? '<p class="lvl-prov">Content provenance: ' + escHTML(lv.provenance) + '</p>' : '');
}

function journeyHTML(p, state) {
  var shortNames = ["Plain", "Clear", "University", "Formal", "Lean"];
  var btns = [0, 1, 2, 3, 4].map(function (k) {
    return '<button class="lvl-btn dial-btn' +
      (state.level === k ? ' active' : '') +
      '" data-level="' + k + '" aria-pressed="' +
      (state.level === k) + '" aria-label="' + LEVEL_NAMES[k] +
      '"><span class="dial-l">L' + k + '</span>' +
      '<span class="dial-name">' + shortNames[k] + '</span></button>';
  }).join("");
  return '<div class="depth-dial" role="group" ' +
    'aria-label="Depth dial — read at your level">' +
    '<span class="journey-label">Read at your level:</span>' +
    '<div class="lvl-btns dial-btns">' + btns + '</div>' +
    '<span class="lvl-name">' + LEVEL_NAMES[state.level] + '</span>' +
    '<label class="step-toggle"><input type="checkbox" data-step-mode' +
    (state.stepMode ? ' checked' : '') +
    '> Step through 1 by 1</label></div>' +
    '<div class="journey-body">' +
    levelHTML(p, state.level, state.stepMode, state.revealed) + '</div>' +
    renderRouteCompareHTML(p);
}

/* ---------- Cycle 23 (WS-D): side-by-side proof route
 * comparator. Consumes p.routes (see
 * cycle23-work/ws-d/data-contract.md). Every route keeps its
 * own badge, ancestry and evidence; a route is badged
 * "Lean verified" only when route.verified === true (the
 * generator derives that from the model: proof
 * verification_status "verified" AND a formalisation whose
 * own verification_status is "verified"). Literature routes
 * are labelled as not separately formalised — never merged
 * into the main route's verification. ---------- */
function routesForCompare(p) {
  if (!p || !Array.isArray(p.routes)) return [];
  var clean = p.routes.filter(function (r) {
    return r && typeof r === "object" &&
      typeof r.title === "string" && r.title.length > 0 &&
      Array.isArray(r.steps);
  }).map(function (r) {
    return {
      proofId: typeof r.proofId === "string" ? r.proofId : "",
      title: r.title,
      routeClass: typeof r.routeClass === "string" ? r.routeClass : "",
      technique: typeof r.technique === "string" ? r.technique : "",
      author: (typeof r.author === "string" && r.author) ? r.author : "Unknown",
      date: typeof r.date === "string" ? r.date : "",
      verified: r.verified === true,
      steps: r.steps.filter(function (s) { return typeof s === "string"; }),
      mistakes: typeof r.mistakes === "string" ? r.mistakes : "",
      ancestry: Array.isArray(r.ancestry)
        ? r.ancestry.filter(function (s) { return typeof s === "string"; })
        : [],
      formalId: (typeof r.formalId === "string" && r.formalId) ? r.formalId : null,
      evidenceNote: typeof r.evidenceNote === "string" ? r.evidenceNote : ""
    };
  });
  /* Main route first, stable for the rest (the generator emits
   * model order with main first; this keeps the invariant even
   * if a future emitter forgets). */
  var mains = clean.filter(function (r) { return r.routeClass === "main"; });
  var rest = clean.filter(function (r) { return r.routeClass !== "main"; });
  return mains.concat(rest);
}

function routeBadgeHTML(route) {
  if (route && route.verified === true)
    return '<span class="route-badge verified">Lean verified</span>';
  return '<span class="route-badge literature">Literature route · not separately formalised</span>';
}

var ROUTE_CLASS_LABELS = {
  main: "Main route",
  independent_route: "Independent route",
  variant: "Variant route"
};

function renderRouteCardHTML(route, sideLabel) {
  var r = route || {};
  var steps = (Array.isArray(r.steps) ? r.steps : []).map(function (s) {
    /* Steps are authored markup from the model (<strong>,
     * <span class='math'>) — rendered raw, exactly as
     * levelHTML renders s.body for the main proof. */
    return '<li>' + s + '</li>';
  }).join("");
  var meta = escHTML(r.author || "Unknown") +
    (r.date ? ' · ' + escHTML(r.date) : '');
  var classLabel = ROUTE_CLASS_LABELS[r.routeClass] || "";
  return '<article class="route-card">' +
    (sideLabel ? '<p class="rc-side">' + escHTML(sideLabel) + '</p>' : '') +
    '<h4>' + escHTML(r.title || "") + '</h4>' +
    '<p class="rc-badge-row">' + routeBadgeHTML(r) +
    (classLabel ? ' <span class="rc-class">' + classLabel + '</span>' : '') +
    '</p>' +
    '<p class="rc-meta">' + meta + '</p>' +
    (r.technique
      ? '<p class="rc-technique">Technique: ' + escHTML(r.technique) + '</p>'
      : '') +
    '<ol class="proof-steps rc-steps">' + steps + '</ol>' +
    (r.mistakes
      ? '<div class="callout rc-mistakes"><strong>Common mistake:</strong> ' +
        /* Cycle 24 Increment 3 (app-review Proposal 5):
           mistakes are plain text on route cards; strip any
           authored <em> markup before escaping so tags never
           render literally (MN-PRF-000019 carried <em>). */
        escHTML(String(r.mistakes).replace(/<\/?em>/gi, "")) + '</div>'
      : '') +
    (r.ancestry && r.ancestry.length
      ? '<p class="rc-ancestry">Its own ancestry: ' +
        r.ancestry.map(function (a) { return escHTML(a); }).join(" → ") +
        '</p>'
      : '') +
    (r.evidenceNote
      ? '<p class="rc-evidence">Its own evidence: ' +
        escHTML(r.evidenceNote) + '</p>'
      : '') +
    (r.formalId
      ? '<p class="rc-formal">Formalised as <code>' +
        escHTML(r.formalId) + '</code> — see Formal tab</p>'
      : '') +
    '</article>';
}

function defaultRouteSelection(routes) {
  var right = 1;
  for (var i = 0; i < routes.length; i++) {
    if (routes[i].routeClass === "independent_route") { right = i; break; }
  }
  return { left: 0, right: right };
}

/* Pure selection transition: picking the route already shown
 * on the other side swaps the two sides instead of showing
 * the same route twice. */
function nextRouteSelection(sel, side, idx) {
  var cur = { left: sel.left, right: sel.right };
  if (typeof idx !== "number" || !isFinite(idx) || idx < 0 ||
      Math.floor(idx) !== idx) return cur;
  if (side === "left") {
    if (idx === cur.right) return { left: idx, right: cur.left };
    return { left: idx, right: cur.right };
  }
  if (side === "right") {
    if (idx === cur.left) return { left: cur.right, right: idx };
    return { left: cur.left, right: idx };
  }
  return cur;
}

function renderRouteCompareHTML(p) {
  var routes = routesForCompare(p);
  if (routes.length < 2) return "";
  var sel = defaultRouteSelection(routes);
  function options(selected) {
    return routes.map(function (r, i) {
      return '<option value="' + i + '"' +
        (i === selected ? ' selected' : '') + '>' +
        escHTML(r.title) + '</option>';
    }).join("");
  }
  return '<section class="route-compare" ' +
    'aria-label="Compare proof routes side by side">' +
    '<h4 class="sub-block">Compare proof routes side by side</h4>' +
    '<p class="rc-intro">This theorem has ' + routes.length +
    ' recorded proof routes. Each keeps its own ancestry and ' +
    'evidence; only a route marked “Lean verified” has a ' +
    'checked Lean formalisation on record.</p>' +
    '<div class="rc-controls">' +
    '<label class="rc-control">Left route ' +
    '<select class="rc-select" data-rc-select="left" ' +
    'aria-label="Left proof route">' + options(sel.left) +
    '</select></label>' +
    '<label class="rc-control">Right route ' +
    '<select class="rc-select" data-rc-select="right" ' +
    'aria-label="Right proof route">' + options(sel.right) +
    '</select></label></div>' +
    '<div class="rc-grid" data-rc-grid aria-live="polite">' +
    renderRouteCardHTML(routes[sel.left], "Left route") +
    renderRouteCardHTML(routes[sel.right], "Right route") +
    '</div></section>';
}

function wireRouteCompare(container, p) {
  if (!container || !container.querySelectorAll) return;
  var routes = routesForCompare(p);
  if (routes.length < 2) return;
  var selects = container.querySelectorAll('[data-rc-select]');
  var grid = container.querySelector('[data-rc-grid]');
  if (!selects.length || !grid) return;
  var sel = defaultRouteSelection(routes);
  selects.forEach(function (s) {
    var v = parseInt(s.value, 10);
    if (s.getAttribute('data-rc-select') === "left" && isFinite(v)) sel.left = v;
    if (s.getAttribute('data-rc-select') === "right" && isFinite(v)) sel.right = v;
  });
  function paint() {
    selects.forEach(function (s) {
      s.value = String(s.getAttribute('data-rc-select') === "left"
        ? sel.left : sel.right);
    });
    grid.innerHTML =
      renderRouteCardHTML(routes[sel.left], "Left route") +
      renderRouteCardHTML(routes[sel.right], "Right route");
  }
  selects.forEach(function (s) {
    s.addEventListener('change', function () {
      sel = nextRouteSelection(sel,
        s.getAttribute('data-rc-select'), parseInt(s.value, 10));
      paint();
    });
  });
  paint();
}

function chipHTML(c) {
  var inner = escHTML(c.title) + '<span class="chip-rel">' +
    escHTML(c.rel) + '</span>';
  return c.concept
    ? '<span class="chip concept">' + inner + '</span>'
    : '<button class="chip" data-goto="' + c.id + '">' + inner + '</button>';
}

function ancestryHTML(p) {
  var logical = p.logical.map(function (s) {
    var title = escHTML(s[0]);
    if (s[1] === "theorem" && s[3] && s[3] !== p.id)
      title = '<button class="tl-link" data-goto="' + s[3] + '">' +
        escHTML(s[0]) + '</button>';
    return '<li class="' + (s[1] === "concept" ? "concept" : "") +
      '"><div class="tl-title">' + title + '</div>' +
      '<div class="tl-desc">' + escHTML(s[2]) + '</div></li>';
  }).join("");
  return '<p class="depth-line">Foundational depth: <b>' +
    p.foundationalDepth + '</b> (longest prerequisite chain below ' +
    'this theorem; concepts sit at depth 0).</p>' +
    (p.buildsOn.length
      ? '<h4 class="sub-block">Builds on</h4><div class="chips">' +
        p.buildsOn.map(chipHTML).join("") + '</div>' : '') +
    (p.usedBy.length
      ? '<h4 class="sub-block">Used by</h4><div class="chips">' +
        p.usedBy.map(chipHTML).join("") + '</div>' : '') +
    '<p><button class="btn ghost small" data-pin-path="' + p.id +
    '">Pin proof tree</button> ' +
    '<button class="btn ghost small knockout-btn" data-knockout="' +
    p.id + '">Simulate removal (what breaks?)</button></p>' +
    '<div class="timeline"><h4>Logical dependency order</h4>' +
    '<p class="t-sub">What this proof rests on, in the order the ' +
    'argument needs it.</p><ul class="tl-list">' + logical +
    '</ul></div>';
}

function historyHTML(p) {
  var historical = p.historical.map(function (s) {
    return '<li><div class="tl-when">' + escHTML(s[0]) + '</div>' +
      '<div class="tl-title">' + escHTML(s[1]) + '</div>' +
      '<div class="tl-desc">' + escHTML(s[2]) + '</div></li>';
  }).join("");
  var srcs = (p.sources || []).map(function (s) {
    return '<li><code>' + s.id + '</code> ' +
      (s.url ? '<a href="' + s.url + '" target="_blank" rel="noopener">' +
        escHTML(s.title) + '</a>' : escHTML(s.title)) +
      ' <span class="src-party">(' + escHTML(s.party) + ')' +
      (s.peerReviewed ? ' · peer-reviewed' : '') + '</span></li>';
  }).join("");
  return '<dl class="kv"><dt>Author</dt><dd>' + escHTML(p.author) +
    '</dd><dt>Date</dt><dd>' + escHTML(p.when) + '</dd>' +
    '<dt>Primary source</dt><dd><strong>' + escHTML(p.source) +
    '</strong></dd></dl>' +
    '<div class="timeline"><h4>Historical discovery order</h4>' +
    '<p class="t-sub">When things were actually established, as ' +
    'far as the record can trace. Unknown stays unknown.</p>' +
    '<ul class="tl-list">' + historical + '</ul></div>' +
    (srcs ? '<h4 class="sub-block">Sources on record</h4>' +
      '<ul class="src-list">' + srcs + '</ul>' : '');
}

function computationHTML(p) {
  var c = p.compCheck || {};
  if (c.status === "not_applicable") {
    return '<p class="empty-note">' + escHTML(c.note || "") + '</p>';
  }
  if (c.status !== "pass") {
    return '<p class="empty-note">No passing computational check ' +
      'run is on record for this theorem.</p>';
  }
  return '<p><strong>' + escHTML(c.summary) + '</strong></p>' +
    '<p>' + escHTML(c.detail) + '</p>' +
    '<p class="comp-honesty">' + escHTML(c.honesty) + '</p>' +
    '<p class="comp-meta">Script <code>model/run_comp_checks.py</code> ' +
    '(SHA-256 ' + escHTML(c.scriptShaShort) + '…) · run ' +
    escHTML(c.runUtc) + '. Instance testing checks concrete ' +
    'cases — it supports the proof, it is not itself a proof.</p>';
}

function plainHTML(p) {
  return '<div class="formal math-statement"><span class="flabel">The statement</span>' +
    p.statement + '</div>' +
    '<div class="prose"><p>' + escHTML(p.plain) + '</p></div>' +
    '<dl class="kv"><dt>Technique</dt><dd>' + escHTML(p.technique) +
    '</dd><dt>Technique family</dt><dd>' + escHTML(p.techniqueBucket) +
    '</dd><dt>Area</dt><dd>' + escHTML(p.field) + '</dd>' +
    '<dt>Journey level</dt><dd>' + p.level + '</dd></dl>';
}

function inspectorHTML(p, state) {
  return '<p class="field">' + p.mnId + ' · ' + escHTML(p.field) +
    ' · Level ' + p.level + '</p>' +
    '<h3>' + escHTML(p.title.split(" — ")[0]) + '</h3>' +
    '<p class="trust-row">' + trustPillHTML(p) + evPipsHTML(p) + '</p>' +
    '<div class="badges">' + badgeHTML(p) + '</div>' +
    '<div class="sym-pop" hidden></div>' +
    '<section class="sheet-bigidea"><h4 class="sub-block">The Big Idea</h4>' +
    plainHTML(p) + '</section>' +
    watchHTML(p) +
    journeyHTML(p, state) +
    '<h4 class="sub-block">Where It Fits</h4>' +
    constellationHTML(p) +
    '<div class="spacer"></div>' +
    '<button class="btn" data-open-detail="' + p.id +
    '">Open full proof page →</button> ' +
    '<button class="btn ghost knockout-btn" data-knockout="' +
    p.id + '">Simulate removal (what breaks?)</button>';
}

/* Alternative proofs on the detail page. With p.routes
 * (Cycle 23) each non-main route renders as a full route
 * card — every recorded step, its own ancestry and its own
 * evidence note. Without p.routes (older generated data) the
 * legacy p.alternatives cards render unchanged. */
function detailAltHTML(p) {
  var routes = routesForCompare(p);
  if (routes.length) {
    var nonMain = routes.filter(function (r) {
      return r.routeClass !== "main";
    });
    if (nonMain.length)
      return nonMain.map(function (r) {
        return renderRouteCardHTML(r);
      }).join("");
    return '<div class="empty-note">No alternative proof is ' +
      'recorded for this result in this collection. That is shown ' +
      'honestly rather than filled in — if a traceable alternative ' +
      'is added later, it will get its own ancestry and evidence, ' +
      'like the others.</div>';
  }
  return (p.alternatives || []).length ? p.alternatives.map(function (a) {
    return '<div class="alt-card"><h4>' + escHTML(a.name) + '</h4><p>' +
      escHTML(a.desc) + '</p>' +
      '<h3 class="block" style="margin:12px 0 6px">Its own ancestry — logical order</h3>' +
      '<div class="mini-tl">' + escHTML(a.ancestry) + '</div>' +
      '<h3 class="block" style="margin:14px 0 6px">Its own evidence</h3>' +
      '<p style="margin:0">' + escHTML(a.evidenceNote) + '</p></div>';
  }).join("") : '<div class="empty-note">No alternative proof is ' +
    'recorded for this result in this collection. That is shown ' +
    'honestly rather than filled in — if a traceable alternative ' +
    'is added later, it will get its own ancestry and evidence, ' +
    'like the others.</div>';
}

/* Cycle 24 Increment 3 (app-review Proposal 3, citation
 * half): one-click citation for a detail page — MN id, title,
 * strength/depth and the #proof= deep link. Pure so the Node
 * suite pins the exact format. */
function citationText(p) {
  var status = (p.gate === "UNDER_CHALLENGE")
    ? "MATHNET Under Challenge"
    : "MATHNET Established Proven Result";
  return p.mnId + " — " + p.title +
    " (" + status + ", Strength " +
    p.strength + "/100, Depth " + p.depth + "/6) #proof=" + p.id;
}


/* ---------- U2 Layered Proof Sheet (spec 2.4/2.5) ---------- */
function trustPillHTML(p) {
  var lean = p.formal
    ? (p.formal.basis === "community_certification"
        ? "Community-certified Lean" : "Lean checked")
    : "Lean not yet formalised";
  var word = p.gate === "UNDER_CHALLENGE"
    ? "UNDER CHALLENGE" : "ESTABLISHED";
  return '<button class="trust-pill" data-trust-pill ' +
    'aria-label="Evidence summary — tap for the six-layer trail">' +
    word + ' · ' + p.depth + '/6 layers · ' + p.strength +
    '/100 · ' + lean + '</button>';
}

/* Watch-the-proof slot (Q3 Option A): the data-videos
 * island ships EMPTY until Jake authorises hosting AND an
 * entry carries jake_approved===true with an ISO
 * approved_at_utc AND a verified verbatim transcript
 * (R42a/R42f). The renderer re-checks every lock before
 * drawing a card, so a bad registry entry can never
 * render a dead or unapproved player. With an empty
 * island the slot renders nothing visible. */
var _videosCache = null;
function proofVideos() {
  if (_videosCache) return _videosCache;
  _videosCache = [];
  var el = document.getElementById("data-videos");
  if (!el) return _videosCache;
  try {
    var data = JSON.parse(el.textContent);
    if (Array.isArray(data)) _videosCache = data;
  } catch (e) { _videosCache = []; }
  return _videosCache;
}
function videoEntryOK(v) {
  return !!v && v.jake_approved === true &&
    typeof v.approved_at_utc === "string" &&
    /^\d{4}-\d{2}-\d{2}T/.test(v.approved_at_utc) &&
    typeof v.transcript === "string" && v.transcript.trim().length > 0 &&
    typeof v.poster === "string" && v.poster.indexOf("data:image/") === 0 &&
    typeof v.youtube_url === "string" &&
    /^https:\/\//.test(v.youtube_url);
}
function watchHTML(p) {
  var entry = null;
  proofVideos().forEach(function (v) {
    if (v && (v.theorem_id === p.mnId || v.legacy_id === p.id))
      entry = v;
  });
  if (!entry || !videoEntryOK(entry))
    return '<div class="watch-slot" data-watch-slot hidden></div>';
  var dur = typeof entry.duration_sec === "number"
    ? Math.floor(entry.duration_sec / 60) + ":" +
      ("0" + Math.floor(entry.duration_sec % 60)).slice(-2) : "";
  return '<div class="watch-slot" data-watch-slot>' +
    '<div class="watch-card"><img class="watch-poster" alt="" src="' +
    entry.poster + '">' +
    '<div class="watch-body"><p class="watch-title">Watch the proof' +
    (dur ? ' <span class="watch-dur">' + dur + '</span>' : '') +
    '</p><p class="watch-status">' +
    escHTML(entry.status_label || "") + '</p>' +
    '<a class="btn" href="' + escHTML(entry.youtube_url) +
    '" target="_blank" rel="noopener">Watch on YouTube (@JHER90) →</a>' +
    '<details class="watch-transcript"><summary>Full narrated script' +
    '</summary><p>' + escHTML(entry.transcript) + '</p></details>' +
    '</div></div></div>';
}

/* Local Constellation (spec 2.5): Built on -> Current ->
 * Unlocks from the U1 boot indexes (adjOut/adjIn/anc/
 * desc) — consumed, never recomputed into a second
 * graph. Knockout counts come from the same desc cone
 * R28a recomputes in Python. */
function _nodeTitle(id) {
  var idx = window.MATHNET_INDEX;
  if (idx && idx.byId && idx.byId[id])
    return idx.byId[id].title.split(" — ")[0];
  var c = null;
  (typeof CONCEPTS !== "undefined" ? CONCEPTS : []).forEach(
    function (x) { if (x.id === id) c = x; });
  return c ? c.label : id;
}
function _isTheoremId(id) {
  var idx = window.MATHNET_INDEX;
  return !!(idx && idx.byId && idx.byId[id]);
}
function _constPill(id) {
  var t = escHTML(_nodeTitle(id));
  return _isTheoremId(id)
    ? '<button class="const-pill" data-goto="' + id + '">' + t + '</button>'
    : '<span class="const-pill concept">' + t + '</span>';
}
function constellationHTML(p) {
  var idx = window.MATHNET_INDEX || {};
  var builtOn = (idx.adjOut && idx.adjOut[p.id]) ||
    p.buildsOn.map(function (c) { return c.id; });
  var unlocks = (idx.adjIn && idx.adjIn[p.id]) ||
    p.usedBy.map(function (c) { return c.id; });
  var descThm = (idx.desc && idx.desc[p.id] || [])
    .filter(function (d) { return _isTheoremId(d[0]); });
  var directThm = unlocks.filter(_isTheoremId).length;
  var indirect = Math.max(0, descThm.length - directThm);
  var tree = ""; /* built lazily on first expand */
  return '<div class="constellation">' +
    '<div class="const-row"><span class="const-label">Built on</span>' +
    (builtOn.length ? builtOn.map(_constPill).join("")
      : '<span class="const-none">Foundations only — no recorded ' +
        'theorem prerequisites.</span>') + '</div>' +
    '<div class="const-row const-current"><span class="const-label">' +
    'Current</span><span class="const-pill current">' +
    escHTML(p.title.split(" — ")[0]) + '</span></div>' +
    '<div class="const-row"><span class="const-label">Unlocks</span>' +
    (unlocks.length ? unlocks.map(_constPill).join("")
      : '<span class="const-none">Nothing in this collection builds ' +
        'on it yet.</span>') + '</div>' +
    '<p class="const-actions">' +
    '<button class="btn ghost small" data-knockout-local="' + p.id +
    '">What if we removed this?</button> ' +
    '<button class="btn ghost small" data-pin-toggle>Trace all ' +
    'foundations</button> ' +
    '<button class="btn ghost small" data-fullmap="' + p.id +
    '">View in Full Map →</button></p>' +
    '<div class="knockout-note" data-knockout-note hidden>' +
    "In MATHNET's recorded proofs, " + descThm.length +
    ' theorem(s) depend on ' + escHTML(p.title.split(" — ")[0]) +
    ' (' + directThm + ' direct, ' + indirect + ' indirect). ' +
    'Independent proof routes outside the recorded chain may ' +
    'still exist.</div>' +
    '<div class="pin-tree" data-pin-tree hidden>' + tree + '</div>' +
    '</div>';
}
function wireConstellation(container, p) {
  if (!container || !container.querySelectorAll) return;
  var ko = container.querySelector("[data-knockout-local]");
  if (ko) ko.addEventListener("click", function () {
    var note = container.querySelector("[data-knockout-note]");
    if (note) note.hidden = !note.hidden;
  });
  var pin = container.querySelector("[data-pin-toggle]");
  if (pin) pin.addEventListener("click", function () {
    var tree = container.querySelector("[data-pin-tree]");
    if (!tree) return;
    if (!tree.innerHTML) {
      var idx = window.MATHNET_INDEX || {};
      var anc = (idx.anc && idx.anc[p.id]) || [];
      var byDist = {};
      anc.forEach(function (d) {
        (byDist[d[1]] = byDist[d[1]] || []).push(d[0]);
      });
      tree.innerHTML = Object.keys(byDist).sort(
        function (a, b) { return a - b; }).map(function (d) {
        return '<div class="pin-row"><span class="pin-d">d=' +
          d + '</span>' + byDist[d].map(_constPill).join("") +
          '</div>';
      }).join("");
    }
    tree.hidden = !tree.hidden;
  });
  var fm = container.querySelector("[data-fullmap]");
  if (fm) fm.addEventListener("click", function () {
    showView("universe");
    if (window.MathnetGraph) MathnetGraph.selectNode(p.id);
    var stage = document.getElementById("graph-stage");
    if (stage) stage.scrollIntoView({ block: "center" });
    setHash("#view=map");
  });
}

function bibtexText(p) {
  return "@misc{" + p.mnId.toLowerCase().replace(/-/g, "") +
    ",\n  title = {" + p.title + "},\n" +
    "  howpublished = {MATHNET, " + p.mnId + "},\n" +
    "  note = {Established Proven Result, Strength " +
    p.strength + "/100, Depth " + p.depth + "/6}\n}";
}
function statusBarHTML(p) {
  if (p.publicLabel)
    return '<div class="mono-status"><strong>' +
      escHTML(p.publicLabel) + '</strong><br>' +
      'Human review: unreviewed · No journal publication · ' +
      'Clay status: Active · GRH scope: Dirichlet ' +
      'L-functions only.</div>';
  if (p.statusLine)
    return '<div class="mono-status"><strong>ESTABLISHED</strong> · ' +
      escHTML(p.statusLine) + '</div>';
  var basis = p.formal && p.formal.basis === "community_certification"
    ? "Community-certified Lean formalisation" : "Locally Lean-checked formalisation";
  return '<div class="mono-status"><strong>' +
    (p.gate === "UNDER_CHALLENGE" ? "UNDER CHALLENGE" : "ESTABLISHED") +
    '</strong> · ' + basis + ' · Human review: ' +
    escHTML(p.humanReview || "unreviewed") + ' · Evidence ' + p.depth +
    '/6 · Strength ' + p.strength + '/100.</div>';
}
function detailHTML(p, state) {
  var backLabel = detailOrigin === 'graph' ? '← Back to Graph'
    : (detailOrigin === 'journey' ? '← Back to Proof Journey'
      : '← Back to Explore');
  var alts = detailAltHTML(p);
  var widget = p.widget
    ? '<h3 class="block">Try it — interactive check</h3>' +
      '<div class="widget" id="widget-' + p.widget + '"></div>'
    : '';
  var axioms = p.formal
    ? (p.formal.axioms.length ? p.formal.axioms.join(", ")
       : "none (zero-axiom)") : "—";
  var rail = '<aside class="mono-rail"><h4>Quick facts</h4>' +
    '<dl><dt>Record</dt><dd>' + p.mnId + '</dd>' +
    '<dt>Field</dt><dd>' + escHTML(p.field) + '</dd>' +
    '<dt>Evidence</dt><dd>' + p.depth + '/6 · ' +
    p.strength + '/100</dd>' +
    '<dt>Axioms</dt><dd>' + escHTML(axioms) + '</dd>' +
    '<dt>Human review</dt><dd>' +
    escHTML(p.humanReview || "unreviewed") + '</dd></dl>' +
    '<h4>Actions</h4>' +
    (p.formal ? '<p><a href="' + p.formal.githubUrl +
      '" target="_blank" rel="noopener">View in Lean ' +
      '(pinned source)</a></p>' +
      '<button class="copy-btn" data-copy-src="' + p.id +
      '">Copy Lean</button>' : '') +
    '<button class="copy-btn" data-copy-citation="' + p.id +
    '">Copy citation</button>' +
    '<button class="copy-btn" data-copy-bibtex="' + p.id +
    '">Copy BibTeX</button>' +
    '<button class="copy-btn" data-print data-study-sheet>' +
    ((typeof window !== "undefined" && window.self !== window.top)
      ? 'Study Sheet' : 'Study Sheet / Print') + '</button>' +
    '<button class="copy-btn" data-contribute="challenge" ' +
    'data-target="' + p.mnId + '">Challenge this record</button>' +
    watchHTML(p) +
    '<h4>On this page</h4><p>' +
    '<a href="#sec-statement">§1 Statement</a><br>' +
    '<a href="#sec-proof">§2 Proof</a><br>' +
    '<a href="#sec-formal">§3 Formal verification</a><br>' +
    '<a href="#sec-evidence">§4 Evidence ledger</a><br>' +
    '<a href="#sec-deps">§5 Dependencies</a><br>' +
    '<a href="#sec-sources">§6 History &amp; sources</a></p>' +
    '</aside>';
  return '<button class="back-link" id="back-btn">' + backLabel + '</button>' +
    '<p class="mono-crumb">Archive / ' + escHTML(p.field) +
    ' / ' + p.mnId + '</p>' +
    '<div class="sheet-head"><h2 class="mono-thm-title">' + escHTML(p.title) + '</h2>' +
    '<p class="field">' + escHTML(p.author) + ' · ' +
    escHTML(p.when) + '</p>' +
    '<p class="trust-row">' + trustPillHTML(p) + evPipsHTML(p) + '</p>' +
    '<div class="badges">' + badgeHTML(p) + '</div></div>' +
    statusBarHTML(p) +
    '<div class="sym-pop" hidden></div>' +
    '<div class="mono-grid"><div class="mono-main">' +
    '<section class="mono-sec" id="sec-statement">' +
    '<h3>§1. Statement</h3>' +
    '<div class="mono-stmtbox">' + p.statement + '</div></section>' +
    '<section class="mono-sec sheet-bigidea" id="sec-proof">' +
    '<h3>§2. Proof</h3><h4 class="sub-block">The Big Idea</h4>' +
    '<div class="prose"><p>' + escHTML(p.plain) + '</p></div>' +
    (typeof figureHTML === "function" ? figureHTML(p) : '') +
    '<div class="sheet-depth">' +
    '<h4 class="sub-block">Structured proof — Levels 0–4 (five levels)</h4>' +
    journeyHTML(p, state) + '</div>' +
    '<h4 class="sub-block">Common mistake</h4>' +
    '<div class="callout">' + p.mistakes + '</div>' + widget +
    '<details class="sheet-card"><summary>Compare routes — ' +
    'other ways to prove it</summary>' + alts + '</details>' +
    '</section>' +
    '<section class="mono-sec" id="sec-formal">' +
    '<h3>§3. Formal verification &amp; boundary</h3>' +
    formalHTML(p) + '</section>' +
    '<section class="mono-sec" id="sec-evidence">' +
    '<h3>§4. Six-layer evidence ledger</h3>' +
    '<div id="sheet-evidence">' + evidenceTrailHTML(p) +
    '<h4 class="sub-block">Computational verification (L5)</h4>' +
    computationHTML(p) + '</div>' +
    '<details class="sheet-card"><summary>AI contribution — ' +
    'three different things, scored separately</summary>' +
    '<div class="prose"><p><strong>AI discovery:</strong> ' +
    escHTML(p.aiDetail.discovery) + '</p>' +
    '<p><strong>AI formalisation:</strong> ' +
    escHTML(p.aiDetail.formalisation) + '</p>' +
    '<p><strong>AI verification:</strong> ' +
    escHTML(p.aiDetail.verification) + '</p></div></details>' +
    '</section>' +
    '<section class="mono-sec" id="sec-deps">' +
    '<h3>§5. Dependencies</h3>' +
    '<div id="sheet-constellation">' + constellationHTML(p) +
    ancestryHTML(p) + '</div></section>' +
    '<section class="mono-sec" id="sec-sources">' +
    '<h3>§6. Historical notes &amp; sources</h3>' +
    historyHTML(p) + '</section>' +
    '</div>' + rail + '</div>' +
    '<div class="study-sheet-wrap" data-study-wrap hidden></div>';
}

/* ---------- state + wiring ---------- */
var detailState = { level: 2, stepMode: false, revealed: 99 };
var inspectorState = { tab: "plain", level: 0, stepMode: false,
  revealed: 99 };
var inspectorId = null;


function wireSheetExtras(container, p) {
  wireDecoder(container);
  wireConstellation(container, p);
  var pill = container.querySelector("[data-trust-pill]");
  if (pill) pill.addEventListener("click", function () {
    var ev = container.querySelector("#sheet-evidence") ||
      document.getElementById("sheet-evidence");
    if (ev) {
      if (ev.tagName === "DETAILS") ev.open = true;
      ev.scrollIntoView({ block: "start" });
    }
  });
  var exp = container.querySelector("[data-sheet-expand]");
  if (exp) exp.addEventListener("click", function () {
    var view = document.getElementById("view-detail");
    var full = view.classList.toggle("sheet-full");
    exp.setAttribute("aria-pressed", full ? "true" : "false");
    exp.textContent = full ? "Back to drawer" : "Expand to full page";
  });
}

function wireJourney(container, p, state, rerender) {
  container.querySelectorAll('[data-level]').forEach(function (b) {
    b.addEventListener('click', function () {
      state.level = parseInt(b.getAttribute('data-level'), 10);
      state.revealed = state.stepMode ? 1 : 99;
      /* Theme Increment: remember the reader's level. */
      if (window.MathnetPrefs) MathnetPrefs.set(
        { defaultLevel: state.level });
      rerender();
    });
  });
  var sm = container.querySelector('[data-step-mode]');
  if (sm) sm.addEventListener('change', function () {
    state.stepMode = sm.checked;
    state.revealed = sm.checked ? 1 : 99;
    rerender();
  });
  var nx = container.querySelector('[data-step-next]');
  if (nx) nx.addEventListener('click', function () {
    state.revealed += 1; rerender();
  });
}


/* v34 Q3 option (c): in-page Printable Study Sheet.
 * No dead controls: Copy works inside sandboxed iframes;
 * native Print is offered ONLY when window.self ===
 * window.top (standalone); embedded views get explicit
 * browser-menu guidance verbatim. */
function studySheetText(p) {
  var lines = [];
  lines.push(p.title + " (" + p.mnId + ")");
  lines.push(p.author + " · " + p.when + " · " + p.field);
  if (p.statusLine) lines.push(p.statusLine);
  lines.push("");
  lines.push("Plain English");
  lines.push(p.plain);
  lines.push("");
  lines.push("Proof steps");
  (p.proofSteps || []).forEach(function (s) {
    lines.push(String(s).replace(/<[^>]+>/g, ""));
  });
  lines.push("");
  lines.push("Formal Lean declaration");
  if (p.formal) {
    lines.push(p.formal.declaration + " (" + p.formal.file +
      ":" + p.formal.line + ")");
    lines.push(p.formal.leanSource);
    lines.push("Axioms: " + (p.formal.axioms || []).join(", "));
  }
  lines.push("");
  lines.push("Six-layer evidence summary");
  LAYER_META.forEach(function (m) {
    var st = p.layers && p.layers[m[0]]
      ? p.layers[m[0]].status : "absent";
    lines.push(m[1] + ": " + st);
  });
  lines.push("Evidence " + p.depth + "/6 · Strength " +
    p.strength + "/100 · Human review: " +
    (p.humanReview || "unreviewed"));
  lines.push("");
  lines.push("Sources");
  (p.sources || []).forEach(function (s) {
    lines.push(s.id + " " + s.title + " — " + s.url);
  });
  var meta = (typeof document !== "undefined" &&
    document.querySelector)
    ? document.querySelector('meta[name="mathnet-build"]')
    : null;
  lines.push("");
  lines.push("MATHNET build: " +
    (meta ? meta.getAttribute("content") : "unknown"));
  return lines.join("\n");
}
function studySheetHTML(p) {
  var standalone = (typeof window !== "undefined" &&
    window.self === window.top);
  var layers = LAYER_META.map(function (m) {
    var st = p.layers && p.layers[m[0]] ? p.layers[m[0]].status : "absent";
    return '<li>' + escHTML(m[1]) + ': ' + escHTML(st) + '</li>';
  }).join("");
  var sources = (p.sources || []).map(function (s) {
    return '<li>' + escHTML(s.id) + ' ' + escHTML(s.title) +
      ' — <a href="' + escHTML(s.url) + '">' + escHTML(s.url) + '</a></li>';
  }).join("");
  var steps = (p.proofSteps || []).map(function (s) {
    return '<div class="study-step">' + s + '</div>';
  }).join("");
  var meta = (typeof document !== "undefined" &&
    document.querySelector)
    ? document.querySelector('meta[name="mathnet-build"]')
    : null;
  return '<section class="study-sheet" role=dialog aria-modal=true aria-label="Study Sheet">' +
    '<h3>' + escHTML(p.title) + '</h3>' +
    '<p>' + escHTML(p.mnId) + ' · ' + escHTML(p.author) +
    ' · ' + escHTML(p.when) + '</p>' +
    (p.statusLine ? '<p><strong>' + escHTML(p.statusLine) +
      '</strong></p>' : '') +
    '<h4>Plain English</h4><p>' + escHTML(p.plain) + '</p>' +
    '<h4>Proof steps</h4>' + steps +
    '<h4>Formal Lean declaration</h4>' +
    (p.formal ? '<p><code>' + escHTML(p.formal.declaration) +
      '</code> (' + escHTML(p.formal.file) + ':' +
      p.formal.line + ')</p><pre>' +
      escHTML(p.formal.leanSource) + '</pre>' : '<p>None.</p>') +
    '<h4>Six-layer evidence summary</h4><ul>' + layers +
    '</ul><p>Evidence ' + p.depth + '/6 · Strength ' +
    p.strength + '/100</p>' +
    '<h4>Sources</h4><ul>' + sources + '</ul><p>MATHNET build: ' +
    escHTML(meta ? meta.getAttribute("content") : "unknown") + '</p>' +
    '<p><button class="copy-btn" data-study-copy>' +
    'Copy Study Sheet</button> ' +
    (standalone
      ? '<button class="copy-btn" data-study-print>Print</button> '
      : '') +
    '<button class="copy-btn" data-study-close>Close</button></p>' +
    '<p aria-live="polite" data-study-live></p>' +
    (standalone ? '' :
      '<p class="study-guidance">' +
      "Embedded view blocks automatic print dialogs — use your browser's Print menu (Ctrl+P / Cmd+P) or Copy Study Sheet above." +
      '</p>') +
    '</section>';
}
function wireStudySheet(container, p) {
  container.querySelectorAll('[data-study-sheet]').forEach(function (b) {
      b.addEventListener('click', function () {
        var wrap = container.querySelector('[data-study-wrap]');
        if (!wrap) return;
        wrap.innerHTML = studySheetHTML(p); wrap.hidden = false;
        var live = wrap.querySelector('[data-study-live]');
        var copyBtn = wrap.querySelector('[data-study-copy]');
        if (copyBtn) copyBtn.addEventListener('click', function () {
            var text = studySheetText(p);
            if (typeof copyText === "function")
              copyText(text, copyBtn).then(function (ok) {
                if (live) live.textContent = ok ? "Study Sheet copied."
                  : "Copy failed - select and copy manually";
              });
            else if (navigator.clipboard)
              navigator.clipboard.writeText(text).then(
                function () { if (live) live.textContent = "Study Sheet copied."; },
                function () { if (live) live.textContent = "Copy failed - select and copy manually"; });
            else if (live) live.textContent = "Copy failed - select and copy manually";
        });
        var printBtn = wrap.querySelector('[data-study-print]');
        if (printBtn) printBtn.addEventListener('click', function () {
          if (window.self === window.top && window.print) window.print();
        });
        var closeBtn = wrap.querySelector('[data-study-close]');
        function closeSheet() { wrap.hidden = true; wrap.innerHTML = ""; b.focus(); }
        if (closeBtn) { closeBtn.focus(); closeBtn.addEventListener('click', closeSheet); }
        wrap.addEventListener('keydown', function (ev) {
          if (ev.key === "Escape" || ev.keyCode === 27) closeSheet();
          else if (ev.key === "Tab") {
            var f = wrap.querySelectorAll("button,a[href]");
            if (f.length && document.activeElement === f[ev.shiftKey ? 0 : f.length - 1]) {
              ev.preventDefault(); f[ev.shiftKey ? f.length - 1 : 0].focus(); }
          }
        });
        if (wrap.scrollIntoView) wrap.scrollIntoView({ block: "start" });
      });
    });
}

function wireCommon(container, p) {
  wireStudySheet(container, p);
  container.querySelectorAll('[data-goto]').forEach(function (b) {
    b.addEventListener('click', function () {
      keepReturnScroll = true;
      openDetail(b.getAttribute('data-goto'), detailOrigin);
    });
  });
  container.querySelectorAll('[data-copy-src]').forEach(function (b) {
    b.addEventListener('click', function () {
      copyText(p.formal.leanSource, b);
    });
  });
  container.querySelectorAll('[data-copy-bibtex]').forEach(function (b) {
    b.addEventListener('click', function () {
      copyText(bibtexText(p), b);
    });
  });
  /* v34 Q3: bare print handler removed — the
   * Study Sheet control above is the only print path, and
   * native print is guarded by window.self === window.top. */
  container.querySelectorAll('[data-copy-citation]').forEach(function (b) {
    b.addEventListener('click', function () {
      copyText(citationText(p), b);
    });
  });
  container.querySelectorAll('[data-pin-path]').forEach(function (b) {
    b.addEventListener('click', function () {
      showView('universe');
      if (window.MathnetGraph) MathnetGraph.pinPath(p.id);
      var stage = document.getElementById('graph-stage');
      if (stage) stage.scrollIntoView({ block: 'center' });
    });
  });
  container.querySelectorAll('[data-knockout]').forEach(function (b) {
    b.addEventListener('click', function () {
      showView('universe');
      if (window.MathnetGraph &&
          typeof MathnetGraph.setKnockout === "function")
        MathnetGraph.setKnockout(
          b.getAttribute('data-knockout') || p.id);
      var stage = document.getElementById('graph-stage');
      if (stage) stage.scrollIntoView({ block: 'center' });
    });
  });
  container.querySelectorAll('[data-goto-view]').forEach(function (b) {
    b.addEventListener('click', function () {
      showView(b.getAttribute('data-goto-view'));
    });
  });
  container.querySelectorAll('[data-contribute]').forEach(function (b) {
    b.addEventListener('click', function () {
      showView('contribute');
      var el = document.getElementById(
        'contrib-' + b.getAttribute('data-contribute'));
      if (el) el.scrollIntoView({ block: 'start' });
    });
  });
}

var __inspectorGateToken = 0;
function renderInspector(p) {
  /* v45a: inspectorHTML->journeyHTML/levelHTML (levels) and
     route comparator (routes) read lazy fields. Null (boot /
     deselect) renders immediately and must never fetch. */
  if (p && !__estDetailLoaded) {
    var token = ++__inspectorGateToken;
    inspectorId = p.id;
    var loadingPanel = document.getElementById('inspector');
    if (loadingPanel) loadingPanel.innerHTML =
      '<p class="field">Established record</p><h3>' +
      escHTML(p.title.split(" — ")[0]) + '</h3>' +
      '<p class="mount-loading" role="status">' +
      'Loading proof detail\u2026</p>';
    ensureEstablishedDetail().then(function () {
      if (token === __inspectorGateToken) renderInspectorNow(p);
    }).catch(function () {
      if (token !== __inspectorGateToken || !loadingPanel) return;
      loadingPanel.innerHTML = '<p class="field">Established ' +
        'record</p><h3>Proof detail could not load</h3>' +
        '<p>Check your connection and tap the node again.</p>';
    });
    return;
  }
  renderInspectorNow(p);
}

function renderInspectorNow(p) {
  inspectorId = p ? p.id : null;
  var panel = document.getElementById('inspector');
  if (!panel) return;
  if (!p) {
    panel.innerHTML = '<p class="field">Select a node</p>' +
      '<h3>Tap any glowing node</h3>' +
      '<p>The inspector will show the result in plain English, ' +
      'its proof at five levels, its six-layer evidence trail, ' +
      'and its ancestry — every claim traced to a record.</p>';
    return;
  }
  panel.innerHTML = inspectorHTML(p, inspectorState);
  wireSheetExtras(panel, p);
  var open = panel.querySelector('[data-open-detail]');
  if (open) open.addEventListener('click', function () {
    openDetail(p.id, 'graph');
  });
  wireJourney(panel, p, inspectorState, function () {
    renderInspector(p);
  });
  wireRouteCompare(panel, p);
  wireCommon(panel, p);
}

var __detailGateToken = 0;
function openDetail(id, origin, level) {
  /* v45a: detailHTML/study sheet/constellation/levels read
     lazy fields (unguarded: p.logical.map, p.buildsOn.length,
     p.aiDetail.*). Gate before render; once merged, re-entry
     (chips, journey) renders synchronously, no flash. */
  if (!__estDetailLoaded) {
    var p0 = null;
    PROOFS.forEach(function (x) { if (x.id === id) p0 = x; });
    if (!p0) return;
    detailOrigin = origin || 'explore';
    var token = ++__detailGateToken;
    var loadingView = document.getElementById('view-detail');
    if (loadingView) loadingView.innerHTML =
      '<p class="field">Established record</p><h2>' +
      escHTML(p0.title.split(" — ")[0]) + '</h2>' +
      '<p class="mount-loading" role="status">' +
      'Loading proof detail\u2026</p>';
    showView('detail');
    setHash('#proof=' + id);
    window.scrollTo({ top: 0 });
    ensureEstablishedDetail().then(function () {
      if (token === __detailGateToken)
        renderDetailNow(id, origin, level);
    }).catch(function () {
      if (token !== __detailGateToken || !loadingView) return;
      loadingView.innerHTML = '<p class="field">Established ' +
        'record</p><h2>Proof detail could not load</h2>' +
        '<p>Check your connection, then ' +
        '<button type="button" id="detail-retry">try again' +
        '</button>.</p>';
      var retry = document.getElementById('detail-retry');
      if (retry) retry.addEventListener('click', function () {
        openDetail(id, origin, level);
      });
    });
    return;
  }
  renderDetailNow(id, origin, level);
}

function renderDetailNow(id, origin, level) {
  detailOrigin = origin || 'explore';
  var p = null;
  PROOFS.forEach(function (x) { if (x.id === id) p = x; });
  if (!p) return;
  selectedId = id;
  if (window.MathnetGraph) MathnetGraph.selectNode(id);
  if (!keepReturnScroll) detailReturnScroll = window.scrollY;
  keepReturnScroll = false;
  /* Theme Increment: explicit level wins (wow strip opens
     sqrt2 at Level 0); otherwise the remembered default. */
  var startLevel = (typeof level === "number") ? level
    : (window.MathnetPrefs
        ? MathnetPrefs.get().defaultLevel : 2);
  detailState = { level: startLevel, stepMode: false, revealed: 99 };
  if (window.MathnetPrefs) MathnetPrefs.markVisited(p.mnId);
  var view = document.getElementById('view-detail');
  function render() {
    view.innerHTML = detailHTML(p, detailState);
    document.getElementById('back-btn').addEventListener('click',
      function () { backFromDetail = true; showView(detailOrigin); });
    wireJourney(view, p, detailState, render);
    wireRouteCompare(view, p);
    wireSheetExtras(view, p);
    wireCommon(view, p);
    if (p.widget) mountWidget(p.widget);
  }
  render();
  /* Theme Increment: one 450ms verification sweep on open. */
  view.classList.add('mn-sweep');
  setTimeout(function () { view.classList.remove('mn-sweep'); }, 500);
  showView('detail');
  setHash('#proof=' + id);
  window.scrollTo({ top: 0 });
}

/* ---------- widgets (exact maths via widgets.js) ---------- */
function mountWidget(kind) {
  var el = document.getElementById('widget-' + kind);
  if (!el) return;
  if (kind === 'geom') mountGeomWidget(el);
  else if (kind === 'cantor') mountCantorWidget(el);
  else if (kind === 'sieve') mountSieveWidget(el);
}

function mountGeomWidget(el) {
  var ratios = [[1, 2], [1, 3], [2, 3], [-1, 2], [3, 4]];
  el.innerHTML = '<p class="widget-note">Partial sums of ' +
    '1 + r + r² + … computed with exact fractions. The closed ' +
    'form (1 − rⁿ)/(1 − r) gives the identical fraction — the ' +
    'theorem, checked live.</p>' +
    '<label>Ratio r <select id="gw-r">' +
    ratios.map(function (r, i) {
      return '<option value="' + i + '">' + r[0] + '/' + r[1] + '</option>';
    }).join("") + '</select></label>' +
    '<label>Terms n <input type="range" id="gw-n" min="1" max="20" value="5">' +
    '<span id="gw-nv">5</span></label>' +
    '<div class="widget-out" id="gw-out"></div>';
  function update() {
    var r = ratios[parseInt(el.querySelector('#gw-r').value, 10)];
    var n = parseInt(el.querySelector('#gw-n').value, 10);
    el.querySelector('#gw-nv').textContent = n;
    var s = geomPartial(r[0], r[1], n);
    var lim = geomLimit(r[0], r[1]);
    el.querySelector('#gw-out').innerHTML =
      'S<sub>' + n + '</sub> = <strong>' + fracStr(s) + '</strong> ≈ ' +
      fracDecimal(s, 6) + ' (rounded) · limit 1/(1−r) = <strong>' +
      fracStr(lim) + '</strong>';
  }
  el.querySelector('#gw-r').addEventListener('change', update);
  el.querySelector('#gw-n').addEventListener('change', update);
  el.querySelector('#gw-n').addEventListener('input', update);
  update();
}

function mountCantorWidget(el) {
  var rows = ["010101", "110010", "001100", "101010", "000111", "111000"];
  el.innerHTML = '<p class="widget-note">Six binary strings. ' +
    'Click any bit to flip it. The highlighted diagonal builds a ' +
    'seventh string that differs from row i at position i — so it ' +
    'cannot be on the list, however the list is written.</p>' +
    '<div class="cantor-grid" id="cw-grid"></div>' +
    '<div class="widget-out" id="cw-out"></div>';
  function render() {
    var anti = antiDiagonal(rows);
    var g = el.querySelector('#cw-grid');
    g.innerHTML = rows.map(function (row, i) {
      return '<div class="cantor-row">' + row.split("").map(function (b, j) {
        return '<button class="bit' + (i === j ? ' diag' : '') +
          '" data-i="' + i + '" data-j="' + j + '">' + b + '</button>';
      }).join("") + '</div>';
    }).join("") +
      '<div class="cantor-row anti">' + anti.split("").map(function (b) {
        return '<span class="bit anti-bit">' + b + '</span>';
      }).join("") + '</div>';
    g.querySelectorAll('.bit[data-i]').forEach(function (btn) {
      btn.addEventListener('click', function () {
        var i = parseInt(btn.getAttribute('data-i'), 10);
        var j = parseInt(btn.getAttribute('data-j'), 10);
        var row = rows[i].split("");
        row[j] = row[j] === '1' ? '0' : '1';
        rows[i] = row.join("");
        render();
      });
    });
    el.querySelector('#cw-out').innerHTML = 'Anti-diagonal: <strong>' +
      anti + '</strong> — differs from row 1 at position 1, row 2 ' +
      'at position 2, … row 6 at position 6. No list of binary ' +
      'strings can be complete.';
  }
  render();
}

function mountSieveWidget(el) {
  el.innerHTML = '<p class="widget-note">The sieve of ' +
    'Eratosthenes, run live: cross out multiples of each prime ' +
    'and what survives is prime. π(N) counts the primes up to N.</p>' +
    '<label>N <input type="range" id="sw-n" min="30" max="200" step="10" value="100">' +
    '<span id="sw-nv">100</span></label>' +
    '<div class="sieve-grid" id="sw-grid"></div>' +
    '<div class="widget-out" id="sw-out"></div>';
  function update() {
    var n = parseInt(el.querySelector('#sw-n').value, 10);
    el.querySelector('#sw-nv').textContent = n;
    var isP = sieve(n);
    var cells = "";
    for (var i = 2; i <= n; i++)
      cells += '<span class="sieve-cell' + (isP[i] ? ' prime' : '') +
        '">' + i + '</span>';
    el.querySelector('#sw-grid').innerHTML = cells;
    el.querySelector('#sw-out').innerHTML = 'π(' + n + ') = <strong>' +
      piCount(n) + '</strong> primes up to ' + n + '.';
  }
  el.querySelector('#sw-n').addEventListener('input', update);
  update();
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = {
    evidenceTrailHTML: evidenceTrailHTML, formalHTML: formalHTML,
    levelHTML: levelHTML, journeyHTML: journeyHTML,
    ancestryHTML: ancestryHTML, historyHTML: historyHTML,
    computationHTML: computationHTML, plainHTML: plainHTML,
    inspectorHTML: inspectorHTML, detailHTML: detailHTML,
    citationText: citationText, evPipsHTML: evPipsHTML,
    strengthBar: strengthBar, LAYER_META: LAYER_META,
    routeBadgeHTML: routeBadgeHTML,
    renderRouteCardHTML: renderRouteCardHTML,
    renderRouteCompareHTML: renderRouteCompareHTML,
    nextRouteSelection: nextRouteSelection,
    routesForCompare: routesForCompare,
    defaultRouteSelection: defaultRouteSelection,
    detailAltHTML: detailAltHTML,
    wireRouteCompare: wireRouteCompare,
    studySheetHTML: studySheetHTML,
    studySheetText: studySheetText
  };
}
