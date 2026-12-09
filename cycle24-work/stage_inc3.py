#!/usr/bin/env python3
"""MATHNET Cycle 24 Increment 3 — Batch A six admissions (34 -> 40).

Stages MN-THM-000035..000040 (FTC, Euler product, Basel,
Sigma 1/p divergence, Chebyshev bounds, Bertrand) from the
v25 model (chain 427), following cycle24-work/batch-a-prep.md
exactly: prep order, declarations verified at Mathlib pin
fc4f59e, honesty notes verbatim (Basel n=0 junk value, FTC
Gregory-1668 credit, Chebyshev weaker constants + Erdos 1932
attribution, Bertrand depends_on Chebyshev traced through
primorial_le_four_pow, Sigma 1/p FTA edge traced through
Erdos's counting proof, Euler product Re s > 1).

Two phases, ONE chain regeneration afterwards:
  phase 1 (default): all records except verification-run
    mints; FML verification_logs empty, proof dim3/ai notes
    carry the planned VRF ids; environment pin set to the
    current VerifyClassics.lean SHA so the pipeline's model
    cross-checks can pass.
  --phase2: after the pipeline PASS run, mint one VRF per
    new FML from lean-test/runs/latest.json and fill the
    FML verification_logs + run-specific note text.

Then: python3 model/regenerate_chain.py --previous-model
cycle24-work/base-model-cycle24inc2.json (ONE regeneration).
"""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model" / "mathnet-model-v1.json"
DATE = "2026-12-07"
MATHLIB_REV = "fc4f59e577feb1a4956671bc04ac18aaaf8cd842"
STD3 = ["propext", "Classical.choice", "Quot.sound"]


def rev(reason):
    return [{"version": 1, "date": DATE, "by": "MN-AGT-000001",
             "reason": reason, "changes": "Created."}]


def load():
    return json.loads(MODEL.read_text(encoding="utf-8"))


def save(m):
    MODEL.write_text(json.dumps(m, ensure_ascii=False, indent=1)
                     + "\n", encoding="utf-8")


def by_id(items, rid):
    return next(x for x in items if x["id"] == rid)


# ----------------------------------------------------------------------
# Contributors (MN-CON-000047..000053)
# ----------------------------------------------------------------------

CONTRIBUTORS = [
    ("MN-CON-000047", "James Gregory", "17th century",
     "https://en.wikipedia.org/wiki/James_Gregory_(mathematician)",
     "Cycle 24 Increment 3: admitted with the Fundamental "
     "Theorem of Calculus (MN-THM-000035) — first published "
     "proof, Geometriae Pars Universalis, 1668."),
    ("MN-CON-000048", "Isaac Barrow", "17th century",
     "https://en.wikipedia.org/wiki/Isaac_Barrow",
     "Cycle 24 Increment 3: admitted with the Fundamental "
     "Theorem of Calculus (MN-THM-000035) — geometric inverse "
     "relationship of tangents and areas, Lectiones "
     "Geometricae, 1670."),
    ("MN-CON-000049", "Isaac Newton", "17th–18th century",
     "https://en.wikipedia.org/wiki/Isaac_Newton",
     "Cycle 24 Increment 3: admitted with the Fundamental "
     "Theorem of Calculus (MN-THM-000035) — fluxional "
     "formulation, 1670s."),
    ("MN-CON-000050", "Gottfried Wilhelm Leibniz",
     "17th–18th century",
     "https://en.wikipedia.org/wiki/Gottfried_Wilhelm_Leibniz",
     "Cycle 24 Increment 3: admitted with the Fundamental "
     "Theorem of Calculus (MN-THM-000035) — differential "
     "calculus formulation, published 1684."),
    ("MN-CON-000051", "Joseph Bertrand", "19th century",
     "https://en.wikipedia.org/wiki/Joseph_Bertrand",
     "Cycle 24 Increment 3: admitted with Bertrand's "
     "Postulate (MN-THM-000040) — conjectured 1845, verified "
     "to 3,000,000."),
    ("MN-CON-000052", "Pafnuty Chebyshev", "19th century",
     "https://en.wikipedia.org/wiki/Pafnuty_Chebyshev",
     "Cycle 24 Increment 3: admitted with the Chebyshev "
     "Bounds (MN-THM-000039) and Bertrand's Postulate "
     "(MN-THM-000040) — memoir 1850, published 1852."),
    ("MN-CON-000053", "Paul Erdős", "20th century",
     "https://en.wikipedia.org/wiki/Paul_Erd%C5%91s",
     "Cycle 24 Increment 3: admitted with the Divergence of "
     "Σ 1/p (MN-THM-000038), the Chebyshev Bounds "
     "(MN-THM-000039, θ ≤ (log 4)·x, 1932) and Bertrand's "
     "Postulate (MN-THM-000040, elementary proof, 1932)."),
]


def add_contributors(m):
    for cid, name, affil, url, reason in CONTRIBUTORS:
        m["contributors"].append({
            "id": cid, "name": name, "role": ["author"],
            "affiliation": affil, "source_url": url,
            "revision_history": rev(reason)})


# ----------------------------------------------------------------------
# Sources (MN-SRC-000102..000113): two per theorem, distinct parties
# ----------------------------------------------------------------------

def src(sid, stype, title, authors, pubref, url, date, party,
        supports, note, reason, verified):
    return {
        "id": sid, "type": "other", "title": title,
        "authors": authors, "publication_reference": pubref,
        "source_url": url, "date": date, "peer_reviewed": "no",
        "source_party": party,
        "verified_live": verified,
        "supports_theorems": supports, "source_type": stype,
        "note": note, "revision_history": rev(reason)}


V = ("2026-12-07 (Cycle 24 Increment 3: source identified and "
     "content-checked in cycle24-work/batch-a-prep.md; the "
     "Mathlib declaration it supports was verified live at "
     "pin fc4f59e — grep of the pinned source + doc-gen4 page)")

SOURCES = [
    src("MN-SRC-000102", "wiki",
        "Wikipedia — Fundamental theorem of calculus",
        ["unknown"],
        "Wikipedia, 'Fundamental theorem of calculus' — both "
        "parts stated; history (Gregory 1668 first published "
        "proof; Barrow 1670; Newton–Leibniz); squeeze proof "
        "of Part 1 and the constant-difference proof of Part 2",
        "https://en.wikipedia.org/wiki/Fundamental_theorem_of_calculus",
        "unknown", "Wikipedia community", ["MN-THM-000035"],
        "Encyclopedia exposition with references, not "
        "peer-reviewed; used for the statement, the "
        "Gregory/Barrow/Newton/Leibniz credit history and "
        "both classical proof routes.",
        "Cycle 24 Increment 3: admitted with the Fundamental "
        "Theorem of Calculus (MN-THM-000035).", V),
    src("MN-SRC-000103", "lecture_notes",
        "White (Kent State) — FTC lecture slides",
        ["unknown"],
        "P. White, Kent State University, Calculus lecture "
        "53 slides — Part 1 by the squeeze definition of the "
        "derivative; Part 2 via 'two antiderivatives differ "
        "by a constant' (Mean Value Theorem)",
        "https://www.math.kent.edu/~white/12002-web/lecture53-slides.pdf",
        "unknown", "Kent State University", ["MN-THM-000035"],
        "University course slides, not peer-reviewed; the "
        "recorded main route's textbook source.",
        "Cycle 24 Increment 3: admitted with the Fundamental "
        "Theorem of Calculus (MN-THM-000035).", V),
    src("MN-SRC-000104", "wiki",
        "Wikipedia — Proof of the Euler product formula for "
        "the Riemann zeta function",
        ["unknown"],
        "Wikipedia, 'Proof of the Euler product formula for "
        "the Riemann zeta function' — geometric-series "
        "expansion + unique factorisation for Re s > 1; "
        "Euler's sieve-removal argument",
        "https://en.wikipedia.org/wiki/Proof_of_the_Euler_product_formula_for_the_Riemann_zeta_function",
        "unknown", "Wikipedia community", ["MN-THM-000036"],
        "Encyclopedia exposition with references, not "
        "peer-reviewed; used for the statement, the Re s > 1 "
        "boundary and both proof routes.",
        "Cycle 24 Increment 3: admitted with Euler's Product "
        "Formula (MN-THM-000036).", V),
    src("MN-SRC-000105", "lecture_notes",
        "Hughes (Manchester) — LMS notes on the Euler product",
        ["unknown"],
        "University of Manchester LMS lecture notes — Euler "
        "product via finite products over p ≤ N, N-smooth "
        "expansion, absolute-convergence tail bound",
        "https://personal.maths.manchester.ac.uk/jm/wiki/uploads/LMS/Hughes-lectures.pdf",
        "unknown", "University of Manchester",
        ["MN-THM-000036"],
        "University lecture notes, not peer-reviewed; the "
        "recorded main route's textbook source (finite "
        "product + tail bound).",
        "Cycle 24 Increment 3: admitted with Euler's Product "
        "Formula (MN-THM-000036).", V),
    src("MN-SRC-000106", "wiki",
        "Wikipedia — Basel problem",
        ["unknown"],
        "Wikipedia, 'Basel problem' — Mengoli 1644; Euler's "
        "1734 sine-product solution; the factorisation gap "
        "and its Weierstrass completion; Fourier-series "
        "proofs",
        "https://en.wikipedia.org/wiki/Basel_problem",
        "unknown", "Wikipedia community", ["MN-THM-000037"],
        "Encyclopedia exposition with references, not "
        "peer-reviewed; used for the statement, the "
        "Mengoli/Euler history, Euler's argument and its "
        "gap.",
        "Cycle 24 Increment 3: admitted with the Basel "
        "Problem (MN-THM-000037).", V),
    src("MN-SRC-000107", "preprint",
        "Hassler–Hosseinkouchack — elementary proofs of the "
        "Basel problem (arXiv:2103.13249)",
        ["unknown"],
        "arXiv:2103.13249 — modern elementary treatments of "
        "Σ 1/n² = π²/6, including the Fourier/Bernoulli "
        "route Mathlib formalises (hasSum_zeta_nat)",
        "https://arxiv.org/abs/2103.13249",
        "2021", "Hassler–Hosseinkouchack (arXiv)",
        ["MN-THM-000037"],
        "Preprint, not peer-reviewed (recorded as such; no "
        "peer-reviewed-publication claim is made); used for "
        "the independent Fourier route's modern exposition.",
        "Cycle 24 Increment 3: admitted with the Basel "
        "Problem (MN-THM-000037).", V),
    src("MN-SRC-000108", "wiki",
        "Wikipedia — Divergence of the sum of the reciprocals "
        "of the primes",
        ["unknown"],
        "Wikipedia, 'Divergence of the sum of the "
        "reciprocals of the primes' — Euler's 1737 product "
        "argument; Erdős's elementary counting proof; "
        "log log x growth",
        "https://en.wikipedia.org/wiki/Divergence_of_the_sum_of_the_reciprocals_of_the_primes",
        "unknown", "Wikipedia community", ["MN-THM-000038"],
        "Encyclopedia exposition with references, not "
        "peer-reviewed; used for the statement and both "
        "proof routes.",
        "Cycle 24 Increment 3: admitted with the Divergence "
        "of Σ 1/p (MN-THM-000038).", V),
    src("MN-SRC-000109", "lecture_notes",
        "Conrad (UConn) — handout on Σ 1/p divergence",
        ["unknown"],
        "K. Conrad, University of Connecticut, expository "
        "handout — Erdős's smooth/rough counting proof of "
        "Σ_{p≤x} 1/p ≥ c·log log x − C, the route Mathlib "
        "formalises",
        "https://kconrad.math.uconn.edu/math3240s20/handouts/infinitudeofprimes.pdf",
        "unknown", "University of Connecticut",
        ["MN-THM-000038"],
        "University expository handout, not peer-reviewed; "
        "the independent (Erdős) route's textbook source.",
        "Cycle 24 Increment 3: admitted with the Divergence "
        "of Σ 1/p (MN-THM-000038).", V),
    src("MN-SRC-000110", "preprint",
        "Broadbent et al. — Sharper bounds for the Chebyshev "
        "function θ(x) (arXiv:2002.11068)",
        ["unknown"],
        "arXiv:2002.11068 — Chebyshev's 1852 constants "
        "0.92129…/1.1056… in modern form; the T(x)/S(x) "
        "method and its sharpenings",
        "https://arxiv.org/abs/2002.11068",
        "2020", "Broadbent et al. (arXiv)", ["MN-THM-000039"],
        "Preprint, not peer-reviewed (recorded as such; no "
        "peer-reviewed-publication claim is made); used for "
        "Chebyshev's original constants and method.",
        "Cycle 24 Increment 3: admitted with the Chebyshev "
        "Bounds (MN-THM-000039).", V),
    src("MN-SRC-000111", "other",
        "Nonagon Ex Libris — Chebyshev bounds exposition",
        ["unknown"],
        "Expository treatment of the elementary Chebyshev "
        "bounds: primorial ≤ 4ⁿ, lcm(1..n) ≥ 2ⁿ, and the "
        "log 2 / log 4 constants formalised in Mathlib",
        "https://nonagon.org/ExLibris/chebyshevs-memoire-nombres-premiers",
        "unknown", "Nonagon Ex Libris", ["MN-THM-000039"],
        "Expository article, not peer-reviewed; the "
        "independent (elementary) route's source.",
        "Cycle 24 Increment 3: admitted with the Chebyshev "
        "Bounds (MN-THM-000039).", V),
    src("MN-SRC-000112", "wiki",
        "Wikipedia — Bertrand's postulate",
        ["unknown"],
        "Wikipedia, 'Bertrand's postulate' — Bertrand 1845; "
        "Chebyshev's 1852 proof from θ(x) bounds; Erdős's "
        "1932 central-binomial proof",
        "https://en.wikipedia.org/wiki/Bertrand%27s_postulate",
        "unknown", "Wikipedia community", ["MN-THM-000040"],
        "Encyclopedia exposition with references, not "
        "peer-reviewed; used for the statement, the credit "
        "history and both proof routes.",
        "Cycle 24 Increment 3: admitted with Bertrand's "
        "Postulate (MN-THM-000040).", V),
    src("MN-SRC-000113", "lecture_notes",
        "Montréal — Appendix 5A (Erdős's Bertrand proof)",
        ["unknown"],
        "University of Montréal course appendix — Erdős's "
        "central-binomial proof of Bertrand's postulate "
        "with the primorial bound, the route Mathlib "
        "formalises",
        "https://dms.umontreal.ca/~revealed/Appendix5A.pdf",
        "unknown", "University of Montréal", ["MN-THM-000040"],
        "University course appendix, not peer-reviewed; the "
        "independent (Erdős) route's textbook source.",
        "Cycle 24 Increment 3: admitted with Bertrand's "
        "Postulate (MN-THM-000040).", V),
]


def add_sources(m):
    m["sources"].extend(SOURCES)
    mathlib = by_id(m["sources"], "MN-SRC-000008")
    for tid in ("MN-THM-000035", "MN-THM-000036",
                "MN-THM-000037", "MN-THM-000038",
                "MN-THM-000039", "MN-THM-000040"):
        if tid not in mathlib["supports_theorems"]:
            mathlib["supports_theorems"].append(tid)


# ----------------------------------------------------------------------
# Record builders (shapes mirror MN-THM-000031 / MN-PRF-000057 /
# MN-FML-000039 / MN-VRF-000040)
# ----------------------------------------------------------------------

PEER_ABSENT_NOTE = (
    "The result predates the modern peer-review system, and "
    "this record's verified sources are encyclopedia articles "
    "and university texts — no peer-reviewed journal "
    "publication is claimed. Its authority is the literature "
    "record itself.")


def evidence(lit_ref, lit_note, lean_ref, lean_note,
             repro_ref, repro_note):
    return {
        "established_proof_in_literature": {
            "value": "present", "evidence_ref": lit_ref,
            "note": lit_note},
        "peer_reviewed_publication": {
            "value": "absent", "evidence_ref": None,
            "note": PEER_ABSENT_NOTE},
        "formal_lean_verification": {
            "value": "present" if lean_ref else "absent",
            "evidence_ref": lean_ref, "note": lean_note},
        "independent_reproduction": {
            "value": "present", "evidence_ref": repro_ref,
            "note": repro_note},
        "ai_contribution": {
            "value": "absent", "evidence_ref": None,
            "note": "None in the discovery — a classical "
                    "human proof. AI formalisation of a "
                    "classic like this would be translation "
                    "work, not a new discovery, and none is "
                    "claimed here."},
    }


def ai_contrib(vrf_id, decl_desc):
    if vrf_id:
        ver = {
            "value": "evidenced", "agent_id": "MN-AGT-000001",
            "evidence_ref": vrf_id,
            "note": ("The Cycle 24 Increment 3 pipeline run "
                     "type-checked the recorded example "
                     "against " + decl_desc +
                     " in VerifyClassics.lean (Mathlib "
                     "v4.36.0 pre-built cache), executed by "
                     "a Muse AI subagent (Banzai) — an "
                     "AI-run check of existing Mathlib "
                     "formalisations, not an AI discovery and "
                     "not an independent human review.")}
    else:
        ver = {
            "value": "none", "agent_id": None,
            "evidence_ref": None,
            "note": ("No separate AI verification run is "
                     "claimed for this route: the statement "
                     "is verified under the main proof's "
                     "formalisation, and this route's "
                     "correspondence to Mathlib's proof is "
                     "recorded in the formal record's notes.")}
    return {
        "ai_discovery": {
            "value": "none", "agent_id": None,
            "evidence_ref": None,
            "note": "Absent — human discovery."},
        "ai_formalisation": {
            "value": "none", "agent_id": None,
            "evidence_ref": None,
            "note": ("Formalised versions exist in "
                     "Lean/Mathlib — translation of an "
                     "existing result, not a new discovery.")},
        "ai_verification": ver,
    }


def proof(pid, tid, title, route_class, steps, mistakes,
          technique, author, author_note, date, pubrefs,
          urls, formalisation, ev, ai, anc_log, anc_hist,
          reason):
    return {
        "id": pid, "theorem_id": tid, "title": title,
        "route_class": route_class, "proof": steps,
        "mistakes": mistakes, "technique": technique,
        "author": author, "author_note": author_note,
        "date": date, "publication_reference": pubrefs,
        "source_url": urls, "formalisation": formalisation,
        "verification_status": "verified",
        "human_review_status": "unreviewed",
        "status": "PROVED", "evidence": ev,
        "ai_contribution": ai,
        "ancestry_logical": anc_log,
        "ancestry_historical": anc_hist,
        "revision_history": rev(reason)}


def fml(fid, pid, lean_source, decl, mfile, mline, line_note,
        vrf_id, reason):
    return {
        "id": fid, "proof_id": pid,
        "lean_source": lean_source,
        "mathlib_declaration": decl,
        "mathlib_file": mfile, "mathlib_line": mline,
        "mathlib_line_note": line_note,
        "lean_version": "4.36.0",
        "mathlib_version": "v4.36.0 (" + MATHLIB_REV + ")",
        "dependencies": ["Mathlib v4.36.0 (" + MATHLIB_REV + ")"],
        "verification_logs": [vrf_id] if vrf_id else [],
        "verification_status": "verified",
        "axioms_used": list(STD3),
        "author": ["MN-AGT-000001"],
        "author_note": ("Formalisation written by a Muse AI "
                        "subagent (Banzai) as an application "
                        "of the named Mathlib declaration — "
                        "translation of an existing result, "
                        "not a discovery. Axioms observed "
                        "[propext, Classical.choice, "
                        "Quot.sound] in the direct type-check "
                        "and the Cycle 24 Increment 3 "
                        "pipeline run against the pinned "
                        "Mathlib v4.36.0 cache (2026-12-07)."),
        "date": DATE, "status": "FORMALLY VERIFIED",
        "revision_history": rev(reason)}


def levels(l0, l1, l2):
    def lv(objs, steps, misc, prov):
        return {"objectives": objs,
                "steps": [{"title": t, "body": b, "why": w}
                          for t, b, w in steps],
                "misconceptions": misc, "provenance": prov}
    prov = "authored from plain + main proof (Cycle 24 Inc 3)"
    return {"0": lv(*l0, prov), "1": lv(*l1, prov),
            "2": lv(*l2, "main-proof")}


def theorem(tid, legacy, discipline, title, informal, plain,
            formal, definitions, assumptions, difficulty,
            level, author, author_note, date, pubrefs, urls,
            status_note, prereqs, field, technique, lvls,
            reason):
    return {
        "id": tid, "legacy_id": legacy,
        "discipline": discipline, "title": title,
        "informal_statement": informal, "plain": plain,
        "formal_statement": formal,
        "definitions": definitions,
        "assumptions": assumptions,
        "difficulty": difficulty, "level": level,
        "author": author, "author_note": author_note,
        "date": date, "publication_reference": pubrefs,
        "source_url": urls,
        "formalisation_status": "formalised_and_verified",
        "verification_status": "verified",
        "human_review_status": "unreviewed",
        "status": "PROVED",
        "status_sources": pubrefs + ["MN-SRC-000008"],
        "status_sources_note": status_note,
        "prerequisites": prereqs, "dependents": [],
        "field": field, "technique_main": technique,
        "badges": ["human", "repro"],
        "badgeLabels": ["Human-discovered",
                        "Independently reproduced"],
        "checkTag": "lean",
        "revision_history": rev(reason),
        "levels": lvls,
        "challenge_log": {"log_status": "open",
                          "independent_human_reviews": 0,
                          "open_critical_challenges": 0,
                          "entries": []},
        "computational_checks": None}  # filled by refresh


def anc_thm(tid, title, desc):
    return {"title": title, "kind": "theorem",
            "theorem_id": tid, "desc": desc}


def anc_con(cid, title, desc):
    return {"title": title, "kind": "concept",
            "concept_id": cid, "desc": desc}


