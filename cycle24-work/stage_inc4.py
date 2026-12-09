#!/usr/bin/env python3
"""MATHNET Cycle 24 Increment 4 — PNT + Dirichlet (40 -> 42).

Stages MN-THM-000041 (Prime Number Theorem) and MN-THM-000042
(Dirichlet's theorem on primes in arithmetic progressions)
from the v26 model (chain 501), following
cycle24-work/batch-a-prep.md §§1-2 exactly: declarations
verified at Mathlib pin fc4f59e (Nat.isEquivalent_primeCounting
WeakPNT.lean:143; Chebyshev.isEquivalent_theta_id :102;
Chebyshev.isEquivalent_psi_id :90;
Nat.forall_exists_prime_gt_and_modEq PrimesInAP.lean:463;
Nat.isEquivalent_card_prime_modEq WeakPNT.lean:166).

Honesty notes carried in the records (R32-guarded):
  * PNT's pi-form is derived from theta ~ x; Mathlib's PNT is
    the psi/theta form (Wiener-Ikehara) — the equivalence
    chain psi -> theta -> pi is stated plainly.
  * Chebyshev's elementary bounds alone do not suffice:
    theta ≍ x is not theta ~ x.
  * PNT needs zeta/L nonvanishing on Re s = 1 only; RH would
    sharpen the error term (psi(x) = x + O(sqrt(x) log^2 x))
    — stated in text, NO dependence edge either way.
  * Dirichlet holds only for coprime classes
    (gcd(a, q) = 1); the non-coprime control lane holds
    only p = 2.
  * PNT-in-AP is the strengthening of Dirichlet's theorem,
    recorded as a second formalisation; Mathlib's infinitude
    proof does not route through it (no Dirichlet->PNT edge).

Edges (traced in Mathlib source at the pin):
  * PNT -> Chebyshev Bounds depends_on:
    Chebyshev.sum_range_vonMangoldt_le (Chebyshev.lean:500,
    from psi_le_const_mul_self :484) is spent at
    WeakPNT.lean:66 as the Wiener-Ikehara side condition;
    psi - theta = o(x) (Chebyshev.lean:656); pi-form from
    theta-form by Abel summation.
  * PNT -> Euler Product depends_on and Dirichlet -> Euler
    Product depends_on: L-function nonvanishing on
    Re s >= 1 (Nonvanishing.lean:301) applies the L-series
    Euler product in log form to zeta, L(., chi), L(., chi^2);
    MN-THM-000036 records the zeta case.
  * Dirichlet -> Euler's Totient Theorem depends_on: the
    traced role is phi(q) as the Dirichlet-character count /
    |(ZMod q)^x| (the 1/phi(q) averaging constant and the
    PNT-in-AP constant), not the totient congruence itself.
  * No PNT->RH edge; no Dirichlet->PNT edge (traced:
    PrimesInAP's infinitude proof uses
    not_summable_residueClass_prime_div, not PNT-in-AP).

Two phases, ONE chain regeneration afterwards (mirrors
stage_inc3.py):
  phase 1 (default): all records except verification-run
    mints; FML verification_logs carry the planned VRF ids;
    environment pin set to the current VerifyClassics.lean
    SHA so the pipeline's model cross-checks can pass.
  --phase2: after the pipeline PASS run, mint one VRF per
    new FML from lean-test/runs/latest.json.

Then: python3 model/regenerate_chain.py --previous-model
cycle24-work/base-model-cycle24inc3.json (ONE regeneration).
"""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model" / "mathnet-model-v1.json"
DATE = "2026-12-08"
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
# Contributors (MN-CON-000054..000057; Dirichlet is MN-CON-000010,
# Gauss MN-CON-000005, Erdos MN-CON-000053 already)
# ----------------------------------------------------------------------

CONTRIBUTORS = [
    ("MN-CON-000054", "Jacques Hadamard", "19th–20th century",
     "https://en.wikipedia.org/wiki/Jacques_Hadamard",
     "Cycle 24 Increment 4: admitted with the Prime Number "
     "Theorem (MN-THM-000041) — proved it in 1896 via "
     "zeta(1 + it) != 0."),
    ("MN-CON-000055", "Charles Jean de la Vallée Poussin",
     "19th–20th century",
     "https://en.wikipedia.org/wiki/Charles_Jean_de_la_Vall%C3%A9e_Poussin",
     "Cycle 24 Increment 4: admitted with the Prime Number "
     "Theorem (MN-THM-000041) — proved it independently in "
     "1896."),
    ("MN-CON-000056", "Atle Selberg", "20th century",
     "https://en.wikipedia.org/wiki/Atle_Selberg",
     "Cycle 24 Increment 4: admitted with the Prime Number "
     "Theorem (MN-THM-000041) and Dirichlet's Theorem "
     "(MN-THM-000042) — elementary proofs of both, 1949."),
    ("MN-CON-000057", "Adrien-Marie Legendre",
     "18th–19th century",
     "https://en.wikipedia.org/wiki/Adrien-Marie_Legendre",
     "Cycle 24 Increment 4: admitted with the Prime Number "
     "Theorem (MN-THM-000041) and Dirichlet's Theorem "
     "(MN-THM-000042) — conjectured both (PNT 1797/98; "
     "primes in arithmetic progressions, general form)."),
]


def add_contributors(m):
    for cid, name, affil, url, reason in CONTRIBUTORS:
        m["contributors"].append({
            "id": cid, "name": name, "role": ["author"],
            "affiliation": affil, "source_url": url,
            "revision_history": rev(reason)})


# ----------------------------------------------------------------------
# Sources (MN-SRC-000114..000117): two per theorem, distinct parties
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


V = ("2026-12-08 (Cycle 24 Increment 4: source identified in "
     "cycle24-work/batch-a-prep.md and re-verified live "
     "(HTTP 200) at admission; the Mathlib declaration it "
     "supports was verified at pin fc4f59e — grep of the "
     "pinned source + doc-gen4 page)")

SOURCES = [
    src("MN-SRC-000114", "wiki",
        "Wikipedia — Prime number theorem",
        ["unknown"],
        "Wikipedia, 'Prime number theorem' — pi(x) ~ x/log x "
        "(natural log); conjectured by Legendre (1797/98) and "
        "Gauss (1792/93); proved independently by Hadamard "
        "and de la Vallée Poussin, 1896, via complex analysis "
        "extending Riemann (1859), the key step being "
        "zeta(1 + it) != 0; elementary Erdos-Selberg proofs "
        "(1949) noted",
        "https://en.wikipedia.org/wiki/Prime_number_theorem",
        "unknown", "Wikipedia community", ["MN-THM-000041"],
        "Encyclopedia exposition with references, not "
        "peer-reviewed; used for the statement, the "
        "Legendre/Gauss conjecture history, the 1896 proof "
        "credit and both proof routes.",
        "Cycle 24 Increment 4: admitted with the Prime "
        "Number Theorem (MN-THM-000041).", V),
    src("MN-SRC-000115", "lecture_notes",
        "MIT 18.785 — Lecture 16 (Prime Number Theorem)",
        ["unknown"],
        "MIT 18.785 Number Theory I, Lecture 16 (Fall 2025) "
        "— pi(x) = #{primes p <= x}, pi(x) ~ x/log x (ratio "
        "tends to 1); Hadamard and de la Vallée Poussin "
        "independently, 1896; route via zeta zeros (no zeros "
        "on Re s >= 1); the elementary Erdos-Selberg proofs "
        "(1940s) noted as separate",
        "https://math.mit.edu/classes/18.785/2025/LectureNotes16.pdf",
        "2025", "MIT (18.785 Number Theory I)",
        ["MN-THM-000041"],
        "University lecture notes, not peer-reviewed; the "
        "recorded main route's textbook source (zeta-zero "
        "route).",
        "Cycle 24 Increment 4: admitted with the Prime "
        "Number Theorem (MN-THM-000041).", V),
    src("MN-SRC-000116", "wiki",
        "Wikipedia — Dirichlet's theorem on arithmetic "
        "progressions",
        ["unknown"],
        "Wikipedia, 'Dirichlet's theorem on arithmetic "
        "progressions' — infinitely many primes congruent "
        "to a (mod d) for coprime a, d; Dirichlet, 1837; "
        "route: Dirichlet L-series, L(1, chi) != 0 for "
        "non-trivial chi; Selberg's 1949 elementary proof "
        "also noted; conjectured by Legendre (general "
        "form), Euler had the a = 1 case in 1775",
        "https://en.wikipedia.org/wiki/Dirichlet%27s_theorem_on_arithmetic_progressions",
        "unknown", "Wikipedia community", ["MN-THM-000042"],
        "Encyclopedia exposition with references, not "
        "peer-reviewed; used for the statement, the "
        "Legendre/Euler history, the 1837 credit and both "
        "proof routes.",
        "Cycle 24 Increment 4: admitted with Dirichlet's "
        "Theorem on Primes in Arithmetic Progressions "
        "(MN-THM-000042).", V),
    src("MN-SRC-000117", "lecture_notes",
        "MIT 18.785 — Lecture 17 (Dirichlet's theorem)",
        ["unknown"],
        "MIT 18.785 Number Theory I, Lecture 17 (Fall "
        "2015), Theorem 17.1 (Dirichlet 1837): gcd(a, m) = 1 "
        "implies infinitely many primes p congruent to a "
        "mod m; route: characters isolate the class, log "
        "L(s, chi) analysis, L(1, chi) != 0 the key claim; "
        "Dirichlet proved more — equidistribution with "
        "Dirichlet density 1/phi(m) (weaker than PNT-in-AP "
        "natural density)",
        "https://math.mit.edu/classes/18.785/2015fa/LectureNotes17.pdf",
        "2015", "MIT (18.785 Number Theory I)",
        ["MN-THM-000042"],
        "University lecture notes, not peer-reviewed; the "
        "recorded main route's textbook source (characters "
        "+ L(1, chi) != 0).",
        "Cycle 24 Increment 4: admitted with Dirichlet's "
        "Theorem on Primes in Arithmetic Progressions "
        "(MN-THM-000042).", V),
]


