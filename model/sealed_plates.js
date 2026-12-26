/* MATHNET sealed Instrument Plates (v45, Gemini mandatory
 * 25 Dec 2026): bounded plate chrome (ID / status / Wrap /
 * Copy / Expand Plate), fullscreen Expand modal with slim
 * Return-to-Ledger bar, Established search Lab toggle
 * (default OFF), mobile (<640px) 1-hop local graph default.
 * Presentation only; no data is altered. Seal vermilion is
 * never used here: Lab plates are ochre-dashed, Lean/graph
 * plates are plate-cyan. */
(function () {
  "use strict";
  var LAB_ASSET = "assets/island-lab-v45.json";
  var plateSeq = 0;
  var modal = null, modalBody = null, modalReturn = null;
  var modalTitle = null, lastFocus = null, movedNode = null;
  var movedPlaceholder = null, labCache = null, labLoading = false;
  var localMode = "adjacency", localCentre = null;

  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;")
      .replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }
  function isMobile() {
    if (typeof window.innerWidth === "number" &&
        window.innerWidth > 0 && window.innerWidth < 640)
      return true;
    return !!(window.matchMedia &&
      window.matchMedia("(max-width:639px)").matches);
  }
  function ancestor(el, sel) {
    return el && el.closest ? el.closest(sel) : null;
  }
  function plateStatus(el) {
    if (ancestor(el, "#view-lab") || ancestor(el, ".lab-card") ||
        ancestor(el, ".lab-lean"))
      return { text: "UNREFEREED LAB", cls: "plate-status lab" };
    if (el.id === "graph-stage" || ancestor(el, "#graph-stage"))
      return { text: "LEAN-CHECKED ESTABLISHED",
               cls: "plate-status" };
    if (ancestor(el, "#view-lean") || ancestor(el, ".formal-lean") ||
        ancestor(el, ".term") || (el.className || "")
          .indexOf("lvl-code") >= 0)
      return { text: "LEAN-CHECKED", cls: "plate-status" };
    return { text: "INSTRUMENT PLATE", cls: "plate-status" };
  }
  function plateId(el) {
    if (el.id === "graph-stage") return "PLATE · GRAPH-ESTABLISHED";
    if (el.id) return "PLATE · " + el.id.toUpperCase();
    var host = ancestor(el, "[id]");
    if (host && host.id)
      return "PLATE · " + host.id.toUpperCase();
    plateSeq += 1;
    return "PLATE · CODE-" + plateSeq;
  }
  function copyText(text, btn) {
    function done(ok) {
      if (!btn) return;
      var old = btn.textContent;
      btn.textContent = ok ? "Copied" : "Copy failed";
      setTimeout(function () { btn.textContent = old; }, 1600);
    }
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(
        function () { done(true); },
        function () { done(false); });
      return;
    }
    try {
      var ta = document.createElement("textarea");
      ta.value = text;
      document.body.appendChild(ta);
      ta.select();
      var ok = document.execCommand &&
        document.execCommand("copy");
      document.body.removeChild(ta);
      done(!!ok);
    } catch (e) { done(false); }
  }
  function plateText(plate) {
    var pre = plate.querySelector("pre");
    if (pre) return pre.textContent;
    if (plate.id === "graph-stage") return graphSummary();
    return plate.textContent.replace(/\s+/g, " ").trim();
  }
  function titleOf(id) {
    if (typeof PROOFS !== "undefined")
      for (var i = 0; i < PROOFS.length; i++)
        if (PROOFS[i].id === id)
          return PROOFS[i].title.split(" — ")[0];
    if (typeof CONCEPTS !== "undefined")
      for (var j = 0; j < CONCEPTS.length; j++)
        if (CONCEPTS[j].id === id) return CONCEPTS[j].label;
    return id;
  }
  function neighbours(id) {
    var rests = [], rested = [];
    if (typeof EDGES === "undefined") return { rests: rests,
      rested: rested };
    EDGES.forEach(function (e) {
      if (e.from === id) rests.push(e);
      if (e.to === id) rested.push(e);
    });
    return { rests: rests, rested: rested };
  }
  function graphSummary() {
    var id = localCentre || "sqrt2";
    var n = neighbours(id);
    var lines = ["MATHNET Dependency Graph — 1-hop neighbourhood",
      "Centre: " + titleOf(id) + " (" + id + ")", "Rests on:"];
    n.rests.forEach(function (e) {
      lines.push("  " + titleOf(e.to) + " — " + e.label); });
    lines.push("Rested on by:");
    n.rested.forEach(function (e) {
      lines.push("  " + titleOf(e.from) + " — " + e.label); });
    return lines.join("\n");
  }

  /* ---- Expand Plate modal ---- */
  function ensureModal() {
    if (modal) return modal;
    modal = document.createElement("div");
    modal.id = "plate-modal";
    modal.className = "plate-modal";
    modal.setAttribute("role", "dialog");
    modal.setAttribute("aria-modal", "true");
    modal.setAttribute("aria-labelledby", "plate-modal-title");
    modal.hidden = true;
    modal.innerHTML =
      '<div class="plate-modal-bar">' +
      '<button type="button" id="plate-modal-return" ' +
      'class="plate-modal-return">\u2190 Return to Ledger</button>' +
      '<span id="plate-modal-title" class="plate-modal-title">' +
      '</span></div>' +
      '<div id="plate-modal-body" class="plate-modal-body"></div>';
    document.body.appendChild(modal);
    modalBody = modal.querySelector("#plate-modal-body");
    modalTitle = modal.querySelector("#plate-modal-title");
    modalReturn = modal.querySelector("#plate-modal-return");
    modalReturn.addEventListener("click", closePlate);
    modal.addEventListener("keydown", function (ev) {
      if (ev.key === "Escape") { ev.preventDefault(); closePlate(); }
      if (ev.key === "Tab") {
        var f = modal.querySelectorAll(
          "button, [href], input, select, textarea, " +
          "[tabindex]:not([tabindex='-1'])");
        if (!f.length) return;
        var first = f[0], last = f[f.length - 1];
        if (ev.shiftKey && document.activeElement === first) {
          ev.preventDefault(); last.focus();
        } else if (!ev.shiftKey &&
                   document.activeElement === last) {
          ev.preventDefault(); first.focus();
        }
      }
    });
    return modal;
  }
  function openPlate(plate, trigger) {
    ensureModal();
    lastFocus = trigger || document.activeElement;
    var head = plate.querySelector("[data-plate-head]");
    modalTitle.textContent = head
      ? head.querySelector(".plate-id").textContent + " · " +
        head.querySelector(".plate-status").textContent
      : "Instrument Plate";
    modalBody.innerHTML = "";
    if (plate.id === "graph-stage") {
      /* Move the live stage in: full graph only lives here
       * on mobile, and stays interactive on desktop. */
      movedPlaceholder = document.createElement("span");
      movedPlaceholder.className = "plate-home-marker";
      movedPlaceholder.hidden = true;
      plate.parentNode.insertBefore(movedPlaceholder, plate);
      movedNode = plate;
      plate.classList.remove("graph-mobile-collapsed");
      plate.setAttribute("data-full-graph", "true");
      modalBody.appendChild(plate);
    } else {
      var clone = document.createElement("div");
      clone.className = plate.className + " plate-modal-clone";
      clone.innerHTML = plate.innerHTML;
      clone.querySelectorAll("[id]").forEach(function (n) {
        n.removeAttribute("id"); });
      var ch = clone.querySelector("[data-plate-head]");
      if (ch) ch.parentNode.removeChild(ch);
      modalBody.appendChild(clone);
    }
    modal.hidden = false;
    document.body.classList.add("plate-modal-open");
    if (window.MathnetGraph && movedNode &&
        MathnetGraph.scheduleDraw) MathnetGraph.scheduleDraw();
    modalReturn.focus();
  }
  function closePlate() {
    if (!modal || modal.hidden) return;
    if (movedNode && movedPlaceholder &&
        movedPlaceholder.parentNode) {
      movedNode.removeAttribute("data-full-graph");
      movedPlaceholder.parentNode.insertBefore(
        movedNode, movedPlaceholder);
      movedPlaceholder.parentNode.removeChild(movedPlaceholder);
      movedNode = null; movedPlaceholder = null;
      applyMobileGraph();
      if (window.MathnetGraph && MathnetGraph.scheduleDraw)
        MathnetGraph.scheduleDraw();
    }
    modal.hidden = true;
    modalBody.innerHTML = "";
    document.body.classList.remove("plate-modal-open");
    if (lastFocus && lastFocus.focus) lastFocus.focus();
    lastFocus = null;
  }
  document.addEventListener("keydown", function (ev) {
    if (ev.key === "Escape" && modal && !modal.hidden)
      closePlate();
  });

  /* ---- Plate chrome ---- */
  function enhancePlate(plate) {
    if (!plate || plate.getAttribute("data-plated")) return;
    plate.setAttribute("data-plated", "true");
    plate.classList.add("instrument-plate");
    var st = plateStatus(plate);
    var head = null;
    for (var ci = 0; ci < plate.childNodes.length; ci++) {
      var ch0 = plate.childNodes[ci];
      if (ch0.classList && ch0.classList.contains("term-head"))
        head = ch0;
    }
    if (!head || head.parentNode !== plate) {
      head = document.createElement("div");
      head.className = "plate-head";
      plate.insertBefore(head, plate.firstChild);
    } else {
      head.classList.add("plate-head");
    }
    head.setAttribute("data-plate-head", "true");
    var idSpan = document.createElement("span");
    idSpan.className = "plate-id";
    idSpan.textContent = plateId(plate);
    var stSpan = document.createElement("span");
    stSpan.className = "plate-status" + (st.cls.indexOf("lab") >= 0 ? " lab" : "");
    stSpan.textContent = st.text;
    var actions = document.createElement("span");
    actions.className = "plate-actions";
    actions.innerHTML =
      '<button type="button" class="plate-btn" data-plate-wrap aria-pressed="true">Wrap</button>' +
      '<button type="button" class="plate-btn" data-plate-copy>Copy</button>' +
      '<button type="button" class="plate-btn" data-plate-expand>Expand Plate</button>';
    head.appendChild(idSpan);
    head.appendChild(stSpan);
    head.appendChild(actions);
    actions.querySelector("[data-plate-wrap]")
      .addEventListener("click", function () {
        var off = plate.classList.toggle("plate-nowrap");
        this.setAttribute("aria-pressed", off ? "false" : "true");
      });
    actions.querySelector("[data-plate-copy]")
      .addEventListener("click", function () {
        copyText(plateText(plate), this); });
    actions.querySelector("[data-plate-expand]")
      .addEventListener("click", function () {
        openPlate(plate, this); });
  }
  function enhanceAll(root) {
    var scope = root && root.querySelectorAll ? root : document;
    var stage = document.getElementById("graph-stage");
    if (stage) enhancePlate(stage);
    scope.querySelectorAll(".term").forEach(enhancePlate);
    scope.querySelectorAll("pre").forEach(function (pre) {
      if (ancestor(pre, ".instrument-plate")) return;
      if (ancestor(pre, "#plate-modal")) return;
      var wrap = document.createElement("div");
      wrap.className = "plate-wrapbox";
      pre.parentNode.insertBefore(wrap, pre);
      wrap.appendChild(pre);
      enhancePlate(wrap);
    });
  }

  /* ---- Established search Lab toggle ---- */
  function labItemsFromDom() {
    var cards = document.querySelectorAll(".lab-card");
    if (!cards.length) return null;
    var out = [];
    cards.forEach(function (c) {
      var h = c.querySelector("h3");
      out.push({ id: (c.id || "").replace(/^lab-/, ""),
        title: h ? h.textContent : c.id,
        hay: c.textContent.toLowerCase() });
    });
    return out;
  }
  function loadLabItems(cb) {
    var dom = labItemsFromDom();
    if (dom) { labCache = dom; cb(dom); return; }
    if (labCache) { cb(labCache); return; }
    if (labLoading) return;
    labLoading = true;
    fetch(LAB_ASSET).then(function (r) {
      if (!r.ok) throw new Error("HTTP " + r.status);
      return r.text();
    }).then(function (text) {
      var html = text;
      try { html = JSON.parse(text); } catch (e) { /* raw */ }
      var out = [];
      var re = /<article class="lab-card" id="lab-([^"]+)"[\s\S]*?<h3>([\s\S]*?)<\/h3>/g;
      var m;
      while ((m = re.exec(html))) {
        out.push({ id: m[1],
          title: m[2].replace(/<[^>]+>/g, ""),
          hay: (m[1] + " " + m[2]).toLowerCase() });
      }
      labCache = out; labLoading = false; cb(out);
    }).catch(function () {
      labLoading = false; cb(null);
    });
  }
  function initLabToggle() {
    var q = document.getElementById("cat-q");
    var facets = document.querySelector(".mono-facets");
    if (!q || !facets ||
        document.getElementById("cat-include-lab")) return;
    var label = document.createElement("label");
    label.className = "sealed-lab-toggle";
    label.innerHTML =
      '<input type="checkbox" id="cat-include-lab"> ' +
      'Include Unrefereed Lab' +
      '<span class="sealed-lab-note">Established search ' +
      'excludes the Lab by default</span>';
    facets.appendChild(label);
    var box = document.createElement("div");
    box.id = "cat-lab-results";
    box.className = "cat-lab-results";
    box.setAttribute("aria-live", "polite");
    box.hidden = true;
    facets.parentNode.insertBefore(box, facets.nextSibling);
    var toggle = label.querySelector("#cat-include-lab");
    function render() {
      if (!toggle.checked) {
        box.hidden = true; box.innerHTML = ""; return;
      }
      var needle = (q.value || "").trim().toLowerCase();
      box.hidden = false;
      if (!needle) {
        box.innerHTML = '<p class="cat-lab-head">' +
          '◇ UNREFEREED LAB — type above to search Lab ' +
          'items. They never enter the Established ' +
          'catalogue or its count.</p>';
        return;
      }
      box.innerHTML = '<p class="cat-lab-head">' +
        '◇ UNREFEREED LAB — searching…</p>';
      loadLabItems(function (items) {
        if (!toggle.checked) return;
        if (!items) {
          box.innerHTML = '<p class="cat-lab-head">' +
            '◇ UNREFEREED LAB — Lab index unavailable ' +
            '(asset failed to load).</p>';
          return;
        }
        var hits = items.filter(function (it) {
          return it.hay.indexOf(needle) >= 0; }).slice(0, 20);
        box.innerHTML = '<p class="cat-lab-head">' +
          '◇ UNREFEREED LAB — ' + hits.length +
          ' match' + (hits.length === 1 ? "" : "es") +
          ', excluded from Established</p>' +
          (hits.length
            ? '<ul class="cat-lab-list">' + hits.map(
                function (it) {
                  return '<li><a href=' + '"#' + 'lab=' + esc(it.id) +
                    '">' + esc(it.id) + ' · ' + esc(it.title) +
                    '</a> <span class="unref-badge">' +
                    'Unrefereed</span></li>';
                }).join("") + "</ul>"
            : '<p>No Lab item matches that search.</p>');
      });
    }
    toggle.addEventListener("change", render);
    q.addEventListener("input", render);
  }

  /* ---- Mobile graph: 1-hop local neighbourhood ---- */
  function proofPath(id) {
    var memo = {};
    function best(node, seen) {
      if (memo[node]) return memo[node];
      var out = [node], bestTail = [];
      neighbours(node).rests.forEach(function (e) {
        if (seen[e.to]) return;
        seen[e.to] = true;
        var tail = best(e.to, seen);
        delete seen[e.to];
        if (tail.length > bestTail.length) bestTail = tail;
      });
      out = out.concat(bestTail);
      memo[node] = out;
      return out;
    }
    var seen = {}; seen[id] = true;
    return best(id, seen);
  }
  function renderLocal() {
    var body = document.getElementById("graph-local-body");
    if (!body || !localCentre) return;
    var centre = document.getElementById("graph-local-centre");
    if (centre && centre.value !== localCentre) {
      if (!centre.querySelector(
            'option[value="' + localCentre + '"]')) {
        var opt = document.createElement("option");
        opt.value = localCentre;
        opt.textContent = titleOf(localCentre);
        centre.appendChild(opt);
      }
      centre.value = localCentre;
    }
    function btn(id, rel) {
      return '<li><button type="button" class="graph-local-node" ' +
        'data-local-node="' + esc(id) + '">' + esc(titleOf(id)) +
        (rel ? ' <span class="graph-local-rel">' + esc(rel) +
          "</span>" : "") + "</button></li>";
    }
    if (localMode === "path") {
      var path = proofPath(localCentre);
      body.innerHTML =
        '<p class="graph-local-head">Proof Path — longest ' +
        'recorded dependency chain from ' +
        esc(titleOf(localCentre)) + " (" + path.length +
        ' steps)</p><ol class="graph-local-list">' +
        path.map(function (id) { return btn(id, ""); }).join("") +
        "</ol>";
    } else {
      var n = neighbours(localCentre);
      body.innerHTML =
        '<p class="graph-local-head">1-hop neighbourhood of ' +
        esc(titleOf(localCentre)) + "</p>" +
        '<h4>Rests on (' + n.rests.length + ')</h4>' +
        '<ul class="graph-local-list">' +
        (n.rests.map(function (e) {
          return btn(e.to, e.label); }).join("") ||
          "<li>Nothing recorded — a foundation.</li>") +
        "</ul><h4>Rested on by (" + n.rested.length +
        ')</h4><ul class="graph-local-list">' +
        (n.rested.map(function (e) {
          return btn(e.from, e.label); }).join("") ||
          "<li>Nothing recorded rests on it yet.</li>") +
        "</ul>";
    }
    body.querySelectorAll("[data-local-node]")
      .forEach(function (b) {
        b.addEventListener("click", function () {
          localCentre = b.getAttribute("data-local-node");
          renderLocal();
          if (window.MathnetGraph && MathnetGraph.focusNode)
            MathnetGraph.focusNode(localCentre);
        });
      });
  }
  function initMobileGraph() {
    var stage = document.getElementById("graph-stage");
    if (!stage || document.getElementById("graph-mobile-local"))
      return;
    if (!localCentre)
      localCentre = (typeof selectedId !== "undefined" &&
        selectedId) || "sqrt2";
    var panel = document.createElement("div");
    panel.id = "graph-mobile-local";
    panel.className = "graph-mobile-local";
    var opts = "";
    if (typeof PROOFS !== "undefined")
      opts = PROOFS.map(function (p) {
        return '<option value="' + esc(p.id) + '"' +
          (p.id === localCentre ? " selected" : "") + ">" +
          esc(p.title.split(" — ")[0]) + "</option>";
      }).join("");
    panel.innerHTML =
      '<div class="graph-local-bar" role="group" ' +
      'aria-label="Mobile graph view">' +
      '<button type="button" id="graph-mode-adjacency" ' +
      'aria-pressed="true">Adjacency List</button>' +
      '<button type="button" id="graph-mode-path" ' +
      'aria-pressed="false">Proof Path</button>' +
      '<button type="button" id="graph-mobile-expand">' +
      'Expand Plate</button></div>' +
      '<label class="graph-local-centre-label">Centre ' +
      '<select id="graph-local-centre">' + opts +
      "</select></label>" +
      '<div id="graph-local-body"></div>' +
      '<p class="graph-local-note">Full graph opens only ' +
      'in Expand Plate on small screens.</p>';
    stage.parentNode.insertBefore(panel, stage);
    function setMode(mode) {
      localMode = mode;
      panel.querySelector("#graph-mode-adjacency")
        .setAttribute("aria-pressed",
          mode === "adjacency" ? "true" : "false");
      panel.querySelector("#graph-mode-path")
        .setAttribute("aria-pressed",
          mode === "path" ? "true" : "false");
      renderLocal();
    }
    panel.querySelector("#graph-mode-adjacency")
      .addEventListener("click", function () {
        setMode("adjacency"); });
    panel.querySelector("#graph-mode-path")
      .addEventListener("click", function () {
        setMode("path"); });
    panel.querySelector("#graph-mobile-expand")
      .addEventListener("click", function () {
        openPlate(stage, this); });
    panel.querySelector("#graph-local-centre")
      .addEventListener("change", function () {
        localCentre = this.value; renderLocal(); });
    renderLocal();
    applyMobileGraph();
  }
  function applyMobileGraph() {
    var stage = document.getElementById("graph-stage");
    var panel = document.getElementById("graph-mobile-local");
    if (!stage) return;
    var mobile = isMobile();
    if (panel) panel.hidden = !mobile;
    if (!movedNode)
      stage.classList.toggle("graph-mobile-collapsed", mobile);
    stage.setAttribute("data-graph-default",
      mobile ? "local-1hop" : "full");
  }

  function init() {
    enhanceAll(document);
    initLabToggle();
    initMobileGraph();
    applyMobileGraph();
    if (typeof window.onSelectNode === "function" &&
        !window.onSelectNode._sealedWrapped) {
      var orig = window.onSelectNode;
      window.onSelectNode = function (id) {
        localCentre = id; renderLocal();
        return orig.apply(this, arguments);
      };
      window.onSelectNode._sealedWrapped = true;
    }
    window.addEventListener("resize", applyMobileGraph);
    if (window.MutationObserver && document.body) {
      var pending = false;
      new MutationObserver(function (records) {
        var relevant = !records || records.some(function (r) {
          return r.addedNodes && Array.prototype.some.call(
            r.addedNodes, function (n) {
              return n.nodeType === 1 && (n.tagName === "PRE" ||
                (n.querySelector && n.querySelector(
                  "pre, .term, #cat-q, #graph-stage")));
            });
        });
        if (!relevant || pending) return;
        pending = true;
        setTimeout(function () {
          pending = false;
          enhanceAll(document);
          initLabToggle();
          initMobileGraph();
        }, 60);
      }).observe(document.body,
        { childList: true, subtree: true });
    }
  }
  window.SealedPlates = {
    enhanceAll: enhanceAll, openPlate: openPlate,
    closePlate: closePlate, isMobile: isMobile,
    applyMobileGraph: applyMobileGraph,
    renderLocal: renderLocal,
    setCentre: function (id) {
      localCentre = id; renderLocal(); },
    getCentre: function () { return localCentre; }
  };
  if (document.readyState === "loading")
    document.addEventListener("DOMContentLoaded", init);
  else init();
})();