def anc_self(tid, title):
    return {"title": "Theorem — " + title, "kind": "theorem",
            "theorem_id": tid,
            "desc": "The conclusion."}


# ----------------------------------------------------------------------
# MN-THM-000035 — Fundamental Theorem of Calculus
# ----------------------------------------------------------------------

FTC_LS1 = (
    "example (f : ℝ → ℝ) (hf : Continuous f) (a b : ℝ) :\n"
    "    deriv (fun u => ∫ x : ℝ in a..u, f x) b = f b :=\n"
    "  Continuous.deriv_integral f hf a b")
FTC_LS2 = (
    "example (f : ℝ → ℝ) (a b : ℝ)\n"
    "    (hderiv : ∀ x ∈ Set.uIcc a b, DifferentiableAt ℝ f x)\n"
    "    (hint : IntervalIntegrable (deriv f) "
    "MeasureTheory.volume a b) :\n"
    "    ∫ y in a..b, deriv f y = f b - f a :=\n"
    "  intervalIntegral.integral_deriv_eq_sub hderiv hint")


def add_ftc(m):
    tid = "MN-THM-000035"
    reason = ("Cycle 24 Increment 3: admitted (Batch A) — "
              "Fundamental Theorem of Calculus.")
    main = proof(
        "MN-PRF-000062", tid,
        "The squeeze + constant-difference proof — the main "
        "proof", "main",
        ["<strong>The accumulated area.</strong> Fix a and set "
         "F(x) = ∫ t in a..x, f t for continuous f. The "
         "difference quotient (F(x+h) − F(x))/h is the "
         "average of f over the interval between x and x+h.",
         "<strong>Squeeze (Part 1).</strong> On that interval "
         "m_h ≤ f ≤ M_h, where m_h and M_h are the minimum "
         "and maximum of f (attained, by the Extreme Value "
         "Theorem). Integrating the inequalities gives m_h ≤ "
         "(F(x+h) − F(x))/h ≤ M_h. Continuity at x sends "
         "m_h, M_h → f(x) as h → 0, so F′(x) = f(x): "
         "differentiation undoes integration.",
         "<strong>Two antiderivatives differ by a "
         "constant.</strong> Let G be any antiderivative, "
         "G′ = f. Then (G − F)′ = f − f = 0 everywhere, so "
         "by the Mean Value Theorem's constant-function "
         "corollary, G − F is constant.",
         "<strong>Evaluate (Part 2).</strong> G(b) − F(b) = "
         "G(a) − F(a), and F(a) = 0, so ∫ x in a..b, f x = "
         "F(b) = G(b) − G(a): integration undoes "
         "differentiation."],
        "Applying Part 2 when the derivative exists "
        "everywhere but is not integrable (Volterra's "
        "example has a bounded derivative that is not "
        "Riemann integrable) — Mathlib's Lebesgue form "
        "requires IntervalIntegrable of the derivative, not "
        "differentiability alone; forgetting that Part 1 "
        "needs continuity at the point (a jump in f leaves "
        "F with a corner, not a derivative); and sign slips "
        "when a > b, since the interval integral is oriented "
        "(∫ x in a..b = −∫ x in b..a).",
        "squeeze on the difference quotient (Part 1) + "
        "constant difference via the Mean Value Theorem "
        "(Part 2)",
        ["MN-CON-000047", "MN-CON-000048"],
        "Gregory's 1668 proof is a geometric form of Part 1; "
        "Barrow's 1670 lectures contain the inverse "
        "relationship in geometric dress. The squeeze + "
        "constant-difference presentation is the modern "
        "textbook form of their argument (MN-SRC-000103).",
        "1668 (Gregory); 1670 (Barrow)",
        ["MN-SRC-000102", "MN-SRC-000103"],
        ["https://en.wikipedia.org/wiki/Fundamental_theorem_of_calculus",
         "https://www.math.kent.edu/~white/12002-web/lecture53-slides.pdf"],
        "MN-FML-000044",
        evidence(
            "MN-SRC-000103",
            "Kent State slides (MN-SRC-000103): Part 1 by "
            "bounding the difference quotient between the "
            "min and max of f and squeezing; Part 2 because "
            "'two antiderivatives differ by a constant' "
            "(Mean Value Theorem). Wikipedia "
            "(MN-SRC-000102) records the same routes and the "
            "Gregory 1668 priority.",
            "MN-VRF-000045",
            "Formalised in Mathlib as "
            "Continuous.deriv_integral "
            "(Mathlib/MeasureTheory/Integral/IntervalIntegral/"
            "FundThmCalculus.lean:664, Part 1) and "
            "intervalIntegral.integral_deriv_eq_sub (:1176, "
            "Part 2, Lebesgue form). Mathlib proves Part 1 "
            "through its Henstock–Kurzweil integral "
            "machinery (hasDerivAt_integral_of_continuous), "
            "not the elementary squeeze; the formalisation "
            "verifies the statements, and the route "
            "difference is recorded.",
            "MN-PRF-000063",
            "The partition-telescoping route (MN-PRF-000063) "
            "proves Part 2 directly from Riemann sums and "
            "the Mean Value Theorem, never building the "
            "accumulated-area function. (No independent "
            "re-run of MATHNET's own Lean check exists yet "
            "— backlog MN-BL-11.)"),
        ai_contrib("MN-VRF-000045",
                   "Continuous.deriv_integral "
                   "(FundThmCalculus.lean:664)"),
        [anc_thm("MN-THM-000029", "Mean Value Theorem",
                 "The constant-function corollary: zero "
                 "derivative everywhere forces G − F "
                 "constant (Part 2)."),
         anc_thm("MN-THM-000031", "Extreme Value Theorem",
                 "Attainment of m_h and M_h on the shrinking "
                 "interval (Part 1 squeeze)."),
         anc_con("c-cont", "Continuity",
                 "Continuity at x sends m_h, M_h → f(x)."),
         anc_self(tid, "Fundamental Theorem of Calculus")],
        [{"when": "1668", "title": "Gregory's Geometriae "
          "Pars Universalis",
          "desc": "First published proof of (a geometric "
                  "form of) Part 1 (MN-SRC-000102)."},
         {"when": "1670", "title": "Barrow's Lectiones "
          "Geometricae",
          "desc": "Tangents and areas as inverse "
                  "operations, in geometric form."},
         {"when": "1684", "title": "Leibniz publishes the "
          "differential calculus",
          "desc": "The general analytic formulation; "
                  "Newton's fluxional version circulated "
                  "from the 1670s."}],
        reason)
    indep = proof(
        "MN-PRF-000063", tid,
        "The partition-telescoping proof (Riemann sums)",
        "independent_route",
        ["<strong>Partition.</strong> Split [a, b] as a = "
         "x₀ < x₁ < ⋯ < xₙ = b and let F be an "
         "antiderivative of the continuous f.",
         "<strong>Mean Value Theorem on each piece.</strong> "
         "On [xᵢ₋₁, xᵢ] there is ξᵢ with F(xᵢ) − F(xᵢ₋₁) = "
         "f(ξᵢ)(xᵢ − xᵢ₋₁).",
         "<strong>Telescope.</strong> Summing over i, the "
         "left side collapses to F(b) − F(a); the right "
         "side is a Riemann sum for f.",
         "<strong>Refine.</strong> As the mesh tends to 0 "
         "the Riemann sums converge to ∫ x in a..b, f x "
         "(continuous f is integrable), so ∫ x in a..b, "
         "f x = F(b) − F(a). Part 1 follows by applying "
         "this on [x, x+h] and squeezing the average."],
        "Choosing the sample points ξᵢ as endpoints "
        "without the Mean Value Theorem — the telescoping "
        "then fails; the MVT choice is exactly what makes "
        "each piece exact. Also: refining the partition "
        "without mesh → 0 (adding points in one place only "
        "does not force convergence).",
        "partition + Mean Value Theorem telescoping into "
        "Riemann sums",
        ["MN-CON-000049", "MN-CON-000050"],
        "The Riemann-sum form of Part 2 is the "
        "Newton–Leibniz evaluation in its computational "
        "dress: the antiderivative difference is a limit of "
        "telescoping sums (MN-SRC-000102).",
        "1680s (Newton–Leibniz formulation)",
        ["MN-SRC-000102"],
        ["https://en.wikipedia.org/wiki/Fundamental_theorem_of_calculus"],
        None,
        evidence(
            "MN-SRC-000102",
            "Wikipedia (MN-SRC-000102) records the "
            "Riemann-sum proof of Part 2: partition, Mean "
            "Value Theorem on each subinterval, telescoping "
            "sum, limit.",
            None,
            "No separate formalisation is claimed for this "
            "route: Mathlib's Part 2 "
            "(intervalIntegral.integral_deriv_eq_sub, "
            "MN-FML-000045) is proved through the "
            "Henstock–Kurzweil/Lebesgue machinery, not by "
            "Riemann-sum telescoping. The statement is "
            "verified under the main proof's "
            "formalisation.",
            "MN-PRF-000062",
            "The main route (MN-PRF-000062) builds the "
            "accumulated-area function first and derives "
            "Part 2 from constancy of G − F; this route "
            "never defines the accumulated area."),
        ai_contrib(None, ""),
        [anc_thm("MN-THM-000029", "Mean Value Theorem",
                 "Supplies ξᵢ on every subinterval — the "
                 "telescoping step."),
         anc_con("c-limit", "Limits & convergence",
                 "Riemann sums converge to the integral as "
                 "the mesh tends to 0."),
         anc_self(tid, "Fundamental Theorem of Calculus")],
        [{"when": "1680s", "title": "Newton–Leibniz "
          "evaluation",
          "desc": "Area as antiderivative difference — the "
                  "computational form this route proves."}],
        reason)
    thm = theorem(
        tid, "fundamental-theorem-of-calculus", "analysis",
        "Fundamental Theorem of Calculus",
        "Part 1: if f is continuous and F(x) = ∫ t in a..x, "
        "f t is its accumulated area, then F is "
        "differentiable with F′(x) = f(x). Part 2 "
        "(Newton–Leibniz): if F is differentiable on the "
        "closed interval between a and b with integrable "
        "derivative f = F′, then ∫ x in a..b, f x = "
        "F(b) − F(a).",
        "Integration adds up area; differentiation measures "
        "slope. The Fundamental Theorem says the two "
        "operations undo each other. Accumulate the area "
        "under a continuous curve f from a fixed start a "
        "to a moving end x: the accumulated area F(x) "
        "grows at rate exactly f(x) — where the curve is "
        "high, area piles up fast; where it dips, slowly. "
        "Run it backwards: the area under f from a to b "
        "is F(b) − F(a) for any antiderivative F. It is "
        "the hinge between the two halves of calculus — "
        "it turns area problems into algebra. The first "
        "published proof is James Gregory's, from 1668.",
        "(∀ (f : ℝ → ℝ), Continuous f → ∀ a b : ℝ, deriv "
        "(fun u => ∫ x : ℝ in a..u, f x) b = f b) ∧ "
        "(∀ (f : ℝ → ℝ) (a b : ℝ), (∀ x ∈ Set.uIcc a b, "
        "DifferentiableAt ℝ f x) → IntervalIntegrable "
        "(deriv f) MeasureTheory.volume a b → ∫ y in "
        "a..b, deriv f y = f b − f a)",
        [{"term": "antiderivative",
          "definition": "A function F with F′ = f: F "
                        "differentiates to f at every "
                        "point. Part 2 says any "
                        "antiderivative evaluates the "
                        "integral by endpoint subtraction.",
          "source_id": "MN-SRC-000103"},
         {"term": "interval integral ∫ x in a..b, f x",
          "definition": "The signed area under f between "
                        "a and b (negative where f < 0, "
                        "and negated again if a > b). "
                        "Lean's intervalIntegral notation; "
                        "the accumulated-area function is "
                        "F(x) = ∫ t in a..x, f t.",
          "source_id": "MN-SRC-000102"},
         {"term": "deriv",
          "definition": "Lean's derivative operator: "
                        "deriv F x is F′(x), defined via "
                        "the Fréchet derivative (0 at "
                        "points of non-differentiability, "
                        "by convention — the hypotheses "
                        "exclude those points).",
          "source_id": "MN-SRC-000008"}],
        ["Part 1: f continuous (Mathlib states it for "
         "continuous f on ℝ)",
         "Part 2: f differentiable at every point of the "
         "closed interval between a and b, with "
         "Lebesgue-integrable derivative — continuity of "
         "the derivative is not required"],
        "intermediate", 4,
        ["MN-CON-000047", "MN-CON-000048", "MN-CON-000049",
         "MN-CON-000050"],
        "The first published proof is James Gregory's "
        "(Geometriae Pars Universalis, 1668), a geometric "
        "form of Part 1; Isaac Barrow's Lectiones "
        "Geometricae (1670) contains the inverse "
        "relationship between tangents and areas. Newton "
        "and Leibniz independently built the general "
        "analytic theory in the 1670s–80s (Leibniz "
        "published 1684). The theorem is often credited "
        "to Newton and Leibniz alone, but the published "
        "record starts with Gregory (MN-SRC-000102).",
        "1668 (Gregory); 1670 (Barrow); 1684 (Leibniz, "
        "published)",
        ["MN-SRC-000102", "MN-SRC-000103"],
        ["https://en.wikipedia.org/wiki/Fundamental_theorem_of_calculus",
         "https://www.math.kent.edu/~white/12002-web/lecture53-slides.pdf"],
        "PROVED rests on the Wikipedia article (statement, "
        "Gregory/Barrow/Newton/Leibniz history, both "
        "classical routes), the Kent State lecture slides "
        "(squeeze Part 1 + constant-difference Part 2) "
        "and the Mathlib formalisation — three sources "
        "from three distinct parties.",
        ["MN-THM-000029"], "Analysis",
        "Part 1 by squeezing the difference quotient of "
        "the accumulated-area function between the min and "
        "max of f on a shrinking interval; Part 2 because "
        "F minus the accumulated area has derivative 0, "
        "hence is constant by the Mean Value Theorem — "
        "the partition-telescoping route is recorded as "
        "an independent route",
        levels(
            (["See integration and differentiation as "
              "inverse operations",
              "Read F(b) − F(a) as accumulated area"],
             [("The odometer",
               "A car's odometer accumulates distance; its "
               "rate of change is the speedometer reading. "
               "Accumulated area F(x) is the odometer, f "
               "is the speed: F grows at rate f.",
               "Part 1 in one picture: the derivative of "
               "the accumulation is the thing being "
               "accumulated."),
              ("Reading the total off the ends",
               "To find the total distance travelled, "
               "subtract the odometer readings: F(b) − "
               "F(a). You never need the speeds in "
               "between — any antiderivative evaluates "
               "the integral.",
               "Part 2: area problems become algebra.")],
             "Thinking the theorem needs f to be a "
             "polynomial or 'nice' — continuity is enough "
             "for Part 1, and Part 2 needs only "
             "differentiability plus an integrable "
             "derivative."),
            (["State both parts precisely",
              "Follow the squeeze and the constant-"
              "difference arguments"],
             [("Average value squeeze",
               "The difference quotient of the "
               "accumulated area over [x, x+h] is the "
               "average of f there, trapped between its "
               "min and max. As h → 0 both bounds tend "
               "to f(x) by continuity.",
               "This is Part 1: F′(x) = f(x)."),
              ("Constants cancel",
               "Any two antiderivatives differ by a "
               "constant, so the constant cancels in "
               "F(b) − F(a): every antiderivative gives "
               "the same area.",
               "This is Part 2, and why '+C' never "
               "matters in definite integrals.")],
             "Believing Part 2 is just 'the definition' "
             "of the integral — the integral is defined "
             "by sums/measure first; that antiderivatives "
             "evaluate it is the theorem."),
            (["Run the squeeze with min/max bounds",
              "Derive Part 2 from the Mean Value Theorem"],
             [("The accumulated area",
               "F(x) = ∫ t in a..x, f t; the difference "
               "quotient is the average of f over the "
               "interval between x and x+h.",
               "Sets up both parts."),
              ("Squeeze (Part 1)",
               "m_h ≤ (F(x+h) − F(x))/h ≤ M_h with "
               "m_h, M_h → f(x) by continuity (attainment "
               "by the Extreme Value Theorem).",
               "F′(x) = f(x)."),
              ("Two antiderivatives differ by a constant",
               "(G − F)′ = 0 everywhere, so G − F is "
               "constant by the Mean Value Theorem.",
               "The bridge from Part 1 to Part 2."),
              ("Evaluate (Part 2)",
               "∫ x in a..b, f x = F(b) = G(b) − G(a).",
               "Newton–Leibniz evaluation.")],
             "Applying Part 2 without integrability of "
             "the derivative (Volterra), or Part 1 at a "
             "discontinuity of f.")),
        reason)
    f1 = fml("MN-FML-000044", "MN-PRF-000062", FTC_LS1,
             "Continuous.deriv_integral",
             "Mathlib/MeasureTheory/Integral/IntervalIntegral/"
             "FundThmCalculus.lean", 664,
             "Statement at line 664: theorem "
             "_root_.Continuous.deriv_integral (f : ℝ → E) "
             "(hf : Continuous f) (a b : ℝ) : deriv (fun u "
             "=> ∫ x : ℝ in a..u, f x) b = f b. Mathlib "
             "states Part 1 for normed-space-valued f; the "
             "recorded example is the real-valued case. "
             "Mathlib's proof runs through "
             "hasDerivAt_integral_of_continuous "
             "(Henstock–Kurzweil machinery), not the "
             "elementary squeeze of the main route; the "
             "formalisation verifies the statement.",
             "MN-VRF-000045", reason)
    f2 = fml("MN-FML-000045", "MN-PRF-000062", FTC_LS2,
             "intervalIntegral.integral_deriv_eq_sub",
             "Mathlib/MeasureTheory/Integral/IntervalIntegral/"
             "FundThmCalculus.lean", 1176,
             "Statement at line 1176: theorem "
             "integral_deriv_eq_sub (hderiv : ∀ x ∈ [[a, "
             "b]], DifferentiableAt ℝ f x) (hint : "
             "IntervalIntegrable (deriv f) volume a b) : "
             "∫ y in a..b, deriv f y = f b - f a, in the "
             "intervalIntegral namespace. This is the "
             "Lebesgue form of Part 2: differentiability "
             "everywhere on the interval plus Lebesgue "
             "integrability of the derivative; continuity "
             "of the derivative is NOT assumed. Second "
             "formalisation of the same main proof (Part 2 "
             "beside Part 1, MN-FML-000044) — the Rational "
             "Root two-declaration pattern. The example "
             "writes [[a, b]] out as Set.uIcc a b and volume "
             "as MeasureTheory.volume.",
             "MN-VRF-000046", reason)
    m["theorems"].append(thm)
    m["proofs"].extend([main, indep])
    m["formal_proofs"].extend([f1, f2])


# ----------------------------------------------------------------------
# MN-THM-000036 — Euler Product
# ----------------------------------------------------------------------

EULER_LS = (
    "example (s : ℂ) (hs : 1 < s.re) :\n"
    "    HasProd (fun p : Nat.Primes ↦ (1 - (p : ℂ) ^ "
    "(-s))⁻¹) (riemannZeta s) :=\n"
    "  riemannZeta_eulerProduct_hasProd hs")


