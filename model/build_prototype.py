#!/usr/bin/env python3
"""MATHNET Step 1 — build_prototype.py.

Generates the prototype HTML from the relational model
(mathnet-model-v1.json) using the on-disk export
(workspace/your_files/mathnet-mathematical-intelligence-network/mathnet-mathematical-intelligence-network.html)
as the template.

  python3 build_prototype.py

Writes: generated-prototype-v29a.html (next to this file; Revamp
U1 navigation shell + lazy islands; Cycle 24
Increment 4 admits the Prime Number Theorem and Dirichlet's
theorem on primes in arithmetic progressions (40 -> 42) and
replaces the white-box Banzai avatar with the transparent
cut-out everywhere he appears; Increment 3 admitted Batch A;
Increment 2 deepened the Riemann Hypothesis record — verified
Level 3 checking account, community-certification L3/L4 honesty
branch, arithmetic-consequence sources; Increment 1 added the
copyright/licence footer and the public proof submission
channel)
Rules:
  * The model is the source of truth for PROOFS / CONCEPTS / EDGES / POS /
    SHORT_LABEL / LEVELS. The template HTML is never hand-edited.
  * Re-applies the §19.1 (build v4) back-nav fix, which lives in the
    artifact only — the v3 export does NOT contain it.
  * Every patch must match exactly once, or the build FAILS.
  * Cycle 4: the footer surfaces the latest Lean verification re-run
    from lean-test/runs/latest.json (spec §4.5), and step 13 writes
    to a temp file first — a failed suite never leaves a broken
    output on disk as if shipped.
  * Cycle 6: the latest-run line is load-bearing (spec §3.6/§4.5,
    error-state policy). If latest.json is missing, malformed or
    SHA-mismatched the build FAILS LOUDLY and ships nothing. If the
    latest run is ERROR/FAIL the page renders a prominent top-of-page
    banner and qualifies the footer verification-runs count, so no
    per-proof "Formal Lean verification: present" row stands
    unqualified beside a non-PASS latest run.
  * Cycle 8: ERROR and FAIL are different policies (spec §3.6/§4.5).
    ERROR keeps the banner + qualified footer. FAIL REFUSES the build
    (exit 1, ships nothing) while any formal proof still claims
    verification_status == "verified" in the model — a FAIL build is
    only possible once every affected proof has already been flipped
    to failed, so a refuted proof can never be shipped beside a
    "verified" label. The FAIL banner (reachable only in that
    already-flipped state) reads "verification FAILED", not
    "verification status unconfirmed".
  * Cycle 10: the FAIL refusal (step 12b) also fires when any
    proof with a formalisation still shows dimension 3
    ("Formal Lean verification") as "present" — flipping the
    formal proof's status alone is not enough; the dimension the
    page actually displays must be flipped to "absent" with it.
    And proof_js() derives "checkTag" from dimension 3 ("lean"
    iff present, else "none") instead of hardcoding "lean", so a
    flipped proof no longer appears under the page's Lean filter
    or with a Lean badge.
  * Cycle 12: all data paths resolve from this file's own location
    (CWD-independent — CI runs the generator from the repo root,
    and the bare relative paths used to die there); the footer
    model counts are derived from the model, never hardcoded, so
    admitting theorem #5 does not break the build; and the FAIL
    banner / footer note no longer claim "Formal Lean
    verification: present" rows exist — in the FAIL state there
    are none (step 12b refuses to build until every formalised
    proof's dimension 3 reads "absent"), so the wording now says
    the rows read "absent".
  * Cycle 13: the LEVELS visit arrays are derived from the model's
    pathways (no more hand-edited template for a new theorem), new
    dependency edges fall back to a centred label position, and the
    output is v14 (Euclid's lemma admitted — six theorems).
  * Cycle 15: POS keys are emitted with json.dumps (quoted strings) —
    the old unquoted emission shipped `euclid-lemma:{...}`, invalid
    JavaScript that broke the whole app UI in a browser; and the
    output is v16 (Fermat's Little Theorem admitted — eight theorems).
  * Cycle 17: touch node drag (touchstart/touchmove/touchend drive the
    same drag as the mouse path); R12 accepts the zero-axiom phrasing;
    R14 proofCount is derived from the model; new EDGE_POS entries for
    the two Wave 1 completion edges; output is v17 (code + test work
    for Wave 1 completion — the two theorem admissions land once the
    Lean pipeline re-runs).
  * Cycle 18: the geometric-series field value is corrected in the
    MODEL ("Algebra" -> "Algebra & series", Gemini Cycle 18 verdict)
    and R15 asserts field/filter-option parity so it cannot recur;
    the hover preview card is clamped inside the graph stage (the
    v16 live check found it clipped at the left edge); EDGE_POS is
    retuned so edge labels neither overlap each other nor are
    crossed by other lines, and node labels gain a paint-order halo
    so lines no longer strike through them; mobile graph usability
    (MN-BL-17, all scoped under the 860px breakpoint): larger label
    fonts + a centred initial zoom (titles >=11px at 390px), pinch
    zoom, invisible node tap targets, 1:1 pan tracking, page-scroll
    pass-through at default zoom, and the detail panel scrolls into
    view on node tap. Output stays v17 (rebuilt, new SHA).
  * Cycle 18b: the Cycle 18 centred initial zoom made narrow labels
    readable but silently cropped the graph (11 of 15 nodes
    off-screen at 390px) and letterboxed inside the 520px stage.
    Step 17 replaces it with a portrait re-layout under the 860px
    breakpoint: a narrow viewBox + rule-derived node positions
    (model/narrow_layout.py — columns by field, rows by level,
    concepts packed into a top band), tuned narrow edge-label
    positions, and a stage aspect-ratio matching the narrow
    viewBox, so at 390px every node is visible at load with
    titles >=11px and no letterbox. Desktop layout, positions and
    label sizes are unchanged. R16 verifies the narrow geometry
    the way R13 verifies desktop. Output stays v17 (rebuilt).
  * Cycle 19 (Wave 2 Batch 1 + Gemini's Upgrade Blueprint):
    three admissions (Pigeonhole Principle, Binomial Theorem,
    Cantor's Theorem -> 13 theorems, 14 formal proofs); the
    three graph bugs fixed (zoom buttons zoom about the stage
    centre via pinchView, pinch divide-by-zero guarded, narrow
    default-zoom page scroll no longer drifts the view); the
    narrow stage drops max-height:92vh (the page scrolls
    naturally; R16 asserts the cap is absent); concept packing
    accounts for sub width; filter/search options are derived
    from the model's fields (R15 tightened to set equality);
    UX bundle — clickable Builds-on/Used-by chips + ancestry
    theorem links, active-chain banner, cursor-centred wheel
    zoom, Explore counter, MN-BL-08 keyboard navigation
    (tabindex/role/aria-label, Enter/Space, Escape), URL hash
    deep-linking (#proof= / #view=), Copy buttons on formal
    Lean statements + Lean Centre blocks, panel reset on
    highlight clear, stronger chain edges, wider edge hit
    lines; R13 strengthened (glyph-extent boxes, 2-unit margin,
    non-incident line-vs-node-label crossings are hard on
    desktop and bounded on narrow, halo CSS asserted) with
    EDGE_POS / NARROW_EDGE_POS retuned to zero hard violations.
    Output is v18.
  * Cycle 19 integration (Jake's directives 6 Dec 2026
    ~12:55pm / ~1:04pm / ~1:05pm / ~1:27pm): extreme-purity
    repositioning (title "MATHNET — The Mathematical
    Intelligence Network", subtitle "A living map of only what
    has been proven.", permanent status bar with derived
    counts / evidence depth / last-verification timestamp,
    Jake's manifesto verbatim in Explore); the Research Lab
    (39 unrefereed preprints from From Grokking to Geometry,
    quarantined in their own view, R17); AI/SI Breakthroughs
    (14 sourced milestones, each introduced by a Banzai
    speech bubble, R18); Banzai's avatar in the header
    (embedded once as a CSS data URI). The canonical model is
    untouched — no regeneration. Output is v19.
"""
import datetime
import hashlib
import json
import os
import re
import sys
from pathlib import Path

_HERE = Path(__file__).resolve().parent
# Cycle 12 (CI observation, runs #1–#4): MODEL / TEMPLATE / OUT used
# to be bare relative paths, so the generator only worked when run
# from model/. They are now resolved from this file's own location,
# so the generator works from ANY working directory.
MODEL = str(_HERE / "mathnet-model-v1.json")
# RSI-47 (U2): repo-local TEMPLATE resolution first — the
# clean-room CI rebuild must not depend on the operator
# VM your_files export path. The your_files path remains
# a local fallback only.
_REPO_TEMPLATE = (_HERE.parent / "cycle24-work" / "base-template"
                  / "mathnet-mathematical-intelligence-network.html")
TEMPLATE = str(_REPO_TEMPLATE.resolve()) if _REPO_TEMPLATE.exists() else str(
    (_HERE / "../../../your_files/mathnet-mathematical-intelligence-network/mathnet-mathematical-intelligence-network.html").resolve())
OUT = "generated-prototype-v45.html"

m = json.load(open(MODEL))
html = open(TEMPLATE).read()
# v33 blueprint: remove cyan-faint graph glow from template stage
html = html.replace("radial-gradient(700px 380px at 55% 40%,var(--cyan-faint),transparent 65%),", "")

# ---- Cycle 20: six-layer evidence model (Gemini audit Part 2(a)) ----
if str(_HERE) not in sys.path:
    sys.path.insert(0, str(_HERE))
import evidence_layers as _el
import graph_layout as _graph_layout
import learn_guide as _lg  # Cycle 23: Beginner's Guide content

_COMP_RUN = json.loads((_HERE / "comp-checks-run.json")
                       .read_text(encoding="utf-8"))
_COMP_SCRIPT_SHA = hashlib.sha256(
    (_HERE / "run_comp_checks.py").read_bytes()).hexdigest()
assert _COMP_RUN.get("script_sha256") == _COMP_SCRIPT_SHA, (
    "comp-checks-run.json is stale: its script_sha256 does not "
    "match model/run_comp_checks.py — re-run the checks")
_C20_STATS_ALL = _el.collection_stats(m, _COMP_RUN)
_STATS = _C20_STATS_ALL["per_theorem"]
_not_est = [tid for tid, s in _STATS.items()
            if s["gate"] == "NOT_ESTABLISHED"]
assert not _not_est, (
    "ESTABLISHED GATE REFUSAL (Cycle 20): theorem(s) "
    + ", ".join(_not_est)
    + " fail the L1+L2+L3 gate and must not render as "
      "Established. Fix the record or withdraw the theorem; "
      "the build refuses to ship it.")
_MEAN_DEPTH = _C20_STATS_ALL["mean_depth"]
_MEAN_STRENGTH = _C20_STATS_ALL["mean_strength"]
_EST_COUNT = _C20_STATS_ALL["established"]
_CHALLENGED = sum(1 for s in _STATS.values()
                  if s["gate"] == "UNDER_CHALLENGE")

_DEPTHS = _el.foundational_depths(m)

_MATHLIB_REV = "fc4f59e577feb1a4956671bc04ac18aaaf8cd842"
_LEAN_CORE_COMMIT = "611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9"
def _is_lean_core(f):
    return f.get("declaration_home") == "lean_core"
def _github_url(f):
    if f.get("declaration_home") == "external_comparator_checked":
        # v34 Q1-A: vetted statement lives externally
        # (leanprover/lean-eval); the pinned challenge URL is
        # the only honest View-in-Lean link.
        return f["challenge_url"]
    if _is_lean_core(f):
        return ("https://github.com/leanprover/lean4/"
                f"blob/{_LEAN_CORE_COMMIT}/src/{f['mathlib_file']}"
                f"#L{f['mathlib_line']}")
    return ("https://github.com/leanprover-community/mathlib4/"
            f"blob/{_MATHLIB_REV}/{f['mathlib_file']}"
            f"#L{f['mathlib_line']}")
def _docs_url(f):
    if f.get("declaration_home") == "external_comparator_checked":
        return None  # no Mathlib doc-gen4 page (v34 Q1-A)
    if f.get("declaration_home") == "mathlib_wanted":
        # Mathlib's Wanted/ statements (proof_wanted targets)
        # have no doc-gen4 page; the pinned GitHub permalink
        # is the only honest link (Cycle 23, Poincaré).
        return None
    # doc-gen4 serves module pages at SLASH paths for both
    # Mathlib and Init (Lean core) modules — verified live
    # 6 Dec 2026 (Cycle 22 live-fix): the dot form
    # (Init.Data.Nat.Div.Basic.html) 404s, the slash form
    # (Init/Data/Nat/Div/Basic.html#Nat.div_add_mod) serves.
    # The docs site tracks the latest toolchain, so this link
    # is a convenience; _github_url is the pinned,
    # version-exact reference.
    _p = f["mathlib_file"][:-5] \
        if f["mathlib_file"].endswith(".lean") \
        else f["mathlib_file"]
    return ("https://leanprover-community.github.io/mathlib4_docs/"
            f"{_p}.html#{f['mathlib_declaration']}")

# Pilot L3 corrections (WS-C verified against fc4f59e; Gemini's
# sqrt2 multiplicity claim was false — see cycle-20-log).
# Cycle 24 Increment 2: RH deepening. Every claim below was
# verified against primary sources on 7 Dec 2026 (Sutherland's
# grh/shortgrh verification pages, the Lean FRO + Mathlib
# Initiative joint statement, Robin1984 + schoenfeld-rh-lean
# repositories, Schoenfeld 1976; sigma arithmetic recomputed).
# Corrections to Gemini's draft are recorded in cycle-24-log.md
# section 2 (Schoenfeld attribution, pp.all scope, code lines).
_PILOT_L3 = {
    "riemann-hypothesis": (
        "<strong>Formal specification.</strong> Mathlib defines "
        "<code>def RiemannHypothesis : Prop := ∀ (s : ℂ) "
        "(_ : riemannZeta s = 0) (_ : ¬∃ n : ℕ, "
        "s = -2 * (n + 1)) (_ : s ≠ 1), s.re = 1 / 2</code> "
        "(Mathlib/NumberTheory/LSeries/RiemannZeta.lean:185). "
        "The <code>s ≠ 1</code> clause excludes ζ's pole at "
        "s = 1, where Mathlib assigns a conventional value; "
        "the ¬∃ clause excludes the trivial zeros at the "
        "negative even integers. The external proof proves "
        "<code>theorem riemannHypothesis : "
        "RiemannHypothesis</code> — Mathlib's vetted "
        "statement, not a private redefinition.<br><br>"
        "<strong>How this proof was checked</strong> (Andrew "
        "Sutherland, MIT; Lean FRO + Mathlib Initiative, Nov "
        "2026 — MATHNET did not replay this proof locally):<br>"
        "1. <em>Full source re-elaboration.</em> All 175,187 "
        "modules of Alpöge's original compile with zero "
        "errors; a sandboxed rebuild (no network, separate "
        "machine) reproduced the published proof export byte "
        "for byte. Both Sernau editions (readable 299,902 "
        "code lines; compact 76,149) also compile clean, with "
        "byte-identical exports across two machines.<br>"
        "2. <em>Statement identity.</em> Three "
        "statement-matching tools — Comparator, "
        "<code>con-leche --compare</code> and "
        "<code>con-ron --compare</code> — confirmed the proved "
        "theorems against a Mathlib-only challenge file; "
        "<code>#print axioms</code> reports only "
        "<code>propext</code>, <code>Classical.choice</code>, "
        "<code>Quot.sound</code>, and no axioms are declared "
        "outside Lean core.<br>"
        "3. <em>Multi-kernel export verification.</em> The "
        "inert exported proof terms were accepted by Lean's "
        "default and paranoid kernels and by four independent "
        "checkers — nanoda (Rust), con-leche, con-ron and "
        "lean4lean (five modules needed a raised step limit "
        "in lean4lean). con-leche and con-ron carry formal "
        "proofs, relative to set theory, that they cannot "
        "accept a false proof.<br>"
        "4. <em>Zeta-free arithmetic cross-checks.</em> "
        "Composing <code>riemannHypothesis</code> with the "
        "independent Robin1984 formalisation yields "
        "<code>robin_inequality</code> and "
        "<code>lagarias_inequality</code> — statements with "
        "no mention of zeta zeros (they still use Mathlib's "
        "arithmetic definitions: σ, γ, exp, log). Separately, "
        "schoenfeld-rh-lean proves Schoenfeld's ψ bound "
        "equivalent to RH, and the bound itself was derived "
        "from Sernau's compact edition; both passed "
        "<code>lake comparator --paranoid</code>. A wrong or "
        "vacuous definition of ζ could not survive these "
        "consequences.<br><br>"
        "<strong>Finite checkable illustrations</strong> "
        "(finite checks only — never proofs of RH):<br>"
        "• <em>Robin's boundary:</em> σ(5040) = 19,344 "
        "exceeds e^γ·5040·log log 5040 ≈ 19,237.06 — 5040 is "
        "where Robin's inequality fails, which is why the "
        "theorem starts at 5041; there σ(5041) = 5,113 "
        "(5041 = 71²) sits far below the bound ≈ 19,241.09.<br>"
        "• <em>Schoenfeld's prime-counting face:</em> "
        "|ψ(x) − x| &lt; √x·log²x/(8π) for x ≥ 73.2 "
        "(Lean-checked, above). Schoenfeld also proved in "
        "1976 that RH implies |π(x) − li(x)| &lt; "
        "√x·log x/(8π) for x ≥ 2657; with RH proved, that "
        "bound now holds unconditionally as a mathematical "
        "consequence (it was not separately Lean-checked in "
        "the Nov 2026 record).<br>"
        "• <em>Honest boundary:</em> no complete "
        "human-readable proof exists yet (as of 3 Dec 2026) "
        "and no mathematician has read the formal proof "
        "through; Grand RH, ERH and Selberg-class GRH "
        "remain unproven; the Clay prize process is "
        "separate."),
    "sqrt2": ("<code>irrational_sqrt_two</code> "
              "(Mathlib/NumberTheory/Real/Irrational.lean:139) is "
              "proved via <code>Nat.prime_two.irrational_sqrt</code> "
              "→ <code>irrational_sqrt_natCast_iff</code>: a "
              "natural number's square root is irrational iff the "
              "number is not a square, and 2 is not a square. "
              "(Mathlib also has the more general "
              "<code>irrational_sqrt_of_multiplicity_odd</code> at "
              ":91 — the valuation route of Level 2 — but that is "
              "not the proof of <code>irrational_sqrt_two</code> "
              "itself.)"),
    "fta": ("The Mathlib statement has no <code>n ≠ 0</code> "
            "hypothesis — a list of primes has positive product "
            "(the empty list has product 1), so it is implied. "
            "Uniqueness is stated as list permutation "
            "(<code>l ~ Nat.primeFactorsList n</code>), because "
            "the canonical factorisation is the sorted list "
            "(<code>primeFactorsList_sorted</code>, Factors.lean:110)."),
    "weil-conjectures": (
        "<strong>Formal specification.</strong> Junyan "
        "Xu's LeanEval statement "
        "<code>LeanEval.AlgebraicGeometry."
        "WeilConjectures.weil_conjectures</code> "
        "(leanprover/lean-eval, commit 4990f12e) — an "
        "external statement home, not Mathlib. Scope: "
        "rationality, functional equation and the "
        "Riemann hypothesis for smooth proper varieties "
        "over finite fields; the Betti-number comparison "
        "is not part of this formal statement.<br><br>"
        "<strong>How this proof was checked</strong> "
        "(LeanEval Comparator CI, 10 Nov 2026 — MATHNET "
        "did not replay this proof locally):<br>"
        "1. <em>Statement identity.</em> Comparator "
        "confirmed the submitted proof proves Xu's "
        "challenge statement (imports Mathlib only).<br>"
        "2. <em>Axioms.</em> <code>#print axioms</code> "
        "reports only <code>propext</code>, "
        "<code>Classical.choice</code>, "
        "<code>Quot.sound</code>; 0 sorry in the main "
        "dependency closure (208 sorries outside it, "
        "disclosed).<br>"
        "3. <em>Kernel.</em> Lean kernel acceptance in "
        "LeanEval CI; enable_nanoda: false (no second "
        "kernel in that run); con-ron accepted 301,418 "
        "declarations on ancestor commit 8c7f1719, not "
        "91ebbc09a7. Independent build used the shared "
        "Lake cache, not scratch; proof bodies not "
        "human-reviewed; CI log / issue 2179 not "
        "public. formalization.yaml's \"(a full "
        "Comparator run has not completed yet)\" refers "
        "to the authors' in-repo challenge while "
        "admission rests on LeanEval's 10 Nov 2026 CI "
        "acceptance.<br><br>"
        "<strong>Exact d = 1 example</strong> (finite "
        "illustration, never a proof): E/F₅, "
        "y² = x³ + x has #E(F₅) = 4, a₅ = 2, "
        "P₁(t) = 1 − 2t + 5t², α = 1 ± 2i, |α| = √5."),
}
_PILOT_L3_MISC = {
    "sqrt2": ("<code>Irrational</code> is a proposition about a "
              "real number (x ∉ range of the rationals, "
              "Irrational.lean:34), not a separate type of "
              "number."),
    "fta": ("Expecting literal list equality "
            "(<code>l = n.primeFactorsList</code>): an unsorted "
            "factorisation refutes it — permutation is the "
            "correct uniqueness statement."),
}
# Pilot step title/why overrides (Cycle 24 Increment 2): the
# default "How Mathlib actually proves it" framing is false for
# community-certified theorems, whose proofs live outside
# Mathlib.
_PILOT_L3_META = {
    "riemann-hypothesis": {
        "title": "How this proof was checked",
        "why": ("MATHNET did not type-check this proof locally "
                "— the checking was done by the Lean "
                "community. This step records exactly what "
                "they did, from their published reports, so "
                "the verification can be inspected rather "
                "than trusted."),
    },
    # Cycle 24 Increment 3 (app-review Proposal 5): pre-wired
    # so a future L3 pilot for FLT / Poincaré can never fall
    # back to the local-pipeline title "How Mathlib actually
    # proves it" — Mathlib holds their statements, not these
    # proofs. Titles mirror the RH pilot's honesty shape.
    "fermat-last-theorem": {
        "title": "How this proof was checked",
        "why": ("MATHNET did not type-check this proof locally "
                "— the checking was done by the Lean "
                "community. This step records exactly what "
                "they did, from their published reports, so "
                "the verification can be inspected rather "
                "than trusted."),
    },
    "weil-conjectures": {
        "title": "How this proof was checked",
        "why": ("MATHNET did not type-check this proof locally "
                "— the checking was done by the Lean "
                "community (LeanEval Comparator CI). This "
                "step records exactly what they did, from "
                "their published reports, so the verification "
                "can be inspected rather than trusted."),
    },
    "poincare-conjecture-3d": {
        "title": "How these proofs were checked",
        "why": ("MATHNET did not type-check these proofs "
                "locally — the checking was done by the Lean "
                "community. This step records exactly what "
                "they did, from their published reports, so "
                "the verification can be inspected rather "
                "than trusted."),
    },
}

def _derive_levels(t, main, fml):
    """Levels 0-4 for the page: 0-2 from the model record
    (WS-C authored/templated), 3-4 derived from the formal
    record (never hand-authored)."""
    out = {}
    for k in ("0", "1", "2"):
        lv = (t.get("levels") or {}).get(k)
        if lv:
            out[k] = lv
    if fml is not None:
        axioms = fml.get("axioms_used") or []
        ax_text = (", ".join(f"<code>{a}</code>" for a in axioms)
                   if axioms else
                   "<strong>none — zero-axiom (constructive)</strong>")
        _core = _is_lean_core(fml)
        _external = (fml.get("declaration_home")
                     == "external_comparator_checked")
        _decl_home = ("Lean core" if _core else
                      "external LeanEval" if _external
                      else "Mathlib")
        _decl_loc = (
            f"(Lean core, toolchain 4.36.0 commit "
            f"{_LEAN_CORE_COMMIT[:8]}…)" if _core else
            f"(Mathlib v4.36.0, rev {_MATHLIB_REV[:8]}…)")
        # Cycle 24 Increment 2: community-certified formal
        # proofs were NOT type-checked by MATHNET's pipeline.
        # The derived L3/L4 text must say so (the pre-Increment-2
        # text claimed a local type-check for every theorem).
        _community = (fml.get("verification_basis")
                      == "community_certification")
        _boundary = (
            "Not type-checked locally: MATHNET's pipeline did "
            "not replay this proof. The axiom footprint above "
            "is the external certification's "
            "<code>#print axioms</code> result (see the Formal "
            "tab's certification record)." if _community else
            "Type-checked locally against Lean 4.36.0 core "
            f"(commit {_LEAN_CORE_COMMIT[:8]}…) with the Mathlib "
            "v4.36.0 pre-built .olean cache, upstream proofs not "
            "recompiled from source." if _core else
            "Type-checked locally against Mathlib v4.36.0 "
            "pre-built .olean cache, upstream proofs not "
            "recompiled from source.")
        if _community and _external:
            _decl_step = {
                "title": "The external statement declaration",
                "body": (f"<code>{fml['mathlib_declaration']}"
                         "</code> at "
                         f"{fml['mathlib_file']}:"
                         f"{fml['mathlib_line']} in "
                         "leanprover/lean-eval (Junyan Xu, "
                         "commit 4990f12e) is the vetted "
                         "statement the external proof proves "
                         "— the statement home is external, "
                         "not Mathlib. The challenge file "
                         "imports Mathlib only; LeanEval's "
                         "Comparator checked statement "
                         "identity. Scope: "
                         "rationality, functional equation and "
                         "the Riemann hypothesis for smooth "
                         "proper varieties over finite fields; "
                         "the Betti-number comparison is not "
                         "part of this formal statement. "
                         "MATHNET did not replay this proof "
                         "locally."),
                "why": "The statement is the contract: "
                       "Comparator confirmed the external "
                       "proof proves exactly this declaration, "
                       "so the formal statement means what "
                       "mathematicians mean — with the Betti "
                       "comparison explicitly excluded."}
        elif _community:
            _decl_step = {
                "title": "The Mathlib statement declaration",
                "body": (f"<code>{fml['mathlib_declaration']}</code> "
                         f"at {fml['mathlib_file']}:"
                         f"{fml['mathlib_line']} {_decl_loc} is "
                         "the vetted statement the external proof "
                         "proves — Mathlib holds the statement, "
                         "not this proof. The View-in-Lean links "
                         "in the Formal tab open the pinned "
                         "statement source."),
                "why": "The statement is the contract: comparator "
                       "tools confirmed the external proof proves "
                       "exactly this declaration, so the formal "
                       "statement means what mathematicians mean."}
        else:
            _decl_step = {
                "title": f"The {_decl_home} declaration",
                "body": (f"<code>{fml['mathlib_declaration']}</code> "
                         f"at {fml['mathlib_file']}:{fml['mathlib_line']} "
                         f"{_decl_loc}. "
                         "The View-in-Lean links in the Formal tab "
                         "open the pinned source and the "
                         "documentation."),
                "why": f"MATHNET does not re-prove {_decl_home}'s "
                       "theorems; it verifies that this declaration "
                       "says what the record claims and type-checks."}
        l3_steps = [
            {"title": "The statement in Lean's terms",
             "body": f"<span class=\"math\">{_esc(t['formal_statement'])}</span>",
             "why": "The formal statement is what the machine "
                    "actually checks — compare it with the plain "
                    "English statement to see the formalisation "
                    "bridge."},
            _decl_step,
        ]
        pilot = _PILOT_L3.get(t["legacy_id"])
        if pilot:
            _pmeta = _PILOT_L3_META.get(t["legacy_id"], {})
            l3_steps.append(
                {"title": _pmeta.get(
                    "title", "How Mathlib actually proves it"),
                 "body": pilot,
                 "why": _pmeta.get(
                     "why",
                     "Checked against the pinned Mathlib "
                     "source for this cycle — the record "
                     "describes the real proof route, not a "
                     "plausible one.")})
        l3_steps.append(
            {"title": "The axioms it rests on",
             "body": f"Axioms used: {ax_text}. No <code>sorry</code>, "
                     f"no custom axioms. {_boundary}",
             "why": "The axiom list is the fine print of the "
                    "verification: standard axioms only, or the "
                    "record would say so."})
        out["3"] = {
            "objectives": [
                "State the theorem in Lean's exact terms",
                f"Locate the {_decl_home} declaration and read "
                "its axiom footprint",
            ],
            "steps": l3_steps,
            "misconceptions": _PILOT_L3_MISC.get(
                t["legacy_id"],
                "A Lean proof checks the formal statement, not "
                "the English one — the bridge between them is "
                "the formalisation, which is why MATHNET shows "
                "both side by side."),
            "provenance": "derived-from-formal-record",
        }
        _fml_runs = [v for v in m["verification_runs"]
                     if v.get("formal_proof_id") == fml["id"]]
        latest = (_fml_runs[-1] if _fml_runs
                  else m["verification_runs"][-1])
        out["4"] = {
            "objectives": [
                "Read the Lean code that carries the verification",
                ("Reproduce the check from the external "
                 "repository" if _community else
                 "Reproduce the check from the repository"),
            ],
            "steps": [
                {"title": "The Lean code",
                 "body": f"<pre class=\"lvl-code\">{_esc(fml['lean_source'])}</pre>",
                 "why": ("This is the statement code MATHNET "
                         "pins and links; the proof term itself "
                         "lives in the external repository (see "
                         "the Formal tab) and is not reproduced "
                         "here." if _community else
                         "This is the exact code the pipeline "
                         "type-checked — nothing is paraphrased.")},
                {"title": "The axiom check",
                 "body": ((f"The external certification's "
                           f"<code>#print axioms</code> audit "
                           f"reports: {ax_text}.") if _community
                          else
                          (f"<code>#print axioms "
                           f"{fml['mathlib_declaration']}</code> "
                           f"reports: {ax_text}.")),
                 "why": "If a hidden assumption crept in, it "
                        "would show up here."},
                {"title": "Run it yourself",
                 "body": (("Reproduction is external: clone the "
                           "proof repository linked in the "
                           "Formal tab and run its comparator "
                           "configuration (<code>lake comparator "
                           "--paranoid</code>) — the certifying "
                           "parties' pages record the exact "
                           "commands, machines and logs. "
                           "MATHNET's own pipeline does not "
                           "replay this proof; its local checks "
                           "cover the statement binding and this "
                           "record's evidence.") if _community
                          else
                          ("The example lives in "
                           "<code>lean-test/leantest/"
                           "VerifyClassics.lean</code> in the "
                           "MATHNET repository; "
                           "<code>lean-test/verify_pipeline.py</code> "
                           "type-checks it against Mathlib v4.36.0 "
                           f"and records the run. Latest recorded "
                           f"run: {latest['id']}, "
                           f"{latest.get('timestamp', '')}.")),
                 "why": ("Independent reproduction is possible "
                         "but heavyweight; the recorded external "
                         "runs are the evidence until an "
                         "independent party replays them."
                         if _community else
                         "Verification you cannot re-run is a "
                         "claim, not a check.")},
            ],
            "misconceptions": "",
            "provenance": "derived-from-formal-record",
        }
    return out

def _esc(s):
    return (str(s).replace("&", "&amp;").replace("<", "&lt;")
            .replace(">", "&gt;"))

# Admission target queue (Cycle 20): loaded once here; the Lean
# Centre queue table (step 21.8) and the query engine embed
# (step 21.10) both read _tq_entries.
_tq_raw = json.loads((_HERE / "target-queue.json")
                     .read_text(encoding="utf-8"))
_tq_entries = (_tq_raw if isinstance(_tq_raw, list)
               else _tq_raw.get("entries", []))

def _tq_decl_text(_e):
    return (_e.get("declaration") or _e.get("candidate_declaration")
            or "candidate — declaration not yet verified")

def _tq_unlocks_text(_e):
    _u = _e.get("unlocks", "")
    if isinstance(_u, dict):
        _paths = "; ".join(_u.get("paths", []))
        _edges = _u.get("edges", "")
        return " — ".join(x for x in (_paths, _edges) if x)
    return str(_u)

def _graph_block(layout_js, graph_js):
    """Cycle 20 graph block: CONCEPTS + LAYOUT + NODES + object
    EDGES (model direction: dependent -> prerequisite) + POS /
    SHORT_LABEL compatibility + graph_v2.js + graph_wiring.js.
    Replaces the whole Cycle 19 SVG graph block (step 21.4)."""
    _labels = _graph_layout.resolve_labels(m, None)
    _nodes = {}
    for _t in m["theorems"]:
        _lid = _t["legacy_id"]
        _nodes[_lid] = {"title": _labels[_lid]["title"],
                        "sub": _labels[_lid]["sub"],
                        "kind": "theorem", "field": _t["field"],
                        "depth": _DEPTHS[_t["id"]],
                        # Cycle 20b Q4: the canvas colours by gate
                        # (cyan only when ESTABLISHED; amber when
                        # UNDER_CHALLENGE).
                        "gate": _STATS[_t["id"]]["gate"],
                        # Theme Increment: the canvas 6-layer
                        # micro-arc + landmark orbital ring
                        # read these derived fields (model
                        # itself is untouched).
                        "layers": {
                            _k: _STATS[_t["id"]]["layers"][_k]
                            ["status"]
                            for _k in ("L1", "L2", "L3", "L4",
                                       "L5", "L6")},
                        "community": any(
                            _f.get("verification_basis")
                            == "community_certification"
                            and any(_p["id"] == _f["proof_id"]
                                    and _p["theorem_id"]
                                    == _t["id"]
                                    for _p in m["proofs"])
                            for _f in m["formal_proofs"]),
                        "mnId": _t["id"]}
    for _c in m["concepts"]:
        _nodes[_c["id"]] = {"title": _c["label"],
                            "sub": _c["sub"], "kind": "concept",
                            "field": _c["sub"], "depth": 0,
                            "mnId": _c["id"]}
    _dep_by_id = {d["id"]: d for d in m["dependencies"]}
    _src_titles20 = {s["id"]: s["title"] for s in m["sources"]}
    _edges = []
    for (_frm, _to, _label, _dep_id) in _graph_layout.model_edges(
            m, narrow=False):
        _d = _dep_by_id.get(_dep_id, {})
        _edges.append({
            "from": _frm, "to": _to, "label": _label,
            "relationship": _d.get("relationship", ""),
            "sourceTitle": _src_titles20.get(
                _d.get("source", ""), "unknown"),
            "depId": _dep_id})
    _layout = json.loads(layout_js)
    _pos = {_t["legacy_id"]: {
                "x": _layout["desktop"]["nodes"][_t["legacy_id"]]["x"],
                "y": _layout["desktop"]["nodes"][_t["legacy_id"]]["y"]}
            for _t in m["theorems"]}
    _wiring = (_HERE / "graph_wiring.js").read_text(
        encoding="utf-8")
    # Theme Increment: on-device prefs load after graph_v2
    # (so its DOMContentLoaded restore runs after graph init)
    # and before the wiring that reads them.
    _prefs_js = (_HERE / "prefs_v28.js").read_text(
        encoding="utf-8")
    return ("/* ================= GRAPH ================= */\n"
            + concepts_js + "\n"
            + "var LAYOUT = " + layout_js + ";\n"
            + "var NODES = " + json.dumps(_nodes,
                                          ensure_ascii=False, separators=(",", ":"))
            + ";\n"
            + "var EDGES = " + json.dumps(_edges,
                                          ensure_ascii=False, separators=(",", ":"))
            + ";\n"
            + "var POS = " + json.dumps(_pos, ensure_ascii=False, separators=(",", ":"))
            + ";\n"
            + short_js + "\n"
            + graph_js + "\n"
            + _prefs_js + "\n"
            + _wiring + "\n")


LEGACY = {}  # MN id -> legacy id (prototype keys)
for t in m["theorems"]:
    LEGACY[t["id"]] = t["legacy_id"]

DIM_LABELS = {
    "established_proof_in_literature": "Established literature proof",
    "peer_reviewed_publication": "Peer-reviewed publication",
    "formal_lean_verification": "Formal Lean verification",
    "independent_reproduction": "Independent reproduction",
    "ai_contribution": "AI contribution",
}


def proof_js(t):
    """One prototype PROOFS entry, from the main proof record."""
    main = next(p for p in m["proofs"] if p["theorem_id"] == t["id"] and p["route_class"] == "main")
    alts = [p for p in m["proofs"] if p["theorem_id"] == t["id"] and p["route_class"] != "main"]
    ev = main["evidence"]
    evidence = [[DIM_LABELS[k], v["value"], v["note"]] for k, v in ev.items()]
    # Cycle 19: each logical-ancestry entry also carries its target
    # (legacy id for a theorem, concept id for a concept, else
    # None) so the detail page can link theorem entries to their
    # proof pages. Entries naming this theorem itself stay plain
    # (the renderer decides).
    logical = [[a["title"], a["kind"], a["desc"],
                LEGACY.get(a.get("theorem_id")) if a["kind"] == "theorem"
                else a.get("concept_id")]
               for a in main["ancestry_logical"]]
    historical = [[a["when"], a["title"], a["desc"]] for a in main["ancestry_historical"]]
    alternatives = []
    for a in alts:
        anc = " → ".join(x["title"] for x in a["ancestry_logical"])
        dims = "; ".join(f"{DIM_LABELS[k]}: {v['value']}" for k, v in a["evidence"].items())
        alternatives.append({
            "name": a["title"],
            "desc": a["proof"][0] if a["proof"] else "",
            "ancestry": anc,
            "evidenceNote": dims,
        })
    ai = main["ai_contribution"]
    ai_detail = {
        "discovery": ai["ai_discovery"]["note"],
        "formalisation": ai["ai_formalisation"]["note"],
        "verification": ai["ai_verification"]["note"],
    }
    contrib = {c["id"]: c["name"] for c in m["contributors"]}
    # Cycle 23 (WS-D contract): full route records for the
    # side-by-side comparator — one entry per proof record,
    # main first then model order. "verified" requires BOTH
    # the proof record and its formalisation record to be
    # verified; steps are the model's authored proof[] steps.
    _fml_by_id = {f["id"]: f for f in m["formal_proofs"]}
    _records = [r for r in m["proofs"]
                if r["theorem_id"] == t["id"]]
    _records.sort(key=lambda r: 0 if r["route_class"] == "main"
                  else 1)
    _routes = []
    for _r in _records:
        _rf = _fml_by_id.get(_r.get("formalisation"))
        _rverified = (
            _r.get("verification_status") == "verified"
            and _rf is not None
            and _rf.get("verification_status") == "verified")
        if isinstance(_r["author"], list):
            _rauthor = ", ".join(
                contrib.get(a, a) for a in _r["author"])
        else:
            _rauthor = ("Unknown" if _r["author"] == "unknown"
                        else str(_r["author"]))
        _routes.append({
            "proofId": _r["id"],
            "title": _r["title"],
            "routeClass": _r["route_class"],
            "technique": _r["technique"],
            "author": _rauthor,
            "date": _r["date"],
            "verified": _rverified,
            "steps": _r["proof"],
            "mistakes": _r["mistakes"] or "",
            "ancestry": [a["title"]
                         for a in _r["ancestry_logical"]],
            "formalId": _r["formalisation"] or None,
            "evidenceNote": "; ".join(
                f"{DIM_LABELS[k]}: {v['value']}"
                for k, v in _r["evidence"].items()),
        })
    src_titles = {s["id"]: s["title"] for s in m["sources"]}
    # Cycle 10, Gemini Cycle 9 (c) Gap 2: checkTag is derived from
    # the main proof's dimension 3 ("Formal Lean verification"),
    # never hardcoded. A proof whose formal verification was
    # flipped to "absent" (genuine FAIL lifecycle) gets "none", so
    # it no longer appears under the page's "Has a Lean
    # formalisation" filter. "ai" is a template value for
    # AI-verified-only proofs; no model record carries it today.
    _dim3 = main["evidence"]["formal_lean_verification"]["value"]
    _check_tag = "lean" if _dim3 == "present" else "none"
    if isinstance(t["author"], list):
        author = ", ".join(contrib.get(a, a) for a in t["author"])
    else:
        author = "Unknown" if t["author"] == "unknown" else str(t["author"])
    source = src_titles.get(t["publication_reference"][0], "") if t.get("publication_reference") else ""
    # Cycle 16 (interactivity): how many proof records this theorem
    # has — the hover preview shows it. Data-driven from the model:
    # 1 (the main proof) + every alternative proof record.
    _proof_count = 1 + len(alts)
    # Cycle 19 (UX bundle): Builds-on / Used-by chips + the formal
    # Lean statement block, all derived from the model.
    # Builds on = this theorem's outgoing dependency edges (theorem
    # targets clickable, concept targets plain chips); Used by =
    # theorems with a dependency edge to this one. Relationship
    # labels use the same wording as the graph edge labels.
    _rel_label = {"depends_on": "depends on",
                  "uses_definition": "uses",
                  "proves_using": "proved by",
                  "generalises": "generalises",
                  "specialises": "specialises",
                  "enables": "enables"}
    _thm_titles = {x["id"]: x["title"] for x in m["theorems"]}
    _cpt_labels = {c["id"]: c["label"] for c in m["concepts"]}
    builds_on = []
    for d in m["dependencies"]:
        if d["from_id"] != t["id"]:
            continue
        rel = _rel_label.get(d["relationship"], d["relationship"])
        if d["id"] == "MN-DEP-000005":
            rel = "modern telling uses"
        if d["to_kind"] == "theorem":
            builds_on.append({"id": LEGACY[d["to_id"]],
                              "title": _thm_titles[d["to_id"]].split(" — ")[0],
                              "rel": rel, "concept": False})
        else:
            builds_on.append({"id": d["to_id"],
                              "title": _cpt_labels[d["to_id"]],
                              "rel": rel, "concept": True})
    used_by = [{"id": LEGACY[d["from_id"]],
                "title": _thm_titles[d["from_id"]].split(" — ")[0],
                "rel": _rel_label.get(d["relationship"], d["relationship"]),
                "concept": False}
               for d in m["dependencies"]
               if d["to_id"] == t["id"] and d["from_kind"] == "theorem"]
    # The main proof's own formalisation field names its formal
    # proof (Pythagoras has two formal proofs; the main proof's
    # is MN-FML-000004).
    _fml = next((f for f in m["formal_proofs"]
                 if f["id"] == main.get("formalisation")), None)
    formal = None
    if _fml is not None:
        formal = {"leanSource": _fml["lean_source"],
                  "declaration": _fml["mathlib_declaration"],
                  "file": _fml["mathlib_file"],
                  "line": _fml["mathlib_line"],
                  "home": _fml.get("declaration_home", "mathlib"),
                  "axioms": _fml.get("axioms_used") or [],
                  "githubUrl": _github_url(_fml),
                  "docsUrl": _docs_url(_fml),
                  "basis": _fml.get("verification_basis",
                                    "local_pipeline"),
                  "certification": _fml.get("certification"),
                  "externalProofUrl": _fml.get(
                      "external_proof_url")}
    # Cycle 20: six-layer evidence + journey + computation.
    _st = _STATS[t["id"]]
    _layers_js = {}
    for _k in ("L1", "L2", "L3", "L4", "L5", "L6"):
        _L = _st["layers"][_k]
        _entry = {"status": _L["status"], "note": _L["note"]}
        if _k == "L1":
            _entry["parties"] = _L["parties"]
            _entry["peerReviewed"] = _L["peer_reviewed"]
        if _k == "L6":
            _entry["reviews"] = _L["independent_human_reviews"]
            _entry["challenges"] = _L["open_critical_challenges"]
        _layers_js[_k] = _entry
    _gate_reason = _st.get("gate_reason", "")
    _badges = list(t["badges"])
    _badge_labels = list(t["badgeLabels"])
    if _st["gate"] == "UNDER_CHALLENGE":
        _badges = ["challenge"] + _badges
        _badge_labels = ["Under challenge"] + _badge_labels
    _comp_res = _COMP_RUN["results"].get(t["id"], {})
    _comp_js = {
        "status": _comp_res.get("status", "absent"),
        "summary": _comp_res.get("summary", ""),
        "detail": _comp_res.get("detail", ""),
        "honesty": _comp_res.get("note", ""),
        "note": _comp_res.get("note", ""),
        "scriptShaShort": _COMP_SCRIPT_SHA[:12],
        "runUtc": _COMP_RUN.get("run_utc", ""),
    }
    _vrf_hist = []
    _fml_id = main.get("formalisation")
    for _v in m["verification_runs"]:
        if _v.get("formal_proof_id") == _fml_id:
            _vrf_hist.append({
                "id": _v["id"],
                "result": ("PASS" if _v.get("build_result")
                           == "success" else _v.get("build_result",
                                                     "")),
                "when": (_v.get("timestamp") or "")[:10],
                "duration": (f"{_v['duration_seconds']}s"
                             if _v.get("duration_seconds") is not None
                             else "—"),
            })
    _src_by_id = {s["id"]: s for s in m["sources"]}
    _sources_js = []
    for s in t["status_sources"]:
        if s not in _src_by_id:
            continue
        _url = _src_by_id[s].get("source_url", "")
        if isinstance(_url, list):
            _url = _url[0] if _url else ""
        _sources_js.append({
            "id": s, "title": _src_by_id[s]["title"],
            "party": _src_by_id[s]["source_party"],
            "url": _url,
            "peerReviewed": bool(_src_by_id[s].get("peer_reviewed")),
        })
    _formal_alt = [{
        "id": _fa["id"], "leanSource": _fa["lean_source"],
        "declaration": _fa["mathlib_declaration"],
        "file": _fa["mathlib_file"], "line": _fa["mathlib_line"],
        "home": _fa.get("declaration_home", "mathlib"),
        "companion": bool(_fml is not None
                          and _fa["lean_source"]
                          == _fml["lean_source"]),
        "axioms": _fa.get("axioms_used") or [],
        "githubUrl": _github_url(_fa),
        "docsUrl": _docs_url(_fa),
    } for _fa in m["formal_proofs"]
        if _fa.get("proof_id") == main["id"]
        and (_fml is None or _fa["id"] != _fml["id"])]
    _widget = {"geom-sum": "geom", "cantor": "cantor",
               "primes": "sieve"}.get(t["legacy_id"])
    obj = {
        "id": t["legacy_id"],
        "mnId": t["id"],
        "title": t["title"],
        "proofCount": _proof_count,
        "field": t["field"],  # display field — must match the filter <option> values exactly ("Number theory", "Geometry", "Algebra & series"); t["discipline"] is the lowercase taxonomy value and would break filtering
        "discipline": t["discipline"],  # U1: taxonomy value for the boot token index only (never a filter value)
        "level": t["level"],
        "statement": t["informal_statement"],
        "plain": t["plain"],
        "technique": main["technique"],
        "source": source,
        "author": author,
        "when": t["date"],
        "badges": _badges,
        "badgeLabels": _badge_labels,
        "checkTag": _check_tag,
        "evidence": evidence,
        "logical": logical,
        "historical": historical,
        "alternatives": alternatives,
        "routes": _routes,
        "proofSteps": main["proof"],
        "mistakes": main["mistakes"],
        "aiDetail": ai_detail,
        "buildsOn": builds_on,
        "usedBy": used_by,
        "formal": formal,
        "techniqueBucket": _el.TECHNIQUE_BUCKET[t["legacy_id"]],
        "foundationalDepth": _DEPTHS[t["id"]],
        "layers": _layers_js, "strength": _st["strength"],
        "depth": _st["depth"], "gate": _st["gate"],
        "gateReason": _gate_reason,
        "levels": _derive_levels(t, main, _fml),
        "compCheck": _comp_js, "vrfHistory": _vrf_hist,
        "sources": _sources_js, "widget": _widget,
        "formalAlt": _formal_alt,
        "humanReview": t["human_review_status"],
        "publicLabel": "",  # v43 N11: RH badge dropped; v44 no revert
        # v44 RH safe line (status line + Study Sheet print
        # label, NOT a badge/publicLabel):
        "statusLine": ("Community machine-checked (not re-run "
                       "locally) \u00b7 No complete human "
                       "read-through yet \u00b7 Clay prize Active"
                       if t["legacy_id"] == "riemann-hypothesis"
                       else ""),
    }
    return "  " + json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + ","


def _counts_paragraph():
    """The footer Data model paragraph, with counts derived from the
    model — never hardcoded (Cycle 12, Gemini Cycle 11 (e)2). The
    old text said "4 theorems, 12 proof records, 8 dependency edges
    (1 theorem→theorem), 5 formal proofs, 6 verification runs" in
    three places; admitting theorem #5 would have broken the build
    (step 12b asserts the paragraph is present) and the suite (R7
    already derives its expected counts from the model)."""
    _tt = len([d for d in m["dependencies"]
               if d["from_kind"] == "theorem" and d["to_kind"] == "theorem"])
    return (f"<p>Data model: <strong>mathnet-model-v1.json</strong> — "
            f"{len(m['theorems'])} theorems, {len(m['proofs'])} proof records, "
            f"{len(m['dependencies'])} dependency edges ({_tt} theorem→theorem), "
            f"{len(m['formal_proofs'])} formal proofs, "
            f"{len(m['verification_runs'])} verification runs. The model is the source "
            f"of truth; this page is generated from it.</p>")


def patch_once(old, new, label):
    global html
    n = html.count(old)
    assert n == 1, f"PATCH FAIL [{label}]: expected exactly 1 match, found {n} for: {old[:80]!r}"
    html = html.replace(old, new)


def patch_once_idempotent(old, new, label):
    """Apply patch_once, but skip cleanly if the new text is already present
    (re-running the generator against its own earlier output, e.g. the v5
    export as template — steps 5/8/9 were already applied there)."""
    global html
    if new in html:
        assert html.count(new) == 1, f"PATCH CHECK [{label}]: new text present {html.count(new)} times, expected 1"
        print(f"  [skip {label}: already applied]")
        return
    patch_once(old, new, label)


def patch_block(start_re, end_marker, new_text, label):
    """Replace from the regex match of start_re up to (not incl.) end_marker."""
    global html
    mo = re.search(start_re, html)
    assert mo, f"PATCH FAIL [{label}]: start pattern not found: {start_re}"
    end = html.index(end_marker, mo.start())
    html = html[:mo.start()] + new_text + html[end:]


# ---- 1. PROOFS (from the model, main proof + alternatives as records) ----
# v35 infrastructure: lossless duplicate-string interning.
# PROOFS repeats long evidence/level/route strings many times.
# Values (never keys) of >=60 UTF-8 bytes occurring more than
# once are stored once in INTERNED_STRINGS and replaced by a
# short "\u0001<index>" reference; the decoder immediately
# below expands every reference in place before any other app
# code reads PROOFS, so runtime data is identical to the
# uninterned emission. Fail loud on sentinel collision or a
# non-positive saving — interning must never lose content or
# silently grow the file.
_proof_objs_full = [json.loads(proof_js(t).strip().rstrip(","))
               for t in m["theorems"]]
# ---- v45a Established slimming (Round4 schema, measured) ----
# Inline = boot/cards/search/graph/filters/Ask facets only.
# Lazy = detail/inspector/Ask-explain only, shipped as
# assets/established-detail-v45.json and merged in place by
# ensureEstablishedDetail() before any lazy reader renders.
# Every top-level/formal/layers field is on exactly one side;
# an uncovered field fails the build (never silently dropped).
_INLINE_TOP = {"id", "mnId", "title", "proofCount", "field",
    "discipline", "level", "statement", "plain", "technique",
    "source", "author", "when", "badges", "badgeLabels",
    "checkTag", "techniqueBucket", "foundationalDepth",
    "strength", "depth", "gate", "humanReview", "publicLabel",
    "statusLine"}
_INLINE_FORMAL = {"basis", "axioms", "declaration"}
_INLINE_LAYER = {"status"}
_LAZY_TOP = {"evidence", "logical", "historical",
    "alternatives", "routes", "proofSteps", "mistakes",
    "aiDetail", "buildsOn", "usedBy", "gateReason", "levels",
    "compCheck", "vrfHistory", "sources", "widget", "formalAlt"}
_LAZY_FORMAL = {"leanSource", "file", "line", "home",
    "githubUrl", "docsUrl", "certification", "externalProofUrl"}
_LAZY_LAYER = {"note", "parties", "peerReviewed", "reviews",
    "challenges"}
assert not (_INLINE_TOP & _LAZY_TOP)
assert not (_INLINE_FORMAL & _LAZY_FORMAL)
assert not (_INLINE_LAYER & _LAZY_LAYER)
def _split_established(p):
    inline, lazy = {}, {}
    for k, v in p.items():  # preserve proof_js key order
        if k == "formal":
            assert isinstance(v, dict), (
                "v45a SLIM: formal is null for " + p["id"] +
                " — loader merge contract needs inline formal")
            assert set(v) == _INLINE_FORMAL | _LAZY_FORMAL, (
                "v45a SLIM: formal subfields uncovered " + p["id"])
            inline[k] = {a: b for a, b in v.items()
                         if a in _INLINE_FORMAL}
            lazy[k] = {a: b for a, b in v.items()
                       if a in _LAZY_FORMAL}
        elif k == "layers":
            inline[k], lazy[k] = {}, {}
            for layer, lv in v.items():
                assert set(lv) <= _INLINE_LAYER | _LAZY_LAYER, (
                    "v45a SLIM: layer subfield uncovered " + p["id"])
                inline[k][layer] = {a: b for a, b in lv.items()
                                    if a in _INLINE_LAYER}
                lazy[k][layer] = {a: b for a, b in lv.items()
                                  if a in _LAZY_LAYER}
        elif k in _INLINE_TOP:
            inline[k] = v
        elif k in _LAZY_TOP:
            lazy[k] = v
        else:
            raise AssertionError(
                "v45a SLIM: uncovered field %r in %s" % (k, p["id"]))
    assert set(inline) | set(lazy) == set(p)
    return inline, lazy
_proof_objs, _est_detail = [], {}
for _po_full in _proof_objs_full:
    _inline, _lazy = _split_established(_po_full)
    assert _po_full["id"] not in _est_detail
    _proof_objs.append(_inline)
    _est_detail[_po_full["id"]] = _lazy
assert len(_est_detail) == len(m["theorems"]) == 99, (
    "v45 locked Established count")
(_HERE / "assets").mkdir(exist_ok=True)
(_HERE / "assets" / "established-detail-v45.json").write_text(
    json.dumps({"version": "v45a-established-detail-1",
                "count": len(_est_detail), "detail": _est_detail},
               ensure_ascii=False, separators=(",", ":")),
    encoding="utf-8")
print("Established detail lazy asset:", len(_est_detail), "records")
_intern_counts = {}
_intern_order = []
def _intern_count(x):
    if isinstance(x, str):
        assert not x.startswith("\x01"), \
            "INTERN: sentinel collision in PROOFS string"
        if x not in _intern_counts:
            _intern_counts[x] = 0
            _intern_order.append(x)
        _intern_counts[x] += 1
    elif isinstance(x, list):
        for _y in x:
            _intern_count(_y)
    elif isinstance(x, dict):
        for _y in x.values():
            _intern_count(_y)
for _po in _proof_objs:
    _intern_count(_po)
_intern_table = []
for _s in _intern_order:
    _n = _intern_counts[_s]
    if _n < 2 or len(_s.encode("utf-8")) < 60:
        continue
    _quoted = len(json.dumps(_s, ensure_ascii=False).encode("utf-8"))
    _ref = len(json.dumps("\x01" + str(len(_intern_table)),
                          ensure_ascii=False).encode("utf-8"))
    if _n * _quoted - (_quoted + _n * _ref) > 0:
        _intern_table.append(_s)
_intern_index = {_s: _i for _i, _s in enumerate(_intern_table)}
def _intern_apply(x):
    if isinstance(x, str):
        _i = _intern_index.get(x)
        return "\x01" + str(_i) if _i is not None else x
    if isinstance(x, list):
        return [_intern_apply(_y) for _y in x]
    if isinstance(x, dict):
        return {_k: _intern_apply(_y) for _k, _y in x.items()}
    return x
_proof_objs_interned = [_intern_apply(_po) for _po in _proof_objs]
_intern_decoder = (
    "/* INTERNED-STRINGS-BEGIN v35 lossless duplicate-string "
    "interning: expand refs before any PROOFS use. */\n"
    "var INTERNED_STRINGS = "
    + json.dumps(_intern_table, ensure_ascii=False,
                 separators=(",", ":")) + ";\n")
proofs_js = ("var PROOFS = [\n" + "\n".join(
    "  " + json.dumps(_po, ensure_ascii=False,
                      separators=(",", ":")) + ","
    for _po in _proof_objs_interned)[:-1] + "\n];\n"
    "(function(){function ex(x){"
    "if(Array.isArray(x)){for(var j=0;j<x.length;j++){var v=x[j];"
    "if(typeof v==='string'&&v.charCodeAt(0)===1){"
    "var i=+v.slice(1);"
    "if(!(i>=0&&i<INTERNED_STRINGS.length))"
    "throw new Error('interned string ref out of range: '+v);"
    "x[j]=INTERNED_STRINGS[i];}else ex(v);}}"
    "else if(x&&typeof x==='object'){for(var k in x){var w=x[k];"
    "if(typeof w==='string'&&w.charCodeAt(0)===1){"
    "var i2=+w.slice(1);"
    "if(!(i2>=0&&i2<INTERNED_STRINGS.length))"
    "throw new Error('interned string ref out of range: '+w);"
    "x[k]=INTERNED_STRINGS[i2];}else ex(w);}}}"
    "ex(PROOFS);})();\n"
    "/* INTERNED-STRINGS-END */")
proofs_js = _intern_decoder + proofs_js
# v45a loader: emitted with PROOFS so it is defined before
# detail/query/graph wiring; defines only — zero boot fetch.
# __estDetailLoaded lets gated entry points render
# synchronously once merged (no loading flash on re-entry).
proofs_js += (
    "/* v45a Established detail lazy island: detail-only "
    "PROOFS fields live in assets/established-detail-v45.json. "
    "openDetail/renderInspector/Ask-explain MUST gate on "
    "ensureEstablishedDetail() before reading lazy fields; "
    "boot/cards/search/graph/filters read inline fields only. "
    "Merge is in place, once, fail-loud; a failed fetch clears "
    "the cached promise so a retry is possible. */\n"
    "var __estDetailPromise=null;var __estDetailLoaded=false;\n"
    "function ensureEstablishedDetail(){"
    "if(__estDetailPromise)return __estDetailPromise;"
    "__estDetailPromise=(typeof fetch===\"function\"?"
    "fetch(\"assets/established-detail-v45.json\"):"
    "Promise.reject(new Error(\"no fetch\")))"
    ".then(function(r){if(!r.ok)throw new Error("
    "\"established detail asset HTTP \"+r.status);"
    "return r.json();})"
    ".then(function(a){"
    "if(!a||a.version!==\"v45a-established-detail-1\"||"
    "!a.detail||a.count!==PROOFS.length)"
    "throw new Error(\"established detail asset shape\");"
    "PROOFS.forEach(function(p){var d=a.detail[p.id];"
    "if(!d)throw new Error(\"established detail missing \"+p.id);"
    "Object.keys(d).forEach(function(k){"
    "if(k===\"layers\"&&p.layers&&d.layers){"
    "Object.keys(d.layers).forEach(function(L){"
    "Object.assign(p.layers[L],d.layers[L]);});}"
    "else if(k===\"formal\"&&p.formal&&d.formal){"
    "Object.assign(p.formal,d.formal);}"
    "else p[k]=d[k];});});PROOFS.forEach(function(p){Object.freeze(p);});__estDetailLoaded=true;return true;})"
    ".catch(function(e){__estDetailPromise=null;throw e;});"
    "return __estDetailPromise;}\n")
print("Interned strings:", len(_intern_table),
      "refs:", sum(_intern_counts[_s] for _s in _intern_table))
patch_block(r"var PROOFS = \[", "/* ================= GRAPH ================= */", proofs_js + "\n\n", "PROOFS")

# ---- 2. CONCEPTS ----
concepts_js = "var CONCEPTS = [\n" + ",\n".join(
    "  " + json.dumps({"id": c["id"], "label": c["label"], "sub": c["sub"], "definition": c.get("definition", ""), "note": c.get("note", ""), "x": c["x"], "y": c["y"]}, ensure_ascii=False, separators=(",", ":"))
    for c in m["concepts"]) + "\n];"
patch_block(r"var CONCEPTS = \[", "var EDGES =", concepts_js + "\n", "CONCEPTS")

# ---- 3. EDGES ----
# The model stores dependencies theorem→concept (the theorem depends on the
# concept). The graph renderer needs edges concept→theorem: concept visibility
# is computed as EDGES.some(e => e[0]===concept && visible[e[1]]), so a
# theorem→concept edge would hide the concept node. Flip them on emission.
# The theorem→theorem edge keeps its direction (sqrt2 depends on pythagoras).
EDGE_LABEL = {"depends_on": "depends on", "uses_definition": "uses", "proves_using": "proved by"}
# Label positions carried over from the v3 export (tuned by hand there);
# keyed by (from, to) in emitted direction.
EDGE_POS = {
    ('c-contra', 'cantor'): (0.78, 34, -18),
    ('c-contra', 'pigeonhole'): (0.45, -1, 1),
    ('c-contra', 'primes'): (0.42, 0, 0),
    ('c-contra', 'sqrt2'): (0.55, 0, -5),
    ('c-div', 'bezout'): (0.49, -1, -1),
    ('c-div', 'fermat'): (0.30, 0, 0),
    ('c-div', 'fta'): (0.77, 2, -2),
    ('c-div', 'primes'): (0.23, 1, 6),
    ('c-div', 'sqrt2'): (0.24, 0, -1),
    ('c-induct', 'binomial'): (0.0, -62, 88),
    ('c-induct', 'geom-sum'): (0.76, -1, -2),
    ('c-induct', 'sum'): (1.0, 0, -25),
    ('c-prime', 'fermat'): (0.14, -28, -46),
    ('c-prime', 'fta'): (0.48, 1, -1),
    ('c-prime', 'primes'): (0.59, 2, -1),
    ('c-right', 'angle-sum'): (0.76, -27, -2),
    ('c-right', 'pythagoras'): (0.77, 0, -1),
    ('euclid-lemma', 'bezout'): (0.20, 1, -1),
    ('fermat', 'euclid-lemma'): (0.60, 1, 0),
    ('fta', 'euclid-lemma'): (0.41, -1, 0),
    ('sqrt2', 'fta'): (0.62, -12, 4),
    ('sqrt2', 'pythagoras'): (0.04, -80, 76),
}
# Cycle 19 retune (13 theorems; strengthened R13 — glyph-extent
# boxes, 2-unit margin, non-incident line-vs-node-label crossings
# hard): positions + EDGE_POS found by annealing to feasibility
# (cycle19-work/search_desktop2.py) then quality annealing +
# hard==0 grid polish (search_desktop13.py); zero hard violations
# and zero line-vs-circle crossings, re-verified at the rounded
# values above (see cycle-19-log.md §7). The Cycle 18 retune
# notes below are kept for the record.
# Cycle 18 retune (v16 live check: edge labels overlapped each other
# and were crossed by other lines in the crowded centre — the
# "uses/uses" stack at c-div->fta / c-div->bezout, "modern telling
# uses" crossed by four c-div fan lines, the sqrt2->fta label
# crossed by two lines). Positions found by coordinate descent
# (cycle18-work/search_edge_pos.py) minimising hard violations to
# zero under BOTH metric sets — desktop R13 char widths and mobile
# PIL DejaVu sizes rounded up from the Cycle 18 CSS (15/12/13px):
# no edge-label overlaps, no edge-label crossed by another line, no
# edge label on a node box/circle, all inside the viewBox (desktop).
# Verified independently by cycle18-work/analyze_labels.py (0/0
# under PIL and R13 metrics) and asserted by R13 (Cycle 18 (i)/(ii)).
# Notable moves: "modern telling uses" frac 0.65 -> 0.3 (up toward
# c-contra, out of the c-div fan); sqrt2->fta frac 0.85 -> 0.15
# (label near the sqrt2 end, clear of the fermat->euclid-lemma
# line); the two c-div "uses" labels separated along their lines.
# The sqrt2->fta LINE still passes through the bezout circle (the
# Cycle 16 accepted residual — drawn before the nodes, covered by
# the circle); its label now sits clear at the sqrt2 end.
# Cycle 16 (interactivity): each emitted edge also carries its source
# title (element 6) and its spec §3.2.6 relationship value (element 7),
# so an edge click can show what the link is and where it comes from.
# The renderer only indexes e[0..5]; the extra elements are pure
# additions and change no existing behaviour.
_src_titles = {s["id"]: s["title"] for s in m["sources"]}
edge_lines = []
for d in m["dependencies"]:
    frm = LEGACY.get(d["from_id"], d["from_id"])
    to = LEGACY.get(d["to_id"], d["to_id"])
    if d["from_kind"] == "theorem" and d["to_kind"] == "concept":
        frm, to = to, frm  # flip so the concept is the edge source
    # Cycle 15 (own finding, same class as Cycle 13 EDGE_POS): a
    # future edge with a valid spec §3.2.6 relationship outside this
    # map (generalises / specialises / enables) would raise KeyError
    # and break the build on admission. Fall back to the relationship
    # name itself, which is a readable label.
    label = EDGE_LABEL.get(d["relationship"], d["relationship"])
    if d["id"] == "MN-DEP-000005":
        label = "modern telling uses"  # modern re-dressing, not Euclid's wording
    # Cycle 13, Gemini Cycle 13 (d)2: a new dependency edge has no
    # tuned position — .get() falls back to the centred default
    # (0.5, 0, -10) instead of raising KeyError, so admitting a
    # theorem can never break the build here.
    frac, ox, oy = EDGE_POS.get((frm, to), (0.5, 0, -10))
    _src = _src_titles.get(d.get("source", ""), "unknown")
    edge_lines.append(f'  ["{frm}","{to}","{label}",{frac},{ox},{oy},'
                      f'{json.dumps(_src, ensure_ascii=False, separators=(",", ":"))},'
                      f'{json.dumps(d.get("relationship", ""), ensure_ascii=False, separators=(",", ":"))}],')
edges_js = "var EDGES = [\n" + "\n".join(edge_lines)[:-1] + "\n];"
patch_block(r"var EDGES = \[", "var POS =", edges_js + "\n", "EDGES")

# ---- 4. POS (object form {x,y} — the renderer reads POS[id].x / .y) ----
# Cycle 15, Gemini Cycle 15 (c) — CRITICAL FIX: the old code emitted
# unquoted JS object keys (f'{LEGACY[t["id"]]}:{{x:...,y:...}}'), so
# "euclid-lemma" shipped as euclid-lemma:{x:775,y:430} — invalid
# JavaScript (a hyphen is subtraction in an unquoted key) and the
# whole <script> block failed to parse in a browser, breaking the
# entire app UI. Keys are now emitted with json.dumps, i.e. quoted
# strings, valid JSON/JS for ANY identifier shape (hyphens included).
# test_prototype.py R8 now parses POS with extract_js_array (real
# json.loads) and R11 runs a real JS syntax check, so an unparseable
# emission can never ship again.
pos_obj = {LEGACY[t["id"]]: {"x": m["graph_positions"][t["id"]]["x"],
                             "y": m["graph_positions"][t["id"]]["y"]}
           for t in m["theorems"]}
pos_js = "var POS = " + json.dumps(pos_obj, ensure_ascii=False, separators=(",", ":")) + ";"
patch_block(r"var POS = \{", "var SHORT_LABEL", pos_js + "\n", "POS")

# ---- 5. SHORT_LABEL ----
# The v3 prototype only overrides one graph label (the sum theorem's title is
# long); the rest fall back to the title. Derive it from the model title.
short = {}
for t in m["theorems"]:
    if ", by " in t["title"]:
        short[t["legacy_id"]] = t["title"].split(", by ")[0]
# Cycle 23: recorded short forms for titles too wide for
# the narrow stage (full title stays on the record).
short["poincare-conjecture-3d"] = "Poincaré Conjecture (3D)"
# Cycle 24 Inc 3: Batch A titles too wide for the narrow
# stage at full length (full titles stay on the records).
short["prime-reciprocals"] = "Divergence of Σ 1/p"
short["chebyshev-bounds"] = "Chebyshev Bounds"
short["euler-product"] = "Euler Product Formula"
# Cycle 24 Inc 4: Dirichlet's full title is too wide for
# the narrow stage (full title stays on the record).
short["dirichlet-theorem"] = "Dirichlet's Theorem"
# v33 Batch B narrow short forms (full titles stay on records).
short["taylor-remainder"] = "Taylor's Theorem"
short["exp-limit"] = "Exponential Limit"
# v34 Weil narrow short form (full title stays on record).
short["weil-conjectures"] = "Weil Conjectures"
# v42 world-24 narrow short forms (full titles on records).
short["jensen-inequality"] = "Jensen's Inequality"
short["holder-inequality"] = "Hölder's Inequality"
short["minkowski-inequality"] = "Minkowski Inequality"
short["bessel-inequality"] = "Bessel's Inequality"
short["spectral-theorem-hermitian"] = "Spectral Theorem"
short["halls-marriage-theorem"] = "Hall's Marriage Theorem"
short["inclusion-exclusion"] = "Inclusion–Exclusion"
short["mobius-inversion"] = "Möbius Inversion"
short["handshaking-lemma"] = "Handshaking Lemma"
short["youngs-inequality-products"] = "Young's Inequality"
short["law-of-cosines"] = "Law of Cosines"
short["gauss-lemma-primitive-product"] = "Gauss's Lemma"
short["determinant-multiplicativity"] = "Determinant det(MN)"
short["de-moivre-theorem"] = "De Moivre's Theorem"
short["bayes-theorem"] = "Bayes' Theorem"
short["markov-inequality"] = "Markov's Inequality"
short["chebyshev-inequality"] = "Chebyshev's Inequality"
short["liouville-theorem-complex"] = "Liouville's Theorem"
short["eisenstein-criterion"] = "Eisenstein's Criterion"
short["vieta-formulas"] = "Vieta's Formulas"
short["orbit-stabilizer"] = "Orbit–Stabilizer"
short["burnside-lemma"] = "Burnside's Lemma"
short["sylow-first-existence"] = "Sylow's First Theorem"
short["abel-summation"] = "Abel Summation"
# v45 Core12 short forms (full scoped titles on records).
short["halting-problem-undecidability"] = "Halting Problem"
short["abel-ruffini-criterion-one-direction"] = "Abel–Ruffini Criterion"
short["galois-correspondence"] = "Galois Correspondence"
short["central-limit-theorem-iid"] = "Central Limit Theorem"
short["strong-law-of-large-numbers"] = "Strong Law"
short["hahn-banach-normed-extension"] = "Hahn–Banach Theorem"
short["stone-weierstrass-real"] = "Stone–Weierstrass"
short["tychonoff-product-compactness"] = "Tychonoff's Theorem"
short["holomorphic-implies-analytic"] = "Holomorphic ⇒ Analytic"
short["stirling-formula"] = "Stirling's Formula"
short["irrationality-of-pi"] = "Irrationality of π"
short["minkowski-convex-body"] = "Minkowski Convex Body"
short_js = "var SHORT_LABEL = " + json.dumps(short, ensure_ascii=False, separators=(",", ":")) + ";"
# SHORT_LABEL is a single line — replace that line only (a block patch to the
# next section header would delete the whole graph-logic section).
# Cycle 23: the short map can grow (Poincaré), so replace the
# whole line by regex rather than the v3 template literal.
_m_short = re.search(r"var SHORT_LABEL = \{[^}]*\};", html)
assert _m_short, "PATCH FAIL [SHORT_LABEL]: line not found"
html = html[:_m_short.start()] + short_js + html[_m_short.end():]

# ---- 5b. Cycle 20: Level 4 LEVELS entry (before step 6) ----
_l4copy = json.loads((_HERE / "level4-copy.json")
                     .read_text(encoding="utf-8"))
_l4_entry = (" { n:%d, name:%s, lede:%s,\n"
             "   skills:%s,\n"
             "   scaffold:%s,\n"
             "   visit:%s }" % (
                 _l4copy["n"],
                 json.dumps(_l4copy["name"], ensure_ascii=False, separators=(",", ":")),
                 json.dumps(_l4copy["lede"], ensure_ascii=False, separators=(",", ":")),
                 json.dumps(_l4copy["skills"],
                            ensure_ascii=False, separators=(",", ":")),
                 json.dumps(_l4copy["scaffold"],
                            ensure_ascii=False, separators=(",", ":")),
                 json.dumps(_l4copy.get("visit", []),
                            ensure_ascii=False, separators=(",", ":"))))
html, _n4 = re.subn(r"(visit:\[[^\]]*\] \})\n\];",
                    lambda _mo: _mo.group(1) + ",\n" + _l4_entry
                    + "\n];", html, count=1)
assert _n4 == 1, "C20-LEVEL4: LEVELS array end not found"

# ---- 6. LEVELS visit lists: derived from model["pathways"] ----
# The template's LEVELS entries carry pedagogical copy (name/lede/
# skills/scaffold) that is NOT in the model — only the visit arrays
# are derived: pathway.steps (MN-THM ids, in order) -> legacy ids,
# matched to the LEVELS entry with the same n. Admitting a theorem
# into a pathway updates the page with no template edit.
# Cycle 13, Gemini Cycle 13 (d)3: the old step only asserted the
# legacy ids were present, so a new theorem needed a hand-edited
# template (the Cycle 12 dummy-5th-theorem break test had to patch
# the scratch template's visit array by hand). A pathway level with
# no LEVELS entry in the template fails loudly here — a genuinely
# new level needs template copy (name/lede/skills/scaffold), which
# is a template concern, not a silent omission.
# v45: the Core12 theorems were admitted to the model (with a
# recorded level each) but never added to any pathway's steps, so
# pathway-only derivation silently dropped all 12 from every
# visit array (R8). A theorem in no pathway is therefore appended,
# in model order, to the visit array of its own recorded level —
# the same level its proof page displays. Pathway order and
# membership are otherwise untouched (incl. the recorded
# sqrt2 repeat across Levels 2/3), and a level with no pathway
# still fails loudly below rather than dropping the theorem.
_in_pathway = {s for _pth in m["pathways"] for s in _pth["steps"]}
_pathway_levels = {p["level"] for p in m["pathways"]}
_extra_visit = {}
for _t in m["theorems"]:
    if _t["id"] in _in_pathway:
        continue
    assert _t["level"] in _pathway_levels, (
        f"LEVELS: {_t['legacy_id']} is in no pathway and its "
        f"level {_t['level']} has no pathway/LEVELS entry")
    _extra_visit.setdefault(_t["level"], []).append(_t["legacy_id"])
_visit_union = set()
for _pth in sorted(m["pathways"], key=lambda p: p["level"]):
    _visit = ([LEGACY[s] for s in _pth["steps"]]
              + _extra_visit.get(_pth["level"], []))
    _visit_union |= set(_visit)
    _pat = re.compile(r"(\{ n:%d,.*?visit:)\[[^\]]*\]"
                       % _pth["level"], re.S)
    html, _n = _pat.subn(
        lambda _mo: _mo.group(1) + json.dumps(_visit, ensure_ascii=False,
                                              separators=(",", ":")),
        html, count=1)
    assert _n == 1, (f"LEVELS entry n={_pth['level']} not found exactly "
                     f"once in the template")
# Cross-check the visit arrays themselves (the R8 suite check
# asserts the same from the built page). The old substring check
# over the whole page could never fail for an admitted theorem —
# its id already occurs in PROOFS/POS — which is how the Core12
# omission shipped to the v45 build undetected by the builder.
assert _visit_union == set(LEGACY.values()), (
    "LEVELS visit arrays missing legacy ids "
    f"{sorted(set(LEGACY.values()) - _visit_union)} / unknown "
    f"{sorted(_visit_union - set(LEGACY.values()))}")

# ---- 7. Back-nav fix (§19.1, build v4) ----
# NOTE: the v3 export on disk ALREADY contains the full fix — the summary's
# claim that it does not was wrong. Verify it is present; do not re-apply.
# (openDetail(id, origin), detailOrigin, dynamic backLabel, graph/journey/
# explore call sites, showView 'graph'→'universe' alias.)
def assert_present(needle, label):
    assert needle in html, f"BACK-NAV CHECK FAIL [{label}]: missing from template: {needle[:70]!r}"


assert_present("var detailOrigin = 'explore';", "detailOrigin declaration")
assert_present("function openDetail(id, origin){", "openDetail signature")
assert_present("detailOrigin = origin || 'explore';", "origin stored")
assert_present("var backLabel = detailOrigin === 'graph' ? '← Back to Graph' : (detailOrigin === 'journey' ? '← Back to Proof Journey' : '← Back to Explore');", "dynamic back label")
assert_present("showView(detailOrigin)", "back handler uses detailOrigin")
assert_present("if (name === 'graph') name = 'universe';", "showView graph alias")
assert_present("openDetail(p.id, 'explore')", "explore call site")
assert_present("openDetail(b.getAttribute('data-proof'), 'journey')", "journey call site")
assert_present("btn.onclick=function(){ openDetail(id, 'graph'); };", "graph call site")
print("Back-nav fix (§19.1) confirmed present in template — not re-applied.")

# ---- 8. MN- ID display in cards and detail pages ----
# Idempotent: already applied in the v5 export.
patch_once_idempotent(
    "'<p class=\"meta\">'+p.source+'<br>Author: '+p.author+' · '+p.when+'</p>'+",
    "'<p class=\"meta\">'+p.mnId+' · '+p.source+'<br>Author: '+p.author+' · '+p.when+'</p>'+",
    "card MN id")
patch_once_idempotent(
    "'+p.field+' · Proof Journey Level '+p.level+'</p>'+",
    "'+p.mnId+' · '+p.field+' · Proof Journey Level '+p.level+'</p>'+",
    "detail MN id")

# ---- 9. Footer: model provenance note ----
# Idempotent: already applied in the v5 export.
patch_once_idempotent(
    "<p>Access to browse the proven collection is free — <strong>£0</strong>. No paid tier is on sale in this prototype, and no price is quoted anywhere until pricing is properly researched.</p>",
    "<p>Access to browse the proven collection is free — <strong>£0</strong>. No paid tier is on sale in this prototype, and no price is quoted anywhere until pricing is properly researched.</p>\n    " + _counts_paragraph(),
    "footer model note")

# ---- 10. Scroll restoration on Back (§19.3 fix, build v6) ----
# Defect 1 (live v5 click-through, Q3 FAIL): Back from a detail page always
# returned to the TOP of the list page (Journey Level 3 -> detail -> Back
# landed at Level 1; same for Graph). Cause: showView() scrolls to top on
# every non-detail return. Fix per §19.3: record window.scrollY (and the
# originating Journey level) before openDetail() and restore it on Back.
# Tab clicks still scroll to top — only the Back button restores position.
patch_once_idempotent(
    "var detailOrigin = 'explore';",
    "var detailOrigin = 'explore';\nvar detailReturnScroll = 0;\nvar detailReturnLevel = null;\nvar backFromDetail = false;",
    "scroll-restore state vars")
patch_once_idempotent(
    "  detailOrigin = origin || 'explore';",
    "  detailOrigin = origin || 'explore';\n  detailReturnScroll = window.scrollY;",
    "record scrollY in openDetail")
patch_once_idempotent(
    "b.addEventListener('click',function(){ openDetail(b.getAttribute('data-proof'), 'journey'); });",
    "b.addEventListener('click',function(){ detailReturnLevel = L.n; openDetail(b.getAttribute('data-proof'), 'journey'); });",
    "record originating Journey level")
patch_once_idempotent(
    "document.getElementById('back-btn').addEventListener('click',function(){ showView(detailOrigin); });",
    "document.getElementById('back-btn').addEventListener('click',function(){ backFromDetail = true; showView(detailOrigin); });",
    "Back button sets restore flag")
patch_once_idempotent(
    '  if (name!=="detail") window.scrollTo({top:0});',
    '  if (name!=="detail") { if (backFromDetail) { backFromDetail = false; window.scrollTo({top:detailReturnScroll}); } else { window.scrollTo({top:0}); } }',
    "showView restores scroll on Back only")

# ---- 11. Evidence-cell wrapping at narrow width (§21, build v6) ----
# Defect 2 (live v5 click-through, Q5): on the Pythagoras detail page at
# narrow width the "Formal Lean verification" evidence cell was clipped at
# the right edge — long unbroken Lean identifiers (e.g.
# EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two,
# Mathlib/Geometry/Euclidean/Angle/Unoriented/RightAngle.lean:326) ran off
# the card/viewport. The note cell had no wrapping rule. Fix: long
# identifiers wrap/break inside the evidence cell. Ancestry timeline
# untouched (it was fine).
patch_once_idempotent(
    "  table.evidence td.note{color:var(--ink-dim)}",
    "  table.evidence td.note{color:var(--ink-dim);overflow-wrap:anywhere;word-break:break-word}",
    "evidence note cell wraps long identifiers")

# ---- 12. Lean code-block wrapping at narrow width (§22, build v7) ----
# Defect (live v6 re-test, 5 Dec 2026): in the Lean Verification Centre the
# Test.lean <pre> block is cut at the card's right edge at narrow width
# ("theorem three_dvd_twelve : 3 ∣ 12 := by d…"). Cause: .term pre relied
# on overflow-x:auto alone — the lines scroll sideways inside the block but
# the visible text is truncated at the card edge with no wrap, unlike the
# evidence cell which §21 made wrap. Fix: same pattern as the §21 evidence
# fix — long lines wrap inside the block at all widths. Applies to every
# .term pre (Test.lean, terminal transcript, VerifyClassics.lean, axiom
# audit): the VerifyClassics lines are far longer than Test.lean's, so the
# same latent cut applies to them at narrow width. overflow-x:auto is kept
# as a fallback for any single unbreakable token wider than the card.
patch_once_idempotent(
    "  .term pre{margin:0;padding:16px;overflow-x:auto;font-family:var(--mono);font-size:.84rem;line-height:1.65;color:var(--code-ink)}",
    "  .term pre{margin:0;padding:16px;overflow-x:auto;font-family:var(--mono);font-size:.84rem;line-height:1.65;color:var(--code-ink);white-space:pre-wrap;overflow-wrap:anywhere;word-break:break-word}",
    "lean code block wraps at narrow width")

# Post-generation assertions: both v6 fixes must be present in the output.
for needle, label in [
    ("detailReturnScroll = window.scrollY;", "scroll recorded in openDetail"),
    ("detailReturnLevel = L.n;", "originating level recorded"),
    ("backFromDetail = true; showView(detailOrigin);", "Back sets restore flag"),
    ("window.scrollTo({top:detailReturnScroll});", "scroll restored on Back"),
    ("table.evidence td.note{color:var(--ink-dim);overflow-wrap:anywhere;word-break:break-word}", "evidence cell wrap rule"),
    ("  .term pre{margin:0;padding:16px;overflow-x:auto;font-family:var(--mono);font-size:.84rem;line-height:1.65;color:var(--code-ink);white-space:pre-wrap;overflow-wrap:anywhere;word-break:break-word}", "lean code block wrap rule"),
]:
    assert needle in html, f"V6 FIX CHECK FAIL [{label}]: missing from generated output: {needle[:70]!r}"
print("v6 fixes confirmed in generated output (scroll restoration + evidence wrap).")
print("v7 fix confirmed in generated output (lean code block wrap).")

# ---- 12b. Footer: latest Lean verification re-run (Cycle 4, spec §4.5;
#       Cycle 6 error-state policy, spec §3.6/§4.5; Cycle 8 ERROR/FAIL split) ----
# A page must never show a green "verified" indicator on the strength of
# a stale successful run while the latest re-run is FAIL or ERROR. The
# footer therefore surfaces the latest run from
# lean-test/runs/latest.json (result + run file + run_finished_utc +
# verify_file_sha256 prefix). The latest-run line is LOAD-BEARING:
# if latest.json is missing, malformed, or its SHAs do not match the
# model pins and the Lean files on disk, the build FAILS LOUDLY and
# ships nothing — a build must never silently carry a stale or
# unverifiable latest-run line. ERROR and FAIL are DIFFERENT policies
# (Cycle 8, spec §3.6/§4.5): an ERROR latest run renders a prominent
# top-of-page banner and qualifies the footer verification-runs count,
# so the per-proof "Formal Lean verification: present" rows (which
# record the MN-VRF history) and the footer count do not stand
# unqualified beside a non-PASS latest run; a FAIL latest run REFUSES
# the build while any formal proof still claims verification_status ==
# "verified" in the model — a FAIL build is only possible once every
# affected proof has already been flipped to failed. Idempotent: any
# previous latest-run paragraph is removed first, then the current one
# is inserted after the Data model paragraph. If no run record exists,
# the build fails (it does not imply a run).
_latest_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "..", "lean-test", "runs", "latest.json")
try:
    _latest = json.load(open(_latest_path))
    _res = _latest.get("result")
    _file = _latest.get("run_file")
    _when = _latest.get("run_finished_utc", "")
    _lat_env = _latest.get("environment", {})
    if _res not in ("PASS", "FAIL", "ERROR"):
        raise ValueError(f"latest.json result is {_res!r}, not PASS/FAIL/ERROR")
    if not _file:
        raise ValueError("latest.json has no run_file")
    if not _when:
        raise ValueError("latest.json has no run_finished_utc")
    # SHA cross-check: latest.json environment SHAs must equal the
    # model pins AND the Lean files on disk (same rule as T12).
    _env = m.get("environment", {})
    for _field, _rel in (("verify_file_sha256", _env.get("verify_file")),
                         ("test_file_sha256", _env.get("test_file"))):
        _disk_sha = hashlib.sha256(
            open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              "..", _rel), "rb").read()).hexdigest()
        if not (_lat_env.get(_field) == _env.get(_field) == _disk_sha):
            raise ValueError(
                f"latest.json {_field} mismatch: latest="
                f"{str(_lat_env.get(_field))[:12]} model="
                f"{str(_env.get(_field))[:12]} disk={_disk_sha[:12]}")
    try:
        _date = datetime.datetime.fromisoformat(_when).strftime("%-d %b %Y, %H:%M UTC")
    except (ValueError, TypeError):
        raise ValueError(f"latest.json run_finished_utc is not ISO: {_when!r}")
    _sha_prefix = str(_lat_env.get("verify_file_sha256", ""))[:12]
    _latest_line = (f"<p>Latest Lean verification re-run: <strong>{_res}</strong> — "
                    f"{_file} ({_date}; run_finished_utc {_when}; "
                    f"verify_file_sha256 {_sha_prefix}…). Routine re-runs are "
                    f"logged in <code>lean-test/runs/</code>; formal MN-VRF "
                    f"records are minted only for material events (spec §3.6).</p>")
except (OSError, ValueError) as _exc:
    print(f"GENERATOR FAIL: latest Lean run line is not verifiable: {_exc}",
          file=sys.stderr)
    print("Refusing to ship a build with a stale or unverifiable "
          "latest-run line (spec §3.6/§4.5, Cycle 6 error-state policy).",
          file=sys.stderr)
    sys.exit(1)
if _res == "FAIL":
    # Cycle 8 fail-closed build (c): a FAIL latest run is a refutation.
    # Refuse to ship while ANY formal proof still claims verified —
    # otherwise the page would show "verified" beside a refuted run.
    # The operator must flip the affected proof(s) to failed first
    # (minting an MN-VRF, spec §4.5); only then can a FAIL build
    # proceed, with the FAIL banner below.
    # Cycle 10, Gemini Cycle 9 (c) Gap 2: flipping the formal
    # proof's status alone is NOT enough — the refusal also fires
    # while any proof WITH a formalisation still shows dimension 3
    # ("Formal Lean verification") as "present". That dimension is
    # what the page actually displays per proof; a FAIL build must
    # never ship a "present" row beside a refuted run. The flip
    # (status -> failed AND dimension 3 -> absent) is the one
    # atomic operator step the §4.5 lifecycle requires.
    _still_verified = [f["id"] for f in m.get("formal_proofs", [])
                       if f.get("verification_status") == "verified"]
    _dim3_present = [p["id"] for p in m.get("proofs", [])
                     if p.get("formalisation")
                     and p.get("evidence", {}).get(
                         "formal_lean_verification", {}).get("value")
                     == "present"]
    if _still_verified or _dim3_present:
        print("GENERATOR FAIL: latest Lean run is FAIL but formal "
              f"proof(s) {_still_verified} still claim verified and/or "
              f"formalised proof(s) {_dim3_present} still show Formal "
              "Lean verification as 'present' — refusing to ship a "
              "refuted proof beside a 'verified' label (spec "
              "§3.6/§4.5, Cycle 8 fail-closed build, Cycle 10 dim3 "
              "refinement). Flip the affected proof(s) to failed "
              "(mint an MN-VRF) AND their dimension 3 to 'absent' "
              "first.", file=sys.stderr)
        sys.exit(1)
html = re.sub(r"\n    <p>Latest Lean verification re-run:.*?</p>", "", html,
              flags=re.S)
_data_model_p = _counts_paragraph()
assert _data_model_p in html, "footer Data model paragraph missing — cannot add latest-run line"
if _res != "PASS":
    # Per-result wording (Cycle 8): ERROR is "unconfirmed" (the check
    # did not complete); FAIL is "FAILED" (the proof is refuted) and is
    # only reachable here once every affected formal proof has already
    # been flipped to failed (see the refusal above).
    # Cycle 12, Gemini Cycle 11 (c) Defect 2: the FAIL banner and
    # footer note used to say the per-proof "Formal Lean
    # verification: present" rows record the MN-VRF history — false
    # in the FAIL state, because step 12b refuses to build until
    # every formalised proof's dimension 3 reads "absent", so there
    # ARE no "present" rows on the page. The FAIL wording now says
    # the rows read "absent". The ERROR wording is unchanged — in
    # the ERROR state the proofs still claim verified and the
    # "present" rows really are on the page.
    _n_vrf = len(m['verification_runs'])
    if _res == "FAIL":
        _banner_status = "verification FAILED"
        _banner_tail = (" The per-proof “Formal Lean verification” rows "
                        "below now read “absent” — every affected formal "
                        "proof has already been flipped to failed.")
        _footer_note = (f" <em>Note: the latest re-run FAILED — the {_n_vrf} "
                        "verification runs above are the recorded MN-VRF "
                        "records, not the latest re-run outcome; every "
                        "affected formal proof has already been flipped "
                        "to failed, and the per-proof “Formal Lean "
                        "verification” rows below now read “absent”.</em></p>")
    else:  # ERROR
        _banner_status = "verification status unconfirmed"
        _banner_tail = (" The per-proof “Formal Lean verification: present” "
                        "rows below record the MN-VRF history, not this "
                        "latest re-run.")
        _footer_note = (f" <em>Note: the latest re-run did not pass — the {_n_vrf} "
                        "verification runs above are the recorded MN-VRF "
                        "records, not the latest re-run outcome; per-proof "
                        "“Formal Lean verification: present” rows record "
                        "that same MN-VRF history.</em></p>")
    # Qualify the footer count: the verification runs are the
    # recorded MN-VRF records, not the latest re-run's outcome.
    _data_model_p = _data_model_p.replace("</p>", _footer_note, 1)
    _banner = (f'<div id="lean-check-banner" style="background:var(--red-solid);color:var(--ink-on-danger);'
               f'padding:14px 18px;font-weight:bold;font-size:1.05rem;">'
               f"Latest automated Lean check: <strong>{_res}</strong> ({_when}) "
               f"— {_banner_status}.{_banner_tail}</div>")
    assert html.count("<body>") == 1, "expected exactly one <body> tag"
    html = html.replace("<body>", "<body>\n    " + _banner, 1)
# Insert the (possibly qualified) Data model paragraph + latest-run line.
_plain_p = _counts_paragraph()
assert _plain_p in html, "footer Data model paragraph missing — cannot add latest-run line"
html = html.replace(_plain_p, _data_model_p + "\n    " + _latest_line, 1)

# ---- 12c. Footer: copyright / licence notice (Cycle 24 Inc 1) ----
# Jake's ownership directive (7 Dec 2026): MATHNET is his
# property; viewing and learning are free, copying / duplicating
# / modifying / redistributing / commercial reuse of the
# compilation, evidence records, text, visualisations or
# software needs his prior written permission. The notice
# disclaims ownership of the underlying theorems themselves
# (public mathematics) and leaves third-party libraries under
# their own licences. Inserted inside <footer> immediately
# after the derived Data model paragraph; that paragraph is
# never altered or duplicated (R7 asserts count == 1, R29
# guards this block verbatim).
_FOOTER_LEGAL = (
    '<div class="footer-legal" aria-label="Copyright and licence">\n'
    '      <p class="footer-copyright"><strong>&copy; 2026 J. '
    'Riley. All rights reserved.</strong> The MATHNET name, site '
    'design, software, original prose, structured proof '
    'presentations, evidence records, and curated compilation '
    'are the exclusive property of J. Riley.</p>\n'
    '      <p class="footer-licence"><strong>Viewing and '
    'learning are free</strong> for personal, non-commercial '
    'study. Copying, scraping, duplicating, modifying, '
    'redistributing, mirroring, or commercially reusing '
    'MATHNET&rsquo;s compilation, evidence records, text, '
    'visualisations, or software without prior written '
    'permission from J. Riley is prohibited.</p>\n'
    '      <p class="footer-public-math"><strong>Public '
    'mathematics notice:</strong> This licence applies strictly '
    'to MATHNET&rsquo;s original presentation, software, and '
    'curated compilation. MATHNET does not claim ownership of '
    'the underlying mathematical theorems, definitions, or '
    'historical proofs themselves, which are public mathematics '
    'belonging to no one. Referenced third-party libraries '
    '(including Lean 4 and Mathlib) remain under their own '
    'respective licences.</p>\n'
    '    </div>')
assert html.count(_data_model_p) == 1, (
    "footer Data model paragraph not found exactly once — "
    "cannot insert the copyright/licence notice")
html = html.replace(_data_model_p,
                    _data_model_p + "\n    " + _FOOTER_LEGAL, 1)
# (The template's stale original Data model paragraph is
# removed by the Cycle 15 block below, which then asserts
# exactly one "Data model:" remains; R7 guards the shipped
# page. Here we only pin that the legal block landed once.)
assert html.count('class="footer-legal"') == 1, (
    "copyright/licence block not present exactly once")

# Cycle 15 (own finding): the template's footer carries TWO stale
# hardcoded counts the generator never touched. Step 9 above inserts
# the derived Data model paragraph after "Access to browse", but the
# template's ORIGINAL Data model paragraph (still saying "4 theorems,
# 12 proof records…") stayed in the footer below it — so every shipped
# build from v8 to v14 showed two contradictory Data model lines.
# The template also hardcodes the collection size in two more places:
# the section-sub "Four records: four established proven results"
# and the footer "Credibility first" sentence ("four established
# proven results"). Remove the template-original Data model paragraph
# and derive all three sentences from the model; the shipped page
# must carry exactly one "Data model:" paragraph (asserted in
# test_prototype.py R7).
_STALE_DM = ("<p>Data model: <strong>mathnet-model-v1.json</strong> — "
             "4 theorems, 12 proof records, 8 dependency edges "
             "(1 theorem→theorem), 5 formal proofs, 6 verification "
             "runs. The model is the source of truth; this page is "
             "generated from it.</p>")
assert html.count(_STALE_DM) == 1, (
    "template-original Data model paragraph not found exactly once — "
    "the template changed; update this removal")
html = html.replace(_STALE_DM, "", 1)
_CRED = "Four records: four established proven results"
assert html.count(_CRED) == 1, (
    "section-sub collection-size sentence not found exactly once — "
    "the template changed; update this patch")
html = html.replace(_CRED,
                    f"{len(m['theorems'])} records: "
                    f"{len(m['theorems'])} established proven results", 1)
_CRED2 = "deliberately small: four established proven results"
assert html.count(_CRED2) == 1, (
    "Credibility-first sentence not found exactly once — the template "
    "changed; update this patch")
html = html.replace(_CRED2,
                    f"deliberately small: {len(m['theorems'])} "
                    f"established proven results", 1)
assert html.count("Data model:") == 1, (
    "more than one Data model paragraph remains")

# ---- 14. Hero + Lean Centre: derive stale hardcoded copy from the
#       model / Lean files (Cycle 16, live-page fixes #1 and #2) ----
# The template hardcodes the collection size in the hero (tagline +
# scope-strip pill) and in the Lean Centre (section-sub, replay
# paragraph, "VerifyClassics.lean — the five checks" headings, "What
# this means" paragraph, Run-date ver-box, Axiom-audit headings +
# code). Cycle 15 fixed the footer + two section-subs but MISSED
# these, so the live v15 page said "Four records" / "4 established
# proven results" / "four classical theorems" / "the five checks"
# beside a footer claiming 7 theorems and 8 formal proofs. All of it
# is now derived: counts from the model, the VerifyClassics examples
# from the actual Lean file on disk, the axiom audit from the latest
# run record (_latest, read in step 12b). Nothing here is invented:
# the per-theorem wording stays exactly what the Lean file says.
_n_thm = len(m["theorems"])
_n_formalised = len({p["theorem_id"] for p in m["proofs"]
                     if p.get("formalisation")})
_n_formal = len(m["formal_proofs"])
_NUMWORDS = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five",
             6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten",
             11: "eleven", 12: "twelve"}


def _nw(n):
    return _NUMWORDS.get(n, str(n))


_lean_ver = _env.get("lean_toolchain", "").split(":v")[-1]
_mathlib_rev = _env.get("mathlib_rev", "")
_run_date = datetime.datetime.fromisoformat(_when).strftime("%-d %b %Y")
# Hero: tagline + scope-strip pill.
patch_once("Four records here are established results with traceable proofs.",
           f"{_nw(_n_thm).capitalize()} records here are established "
           "results with traceable proofs.", "HERO-TAGLINE")
patch_once("<span><b>4</b>&nbsp; established proven results</span>",
           f"<span><b>{_n_thm}</b>&nbsp; established proven results</span>",
           "HERO-PILL")
# Lean Centre: section-sub + replay paragraph. The replay date is
# dropped (the footer carries the current run date) and the tense is
# present — the file is re-run every cycle, so a pinned 5 Dec 2026
# date was stale the moment Cycle 13 ran.
patch_once("type-checks the four classical theorems against the Mathlib library.",
           f"type-checks the {_nw(_n_formalised)} classical theorems "
           "against the Mathlib library.", "LEAN-SUB")
patch_once("each of the four results exists as a formalised theorem in Mathlib",
           f"each of the {_nw(_n_formalised)} results exists as a "
           "formalised theorem in Mathlib", "LEAN-REPLAY-COUNT")
patch_once("on 5 Dec 2026 MATHNET's own file VerifyClassics.lean was type-checked "
           f"locally against the Mathlib v4.36.0 pre-built library (revision "
           "fc4f59e577feb1a4956671bc04ac18aaaf8cd842), Lean 4.36.0, and it passed "
           "with exit code 0.",
           "MATHNET's own file VerifyClassics.lean is type-checked locally "
           f"against the Mathlib v{_lean_ver} pre-built library (revision "
           f"{_mathlib_rev}), Lean {_lean_ver}, and it passes with exit "
           "code 0 — the latest re-run is recorded in the footer below.",
           "LEAN-REPLAY-DATE")
patch_once("the four theorems were type-checked locally against Mathlib "
           "v4.36.0 (fc4f59e) pre-built .olean cache with exit 0 and "
           "standard axiom closure; upstream proofs not recompiled from source.",
           f"the {_nw(_n_formalised)} theorems were type-checked locally "
           f"against Mathlib v{_lean_ver} ({_mathlib_rev[:7]}) pre-built "
           ".olean cache with exit 0 and standard axiom closure; upstream "
           "proofs not recompiled from source.", "LEAN-MEANS")
# Run-date ver-box (the two demonstrations shown are still Test.lean
# + VerifyClassics.lean; only the date was stale).
patch_once('<div class="vv">5 Dec 2026 · two runs</div>',
           f'<div class="vv">{_run_date} · two runs</div>', "LEAN-RUNDATE")
# VerifyClassics examples, read from the actual Lean file on disk.
# An example statement is the lines from "example" to the next blank
# line, joined — the proof term may sit on a continuation line (the
# sum example ends ":=\\n  Finset.sum_range_id (n + 1)"), so a
# "stop at :=" rule would truncate it.
_verify_rel = _env.get("verify_file")
_verify_disk = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "..", _verify_rel)
_verify_lines = open(_verify_disk).read().splitlines()
_examples = []
_cur = None
for _ln in _verify_lines:
    if _ln.startswith("example"):
        _cur = [_ln]
    elif _cur is not None and _ln.strip() == "":
        _examples.append(" ".join(" ".join(_cur).split()))
        _cur = None
    elif _cur is not None:
        _cur.append(_ln)
if _cur is not None:
    _examples.append(" ".join(" ".join(_cur).split()))
_axiom_decls = [_ln.split("axioms", 1)[1].strip()
                for _ln in _verify_lines
                if _ln.startswith("#print axioms ")]
_n_checks = len(_axiom_decls)
# Cycle 23: community-certified formal proofs (RH) are not
# in VerifyClassics.lean — the local file covers local-basis
# formal proofs only (T14/T20 guard the partition).
_local_formal = [f for f in m["formal_proofs"]
                 if f.get("verification_basis")
                 != "community_certification"]
assert _n_checks == len(_local_formal), (
    f"VerifyClassics.lean has {_n_checks} #print-axioms declarations "
    f"but the model has {len(_local_formal)} local formal proofs — "
    "file and model disagree (one example may carry two "
    "declarations, e.g. the Rational Root conjunction)")
_decl_names = [f["mathlib_declaration"] for f in _local_formal]
for _d in _decl_names:
    # Dot notation (hp.irrational_sqrt for
    # Nat.Prime.irrational_sqrt) resolves to the same
    # declaration — the kernel type-check is the authority;
    # accept the dotted suffix form.
    _suffix = "." + _d.rsplit(".", 1)[-1]
    assert any(_d in _ex or _suffix in _ex for _ex in _examples), (
        f"formal proof declaration {_d} not found in VerifyClassics.lean")
# Axiom audit, from the latest run record (same source as the footer).
_axioms = _latest.get("verifyclassics", {}).get("axioms", {})
assert set(_axioms) == set(_decl_names), (
    "latest run axiom declarations do not match the model formal proofs")
# Cycle 17 (Gemini Cycle 17 (e)1): a declaration with no axioms is
# emitted as "'D' does not depend on any axioms" — the old form
# "'D' depends on axioms: []" was both ugly and a false-fail for
# R12's exact-phrase assertion on an axiom-free theorem.
_axiom_lines = [(f"'{d}' does not depend on any axioms"
                 if not _axioms[d] else
                 f"'{d}' depends on axioms: [{', '.join(_axioms[d])}]")
                for d in _decl_names]
# Headings (each appears twice: section heading + terminal head).
assert html.count("VerifyClassics.lean — the five checks") == 2, (
    "VerifyClassics checks heading not found twice — template changed")
html = html.replace("VerifyClassics.lean — the five checks",
                    f"VerifyClassics.lean — the {_nw(_n_checks)} checks")
assert html.count("Axiom audit — #print axioms, run 5 Dec 2026 ~17:46 UTC, "
                  "exit code 0") == 2, (
    "Axiom audit heading not found twice — template changed")
html = html.replace("Axiom audit — #print axioms, run 5 Dec 2026 ~17:46 UTC, "
                    "exit code 0",
                    f"Axiom audit — #print axioms, latest re-run {_run_date}, "
                    "exit code 0")
# Code blocks (patch_block replaces from the match up to </pre>).
patch_block(r"<pre>example : \{ p : ℕ", "</pre>",
            "<pre>" + "\n".join(_examples), "VERIFYCLASSICS-PRE")
patch_block(r"<pre>'Nat\.infinite_setOfPred_prime' depends on axioms:",
            "</pre>", "<pre>" + "\n".join(_axiom_lines), "AXIOM-PRE")

# ---- 15. Graph interactivity (Cycle 16, Jake's ask ~02:03am) ----
# Node hover preview, dependency-path highlight, edge click, drag
# nodes. All data-driven from the emitted PROOFS / CONCEPTS / EDGES /
# POS — the generator only patches the template; no data, copy or
# spec changes. No sound, no autoplay, nothing moves on its own.
# CSS: preview card + edge-info panel + invisible edge hit-lines.
patch_once("  .node.dim{opacity:.18}",
           "  .node.dim{opacity:.18}\n"
           "  .edge-hit{stroke:transparent;stroke-width:26;pointer-events:stroke;cursor:pointer}\n"
           "  .edge.chain{stroke:var(--cyan);stroke-width:2.5;opacity:1}\n"
           "  .edge-label.chain{fill:var(--cyan);font-weight:700}\n"
           "  #chain-banner{display:flex;align-items:center;gap:12px;margin:10px 0 0;padding:8px 14px;border:1px solid var(--line);border-radius:10px;background:var(--panel);font-size:.92rem}\n"
           "  #chain-banner .cb-text{flex:1}\n"
           "  .chips{display:flex;flex-wrap:wrap;gap:8px;margin:6px 0 18px}\n"
           "  .chip{font:inherit;font-size:.88rem;padding:6px 12px;border-radius:999px;border:1px solid var(--line);background:var(--panel);color:var(--ink);cursor:pointer}\n"
           "  .chip:hover{border-color:var(--cyan)}\n"
           "  .chip.concept{cursor:default;color:var(--ink-dim)}\n"
           "  .chip .chip-rel{color:var(--ink-faint);font-size:.78rem;margin-left:6px}\n"
           "  .tl-link{font:inherit;font-weight:500;background:none;border:none;padding:0;color:var(--cyan);cursor:pointer;text-align:left}\n"
           "  .tl-link:hover{text-decoration:underline}\n"
           "  .copy-btn{font:inherit;font-size:.78rem;padding:4px 10px;border-radius:8px;border:1px solid var(--line);background:var(--bg2);color:var(--ink-dim);cursor:pointer}\n"
           "  .copy-btn:hover{border-color:var(--cyan);color:var(--ink)}\n"
           "  .formal-lean{margin:14px 0;border:1px solid var(--line);border-radius:12px;background:var(--panel);padding:12px 14px}\n"
           "  .formal-lean pre{font-family:var(--mono);font-size:.82rem;white-space:pre-wrap;word-break:break-word;margin:8px 0}\n"
           "  .formal-lean .formal-src{color:var(--ink-faint);font-size:.82rem;margin:4px 0 0}\n"
           "  .node:focus{outline:none}\n"
           "  .node:focus-visible circle.core{stroke:var(--ink);stroke-width:3}\n"
           "  .node:focus-visible .halo{stroke:var(--cyan);stroke-width:2.5}\n"
           "  #explore-count{margin:-6px 0 14px}\n"
           "  #node-preview{position:absolute;z-index:5;width:280px;background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:10px 12px;box-shadow:0 6px 24px var(--shadow-ink);pointer-events:none}\n"
           "  #node-preview .npv-title{font-family:var(--serif);font-weight:500;font-size:1rem;line-height:1.25}\n"
           "  #node-preview .npv-plain{color:var(--ink-dim);font-size:.85rem;margin-top:4px}\n"
           "  #node-preview .npv-count{color:var(--ink-faint);font-family:var(--mono);font-size:.68rem;letter-spacing:.1em;text-transform:uppercase;margin-top:6px}\n"
           "  #edge-info{margin-top:14px;border-top:1px solid var(--line);padding-top:12px}\n"
           "  #edge-info .ei-title{font-family:var(--serif);font-size:1rem;line-height:1.3}\n"
           "  #edge-info .ei-rel,#edge-info .ei-src{color:var(--ink-dim);font-size:.85rem;margin-top:4px}",
           "INTERACT-CSS")
# HTML: preview card inside the graph stage; edge-info in the side panel.
patch_once('          <svg id="graph-svg" viewBox="0 0 900 520" role="img" aria-label="Knowledge graph of proven theorems and the concepts they depend on"></svg>',
           '          <svg id="graph-svg" viewBox="0 0 900 520" role="img" aria-label="Knowledge graph of proven theorems and the concepts they depend on"></svg>\n'
           '          <div id="node-preview" class="hidden"><div class="npv-title" id="npv-title"></div><div class="npv-plain" id="npv-plain"></div><div class="npv-count" id="npv-count"></div></div>',
           "INTERACT-PREVIEW-DIV")
patch_once('        <button class="btn hidden" id="np-open">Open full proof page →</button>',
           '        <button class="btn hidden" id="np-open">Open full proof page →</button>\n'
           '        <div id="edge-info" class="hidden"><div class="ei-title" id="ei-title"></div><div class="ei-rel" id="ei-rel"></div><div class="ei-src" id="ei-src"></div></div>',
           "INTERACT-EDGE-DIV")
# Cycle 19: active-chain banner above the graph stage + the
# Explore "Showing X of Y theorems" counter.
patch_once('        <div class="graph-stage" id="graph-stage">',
           '        <div id="chain-banner" class="hidden" role="status"><span class="cb-text" id="chain-banner-text"></span><button class="btn ghost" id="chain-clear">Clear</button></div>\n'
           '        <div class="graph-stage" id="graph-stage">',
           "C19-CHAIN-BANNER-DIV")
patch_once('    <div class="cards" id="cards"></div>',
           '    <p id="explore-count" aria-live="polite"></p>\n'
           '    <div class="cards" id="cards"></div>',
           "C19-EXPLORE-COUNT-DIV")
# renderGraph: apply the highlight (chain computed once per render).
patch_once("  var visible = {};",
           "  highlightChain = highlightId ? dependencyChain(highlightId) : null;\n"
           "  var visible = {};", "INTERACT-HIGHLIGHT-CHAIN")
# Cycle 19: chain edges render stronger (stroke-width 2.5 + bright
# accent). An edge is a chain edge when its theorem end is in the
# highlighted chain and its other end is either another chain
# theorem or a supporting concept.
patch_once("  EDGES.forEach(function(e){",
           "  var _chainEdge = function(e){\n"
           "    if (!highlightChain) return false;\n"
           "    if (highlightChain.indexOf(e[1]) === -1) return false;\n"
           "    if (highlightChain.indexOf(e[0]) !== -1) return true;\n"
           "    for (var i=0;i<CONCEPTS.length;i++) if (CONCEPTS[i].id===e[0]) return true;\n"
           "    return false;\n"
           "  };\n"
           "  EDGES.forEach(function(e){",
           "C19-CHAIN-EDGE-FN")
patch_once('    line.setAttribute("class","edge"+((visible[e[0]]&&visible[e[1]])?"":" dim"));',
           '    line.setAttribute("class","edge"+((visible[e[0]]&&visible[e[1]])?"":" dim")+(_chainEdge(e)?" chain":""));',
           "C19-CHAIN-EDGE-CLASS")
patch_once('    t.setAttribute("text-anchor","middle"); t.setAttribute("class","edge-label"+((visible[e[0]]&&visible[e[1]])?"":" dim"));',
           '    t.setAttribute("text-anchor","middle"); t.setAttribute("class","edge-label"+((visible[e[0]]&&visible[e[1]])?"":" dim")+(_chainEdge(e)?" chain":""));',
           "C19-CHAIN-LABEL-CLASS")
patch_once('    if (fCheck!=="all" && p.checkTag!==fCheck) return false;',
           '    if (fCheck!=="all" && p.checkTag!==fCheck) return false;\n'
           '    if (highlightChain && highlightChain.indexOf(p.id) === -1) return false;',
           "INTERACT-PROOFVISIBLE")
# Edge hit-lines (the visible line is stroke-width 1 — too thin to
# click reliably). Appended after the label, so a click on the label
# itself also lands on the hit-line; node groups are drawn after the
# edges, so a node label on top of a line still wins the click.
patch_once("    t.textContent=e[2]; g.appendChild(t);",
           "    t.textContent=e[2]; g.appendChild(t);\n"
           "    var hit=document.createElementNS(NS,\"line\");\n"
           "    hit.setAttribute(\"x1\",a.x); hit.setAttribute(\"y1\",a.y);\n"
           "    hit.setAttribute(\"x2\",b.x); hit.setAttribute(\"y2\",b.y);\n"
           "    hit.setAttribute(\"class\",\"edge-hit\");\n"
           "    hit.addEventListener(\"click\",function(ev){ ev.stopPropagation(); showEdgeInfo(e); });\n"
           "    g.appendChild(hit);",
           "INTERACT-EDGE-HIT")
# Node listeners: click becomes the highlight toggle; theorems gain
# hover preview + drag (mousedown stops propagation so the stage pan
# never starts on a node drag).
patch_once('    grp.addEventListener("click",function(ev){ ev.stopPropagation(); if(isTheorem) selectProof(id); });',
           '    grp.addEventListener("click",function(ev){ ev.stopPropagation(); onNodeClick(id, isTheorem); });\n'
           '    if (isTheorem){\n'
           # Cycle 19 (MN-BL-08): keyboard navigation — theorem nodes
           # are focusable buttons; Enter/Space select + highlight
           # (same path as a click); focus is tracked so renderGraph
           # can restore it after the rebuild a selection triggers.
           '      grp.setAttribute("tabindex","0");\n'
           '      grp.setAttribute("role","button");\n'
           '      grp.setAttribute("data-node", id);\n'
           '      grp.setAttribute("aria-label", label + " \\u2014 " + sub + ". Press Enter to highlight its dependency chain.");\n'
           '      grp.addEventListener("keydown",function(ev){ if(ev.key==="Enter" || ev.key===" "){ ev.preventDefault(); onNodeClick(id, true); } });\n'
           '      grp.addEventListener("focus",function(){ _focusedNodeId = id; });\n'
           '      grp.addEventListener("blur",function(){ if (_focusedNodeId === id) _focusedNodeId = null; });\n'
           '      grp.addEventListener("mouseenter",function(){ showNodePreview(id, grp); });\n'
           '      grp.addEventListener("mouseleave",function(){ hideNodePreview(); });\n'
           '      grp.addEventListener("mousedown",function(ev){ ev.stopPropagation(); startNodeDrag(ev, id); });\n'
           # Cycle 17: touch node drag — a Touch has clientX/clientY
           # but no preventDefault, so startNodeDrag guards that call
           # (see below); the touchstart is non-passive and stops
           # propagation so the stage pan never starts on a node drag.
           '      grp.addEventListener("touchstart",function(ev){ if(ev.touches && ev.touches[0]){ ev.stopPropagation(); startNodeDrag(ev.touches[0], id); } },{passive:false});\n'
           '    }',
           "INTERACT-NODE-LISTENERS")
# Stage pan: record the press point so a click after a pan does not
# clear the highlight (a plain click on empty space does clear it).
patch_once("  stage.addEventListener('mousedown',function(e){ drag={s:pt(e),v:{x:view.x,y:view.y}}; });",
           "  stage.addEventListener('mousedown',function(e){ drag={s:pt(e),v:{x:view.x,y:view.y}}; stage._downPt=pt(e); });",
           "INTERACT-PAN-DOWN")
patch_once("  stage.addEventListener('touchstart',function(e){ drag={s:pt(e),v:{x:view.x,y:view.y}}; },{passive:true});",
           "  stage.addEventListener('touchstart',function(e){ drag={s:pt(e),v:{x:view.x,y:view.y}}; stage._downPt=pt(e); },{passive:true});",
           "INTERACT-PAN-TOUCHSTART")
patch_once("  window.addEventListener('mouseup',function(){ drag=null; });",
           "  window.addEventListener('mouseup',function(e){ if(drag && stage._downPt){ var p=pt(e), dx=p.x-stage._downPt.x, dy=p.y-stage._downPt.y; if(dx*dx+dy*dy>25) svg._panned=true; } drag=null; });",
           "INTERACT-PAN-UP")
patch_once("  window.addEventListener('touchend',function(){ drag=null; });",
           "  window.addEventListener('touchend',function(e){ if(drag && stage._downPt && e.changedTouches && e.changedTouches[0]){ var dx=e.changedTouches[0].clientX-stage._downPt.x, dy=e.changedTouches[0].clientY-stage._downPt.y; if(dx*dx+dy*dy>25) svg._panned=true; } drag=null; });",
           "INTERACT-PAN-TOUCHEND")
# The interactivity functions themselves, before the first renderGraph() call.
_INTERACT_JS = '''
/* ================= GRAPH INTERACTIVITY (Cycle 16; touch drag Cycle 17) ================= */
/* Hover preview, dependency-path highlight, edge click, drag nodes.
   All data-driven from the emitted PROOFS / CONCEPTS / EDGES / POS.
   No sound, no autoplay, nothing moves on its own. */
var highlightId = null;      /* theorem whose dependency chain is highlighted */
var highlightChain = null;   /* array of theorem ids in the chain, or null */
var dragState = null;        /* {id, startX, startY, origX, origY, moved} */
var suppressClick = false;   /* set when a drag ends, consumed by the next click */
var _focusedNodeId = null;   /* Cycle 19 (MN-BL-08): keyboard-focused node, for focus restore */
function dependencyChain(id){
  var thmIds = {};
  PROOFS.forEach(function(p){ thmIds[p.id] = true; });
  var out = {}; out[id] = true;
  function walk(start, dir){
    var st = [start];
    while (st.length){
      var cur = st.pop();
      for (var i = 0; i < EDGES.length; i++){
        var e = EDGES[i], nxt = null;
        if (dir === 'pre' && e[0] === cur && thmIds[e[1]]) nxt = e[1];
        if (dir === 'dep' && e[1] === cur && thmIds[e[0]]) nxt = e[0];
        if (nxt && !out[nxt]){ out[nxt] = true; st.push(nxt); }
      }
    }
  }
  walk(id, 'pre'); walk(id, 'dep');
  var arr = []; for (var k in out) arr.push(k); return arr;
}
function nodeTitle(id){
  var t = null;
  PROOFS.forEach(function(p){ if (p.id === id) t = p.title; });
  if (t) return t;
  CONCEPTS.forEach(function(c){ if (c.id === id) t = c.label; });
  return id;
}
function showNodePreview(id, grp){
  if (dragState) return;
  var p = null; PROOFS.forEach(function(q){ if (q.id === id) p = q; });
  if (!p) return;
  var el = document.getElementById('node-preview');
  document.getElementById('npv-title').textContent = p.title;
  document.getElementById('npv-plain').textContent = p.plain;
  var n = p.proofCount || 1;
  document.getElementById('npv-count').textContent =
    n + (n === 1 ? ' proof record' : ' proof records');
  var r = grp.getBoundingClientRect();
  var st = document.getElementById('graph-stage').getBoundingClientRect();
  var left = r.left - st.left + 24, top = r.top - st.top - 8;
  if (left + 280 > st.width) left = r.left - st.left - 280 - 24;
  if (top + 130 > st.height) top = st.height - 130;
  if (top < 0) top = 0;
  el.style.left = left + 'px'; el.style.top = top + 'px';
  el.classList.remove('hidden');
}
function hideNodePreview(){
  document.getElementById('node-preview').classList.add('hidden');
}
function showEdgeInfo(e){
  var el = document.getElementById('edge-info');
  document.getElementById('ei-title').textContent =
    nodeTitle(e[0]) + ' \\u2014 ' + e[2] + ' \\u2014 ' + nodeTitle(e[1]);
  document.getElementById('ei-rel').textContent =
    'Relationship: ' + e[2] + ' (' + (e[7] || e[2]) + ')';
  document.getElementById('ei-src').textContent =
    'Source: ' + (e[6] || 'unknown');
  el.classList.remove('hidden');
}
function hideEdgeInfo(){
  document.getElementById('edge-info').classList.add('hidden');
}
/* Cycle 19: clearing the highlight also resets the side panel to
   its default state (the v17 live test found the last theorem
   lingering in the panel after a clear). */
function resetPanel(){
  selectedId = null;
  document.getElementById('np-field').textContent = 'Select a node';
  document.getElementById('np-title').textContent = 'Tap any glowing node';
  var st = document.getElementById('np-stmt');
  st.textContent = ''; st.classList.add('hidden');
  document.getElementById('np-plain').textContent =
    'The panel will show what the result says in plain English, how strongly it has been checked, and a link through to its full proof page \\u2014 statement, proof, evidence record and ancestry timeline.';
  document.getElementById('np-badges').innerHTML = '';
  document.getElementById('np-open').classList.add('hidden');
}
function clearHighlight(){
  highlightId = null; hideEdgeInfo(); resetPanel(); renderGraph();
}
/* Cycle 19: the active-chain banner above the stage. */
function updateChainBanner(){
  var b = document.getElementById('chain-banner');
  if (!b) return;
  if (highlightChain){
    var n = highlightChain.length;
    document.getElementById('chain-banner-text').textContent =
      'Highlighting ' + n + ' linked theorem' + (n === 1 ? '' : 's');
    b.classList.remove('hidden');
  } else {
    b.classList.add('hidden');
  }
}
document.getElementById('chain-clear').addEventListener('click', function(){ clearHighlight(); });
function onNodeClick(id, isTheorem){
  if (!isTheorem) return;
  if (suppressClick){ suppressClick = false; return; }
  hideNodePreview();
  /* Cycle 19: clicking the highlighted node again clears the
     highlight AND resets the panel (a true toggle off). */
  if (highlightId === id){ clearHighlight(); return; }
  highlightId = id;
  hideEdgeInfo();
  selectProof(id);
}
function startNodeDrag(ev, id){
  var pt0 = POS[id]; if (!pt0) return;
  dragState = {id: id, startX: ev.clientX, startY: ev.clientY,
               origX: pt0.x, origY: pt0.y, moved: false};
  hideNodePreview();
  /* Cycle 17: a Touch has clientX/clientY but no preventDefault —
     guard it so a touchstart can hand a Touch straight in. Mouse
     behaviour is identical (MouseEvent always has preventDefault). */
  if (ev.preventDefault) ev.preventDefault();
}
/* Shared by the mouse and touch paths (Cycle 17): the drag math runs
   on client coordinates, whatever produced them. */
function moveNodeDrag(clientX, clientY){
  if (!dragState) return;
  var dx = clientX - dragState.startX, dy = clientY - dragState.startY;
  if (Math.abs(dx) + Math.abs(dy) > 4) dragState.moved = true;
  if (!dragState.moved) return;
  /* client px -> graph units: the svg scales 900 viewBox units across
     its displayed width, and the inner <g> adds the zoom factor. */
  var ctm = svg.getScreenCTM(), scale = 0;
  if (ctm && ctm.a) scale = ctm.a * view.k;
  if (!scale){
    var r = svg.getBoundingClientRect();
    if (r.width) scale = (r.width / 900) * view.k;
  }
  if (!scale) return;
  var nx = Math.max(20, Math.min(880, dragState.origX + dx / scale));
  var ny = Math.max(20, Math.min(500, dragState.origY + dy / scale));
  POS[dragState.id] = {x: Math.round(nx), y: Math.round(ny)};
  renderGraph();
}
function endNodeDrag(){
  if (dragState && dragState.moved) suppressClick = true;
  dragState = null;
}
window.addEventListener('mousemove', function(ev){
  moveNodeDrag(ev.clientX, ev.clientY);
});
window.addEventListener('mouseup', function(){
  endNodeDrag();
});
/* Touch drag (Cycle 17): the same node drag on mobile. The touchmove
   listener is non-passive so it can preventDefault (stop the page
   scrolling while a node is dragged); the node touchstart stops
   propagation so the stage pan never starts on a node drag. */
window.addEventListener('touchmove', function(ev){
  if (!dragState || !ev.touches || !ev.touches[0]) return;
  ev.preventDefault();
  moveNodeDrag(ev.touches[0].clientX, ev.touches[0].clientY);
}, {passive:false});
window.addEventListener('touchend', function(){
  endNodeDrag();
});
svg.addEventListener('click', function(ev){
  if (svg._panned){ svg._panned = false; return; }
  if (suppressClick){ suppressClick = false; return; }
  if (ev.target === svg) clearHighlight();
});
/* Cycle 19: cursor-centred wheel zoom. The listener sits on the
   stage element, so it only fires while the pointer is over the
   graph; the non-passive preventDefault stops the page scrolling
   while zooming. The zoom anchors on the cursor via pinchView. */
document.getElementById('graph-stage').addEventListener('wheel', function(ev){
  ev.preventDefault();
  var u = svgPoint(ev.clientX, ev.clientY);
  var f = ev.deltaY < 0 ? 1.1 : 1/1.1;
  view = pinchView(view, view.k, u, u, f, 0.5, maxZoom());
  renderGraph();
}, {passive:false});
/* Cycle 19 (MN-BL-08): Escape clears the highlight + previews. */
document.addEventListener('keydown', function(ev){
  if (ev.key === 'Escape'){ clearHighlight(); hideNodePreview(); }
});
'''
patch_once("renderGraph();\n\n/* ================= EXPLORE CARDS ================= */",
           _INTERACT_JS + "\nrenderGraph();\n\n/* ================= EXPLORE CARDS ================= */",
           "INTERACT-JS")

# ---- 16. Cycle 18: preview clamp + label halo + mobile graph (MN-BL-17) ----
# (a) The v16 live check found the hover preview card clipped at the
#     graph's left edge: the old placement flipped the card left when
#     it would overflow the right edge but never clamped the flipped
#     position, so at narrow widths it ran off-stage. The card width
#     now shrinks to fit a narrow stage, its real rendered size is
#     measured, and the pure previewPlacement() clamps it fully
#     inside the stage on both axes.
# (b) Node labels gain the same paint-order halo the edge labels
#     already had, so edge lines no longer strike through node
#     titles/subs (the live check's third defect); EDGE_POS (step 3)
#     is retuned so edge labels neither overlap each other nor are
#     crossed by other lines (R13 now asserts both).
# (c) MN-BL-17 mobile graph usability, scoped under the existing
#     860px breakpoint so desktop presentation/behaviour is
#     unchanged: larger label fonts + a centred initial zoom
#     (titles >=11px at 390px without zooming), two-finger pinch
#     zoom about the pinch midpoint, invisible node tap targets
#     (theorem cores render ~15px at 390px default zoom), 1:1 pan
#     tracking (client delta divided by the CTM scale — the same
#     convention moveNodeDrag already used), page-scroll
#     pass-through (touch-action:pan-y at every zoom level;
#     fix pass 2 removed the zoomed-state touch-action:none
#     scroll trap — full pan sits behind the Move-graph
#     toggle, .graph-moving), and
#     the stacked detail panel scrolls into view on node tap.
#     Honest limit: no DOM interaction test exists on this VM —
#     previewPlacement/pinchView/svgPointFromRect are pure and
#     node-tested in cycle18-break-scripts/; the live touch check
#     is the parent's post-upload step (MN-BL-17 stays "implemented,
#     live re-verify pending" until then).
patch_once("  #edge-info .ei-rel,#edge-info .ei-src{color:var(--ink-dim);font-size:.85rem;margin-top:4px}",
           "  #edge-info .ei-rel,#edge-info .ei-src{color:var(--ink-dim);font-size:.85rem;margin-top:4px}\n"
           "  .node text{paint-order:stroke;stroke:var(--stage-bg);stroke-width:3.5px;stroke-linejoin:round}\n"
           "  .node .hit{fill:transparent;pointer-events:all}\n"
           "  @media (max-width:860px){\n"
           "    .node text{font-size:15px}\n"
           "    .node .sub{font-size:12px}\n"
           "    .edge-label{font-size:13px}\n"
           "    .graph-stage{touch-action:pan-y}\n"
           "    .graph-stage.graph-moving{touch-action:none}\n"
           "  }",
           "C18-CSS")
# Narrow-width view defaults + pure pinch/point helpers, replacing
# the fixed initial view. Desktop defaultView() is the exact old
# {0,0,1}; narrow starts centred at k=1.95 so 15px titles render
# at ~11px on a 390px phone (15 x 348/900 x 1.95).
patch_once("var view = {x:0,y:0,k:1};",
           "/* Cycle 18 (MN-BL-17): narrow-width graph defaults. At 390px the\n"
           "   900-unit viewBox renders at ~0.39x, so 12.5px node titles land\n"
           "   at ~5px — present but unreadable. Under the 860px breakpoint\n"
           "   the CSS raises label sizes (15/12/13px) and the initial view\n"
           "   starts zoomed to k=1.95 about the graph centre, so titles\n"
           "   render at ~11px without zooming. Desktop keeps {0,0,1}. */\n"
           "function narrowGraph(){\n"
           "  return !!(window.matchMedia && window.matchMedia('(max-width:860px)').matches);\n"
           "}\n"
           "function defaultView(){\n"
           "  if (!narrowGraph()) return {x:0, y:0, k:1};\n"
           "  var k = 1.95;\n"
           "  return {x: 450*(1-k), y: 260*(1-k), k: k};\n"
           "}\n"
           "function maxZoom(){ return narrowGraph() ? 3.0 : 2.2; }\n"
           "function ctmScale(){\n"
           "  var c = svg.getScreenCTM();\n"
           "  return (c && c.a) ? c.a : 1;\n"
           "}\n"
           "/* Client point -> viewBox point from the svg rect and the\n"
           "   viewBox meet-letterbox maths (pure; svgPoint prefers the\n"
           "   CTM inverse where available). */\n"
           "function svgPointFromRect(rect, cx, cy){\n"
           "  var s = Math.min(rect.width/900, rect.height/520);\n"
           "  var ox = (rect.width - 900*s)/2, oy = (rect.height - 520*s)/2;\n"
           "  return {x: (cx - rect.left - ox)/s, y: (cy - rect.top - oy)/s};\n"
           "}\n"
           "function svgPoint(cx, cy){\n"
           "  var c = svg.getScreenCTM();\n"
           "  if (c && window.DOMPoint){\n"
           "    var p = new DOMPoint(cx, cy).matrixTransform(c.inverse());\n"
           "    return {x: p.x, y: p.y};\n"
           "  }\n"
           "  return svgPointFromRect(svg.getBoundingClientRect(), cx, cy);\n"
           "}\n"
           "/* Pinch zoom (pure): given the view at pinch start (v0,k0), the\n"
           "   viewBox point under the initial midpoint (u0), the viewBox\n"
           "   point under the current midpoint (u) and the finger-distance\n"
           "   ratio, return the new view keeping the anchored content\n"
           "   point under the moving midpoint. */\n"
           "function pinchView(v0, k0, u0, u, ratio, kMin, kMax){\n"
           "  var k = Math.max(kMin, Math.min(kMax, k0*ratio));\n"
           "  var ax = (u0.x - v0.x)/k0, ay = (u0.y - v0.y)/k0;\n"
           "  return {x: u.x - k*ax, y: u.y - k*ay, k: k};\n"
           "}\n"
           "/* Cycle 19 (Bug 1 fix): the zoom buttons used to scale\n"
           "   view.k about the viewBox origin (0,0), so the graph\n"
           "   slid toward the top-left corner. zoomBy routes\n"
           "   through pinchView centred on the active layout's\n"
           "   centre, keeping the middle of the graph fixed. */\n"
           "function zoomBy(f){\n"
           "  var L = graphLayout();\n"
           "  var c = {x: L.vbW/2, y: L.vbH/2};\n"
           "  view = pinchView(view, view.k, c, c, f, 0.5, maxZoom());\n"
           "  renderGraph();\n"
           "}\n"
           "var view = defaultView();\n"
           "var _wasNarrow = narrowGraph();\n"
           "window.addEventListener('resize', function(){\n"
           "  var n = narrowGraph();\n"
           "  if (n !== _wasNarrow){ _wasNarrow = n; view = defaultView(); renderGraph(); }\n"
           "});",
           "C18-VIEW")
# Zoom buttons: Cycle 19 Bug 1 fix — route through zoomBy
# (pinchView about the layout centre) instead of scaling view.k
# about the viewBox origin. Reset returns to the width's default
# view (desktop {0,0,1} unchanged).
patch_once("document.getElementById('zoom-in').addEventListener('click',function(){ view.k=Math.min(2.2,view.k*1.2); renderGraph(); });",
           "document.getElementById('zoom-in').addEventListener('click',function(){ zoomBy(1.2); });",
           "C19-ZOOM-IN")
patch_once("document.getElementById('zoom-out').addEventListener('click',function(){ view.k=Math.max(0.5,view.k/1.2); renderGraph(); });",
           "document.getElementById('zoom-out').addEventListener('click',function(){ zoomBy(1/1.2); });",
           "C19-ZOOM-OUT")
patch_once("view={x:0,y:0,k:1}",
           "view=defaultView()", "C18-ZOOM-RESET")
# Zoomed-state class (visual state only since fix pass 2:
# touch-action stays pan-y at every zoom level so vertical
# page scroll always passes through; the Move-graph toggle
# owns touch capture via .graph-moving).
patch_once('  g.setAttribute("transform","translate("+view.x+","+view.y+") scale("+view.k+")");',
           '  g.setAttribute("transform","translate("+view.x+","+view.y+") scale("+view.k+")");\n'
           "  document.getElementById('graph-stage').classList.toggle('graph-zoomed', view.k > defaultView().k + 0.01);\n"
           "  updateChainBanner();",
           "C18-ZOOMED-CLASS")
# Cycle 19 (MN-BL-08): renderGraph rebuilds every node group, which
# drops keyboard focus to <body> after a selection. Restore focus
# to the node that had it (tracked in _focusedNodeId).
patch_once("  });\n}\nfunction selectProof(id){",
           "  });\n"
           "  if (_focusedNodeId && document.activeElement === document.body){\n"
           "    var _fe = svg.querySelector('[data-node=\"' + _focusedNodeId + '\"]');\n"
           "    if (_fe && _fe.focus) _fe.focus({preventScroll:true});\n"
           "  }\n"
           "}\nfunction selectProof(id){",
           "C19-FOCUS-RESTORE")
# Invisible tap targets: theorem cores render ~15px across at 390px
# default zoom (concept cores ~9px) — well under the ~44px touch
# guideline. A transparent r=34 (theorem) / r=26 (concept) circle
# makes the whole node area tappable; it paints nothing.
patch_once('    var c=document.createElementNS(NS,"circle");\n'
           '    c.setAttribute("r",isTheorem?19:11); c.setAttribute("class","core"); grp.appendChild(c);',
           '    var hit=document.createElementNS(NS,"circle");\n'
           '    hit.setAttribute("r",isTheorem?34:26); hit.setAttribute("class","hit"); grp.appendChild(hit);\n'
           '    var c=document.createElementNS(NS,"circle");\n'
           '    c.setAttribute("r",isTheorem?19:11); c.setAttribute("class","core"); grp.appendChild(c);',
           "C18-HIT-CIRCLE")
# Pan: 1:1 tracking (divide the client delta by the CTM scale —
# the old code added client px straight into viewBox units, so at
# 390px the graph moved at ~0.39x finger speed; moveNodeDrag
# already divided, the pan now matches). Touch: two-finger pinch
# about the midpoint; one-finger pan locks page scroll only while
# zoomed (at default zoom the CSS pan-y lets the page scroll).
patch_once("  var stage=document.getElementById('graph-stage'), drag=null;",
           "  var stage=document.getElementById('graph-stage'), drag=null, pinch=null;\n"
           "  function midPt(e){ return {x:(e.touches[0].clientX+e.touches[1].clientX)/2, y:(e.touches[0].clientY+e.touches[1].clientY)/2}; }\n"
           "  function pinchDist(e){ var dx=e.touches[0].clientX-e.touches[1].clientX, dy=e.touches[0].clientY-e.touches[1].clientY; return Math.sqrt(dx*dx+dy*dy); }\n"
           "  function startPinch(e){ var mp=midPt(e), d0=pinchDist(e); pinch = d0>1 ? {d0:d0, k0:view.k, v0:{x:view.x,y:view.y}, u0:svgPoint(mp.x,mp.y)} : null; drag=null; }",
           "C18-PINCH-STATE")
patch_once("  stage.addEventListener('touchstart',function(e){ drag={s:pt(e),v:{x:view.x,y:view.y}}; stage._downPt=pt(e); },{passive:true});",
           "  stage.addEventListener('touchstart',function(e){ if(e.touches && e.touches.length===2){ startPinch(e); return; } drag={s:pt(e),v:{x:view.x,y:view.y}}; stage._downPt=pt(e); },{passive:true});",
           "C18-PINCH-START")
patch_once("  window.addEventListener('mousemove',function(e){ if(!drag) return; var p=pt(e); view.x=drag.v.x+(p.x-drag.s.x); view.y=drag.v.y+(p.y-drag.s.y); renderGraph(); });",
           "  window.addEventListener('mousemove',function(e){ if(!drag) return; var p=pt(e), s=ctmScale(); view.x=drag.v.x+(p.x-drag.s.x)/s; view.y=drag.v.y+(p.y-drag.s.y)/s; renderGraph(); });",
           "C18-PAN-1TO1-MOUSE")
patch_once("  window.addEventListener('touchmove',function(e){ if(!drag) return; var p=pt(e); view.x=drag.v.x+(p.x-drag.s.x); view.y=drag.v.y+(p.y-drag.s.y); renderGraph(); },{passive:true});",
           "  window.addEventListener('touchmove',function(e){\n"
           "    if (pinch && pinch.d0>1 && e.touches && e.touches.length===2){\n"
           "      e.preventDefault();\n"
           "      var mp=midPt(e), u=svgPoint(mp.x,mp.y);\n"
           "      view = pinchView(pinch.v0, pinch.k0, pinch.u0, u, pinchDist(e)/pinch.d0, 0.5, maxZoom());\n"
           "      renderGraph(); return;\n"
           "    }\n"
           "    if(!drag) return;\n"
           "    /* Cycle 19 (Bug 3 fix): at narrow default zoom the page\n"
           "       scrolls (touch-action:pan-y) — the drag state must\n"
           "       not also pan the graph, or view.y drifts while the\n"
           "       page scrolls. Return before touching the view. */\n"
           "    if (narrowGraph() && view.k <= defaultView().k + 0.01) return;\n"
           "    if (view.k > defaultView().k + 0.01) e.preventDefault();\n"
           "    var p=pt(e), s=ctmScale(); view.x=drag.v.x+(p.x-drag.s.x)/s; view.y=drag.v.y+(p.y-drag.s.y)/s; renderGraph();\n"
           "  },{passive:false});",
           "C18-PINCH-MOVE")
patch_once("  window.addEventListener('touchend',function(e){ if(drag && stage._downPt && e.changedTouches && e.changedTouches[0]){ var dx=e.changedTouches[0].clientX-stage._downPt.x, dy=e.changedTouches[0].clientY-stage._downPt.y; if(dx*dx+dy*dy>25) svg._panned=true; } drag=null; });",
           "  window.addEventListener('touchend',function(e){\n"
           "    if (pinch){\n"
           "      if (e.touches && e.touches.length===1){ pinch=null; drag={s:pt(e),v:{x:view.x,y:view.y}}; stage._downPt=pt(e); return; }\n"
           "      pinch=null; drag=null; return;\n"
           "    }\n"
           "    if(drag && stage._downPt && e.changedTouches && e.changedTouches[0]){ var dx=e.changedTouches[0].clientX-stage._downPt.x, dy=e.changedTouches[0].clientY-stage._downPt.y; if(dx*dx+dy*dy>25) svg._panned=true; } drag=null;\n"
           "  });\n"
           "  window.addEventListener('touchcancel',function(){ pinch=null; drag=null; });",
           "C18-PINCH-END")
# Hover preview: pure clamped placement (see (a) above).
patch_once("function showNodePreview(id, grp){",
           "/* Hover-preview placement (pure, Cycle 18): prefer right of\n"
           "   the node, flip to its left when the card would overflow the\n"
           "   stage's right edge, then clamp fully inside the stage on\n"
           "   both axes. r/st are {left, top, width, height} rects (node\n"
           "   group / stage); cw/ch the card's measured size. Returns\n"
           "   {left, top} in stage coordinates. */\n"
           "function previewPlacement(r, st, cw, ch){\n"
           "  var margin = 8, gap = 14;\n"
           "  var left = r.left - st.left + r.width + gap;\n"
           "  if (left + cw > st.width - margin) left = r.left - st.left - cw - gap;\n"
           "  if (left < margin) left = margin;\n"
           "  if (left + cw > st.width - margin) left = Math.max(margin, st.width - margin - cw);\n"
           "  var top = r.top - st.top - 8;\n"
           "  if (top + ch > st.height - margin) top = st.height - margin - ch;\n"
           "  if (top < margin) top = margin;\n"
           "  return {left: left, top: top};\n"
           "}\n"
           "function showNodePreview(id, grp){",
           "C18-PREVIEW-PLACEMENT")
patch_once("  var r = grp.getBoundingClientRect();\n"
           "  var st = document.getElementById('graph-stage').getBoundingClientRect();\n"
           "  var left = r.left - st.left + 24, top = r.top - st.top - 8;\n"
           "  if (left + 280 > st.width) left = r.left - st.left - 280 - 24;\n"
           "  if (top + 130 > st.height) top = st.height - 130;\n"
           "  if (top < 0) top = 0;\n"
           "  el.style.left = left + 'px'; el.style.top = top + 'px';\n"
           "  el.classList.remove('hidden');",
           "  var r = grp.getBoundingClientRect();\n"
           "  var st = document.getElementById('graph-stage').getBoundingClientRect();\n"
           "  /* Cycle 18: shrink the card to fit a narrow stage, measure\n"
           "     its real rendered size, then clamp it fully inside the\n"
           "     stage (the old flip-without-clamp ran off the left edge\n"
           "     at narrow widths — v16 live check). */\n"
           "  el.style.width = Math.min(280, Math.max(160, st.width - 16)) + 'px';\n"
           "  el.classList.remove('hidden');\n"
           "  var pl = previewPlacement(r, st, el.offsetWidth, el.offsetHeight);\n"
           "  el.style.left = pl.left + 'px'; el.style.top = pl.top + 'px';",
           "C18-PREVIEW-CLAMP")
# Node tap at narrow widths: scroll the stacked detail panel into
# view so the tap's result is visible without hunting.
patch_once("  highlightId = id;\n"
           "  hideEdgeInfo();\n"
           "  selectProof(id);",
           "  highlightId = id;\n"
           "  hideEdgeInfo();\n"
           "  selectProof(id);\n"
           "  /* Cycle 18 (MN-BL-17): at narrow widths the detail panel\n"
           "     stacks below the graph, so a tap's result can sit\n"
           "     off-screen — scroll it into view. Desktop (panel beside\n"
           "     the graph) is untouched. */\n"
           "  if (narrowGraph()){\n"
           "    var panel = document.getElementById('node-panel');\n"
           "    if (panel && panel.scrollIntoView) panel.scrollIntoView({behavior:'smooth', block:'nearest'});\n"
           "  }",
           "C18-PANEL-SCROLL")

# ---- 17. Cycle 18b: narrow portrait re-layout (MN-BL-17 follow-up) ----
# The 390px inspection of the Cycle 18 build found the centred
# initial zoom (k=1.95) crops the graph: 11 of 15 nodes start
# off-screen at 390px (including both Cycle 17 theorems) and the
# ~201px graph band letterboxes inside the fixed 520px stage.
# Step 17 gives the narrow breakpoint its own portrait layout:
#   * positions + viewBox computed by model/narrow_layout.py from
#     the model (columns by field, rows by (level, model order),
#     concepts packed first-fit into a top band; a field outside
#     the column map falls to the shorter column, so Wave 2
#     theorems land by rule, not by a hand-maintained copy);
#   * NARROW_EDGE_POS tuned by cycle18b-work/
#     search_narrow_edge_pos.py to zero hard violations under R16
#     char widths AND PIL DejaVu at rounded-up narrow sizes;
#   * the stage aspect-ratio is emitted from the same viewBox
#     numbers, so the stage matches the viewBox at every narrow
#     width (no letterbox, no crop);
#   * layoutFor()/graphLayout() select the layout; nodePos,
#     renderGraph (viewBox + edge labels), svgPointFromRect and
#     the node drag all read the active layout. Desktop keeps
#     {0,0,1}, POS/CONCEPTS and the emitted edge positions —
#     byte-identical behaviour above 860px.
# The build fails loudly if the narrow node geometry has any hard
# violation (a future title too wide for its column stops the
# build instead of shipping a clipped phone graph).
sys.path.insert(0, str(_HERE))
import narrow_layout as _NL
_narrow = _NL.compute_narrow_layout(m, short)
_narrow_bad = _NL.verify_node_geometry(m, _narrow, short)
assert not _narrow_bad, "NARROW LAYOUT FAIL: " + "; ".join(_narrow_bad)
# Tuned by cycle19-work/search_narrow5.py (exhaustive grid
# coordinate descent under the Cycle 19 strengthened R16 metric:
# glyph-extent boxes + 2-unit margin; zero hard violations,
# re-verified at the rounded values below; 13 theorems — see
# cycle-19-log.md). Keyed by (from, to) in emitted direction,
# like EDGE_POS; an untuned future edge falls back to (0.5,0,-10)
# in the renderer and R16 catches a bad fallback on admission.
NARROW_EDGE_POS = {
    ('c-contra', 'cantor'): (0.020, -61, -9),  # MN-DEP-000022 'proved by'
    ('c-contra', 'pigeonhole'): (0.100, -44, -60),  # MN-DEP-000020 'proved by'
    ('c-contra', 'primes'): (0.800, -64, -16),  # MN-DEP-000005 'modern uses'
    ('c-contra', 'sqrt2'): (0.660, -52, 44),  # MN-DEP-000004 'proved by'
    ('c-div', 'bezout'): (0.168, 43, -25),  # MN-DEP-000014 'uses'
    ('c-div', 'fermat'): (0.670, 1, 1),  # MN-DEP-000017 'uses'
    ('c-div', 'fta'): (0.879, 13, 10),  # MN-DEP-000010 'uses'
    ('c-div', 'primes'): (0.165, 0, -12),  # MN-DEP-000002 'uses'
    ('c-div', 'sqrt2'): (0.560, -72, 64),  # MN-DEP-000003 'uses'
    ('c-induct', 'binomial'): (0.395, 47, 7),  # MN-DEP-000021 'proved by'
    ('c-induct', 'geom-sum'): (0.108, 52, -2),  # MN-DEP-000019 'proved by'
    ('c-induct', 'sum'): (0.020, -1, -30),  # MN-DEP-000006 'proved by'
    ('c-prime', 'fermat'): (0.040, -60, -24),  # MN-DEP-000016 'depends on'
    ('c-prime', 'fta'): (0.051, 2, -60),  # MN-DEP-000009 'depends on'
    ('c-prime', 'primes'): (0.084, 0, -34),  # MN-DEP-000001 'depends on'
    ('c-right', 'angle-sum'): (0.922, -3, 2),  # MN-DEP-000018 'uses'
    ('c-right', 'pythagoras'): (0.020, 0, -26),  # MN-DEP-000007 'depends on'
    ('euclid-lemma', 'bezout'): (0.738, -52, 0),  # MN-DEP-000013 'proved by'
    ('fermat', 'euclid-lemma'): (0.120, -51, -2),  # MN-DEP-000015 'proved by'
    ('fta', 'euclid-lemma'): (0.743, -58, 1),  # MN-DEP-000012 'depends on'
    ('sqrt2', 'fta'): (0.732, -59, 0),  # MN-DEP-000011 'depends on'
    ('sqrt2', 'pythagoras'): (0.974, 100, 0),  # MN-DEP-000008 'depends on'
}
# Narrow label abbreviations (narrow_layout.NARROW_LABEL_OVERRIDES),
# keyed by emitted edge direction like NARROW_EDGE_POS.
_narrow_labels = {}
for _d in m["dependencies"]:
    if _d["id"] in _NL.NARROW_LABEL_OVERRIDES:
        _f = LEGACY.get(_d["from_id"], _d["from_id"])
        _t = LEGACY.get(_d["to_id"], _d["to_id"])
        if _d["from_kind"] == "theorem" and _d["to_kind"] == "concept":
            _f, _t = _t, _f
        _narrow_labels[f"{_f}->{_t}"] = _NL.NARROW_LABEL_OVERRIDES[_d["id"]]
_narrow_js = (
    "/* Cycle 18b (MN-BL-17): narrow portrait layout data, computed\n"
    "   by model/narrow_layout.py from the model (columns by field,\n"
    "   rows by level + model order, concepts packed into a top\n"
    "   band). Under the 860px breakpoint the graph uses this\n"
    "   viewBox + positions so every node is visible at load on a\n"
    "   phone; desktop keeps POS/CONCEPTS and the 900x520 viewBox.\n"
    "   NARROW_EDGE_LABEL carries narrow-only label abbreviations\n"
    "   (full labels stay on desktop). */\n"
    "var NARROW_VIEWBOX = " + json.dumps(
        {"w": _narrow["vb_w"], "h": _narrow["vb_h"]}) + ";\n"
    "var NARROW_POS = " + json.dumps(_narrow["pos"],
                                     ensure_ascii=False, separators=(",", ":")) + ";\n"
    "var NARROW_EDGE_POS = " + json.dumps(
        {f"{k[0]}->{k[1]}": list(v)
         for k, v in NARROW_EDGE_POS.items()},
        ensure_ascii=False, separators=(",", ":")) + ";\n"
    "var NARROW_EDGE_LABEL = " + json.dumps(_narrow_labels,
                                            ensure_ascii=False, separators=(",", ":")) + ";\n"
)
patch_once("var svg = document.getElementById('graph-svg');",
           _narrow_js + "var svg = document.getElementById('graph-svg');",
           "C18B-DATA")
# Layout selection + nodePos consults the active layout. Desktop
# (L.pos null) falls through to the exact old CONCEPTS/POS logic.
patch_once("function nodePos(id){\n"
           "  for (var i=0;i<CONCEPTS.length;i++) if (CONCEPTS[i].id===id) return CONCEPTS[i];\n"
           "  return POS[id];\n"
           "}",
           "/* Cycle 18b: layout selection (pure). Desktop keeps the\n"
           "   900x520 viewBox, POS/CONCEPTS positions and the emitted\n"
           "   edge-label positions (e[3..5]); narrow switches to the\n"
           "   portrait viewBox, NARROW_POS and NARROW_EDGE_POS so\n"
           "   every node is visible at load on a phone. */\n"
           "function layoutFor(narrow){\n"
           "  if (narrow) return {vbW: NARROW_VIEWBOX.w, vbH: NARROW_VIEWBOX.h, pos: NARROW_POS, edgePos: NARROW_EDGE_POS};\n"
           "  return {vbW: 900, vbH: 520, pos: null, edgePos: null};\n"
           "}\n"
           "function graphLayout(){ return layoutFor(narrowGraph()); }\n"
           "function nodePos(id){\n"
           "  var L = graphLayout();\n"
           "  if (L.pos && L.pos[id]) return L.pos[id];\n"
           "  for (var i=0;i<CONCEPTS.length;i++) if (CONCEPTS[i].id===id) return CONCEPTS[i];\n"
           "  return POS[id];\n"
           "}",
           "C18B-LAYOUT")
# Default view: fit-all on both layouts (the Cycle 18 centred
# k=1.95 crop is gone; the narrow viewBox fits the stage exactly).
patch_once("/* Cycle 18 (MN-BL-17): narrow-width graph defaults. At 390px the\n"
           "   900-unit viewBox renders at ~0.39x, so 12.5px node titles land\n"
           "   at ~5px — present but unreadable. Under the 860px breakpoint\n"
           "   the CSS raises label sizes (15/12/13px) and the initial view\n"
           "   starts zoomed to k=1.95 about the graph centre, so titles\n"
           "   render at ~11px without zooming. Desktop keeps {0,0,1}. */",
           "/* Cycle 18b (MN-BL-17): narrow-width graph defaults. The\n"
           "   portrait layout (NARROW_POS above) fits its whole\n"
           "   viewBox at k=1 with titles rendering >=11px at 390px,\n"
           "   so both layouts start fit-all at {0,0,1}; zoom, pinch\n"
           "   and pan work from there. */",
           "C18B-VIEW-COMMENT")
patch_once("function defaultView(){\n"
           "  if (!narrowGraph()) return {x:0, y:0, k:1};\n"
           "  var k = 1.95;\n"
           "  return {x: 450*(1-k), y: 260*(1-k), k: k};\n"
           "}",
           "function defaultView(){\n"
           "  /* Fit-all on both layouts: desktop 900x520, narrow the\n"
           "     portrait viewBox (the stage aspect-ratio matches it,\n"
           "     so nothing is cropped or letterboxed). */\n"
           "  return {x:0, y:0, k:1};\n"
           "}",
           "C18B-DEFAULTVIEW")
# Client->viewBox mapping reads the active viewBox dimensions
# (the pure helper keeps its 900x520 default for the desktop
# contract; svgPoint passes the active layout's dimensions).
patch_once("function svgPointFromRect(rect, cx, cy){\n"
           "  var s = Math.min(rect.width/900, rect.height/520);\n"
           "  var ox = (rect.width - 900*s)/2, oy = (rect.height - 520*s)/2;\n"
           "  return {x: (cx - rect.left - ox)/s, y: (cy - rect.top - oy)/s};\n"
           "}",
           "function svgPointFromRect(rect, cx, cy, vb){\n"
           "  var W = vb ? vb.w : 900, H = vb ? vb.h : 520;\n"
           "  var s = Math.min(rect.width/W, rect.height/H);\n"
           "  var ox = (rect.width - W*s)/2, oy = (rect.height - H*s)/2;\n"
           "  return {x: (cx - rect.left - ox)/s, y: (cy - rect.top - oy)/s};\n"
           "}",
           "C18B-SVGPOINT-RECT")
patch_once("  return svgPointFromRect(svg.getBoundingClientRect(), cx, cy);",
           "  var L = graphLayout();\n"
           "  return svgPointFromRect(svg.getBoundingClientRect(), cx, cy, {w: L.vbW, h: L.vbH});",
           "C18B-SVGPOINT")
# renderGraph: set the viewBox from the active layout and place
# edge labels from the layout's edge positions.
patch_once("function renderGraph(){\n"
           "  svg.innerHTML = \"\";",
           "function renderGraph(){\n"
           "  var L = graphLayout();\n"
           "  svg.setAttribute(\"viewBox\", \"0 0 \" + L.vbW + \" \" + L.vbH);\n"
           "  svg.innerHTML = \"\";",
           "C18B-RENDER-VIEWBOX")
patch_once("    var t=document.createElementNS(NS,\"text\");\n"
           "    var frac=(typeof e[3]===\"number\")?e[3]:0.5, ox=e[4]||0, oy=(typeof e[5]===\"number\")?e[5]:-6;",
           "    var t=document.createElementNS(NS,\"text\");\n"
           "    var ep = L.edgePos ? (L.edgePos[e[0]+\"->\"+e[1]] || [0.5,0,-10]) : [e[3],e[4],e[5]];\n"
           "    var frac=(typeof ep[0]===\"number\")?ep[0]:0.5, ox=ep[1]||0, oy=(typeof ep[2]===\"number\")?ep[2]:-6;",
           "C18B-RENDER-EDGEPOS")
# Narrow label abbreviations: the portrait layout cannot place the
# 201-unit "modern telling uses" label anywhere near its line
# (search-proven), so narrow draws the shorthand from
# NARROW_EDGE_LABEL; desktop keeps the full e[2] text.
patch_once("    t.textContent=e[2]; g.appendChild(t);",
           "    t.textContent = (L.edgePos && NARROW_EDGE_LABEL[e[0]+\"->\"+e[1]]) || e[2]; g.appendChild(t);",
           "C18B-RENDER-LABEL")
# Node drag: read/write the active layout's positions, clamp to
# the active viewBox (desktop: POS, [20,880]x[20,500] — identical
# to the old hardcoded bounds).
patch_once("  var pt0 = POS[id]; if (!pt0) return;",
           "  var pt0 = nodePos(id); if (!pt0) return;",
           "C18B-DRAG-READ")
patch_once("  /* client px -> graph units: the svg scales 900 viewBox units across\n"
           "     its displayed width, and the inner <g> adds the zoom factor. */\n"
           "  var ctm = svg.getScreenCTM(), scale = 0;\n"
           "  if (ctm && ctm.a) scale = ctm.a * view.k;\n"
           "  if (!scale){\n"
           "    var r = svg.getBoundingClientRect();\n"
           "    if (r.width) scale = (r.width / 900) * view.k;\n"
           "  }\n"
           "  if (!scale) return;\n"
           "  var nx = Math.max(20, Math.min(880, dragState.origX + dx / scale));\n"
           "  var ny = Math.max(20, Math.min(500, dragState.origY + dy / scale));\n"
           "  POS[dragState.id] = {x: Math.round(nx), y: Math.round(ny)};",
           "  /* client px -> graph units: the svg scales the active\n"
           "     viewBox units across its displayed width, and the\n"
           "     inner <g> adds the zoom factor. */\n"
           "  var ctm = svg.getScreenCTM(), scale = 0;\n"
           "  if (ctm && ctm.a) scale = ctm.a * view.k;\n"
           "  if (!scale){\n"
           "    var r = svg.getBoundingClientRect();\n"
           "    if (r.width) scale = (r.width / graphLayout().vbW) * view.k;\n"
           "  }\n"
           "  if (!scale) return;\n"
           "  var L = graphLayout();\n"
           "  var nx = Math.max(20, Math.min(L.vbW - 20, dragState.origX + dx / scale));\n"
           "  var ny = Math.max(20, Math.min(L.vbH - 20, dragState.origY + dy / scale));\n"
           "  (L.pos || POS)[dragState.id] = {x: Math.round(nx), y: Math.round(ny)};",
           "C18B-DRAG-WRITE")
# CSS: narrow label sizes for the portrait scale (titles render
# 18 x 348/560 = 11.19px at 390px; subs/edge 16.5 -> 10.25px)
# and a stage aspect-ratio matching the narrow viewBox (emitted
# from the same numbers, so the stage can never letterbox the
# portrait graph inside the old fixed 520px height).
patch_once("  @media (max-width:860px){\n"
           "    .node text{font-size:15px}\n"
           "    .node .sub{font-size:12px}\n"
           "    .edge-label{font-size:13px}\n"
           "    .graph-stage{touch-action:pan-y}",
           "  @media (max-width:860px){\n"
           # Cycle 19: the narrow node-text halo widens to 5px
           # (renders ~3.1px at 390px) — straight portrait edges
           # from lower rows must pass upper label zones, and the
           # halo masks the glyphs where a line crosses behind a
           # title (R16 bounds the crossing count; Cycle 20's
           # elbow routing is the structural cure).
           "    .node text{font-size:18px;stroke-width:5px}\n"
           "    .node .sub{font-size:16.5px}\n"
           "    .edge-label{font-size:16.5px}\n"
           # Cycle 19: max-height:92vh dropped — the portrait
           # stage takes its full aspect-ratio height and the
           # page scrolls naturally (R16 asserts the cap is
           # absent so the rendered-size maths stays honest).
           f"    .graph-stage{{height:auto;aspect-ratio:{_narrow['vb_w']}/{_narrow['vb_h']}}}\n"
           "    .graph-stage{touch-action:pan-y}",
           "C18B-CSS")

# ---- 18. Cycle 19: dynamic options, UX bundle (Gemini's Upgrade
# Blueprint + the v17 live-test polish) ----
# (a) Filter/search <option> lists derived from the model's
#     distinct field values, first-appearance order, "All areas"
#     first. The template hardcodes three options; admitting a
#     theorem in a new field (Combinatorics, Set theory & logic)
#     would otherwise leave it unfilterable. R15 asserts set
#     equality between the emitted options and the model fields.
_fields = []
for _t in m["theorems"]:
    if _t["field"] not in _fields:
        _fields.append(_t["field"])
_opts = ['<option value="all">All areas</option>'] + [
    f'<option value="{f.replace("&", "&amp;")}">'
    f'{f.replace("&", "&amp;")}</option>' for f in _fields]
patch_block(r'<select id="filter-field"[^>]*>', "</select>",
            '<select id="filter-field" aria-label="Filter by area of maths">\n'
            + "\n".join("            " + o for o in _opts) + "\n          ",
            "C19-FILTER-OPTIONS")
patch_block(r'<select id="search-field"[^>]*>', "</select>",
            '<select id="search-field" aria-label="Filter by area">\n'
            + "\n".join("        " + o for o in _opts) + "\n      ",
            "C19-SEARCH-OPTIONS")
# (b) Explore counter: "Showing X of Y theorems", updated with
#     every filter/search change (renderCards runs on both).
patch_once("  document.getElementById('cards-empty').classList.toggle('hidden', n>0);",
           "  document.getElementById('cards-empty').classList.toggle('hidden', n>0);\n"
           "  document.getElementById('explore-count').textContent =\n"
           "    'Showing ' + n + ' of ' + PROOFS.length + ' theorems';",
           "C19-EXPLORE-COUNT")
# (c) Detail pages: Builds-on / Used-by chips (theorem chips
#     navigate, concept chips are plain), the formal Lean
#     statement block with a Copy button, and clickable theorem
#     links inside the logical ancestry. Chip/ancestry navigation
#     keeps the original detailOrigin (Back returns to the graph /
#     Explore / Journey, not to the previous theorem) and does
#     not overwrite the recorded return scroll.
patch_once("var detailReturnScroll = 0;",
           "var detailReturnScroll = 0;\nvar keepReturnScroll = false;",
           "C19-KEEP-SCROLL-VAR")
patch_once("  detailReturnScroll = window.scrollY;",
           "  if (!keepReturnScroll) detailReturnScroll = window.scrollY; keepReturnScroll = false;",
           "C19-KEEP-SCROLL")
patch_once('  var logical = p.logical.map(function(s){\n'
           '    return \'<li class="\'+(s[1]==="concept"?"concept":"")+\'"><div class="tl-title">\'+s[0]+\'</div><div class="tl-desc">\'+s[2]+\'</div></li>\';\n'
           '  }).join("");',
           '  var logical = p.logical.map(function(s){\n'
           '    var title = s[0];\n'
           '    if (s[1]==="theorem" && s[3] && s[3]!==p.id) title = \'<button class="tl-link" data-goto="\'+s[3]+\'">\'+s[0]+\'</button>\';\n'
           '    return \'<li class="\'+(s[1]==="concept"?"concept":"")+\'"><div class="tl-title">\'+title+\'</div><div class="tl-desc">\'+s[2]+\'</div></li>\';\n'
           '  }).join("");',
           "C19-ANCESTRY-LINKS")
patch_once('  var excluded = "";',
           '  var excluded = "";\n'
           '  function chipHTML(c){\n'
           '    var inner = c.title + \'<span class="chip-rel">\'+c.rel+\'</span>\';\n'
           '    return c.concept ? \'<span class="chip concept">\'+inner+\'</span>\'\n'
           '                     : \'<button class="chip" data-goto="\'+c.id+\'">\'+inner+\'</button>\';\n'
           '  }\n'
           '  var buildsOnHTML = p.buildsOn.length ?\n'
           '    \'<h3 class="block">Builds on</h3><div class="chips">\'+p.buildsOn.map(chipHTML).join("")+\'</div>\' : "";\n'
           '  var usedByHTML = p.usedBy.length ?\n'
           '    \'<h3 class="block">Used by</h3><div class="chips">\'+p.usedBy.map(chipHTML).join("")+\'</div>\' : "";\n'
           '  var formalHTML = p.formal ?\n'
           '    \'<div class="formal-lean"><span class="flabel">Formal statement (Lean / Mathlib)</span>\'+\n'
           '    \'<pre>\'+escHTML(p.formal.leanSource)+\'</pre>\'+\n'
           '    \'<button class="copy-btn" id="copy-formal">Copy Lean statement</button>\'+\n'
           '    \'<p class="formal-src">Mathlib declaration <code>\'+p.formal.declaration+\'</code> \\u00b7 \'+p.formal.file+\':\'+p.formal.line+\'</p></div>\' : "";',
           "C19-DETAIL-CHIPS")
patch_once("    '<div class=\"formal\"><span class=\"flabel\">The statement</span>'+p.statement+'</div>'+",
           "    '<div class=\"formal\"><span class=\"flabel\">The statement</span>'+p.statement+'</div>'+\n"
           "    formalHTML + buildsOnHTML + usedByHTML +",
           "C19-DETAIL-INSERT")
patch_once("  document.getElementById('back-btn').addEventListener('click',function(){ backFromDetail = true; showView(detailOrigin); });",
           "  document.getElementById('back-btn').addEventListener('click',function(){ backFromDetail = true; showView(detailOrigin); });\n"
           "  document.getElementById('view-detail').querySelectorAll('[data-goto]').forEach(function(b){\n"
           "    b.addEventListener('click',function(){ keepReturnScroll = true; openDetail(b.getAttribute('data-goto'), detailOrigin); });\n"
           "  });\n"
           "  var cf = document.getElementById('copy-formal');\n"
           "  if (cf) cf.addEventListener('click',function(){ copyText(p.formal.leanSource, cf); });",
           "C19-DETAIL-WIRING")
# (d) URL hash deep-linking: #proof=<legacyId> opens a proof
#     page, #view=universe|explore|journey|lean opens a tab.
#     Navigation updates the hash via history.replaceState (no
#     history entries, no scroll jumps); unknown hashes fall
#     back to the home (universe) view. (e) Copy buttons:
#     navigator.clipboard with a textarea fallback and brief
#     "Copied" feedback; every Lean Centre .term block gains
#     one. escHTML guards model text inserted into innerHTML
#     (the pigeonhole Lean source contains a "<").
patch_once("  if (name!==\"detail\") { if (backFromDetail) { backFromDetail = false; window.scrollTo({top:detailReturnScroll}); } else { window.scrollTo({top:0}); } }",
           "  if (name!==\"detail\") setHash('#view=' + name);\n"
           "  if (name!==\"detail\") { if (backFromDetail) { backFromDetail = false; window.scrollTo({top:detailReturnScroll}); } else { window.scrollTo({top:0}); } }",
           "C19-HASH-SHOWVIEW")
# Fix pass 2: returning to Universe explicitly re-kicks the
# atmosphere loop (the observers also fire, but the live
# check asked for the explicit kick so rain/pulses resume
# deterministically on tab return, not observer-timing luck).
# Rain-resume fix (9 Dec live re-check): the synchronous
# kick can be evaluated before the stage has layout size
# (defer) and then nothing retries until an observer
# happens to fire — add a next-frame retry so resume is
# independent of kick-vs-layout and observer timing.
patch_once("  if (name!==\"detail\") setHash('#view=' + name);",
           "  if (name!==\"detail\") setHash('#view=' + name);\n"
           "  if (name === \"universe\" && window.MathnetGraph){\n"
           "    MathnetGraph.scheduleDraw();\n"
           "    if (MathnetGraph.kickAtmo) MathnetGraph.kickAtmo();\n"
           "    requestAnimationFrame(function(){\n"
           "      if (window.MathnetGraph && MathnetGraph.kickAtmo)\n"
           "        MathnetGraph.kickAtmo();\n"
           "    });\n"
           "  }",
           "C24F2-SHOWVIEW-KICK")
patch_once("  showView('detail');\n  window.scrollTo({top:0});",
           "  showView('detail');\n  setHash('#proof=' + id);\n  window.scrollTo({top:0});",
           "C19-HASH-DETAIL")
patch_once("document.querySelectorAll('.tab').forEach(function(t){\n"
           "  t.addEventListener('click',function(){ showView(t.getAttribute('data-view')); });\n"
           "});",
           "document.querySelectorAll('.tab').forEach(function(t){\n"
           "  t.addEventListener('click',function(){ showView(t.getAttribute('data-view')); });\n"
           "});\n"
           "\n/* ================= CYCLE 19: HASH DEEP-LINKING + COPY ================= */\n"
           "function escHTML(s){\n"
           "  return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');\n"
           "}\n"
           "/* Pure hash parser: #proof=<legacyId> -> a proof page;\n"
           "   #view=<tab> -> a tab; anything else -> null (home). */\n"
           "function parseHash(h){\n"
           "  if (!h || h === '#') return null;\n"
           "  var m = /^#proof=([a-z0-9-]+)$/.exec(h);\n"
           "  if (m) return {view:'detail', proof:m[1]};\n"
           "  m = /^#view=(universe|explore|journey|lean)$/.exec(h);\n"
           "  if (m) return {view:m[1], proof:null};\n"
           "  return null;\n"
           "}\n"
           "function setHash(h,p){try{history[p?'pushState':'replaceState'](null,'',h);}catch(e){}}\n"
           "window.addEventListener('popstate',applyHash);\n"
           "function applyHash(){\n"
           "  var r = parseHash(location.hash);\n"
           "  if (!r){ showView('universe'); return; }\n"
           "  if (r.view === 'detail'){\n"
           "    var known = false;\n"
           "    PROOFS.forEach(function(p){ if (p.id === r.proof) known = true; });\n"
           "    if (known){ openDetail(r.proof, 'explore'); return; }\n"
           "    showView('universe'); return;\n"
           "  }\n"
           "  showView(r.view);\n"
           "}\n"
           "window.addEventListener('hashchange', applyHash);\n"
           "function copyText(text, btn){\n"
           "  function done(ok){ if (!btn) return;\n"
           "    var old = btn.textContent;\n"
           "    btn.textContent = ok===false ? 'Copy failed - select and copy manually' : '\u2713 Copied'; if (ok!==false) btn.classList.add('copied');\n"
           "    var live = document.getElementById('copy-live');\n"
           "    if (!live){ live = document.createElement('span'); live.id = 'copy-live'; live.className = 'sr-only'; live.setAttribute('aria-live', 'polite'); document.body.appendChild(live); }\n"
           "    live.textContent = ok===false ? 'Copy failed - select and copy manually' : 'Copied to clipboard';\n"
           "    setTimeout(function(){ btn.textContent = old; btn.classList.remove('copied'); }, 1400);\n"
           "  }\n"
           "  function fallback(){\n"
           "    var ta = document.createElement('textarea'); ta.value = text;\n"
           "    ta.style.position = 'fixed'; ta.style.opacity = '0';\n"
           "    document.body.appendChild(ta); ta.select();\n"
           "    var ok=false; try { ok=document.execCommand('copy'); } catch (e) {}\n"
           "    document.body.removeChild(ta); done(ok); return ok;\n"
           "  }\n"
           "  if (navigator.clipboard && navigator.clipboard.writeText)\n"
           "    return navigator.clipboard.writeText(text).then(function(){done(true);return true;},fallback);\n"
           "  return Promise.resolve(fallback());\n"
           "}\n"
           "document.querySelectorAll('.term').forEach(function(term){\n"
           "  var pre = term.querySelector('pre');\n"
           "  var head = term.querySelector('.term-head');\n"
           "  if (!pre || !head) return;\n"
           "  var btn = document.createElement('button');\n"
           "  btn.className = 'copy-btn';\n"
           "  btn.textContent = 'Copy';\n"
           "  btn.addEventListener('click', function(){ copyText(pre.textContent, btn); });\n"
           "  head.appendChild(btn);\n"
           "});\n"
           "applyHash();",
           "C19-HASH-COPY")

# ---- 19. Cycle 19 integration: positioning, Research Lab,
#       AI/SI Breakthroughs, Banzai avatar (Jake's directives
#       6 Dec 2026 ~12:55pm + ~1:04pm + ~1:05pm + ~1:27pm) ----
# Three prepared additions are integrated here, all read at build
# time from their own files — the canonical model is untouched
# (no regeneration, no chain changes):
#   * model/research-preprints.json + model/research-lab-lean/
#     (39 unrefereed preprints, quarantined in their own view;
#     R17 guards the segregation, incl. the regex quarantine —
#     "Jensen's inequality" is classical content and stays);
#   * model/ai-breakthroughs.json (25 documented milestones,
#     each introduced by a Banzai speech bubble; R18 guards);
#   * model/assets/banzai-cutout.png (Jake's Banzai — the
#     super-realistic version, no ring, not the cartoon, as a
#     TRANSPARENT CUT-OUT: Jake, 8 Dec 2026 ~3:53am — never in
#     a white box, never on a background plate, everywhere he
#     appears in the app), embedded ONCE as a CSS data URI and
#     reused by class.
# Positioning (Jake ~1:27pm): title "MATHNET — The Mathematical
# Intelligence Network", subtitle "A living map of only what
# has been proven." (Jake's "and human checked" is held back:
# no independent human referee has checked MATHNET's curation
# yet — human_review_status is "unreviewed" — so the claim
# would be false today; the status bar + manifesto carry the
# checking honestly, and R12 asserts the derived numbers).
# The permanent status bar lives inside the sticky nav so it
# shows on every view. Average Evidence Depth maps the current
# five evidence dimensions to layers (documented in the cycle
# log): L1 literature proof, L2 structured proof present
# (main proof record carries a structured step list), L3 Lean
# verified, L4 independent reproduction, L5 peer-reviewed
# publication (the model has no computational-instances
# dimension yet; labelling peer review "computational" would
# be false — the 6-layer model is Cycle 20 scope).
import base64 as _b64

_lab = json.load(open(_HERE / "research-preprints.json", encoding="utf-8"))
_lab_items = _lab["items"]
_ai = json.load(open(_HERE / "ai-breakthroughs.json", encoding="utf-8"))
_facts = json.load(open(_HERE / "ai-facts.json", encoding="utf-8"))
# v44: single canonical physics-bridge source. Learn Part 4
# and the PHYS-BRIDGE-001 Briefings shelf card both render
# from this one dict (drift gate below); never transcribe.
_physics = json.load(open(_HERE / "physics-bridge.json",
                          encoding="utf-8"))
assert _physics["briefing_card"]["id"] == "PHYS-BRIDGE-001"
assert len(_physics["sections"]) == 9
assert len(_physics["lab_theorems"]) == 9 and all(
    t["human_refereed"] is False
    and t["experiments_claimed"] is False
    for t in _physics["lab_theorems"])
_avatar_path = _HERE / "assets" / "banzai-cutout.png"
if _avatar_path.exists():
    _avatar_b64 = _b64.b64encode(_avatar_path.read_bytes()).decode("ascii")
else:
    # Repo/CI fallback: the cut-out also ships as base64 text so the
    # repository stays text-only and reproducible anywhere.
    _avatar_b64 = "".join(
        (_HERE / "assets" / "banzai-cutout.b64.txt").read_text(
            encoding="ascii").split())
assert len(_lab_items) == 123, f"expected 123 lab items, got {len(_lab_items)}"  # v45 locked count
assert all(i["verification"]["human_refereed"] is False for i in _lab_items), \
    "a lab item claims human refereeing — refusing to build"
# v44: AI-026 Weil (26 Briefings)
assert len(_ai) == 26 and all(e.get("banzai_line") for e in _ai), \
    "ai-breakthroughs.json incomplete — refusing to build"
assert len(_facts) == 135 and sorted(e["id"] for e in _facts) == \
    [f"FACT-{i:03d}" for i in range(1, 136)], "ai-facts.json incomplete"  # v44 core4
assert [e["year"] for e in _facts] == sorted(e["year"] for e in _facts), \
    "SI Facts not in chronological order"
# Option B lazy asset: Facts ship beside the HTML, fetched only
# when the Facts view first opens (never inlined: rendered Facts
# would breach the 2,450,000B ceiling).
(_HERE / "assets").mkdir(exist_ok=True)
(_HERE / "assets" / "ai-facts-v45.json").write_text(
    json.dumps(_facts, ensure_ascii=False, separators=(",", ":")),
    encoding="utf-8")


def _esc(s):
    return (str(s).replace("&", "&amp;").replace("<", "&lt;")
            .replace(">", "&gt;").replace('"', "&quot;"))


def _paras(s):
    return "".join(f"<p>{_esc(p)}</p>"
                   for p in str(s).split("\n\n") if p.strip())


# --- status-bar derivations (R12 recomputes these) ---
def _layers(t):
    main = next(p for p in m["proofs"]
                if p["theorem_id"] == t["id"] and p["route_class"] == "main")
    ev = main["evidence"]
    return [
        ev["established_proof_in_literature"]["value"] == "present",
        len(main.get("proof") or []) >= 2,
        ev["formal_lean_verification"]["value"] == "present",
        ev["independent_reproduction"]["value"] == "present",
        ev["peer_reviewed_publication"]["value"] == "present",
    ]


_depth = sum(sum(_layers(t)) for t in m["theorems"]) / len(m["theorems"])
_last_vrf = max(datetime.datetime.fromisoformat(
    v["timestamp"].replace("Z", "+00:00")) for v in m["verification_runs"])
_last_vrf_s = (f"{_last_vrf:%-d %b %Y}, "
               f"{_last_vrf:%-I}:{_last_vrf:%M}"
               f"{'am' if _last_vrf.hour < 12 else 'pm'} UTC")
_status_bar = (
    '<div class="status-bar" role="status" aria-label="Collection status">'
    '<div class="status-inner">'
    f'<span><b>{_n_thm}</b> Established Proven Results</span>'
    '<span><b>0</b> Conjectures</span>'
    '<span><b>0</b> Open Problems</span>'
    f'<span>Average Evidence Depth: <b>{_depth:.1f} of 5 layers</b></span>'
    f'<span>Last formal verification: <b>{_last_vrf_s}</b></span>'
    '</div></div>')

# --- header: avatar + title + subtitle ---
patch_once(
    '    <p class="wordmark">Mathnet · Stage 2 Working Prototype</p>\n'
    '    <h1 class="title">The Mathematical <span class="net">Intelligence Network</span></h1>',
    '    <div class="brand"><span class="banzai-avatar" role="img" '
    'aria-label="Banzai, the MATHNET mascot"></span><div>'
    '<h1 class="title">MATHNET</h1>'
    '<p class="subtitle">The Mathematical Intelligence Network</p>'
    '</div></div>',
    "C19I-BRAND")
patch_once("A living map of <strong>proven</strong> mathematics.",
           "A living map of only what has been proven.",
           "C19I-TAGLINE")
# The hero scope-strip is replaced by the permanent status bar
# (one set of numbers, derived once — hero and bar cannot drift).
patch_once(
    '    <div class="scope-strip" aria-label="Collection scope">\n'
    f'      <span><b>{_n_thm}</b>&nbsp; established proven results</span>\n'
    '      <span><b>0</b>&nbsp; conjectures</span>\n'
    '      <span><b>0</b>&nbsp; open problems</span>\n'
    '      <span><b>5</b>&nbsp; evidence checks per proof</span>\n'
    '      <span class="warn"><b>Proposed frameworks stay proposed</b></span>\n'
    '    </div>\n',
    "", "C19I-SCOPE-STRIP-REMOVE")
patch_once(
    "  .scope-strip{display:flex;flex-wrap:wrap;gap:8px;margin-top:18px}\n"
    "  .scope-strip span{font-family:var(--mono);font-size:.72rem;letter-spacing:.08em;text-transform:uppercase;border:1px solid var(--line);border-radius:999px;padding:7px 12px;color:var(--silver);background:var(--tint-subtle)}\n"
    "  .scope-strip span b{color:var(--cyan);font-weight:600}\n"
    "  .scope-strip span.warn b{color:var(--amber)}\n",
    "", "C19I-SCOPE-CSS-REMOVE")
# --- nav: two new tabs + the permanent status bar ---
patch_once(
    '    <button class="tab" role="tab" aria-selected="false" data-view="lean">Lean Verification Centre</button>\n'
    '  </div>\n</nav>',
    '    <button class="tab" role="tab" aria-selected="false" data-view="lean">Lean Verification Centre</button>\n'
    '    <button class="tab" role="tab" aria-selected="false" data-view="lab">Research Lab (Unrefereed)</button>\n'
    '    <button class="tab" role="tab" aria-selected="false" data-view="ai">Briefings</button>\n'
    '  </div>\n'
    + _status_bar + '\n</nav>',
    "C19I-NAV-STATUS")
# --- manifesto (Jake's exact text) in the Explore view ---
_manifesto = (
    '<div class="manifesto"><h3 class="block">The MATHNET standard</h3>'
    '<p>We do not host conjectures. We do not host open problems. '
    'We do not host results that are ‘almost proven’ or ‘accepted by experts’. '
    'Every node here has a complete, inspectable evidence trail. '
    'Proposed frameworks stay proposed until they earn the right to glow.</p></div>\n    ')
patch_once('    <div class="search-row">',
           _manifesto + '<div class="search-row">', "C19I-MANIFESTO")

# --- Research Lab rendering ---
_LEAN_DIR = _HERE / "research-lab-lean"
_lean_files = {p.name: p.read_text(encoding="utf-8")
               for p in sorted(_LEAN_DIR.glob("*.lean"))}
_lean_decls = {}
for _fn, _txt in _lean_files.items():
    _lean_decls[_fn] = re.findall(r"^(?:theorem|lemma|def)\s+(\S+)",
                                  _txt, re.M)
_LAB_DOC = ("https://docs.google.com/document/d/"
            "1_-K9cD3la-YI4AsjpRJNCY1PCZZMEXmqMXDkr-aH9vs/view")
_LAB_BANNER = ("AUTHOR'S RESEARCH PREPRINTS — NOT HUMAN-REFEREED. "
               "These results are from J. Riley's working manuscripts "
               "(From Grokking to Geometry, EMO and CCA_GAUGE). They are strictly separated "
               "from MATHNET's established classical collection and have "
               "NOT undergone independent human peer review. They are "
               "published here so anyone can check them.")
_LAB_FILES = {
    "RL-010": ["grokking_geometry_proofs.lean"],
    "RL-034": ["grokking_geometry_proofs.lean"],
    "RL-036": ["grokking_geometry_proofs.lean",
               "grokking_geometry_proofs.REPAIRED.lean"],
    "RL-037": ["grokking_geometry_proofs.lean",
               "mathlib_suite_329_330.lean"],
    "RL-038": ["grokking_geometry_proofs.lean",
               "mathlib_suite_329_330.lean"],
    "RL-039": ["theorem331_proofs.lean"],
}
_LAB_CORE_IDS = {"RL-010", "RL-034", "RL-037", "RL-038"}


def _lab_lean_chip(item):
    b = item["verification"]["lean_bundle"]
    if b == "compiled":
        return ("Compiled" if item["id"] == "RL-039"
                else "Compiled — algebraic core")
    if b == "present_not_compiled":
        return "Present — does not compile as published"
    return "None"


def _lab_empirical_chip(text):
    t = str(text or "")
    head = t[:80]
    if t.startswith("No dedicated check"):
        return "No dedicated check"
    if "FALSIFIED" in t:
        return "Falsified in part"
    if "falsifier TRIGGERED" in t:
        return "Refined — falsifier triggered"
    if "(OPEN)" in t:
        return "Open in part"
    if "REFINED" in head:
        return "Refined"
    if "CONFIRMED" in head:
        return "Confirmed"
    if "MEASURED" in head or t.startswith("Measured"):
        return "Measured"
    if "verified" in t[:160]:
        return "Confirmed"
    return "See detail"


def _lab_part(item):
    if item["paper_ref"].startswith("EMO"):
        return "EMO"
    if item["paper_ref"].startswith("CCA"):
        return "CCA"
    return "Grokking"


def _lab_card(item):
    v = item["verification"]
    files = _LAB_FILES.get(item["id"], [])
    _file_tokens = {"grokking_geometry_proofs.lean":
                    "grokking_geometry_proofs.lean",
                    "grokking_geometry_proofs.REPAIRED.lean":
                    "grokking_geometry_proofs.lean",
                    "mathlib_suite_329_330.lean": "Mathlib suite",
                    "theorem331_proofs.lean": "theorem331_proofs.lean"}
    for fn in files:
        assert _file_tokens[fn] in (v["lean_details"] or ""), \
            f"{item['id']}: lean file {fn} not mentioned in lean_details"
    lean_chip = _lab_lean_chip(item)
    lean_cls = ("lean-ok" if lean_chip.startswith("Compiled")
                else "lean-bad" if lean_chip.startswith("Present") else "")
    emp_chip = _lab_empirical_chip(v["empirical_checks"])
    out = [f'<article class="lab-card" id="lab-{item["id"]}" '
           f'data-part="{_lab_part(item)}" data-lean="{v["lean_bundle"]}">']
    out.append(f'<div class="lab-head"><span class="lab-ref">'
               f'{_esc(item["paper_ref"])}</span>'
               f'<span class="lab-tag">Research Lab · Unrefereed</span></div>')
    out.append(f'<h3>{_esc(item["title"])}</h3>')
    out.append(f'<p class="lab-plain">{_esc(item["statement_plain"])}</p>')
    out.append('<div class="lab-chips">'
               + ('<span class="lchip">Hand proof in manuscript</span>' if v.get('hand_proof_in_paper') else '<span class="lchip">Machine-checked declarations</span>')
               + f'<span class="lchip {lean_cls}">Lean bundle: {lean_chip}</span>'
               f'<span class="lchip">Empirical checks: {emp_chip}</span>'
               '<span class="lchip review">Human peer review: None yet</span>'
               '</div>')
    out.append(f'<h4>Statement</h4><p class="lab-stmt">'
               f'{_esc(item["statement"])}</p>')
    if item.get("figure"):
        _f = item["figure"]
        out.append('<figure class="mono-fig">' + _f["svg"] +
                   '<figcaption>' + _esc(_f["caption"]) +
                   '<span class="fig-prov">Deterministic figure — ' +
                   _esc(_f["verified_by"]) +
                   '</span></figcaption></figure>')
    out.append(f'<h4>How the paper proves it</h4>{_paras(item["proof_summary"])}')
    if v.get("empirical_checks"):
        out.append(f'<h4>What the paper\'s checks found</h4>'
                   f'{_paras(v["empirical_checks"])}')
    if item.get("notes"):
        out.append(f'<h4>Caveats &amp; part statuses</h4>{_paras(item["notes"])}')
    if files or v["lean_bundle"] == "compiled":
        out.append(f'<h4>Lean bundle</h4>{_paras(v["lean_details"])}')
        for fn in files:
            pre_id = f'lean-{item["id"]}-{fn}'
            out.append(
                f'<details class="lab-lean"><summary>View Lean code — '
                f'{_esc(fn)}</summary><pre id="{pre_id}">'
                f'{_esc(_lean_files[fn])}</pre>'
                f'<button class="copy-btn" data-copy="{pre_id}">'
                f'Copy Lean code</button></details>')
    _src = ("EMO Paper A / S1 / S2" if _lab_part(item) == "EMO"
            else "CCA_GAUGE frozen v1.9.3" if _lab_part(item) == "CCA"
            else None)
    check = [f'<li><strong>Paper:</strong> {_esc(item["paper_location"])}'
             + (f' in {_src} — the statement and proof are there.</li>'
                if _src else
                f' in <a href="{_LAB_DOC}">From Grokking to Geometry</a> — the '
                f'statement, proof and checks are in that section.</li>')]
    for fn in files:
        decls = [d for d in _lean_decls.get(fn, [])
                 if d in (v["lean_details"] or "")]
        extra = (" (needs a Mathlib checkout; the identities were verified "
                 "symbolically, not type-checked)"
                 if fn == "mathlib_suite_329_330.lean"
                 else " (Lean 4.36.0, no Mathlib needed)")
        check.append(f'<li><strong>Lean:</strong> <code>{_esc(fn)}</code> — '
                     f'run <code>lean {_esc(fn)}</code>{extra}.'
                     + (f' Declarations: {", ".join(decls)}.' if decls else "")
                     + '</li>')
    if item["id"] == "RL-036":
        check.append('<li><strong>Known failure:</strong> as published, '
                     '<code>grokking_geometry_proofs.lean</code> fails on '
                     '<code>ridge_whitening_numerator</code> (one missing '
                     'rewrite); the repaired file above compiles.</li>')
    check.append('<li><strong>Empirical checks:</strong> the paper\'s checks '
                 'are read-only analyses of saved Experiment 1 checkpoints '
                 '(split seed 123) named in the paper; the checkpoints are '
                 'not bundled in this app.</li>')
    if "falsifier" in ((v.get("empirical_checks") or "")
                       + (item.get("notes") or "")):
        check.append('<li><strong>Falsifiers:</strong> the paper states its '
                     'falsifiers in advance — see "What the paper\'s checks '
                     'found" above.</li>')
    out.append('<div class="lab-check"><h4>How to check this</h4><ul>'
               + "".join(check) + '</ul></div>')
    out.append(f'<p class="lab-src">Source: {_esc(item["paper_location"])}'
               + (f' — {_src}' if _src else
                  f' — <a href="{_LAB_DOC}">From Grokking to Geometry</a>')
               + f' · <a href="#lab={item["id"]}">Link to this item</a></p>')
    out.append('</article>')
    return "".join(out)


_n_lab_lean = sum(1 for i in _lab_items
                  if i["verification"]["lean_bundle"] != "none")
_lab_parts = sorted({_lab_part(i) for i in _lab_items})
_lab_html = (
    '<section class="view" id="view-lab" aria-label="Research Lab (Unrefereed)">\n'
    '    <h2 class="section">Research Lab (Unrefereed)</h2>\n'
    f'    <div class="lab-banner" role="note" aria-label="Research Lab status"><strong>{_esc(_LAB_BANNER.split(". ")[0])}.</strong> '
    f'{_esc(". ".join(_LAB_BANNER.split(". ")[1:]))}</div>\n'
    '    <p>This is J. Riley\'s own research: results '
    'proved in his working manuscripts <em>From Grokking to Geometry</em>, EMO and CCA_GAUGE, '
    'published here so anyone can check them. Nothing in this tab has been '
    'through independent human peer review, and nothing here is part of '
    'MATHNET\'s established collection of classical proofs — the two are kept '
    'completely separate. Each card states exactly what checking its result '
    'has had, including the parts that did not survive checking.</p>\n'
    f'    <div class="lab-strip"><span><b>{len(_lab_items)}</b> preprints</span>'
    f'<span><b>{_n_lab_lean}</b> with Lean bundles</span>'
    '<span><b>0</b> human-refereed</span></div>\n'
    '    <div class="lab-filters">'
    '<select id="lab-filter-part" aria-label="Filter by work">'
    '<option value="all">All works</option>'
    + "".join(f'<option value="{p}">{p}</option>' for p in _lab_parts)
    + '</select>'
    '<select id="lab-filter-lean" aria-label="Filter by Lean bundle status">'
    '<option value="all">Any Lean status</option>'
    '<option value="compiled">Lean bundle compiled</option>'
    '<option value="present_not_compiled">Lean bundle does not compile</option>'
    '<option value="none">No Lean bundle</option></select></div>\n'
    '    <p id="lab-count" aria-live="polite"></p>\n'
    + "\n".join(_lab_card(i) for i in _lab_items)
    + '\n    <p class="lab-foot">Every item above is unrefereed author work '
    'from the manuscripts named on each card. If you find a '
    'gap, that is the Lab working as intended — the papers record their own '
    'falsified sub-claims the same way.</p>\n  </section>\n\n  ')

# --- AI/SI Breakthroughs rendering ---
_AI_INTRO = (
    "<strong>AI/SI Breakthroughs — documented milestones, not proofs.</strong> "
    "This section records turning points in artificial intelligence: what "
    "happened, who did it, and the sources that document it. These are "
    "historical and scientific milestones, not mathematical proofs, and "
    "MATHNET does not verify them the way it verifies proofs. Every entry "
    "names its primary source and an independent corroborating source, and "
    "states plainly whether the work was peer-reviewed, a preprint, an "
    "industry report, or a competition result. Where a famous claim is "
    "contested or was later qualified, the entry says so. MATHNET's proof "
    "collection — the theorems checked in Lean — is separate, and nothing "
    "here affects it. Banzai introduces each breakthrough in his own words; "
    "the facts sit below his speech bubble, with their sources.")
_AI_STATUS_LABEL = {"peer-reviewed": "Peer-reviewed", "preprint": "Preprint",
                    "industry report": "Industry report",
                    "competition result": "Competition result"}


def _ai_src_tag(ref):
    if ref == "primary_source":
        return "primary source"
    if ref == "corroborating_source":
        return "corroborating source"
    mo = re.fullmatch(r"additional_sources\[(\d+)\]", ref or "")
    return f"further source {int(mo.group(1)) + 1}" if mo else "source"


def _ai_src_anchor(eid, ref):
    if ref == "primary_source":
        return f"ai-src-{eid}-primary"
    if ref == "corroborating_source":
        return f"ai-src-{eid}-corroborating"
    mo = re.fullmatch(r"additional_sources\[(\d+)\]", ref or "")
    return f"ai-src-{eid}-addl-{mo.group(1)}" if mo else f"ai-src-{eid}-primary"


def _ai_card(e):
    eid = e["id"]
    people = e["people"]
    if len(people) > 8:
        people_html = (", ".join(_esc(p) for p in people[:6])
                       + f' <details class="ai-people-more"><summary>and '
                       f'{len(people) - 6} others</summary>'
                       + ", ".join(_esc(p) for p in people[6:]) + '</details>')
    else:
        people_html = ", ".join(_esc(p) for p in people)
    nums = "".join(
        f'<li><span class="ai-num-label">{_esc(k["label"])}</span>'
        f'<b>{_esc(k["value"])}</b>'
        f'<a href="#{_ai_src_anchor(eid, k["source_ref"])}">'
        f'Source: {_ai_src_tag(k["source_ref"])}</a></li>'
        for k in e["key_numbers"])
    ps, cs = e["primary_source"], e["corroborating_source"]
    sources = (
        f'<p id="ai-src-{eid}-primary"><strong>Primary source:</strong> '
        f'<a href="{_esc(ps["url"])}">{_esc(ps["title"])}</a> — '
        f'{_esc(ps["authors"])}, {_esc(ps["venue"])}, {ps["year"]}.</p>'
        f'<p id="ai-src-{eid}-corroborating"><strong>Corroborating '
        f'source:</strong> <a href="{_esc(cs["url"])}">{_esc(cs["title"])}</a>'
        f' — {_esc(cs["publisher"])}.</p>')
    for j, a in enumerate(e.get("additional_sources") or []):
        sources += (f'<p id="ai-src-{eid}-addl-{j}"><strong>Further '
                    f'source:</strong> <a href="{_esc(a["url"])}">'
                    f'{_esc(a["title"])}</a> — {_esc(a["publisher"])}.</p>')
    caveats = (f'<div class="ai-caveats"><strong>Worth knowing.</strong> '
               f'{_esc(e["caveats"])}</div>' if e.get("caveats") else "")
    return (
        f'<article class="ai-card" id="ai-{eid}">'
        f'<div class="ai-year">{e["year"]}</div>'
        f'<h3>{e["year"]} — {_esc(e["title"])}</h3>'
        f'<p class="provenance-strip">Provenance: {_AI_STATUS_LABEL[e["status"]]} documented milestone — not Established, not Research Lab.</p>'
        '<div class="banzai-row"><span class="banzai-avatar" role="img" '
        'aria-label="Banzai, the MATHNET mascot"></span>'
        f'<div class="speech-bubble"><p>{_esc(e["banzai_line"])}</p></div></div>'
        f'<p class="ai-people">{people_html} · {_esc(e["organisation"])}</p>'
        f'<p>{_esc(e["what_happened"])}</p>'
        f'<p><strong>Why it matters.</strong> {_esc(e["why_it_matters"])}</p>'
        f'<ul class="ai-numbers">{nums}</ul>'
        f'<span class="ai-status st-{e["status"].replace(" ", "-")}">'
        f'{_AI_STATUS_LABEL[e["status"]]}</span>'
        + caveats
        + f'<div class="ai-sources">{sources}</div>'
        + f'<p class="ai-src-line"><a href="#ai={eid}">Link to this '
        'breakthrough</a></p></article>')


def _phys_card(card):
    # v44 Physics Bridge shelf card: rendered from the same
    # canonical physics-bridge.json dict as Learn Part 4.
    # Deliberately NOT class ai-card: MOUNT ai stays 26,
    # phys_bridge is a separate count of 1.
    nums = "".join(
        f'<li><span class="ai-num-label">{_esc(k["label"])}</span>'
        f'<b>{_esc(k["value"])}</b></li>'
        for k in card["key_numbers"])
    ps, cs = card["primary_source"], card["corroborating_source"]
    sources = (
        f'<p><strong>Primary source:</strong> '
        f'<a href="{_esc(ps["url"])}">{_esc(ps["title"])}</a> — '
        f'{_esc(ps["authors"])}, {_esc(ps["venue"])}, {ps["year"]}.</p>'
        f'<p><strong>Corroborating source:</strong> '
        f'<a href="{_esc(cs["url"])}">{_esc(cs["title"])}</a>'
        f' — {_esc(cs["publisher"])}.</p>')
    for a in card.get("additional_sources") or []:
        sources += (f'<p><strong>Further source:</strong> '
                    f'<a href="{_esc(a["url"])}">{_esc(a["title"])}</a>'
                    f' — {_esc(a["publisher"])}.</p>')
    return (
        f'<article class="phys-card" id="phys-{card["id"]}">'
        f'<div class="ai-year">PHYS-BRIDGE-001 · Physics Bridge shelf · {card["id"]}</div>'
        f'<h3>{_esc(card["title"])}</h3>'
        '<div class="banzai-row"><span class="banzai-avatar" role="img" '
        'aria-label="Banzai, the MATHNET mascot"></span>'
        f'<div class="speech-bubble"><p>{_esc(card["banzai_line"])}</p></div></div>'
        f'<p class="ai-people">{_esc(", ".join(card["people"]))} · '
        f'{_esc(card["organisation"])}</p>'
        f'<p>{_esc(card["what_happened"])}</p>'
        f'<p><strong>Why it matters.</strong> {_esc(card["why_it_matters"])}</p>'
        '<div class="phys-split"><span class="phys-badge">Formal mathematical bound</span>'
        '<p>Theorems prove consequences of stated assumptions and symmetries.</p></div>'
        '<div class="phys-split bridge"><span class="phys-badge">PHYSICS BRIDGE · INTERPRETATION</span>'
        '<p>Experiment decides whether the physical assumptions hold; interpretation is not a peer-reviewed physics canon.</p></div>'
        f'<ul class="ai-numbers">{nums}</ul>'
        '<span class="ai-status">Essay — Physics Bridge shelf '
        '(separate from the Briefings count)</span>'
        f'<div class="ai-caveats"><strong>Worth knowing.</strong> '
        f'{_esc(card["caveats"])}</div>'
        f'<div class="ai-sources">{sources}</div>'
        '<p class="ai-src-line">Full essay: Learn, Part 4 — '
        'The Physics Bridge.</p></article>')


_ai_html = (
    '<section class="view" id="view-ai" aria-label="AI/SI Breakthroughs">\n'
    '    <div class="ai-head"><span class="banzai-avatar" role="img" '
    'aria-label="Banzai, the MATHNET mascot"></span>'
    '<h2 class="section">AI/SI Breakthroughs</h2></div>\n'
    f'    <p>{_AI_INTRO}</p>\n'
    '    <div class="ai-legend"><strong>Status labels:</strong> '
    '<span class="ai-status st-peer-reviewed">Peer-reviewed</span> documented '
    'in a paper that passed peer review · '
    '<span class="ai-status st-preprint">Preprint</span> public manuscript, '
    'not peer-reviewed at the cited venue · '
    '<span class="ai-status st-industry-report">Industry report</span> a '
    'company or lab report without journal or conference peer review · '
    '<span class="ai-status st-competition-result">Competition result</span> '
    'the outcome of an organised benchmark, match, or blind assessment.</div>\n'
    '    <div class="ai-timeline">\n'
    + "\n".join(_ai_card(e) for e in _ai)
    + '\n    </div>\n'
    '    <h3 class="block">Physics Bridge shelf</h3>'
    '    <p>One essay, shelved separately from the documented '
    'milestones above and not counted in their number: how '
    'proof connects to physics. The full essay is Learn '
    'Part 4.</p>\n'
    + _phys_card(_physics["briefing_card"]) + '\n'
    '    <p class="lab-foot">Entries are added only with a primary source '
    'and an independent corroborating source — the same bar every card above '
    'meets.</p>\n  </section>\n\n  ')


# --- SI Facts (v39 lazy asset; renamed +50 v43, Jake 22 Dec) ---
from collections import Counter as _Counter
_fc = _Counter(e["category"] for e in _facts)
_facts_html = (
    '<section class="view" id="view-facts" aria-label="SI Facts">\n'
    '    <div class="mono-mast mono-mast-sub"><h2>SI Facts</h2>'
    '<p class="mono-scope">Interesting, sourced, and labelled. Short facts '
    'about synthetic intelligence: what happened, when, who did it, and '
    'where we read it. Every number comes from its named source; where a '
    'famous claim turned out to be folklore, the fact says so. Documented '
    'facts, not proofs — nothing here is counted in MATHNET proof '
    'collection.</p>'
    '<div class="mono-ledger">'
    f'<span><b>{len(_facts)}</b> facts</span>'
    f'<span>{min(e["year"] for e in _facts)}–{max(e["year"] for e in _facts)}</span>'
    f'<span>Firsts {_fc["firsts"]} · People {_fc["people"]} · Records '
    f'{_fc["records"]} · Maths &amp; AI {_fc["maths-ai"]} · Surprises '
    f'{_fc["surprises"]}</span>'
    f'<span><b>{len({c for e in _facts for c in e["credit"]})}</b> people credited</span>'
    '<span>Not proofs</span></div></div>\n'
    '    <div class="facts-chips" role="group" aria-label="Filter facts">'
    '<button class="chip facts-chip" data-cat="all" aria-pressed="true">All</button>'
    + "".join(f'<button class="chip facts-chip" data-cat="{c}" '
              f'aria-pressed="false">{lab} ({_fc[c]})</button>'
              for c, lab in (("firsts","Firsts"),("people","People"),
                             ("records","Records"),("maths-ai","Maths &amp; AI"),
                             ("surprises","Surprises")))
    + '</div>\n    <p id="facts-status" aria-live="polite">'
    'Facts load when you open this section.</p>\n'
    '    <div class="ai-timeline" id="facts-list"></div>\n  </section>\n\n  ')
_facts_js = r"""
<script>
(function(){
var loaded=false,loading=false;
function esc(s){return String(s==null?"":s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&"+"quot;");}
function src(e,ref){if(ref==="corroborating_source")return e.corroborating_source;var m=/additional_sources\[(\d+)\]/.exec(ref||"");if(m)return (e.additional_sources||[])[+m[1]];return e.source;}
function card(e){
 var nums=(e.numbers||[]).map(function(k){var s=src(e,k.source_ref)||{};return '<li><span class="ai-num-label">'+esc(k.label)+'</span><b>'+esc(k.value)+'</b><a href="'+esc(s.url||"#")+'">Source</a></li>';}).join("");
 var srcs=[["Source",e.source],["Corroborating source",e.corroborating_source]].concat((e.additional_sources||[]).map(function(a){return ["Further source",a];}))
  .filter(function(x){return x[1];}).map(function(x){return '<p><strong>'+x[0]+':</strong> <a href="'+esc(x[1].url)+'">'+esc(x[1].title)+'</a> — '+esc(x[1].publisher)+', '+esc(x[1].year)+'.</p>';}).join("");
 return '<article class="ai-card fact-card" id="fact-'+esc(e.id)+'" data-category="'+esc(e.category)+'">'
 +'<div class="ai-year">'+esc(e.year)+'</div><h3>'+esc(e.year)+' — '+esc(e.title)+'</h3>'
 +'<p class="provenance-strip">Provenance: documented SI fact — not a proof, not Established, not Research Lab.</p>'
 +'<div class="banzai-row"><span class="banzai-avatar" role="img" aria-label="Banzai, the MATHNET mascot"></span><div class="speech-bubble"><p>'+esc(e.banzai_line)+'</p></div></div>'
 +'<p class="ai-people">'+esc((e.credit||[]).join(", "))+' · '+esc(e.organisation||"")+' · '+esc(e.date||"")+'</p>'
 +'<p>'+esc(e.fact)+'</p><p><strong>Why it is interesting.</strong> '+esc(e.why_interesting)+'</p>'
 +(e.story?'<p><strong>The story.</strong> '+esc(e.story)+'</p>':"")
 +'<ul class="ai-numbers">'+nums+'</ul>'
 +(e.caveats?'<div class="ai-caveats"><strong>Worth knowing.</strong> '+esc(e.caveats)+'</div>':"")
 +'<div class="ai-sources">'+srcs+'</div>'
 +'<p class="ai-src-line"><a href="#fact='+esc(e.id)+'">Link to this fact</a></p></article>';}
function load(){
 if(loaded||loading)return;loading=true;
 var st=document.getElementById("facts-status");if(st)st.textContent="Loading facts…";
 (typeof fetch==="function"?fetch("assets/ai-facts-v45.json"):Promise.reject(new Error("no fetch"))).then(function(r){if(!r.ok)throw new Error(r.status);return r.json();})
 .then(function(d){loaded=true;loading=false;
  document.getElementById("facts-list").innerHTML=d.map(card).join("");
  if(st)st.textContent=d.length+" facts, loaded.";
  var m=/#fact=(FACT-\d{3})/.exec(location.hash);
  if(m){var el=document.getElementById("fact-"+m[1]);if(el)el.scrollIntoView();}})
 .catch(function(){loading=false;if(st)st.textContent="Facts could not load — check your connection and reopen this section.";});}
document.addEventListener("click",function(ev){
 var t=ev.target.closest?ev.target.closest("[data-view]"):null;
 if(t&&t.getAttribute("data-view")==="facts")load();
 var c=ev.target.closest?ev.target.closest(".facts-chip"):null;
 if(c){document.querySelectorAll(".facts-chip").forEach(function(x){x.setAttribute("aria-pressed",x===c?"true":"false");});
  var cat=c.getAttribute("data-cat");
  document.querySelectorAll(".fact-card").forEach(function(x){x.style.display=(cat==="all"||x.getAttribute("data-category")===cat)?"":"none";});}});
function hashCheck(){if(/#view=(facts|si-facts|ai-si-facts)|#fact=FACT-/.test(location.hash)){if(typeof showView==="function")showView("facts");load();}}
window.addEventListener("hashchange",hashCheck);hashCheck();
})();
</script>
"""

# --- Tier I Mathlib Index (v41, lazy asset, Gemini IB1-5) ---
_bridge_html = (
 '<section class="view" id="view-bridge">'
 '<div><h2>Mathlib Index</h2>'
 '<p class="tierI"><strong>Indexed from Mathlib (commit fc4f59e) \u00b7 Not audited by MATHNET.</strong> '
 '5,000 declarations, metadata only. Tier I: excluded from Established counts.</p>'
 '</div>'
 '<div class="tierI"><label>Search the index <input id="bridge-q"' ' autocomplete=off autocapitalize=none spellcheck=false inputmode=search enterkeyhint=search '
 'placeholder="prime, dvd" disabled></label>'
 '<p id="bridge-status" aria-live="polite">'
 'Loads on open.</p><ul id="bridge-list"></ul>'
 '<p>Third-Party Notices. '
 'Apache-2.0 only. <a href="assets/third-party-notices-v45.txt">Full notices '
 '+ Apache-2.0 text</a> \u00b7 <a href="assets/mathlib-bridge-v45.manifest.json">'
 'Index manifest</a></p></div></section>\n  ')
_bridge_js = r"""
<script>(function(){var d=document,E=null,loading=false;function esc(s){return String(s==null?"":s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&"+"quot;");}
function href(u){return /^https:\/\//.test(u)?esc(u):"#";}
function render(q){var t=performance.now(),all=E.filter(function(e){return (e.name+" "+e.module).toLowerCase().indexOf(q)>-1;}),hits=all.slice(0,20);
d.getElementById("bridge-list").innerHTML=hits.map(function(e){var src="https://github.com/leanprover-community/mathlib4/blob/fc4f59e577feb1a4956671bc04ac18aaaf8cd842/"+e.file+"#L"+e.line,doc="https://leanprover-community.github.io/mathlib4_docs/"+e.module.replace(/\./g,"/")+".html#"+e.name;return "<li><code>"+esc(e.name)+"</code> ("+esc(e.kind)+") \u2014 "+esc(e.module)+" \u00b7 "+esc(e.authors_header)+" \u00b7 <a href=\""+href(src)+"\">View in Lean (pinned source)</a> \u00b7 <a href=\""+href(doc)+"\">documentation (online)</a> \u00b7 <a href=\"https://docs.google.com/forms/d/e/1FAIpQLScKvrLTCSO4Kquv_W-2bvOw7Z4BHNOQ4mrLXteFJCG-DqnbpA/viewform\">Nominate for MATHNET full bar</a></li>";}).join("");
d.getElementById("bridge-status").textContent=hits.length+" shown of "+all.length+" matches ("+E.length+" indexed), "+(performance.now()-t).toFixed(1)+"ms.";}
function load(){if(E||loading)return;loading=true;var st=d.getElementById("bridge-status");
var gz=(typeof DecompressionStream==="function")?fetch("assets/mathlib-bridge-v45.json.gz").then(function(r){if(!r.ok)throw new Error(r.status);return new Response(r.body.pipeThrough(new DecompressionStream("gzip"))).json();}):Promise.reject(new Error("no DS"));
gz.catch(function(){return fetch("assets/mathlib-bridge-v45.json").then(function(r){if(!r.ok)throw new Error(r.status);return r.json();});})
.then(function(j){E=j.entries;loading=false;var q=d.getElementById("bridge-q");q.disabled=false;if(!q.value)q.value="prime";render(q.value.toLowerCase());})
.catch(function(){loading=false;st.textContent="Index could not load.";});}
d.addEventListener("click",function(ev){var t=ev.target.closest?ev.target.closest("[data-view]"):null;if(t&&t.getAttribute("data-view")==="bridge")load();});
d.addEventListener("input",function(ev){if(ev.target.id==="bridge-q"&&E)render(ev.target.value.toLowerCase());});
function hashCheck(){if(/#view=bridge/.test(location.hash)){if(typeof showView==="function")showView("bridge");load();}}
window.addEventListener("hashchange",hashCheck);
if(d.readyState==="loading")d.addEventListener("DOMContentLoaded",hashCheck);else hashCheck();})();
</script>
"""
patch_once("  <footer>", _lab_html + _ai_html + _facts_html + _facts_js + _bridge_html + _bridge_js + "  <footer>",
           "C19I-SECTIONS")

# --- CSS for the integration ---
_css = """
  .tierI{background:var(--panel2);color:var(--ink);border:1px solid var(--line);border-radius:12px;padding:14px;margin:0 0 14px}
  .tierI input{width:100%;padding:10px;box-sizing:border-box}
  .tierI li{margin:8px 0;overflow-wrap:anywhere}
  /* ---------- Cycle 19 integration ---------- */
  .brand{display:flex;align-items:center;gap:16px}
  .banzai-avatar{display:inline-block;width:56px;height:56px;background-image:url("data:image/png;base64,__AVATAR_B64__");background-size:contain;background-repeat:no-repeat;background-position:center bottom;flex:none}
  .brand .subtitle{font-family:var(--serif);color:var(--cyan);font-size:1.15rem;margin:2px 0 0}
  .manifesto{border:1px solid var(--cyan-dim);border-radius:14px;padding:6px 20px 18px;margin:0 0 22px;background:var(--cyan-faint)}
  .manifesto p{font-family:var(--serif);font-size:1.08rem;color:var(--ink);margin:0}
  .lab-banner{border:1px solid var(--amber-border);background:var(--lab-bg);border-radius:12px;padding:14px 16px;color:var(--ink);margin:0 0 16px}
  .lab-strip{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 14px}
  .lab-strip span{font-family:var(--mono);font-size:.72rem;letter-spacing:.08em;text-transform:uppercase;border:1px solid var(--amber-border);border-radius:999px;padding:7px 12px;color:var(--amber);background:var(--amber-tint)}
  .lab-strip span b{color:var(--ink)}
  .lab-filters{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 6px}
  .lab-filters select{background:var(--panel2);color:var(--ink);border:1px solid var(--line);border-radius:8px;padding:8px 12px;font-size:.88rem;min-height:2.5rem}
  .lab-card{background:var(--lab-bg);border:1px dashed var(--amber-border);border-left:3px dashed var(--amber);border-radius:14px;padding:20px;margin:0 0 14px}
  .lab-head{display:flex;flex-wrap:wrap;gap:8px;justify-content:space-between;align-items:center}
  .lab-ref{font-family:var(--mono);color:var(--amber);font-size:.8rem;letter-spacing:.1em;text-transform:uppercase}
  .lab-tag{font-family:var(--mono);font-size:.68rem;letter-spacing:.08em;text-transform:uppercase;border:1px solid var(--amber-border);border-radius:999px;padding:5px 9px;color:var(--amber)}
  .lab-card h3{font-family:var(--serif);font-weight:500;font-size:1.3rem;margin:6px 0;line-height:1.25}
  .lab-plain{color:var(--ink-dim);margin:0}
  .lab-chips{display:flex;flex-wrap:wrap;gap:6px;margin:12px 0 4px}
  .lchip{font-family:var(--mono);font-size:.68rem;letter-spacing:.05em;text-transform:uppercase;border:1px solid var(--line);border-radius:999px;padding:5px 9px;color:var(--silver)}
  .lchip.review{border-color:var(--red-border);color:var(--red)}
  .lchip.lean-ok{border-color:var(--amber-border);color:var(--amber)}
  .lchip.lean-bad{border-color:var(--amber-border);color:var(--amber)}
  .lab-card h4{font-family:var(--mono);font-size:.72rem;letter-spacing:.18em;text-transform:uppercase;color:var(--amber-ink);margin:16px 0 6px}
  .lab-card p{color:var(--ink-dim);margin:0 0 8px;overflow-wrap:anywhere}
  .lab-card,.ai-card{scroll-margin-top:130px}
  .lab-stmt{font-family:var(--serif);color:var(--ink) !important;white-space:pre-wrap}
  .lab-lean{margin:8px 0}
  .lab-lean summary{cursor:pointer;color:var(--amber);font-size:.9rem;padding:6px 0}
  .lab-lean pre{background:var(--code-bg);border:1px solid var(--line);border-radius:10px;padding:12px;font-family:var(--mono);font-size:.8rem;color:var(--ink);white-space:pre-wrap;overflow-wrap:anywhere;word-break:break-word;overflow-x:auto}
  .lab-check{background:var(--panel2);border:1px solid var(--line-soft);border-radius:10px;padding:4px 14px 12px;margin-top:14px}
  .lab-check ul{margin:0;padding-left:18px;color:var(--ink-dim)}
  .lab-src{font-size:.85rem;color:var(--ink-faint)}
  .lab-foot{color:var(--ink-faint);font-size:.9rem;margin-top:20px}
  .ai-head{display:flex;align-items:center;gap:14px}
  .ai-head .banzai-avatar{width:48px;height:48px}
  .ai-legend{color:var(--ink-dim);font-size:.9rem;margin:0 0 18px;line-height:2}
  .phys-card{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:20px;margin:0 0 14px}
  .phys-card h3{font-family:var(--serif);font-weight:500;font-size:1.3rem;margin:4px 0 0;line-height:1.25}
  .phys-card p{color:var(--ink-dim);margin:0 0 8px;overflow-wrap:anywhere}
  .ai-card{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:20px;margin:0 0 14px}
  .ai-year{font-family:var(--mono);color:var(--cyan);letter-spacing:.14em;font-size:.8rem}
  .ai-card h3{font-family:var(--serif);font-weight:500;font-size:1.3rem;margin:4px 0 0;line-height:1.25}
  .ai-card p{color:var(--ink-dim);margin:0 0 8px;overflow-wrap:anywhere}
  .ai-sources a,.lab-src a{overflow-wrap:anywhere}
  .banzai-row{display:flex;gap:12px;align-items:flex-start;margin:12px 0}
  .banzai-row .banzai-avatar{width:48px;height:48px}
  .speech-bubble{position:relative;background:var(--panel2);border:1px solid var(--line);border-radius:12px;padding:10px 14px;max-width:560px}
  .speech-bubble::before{content:"";position:absolute;left:-7px;top:16px;width:12px;height:12px;background:var(--panel2);border-left:1px solid var(--line);border-bottom:1px solid var(--line);transform:rotate(45deg)}
  .speech-bubble p{margin:0;font-family:var(--serif);font-style:italic;color:var(--ink)}
  .ai-people{color:var(--silver)}
  .ai-people-more{display:inline}
  .ai-people-more summary{display:inline;cursor:pointer;color:var(--cyan)}
  .ai-numbers{list-style:none;padding:0;margin:10px 0}
  .ai-numbers li{display:flex;flex-wrap:wrap;gap:4px 10px;align-items:baseline;border-bottom:1px solid var(--line-soft);padding:6px 0;color:var(--ink-dim)}
  .ai-numbers b{color:var(--ink)}
  .ai-numbers a{font-size:.82rem}
  .ai-status{display:inline-block;font-family:var(--mono);font-size:.68rem;letter-spacing:.06em;text-transform:uppercase;border:1px solid var(--line);border-radius:999px;padding:5px 9px;color:var(--silver);margin:4px 0}
  .ai-status.st-peer-reviewed{border-color:var(--green-border);color:var(--green)}
  .ai-status.st-preprint{border-color:var(--amber-border);color:var(--amber)}
  .ai-status.st-competition-result{border-color:var(--cyan-dim);color:var(--cyan)}
  .ai-caveats{border:1px solid var(--amber-border);background:var(--amber-tint);border-radius:10px;padding:10px 12px;color:var(--ink-dim);margin:8px 0}
  .ai-sources{font-size:.88rem;color:var(--ink-faint);margin-top:8px}
  .ai-sources p{margin:0 0 4px}
  .ai-src-line{font-size:.85rem}
  .flash{outline:2px solid var(--cyan);outline-offset:2px}
  @media (max-width:640px){
    .banzai-row{flex-direction:column}
    .speech-bubble::before{left:18px;top:-7px;transform:rotate(135deg)}
    .lab-card,.ai-card{padding:16px}
    .brand{gap:12px}
    .banzai-avatar{width:48px;height:48px}
    .lab-card,.ai-card{scroll-margin-top:180px}
  }
"""
patch_once("</style>", _css.replace("__AVATAR_B64__", _avatar_b64) + "</style>",
           "C19I-CSS")

# --- JS: hash scheme extension + lab filters + copy wiring ---
patch_once(
    "  m = /^#view=(universe|explore|journey|lean)$/.exec(h);\n"
    "  if (m) return {view:m[1], proof:null};",
    "  m = /^#view=(universe|explore|journey|lean|lab|ai)$/.exec(h);\n"
    "  if (m) return {view:m[1], proof:null};\n"
    "  m = /^#lab=(RL-\\d{3})$/.exec(h);\n"
    "  if (m) return {view:'lab', proof:null, item:'lab-' + m[1], hash:'#lab=' + m[1]};\n"
    "  m = /^#ai=(AI-\\d{3})$/.exec(h);\n"
    "  if (m) return {view:'ai', proof:null, item:'ai-' + m[1], hash:'#ai=' + m[1]};",
    "C19I-HASH-PARSE")
patch_once(
    "  showView(r.view);\n}\nwindow.addEventListener('hashchange', applyHash);",
    "  showView(r.view);\n"
    "  if (r.item){\n"
    "    if (typeof completeMount === 'function') completeMount(r.view);\n"
    "    var el = document.getElementById(r.item);\n"
    "    if (el){ el.scrollIntoView(); el.classList.add('flash');\n"
    "      setTimeout(function(){ el.classList.remove('flash'); }, 1800);\n"
    "      setHash(r.hash); }\n"
    "  }\n"
    "}\nwindow.addEventListener('hashchange', applyHash);",
    "C19I-HASH-APPLY")
patch_once(
    "    t.setAttribute('aria-selected', t.getAttribute('data-view')===name ? 'true':'false');",
    "    t.setAttribute('aria-selected', t.getAttribute('data-view')===name ? 'true':'false');\n"
    "    if (t.getAttribute('data-view')===name) t.setAttribute('aria-current','page'); else t.removeAttribute('aria-current');",
    "C19I-ARIA-CURRENT")
patch_once(
    "applyHash();",
    "applyHash();\n"
    "\n/* ================= CYCLE 19 INTEGRATION: LAB FILTERS + COPY ================= */\n"
    "function labFilter(){\n"
    "  var part = document.getElementById('lab-filter-part').value;\n"
    "  var lean = document.getElementById('lab-filter-lean').value;\n"
    "  var shown = 0;\n"
    "  document.querySelectorAll('.lab-card').forEach(function(c){\n"
    "    var ok = (part === 'all' || c.getAttribute('data-part') === part) &&\n"
    "             (lean === 'all' || c.getAttribute('data-lean') === lean);\n"
    "    c.classList.toggle('hidden', !ok);\n"
    "    if (ok) shown++;\n"
    "  });\n"
    "  document.getElementById('lab-count').textContent =\n"
    "    'Showing ' + shown + ' of ' +\n"
    "    document.querySelectorAll('.lab-card').length + ' preprints';\n"
    "}\n"
    "document.getElementById('lab-filter-part').addEventListener('change', labFilter);\n"
    "document.getElementById('lab-filter-lean').addEventListener('change', labFilter);\n"
    "labFilter();\n"
    "document.querySelectorAll('[data-copy]').forEach(function(b){\n"
    "  b.addEventListener('click', function(){\n"
    "    var el = document.getElementById(b.getAttribute('data-copy'));\n"
    "    if (el) copyText(el.textContent, b);\n"
    "  });\n"
    "});",
    "C19I-LAB-JS")

# ---- 20. Cycle 19 live-fix: edge labels paint last ----
# The v19 live inspection found desktop edge labels hidden under
# node halos/cores: renderGraph appended edge lines + label texts
# to the transform group BEFORE drawNode appended the node groups,
# so halos (r=30) and cores (r=19) painted over labels sitting
# near their target node (Cantor/Binomial showed only "pro", Sum
# showed "pr … by"). The renderer now builds three sub-groups —
# gEdges (lines + hit-lines), gNodes (node groups), gLabels
# (label texts) — appended in that order, so labels always paint
# on top; their dark halo stroke keeps them readable over lines
# and halo rings. Edge LINES stay under the nodes exactly as
# before, and labels gain pointer-events:none so a click on a
# label still lands on the hit-line beneath it. R13 asserts the
# emitted append order structurally plus incident-core clearance
# for every edge label (five labels were nudged clear of their
# target cores in EDGE_POS above).
patch_once("  svg.appendChild(g);\n  var fField",
           "  svg.appendChild(g);\n"
           "  var gEdges = document.createElementNS(NS,\"g\"); gEdges.setAttribute(\"class\",\"g-edges\"); g.appendChild(gEdges);\n"
           "  var gNodes = document.createElementNS(NS,\"g\"); gNodes.setAttribute(\"class\",\"g-nodes\"); g.appendChild(gNodes);\n"
           "  var gLabels = document.createElementNS(NS,\"g\"); gLabels.setAttribute(\"class\",\"g-labels\"); g.appendChild(gLabels);\n"
           "  var fField",
           "C19LF-GROUPS")
patch_once("    g.appendChild(line);",
           "    gEdges.appendChild(line);",
           "C19LF-LINE-GROUP")
patch_once('    t.textContent = (L.edgePos && NARROW_EDGE_LABEL[e[0]+"->"+e[1]]) || e[2]; g.appendChild(t);',
           '    t.textContent = (L.edgePos && NARROW_EDGE_LABEL[e[0]+"->"+e[1]]) || e[2]; gLabels.appendChild(t);',
           "C19LF-LABEL-GROUP")
patch_once("    g.appendChild(hit);",
           "    gEdges.appendChild(hit);",
           "C19LF-HIT-GROUP")
patch_once("    g.appendChild(grp);",
           "    gNodes.appendChild(grp);",
           "C19LF-NODE-GROUP")
patch_once(".edge-label{font-family:var(--mono);font-size:10.5px;fill:var(--ink-dim);letter-spacing:.04em;paint-order:stroke;stroke:var(--stage-bg);stroke-width:4px;stroke-linejoin:round}",
           ".edge-label{font-family:var(--mono);font-size:10.5px;fill:var(--ink-dim);letter-spacing:.04em;paint-order:stroke;stroke:var(--stage-bg);stroke-width:4px;stroke-linejoin:round;pointer-events:none}",
           "C19LF-LABEL-PE")

# ---- 21. Cycle 20: six-layer app (Gemini audit Part 2) ----
# 21.1 CSS + theme
_c20_css = (_HERE / "cycle20.css").read_text(encoding="utf-8")
patch_once("</style>", _c20_css + "\n</style>", "C20-CSS")
_c22_stepper_css = (
    ".path-stepper{display:flex;gap:10px;align-items:center;"
    "flex-wrap:wrap;margin:12px 0}"
    ".path-step-status{font-family:var(--mono);color:var(--ink-dim)}"
    ".path-steps li.path-step-current{outline:3px solid var(--cyan);"
    "outline-offset:4px;border-radius:10px;background:var(--panel2)}"
    ".path-motivates{font-style:italic}")
patch_once("</style>", _c22_stepper_css + "\n</style>",
           "C22-STEPPER-CSS")
patch_once('<meta name="color-scheme" content="dark" />',
           '<meta name="color-scheme" content="light" />\n'
           '<script>document.documentElement.setAttribute("data-theme","light");</script>',
           "C20-THEME-INIT")
# RSI-14 build marker (Gemini N1 hardening, Fix A1 round,
# 9 Dec 2026): a deterministic short SHA over every build
# input, emitted as <meta name="mathnet-build"> so the
# live-link checker can verify the exact served build from
# the public URL in one read. The marker hashes the INPUTS
# (not the output, which would be circular); any source
# change moves it, and byte-identical rebuilds keep it.
_BUILD_INPUTS = (
    "mathnet-model-v1.json", "build_prototype.py",
    "graph_v2.js", "graph_wiring.js", "cycle20.css",
    "boot_v28.js", "u1_shell.js", "prefs_v28.js", "detail_v20.js",
    "u2_shell.js", "u2.css", "proof-videos.json", "obs.js",
    "mono.css", "mono.js", "sealed.css", "sealed_plates.js",
    "figures.json",
    "widgets.js", "query_engine.js", "query_ui.js",
    "layout-cache.json", "research-preprints.json",
    "ai-breakthroughs.json", "ai-facts.json", "evidence_layers.py",
    "learn_guide.py", "graph_layout.py", "physics-bridge.json",
    "narrow_layout.py",
    "assets/mathlib-bridge-v45.json",
    "assets/mathlib-bridge-v45.json.gz",
    "assets/mathlib-bridge-v45.manifest.json",
    "assets/third-party-notices-v45.txt")
_build_sha = hashlib.sha256()
for _bi in _BUILD_INPUTS:
    _build_sha.update(_bi.encode("utf-8"))
    _build_sha.update((_HERE / _bi).read_bytes())
_BUILD_MARKER = "v45-" + _build_sha.hexdigest()[:12]
patch_once('<meta name="color-scheme" content="light" />',
           '<meta name="color-scheme" content="light" />\n'
           f'<meta name="mathnet-build" '
           f'content="{_BUILD_MARKER}" />',
           "C24-BUILD-MARKER")

# 21.2 Status bar: six-layer derivation.
_status20 = (
    f'<div class="status-bar"><div class="status-inner">'
    f'<span><b>{_EST_COUNT}</b> Established Proven Results</span>'
    + (f'<span><b>{_CHALLENGED}</b> Under Challenge</span>'
       if _CHALLENGED else '')
    + f'<span><b>0</b> Conjectures</span>'
    f'<span><b>0</b> Open Problems</span>'
    f'<span>Average Evidence Depth: <b>{_MEAN_DEPTH:.1f} of 6 '
    f'layers</b></span>'
    f'<span>Mean Strength: <b>{_MEAN_STRENGTH}/100</b></span>'
    f'<span><span class="live-dot" aria-hidden="true"></span>'
    f'Last formal verification: <b>'
    f'{_last_vrf_s}</b></span>'
    f'</div></div>')
html = re.sub(r'<div class="status-bar".*?</div></div>',
              lambda _mm: _status20, html, count=1, flags=re.S)
assert _status20 in html, "C20-STATUS: replacement failed"
# (_last_vrf_text: the Cycle 19 derivation variable — reuse it.)

# 21.3 Universe toolbar + stage + legend + labels section.
_fields_order = []
for _t in m["theorems"]:
    if _t["field"] not in _fields_order:
        _fields_order.append(_t["field"])
_field_opts = "".join(
    f'<option value="{_f}">{_f.replace("&", "&amp;")}</option>'
    for _f in _fields_order)
_buckets_present = []
for _t in m["theorems"]:
    _b = _el.TECHNIQUE_BUCKET[_t["legacy_id"]]
    if _b not in _buckets_present:
        _buckets_present.append(_b)
_bucket_opts = "".join(f'<option value="{_b}">{_b}</option>'
                       for _b in _buckets_present)
_toolbar20 = (
    '<div class="graph-toolbar">\n'
    '          <span class="graph-search">'
    '<input type="search" id="graph-search" autocomplete=off autocapitalize=none spellcheck=false inputmode=search enterkeyhint=search '
    'placeholder="Search theorems, people, ideas…" '
    'aria-label="Search the graph" /></span>\n'
    f'          <select id="filter-field" aria-label="Filter by '
    f'area of maths">\n            <option value="all">All '
    f'areas</option>\n            {_field_opts}\n          </select>\n'
    f'          <select id="filter-technique" aria-label="Filter '
    f'by proof technique">\n            <option value="all">Any '
    f'technique</option>\n            {_bucket_opts}\n          '
    f'</select>\n'
    '          <select id="filter-strength" aria-label="Filter '
    'by evidence strength">\n'
    '            <option value="all">Any evidence strength</option>\n'
    '            <option value="ge60">Strength ≥ 60</option>\n'
    '            <option value="ge75">Strength ≥ 75</option>\n'
    '            <option value="ge90">Strength ≥ 90</option>\n'
    '            <option value="hasl5">Has computational checks '
    '(L5)</option>\n'
    '            <option value="hasl4">Has independent '
    're-verification (L4)</option>\n'
    '          </select>\n'
    '          <select id="filter-formal" aria-label="Filter by '
    'formalisation status">\n'
    '            <option value="all">Any formalisation '
    'status</option>\n'
    '            <option value="lean">Lean verified</option>\n'
    '            <option value="zeroaxiom">Zero-axiom '
    'constructive</option>\n'
    '            <option value="queued">Formalisation '
    'queued</option>\n'
    '          </select>\n'
    '          <select id="filter-depth" aria-label="Filter by '
    'foundational depth">\n'
    '            <option value="all">Any foundational '
    'depth</option>\n'
    '            <option value="d1">Depth 1</option>\n'
    '            <option value="d2">Depth 2</option>\n'
    '            <option value="d3p">Depth 3+</option>\n'
    '          </select>\n'
    '          <button id="zoom-in" aria-label="Zoom in">'
    '+ Zoom</button>\n'
    '          <button id="zoom-out" aria-label="Zoom out">'
    '− Zoom</button>\n'
    '          <button id="zoom-reset">Reset view</button>\n'
    '          <button id="graph-move" aria-pressed="false" '
    'aria-label="Move graph mode: capture touch to pan and '
    'drag nodes">Move graph</button>\n'
    '          <button id="pin-tree" disabled>Pin proof '
    'tree</button>\n'
    '          <label class="concept-toggle">'
    '<input type="checkbox" id="toggle-concepts" checked /> '
    'Concept links</label>\n'
    '          <label class="concept-toggle">'
    '<input type="checkbox" id="toggle-atmosphere" checked /> '
    'Atmosphere</label>\n'
    '          <span class="graph-count" id="graph-count" '
    'aria-live="polite"></span>\n'
    '        </div>\n        ')
patch_block(r'<div class="graph-toolbar">',
            '<div id="chain-banner"',
            _toolbar20, "C20-TOOLBAR")
patch_once('<svg id="graph-svg" viewBox="0 0 900 520" role="img" '
           'aria-label="Knowledge graph of proven theorems and '
           'the concepts they depend on"></svg>',
           '<canvas id="graph-canvas" role="img" '
           'aria-label="Knowledge graph of proven theorems and '
           'the concepts they depend on"></canvas>\n'
           '          <div id="graph-mirror" class="sr-only" '
           'role="list" aria-label="Graph nodes (keyboard '
           'accessible list)"></div>',
           "C20-STAGE")
patch_once('<div id="node-preview" class="hidden">',
           '<div id="graph-preview" class="hidden">',
           "C20-PREVIEW-ID")
patch_once('        <div class="graph-legend">\n'
           '          <span><i style="background:var(--cyan)"></i>'
           'Established proven result</span>\n'
           '          <span><i style="background:var(--silver)">'
           '</i>Supporting idea / definition</span>\n'
           '          <span>Line label = the real relationship'
           '</span>\n        </div>',
           '        <div class="pin-path" id="pin-path"></div>\n'
           '        <div class="graph-legend">\n'
           '          <span><i style="background:var(--cyan)"></i>'
           'Established proven result</span>\n'
           '          <span><i style="background:var(--amber)"></i>'
           'Under challenge (not counted as Established)</span>\n'
           '          <span><i style="background:var(--silver)">'
           '</i>Supporting idea / definition</span>\n'
           '          <span class="legend-cone-prereq">Bright '
           'cone = prerequisites (what it rests on)</span>\n'
           '          <span class="legend-cone-dep">Pale cone = '
           'dependents (what rests on it)</span>\n'
           '          <span>Edge labels appear on hover, when a '
           'chain is highlighted, or when zoomed in</span>\n'
           '        </div>',
           "C20-LEGEND")
patch_block(r'<aside class="side-panel" id="node-panel"',
            '</aside>',
            '<aside class="side-panel" id="node-panel" '
            'aria-live="polite">\n'
            '        <div id="inspector"></div>\n'
            '        <div id="edge-info" class="hidden">'
            '<div class="ei-title" id="ei-title"></div>'
            '<div class="ei-rel" id="ei-rel"></div>'
            '<div class="ei-src" id="ei-src"></div></div>\n'
            '      ',
            "C20-PANEL")
# "How to read the checking labels" — six-layer copy, numbers
# derived from _STATS (R19 recomputes).
_l4_empty = sum(1 for s in _STATS.values()
                if s["layers"]["L4"]["status"] != "present")
_strengths = sorted({s["strength"] for s in _STATS.values()})
_labels20 = (
    '<h3 class="block">How to read the checking labels</h3>\n'
    '    <div class="grid-2">\n'
    '      <div class="prose">\n'
    '        <p><strong>Proved is not one single thing.</strong> '
    'Every result here carries <strong>six separate evidence '
    'layers</strong>, never merged into one green tick: '
    '<strong>L1</strong> a classical proof in the literature '
    '(at least two independent sources), <strong>L2</strong> a '
    'structured modern proof you can read step by step, '
    '<strong>L3</strong> machine verification in Lean, '
    '<strong>L4</strong> independent re-verification by someone '
    'else, <strong>L5</strong> computational checks on concrete '
    'instances, and <strong>L6</strong> an open challenge log '
    'where anyone can dispute the proof. A theorem only glows '
    'as Established when L1, L2 and L3 are all present and no '
    'critical challenge is open.</p>\n'
    '      </div>\n'
    '      <div class="prose">\n'
    f'        <p><strong>The gaps are shown, not hidden.</strong> '
    f'Right now every theorem scores '
    f'{" or ".join(str(s) for s in _strengths)} out of 100, and '
    f'L4 is empty for {_l4_empty} of {len(_STATS)} theorems: '
    f'nobody independent has re-verified this collection yet. '
    f'That is exactly why the subtitle does not yet say “human '
    f'checked” — and why every proof page carries an '
    f'“Offer independent verification” button. AI help is '
    f'scored separately too: discovering, formalising and '
    f'verifying are three different achievements, and MATHNET '
    f'never presents one as another.</p>\n'
    '      </div>\n'
    '    </div>\n'
    '    <div class="ask-box" id="ask-box">\n'
    '      <h3 class="block" style="margin-top:0">Ask MATHNET</h3>\n'
    '      <p class="prose">Answers are computed from the '
    'recorded graph only — no generation, no guessing. Every '
    'answer names the records it came from.</p>\n'
    '      <div class="ask-row">\n'
    '        <span class="ask-chevron" aria-hidden="true">&gt;</span>\n'
    '        <input type="text" id="ask-input" autocapitalize=sentences spellcheck=true enterkeyhint=send '
    'placeholder="e.g. What does the Fundamental Theorem of '
    'Arithmetic depend on?" aria-label="Ask MATHNET a question '
    'about the recorded graph" />\n'
    '        <button class="btn" id="ask-btn">Ask</button>\n'
    '      </div>\n'
    '      <div class="ask-examples">\n'
    '        <button data-ask-example="Explain Cantor\'s '
    'Theorem at level 1">Explain Cantor\'s Theorem at level 1'
    '</button>\n'
    '        <button data-ask-example="Shortest path from '
    'Pythagoras to the Fundamental Theorem of Arithmetic">'
    'Shortest path: Pythagoras → FTA</button>\n'
    '        <button data-ask-example="What does the '
    'Fundamental Theorem of Arithmetic depend on?">What does '
    'FTA depend on?</button>\n'
    '        <button data-ask-example="Which theorems are '
    'most foundational?">Most foundational?</button>\n'
    '        <button data-ask-example="Which theorems have '
    'the weakest evidence?">Weakest evidence?</button>\n'
    '        <button data-ask-example="Which theorems are '
    'zero-axiom?">Zero-axiom proofs?</button>\n'
    '        <button data-ask-example="What are the '
    'highest-value missing theorems?">Highest-value missing '
    'theorems?</button>\n'
    '      </div>\n'
    '      <div class="ask-answer" id="ask-answer" '
    'aria-live="polite"></div>\n'
    '    </div>\n  ')
patch_block(r'<h3 class="block">How to read the checking labels</h3>',
            '</section>',
            _labels20, "C20-LABELS")

# 21.4 Graph JS replacement.
_layout = _graph_layout.compute_layout_cached(m)
_layout_js = json.dumps(_layout, ensure_ascii=False, separators=(",", ":"))
_graph_js = (_HERE / "graph_v2.js").read_text(encoding="utf-8")
patch_block(r"/\* =+ GRAPH =+ \*/",
            "/* ================= EXPLORE CARDS ================= */",
            _graph_block(_layout_js, _graph_js) + "\n\n",
            "C20-GRAPH")

# 21.5 Detail replacement + widgets.
_widgets_js = (_HERE / "widgets.js").read_text(encoding="utf-8")
_detail_js = (_HERE / "detail_v20.js").read_text(encoding="utf-8")
# Cycle 24 load-order fix: renderCards() runs at page load
# (Explore cards section) and calls evPipsHTML, which reads
# LAYER_META. detail_v20.js is inlined AFTER that section,
# so the generator lifts the LAYER_META + LEVEL_NAMES block
# out of detail_v20.js (single source of truth) and emits
# it immediately BEFORE the Explore cards section; the
# detail block carries a pointer comment instead. R35 pins
# this order in the shipped bytes and executes the page.
_meta_m = re.search(
    r"var LAYER_META = \[.*?\];\nvar LEVEL_NAMES = \[.*?\];",
    _detail_js, re.S)
assert _meta_m, "LAYER_META block not found in detail_v20.js"
_layer_meta_js = _meta_m.group(0)
_detail_js = (_detail_js[:_meta_m.start()]
              + "/* LAYER_META + LEVEL_NAMES are emitted by "
              "the generator before the Explore cards "
              "section (C24-LAYER-META-EARLY) so the "
              "load-time renderCards() call can read them. */"
              + _detail_js[_meta_m.end():])
patch_once("/* ================= EXPLORE CARDS ================= */",
           "/* ---- Evidence layer metadata (C24 load-order "
           "fix: must precede the load-time renderCards() "
           "call below) ---- */\n" + _layer_meta_js + "\n\n"
           "/* ================= EXPLORE CARDS ================= */",
           "C24-LAYER-META-EARLY")
patch_block(r"function openDetail\(id, origin\)\{",
            "/* ================= JOURNEY ================= */",
            _widgets_js + "\n" + _detail_js + "\n\n",
            "C20-DETAIL")

# 21.6 Explore card strength line.
patch_once("'<p class=\"meta\">'+p.mnId+' · '+p.source+'<br>Author: '+p.author+' · '+p.when+'</p>'+",
           "'<p class=\"meta\">'+p.mnId+' · '+p.source+'<br>Author: '+p.author+' · '+p.when+'<br>Evidence Strength '+p.strength+'/100 · Layer Depth '+p.depth+' of 6</p>'+",
           "C20-EXPLORE-STRENGTH")

# 21.7 Journey: Level 4 entry + guided paths.
# (The n=4 LEVELS entry was inserted at step 5b,
# before the step-6 visit derivation.)
patch_once("Proof Journey — Levels 1 to 3",
           "Proof Journey — Levels 0 to 4", "C20-JOURNEY-H")
def _path_step_html(_s, _i):
    _node = _s.get("node", "")
    _thm = next((t for t in m["theorems"]
                 if t["id"] == _node or t["legacy_id"] == _node),
                None)
    _cpt = next((c for c in m["concepts"] if c["id"] == _node),
                None)
    if _thm is not None:
        _head = (f'<button class="tl-link" data-path-goto="'
                 f'{_thm["legacy_id"]}">'
                 f'{_esc(_thm["title"].split(" — ")[0])}</button>')
    elif _cpt is not None:
        _head = (f'<strong>{_esc(_cpt["label"])}</strong> '
                 f'<span class="src-party">({_esc(_cpt["sub"])})'
                 f'</span>')
    else:
        _head = f'<strong>{_esc(_node)}</strong>'
    _prf = _s.get("proof", "")
    _prf_txt = (f' <span class="src-party">via {_prf}</span>'
                if _prf else "")
    _link_txt = (' <span class="src-party path-motivates">'
                 'motivating link (not a dependency edge)</span>'
                 if _s.get("link") == "motivates" else "")
    return (f'<li class="path-step" data-step-index="{_i}">'
            f'<span class="path-num">{_i + 1}</span>'
            f'<div class="path-step-body">{_head}{_prf_txt}'
            f'{_link_txt}'
            f'<p>{_esc(_s.get("note", ""))}</p></div></li>')
_gp_html = ['<p class="progress-pill" id="journey-progress"></p>',
            '<h3 class="block">Guided paths</h3>']
for _g in m.get("guided_paths", []):
    _gp_html.append(
        f'<div class="guided-path" id="path-{_g["id"]}" '
        f'data-step-count="{len(_g["steps"])}">'
        f'<p class="field">{_g["id"]} · guided path</p>'
        f'<h3>{_esc(_g["title"])}</h3>'
        f'<p class="prose">{_esc(_g["lede"])}</p>'
        f'<div class="path-stepper" data-path-stepper="'
        f'path-{_g["id"]}">'
        '<button class="btn ghost small" data-path-step="-1" '
        'disabled>Previous step</button>'
        f'<span class="path-step-status" aria-live="polite">'
        f'Step 1 of {len(_g["steps"])}</span>'
        '<button class="btn ghost small" data-path-step="1">'
        'Next step</button></div>'
        '<ol class="path-steps" data-path-steps>'
        + "".join(_path_step_html(_s, _i)
                  for _i, _s in enumerate(_g["steps"]))
        + '</ol>')
    for _b in _g.get("branches", []):
        _gp_html.append(
            f'<div class="path-branch">'
            f'<h4 class="sub-block">{_esc(_b["title"])}</h4>'
            f'<p class="prose">{_esc(_b["note"])}</p>'
            '<ol class="path-steps">'
            + "".join(_path_step_html(_s, _i)
                      for _i, _s in enumerate(_b["steps"]))
            + '</ol></div>')
    _gp_html.append(
        f'<p class="prose">{_esc(_g["closing"])}</p></div>')
patch_once('<div id="levels"></div>',
           '<div id="levels"></div>\n    ' + "\n    ".join(_gp_html),
           "C20-GUIDED-PATHS")

# 21.8 Lean Centre queue (appended to view-lean).
_queue_rows = []
for _t in m["theorems"]:
    _main_t = next(p for p in m["proofs"]
                   if p["theorem_id"] == _t["id"]
                   and p["route_class"] == "main")
    _fs = [_f for _f in m["formal_proofs"]
           if _f.get("proof_id") == _main_t["id"]]
    if not _fs:
        _f0 = next((f for f in m["formal_proofs"]
                    if f["id"] == _main_t.get("formalisation")),
                   None)
        _fs = [_f0] if _f0 is not None else []
    if not _fs:
        _queue_rows.append(
            f'<tr class="queue-row"><td>{_esc(_t["title"].split(" — ")[0])}</td>'
            f'<td colspan="4">Formalisation queued</td></tr>')
        continue
    for _f in _fs:
        _ax = _f.get("axioms_used") or []
        _ax_txt = (", ".join(_ax) if _ax else "none (zero-axiom)")
        _state = ("Community-certified (not type-checked "
                  "locally — see record)"
                  if _f.get("verification_basis")
                  == "community_certification"
                  else "Zero-axiom constructive" if not _ax
                  else "Lean verified")
        _runs = [v for v in m["verification_runs"]
                 if v.get("formal_proof_id") == _f["id"]]
        _latest = _runs[-1] if _runs else None
        _run_txt = (f'{_latest["id"]} · '
                    f'{(_latest.get("timestamp") or "")[:10]}'
                    if _latest else "no run on record")
        _queue_rows.append(
            f'<tr class="queue-row"><td><button class="tl-link" '
            f'data-queue-goto="{_t["legacy_id"]}">'
            f'{_esc(_t["title"].split(" — ")[0])}</button></td>'
            f'<td><code>{_esc(_f["mathlib_declaration"])}</code><br>'
            f'<span class="src-party">'
            f'{"Lean core · " if _is_lean_core(_f) else ""}'
            f'{_esc(_f["id"])} · '
            f'{_esc(_f["mathlib_file"])}:{_f["mathlib_line"]}'
            f'</span></td>'
            f'<td>{_esc(_ax_txt)}</td><td>{_esc(_run_txt)}</td>'
            f'<td>{_state}<br><a href="{_github_url(_f)}" '
            f'target="_blank" rel="noopener">View in Lean</a> · '
            f'<a href="{_docs_url(_f)}" target="_blank" '
            f'rel="noopener">Docs</a></td></tr>')
_tq_rows = "".join(
    f'<tr><td>{_e["rank"]}</td><td>{_esc(_e["title"])}</td>'
    f'<td>{_esc(_tq_decl_text(_e))}</td>'
    f'<td>{_esc(_tq_unlocks_text(_e))}</td></tr>'
    for _e in _tq_entries)
_queue_html = (
    '<h3 class="block">Formalisation queue — every theorem, '
    'its declaration, its latest run</h3>'
    '<div class="prose" style="max-width:760px"><p>One row per '
    'theorem in the collection. “View in Lean” opens the exact '
    'declaration at the pinned revision MATHNET verified '
    'against (Mathlib fc4f59e…; Lean core declarations at '
    'toolchain commit 611c117b…); “Docs” opens the current '
    'online documentation page for the declaration (the docs '
    'site is unpinned — “View in Lean” is the version-exact '
    'link).</p></div>'
    '<table class="queue-table"><thead><tr><th>Theorem</th>'
    '<th>Declaration</th><th>Axioms</th>'
    '<th>Latest run</th><th>State</th></tr></thead><tbody>'
    + "".join(_queue_rows) + '</tbody></table>'
    '<h3 class="block">Admission queue — highest-value missing '
    'theorems</h3>'
    '<div class="prose" style="max-width:760px"><p>The ranked '
    'queue of theorems MATHNET does not yet host, ordered by '
    'what each would unlock. Nothing here is claimed as '
    'proven by MATHNET until it passes the full admission '
    'checklist.</p></div>'
    '<table class="queue-table"><thead><tr><th>#</th>'
    '<th>Theorem</th><th>Candidate declaration</th>'
    '<th>Unlocks</th></tr></thead><tbody>'
    + _tq_rows + '</tbody></table>')
patch_once('<h3 class="block">What a Lean tick does — and '
           'doesn\'t — mean</h3>',
           _queue_html + '\n    <h3 class="block">What a Lean '
           'tick does — and doesn\'t — mean</h3>',
           "C20-LEAN-QUEUE")

# 21.9 Contribute view + nav tab + hash regex.
patch_once("#view=(universe|explore|journey|lean|lab|ai)",
           "#view=(universe|explore|journey|lean|lab|ai|facts|learn|contribute)",
           "C20-HASH-CONTRIBUTE")
# Nav tab (anchor: the AI tab button added in Cycle 19):
patch_once('<button class="tab" role="tab" aria-selected="false" '
           'data-view="ai">Briefings</button>',
           '<button class="tab" role="tab" aria-selected="false" '
           'data-view="ai">Briefings</button>\n'
           '    <button class="tab" role="tab" '
           'aria-selected="false" data-view="contribute">'
           'Contribute</button>',
           "C20-NAV-CONTRIBUTE")
patch_once("Proof Journey · Levels 1–3",
           "Proof Journey · Levels 0–4", "C20-NAV-JOURNEY")
# Section HTML (built from WS-C contribution-copy.md content;
# standards paragraph verbatim; 4 templates with data-copy;
# pipeline states; honest channel note). Anchored before the
# DETAIL view section.
def _contrib_card(_cid, _title, _desc, _template):
    return (f'<div class="contrib-card" id="contrib-{_cid}">'
            f'<h3>{_title}</h3><p>{_desc}</p>'
            f'<pre id="tmpl-{_cid}">{_esc(_template)}</pre>'
            f'<button class="copy-btn" data-copy="tmpl-{_cid}">'
            f'Copy template</button></div>')
_contribute_html = (
    '<!-- ============ CONTRIBUTE ============ -->\n'
    '  <section class="view" id="view-contribute" '
    'aria-label="Contribute to MATHNET">\n'
    '    <h2 class="section">Contribute</h2>\n'
    '    <p>MATHNET Contribution '
    'Standards — High Bar, Public Trail.</p>\n'
    '    <div class="prose" style="max-width:760px"><p>Anyone '
    'may propose a theorem, submit an alternative proof, '
    'challenge an existing proof, or offer independent '
    're-verification. Every submission is evaluated against '
    'the same non-negotiable bar: (1) ≥2 independent, '
    'live-verifiable literature sources; (2) honest historical '
    'attribution (or “unknown” plainly); (3) a machine-checked '
    'formal proof in Lean 4 / Mathlib (or Isabelle/Coq) with '
    'zero sorryAx and standard axioms only; and (4) complete '
    'disclosure of any AI involvement. Conjectures, open '
    'problems, and unrefereed personal preprints do not enter '
    'the Established collection.</p></div>\n'
    # Cycle 24 Inc 1: public submission channel (Jake, 7 Dec
    # 2026). Anyone may view MATHNET and submit; admission
    # stays behind the full verification bar. The form URL is
    # the live Google Form created for MATHNET submissions.
    '    <div class="contribute-submit-box" '
    'id="contribute-submit">\n'
    '      <h3 class="sub-block">Submit a Proof, Challenge, '
    'or Independent Verification</h3>\n'
    '      <p>Anyone may view MATHNET and submit a new '
    'theorem, an alternative proof route, a challenge '
    'pointing out a specific logical gap, or an independent '
    'verification replay using the public submission form '
    'below.</p>\n'
    '      <p class="contribute-cta-row">\n'
    '        <a class="btn contribute-form-btn" '
    'href="https://docs.google.com/forms/d/e/'
    '1FAIpQLScKvrLTCSO4Kquv_W-2bvOw7Z4BHNOQ4mrLXteFJCG-DqnbpA/'
    'viewform" target="_blank" rel="noopener noreferrer">'
    'Submit a proof or challenge &rarr;</a>\n'
    '      </p>\n'
    '      <ul class="contribute-terms">\n'
    '        <li><strong>Full-bar verification:</strong> '
    'Every submission is verified against MATHNET&rsquo;s '
    'full admission bar before admission &mdash; independent '
    'sources are checked live, the proof is read for logical '
    'gaps, and a Lean 4 type-check is run where possible '
    '(with standard axioms only and zero <code>sorry</code> '
    'placeholders).</li>\n'
    '        <li><strong>Proven results only:</strong> Only '
    'genuinely proven, checkable mathematics is admitted to '
    'the Established collection. Conjectures, open problems, '
    'unverified drafts, and incomplete sketches are never '
    'admitted as Established.</li>\n'
    '        <li><strong>Credit by name:</strong> Accepted '
    'contributors are credited by name on the theorem or '
    'proof record (or listed as &ldquo;anonymous&rdquo; if '
    'requested). Historical theorem attribution always stays '
    'with the original mathematical authors.</li>\n'
    '        <li><strong>Ownership &amp; submission '
    'terms:</strong> Submitting a proof, challenge, or '
    'verification record transfers no ownership, equity, or '
    'editorial control of MATHNET, its codebase, or its '
    'curated collection &mdash; MATHNET remains the sole '
    'property of J. Riley. By submitting, you confirm you '
    'have the right to share your text and grant J. Riley '
    'non-exclusive permission to verify, record, and publish '
    'your contribution on MATHNET with attribution.</li>\n'
    '      </ul>\n'
    '    </div>\n'
    '    <h3 class="block">Four ways to contribute</h3>\n'
    '    <div class="contrib-grid">\n'
    + _contrib_card(
        "propose", "Propose a theorem",
        "A new established result for the collection, with its "
        "sources and formalisation identified.",
        "MATHNET — Propose Theorem\n"
        "Statement:\n"
        "Independent source 1 (URL):\n"
        "Independent source 2 (URL):\n"
        "Mathlib declaration + commit:\n"
        "Proposed dependencies (MN-THM / concept ids):\n"
        "Historical attribution (or \"unknown\"):\n"
        "AI involvement disclosure:\n")
    + _contrib_card(
        "alt", "Submit an alternative proof",
        "A genuinely distinct route to a theorem already in "
        "the collection. Alternatives keep their own ancestry "
        "and evidence.",
        "MATHNET — Submit Alternative Proof\n"
        "Target theorem (MN-THM id):\n"
        "What makes this route distinct:\n"
        "Literature source (URL):\n"
        "Step-by-step outline:\n"
        "AI involvement disclosure:\n")
    + _contrib_card(
        "challenge", "Challenge a proof",
        "A specific logical gap or counterexample, pinned to "
        "an exact step. A filed challenge moves the theorem "
        "to amber UNDER CHALLENGE until resolved.",
        "MATHNET — Challenge a Proof\n"
        "Target (MN-THM / MN-PRF id):\n"
        "Exact step or line challenged:\n"
        "The specific logical gap or counterexample:\n"
        "AI involvement disclosure:\n")
    + _contrib_card(
        "verify", "Offer independent verification",
        "The collection's biggest open gap: L4 is still "
        "empty for every locally verified theorem — only the "
        "community-certified landmarks carry independent "
        "machine re-verification. An independent re-run or a "
        "second proof assistant fills it.",
        "MATHNET — Offer Independent Verification\n"
        "Target formal proof (MN-FML id):\n"
        "Verifier identity:\n"
        "Toolchain / second proof assistant used:\n"
        "Machine log or file (attach):\n"
        "AI involvement disclosure:\n")
    + '    </div>\n'
    '    <h3 class="block">How a submission travels</h3>\n'
    '    <ul class="pipeline-states">\n'
    '      <li><b>PROPOSED</b> — Initial submission logged; '
    'never shown in Established counts or the cyan graph.</li>\n'
    '      <li><b>UNDER_REVIEW</b> — Sources and statement '
    'checked against the Two-Source Rule and scope rules.</li>\n'
    '      <li><b>EVIDENCE_BUILDING</b> — Lean 4 formalisation '
    '(L3), computational checks (L5), and ancestry wiring in '
    'progress.</li>\n'
    '      <li><b>ESTABLISHED</b> — Generator-enforced gate '
    'passed (L1 + L2 + L3 green, open_critical_challenges == '
    '0); earns the cyan glow.</li>\n'
    '      <li class="amber-state"><b>UNDER_CHALLENGE</b> — '
    'Open critical challenge filed in L6; theorem shifts to '
    'amber warning state until resolved.</li>\n'
    '      <li><b>REJECTED</b> — Fails the bar; reason '
    'recorded permanently (no silent deletion).</li>\n'
    '    </ul>\n'
    '    <div class="prose" style="max-width:760px"><p>'
    '<strong>Submitting today:</strong> use the public '
    'submission form at the top of this section. The '
    'templates above remain as preparation aids — fill one '
    'in first, then paste it into the form. Every '
    'submission is judged against the standards above '
    'whenever it arrives.</p></div>\n'
    '  </section>\n\n  ')
patch_once('<!-- ============ DETAIL ============ -->',
           _contribute_html + '\n  <!-- ============ DETAIL '
           '============ -->',
           "C20-CONTRIBUTE-VIEW")
# 21.10 Query engine embed. Sealed Archive is permanent bone shell: no theme toggle.
_theme_js = ""
_query_js = (_HERE / "query_engine.js").read_text(encoding="utf-8")
_query_ui = (_HERE / "query_ui.js").read_text(encoding="utf-8")
# _tq_entries was loaded in the Cycle 20 header (PART 1).
patch_once("labFilter();",
           "labFilter();\nvar TARGET_QUEUE = "
           + json.dumps(_tq_entries, ensure_ascii=False, separators=(",", ":"))
           + ";\n" + _query_js + "\n" + _query_ui + "\n"
           + _theme_js,
           "C20-QUERY-EMBED")
# Guided-path + queue button wiring (data-path-goto /
# data-queue-goto → openDetail with the right origin):
patch_once("labFilter();\nvar TARGET_QUEUE",
           "document.querySelectorAll('[data-path-goto]')"
           ".forEach(function(b){b.addEventListener('click',"
           "function(){openDetail(b.getAttribute("
           "'data-path-goto'),'journey');});});\n"
           "document.querySelectorAll('[data-queue-goto]')"
           ".forEach(function(b){b.addEventListener('click',"
           "function(){openDetail(b.getAttribute("
           "'data-queue-goto'),'lean');});});\n"
           "/* C22-PATH-STEPPER-PURE-START */\n"
           "function pathStepNext(current, dir, count){\n"
           "  if (!count || count < 1) return 0;\n"
           "  var next = current + dir;\n"
           "  if (next < 0) return 0;\n"
           "  if (next > count - 1) return count - 1;\n"
           "  return next;\n"
           "}\n"
           "function pathStepLabel(current, count){\n"
           "  if (!count || count < 1) return 'Step 0 of 0';\n"
           "  return 'Step ' + (current + 1) + ' of ' + count;\n"
           "}\n"
           "/* C22-PATH-STEPPER-PURE-END */\n"
           "function initPathSteppers(){\n"
           "  document.querySelectorAll('.guided-path[data-step-count]')"
           ".forEach(function(path){\n"
           "    var steps = path.querySelectorAll('[data-path-steps] > li');\n"
           "    var prev = path.querySelector('[data-path-step=\"-1\"]');\n"
           "    var next = path.querySelector('[data-path-step=\"1\"]');\n"
           "    var status = path.querySelector('.path-step-status');\n"
           "    var current = 0;\n"
           "    function render(scroll){\n"
           "      steps.forEach(function(li, i){\n"
           "        li.classList.toggle('path-step-current', i === current);\n"
           "      });\n"
           "      if (status) status.textContent = "
           "pathStepLabel(current, steps.length);\n"
           "      if (prev) prev.disabled = current <= 0;\n"
           "      if (next) next.disabled = current >= steps.length - 1;\n"
           "      if (scroll && steps[current]) "
           "steps[current].scrollIntoView({block:'nearest'});\n"
           "    }\n"
           "    if (prev) prev.addEventListener('click', function(){\n"
           "      current = pathStepNext(current, -1, steps.length); "
           "render(true); });\n"
           "    if (next) next.addEventListener('click', function(){\n"
           "      current = pathStepNext(current, 1, steps.length); "
           "render(true); });\n"
           "    render(false);\n"
           "  });\n"
           "}\n"
           "initPathSteppers();\n"
           "labFilter();\nvar TARGET_QUEUE",
           "C20-PATH-QUEUE-WIRING")

# 21.1b No theme toggle: bone shell permanent.

# ---- 22. Cycle 21 Part A: deep links + journey copy ----
# 22.1 Hash scheme: #proof= accepts the legacy slug AND the
# MN-THM id (any case); #lab=/#ai= ids normalise case. The pure
# parser/resolver/serializers sit between C21-HASH-PURE markers
# so R25 can extract and Node-test the shipped code itself.
# Navigation still updates the hash via history.replaceState
# (setHash); graph selection does so in graph_wiring.js.
patch_once(
    "/* Pure hash parser: #proof=<legacyId> -> a proof page;\n"
    "   #view=<tab> -> a tab; anything else -> null (home). */\n"
    "function parseHash(h){\n"
    "  if (!h || h === '#') return null;\n"
    "  var m = /^#proof=([a-z0-9-]+)$/.exec(h);\n"
    "  if (m) return {view:'detail', proof:m[1]};\n"
    "  m = /^#view=(universe|explore|journey|lean|lab|ai|facts|learn|contribute)$/.exec(h);\n"
    "  if (m) return {view:m[1], proof:null};\n"
    "  m = /^#lab=(RL-\\d{3})$/.exec(h);\n"
    "  if (m) return {view:'lab', proof:null, item:'lab-' + m[1], hash:'#lab=' + m[1]};\n"
    "  m = /^#ai=(AI-\\d{3})$/.exec(h);\n"
    "  if (m) return {view:'ai', proof:null, item:'ai-' + m[1], hash:'#ai=' + m[1]};\n"
    "  return null;\n"
    "}",
    "/* C21-HASH-PURE-START */\n"
    "/* Pure hash parser (Cycle 21): #proof=<slug> or an\n"
    "   MN-THM id -> a proof page; #view=<tab> -> a tab;\n"
    "   #lab=<item> / #ai=<item> -> a view + item; anything\n"
    "   else -> null (home). Ids are case-insensitive and\n"
    "   normalised. (Item ids stay out of this comment: R17/\n"
    "   R18 segregation scans the whole page.) */\n"
    "function parseHash(h){\n"
    "  if (!h || h === '#') return null;\n"
    "  var m = /^#proof=([a-z0-9-]+)$/i.exec(h);\n"
    "  if (m) return {view:'detail', proofRef:m[1]};\n"
    "  m = /^#view=(universe|explore|journey|lean|lab|ai|facts|learn|contribute)$/i.exec(h);\n"
    "  if (m) return {view:m[1].toLowerCase(), proof:null};\n"
    "  m = /^#lab=(RL-\\d{3})$/i.exec(h);\n"
    "  if (m){ var rl = m[1].toUpperCase();\n"
    "    return {view:'lab', proof:null, item:'lab-' + rl, hash:'#lab=' + rl}; }\n"
    "  m = /^#ai=(AI-\\d{3})$/i.exec(h);\n"
    "  if (m){ var ai = m[1].toUpperCase();\n"
    "    return {view:'ai', proof:null, item:'ai-' + ai, hash:'#ai=' + ai}; }\n"
    "  m = /^#fact=(FACT-\\d{3})$/i.exec(h);\n"
    "  if (m){ var fc = m[1].toUpperCase();\n"
    "    return {view:'facts', proof:null, item:'fact-' + fc, hash:'#fact=' + fc}; }\n"
    "  return null;\n"
    "}\n"
    "/* Resolve a #proof= reference (legacy slug or MN-THM id,\n"
    "   any case) to the legacy proof id, or null. */\n"
    "function resolveProofRef(ref, proofs){\n"
    "  if (!ref) return null;\n"
    "  var r = String(ref).toLowerCase();\n"
    "  for (var i = 0; i < proofs.length; i++){\n"
    "    if (proofs[i].id.toLowerCase() === r) return proofs[i].id;\n"
    "    if (proofs[i].mnId && proofs[i].mnId.toLowerCase() === r)\n"
    "      return proofs[i].id;\n"
    "  }\n"
    "  return null;\n"
    "}\n"
    "function hashForProof(id){ return '#proof=' + id; }\n"
    "function hashForView(name){ return '#view=' + name; }\n"
    "function hashForItem(kind, id){ return '#' + kind + '=' + id; }\n"
    "/* C21-HASH-PURE-END */",
    "C21-HASH-PARSE")
# Fix pass 2: anchor-aware router. A hash naming an existing
# element id (AI source lines, Learn parts, cards) scrolls to
# that element and never reroutes to Universe; only router
# hashes (#proof=/#view=/#lab=/#ai=) and hashes with no
# matching element take the view routes. The owning view is
# activated first when the target sits in a hidden view, and
# scroll-margin-top clears the sticky chrome.
patch_once(
    "  var r = parseHash(location.hash);\n"
    "  if (!r){ showView('universe'); return; }",
    "  var r = parseHash(location.hash);\n"
    "  if (!r){\n"
    "    var wantHash = location.hash;\n"
    "    var aid = wantHash ? wantHash.slice(1) : '';\n"
    "    var anchorEl = aid ? document.getElementById(aid) : null;\n"
    "    if (anchorEl){\n"
    "      var owner = anchorEl;\n"
    "      while (owner && !(owner.classList &&\n"
    "             owner.classList.contains('view')))\n"
    "        owner = owner.parentNode;\n"
    "      if (owner && !owner.classList.contains('active')){\n"
    "        showView(owner.id.replace(/^view-/, ''));\n"
    "        setHash(wantHash);\n"
    "      }\n"
    "      anchorEl.scrollIntoView();\n"
    "      anchorEl.classList.add('flash');\n"
    "      setTimeout(function(){\n"
    "        anchorEl.classList.remove('flash'); }, 1800);\n"
    "      return;\n"
    "    }\n"
    "    showView('universe'); return;\n"
    "  }",
    "C24F2-ANCHOR-ROUTER")
patch_once(
    "  if (r.view === 'detail'){\n"
    "    var known = false;\n"
    "    PROOFS.forEach(function(p){ if (p.id === r.proof) known = true; });\n"
    "    if (known){ openDetail(r.proof, 'explore'); return; }\n"
    "    showView('universe'); return;\n"
    "  }",
    "  if (r.view === 'detail'){\n"
    "    var pid = resolveProofRef(r.proofRef, PROOFS);\n"
    "    if (pid){ openDetail(pid, 'explore'); return; }\n"
    "    showView('universe'); return;\n"
    "  }",
    "C21-HASH-APPLY")
# 22.2 Journey copy: the five-level per-proof journey is
# Levels 0-4; the maturity ladder keeps its accurate 1-4 label.
patch_once("Maths maturity isn't one score.",
           "Every proof page climbs five levels, 0 to 4 — "
           "from intuition to Lean code. The maturity ladder "
           "on this page has four stages, 1 to 4. Maths "
           "maturity isn't one score.",
           "C21-LADDER-COPY")
patch_once('<div id="levels"></div>',
           '<h3 class="block">Maturity ladder — Levels 1 to 4</h3>\n'
           '    <div id="levels"></div>',
           "C21-LADDER-HEADING")

# 23.1 Learn — the Beginner's Guide (Cycle 23). Content and
# rendering live in learn_guide.py (WS-E verified every claim
# against the model/app; R28c guards symbol coverage, theorem
# links and the truth bar). The section sits after Journey;
# theorem buttons carry data-learn-goto="<MN-THM id>" and are
# wired to openDetail with origin 'learn'.
patch_once("m = /^#view=(universe|explore|journey|lean|lab|ai|facts|learn|contribute)$/i.exec(h);",
           "m = /^#view=(universe|explore|journey|learn|lean|lab|ai|contribute)$/i.exec(h);",
           "C23-HASH-LEARN")
patch_once('data-view="journey">Proof Journey · Levels 0–4</button>',
           'data-view="journey">Proof Journey · Levels 0–4</button>\n'
           '    <button class="tab" role="tab" '
           'aria-selected="false" data-view="learn">Learn</button>',
           "C23-NAV-LEARN")
_learn_stats = {
    "theorem_count": len(m["theorems"]),
    "established_count": _EST_COUNT,
    # Cycle 24 Increment 3 (app-review Proposal 1): the
    # community-certified landmarks, derived from the model
    # so the Learn guide never hardcodes their names or ids.
    "community_landmarks": [
        (t["id"], t["title"].split(" — ")[0])
        for t in m["theorems"]
        if any(f.get("verification_basis")
               == "community_certification"
               and any(p["id"] == f["proof_id"]
                       and p["theorem_id"] == t["id"]
                       for p in m["proofs"])
               for f in m["formal_proofs"])],
    "l4_present": sum(
        1 for _s23 in _STATS.values()
        if _s23["layers"]["L4"]["status"] == "present"),
    "l4_absent": sum(
        1 for _s23 in _STATS.values()
        if _s23["layers"]["L4"]["status"] != "present"),
    "lab_count": len(_lab_items),
    "guided_path_count": len(m["guided_paths"]),
    "mean_depth": _MEAN_DEPTH,
    "mean_strength": _MEAN_STRENGTH,
}
_learn_html = _lg.render_learn_html(None, _learn_stats, _physics)
# v44 drift gate: Learn Part 4 and the shelf card must both
# carry the canonical physics-bridge.json content verbatim
# (escaped); a transcribed/forked copy fails the build.
import html as _hl44
for _sec44 in _physics["sections"]:
    assert _hl44.escape(_sec44["heading"]) in _learn_html, \
        "PHYS-DRIFT: section heading missing from Learn Part 4"
    for _para44 in _sec44["paragraphs"]:
        assert _hl44.escape(_para44["text"]) in _learn_html, \
            "PHYS-DRIFT: paragraph missing from Learn Part 4"
assert _hl44.escape(_physics["honesty_banner"]) in _learn_html
assert _esc(_physics["briefing_card"]["title"]) in html, \
    "PHYS-DRIFT: shelf card title missing"
assert _esc(_physics["briefing_card"]["caveats"]) in html, \
    "PHYS-DRIFT: shelf card caveats missing"
assert html.count('class="phys-card"') == 1, \
    "PHYS-DRIFT: phys-card count != 1"
patch_once("<!-- ============ LEAN ============ -->",
           "<!-- ============ LEARN ============ -->\n"
           '  <section class="view" id="view-learn" '
           'aria-label="Learn — the Beginner\'s Guide">\n'
           + _learn_html
           + "\n  </section>\n"
           "  <!-- ============ LEAN ============ -->",
           "C23-LEARN-SECTION")
patch_once("  var backLabel = detailOrigin === 'graph' ? '← Back to Graph'\n"
           "    : (detailOrigin === 'journey' ? '← Back to Proof Journey'\n"
           "      : '← Back to Explore');",
           "  var backLabel = detailOrigin === 'graph' ? '← Back to Graph'\n"
           "    : (detailOrigin === 'journey' ? '← Back to Proof Journey'\n"
           "      : (detailOrigin === 'learn' ? '← Back to Learn'\n"
           "        : (detailOrigin === 'lean' ? '← Back to Lean Verification Centre'\n"
           "          : '← Back to Explore')));",
           "C23-BACK-LABELS")
patch_once("/* ================= CYCLE 19 INTEGRATION: LAB FILTERS + COPY ================= */",
           "/* ================= CYCLE 23: LEARN WIRING ================= */\n"
           "document.querySelectorAll('[data-learn-goto]').forEach(function(b){\n"
           "  b.addEventListener('click', function(){\n"
           "    var ref = b.getAttribute('data-learn-goto');\n"
           "    var pid = resolveProofRef(ref, PROOFS);\n"
           "    if (pid) openDetail(pid, 'learn');\n"
           "  });\n"
           "});\n"
           "document.querySelectorAll('[data-learn-view]').forEach(function(b){\n"
           "  b.addEventListener('click', function(){\n"
           "    showView(b.getAttribute('data-learn-view'));\n"
           "  });\n"
           "});\n"
           "/* In-page Learn contents anchors must not hit the\n"
           "   hash router (parseHash would fall back to the\n"
           "   Universe view): intercept and scroll locally. */\n"
           "document.querySelectorAll('.learn-nav a[href^=\"#learn-\"]').forEach(function(a){\n"
           "  a.addEventListener('click', function(ev){\n"
           "    ev.preventDefault();\n"
           "    var el = document.getElementById(a.getAttribute('href').slice(1));\n"
           "    if (el){ el.scrollIntoView(); el.setAttribute('tabindex','-1'); el.focus({preventScroll:true}); }\n"
           "  });\n"
           "});\n"
           "\n"
           "/* ================= CYCLE 19 INTEGRATION: LAB FILTERS + COPY ================= */",
           "C23-LEARN-WIRING")

# ---- Theme Increment (Cycle 24): wow strip, empty states,
# progress pills, card pips/classes, footer prefs reset.
# Presentation + on-device personalisation only; model and
# layout geometry are untouched (R13/R16/R34 guard this).
patch_once(
    '        <div class="graph-stage" id="graph-stage">',
    '        <div class="wow-strip" id="wow-strip">\n'
    '          <span class="wow-label">Quick start</span>\n'
    '          <button class="wow-chip" id="wow-landmark">'
    'Inspect a landmark \u2014 Riemann Hypothesis</button>\n'
    '          <button class="wow-chip" id="wow-knockout">'
    'Simulate knockout \u2014 remove B\u00e9zout\u2019s Identity'
    '</button>\n'
    '          <button class="wow-chip" id="wow-beginner">'
    'New to proofs? Start here</button>\n'
    '          <button class="wow-dismiss" id="wow-dismiss" '
    'aria-label="Dismiss quick start">\u00d7</button>\n'
    '        </div>\n'
    '        <div class="graph-empty" id="graph-empty" hidden>\n'
    '          <strong>No theorems match the current filters.</strong>\n'
    '          <p class="ge-filters" id="graph-empty-filters"></p>\n'
    '          <button class="btn" id="graph-empty-reset">'
    'Reset all filters</button>\n'
    '        </div>\n'
    '        <div class="graph-stage" id="graph-stage">',
    "THEME-WOW-STRIP")
patch_once(
    '<p id="explore-count" aria-live="polite"></p>',
    '<p class="progress-pill" id="explore-progress"></p>\n'
    '    <p id="explore-count" '
    'aria-live="polite"></p>',
    "THEME-EXPLORE-PROGRESS")
patch_once(
    '<div class="empty-note hidden" id="cards-empty">No proven '
    'record matches that search. MATHNET only lists results with '
    'traceable proofs, so an empty result is an honest answer '
    '\u2014 try a different word.</div>',
    '<div class="empty-note hidden" id="cards-empty">'
    '<div class="cards-empty-card">'
    '<strong>No proven record matches that search.</strong>'
    '<p class="ge-filters" id="cards-empty-filters"></p>'
    '<p>MATHNET only lists results with traceable proofs, so '
    'an empty result is an honest answer \u2014 try a different '
    'word.</p>'
    '<button class="btn" id="cards-reset">Reset search</button>'
    '</div></div>',
    "THEME-CARDS-EMPTY")
patch_once(
    'var card=document.createElement(\'article\'); card.className="card";',
    'var card=document.createElement(\'article\'); '
    'card.className="card"'
    '+(p.formal&&p.formal.basis==="community_certification"'
    '?" landmark":"")'
    '+(p.gate==="UNDER_CHALLENGE"?" challenged":"");',
    "THEME-CARD-CLASS")
patch_once(
    "'<p class=\"meta\">'+p.mnId+' \u00b7 '+p.source+'<br>Author: '"
    "+p.author+' \u00b7 '+p.when+'<br>Evidence Strength '"
    "+p.strength+'/100 \u00b7 Layer Depth '+p.depth+' of 6</p>'+",
    "'<p class=\"meta\">'+p.mnId+' \u00b7 '+p.source+'<br>Author: '"
    "+p.author+' \u00b7 '+p.when+'<br>Evidence Strength '"
    "+p.strength+'/100 \u00b7 Layer Depth '+p.depth+' of 6</p>'+"
    "'<p class=\"ev-pips-row\">'+evPipsHTML(p)+"
    "((window.MathnetPrefs&&MathnetPrefs.isVisited(p.mnId))"
    "?'<span class=\"visited-chip\">\u2713 Explored</span>':'')"
    "+'</p>'+",
    "THEME-CARD-PIPS")
patch_once(
    "  document.getElementById('cards-empty').classList.toggle('hidden', n>0);",
    "  document.getElementById('cards-empty').classList.toggle('hidden', n>0);\n"
    "  var _cef=document.getElementById('cards-empty-filters');\n"
    "  if(_cef&&n===0){var _parts=[];"
    "if(q)_parts.push('Search: \u201c'+q+'\u201d');"
    "if(f!==\"all\")_parts.push('Area: '+f);"
    "_cef.textContent=_parts.length?('0 theorems match '"
    "+_parts.join(' + ')+'.'):'';}",
    "THEME-CARDS-EMPTY-SUMMARY")
patch_once(
    "document.getElementById('search-field').addEventListener('change',renderCards);",
    "document.getElementById('search-field').addEventListener('change',renderCards);\n"
    "var _cardsReset=document.getElementById('cards-reset');\n"
    "if(_cardsReset)_cardsReset.addEventListener('click',function(){"
    "document.getElementById('search-input').value='';"
    "document.getElementById('search-field').value='all';"
    "renderCards();});",
    "THEME-CARDS-RESET")
patch_once(
    'respective licences.</p>\n    </div>',
    'respective licences.</p>\n    </div>\n'
    '    <p class="footer-prefs">'
    '<button class="reset-prefs" id="reset-prefs">'
    'Reset local progress &amp; preferences</button></p>',
    "THEME-FOOTER-RESET")

# Cycle 24 boot pipeline (Gemini 100x Step 1): every
# load-time execution moves into MATHNET_BOOT steps on
# DOMContentLoaded (model/boot_v28.js) — renderCards,
# labFilter, initPathSteppers and applyHash no longer run
# ad-hoc during script eval. Listener registration stays
# at eval (closures only). Boot assertions + a visible
# banner replace the silent-dead-page failure mode.
_boot_js = (_HERE / "boot_v28.js").read_text(encoding="utf-8")
patch_once(
    "renderCards();\n\n/* ================= DETAIL ================= */",
    "/* renderCards() runs in mountView('explore') "
    "(U1 lazy mounter) */\n\n/* ================= DETAIL ================= */",
    "C24-BOOT-RENDERCARDS")
patch_once(
    "var hay=(p.title+\" \"+p.field+\" \"+p.statement+\" \""
    "+p.plain+\" \"+p.technique+\" \"+p.source).toLowerCase();",
    "var hay=(window.MATHNET_INDEX&&"
    "MATHNET_INDEX.searchHay[p.id])||(p.title+\" \"+p.field+\" \""
    "+p.statement+\" \"+p.plain+\" \"+p.technique+\" \""
    "+p.source).toLowerCase();",
    "C24-BOOT-SEARCHINDEX")
patch_once(
    "initPathSteppers();\nlabFilter();\nvar TARGET_QUEUE",
    "/* initPathSteppers() runs in mountView('journey'); "
    "labFilter() runs in mountView('lab') */\nvar TARGET_QUEUE",
    "C24-BOOT-LABFILTER")
patch_once(
    "\napplyHash();\n\n/* ================= CYCLE 23: LEARN WIRING ================= */",
    "\n" + _boot_js +
    "\n\n/* ================= CYCLE 23: LEARN WIRING ================= */",
    "C24-BOOT")

# ---- Revamp U1 (v29a): navigation shell, router, lazy
# islands (Gemini rulings Q1-Q12). One Python telemetry
# derivation feeds the desktop ticker, the phone trust
# strip and the footer, so the three surfaces cannot
# drift (Q11); R12/R19 recompute the equality.
_ticker_text = (
    f'<b>{_EST_COUNT}</b> Established · <b>0</b> Conjectures · '
    f'<b>0</b> Open Problems · Depth <b>{_MEAN_DEPTH:.1f}/6</b> · '
    f'Strength <b>{_MEAN_STRENGTH}/100</b> · Last Lean check: '
    f'<b>{_last_vrf_s}</b>')
_trust_text = (
    f'<b>{_EST_COUNT}</b> proven · <b>0</b> conjectures · '
    f'<b>{_MEAN_DEPTH:.1f}/6</b> evidence · Lean checked')
_trust_detail = (
    f'<p><b>{_EST_COUNT}</b> Established Proven Results · '
    f'<b>0</b> Conjectures · <b>0</b> Open Problems</p>'
    f'<p>Average Evidence Depth: <b>{_MEAN_DEPTH:.1f} of 6 '
    f'layers</b> · Mean Strength: <b>{_MEAN_STRENGTH}/100</b></p>'
    f'<p>Last formal verification: <b>{_last_vrf_s}</b></p>'
    '<p>We do not host conjectures. We do not host open '
    'problems. We do not host results that are ‘almost proven’ '
    'or ‘accepted by experts’. Every node here has a complete, '
    'inspectable evidence trail. Proposed frameworks stay '
    'proposed until they earn the right to glow.</p>')
# v43 (Jake 22 Dec): every section has its own top-level
# place — no More menu hiding anything, phone or desktop.
_nav_items = (
    '<button type="button" class="nav-btn" data-view="universe" '
    'aria-current="page">Archive</button>'
    '<button type="button" class="nav-btn" data-view="explore">Browse</button>'
    '<button type="button" class="nav-btn" data-fullmap-btn>Dependency Graph</button>'
    '<button type="button" class="nav-btn" data-view="journey">Proof Journeys</button>'
    '<button type="button" class="nav-btn" data-action="ask">Ask MATHNET</button>'
    '<button type="button" class="nav-btn" data-view="lean">Verification</button>'
    '<button type="button" class="nav-btn" data-view="lab">Research Lab'
    '<span class="unref-badge">Unrefereed</span></button>'
    '<button type="button" class="nav-btn" data-view="ai">Briefings</button>'
    '<button type="button" class="nav-btn" data-view="facts">SI Facts</button>'
    '<button type="button" class="nav-btn" data-view="bridge">Mathlib Index</button>'
    '<button type="button" class="nav-btn" data-view="learn">Learn</button>'
    '<button type="button" class="nav-btn" data-view="contribute">Submit a proof</button>'
    '<button type="button" class="nav-btn" data-action="reset">'
    'Settings / Reset Prefs</button>')
_u1_chrome = (
    '<header class="top">\n'
    '  <div class="rail"><div class="rail-inner">'
    '<div class="rail-brand"><div>'
    '<h1 class="title">MATHNET</h1>'
    '<p class="subtitle">The Mathematical Intelligence Network</p>'
    '</div></div>'
    '<nav class="rail-nav" aria-label="Main">'
    + _nav_items +
    '</nav>'
    '<button class="search-pill" id="search-pill">'
    '<span class="search-pill-label">Search</span> <kbd>/</kbd></button>'
    '<button class="search-icon-btn" id="search-icon-btn" aria-label="Search">'
    '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" '
    'stroke="currentColor" stroke-width="2" aria-hidden="true">'
    '<circle cx="11" cy="11" r="7"/><line x1="16.5" y1="16.5" x2="21" y2="21"/></svg>'
    '</button>'
    '</div></div>\n'
    '  <div class="ticker" id="ticker"><div class="ticker-inner">'
    f'<span id="ticker-text">{_ticker_text}</span>'
    '<button class="ticker-toggle" id="ticker-toggle" '
    'aria-expanded="true">Hide</button>'
    '</div></div>\n'
    '</header>\n'
    '<nav class="bottom-bar" aria-label="Main">'
    + _nav_items +
    '</nav>\n')
_html_before = html
html = re.sub(r'<header class="top">.*?</nav>',
              lambda _mm: _u1_chrome, html, count=1, flags=re.S)
assert html != _html_before and 'class="rail"' in html, \
    "U1-CHROME: header/nav replacement failed"
assert 'class="tab"' not in html.split('<div class="wrap">')[0], \
    "U1-CHROME: legacy tab buttons remain in chrome"
patch_once(
    '<section class="view active" id="view-universe" '
    'aria-label="Mathematical Universe">\n'
    '    <h2 class="section">Mathematical Universe</h2>',
    '<section class="view active" id="view-universe" '
    'aria-label="Mathematical Universe">\n'
    f'    <p class="tagline">A living map of only what has been '
    f'proven. {_EST_COUNT} records here are established results '
    'with traceable proofs. No conjectures. No open problems. '
    "Nothing dressed up as proved when it isn't.</p>\n"
    '    <button class="trust-strip" id="trust-strip" '
    'aria-expanded="false">' + _trust_text + '</button>\n'
    '    <div class="trust-detail" id="trust-detail" hidden>'
    + _trust_detail + '</div>\n'
    '    <h2 class="section">Mathematical Universe</h2>',
    "U1-TAGLINE-TRUST")
patch_once(
    '<div class="wrap">\n<main>\n',
    '<div class="wrap">\n<main>\n'
    '  <div class="route-notice" id="route-notice" hidden></div>\n',
    "U1-ROUTE-NOTICE")
patch_once(
    '</footer>',
    f'    <p class="footer-build">Build: {_BUILD_MARKER}</p>\n'
    '  </footer>',
    "U1-FOOTER-BUILD")
patch_once("← Back to Explore", "← Back to Archive",
           "U1-BACK-LABEL")

# U1 router: showView mounts lazy views, syncs the new
# chrome, keeps the RSI-21 rain kicks verbatim.
_new_show_view = (
    "var _viewSecs = null, _navBtns = null, _activeSec = null;\n"
    "function syncNav(name){ if (!_navBtns) _navBtns = document.querySelectorAll('.nav-btn[data-view]');\n"
    "  _navBtns.forEach(function(t){ var on = t.getAttribute('data-view') === name;\n"
    "    t[on?'setAttribute':'removeAttribute']('aria-current','page');\n"
    "    t.classList.toggle('nav-on', on); });\n"
    "  document.querySelectorAll('.nav-btn[aria-current]').forEach(function(t){\n"
    "    if (t.scrollIntoView) t.scrollIntoView({block:'nearest',inline:'nearest'}); });\n"
    "}\n"
    "function showView(name,push){\n"
    "  if (name === 'graph' || name === 'map' || name === 'ask') name = 'universe';\n"
    "  if (name === 'browse') name = 'explore'; if (name !== 'detail') mountView(name);\n"
    "  if (!_viewSecs){ _viewSecs = document.querySelectorAll('.view');\n"
    "    _viewSecs.forEach(function(v){ v.classList.remove('active'); }); }\n"
    "  else if (_activeSec) _activeSec.classList.remove('active');\n"
    "  var sec = document.getElementById('view-'+name);\n"
    "  if (sec) sec.classList.add('active'); _activeSec = sec;\n"
    "  syncNav(name); document.title=((sec&&sec.getAttribute('aria-label'))||name)+' - MATHNET';\n"
    "  if (typeof closeMore === 'function') closeMore();\n"
    "  if (name!==\"detail\") setHash('#view=' + (name === 'explore' ? 'browse' : name),push);\n"
    "  if (name === \"universe\" && window.MathnetGraph){ MathnetGraph.scheduleDraw();\n"
    "    if (MathnetGraph.kickAtmo) MathnetGraph.kickAtmo();\n"
    "    requestAnimationFrame(function(){ if (window.MathnetGraph && MathnetGraph.kickAtmo) MathnetGraph.kickAtmo(); }); }\n"
    "  if (name!==\"detail\") { if (backFromDetail) { backFromDetail = false; window.scrollTo({top:detailReturnScroll}); } else { window.scrollTo({top:0}); } }\n"
    "}\n"
    "document.querySelectorAll('.nav-btn[data-view]').forEach(function(t){\n"
    "  t.addEventListener('click',function(){ showView(t.getAttribute('data-view'),1); }); });\n")
_html_before = html
html = re.sub(
    r"function showView\(name\)\{.*?\n\}\n"
    r"document\.querySelectorAll\('\.tab'\)\.forEach\(function\(t\)\{\n"
    r"  t\.addEventListener\('click',function\(\)\{ showView\(t\.getAttribute\('data-view'\)\); \}\);\n"
    r"\}\);\n",
    lambda _mm: _new_show_view, html, count=1, flags=re.S)
assert html != _html_before and "function syncNav" in html, \
    "U1-SHOWVIEW: replacement failed"
patch_once(
    "m = /^#view=(universe|explore|journey|learn|lean|lab|ai|contribute)$/i.exec(h);\n"
    "  if (m) return {view:m[1].toLowerCase(), proof:null};",
    "m = /^#view=(universe|explore|browse|map|ask|graph|journey|learn|lean|lab|ai|facts|bridge|contribute)$/i.exec(h);\n"
    "  if (m) return {view:m[1].toLowerCase(), proof:null};\n"
    "  m = /^#realm=(.+)$/i.exec(h);\n"
    "  if (m){ var realm = m[1];\n"
    "    try { realm = decodeURIComponent(realm); } catch (e) {}\n"
    "    return {view:'explore', proof:null, realm:realm}; }",
    "U1-PARSEHASH")
_new_apply_hash = 'function applyHash(){\n  var r = parseHash(location.hash);\n  if (!r){\n    var wantHash = location.hash;\n    var aid = wantHash ? wantHash.slice(1) : \'\';\n    var showAnchor = function(anchorEl){\n      var owner = anchorEl;\n      while (owner && !(owner.classList &&\n             owner.classList.contains(\'view\')))\n        owner = owner.parentNode;\n      if (owner && !owner.classList.contains(\'active\')){\n        showView(owner.id.replace(/^view-/, \'\'));\n        setHash(wantHash);\n      }\n      anchorEl.scrollIntoView();\n      anchorEl.classList.add(\'flash\');\n      setTimeout(function(){\n        anchorEl.classList.remove(\'flash\'); }, 1800);\n    };\n    var anchorEl = aid ? document.getElementById(aid) : null;\n    if (anchorEl){ showAnchor(anchorEl); return; }\n    if (!aid){ showView(\'universe\'); return; }\n    /* v42 external islands: anchor deep links wait for the\n     * island fetch/mount (done callback), trying the owning\n     * view first, then the remaining secondary views. */\n    var ownerView = anchorOwnerView(aid);\n    /* Activate a view now (boot route invariant + honest\n     * loading state in the owning view while it fetches). */\n    showView(ownerView || \'universe\');\n    if (ownerView) setHash(wantHash);\n    var queue = ownerView ? [ownerView] : SECONDARY_VIEWS.slice();\n    if (ownerView)\n      SECONDARY_VIEWS.forEach(function(v){\n        if (v !== ownerView) queue.push(v); });\n    (function nextAnchor(i){\n      if (i >= queue.length){ showView(\'universe\'); return; }\n      mountView(queue[i], true, function(){\n        var el = document.getElementById(aid);\n        if (el){ showAnchor(el); return; }\n        nextAnchor(i + 1);\n      });\n    })(0);\n    return;\n  }\n  if (r.view === \'detail\'){\n    var pid = resolveProofRef(r.proofRef, PROOFS);\n    if (pid){ hideRouteNotice(); openDetail(pid, \'explore\'); return; }\n    showRouteNotice(\'No proven record matches "\' + r.proofRef +\n      \'". MATHNET only lists results with traceable proofs, so \' +\n      \'an empty result is an honest answer — try a search instead.\');\n    return;\n  }\n  if (r.view === \'map\' || r.view === \'graph\'){\n    hideRouteNotice(); showView(\'universe\');\n    focusGraphStage(); setHash(\'#view=map\'); return;\n  }\n  if (r.view === \'ask\'){\n    hideRouteNotice(); showView(\'universe\');\n    focusAsk(); setHash(\'#view=ask\'); return;\n  }\n  if (r.view === \'explore\' || r.view === \'browse\'){\n    hideRouteNotice(); showView(\'explore\');\n    if (r.realm !== undefined){ applyRealm(r.realm);\n      setHash(\'#realm=\' + encodeURIComponent(r.realm)); }\n    return;\n  }\n  hideRouteNotice();\n  showView(r.view);\n  if (r.item){\n    var itemId = r.item, itemHash = r.hash;\n    var showItem = function(){\n      var el = document.getElementById(itemId);\n      if (el){ el.scrollIntoView(); el.classList.add(\'flash\');\n        setTimeout(function(){ el.classList.remove(\'flash\'); }, 1800);\n        setHash(itemHash); }\n      else {\n        showRouteNotice(\'No record matches "\' + itemId +\n          \'" in this section. Try a search instead.\', true);\n      }\n    };\n    if (typeof completeMount === \'function\')\n      completeMount(r.view, showItem);\n    else showItem();\n  }\n}\n'
_html_before = html
html = re.sub(r"function applyHash\(\)\{.*?\n\}\n"
              r"window\.addEventListener\('hashchange', applyHash\);",
              lambda _mm: _new_apply_hash +
              "window.addEventListener('hashchange', applyHash);",
              html, count=1, flags=re.S)
assert html != _html_before and "anchorOwnerView(aid)" in html, \
    "U1-APPLYHASH: replacement failed"

# U1 wiring moves: eval-time wiring for islanded views
# becomes mounter-scoped functions (Q7). Definitions stay
# at eval; execution moves to first mount.
patch_once(
    "document.querySelectorAll('.term').forEach(function(term){",
    "function wireTermCopy(root){\n"
    "(root || document).querySelectorAll('.term').forEach(function(term){",
    "U1-WIRE-TERM")
patch_once(
    "  head.appendChild(btn);\n});\n/* MATHNET deterministic boot",
    "  head.appendChild(btn);\n});\n}\n/* MATHNET deterministic boot",
    "U1-WIRE-TERM-CLOSE")
patch_once(
    "document.querySelectorAll('[data-copy]').forEach(function(b){",
    "function wireDataCopy(root){\n"
    "(root || document).querySelectorAll('[data-copy]').forEach(function(b){",
    "U1-WIRE-COPY")
patch_once(
    "    if (el) copyText(el.textContent, b);\n  });\n});\n</script>",
    "    if (el) copyText(el.textContent, b);\n  });\n});\n}\n</script>",
    "U1-WIRE-COPY-CLOSE")
patch_once(
    "/* ================= CYCLE 23: LEARN WIRING ================= */\n"
    "document.querySelectorAll('[data-learn-goto]')",
    "/* ================= CYCLE 23: LEARN WIRING ================= */\n"
    "function wireLearn(root){\n"
    "(root || document).querySelectorAll('[data-learn-goto]')",
    "U1-WIRE-LEARN")
patch_once(
    "document.querySelectorAll('[data-learn-view]')",
    "(root || document).querySelectorAll('[data-learn-view]')",
    "U1-WIRE-LEARN-VIEW")
patch_once(
    "document.querySelectorAll('.learn-nav a[href^=\"#learn-\"]')",
    "(root || document).querySelectorAll('.learn-nav a[href^=\"#learn-\"]')",
    "U1-WIRE-LEARN-NAV")
patch_once(
    "  });\n});\n\n/* ================= CYCLE 19 INTEGRATION: LAB FILTERS + COPY ================= */",
    "  });\n});\n}\n\n/* ================= CYCLE 19 INTEGRATION: LAB FILTERS + COPY ================= */",
    "U1-WIRE-LEARN-CLOSE")
patch_once(
    "  document.querySelectorAll('.lab-card').forEach(function(c){",
    "  labCards().forEach(function(c){",
    "U1-LABFILTER-CACHE")
patch_once(
    "    document.querySelectorAll('.lab-card').length + ' preprints';",
    "    labCards().length + ' preprints';",
    "U1-LABFILTER-COUNT")
patch_once(
    "function labFilter(){",
    "var _labCardsCache = null;\n"
    "function labCards(){\n"
    "  if (!_labCardsCache) _labCardsCache = "
    "Array.prototype.slice.call("
    "document.querySelectorAll('.lab-card'));\n"
    "  return _labCardsCache;\n"
    "}\n"
    "function labFilter(){",
    "U1-LABFILTER-DEF")
patch_once(
    "  document.querySelectorAll('.guided-path[data-step-count]')",
    "  (document.getElementById('view-journey') || document)"
    ".querySelectorAll('.guided-path[data-step-count]')",
    "U1-STEPPER-SCOPE")
patch_once(
    "document.getElementById('lab-filter-part').addEventListener('change', labFilter);\n"
    "document.getElementById('lab-filter-lean').addEventListener('change', labFilter);\n",
    "",
    "U1-LAB-LISTENERS-MOVED")
patch_once(
    "document.querySelectorAll('[data-path-goto]').forEach(function(b){b.addEventListener('click',function(){openDetail(b.getAttribute('data-path-goto'),'journey');});});",
    "function wirePathGoto(root){(root || document).querySelectorAll('[data-path-goto]').forEach(function(b){b.addEventListener('click',function(){openDetail(b.getAttribute('data-path-goto'),'journey');});});}",
    "U1-WIRE-PATH")
patch_once(
    "var levelsBox=document.getElementById('levels');\n"
    "levelsBox.innerHTML = LEVELS.map(function(L){",
    "function renderLevels(){\n"
    "var levelsBox=document.getElementById('levels');\n"
    "if(!levelsBox) return;\n"
    "levelsBox.innerHTML = LEVELS.map(function(L){",
    "U1-WIRE-LEVELS")
patch_once(
    "  });\n});\n\n"
    "/* ================= VIEW SWITCHING ================= */",
    "  });\n});\n}\n\n"
    "/* ================= VIEW SWITCHING ================= */",
    "U1-WIRE-LEVELS-CLOSE")
patch_once(
    "document.querySelectorAll('[data-queue-goto]').forEach(function(b){b.addEventListener('click',function(){openDetail(b.getAttribute('data-queue-goto'),'lean');});});",
    "function wireQueueGoto(root){(root || document).querySelectorAll('[data-queue-goto]').forEach(function(b){b.addEventListener('click',function(){openDetail(b.getAttribute('data-queue-goto'),'lean');});});}",
    "U1-WIRE-QUEUE")

# ---- Monograph Phase 2 (v31): Verification + Research Lab
# restyle. Mastheads + model-derived axioms table; content
# otherwise unchanged. Banzai out of formal chrome.
_proof_thm2 = {pr["id"]: pr["theorem_id"] for pr in m["proofs"]}
_formal_by_thm = {}
for _f in m["formal_proofs"]:
    _tid = _proof_thm2.get(_f["proof_id"])
    if _tid and _tid not in _formal_by_thm:
        _formal_by_thm[_tid] = _f
_ax_rows = []
for _t in m["theorems"]:
    _f = _formal_by_thm.get(_t["id"], {})
    _ax = _f.get("axioms_used") or []
    _ax_text = ("standard trio" if _ax == ["propext",
        "Classical.choice", "Quot.sound"] else
        ", ".join(_ax) if _ax else "none (zero-axiom)")
    _decl = _f.get("mathlib_declaration") or "—"
    _ax_rows.append(
        f'<tr><td class="mono-id">{_t["id"]}</td>'
        f'<td>{_esc(_t["title"])}</td>'
        f'<td class="mono-decl">{_esc(_decl)}</td>'
        f'<td>{_esc(_ax_text)}</td></tr>')
_ax_table = (
    '<h3 class="block">Axiom footprint — every Established record</h3>'
    '<p>Model-derived from the formal record: '
    'the exact <code>#print axioms</code> closure for each theorem. '
    'Standard axioms are <code>propext</code>, '
    '<code>Classical.choice</code> and <code>Quot.sound</code>; '
    'anything beyond them is named in full; \'standard trio\' means exactly those three.</p>'
    '<div class="mono-tablewrap"><table class="mono-cat mono-ax">'
    '<thead><tr><th>Record</th><th>Theorem</th>'
    '<th>Lean declaration</th><th>Axioms used</th></tr></thead>'
    '<tbody>' + "".join(_ax_rows) + '</tbody></table></div>')
patch_once('<h3 class="block">What the run checked</h3>',
           _ax_table + '<h3 class="block">What the run checked</h3>',
           "MONO2-AXIOMS-TABLE")
patch_once('<h2 class="section">Lean Verification Centre</h2>',
    '<div class="mono-mast mono-mast-sub"><h2>Verification</h2>'
    '<p class="mono-scope">The Lean Verification Centre: pinned '
    'toolchain, axiom footprints, six-layer evidence standard, '
    'independent replay, and the Submit / Challenge standards.</p>'
    '<div class="mono-ledger"><span>Lean 4.36.0</span>'
    '<span>Mathlib fc4f59e</span>'
    f'<span><b>{_EST_COUNT}</b> Established</span>'
    '<span>Human review: unreviewed unless stated</span></div>'
    # v44 ledger reconciliation, mechanically derived:
    # formal_proofs = local VerifyClassics #print-axioms
    # declarations + community-certified external landmarks.
    f'<p class="ai-legend">Ledger: {len(m["formal_proofs"])} '
    f'formal proofs = {len(_local_formal)} local '
    f'VerifyClassics #print-axioms declarations + '
    f'{len(m["formal_proofs"]) - len(_local_formal)} '
    'community-certified external landmarks (not re-run '
    f'locally). Catalogue ledger regenerated {_last_vrf_s} '
    'from the model. L4 means independent re-checking of '
    'the formal proof. A second literature proof route is '
    'L1 evidence, not L4.</p></div>'
    '<h2 class="section">Lean Verification Centre</h2>',
    "MONO2-VERIFICATION-MAST")
patch_once('<h2 class="section">Research Lab (Unrefereed)</h2>',
    '<div class="mono-mast mono-mast-sub"><h2>Research Lab</h2>'
    '<p class="mono-scope">Author\'s working preprints — '
    'unrefereed, excluded from Established counts. Styled as a '
    'sober preprint archive: checkable, labelled, never dressed '
    'as established results.</p>'
    '<div class="mono-ledger"><span class="mono-badge lab">'
    'Unrefereed</span><span>Excluded from the Established '
    'count</span></div></div>'
    '<h2 class="section">Research Lab (Unrefereed)</h2>',
    "MONO2-LAB-MAST")

# ---- Monograph Phase 3 (v32): Briefings + Learn restyle.
# Mastheads + model/data-derived ledger strips; entry and
# guide content unchanged (R18/R28c still guard it). Banzai
# out of masthead chrome; per-entry Banzai lines are R18
# content and stay. Patched here, before U1 island
# extraction, so both islands carry the mastheads.
_ai_years = [e["year"] for e in _ai]
patch_once(
    '<div class="ai-head"><span class="banzai-avatar" role="img" '
    'aria-label="Banzai, the MATHNET mascot"></span>'
    '<h2 class="section">AI/SI Breakthroughs</h2></div>',
    '<div class="mono-mast mono-mast-sub"><h2>Briefings</h2>'
    '<p class="mono-scope">AI/SI Breakthroughs: documented '
    'milestones in artificial intelligence, each with a primary '
    'source and an independent corroborating source. Historical '
    'record, not proofs — nothing here enters the Established '
    'collection.</p>'
    '<div class="mono-ledger">'
    f'<span><b>{len(_ai)}</b> documented milestones</span>'
    '<span><b>1</b> Physics Bridge essay (separate shelf, '
    'not counted above)</span>'
    f'<span>{min(_ai_years)}–{max(_ai_years)}</span>'
    '<span>Primary + corroborating source per entry</span>'
    '<span>Not proofs</span></div></div>'
    '<h2 class="section">AI/SI Breakthroughs</h2>',
    "MONO3-BRIEFINGS-MAST")
patch_once(
    '<h2 class="block">Learn — The Beginner’s Guide '
    'to MATHNET &amp; Proofs</h2>',
    '<div class="mono-mast mono-mast-sub"><h2>Learn</h2>'
    '<p class="mono-scope">The Beginner’s Guide to MATHNET '
    '&amp; Proofs: how to use the archive, how to read '
    'mathematical statements and symbols, and how to build '
    'proofs yourself.</p>'
    '<div class="mono-ledger">'
    '<span><b>4</b> parts</span>'  # v44 Part 4 physics bridge
    f'<span><b>{len(_lg.GLOSSARY)}</b> glossary entries</span>'
    f'<span><b>{_EST_COUNT}</b> Established theorems linked</span>'
    f'<span><b>{len(m["guided_paths"])}</b> guided paths</span>'
    '</div></div>'
    '<h2 class="block">Learn — The Beginner’s Guide '
    'to MATHNET &amp; Proofs</h2>',
    "MONO3-LEARN-MAST")

# U1 islands: extract each secondary view's inner HTML
# into an inert JSON island; the shipped section stays
# empty until first mount (boot asserts this).
def _u1_class_token_count(fragment, token):
    _n = 0
    for _cm in re.finditer(r'class="([^"]*)"', fragment):
        if token in _cm.group(1).split():
            _n += 1
    return _n


def _u1_extract_section(view_id):
    _m = re.search(r'<section[^>]*id="%s"[^>]*>' % view_id, html)
    assert _m, f"U1-ISLAND: section {view_id} not found"
    _start = _m.end()
    _depth = 1
    _pos = _start
    while _depth > 0:
        _next_open = html.find("<section", _pos)
        _next_close = html.find("</section>", _pos)
        assert _next_close >= 0, \
            f"U1-ISLAND: unclosed section {view_id}"
        if 0 <= _next_open < _next_close:
            _depth += 1
            _pos = _next_open + len("<section")
        else:
            _depth -= 1
            if _depth == 0:
                return _m.group(0), html[_start:_next_close], _next_close
            _pos = _next_close + len("</section>")


_u1_views = [
    ("journey", "view-journey", "data-journey",
     ".guided-path", "guided-path"),
    ("learn", "view-learn", "data-learn",
     '[id^="learn-part"]', None),
    ("lean", "view-lean", "data-lean", ".term", "term"),
    ("lab", "view-lab", "data-preprints",
     ".lab-card", "lab-card"),
    ("ai", "view-ai", "data-ai", ".ai-card", "ai-card"),
    ("contribute", "view-contribute", "data-contribute",
     ".contrib-card", "contrib-card"),
]
_u1_expect = {"explore": {"sel": ".card",
                           "count": len(m["theorems"])}}
_u1_islands = ""
# v42: all six U1 islands externalised to lazy assets
# (shell ceiling 2,450,000B + critical-path 2,150,000B;
# journey/contribute externalised too — needed for crit).
# Asset payload is the same JSON string the inline island carried;
# u1_shell.js fetches it on first mount (async mountView).
_U1_EXTERNAL = {"lab", "ai", "learn", "lean",
                "journey", "contribute"}
for _vname, _vid, _iid, _sel, _tok in _u1_views:
    _open_tag, _inner, _close_at = _u1_extract_section(_vid)
    if _tok is not None:
        _cnt = _u1_class_token_count(_inner, _tok)
    else:
        _cnt = len(re.findall(r'id="learn-part\d+"', _inner))
    assert _cnt > 0, f"U1-ISLAND: {_vname} expect count is 0"
    _u1_expect[_vname] = {"sel": _sel, "count": _cnt}
    _payload = json.dumps(_inner, ensure_ascii=False, separators=(",", ":"))
    if _vname in _U1_EXTERNAL:
        (_HERE / "assets").mkdir(exist_ok=True)
        (_HERE / "assets" / f"island-{_vname}-v45.json").write_text(
            _payload, encoding="utf-8")
    else:
        _payload = re.sub(r"</script", r"<\\/script", _payload, flags=re.I)
        _u1_islands += (
            f'<script type="application/json" id="{_iid}">'
            f'{_payload}</script>\n')
    html = (html[:len(html) - len(html)] + html)
    _m2 = re.search(r'<section[^>]*id="%s"[^>]*>' % _vid, html)
    html = (html[:_m2.end()] +
            html[_m2.end() + len(_inner):])
    assert f'id="{_vid}"' in html
patch_once(
    "</main>",
    _u1_islands + "</main>",
    "U1-ISLANDS")
assert _u1_expect["ai"]["count"] == 26, _u1_expect
assert _u1_expect["lab"]["count"] == 123, _u1_expect
assert _u1_expect["learn"]["count"] == 4, _u1_expect
_u1_expect["phys_bridge"] = {"sel": ".phys-card", "count": 1}
_u1_js = (_HERE / "u1_shell.js").read_text(encoding="utf-8")
_u1_js = _u1_js.replace(
    "__MOUNT_EXPECT_JSON__",
    json.dumps(_u1_expect, ensure_ascii=False, separators=(",", ":")))
assert "__MOUNT_EXPECT_JSON__" not in _u1_js
patch_once(
    "/* MATHNET deterministic boot",
    _u1_js + "\n/* MATHNET deterministic boot",
    "U1-SHELL-JS")
print("U1 MOUNT_EXPECT:", _u1_expect)


# ---- Revamp U2 (v29b): Celestial Observatory
# (converged spec 12 Dec 2026) + Layered Proof Sheet
# support data + Local Constellation support +
# Watch-the-proof slot (Q3 Option A) + Symbol Decoder
# data. Observatory: 42 ESTABLISHED stars in 5
# constellations (explicit partition 18/14/7/6/5,
# R46-checked), altitudes Cosmos -> Constellation
# (depth rows) -> Star Focus (sheet), frosted dock,
# floating Trust Pill, Full Map toggle. Coordinates
# precomputed here (zero boot layout physics).
_u2_css = (_HERE / "u2.css").read_text(encoding="utf-8")
patch_once("</style>", _u2_css + "\n</style>", "U2-CSS")

_OBS_MAP = {
    "Numbers & Primes": ["primes", "sqrt2", "fta",
        "euclid-lemma", "bezout", "fermat", "wilson",
        "crt", "euler", "division-algorithm", "sqrt-p",
        "euler-product", "prime-reciprocals", "bertrand",
        "quadratic-reciprocity", "sum-two-squares",
        "four-squares", "flt-four", "mobius-inversion", "irrationality-of-pi"],
    "Infinity & Change": ["harmonic", "completeness",
        "archimedean", "bolzano-weierstrass", "ivt",
        "rolle", "mvt", "squeeze", "evt",
        "fundamental-theorem-of-calculus", "taylor-remainder",
        "exp-limit", "heine-cantor", "banach-fixed-point", "jensen-inequality",
        "holder-inequality", "minkowski-inequality",
        "youngs-inequality-products", "bayes-theorem",
        "markov-inequality", "chebyshev-inequality",
        "liouville-theorem-complex", "abel-summation", "central-limit-theorem-iid", "strong-law-of-large-numbers", "hahn-banach-normed-extension", "stone-weierstrass-real", "tychonoff-product-compactness", "holomorphic-implies-analytic", "stirling-formula"],
    "Algebra & Patterns": ["sum", "geom-sum", "binomial",
        "am-gm", "rational-root", "pigeonhole",
        "basel-problem", "lagrange-group",
        "fundamental-theorem-of-algebra", "cayley-hamilton",
        "rank-nullity", "bernoulli-inequality", "euler-criterion",
        "spectral-theorem-hermitian", "halls-marriage-theorem",
        "inclusion-exclusion", "handshaking-lemma",
        "gauss-lemma-primitive-product",
        "determinant-multiplicativity", "de-moivre-theorem",
        "eisenstein-criterion", "vieta-formulas",
        "orbit-stabilizer", "burnside-lemma",
        "sylow-first-existence", "abel-ruffini-criterion-one-direction", "galois-correspondence"],
    "Frontiers": ["riemann-hypothesis",
        "fermat-last-theorem", "poincare-conjecture-3d",
        "prime-number-theorem", "dirichlet-theorem",
        "chebyshev-bounds", "weil-conjectures", "halting-problem-undecidability"],
    "Space & Geometry": ["pythagoras", "angle-sum",
        "cauchy-schwarz", "cantor", "well-ordering",
        "schroeder-bernstein", "thales-theorem", "british-flag", "ceva", "heron", "ptolemy",
        "bessel-inequality", "law-of-cosines", "minkowski-convex-body"],
}
_obs_flat = [x for v in _OBS_MAP.values() for x in v]
assert sorted(_obs_flat) == sorted(
    t["legacy_id"] for t in m["theorems"]), \
    "OBS-PARTITION: mapping is not a partition of 99"
assert [len(v) for v in _OBS_MAP.values()] == \
    [20, 30, 27, 8, 14], "OBS-PARTITION: sizes != 20/30/27/8/14"
_by_legacy = {t["legacy_id"]: t for t in m["theorems"]}
# foundational reach = descendant cone size (theorems)
_dep_obs = {}
for _e in m["dependencies"]:
    _dep_obs.setdefault(_e["to_id"], []).append(_e["from_id"])
_thm_ids_obs = {t["id"] for t in m["theorems"]}
def _reach_obs(tid):
    seen, fr = {tid}, [tid]
    while fr:
        nxt = []
        for c in fr:
            for nb in _dep_obs.get(c, []):
                if nb not in seen:
                    seen.add(nb); nxt.append(nb)
        fr = nxt
    return len([x for x in seen - {tid} if x in _thm_ids_obs])
# depth (longest prerequisite chain, theorems only)
_pre_obs = {}
for _e in m["dependencies"]:
    if _e["from_id"] in _thm_ids_obs and \
            _e["to_id"] in _thm_ids_obs:
        _pre_obs.setdefault(_e["from_id"], []).append(
            _e["to_id"])
_depth_obs = {}
def _depth_of(tid, seen=frozenset()):
    if tid in _depth_obs:
        return _depth_obs[tid]
    pre = [x for x in _pre_obs.get(tid, []) if x not in seen]
    d = 1 if not pre else 1 + max(
        _depth_of(x, seen | {tid}) for x in pre)
    _depth_obs[tid] = d
    return d
for _t in m["theorems"]:
    _depth_of(_t["id"])
import math as _math
_centers = [(0.24, 0.30), (0.72, 0.26), (0.30, 0.68),
            (0.76, 0.66), (0.52, 0.46)]
# Landmark (amber) rule — Gemini addendum 12 Dec:
# ESTABLISHED + (reach_norm >= 0.60 OR community-certified
# signature), plus each constellation's max-reach pillar
# if it would otherwise have none. Guard-locked 3-9.
_signature = {"riemann-hypothesis", "fermat-last-theorem",
              "poincare-conjecture-3d"}
_all_ids = [i for _ids in _OBS_MAP.values() for i in _ids]
_reach_all = {i: _reach_obs(_by_legacy[i]["id"])
              for i in _all_ids}
_max_reach = max(_reach_all.values()) or 1
_landmarks = {i for i in _all_ids
              if _reach_all[i] / _max_reach >= 0.60
              or i in _signature}
for _cname, _ids in _OBS_MAP.items():
    if not any(i in _landmarks for i in _ids):
        _landmarks.add(max(_ids, key=lambda i: _reach_all[i]))
assert 3 <= len(_landmarks) <= 9, \
    f"OBS-LANDMARK cardinality {len(_landmarks)}"
# Filaments: real dependency edges, both ends ESTABLISHED
# stars (no decorative arcs).
_mn2legacy = {t["id"]: t["legacy_id"]
              for t in m["theorems"]}
_edges = []
for _e in m["dependencies"]:
    _a = _mn2legacy.get(_e["to_id"])
    _b = _mn2legacy.get(_e["from_id"])
    if _a in _all_ids and _b in _all_ids:
        _edges.append([_all_ids.index(_a),
                       _all_ids.index(_b)])
_edges = sorted({tuple(e) for e in _edges})
_edges = [list(e) for e in _edges]
_stars = []
_cons = []
for _ci, (_cname, _ids) in enumerate(_OBS_MAP.items()):
    _cx, _cy = _centers[_ci]
    _cons.append({"n": _cname, "x": round(_cx, 3),
                  "y": round(_cy - 0.16, 3)})
    _by_depth = {}
    for _lid in _ids:
        _by_depth.setdefault(
            _depth_obs[_by_legacy[_lid]["id"]],
            []).append(_lid)
    _maxd = max(_by_depth)
    for _k, _lid in enumerate(_ids):
        _t = _by_legacy[_lid]
        _ang = _k * 2.399963
        _rad = 0.035 + 0.016 * _math.sqrt(_k)
        _x = min(0.97, max(0.03, _cx + _rad * _math.cos(_ang) * 1.6))
        _y = min(0.94, max(0.06, _cy + _rad * _math.sin(_ang)))
        _d = _depth_obs[_t["id"]]
        _row = _by_depth[_d]
        _rx = 0.08 + 0.84 * (_row.index(_lid) + 0.5) / len(_row)
        _ry = 0.88 - 0.76 * (_d - 1) / max(1, _maxd - 1) \
            if _maxd > 1 else 0.5
        _reach = _reach_obs(_t["id"])
        _stars.append({
            "id": _lid, "c": _ci,
            "t": _t["title"].split(" — ")[0][:26],
            "x": round(_x, 3), "y": round(_y, 3),
            "rx": round(_rx, 3), "ry": round(_ry, 3),
            "r": round(2.4 + 0.55 * _math.sqrt(_reach), 2),
            "g": "challenge" if _STATS[_t["id"]]["gate"] ==
                 "UNDER_CHALLENGE" else "cyan",
            "lm": 1 if _lid in _landmarks else 0,
            "reach": _reach, "d": _d})
# Landmark label spread: fixed anchors so Altitude-0
# labels never overlap at phone width (R44 model).
_LM_POS = {
    "riemann-hypothesis": (0.62, 0.52),
    "fermat-last-theorem": (0.88, 0.50),
    "poincare-conjecture-3d": (0.64, 0.80),
    "prime-number-theorem": (0.90, 0.78),
    "dirichlet-theorem": (0.76, 0.64),
    "basel-problem": (0.16, 0.80),
    "well-ordering": (0.52, 0.34),
    "division-algorithm": (0.12, 0.18),
    "bezout": (0.34, 0.20),
    "euclid-lemma": (0.24, 0.42),
    "completeness": (0.72, 0.14),
    "geom-sum": (0.18, 0.62)}
for _s in _stars:
    if _s["id"] in _LM_POS:
        _s["x"], _s["y"] = _LM_POS[_s["id"]]
assert all(_STATS[_by_legacy[s["id"]]["id"]]["gate"] ==
           "ESTABLISHED" for s in _stars), \
    "OBS-GLOW: non-ESTABLISHED star (R45)"
_bg = [[round(((i * 37) % 97) / 97, 3),
        round(((i * 53) % 89) / 89, 3)] for i in range(60)]
# Compact island: stars as arrays
# [id,c,x,y,rx,ry,r,g,lm,d,reach]; titles resolve from
# PROOFS at runtime (critical-path budget).
_obs_island = (
    '<script type="application/json" id="data-obs">'
    + json.dumps({
        "s": [[s["id"], s["c"], s["x"], s["y"], s["rx"],
               s["ry"], s["r"], s["g"], s["lm"], s["d"],
               s["reach"]] for s in _stars],
        "c": [[c["n"], c["x"], c["y"]] for c in _cons],
        "e": _edges},
        ensure_ascii=False,
        separators=(",", ":"))
    + "</script>\n")
# Proof of the day: deterministic by UTC date.
import datetime as _dt
_doy = _dt.datetime.now(_dt.timezone.utc).timetuple().tm_yday
_sorted_ids = sorted(_by_legacy)
_potd = _sorted_ids[_doy % len(_sorted_ids)]
_potd_t = _by_legacy[_potd]
_chips = "".join(
    f'<button class="obs-chip" data-obs-chip="{_ci}" '
    f'aria-pressed="false">{_esc(_cn)} '
    f'<span>{len(_ids)}</span></button>'
    for _ci, (_cn, _ids) in enumerate(_OBS_MAP.items()))
_pills = (
    f'<button class="obs-pill" data-obs-proof="{_potd}">'
    f'Proof of the day: '
    f'{_esc(_potd_t["title"].split(" — ")[0])}</button>'
    '<button class="obs-pill" data-obs-proof="sqrt2">'
    'Start here: √2 is irrational</button>'
    '<button class="obs-pill" id="obs-pill-knockout">'
    'Knock out Bézout — what falls?</button>'
    '<button class="obs-pill" data-obs-proof="riemann-hypothesis">'
    'The biggest landmark: Riemann</button>')
# ---- Monograph Phase 1 (v30): Archive catalogue ----
# Observatory retired as front door (Jake 13 Dec 19:17).
# Catalogue rows are server-rendered from the model;
# counters model-derived; graph remains below as the
# subordinate Dependency Graph.
_mono_css = (_HERE / "mono.css").read_text(encoding="utf-8")
patch_once("</style>", _mono_css + "\n</style>", "MONO-CSS")
# Sealed Archive + Obsidian Plates (25 Dec 2026, Gemini hybrid):
# final presentation layer, screen-only, after mono.css.
_sealed_css = (_HERE / "sealed.css").read_text(encoding="utf-8")
patch_once("</style>", _sealed_css + "\n</style>", "SEALED-CSS")
html = re.sub(r'<meta name="theme-color" content="#[0-9A-Fa-f]+">', '<meta name="theme-color" content="#F4EFE6">', html, count=1)
_proof_thm = {pr["id"]: pr["theorem_id"] for pr in m["proofs"]}
_formal_by_thm = {}
for _f in m["formal_proofs"]:
    _tid = _proof_thm.get(_f["proof_id"])
    if _tid and _tid not in _formal_by_thm:
        _formal_by_thm[_tid] = _f
_community = {"riemann-hypothesis", "fermat-last-theorem",
              "poincare-conjecture-3d", "weil-conjectures"}
_rows = []
for _t in m["theorems"]:
    _st = _STATS[_t["id"]]
    _basis = ("community" if _t["legacy_id"] in _community
              else "local")
    _blabel = ("Community certified" if _basis == "community"
               else "Local Lean verified")
    _decl = _formal_by_thm.get(_t["id"], {}).get(
        "mathlib_declaration", "")
    _stmt = _t["informal_statement"].split(". ")[0]
    if len(_stmt) > 140:
        _stmt = _stmt[:137].rsplit(" ", 1)[0] + "…"
    _search = _esc((_t["id"] + " " + _t["title"] + " " +
                    _t["field"] + " " + _decl).lower())
    _rows.append(
        f'<tr data-cat-row data-id="{_t["id"]}" '
        f'data-legacy="{_t["legacy_id"]}" '
        f'data-field="{_esc(_t["field"])}" '
        f'data-basis="{_basis}" '
        f'data-strength="{_st["strength"]}" '
        f'data-depth="{_st["depth"]}" '
        f'data-search="{_search}">'
        f'<td class="mono-id">{_t["id"]}</td>'
        f'<td><button class="mono-title" data-cat-open>'
        f'{_esc(_t["title"])}</button>'
        f'<div class="mono-stmt">{_esc(_stmt)}</div></td>'
        f'<td>{_esc(_t["field"])}</td>'
        f'<td class="mono-basis"><span class="mono-badge '
        f'{_basis}">{_blabel}</span>'
        f'<div class="mono-decl">{_esc(_decl)}</div></td>'
        f'<td class="mono-ev">{_st["depth"]}/6 · '
        f'{_st["strength"]}/100</td></tr>')
_fields = sorted({t["field"] for t in m["theorems"]})
_field_opts = "".join(
    f'<option value="{_esc(f)}">{_esc(f)}</option>'
    for f in _fields)
_obs_html = (
    '<div class="mono-mast"><h2>Archive of Established '
    'Theorems</h2>'
    '<p class="mono-scope">A verified archive of '
    'machine-checked mathematical theorems.</p>'
    '<p class="mono-manifesto">We do not host conjectures. '
    'We do not host open problems. Every record here has a '
    'complete, inspectable evidence trail.</p>'
    '<div class="mono-ledger">'
    f'<span><b>{_EST_COUNT}</b> Established</span>'
    '<span><b>0</b> Conjectures</span>'
    '<span>Lean 4.36.0 · Mathlib fc4f59e</span>'
    f'<span>Mean depth <b>{_MEAN_DEPTH:.1f}/6</b></span>'
    f'<span>Mean strength <b>{_MEAN_STRENGTH}/100</b></span>'
    f'<span>Last formal check <b>{_last_vrf_s}</b></span></div></div>'
    '<div class="mono-facets">'
    '<label>Search<input type="search" id="cat-q" autocomplete=off autocapitalize=none spellcheck=false inputmode=search enterkeyhint=search '
    'placeholder="Theorem, ID, Lean decl."></label>'
    '<label>Field<select id="cat-field">'
    '<option value="">All fields</option>' + _field_opts +
    '</select></label>'
    '<label>Formal basis<select id="cat-basis">'
    '<option value="">All bases</option>'
    '<option value="local">Local Lean verified</option>'
    '<option value="community">Community certified</option>'
    '</select></label>'
    '<label>Sort<select id="cat-sort">'
    '<option value="id">Record ID</option>'
    '<option value="field">Field</option>'
    '<option value="depth">Evidence depth</option>'
    '<option value="strength">Evidence strength</option>'
    '</select></label>'
    '<span class="mono-count" id="cat-count" aria-live="polite"></span></div>'
    '<p class="ai-legend"><strong>Formal basis:</strong> Local Lean verified = checked in MATHNET\'s own Lean run. Community certified = community formal proof, certified by its project; not re-run locally.</p>'
    '<table class="mono-cat"><thead><tr><th>Record</th>'
    '<th>Theorem</th><th>Field</th><th>Formal basis</th>'
    '<th>Evidence</th></tr></thead>'
    '<tbody id="cat-body">' + "".join(_rows) +
    '</tbody></table>'
    '<div class="mono-strip"><h3>Watch &amp; Read</h3>'
    '<div class="mono-cards">'
    '<div class="mono-card"><h4>Proof videos</h4>'
    '<p>Short proof explainers on YouTube. Every video '
    'points back to the record here — inspect the Lean '
    'declaration, axioms and sources yourself.</p>'
    '<a href="https://www.youtube.com/@JHER90" '
    'target="_blank" rel="noopener">@JHER90 on YouTube</a></div>'
    '<div class="mono-card"><h4>Proof threads</h4>'
    '<p>Readable worked proofs on X, mirrored with the '
    'videos and grounded in these records.</p>'
    '<a href="https://x.com/SI1ngularity" target="_blank" '
    'rel="noopener">@SI1ngularity on X</a></div>'
    '<div class="mono-card"><h4>Guided reading paths</h4>'
    '<p>Road to √2 · Peano to the Fundamental Theorem of '
    'Arithmetic · Building the Real Numbers.</p>'
    '<button data-view="journey">Open reading paths</button>'
    '</div></div></div>')
patch_once(
    '<h2 class="section">Mathematical Universe</h2>\n'
    '    <p class="section-sub">Each glowing cyan node is an '
    'established proven result. The smaller silver nodes are '
    'the ideas each result rests on. Every line is labelled '
    'with what the connection actually means — nothing here '
    'is decorative. Drag to move around, use the buttons to '
    'zoom, and tap a node to inspect it.</p>',
    _obs_html +
    '<h3 class="block fullmap-head">Dependency Graph — '
    'analytical view</h3>'
    '<p>The recorded dependency web '
    'between established results. A structural tool, '
    'subordinate to the catalogue above.</p>',
    "MONO-ARCHIVE")
_figures = json.loads(
    (_HERE / "figures.json").read_text(encoding="utf-8"))
for _fig in _figures:
    assert _fig["theorem_legacy_id"] in _by_legacy, \
        "MONO-FIGURE: unknown theorem"
    assert _fig["caption"].startswith("Figure 1."), \
        "MONO-FIGURE: caption must start Figure 1."
    assert _fig["alt_text"].strip(), "MONO-FIGURE: alt missing"
    assert _fig["provenance_type"] in (
        "deterministic-svg", "illustrative"), \
        "MONO-FIGURE: bad provenance_type"
    assert _fig["verified_by"].strip(), \
        "MONO-FIGURE: verified_by missing"
    if _fig["provenance_type"] == "deterministic-svg":
        assert "<svg" in _fig["svg"] and "data:image" not in \
            _fig["svg"], "MONO-FIGURE: exact figure must be SVG"

_mono_js = (_HERE / "mono.js").read_text(encoding="utf-8")
# v42: FIGURES registry externalised to a lazy asset
# (critical-path ceiling); mono.js fetches it on first
# detail open and fills figure slots async.
(_HERE / "assets" / "figures-v45.json").write_text(
    json.dumps(_figures, ensure_ascii=False,
               separators=(",", ":")), encoding="utf-8")
patch_once(
    "/* MATHNET deterministic boot",
    "var FIGURES = [];\n"
    "var FIGURES_ASSET = \"assets/figures-v45.json\";\n"
    + _mono_js +
    "\n/* MATHNET deterministic boot",
    "MONO-JS")
print("Monograph catalogue rows:", len(_rows),
      "figures:", len(_figures))


# v43: Dependency Graph is a top-level nav item (above).
assert 'more-item' not in html and 'more-btn' not in html, \
    "V43-NAV: a More menu survived — every section owns its place"
assert html.count('data-view="facts">SI Facts</button>') == 2, \
    "V43-NAV: SI Facts must be top-level on desktop AND phone"

# Symbol Decoder data: glossary entries whose key (or
# also_covers) actually occurs in proof text.
import learn_guide as _lg
# Decoder scope (measured, G20a): only symbols occurring
# in L1-L3 level bodies/why notes (the only text
# decoderWrap touches), meaning = the glossary entry's
# first sentence verbatim (full entry lives in Learn).
_decoder_text = " ".join(
    st.get("body", "") + " " + st.get("why", "")
    for t in m["theorems"]
    for lv in t["levels"].values() for st in lv.get("steps", []))
_decoder = {}
for _g in _lg.GLOSSARY:
    for _k in [_g["key"]] + list(_g["also_covers"]):
        if _k and _k in _decoder_text:
            _first = _g["meaning"].split(". ")[0].strip()
            if not _first.endswith("."):
                _first += "."
            _decoder[_k] = [_g["name"], _g["read_aloud"], _first]
assert len(_decoder) >= 40, \
    f"U2-DECODER: only {len(_decoder)} occurring symbols"
_decoder_js = ("var GLOSSARY_DECODER = " +
               json.dumps(_decoder, ensure_ascii=False,
                          separators=(",", ":")) + ";\n")

# Watch-the-proof registry (Q3 Option A): build-time
# R42a lock — every entry must already satisfy approval
# + transcript + poster + live-URL locks or the build
# fails loudly. Ships empty: hosting not authorised.
_videos = json.loads(
    (_HERE / "proof-videos.json").read_text(encoding="utf-8"))
assert isinstance(_videos, list), "U2-VIDEOS: registry must be a list"
for _v in _videos:
    assert _v.get("jake_approved") is True, \
        "U2-VIDEOS: entry without jake_approved===true"
    assert re.match(r"\d{4}-\d{2}-\d{2}T",
                    _v.get("approved_at_utc", "")), \
        "U2-VIDEOS: entry without ISO approved_at_utc"
    assert (_v.get("transcript") or "").strip(), \
        "U2-VIDEOS: entry without verbatim transcript (R42f)"
    assert (_v.get("poster") or "").startswith("data:image/"), \
        "U2-VIDEOS: entry without real poster (R42d)"
    assert (_v.get("youtube_url") or "").startswith("https://"), \
        "U2-VIDEOS: entry without live URL (no-dead-button)"
    assert _v.get("theorem_id") in {t["id"] for t in m["theorems"]} \
        or _v.get("legacy_id") in _by_legacy, \
        "U2-VIDEOS: entry names no record"
_videos_island = (
    '<script type="application/json" id="data-videos">'
    + re.sub(r"</script", r"<\\/script",
             json.dumps(_videos, ensure_ascii=False,
                        separators=(",", ":")), flags=re.I)
    + "</script>\n")
patch_once("</main>", _videos_island + "</main>", "U2-VIDEOS-ISLAND")

_u2_js = (_HERE / "u2_shell.js").read_text(encoding="utf-8")
patch_once(
    "/* MATHNET deterministic boot",
    _decoder_js + _u2_js + "\n/* MATHNET deterministic boot",
    "U2-SHELL-JS")
# Sealed Instrument Plates JS (v45 Gemini mandatory):
# plate chrome/modal, Lab search toggle, mobile 1-hop graph.
_sealed_plates_js = (_HERE / "sealed_plates.js").read_text(
    encoding="utf-8")
patch_once(
    "/* MATHNET deterministic boot",
    _sealed_plates_js + "\n/* MATHNET deterministic boot",
    "SEALED-PLATES-JS")
print("U2 decoder symbols:", len(_decoder),
      "videos:", len(_videos))

open(_HERE / (OUT + ".tmp"), "w").write(html)
print(f"WROTE {OUT}.tmp ({len(html.encode('utf-8'))} bytes; {len(html)} chars)")
if os.environ.get("MATHNET_SKIP_SUITE") == "1":
    # Byte-only rebuild for freshness comparison and
    # perf A/B attribution: tmp stays on disk, the
    # committed output is untouched, no suite runs.
    print("SKIP-SUITE: tmp left for byte comparison")
    sys.exit(0)
print("Checks:")
print("  MN ids present:", sum(1 for t in m['theorems'] if t['id'] in html), f"/ {len(m['theorems'])}")
print("  theorem->theorem edge present:", '"from":"sqrt2","to":"pythagoras"' in html)
_banned = {p: len(re.findall(p, html, re.I)) for p in
           (r"\bNQE\b", r"Theorem\s+8\.7\b", r"Jensen\s+stability",
            r"Theorem\s+8(?!\.\d|\d)", r"Nonlinear\s+Quantum\s+Extensions",
            r"\bThm\.?\s*8\.7\b")}
print("  quarantine regex counts (must be 0):", _banned)
print("  back-nav fix present:", "detailOrigin" in html and "Back to Graph" in html)
print("  detailOrigin occurrences:", html.count("detailOrigin"))

# ---- 13. Generated-HTML test suite (MN-BL-02, Cycle 4) ----
# A generator regression in the HTML users actually see must fail the
# build, not ship silently. Run test_prototype.py on the just-written
# TEMP output; only on PASS is it moved into place as the shipped
# output. A failure leaves the previous shipped output untouched and
# removes the broken temp file — a broken build never sits on disk
# as if shipped. (CI / pre-commit wiring is a future item, MN-BL-13,
# not claimed done.)
import subprocess as _subprocess
# Cycle 12: run the suite from this file's directory, so the
# generator works from ANY working directory (CI runs it from the
# repo root, where a bare "test_prototype.py" would not resolve).
_suite = _subprocess.run([sys.executable, "test_prototype.py", OUT + ".tmp"],
                         capture_output=True, text=True, cwd=str(_HERE))
print(_suite.stdout, end="")
if _suite.returncode != 0:
    print(_suite.stderr, end="", file=sys.stderr)
    try:
        os.remove(_HERE / (OUT + ".tmp"))
    except OSError:
        pass
    print("GENERATOR FAIL: generated-HTML test suite (MN-BL-02) failed — broken output NOT shipped; previous output untouched.")
    sys.exit(1)
os.replace(_HERE / (OUT + ".tmp"), _HERE / OUT)
print(f"SHIPPED {OUT}")
print("Generated-HTML test suite (MN-BL-02) PASS on generated output.")