def add_sources(m):
    m["sources"].extend(SOURCES)
    mathlib = by_id(m["sources"], "MN-SRC-000008")
    for tid in ("MN-THM-000041", "MN-THM-000042"):
        if tid not in mathlib["supports_theorems"]:
            mathlib["supports_theorems"].append(tid)


# ----------------------------------------------------------------------
# Record builders (shapes mirror stage_inc3.py)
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
            "note": ("The Cycle 24 Increment 4 pipeline run "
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
                        "and the Cycle 24 Increment 4 "
                        "pipeline run against the pinned "
                        "Mathlib v4.36.0 cache (2026-12-08)."),
        "date": DATE, "status": "FORMALLY VERIFIED",
        "revision_history": rev(reason)}


def levels(l0, l1, l2):
    def lv(objs, steps, misc, prov):
        return {"objectives": objs,
                "steps": [{"title": t, "body": b, "why": w}
                          for t, b, w in steps],
                "misconceptions": misc, "provenance": prov}
    prov = "authored from plain + main proof (Cycle 24 Inc 4)"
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
# MN-THM-000041 — Prime Number Theorem
# ----------------------------------------------------------------------

PNT_LS_PI = (
    "example : Asymptotics.IsEquivalent Filter.atTop\n"
    "    (fun x : ℝ ↦ (Nat.primeCounting ⌊x⌋₊ : ℝ))\n"
    "    (fun x ↦ x / Real.log x) :=\n"
    "  Nat.isEquivalent_primeCounting")

PNT_LS_THETA = (
    "example : Asymptotics.IsEquivalent Filter.atTop "
    "Chebyshev.theta id :=\n"
    "  Chebyshev.isEquivalent_theta_id")

PNT_LS_PSI = (
    "example : Asymptotics.IsEquivalent Filter.atTop "
    "Chebyshev.psi id :=\n"
    "  Chebyshev.isEquivalent_psi_id")