def add_euler(m):
    tid = "MN-THM-000036"
    reason = ("Cycle 24 Increment 3: admitted (Batch A) — "
              "Euler's Product Formula for ζ(s).")
    main = proof(
        "MN-PRF-000064", tid,
        "The geometric-series expansion proof — the main "
        "proof", "main",
        ["<strong>Absolute convergence.</strong> For "
         "Re s > 1, Σ n^{−s} converges absolutely "
         "(comparison with Σ n^{−σ}, σ = Re s), so its "
         "terms may be rearranged freely.",
         "<strong>Expand each factor.</strong> For each "
         "prime p, (1 − p^{−s})^{−1} = Σ_{k≥0} p^{−ks} "
         "by the geometric series, since |p^{−s}| < 1.",
         "<strong>Multiply out finitely.</strong> The "
         "product over p ≤ N expands to Σ n^{−s} over "
         "N-smooth n (all prime factors ≤ N): each such "
         "n appears exactly once, by unique prime "
         "factorisation (Fundamental Theorem of "
         "Arithmetic).",
         "<strong>Tail bound.</strong> ζ(s) minus the "
         "finite product is Σ n^{−s} over n with a prime "
         "factor > N, which tends to 0 as N → ∞ by "
         "absolute convergence. Hence the partial "
         "products tend to ζ(s): ζ(s) = ∏′_p "
         "(1 − p^{−s})^{−1} for Re s > 1."],
        "Running the product at Re s ≤ 1, where ζ(s) "
        "exists by analytic continuation but both the "
        "series and the product diverge — the identity is "
        "a Re s > 1 statement; rearranging the expansion "
        "without absolute convergence; and dropping the "
        "inverse (the factors (1 − p^{−s})^{−1} exceed 1; "
        "without ⁻¹ the product tends to 0).",
        "geometric-series expansion + unique "
        "factorisation + absolute-convergence tail bound",
        ["MN-CON-000003"],
        "Euler (1737) proved the product by sieve "
        "removal; the geometric-series presentation is "
        "the modern textbook form of the same "
        "factorisation idea (MN-SRC-000105).",
        "1737 (presented); 1744 (published)",
        ["MN-SRC-000104", "MN-SRC-000105"],
        ["https://en.wikipedia.org/wiki/Proof_of_the_Euler_product_formula_for_the_Riemann_zeta_function",
         "https://personal.maths.manchester.ac.uk/jm/wiki/uploads/LMS/Hughes-lectures.pdf"],
        "MN-FML-000046",
        evidence(
            "MN-SRC-000105",
            "Manchester notes (MN-SRC-000105): finite "
            "products over p ≤ N expand over N-smooth "
            "integers by unique factorisation, with the "
            "absolute-convergence tail bound. Wikipedia "
            "(MN-SRC-000104) records the same proof and "
            "the Re s > 1 boundary.",
            "MN-VRF-000047",
            "Formalised in Mathlib as "
            "riemannZeta_eulerProduct_hasProd "
            "(Mathlib/NumberTheory/EulerProduct/"
            "DirichletLSeries.lean:91). Mathlib proves "
            "the general Euler product for completely "
            "multiplicative functions "
            "(eulerProduct_completely_multiplicative_"
            "hasProd) and specialises to the constant "
            "function 1 — the same factorisation "
            "argument, generalised. Companion forms: "
            "riemannZeta_eulerProduct_tprod (:98, ∏′ "
            "form) and riemannZeta_eulerProduct (:104, "
            "finite partial products).",
            "MN-PRF-000065",
            "Euler's sieve-removal route (MN-PRF-000065) "
            "multiplies ζ(s) by (1 − p^{−s}) prime by "
            "prime instead of expanding the product. (No "
            "independent re-run of MATHNET's own Lean "
            "check exists yet — backlog MN-BL-11.)"),
        ai_contrib("MN-VRF-000047",
                   "riemannZeta_eulerProduct_hasProd "
                   "(DirichletLSeries.lean:91)"),
        [anc_thm("MN-THM-000005",
                 "Fundamental Theorem of Arithmetic",
                 "Unique factorisation: each N-smooth n "
                 "appears exactly once in the expanded "
                 "product."),
         anc_thm("MN-THM-000010", "Geometric Series",
                 "Each factor (1 − p^{−s})^{−1} = "
                 "Σ p^{−ks}."),
         anc_con("c-prime", "Primes",
                 "The product runs over Nat.Primes."),
         anc_con("c-limit", "Limits & convergence",
                 "HasProd: finite partial products "
                 "converge to ζ(s)."),
         anc_self(tid, "Euler's Product Formula for "
                       "ζ(s)")],
        [{"when": "1737", "title": "Euler's Variae "
          "observationes",
          "desc": "The product identity for the zeta "
                  "series, with the sieve argument "
                  "(MN-SRC-000104)."}],
        reason)
    indep = proof(
        "MN-PRF-000065", tid,
        "Euler's sieve-removal proof (1737)",
        "independent_route",
        ["<strong>Remove the evens.</strong> Multiply "
         "ζ(s) = Σ n^{−s} by (1 − 2^{−s}): every even "
         "term cancels against its double, leaving Σ "
         "over odd n of n^{−s}.",
         "<strong>Remove prime by prime.</strong> "
         "Multiply by (1 − 3^{−s}): multiples of 3 "
         "cancel. Continue over all primes p ≤ N: after "
         "the sieve, only 1 and terms n^{−s} with every "
         "prime factor > N remain.",
         "<strong>The remainder dies.</strong> For "
         "Re s > 1 the surviving tail is bounded by Σ "
         "over n > N of n^{−σ} → 0, so ζ(s) · "
         "∏_{p≤N} (1 − p^{−s}) → 1.",
         "<strong>Divide.</strong> Hence ζ(s) = "
         "∏′_p (1 − p^{−s})^{−1} for Re s > 1 — and "
         "at s = 1 the same sieve shows the product "
         "diverges, Euler's first proof that Σ 1/p "
         "diverges."],
        "Cancelling infinitely many terms at once "
        "without the finite-N remainder estimate — the "
        "sieve is exact at each finite stage, and the "
        "limit step needs Re s > 1; at s = 1 the "
        "remainder does not die, which is precisely the "
        "divergence of Σ 1/p, not a contradiction.",
        "sieve removal: multiply by (1 − p^{−s}) prime "
        "by prime",
        ["MN-CON-000003"],
        "Euler's original 1737 argument "
        "(MN-SRC-000104).",
        "1737",
        ["MN-SRC-000104"],
        ["https://en.wikipedia.org/wiki/Proof_of_the_Euler_product_formula_for_the_Riemann_zeta_function"],
        None,
        evidence(
            "MN-SRC-000104",
            "Wikipedia (MN-SRC-000104) records Euler's "
            "sieve argument: multiply by (1 − 2^{−s}), "
            "(1 − 3^{−s}), … and watch the composite "
            "terms cancel.",
            None,
            "No separate formalisation is claimed for "
            "this route: Mathlib's proof specialises the "
            "general completely-multiplicative Euler "
            "product (the expansion route, "
            "MN-PRF-000064). The statement is verified "
            "under the main proof's formalisation.",
            "MN-PRF-000064",
            "The expansion route (MN-PRF-000064) builds "
            "the product up; Euler's sieve strips ζ(s) "
            "down. Same factorisation, opposite "
            "directions."),
        ai_contrib(None, ""),
        [anc_thm("MN-THM-000005",
                 "Fundamental Theorem of Arithmetic",
                 "Every composite is removed by its "
                 "smallest prime factor exactly once."),
         anc_con("c-prime", "Primes",
                 "The sieve runs over the primes."),
         anc_self(tid, "Euler's Product Formula for "
                       "ζ(s)")],
        [{"when": "1737", "title": "Euler's sieve",
          "desc": "The original argument; its s = 1 "
                  "shadow is the divergence of Σ 1/p."}],
        reason)
    thm = theorem(
        tid, "euler-product", "number theory",
        "Euler's Product Formula for ζ(s)",
        "For every complex s with Re s > 1, ζ(s) = "
        "∏′_p (1 − p^{−s})^{−1}, the product over all "
        "primes p; equivalently, the finite partial "
        "products over p ≤ N tend to ζ(s).",
        "Every whole number breaks into primes in "
        "exactly one way. Euler's product turns that "
        "arithmetic fact into an analytic identity: for "
        "Re s > 1, ζ(s) = 1 + 2^{−s} + 3^{−s} + ⋯ "
        "equals the product over all primes p of "
        "1/(1 − p^{−s}). Each prime factor is a "
        "geometric series 1 + p^{−s} + p^{−2s} + ⋯; "
        "multiply them out and every integer n appears "
        "exactly once, as the product of its prime "
        "powers. At s = 2 the primes alone rebuild "
        "π²/6; at s = 1 the product diverges — Euler's "
        "first sight of the divergence of Σ 1/p.",
        "∀ s : ℂ, 1 < s.re → HasProd (fun p : "
        "Nat.Primes ↦ (1 - (p : ℂ) ^ (-s))⁻¹) "
        "(riemannZeta s)",
        [{"term": "ζ(s), the Riemann zeta function",
          "definition": "For Re s > 1, ζ(s) = Σ_{n≥1} "
                        "n^{−s} (riemannZeta in Lean, "
                        "defined by analytic "
                        "continuation beyond Re s > 1; "
                        "the product identity is a "
                        "Re s > 1 statement).",
          "source_id": "MN-SRC-000104"},
         {"term": "∏′ (infinite product) / HasProd",
          "definition": "∏′_p a_p is the limit of the "
                        "finite partial products; "
                        "HasProd f a says those partial "
                        "products converge to a.",
          "source_id": "MN-SRC-000008"},
         {"term": "N-smooth",
          "definition": "An integer all of whose prime "
                        "factors are ≤ N — exactly the "
                        "integers the finite product over "
                        "p ≤ N expands to.",
          "source_id": "MN-SRC-000105"}],
        ["Re s > 1 (absolute convergence of Σ n^{−s}; "
         "the identity is not asserted at Re s ≤ 1)"],
        "intermediate", 3,
        ["MN-CON-000003"],
        "Euler, 1737 (Variae observationes circa series "
        "infinitas, presented 1737, published 1744): "
        "the product identity for the zeta series. The "
        "recorded main route is the modern "
        "geometric-series presentation; Euler's own "
        "sieve-removal proof is the independent route.",
        "1737 (presented); 1744 (published)",
        ["MN-SRC-000104", "MN-SRC-000105"],
        ["https://en.wikipedia.org/wiki/Proof_of_the_Euler_product_formula_for_the_Riemann_zeta_function",
         "https://personal.maths.manchester.ac.uk/jm/wiki/uploads/LMS/Hughes-lectures.pdf"],
        "PROVED rests on the Wikipedia proof article "
        "(statement, Re s > 1 boundary, both routes), "
        "the Manchester LMS notes (finite products + "
        "tail bound) and the Mathlib formalisation — "
        "three sources from three distinct parties.",
        ["MN-THM-000005", "MN-THM-000010"], "Number theory",
        "Expand each factor (1 − p^{−s})^{−1} as a "
        "geometric series and multiply out: unique "
        "prime factorisation makes every n^{−s} appear "
        "exactly once, and absolute convergence for "
        "Re s > 1 kills the tail — Euler's sieve "
        "removal is recorded as an independent route",
        levels(
            (["See unique factorisation become an "
              "identity",
              "Understand why Re s > 1 is the boundary"],
             [("Primes as building blocks",
               "Each factor 1/(1 − p^{−s}) = 1 + "
               "p^{−s} + p^{−2s} + ⋯ offers every "
               "power of p. Multiplying the offers "
               "together builds every integer once.",
               "Unique factorisation is the engine: "
               "no integer is built twice or missed."),
              ("The s = 1 cliff",
               "At s = 1 the series and product both "
               "diverge — the identity lives at "
               "Re s > 1, and its s = 1 shadow is the "
               "divergence of Σ 1/p.",
               "Boundaries are part of the theorem.")],
             "Thinking the product identity holds "
             "wherever ζ is defined — analytic "
             "continuation defines ζ at Re s ≤ 1, "
             "but the product does not converge there."),
            (["Follow the finite-product expansion",
              "See where absolute convergence is spent"],
             [("Finite products first",
               "Over primes p ≤ N, the product "
               "expands to the sum over N-smooth "
               "integers — a finite identity, no "
               "limits yet.",
               "Finiteness makes the rearrangement "
               "legal for free."),
              ("The tail dies",
               "What is missing is Σ n^{−s} over n "
               "with a prime factor > N; absolute "
               "convergence (Re s > 1) sends it to 0.",
               "This is the only analytic step.")],
             "Expanding the infinite product directly "
             "without the finite stage — infinite "
             "rearrangements need the tail bound."),
            (["Run the expansion with the tail bound",
              "State the HasProd form exactly"],
             [("Absolute convergence",
               "Re s > 1 gives Σ n^{−s} absolutely "
               "convergent.",
               "Licences rearrangement."),
              ("Expand each factor",
               "(1 − p^{−s})^{−1} = Σ_{k≥0} p^{−ks} "
               "(geometric series).",
               "Each prime contributes its powers."),
              ("Multiply out finitely",
               "∏_{p≤N} = Σ over N-smooth n of "
               "n^{−s}, each once by unique "
               "factorisation.",
               "The Fundamental Theorem of "
               "Arithmetic, spent."),
              ("Tail bound",
               "ζ(s) − ∏_{p≤N} → 0, so HasProd "
               "(fun p ↦ (1 − p^{−s})^{−1}) (ζ s).",
               "The product identity, in Lean's "
               "exact terms.")],
             "Dropping the ⁻¹, or asserting the "
             "identity at Re s ≤ 1.")),
        reason)
    f1 = fml("MN-FML-000046", "MN-PRF-000064", EULER_LS,
             "riemannZeta_eulerProduct_hasProd",
             "Mathlib/NumberTheory/EulerProduct/"
             "DirichletLSeries.lean", 91,
             "Statement at line 91: theorem "
             "riemannZeta_eulerProduct_hasProd (hs : 1 < "
             "s.re) : HasProd (fun p : Primes ↦ (1 - "
             "(p : ℂ) ^ (-s))⁻¹) (riemannZeta s), with "
             "Primes = Nat.Primes. Mathlib's proof "
             "specialises eulerProduct_completely_"
             "multiplicative_hasProd to the constant "
             "function 1. Companion forms in the same "
             "file: riemannZeta_eulerProduct_tprod "
             "(line 98, the ∏′ form) and "
             "riemannZeta_eulerProduct (line 104, finite "
             "partial products tending to ζ(s)) — "
             "recorded here, not as separate "
             "formalisations.",
             "MN-VRF-000047", reason)
    m["theorems"].append(thm)
    m["proofs"].extend([main, indep])
    m["formal_proofs"].append(f1)


# ----------------------------------------------------------------------
# MN-THM-000037 — Basel Problem
# ----------------------------------------------------------------------

BASEL_LS = (
    "example : HasSum (fun n : ℕ => (1 : ℝ) / (n : ℝ) ^ 2) "
    "(Real.pi ^ 2 / 6) :=\n  hasSum_zeta_two")


def add_basel(m):
    tid = "MN-THM-000037"
    reason = ("Cycle 24 Increment 3: admitted (Batch A) — "
              "Basel Problem: ζ(2) = π²/6.")
    main = proof(
        "MN-PRF-000066", tid,
        "Euler's sine-product proof (Weierstrass-completed) "
        "— the main proof", "main",
        ["<strong>Factorise the sine.</strong> sin x / x "
         "has roots exactly at x = ±nπ (n ≥ 1). The "
         "Weierstrass factorisation theorem gives "
         "sin x / x = ∏_{n≥1} (1 − x²/(n²π²)): the "
         "genus-1 factors for ±nπ pair into "
         "(1 − x²/(n²π²)), and the exponential factors "
         "cancel in pairs.",
         "<strong>Read off the x² coefficient twice.</strong> "
         "From the Taylor series, sin x / x = 1 − x²/6 + "
         "x⁴/120 − ⋯, so the x² coefficient is −1/6. From "
         "the product, the x² coefficient is "
         "−(1/π²) Σ_{n≥1} 1/n² — the elementary symmetric "
         "sum of the factors' roots, justified by uniform "
         "convergence of the product on compact sets.",
         "<strong>Equate.</strong> 1/6 = (1/π²) Σ_{n≥1} "
         "1/n², hence Σ_{n≥1} 1/n² = π²/6.",
         "<strong>The honest completion.</strong> Euler's "
         "1734 argument treated sin x / x as an infinite "
         "polynomial determined by its roots; that step "
         "is unjustified without growth control (e^{x²} "
         "has no roots at all). The Weierstrass "
         "factorisation theorem (1876) is what licenses "
         "step 1 — this record presents Euler's route "
         "with its completion stated, not Euler's sketch "
         "as if it were complete."],
        "Treating Euler's 1734 root-factorisation as a "
        "complete proof: a polynomial is determined by "
        "its roots up to a constant, an entire function "
        "is not. Also: reading Mathlib's HasSum over all "
        "naturals as containing a 1/0 term — the n = 0 "
        "term is 1/0² = 0 by Lean's division-by-zero "
        "convention, so the sum is Σ_{n≥1} 1/n².",
        "sine product (Weierstrass factorisation) + "
        "x²-coefficient comparison",
        ["MN-CON-000003"],
        "Euler announced the value in 1734 (De summis "
        "serierum reciprocarum, 1735) via the sine "
        "product; the factorisation gap was closed by "
        "Weierstrass's theory (1876). Posed by Mengoli "
        "(1644) — credited in the theorem's author note, "
        "not as a proof author.",
        "1734 (announced); 1735 (published)",
        ["MN-SRC-000106"],
        ["https://en.wikipedia.org/wiki/Basel_problem"],
        "MN-FML-000047",
        evidence(
            "MN-SRC-000106",
            "Wikipedia (MN-SRC-000106): Euler's "
            "factorisation of sin x / x and the x² "
            "coefficient comparison, with the gap and "
            "its later rigorous completions recorded.",
            "MN-VRF-000048",
            "Formalised in Mathlib as hasSum_zeta_two "
            "(Mathlib/NumberTheory/ZetaValues.lean:448). "
            "Mathlib's proof is the Bernoulli-polynomial "
            "/ Fourier route (hasSum_zeta_nat), recorded "
            "here as the independent route "
            "(MN-PRF-000067) — not Euler's sine product. "
            "The formalisation verifies the statement "
            "HasSum (fun n : ℕ => (1 : ℝ) / (n : ℝ) ^ 2) "
            "(π ^ 2 / 6); the n = 0 term is 0 by the "
            "division-by-zero convention.",
            "MN-PRF-000067",
            "The Fourier route (MN-PRF-000067) never "
            "factorises the sine: it evaluates the "
            "Fourier series of x² at x = π. (No "
            "independent re-run of MATHNET's own Lean "
            "check exists yet — backlog MN-BL-11.)"),
        ai_contrib("MN-VRF-000048",
                   "hasSum_zeta_two (ZetaValues.lean:448)"),
        [anc_con("c-limit", "Limits & convergence",
                 "HasSum: partial sums converge to π²/6; "
                 "the product converges uniformly on "
                 "compact sets."),
         anc_self(tid, "Basel Problem: ζ(2) = π²/6")],
        [{"when": "1644", "title": "Mengoli poses the "
          "problem",
          "desc": "Novae quadraturae arithmeticae "
                  "(MN-SRC-000106)."},
         {"when": "1734", "title": "Euler's announcement",
          "desc": "π²/6, via the sine product."},
         {"when": "1876", "title": "Weierstrass "
          "factorisation",
          "desc": "The theorem that licenses Euler's "
                  "factorisation step."}],
        reason)
    indep = proof(
        "MN-PRF-000067", tid,
        "The Fourier-series proof (Bernoulli route)",
        "independent_route",
        ["<strong>Fourier series of x².</strong> On "
         "[−π, π], x² = π²/3 + 4 Σ_{n≥1} (−1)ⁿ "
         "cos(nx)/n² — the Fourier expansion of the "
         "second Bernoulli polynomial, whose "
         "coefficients come from two integrations by "
         "parts (Mathlib: hasSum_zeta_nat).",
         "<strong>Evaluate at x = π.</strong> cos(nπ) = "
         "(−1)ⁿ, so π² = π²/3 + 4 Σ_{n≥1} 1/n².",
         "<strong>Solve.</strong> Σ_{n≥1} 1/n² = "
         "(π² − π²/3)/4 = π²/6."],
        "Evaluating a Fourier series at a point "
        "without checking convergence there — at x = π "
        "the series for the (periodised) x² converges "
        "to π² because the periodisation is continuous "
        "at π; at a jump it would converge to the "
        "midpoint instead.",
        "Fourier series of x² (Bernoulli polynomials), "
        "evaluated at π",
        "unknown",
        "The Bernoulli/Fourier route is Mathlib's "
        "proof (ZetaValues.lean, hasSum_zeta_nat via "
        "Bernoulli polynomials and Fourier series on "
        "the circle); modern elementary expositions: "
        "MN-SRC-000107.",
        "19th century (Fourier–Bernoulli form)",
        ["MN-SRC-000106", "MN-SRC-000107"],
        ["https://en.wikipedia.org/wiki/Basel_problem",
         "https://arxiv.org/abs/2103.13249"],
        None,
        evidence(
            "MN-SRC-000107",
            "Hassler–Hosseinkouchack (MN-SRC-000107) "
            "and Wikipedia (MN-SRC-000106) record the "
            "Fourier-series evaluation at x = π.",
            None,
            "Mathlib's hasSum_zeta_two IS this route "
            "(Bernoulli polynomials + Fourier), but "
            "the formalisation is attached to the main "
            "proof per MATHNET's convention "
            "(MN-FML-000047 under MN-PRF-000066); no "
            "separate VRF is claimed here. The route "
            "correspondence is recorded in "
            "MN-FML-000047's line note.",
            "MN-PRF-000066",
            "Euler's route (MN-PRF-000066) compares "
            "power-series coefficients of a product; "
            "this route evaluates a Fourier series at "
            "one point."),
        ai_contrib(None, ""),
        [anc_con("c-limit", "Limits & convergence",
                 "Fourier series convergence at x = π."),
         anc_self(tid, "Basel Problem: ζ(2) = π²/6")],
        [{"when": "19th century", "title": "Fourier–"
          "Bernoulli route",
          "desc": "ζ(2k) via Bernoulli numbers; the "
                  "route Mathlib formalises."}],
        reason)
    thm = theorem(
        tid, "basel-problem", "analysis",
        "Basel Problem: ζ(2) = π²/6",
        "Σ_{n≥1} 1/n² = π²/6: the reciprocal squares "
        "1 + 1/4 + 1/9 + 1/16 + ⋯ sum to π²/6.",
        "Add the reciprocal squares: 1 + 1/4 + 1/9 + "
        "1/16 + ⋯. The sum converges — the terms "
        "shrink fast — but to what? Mengoli posed the "
        "problem in 1644; it resisted everyone for "
        "ninety years until Euler announced in 1734 "
        "that the sum is π²/6, the circle constant "
        "turning up in a sum over whole numbers. "
        "Euler's argument compared the sine function "
        "with its infinite product over its roots; the "
        "x² coefficients give the sum. That argument "
        "had a gap — infinite products are not "
        "polynomials — which Weierstrass's "
        "factorisation theory later closed. Mathlib's "
        "proof takes a different road, through "
        "Fourier series.",
        "HasSum (fun n : ℕ => (1 : ℝ) / (n : ℝ) ^ 2) "
        "(π ^ 2 / 6) — the sum runs over all "
        "naturals; the n = 0 term is 1/0² = 0 by "
        "Lean's division-by-zero convention, so this "
        "is Σ_{n≥1} 1/n²",
        [{"term": "ζ(2)",
          "definition": "The Riemann zeta value at "
                        "s = 2: Σ_{n≥1} n^{−2}. The "
                        "Basel problem asks for its "
                        "closed form.",
          "source_id": "MN-SRC-000106"},
         {"term": "HasSum",
          "definition": "HasSum f a: the partial sums "
                        "of f over ever larger finite "
                        "sets converge to a — Lean's "
                        "exact form of Σ f = a.",
          "source_id": "MN-SRC-000008"},
         {"term": "Weierstrass factorisation",
          "definition": "Every entire function is a "
                        "product over its roots with "
                        "convergence factors — the "
                        "theorem (1876) that licenses "
                        "Euler's sine product.",
          "source_id": "MN-SRC-000106"}],
        ["None beyond convergence of Σ 1/n² (which "
         "the proof itself establishes)"],
        "advanced", 4,
        ["MN-CON-000003"],
        "Posed by Pietro Mengoli (1644). Solved by "
        "Euler (announced 1734; De summis serierum "
        "reciprocarum, 1735) via the sine product. "
        "Euler's factorisation step was unjustified "
        "in 1734 — the gap is real and was closed by "
        "the Weierstrass factorisation theorem "
        "(1876); this record states the completion "
        "explicitly. Mathlib's Bernoulli/Fourier "
        "proof is the independent route.",
        "1644 (Mengoli, posed); 1734 (Euler, solved)",
        ["MN-SRC-000106", "MN-SRC-000107"],
        ["https://en.wikipedia.org/wiki/Basel_problem",
         "https://arxiv.org/abs/2103.13249"],
        "PROVED rests on the Wikipedia article "
        "(statement, Mengoli/Euler history, Euler's "
        "argument and its gap), the "
        "Hassler–Hosseinkouchack exposition (Fourier "
        "route) and the Mathlib formalisation — "
        "three sources from three distinct parties.",
        [], "Analysis",
        "Euler's sine product, completed by the "
        "Weierstrass factorisation theorem: compare "
        "the x² coefficients of sin x / x as a Taylor "
        "series and as a product over its roots — "
        "Mathlib's Bernoulli/Fourier proof is "
        "recorded as an independent route",
        levels(
            (["Feel why π in a sum over integers is "
              "surprising",
              "See the sine's roots carry the sum"],
             [("A sum that stops",
               "1 + 1/4 + 1/9 + ⋯ settles near "
               "1.6449… — the terms shrink too fast "
               "to escape. The question is the exact "
               "value.",
               "Convergence is easy; the closed "
               "form is the problem."),
              ("π from whole numbers",
               "π²/6 ≈ 1.644934…: the circle "
               "constant, built from counting "
               "numbers alone. Euler's insight was "
               "to look at sin x, whose roots are "
               "the multiples of π.",
               "The roots ±nπ smuggle π into the "
               "coefficients.")],
             "Thinking Euler's 1734 argument was "
             "complete as written — the "
             "factorisation step needed "
             "Weierstrass (1876)."),
            (["Follow the coefficient comparison",
              "Locate the gap and its completion"],
             [("Two expansions of sin x / x",
               "Taylor: 1 − x²/6 + ⋯. Product over "
               "roots: ∏ (1 − x²/(n²π²)), whose x² "
               "coefficient is −(1/π²)Σ 1/n².",
               "Same function, same coefficient: "
               "1/6 = (1/π²)Σ 1/n²."),
              ("The gap, honestly",
               "Euler treated sin x / x as an "
               "infinite polynomial. Polynomials "
               "are determined by their roots; "
               "entire functions are not (e^{x²} "
               "has none). Weierstrass "
               "factorisation supplies the missing "
               "licence.",
               "The record keeps Euler's idea and "
               "names its completion.")],
             "Reading HasSum over ℕ as including "
             "a 1/0 term — the n = 0 term is 0 "
             "by convention."),
            (["Run the factorisation + coefficient "
              "argument",
              "State the HasSum form with the "
              "n = 0 convention"],
             [("Factorise the sine",
               "sin x / x = ∏_{n≥1} (1 − "
               "x²/(n²π²)) by Weierstrass "
               "factorisation (roots ±nπ, paired "
               "factors).",
               "Step 1, licensed by 1876 theory."),
              ("Read off the x² coefficient twice",
               "Taylor gives −1/6; the product "
               "gives −(1/π²)Σ 1/n².",
               "Uniform convergence on compacts "
               "justifies the product coefficient."),
              ("Equate",
               "Σ_{n≥1} 1/n² = π²/6.",
               "The Basel value."),
              ("The honest completion",
               "Euler's sketch + Weierstrass "
               "factorisation = a complete proof; "
               "Mathlib's Bernoulli/Fourier route "
               "is independent.",
               "No gap is papered over.")],
             "Presenting Euler's sketch as "
             "complete, or the n = 0 term as "
             "infinite.")),
        reason)
    f1 = fml("MN-FML-000047", "MN-PRF-000066", BASEL_LS,
             "hasSum_zeta_two",
             "Mathlib/NumberTheory/ZetaValues.lean", 448,
             "Statement at line 448: theorem "
             "hasSum_zeta_two : HasSum (fun n : ℕ => "
             "(1 : ℝ) / (n : ℝ) ^ 2) (π ^ 2 / 6). "
             "The sum runs over all naturals; the "
             "n = 0 term is 1/0² = 0 by Lean's "
             "division-by-zero convention, so the sum "
             "is Σ_{n≥1} 1/n². Mathlib's proof runs "
             "through Bernoulli polynomials and "
             "Fourier series (hasSum_zeta_nat) — the "
             "recorded independent route "
             "MN-PRF-000067, not Euler's sine "
             "product. The example writes π out as "
             "Real.pi.",
             "MN-VRF-000048", reason)
    m["theorems"].append(thm)
    m["proofs"].extend([main, indep])
    m["formal_proofs"].append(f1)


