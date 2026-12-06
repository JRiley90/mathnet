#!/usr/bin/env python3
"""Cycle 21 WS-B: build admissions-bundle.json (Wave 3).

Five theorems: Wilson (MN-THM-000017), Chinese Remainder
(MN-THM-000018), Euler totient (MN-THM-000019), Rational Root
(MN-THM-000020), Cauchy–Schwarz (MN-THM-000021).

FML axioms_used are parsed from direct-lean-run.txt (the direct
type-check of VerifyClassics.lean); mint_vrf21.py later asserts
them against the pipeline run file and corrects the bundle if
they differ. VRF records are NOT minted here — vrf_mints starts
empty and mint_vrf21.py fills it from the pipeline PASS run.

Canonical model is never touched by this script.
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
DATE = "2026-12-06"
AGENT = "MN-AGT-000001"
MATHLIB_REV = "fc4f59e577feb1a4956671bc04ac18aaaf8cd842"


def rev(reason):
    return [{"version": 1, "date": DATE, "by": AGENT,
             "reason": reason, "changes": "Created."}]


def parse_direct_axioms():
    path = HERE / "direct-lean-run.txt"
    if not path.is_file():
        sys.exit("direct-lean-run.txt missing — run the direct "
                 "type-check first")
    text = path.read_text(encoding="utf-8")
    if "exit_code: 0" not in text:
        sys.exit("direct-lean-run.txt does not record exit_code: 0 "
                 "— refusing to build the bundle")
    flat = " ".join(text.split())
    out = {}
    for m in re.finditer(r"'([^']+)' depends on axioms: \[([^\]]*)\]",
                         flat):
        out[m.group(1)] = [a.strip() for a in m.group(2).split(",")
                           if a.strip()]
    for m in re.finditer(r"'([^']+)' does not depend on any axioms",
                         flat):
        out[m.group(1)] = []
    return out


AXIOMS = parse_direct_axioms()
NEW_DECLS = ["Nat.prime_iff_fac_equiv_neg_one", "ZMod.chineseRemainder",
             "Nat.ModEq.pow_totient", "num_dvd_of_is_root",
             "den_dvd_of_is_root", "abs_real_inner_le_norm"]
for d in NEW_DECLS:
    if d not in AXIOMS:
        sys.exit(f"direct run has no axiom line for {d}")

# ------------------------------------------------------------------
# Contributors (CON-000017..22; Euler CON-000003 and Cauchy
# CON-000015 are reused — no duplicates)
# ------------------------------------------------------------------
CONTRIBUTORS = [
    {"id": "MN-CON-000017", "name": "Ibn al-Haytham",
     "role": ["author"], "affiliation": "c. 1000",
     "source_url": "https://en.wikipedia.org/wiki/Wilson%27s_Theorem",
     "revision_history": rev(
         "Cycle 21: admitted with Wilson's Theorem (MN-THM-000017) "
         "— first stated the theorem c. 1000.")},
    {"id": "MN-CON-000018", "name": "Joseph-Louis Lagrange",
     "role": ["author"], "affiliation": "18th century",
     "source_url": "https://en.wikipedia.org/wiki/Wilson%27s_Theorem",
     "revision_history": rev(
         "Cycle 21: admitted with Wilson's Theorem (MN-THM-000017) "
         "— gave the first proof in 1771.")},
    {"id": "MN-CON-000019", "name": "Sunzi",
     "role": ["author"], "affiliation": "3rd–5th century CE",
     "source_url":
         "https://en.wikipedia.org/wiki/Chinese_remainder_theorem",
     "revision_history": rev(
         "Cycle 21: admitted with the Chinese Remainder Theorem "
         "(MN-THM-000018) — posed the remainder problem in the "
         "Sunzi Suanjing.")},
    {"id": "MN-CON-000020", "name": "Qin Jiushao",
     "role": ["author"], "affiliation": "13th century",
     "source_url":
         "https://en.wikipedia.org/wiki/Chinese_remainder_theorem",
     "revision_history": rev(
         "Cycle 21: admitted with the Chinese Remainder Theorem "
         "(MN-THM-000018) — complete solution (Da-yan-shu), 1247.")},
    {"id": "MN-CON-000021", "name": "Viktor Bunyakovsky",
     "role": ["author"], "affiliation": "19th century",
     "source_url":
         "https://en.wikipedia.org/wiki/Cauchy%E2%80%93Schwarz_inequality",
     "revision_history": rev(
         "Cycle 21: admitted with the Cauchy–Schwarz Inequality "
         "(MN-THM-000021) — integral form, 1859.")},
    {"id": "MN-CON-000022", "name": "Hermann Schwarz",
     "role": ["author"], "affiliation": "19th century",
     "source_url":
         "https://en.wikipedia.org/wiki/Cauchy%E2%80%93Schwarz_inequality",
     "revision_history": rev(
         "Cycle 21: admitted with the Cauchy–Schwarz Inequality "
         "(MN-THM-000021) — modern integral proof, 1888.")},
]

# ------------------------------------------------------------------
# Sources (SRC-000047..58). All peer_reviewed "no" — no
# peer-reviewed journal source is used, so the peer-review
# evidence dimension stays honestly absent.
# ------------------------------------------------------------------
def src(sid, stype, title, authors, pubref, url, date, party,
        verified, supports, source_type, note, reason):
    return {"id": sid, "type": stype, "title": title,
            "authors": authors, "publication_reference": pubref,
            "source_url": url, "date": date, "peer_reviewed": "no",
            "source_party": party, "verified_live": verified,
            "supports_theorems": supports,
            "source_type": source_type, "note": note,
            "revision_history": rev(reason)}


SOURCES = [
    src("MN-SRC-000047", "other", "Wikipedia — Wilson's theorem",
        ["unknown"],
        "Wikipedia, 'Wilson's theorem' — statement, history "
        "(Ibn al-Haytham c. 1000; Waring 1770 crediting John "
        "Wilson; Lagrange's first proof 1771), elementary "
        "inverse-pairing proof and proof using Fermat's little "
        "theorem",
        "https://en.wikipedia.org/wiki/Wilson%27s_Theorem",
        "unknown", "Wikipedia community",
        "2026-12-06 (fetched live, Cycle 21: statement verified — "
        "'a natural number n > 1 is a prime number if and only if "
        "… (n−1)! ≡ −1 (mod n) exactly when n is a prime number'; "
        "history verified — 'The theorem was first stated by Ibn "
        "al-Haytham c. 1000 AD. Edward Waring announced the theorem "
        "in 1770 … crediting his student John Wilson … Lagrange "
        "gave the first proof in 1771'; elementary proof pairs "
        "inverses and notes 'by Euclid's lemma' only ±1 are "
        "self-inverse; composite case (n−1)! ≡ 0 (mod n) for "
        "composite n ≠ 4)",
        ["MN-THM-000017"], "wiki",
        "Encyclopedia exposition with references (Lagrange 1771, "
        "Nouveaux Mémoires de l'Académie royale des sciences et "
        "belles-lettres de Berlin, vol. 2, pp. 125–137). Not "
        "peer-reviewed; used for the statement, the pairing "
        "proof, the Fermat-polynomial proof and the attribution.",
        "Cycle 21: admitted with Wilson's Theorem (MN-THM-000017)."),
    src("MN-SRC-000048", "book",
        "Poritz, Yet Another Introductory Number Theory Textbook "
        "— §3.2 Wilson's Theorem (LibreTexts)",
        ["Jonathan A. Poritz"],
        "LibreTexts (university textbook), Combinatorics and "
        "Discrete Mathematics, 'Yet Another Introductory Number "
        "Theory Textbook — Cryptology Emphasis' (Poritz), §3.2 "
        "Wilson's Theorem; §2.2 for inverses from Bézout",
        "https://math.libretexts.org/Bookshelves/Combinatorics_and_Discrete_Mathematics/Yet_Another_Introductory_Number_Theory_Textbook_-_Cryptology_Emphasis_(Poritz)/03:_Primes_Numbers/3.02:_Wilson's_Theorem",
        "unknown", "LibreTexts / Poritz",
        "2026-12-06 (fetched live, Cycle 21: statement verified — "
        "'p is prime iff (p−1)! ≡ −1 (mod p)'; history verified — "
        "'first stated by Ibn al-Haytham nearly 800 years earlier'; "
        "lemma verified — a residue mod p is its own inverse iff "
        "it is ±1; the proof uses Corollary 2.2.1 (inverses exist "
        "mod p), whose §2.2 proof rests on Bézout's identity "
        "d = pa + qn)",
        ["MN-THM-000017"], "textbook",
        "University textbook exposition. Not peer-reviewed; used "
        "as the second independent party for the statement, the "
        "self-inverse lemma, and the Bézout → inverses chain "
        "behind the pairing proof.",
        "Cycle 21: admitted with Wilson's Theorem (MN-THM-000017)."),
    src("MN-SRC-000049", "other",
        "Wikipedia — Chinese remainder theorem",
        ["unknown"],
        "Wikipedia, 'Chinese remainder theorem' — pairwise-coprime "
        "statement and ring isomorphism ℤ/Nℤ ≅ product, history "
        "(Sunzi Suanjing 3rd–5th century; Qin Jiushao's "
        "Da-yan-shu 1247), Bézout constructive proof and "
        "injective-map counting proof",
        "https://en.wikipedia.org/wiki/Chinese_remainder_theorem",
        "unknown", "Wikipedia community",
        "2026-12-06 (fetched live, Cycle 21: statement verified — "
        "pairwise coprime moduli give a solution unique modulo "
        "the product, and ℤ/Nℤ ≅ ℤ/n₁ℤ × … × ℤ/nₖ; history "
        "verified — the Sunzi Suanjing problem (remainders 2, 3, "
        "2 modulo 3, 5, 7) and Qin Jiushao's complete solution "
        "of 1247; constructive proof verified — from m₁n₁ + m₂n₂ "
        "= 1 (Bézout) the solution x = a₁m₂n₂ + a₂m₁n₁; counting "
        "proof verified — the residue map mod N is injective by "
        "uniqueness, hence surjective between equal finite sets)",
        ["MN-THM-000018"], "wiki",
        "Encyclopedia exposition with references. Not "
        "peer-reviewed; used for the statement, both recorded "
        "proof routes and the Sunzi/Qin attribution.",
        "Cycle 21: admitted with the Chinese Remainder Theorem "
        "(MN-THM-000018)."),
    src("MN-SRC-000050", "other",
        "Brilliant — Chinese Remainder Theorem",
        ["unknown"],
        "Brilliant.org wiki, 'Chinese Remainder Theorem' — "
        "statement, construction via extended-Euclid inverses, "
        "uniqueness proof",
        "https://brilliant.org/wiki/chinese-remainder-theorem/",
        "unknown", "Brilliant",
        "2026-12-06 (fetched live, Cycle 21: statement and "
        "construction verified — inverses of the partial products "
        "modulo each modulus are found with the extended "
        "Euclidean algorithm, and the assembled number meets "
        "every congruence; uniqueness verified — two solutions "
        "differ by a multiple of every modulus, hence (coprime) "
        "of the product)",
        ["MN-THM-000018"], "wiki",
        "Expository wiki. Not peer-reviewed; second independent "
        "party for the statement, the constructive proof and "
        "uniqueness.",
        "Cycle 21: admitted with the Chinese Remainder Theorem "
        "(MN-THM-000018)."),
    src("MN-SRC-000051", "other", "Wikipedia — Euler's theorem",
        ["unknown"],
        "Wikipedia, 'Euler's theorem' — statement a^φ(n) ≡ 1 "
        "(mod n) for coprime a, n; history (Euler's 1763 "
        "generalisation of Fermat); group proof and direct "
        "permutation proof",
        "https://en.wikipedia.org/wiki/Euler%27s_theorem",
        "unknown", "Wikipedia community",
        "2026-12-06 (fetched live, Cycle 21: statement verified — "
        "'if n and a are coprime positive integers, then a^φ(n) "
        "≡ 1 (mod n)'; history verified — Euler proved Fermat's "
        "little theorem in 1736 and published the generalisation "
        "in 1763 (Theorema 11, Novi Commentarii 8, p. 102); both "
        "proofs verified — the group proof via Lagrange's theorem "
        "and the direct proof permuting the reduced residue "
        "system, with cancellation justified by Bézout's lemma)",
        ["MN-THM-000019"], "wiki",
        "Encyclopedia exposition with references. Not "
        "peer-reviewed; used for the statement, both proof routes "
        "and the 1763 attribution.",
        "Cycle 21: admitted with Euler's Totient Theorem "
        "(MN-THM-000019)."),
    src("MN-SRC-000052", "lecture_notes",
        "Conrad, Euler's theorem (UConn course notes)",
        ["Keith Conrad"],
        "Keith Conrad, University of Connecticut, expository "
        "notes 'Euler's theorem' — Theorem 1.2 statement, "
        "definition of φ, permutation proof from Fermat's little "
        "theorem",
        "https://kconrad.math.uconn.edu/blurbs/ugradnumthy/eulerthm.pdf",
        "unknown",
        "Keith Conrad, University of Connecticut (course material)",
        "2026-12-06 (fetched live, Cycle 21: Theorem 1.2 verified "
        "— 'if a and n are relatively prime, then a^φ(n) ≡ 1 "
        "mod n'; φ defined as the count of integers in "
        "{1, …, n} coprime to n; proof verified — multiplication "
        "by a permutes the reduced residues, cancellation via "
        "invertibility of a mod n; footnote 4 records that "
        "Euler's own 1763 proof differs in detail from the "
        "modern permutation presentation)",
        ["MN-THM-000019"], "lecture_notes",
        "University course notes. Not peer-reviewed; second "
        "independent party for the statement and the permutation "
        "proof, and the source for the honest note that Euler's "
        "own proof differs from the modern presentation.",
        "Cycle 21: admitted with Euler's Totient Theorem "
        "(MN-THM-000019)."),
    src("MN-SRC-000053", "other",
        "Wikipedia — Rational root theorem",
        ["unknown"],
        "Wikipedia, 'Rational root theorem' — statement (p | a₀, "
        "q | aₙ in lowest terms), elementary proof via Euclid's "
        "lemma, proof using Gauss's lemma, worked examples",
        "https://en.wikipedia.org/wiki/Rational_root_theorem",
        "unknown", "Wikipedia community",
        "2026-12-06 (fetched live, Cycle 21: statement verified — "
        "any rational root p/q in lowest terms has p a factor of "
        "the constant term a₀ and q a factor of the leading "
        "coefficient aₙ; elementary proof verified — clearing "
        "denominators and applying Euclid's lemma ('by Euclid's "
        "lemma p must divide a₀'); Gauss's-lemma proof verified — "
        "the primitive factor qx − p; examples verified — "
        "3x³ − 5x² + 5x − 2 has root 2/3)",
        ["MN-THM-000020"], "wiki",
        "Encyclopedia exposition with references. Not "
        "peer-reviewed; used for the statement and both recorded "
        "proof routes.",
        "Cycle 21: admitted with the Rational Root Theorem "
        "(MN-THM-000020)."),
    src("MN-SRC-000054", "book",
        "OpenStax College Algebra §5.5 — Zeros of Polynomial "
        "Functions",
        ["unknown"],
        "OpenStax, College Algebra, §5.5 'Zeros of Polynomial "
        "Functions' — the Rational Zero Theorem stated and used "
        "to list candidate zeros",
        "https://openstax.org/books/college-algebra/pages/5-5-zeros-of-polynomial-functions",
        "unknown", "OpenStax",
        "2026-12-06 (fetched live, Cycle 21: statement verified — "
        "the Rational Zero Theorem: any rational zero p/q in "
        "lowest terms has p dividing the constant term and q "
        "dividing the leading coefficient; the section states "
        "and applies the theorem but does not prove it — recorded "
        "honestly as statement-and-use evidence)",
        ["MN-THM-000020"], "textbook",
        "Open textbook. Not peer-reviewed; second independent "
        "party for the statement (states/uses; no proof given).",
        "Cycle 21: admitted with the Rational Root Theorem "
        "(MN-THM-000020)."),
    src("MN-SRC-000055", "other",
        "Encyclopaedia Britannica — rational root theorem",
        ["unknown"],
        "Encyclopaedia Britannica, 'rational root theorem' — "
        "statement and historical credit",
        "https://www.britannica.com/topic/rational-root-theorem",
        "unknown", "Encyclopaedia Britannica",
        "2026-12-06 (fetched live, Cycle 21: statement verified; "
        "credit verified — 'René Descartes is usually credited "
        "with devising the test')",
        ["MN-THM-000020"], "other",
        "Encyclopedia entry. Not peer-reviewed; third party for "
        "the statement and the source for the Descartes credit "
        "in the author note (the theorem's author stays "
        "'unknown' — a credit for devising the test is not a "
        "traced first proof).",
        "Cycle 21: admitted with the Rational Root Theorem "
        "(MN-THM-000020)."),
    src("MN-SRC-000056", "other",
        "Wikipedia — Cauchy–Schwarz inequality",
        ["unknown"],
        "Wikipedia, 'Cauchy–Schwarz inequality' — inner-product "
        "statement |⟨u, v⟩| ≤ ‖u‖‖v‖ with equality iff linearly "
        "dependent; history (Cauchy 1821 sums, Bunyakovsky 1859, "
        "Schwarz 1888 integrals); projection proof, quadratic "
        "proof and the ℝⁿ Lagrange identity",
        "https://en.wikipedia.org/wiki/Cauchy%E2%80%93Schwarz_inequality",
        "unknown", "Wikipedia community",
        "2026-12-06 (fetched live, Cycle 21: statement verified — "
        "'|⟨u, v⟩| ≤ ‖u‖‖v‖', equality iff u and v are linearly "
        "dependent; history verified — Cauchy published the sums "
        "form in 1821, Bunyakovsky the integral form in 1859, "
        "Schwarz the modern integral proof in 1888; proofs "
        "verified — the quadratic proof from ‖x − ty‖² ≥ 0 and "
        "the ℝⁿ identity: ‖u‖²‖v‖² − (u·v)² = ½Σᵢⱼ(uᵢvⱼ − "
        "uⱼvᵢ)² ≥ 0)",
        ["MN-THM-000021"], "wiki",
        "Encyclopedia exposition with references. Not "
        "peer-reviewed; used for the statement, both proof "
        "routes and the Cauchy/Bunyakovsky/Schwarz attribution. "
        "Note: Wikipedia dates Schwarz's integral proof to 1888 "
        "(the Cycle 21 brief said 1885; the sourced date 1888 "
        "is used).",
        "Cycle 21: admitted with the Cauchy–Schwarz Inequality "
        "(MN-THM-000021)."),
    src("MN-SRC-000057", "book",
        "Baraniuk et al., Signals and Systems §15.6 "
        "Cauchy–Schwarz Inequality (LibreTexts, Rice University)",
        ["Richard Baraniuk"],
        "LibreTexts, Electrical Engineering, 'Signals and Systems' "
        "(Baraniuk et al., Rice University), §15.6 "
        "Cauchy–Schwarz Inequality — general inner-product "
        "statement with equality condition and proof",
        "https://eng.libretexts.org/Bookshelves/Electrical_Engineering/Signal_Processing_and_Modeling/Signals_and_Systems_(Baraniuk_et_al.)/15:_Appendix_B-_Hilbert_Spaces_Overview/15.06:_Cauchy-Schwarz_Inequality",
        "unknown", "LibreTexts / Baraniuk (Rice University)",
        "2026-12-06 (fetched live, Cycle 21: statement verified — "
        "'Let V be an inner product space … For every pair of "
        "vectors x, y ∈ V the inequality |⟨x, y⟩|² ≤ ⟨x, x⟩⟨y, "
        "y⟩ holds', equality iff x and y are linearly dependent; "
        "proof verified — the case y = ax is computed directly, "
        "and for y not a multiple of x, ⟨x − ay, x − ay⟩ > 0 "
        "with a = ⟨x, y⟩/⟨y, y⟩ gives the strict inequality)",
        ["MN-THM-000021"], "textbook",
        "University textbook (Rice). Not peer-reviewed; second "
        "independent party for the general inner-product "
        "statement, equality condition and proof. (The page's "
        "introduction contains a typo, 'equality iff cos θ = 0'; "
        "the statement section and proof are correct and are "
        "what this record cites.)",
        "Cycle 21: admitted with the Cauchy–Schwarz Inequality "
        "(MN-THM-000021)."),
    src("MN-SRC-000058", "lecture_notes",
        "MIT OCW 18.065 Lecture 8 — Norms of Vectors and "
        "Matrices",
        ["unknown"],
        "MIT OpenCourseWare 18.065 (Matrix Methods in Data "
        "Analysis, Signal Processing, and Machine Learning), "
        "Lecture 8 'Norms of Vectors and Matrices' — "
        "Cauchy–Schwarz used for matrix entries",
        "https://ocw.mit.edu/courses/mathematics/18-065-matrix-methods-in-data-analysis-signal-processing-and-machine-learning-spring-2018/video-lectures/lecture-8-norms-of-vectors-and-matrices/",
        "2018", "MIT OpenCourseWare",
        "2026-12-06 (fetched live, Cycle 21: the lecture states "
        "the Cauchy–Schwarz inequality for a row times a column, "
        "|(AB)ᵢⱼ|² ≤ ‖row i‖²‖column j‖² — statement-and-use "
        "evidence for the finite-sum form; no general proof is "
        "given on the page, recorded honestly)",
        ["MN-THM-000021"], "lecture_notes",
        "University course material. Not peer-reviewed; third "
        "party for the statement in its finite-sum (row·column) "
        "form.",
        "Cycle 21: admitted with the Cauchy–Schwarz Inequality "
        "(MN-THM-000021)."),
]

# ------------------------------------------------------------------
# Theorems. Levels 0–2 authored here; Levels 3–4 are DERIVED by
# the generator from formal_statement + the FML record
# (build_prototype._derive_levels) — the formal statements below
# match the VerifyClassics examples exactly.
# ------------------------------------------------------------------
def level(objectives, steps, misconceptions):
    return {"objectives": objectives,
            "steps": [{"title": t, "body": b, "why": w}
                      for t, b, w in steps],
            "misconceptions": misconceptions,
            "provenance": "authored from plain + main proof "
                          "(Cycle 21 WS-B)"}


def theorem(tid, legacy, discipline, title, informal, plain,
            formal, definitions, difficulty, lvl, author,
            author_note, date, pubrefs, urls, status_sources,
            status_note, prereqs, field, technique_main, levels,
            reason):
    return {
        "id": tid, "legacy_id": legacy, "discipline": discipline,
        "title": title, "informal_statement": informal,
        "plain": plain, "formal_statement": formal,
        "definitions": definitions, "assumptions": [],
        "difficulty": difficulty, "level": lvl, "author": author,
        "author_note": author_note, "date": date,
        "publication_reference": pubrefs, "source_url": urls,
        "formalisation_status": "formalised_and_verified",
        "verification_status": "verified",
        "human_review_status": "unreviewed", "status": "PROVED",
        "status_sources": status_sources,
        "status_sources_note": status_note,
        "prerequisites": prereqs, "dependents": [],
        "field": field, "technique_main": technique_main,
        "badges": ["human", "repro"],
        "badgeLabels": ["Human-discovered",
                        "Independently reproduced"],
        "checkTag": "lean", "revision_history": rev(reason),
        "levels": levels,
        "challenge_log": {"log_status": "open",
                          "independent_human_reviews": 0,
                          "open_critical_challenges": 0,
                          "entries": []},
        # computational_checks filled from the comp run below
        # (SHA-pinned); stage_model21.py refreshes it for every
        # theorem from the same run, so bundle and staged model
        # agree.
        "computational_checks": COMP_CHECKS[tid],
    }


def _load_comp_checks():
    import hashlib as _hl
    run_path = ROOT / "model/comp-checks-run.json"
    run = json.loads(run_path.read_text(encoding="utf-8"))
    run_sha = _hl.sha256(run_path.read_bytes()).hexdigest()
    script_sha = _hl.sha256(
        (ROOT / "model/run_comp_checks.py").read_bytes()
    ).hexdigest()
    if run.get("script_sha256") != script_sha:
        sys.exit("comp-checks-run.json script_sha256 != "
                 "run_comp_checks.py — re-run comp checks")
    out = {}
    for tid, res in run["results"].items():
        out[tid] = {"status": res["status"],
                    "summary": res.get("summary", ""),
                    "detail": res.get("detail", ""),
                    "note": res.get("note", ""),
                    "run_sha256": run_sha,
                    "script_sha256": script_sha}
    return out


COMP_CHECKS = _load_comp_checks()


WILSON_URLS = ["https://en.wikipedia.org/wiki/Wilson%27s_Theorem",
               "https://math.libretexts.org/Bookshelves/Combinatorics_and_Discrete_Mathematics/Yet_Another_Introductory_Number_Theory_Textbook_-_Cryptology_Emphasis_(Poritz)/03:_Primes_Numbers/3.02:_Wilson's_Theorem"]
CRT_URLS = ["https://en.wikipedia.org/wiki/Chinese_remainder_theorem",
            "https://brilliant.org/wiki/chinese-remainder-theorem/"]
EULER_URLS = ["https://en.wikipedia.org/wiki/Euler%27s_theorem",
              "https://kconrad.math.uconn.edu/blurbs/ugradnumthy/eulerthm.pdf"]
RAT_URLS = ["https://en.wikipedia.org/wiki/Rational_root_theorem",
            "https://openstax.org/books/college-algebra/pages/5-5-zeros-of-polynomial-functions",
            "https://www.britannica.com/topic/rational-root-theorem"]
CS_URLS = ["https://en.wikipedia.org/wiki/Cauchy%E2%80%93Schwarz_inequality",
           "https://eng.libretexts.org/Bookshelves/Electrical_Engineering/Signal_Processing_and_Modeling/Signals_and_Systems_(Baraniuk_et_al.)/15:_Appendix_B-_Hilbert_Spaces_Overview/15.06:_Cauchy-Schwarz_Inequality",
           "https://ocw.mit.edu/courses/mathematics/18-065-matrix-methods-in-data-analysis-signal-processing-and-machine-learning-spring-2018/video-lectures/lecture-8-norms-of-vectors-and-matrices/"]

THEOREMS = [
    theorem(
        "MN-THM-000017", "wilson", "number theory",
        "Wilson's Theorem",
        "A natural number n > 1 is prime if and only if "
        "(n − 1)! ≡ −1 (mod n): the factorial of one less than n "
        "leaves remainder n − 1 on division by n exactly for the "
        "primes.",
        "Multiply together every whole number below n: for n = 7 "
        "that is 1×2×3×4×5×6 = 720, and 720 leaves remainder 6 — "
        "one less than 7. Try n = 8: 5040 divides by 8 exactly, "
        "remainder 0. The theorem says the remainder is n − 1 "
        "exactly when n is prime, and never otherwise. Why? "
        "Modulo a prime, every number has a partner it "
        "multiplies with to make 1, and partners cancel in "
        "pairs. Only 1 and n − 1 are their own partners, so the "
        "whole product collapses to n − 1. A composite n shares "
        "a factor with the numbers below it, and the product "
        "collapses to 0 instead.",
        "∀ {n : ℕ}, n ≠ 1 → (Nat.Prime n ↔ "
        "((Nat.factorial (n - 1) : ZMod n) = -1))",
        [{"term": "factorial",
          "definition": "n! is the product 1 × 2 × … × n of all "
                        "positive integers up to n; here (n − 1)! "
                        "is the product of every positive integer "
                        "below n.",
          "source_id": "MN-SRC-000047"},
         {"term": "modular inverse",
          "definition": "Modulo p, an inverse of a is a number b "
                        "with a·b ≡ 1 (mod p). Modulo a prime "
                        "every a not divisible by p has exactly "
                        "one inverse; a is its own inverse only "
                        "for a ≡ ±1.",
          "source_id": "MN-SRC-000048"}],
        "intermediate", 3,
        ["MN-CON-000017", "MN-CON-000018"],
        "First stated by Ibn al-Haytham c. 1000 (Wikipedia; "
        "Poritz: 'first stated by Ibn al-Haytham nearly 800 years "
        "earlier'). Edward Waring announced it in 1770 crediting "
        "his student John Wilson — hence the name — but Wilson "
        "neither stated it first nor proved it, so he is credited "
        "here in this note rather than as a contributor. "
        "Joseph-Louis Lagrange gave the first proof in 1771 "
        "(Nouveaux Mémoires, Berlin, vol. 2, pp. 125–137).",
        "c. 1000 (first stated); first proof 1771",
        ["MN-SRC-000047", "MN-SRC-000048"], WILSON_URLS,
        ["MN-SRC-000047", "MN-SRC-000048", "MN-SRC-000008"],
        "PROVED rests on the Wikipedia article (statement, "
        "pairing proof, Ibn al-Haytham/Lagrange attribution), "
        "the Poritz university textbook (statement, self-inverse "
        "lemma, Bézout → inverses chain) and the Mathlib "
        "formalisation — three sources from three distinct "
        "parties. The Two-Person, Two-Source Rule needs two; "
        "this record has three.",
        ["MN-THM-000007", "MN-THM-000006"],
        "Number theory",
        "Inverse pairing modulo a prime (inverses from Bézout; "
        "only ±1 self-inverse, via Euclid's lemma) with a "
        "divisor argument for composites — the polynomial proof "
        "via Fermat's little theorem is recorded as an "
        "independent route",
        {
            "0": level(
                ["See (n−1)! mod n hit n−1 exactly at the primes",
                 "Feel the pairing: partners cancel, ±1 survive"],
                [("Try small cases",
                  "5! = 120 leaves remainder 5 mod 6? No: 120 = "
                  "20×6, remainder 0. But 4! = 24 leaves remainder "
                  "4 mod 5, and 6! = 720 leaves remainder 6 mod 7. "
                  "Remainder n−1 happens for 5 and 7 — the primes.",
                  "The pattern is exact: remainder n−1 iff n is "
                  "prime."),
                 ("Partners that cancel",
                  "Mod 7, 2×4 = 8 ≡ 1 and 3×5 = 15 ≡ 1: 2 and 4 "
                  "are partners, 3 and 5 are partners. In 6! the "
                  "partners multiply to 1 and cancel out.",
                  "Pairing is why the product collapses."),
                 ("The two loners",
                  "1×1 = 1 and 6×6 = 36 ≡ 1 mod 7: 1 and 6 are "
                  "their own partners. They survive: 1×6 = 6 ≡ −1.",
                  "Only ±1 are self-inverse modulo a prime — "
                  "that is the whole secret.")],
                "Reading the theorem one-way only: it is an "
                "iff — (n−1)! ≡ −1 (mod n) also certifies that n "
                "is prime. And n = 1 is excluded: 0! = 1 ≢ −1 "
                "(mod 1) in any useful sense."),
            "1": level(
                ["Carry out the inverse-pairing proof",
                 "Handle the composite case, including n = 4"],
                [("Set up",
                  "Let p be prime. Every a ∈ {1, …, p−1} has an "
                  "inverse mod p: gcd(a, p) = 1, so Bézout gives "
                  "ax + py = 1, i.e. ax ≡ 1 (mod p).",
                  "Bézout's identity (MN-THM-000007) is what "
                  "supplies the inverses."),
                 ("Pair them off",
                  "Pair each a with its inverse a⁻¹. If a = a⁻¹ "
                  "then a² ≡ 1, so p ∣ (a−1)(a+1), and Euclid's "
                  "lemma gives a ≡ ±1. Every other pair "
                  "multiplies to 1.",
                  "Euclid's lemma (MN-THM-000006) pins down the "
                  "self-inverse residues."),
                 ("Multiply everything",
                  "(p−1)! ≡ 1 × (p−1) ≡ −1 (mod p): all paired "
                  "factors contribute 1, leaving only 1 and p−1.",
                  "The product collapses to −1."),
                 ("Composites fail",
                  "If n is composite and n ≠ 4, n has a divisor "
                  "d with 1 < d < n and n/d ≠ d or a second "
                  "factor, so n divides (n−1)!: remainder 0, not "
                  "n−1. For n = 4: 3! = 6 ≡ 2 (mod 4), still not "
                  "3. So (n−1)! ≡ −1 forces n prime.",
                  "The converse direction needs the composite "
                  "case handled separately — n = 4 is the "
                  "exception to the 'remainder 0' pattern, not "
                  "to the theorem.")],
                "Assuming a residue can be its own inverse "
                "without ±1: a² ≡ 1 (mod p) gives p ∣ (a−1)(a+1), "
                "and only Euclid's lemma (p prime) splits that "
                "into a ≡ 1 or a ≡ −1. Mod 8, 3² = 9 ≡ 1 but "
                "3 ≢ ±1."),
            "2": level(
                ["Prove Wilson's theorem rigorously in both "
                 "directions",
                 "Locate Bézout and Euclid's lemma in the proof"],
                [("Where this proof sits",
                  "Logical ancestry: Definition — prime → "
                  "Definition — divisibility → Bézout's identity "
                  "(inverses exist) → Euclid's lemma (only ±1 "
                  "self-inverse) → Pairing the residues → "
                  "Composite case → Theorem — Wilson's theorem. "
                  "The steps below reproduce the recorded main "
                  "proof (MN-PRF-000029) rigorously.",
                  "Shows exactly which earlier results the proof "
                  "uses — Bézout and Euclid's lemma, nothing "
                  "else smuggled in."),
                 ("Step 1",
                  "Let p be prime and a ∈ {1, …, p−1}. Since "
                  "gcd(a, p) = 1, Bézout's identity gives integers "
                  "x, y with ax + py = 1; hence ax ≡ 1 (mod p) "
                  "and a has an inverse modulo p, unique mod p.",
                  "Existence of inverses is Bézout applied to "
                  "coprime pairs."),
                 ("Step 2",
                  "If a² ≡ 1 (mod p) then p ∣ (a−1)(a+1). By "
                  "Euclid's lemma p ∣ (a−1) or p ∣ (a+1), so "
                  "a ≡ 1 or a ≡ −1 (mod p).",
                  "Primality enters exactly here, through "
                  "Euclid's lemma."),
                 ("Step 3",
                  "Pair the residues 2, …, p−2 with their "
                  "inverses; each pair multiplies to 1 mod p. "
                  "Hence (p−1)! ≡ 1·(p−1) ≡ −1 (mod p).",
                  "Pairing removes everything except ±1."),
                 ("Step 4",
                  "Conversely let n > 1 be composite. If n = ab "
                  "with 1 < a < b < n, or n = p² with p > 2 (so "
                  "p and 2p both appear below n), then n ∣ "
                  "(n−1)!. The remaining case n = 4 gives 3! = 6 "
                  "≡ 2 ≢ −1 (mod 4). So (n−1)! ≡ −1 (mod n) "
                  "implies n is prime. ∎",
                  "The composite direction is a divisor "
                  "argument; n = 4 is checked by hand.")],
                "Claiming the pairing works modulo any n: "
                "inverses need gcd(a, n) = 1 and the self-inverse "
                "step needs primality — mod 8 the residues 3 and "
                "5 are also self-inverse, and 7! ≡ 0 (mod 8)."),
        },
        "Cycle 21: admitted (Wave 3, Wilson's Theorem) — Ibn "
        "al-Haytham c. 1000; Lagrange 1771."),
    theorem(
        "MN-THM-000018", "crt", "number theory",
        "Chinese Remainder Theorem",
        "If m and n are coprime, then for any remainders a and "
        "b there is a number x with x ≡ a (mod m) and x ≡ b "
        "(mod n), and x is unique modulo m·n. In ring terms, "
        "ZMod (m·n) ≅ ZMod m × ZMod n. The same holds for any "
        "finite list of pairwise coprime moduli, by induction.",
        "A number leaves remainder 2 when divided by 3, "
        "remainder 3 when divided by 5, and remainder 2 when "
        "divided by 7. What is it? 23 works — and so does "
        "128, 233, …, every 105 steps. The theorem says that "
        "whenever the moduli share no common factor, such a "
        "number always exists and is unique once you fix the "
        "range. The construction is a recipe: Bézout's identity "
        "mixes the moduli into 1, and that mixture, scaled by "
        "the wanted remainders, builds the answer. Sunzi posed "
        "the puzzle over a thousand years ago; the recipe is "
        "still the one computers use.",
        "∀ {m n : ℕ}, m.Coprime n → "
        "(ZMod (m * n) ≃+* ZMod m × ZMod n)",
        [{"term": "coprime",
          "definition": "Two numbers are coprime when their "
                        "greatest common divisor is 1 — they "
                        "share no prime factor. Coprimality is "
                        "the hypothesis that makes the theorem "
                        "work.",
          "source_id": "MN-SRC-000049"},
         {"term": "congruence",
          "definition": "x ≡ a (mod m) means m divides x − a: "
                        "x and a leave the same remainder on "
                        "division by m.",
          "source_id": "MN-SRC-000050"}],
        "intermediate", 3,
        ["MN-CON-000019", "MN-CON-000020"],
        "The remainder problem appears in the Sunzi Suanjing "
        "(3rd–5th century CE): 'there are things whose number "
        "is unknown; repeatedly divided by 3 the remainder is "
        "2, by 5 the remainder is 3, by 7 the remainder is 2' "
        "(answer 23). Sunzi's text gives a method for that "
        "problem, not a theorem in the modern sense. The "
        "complete general solution (Da-yan-shu) is Qin "
        "Jiushao's, 1247 (Wikipedia).",
        "3rd–5th century CE (problem); complete solution 1247",
        ["MN-SRC-000049", "MN-SRC-000050"], CRT_URLS,
        ["MN-SRC-000049", "MN-SRC-000050", "MN-SRC-000008"],
        "PROVED rests on the Wikipedia article (statement, "
        "Bézout construction, counting proof, Sunzi/Qin "
        "attribution), the Brilliant exposition (statement, "
        "extended-Euclid construction, uniqueness) and the "
        "Mathlib formalisation — three sources from three "
        "distinct parties.",
        ["MN-THM-000007", "MN-THM-000006"],
        "Number theory",
        "Bézout construction for two coprime moduli (x = "
        "a₁m₂n₂ + a₂m₁n₁ from m₁n₁ + m₂n₂ = 1), extended to "
        "finitely many moduli by induction; uniqueness from "
        "coprime moduli both dividing the difference of two "
        "solutions — the injective-map counting proof is "
        "recorded as an independent route",
        {
            "0": level(
                ["Solve Sunzi's remainder puzzle",
                 "See why the answer repeats every m·n"],
                [("Sunzi's puzzle",
                  "Find a number with remainders 2, 3, 2 modulo "
                  "3, 5, 7. Try 23: 23 = 7×3+2, 23 = 4×5+3, "
                  "23 = 3×7+2. It works.",
                  "The puzzle has an answer — the theorem says "
                  "it always does, for coprime moduli."),
                 ("The recipe in miniature",
                  "For x ≡ 2 (mod 3), x ≡ 3 (mod 5): Bézout "
                  "mixes 3 and 5 into 1 = 2×3 − 1×5. Scale the "
                  "pieces by the wanted remainders and add: "
                  "x = 2×(−1×5) + 3×(2×3) = 8. Check: 8 ≡ 2 "
                  "(mod 3), 8 ≡ 3 (mod 5).",
                  "Each piece is invisible modulo one modulus "
                  "and worth exactly the wanted remainder modulo "
                  "the other."),
                 ("Unique, up to the product",
                  "8 and 23 both solve x ≡ 2 (mod 3), x ≡ 3 "
                  "(mod 5)? 23 − 8 = 15 = 3×5. Solutions repeat "
                  "every 15 — exactly one in each block of 15.",
                  "Uniqueness is modulo the product of the "
                  "moduli.")],
                "Expecting a solution for non-coprime moduli: "
                "x ≡ 1 (mod 4), x ≡ 2 (mod 6) has no solution at "
                "all — the first forces x odd, the second x "
                "even. Coprimality is essential."),
            "1": level(
                ["Construct the solution from Bézout's identity",
                 "Prove uniqueness modulo m·n"],
                [("Set up",
                  "Let gcd(m, n) = 1 and remainders a, b be "
                  "given. Bézout gives u, v with um + vn = 1.",
                  "Bézout's identity (MN-THM-000007) is the "
                  "engine of the construction."),
                 ("Build x",
                  "Set x = a·vn + b·um. Mod m: vn ≡ 1 (since um "
                  "≡ 0), so x ≡ a. Mod n: um ≡ 1, so x ≡ b. "
                  "Both congruences hold at once.",
                  "Each term does one job and vanishes modulo "
                  "the other modulus."),
                 ("Uniqueness",
                  "If x and x′ both work, m ∣ (x − x′) and n ∣ "
                  "(x − x′). Since gcd(m, n) = 1, mn ∣ (x − x′): "
                  "write x − x′ = mk; n ∣ mk with gcd(n, m) = 1 "
                  "forces n ∣ k (Euclid's lemma).",
                  "Uniqueness uses Euclid's lemma "
                  "(MN-THM-000006) in its coprime form."),
                 ("More moduli",
                  "For three pairwise coprime moduli, solve the "
                  "first two congruences (one class mod m₁m₂), "
                  "then solve against the third. Induction "
                  "gives any finite list.",
                  "The pair case is the whole theorem; the rest "
                  "is repetition.")],
                "Dropping pairwise coprimality for three or "
                "more moduli: gcd of the whole list being 1 is "
                "not enough — 6, 10, 15 are pairwise "
                "non-coprime and conflicting remainders can "
                "block every solution."),
            "2": level(
                ["Prove existence and uniqueness rigorously",
                 "State the ring-isomorphism form"],
                [("Where this proof sits",
                  "Logical ancestry: Definition — divisibility → "
                  "Bézout's identity (um + vn = 1) → "
                  "Construction x = a·vn + b·um → Euclid's lemma "
                  "(uniqueness) → Induction to k moduli → "
                  "Theorem — Chinese remainder theorem. The "
                  "steps below reproduce the recorded main proof "
                  "(MN-PRF-000031) rigorously.",
                  "The proof uses Bézout for existence and "
                  "Euclid's lemma for uniqueness."),
                 ("Step 1",
                  "Let m, n be coprime. By Bézout's identity "
                  "there are integers u, v with um + vn = 1. "
                  "Then vn ≡ 1 (mod m) and um ≡ 1 (mod n).",
                  "The Bézout coefficients are the two "
                  "idempotent pieces of the construction."),
                 ("Step 2",
                  "For any a, b set x = a·vn + b·um. Then x ≡ a "
                  "(mod m) and x ≡ b (mod n), proving existence "
                  "for two moduli. Pairwise coprime moduli "
                  "m₁, …, mₖ follow by induction: m₁⋯mⱼ is "
                  "coprime to mⱼ₊₁, so the pair case applies "
                  "repeatedly.",
                  "Induction reduces the general case to the "
                  "pair case."),
                 ("Step 3",
                  "If x ≡ x′ (mod m) and x ≡ x′ (mod n) then "
                  "m ∣ (x − x′) and n ∣ (x − x′). Write x − x′ "
                  "= mk; n ∣ mk and gcd(m, n) = 1 give n ∣ k "
                  "by Euclid's lemma, so mn ∣ (x − x′). The "
                  "solution is unique modulo mn.",
                  "Coprime divisors of a number combine into "
                  "their product — Euclid's lemma again."),
                 ("Step 4",
                  "Existence plus uniqueness say the map ZMod "
                  "(mn) → ZMod m × ZMod n, x ↦ (x mod m, x mod "
                  "n), is a bijection; it respects addition and "
                  "multiplication, so it is a ring isomorphism "
                  "ZMod (mn) ≃+* ZMod m × ZMod n. ∎",
                  "The ring form packages existence and "
                  "uniqueness in one statement — it is the form "
                  "Mathlib formalises.")],
                "Claiming uniqueness as integers rather than "
                "modulo mn: solutions form a full residue class "
                "x₀ + mnℤ, infinite in both directions."),
        },
        "Cycle 21: admitted (Wave 3, Chinese Remainder "
        "Theorem) — Sunzi; Qin Jiushao 1247."),
    theorem(
        "MN-THM-000019", "euler", "number theory",
        "Euler's Totient Theorem",
        "If a and n are coprime, then a^φ(n) ≡ 1 (mod n), "
        "where φ(n) counts the integers in {1, …, n} coprime "
        "to n. For prime p, φ(p) = p − 1, so Fermat's little "
        "theorem is the prime case.",
        "Fermat's little theorem says a^(p−1) ≡ 1 modulo a "
        "prime p. Euler asked: what replaces p−1 when the "
        "modulus is not prime? Count only the numbers that "
        "share no factor with n — for n = 10 they are 1, 3, 7, "
        "9, so φ(10) = 4 — and indeed 3⁴ = 81 ≡ 1 (mod 10), "
        "7⁴ ≡ 1, 9⁴ ≡ 1. Multiplying those 'good' residues by "
        "a just shuffles them, exactly as in Fermat's proof, "
        "and comparing the two products forces a^φ(n) ≡ 1. "
        "The good residues form a team that multiplication "
        "permutes; φ(n) is the team's size.",
        "∀ {x n : ℕ}, Nat.Coprime x n → "
        "x ^ Nat.totient n ≡ 1 [MOD n]",
        [{"term": "Euler's totient φ(n)",
          "definition": "φ(n) is the count of integers in "
                        "{1, …, n} that are coprime to n. "
                        "φ(10) = 4 (1, 3, 7, 9); for prime p, "
                        "φ(p) = p − 1.",
          "source_id": "MN-SRC-000052"},
         {"term": "reduced residue system",
          "definition": "A set containing exactly one "
                        "representative of each residue class "
                        "mod n coprime to n — φ(n) numbers, "
                        "e.g. {1, 3, 7, 9} mod 10.",
          "source_id": "MN-SRC-000051"}],
        "intermediate", 3,
        ["MN-CON-000003"],
        "Leonhard Euler published the generalisation in 1763 "
        "(Theorema 11, Novi Commentarii academiae scientiarum "
        "Petropolitanae 8, p. 102), having proved Fermat's "
        "little theorem in 1736 (Wikipedia). Euler's own 1763 "
        "proof differs in detail from the modern permutation "
        "presentation recorded here (Conrad, footnote 4).",
        "1763",
        ["MN-SRC-000051", "MN-SRC-000052"], EULER_URLS,
        ["MN-SRC-000051", "MN-SRC-000052", "MN-SRC-000008"],
        "PROVED rests on the Wikipedia article (statement, "
        "1763 attribution, group and permutation proofs), "
        "Conrad's UConn notes (statement, φ definition, "
        "permutation proof) and the Mathlib formalisation — "
        "three sources from three distinct parties. Leonhard "
        "Euler reuses the existing contributor record "
        "MN-CON-000003; no duplicate was created.",
        ["MN-THM-000008", "MN-THM-000007"],
        "Number theory",
        "Permutation of the reduced residue system by "
        "multiplication by a (cancellation via invertibility "
        "from Bézout) — generalises Fermat's little theorem; "
        "the group-theoretic proof via Lagrange's theorem is "
        "recorded as an independent route",
        {
            "0": level(
                ["Compute φ(n) and watch a^φ(n) land on 1",
                 "See Fermat's theorem as the prime case"],
                [("Count the good residues",
                  "Mod 10 the residues coprime to 10 are 1, 3, "
                  "7, 9 — four of them, so φ(10) = 4. Check: "
                  "3⁴ = 81 ≡ 1, 7⁴ = 2401 ≡ 1, 9⁴ ≡ 1 (mod 10).",
                  "φ(n) counts exactly the residues that can "
                  "have inverses."),
                 ("Multiply and shuffle",
                  "Multiply {1, 3, 7, 9} by 3 mod 10: 3, 9, 1, "
                  "7 — the same four numbers shuffled. Their "
                  "product is unchanged, so 3⁴ ≡ 1.",
                  "The shuffle forces a^φ(n) ≡ 1, as in "
                  "Fermat's proof."),
                 ("Primes are the special case",
                  "For prime p every residue 1, …, p−1 is "
                  "coprime to p, so φ(p) = p − 1 and the "
                  "theorem becomes Fermat's little theorem.",
                  "Euler's theorem contains Fermat's "
                  "(MN-THM-000008) as its prime case.")],
                "Dropping coprimality: 2^φ(4) = 2² = 4 ≡ 0 "
                "(mod 4), not 1. The theorem needs gcd(a, n) = "
                "1 — a must be one of the 'good' residues."),
            "1": level(
                ["Carry out the permutation proof",
                 "Justify cancellation via Bézout"],
                [("Set up",
                  "Let gcd(a, n) = 1 and let R = {r₁, …, "
                  "r_φ(n)} be the residues mod n coprime to n. "
                  "Consider aR = {ar₁, …, ar_φ(n)} mod n.",
                  "R is the reduced residue system; φ(n) is "
                  "its size."),
                 ("aR is the same team",
                  "Each arᵢ is coprime to n (product of two "
                  "numbers coprime to n), and the arᵢ are "
                  "distinct mod n: arᵢ ≡ arⱼ gives rᵢ ≡ rⱼ "
                  "after multiplying by a's inverse, which "
                  "exists by Bézout since gcd(a, n) = 1. So aR "
                  "is R shuffled.",
                  "Invertibility of a — Bézout's identity "
                  "(MN-THM-000007) — makes the shuffle "
                  "collision-free."),
                 ("Compare products",
                  "∏(arᵢ) ≡ ∏rᵢ (mod n), i.e. a^φ(n)·∏rᵢ ≡ "
                  "∏rᵢ. The product ∏rᵢ is coprime to n, hence "
                  "invertible; cancelling gives a^φ(n) ≡ 1 "
                  "(mod n).",
                  "Cancellation is legal precisely because "
                  "the cancelled factor is coprime to n.")],
                "Cancelling a factor that shares a factor with "
                "n: mod 6, 2·3 ≡ 2·0 but 3 ≢ 0. Cancellation "
                "mod n is only safe for factors coprime to n."),
            "2": level(
                ["Prove Euler's theorem rigorously",
                 "Recover Fermat's little theorem as φ(p) = "
                 "p − 1"],
                [("Where this proof sits",
                  "Logical ancestry: Definition — totient → "
                  "Definition — divisibility → Bézout's identity "
                  "(a invertible mod n) → Permuting the reduced "
                  "residues → Comparing products → Theorem — "
                  "Euler's totient theorem. The steps below "
                  "reproduce the recorded main proof "
                  "(MN-PRF-000033) rigorously.",
                  "The proof is Fermat's permutation argument "
                  "run on the reduced residues, with Bézout "
                  "supplying inverses."),
                 ("Step 1",
                  "Let gcd(a, n) = 1. By Bézout's identity a "
                  "has an inverse modulo n, and the residues "
                  "coprime to n form a set R of size φ(n) "
                  "closed under multiplication by a.",
                  "Coprimality is preserved under products."),
                 ("Step 2",
                  "Multiplication by a is injective on R: "
                  "ar ≡ as (mod n) implies r ≡ s after "
                  "multiplying by a⁻¹. A finite injective map "
                  "is a permutation, so aR = R as sets mod n.",
                  "Injectivity comes from invertibility, not "
                  "from primality — that is the generalisation."),
                 ("Step 3",
                  "Taking products over R: a^φ(n)·∏R ≡ ∏R "
                  "(mod n). Since ∏R is coprime to n it is "
                  "invertible mod n; cancelling yields "
                  "a^φ(n) ≡ 1 (mod n). ∎",
                  "The exponent is |R| = φ(n) by definition."),
                 ("Fermat recovered",
                  "For prime p, R = {1, …, p−1} and φ(p) = "
                  "p − 1, giving a^(p−1) ≡ 1 (mod p) — "
                  "Fermat's little theorem (MN-THM-000008).",
                  "The generalises edge to Fermat is exact, "
                  "not an analogy.")],
                "Using φ(n) = n − 1 for composite n: φ(10) = "
                "4, not 9 — and indeed 3⁹ ≡ 3 (mod 10), not 1. "
                "The exponent counts coprime residues only."),
        },
        "Cycle 21: admitted (Wave 3, Euler's Totient Theorem) "
        "— Euler 1763; contributor MN-CON-000003 reused."),
    theorem(
        "MN-THM-000020", "rational-root", "algebra",
        "Rational Root Theorem",
        "If a rational number p/q in lowest terms is a root "
        "of a polynomial with integer coefficients "
        "aₙxⁿ + … + a₀, then p divides the constant term a₀ "
        "and q divides the leading coefficient aₙ. So every "
        "rational root is among finitely many candidates "
        "p/q with p | a₀, q | aₙ.",
        "Hunting for rational roots of 3x³ − 5x² + 5x − 2 "
        "could take forever — unless the theorem trims the "
        "search: any rational root p/q in lowest terms must "
        "have p dividing 2 and q dividing 3, leaving just "
        "±1, ±2, ±1/3, ±2/3 to test. One of them, 2/3, "
        "works. The reason is bookkeeping: substitute p/q, "
        "clear the denominators, and every term but one is "
        "divisible by p — so p must divide the leftover term, "
        "which is built from a₀. Euclid's lemma does the "
        "bookkeeping. The theorem never promises a root "
        "exists; it promises the search list is complete.",
        "∀ {p : Polynomial ℤ} {r : ℚ}, "
        "Polynomial.aeval r p = 0 → "
        "(IsFractionRing.num ℤ r ∣ p.coeff 0 ∧ "
        "(IsFractionRing.den ℤ r : ℤ) ∣ p.leadingCoeff)",
        [{"term": "root (zero) of a polynomial",
          "definition": "A number r with p(r) = 0: substituting "
                        "r for x makes the polynomial's value "
                        "zero.",
          "source_id": "MN-SRC-000054"},
         {"term": "lowest terms",
          "definition": "A fraction p/q with q > 0 and "
                        "gcd(p, q) = 1: numerator and "
                        "denominator share no common factor. "
                        "Every rational number has exactly one "
                        "such form.",
          "source_id": "MN-SRC-000053"}],
        "elementary", 3,
        "unknown",
        "Author unknown — no traced first proof is claimed. "
        "Encyclopaedia Britannica: 'René Descartes is usually "
        "credited with devising the test' (MN-SRC-000055); "
        "that credit is recorded here, but it does not "
        "establish a first proof, so the author stays "
        "'unknown' plainly. (A Girard 1629 attribution was "
        "searched for this admission and not sourced for this "
        "theorem specifically, so it is not claimed.)",
        "unknown (Descartes credited with devising the test, "
        "17th century)",
        ["MN-SRC-000053", "MN-SRC-000054", "MN-SRC-000055"],
        RAT_URLS,
        ["MN-SRC-000053", "MN-SRC-000054", "MN-SRC-000055",
         "MN-SRC-000008"],
        "PROVED rests on the Wikipedia article (statement and "
        "both proofs), OpenStax College Algebra §5.5 "
        "(statement and use), Encyclopaedia Britannica "
        "(statement and Descartes credit) and the Mathlib "
        "formalisation — four sources from four distinct "
        "parties.",
        ["MN-THM-000006"],
        "Algebra & series",
        "Clearing denominators and applying Euclid's lemma "
        "twice (p | a₀qⁿ with gcd(p, q) = 1 forces p | a₀; "
        "symmetrically q | aₙ) — the Gauss's-lemma factor "
        "route is recorded as an independent route",
        {
            "0": level(
                ["Build the candidate list for a polynomial",
                 "See the list is a filter, not a promise"],
                [("Trim the search",
                  "For 3x³ − 5x² + 5x − 2, any rational root "
                  "p/q in lowest terms needs p | 2 and q | 3: "
                  "candidates ±1, ±2, ±1/3, ±2/3. Testing "
                  "finds 2/3.",
                  "Eight candidates replace an infinite "
                  "search."),
                 ("Why p must divide 2",
                  "Put x = p/q and clear denominators: every "
                  "term except the constant one carries a "
                  "factor p. So p divides what is left — a "
                  "multiple of the constant term — and since p "
                  "shares nothing with q, p divides 2 itself.",
                  "Euclid's lemma turns 'p divides a₀qⁿ' into "
                  "'p divides a₀'."),
                 ("A filter, not a promise",
                  "x² − 2 has candidates ±1, ±2 — none is a "
                  "root (√2 is irrational). The theorem lists "
                  "where rational roots may hide, not that "
                  "they exist.",
                  "Candidates are necessary, never "
                  "sufficient.")],
                "Forgetting 'lowest terms': 2/4 = 1/2 is a root "
                "of 2x − 1, and 4 does not divide the leading "
                "coefficient 2 — the divisibility claims are "
                "about the reduced numerator and denominator."),
            "1": level(
                ["Prove p | a₀ and q | aₙ by clearing "
                 "denominators",
                 "Apply Euclid's lemma in coprime form"],
                [("Set up",
                  "Let p/q in lowest terms (q > 0, gcd(p, q) "
                  "= 1) satisfy aₙ(p/q)ⁿ + … + a₀ = 0 with "
                  "integer coefficients. Multiply by qⁿ: "
                  "aₙpⁿ + aₙ₋₁pⁿ⁻¹q + … + a₀qⁿ = 0.",
                  "Clearing denominators turns the equation "
                  "into integer divisibility."),
                 ("Isolate the constant term",
                  "Every term except a₀qⁿ contains a factor "
                  "p, so p ∣ a₀qⁿ. Since gcd(p, q) = 1, "
                  "Euclid's lemma (applied repeatedly) gives "
                  "p ∣ a₀.",
                  "Euclid's lemma (MN-THM-000006): a prime "
                  "factor of p cannot hide in qⁿ."),
                 ("Isolate the leading term",
                  "Symmetrically every term except aₙpⁿ "
                  "contains a factor q, so q ∣ aₙpⁿ, and "
                  "gcd(q, p) = 1 gives q ∣ aₙ. ∎",
                  "The two halves are mirror images.")],
                "Applying Euclid's lemma to p itself rather "
                "than its prime factors: p need not be prime. "
                "The step 'p ∣ a₀qⁿ and gcd(p,q)=1 ⇒ p ∣ a₀' "
                "is Euclid's lemma applied prime by prime "
                "(equivalently: coprime cancellation)."),
            "2": level(
                ["Prove the rational root theorem rigorously",
                 "Connect the ℤ/ℚ statement to Mathlib's "
                 "UFD form"],
                [("Where this proof sits",
                  "Logical ancestry: Definition — divisibility "
                  "→ Euclid's lemma → Clearing denominators → "
                  "Two divisibility conclusions → Theorem — "
                  "rational root theorem. The steps below "
                  "reproduce the recorded main proof "
                  "(MN-PRF-000035) rigorously.",
                  "One earlier result does all the work: "
                  "Euclid's lemma, in coprime-cancellation "
                  "form."),
                 ("Step 1",
                  "Let f(x) = aₙxⁿ + … + a₀ ∈ ℤ[x] and let "
                  "p/q ∈ ℚ in lowest terms with f(p/q) = 0. "
                  "Multiplying by qⁿ: aₙpⁿ + aₙ₋₁pⁿ⁻¹q + … + "
                  "a₁pqⁿ⁻¹ + a₀qⁿ = 0.",
                  "The cleared equation is an identity in "
                  "integers."),
                 ("Step 2",
                  "All terms but a₀qⁿ are divisible by p, so "
                  "p ∣ a₀qⁿ. Any prime dividing p does not "
                  "divide q (lowest terms), so by Euclid's "
                  "lemma it divides a₀; hence p ∣ a₀.",
                  "Euclid's lemma prime-by-prime is coprime "
                  "cancellation."),
                 ("Step 3",
                  "All terms but aₙpⁿ are divisible by q, so "
                  "q ∣ aₙpⁿ, and symmetrically q ∣ aₙ. ∎",
                  "The denominator conclusion is the same "
                  "argument read backwards."),
                 ("The formal bridge",
                  "Mathlib proves the theorem over any UFD A "
                  "with fraction field K (num_dvd_of_is_root, "
                  "den_dvd_of_is_root); the recorded formal "
                  "statement is the instantiation A = ℤ, K = "
                  "ℚ, with IsFractionRing.num/den giving the "
                  "lowest-terms numerator and denominator.",
                  "The general Mathlib form specialises to "
                  "exactly the classical statement.")],
                "Expecting the candidate list to be small in "
                "general: |a₀| and |aₙ| with many divisors "
                "give many candidates. Finiteness, not "
                "smallness, is the theorem's content."),
        },
        "Cycle 21: admitted (Wave 3, Rational Root Theorem) "
        "— author unknown; Descartes credited by Britannica."),
    theorem(
        "MN-THM-000021", "cauchy-schwarz", "analysis",
        "Cauchy–Schwarz Inequality",
        "For any two vectors u, v in a real inner product "
        "space, |⟨u, v⟩| ≤ ‖u‖·‖v‖: the inner product never "
        "exceeds the product of the lengths, with equality "
        "exactly when u and v are linearly dependent. For "
        "finite sums: (Σuᵢvᵢ)² ≤ (Σuᵢ²)(Σvᵢ²).",
        "Two arrows: how much do they point the same way? "
        "The inner product ⟨u, v⟩ measures the overlap, and "
        "‖u‖·‖v‖ is the most overlap possible — reached only "
        "when the arrows point along the same line. The "
        "inequality says the overlap can never beat that "
        "maximum. The proof is one idea: ‖x − ty‖² is a "
        "length squared, so it is never negative; as a "
        "quadratic in t it can stay non-negative only if "
        "its discriminant is ≤ 0 — and that discriminant "
        "condition is exactly Cauchy–Schwarz. It is the "
        "inequality behind angles, correlations, projections "
        "and the triangle inequality.",
        "∀ {F : Type*} [SeminormedAddCommGroup F] "
        "[InnerProductSpace ℝ F] (x y : F), "
        "|inner ℝ x y| ≤ ‖x‖ * ‖y‖",
        [{"term": "inner product",
          "definition": "A pairing ⟨u, v⟩ of vectors that "
                        "behaves like the dot product: "
                        "symmetric, linear in each argument, "
                        "and ⟨u, u⟩ ≥ 0 with equality only "
                        "for u = 0. On ℝⁿ it is Σuᵢvᵢ.",
          "source_id": "MN-SRC-000057"},
         {"term": "norm (length)",
          "definition": "‖u‖ = √⟨u, u⟩: the length of u "
                        "induced by the inner product.",
          "source_id": "MN-SRC-000056"}],
        "intermediate", 4,
        ["MN-CON-000015", "MN-CON-000021", "MN-CON-000022"],
        "Augustin-Louis Cauchy published the sums form in "
        "1821; Viktor Bunyakovsky the integral form in 1859; "
        "Hermann Schwarz gave the modern integral proof in "
        "1888 (Wikipedia — the Cycle 21 brief said 1885; "
        "the sourced date 1888 is used and the discrepancy "
        "recorded). Cauchy reuses the existing contributor "
        "record MN-CON-000015.",
        "1821 (sums); 1859 / 1888 (integrals)",
        ["MN-SRC-000056", "MN-SRC-000057", "MN-SRC-000058"],
        CS_URLS,
        ["MN-SRC-000056", "MN-SRC-000057", "MN-SRC-000058",
         "MN-SRC-000008"],
        "PROVED rests on the Wikipedia article (statement, "
        "quadratic and Lagrange-identity proofs, "
        "Cauchy/Bunyakovsky/Schwarz attribution), the "
        "Baraniuk/Rice textbook (general inner-product "
        "statement, equality condition, proof), MIT OCW "
        "18.065 (finite-sum form in use) and the Mathlib "
        "formalisation — four sources from four distinct "
        "parties.",
        [],
        "Analysis",
        "Quadratic/discriminant proof: ‖x − ty‖² ≥ 0 for "
        "all real t forces the discriminant ≤ 0, which is "
        "the inequality (real case; the recorded statement "
        "is the general inner-product form) — the finite-sum "
        "Lagrange identity ½Σᵢⱼ(uᵢvⱼ − uⱼvᵢ)² ≥ 0 is "
        "recorded as an independent route",
        {
            "0": level(
                ["See overlap bounded by lengths",
                 "Feel equality: same direction, full overlap"],
                [("Arrows and overlap",
                  "u = (3, 4) has length 5; v = (1, 0) has "
                  "length 1. Their dot product is 3 — less "
                  "than 5×1 = 5. The overlap never exceeds "
                  "the product of lengths.",
                  "⟨u, v⟩ ≤ ‖u‖‖v‖ is the theorem in "
                  "coordinates."),
                 ("Full overlap means parallel",
                  "v = (6, 8) = 2u: dot product 50, lengths "
                  "5 and 10, product 50. Equality — the "
                  "arrows point the same way (or exactly "
                  "opposite: |⟨u, v⟩| allows both).",
                  "Equality holds exactly for linearly "
                  "dependent vectors."),
                 ("Why it must hold",
                  "cos θ = ⟨u, v⟩/(‖u‖‖v‖), and cosines "
                  "never exceed 1. The theorem is what "
                  "makes 'angle between vectors' legal in "
                  "any inner product space.",
                  "Cauchy–Schwarz is the licence for "
                  "angles, projections and correlations.")],
                "Forgetting the absolute value: ⟨u, v⟩ can "
                "be negative (opposite directions), so the "
                "bound is |⟨u, v⟩| ≤ ‖u‖‖v‖, not a "
                "one-sided claim about positivity."),
            "1": level(
                ["Prove the inequality from ‖x − ty‖² ≥ 0",
                 "Determine the equality case"],
                [("Set up",
                  "Fix vectors x, y with y ≠ 0 (if y = 0 "
                  "both sides are 0). For every real t, "
                  "‖x − ty‖² ≥ 0.",
                  "A squared length is never negative — "
                  "the one fact the proof spends."),
                 ("Expand the quadratic",
                  "‖x − ty‖² = ‖y‖²t² − 2⟨x, y⟩t + ‖x‖². "
                  "This quadratic in t is ≥ 0 for all t, "
                  "so its discriminant is ≤ 0: "
                  "4⟨x, y⟩² − 4‖x‖²‖y‖² ≤ 0.",
                  "A quadratic that never dips below zero "
                  "cannot have two distinct roots."),
                 ("Read off the inequality",
                  "⟨x, y⟩² ≤ ‖x‖²‖y‖², and taking square "
                  "roots (both sides non-negative): "
                  "|⟨x, y⟩| ≤ ‖x‖‖y‖. ∎",
                  "The discriminant condition is exactly "
                  "Cauchy–Schwarz."),
                 ("Equality case",
                  "Equality needs ‖x − ty‖ = 0 for the "
                  "minimising t = ⟨x, y⟩/‖y‖², i.e. x = "
                  "ty: x and y linearly dependent (or "
                  "y = 0).",
                  "The minimum of the quadratic is 0 "
                  "exactly in the parallel case.")],
                "Applying the discriminant argument with "
                "‖y‖² = 0: if y = 0 the 'quadratic' "
                "degenerates — handle y = 0 separately "
                "(both sides are 0)."),
            "2": level(
                ["Prove Cauchy–Schwarz rigorously in a real "
                 "inner product space",
                 "Characterise equality exactly"],
                [("Where this proof sits",
                  "Logical ancestry: Definition — inner "
                  "product and norm → ‖x − ty‖² ≥ 0 → "
                  "Discriminant of a non-negative quadratic "
                  "→ Theorem — Cauchy–Schwarz. The steps "
                  "below reproduce the recorded main proof "
                  "(MN-PRF-000037) rigorously.",
                  "The proof needs only the inner-product "
                  "axioms and one order fact: squares are "
                  "non-negative."),
                 ("Step 1",
                  "Let x, y ∈ F, y ≠ 0. For t ∈ ℝ define "
                  "q(t) = ‖x − ty‖² = ‖y‖²t² − 2⟨x, y⟩t + "
                  "‖x‖², expanding via bilinearity and "
                  "symmetry of the real inner product.",
                  "The expansion is pure inner-product "
                  "algebra."),
                 ("Step 2",
                  "q(t) ≥ 0 for all t, with ‖y‖² > 0. A "
                  "quadratic At² + Bt + C with A > 0 that "
                  "is everywhere ≥ 0 has discriminant "
                  "B² − 4AC ≤ 0 (otherwise it has two "
                  "distinct real roots and dips below 0 "
                  "between them).",
                  "Non-negativity of q is the norm axiom "
                  "‖·‖² ≥ 0."),
                 ("Step 3",
                  "Hence 4⟨x, y⟩² − 4‖x‖²‖y‖² ≤ 0, i.e. "
                  "⟨x, y⟩² ≤ ‖x‖²‖y‖². Taking square roots: "
                  "|⟨x, y⟩| ≤ ‖x‖‖y‖. The case y = 0 is "
                  "immediate (both sides 0). ∎",
                  "Square roots preserve order on "
                  "non-negative reals."),
                 ("Step 4 — equality",
                  "Equality holds iff q(t₀) = 0 at the "
                  "vertex t₀ = ⟨x, y⟩/‖y‖², iff x = t₀y "
                  "(norm zero iff vector zero), iff x, y "
                  "are linearly dependent.",
                  "The equality condition is read off "
                  "the same quadratic.")],
                "Claiming the finite-sum form is the "
                "whole theorem: sums are the ℝⁿ special "
                "case. The recorded statement is the "
                "general inner-product form (functions, "
                "integrals included), which is why the "
                "formal declaration is "
                "abs_real_inner_le_norm, not the Finset "
                "sum form."),
        },
        "Cycle 21: admitted (Wave 3, Cauchy–Schwarz "
        "Inequality) — Cauchy 1821; Bunyakovsky 1859; "
        "Schwarz 1888."),
]

# ------------------------------------------------------------------
# Proofs (PRF-000029..38): main + independent_route per theorem.
# ------------------------------------------------------------------
def ai_block(vrf_id):
    return {
        "ai_discovery": {"value": "none", "agent_id": None,
                         "evidence_ref": None,
                         "note": "Absent — human discovery."},
        "ai_formalisation": {
            "value": "none", "agent_id": None,
            "evidence_ref": None,
            "note": "Formalised versions exist in Lean/Mathlib — "
                    "translation of an existing result, not a "
                    "new discovery."},
        "ai_verification": {
            "value": "evidenced", "agent_id": AGENT,
            "evidence_ref": vrf_id,
            "note": "The local MATHNET Lean replay "
                    "(VerifyClassics.lean, 6 Dec 2026) was "
                    "executed by a Muse AI subagent (Banzai) — "
                    "an AI-run check of existing Mathlib "
                    "formalisations, not an AI discovery and "
                    "not an independent human review."}}


AI_NONE = {
    "ai_discovery": {"value": "none", "agent_id": None,
                     "evidence_ref": None, "note": "Absent."},
    "ai_formalisation": {"value": "none", "agent_id": None,
                         "evidence_ref": None,
                         "note": "None recorded."},
    "ai_verification": {"value": "none", "agent_id": None,
                        "evidence_ref": None,
                        "note": "None recorded."}}


def ev_main(lit_ref, lit_note, peer_note, fml_decl, fml_file,
            fml_line, vrf_id, indep_id, indep_note):
    return {
        "established_proof_in_literature": {
            "value": "present", "evidence_ref": lit_ref,
            "note": lit_note},
        "peer_reviewed_publication": {
            "value": "absent", "evidence_ref": None,
            "note": peer_note},
        "formal_lean_verification": {
            "value": "present", "evidence_ref": vrf_id,
            "note": f"Formalised in Mathlib as {fml_decl} "
                    f"({fml_file}:{fml_line}). Local MATHNET "
                    f"replay: VerifyClassics.lean type-checked "
                    f"it against the Mathlib v4.36.0 pre-built "
                    f"cache, exit 0, standard axioms only; "
                    f"upstream proofs not recompiled from "
                    f"source. Separate from the core-Lean "
                    f"demonstration run shown in the Lean "
                    f"Centre."},
        "independent_reproduction": {
            "value": "present", "evidence_ref": indep_id,
            "note": indep_note},
        "ai_contribution": {
            "value": "absent", "evidence_ref": None,
            "note": "None in the discovery — a classical "
                    "human proof. AI formalisation of a "
                    "classic like this would be translation "
                    "work, not a new discovery, and none is "
                    "claimed here."}}


def ev_indep(lit_ref, lit_note, main_id, main_vrf, indep_note):
    return {
        "established_proof_in_literature": {
            "value": "present", "evidence_ref": lit_ref,
            "note": lit_note},
        "peer_reviewed_publication": {
            "value": "absent", "evidence_ref": None,
            "note": "Textbook/encyclopedia literature, not a "
                    "journal publication."},
        "formal_lean_verification": {
            "value": "absent", "evidence_ref": None,
            "note": f"No separate formalisation of this route "
                    f"is recorded; the theorem's formal "
                    f"verification is recorded on the main "
                    f"proof ({main_id}) via {main_vrf}."},
        "independent_reproduction": {
            "value": "present", "evidence_ref": main_id,
            "note": indep_note},
        "ai_contribution": {
            "value": "absent", "evidence_ref": None,
            "note": "None."}}


def proof(pid, tid, title, route, steps, mistakes, technique,
          author, author_note, date, pubrefs, urls, fml, vstatus,
          evidence, ai, ancestry_logical, ancestry_historical,
          reason):
    return {"id": pid, "theorem_id": tid, "title": title,
            "route_class": route, "proof": steps,
            "mistakes": mistakes, "technique": technique,
            "author": author, "author_note": author_note,
            "date": date, "publication_reference": pubrefs,
            "source_url": urls, "formalisation": fml,
            "verification_status": vstatus,
            "human_review_status": "unreviewed",
            "status": "PROVED", "evidence": evidence,
            "ai_contribution": ai,
            "ancestry_logical": ancestry_logical,
            "ancestry_historical": ancestry_historical,
            "revision_history": rev(reason)}


def anc_text(title, desc):
    return {"title": title, "kind": "text", "desc": desc}


def anc_thm(title, thm_id, desc):
    return {"title": title, "kind": "theorem",
            "theorem_id": thm_id, "desc": desc}


def anc_con(title, concept_id, desc):
    return {"title": title, "kind": "concept",
            "concept_id": concept_id, "desc": desc}


PROOFS = [
    proof(
        "MN-PRF-000029", "MN-THM-000017",
        "The inverse-pairing proof — the main proof", "main",
        ["<strong>Every residue has a partner.</strong> Let p be prime. For each a in 1, …, p−1, gcd(a, p) = 1, so Bézout's identity gives ax + py = 1 for some integers x, y — that is, ax ≡ 1 (mod p). Every residue has exactly one inverse modulo p.",
         "<strong>Only ±1 are their own partners.</strong> If a² ≡ 1 (mod p) then p divides (a−1)(a+1). By Euclid's lemma, p divides a−1 or a+1, so a ≡ 1 or a ≡ −1 (mod p). Every other residue pairs with a different inverse.",
         "<strong>Pairs cancel; the loners remain.</strong> In (p−1)! each inverse pair multiplies to 1 mod p. What survives is 1 × (p−1) ≡ −1 (mod p). So (p−1)! ≡ −1 (mod p) for every prime p.",
         "<strong>Composites never work.</strong> If n is composite and n ≠ 4, n's factors both appear among 1, …, n−1 (for n = p² with p > 2, use p and 2p), so n divides (n−1)! and the remainder is 0. For n = 4, 3! = 6 ≡ 2 (mod 4). Either way (n−1)! ≢ −1 (mod n), so the congruence certifies primality."],
        "The classic slip is pairing inverses modulo a composite number: mod 8, the residues 3 and 5 are also self-inverse (3² = 9 ≡ 1, 5² = 25 ≡ 1), because Euclid's lemma fails without primality. A second slip is forgetting the n = 4 case in the composite direction — 3! mod 4 = 2, not 0, though still not −1.",
        "inverse pairing modulo a prime (Bézout inverses; Euclid's lemma for self-inverse residues)",
        "unknown",
        "Standard elementary proof, as recorded by Wikipedia and Poritz. The theorem's first proof was Lagrange's (1771), by a different route — recorded as the independent route MN-PRF-000030. No single author is claimed for the pairing presentation.",
        "unknown",
        ["MN-SRC-000047", "MN-SRC-000048"], WILSON_URLS,
        "MN-FML-000018", "verified",
        ev_main(
            "MN-SRC-000047",
            "Wikipedia 'Wilson's theorem', elementary proof: pair each residue with its inverse; 'by Euclid's lemma' the only self-inverse residues are ±1, so (p−1)! ≡ −1 (mod p); composite modulus gives (n−1)! ≡ 0 (mod n) for n ≠ 4. Poritz §3.2 states the same proof with the self-inverse lemma and inverses from Bézout (Corollary 2.2.1 via §2.2).",
            "The theorem predates the modern peer-review system (first stated c. 1000, first proof 1771), and this record's verified sources are an encyclopedia article and a university textbook — no peer-reviewed journal publication is claimed.",
            "Nat.prime_iff_fac_equiv_neg_one",
            "Mathlib/NumberTheory/Wilson.lean", 127,
            "MN-VRF-000019", "MN-PRF-000030",
            "Lagrange's polynomial proof (MN-PRF-000030) reaches Wilson's theorem through Fermat's little theorem and root-counting — a genuinely different foundation from inverse pairing. (No independent re-run of MATHNET's own Lean check exists yet — backlog MN-BL-11.)"),
        ai_block("MN-VRF-000019"),
        [anc_con("Definition — prime number", "c-prime",
                 "p prime: p > 1 with no divisors but 1 and p. Primality is what makes every residue invertible and Euclid's lemma applicable."),
         anc_thm("Bézout's identity — inverses exist", "MN-THM-000007",
                 "gcd(a, p) = 1, so Bézout gives ax + py = 1: a has an inverse modulo p (Poritz Corollary 2.2.1, proved in §2.2 from Bézout)."),
         anc_thm("Euclid's lemma — only ±1 self-inverse", "MN-THM-000006",
                 "a² ≡ 1 (mod p) gives p ∣ (a−1)(a+1); Euclid's lemma splits this into a ≡ ±1 (Wikipedia: 'by Euclid's lemma')."),
         anc_text("Pair the residues",
                  "Pair each a ∈ {2, …, p−2} with its inverse a⁻¹ ≠ a; each pair contributes 1 to (p−1)! mod p."),
         anc_text("Composite case",
                  "Composite n ≠ 4 divides (n−1)!; n = 4 gives 3! ≡ 2 (mod 4). So (n−1)! ≡ −1 (mod n) forces n prime."),
         anc_thm("Theorem — Wilson's theorem", "MN-THM-000017",
                 "The conclusion: n > 1 is prime iff (n−1)! ≡ −1 (mod n).")],
        [{"when": "c. 1000", "title": "Ibn al-Haytham states the theorem",
          "desc": "The theorem was first stated by Ibn al-Haytham c. 1000 AD (Wikipedia; Poritz: 'first stated by Ibn al-Haytham nearly 800 years earlier' than its 1770 announcement)."},
         {"when": "1770", "title": "Waring announces it, crediting Wilson",
          "desc": "Edward Waring announced the theorem in 1770, crediting his student John Wilson — the source of the name (Wikipedia)."},
         {"when": "1771", "title": "Lagrange's first proof",
          "desc": "Joseph-Louis Lagrange gave the first proof in 1771 (Nouveaux Mémoires, Berlin, vol. 2, pp. 125–137) — recorded as the independent route MN-PRF-000030."}],
        "Cycle 21: admitted with Wilson's Theorem (MN-THM-000017) as the main proof."),
    proof(
        "MN-PRF-000030", "MN-THM-000017",
        "Lagrange's polynomial proof (via Fermat's little theorem)",
        "independent_route",
        ["<strong>Two polynomials that agree everywhere.</strong> Let p be prime. By Fermat's little theorem, every a ∈ {1, …, p−1} satisfies a^(p−1) ≡ 1 (mod p), so x^(p−1) − 1 and (x−1)(x−2)…(x−(p−1)) have the same p−1 roots mod p.",
         "<strong>Their difference has too many roots.</strong> The difference g(x) − h(x) has degree at most p−2 (the x^(p−1) terms cancel) but vanishes at all p−1 nonzero residues. A non-zero polynomial of degree d over a field has at most d roots, so g − h ≡ 0: the two polynomials are identical mod p.",
         "<strong>Compare constant terms.</strong> g(0) = −1 and h(0) = (−1)^(p−1)(p−1)! ≡ (p−1)! (mod p) for odd p. Hence (p−1)! ≡ −1 (mod p). (For p = 2: 1! = 1 ≡ −1 (mod 2).)",
         "<strong>The converse is the composite case.</strong> As in the main proof, composite n gives (n−1)! ≢ −1 (mod n) (0 for n ≠ 4; 2 for n = 4), so the congruence implies primality."],
        "The root-count step needs a field: over ZMod n for composite n a degree-d polynomial can have more than d roots (x² − 1 mod 8 has four roots: 1, 3, 5, 7). The proof is prime-only until the composite case is handled separately.",
        "polynomial root-counting via Fermat's little theorem (Lagrange)",
        ["MN-CON-000018"],
        "Joseph-Louis Lagrange's 1771 proof compared coefficients of x^(p−1) − 1 expanded two ways; recorded here in the equivalent Fermat-polynomial form (Wikipedia, 'Proof using Fermat's little theorem'). The route's foundation — Fermat's little theorem plus root-counting — is Lagrange's.",
        "1771",
        ["MN-SRC-000047"],
        ["https://en.wikipedia.org/wiki/Wilson%27s_Theorem"],
        None, "not_attempted",
        ev_indep(
            "MN-SRC-000047",
            "Wikipedia 'Wilson's theorem', 'Proof using Fermat's little theorem': x^(p−1) − 1 and (x−1)…(x−(p−1)) agree on all p−1 nonzero residues; their difference has degree ≤ p−2, hence is zero; comparing constant terms gives (p−1)! ≡ −1 (mod p). Lagrange's 1771 first proof (Nouveaux Mémoires, Berlin, vol. 2, pp. 125–137) is the historical source of this route.",
            "MN-PRF-000029", "MN-VRF-000019",
            "Independent of the pairing route: polynomial root-counting built on Fermat's little theorem, rather than inverse pairing built on Bézout and Euclid's lemma."),
        AI_NONE,
        [anc_thm("Fermat's little theorem", "MN-THM-000008",
                 "Every nonzero residue mod p is a root of x^(p−1) − 1 (Fermat's little theorem, MN-THM-000008)."),
         anc_text("Root-counting over a field",
                  "A non-zero polynomial of degree d over a field has at most d roots; the difference of the two polynomials has degree ≤ p−2 and p−1 roots, so it is zero."),
         anc_text("Compare constant terms",
                  "x^(p−1) − 1 at x = 0 is −1; (x−1)…(x−(p−1)) at x = 0 is (−1)^(p−1)(p−1)! — equal mod p gives (p−1)! ≡ −1."),
         anc_thm("Theorem — Wilson's theorem", "MN-THM-000017",
                 "The conclusion: (p−1)! ≡ −1 (mod p) for prime p, with the composite case giving the converse.")],
        [{"when": "1771", "title": "Lagrange's first proof",
          "desc": "Joseph-Louis Lagrange, 'Démonstration d'un théorème nouveau concernant les nombres premiers', Nouveaux Mémoires de l'Académie royale des sciences et belles-lettres de Berlin, vol. 2, pp. 125–137 (1771) — the first proof of Wilson's theorem (Wikipedia)."}],
        "Cycle 21: admitted with Wilson's Theorem (MN-THM-000017) as an independent route."),
    proof(
        "MN-PRF-000031", "MN-THM-000018",
        "The Bézout construction — the main proof", "main",
        ["<strong>Mix the moduli into 1.</strong> For coprime m, n, Bézout's identity gives integers u, v with um + vn = 1. The two pieces um and vn are the building blocks: vn ≡ 1 (mod m) and um ≡ 1 (mod n).",
         "<strong>Scale and add.</strong> Given remainders a (mod m) and b (mod n), set x = a·vn + b·um. Mod m the second term vanishes and x ≡ a; mod n the first vanishes and x ≡ b. Both congruences hold at once — a solution exists.",
         "<strong>Uniqueness modulo mn.</strong> If x and x′ both solve the system, m and n both divide x − x′. Write x − x′ = mk; n ∣ mk with gcd(m, n) = 1 forces n ∣ k (Euclid's lemma), so mn ∣ (x − x′): the solution is unique modulo mn.",
         "<strong>More moduli by induction.</strong> For pairwise coprime m₁, …, mₖ, solve the first two congruences to get one class modulo m₁m₂ (still coprime to m₃), then solve against m₃, and so on. The pair case gives the general theorem."],
        "The standard mistake is dropping coprimality: x ≡ 1 (mod 4), x ≡ 2 (mod 6) has no solution (parity conflict). A subtler one is claiming uniqueness as an integer rather than modulo mn — solutions form a whole residue class x₀ + mnℤ.",
        "constructive Bézout combination + induction (Qin's Da-yan-shu in modern form)",
        ["MN-CON-000020"],
        "Qin Jiushao gave the complete solution (Da-yan-shu) in 1247 (Wikipedia); the recorded proof is that algorithm in its modern Bézout form (Wikipedia's constructive proof; Brilliant's extended-Euclid construction). Sunzi posed the original problem (MN-CON-000019).",
        "1247",
        ["MN-SRC-000049", "MN-SRC-000050"], CRT_URLS,
        "MN-FML-000019", "verified",
        ev_main(
            "MN-SRC-000049",
            "Wikipedia 'Chinese remainder theorem', constructive proof: from m₁n₁ + m₂n₂ = 1 (Bézout) the solution is x = a₁m₂n₂ + a₂m₁n₁, extended to k moduli by induction; Brilliant gives the same construction via extended-Euclid inverses and proves uniqueness (two solutions differ by a multiple of every modulus, hence of the product).",
            "The result's sources are a 13th-century Chinese text as reported by an encyclopedia and an expository wiki — no peer-reviewed journal publication is claimed.",
            "ZMod.chineseRemainder",
            "Mathlib/Data/ZMod/Basic.lean", 888,
            "MN-VRF-000020", "MN-PRF-000032",
            "The injective-map counting proof (MN-PRF-000032) proves existence from uniqueness plus equal finite cardinalities — a counting argument, not a construction. Two routes with different logical foundations. (No independent re-run of MATHNET's own Lean check exists yet — backlog MN-BL-11.)"),
        ai_block("MN-VRF-000020"),
        [anc_thm("Bézout's identity — the mixture", "MN-THM-000007",
                 "um + vn = 1 for coprime m, n (Bézout's identity, MN-THM-000007) — the two summands are the construction's pieces."),
         anc_text("Construction x = a·vn + b·um",
                  "Each term supplies one congruence and vanishes modulo the other modulus."),
         anc_thm("Euclid's lemma — uniqueness", "MN-THM-000006",
                 "n ∣ mk with gcd(m, n) = 1 forces n ∣ k (Euclid's lemma in coprime form), so coprime divisors combine: mn ∣ (x − x′)."),
         anc_con("Definition — induction", "c-induct",
                 "The k-moduli case follows by induction: solve two congruences, then treat the combined class as one congruence against the next modulus."),
         anc_thm("Theorem — Chinese remainder theorem", "MN-THM-000018",
                 "The conclusion: solutions exist for pairwise coprime moduli and are unique modulo the product; ZMod (mn) ≅ ZMod m × ZMod n.")],
        [{"when": "3rd–5th century CE", "title": "Sunzi's remainder problem",
          "desc": "The Sunzi Suanjing asks for a number with remainders 2, 3, 2 modulo 3, 5, 7 (answer 23) — a problem and method, 'not a theorem by modern standards' (Wikipedia)."},
         {"when": "1247", "title": "Qin Jiushao's complete solution",
          "desc": "Qin Jiushao's Da-yan-shu (1247) gives the complete general solution for pairwise coprime moduli (Wikipedia)."}],
        "Cycle 21: admitted with the Chinese Remainder Theorem (MN-THM-000018) as the main proof."),
    proof(
        "MN-PRF-000032", "MN-THM-000018",
        "The counting proof (injective residue map)",
        "independent_route",
        ["<strong>The residue map.</strong> Let N = mn with gcd(m, n) = 1. Map each x ∈ {0, …, N−1} to its pair of residues (x mod m, x mod n). There are N inputs and exactly m·n = N possible residue pairs.",
         "<strong>The map is injective.</strong> If x and x′ have the same residues mod m and mod n, then m ∣ (x − x′) and n ∣ (x − x′), so mn ∣ (x − x′) (coprime divisors combine, via Euclid's lemma). Within {0, …, N−1} that forces x = x′.",
         "<strong>Injective between equal finite sets is surjective.</strong> N distinct inputs give N distinct pairs among N possible pairs — every pair (a, b) occurs. So a solution to x ≡ a (mod m), x ≡ b (mod n) exists, and injectivity says it is unique mod N.",
         "<strong>The ring form.</strong> The residue map respects addition and multiplication, so it is a ring isomorphism ZMod (mn) ≃+* ZMod m × ZMod n — the exact form Mathlib formalises."],
        "The counting step collapses without finiteness or equal cardinalities: an injective map between infinite sets need not be surjective. The proof also quietly uses uniqueness (injectivity) to get existence — reversing the main proof's order.",
        "counting / pigeonhole-style injectivity argument",
        "unknown",
        "Standard counting proof (Wikipedia, 'Existence (first proof)'). No single traceable author is claimed for this route.",
        "unknown",
        ["MN-SRC-000049"],
        ["https://en.wikipedia.org/wiki/Chinese_remainder_theorem"],
        None, "not_attempted",
        ev_indep(
            "MN-SRC-000049",
            "Wikipedia 'Chinese remainder theorem': the map x mod N ↦ (x mod m, x mod n) is injective by uniqueness (two numbers with the same residues differ by a multiple of N), and an injective map between two finite sets of equal size N is surjective — existence follows, and the map is the ring isomorphism ℤ/Nℤ ≅ ℤ/mℤ × ℤ/nℤ.",
            "MN-PRF-000031", "MN-VRF-000020",
            "Independent of the Bézout construction: existence is proved by counting, not by building x. The two routes share only the uniqueness step."),
        AI_NONE,
        [anc_text("The residue map",
                  "x ↦ (x mod m, x mod n) from {0, …, mn−1} to the mn residue pairs."),
         anc_thm("Euclid's lemma — injectivity", "MN-THM-000006",
                 "Same residues mod m and mod n give mn ∣ (x − x′) via Euclid's lemma in coprime form — the map is injective."),
         anc_thm("Pigeonhole principle — injective is surjective", "MN-THM-000011",
                 "An injective map between finite sets of equal cardinality hits every value (the counting content of the pigeonhole principle, MN-THM-000011)."),
         anc_thm("Theorem — Chinese remainder theorem", "MN-THM-000018",
                 "The conclusion: every residue pair occurs exactly once mod mn — existence, uniqueness, and the ring isomorphism.")],
        [{"when": "unknown", "title": "The counting proof",
          "desc": "Standard modern proof via injectivity of the residue map (Wikipedia). Date of first use unknown."}],
        "Cycle 21: admitted with the Chinese Remainder Theorem (MN-THM-000018) as an independent route."),
    proof(
        "MN-PRF-000033", "MN-THM-000019",
        "The permutation proof — the main proof", "main",
        ["<strong>The reduced residues.</strong> Let gcd(a, n) = 1 and let R be the φ(n) residues mod n coprime to n (e.g. {1, 3, 7, 9} mod 10). Multiply every element of R by a, taking residues mod n.",
         "<strong>Multiplication by a shuffles R.</strong> Each product ar is still coprime to n, and the products are all distinct: ar ≡ as (mod n) implies r ≡ s, because a has an inverse mod n — Bézout's identity gives ax + ny = 1 from gcd(a, n) = 1. So aR is R in a different order.",
         "<strong>Compare the products.</strong> ∏(ar) ≡ ∏r (mod n), i.e. a^φ(n) · ∏R ≡ ∏R (mod n). The product ∏R is coprime to n, hence invertible; cancelling it leaves a^φ(n) ≡ 1 (mod n).",
         "<strong>Fermat is the prime case.</strong> For prime p, R = {1, …, p−1} and φ(p) = p − 1: a^(p−1) ≡ 1 (mod p) — Fermat's little theorem."],
        "Cancelling a factor that is not coprime to n is the fatal slip: mod 6, 2·3 ≡ 2·0 yet 3 ≢ 0. Cancellation mod n is safe exactly for invertible factors — which is why the proof runs on the reduced residues, not all residues. Dropping gcd(a, n) = 1 also fails: 2^φ(4) ≡ 0 (mod 4).",
        "permutation of the reduced residue system (cancellation via Bézout invertibility)",
        ["MN-CON-000003"],
        "Leonhard Euler's theorem (1763). The recorded proof is the modern permutation presentation (Wikipedia; Conrad Theorem 1.2); Conrad's footnote 4 records that Euler's own 1763 proof differs in detail from this presentation — the theorem and its generalisation of Fermat are Euler's.",
        "1763",
        ["MN-SRC-000051", "MN-SRC-000052"], EULER_URLS,
        "MN-FML-000020", "verified",
        ev_main(
            "MN-SRC-000051",
            "Wikipedia 'Euler's theorem', direct proof: multiplication by a permutes the reduced residue system; comparing products and cancelling (cancellation justified by Bézout's lemma) gives a^φ(n) ≡ 1 (mod n). Conrad Theorem 1.2 states and proves the same result, with φ defined by counting coprime residues.",
            "Euler's 1763 publication predates the modern peer-review system, and this record's verified sources are an encyclopedia article and university course notes — no peer-reviewed journal publication is claimed.",
            "Nat.ModEq.pow_totient",
            "Mathlib/FieldTheory/Finite/Basic.lean", 531,
            "MN-VRF-000021", "MN-PRF-000034",
            "The group-theoretic proof (MN-PRF-000034) derives the theorem from Lagrange's theorem on the unit group (ZMod n)ˣ — abstract group theory rather than explicit residue permutation. (No independent re-run of MATHNET's own Lean check exists yet — backlog MN-BL-11.)"),
        ai_block("MN-VRF-000021"),
        [anc_thm("Bézout's identity — a is invertible", "MN-THM-000007",
                 "gcd(a, n) = 1 gives ax + ny = 1 (Bézout), so a has an inverse mod n; cancellation and distinctness both rest on this."),
         anc_text("The reduced residue system",
                  "R = residues mod n coprime to n; |R| = φ(n) by definition of the totient."),
         anc_text("Multiplication by a permutes R",
                  "ar stays coprime to n, and ar ≡ as implies r ≡ s via a⁻¹ — aR = R as sets."),
         anc_thm("Fermat's little theorem — the prime case", "MN-THM-000008",
                 "For prime p, φ(p) = p − 1 and the theorem specialises to Fermat's little theorem (MN-THM-000008) — the generalises edge."),
         anc_thm("Theorem — Euler's totient theorem", "MN-THM-000019",
                 "The conclusion: a^φ(n) ≡ 1 (mod n) whenever gcd(a, n) = 1.")],
        [{"when": "1736", "title": "Euler proves Fermat's little theorem",
          "desc": "Euler published the first proof of Fermat's little theorem in 1736 (Wikipedia)."},
         {"when": "1763", "title": "Euler's generalisation",
          "desc": "Theorema 11, Novi Commentarii academiae scientiarum Petropolitanae 8, p. 102 (1763): a^φ(n) ≡ 1 (mod n) for coprime a, n (Wikipedia). Euler's own proof differs in detail from the modern permutation form (Conrad, footnote 4)."}],
        "Cycle 21: admitted with Euler's Totient Theorem (MN-THM-000019) as the main proof."),
    proof(
        "MN-PRF-000034", "MN-THM-000019",
        "The group-theoretic proof (Lagrange's theorem)",
        "independent_route",
        ["<strong>The units form a group.</strong> The residues mod n coprime to n, under multiplication mod n, form a group (ZMod n)ˣ: products of units are units, 1 is the identity, and inverses exist by Bézout. Its order is φ(n).",
         "<strong>Lagrange's theorem.</strong> In a finite group, the order of any element divides the order of the group. So for a unit a, a^φ(n) = 1 in (ZMod n)ˣ.",
         "<strong>Back to congruences.</strong> a^φ(n) = 1 in the unit group means a^φ(n) ≡ 1 (mod n) — Euler's theorem. The permutation proof is the same argument with the group structure made explicit."],
        "The group proof can feel like it hides the work: Lagrange's theorem itself is proved by coset counting, which is the permutation idea in abstract dress. The two routes are independent as presentations, not as ultimate foundations — recorded honestly.",
        "group theory (Lagrange's theorem on the unit group)",
        "unknown",
        "Standard group-theoretic proof (Wikipedia, first proof). No single traceable author is claimed for this route; Lagrange's theorem is the named ingredient.",
        "unknown",
        ["MN-SRC-000051"],
        ["https://en.wikipedia.org/wiki/Euler%27s_theorem"],
        None, "not_attempted",
        ev_indep(
            "MN-SRC-000051",
            "Wikipedia 'Euler's theorem', group proof: the residues coprime to n form the unit group (ZMod n)ˣ of order φ(n); by Lagrange's theorem a^φ(n) = 1 for every unit a, i.e. a^φ(n) ≡ 1 (mod n).",
            "MN-PRF-000033", "MN-VRF-000021",
            "Independent presentation: abstract group order argument instead of explicit residue permutation. (Lagrange's theorem's own coset proof is related counting — the routes share ancestry at one remove, noted in the mistakes field.)"),
        AI_NONE,
        [anc_thm("Bézout's identity — units have inverses", "MN-THM-000007",
                 "gcd(a, n) = 1 gives an inverse mod n via Bézout — what makes the coprime residues a group."),
         anc_text("Lagrange's theorem",
                  "The order of an element of a finite group divides the group's order; applied to (ZMod n)ˣ of order φ(n)."),
         anc_thm("Theorem — Euler's totient theorem", "MN-THM-000019",
                 "The conclusion: a^φ(n) ≡ 1 (mod n) for every unit a.")],
        [{"when": "unknown", "title": "The group-theoretic proof",
          "desc": "Standard proof via Lagrange's theorem applied to the unit group (Wikipedia). Date of first use unknown."}],
        "Cycle 21: admitted with Euler's Totient Theorem (MN-THM-000019) as an independent route."),
    proof(
        "MN-PRF-000035", "MN-THM-000020",
        "The elementary proof (clearing denominators) — the main proof",
        "main",
        ["<strong>Clear the denominators.</strong> Let p/q in lowest terms (q > 0, gcd(p, q) = 1) be a root of aₙxⁿ + … + a₀ with integer coefficients. Substituting x = p/q and multiplying by qⁿ: aₙpⁿ + aₙ₋₁pⁿ⁻¹q + … + a₁pqⁿ⁻¹ + a₀qⁿ = 0.",
         "<strong>p divides the constant term.</strong> Every term except a₀qⁿ contains a factor p, so p ∣ a₀qⁿ. No prime factor of p divides q (lowest terms), so by Euclid's lemma each prime factor of p divides a₀ — hence p ∣ a₀.",
         "<strong>q divides the leading coefficient.</strong> Symmetrically, every term except aₙpⁿ contains a factor q, so q ∣ aₙpⁿ, and gcd(q, p) = 1 gives q ∣ aₙ by the same lemma.",
         "<strong>So the candidates are finite.</strong> Every rational root is p/q with p | a₀ and q | aₙ — finitely many candidates to test. (The theorem filters; it does not promise any candidate works: x² − 2 has candidates ±1, ±2 and no rational root.)"],
        "Forgetting 'lowest terms' breaks the theorem: 2/4 is a root of 2x − 1 but 4 ∤ 2. Another slip is applying Euclid's lemma to p directly when p is composite — the step p ∣ a₀qⁿ ⇒ p ∣ a₀ is Euclid's lemma applied prime by prime (coprime cancellation).",
        "denominator clearing + Euclid's lemma (coprime cancellation)",
        "unknown",
        "Standard elementary proof (Wikipedia). The theorem's author is unknown; Britannica credits Descartes with devising the test, recorded on the theorem record — no first proof is claimed here.",
        "unknown",
        ["MN-SRC-000053"],
        ["https://en.wikipedia.org/wiki/Rational_root_theorem"],
        "MN-FML-000021", "verified",
        ev_main(
            "MN-SRC-000053",
            "Wikipedia 'Rational root theorem', elementary proof: clearing denominators gives aₙpⁿ + … + a₀qⁿ = 0; every term but a₀qⁿ is divisible by p, and 'by Euclid's lemma p must divide a₀'; symmetrically q divides aₙ. OpenStax §5.5 states the Rational Zero Theorem in the same form.",
            "This record's verified sources are an encyclopedia article, an open textbook and Britannica — no peer-reviewed journal publication is claimed, and the theorem's origin is untraced.",
            "num_dvd_of_is_root (+ den_dvd_of_is_root)",
            "Mathlib/RingTheory/Polynomial/RationalRoot.lean", 68,
            "MN-VRF-000022", "MN-PRF-000036",
            "The Gauss's-lemma proof (MN-PRF-000036) factors out the primitive polynomial qx − p over ℤ — polynomial factorisation machinery instead of term-by-term divisibility. (No independent re-run of MATHNET's own Lean check exists yet — backlog MN-BL-11.)"),
        ai_block("MN-VRF-000022"),
        [anc_thm("Euclid's lemma — coprime cancellation", "MN-THM-000006",
                 "p ∣ a₀qⁿ with gcd(p, q) = 1 forces p ∣ a₀: Euclid's lemma (MN-THM-000006) applied to each prime factor of p (Wikipedia: 'by Euclid's lemma p must divide a₀')."),
         anc_text("Clear denominators",
                  "f(p/q) = 0 becomes aₙpⁿ + aₙ₋₁pⁿ⁻¹q + … + a₀qⁿ = 0, an identity in integers."),
         anc_text("Two divisibility conclusions",
                  "p ∣ a₀qⁿ ⇒ p ∣ a₀ and q ∣ aₙpⁿ ⇒ q ∣ aₙ, by coprime cancellation."),
         anc_thm("Theorem — Rational Root Theorem", "MN-THM-000020",
                 "The conclusion: rational roots p/q in lowest terms satisfy p | a₀ and q | aₙ — finitely many candidates.")],
        [{"when": "unknown", "title": "The elementary proof",
          "desc": "Standard proof by clearing denominators and Euclid's lemma (Wikipedia). The theorem's origin is untraced; Britannica credits Descartes with devising the test (MN-SRC-000055)."}],
        "Cycle 21: admitted with the Rational Root Theorem (MN-THM-000020) as the main proof."),
    proof(
        "MN-PRF-000036", "MN-THM-000020",
        "The proof using Gauss's lemma", "independent_route",
        ["<strong>Factor over the rationals.</strong> If p/q in lowest terms is a root of f ∈ ℤ[x], then (x − p/q) divides f in ℚ[x], so (qx − p) divides f in ℚ[x]: f = (qx − p)·g for some g ∈ ℚ[x].",
         "<strong>Gauss's lemma lifts the factor to ℤ[x].</strong> qx − p is primitive (its coefficients are coprime). By Gauss's lemma, a primitive factor over ℚ of an integer polynomial can be taken over ℤ: g ∈ ℤ[x].",
         "<strong>Read off the end coefficients.</strong> Comparing constant terms: a₀ = (−p)·g(0), so p ∣ a₀. Comparing leading coefficients: aₙ = q·(leading coefficient of g), so q ∣ aₙ. ∎"],
        "Gauss's lemma is doing real work: over ℚ[x] the factorisation is trivial, and without primitivity the cofactor g could have fractional coefficients that hide the divisibility (e.g. 2x − 1 = (x − 1/2)·2).",
        "polynomial factorisation via Gauss's lemma (primitive polynomials)",
        ["MN-CON-000005"],
        "The route runs through Gauss's lemma on primitive polynomials (Wikipedia, 'Proof using Gauss's lemma'); Carl Friedrich Gauss (MN-CON-000005, existing contributor) is credited for the lemma, the application being standard.",
        "unknown",
        ["MN-SRC-000053"],
        ["https://en.wikipedia.org/wiki/Rational_root_theorem"],
        None, "not_attempted",
        ev_indep(
            "MN-SRC-000053",
            "Wikipedia 'Rational root theorem', proof using Gauss's lemma: p/q a root gives the primitive factor qx − p over ℚ, Gauss's lemma promotes the cofactor to ℤ[x], and comparing constant and leading coefficients yields p | a₀ and q | aₙ.",
            "MN-PRF-000035", "MN-VRF-000022",
            "Independent of the elementary route: factorisation in ℤ[x] via Gauss's lemma instead of term-by-term divisibility after clearing denominators."),
        AI_NONE,
        [anc_text("Factor (qx − p) over ℚ",
                  "p/q a root of f gives f = (qx − p)·g in ℚ[x], with qx − p primitive."),
         anc_text("Gauss's lemma",
                  "A primitive factor over ℚ of an integer polynomial has its cofactor in ℤ[x] — so g ∈ ℤ[x]."),
         anc_text("Compare end coefficients",
                  "a₀ = −p·g(0) gives p | a₀; aₙ = q·lc(g) gives q | aₙ."),
         anc_thm("Theorem — Rational Root Theorem", "MN-THM-000020",
                 "The conclusion: p | a₀ and q | aₙ for every rational root p/q in lowest terms.")],
        [{"when": "unknown", "title": "The Gauss's-lemma proof",
          "desc": "Standard proof via Gauss's lemma on primitive polynomials (Wikipedia). Gauss's lemma is Gauss's; the application to rational roots is standard and undated here."}],
        "Cycle 21: admitted with the Rational Root Theorem (MN-THM-000020) as an independent route."),
    proof(
        "MN-PRF-000037", "MN-THM-000021",
        "The quadratic (discriminant) proof — the main proof", "main",
        ["<strong>Lengths squared are never negative.</strong> Fix vectors x, y in a real inner product space with y ≠ 0 (if y = 0 both sides of the inequality are 0). For every real t, ‖x − ty‖² ≥ 0.",
         "<strong>Expand into a quadratic.</strong> ‖x − ty‖² = ‖y‖²t² − 2⟨x, y⟩t + ‖x‖². This quadratic in t never dips below zero, so its discriminant cannot be positive: 4⟨x, y⟩² − 4‖x‖²‖y‖² ≤ 0.",
         "<strong>The discriminant is the inequality.</strong> ⟨x, y⟩² ≤ ‖x‖²‖y‖², and taking square roots of non-negative quantities: |⟨x, y⟩| ≤ ‖x‖‖y‖.",
         "<strong>Equality means parallel.</strong> Equality needs ‖x − t₀y‖ = 0 at the vertex t₀ = ⟨x, y⟩/‖y‖², i.e. x = t₀y — x and y linearly dependent. Conversely dependent vectors clearly give equality."],
        "Two slips recur: forgetting the absolute value (⟨x, y⟩ can be negative — the bound controls |⟨x, y⟩|), and running the discriminant argument when y = 0, where the 'quadratic' degenerates (handle y = 0 separately; both sides are 0).",
        "quadratic/discriminant argument from ‖x − ty‖² ≥ 0 (real inner product space)",
        ["MN-CON-000015"],
        "Augustin-Louis Cauchy published the sums form in 1821 (MN-CON-000015, existing contributor); the recorded proof is the quadratic argument in general inner-product form (Wikipedia, 'Proof by analyzing a quadratic'; Baraniuk §15.6 proves the same statement by the equivalent projection choice a = ⟨x, y⟩/⟨y, y⟩). Bunyakovsky (1859) and Schwarz (1888) extended it to integrals.",
        "1821",
        ["MN-SRC-000056", "MN-SRC-000057"], CS_URLS[:2],
        "MN-FML-000023", "verified",
        ev_main(
            "MN-SRC-000056",
            "Wikipedia 'Cauchy–Schwarz inequality': statement |⟨u, v⟩| ≤ ‖u‖‖v‖ with equality iff linearly dependent; quadratic proof — ‖x − ty‖² ≥ 0 for all t forces the discriminant ≤ 0. Baraniuk §15.6 states |⟨x, y⟩|² ≤ ⟨x, x⟩⟨y, y⟩ for a general inner product space with the same equality condition and proves it via ⟨x − ay, x − ay⟩ > 0.",
            "Cauchy's 1821 publication predates the modern peer-review system, and this record's verified sources are an encyclopedia article, a university textbook and MIT course material — no peer-reviewed journal publication is claimed.",
            "abs_real_inner_le_norm",
            "Mathlib/Analysis/InnerProductSpace/Basic.lean", 474,
            "MN-VRF-000024", "MN-PRF-000038",
            "The Lagrange-identity proof (MN-PRF-000038) exhibits the gap ‖u‖²‖v‖² − (u·v)² as an explicit sum of squares — an identity, not a discriminant argument. (No independent re-run of MATHNET's own Lean check exists yet — backlog MN-BL-11.)"),
        ai_block("MN-VRF-000024"),
        [anc_con("Definition — inner products & norms", "c-inner",
                 "⟨·, ·⟩ symmetric, bilinear, positive-definite; ‖x‖ = √⟨x, x⟩. The theorem is a statement about this structure."),
         anc_text("‖x − ty‖² ≥ 0",
                  "A squared norm is non-negative for every real t — the single order input."),
         anc_text("Discriminant ≤ 0",
                  "‖y‖²t² − 2⟨x, y⟩t + ‖x‖² ≥ 0 ∀t forces 4⟨x, y⟩² − 4‖x‖²‖y‖² ≤ 0."),
         anc_thm("Theorem — Cauchy–Schwarz Inequality", "MN-THM-000021",
                 "The conclusion: |⟨x, y⟩| ≤ ‖x‖‖y‖, equality iff x, y linearly dependent.")],
        [{"when": "1821", "title": "Cauchy's sums form",
          "desc": "Augustin-Louis Cauchy published the inequality for finite sums in 1821 (Wikipedia)."},
         {"when": "1859", "title": "Bunyakovsky's integral form",
          "desc": "Viktor Bunyakovsky published the integral version in 1859 (Wikipedia)."},
         {"when": "1888", "title": "Schwarz's modern proof",
          "desc": "Hermann Schwarz gave the modern proof of the integral form in 1888 (Wikipedia; the Cycle 21 brief said 1885 — the sourced date is used)."}],
        "Cycle 21: admitted with the Cauchy–Schwarz Inequality (MN-THM-000021) as the main proof."),
    proof(
        "MN-PRF-000038", "MN-THM-000021",
        "The Lagrange identity proof (finite sums)",
        "independent_route",
        ["<strong>Compute the gap.</strong> For real vectors u, v ∈ ℝⁿ, expand ‖u‖²‖v‖² − (u·v)² = (Σuᵢ²)(Σvᵢ²) − (Σuᵢvᵢ)². The diagonal terms uᵢ²vᵢ² cancel, leaving the cross terms.",
         "<strong>The gap is a sum of squares.</strong> Pairing the (i, j) and (j, i) cross terms: ‖u‖²‖v‖² − (u·v)² = ½Σᵢⱼ(uᵢvⱼ − uⱼvᵢ)² — Lagrange's identity. A sum of squares is ≥ 0, so (u·v)² ≤ ‖u‖²‖v‖², i.e. |u·v| ≤ ‖u‖‖v‖.",
         "<strong>Equality case.</strong> The gap is 0 iff every uᵢvⱼ − uⱼvᵢ = 0, iff u and v are linearly dependent. The identity proves the finite-sum form; the general inner-product form is the main proof's statement (sums are the ℝⁿ case)."],
        "The identity proves the ℝⁿ (finite-sum) form only. Presenting it as the whole theorem would understate the recorded statement, which covers every real inner product space (integrals included) — the scope limit is recorded, not hidden.",
        "Lagrange identity: gap as an explicit sum of squares",
        "unknown",
        "Standard ℝⁿ proof via Lagrange's identity (Wikipedia, ℝⁿ section). The identity bears Lagrange's name, but the opened source does not attribute it there, so the route author stays 'unknown' plainly rather than inferred.",
        "unknown",
        ["MN-SRC-000056"],
        ["https://en.wikipedia.org/wiki/Cauchy%E2%80%93Schwarz_inequality"],
        None, "not_attempted",
        ev_indep(
            "MN-SRC-000056",
            "Wikipedia 'Cauchy–Schwarz inequality', ℝⁿ section: ‖u‖²‖v‖² − (u·v)² = ½Σᵢⱼ(uᵢvⱼ − uⱼvᵢ)² ≥ 0, giving (Σuᵢvᵢ)² ≤ (Σuᵢ²)(Σvᵢ²) with equality iff u, v are linearly dependent. MIT OCW 18.065 Lecture 8 uses the same finite-sum form |(AB)ᵢⱼ|² ≤ ‖row i‖²‖column j‖².",
            "MN-PRF-000037", "MN-VRF-000024",
            "Independent of the discriminant route: an exact algebraic identity exhibiting the gap as a sum of squares, for the finite-sum form. The main proof covers the general inner-product statement."),
        AI_NONE,
        [anc_text("Expand the gap",
                  "(Σuᵢ²)(Σvᵢ²) − (Σuᵢvᵢ)²: diagonal terms cancel, cross terms pair up."),
         anc_text("Lagrange's identity",
                  "The gap equals ½Σᵢⱼ(uᵢvⱼ − uⱼvᵢ)² — a sum of squares, hence ≥ 0."),
         anc_thm("Theorem — Cauchy–Schwarz Inequality", "MN-THM-000021",
                 "The finite-sum conclusion: (Σuᵢvᵢ)² ≤ (Σuᵢ²)(Σvᵢ²), equality iff dependent — the ℝⁿ case of the recorded statement.")],
        [{"when": "unknown", "title": "The Lagrange identity proof",
          "desc": "Standard ℝⁿ proof: the gap ‖u‖²‖v‖² − (u·v)² is half a sum of squares (Wikipedia). Date of first use unknown."}],
        "Cycle 21: admitted with the Cauchy–Schwarz Inequality (MN-THM-000021) as an independent route."),
]

# ------------------------------------------------------------------
# Formal proofs (FML-000018..23). Rational Root carries TWO
# records: Mathlib proves it in two parts, and the pipeline
# derives its expected declarations from FML records with
# unique declarations — both parts need their own record.
# FML-000021 (numerator) carries the conjunction example, so
# the generator's derived Level 4 for MN-THM-000020 shows the
# full conjunction.
# ------------------------------------------------------------------
def fml(fid, prf, lean_source, decl, mfile, mline, line_note,
        vrf, reason):
    return {"id": fid, "proof_id": prf, "lean_source": lean_source,
            "mathlib_declaration": decl, "mathlib_file": mfile,
            "mathlib_line": mline, "mathlib_line_note": line_note,
            "lean_version": "4.36.0",
            "mathlib_version": f"v4.36.0 ({MATHLIB_REV})",
            "dependencies": [f"Mathlib v4.36.0 ({MATHLIB_REV})"],
            "verification_logs": [vrf],
            "verification_status": "verified",
            "axioms_used": AXIOMS[decl],
            "author": [AGENT],
            "author_note": "Formalisation written by a Muse AI "
                           "subagent (Banzai) as an application "
                           "of the named Mathlib declaration — "
                           "translation of an existing result, "
                           "not a discovery. axioms_used is set "
                           "from the direct type-check of "
                           "VerifyClassics.lean (6 Dec 2026, "
                           "exit 0) and corrected to the "
                           "pipeline run's actual values by the "
                           "mint step if they differ.",
            "date": DATE, "status": "FORMALLY VERIFIED",
            "revision_history": rev(reason)}


RATIONAL_EXAMPLE = (
    "example {p : Polynomial ℤ} {r : ℚ} "
    "(hr : Polynomial.aeval r p = 0) :\n"
    "    IsFractionRing.num ℤ r ∣ p.coeff 0 ∧\n"
    "      (IsFractionRing.den ℤ r : ℤ) ∣ p.leadingCoeff :=\n"
    "  ⟨num_dvd_of_is_root hr, den_dvd_of_is_root hr⟩")

FORMAL_PROOFS = [
    fml("MN-FML-000018", "MN-PRF-000029",
        "example {n : ℕ} (h : n ≠ 1) :\n"
        "    Nat.Prime n ↔ ((Nat.factorial (n - 1) : ZMod n) = -1) :=\n"
        "  Nat.prime_iff_fac_equiv_neg_one h",
        "Nat.prime_iff_fac_equiv_neg_one",
        "Mathlib/NumberTheory/Wilson.lean", 127,
        "Statement: theorem prime_iff_fac_equiv_neg_one (h : n ≠ 1) : Prime n ↔ ((n - 1)! : ZMod n) = -1, inside namespace Nat, so Prime n is Nat.Prime n (doc comment: \"**Wilson's Theorem**: For `n ≠ 1`, `(n-1)!` is congruent to `-1` modulo `n` iff n is prime.\"). The full biconditional is the primary declaration. NOT ZMod.wilsons_lemma (same file, line 62 — the forward direction only, for a prime p with [Fact p.Prime]). The example writes Nat.factorial for Mathlib's (n - 1)! notation — the same term. (A first version of the example wrote the root-namespace Prime n and failed to type-check, exit 1, 6 Dec 2026; corrected to Nat.Prime n, exit 0.)",
        "MN-VRF-000019",
        "Cycle 21: admitted with Wilson's Theorem (MN-THM-000017) — exact application of Nat.prime_iff_fac_equiv_neg_one."),
    fml("MN-FML-000019", "MN-PRF-000031",
        "example {m n : ℕ} (h : m.Coprime n) :\n"
        "    ZMod (m * n) ≃+* ZMod m × ZMod n :=\n"
        "  ZMod.chineseRemainder h",
        "ZMod.chineseRemainder",
        "Mathlib/Data/ZMod/Basic.lean", 888,
        "Statement: def chineseRemainder {m n : ℕ} (h : m.Coprime n) : ZMod (m * n) ≃+* ZMod m × ZMod n (doc comment: \"The **Chinese remainder theorem**. For a pair of coprime natural numbers, `m` and `n`, the rings `ZMod (m * n)` and `ZMod m × ZMod n` are isomorphic.\"). The declaration is a def constructing the ring isomorphism; the example type-checks against its stated type. The crisp coprime-pair ring-iso form is primary. NOT Nat.chineseRemainderOfList (Mathlib/Data/Nat/ChineseRemainder.lean — the list form) and NOT Nat.chineseRemainder (Mathlib/Data/Nat/ModEq.lean — the pair-existence subtype form). The k-moduli statement follows by induction (recorded in the theorem's informal statement; Mathlib's pair form is what is formalised here).",
        "MN-VRF-000020",
        "Cycle 21: admitted with the Chinese Remainder Theorem (MN-THM-000018) — exact application of ZMod.chineseRemainder."),
    fml("MN-FML-000020", "MN-PRF-000033",
        "example {x n : ℕ} (h : Nat.Coprime x n) :\n"
        "    x ^ Nat.totient n ≡ 1 [MOD n] :=\n"
        "  Nat.ModEq.pow_totient h",
        "Nat.ModEq.pow_totient",
        "Mathlib/FieldTheory/Finite/Basic.lean", 531,
        "Statement: theorem Nat.ModEq.pow_totient {x n : ℕ} (h : Nat.Coprime x n) : x ^ φ n ≡ 1 [MOD n] (doc comment: \"The **Fermat-Euler totient theorem**. `ZMod.pow_totient` is an alternative statement of the same theorem.\"). The example writes Nat.totient for Mathlib's φ notation — the same term. Fermat's little theorem (MN-THM-000008, ZMod.pow_card_sub_one_eq_one, same file line 579) is the prime case φ(p) = p − 1.",
        "MN-VRF-000021",
        "Cycle 21: admitted with Euler's Totient Theorem (MN-THM-000019) — exact application of Nat.ModEq.pow_totient."),
    fml("MN-FML-000021", "MN-PRF-000035",
        RATIONAL_EXAMPLE,
        "num_dvd_of_is_root",
        "Mathlib/RingTheory/Polynomial/RationalRoot.lean", 68,
        "Statement: theorem num_dvd_of_is_root {p : A[X]} {r : K} (hr : aeval r p = 0) : num A r ∣ p.coeff 0, for A a UFD with fraction field K (doc comment: \"**Rational root theorem** part 1: if `r : f.codomain` is a root of a polynomial over the ufd `A`, then the numerator of `r` divides the constant coefficient\"). The example instantiates A = ℤ, K = ℚ and states both parts as one conjunction with den_dvd_of_is_root (same file, line 88; see MN-FML-000022): IsFractionRing.num ℤ r is the lowest-terms numerator of r. This record carries the conjunction example so the derived Level 4 shows the full classical statement.",
        "MN-VRF-000022",
        "Cycle 21: admitted with the Rational Root Theorem (MN-THM-000020) — numerator half, exact application of num_dvd_of_is_root at A = ℤ, K = ℚ."),
    fml("MN-FML-000022", "MN-PRF-000035",
        RATIONAL_EXAMPLE,
        "den_dvd_of_is_root",
        "Mathlib/RingTheory/Polynomial/RationalRoot.lean", 88,
        "Statement: theorem den_dvd_of_is_root {p : A[X]} {r : K} (hr : aeval r p = 0) : (den A r : A) ∣ p.leadingCoeff (doc comment: \"Rational root theorem part 2: if `r : f.codomain` is a root of a polynomial over the ufd `A`, then the denominator of `r` divides the leading coefficient\"). IsFractionRing.den ℤ r is the lowest-terms denominator (a non-zero-divisor subtype, coerced to ℤ). The lean_source is the same conjunction example as MN-FML-000021: one example proves both halves, and this record carries the denominator declaration's axiom footprint. Two FML records exist because the verification pipeline derives its expected declarations from FML records and requires unique declarations — both Mathlib parts must be #print-axioms-checked.",
        "MN-VRF-000023",
        "Cycle 21: admitted with the Rational Root Theorem (MN-THM-000020) — denominator half, exact application of den_dvd_of_is_root at A = ℤ, K = ℚ."),
    fml("MN-FML-000023", "MN-PRF-000037",
        "example {F : Type*} [SeminormedAddCommGroup F] "
        "[InnerProductSpace ℝ F]\n"
        "    (x y : F) :\n"
        "    |inner ℝ x y| ≤ ‖x‖ * ‖y‖ :=\n"
        "  abs_real_inner_le_norm x y",
        "abs_real_inner_le_norm",
        "Mathlib/Analysis/InnerProductSpace/Basic.lean", 474,
        "Statement: theorem abs_real_inner_le_norm (x y : F) : |⟪x, y⟫_ℝ| ≤ ‖x‖ * ‖y‖, with variables [SeminormedAddCommGroup F] [InnerProductSpace ℝ F] (doc comment: \"Cauchy–Schwarz inequality with norm\"). The general real inner-product form is primary because the recorded statement is general. The finite-sum form Finset.sum_mul_sq_le_sq_mul_sq (Mathlib/Algebra/Order/BigOperators/Ring/Finset.lean) is the dot-product special case — recorded as the independent route's form and the L5 computational-check form, NOT the primary declaration. The example writes `inner ℝ x y` for Mathlib's ⟪x, y⟫_ℝ notation — the same term (as in the Pythagoras 4b example).",
        "MN-VRF-000024",
        "Cycle 21: admitted with the Cauchy–Schwarz Inequality (MN-THM-000021) — exact application of abs_real_inner_le_norm."),
]

# ------------------------------------------------------------------
# Dependencies (DEP-000026..38). Brief edges plus route-essential
# theorem edges (flagged in bundle_notes): Wilson→Euclid (Wikipedia
# 'by Euclid's lemma'), CRT→Euclid (uniqueness), Euler→Bézout
# (cancellation). All follow the model precedent that a recorded
# route's essential step earns a DEP edge (DEP-000013/000015/25).
# ------------------------------------------------------------------
def dep(did, frm, to, to_kind, rel, date_est, author, source,
        confidence, notes, reason):
    return {"id": did, "from_id": frm, "from_kind": "theorem",
            "to_id": to, "to_kind": to_kind, "relationship": rel,
            "date_established": date_est, "author": author,
            "source": source, "confidence": confidence,
            "notes": notes, "revision_history": rev(reason)}


DEPENDENCIES = [
    dep("MN-DEP-000026", "MN-THM-000017", "c-prime", "concept",
        "depends_on", "c. 1000", ["MN-CON-000017"], "MN-SRC-000047",
        "traced",
        "Wilson's theorem is a primality criterion: n is prime iff (n−1)! ≡ −1 (mod n). The statement is about primes and fails for every composite n (Wikipedia). Same pattern as MN-DEP-000016 (Fermat -> c-prime).",
        "Cycle 21: admitted with Wilson's Theorem (MN-THM-000017)."),
    dep("MN-DEP-000027", "MN-THM-000017", "c-div", "concept",
        "uses_definition", "c. 1000", ["MN-CON-000017"],
        "MN-SRC-000047", "traced",
        "The congruence (n−1)! ≡ −1 (mod n) is a divisibility statement: n divides (n−1)! + 1. The composite direction is a divisor argument (Wikipedia).",
        "Cycle 21: admitted with Wilson's Theorem (MN-THM-000017)."),
    dep("MN-DEP-000028", "MN-THM-000017", "MN-THM-000007",
        "theorem", "proves_using", "unknown", "unknown",
        "MN-SRC-000048", "traced",
        "THEOREM-TO-THEOREM EDGE. The pairing proof's first step — every residue mod p has an inverse — is Bézout's identity applied to coprime pairs: Poritz §3.2's proof uses Corollary 2.2.1 (inverses exist), whose §2.2 proof rests on Bézout d = pa + qn. Wilson's theorem therefore depends on Bézout's identity — from_id is the dependent, to_id the prerequisite, same convention as MN-DEP-000013. (Brief-conditional edge: the recorded route does use Bézout, so the edge is minted.)",
        "Cycle 21: admitted with Wilson's Theorem (MN-THM-000017) — the pairing proof uses Bézout for inverses."),
    dep("MN-DEP-000029", "MN-THM-000017", "MN-THM-000006",
        "theorem", "proves_using", "unknown", "unknown",
        "MN-SRC-000047", "traced",
        "THEOREM-TO-THEOREM EDGE (brief-plus, route-essential). The pairing proof's second step — only ±1 are self-inverse mod p — is Euclid's lemma: a² ≡ 1 (mod p) gives p ∣ (a−1)(a+1), and Wikipedia's proof notes 'by Euclid's lemma' that a ≡ ±1. Without this step the pairing does not collapse. Minted under the model precedent (MN-DEP-000013/000015) that a recorded route's essential step earns an edge; flagged for the coordinator/Gemini in bundle_notes.",
        "Cycle 21: admitted with Wilson's Theorem (MN-THM-000017) — the pairing proof uses Euclid's lemma for self-inverse residues."),
    dep("MN-DEP-000030", "MN-THM-000018", "MN-THM-000007",
        "theorem", "proves_using", "1247", ["MN-CON-000020"],
        "MN-SRC-000049", "traced",
        "THEOREM-TO-THEOREM EDGE. The constructive proof is Bézout's identity scaled: from m₁n₁ + m₂n₂ = 1 the solution x = a₁m₂n₂ + a₂m₁n₁ is assembled (Wikipedia; Brilliant's extended-Euclid construction is the same algorithm). The Chinese remainder theorem therefore depends on Bézout's identity — from_id is the dependent, to_id the prerequisite.",
        "Cycle 21: admitted with the Chinese Remainder Theorem (MN-THM-000018) — the construction is Bézout's identity."),
    dep("MN-DEP-000031", "MN-THM-000018", "MN-THM-000006",
        "theorem", "proves_using", "unknown", "unknown",
        "MN-SRC-000050", "traced",
        "THEOREM-TO-THEOREM EDGE (brief-plus, route-essential). Uniqueness: two solutions differ by a multiple of m and of n; coprime divisors combine (n ∣ mk, gcd(m, n) = 1 ⇒ n ∣ k) by Euclid's lemma in coprime form, giving mn ∣ (x − x′) (Brilliant's uniqueness proof; Wikipedia's counting proof uses the same step for injectivity). Minted under the MN-DEP-000013/000015 precedent; flagged in bundle_notes.",
        "Cycle 21: admitted with the Chinese Remainder Theorem (MN-THM-000018) — uniqueness uses Euclid's lemma."),
    dep("MN-DEP-000032", "MN-THM-000018", "c-div", "concept",
        "uses_definition", "3rd–5th century CE", ["MN-CON-000019"],
        "MN-SRC-000049", "traced",
        "The theorem is a system of divisibility conditions x ≡ a (mod m): m divides x − a. Sunzi's problem and every later form are stated in remainders/divisibility (Wikipedia).",
        "Cycle 21: admitted with the Chinese Remainder Theorem (MN-THM-000018)."),
    dep("MN-DEP-000033", "MN-THM-000019", "MN-THM-000008",
        "theorem", "generalises", "1763", ["MN-CON-000003"],
        "MN-SRC-000051", "traced",
        "THEOREM-TO-THEOREM EDGE. Euler's theorem generalises Fermat's little theorem: for prime p, φ(p) = p − 1, and a^φ(p) ≡ 1 (mod p) is Fermat's statement. Euler published the generalisation in 1763 having proved Fermat's in 1736 (Wikipedia). from_id is the generalising theorem, to_id the special case it contains.",
        "Cycle 21: admitted with Euler's Totient Theorem (MN-THM-000019) — generalises Fermat's little theorem."),
    dep("MN-DEP-000034", "MN-THM-000019", "MN-THM-000007",
        "theorem", "proves_using", "unknown", "unknown",
        "MN-SRC-000051", "traced",
        "THEOREM-TO-THEOREM EDGE (brief-plus, route-essential). The permutation proof's distinctness and cancellation steps need a (and ∏R) invertible modulo n; invertibility of a coprime residue is Bézout's identity (Wikipedia's proof justifies cancellation by Bézout's lemma; Conrad: ax ≡ ay ⇒ x ≡ y since a is invertible mod n). Minted under the MN-DEP-000013/000015 precedent; flagged in bundle_notes.",
        "Cycle 21: admitted with Euler's Totient Theorem (MN-THM-000019) — cancellation uses Bézout invertibility."),
    dep("MN-DEP-000035", "MN-THM-000019", "c-div", "concept",
        "uses_definition", "1763", ["MN-CON-000003"],
        "MN-SRC-000052", "traced",
        "Coprimality (gcd(a, n) = 1) and the congruence a^φ(n) ≡ 1 (mod n) are divisibility notions; φ itself counts residues coprime to n (Conrad).",
        "Cycle 21: admitted with Euler's Totient Theorem (MN-THM-000019)."),
    dep("MN-DEP-000036", "MN-THM-000020", "MN-THM-000006",
        "theorem", "proves_using", "unknown", "unknown",
        "MN-SRC-000053", "traced",
        "THEOREM-TO-THEOREM EDGE. The elementary proof is Euclid's lemma twice: p ∣ a₀qⁿ with gcd(p, q) = 1 forces p ∣ a₀ ('by Euclid's lemma p must divide a₀', Wikipedia), and symmetrically q ∣ aₙ. The Rational Root Theorem therefore depends on Euclid's lemma — from_id is the dependent, to_id the prerequisite.",
        "Cycle 21: admitted with the Rational Root Theorem (MN-THM-000020) — the proof is Euclid's lemma applied twice."),
    dep("MN-DEP-000037", "MN-THM-000020", "c-div", "concept",
        "uses_definition", "unknown", "unknown",
        "MN-SRC-000053", "traced",
        "The conclusion is two divisibility claims (p | a₀, q | aₙ) and the hypothesis 'lowest terms' is gcd(p, q) = 1 (Wikipedia; OpenStax).",
        "Cycle 21: admitted with the Rational Root Theorem (MN-THM-000020)."),
    dep("MN-DEP-000038", "MN-THM-000021", "c-inner", "concept",
        "depends_on", "1821", ["MN-CON-000015"], "MN-SRC-000057",
        "traced",
        "The Cauchy–Schwarz inequality is a statement about inner products and the norms they induce: |⟨x, y⟩| ≤ ‖x‖‖y‖ for x, y in an inner product space (Baraniuk §15.6; Wikipedia). Without the inner-product structure the statement cannot be made — depends_on, mirroring MN-DEP-000024 (IVT depends_on c-cont).",
        "Cycle 21: admitted with the Cauchy–Schwarz Inequality (MN-THM-000021)."),
]

# ------------------------------------------------------------------
# New concept c-inner (mirrors the Cycle 20 c-cont precedent:
# provisional coordinates, graph layout owns final placement).
# ------------------------------------------------------------------
CONCEPTS = [{
    "id": "c-inner", "label": "Inner products & norms",
    "sub": "definitions",
    "definition": "An inner product pairs two vectors to measure overlap (the dot product Σuᵢvᵢ on ℝⁿ); the norm ‖u‖ = √⟨u, u⟩ is the length it induces. Together they are what make angles, projections and lengths meaningful beyond ordinary arrows.",
    "x": 760, "y": 640,
    "note": "Definition node — see c-prime note. Added Cycle 21 for the Cauchy–Schwarz Inequality (MN-THM-000021), whose statement needs inner products and norms. x/y are provisional staging coordinates near the analysis cluster; the Cycle 21 graph layout owns final placement.",
    "revision_history": rev(
        "Cycle 21: new concept for the Cauchy–Schwarz Inequality (MN-THM-000021)."),
}]

# ------------------------------------------------------------------
# Pathways: PTH-000003 += Wilson, CRT, Euler, Rational Root
# (prerequisites Bézout/Euclid/Fermat all sit earlier in
# PTH-000003); PTH-000004 += Cauchy–Schwarz (level 4, analysis).
# Full replacement records; revision_history is NOT hand-bumped
# (regenerate_chain appends the entry for changed records).
# ------------------------------------------------------------------
def load_base():
    return json.loads((ROOT / "cycle21-work"
                       / "base-model-cycle20b.json")
                      .read_text(encoding="utf-8"))


BASE = load_base()
_base_pth = {p["id"]: p for p in BASE["pathways"]}
_pth3 = json.loads(json.dumps(_base_pth["MN-PTH-000003"]))
_pth3["steps"] = _pth3["steps"] + ["MN-THM-000017", "MN-THM-000018",
                                   "MN-THM-000019", "MN-THM-000020"]
_pth4 = json.loads(json.dumps(_base_pth["MN-PTH-000004"]))
_pth4["steps"] = _pth4["steps"] + ["MN-THM-000021"]
PATHWAYS_UPDATED = [_pth3, _pth4]

# Existing-theorem updates for T13f prerequisites/dependents
# symmetry (fields_to_replace shape, as in Cycle 20's
# prf000012_update). Stage script applies them; regenerate_chain
# appends their revision entries.
EXISTING_UPDATES = [
    {"record_id": "MN-THM-000007",
     "fields_to_replace": {
         "dependents": ["MN-THM-000006", "MN-THM-000017",
                        "MN-THM-000018", "MN-THM-000019"]},
     "note": "Bézout dependents gain Wilson (DEP-000028), CRT "
             "(DEP-000030) and Euler (DEP-000034)."},
    {"record_id": "MN-THM-000006",
     "fields_to_replace": {
         "dependents": ["MN-THM-000005", "MN-THM-000008",
                        "MN-THM-000017", "MN-THM-000018",
                        "MN-THM-000020"]},
     "note": "Euclid's lemma dependents gain Wilson "
             "(DEP-000029), CRT (DEP-000031) and Rational Root "
             "(DEP-000036)."},
    {"record_id": "MN-THM-000008",
     "fields_to_replace": {"dependents": ["MN-THM-000019"]},
     "note": "Fermat dependents gain Euler (DEP-000033, "
             "generalises)."},
]

# Provisional graph positions (coordinator/graph layout verifies
# geometry; NT cluster x≈150–270, CS near the analysis cluster).
GRAPH_POSITIONS = {
    "MN-THM-000017": {"x": 150, "y": 1060},
    "MN-THM-000018": {"x": 250, "y": 500},
    "MN-THM-000019": {"x": 140, "y": 880},
    "MN-THM-000020": {"x": 280, "y": 1060},
    "MN-THM-000021": {"x": 850, "y": 660},
}

BUNDLE_NOTES = {
    "short_labels": {
        "wilson": "Wilson's Theorem",
        "crt": "Chinese Remainder Theorem",
        "euler": "Euler's Totient Theorem",
        "rational-root": "Rational Root Theorem",
        "cauchy-schwarz": "Cauchy–Schwarz Inequality",
        "note": "SHORT_LABEL is derived from the theorem title by the generator (override only for titles containing ', by '); all five titles are already graph-short, so no override is needed.",
    },
    "counts": {"theorems": 5, "proofs": 10, "formal_proofs": 6,
               "sources": 12, "contributors": 6,
               "dependencies": 13, "concepts": 1,
               "pathways_updated": 2, "vrf_mints": 6},
    "rational_root_two_fml": "DEVIATION from the brief's expected FML 18–22 / VRF 19–23 (5 each): the Rational Root Theorem carries TWO formal-proof records (MN-FML-000021 num_dvd_of_is_root, MN-FML-000022 den_dvd_of_is_root) and two VRF mints, so FML runs 18–23 and VRF 19–24 (6 each). Reason: Mathlib proves the theorem in two declarations, and verify_pipeline derives its expected declarations from FML records requiring unique declarations — both parts need #print-axioms coverage. The brief's 'one conjunction example' is honoured: a single example proves the conjunction, carried by both records; the main proof's formalisation points at MN-FML-000021 so the derived Level 4 shows the conjunction.",
    "brief_plus_edges": "Three theorem→theorem DEP edges go beyond the brief's lists, each route-essential and sourced, under the model precedent (MN-DEP-000013/000015/000025) that a recorded route's essential step earns an edge: MN-DEP-000029 Wilson→Euclid's lemma (Wikipedia: 'by Euclid's lemma' only ±1 are self-inverse), MN-DEP-000031 CRT→Euclid's lemma (uniqueness: coprime divisors combine), MN-DEP-000034 Euler→Bézout (cancellation via invertibility; Wikipedia justifies cancellation by Bézout's lemma). The brief's conditional Wilson→Bézout edge (MN-DEP-000028) is minted because the recorded route uses Bézout (Poritz §3.2 via Corollary 2.2.1/§2.2). Coordinator/Gemini: these three are flagged for audit; removing any one requires also removing the corresponding prerequisites entry (T13f symmetry).",
    "cauchy_schwarz_edges": "The brief lists no edges for Cauchy–Schwarz. To avoid a degree-0 node, a new concept c-inner ('Inner products & norms', provisional coordinates, mirroring the Cycle 20 c-cont precedent) is added with MN-DEP-000038 depends_on. Future candidate edge (NOT minted — no recorded route uses it): AM–GM (MN-THM-000015) follows from Cauchy–Schwarz applied to (√a, √b)·(√b, √a), giving 4ab ≤ (a+b)²; recorded here for a later cycle, not claimed now.",
    "cauchy_schwarz_form": "Recorded statement is the GENERAL inner-product form, so the primary declaration is abs_real_inner_le_norm (Mathlib/Analysis/InnerProductSpace/Basic.lean:474, [SeminormedAddCommGroup F] [InnerProductSpace ℝ F]). The finite-sum form Finset.sum_mul_sq_le_sq_mul_sq is the ℝⁿ special case: it is the independent route's form (Lagrange identity) and the L5 computational-check form, cited as NOT primary in MN-FML-000023. Field Analysis / Level 4 (PTH-000004) follows from the general statement's honest placement.",
    "schwarz_date": "Wikipedia dates Schwarz's integral proof to 1888; the Cycle 21 brief said 1885. The sourced date 1888 is used throughout and the discrepancy recorded on MN-THM-000021 and MN-SRC-000056.",
    "wilson_credit": "John Wilson has no contributor record: he neither stated the theorem first (Ibn al-Haytham, c. 1000) nor proved it (Lagrange, 1771); Waring's 1770 announcement crediting Wilson is recorded in MN-THM-000017's author_note. Theorem author = [Ibn al-Haytham, Lagrange].",
    "rational_root_credit": "Author 'unknown' plainly. Britannica's 'Descartes is usually credited with devising the test' is recorded in the author_note; a Girard 1629 attribution was searched (6 Dec 2026) and not sourced for this theorem specifically, so it is not claimed.",
    "pathway_rule_check": "PTH-000003 steps append Wilson, CRT, Euler, Rational Root in that order; their prerequisites (Bézout MN-THM-000007, Euclid's lemma MN-THM-000006, Fermat MN-THM-000008) all sit earlier in PTH-000003 (positions 2, 3, 4 of 10), so the prerequisite-earlier rule holds for every new step. PTH-000004 (Level 4) appends Cauchy–Schwarz (level 4, no theorem prerequisites). Each new theorem appears in exactly its level's pathway.",
    "technique_buckets": {
        "wilson": "Modular / Algebraic",
        "crt": "Direct / Constructive",
        "euler": "Modular / Algebraic",
        "rational-root": "Modular / Algebraic",
        "cauchy-schwarz": "Direct / Constructive",
        "note": "Coordinator: model/evidence_layers.py TECHNIQUE_BUCKET must gain these five legacy_id mappings (R19 asserts every theorem is mapped). WS-B does not own evidence_layers.py; buckets follow the main routes (CRT constructive Bézout build; Cauchy–Schwarz discriminant argument).",
    },
    "pilot_l3_flag": "Coordinator: build_prototype.py _PILOT_L3 / _PILOT_L3_MISC are generator-owned (not WS-B). Derived Level 3 for the five new theorems is truthful without pilot entries (formal_statement + FML declaration/file/line + axioms are exact). Optional pilot candidates if WS-C wants them: Wilson (Prime vs Nat.Prime namespace note), Rational Root (UFD generality, two-part declaration), Cauchy–Schwarz (finite-sum vs general form).",
    "src000008_update_needed": "Coordinator: MN-SRC-000008 (Mathlib) supports_theorems must gain MN-THM-000017..21 at integration (all five status_sources cite it); stage_model21.py does this.",
    "verify_pin_update_needed": "Coordinator: environment.verify_file_sha256 must be updated to the new VerifyClassics.lean SHA (see pipeline_run below after minting); stage_model21.py does this from bundle_notes.pipeline_run.verifyclassics_sha256.",
    "comp_checks": "model/run_comp_checks.py gained real exact-arithmetic checks for all five theorems (Wilson biconditional n=2..80 incl. n=4 exception; CRT Bézout construction + exhaustive uniqueness + Sunzi 23 + non-coprime no-solution control; Euler totient congruences n≤80 + non-coprime negative control; Rational Root divisibility over all degree ≤3 polynomials with coefficients −3..3 + x²−2 discrimination; Cauchy–Schwarz squared form + Lagrange identity + equality/strict discrimination). Run: 20 pass, 1 not_applicable (Cantor), 0 fail. Script SHA pin in model/test_model.py updated to the new script SHA (reported to the coordinator). stage_model21.py refreshes every theorem's computational_checks from the new run (T16).",
    "six_layer_inputs": "Day-1 derivation for all five: L1 present (main proof established_proof_in_literature=present + ≥3 distinct source parties), L2 present (main proof 3–4 steps + mistakes + ancestry ≥4), L3 present (formal_lean_verification=present + FML verified + VRF success), L4 absent (no independent_reverification — MN-BL-11, honest), L5 present (comp-check pass; no not_applicable claims), L6 present (challenge_log open, 0 reviews, 0 challenges). Peer-reviewed publication absent for all five (no peer-reviewed source used).",
    "target_queue_update_needed": "Coordinator: model/target-queue.json still lists the five Wave 3 theorems as targets (ranks 7-11). test_model T19 requires the queue disjoint from admitted theorems with contiguous ranks: remove the five admitted entries (Wilson's Theorem, Chinese Remainder Theorem, Euler's Totient Theorem, Rational Root Theorem, Cauchy–Schwarz Inequality) and re-rank the remaining 7 entries 1..7. WS-B verified in the regen simulation that with this done (and Test.lean present, as in the real repo) test_model passes in full: 703 checks, ALL TESTS PASS; regenerate_chain from the Cycle 20b base gives chain 178 -> 237, verify OK.",
    "pipeline_run": {},
}


def main():
    bundle = {
        "theorems": THEOREMS,
        "proofs": PROOFS,
        "formal_proofs": FORMAL_PROOFS,
        "sources": SOURCES,
        "contributors": CONTRIBUTORS,
        "dependencies": DEPENDENCIES,
        "concepts": CONCEPTS,
        "pathways_updated": PATHWAYS_UPDATED,
        "existing_theorem_updates": EXISTING_UPDATES,
        "graph_positions": GRAPH_POSITIONS,
        "vrf_mints": [],
        "bundle_notes": BUNDLE_NOTES,
    }
    out = HERE / "admissions-bundle.json"
    out.write_text(json.dumps(bundle, indent=1,
                              ensure_ascii=False) + "\n",
                   encoding="utf-8")
    print(f"wrote {out}: {len(THEOREMS)} theorems, "
          f"{len(PROOFS)} proofs, {len(FORMAL_PROOFS)} formal, "
          f"{len(SOURCES)} sources, {len(CONTRIBUTORS)} "
          f"contributors, {len(DEPENDENCIES)} deps")
    print("vrf_mints empty — run the pipeline, then "
          "mint_vrf21.py")


if __name__ == "__main__":
    main()