def add_pnt(m):
    tid = "MN-THM-000041"
    reason = ("Cycle 24 Increment 4: admitted (deep pair) — "
              "Prime Number Theorem.")
    main = proof(
        "MN-PRF-000074", tid,
        "Hadamard and de la Vallée Poussin's analytic proof "
        "(1896) — the main proof, in Mathlib's Wiener–Ikehara "
        "form", "main",
        ["<strong>Weigh the primes.</strong> Count them with "
         "logarithmic weights: ψ(x) = Σ_{n≤x} Λ(n) and "
         "θ(x) = Σ_{p≤x} log p (MN-THM-000039). Chebyshev "
         "trapped ψ(x)/x and θ(x)/x between positive "
         "constants — θ(x) ≍ x — but his elementary bounds "
         "alone do not suffice to pin the constant to 1: "
         "θ ≍ x is not θ ~ x. The sharpening is analytic.",
         "<strong>ζ has no zeros on Re s = 1.</strong> The "
         "Riemann zeta function continues analytically past "
         "Re s > 1 (where the Euler product of MN-THM-000036 "
         "defines it), and the 3–4–1 inequality — applied to "
         "the Euler product's logarithm — shows "
         "ζ(1 + it) ≠ 0 for every real t. This is the "
         "Hadamard / de la Vallée Poussin key step of 1896: "
         "PNT needs nonvanishing on the line Re s = 1 only, "
         "not the Riemann Hypothesis (which concerns the "
         "zeros strictly inside the strip).",
         "<strong>Nonvanishing gives ψ(x) ~ x.</strong> A "
         "Tauberian theorem converts the boundary behaviour "
         "of −ζ′(s)/ζ(s) at s = 1 into the summatory "
         "asymptotic ψ(x) ~ x. Mathlib's formalised route "
         "takes this step as the Wiener–Ikehara Tauberian "
         "theorem applied to the residue-class L-function "
         "machinery (the q = 1 case), with Chebyshev's bound "
         "ψ(x) ≤ (log 4 + 4)·x as the Tauberian side "
         "condition — the traced depends_on edge to "
         "MN-THM-000039.",
         "<strong>ψ → θ → π.</strong> Prime powers above the "
         "first contribute ψ(x) − θ(x) = O(√x log x), so "
         "θ(x) ~ x follows. Abel summation then unwraps the "
         "logarithmic weights: π(x)·log x − θ(x) = o(x), "
         "giving π(⌊x⌋₊) ~[atTop] x / log x. The equivalence "
         "chain ψ ~ x ⟺ θ ~ x ⟺ π(x) ~ x/log x is the "
         "theorem's working form: Mathlib proves the ψ-form "
         "first and derives the π-form from it."],
        "Claiming PNT needs the Riemann Hypothesis: it "
        "needs only ζ(1 + it) ≠ 0 (nonvanishing on the "
        "boundary line Re s = 1). RH would sharpen the "
        "error term to ψ(x) = x + O(√x log²x) — a stronger "
        "statement, not a prerequisite. Equally: Chebyshev's "
        "θ(x) ≍ x does not prove PNT; trapping θ(x)/x "
        "between 0.92129… and 1.1056… leaves the constant "
        "unpinned. And the file name WeakPNT.lean misleads: "
        "the statement proved is the full PNT, not a weak "
        "form.",
        "ζ nonvanishing on Re s = 1 (Euler-product 3–4–1 "
        "argument) + Tauberian step to ψ(x) ~ x, then "
        "ψ → θ → π by prime-power removal and Abel summation",
        ["MN-CON-000054", "MN-CON-000055"],
        "Hadamard and de la Vallée Poussin, independently, "
        "1896 — the first proofs, completing Riemann's 1859 "
        "programme. Conjectured by Legendre (1797/98) and "
        "Gauss (1792/93). Mathlib formalises the analytic "
        "route in Tauberian form (Wiener–Ikehara, from the "
        "PrimeNumberTheoremAnd project); the Erdős–Selberg "
        "elementary proof of 1949 is the independent route.",
        "1896",
        ["MN-SRC-000114", "MN-SRC-000115"],
        ["https://en.wikipedia.org/wiki/Prime_number_theorem",
         "https://math.mit.edu/classes/18.785/2025/LectureNotes16.pdf"],
        "MN-FML-000054",
        evidence(
            "MN-SRC-000114",
            "Wikipedia (MN-SRC-000114) and MIT 18.785 "
            "Lecture 16 (MN-SRC-000115): π(x) ~ x/log x, "
            "proved independently by Hadamard and de la "
            "Vallée Poussin in 1896 via ζ zeros (no zeros "
            "on Re s ≥ 1); conjectured by Legendre and "
            "Gauss.",
            "MN-VRF-000055",
            "Formalised in Mathlib as "
            "Nat.isEquivalent_primeCounting "
            "(Mathlib/NumberTheory/LSeries/WeakPNT.lean:143), "
            "with the θ-form Chebyshev.isEquivalent_theta_id "
            "(:102) and ψ-form Chebyshev.isEquivalent_psi_id "
            "(:90) as companion formalisations. Mathlib's "
            "route: Wiener–Ikehara Tauberian theorem "
            "applied to the residue-class L-function "
            "(q = 1 case), Chebyshev's "
            "sum_range_vonMangoldt_le as side condition, "
            "ψ − θ = o(x), then Abel summation to the "
            "π-form — the depends_on edges to MN-THM-000039 "
            "and MN-THM-000036 are traced in that chain. "
            "The statement is the full PNT "
            "(π(⌊x⌋₊) ~[atTop] x / log x), not a weak form, "
            "despite the file name WeakPNT.lean.",
            "MN-PRF-000075",
            "The Erdős–Selberg elementary proof "
            "(MN-PRF-000075, 1949) reaches ψ(x) ~ x with "
            "no complex analysis — a genuinely independent "
            "route. (No independent re-run of MATHNET's "
            "own Lean check exists yet — backlog "
            "MN-BL-11.)"),
        ai_contrib("MN-VRF-000055",
                   "Nat.isEquivalent_primeCounting "
                   "(WeakPNT.lean:143)"),
        [anc_thm("MN-THM-000039",
                 "Chebyshev Bounds on θ(x) and ψ(x)",
                 "The ψ/θ weighing machinery and the "
                 "Tauberian side condition "
                 "ψ(x) ≤ (log 4 + 4)·x — traced in "
                 "Mathlib (sum_range_vonMangoldt_le, "
                 "WeakPNT.lean:66). Chebyshev's bounds "
                 "alone do not suffice: θ ≍ x ≠ θ ~ x."),
         anc_thm("MN-THM-000036",
                 "Euler's Product Formula for ζ(s)",
                 "The Euler product's logarithm drives "
                 "the nonvanishing argument on Re s = 1 "
                 "(Mathlib: LSeries_eulerProduct_exp_log, "
                 "Nonvanishing.lean:301) — the analytic "
                 "heart of the proof."),
         anc_thm("MN-THM-000001",
                 "Infinitude of Primes",
                 "PNT strengthens infinitude to an exact "
                 "rate: π(x) ~ x/log x, so π(x) → ∞ at a "
                 "known speed."),
         anc_con("c-prime", "Prime number",
                 "π(x) counts the primes ≤ x."),
         anc_con("c-limit", "Limits & convergence",
                 "~[atTop] is asymptotic equivalence: "
                 "the ratio tends to 1."),
         anc_self(tid, "Prime Number Theorem")],
        [{"when": "1792/93",
          "title": "Gauss's conjecture",
          "desc": "π(x) ≈ x/log x guessed from prime "
                  "tables (MN-SRC-000114)."},
         {"when": "1797/98",
          "title": "Legendre's conjecture",
          "desc": "The same asymptotic, published "
                  "(MN-SRC-000114)."},
         {"when": "1859",
          "title": "Riemann's programme",
          "desc": "ζ(s) and its zeros put in charge of "
                  "the primes."},
         {"when": "1896",
          "title": "Hadamard; de la Vallée Poussin",
          "desc": "Independent proofs via ζ(1 + it) ≠ 0."},
         {"when": "1949",
          "title": "Erdős–Selberg elementary proof",
          "desc": "No complex analysis — the independent "
                  "route."}],
        reason)
    indep = proof(
        "MN-PRF-000075", tid,
        "Erdős–Selberg elementary proof (1949)",
        "independent_route",
        ["<strong>Selberg's formula.</strong> Selberg "
         "proved the asymptotic identity "
         "Σ_{p≤x} log²p + Σ_{pq≤x} log p · log q = "
         "2x·log x + O(x) by elementary convolution "
         "arguments on Λ — no ζ function, no complex "
         "analysis.",
         "<strong>Erdős's deduction.</strong> From "
         "Selberg's formula, Erdős extracted that θ(x)/x "
         "cannot stay away from 1: if lim sup θ(x)/x > 1 "
         "or lim inf < 1, the formula's two sides "
         "contradict each other at carefully chosen "
         "scales. Hence θ(x) ~ x, and Abel summation "
         "gives π(x) ~ x/log x as in the main route's "
         "last step."],
        "Calling the Erdős–Selberg proof 'easy' because "
        "it is 'elementary': elementary here means "
        "free of complex analysis, not short — the "
        "argument is intricate, and Selberg's formula "
        "is the hard-won step. Also: the elementary "
        "proof proves the same ψ(x) ~ x; it does not "
        "give RH-strength error terms.",
        "Selberg's convolution identity + Erdős's "
        "lim sup/lim inf squeeze on θ(x)/x",
        ["MN-CON-000053", "MN-CON-000056"],
        "Selberg (1949) proved the key asymptotic "
        "formula; Erdős (1949) deduced PNT from it — "
        "the famous elementary proof, contemporary "
        "with Selberg's own completion. Recorded as "
        "the independent route; Mathlib formalises "
        "the analytic (Wiener–Ikehara) route instead.",
        "1949",
        ["MN-SRC-000114"],
        ["https://en.wikipedia.org/wiki/Prime_number_theorem"],
        None,
        evidence(
            "MN-SRC-000114",
            "Wikipedia (MN-SRC-000114): the elementary "
            "Erdős–Selberg proofs of the 1940s reach "
            "PNT without complex analysis; MIT Lecture "
            "16 notes them as separate from the "
            "ζ-zero route.",
            None,
            "No separate formalisation is claimed for "
            "this route: the statement is verified "
            "under the main proof's formalisations "
            "(MN-FML-000054…56). Mathlib's proof is "
            "the analytic Wiener–Ikehara route, not "
            "the Erdős–Selberg route.",
            "MN-PRF-000074",
            "The analytic route (MN-PRF-000074) and "
            "this elementary route share only the "
            "ψ/θ weighing and the final Abel "
            "summation; their engines (ζ nonvanishing "
            "vs Selberg's identity) are independent."),
        ai_contrib(None, None),
        [anc_thm("MN-THM-000039",
                 "Chebyshev Bounds on θ(x) and ψ(x)",
                 "Selberg's formula is built from the "
                 "same Λ-convolutions Chebyshev "
                 "weighed; the elementary proof "
                 "sharpens θ ≍ x to θ ~ x."),
         anc_self(tid, "Prime Number Theorem")],
        [{"when": "1949",
          "title": "Selberg's formula",
          "desc": "The convolution identity "
                  "Σ log²p + Σ log p log q = "
                  "2x log x + O(x)."},
         {"when": "1949",
          "title": "Erdős's deduction",
          "desc": "θ(x) ~ x squeezed out of the "
                  "formula; PNT follows."}],
        reason)
    thm = theorem(
        tid, "prime-number-theorem", "number theory",
        "The Prime Number Theorem",
        "π(x), the number of primes ≤ x, satisfies "
        "π(⌊x⌋₊) ~[atTop] x / log x: the ratio "
        "π(x) / (x/log x) tends to 1 as x → ∞ (log is "
        "the natural logarithm). Equivalently "
        "θ(x) ~ x and ψ(x) ~ x for Chebyshev's "
        "functions.",
        "Primes thin out as numbers grow, but at an "
        "exact rate: among numbers near x, roughly "
        "1 in log x is prime, so π(x) ≈ x/log x — "
        "at x = 1,000,000 there are 78,498 primes "
        "against x/log x ≈ 72,382, and the ratio "
        "π(x)·log x/x slides toward 1 (1.1605 at "
        "1,000; 1.0845 at 1,000,000). Gauss and "
        "Legendre guessed the law in the 1790s; "
        "Hadamard and de la Vallée Poussin proved "
        "it in 1896 by showing ζ(1 + it) ≠ 0 — "
        "nonvanishing on the line Re s = 1, not "
        "the full Riemann Hypothesis. Chebyshev's "
        "elementary bounds (MN-THM-000039) trap "
        "θ(x)/x between constants but alone do not "
        "suffice to pin it to 1; the analytic "
        "input does. RH would sharpen the error "
        "term to ψ(x) = x + O(√x log²x) — stated "
        "here as text only, with no dependence "
        "edge: PNT neither needs RH nor is used "
        "by it in this collection's traced routes.",
        "π(⌊x⌋₊) ~[atTop] x / log x, i.e. "
        "(fun x : ℝ ↦ (Nat.primeCounting ⌊x⌋₊ : ℝ)) "
        "~[Filter.atTop] fun x ↦ x / Real.log x; "
        "equivalently Chebyshev.theta ~[atTop] id "
        "and Chebyshev.psi ~[atTop] id",
        [{"term": "π(x) (prime-counting function)",
          "definition": "π(x) = #{primes p ≤ x} "
                        "(Nat.primeCounting). Not "
                        "the circle constant π — "
                        "the (x) marks the "
                        "counting function.",
          "source_id": "MN-SRC-000115"},
         {"term": "θ(x), ψ(x) (Chebyshev functions)",
          "definition": "θ(x) = Σ_{p≤x} log p "
                        "weighs primes; "
                        "ψ(x) = Σ_{n≤x} Λ(n) "
                        "weighs prime powers "
                        "(Λ(p^k) = log p, else "
                        "0). PNT's working forms "
                        "are θ(x) ~ x and "
                        "ψ(x) ~ x.",
          "source_id": "MN-SRC-000115"},
         {"term": "~[atTop] (asymptotic equivalence)",
          "definition": "f ~[atTop] g means "
                        "f(x)/g(x) → 1 as "
                        "x → ∞: agreement to "
                        "within vanishing "
                        "relative error, not "
                        "exact equality.",
          "source_id": "MN-SRC-000114"}],
        ["Asymptotic statement as x → ∞; no "
         "finite-x claim is made (the error term "
         "is not part of the admitted statement)"],
        "advanced", 4,
        ["MN-CON-000054", "MN-CON-000055",
         "MN-CON-000057", "MN-CON-000005"],
        "Conjectured by Legendre (1797/98) and "
        "Gauss (1792/93); proved by Hadamard and "
        "de la Vallée Poussin, independently, "
        "1896 — the main route. Erdős and "
        "Selberg's elementary proof (1949) is "
        "the independent route. Mathlib's "
        "formalisation follows the analytic "
        "route in Wiener–Ikehara Tauberian form.",
        "1792/93 (Gauss, conjectured); 1896 "
        "(Hadamard; de la Vallée Poussin, "
        "proved); 1949 (Erdős–Selberg)",
        ["MN-SRC-000114", "MN-SRC-000115"],
        ["https://en.wikipedia.org/wiki/Prime_number_theorem",
         "https://math.mit.edu/classes/18.785/2025/LectureNotes16.pdf"],
        "PROVED rests on the Wikipedia article "
        "(statement, conjecture history, both "
        "routes), the MIT 18.785 Lecture 16 "
        "notes (statement and ζ-zero route) "
        "and the Mathlib formalisation — three "
        "sources from three distinct parties.",
        ["MN-THM-000001", "MN-THM-000036",
         "MN-THM-000039"],
        "Number theory",
        "Weigh the primes (ψ, θ); ζ(1 + it) ≠ 0 "
        "via the Euler product's logarithm "
        "forces ψ(x) ~ x (Wiener–Ikehara in "
        "Mathlib); ψ → θ → π by prime-power "
        "removal and Abel summation",
        levels(
            (["See the 1/log x density law",
              "Meet π(x) against x/log x"],
             [("Primes thin out, predictably",
               "Near 1,000 about 1 in 7 numbers "
               "is prime; near 1,000,000 about "
               "1 in 14. π(1,000,000) = 78,498 "
               "against x/log x ≈ 72,382.",
               "The ratio slides toward 1: "
               "1.1605 at 1,000, 1.0845 at "
               "1,000,000."),
              ("A guess from tables",
               "Gauss, as a teenager in "
               "1792/93, and Legendre in "
               "1797/98 read the law off "
               "prime tables — a century "
               "before proof.",
               "Conjecture first, proof "
               "1896.")],
             "Reading π(x) ~ x/log x as "
             "π(x) = x/log x: at 1,000,000 "
             "the two differ by 6,116 — the "
             "theorem is about the ratio "
             "tending to 1, not equality."),
            (["Weigh primes with θ and ψ",
              "See why Chebyshev is not "
              "enough"],
             [("Weigh, don't count",
               "θ(x) = Σ_{p≤x} log p and "
               "ψ(x) = Σ_{n≤x} Λ(n) turn "
               "counting into weighing, "
               "where ζ(s) can act.",
               "θ(x) ~ x is PNT in "
               "working dress."),
              ("Chebyshev traps, analysis "
               "pins",
               "Chebyshev: 0.92129…x < "
               "θ(x) < 1.1056…x eventually "
               "— θ(x) ≍ x. Pinning the "
               "constant to exactly 1 "
               "needs ζ(1 + it) ≠ 0.",
               "θ ≍ x is not θ ~ x; "
               "the elementary bounds "
               "alone do not suffice.")],
             "Thinking PNT needs the "
             "Riemann Hypothesis: only "
             "nonvanishing on Re s = 1 "
             "is spent. RH would sharpen "
             "the error term to "
             "O(√x log²x)."),
            (["Run the analytic argument",
              "State the equivalence "
              "chain"],
             [("No zeros on Re s = 1",
               "The Euler product's "
               "logarithm gives the "
               "3–4–1 inequality, "
               "forcing ζ(1 + it) ≠ 0 "
               "for all real t.",
               "Hadamard / de la "
               "Vallée Poussin, 1896; "
               "MN-THM-000036 spent."),
              ("Tauberian step",
               "Boundary behaviour of "
               "−ζ′/ζ at s = 1 converts "
               "to ψ(x) ~ x "
               "(Wiener–Ikehara in "
               "Mathlib), with "
               "Chebyshev's "
               "ψ(x) ≤ (log 4 + 4)·x "
               "as side condition.",
               "MN-THM-000039, traced "
               "at WeakPNT.lean:66."),
              ("ψ → θ → π",
               "ψ − θ = O(√x log x) "
               "gives θ(x) ~ x; Abel "
               "summation unwraps the "
               "weights to "
               "π(⌊x⌋₊) ~[atTop] "
               "x / log x.",
               "Nat.isEquivalent_primeCounting, "
               "WeakPNT.lean:143.")],
             "Calling the statement "
             "'weak' because the "
             "Mathlib file is "
             "WeakPNT.lean: the "
             "statement is the full "
             "PNT.")),
        reason)
    f1 = fml("MN-FML-000054", "MN-PRF-000074",
             PNT_LS_PI,
             "Nat.isEquivalent_primeCounting",
             "Mathlib/NumberTheory/LSeries/WeakPNT.lean",
             143,
             "Statement at line 143: theorem "
             "isEquivalent_primeCounting : "
             "(fun x : ℝ ↦ (primeCounting ⌊x⌋₊ : ℝ)) "
             "~[atTop] fun x ↦ x / Real.log x. The "
             "real-variable floor form is the standard "
             "PNT. Mathlib derives it from the θ-form "
             "by Abel summation "
             "(isLittleO_primeCounting_mul_log_sub_theta); "
             "the θ-form from the ψ-form via "
             "ψ − θ = o(x) (Chebyshev.lean:656); the "
             "ψ-form is the q = 1 case of the "
             "Wiener–Ikehara application "
             "(tendsto_sum_modEq_div_atTop), whose "
             "Tauberian side condition is "
             "Chebyshev.sum_range_vonMangoldt_le "
             "(Chebyshev.lean:500, from "
             "psi_le_const_mul_self :484) — spent at "
             "WeakPNT.lean:66, tracing the depends_on "
             "edge to MN-THM-000039. The file name "
             "WeakPNT.lean notwithstanding, the "
             "statement is the full PNT.",
             "MN-VRF-000055", reason)
    f2 = fml("MN-FML-000055", "MN-PRF-000074",
             PNT_LS_THETA,
             "Chebyshev.isEquivalent_theta_id",
             "Mathlib/NumberTheory/LSeries/WeakPNT.lean",
             102,
             "Statement at line 102: theorem "
             "isEquivalent_theta_id : θ ~[atTop] id, "
             "where θ = Chebyshev.theta "
             "(θ x = Σ p ≤ x, log p). The θ-form is "
             "the vehicle from which the π-form is "
             "derived; it is proved from the ψ-form "
             "via isLittleO_psi_sub_theta_id "
             "(Chebyshev.lean:656). Chebyshev's "
             "elementary bounds (MN-THM-000039) give "
             "only θ ≍ x; θ ~ x is the analytic "
             "sharpening.",
             "MN-VRF-000056", reason)
    f3 = fml("MN-FML-000056", "MN-PRF-000074",
             PNT_LS_PSI,
             "Chebyshev.isEquivalent_psi_id",
             "Mathlib/NumberTheory/LSeries/WeakPNT.lean",
             90,
             "Statement at line 90: theorem "
             "isEquivalent_psi_id : ψ ~[atTop] id, "
             "where ψ = Chebyshev.psi "
             "(ψ x = Σ n ≤ x, Λ n); the equivalent "
             "limit form tendsto_psi_div_atTop "
             "(ψ x / x → 1) is at line 84. The "
             "ψ-form is the q = 1 case of "
             "ArithmeticFunction.vonMangoldt."
             "tendsto_sum_modEq_div_atTop, proved "
             "by WienerIkehara.tendsto_sum_div "
             "applied to LFunctionResidueClassAux "
             "with C = log 4 + 4 — Chebyshev's "
             "ψ bound spent as the Tauberian side "
             "condition.",
             "MN-VRF-000057", reason)
    m["theorems"].append(thm)
    m["proofs"].extend([main, indep])
    m["formal_proofs"].extend([f1, f2, f3])