# ----------------------------------------------------------------------
# MN-THM-000038 — Divergence of Σ 1/p
# ----------------------------------------------------------------------

SIGMA_LS = (
    "example : ¬ Summable (fun p : Nat.Primes ↦ "
    "(1 / p : ℝ)) :=\n  Nat.Primes.not_summable_one_div")


def add_sigma(m):
    tid = "MN-THM-000038"
    reason = ("Cycle 24 Increment 3: admitted (Batch A) — "
              "Divergence of Σ 1/p over the Primes.")
    main = proof(
        "MN-PRF-000068", tid,
        "Euler's product proof (1737) — the main proof",
        "main",
        ["<strong>Suppose the sum converged.</strong> "
         "If Σ_p 1/p converged, then ∏_p (1 − 1/p)^{−1} "
         "would converge too: log(1 − 1/p)^{−1} = "
         "1/p + O(1/p²), and Σ 1/p² converges, so the "
         "product's logarithm converges exactly when "
         "Σ 1/p does.",
         "<strong>The product dominates the harmonic "
         "series.</strong> ∏_{p≤N} (1 − 1/p)^{−1} = "
         "∏_{p≤N} Σ_{k≥0} p^{−k} ≥ Σ_{n≤N} 1/n: "
         "every n ≤ N appears in the expansion via "
         "its prime factorisation, with coefficient "
         "1/n.",
         "<strong>Contradiction.</strong> Harmonic "
         "partial sums diverge (Harmonic Series "
         "Divergence, MN-THM-000014), so the product "
         "diverges — hence Σ_p 1/p diverges."],
        "Arguing from 'primes get rarer' to "
        "convergence: density → 0 does not imply "
        "Σ 1/p converges (the sum grows like "
        "log log x). And citing the Euler product "
        "at s = 1 as an identity of finite numbers — "
        "at s = 1 both sides diverge; the argument "
        "must run through finite partial products, "
        "as here.",
        "Euler product at s = 1: convergence of "
        "Σ 1/p would bound ∏(1 − 1/p)^{−1}, which "
        "dominates the harmonic series",
        ["MN-CON-000003"],
        "Euler (1737): divergence from the Euler "
        "product — the s = 1 shadow of "
        "MN-THM-000036. Erdős's elementary counting "
        "proof (1938), the route Mathlib "
        "formalises, is the independent route.",
        "1737",
        ["MN-SRC-000108"],
        ["https://en.wikipedia.org/wiki/Divergence_of_the_sum_of_the_reciprocals_of_the_primes"],
        "MN-FML-000048",
        evidence(
            "MN-SRC-000108",
            "Wikipedia (MN-SRC-000108): Euler's "
            "argument — if Σ 1/p converged, "
            "∏(1 − 1/p)^{−1} would converge, but "
            "it dominates the harmonic series.",
            "MN-VRF-000049",
            "Formalised in Mathlib as "
            "Nat.Primes.not_summable_one_div "
            "(Mathlib/NumberTheory/"
            "SumPrimeReciprocals.lean:124). "
            "Mathlib's proof is Erdős's "
            "smooth/rough counting proof "
            "(MN-PRF-000069), not Euler's product "
            "argument; the formalisation verifies "
            "the statement ¬ Summable (fun p : "
            "Nat.Primes ↦ (1 / p : ℝ)) — for "
            "positive terms, ¬Summable is exactly "
            "divergence. The model's FTA "
            "dependency edge is traced through "
            "Erdős's counting proof (the route "
            "Mathlib checks); Euler's route is "
            "cross-referenced through "
            "MN-THM-000036, not edged.",
            "MN-PRF-000069",
            "Erdős's counting route "
            "(MN-PRF-000069) proves divergence "
            "directly from counting integers, "
            "without the Euler product. (No "
            "independent re-run of MATHNET's own "
            "Lean check exists yet — backlog "
            "MN-BL-11.)"),
        ai_contrib("MN-VRF-000049",
                   "Nat.Primes.not_summable_one_div "
                   "(SumPrimeReciprocals.lean:124)"),
        [anc_thm("MN-THM-000005",
                 "Fundamental Theorem of Arithmetic",
                 "Every n ≤ N appears in the "
                 "expanded product via its "
                 "factorisation (and, in Erdős's "
                 "counting route, the smooth/rough "
                 "split is a factorisation "
                 "count)."),
         anc_thm("MN-THM-000014",
                 "Harmonic Series Divergence",
                 "The product dominates Σ_{n≤N} "
                 "1/n, which diverges."),
         anc_thm("MN-THM-000036",
                 "Euler's Product Formula for ζ(s)",
                 "Cross-reference (not a model "
                 "edge): Euler's route is the "
                 "s = 1 shadow of the product "
                 "identity."),
         anc_self(tid, "Divergence of Σ 1/p "
                       "over the Primes")],
        [{"when": "1737", "title": "Euler's "
          "product argument",
          "desc": "Divergence of Σ 1/p from "
                  "the Euler product."},
         {"when": "1938", "title": "Erdős's "
          "elementary proof",
          "desc": "Smooth/rough counting; "
                  "the route Mathlib "
                  "formalises."}],
        reason)
    indep = proof(
        "MN-PRF-000069", tid,
        "Erdős's smooth/rough counting proof",
        "independent_route",
        ["<strong>Split the integers.</strong> "
         "Fix N and a cutoff y. Every n ≤ N is "
         "either y-smooth (all prime factors "
         "≤ y) or has a prime factor p > y.",
         "<strong>Count the rough part.</strong> "
         "Rough n ≤ N number at most Σ_{y<p≤N} "
         "N/p (each is a multiple of some prime "
         "p > y).",
         "<strong>Count the smooth part.</strong> "
         "Write each y-smooth n = a·b² with a "
         "squarefree: a is a product of distinct "
         "primes ≤ y (≤ 2^{π(y)} choices) and "
         "b ≤ √N, so smooth n ≤ N number at "
         "most 2^{π(y)}·√N.",
         "<strong>Combine.</strong> N ≤ 2^{π(y)}·√N + "
         "N·Σ_{y<p≤N} 1/p, so 1 ≤ 2^{π(y)}/√N + Σ_{y<p≤N} 1/p. "
         "If Σ 1/p converged, we could pick y with "
         "Σ_{p>y} 1/p < 1/2 and then N > 4·4^{π(y)} (giving "
         "2^{π(y)}/√N < 1/2), forcing 1 < 1/2 + 1/2 — "
         "contradiction. Hence Σ 1/p diverges (and iterating "
         "the block bound shows partial sums grow without bound)."],
        "Bounding the smooth count by N "
        "itself (trivial and useless) — the "
        "a·b² decomposition is what makes the "
        "smooth part negligible; and forgetting "
        "that the rough count Σ N/p "
        "overcounts multiples of two large "
        "primes (harmless here, since an upper "
        "bound is what is needed).",
        "smooth/rough counting: N ≤ "
        "2^{π(y)}√N + N·Σ_{p>y} 1/p",
        ["MN-CON-000053"],
        "Erdős (1938); the form in Proofs "
        "from THE BOOK, ch. 1 (sixth proof "
        "that there are infinitely many "
        "primes). Mathlib formalises this "
        "route (SumPrimeReciprocals.lean).",
        "1938",
        ["MN-SRC-000108", "MN-SRC-000109"],
        ["https://en.wikipedia.org/wiki/Divergence_of_the_sum_of_the_reciprocals_of_the_primes",
         "https://kconrad.math.uconn.edu/math3240s20/handouts/infinitudeofprimes.pdf"],
        None,
        evidence(
            "MN-SRC-000109",
            "Conrad's handout (MN-SRC-000109) "
            "and Wikipedia (MN-SRC-000108) "
            "record Erdős's counting proof "
            "with the a·b² smooth bound.",
            None,
            "Mathlib's "
            "Nat.Primes.not_summable_one_div "
            "IS this route (smooth numbers, "
            "SumPrimeReciprocals.lean imports "
            "the smooth-numbers machinery), "
            "but the formalisation is "
            "attached to the main proof per "
            "MATHNET's convention "
            "(MN-FML-000048 under "
            "MN-PRF-000068); no separate VRF "
            "is claimed here. The route "
            "correspondence is recorded in "
            "MN-FML-000048's line note.",
            "MN-PRF-000068",
            "Euler's route (MN-PRF-000068) "
            "argues by contradiction through "
            "the product; Erdős counts "
            "directly and even gives the "
            "log log x growth rate."),
        ai_contrib(None, ""),
        [anc_thm("MN-THM-000005",
                 "Fundamental Theorem of "
                 "Arithmetic",
                 "The a·b² decomposition and "
                 "the smooth/rough split are "
                 "factorisation counts — the "
                 "traced FTA dependency."),
         anc_con("c-prime", "Primes",
                 "The sum runs over "
                 "Nat.Primes."),
         anc_self(tid, "Divergence of "
                       "Σ 1/p over the "
                       "Primes")],
        [{"when": "1938", "title": "Erdős's "
          "counting proof",
          "desc": "Elementary divergence "
                  "with the log log x rate."}],
        reason)
    thm = theorem(
        tid, "prime-reciprocals", "number theory",
        "Divergence of Σ 1/p over the Primes",
        "The series Σ_p 1/p over all primes "
        "diverges: its partial sums grow "
        "without bound (like log log x). In "
        "Lean: ¬ Summable (fun p : "
        "Nat.Primes ↦ (1 / p : ℝ)).",
        "The reciprocals of the primes — "
        "1/2 + 1/3 + 1/5 + 1/7 + 1/11 + ⋯ — "
        "add up to infinity. The primes "
        "thin out, but not fast enough: "
        "the partial sums pass 2 by "
        "p ≤ 10,000 and keep growing like "
        "log log x, slower than any power "
        "but without bound. Euler proved "
        "it in 1737 from his product "
        "formula; Erdős gave an elementary "
        "counting proof in 1938, and that "
        "is the route Mathlib formalises. "
        "Divergence of Σ 1/p is far "
        "stronger than infinitely many "
        "primes: it says the primes are "
        "not merely endless but thick "
        "enough that their reciprocals "
        "overflow.",
        "¬ Summable (fun p : Nat.Primes "
        "↦ (1 / p : ℝ))",
        [{"term": "Summable / ¬ Summable",
          "definition": "Summable f means "
                        "Σ f converges to a "
                        "finite total. For "
                        "positive terms, "
                        "¬ Summable is "
                        "exactly divergence: "
                        "partial sums grow "
                        "without bound.",
          "source_id": "MN-SRC-000008"},
         {"term": "y-smooth",
          "definition": "An integer all "
                        "of whose prime "
                        "factors are ≤ y — "
                        "the 'smooth' side "
                        "of Erdős's count.",
          "source_id": "MN-SRC-000109"}],
        ["None — divergence is a "
         "statement about all partial "
         "sums"],
        "intermediate", 3,
        ["MN-CON-000003", "MN-CON-000053"],
        "Euler (1737): divergence from "
        "the Euler product — the "
        "recorded main route. Erdős "
        "(1938): the elementary "
        "smooth/rough counting proof "
        "Mathlib formalises — the "
        "independent route, and the "
        "route through which this "
        "record's Fundamental Theorem "
        "of Arithmetic dependency is "
        "traced.",
        "1737 (Euler); 1938 (Erdős)",
        ["MN-SRC-000108", "MN-SRC-000109"],
        ["https://en.wikipedia.org/wiki/Divergence_of_the_sum_of_the_reciprocals_of_the_primes",
         "https://kconrad.math.uconn.edu/math3240s20/handouts/infinitudeofprimes.pdf"],
        "PROVED rests on the Wikipedia "
        "article (statement, both "
        "routes), Conrad's UConn "
        "handout (Erdős's counting "
        "proof) and the Mathlib "
        "formalisation — three sources "
        "from three distinct parties.",
        ["MN-THM-000005", "MN-THM-000001"],
        "Number theory",
        "Euler's product argument: "
        "convergence of Σ 1/p would "
        "bound ∏(1 − 1/p)^{−1}, which "
        "dominates the harmonic series "
        "— Erdős's smooth/rough "
        "counting proof (Mathlib's "
        "route) is recorded as an "
        "independent route",
        levels(
            (["See why thinning primes "
              "can still overflow",
              "Compare Σ 1/p with "
              "Σ 1/p²"],
             [("Slow but endless",
               "By p ≤ 10,000 the sum "
               "passes 2; each further "
               "block of primes adds "
               "more. Growth like "
               "log log x is glacial — "
               "and unbounded.",
               "Divergence is about "
               "the total, not the "
               "speed."),
              ("The squared control",
               "Σ 1/p² converges "
               "(stays under 0.46): "
               "squaring tips the "
               "balance. Σ 1/p sits "
               "exactly at the "
               "overflow edge.",
               "The contrast shows "
               "the theorem is sharp "
               "in exponent.")],
             "Arguing 'primes get "
             "rarer, so the sum must "
             "converge' — rarity "
             "(density → 0) does "
             "not imply convergence."),
            (["Follow Euler's product "
              "argument",
              "See Erdős's counting "
              "idea"],
             [("The product dominates",
               "∏_{p≤N} (1 − 1/p)^{−1} "
               "expands over all "
               "integers built from "
               "primes ≤ N — in "
               "particular it exceeds "
               "Σ_{n≤N} 1/n.",
               "Harmonic divergence "
               "then forces the "
               "product, hence "
               "Σ 1/p, to diverge."),
              ("Counting instead",
               "Erdős splits "
               "{1..N} into smooth "
               "and rough numbers "
               "and counts both — "
               "no analysis, just "
               "factorisation "
               "arithmetic.",
               "The route Mathlib "
               "checks.")],
             "Citing the Euler "
             "product at s = 1 as "
             "finite numbers — "
             "both sides diverge "
             "there; run the "
             "argument at finite N."),
            (["Run Euler's argument "
              "with finite products",
              "State ¬Summable "
              "exactly"],
             [("Suppose the sum "
               "converged",
               "Then ∏(1 − 1/p)^{−1} "
               "converges (log "
               "comparison, Σ 1/p² "
               "convergent).",
               "Sets up the "
               "contradiction."),
              ("The product "
               "dominates the "
               "harmonic series",
               "∏_{p≤N} (1 − 1/p)^{−1} "
               "≥ Σ_{n≤N} 1/n by "
               "unique factorisation.",
               "FTA, spent."),
              ("Contradiction",
               "Harmonic sums "
               "diverge, so Σ 1/p "
               "diverges: "
               "¬ Summable (fun p : "
               "Nat.Primes ↦ "
               "(1 / p : ℝ)).",
               "Euler's 1737 "
               "conclusion, in "
               "Lean's terms.")],
             "Density-based "
             "intuition for "
             "convergence.")),
        reason)
    f1 = fml("MN-FML-000048", "MN-PRF-000068",
             SIGMA_LS,
             "Nat.Primes.not_summable_one_div",
             "Mathlib/NumberTheory/"
             "SumPrimeReciprocals.lean", 124,
             "Statement at line 124: "
             "theorem "
             "Nat.Primes.not_summable_one_div "
             ": ¬ Summable (fun p : "
             "Nat.Primes ↦ (1 / p : ℝ)). "
             "For positive terms "
             "¬Summable is exactly "
             "divergence. Mathlib's "
             "proof is Erdős's "
             "smooth/rough counting "
             "proof (the recorded "
             "independent route "
             "MN-PRF-000069), not "
             "Euler's product argument; "
             "the formalisation "
             "verifies the statement.",
             "MN-VRF-000049", reason)
    m["theorems"].append(thm)
    m["proofs"].extend([main, indep])
    m["formal_proofs"].append(f1)


# ----------------------------------------------------------------------
# MN-THM-000039 — Chebyshev Bounds
# ----------------------------------------------------------------------

CHEB_LS = (
    "example (x : ℝ) (n : ℕ) (hx : 1 ≤ x) :\n"
    "    Chebyshev.theta x ≤ Real.log 4 * x ∧\n"
    "    Chebyshev.psi x ≤ Real.log 4 * x + 2 * "
    "Real.sqrt x * Real.log x ∧\n"
    "    Chebyshev.psi x ≤ (Real.log 4 + 4) * x ∧\n"
    "    (n : ℝ) * Real.log 2 - Real.log ((n : ℝ) "
    "+ 1) ≤ Chebyshev.psi n :=\n"
    "  ⟨Chebyshev.theta_le_log4_mul_x "
    "(le_trans zero_le_one hx),\n"
    "   Chebyshev.psi_le hx,\n"
    "   Chebyshev.psi_le_const_mul_self "
    "(le_trans zero_le_one hx),\n"
    "   Chebyshev.psi_ge n⟩")


