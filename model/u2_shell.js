/* MATHNET U2 shell wiring (v29b): visible Full Map
 * buttons (Q1 ruling: the button was deferred to U2;
 * #view=map wired in U1). Universe Home wiring is
 * paused pending the 12 Dec redesign round. */
(function () {
  "use strict";
  document.querySelectorAll("[data-fullmap-btn]")
    .forEach(function (b) {
      b.addEventListener("click", function () {
        if (typeof showView === "function")
          showView("universe");
        if (window.MathnetGraph &&
            typeof MathnetGraph.focusGraphStage === "function")
          MathnetGraph.focusGraphStage();
        if (typeof setHash === "function") setHash("#view=map");
        var stage = document.getElementById("graph-stage");
        if (stage) stage.scrollIntoView({ block: "start" });
      });
    });
  var kb = document.getElementById("obs-pill-knockout");
  if (kb) kb.addEventListener("click", function () {
    if (window.MathnetGraph) {
      MathnetGraph.setKnockout("bezout");
      MathnetGraph.focusNode("bezout");
    }
    var st = document.getElementById("graph-stage");
    if (st) st.scrollIntoView({ block: "start" });
  });
})();