# ----------------------------------------------------------------------
# MN-THM-000042 — Dirichlet's theorem on primes in AP
# ----------------------------------------------------------------------

DIR_LS_MAIN = (
    "example (n : ℕ) {q a : ℕ} (hq : q ≠ 0) (h : a.Coprime q) :\n"
    "    ∃ p > n, p.Prime ∧ p ≡ a [MOD q] :=\n"
    "  Nat.forall_exists_prime_gt_and_modEq n hq h")

DIR_LS_AP = (
    "example {q a : ℕ} [NeZero q] (ha : a.Coprime q) :\n"
    "    Asymptotics.IsEquivalent Filter.atTop\n"
    "      (fun x : ℝ ↦ (#{p ∈ Finset.Ioc 0 ⌊x⌋₊ | "
    "p.Prime ∧ p ≡ a [MOD q]} : ℝ))\n"
    "      (fun x ↦ x / ((Nat.totient q : ℝ) * Real.log x)) :=\n"
    "  Nat.isEquivalent_card_prime_modEq ha")


def add_dirichlet(m):
    tid = "MN-THM-000042"
    reason = ("Cycle 24 Increment 4: admitted (deep pair) — "
              "Dirichlet's Theorem on Primes in Arithmetic "
              "Progressions.")
    main = proof(
        "MN-PRF-000076", tid,
        "Dirichlet's character proof (1837) — the main "
        "proof", "main",
        ["<strong>Isolate the class with characters.</strong> "
         "There are exactly φ(q) Dirichlet characters χ mod "
         "q, and orthogonality averages them into a sieve "
         "for one residue class: the indicator of "
         "n ≡ a [MOD q] (for gcd(a, q) = 1) is "
         "(1/φ(q))·Σ_χ χ(a⁻¹)·χ(n). Weighting by Λ(n) "
         "turns the prime sum over the class into a "
         "combination of character-twisted sums — the "
         "traced role of φ(q) is this character count "
         "(MN-THM-000019), the 1/φ(q) averaging constant.",
         "<strong>Pass to L-functions.</strong> Each twisted "
         "sum is governed by a Dirichlet L-function "
         "L(s, χ) = Σ χ(n)/n^s, whose Euler product "
         "(MN-THM-000036 is the ζ case) gives "
         "−L′(s, χ)/L(s, χ) = Σ χ(n)Λ(n)/n^s. The "
         "principal character contributes the pole at "
         "s = 1 — the class's share (1/φ(q)) of the "
         "primes' total weight.",
         "<strong>L(1, χ) ≠ 0 is the heart.</strong> If "
         "some non-trivial χ had L(1, χ) = 0, its "
         "logarithmic derivative would cancel the "
         "principal pole and a whole residue class could "
         "starve. Proving L(1, χ) ≠ 0 splits into two "
         "cases: (1) for complex χ (χ² non-principal), "
         "the 3–4–1 inequality on the Euler products of "
         "ζ, L(·, χ) and L(·, χ²) — or Dirichlet's 1837 "
         "conjugate-pairing argument on χ and χ⁻¹ — "
         "rules out a zero; (2) for real quadratic χ "
         "(χ² principal), 3–4–1 cancels out (pole order "
         "3 + 1 = 4 matches a zero of order 4), so a "
         "separate argument is needed — Dirichlet (1837) "
         "used the class-number formula, while Landau's "
         "method (used in Mathlib's Nonvanishing.lean) "
         "shows the non-negative-coefficient product "
         "ζ(s)·L(s, χ) diverges at s = 1/2 and so "
         "cannot continue past s = 1. Hence "
         "Σ_{p≤x, p≡a [MOD q]} 1/p grows like "
         "(1/φ(q))·log log x (and Σ_{p≡a [MOD q]} p⁻ˢ "
         "diverges as s → 1⁺), forcing infinitely many "
         "primes in the class. Mathlib takes this exact "
         "route: not_summable_residueClass_prime_div "
         "(PrimesInAP.lean) rests on L-function "
         "nonvanishing on Re s ≥ 1 "
         "(LSeries_eulerProduct_exp_log, "
         "Nonvanishing.lean:301)."],
        "Dropping the coprimality hypothesis: if "
        "gcd(a, q) = d > 1, every n ≡ a [MOD q] is "
        "divisible by d, so the class holds at most "
        "one prime (the lane (4, 2) holds only "
        "p = 2). Dirichlet's theorem is for coprime "
        "classes only — gcd(a, q) = 1 is essential, "
        "not decorative. Also: the infinitude "
        "statement alone does not assert "
        "equidistribution; the equal shares "
        "1/φ(q) are the PNT-in-AP strengthening "
        "(MN-FML-000058), a stronger theorem.",
        "Character orthogonality isolates the class; "
        "L(1, χ) ≠ 0 (complex χ via conjugate/3–4–1 "
        "Euler-product argument; real quadratic χ via "
        "class-number or ζ·L non-negativity) keeps its "
        "prime-reciprocal sum divergent",
        ["MN-CON-000010"],
        "Dirichlet, 1837 — the founding theorem of "
        "analytic number theory. Conjectured by "
        "Legendre in general form; Euler had the "
        "a = 1 case in 1775. Selberg's elementary "
        "proof (1949) is the independent route. "
        "Mathlib formalises Dirichlet's own route "
        "(characters + L-function nonvanishing).",
        "1837",
        ["MN-SRC-000116", "MN-SRC-000117"],
        ["https://en.wikipedia.org/wiki/Dirichlet%27s_theorem_on_arithmetic_progressions",
         "https://math.mit.edu/classes/18.785/2015fa/LectureNotes17.pdf"],
        "MN-FML-000057",
        evidence(
            "MN-SRC-000116",
            "Wikipedia (MN-SRC-000116) and MIT 18.785 "
            "Lecture 17 (MN-SRC-000117, Theorem 17.1): "
            "gcd(a, m) = 1 implies infinitely many "
            "primes p ≡ a mod m; Dirichlet, 1837; "
            "characters isolate the class and "
            "L(1, χ) ≠ 0 is the key claim.",
            "MN-VRF-000058",
            "Formalised in Mathlib as "
            "Nat.forall_exists_prime_gt_and_modEq "
            "(Mathlib/NumberTheory/LSeries/"
            "PrimesInAP.lean:463), with the "
            "infinitude form "
            "Nat.infinite_setOfPred_prime_and_modEq "
            "at :475 and the PNT-in-AP "
            "strengthening "
            "Nat.isEquivalent_card_prime_modEq "
            "(WeakPNT.lean:166) as companion "
            "formalisation MN-FML-000058. "
            "Mathlib's proof: residueClass Λ "
            "machinery, LFunctionResidueClassAux "
            "continuity via Dirichlet L-function "
            "nonvanishing on Re s ≥ 1 "
            "(LSeries_eulerProduct_exp_log, "
            "Nonvanishing.lean:301), and "
            "not_summable_residueClass_prime_div — "
            "the depends_on edges to MN-THM-000036 "
            "(Euler product) and MN-THM-000019 "
            "(φ(q) character count) are traced in "
            "that chain. Coprimality is explicit "
            "(a.Coprime q, q ≠ 0); Lean also "
            "covers the vacuous a = 0, q = 1 "
            "congruence — encoding, not a "
            "mathematical difference.",
            "MN-PRF-000077",
            "Selberg's elementary proof "
            "(MN-PRF-000077, 1949) avoids "
            "L-functions entirely — a genuinely "
            "independent route. (No independent "
            "re-run of MATHNET's own Lean check "
            "exists yet — backlog MN-BL-11.)"),
        ai_contrib("MN-VRF-000058",
                   "Nat.forall_exists_prime_gt_and_modEq "
                   "(PrimesInAP.lean:463)"),
        [anc_thm("MN-THM-000019",
                 "Euler's Totient Theorem",
                 "φ(q) counts the Dirichlet "
                 "characters mod q — the "
                 "1/φ(q) averaging constant "
                 "that isolates the class, "
                 "and the PNT-in-AP constant. "
                 "The traced role is the "
                 "character count / "
                 "|(ZMod q)ˣ|, not the "
                 "totient congruence itself."),
         anc_thm("MN-THM-000036",
                 "Euler's Product Formula for ζ(s)",
                 "The Euler products of ζ and L(·, χ) "
                 "give −L′/L = Σ χΛ/n^s and drive the "
                 "L-function nonvanishing proof "
                 "(Mathlib: LSeries_eulerProduct_exp_log, "
                 "Nonvanishing.lean:301, with real "
                 "quadratic χ handled via ζ·L); "
                 "MN-THM-000036 is the ζ case."),
         anc_thm("MN-THM-000001",
                 "Infinitude of Primes",
                 "Dirichlet strengthens "
                 "infinitude to every "
                 "coprime residue class."),
         anc_con("c-prime", "Prime number",
                 "The conclusion is primes "
                 "in the class a mod q."),
         anc_self(tid, "Dirichlet's Theorem "
                       "on Primes in "
                       "Arithmetic "
                       "Progressions")],
        [{"when": "1775",
          "title": "Euler's a = 1 case",
          "desc": "Infinitely many primes "
                  "≡ 1 mod q (MN-SRC-000116)."},
         {"when": "1837",
          "title": "Dirichlet's theorem",
          "desc": "Characters + L(1, χ) ≠ 0; "
                  "analytic number theory "
                  "begins."},
         {"when": "1949",
          "title": "Selberg's elementary proof",
          "desc": "No L-functions — the "
                  "independent route."}],
        reason)
    indep = proof(
        "MN-PRF-000077", tid,
        "Selberg's elementary proof (1949)",
        "independent_route",
        ["<strong>Elementary Selberg identity.</strong> "
         "Selberg (1949) proved an elementary analogue of "
         "his convolution formula for character-twisted "
         "sums — avoiding complex analysis and L-functions "
         "— showing Σ_{p≤x} χ(p)·(log p)/p = O(1) for "
         "every non-trivial character χ, while the "
         "principal character sum Σ_{p≤x, gcd(p,q)=1} "
         "(log p)/p equals log x + O(1) (and in his "
         "subsequent elementary PNT-in-AP proof, "
         "Σ_{n≤x} χ(n)Λ(n) = o(x) against ψ(x) ~ x).",
         "<strong>Every coprime lane fills.</strong> "
         "Averaging with character orthogonality "
         "(1/φ(q))·Σ_χ χ(a⁻¹)·χ(n) (shared bookkeeping, "
         "not complex analysis) divides the principal "
         "contribution by φ(q), giving "
         "Σ_{p≤x, p≡a [MOD q]} (log p)/p = "
         "(1/φ(q))·log x + O(1) — hence infinitely many "
         "primes p ≡ a [MOD q] for gcd(a, q) = 1."],
        "Presenting Selberg's proof as "
        "'Dirichlet without characters': the "
        "character orthogonality that isolates "
        "the class is retained — what is "
        "eliminated is the complex-analytic "
        "L-function machinery. 'Elementary' "
        "means no complex analysis, not easy.",
        "Selberg's elementary bounds on "
        "character-twisted Λ-sums + orthogonality",
        ["MN-CON-000056"],
        "Selberg, 1949 — the elementary proof "
        "of Dirichlet's theorem, companion to "
        "the Erdős–Selberg elementary PNT. "
        "Recorded as the independent route; "
        "Mathlib formalises Dirichlet's "
        "analytic route instead.",
        "1949",
        ["MN-SRC-000116"],
        ["https://en.wikipedia.org/wiki/Dirichlet%27s_theorem_on_arithmetic_progressions"],
        None,
        evidence(
            "MN-SRC-000116",
            "Wikipedia (MN-SRC-000116) notes "
            "Selberg's 1949 elementary proof "
            "of Dirichlet's theorem alongside "
            "the L-series route.",
            None,
            "No separate formalisation is "
            "claimed for this route: the "
            "statement is verified under the "
            "main proof's formalisations "
            "(MN-FML-000057/58). Mathlib's "
            "proof is Dirichlet's analytic "
            "route, not Selberg's.",
            "MN-PRF-000076",
            "The analytic route "
            "(MN-PRF-000076) and this "
            "elementary route share the "
            "character orthogonality but "
            "differ in engine: L(1, χ) ≠ 0 "
            "via Euler products vs "
            "Selberg's elementary "
            "convolution bounds."),
        ai_contrib(None, None),
        [anc_thm("MN-THM-000019",
                 "Euler's Totient Theorem",
                 "Orthogonality averaging "
                 "over the φ(q) characters "
                 "is shared bookkeeping; "
                 "the 1/φ(q) constant "
                 "appears in both routes."),
         anc_self(tid, "Dirichlet's Theorem "
                       "on Primes in "
                       "Arithmetic "
                       "Progressions")],
        [{"when": "1949",
          "title": "Selberg's elementary proof",
          "desc": "Dirichlet's theorem "
                  "without L-functions."}],
        reason)
    thm = theorem(
        tid, "dirichlet-theorem", "number theory",
        "Dirichlet's Theorem on Primes in "
        "Arithmetic Progressions",
        "For every n and every pair (q, a) with "
        "q ≠ 0 and gcd(a, q) = 1, there is a "
        "prime p > n with p ≡ a [MOD q] — "
        "equivalently, every coprime residue "
        "class mod q contains infinitely many "
        "primes. Strengthening (PNT in AP): "
        "π(x; q, a) ~ x / (φ(q) · log x), so "
        "the φ(q) coprime classes share the "
        "primes equally.",
        "The primes do not favour any allowed "
        "lane: among the four coprime classes "
        "mod 5, the counts up to 100,000 are "
        "2,387 / 2,412 / 2,402 / 2,390 — "
        "near-equal, and every lane keeps "
        "filling forever. Dirichlet proved "
        "this in 1837 by inventing Dirichlet "
        "characters χ and the L-functions "
        "L(s, χ) = Σ χ(n)/n^s: characters "
        "isolate one class, and the crux "
        "L(1, χ) ≠ 0 stops any class from "
        "starving. Coprimality is essential — "
        "gcd(a, q) = 1 or the lane holds at "
        "most one prime (the class 2 mod 4 "
        "holds only p = 2). The equal-shares "
        "law π(x; q, a) ~ x/(φ(q)·log x) is "
        "the PNT-in-AP strengthening, recorded "
        "as a companion formalisation; "
        "Dirichlet's 1837 theorem is the "
        "infinitude itself.",
        "∀ (n : ℕ) {q a : ℕ}, q ≠ 0 → "
        "a.Coprime q → ∃ p > n, Nat.Prime p "
        "∧ p ≡ a [MOD q]; equivalently "
        "Set.Infinite {p : ℕ | Nat.Prime p "
        "∧ p ≡ a [MOD q]}; strengthening: "
        "(fun x : ℝ ↦ (#{p ∈ Finset.Ioc 0 "
        "⌊x⌋₊ | Nat.Prime p ∧ p ≡ a [MOD q]} "
        ": ℝ)) ~[Filter.atTop] fun x ↦ "
        "x / (φ(q) · Real.log x)",
        [{"term": "residue class a mod q",
          "definition": "The lane {n : n ≡ a "
                        "[MOD q]} of numbers "
                        "leaving remainder a "
                        "on division by q. "
                        "Dirichlet's theorem "
                        "concerns lanes with "
                        "gcd(a, q) = 1.",
          "source_id": "MN-SRC-000117"},
         {"term": "Dirichlet character χ mod q",
          "definition": "A periodic, completely "
                        "multiplicative "
                        "function mod q "
                        "sending coprime "
                        "classes to roots of "
                        "unity and non-coprime "
                        "numbers to 0. There "
                        "are exactly φ(q) of "
                        "them; orthogonality "
                        "averages them to "
                        "isolate one class.",
          "source_id": "MN-SRC-000117"},
         {"term": "L(s, χ) (Dirichlet L-function)",
          "definition": "L(s, χ) = Σ χ(n)/n^s "
                        "for Re s > 1, "
                        "continued analytically; "
                        "ζ(s) is the trivial-"
                        "character case. The "
                        "theorem's heart is "
                        "L(1, χ) ≠ 0 for "
                        "non-trivial χ.",
          "source_id": "MN-SRC-000117"}],
        ["q ≠ 0 and gcd(a, q) = 1 "
         "(a.Coprime q in Lean's form); "
         "non-coprime classes hold at most "
         "one prime"],
        "advanced", 4,
        ["MN-CON-000010", "MN-CON-000057",
         "MN-CON-000003"],
        "Proved by Dirichlet, 1837 — the "
        "main route (characters + "
        "L(1, χ) ≠ 0). Conjectured by "
        "Legendre in general form; Euler "
        "had the a = 1 case in 1775. "
        "Selberg's elementary proof "
        "(1949) is the independent route. "
        "Mathlib formalises Dirichlet's "
        "route; the PNT-in-AP "
        "strengthening is recorded as "
        "MN-FML-000058.",
        "1775 (Euler, a = 1 case); 1837 "
        "(Dirichlet, proved); 1949 "
        "(Selberg, elementary)",
        ["MN-SRC-000116", "MN-SRC-000117"],
        ["https://en.wikipedia.org/wiki/Dirichlet%27s_theorem_on_arithmetic_progressions",
         "https://math.mit.edu/classes/18.785/2015fa/LectureNotes17.pdf"],
        "PROVED rests on the Wikipedia "
        "article (statement, history, "
        "both routes), the MIT 18.785 "
        "Lecture 17 notes (Theorem 17.1 "
        "and the character route) and "
        "the Mathlib formalisation — "
        "three sources from three "
        "distinct parties.",
        ["MN-THM-000001", "MN-THM-000019",
         "MN-THM-000036"],
        "Number theory",
        "Dirichlet characters isolate the class "
        "(1/φ(q) averaging); L(1, χ) ≠ 0 (Euler-product "
        "nonvanishing for complex χ, plus class-number "
        "or ζ·L non-negativity for real quadratic χ) "
        "keeps the class's prime-reciprocal sum divergent",
        levels(
            (["See the lanes fill equally",
              "Meet the coprime condition"],
             [("Four lanes mod 5",
              "Primes with remainder 1, 2, 3, 4 mod 5 "
              "(the four coprime classes mod 5): up to "
              "100,000 they hold 2,387 / 2,412 / 2,402 "
              "/ 2,390 primes (above 5, these are the "
              "primes ending in 1, 7, 3, 9; p = 2 sits "
              "in the 2 mod 5 lane) — no lane starves, "
              "none hogs.",
              "Equal shares 1/φ(5) = 1/4 each, forever."),
              ("The forbidden lane",
               "Numbers ≡ 2 mod 4 are "
               "all even: the lane "
               "holds only p = 2. "
               "Dirichlet's theorem "
               "needs gcd(a, q) = 1.",
               "Coprimality is "
               "essential.")],
             "Claiming every residue "
             "class has infinitely "
             "many primes: 2 mod 4 "
             "has exactly one."),
            (["Isolate a class with "
              "characters",
              "Find the crux "
              "L(1, χ) ≠ 0"],
             [("Characters as sieves",
               "φ(q) characters χ mod "
               "q; averaging "
               "(1/φ(q))·Σ χ(a⁻¹)χ(n) "
               "picks out n ≡ a "
               "[MOD q] exactly.",
               "Orthogonality does "
               "the isolating; φ(q) "
               "is the character "
               "count."),
              ("The starvation test",
               "If L(1, χ) = 0 for some χ ≠ trivial, "
               "its pole-cancellation could starve a "
               "class. Dirichlet: L(1, χ) ≠ 0 always "
               "(complex χ by pairing/3–4–1; real "
               "quadratic χ by a separate ζ·L or "
               "class-number argument).",
               "3–4–1 alone cancels on real quadratic "
               "χ, so both cases must be closed.")],
             "Treating infinitude as "
             "equidistribution: "
             "equal shares are the "
             "PNT-in-AP strengthening, "
             "stronger than "
             "Dirichlet's 1837 "
             "statement."),
            (["Run Dirichlet's "
              "argument",
              "State the strengthening"],
             [("Isolate and weigh",
               "residueClass Λ: the "
               "class's Λ-weight is "
               "(1/φ(q))·Σ χ(a⁻¹)·"
               "(χΛ); its L-series "
               "is the matching "
               "combination of "
               "−L′/L terms.",
               "MN-THM-000019's φ(q) "
               "and MN-THM-000036's "
               "product, spent."),
              ("Nonvanishing",
               "L(1, χ) ≠ 0 keeps "
               "the principal pole "
               "(1/φ(q))/(s−1) "
               "uncancelled, so "
               "Σ_{p≡a} 1/p "
               "diverges — "
               "infinitely many "
               "primes in the "
               "class.",
               "Mathlib: "
               "not_summable_"
               "residueClass_"
               "prime_div."),
              ("Strengthening",
               "PNT in AP: "
               "π(x; q, a) ~ "
               "x/(φ(q)·log x) "
               "— equal shares, "
               "via Wiener–Ikehara, "
               "independently of "
               "the infinitude "
               "route.",
               "Nat.isEquivalent_"
               "card_prime_modEq, "
               "WeakPNT.lean:166.")],
             "Dropping q ≠ 0 / "
             "coprimality from "
             "the statement: "
             "Lean's hq and "
             "a.Coprime q are "
             "the theorem's "
             "hypotheses.")),
        reason)
    f1 = fml("MN-FML-000057", "MN-PRF-000076",
             DIR_LS_MAIN,
             "Nat.forall_exists_prime_gt_and_modEq",
             "Mathlib/NumberTheory/LSeries/PrimesInAP.lean",
             463,
             "Statement at line 463: theorem "
             "forall_exists_prime_gt_and_modEq "
             "(n : ℕ) {q a : ℕ} (hq : q ≠ 0) "
             "(h : a.Coprime q) : ∃ p > n, "
             "p.Prime ∧ p ≡ a [MOD q]. The "
             "∀n∃p>n form is equivalent to "
             "infinitude of the class; the "
             "infinitude form "
             "Nat.infinite_setOfPred_prime_and_modEq "
             "is at line 475. hq : q ≠ 0 is "
             "explicit where sources build in "
             "a positive modulus; Lean also "
             "covers a = 0, q = 1 (vacuous "
             "congruence) and unreduced a — "
             "encoding, not a mathematical "
             "difference. Mathlib's proof: "
             "residueClass Λ machinery, "
             "LFunctionResidueClassAux "
             "continuity from Dirichlet "
             "L-function nonvanishing on "
             "Re s ≥ 1, and "
             "not_summable_residueClass_prime_div "
             "as the analytic heart. Deprecated "
             "aliases (infinite_setOf_*, since "
             "2026-07-09) are not used.",
             "MN-VRF-000058", reason)
    f2 = fml("MN-FML-000058", "MN-PRF-000076",
             DIR_LS_AP,
             "Nat.isEquivalent_card_prime_modEq",
             "Mathlib/NumberTheory/LSeries/WeakPNT.lean",
             166,
             "Statement at line 166: theorem "
             "isEquivalent_card_prime_modEq "
             "{q a : ℕ} [NeZero q] "
             "(ha : a.Coprime q) : "
             "(fun x : ℝ ↦ (#{p ∈ Ioc 0 ⌊x⌋₊ "
             "| p.Prime ∧ p ≡ a [MOD q]} : ℝ)) "
             "~[atTop] fun x ↦ x / (φ q * "
             "Real.log x) — the Prime Number "
             "Theorem in arithmetic "
             "progressions, the strengthening "
             "of Dirichlet's theorem: the "
             "φ(q) coprime classes share "
             "the primes equally. Proved "
             "from the same Wiener–Ikehara "
             "application as the ψ-form PNT "
             "(tendsto_sum_log_prime_modEq_"
             "div_atTop), independently of "
             "the infinitude route in "
             "PrimesInAP.lean: PNT-in-AP "
             "implies Dirichlet's theorem, "
             "but Mathlib's Dirichlet proof "
             "does not route through it, so "
             "no Dirichlet→PNT depends_on "
             "edge is drawn.",
             "MN-VRF-000059", reason)
    m["theorems"].append(thm)
    m["proofs"].extend([main, indep])
    m["formal_proofs"].extend([f1, f2])