def add_chebyshev(m):
    tid = "MN-THM-000039"
    reason = ("Cycle 24 Increment 3: admitted "
              "(Batch A) — Chebyshev Bounds on "
              "θ(x) and ψ(x).")
    main = proof(
        "MN-PRF-000070", tid,
        "Chebyshev's T(x)/S(x) proof (1852) — "
        "the main proof", "main",
        ["<strong>Weigh the primes.</strong> θ(x) = Σ_{p≤x} log p and "
         "ψ(x) = Σ_{n≤x} Λ(n). Chebyshev's starting point is "
         "T(x) = Σ_{n≤x} log n = Σ_{n≤x} Σ_{d|n} Λ(d) = "
         "Σ_{m≤x} Λ(m)·⌊x/m⌋ = ψ(x) + ψ(x/2) + ψ(x/3) + ⋯: "
         "each Λ(m) is counted ⌊x/m⌋ times (once for every "
         "multiple of m up to x).",
         "<strong>Bracket ψ with Chebyshev's weights.</strong> Form "
         "S(x) = T(x) − T(x/2) − T(x/3) − T(x/5) + T(x/30). "
         "Expanding each T via Σ ψ(x/k) gives an alternating "
         "series S(x) = ψ(x) − ψ(x/6) + ψ(x/7) − ψ(x/10) + ⋯ "
         "whose coefficients are periodic mod 30 with partial "
         "sums always 0 or 1; because ψ is non-decreasing, "
         "ψ(x) − ψ(x/6) ≤ S(x) ≤ ψ(x) holds identically.",
         "<strong>Stirling bounds S.</strong> By Stirling's formula, "
         "T(x) = x log x − x + O(log x). In S(x) the x log x "
         "and −x terms cancel exactly (1 − 1/2 − 1/3 − 1/5 + "
         "1/30 = 0), leaving S(x) = A·x + O(log x) with "
         "A = (log 2)/2 + (log 3)/3 + (log 5)/5 − (log 30)/30 "
         "≈ 0.921292… and explicit error terms.",
         "<strong>The constants.</strong> From ψ(x) ≥ S(x) comes "
         "the lower bound ψ(x) ≥ A·x − O(log x) (constant "
         "0.92129…). Summing ψ(x/6^j) − ψ(x/6^{j+1}) ≤ S(x/6^j) "
         "over j ≥ 0 gives the upper bound ψ(x) ≤ (6/5)·A·x + "
         "O(log² x), where (6/5)·A ≈ 1.10555… < 1.1056. Since "
         "ψ(x) − θ(x) = O(√x), the same 1852 constants trap "
         "θ(x)/x — strictly sharper than the elementary "
         "log 2 / log 4 constants Mathlib formalises."],
        "Quoting Mathlib's log 2 / log 4 "
        "constants as 'Chebyshev's "
        "constants': log 4 ≈ 1.386 exceeds "
        "Chebyshev's 1.1056… and log 2 ≈ "
        "0.693 falls short of his "
        "0.92129… — Mathlib's constants "
        "are weaker than Chebyshev's, and "
        "the record says so. Also: reading "
        "θ(x) ~ x (the Prime Number "
        "Theorem) into bounds that only "
        "trap θ(x)/x in [0.69, 1.39]; and "
        "forgetting prime powers — ψ(x) − "
        "θ(x) is of order √x, not "
        "negligible at every scale.",
        "T(x)/S(x) identities + Stirling + "
        "weighted inversion (Chebyshev "
        "1852)",
        ["MN-CON-000052"],
        "Chebyshev's memoir (presented "
        "1850, published 1852): "
        "0.92129…·x < θ(x) < 1.1056…·x "
        "via T(x)/S(x). The elementary "
        "primorial/lcm proof with log 2 / "
        "log 4 constants (Mathlib's "
        "route; θ(x) ≤ (log 4)·x is "
        "Erdős 1932) is the independent "
        "route.",
        "1850 (memoir); 1852 (published)",
        ["MN-SRC-000110"],
        ["https://arxiv.org/abs/2002.11068"],
        "MN-FML-000049",
        evidence(
            "MN-SRC-000110",
            "Broadbent et al. "
            "(MN-SRC-000110) record "
            "Chebyshev's constants "
            "0.92129…/1.1056… and the "
            "T(x)/S(x) method in modern "
            "form.",
            "MN-VRF-000050",
            "Formalised in Mathlib as "
            "Chebyshev.theta_le_log4_mul_x "
            "(Mathlib/NumberTheory/"
            "Chebyshev.lean:190) with "
            "companions psi_le (:472), "
            "psi_le_const_mul_self "
            "(:484) and psi_ge (:517), "
            "in one conjunction "
            "example. Mathlib's proof is "
            "the elementary "
            "primorial/lcm route "
            "(MN-PRF-000071) with "
            "constants log 2 / log 4 — "
            "weaker than Chebyshev's "
            "1852 constants, as this "
            "record states plainly. "
            "The formalisation verifies "
            "the elementary bounds for "
            "all x in range, with no "
            "threshold.",
            "MN-PRF-000071",
            "The elementary route "
            "(MN-PRF-000071) proves "
            "the same shape with "
            "weaker constants by "
            "primorial/lcm counting. "
            "(No independent re-run "
            "of MATHNET's own Lean "
            "check exists yet — "
            "backlog MN-BL-11.)"),
        ai_contrib("MN-VRF-000050",
                   "Chebyshev.theta_le_log4_mul_x "
                   "(Chebyshev.lean:190)"),
        [anc_thm("MN-THM-000005",
                 "Fundamental Theorem of "
                 "Arithmetic",
                 "T(x) = Σ ψ(x/k) is a "
                 "factorisation count: "
                 "log n = Σ_{d|n} Λ(d)."),
         anc_con("c-prime", "Primes",
                 "θ and ψ weigh primes "
                 "and prime powers."),
         anc_self(tid, "Chebyshev "
                       "Bounds on θ(x) "
                       "and ψ(x)")],
        [{"when": "1850", "title": "Chebyshev's "
          "memoir presented",
          "desc": "Mémoire sur les "
                  "nombres premiers; "
                  "published 1852."},
         {"when": "1932", "title": "Erdős's "
          "elementary θ bound",
          "desc": "θ(x) ≤ (log 4)·x "
                  "by primorial "
                  "counting — "
                  "Mathlib's route."}],
        reason)
    indep = proof(
        "MN-PRF-000071", tid,
        "The elementary primorial/lcm proof "
        "(Mathlib's route)",
        "independent_route",
        ["<strong>θ upper bound.</strong> "
         "θ(n) = log primorial(n). The "
         "central binomial coefficient "
         "(2m choose m) ≤ 4^m is divisible "
         "by every prime in (m, 2m], giving "
         "primorial(2m) ≤ 4^m·primorial(m); "
         "induction yields primorial(n) ≤ "
         "4^n, i.e. θ(x) ≤ (log 4)·x "
         "(Erdős 1932).",
         "<strong>ψ lower bound.</strong> e^{ψ(n)} = lcm(1, …, n). "
         "For every prime p and every 0 ≤ k ≤ n, the highest "
         "power of p dividing (n choose k) is at most n, so "
         "(n choose k) divides lcm(1, …, n) (Mathlib: "
         "factorization_lcmUpto). Since the n + 1 binomial "
         "coefficients sum to 2^n, the largest one is at least "
         "2^n/(n+1), giving lcm(1, …, n) ≥ 2^n/(n+1) — hence "
         "ψ(n) ≥ n·log 2 − log(n+1).",
         "<strong>ψ upper bounds.</strong> "
         "ψ(x) − θ(x) = Σ_{p^k≤x, k≥2} "
         "log p ≤ 2√x·log x (prime "
         "squares dominate), so ψ(x) ≤ "
         "(log 4)·x + 2√x·log x ≤ "
         "(log 4 + 4)·x. Also ψ(x) ≤ "
         "π(x)·log x (psi_le_primeCounting), "
         "tying ψ to the prime-counting "
         "function π(x)."],
        "Presenting log 2 / log 4 as "
        "Chebyshev's constants (they are "
        "weaker: 0.693 < 0.92129… and "
        "1.386 > 1.1056…); and dropping "
        "the prime-power tail ψ − θ, "
        "which is genuinely of size "
        "√x·log x.",
        "primorial ≤ 4ⁿ + lcm(1..n) ≥ "
        "2ⁿ/(n+1) + prime-power tail",
        ["MN-CON-000053"],
        "Erdős (1932) for θ(x) ≤ "
        "(log 4)·x; the lcm lower "
        "bound is the classical "
        "elementary argument. This "
        "is Mathlib's route "
        "(Chebyshev.lean: "
        "theta_le_log4_mul_x via "
        "primorial_le_four_pow; "
        "psi_ge via "
        "factorization_lcmUpto).",
        "1932 (Erdős)",
        ["MN-SRC-000111"],
        ["https://nonagon.org/ExLibris/chebyshevs-memoire-nombres-premiers"],
        None,
        evidence(
            "MN-SRC-000111",
            "Nonagon Ex Libris "
            "(MN-SRC-000111) records "
            "the elementary "
            "primorial/lcm bounds "
            "with log 2 / log 4 "
            "constants.",
            None,
            "Mathlib's Chebyshev "
            "formalisation IS this "
            "route, but the "
            "formalisations are "
            "attached to the main "
            "proof per MATHNET's "
            "convention "
            "(MN-FML-000049..000052 "
            "under MN-PRF-000070); "
            "no separate VRF is "
            "claimed here. The "
            "route correspondence "
            "and the weaker-constants "
            "honesty note are "
            "recorded in "
            "MN-FML-000049's line "
            "note.",
            "MN-PRF-000070",
            "Chebyshev's route "
            "(MN-PRF-000070) "
            "sharpens the "
            "constants to "
            "0.92129…/1.1056… "
            "analytically; this "
            "route trades "
            "sharpness for "
            "elementary counting "
            "valid at every x."),
        ai_contrib(None, ""),
        [anc_thm("MN-THM-000005",
                 "Fundamental "
                 "Theorem of "
                 "Arithmetic",
                 "primorial and "
                 "lcm factorisations "
                 "(Mathlib: "
                 "factorization_lcmUpto) "
                 "— the traced FTA "
                 "dependency."),
         anc_con("c-prime", "Primes",
                 "θ, ψ and π(x) "
                 "all weigh the "
                 "primes."),
         anc_self(tid, "Chebyshev "
                       "Bounds on "
                       "θ(x) and "
                       "ψ(x)")],
        [{"when": "1932", "title": "Erdős's "
          "elementary bound",
          "desc": "θ(x) ≤ (log 4)·x "
                  "— weaker than "
                  "Chebyshev, "
                  "valid for all "
                  "x."}],
        reason)
    thm = theorem(
        tid, "chebyshev-bounds",
        "number theory",
        "Chebyshev Bounds on θ(x) "
        "and ψ(x)",
        "For x ≥ 1: θ(x) ≤ "
        "(log 4)·x; ψ(x) ≤ "
        "(log 4)·x + 2√x·log x "
        "and ψ(x) ≤ (log 4 + 4)·x; "
        "and for every n: "
        "n·log 2 − log(n+1) ≤ "
        "ψ(n). Mathlib's "
        "constants (log 2, log 4) "
        "are weaker than "
        "Chebyshev's 1852 "
        "constants 0.92129… / "
        "1.1056…; the bound "
        "θ(x) ≤ (log 4)·x is "
        "Erdős's 1932 elementary "
        "form.",
        "Chebyshev weighed the "
        "primes: θ(x) adds log p "
        "over all primes p ≤ x, "
        "and ψ(x) adds Λ(n) "
        "over n ≤ x, counting "
        "prime powers too. In "
        "1852 Chebyshev proved "
        "these weights are "
        "trapped between "
        "constant multiples of "
        "x — the primes carry "
        "total logarithmic "
        "weight comparable to x "
        "itself — with "
        "constants 0.92129… and "
        "1.1056… bracketing 1. "
        "That was the first real "
        "grip on the Prime "
        "Number Theorem "
        "(θ(x) ~ x), and it was "
        "enough to prove "
        "Bertrand's postulate. "
        "Mathlib's elementary "
        "formalisation proves "
        "the same shape with "
        "weaker constants — "
        "log 2 and log 4 in "
        "place of Chebyshev's "
        "0.92129…/1.1056… — and "
        "this record says so "
        "plainly: the constants "
        "in Lean are not "
        "Chebyshev's.",
        "(∀ x : ℝ, 1 ≤ x → "
        "Chebyshev.theta x ≤ "
        "Real.log 4 * x ∧ "
        "Chebyshev.psi x ≤ "
        "Real.log 4 * x + 2 * "
        "Real.sqrt x * Real.log x "
        "∧ Chebyshev.psi x ≤ "
        "(Real.log 4 + 4) * x) ∧ "
        "(∀ n : ℕ, (n : ℝ) * "
        "Real.log 2 - Real.log "
        "((n : ℝ) + 1) ≤ "
        "Chebyshev.psi n)",
        [{"term": "θ(x), Chebyshev "
                  "theta function",
          "definition": "θ(x) = "
                        "Σ_{p≤x} "
                        "log p: the "
                        "logarithmic "
                        "weight of "
                        "the primes "
                        "up to x. "
                        "Lean: "
                        "Chebyshev.theta, "
                        "notation θ.",
          "source_id": "MN-SRC-000008"},
         {"term": "ψ(x), Chebyshev "
                  "psi function",
          "definition": "ψ(x) = "
                        "Σ_{n≤x} "
                        "Λ(n): prime "
                        "powers "
                        "counted "
                        "too; "
                        "e^{ψ(x)} = "
                        "lcm(1..⌊x⌋). "
                        "Lean: "
                        "Chebyshev.psi, "
                        "notation ψ.",
          "source_id": "MN-SRC-000008"},
         {"term": "π(x), "
                  "prime-counting "
                  "function",
          "definition": "π(x) "
                        "counts "
                        "the "
                        "primes "
                        "≤ x — "
                        "not the "
                        "circle "
                        "constant "
                        "π. "
                        "ψ(x) ≤ "
                        "π(x)·log x "
                        "links the "
                        "two "
                        "weighings.",
          "source_id": "MN-SRC-000008"},
         {"term": "Λ(n), von "
                  "Mangoldt "
                  "function",
          "definition": "Λ(n) = "
                        "log p if "
                        "n = p^k, "
                        "else 0.",
          "source_id": "MN-SRC-000008"}],
        ["x ≥ 1 for the upper "
         "bounds as recorded "
         "(Mathlib's θ bound "
         "and packaged ψ bound "
         "hold for x ≥ 0); "
         "ψ(n) lower bound for "
         "every n"],
        "advanced", 4,
        ["MN-CON-000052"],
        "Pafnuty Chebyshev "
        "(memoir 1850, "
        "published 1852): "
        "0.92129…·x < θ(x) < "
        "1.1056…·x via the "
        "T(x)/S(x) identities "
        "— the main route. "
        "The elementary "
        "constants log 2 / "
        "log 4 formalised in "
        "Mathlib come from "
        "primorial/lcm "
        "arguments (θ(x) ≤ "
        "(log 4)·x is Erdős "
        "1932) and are weaker "
        "than Chebyshev's "
        "1852 constants; both "
        "are recorded, and "
        "Mathlib's constants "
        "are never presented "
        "as Chebyshev's.",
        "1850 (memoir); 1852 "
        "(published)",
        ["MN-SRC-000110",
         "MN-SRC-000111"],
        ["https://arxiv.org/abs/2002.11068",
         "https://nonagon.org/ExLibris/chebyshevs-memoire-nombres-premiers"],
        "PROVED rests on "
        "Broadbent et al. "
        "(Chebyshev's "
        "constants and "
        "method), the "
        "Nonagon exposition "
        "(elementary "
        "primorial/lcm "
        "bounds) and the "
        "Mathlib "
        "formalisation — "
        "three sources from "
        "three distinct "
        "parties.",
        ["MN-THM-000005"],
        "Number theory",
        "Chebyshev's T(x)/S(x) "
        "identities with "
        "Stirling bounds, "
        "trapping θ(x)/x "
        "in [0.92129…, "
        "1.1056…] — the "
        "elementary "
        "primorial/lcm proof "
        "with weaker log 2 / "
        "log 4 constants "
        "(Mathlib's route) "
        "is recorded as an "
        "independent route",
        levels(
            (["Weigh primes "
              "logarithmically",
              "See θ(x) ≈ x "
              "as the PNT's "
              "shadow"],
             [("Weighing, "
               "not counting",
               "π(x) counts "
               "primes; θ(x) "
               "weighs them "
               "by log p. "
               "Weighing "
               "smooths the "
               "staircase: "
               "θ(x) grows "
               "almost "
               "linearly.",
               "θ(x) ~ x is "
               "the Prime "
               "Number "
               "Theorem in "
               "weighed "
               "form."),
              ("Trapped "
               "between "
               "constants",
               "Chebyshev "
               "trapped "
               "θ(x)/x "
               "between "
               "0.92 and "
               "1.11 — not "
               "yet 1, but "
               "comparable "
               "to x "
               "itself.",
               "Enough to "
               "prove "
               "Bertrand.")],
             "Reading "
             "θ(x) ~ x "
             "into "
             "Chebyshev's "
             "bounds — "
             "they trap "
             "the ratio, "
             "they do "
             "not pin "
             "it to 1."),
            (["Follow "
              "T(x)/S(x)",
              "Keep the "
              "two constant "
              "sets apart"],
             [("T and S",
               "T(x) = Σ_{n≤x} log n decomposes into ψ(x) + "
               "ψ(x/2) + ⋯; Chebyshev's weighted S(x) satisfies "
               "ψ(x) − ψ(x/6) ≤ S(x) ≤ ψ(x).",
               "Stirling gives S(x) ≈ A·x with A ≈ 0.92129…."),
              ("Two "
               "constant "
               "sets",
               "Chebyshev "
               "1852: "
               "0.92129…/"
               "1.1056…. "
               "Mathlib "
               "(elementary): "
               "log 2 ≈ "
               "0.693, "
               "log 4 ≈ "
               "1.386 — "
               "weaker, "
               "but valid "
               "at every "
               "x.",
               "The record "
               "never "
               "confuses "
               "them.")],
             "Calling "
             "log 2/log 4 "
             "'Chebyshev's "
             "constants'."),
            (["Run the "
              "T/S "
              "argument",
              "State the "
              "four "
              "Mathlib "
              "bounds "
              "exactly"],
             [("Weigh the primes",
               "T(x) = Σ_{m≤x} Λ(m)·⌊x/m⌋ = ψ(x) + ψ(x/2) + ⋯.",
               "Factorisation counting."),
              ("Bracket ψ",
               "S(x) = T(x) − T(x/2) − T(x/3) − T(x/5) + "
               "T(x/30) satisfies ψ(x) − ψ(x/6) ≤ S(x) ≤ ψ(x).",
               "Chebyshev's weights cancel x log x and −x."),
              ("Stirling bounds S",
               "T(x) = x log x − x + O(log x) gives "
               "S(x) = A·x + O(log x) with A ≈ 0.921292….",
               "Explicit errors throughout."),
              ("The constants",
               "Summing over x/6^j traps ψ(x)/x and θ(x)/x "
               "in [0.92129…, 1.1056…]; Mathlib records the "
               "weaker log 2/log 4 form for all x.",
               "Both constant sets, labelled.")],
             "ψ − θ "
             "treated as "
             "negligible "
             "at the √x "
             "scale.")),
        reason)
    f1 = fml("MN-FML-000049",
             "MN-PRF-000070",
             CHEB_LS,
             "Chebyshev.theta_le_log4_mul_x",
             "Mathlib/NumberTheory/"
             "Chebyshev.lean", 190,
             "Statement at "
             "line 190: "
             "theorem "
             "theta_le_log4_mul_x "
             "{x : ℝ} (hx : "
             "0 ≤ x) : θ x ≤ "
             "log 4 * x, in "
             "the Chebyshev "
             "namespace (θ = "
             "Chebyshev.theta). "
             "The recorded "
             "example proves "
             "the record's "
             "four bounds in "
             "one conjunction "
             "(the Extreme "
             "Value Theorem "
             "conjunction "
             "pattern): this "
             "θ upper bound, "
             "psi_le (:472), "
             "psi_le_const_mul_self "
             "(:484) and "
             "psi_ge (:517). "
             "Mathlib's "
             "constants "
             "(log 2, log 4) "
             "are the "
             "elementary "
             "ones — weaker "
             "than "
             "Chebyshev's "
             "1852 constants "
             "0.92129…/1.1056… "
             "— and the "
             "bounds hold "
             "for all x in "
             "range with no "
             "threshold. "
             "θ(x) ≤ (log 4)·x "
             "is Erdős 1932.",
             "MN-VRF-000050",
             reason)
    f2 = fml("MN-FML-000050",
             "MN-PRF-000070",
             CHEB_LS,
             "Chebyshev.psi_le",
             "Mathlib/NumberTheory/"
             "Chebyshev.lean", 472,
             "Statement at "
             "line 472: "
             "theorem psi_le "
             "{x : ℝ} (hx : "
             "1 ≤ x) : ψ x ≤ "
             "log 4 * x + "
             "2 * x.sqrt * "
             "x.log. "
             "Companion "
             "declaration in "
             "the same "
             "formalisation; "
             "same "
             "conjunction "
             "lean_source "
             "as "
             "MN-FML-000049.",
             "MN-VRF-000051",
             reason)
    f3 = fml("MN-FML-000051",
             "MN-PRF-000070",
             CHEB_LS,
             "Chebyshev.psi_le_const_mul_self",
             "Mathlib/NumberTheory/"
             "Chebyshev.lean", 484,
             "Statement at "
             "line 484: "
             "theorem "
             "psi_le_const_mul_self "
             "{x : ℝ} (hx : "
             "0 ≤ x) : ψ x ≤ "
             "(log 4 + 4) * "
             "x. Companion "
             "declaration in "
             "the same "
             "formalisation; "
             "same "
             "conjunction "
             "lean_source "
             "as "
             "MN-FML-000049.",
             "MN-VRF-000052",
             reason)
    f4 = fml("MN-FML-000052",
             "MN-PRF-000070",
             CHEB_LS,
             "Chebyshev.psi_ge",
             "Mathlib/NumberTheory/"
             "Chebyshev.lean", 517,
             "Statement at "
             "line 517: "
             "theorem psi_ge "
             "(n : ℕ) : "
             "n * log 2 - "
             "log (n + 1) ≤ "
             "ψ n. Companion "
             "declaration in "
             "the same "
             "formalisation; "
             "same "
             "conjunction "
             "lean_source "
             "as "
             "MN-FML-000049. "
             "Mathlib proves "
             "it via "
             "factorization_lcmUpto "
             "(Chebyshev.lean:219) "
             "— the traced "
             "FTA dependency.",
             "MN-VRF-000053",
             reason)
    m["theorems"].append(thm)
    m["proofs"].extend([main, indep])
    m["formal_proofs"].extend(
        [f1, f2, f3, f4])


