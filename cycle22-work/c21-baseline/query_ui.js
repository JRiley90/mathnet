/* MATHNET Ask-box wiring (Cycle 20): DOM glue for the
 * deterministic query engine (model/query_engine.js). Answers are
 * computed from PROOFS/EDGES/CONCEPTS/TARGET_QUEUE only. */
"use strict";

function askData() {
  return { proofs: PROOFS, edges: EDGES, concepts: CONCEPTS,
    targetQueue: TARGET_QUEUE };
}

function renderAnswer(ans) {
  var box = document.getElementById('ask-answer');
  if (!box) return;
  var html = '<h4>' + escHTML(ans.title) + '</h4>';
  ans.lines.forEach(function (l) {
    html += '<p>' + escHTML(l) + '</p>';
  });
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
  box.querySelectorAll('[data-ask-goto]').forEach(function (b) {
    b.addEventListener('click', function () {
      openDetail(b.getAttribute('data-ask-goto'), 'graph');
    });
  });
}

function askSubmit(q) {
  renderAnswer(answerQuery(askData(), q));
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