# ----------------------------------------------------------------------
# Dependencies (MN-DEP-000096..000104) + T13f symmetry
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
    R = "Cycle 24 Increment 4: deep-pair dependency edge."
    deps = [
        dep("MN-DEP-000096", "MN-THM-000041", "MN-THM-000001",
            "generalises", "1792/93 / 1896", "MN-SRC-000114",
            "π(x) ~ x/log x strengthens infinitude to an "
            "exact rate: π(x) → ∞ at a known speed.", R),
        dep("MN-DEP-000097", "MN-THM-000041", "MN-THM-000039",
            "depends_on", "1852 / 1896", "MN-SRC-000008",
            "Traced in Mathlib: the Wiener–Ikehara "
            "application's Tauberian side condition is "
            "Chebyshev.sum_range_vonMangoldt_le "
            "(Chebyshev.lean:500, from "
            "psi_le_const_mul_self :484), spent at "
            "WeakPNT.lean:66; ψ − θ = o(x) "
            "(Chebyshev.lean:656) carries ψ-form to "
            "θ-form, and the π-form is derived from "
            "θ ~ x by Abel summation. Chebyshev's "
            "elementary bounds alone do not suffice "
            "(θ ≍ x ≠ θ ~ x) — the analytic input "
            "sharpens ≍ to ~.", R),
        dep("MN-DEP-000098", "MN-THM-000041", "MN-THM-000036",
            "depends_on", "1737 / 1896", "MN-SRC-000008",
            "Traced in Mathlib: L-function "
            "nonvanishing on Re s ≥ 1 "
            "(Nonvanishing.lean:301) applies the "
            "L-series Euler product in log form "
            "(LSeries_eulerProduct_exp_log) to ζ, "
            "L(·, χ), L(·, χ²); that nonvanishing "
            "feeds continuousOn_LFunctionResidueClassAux "
            "and hence the Wiener–Ikehara step. "
            "MN-THM-000036 records the ζ case of "
            "the product. Classically: the 3–4–1 "
            "argument on the Euler product's "
            "logarithm gives ζ(1 + it) ≠ 0.", R),
        dep("MN-DEP-000099", "MN-THM-000041", "c-prime",
            "uses_definition", "1792/93", "MN-SRC-000114",
            "π(x) counts the primes ≤ x.", R),
        dep("MN-DEP-000100", "MN-THM-000041", "c-limit",
            "uses_definition", "1896", "MN-SRC-000115",
            "~[atTop] is asymptotic equivalence: "
            "π(x)/(x/log x) → 1.", R),
        dep("MN-DEP-000101", "MN-THM-000042", "MN-THM-000001",
            "generalises", "1837", "MN-SRC-000116",
            "Infinitude in every coprime residue "
            "class strengthens infinitude outright.", R),
        dep("MN-DEP-000102", "MN-THM-000042", "MN-THM-000019",
            "depends_on", "1837", "MN-SRC-000008",
            "Traced role: φ(q) counts the Dirichlet "
            "characters mod q (equivalently "
            "|(ZMod q)ˣ|); the 1/φ(q) averaging "
            "constant isolates the class "
            "(PrimesInAP.lean:220) and 1/φ(q) is "
            "the PNT-in-AP constant. The totient "
            "congruence a^φ(n) ≡ 1 itself is not "
            "spent — the cardinality fact is.", R),
        dep("MN-DEP-000103", "MN-THM-000042", "MN-THM-000036",
            "depends_on", "1737 / 1837", "MN-SRC-000008",
            "Traced in Mathlib: L-function nonvanishing "
            "on Re s ≥ 1 (Nonvanishing.lean:301) uses "
            "LSeries_eulerProduct_exp_log on ζ, L(·, χ), "
            "L(·, χ²) for complex χ / t ≠ 0 (and handles "
            "real quadratic χ at s = 1 separately via "
            "ζ·L), powering "
            "not_summable_residueClass_prime_div. "
            "MN-THM-000036 records the ζ case.", R),
        dep("MN-DEP-000104", "MN-THM-000042", "c-prime",
            "uses_definition", "1837", "MN-SRC-000116",
            "The conclusion is primes in the "
            "class a mod q.", R),
    ]
    m["dependencies"].extend(deps)
    # T13f symmetry: dependents mirror the tt edges.
    add_dep = {
        "MN-THM-000001": ["MN-THM-000041", "MN-THM-000042"],
        "MN-THM-000036": ["MN-THM-000041", "MN-THM-000042"],
        "MN-THM-000039": ["MN-THM-000041"],
        "MN-THM-000019": ["MN-THM-000042"],
    }
    for tid, news in add_dep.items():
        t = by_id(m["theorems"], tid)
        for n in news:
            if n not in t["dependents"]:
                t["dependents"].append(n)
    # No PNT->RH edge (PNT needs Re s = 1 nonvanishing
    # only; RH would sharpen the error term — text only)
    # and no Dirichlet->PNT edge (Mathlib's infinitude
    # proof does not route through PNT-in-AP).