# ----------------------------------------------------------------------
# MN-THM-000040 — Bertrand's Postulate
# ----------------------------------------------------------------------

BERTRAND_LS = (
    "example (n : ℕ) (hn0 : n ≠ 0) :\n"
    "    ∃ p, Nat.Prime p ∧ n < p ∧ "
    "p ≤ 2 * n :=\n"
    "  Nat.exists_prime_lt_and_le_two_mul "
    "n hn0")


def add_bertrand(m):
    tid = "MN-THM-000040"
    reason = ("Cycle 24 Increment 3: "
              "admitted (Batch A) — "
              "Bertrand's Postulate.")
    main = proof(
        "MN-PRF-000072", tid,
        "Chebyshev's proof from the "
        "θ(x) bounds (1852) — the "
        "main proof", "main",
        ["<strong>Suppose a gap.</strong> "
         "Suppose no prime lies in "
         "(n, 2n]. Then θ(2n) = "
         "θ(n): the weighed prime "
         "total does not grow "
         "across the doubling.",
         "<strong>Chebyshev's bounds "
         "forbid it.</strong> "
         "0.92129…·(2n) < θ(2n) = "
         "θ(n) < 1.1056…·n, i.e. "
         "1.84258…·n < 1.1056…·n — "
         "impossible, once n is "
         "beyond the memoir's "
         "explicit threshold "
         "(the O(√x log x) errors "
         "are explicit in "
         "Chebyshev's memoir).",
         "<strong>Small cases.</strong> "
         "The finitely many n "
         "below the threshold "
         "are checked directly — "
         "Bertrand himself had "
         "verified the postulate "
         "to 3,000,000 in 1845. "
         "Hence a prime exists "
         "in (n, 2n] for every "
         "n ≥ 1; at n = 1 the "
         "prime is p = 2."],
        "Stating Bertrand with "
        "p < 2n at n = 1 "
        "(there p = 2 = 2n; "
        "Mathlib's p ≤ 2n form "
        "is the correct uniform "
        "statement, and "
        "p < 2n follows for "
        "n > 1 since 2n is "
        "composite); and "
        "presenting Erdős's "
        "proof as independent "
        "of Chebyshev — its "
        "primorial bound "
        "primorial(n) ≤ 4^n "
        "is θ(n) ≤ (log 4)·n "
        "exponentiated.",
        "θ(2n) = θ(n) contradicts "
        "Chebyshev's two-sided "
        "θ bounds",
        ["MN-CON-000052"],
        "Chebyshev (1852): the "
        "first proof, from "
        "the θ(x) bounds of "
        "MN-THM-000039 — "
        "hence this record's "
        "depends_on edge to "
        "Chebyshev Bounds. "
        "Bertrand conjectured "
        "it in 1845; Erdős's "
        "1932 elementary proof "
        "is the independent "
        "route.",
        "1852",
        ["MN-SRC-000112"],
        ["https://en.wikipedia.org/wiki/Bertrand%27s_postulate"],
        "MN-FML-000053",
        evidence(
            "MN-SRC-000112",
            "Wikipedia "
            "(MN-SRC-000112): "
            "Chebyshev proved "
            "the postulate "
            "in 1852 from "
            "his θ(x) "
            "estimates; "
            "Erdős's 1932 "
            "proof is the "
            "elementary one.",
            "MN-VRF-000054",
            "Formalised in "
            "Mathlib as "
            "Nat.exists_prime_lt_and_le_two_mul "
            "(Mathlib/NumberTheory/"
            "Bertrand.lean:225). "
            "Mathlib's proof "
            "is Erdős's "
            "central-binomial "
            "route "
            "(MN-PRF-000073), "
            "whose primorial "
            "step "
            "primorial_le_four_pow "
            "(Bertrand.lean:187) "
            "is Chebyshev's "
            "θ bound in "
            "integer form — "
            "the depends_on "
            "edge to "
            "MN-THM-000039 "
            "is traced in "
            "Mathlib's own "
            "proof, not "
            "merely "
            "historical. "
            "The p ≤ 2n "
            "form covers "
            "n = 1 (p = 2) "
            "and matches "
            "n < p < 2n "
            "for n > 1.",
            "MN-PRF-000073",
            "Erdős's route "
            "(MN-PRF-000073) "
            "needs no "
            "analytic "
            "θ bounds — "
            "only the "
            "primorial "
            "estimate and "
            "binomial "
            "counting. (No "
            "independent "
            "re-run of "
            "MATHNET's own "
            "Lean check "
            "exists yet — "
            "backlog "
            "MN-BL-11.)"),
        ai_contrib("MN-VRF-000054",
                   "Nat.exists_prime_lt_and_le_two_mul "
                   "(Bertrand.lean:225)"),
        [anc_thm("MN-THM-000039",
                 "Chebyshev "
                 "Bounds on "
                 "θ(x) and "
                 "ψ(x)",
                 "θ(2n) = "
                 "θ(n) "
                 "contradicts "
                 "the "
                 "two-sided "
                 "bounds — "
                 "the traced "
                 "dependency "
                 "(Mathlib: "
                 "primorial_le_four_pow)."),
         anc_thm("MN-THM-000001",
                 "Infinitude "
                 "of Primes",
                 "Bertrand "
                 "strengthens "
                 "infinitude "
                 "to a "
                 "prime in "
                 "every "
                 "doubling "
                 "interval."),
         anc_self(tid, "Bertrand's "
                       "Postulate")],
        [{"when": "1845",
          "title": "Bertrand's "
                   "conjecture",
          "desc": "Verified "
                  "to "
                  "3,000,000 "
                  "(MN-SRC-000112)."},
         {"when": "1852",
          "title": "Chebyshev's "
                   "proof",
          "desc": "From "
                  "the θ(x) "
                  "bounds."},
         {"when": "1932",
          "title": "Erdős's "
                   "elementary "
                   "proof",
          "desc": "Central "
                  "binomial "
                  "counting; "
                  "Mathlib's "
                  "route."}],
        reason)
    indep = proof(
        "MN-PRF-000073", tid,
        "Erdős's central-binomial "
        "proof (1932)",
        "independent_route",
        ["<strong>Assume a gap.</strong> Suppose no prime lies "
         "in (n, 2n] for some n above the inequality threshold "
         "(small n are discharged by an explicit prime list, "
         "as in Mathlib). Consider the central binomial "
         "coefficient C = (2n choose n).",
         "<strong>Lower bound.</strong> C is the largest term "
         "in (1+1)^{2n} = 4^n = 2 + Σ_{k=1}^{2n−1} (2n choose k), "
         "giving C ≥ 4^n/(2n) for every n ≥ 1.",
         "<strong>Upper bound.</strong> Every prime power p^a "
         "dividing C satisfies p^a ≤ 2n. For n ≥ 3, primes in "
         "(2n/3, n] divide C zero times (two multiples p, 2p "
         "in (2n)! cancel 2·1 in (n!)²); primes in (n, 2n] are "
         "assumed absent; primes p ≤ √(2n) contribute at most "
         "(2n)^{√(2n)}; and primes in (√(2n), 2n/3] occur at "
         "most once each, with product ≤ primorial(⌊2n/3⌋) ≤ "
         "4^{2n/3} (primorial_le_four_pow — Chebyshev's θ bound "
         "in integer dress). Altogether C ≤ (2n)^{√(2n)} · "
         "4^{2n/3} (Mathlib: bertrand_main_inequality).",
         "<strong>Contradiction.</strong> Comparing 4^n/(2n) ≤ "
         "C ≤ (2n)^{√(2n)} · 4^{2n/3} gives 4^{n/3} ≤ "
         "(2n)^{1 + √(2n)}, which fails for all n ≥ 468 — so a "
         "prime exists in (n, 2n]. All smaller n are checked "
         "against the explicit prime list (Landau's chain); "
         "n = 1 takes p = 2."],
        "Claiming Erdős's proof needs no Chebyshev input: "
        "primorial(m) ≤ 4^m is exactly θ(m) ≤ (log 4)·m "
        "exponentiated, which is why the model edges Bertrand "
        "to Chebyshev Bounds. Also: forgetting the small cases "
        "— the central-binomial inequality closes only above "
        "an explicit threshold (n ≥ 468 for this bound), so "
        "smaller n must be checked directly.",
        "central binomial "
        "bounds + primorial "
        "≤ 4ⁿ + small-case "
        "list",
        ["MN-CON-000053"],
        "Erdős (1932), "
        "published at 19: "
        "the elementary "
        "proof Mathlib "
        "formalises "
        "(Bertrand.lean: "
        "bertrand_main_inequality, "
        "primorial_le_four_pow "
        "at line 187, "
        "small cases by "
        "explicit primes).",
        "1932",
        ["MN-SRC-000112",
         "MN-SRC-000113"],
        ["https://en.wikipedia.org/wiki/Bertrand%27s_postulate",
         "https://dms.umontreal.ca/~revealed/Appendix5A.pdf"],
        None,
        evidence(
            "MN-SRC-000113",
            "Montréal "
            "Appendix 5A "
            "(MN-SRC-000113) "
            "records "
            "Erdős's "
            "central-binomial "
            "argument "
            "with the "
            "primorial "
            "bound.",
            None,
            "Mathlib's "
            "Nat.exists_prime_lt_and_le_two_mul "
            "IS this "
            "route, but "
            "the "
            "formalisation "
            "is attached "
            "to the main "
            "proof per "
            "MATHNET's "
            "convention "
            "(MN-FML-000053 "
            "under "
            "MN-PRF-000072); "
            "no separate "
            "VRF is "
            "claimed "
            "here. The "
            "route "
            "correspondence "
            "is recorded "
            "in "
            "MN-FML-000053's "
            "line note.",
            "MN-PRF-000072",
            "Chebyshev's "
            "route "
            "(MN-PRF-000072) "
            "is analytic "
            "(θ bounds "
            "with "
            "constants "
            "0.92/1.11); "
            "Erdős "
            "replaces "
            "analysis "
            "with "
            "binomial "
            "counting "
            "plus the "
            "primorial "
            "estimate."),
        ai_contrib(None, ""),
        [anc_thm("MN-THM-000039",
                 "Chebyshev "
                 "Bounds on "
                 "θ(x) and "
                 "ψ(x)",
                 "primorial(n) "
                 "≤ 4^n is "
                 "θ(n) ≤ "
                 "(log 4)·n "
                 "exponentiated "
                 "— the "
                 "traced "
                 "dependency."),
         anc_thm("MN-THM-000005",
                 "Fundamental "
                 "Theorem of "
                 "Arithmetic",
                 "Prime-power "
                 "exponents "
                 "in the "
                 "central "
                 "binomial "
                 "coefficient "
                 "(Mathlib: "
                 "Bertrand.lean "
                 "imports "
                 "Data.Nat.Choose.Factorization)."),
         anc_self(tid, "Bertrand's "
                       "Postulate")],
        [{"when": "1932",
          "title": "Erdős's "
                   "proof",
          "desc": "Elementary, "
                  "at age "
                  "19."}],
        reason)
    thm = theorem(
        tid, "bertrand",
        "number theory",
        "Bertrand's "
        "Postulate",
        "For every "
        "n ≥ 1 there "
        "is a prime "
        "p with "
        "n < p ≤ 2n "
        "(equivalently "
        "n < p < 2n "
        "for n > 1; "
        "n = 1 is "
        "covered by "
        "p = 2).",
        "Between any "
        "number n > 1 "
        "and its "
        "double 2n "
        "there is "
        "always a "
        "prime. "
        "Bertrand "
        "conjectured "
        "it in 1845 "
        "after "
        "checking it "
        "up to "
        "3,000,000; "
        "Chebyshev "
        "proved it in "
        "1852 from "
        "his θ(x) "
        "bounds — the "
        "first fruit "
        "of weighing "
        "primes "
        "logarithmically. "
        "Erdős gave a "
        "famously "
        "short "
        "elementary "
        "proof in "
        "1932 using "
        "the central "
        "binomial "
        "coefficient: "
        "if no prime "
        "sat in "
        "(n, 2n], the "
        "binomial "
        "(2n choose n) "
        "would be too "
        "small to "
        "accommodate "
        "its own "
        "prime "
        "factors. "
        "Mathlib "
        "formalises "
        "Erdős's "
        "route, with "
        "small cases "
        "discharged "
        "by an "
        "explicit "
        "prime list.",
        "∀ (n : ℕ), "
        "n ≠ 0 → ∃ p, "
        "Nat.Prime p "
        "∧ n < p ∧ "
        "p ≤ 2 * n",
        [{"term": "prime "
                  "in "
                  "(n, 2n]",
          "definition": "A "
                        "prime "
                        "strictly "
                        "above "
                        "n and "
                        "at "
                        "most "
                        "2n. "
                        "For "
                        "n > 1 "
                        "the "
                        "endpoint "
                        "2n is "
                        "composite, "
                        "so "
                        "p < 2n "
                        "is "
                        "automatic; "
                        "at "
                        "n = 1, "
                        "p = 2 "
                        "is "
                        "the "
                        "witness.",
          "source_id": "MN-SRC-000112"}],
        ["n ≥ 1 "
         "(n ≠ 0 in "
         "Lean's "
         "form)"],
        "intermediate", 3,
        ["MN-CON-000051",
         "MN-CON-000052",
         "MN-CON-000053"],
        "Conjectured "
        "by Joseph "
        "Bertrand "
        "(1845, "
        "verified to "
        "3·10⁶). "
        "First "
        "proved by "
        "Chebyshev "
        "(1852) from "
        "the θ(x) "
        "bounds of "
        "MN-THM-000039 "
        "— the main "
        "route, and "
        "the reason "
        "this record "
        "depends_on "
        "Chebyshev "
        "Bounds. "
        "Erdős (1932) "
        "gave the "
        "elementary "
        "central-binomial "
        "proof "
        "Mathlib "
        "formalises — "
        "the "
        "independent "
        "route; its "
        "primorial "
        "step "
        "(primorial_le_four_pow) "
        "is the "
        "θ-bound in "
        "integer "
        "form, so "
        "the "
        "dependency "
        "is traced "
        "in "
        "Mathlib's "
        "own proof.",
        "1845 "
        "(Bertrand, "
        "conjectured); "
        "1852 "
        "(Chebyshev, "
        "proved); "
        "1932 "
        "(Erdős)",
        ["MN-SRC-000112",
         "MN-SRC-000113"],
        ["https://en.wikipedia.org/wiki/Bertrand%27s_postulate",
         "https://dms.umontreal.ca/~revealed/Appendix5A.pdf"],
        "PROVED "
        "rests on "
        "the "
        "Wikipedia "
        "article "
        "(statement, "
        "credit "
        "history, "
        "both "
        "routes), "
        "the "
        "Montréal "
        "appendix "
        "(Erdős's "
        "proof) and "
        "the Mathlib "
        "formalisation "
        "— three "
        "sources "
        "from three "
        "distinct "
        "parties.",
        ["MN-THM-000001",
         "MN-THM-000005",
         "MN-THM-000039"],
        "Number theory",
        "Chebyshev's "
        "θ bounds: "
        "no prime "
        "in (n, 2n] "
        "would force "
        "θ(2n) = "
        "θ(n), "
        "contradicting "
        "0.92129…·2n "
        "< θ(2n) "
        "and θ(n) < "
        "1.1056…·n — "
        "Erdős's "
        "central-binomial "
        "proof "
        "(Mathlib's "
        "route) is "
        "recorded as "
        "an "
        "independent "
        "route",
        levels(
            (["See "
              "prime "
              "gaps "
              "bounded "
              "by "
              "doubling",
              "Meet "
              "the "
              "n = 1 "
              "endpoint"],
             [("No "
               "long "
               "deserts",
               "Prime "
               "gaps "
               "grow, "
               "but "
               "never "
               "past "
               "a "
               "doubling: "
               "between "
               "100 "
               "and "
               "200 "
               "there "
               "is "
               "always "
               "a "
               "prime "
               "(101, "
               "103, "
               "…).",
               "Infinitude "
               "with "
               "a "
               "speed "
               "limit."),
              ("The "
               "n = 1 "
               "case",
               "Between "
               "1 and "
               "2 "
               "sits "
               "p = 2 "
               "itself "
               "— "
               "hence "
               "p ≤ 2n, "
               "not "
               "p < 2n, "
               "as "
               "the "
               "uniform "
               "statement.",
               "Endpoints "
               "are "
               "part "
               "of "
               "the "
               "theorem.")],
             "Stating "
             "p < 2n "
             "for "
             "all "
             "n ≥ 1 "
             "— "
             "false "
             "at "
             "n = 1."),
            (["Follow "
              "Chebyshev's "
              "θ "
              "argument",
              "See "
              "Erdős's "
              "binomial "
              "idea"],
             [("A gap "
               "freezes "
               "θ",
               "No "
               "prime "
               "in "
               "(n, 2n] "
               "means "
               "θ(2n) = "
               "θ(n) — "
               "but "
               "Chebyshev "
               "traps "
               "θ(2n) "
               "above "
               "1.84n "
               "and "
               "θ(n) "
               "below "
               "1.11n.",
               "Contradiction "
               "for "
               "large "
               "n; "
               "small "
               "n "
               "checked "
               "directly."),
              ("Binomial "
               "counting",
               "Erdős: "
               "(2n "
               "choose "
               "n) is "
               "too "
               "big "
               "for "
               "its "
               "prime "
               "factors "
               "if "
               "the "
               "interval "
               "is "
               "empty.",
               "Elementary, "
               "modulo "
               "the "
               "primorial "
               "bound.")],
             "Treating "
             "Erdős's "
             "proof "
             "as "
             "Chebyshev-free "
             "— "
             "primorial "
             "≤ 4ⁿ "
             "is the "
             "θ "
             "bound."),
            (["Run "
              "Chebyshev's "
              "argument",
              "State "
              "the "
              "≤ 2n "
              "form "
              "exactly"],
             [("Suppose "
               "a "
               "gap",
               "No "
               "prime "
               "in "
               "(n, 2n] "
               "gives "
               "θ(2n) = "
               "θ(n).",
               "Sets "
               "up "
               "the "
               "contradiction."),
              ("Chebyshev's "
               "bounds "
               "forbid "
               "it",
               "0.92129…·2n "
               "< θ(2n) = "
               "θ(n) < "
               "1.1056…·n "
               "is "
               "impossible "
               "past "
               "the "
               "explicit "
               "threshold.",
               "MN-THM-000039, "
               "spent."),
              ("Small "
               "cases",
               "Direct "
               "check "
               "below "
               "the "
               "threshold "
               "(Bertrand "
               "verified "
               "to "
               "3·10⁶); "
               "n = 1 "
               "takes "
               "p = 2.",
               "∃ p, "
               "Nat.Prime "
               "p ∧ "
               "n < p ∧ "
               "p ≤ 2n.")],
             "p < 2n "
             "at "
             "n = 1.")),
        reason)
    f1 = fml("MN-FML-000053",
             "MN-PRF-000072",
             BERTRAND_LS,
             "Nat.exists_prime_lt_and_le_two_mul",
             "Mathlib/NumberTheory/"
             "Bertrand.lean", 225,
             "Statement at "
             "line 225: "
             "theorem "
             "exists_prime_lt_and_le_two_mul "
             "(n : ℕ) "
             "(hn0 : n ≠ 0) "
             ": ∃ p, "
             "Nat.Prime p ∧ "
             "n < p ∧ "
             "p ≤ 2 * n. "
             "The p ≤ 2n "
             "form matches "
             "the classical "
             "n < p < 2n "
             "for n > 1 "
             "(2n is "
             "composite) "
             "and "
             "additionally "
             "covers "
             "n = 1 "
             "(p = 2). "
             "Mathlib's "
             "proof is "
             "Erdős's "
             "central-binomial "
             "route "
             "(bertrand_main_inequality; "
             "primorial_le_four_pow "
             "at "
             "Bertrand.lean:187 "
             "— "
             "primorial_le_four_pow "
             "itself is "
             "Primorial.lean:142), "
             "with small "
             "cases by "
             "explicit "
             "prime list. "
             "The primorial "
             "step traces "
             "the depends_on "
             "edge to "
             "MN-THM-000039.",
             "MN-VRF-000054",
             reason)
    m["theorems"].append(thm)
    m["proofs"].extend([main, indep])
    m["formal_proofs"].append(f1)


# ----------------------------------------------------------------------
# Dependencies (MN-DEP-000079..000095) + T13f symmetry
# ----------------------------------------------------------------------

def dep(did, frm, to, rel, date_est, source, notes, reason):
    return {
        "id": did, "from_id": frm, "from_kind": "theorem",
        "to_id": to,
        "to_kind": "concept" if to.startswith("c-") else "theorem",
        "relationship": rel, "date_established": date_est,
        "author": "MN-AGT-000001", "source": source,
        "confidence": "traced", "notes": notes,
        "revision_history": rev(reason)}


