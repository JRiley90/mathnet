/* MATHNET Ask-box wiring (Cycle 20): DOM glue for the
 * deterministic query engine (model/query_engine.js). Answers are
 * computed from PROOFS/EDGES/CONCEPTS/TARGET_QUEUE only. */
"use strict";

function askData() {
  return { proofs: PROOFS, edges: EDGES, concepts: CONCEPTS,
    targetQueue: TARGET_QUEUE };
}

/* Theme Increment: verified starter queries offered under
 * a refusal (spec (d)4) — each is one of the shipped
 * ask-examples, so every starter is guaranteed answerable
 * from the recorded graph. */
var ASK_STARTERS = [
  "Explain Cantor's Theorem at level 1",
  "What does the Fundamental Theorem of Arithmetic depend on?",
  "Which theorems are most foundational?"
];

function renderAnswer(ans) {
  var box = document.getElementById('ask-answer');
  if (!box) return;
  var html = '<h4>' + escHTML(ans.title) + '</h4>';
  ans.lines.forEach(function (l) {
    html += '<p>' + escHTML(l) + '</p>';
  });
  if (ans.kind === 'refusal') {
    /* The refusal text above stays verbatim (query_engine);
       starters show what MATHNET can answer. */
    html = '<div class="ask-refusal">' + html +
      '<div class="ask-starters">' + ASK_STARTERS.map(
        function (q) {
          return '<button data-ask-starter="' + escHTML(q) +
            '">' + escHTML(q) + '</button>';
        }).join("") + '</div></div>';
  }
  if (ans.links && ans.links.length) {
    html += '<div class="chips">' + ans.links.map(function (l) {
      return '<button class="chip" data-ask-goto="' + l.id + '">' +
        escHTML(l.label) + '</button>';
    }).join("") + '</div>';
  }
  if (ans.citations && ans.citations.length) {
    html += '<p class="citations">Derived from records: ' +
      ans.citations.map(escHTML).join(", ") + '</p>';
  }
  box.innerHTML = html;
  box.querySelectorAll('[data-ask-starter]').forEach(function (b) {
    b.addEventListener('click', function () {
      var input = document.getElementById('ask-input');
      if (input) input.value = b.getAttribute('data-ask-starter');
      askSubmit(b.getAttribute('data-ask-starter'));
    });
  });
  box.querySelectorAll('[data-ask-goto]').forEach(function (b) {
    b.addEventListener('click', function () {
      openDetail(b.getAttribute('data-ask-goto'), 'graph');
    });
  });
}

function askSubmit(q) {
  /* v45a: gate only explain queries (qExplain reads lazy
     levels/proofSteps); every other Ask form is inline-only
     and must not fetch the detail asset. Fail safe: if the
     predicate is missing, gate everything. */
  var needsDetail = (typeof queryNeedsEstablishedDetail ===
    "function") ? queryNeedsEstablishedDetail(q) : true;
  if (!needsDetail || __estDetailLoaded) {
    renderAnswer(answerQuery(askData(), q));
    return;
  }
  var box = document.getElementById('ask-answer');
  if (box) box.innerHTML = '<p class="mount-loading" ' +
    'role="status">Loading proof detail\u2026</p>';
  ensureEstablishedDetail().then(function () {
    renderAnswer(answerQuery(askData(), q));
  }).catch(function () {
    if (box) box.innerHTML = '<p>Proof detail could not ' +
      'load — check your connection and ask again.</p>';
  });
}

(function () {
  var input = document.getElementById('ask-input');
  var btn = document.getElementById('ask-btn');
  if (!input || !btn) return;
  btn.addEventListener('click', function () { askSubmit(input.value); });
  input.addEventListener('keydown', function (e) {
    if (e.key === 'Enter') askSubmit(input.value);
  });
  document.querySelectorAll('[data-ask-example]').forEach(function (b) {
    b.addEventListener('click', function () {
      input.value = b.getAttribute('data-ask-example');
      askSubmit(input.value);
    });
  });
})();