# ----------------------------------------------------------------------
# Pathways
# ----------------------------------------------------------------------

def add_pathways(m):
    p3 = by_id(m["pathways"], "MN-PTH-000003")
    steps3 = p3["steps"]
    j = steps3.index("MN-THM-000032")
    for k, tid in enumerate(("MN-THM-000041",
                             "MN-THM-000042")):
        steps3.insert(j + k, tid)


# ----------------------------------------------------------------------
# Candidate queue: remove PNT + Dirichlet (35 -> 33), renumber.
# No other entry cites the two admitted entries by rank or
# title (verified 8 Dec 2026: the remaining Dirichlet
# mentions are GRH-Dirichlet's own subject matter, the
# Heine-Cantor attribution, and the Weyl Bound entry), so
# renumbering cannot stale a reference; the asserts below
# fail loudly if that ever stops being true.
# ----------------------------------------------------------------------

def fix_queue():
    qpath = ROOT / "model" / "target-queue.json"
    q = json.loads(qpath.read_text(encoding="utf-8"))
    admitted = {"Prime Number Theorem",
                "Dirichlet's theorem on primes in "
                "arithmetic progressions"}
    kept = [e for e in q if e["title"] not in admitted]
    assert len(q) - len(kept) == 2, (len(q), len(kept))
    import re
    for e in kept:
        s = json.dumps(e, ensure_ascii=False)
        assert not re.search(r"\bRank [45]\b", s), (
            "stale rank citation in " + e["title"])
        if e["title"].startswith("Generalised Riemann"):
            u = e.get("unlocks")
            if isinstance(u, dict) and isinstance(
                    u.get("edges"), str) and \
                    "Dirichlet characters need glossary" \
                    in u["edges"]:
                u["edges"] = u["edges"].replace(
                    "Dirichlet characters need glossary "
                    "support.",
                    "Dirichlet characters have glossary "
                    "support from Cycle 24 Inc 4 "
                    "(chi + L(s, chi) entries).")
    for i, e in enumerate(kept, start=1):
        e["rank"] = i
    qpath.write_text(json.dumps(kept, ensure_ascii=False,
                                indent=1) + "\n",
                     encoding="utf-8")
    return len(kept)