def add_dependencies(m):
    R = "Cycle 24 Increment 3: Batch A dependency edge."
    deps = [
        dep("MN-DEP-000079", "MN-THM-000035", "MN-THM-000029",
            "depends_on", "1668 / 19th century",
            "MN-SRC-000103",
            "Part 2 runs through the Mean Value Theorem's "
            "constant-function corollary: (G − F)′ = 0 "
            "forces G − F constant.", R),
        dep("MN-DEP-000080", "MN-THM-000035", "c-cont",
            "uses_definition", "1668", "MN-SRC-000102",
            "Part 1 is a statement about continuous f; "
            "continuity at x drives the squeeze.", R),
        dep("MN-DEP-000081", "MN-THM-000035", "c-limit",
            "uses_definition", "1668", "MN-SRC-000102",
            "The integral and the derivative are limit "
            "constructions; Part 1 is a limit of "
            "difference quotients.", R),
        dep("MN-DEP-000082", "MN-THM-000036", "MN-THM-000005",
            "depends_on", "1737", "MN-SRC-000105",
            "The finite product expands over N-smooth "
            "integers exactly once — unique prime "
            "factorisation.", R),
        dep("MN-DEP-000083", "MN-THM-000036", "MN-THM-000010",
            "proves_using", "1737", "MN-SRC-000104",
            "Each factor (1 − p^{−s})^{−1} is summed by "
            "the geometric series.", R),
        dep("MN-DEP-000084", "MN-THM-000036", "c-prime",
            "uses_definition", "1737", "MN-SRC-000104",
            "The product runs over Nat.Primes.", R),
        dep("MN-DEP-000085", "MN-THM-000036", "c-limit",
            "uses_definition", "1737", "MN-SRC-000104",
            "HasProd: finite partial products converge "
            "to ζ(s) for Re s > 1.", R),
        dep("MN-DEP-000086", "MN-THM-000037", "c-limit",
            "uses_definition", "1734", "MN-SRC-000106",
            "HasSum: the partial sums of 1/n² converge "
            "to π²/6. No Euler-product edge: the Basel "
            "proofs (sine product, Fourier) do not use "
            "MN-THM-000036; ζ(2) is its s = 2 corollary "
            "by cross-reference in the text.", R),
        dep("MN-DEP-000087", "MN-THM-000038", "MN-THM-000005",
            "depends_on", "1737 / 1938", "MN-SRC-000109",
            "Traced through Erdős's counting proof (the "
            "route Mathlib checks): the smooth/rough "
            "split and the a·b² bound are factorisation "
            "counts. Euler's route uses FTA through the "
            "product expansion as well.", R),
        dep("MN-DEP-000088", "MN-THM-000038", "MN-THM-000001",
            "generalises", "1737", "MN-SRC-000108",
            "Divergence of Σ 1/p strictly strengthens "
            "infinitude: finitely many primes would "
            "make the sum finite.", R),
        dep("MN-DEP-000089", "MN-THM-000038", "c-prime",
            "uses_definition", "1737", "MN-SRC-000108",
            "The sum runs over Nat.Primes.", R),
        dep("MN-DEP-000090", "MN-THM-000039", "MN-THM-000005",
            "depends_on", "1852 / 1932", "MN-SRC-000008",
            "Traced in Mathlib: psi_ge runs through "
            "factorization_lcmUpto (Chebyshev.lean:219) "
            "and θ(n) = log primorial(n) is a "
            "factorisation identity; Chebyshev's "
            "T(x) = Σ ψ(x/k) is the same count "
            "analytically.", R),
        dep("MN-DEP-000091", "MN-THM-000039", "c-prime",
            "uses_definition", "1852", "MN-SRC-000110",
            "θ, ψ and π(x) weigh the primes and prime "
            "powers.", R),
        dep("MN-DEP-000092", "MN-THM-000040", "MN-THM-000001",
            "generalises", "1845 / 1852", "MN-SRC-000112",
            "A prime in every (n, 2n] strengthens "
            "infinitude to a bounded-gap statement.", R),
        dep("MN-DEP-000093", "MN-THM-000040", "MN-THM-000005",
            "depends_on", "1852 / 1932", "MN-SRC-000008",
            "Traced in Mathlib: Bertrand.lean imports "
            "Data.Nat.Choose.Factorization for the "
            "central binomial's prime-power exponents; "
            "Chebyshev's route counts factorisations "
            "through θ.", R),
        dep("MN-DEP-000094", "MN-THM-000040", "MN-THM-000039",
            "depends_on", "1852 / 1932", "MN-SRC-000008",
            "Traced in Mathlib: Bertrand.lean:187 "
            "spends primorial_le_four_pow "
            "(Primorial.lean:142) — θ(n) ≤ (log 4)·n "
            "in integer form. Historically: "
            "Chebyshev's 1852 proof is the θ-bound "
            "argument itself.", R),
        dep("MN-DEP-000095", "MN-THM-000040", "c-prime",
            "uses_definition", "1845", "MN-SRC-000112",
            "The conclusion is a prime in (n, 2n].", R),
    ]
    m["dependencies"].extend(deps)
    # T13f symmetry: dependents mirror the tt edges.
    add_dep = {
        "MN-THM-000029": ["MN-THM-000035"],
        "MN-THM-000005": ["MN-THM-000036", "MN-THM-000038",
                          "MN-THM-000039", "MN-THM-000040"],
        "MN-THM-000010": ["MN-THM-000036"],
        "MN-THM-000001": ["MN-THM-000038", "MN-THM-000040"],
    }
    for tid, news in add_dep.items():
        t = by_id(m["theorems"], tid)
        for n in news:
            if n not in t["dependents"]:
                t["dependents"].append(n)
    by_id(m["theorems"], "MN-THM-000039")["dependents"] = \
        ["MN-THM-000040"]


# ----------------------------------------------------------------------
# Pathways
# ----------------------------------------------------------------------

def add_pathways(m):
    p4 = by_id(m["pathways"], "MN-PTH-000004")
    steps = p4["steps"]
    i = steps.index("MN-THM-000029")
    steps.insert(i + 1, "MN-THM-000035")   # FTC after MVT
    steps.append("MN-THM-000037")          # Basel at end
    p3 = by_id(m["pathways"], "MN-PTH-000003")
    steps3 = p3["steps"]
    j = steps3.index("MN-THM-000032")
    for k, tid in enumerate(("MN-THM-000036", "MN-THM-000038",
                             "MN-THM-000039", "MN-THM-000040")):
        steps3.insert(j + k, tid)


# ----------------------------------------------------------------------
# Candidate queue: remove Batch A (ranks 6-11), renumber,
# Flag 6 stale-rank rewrites to title/ID refs
# ----------------------------------------------------------------------

QUEUE_REWRITES = [
    # (entry title match, field path hint, old, new)
    ("Prime Number Theorem",
     "Rank 8: Chebyshev's bound θ(x) ≤ (log 4)x",
     "MN-THM-000039 Chebyshev Bounds on θ(x) and ψ(x) "
     "(admitted Cycle 24 Inc 3)"),
    ("Dirichlet's theorem on primes in arithmetic "
     "progressions",
     "Rank 5: Euler's product formula for ζ(s)",
     "MN-THM-000036 Euler's Product Formula for ζ(s) "
     "(admitted Cycle 24 Inc 3)"),
    ("Law of quadratic reciprocity",
     "behind Rank 10",
     "behind the Sum of Two Squares entry in this queue"),
    ("Sum of two squares theorem",
     "reused by Rank 11",
     "reused by the Law of Quadratic Reciprocity entry "
     "in this queue"),
    ("Sum of two squares theorem",
     "Rank 9: Law of quadratic reciprocity",
     "Law of Quadratic Reciprocity (this queue)"),
    ("Lagrange's four-square theorem",
     "alongside Rank 12",
     "alongside the Sum of Two Squares entry in this "
     "queue"),
    ("Lagrange's four-square theorem",
     "Rank 10: Sum of two squares theorem",
     "Sum of Two Squares (this queue)"),
]


def fix_queue():
    qpath = ROOT / "model" / "target-queue.json"
    q = json.loads(qpath.read_text(encoding="utf-8"))
    admitted = {"Fundamental Theorem of Calculus",
                "Basel problem: ζ(2) = π²/6",
                "Euler's product formula for ζ(s)",
                "Bertrand's postulate",
                "Divergence of the sum of the reciprocals "
                "of the primes",
                "Chebyshev's bound θ(x) ≤ (log 4)x"}
    kept = [e for e in q if e["title"] not in admitted]
    assert len(q) - len(kept) == 6, (len(q), len(kept))
    # Flag 6: rewrite stale rank references (title/ID refs
    # survive renumbering). Applied to every string field.
    def rewrite(obj, title):
        if isinstance(obj, str):
            for tmatch, old, new in QUEUE_REWRITES:
                if title == tmatch and old in obj:
                    obj = obj.replace(old, new)
            return obj
        if isinstance(obj, list):
            return [rewrite(x, title) for x in obj]
        if isinstance(obj, dict):
            return {k: rewrite(v, title)
                    for k, v in obj.items()}
        return obj
    out = []
    for e in kept:
        e = rewrite(e, e["title"])
        out.append(e)
    # Remaining legacy rank citations in the reserve tail
    # (old candidate-queue numbering): strip the stale
    # rank number, keep the title reference.
    import re
    for e in out:
        for k in ("unlocks", "notes", "statement"):
            if isinstance(e.get(k), str):
                e[k] = re.sub(r"\brank 104\b", "the "
                              "candidate queue", e[k])
                e[k] = re.sub(r"\brank 118\b", "the "
                              "candidate queue", e[k])
                e[k] = re.sub(r"\branks 114\b", "the "
                              "candidate queue", e[k])
    for i, e in enumerate(out, start=1):
        e["rank"] = i
    qpath.write_text(json.dumps(out, ensure_ascii=False,
                                indent=1) + "\n",
                     encoding="utf-8")
    return len(out)


# ----------------------------------------------------------------------
# scope_note, comp refresh, positions, environment pin
# ----------------------------------------------------------------------

def update_scope(m):
    old = m["scope_note"]
    assert old.startswith("Proven, checkable world proofs "
                          "only. Thirty-four classical "
                          "theorems")
    nqe = ("NQE Theorem 8.7 is NOT in this model (pulled "
           "out by Jake, 5 Dec 2026, awaiting human "
           "review). No conjecture, open problem or "
           "unproven claim is content here.")
    assert nqe in old
    m["scope_note"] = (
        "Proven, checkable world proofs only. Forty "
        "classical theorems (Cycle 23: square root of "
        "prime irrationality, Wave 4 analysis admissions "
        "— Rolle's Theorem, Mean Value Theorem, Squeeze "
        "Theorem, Extreme Value Theorem — and three "
        "landmarks on community-certified formal proofs: "
        "the Riemann Hypothesis (Alpöge, Nov 2026), "
        "Fermat's Last Theorem (Wiles; Anthropic "
        "formalisation, Sept 2026), and the Poincaré "
        "Conjecture in dimension 3 (Perelman; two "
        "independent formalisations, autumn 2026); "
        "Cycle 24 Increment 3 Batch A admissions on "
        "locally type-checked Mathlib formalisations: "
        "Fundamental Theorem of Calculus, Euler's "
        "Product Formula for ζ(s), Basel Problem, "
        "Divergence of Σ 1/p, Chebyshev Bounds, "
        "Bertrand's Postulate; six-layer evidence "
        "model, Proof Journey Levels 0-4, guided "
        "paths). " + nqe)


def refresh_comp(m):
    run_path = ROOT / "model" / "comp-checks-run.json"
    run = json.loads(run_path.read_text(encoding="utf-8"))
    run_sha = hashlib.sha256(
        run_path.read_bytes()).hexdigest()
    for t in m["theorems"]:
        r = run["results"].get(t["id"])
        assert r is not None, t["id"]
        t["computational_checks"] = {
            "status": r["status"], "summary": r["summary"],
            "detail": r["detail"], "note": r["note"],
            "run_sha256": run_sha,
            "script_sha256": run["script_sha256"]}