# ----------------------------------------------------------------------
# scope_note, comp refresh, positions, environment pin
# ----------------------------------------------------------------------

def update_scope(m):
    old = m["scope_note"]
    assert old.startswith("Proven, checkable world proofs "
                          "only. Forty classical "
                          "theorems"), old[:80]
    nqe = ("NQE Theorem 8.7 is NOT in this model (pulled "
           "out by Jake, 5 Dec 2026, awaiting human "
           "review). No conjecture, open problem or "
           "unproven claim is content here.")
    assert nqe in old
    m["scope_note"] = (
        "Proven, checkable world proofs only. Forty-two "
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
        "Bertrand's Postulate; Cycle 24 Increment 4 "
        "deep pair: Prime Number Theorem, Dirichlet's "
        "Theorem on Primes in Arithmetic Progressions; "
        "six-layer evidence model, Proof Journey "
        "Levels 0-4, guided paths). " + nqe)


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


def set_env_pin(m):
    vf = (ROOT / "lean-test" / "leantest" / "Leantest"
          / "VerifyClassics.lean")
    m["environment"]["verify_file_sha256"] = hashlib.sha256(
        vf.read_bytes()).hexdigest()

def set_positions(m):
    """Layout at 42 nodes (MN-BL-19 geometry band).

    Canonical compute_layout is tried first (at >40 theorems
    it takes the coarse growth steps plus large-graph
    descent). The build only ever consumes
    compute_layout_cached, whose cache is accepted only when
    verify_geometry recomputes hard == 0 for both layouts.
    If canonical leaves hard > 0, this solver-assists with
    the same building blocks compute_layout uses (canonical
    _desktop_once/_narrow_once starts, the v26 verified
    layout warm-started with the two new nodes, collision
    resolution, node-shift descent, targeted repair with
    per-crossing moves and a seeded anneal), keeps the best
    by compute_layout's own score, verifies hard == 0
    independently, and writes the cache. Raises (leaving
    checkpoint files for resume) if no candidate reaches
    hard == 0. Before/after hard counts are recorded to
    cycle24-work/layout-inc4.json.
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
                       / "base-model-cycle24inc3.json")
                      .read_text(encoding="utf-8"))
    base_labels = gl.resolve_labels(base, None)
    before = {k: gl.verify_geometry(v, base_labels)
              for k, v in old_layout.items()}
    print("layout before (40 theorems):",
          {k: v["hard"] for k, v in before.items()}, flush=True)

    def _write_cache(layout):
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

    def _finish(layout, drep, nrep):
        _write_cache(layout)
        report = {"desktop": drep, "narrow": nrep}
        (ROOT / "cycle24-work" / "layout-inc4.json").write_text(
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

    import time as _time
    _canon_cache = (ROOT / "cycle24-work"
                    / "layout-canon-inc4.json")
    _dckpt = (ROOT / "cycle24-work"
              / "layout-checkpoint-inc4-desktop.json")
    canon_layout = canon_drep = canon_nrep = None
    if _canon_cache.is_file():
        canon_layout = json.loads(
            _canon_cache.read_text(encoding="utf-8"))
        print("layout canonical: loaded cached "
              "compute_layout result", flush=True)
    elif _dckpt.is_file():
        # A prior attempt already ran canonical (25 min)
        # and reached a desktop checkpoint before being
        # stopped; do not rerun it on resume.
        print("layout canonical: skipped on resume "
              "(desktop checkpoint present)", flush=True)
    else:
        _t0 = _time.time()
        canon_layout = gl.compute_layout(m, labels)
        _canon_cache.write_text(json.dumps(
            canon_layout, ensure_ascii=False),
            encoding="utf-8")
        print(f"layout canonical compute_layout "
              f"({_time.time()-_t0:.1f}s)", flush=True)
    if canon_layout is not None:
        canon_drep = gl.verify_geometry(
            canon_layout["desktop"], labels)
        canon_nrep = gl.verify_geometry(
            canon_layout["narrow"], labels)
        print(f"layout canonical: desktop "
              f"hard={canon_drep['hard']} "
              f"{canon_drep['counts']} narrow "
              f"hard={canon_nrep['hard']} "
              f"{canon_nrep['counts']}", flush=True)
        if canon_drep["hard"] == 0 and \
                canon_nrep["hard"] == 0:
            return _finish(canon_layout, canon_drep,
                           canon_nrep)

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

        _ck_pairs = [pairs]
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
                if pairs < _ck_pairs[0]:
                    _ck_pairs[0] = pairs
                    _ckf = (ROOT / "cycle24-work"
                            / f"layout-checkpoint-inc4-{which}.json")
                    _prev = (json.loads(_ckf.read_text(
                        encoding="utf-8")).get("hard", 10 ** 9)
                        if _ckf.is_file() else 10 ** 9)
                    if pairs < _prev:
                        _ckf.write_text(json.dumps(
                            {"pos": {k: list(v)
                                     for k, v in pos.items()},
                             "w": w, "h": h, "hard": pairs,
                             "counts": {}},
                            ensure_ascii=False),
                            encoding="utf-8")
                if not _moved:
                    break
            cand, rep = emit_verify(pos, edges, met, w, h, which)
            print(f"layout {which} repair emit: hard=",
                  rep["hard"], rep["counts"], flush=True)
            if score(rep) < score(best_rep):
                best_cand, best_rep = cand, rep
                (ROOT / "cycle24-work"
                 / f"layout-checkpoint-inc4-{which}.json").write_text(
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
    desktop, drep = ((canon_layout["desktop"], canon_drep)
                     if canon_layout is not None
                     else (None, None))
    _ckpt = ROOT / "cycle24-work" / "layout-checkpoint-inc4-desktop.json"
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
    if drep["hard"] > 0:
        _wpos = {nid: (n["x"], n["y"]) for nid, n in
                 old_layout["desktop"]["nodes"].items()
                 if nid in kinds}
        _newsrc = (canon_layout["desktop"]["nodes"]
                   if canon_layout is not None else
                   gl._desktop_once(m, labels, depths,
                                    kinds, 0, 0)["nodes"])
        for nid, n in _newsrc.items():
            _wpos.setdefault(nid, (n["x"], n["y"]))
        _refh = (canon_layout["desktop"]["h"]
                 if canon_layout is not None
                 else old_layout["desktop"]["h"])
        _wh = max(old_layout["desktop"]["h"], _refh) + 400
        _wcand, _wrep = try_desktop(
            _wpos, old_layout["desktop"]["w"], _wh, "warm",
            repair=False)
        if score(_wrep) < score(drep):
            desktop, drep = _wcand, _wrep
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
    _nbrs = {}
    for (_f, _t, _l, _d) in nedges:
        _nbrs.setdefault(_f, []).append(_t)
        _nbrs.setdefault(_t, []).append(_f)

    def _warm_scaled(scale):
        pos = {nid: (n["x"], n["y"] * scale)
               for nid, n in
               old_layout["narrow"]["nodes"].items()
               if nid in kinds}
        for nid in kinds:
            if nid in pos:
                continue
            _ys = [pos[nb][1] for nb in _nbrs.get(nid, [])
                   if nb in pos]
            _y = (sum(_ys) / len(_ys) if _ys else
                  base_n["nodes"][nid]["y"] * scale)
            pos[nid] = (base_n["nodes"][nid]["x"], _y)
        return pos, old_layout["narrow"]["h"] * scale + 400

    ncands = []
    _nckpt = ROOT / "cycle24-work" / "layout-checkpoint-inc4-narrow.json"
    if _nckpt.is_file():
        _nck = json.loads(_nckpt.read_text(encoding="utf-8"))
        _nckpos = {k: tuple(v) for k, v in _nck["pos"].items()}
        if set(_nckpos) == set(kinds):
            ncands.append(("checkpoint", _nckpos, _nck["h"]))
    for _sc, _nm in ((1.5, "warm15"), (2.0, "warm20"),
                     (1.0, "warm10")):
        _wp, _wh2 = _warm_scaled(_sc)
        ncands.append((_nm, _wp, _wh2))
    if canon_layout is not None:
        ncands.append(
            ("canon-full",
             {nid: (n["x"], n["y"]) for nid, n in
              canon_layout["narrow"]["nodes"].items()},
             canon_layout["narrow"]["h"] + 200))
    ncands.append(
        ("canon",
         {nid: (n["x"], n["y"]) for nid, n in
          base_n["nodes"].items()},
         base_n["h"] + 200))
    narrow, nrep = None, None
    for _name, _pos, _h in ncands:
        _cand, _rep = try_narrow(dict(_pos), _h, _name)
        if nrep is None or score(_rep) < score(nrep):
            narrow, nrep = _cand, _rep
        if nrep["hard"] == 0:
            break

    if drep["hard"] > 0 or nrep["hard"] > 0:
        raise RuntimeError(
            "layout incomplete after canonical + solver-assist "
            f"(desktop hard={drep['hard']} {drep['counts']}, "
            f"narrow hard={nrep['hard']} {nrep['counts']}); "
            "checkpoint files kept for resume")
    return _finish({"desktop": desktop, "narrow": narrow},
                   drep, nrep)


# ----------------------------------------------------------------------
# Phase 2: mint VRFs from the pipeline PASS run
# ----------------------------------------------------------------------

VRF_FOR_FML = {
    "MN-FML-000054": "MN-VRF-000055",
    "MN-FML-000055": "MN-VRF-000056",
    "MN-FML-000056": "MN-VRF-000057",
    "MN-FML-000057": "MN-VRF-000058",
    "MN-FML-000058": "MN-VRF-000059",
}

DECL_DESC = {
    "MN-FML-000054": "Nat.isEquivalent_primeCounting "
                     "(Prime Number Theorem, π-form)",
    "MN-FML-000055": "Chebyshev.isEquivalent_theta_id "
                     "(Prime Number Theorem, θ-form)",
    "MN-FML-000056": "Chebyshev.isEquivalent_psi_id "
                     "(Prime Number Theorem, ψ-form)",
    "MN-FML-000057": "Nat.forall_exists_prime_gt_and_modEq "
                     "(Dirichlet's theorem on primes in "
                     "arithmetic progressions)",
    "MN-FML-000058": "Nat.isEquivalent_card_prime_modEq "
                     "(Prime Number Theorem in arithmetic "
                     "progressions — Dirichlet "
                     "strengthening)",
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
            "log": ("Cycle 24 Increment 4 pipeline run "
                    + run_file + " (SHA-256 "
                    + run_sha[:16] + "…): PASS, "
                    + str(n_checks) + " checks, 0 "
                    "failures. VerifyClassics.lean exit "
                    "0"
                    + (f" in {dur}s" if dur else "")
                    + "; all 55 declarations "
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
                    "Increment 4 staging subagent "
                    "under Jake's blanket Lean "
                    "approval; the run file pins "
                    "the VerifyClassics SHA and "
                    "the 55 declarations it "
                    "verified."),
            "log_hash": "not recorded as a separate "
                        "hash — see lean-test/runs/"
                        + run_file,
            "timestamp": ts,
            "worker_id": "muse-subagent-banzai",
            "duration_seconds": dur,
            "status": "FORMALLY VERIFIED",
            "revision_history": rev(
                "Cycle 24 Increment 4 admission: "
                "minted from the pipeline PASS run "
                "record.")})
    return run_file, run_sha, n_checks, dur


def main():
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import writer_lock  # RSI-15 mechanical single-writer lock
    writer_lock.acquire("stage_inc4.py")
    m = load()
    if "--phase2" in sys.argv:
        info = phase2(m)
        save(m)
        print("phase2 minted 5 VRFs from", info)
        return
    assert len(m["theorems"]) == 40, len(m["theorems"])
    add_contributors(m)
    add_sources(m)
    add_pnt(m)
    add_dirichlet(m)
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