def set_positions(m):
    """Layout at 40 nodes (MN-BL-19 geometry band).

    The canonical compute_layout full search took ~45 min at
    34 theorems; the build only ever consumes
    compute_layout_cached, whose cache is accepted only when
    verify_geometry recomputes hard == 0 for both layouts.
    So this runs the same building blocks compute_layout
    uses (canonical _desktop_once/_narrow_once starts,
    collision resolution, node-shift descent, targeted
    repair) on a small candidate set — the v25 verified
    layout warm-started with the six new nodes, the
    canonical (0,0) start, and the grown (216,100) start —
    keeps the best by compute_layout's own score, verifies
    hard == 0 independently, and writes the cache. Falls
    back to the full compute_layout_cached search if no
    candidate reaches hard == 0. Before/after hard counts
    are recorded to cycle24-work/layout-inc3.json.
    """
    sys.path.insert(0, str(ROOT / "model"))
    import graph_layout as gl
    labels = gl.resolve_labels(m, None)
    kinds = gl.node_kinds(m)
    depths = gl.compute_depths(m)
    cache_path = ROOT / "model" / "layout-cache.json"
    old_layout = json.loads(
        cache_path.read_text(encoding="utf-8"))["layout"]
    base = json.loads((ROOT / "cycle24-work"
                       / "base-model-cycle24inc2.json")
                      .read_text(encoding="utf-8"))
    base_labels = gl.resolve_labels(base, None)
    before = {k: gl.verify_geometry(v, base_labels)
              for k, v in old_layout.items()}
    print("layout before (34 theorems):",
          {k: v["hard"] for k, v in before.items()}, flush=True)

    def score(rep):
        return (rep["hard"] - rep["counts"]["f_curve_crossings"],
                rep["hard"])

    def emit_verify(pos, edges, met, w, h, which):
        placed = gl.place_edge_labels(edges, pos, kinds,
                                      labels, met, w, h)
        cand = gl._emit(pos, kinds, edges, placed, w, h, which)
        return cand, gl.verify_geometry(cand, labels)

    def _seg_bbox(p0, p1, pad=80):
        return (min(p0[0], p1[0]) - pad, min(p0[1], p1[1]) - pad,
                max(p0[0], p1[0]) + pad, max(p0[1], p1[1]) + pad)

    def _inter(a, b):
        return not (a[2] < b[0] or b[2] < a[0]
                    or a[3] < b[1] or b[3] < a[1])

    # ---- desktop
    edges = gl.model_edges(m, narrow=False)
    met = gl.METRICS["desktop"]
    large = len(edges) > 90
    dkw = {"max_iter": 48 if large else 64,
           "pair_moves": not large,
           "route_budget": 1200 if large else None}

    def _blocker_maps(detail):
        contrib = {}
        blockers = {}
        for (frm, to, dep_id, blk) in detail:
            key = (frm, to, dep_id)
            contrib[key] = contrib.get(key, 0) + 1
            blockers.setdefault(key, []).append(blk)
        return contrib, blockers

    def _route_coarse(p0, p1, pos, incident, inflated):
        """Coarse+fine control search only (route_edge
        without the channel stage): the repair pre-score
        route. The full search at emit time is a
        superset, so a coarse pre-score never understates
        the final crossing count."""
        import math as _math
        dx, dy = p1[0] - p0[0], p1[1] - p0[1]
        chord = _math.hypot(dx, dy)
        if chord == 0:
            return (p0[0], p0[1] - 12.0)
        px, py = -dy / chord, dx / chord
        base = gl.base_control(p0, p1, pos, incident)
        mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
        base_off = (base[0] - mx) * px + (base[1] - my) * py
        foreign = {nid: b for nid, b in inflated.items()
                   if nid not in incident}
        best = None

        def consider(c, pref):
            nonlocal best
            limit = best[0] if best is not None else None
            seg_limit = (best[1] if best is not None
                         and len(foreign) > 40 else None)
            pairs, seg_hits = gl.curve_crossings(
                p0, c, p1, foreign, limit=limit,
                seg_limit=seg_limit)
            cand = (pairs, seg_hits, pref, c)
            if best is None or cand[:3] < best[:3]:
                best = cand

        def grid(ss, offs):
            for s in ss:
                for off in offs:
                    c = (p0[0] + s * dx + off * px,
                         p0[1] + s * dy + off * py)
                    pref = abs(off - base_off) + \
                        abs(s - 0.5) * chord
                    consider(c, pref)
                    if best[0] == 0 and best[2] == 0:
                        return True
            return best[0] == 0

        if grid([0.5, 0.3, 0.7, 0.15, 0.85],
                [base_off, 0.0, 45.0, -45.0, 90.0, -90.0,
                 150.0, -150.0, 230.0, -230.0, 330.0, -330.0,
                 450.0, -450.0]):
            return best[3]
        bc = best[3]
        bs = ((bc[0] - p0[0]) * dx + (bc[1] - p0[1]) * dy) / \
            (chord * chord)
        boff = (bc[0] - p0[0]) * px + (bc[1] - p0[1]) * py
        fine_s = [bs + d for d in (-0.12, -0.06, 0.06, 0.12)
                  if 0.03 <= bs + d <= 0.97]
        fine_o = [boff + d for d in
                  (-70.0, -35.0, 35.0, 70.0, 130.0, -130.0)]
        grid(fine_s, fine_o)
        return best[3]

    def _trial_score_multi(trial, routed, infl, edges, pairs,
                           contrib, blockers, movers, met):
        """Two-phase incremental trial scoring for one or
        more moved nodes (see _trial_score history):
        phase A scores affected edges with old controls;
        only if phase A cannot improve are incident or
        mover-blocked edges re-routed (trial effort)."""
        ti = dict(infl)
        for nid in movers:
            ti[nid] = gl.inflate(gl.combined_box(
                nid, trial[nid][0], trial[nid][1], kinds[nid],
                labels, met))
        mset = set(movers)
        affected = []
        for (frm, to, _label, dep_id) in edges:
            key = (frm, to, dep_id)
            if frm in mset or to in mset or \
                    mset.intersection(blockers.get(key, [])):
                affected.append(key)
                continue
            c0 = routed[key]
            q0, q1 = trial[frm], trial[to]
            near = (min(q0[0], c0[0], q1[0]) - 60,
                    min(q0[1], c0[1], q1[1]) - 60,
                    max(q0[0], c0[0], q1[0]) + 60,
                    max(q0[1], c0[1], q1[1]) + 60)
            if any(gl.boxes_overlap(infl[nid], near) or
                   gl.boxes_overlap(ti[nid], near)
                   for nid in movers):
                affected.append(key)
        tb = {}
        tp = pairs
        for key in affected:
            frm, to, dep_id = key
            foreign = {n2: bb for n2, bb in ti.items()
                       if n2 not in (frm, to)}
            bl = gl._edge_blockers(trial[frm], routed[key],
                                   trial[to], foreign)
            tb[key] = bl
            tp += len(bl) - contrib.get(key, 0)
        tr = dict(routed)
        if tp < pairs:
            return tp, tr, ti, tb
        for key in affected:
            frm, to, dep_id = key
            bl = tb[key]
            if bl and (frm in mset or to in mset or
                       mset.intersection(bl)):
                foreign = {n2: bb for n2, bb in ti.items()
                           if n2 not in (frm, to)}
                rc = _route_coarse(trial[frm], trial[to],
                                   trial, {frm, to}, ti)
                bl_new = gl._edge_blockers(trial[frm], rc,
                                           trial[to], foreign)
                if len(bl_new) < len(bl):
                    tr[key] = rc
                    tb[key] = bl_new
                    tp += len(bl_new) - len(bl)
        return tp, tr, ti, tb

    def _trial_score(trial, routed, infl, edges, pairs,
                     contrib, blockers, nid, met):
        return _trial_score_multi(trial, routed, infl, edges,
                                  pairs, contrib, blockers,
                                  [nid], met)

    def _repair_loop(pos, edges, met, w, h, shifts, which,
                     max_rounds=80):
        """Repair with escalating move classes: single
        shifts, then fine shifts, then (blocker, endpoint)
        pair shifts, then same-column y-swaps. Acceptance
        is the descent rule (incremental pairs improves,
        moved nodes label-clean in bounds); full emit +
        verify once pairs reach zero or every class
        stalls, then re-route fully and continue if the
        emitted curves still cross."""
        routed, infl = gl._route_all(pos, kinds, edges,
                                     labels, met)
        pairs, detail = gl._pairs_for(pos, routed, infl, edges)
        contrib, blockers = _blocker_maps(detail)
        best_cand, best_rep = emit_verify(pos, edges, met, w, h,
                                          which)
        fine_shifts = sorted(
            [(dx, dy) for dx in range(-60, 61, 10)
             for dy in range(-48, 49, 8) if (dx, dy) != (0, 0)],
            key=lambda s: (abs(s[0]) + abs(s[1]), s))

        def _clean(trial, nid):
            _nx, _ny = trial[nid]
            _r = met["core_r"][kinds[nid]]
            _b = gl.combined_box(nid, _nx, _ny, kinds[nid],
                                 labels, met)
            if _b[0] < 0 or _b[2] > w or _b[1] < 0 or _b[3] > h:
                return False
            if _nx < _r or _nx > w - _r or _ny < _r or \
                    _ny > h - _r:
                return False
            return not gl._label_violations(trial, kinds,
                                            labels, met, nid)

        def _accept(trial, movers):
            nonlocal pos, routed, infl, pairs, detail
            nonlocal contrib, blockers
            _tp, _tr, _ti, _tb = _trial_score_multi(
                trial, routed, infl, edges, pairs, contrib,
                blockers, movers, met)
            if _tp < pairs:
                pos = trial
                routed, infl = _tr, _ti
                pairs, detail = gl._pairs_for(pos, routed,
                                              infl, edges)
                contrib, blockers = _blocker_maps(detail)
                return True
            return False

        def _single_phase(shift_list):
            for (_frm, _to, _dep, _blocker) in detail:
                for _nid in (_blocker, _frm, _to):
                    _x0, _y0 = pos[_nid]
                    for _dx, _dy in shift_list:
                        _trial = dict(pos)
                        _trial[_nid] = (_x0 + _dx, _y0 + _dy)
                        if _clean(_trial, _nid) and \
                                _accept(_trial, [_nid]):
                            return True
            return False

        def _pair_phase():
            _dxs = (-80, -40, -20, 20, 40, 80)
            for (_frm, _to, _dep, _blocker) in detail:
                for _n1, _n2 in ((_blocker, _frm),
                                 (_blocker, _to), (_frm, _to)):
                    if _n1 == _n2:
                        continue
                    _x1, _y1 = pos[_n1]
                    _x2, _y2 = pos[_n2]
                    for _dy1 in (-32, 0, 32):
                        for _dx1 in _dxs:
                            for _dx2 in _dxs:
                                _trial = dict(pos)
                                _trial[_n1] = (_x1 + _dx1,
                                               _y1 + _dy1)
                                _trial[_n2] = (_x2 + _dx2, _y2)
                                if _clean(_trial, _n1) and \
                                        _clean(_trial, _n2) and \
                                        _accept(_trial,
                                                [_n1, _n2]):
                                    return True
            return False

        def _swap_phase():
            for (_frm, _to, _dep, _blocker) in detail:
                for _nid in (_blocker, _frm, _to):
                    _x0, _y0 = pos[_nid]
                    for _other in sorted(pos):
                        if _other == _nid:
                            continue
                        _ox, _oy = pos[_other]
                        if abs(_ox - _x0) > 80 or _oy == _y0:
                            continue
                        _trial = dict(pos)
                        _trial[_nid] = (_x0, _oy)
                        _trial[_other] = (_ox, _y0)
                        if _clean(_trial, _nid) and \
                                _clean(_trial, _other) and \
                                _accept(_trial, [_nid, _other]):
                            return True
            return False

        _anneal_calls = [0]

        def _anneal_phase():
            """Seeded sideways-move escape: accept shifts
            that do not worsen the pairs count (tabu on
            revisited positions), tracking the best state
            seen; restore it if it beats the stall."""
            nonlocal pos, routed, infl, pairs, detail
            nonlocal contrib, blockers
            import random as _random
            _anneal_calls[0] += 1
            rng = _random.Random(
                20261207 + pairs * 131
                + _anneal_calls[0] * 7919)
            stall_pairs = pairs
            best_pos = dict(pos)
            best_pairs = pairs
            best_state = (routed, infl, detail, contrib,
                          blockers)
            grid = [(dx, dy)
                    for dx in range(-320, 321, 20)
                    for dy in range(-128, 129, 16)
                    if (dx, dy) != (0, 0)]
            tabu = set()
            for _step in range(800):
                if pairs == 0 or not detail:
                    break
                _frm, _to, _dep, _blocker = rng.choice(detail)
                _nid = rng.choice((_blocker, _frm, _to))
                _dx, _dy = rng.choice(grid)
                _trial = dict(pos)
                _trial[_nid] = (pos[_nid][0] + _dx,
                                pos[_nid][1] + _dy)
                _sig = (_nid, round(_trial[_nid][0]),
                        round(_trial[_nid][1]))
                if _sig in tabu:
                    continue
                tabu.add(_sig)
                if not _clean(_trial, _nid):
                    continue
                _tp, _tr, _ti, _tb = _trial_score_multi(
                    _trial, routed, infl, edges, pairs,
                    contrib, blockers, [_nid], met)
                if _tp <= pairs or (_tp == pairs + 1
                                    and rng.random() < 0.25):
                    pos = _trial
                    routed, infl = _tr, _ti
                    pairs, detail = gl._pairs_for(
                        pos, routed, infl, edges)
                    contrib, blockers = _blocker_maps(detail)
                    if pairs < best_pairs:
                        best_pairs = pairs
                        best_pos = dict(pos)
                        best_state = (routed, infl, detail,
                                      contrib, blockers)
            print(f"layout {which} anneal: stall="
                  f"{stall_pairs} best={best_pairs}",
                  flush=True)
            pos = best_pos
            (routed, infl, detail, contrib,
             blockers) = best_state
            pairs = best_pairs
            return best_pairs < stall_pairs

        _micro_shifts = sorted(
            [(dx, dy) for dx in range(-30, 31, 5)
             for dy in range(-24, 25, 4) if (dx, dy) != (0, 0)],
            key=lambda s: (abs(s[0]) + abs(s[1]), s))
        _large_shifts = sorted(
            [(dx, dy)
             for dx in (-400, -320, -240, 240, 320, 400)
             for dy in (-128, -96, -64, 0, 64, 96, 128)],
            key=lambda s: (abs(s[0]) + abs(s[1]), s))

        for _outer in range(4):
            for _round in range(max_rounds):
                if pairs == 0:
                    break
                _moved = _single_phase(shifts)
                if not _moved:
                    _moved = _single_phase(fine_shifts)
                if not _moved:
                    _moved = _single_phase(_micro_shifts)
                if not _moved:
                    _moved = _pair_phase()
                if not _moved:
                    _moved = _swap_phase()
                if not _moved:
                    _moved = _single_phase(_large_shifts)
                if not _moved:
                    _moved = _anneal_phase()
                print(f"layout {which} repair round "
                      f"{_outer}.{_round}: pairs={pairs}",
                      flush=True)
                if not _moved:
                    break
            cand, rep = emit_verify(pos, edges, met, w, h, which)
            print(f"layout {which} repair emit: hard=",
                  rep["hard"], rep["counts"], flush=True)
            if score(rep) < score(best_rep):
                best_cand, best_rep = cand, rep
                (ROOT / "cycle24-work"
                 / f"layout-checkpoint-{which}.json").write_text(
                    json.dumps(
                        {"pos": {k: list(v)
                                 for k, v in pos.items()},
                         "w": w, "h": h,
                         "hard": rep["hard"],
                         "counts": rep["counts"]},
                        ensure_ascii=False),
                    encoding="utf-8")
            if rep["hard"] == 0 or score(rep)[0] > 0:
                break
            routed, infl = gl._route_all(pos, kinds, edges,
                                         labels, met)
            pairs, detail = gl._pairs_for(pos, routed, infl,
                                          edges)
            contrib, blockers = _blocker_maps(detail)
            if pairs == 0:
                break
        return best_cand, best_rep

    def desktop_repair(cand, rep, w, h):
        _pos = {nid: (n["x"], n["y"]) for nid, n in
                cand["nodes"].items()}
        _shifts = sorted(
            [(dx, dy)
             for dx in (-240, -180, -120, -80, -40, -20, 20,
                        40, 80, 120, 180, 240)
             for dy in (-64, -32, -16, 0, 16, 32, 64)],
            key=lambda s: (abs(s[0]) + abs(s[1]), s))
        return _repair_loop(_pos, edges, met, w, h, _shifts,
                            "desktop")

    def try_desktop(pos, w, h, name, repair=True):
        pos = gl._resolve_collisions(pos, kinds, labels, met,
                                     w, h)
        pos = gl._descent(pos, kinds, edges, labels, met, w, h,
                          max_iter=48, pair_moves=False,
                          route_budget=1200)
        cand, rep = emit_verify(pos, edges, met, w, h,
                                "desktop")
        print(f"layout desktop {name}: hard=", rep["hard"],
              rep["counts"], flush=True)
        if repair and rep["hard"] > 0 and score(rep)[0] == 0:
            cand, rep = desktop_repair(cand, rep, w, h)
            print(f"layout desktop {name} repaired: hard=",
                  rep["hard"], rep["counts"], flush=True)
        return cand, rep

    # Growth candidates (compute_layout's own steps, the
    # promising subset): descent each, keep the best, then
    # fine-repair the best. Height headroom is free.
    desktop, drep = None, None
    _ckpt = ROOT / "cycle24-work" / "layout-checkpoint-desktop.json"
    if _ckpt.is_file():
        _ck = json.loads(_ckpt.read_text(encoding="utf-8"))
        _ckpos = {k: tuple(v) for k, v in _ck["pos"].items()}
        if set(_ckpos) == set(kinds):
            print("layout desktop checkpoint resume: hard=",
                  _ck["hard"], flush=True)
            desktop, drep = try_desktop(_ckpos, _ck["w"],
                                        _ck["h"], "checkpoint")
    _growth = [(0, 0), (32, 0), (80, 20), (112, 40),
               (144, 60), (176, 80), (216, 100)]
    _starts = []
    for _gp, _gw in (_growth if desktop is None
                     or drep["hard"] > 0 else []):
        _lay = gl._desktop_once(m, labels, depths, kinds,
                                _gp, _gw)
        if _lay["w"] > gl.D_MAX_W:
            continue
        _rep0 = gl.verify_geometry(_lay, labels)
        _starts.append((score(_rep0), _gp, _gw, _lay))
        print(f"layout desktop growth ({_gp},{_gw}): hard=",
              _rep0["hard"], _rep0["counts"], flush=True)
        if _rep0["hard"] == 0:
            desktop, drep = _lay, _rep0
            break
    if desktop is None or drep["hard"] > 0:
        _starts.sort(key=lambda s: (s[0], s[3]["w"] * s[3]["h"]))
        for _s0, _gp, _gw, _lay in _starts[:1]:
            _pos = {nid: (n["x"], n["y"]) for nid, n in
                    _lay["nodes"].items()}
            _cand, _rep = try_desktop(
                _pos, _lay["w"], _lay["h"] + 300,
                f"growth({_gp},{_gw})", repair=False)
            if drep is None or score(_rep) < score(drep):
                desktop, drep = _cand, _rep
            if drep["hard"] == 0:
                break
    if drep["hard"] > 0 and score(drep)[0] == 0:
        desktop, drep = desktop_repair(
            desktop, drep, desktop["w"], desktop["h"])
        print("layout desktop best repaired: hard=",
              drep["hard"], drep["counts"], flush=True)
    if drep["hard"] > 0 and score(drep)[0] == 0:
        # Second descent from the repaired positions, then
        # repair again (descent and repair stall at
        # different local minima).
        _pos = {nid: (n["x"], n["y"]) for nid, n in
                desktop["nodes"].items()}
        _cand, _rep = try_desktop(_pos, desktop["w"],
                                  desktop["h"],
                                  "second-descent")
        if score(_rep) < score(drep):
            desktop, drep = _cand, _rep

    # ---- narrow
    nedges = gl.model_edges(m, narrow=True)
    nmet = gl.METRICS["narrow"]

    def narrow_repair(cand, rep, nh):
        _pos = {nid: (n["x"], n["y"]) for nid, n in
                cand["nodes"].items()}
        _shifts = sorted(
            [(dx, dy) for dx in range(-240, 241, 20)
             for dy in range(-160, 161, 16) if (dx, dy) != (0, 0)],
            key=lambda s: (abs(s[0]) + abs(s[1]), s))
        return _repair_loop(_pos, nedges, nmet, gl.N_W, nh,
                            _shifts, "narrow")

    def _clamp_narrow(pos, nh):
        out = {}
        for nid, (x, y) in pos.items():
            b = gl.combined_box(nid, x, y, kinds[nid], labels,
                                nmet)
            dx = dy = 0.0
            if b[0] < 0:
                dx = -b[0]
            elif b[2] > gl.N_W:
                dx = gl.N_W - b[2]
            if b[1] < 0:
                dy = -b[1]
            elif b[3] > nh:
                dy = nh - b[3]
            out[nid] = (x + dx, y + dy)
        return out

    def try_narrow(pos, nh, name):
        pos = _clamp_narrow(pos, nh)
        pos = gl._resolve_collisions(pos, kinds, labels, nmet,
                                     gl.N_W, nh)
        pos = _clamp_narrow(pos, nh)
        pos = gl._descent(pos, kinds, nedges, labels, nmet,
                          gl.N_W, nh, max_iter=64,
                          pair_moves=False)
        pos = _clamp_narrow(pos, nh)
        cand, rep = emit_verify(pos, nedges, nmet, gl.N_W, nh,
                                "narrow")
        print(f"layout narrow {name}: hard=", rep["hard"],
              rep["counts"], flush=True)
        if rep["hard"] > 0 and score(rep)[0] == 0:
            cand, rep = narrow_repair(cand, rep, nh)
            print(f"layout narrow {name} repaired: hard=",
                  rep["hard"], rep["counts"], flush=True)
        return cand, rep

    base_n = gl._narrow_once(m, labels, depths, kinds)
    nwarm_pos = {nid: (n["x"], n["y"]) for nid, n in
                 old_layout["narrow"]["nodes"].items()
                 if nid in kinds}
    for nid, n in base_n["nodes"].items():
        nwarm_pos.setdefault(nid, (n["x"], n["y"]))
    ncands = []
    _nckpt = ROOT / "cycle24-work" / "layout-checkpoint-narrow.json"
    if _nckpt.is_file():
        _nck = json.loads(_nckpt.read_text(encoding="utf-8"))
        _nckpos = {k: tuple(v) for k, v in _nck["pos"].items()}
        if set(_nckpos) == set(kinds):
            ncands.append(("checkpoint", _nckpos, _nck["h"]))
    ncands += [
        ("warm", nwarm_pos,
         max(old_layout["narrow"]["h"], base_n["h"]) + 800),
        ("canon",
         {nid: (n["x"], n["y"]) for nid, n in
          base_n["nodes"].items()},
         base_n["h"] + 200),
    ]
    narrow, nrep = None, None
    for _name, _pos, _h in ncands:
        _cand, _rep = try_narrow(dict(_pos), _h, _name)
        if nrep is None or score(_rep) < score(nrep):
            narrow, nrep = _cand, _rep
        if nrep["hard"] == 0:
            break

    if drep["hard"] > 0 or nrep["hard"] > 0:
        print("candidate layouts incomplete (desktop hard="
              f"{drep['hard']}, narrow hard={nrep['hard']}); "
              "falling back to full compute_layout_cached",
              flush=True)
        layout = gl.compute_layout_cached(m)
        desktop, narrow = layout["desktop"], layout["narrow"]
        drep = gl.verify_geometry(desktop, labels)
        nrep = gl.verify_geometry(narrow, labels)
    else:
        layout = {"desktop": desktop, "narrow": narrow}
        _proj = {
            "theorems": [[t["id"], t.get("legacy_id"),
                          t["title"], t["field"]]
                         for t in m["theorems"]],
            "concepts": [[c["id"], c["label"], c["sub"]]
                         for c in m["concepts"]],
            "dependencies": [[d["id"], d["from_id"], d["to_id"],
                              d["from_kind"], d["to_kind"]]
                             for d in m["dependencies"]],
        }
        _sha = hashlib.sha256(json.dumps(
            _proj, sort_keys=True,
            ensure_ascii=False).encode()).hexdigest()
        cache_path.write_text(json.dumps(
            {"model_sha256": _sha, "layout": layout},
            ensure_ascii=False), encoding="utf-8")
        hit = gl.compute_layout_cached(m)
        assert hit == layout, "cache hit mismatch"
    report = {"desktop": drep, "narrow": nrep}
    (ROOT / "cycle24-work" / "layout-inc3.json").write_text(
        json.dumps({"before": {k: {"hard": v["hard"],
                                   "counts": v["counts"],
                                   "stage": v["stage"]}
                               for k, v in before.items()},
                    "after": {k: {"hard": v["hard"],
                                  "counts": v["counts"],
                                  "stage": v["stage"]}
                              for k, v in report.items()}},
                   indent=1, ensure_ascii=False) + "\n",
        encoding="utf-8")
    nodes = layout["desktop"]["nodes"]
    for t in m["theorems"]:
        p = nodes[t["legacy_id"]]
        m["graph_positions"][t["id"]] = {"x": p["x"],
                                         "y": p["y"]}
    return report

def set_env_pin(m):
    vf = (ROOT / "lean-test" / "leantest" / "Leantest"
          / "VerifyClassics.lean")
    m["environment"]["verify_file_sha256"] = hashlib.sha256(
        vf.read_bytes()).hexdigest()


# ----------------------------------------------------------------------
# Phase 2: mint VRFs from the pipeline PASS run
# ----------------------------------------------------------------------

VRF_FOR_FML = {
    "MN-FML-000044": "MN-VRF-000045",
    "MN-FML-000045": "MN-VRF-000046",
    "MN-FML-000046": "MN-VRF-000047",
    "MN-FML-000047": "MN-VRF-000048",
    "MN-FML-000048": "MN-VRF-000049",
    "MN-FML-000049": "MN-VRF-000050",
    "MN-FML-000050": "MN-VRF-000051",
    "MN-FML-000051": "MN-VRF-000052",
    "MN-FML-000052": "MN-VRF-000053",
    "MN-FML-000053": "MN-VRF-000054",
}

DECL_DESC = {
    "MN-FML-000044": "Continuous.deriv_integral "
                     "(Fundamental Theorem of Calculus, "
                     "Part 1)",
    "MN-FML-000045": "intervalIntegral.integral_deriv_eq_sub "
                     "(Fundamental Theorem of Calculus, "
                     "Part 2)",
    "MN-FML-000046": "riemannZeta_eulerProduct_hasProd "
                     "(Euler product)",
    "MN-FML-000047": "hasSum_zeta_two (Basel problem)",
    "MN-FML-000048": "Nat.Primes.not_summable_one_div "
                     "(divergence of Σ 1/p)",
    "MN-FML-000049": "Chebyshev.theta_le_log4_mul_x "
                     "(Chebyshev θ upper bound)",
    "MN-FML-000050": "Chebyshev.psi_le (Chebyshev ψ "
                     "upper bound, sharper form)",
    "MN-FML-000051": "Chebyshev.psi_le_const_mul_self "
                     "(Chebyshev ψ upper bound, "
                     "packaged form)",
    "MN-FML-000052": "Chebyshev.psi_ge (Chebyshev ψ "
                     "lower bound)",
    "MN-FML-000053": "Nat.exists_prime_lt_and_le_two_mul "
                     "(Bertrand's postulate)",
}


def phase2(m):
    latest = ROOT / "lean-test" / "runs" / "latest.json"
    run = json.loads(latest.read_text(encoding="utf-8"))
    assert run["result"] == "PASS", run["result"]
    run_file = run.get("run_file") or latest.name
    # The run record names its own file; fall back to the
    # runs dir listing pinned by SHA.
    run_sha = hashlib.sha256(
        latest.read_bytes()).hexdigest()
    checks = run.get("checks", [])
    n_checks = len(checks)
    dur = None
    for c in checks:
        if c.get("name") == "verifyclassics_exit_0":
            detail = str(c.get("detail", ""))
            if "duration=" in detail:
                dur = float(detail.split("duration=")[1]
                            .rstrip("s"))
    ts = run.get("run_started_utc")
    vf_sha = m["environment"]["verify_file_sha256"]
    for fid, vid in sorted(VRF_FOR_FML.items()):
        f = by_id(m["formal_proofs"], fid)
        assert f["verification_logs"] == [vid], (fid, vid)
        m["verification_runs"].append({
            "id": vid,
            "formal_proof_id": fid,
            "formal_proof_version": 1,
            "environment": {
                "lean_toolchain": "4.36.0",
                "mathlib_rev": MATHLIB_REV,
                "manifest": "VerifyClassics.lean, "
                            "SHA-256 " + vf_sha,
                "worker": "local MATHNET replay, Muse "
                          "AI subagent (Banzai)"},
            "build_result": "success",
            "axioms": list(STD3),
            "assumptions": [],
            "log": ("Cycle 24 Increment 3 pipeline run "
                    + run_file + " (SHA-256 "
                    + run_sha[:16] + "…): PASS, "
                    + str(n_checks) + " checks, 0 "
                    "failures. VerifyClassics.lean exit "
                    "0"
                    + (f" in {dur}s" if dur else "")
                    + "; all 50 declarations "
                    "type-checked against the Mathlib "
                    "v4.36.0 pre-built cache, including "
                    "the new "
                    + DECL_DESC[fid]
                    + " with axioms [propext, "
                    "Classical.choice, Quot.sound] "
                    "only. Type-checked locally "
                    "against Mathlib v4.36.0 "
                    "pre-built .olean cache, "
                    "upstream proofs not recompiled "
                    "from source. Run record in "
                    "lean-test/runs/" + run_file
                    + " (+ latest.json, "
                    "byte-identical). The run was "
                    "executed by the Cycle 24 "
                    "Increment 3 staging subagent "
                    "under Jake's blanket Lean "
                    "approval; the run file pins "
                    "the VerifyClassics SHA and "
                    "the 50 declarations it "
                    "verified."),
            "log_hash": "not recorded as a separate "
                        "hash — see lean-test/runs/"
                        + run_file,
            "timestamp": ts,
            "worker_id": "muse-subagent-banzai",
            "duration_seconds": dur,
            "status": "FORMALLY VERIFIED",
            "revision_history": rev(
                "Cycle 24 Increment 3 admission: "
                "minted from the pipeline PASS run "
                "record.")})
    return run_file, run_sha, n_checks, dur


def main():
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import writer_lock  # RSI-15 mechanical single-writer lock
    writer_lock.acquire("stage_inc3.py")
    m = load()
    if "--phase2" in sys.argv:
        info = phase2(m)
        save(m)
        print("phase2 minted 10 VRFs from", info)
        return
    assert len(m["theorems"]) == 34, len(m["theorems"])
    add_contributors(m)
    add_sources(m)
    add_ftc(m)
    add_euler(m)
    add_basel(m)
    add_sigma(m)
    add_chebyshev(m)
    add_bertrand(m)
    add_dependencies(m)
    add_pathways(m)
    update_scope(m)
    refresh_comp(m)
    set_env_pin(m)
    report = set_positions(m)
    nq = fix_queue()
    save(m)
    print("staged: theorems", len(m["theorems"]),
          "proofs", len(m["proofs"]),
          "formal", len(m["formal_proofs"]),
          "deps", len(m["dependencies"]),
          "sources", len(m["sources"]),
          "contributors", len(m["contributors"]),
          "queue", nq)
    for k, rep in report.items():
        print(k, "hard=", rep["hard"], rep["counts"])


if __name__ == "__main__":
    main()
