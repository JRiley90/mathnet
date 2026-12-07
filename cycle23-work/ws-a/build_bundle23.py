#!/usr/bin/env python3
"""Cycle 23 WS-A admissions bundle builder.

Builds cycle23-work/ws-a/admissions-bundle.json from the Cycle 22
base model. Bundle is PRE-PIPELINE: FML axioms_used are empty
placeholders and VRF ids are planned (MN-VRF-000032..41); WS-B's
pipeline run + mint step must fill observed axioms, vrf_mints and
bundle_notes.pipeline_run before the coordinator stages. See
admissions-notes.md.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
BASE = json.loads((ROOT / "cycle23-work/base-model-cycle22.json")
                  .read_text(encoding="utf-8"))
OUT = ROOT / "cycle23-work/ws-a/admissions-bundle.json"
DATE = "2026-12-06"
AGT = "MN-AGT-000001"


def rh(reason):
    return [{"version": 1, "date": DATE, "by": AGT,
             "reason": reason, "changes": "Created."}]


def challenge():
    return {"log_status": "open", "independent_human_reviews": 0,
            "open_critical_challenges": 0, "entries": []}


def comp_placeholder():
    return {"status": "pass",
            "summary": "PENDING: refreshed by the Cycle 23 staging "
                       "script from WS-B's comp-checks run.",
            "detail": "", "note": "", "run_sha256": "",
            "script_sha256": ""}


def lvl(objectives, steps, misconceptions, provenance):
    return {"objectives": objectives, "steps": steps,
            "misconceptions": misconceptions,
            "provenance": provenance}


def st(title, body, why):
    return {"title": title, "body": body, "why": why}


L01_PROV = "authored from plain + main proof (Cycle 23 WS-A)"

# ---------------------------------------------------------------- sources
def src(sid, typ, title, authors, pubref, url, date, party, verified,
        supports, stype, note, reason):
    return {"id": sid, "type": typ, "title": title, "authors": authors,
            "publication_reference": pubref, "source_url": url,
            "date": date, "peer_reviewed": "no", "source_party": party,
            "verified_live": verified, "supports_theorems": supports,
            "source_type": stype, "note": note,
            "revision_history": rh(reason)}


SOURCES = [
    src("MN-SRC-000069", "other",
        "ChiliMath — Proof: The Square Root of a Prime Number is Irrational",
        ["unknown"],
        "ChiliMath, 'Proof: The Square Root of a Prime Number is "
        "Irrational' (published 2020-05-05; updated 2024-07-20) — "
        "statement, prime definition, a² = p·b², even-exponent "
        "observation and the two-case parity contradiction via the "
        "Fundamental Theorem of Arithmetic",
        "https://www.chilimath.com/lessons/basic-math-proofs/proof-the-square-root-of-a-prime-number-is-irrational/",
        "2020", "ChiliMath",
        "2026-12-06 (fetched live, Cycle 23: theorem verified — 'If p "
        "is a prime number, then √p is irrational'; parity core "
        "verified — 'the prime factorization of a² is a product of "
        "unique prime numbers with even powers', while p·b² gives p "
        "an odd power 2k+1 or 1 in both cases)",
        ["MN-THM-000027"], "other",
        "Tutorial exposition, not peer-reviewed; used for the "
        "statement and the valuation-parity (even/odd exponent) "
        "proof route. Its 'unique prime factorization' wording is "
        "the FTA spend recorded in MN-PRF-000049.",
        "Cycle 23: admitted with the Irrationality of √p "
        "(MN-THM-000027)."),
    src("MN-SRC-000070", "other",
        "Khan Academy — Proof: square roots of prime numbers are irrational",
        ["Sal Khan"],
        "Khan Academy video transcript, 'Proof: square roots of "
        "prime numbers are irrational' (published 2013-12-24) — "
        "contradiction set-up, irreducible fraction a/b, b²·p = a², "
        "p a factor of a² hence of a, then of b",
        "https://en.khanacademy.org/math/algebra-home/alg-intro-to-algebra/alg-proofs-concerning-irrational-numbers/v/proof-that-square-root-of-prime-number-is-irrational",
        "2013", "Khan Academy",
        "2026-12-06 (fetched live, Cycle 23: aim verified — 'show "
        "that the square root of any prime number is irrational'; "
        "key step verified — 'a squared is a multiple of p … p must "
        "be one of these numbers in the prime factorization … a is "
        "a multiple of p', and the same argument for b)",
        ["MN-THM-000027"], "other",
        "Video transcript, not peer-reviewed; used for the "
        "statement and the lowest-terms/Euclid divisibility "
        "argument behind the independent descent route "
        "(MN-PRF-000050).",
        "Cycle 23: admitted with the Irrationality of √p "
        "(MN-THM-000027)."),
    src("MN-SRC-000079", "other",
        "Mizar Mathematical Library — IRRAT_1 (Square roots of primes are irrational)",
        ["Freek Wiedijk"],
        "Mizar article IRRAT_1, 'Square roots of primes are "
        "irrational', Theorem Th1: 'p is prime implies sqrt p is "
        "irrational' — proof chooses a representation with minimal "
        "denominator n (A5) and derives a smaller one",
        "https://mizar.uwb.edu.pl/version/7.11.06_4.150.1103/mml/irrat_1.miz",
        "1999", "Mizar Mathematical Library",
        "2026-12-06 (fetched live via search, Cycle 23: Th1 "
        "verified — 'p is prime implies sqrt p is irrational'; "
        "minimal-denominator step verified — A5 'for i1 being "
        "Integer, n1 being Element of NAT … n<=n1', closing with "
        "p*n1>1*n1 contradicting minimality)",
        ["MN-THM-000027"], "other",
        "Formal Mizar proof (independent formal system from Lean), "
        "not peer-reviewed journal publication; used as the direct "
        "source for the minimal-denominator descent route "
        "(MN-PRF-000050) and as an independent formal witness for "
        "the statement.",
        "Cycle 23: admitted with the Irrationality of √p "
        "(MN-THM-000027)."),
    src("MN-SRC-000071", "other",
        "Wikipedia — Rolle's theorem",
        ["unknown"],
        "Wikipedia, 'Rolle's theorem' — statement, history (Rolle "
        "1691 polynomial case; Cauchy 1823 first general proof; "
        "Bhāskara II 12th-century early form), EVT + Fermat proof, "
        "completeness requirement",
        "https://en.wikipedia.org/wiki/Rolle%27s_theorem",
        "unknown", "Wikipedia community",
        "2026-12-06 (fetched live, Cycle 23: statement verified — "
        "'If a real function f is continuous on a proper closed "
        "interval [a, b], differentiable on the open interval "
        "(a, b), and f(a) = f(b), then there exists at least one c "
        "in the open interval (a, b) such that f′(c)=0'; history "
        "verified — 'Rolle's 1691 proof covered only the case of "
        "polynomial functions … The theorem was first proved by "
        "Cauchy in 1823'; proof verified — 'by the extreme value "
        "theorem attains both its maximum and its minimum')",
        ["MN-THM-000028"], "wiki",
        "Encyclopedia exposition with references, not peer-"
        "reviewed; used for the statement, the credit history and "
        "the EVT-based proof.",
        "Cycle 23: admitted with Rolle's Theorem (MN-THM-000028)."),
    src("MN-SRC-000072", "book",
        "Strang & Herman, Calculus Volume 1 (OpenStax), §4.4 The Mean Value Theorem",
        ["Gilbert Strang", "Edwin Herman"],
        "OpenStax Calculus Volume 1, §4.4 — Theorem 4.4 (Rolle's "
        "Theorem) with three-case EVT + Fermat proof; Theorem 4.5 "
        "(Mean Value Theorem) proved by reduction to Rolle via the "
        "secant-gap function g",
        "https://openstax.org/books/calculus-volume-1/pages/4-4-the-mean-value-theorem",
        "2016", "OpenStax / Strang & Herman",
        "2026-12-06 (fetched live, Cycle 23: Rolle verified — 'Let "
        "f be a continuous function over the closed interval [a,b] "
        "and differentiable over the open interval (a,b) such that "
        "f(a)=f(b). There then exists at least one c∈(a,b) such "
        "that f′(c)=0'; proof verified — 'by the extreme value "
        "theorem, it has an absolute maximum … by Fermat's theorem, "
        "f′(c)=0'; MVT verified — 'The proof follows from Rolle's "
        "theorem by introducing an appropriate function')",
        ["MN-THM-000028", "MN-THM-000029"], "textbook",
        "Open textbook (peer-reviewed editorial process, recorded "
        "as textbook not peer_reviewed_journal); used for both "
        "statements and the main proof routes of Rolle and MVT.",
        "Cycle 23: admitted with Rolle's Theorem (MN-THM-000028) "
        "and the Mean Value Theorem (MN-THM-000029)."),
    src("MN-SRC-000073", "other",
        "Wikipedia — Mean value theorem",
        ["unknown"],
        "Wikipedia, 'Mean value theorem' — statement f′(c) = "
        "(f(b)−f(a))/(b−a), proof via g(x) = f(x) − r·x and Rolle, "
        "history (Parameshvara special case; Rolle 1691 restricted "
        "form; Cauchy 1823 modern form)",
        "https://en.wikipedia.org/wiki/Mean_value_theorem",
        "unknown", "Wikipedia community",
        "2026-12-06 (fetched live, Cycle 23: statement verified — "
        "'continuous on the closed interval [a,b], and "
        "differentiable on the open interval (a,b) … f'(c) = "
        "(f(b)-f(a))/(b-a)'; proof verified — 'Define g(x)=f(x)-rx "
        "… By Rolle's theorem … g'(c)=0'; history verified — 'The "
        "mean value theorem in its modern form was stated and "
        "proved by Augustin Louis Cauchy in 1823')",
        ["MN-THM-000029"], "wiki",
        "Encyclopedia exposition with references, not peer-"
        "reviewed; used for the statement, the Rolle-reduction "
        "proof and the credit history.",
        "Cycle 23: admitted with the Mean Value Theorem "
        "(MN-THM-000029)."),
    src("MN-SRC-000074", "other",
        "Wikipedia — Squeeze theorem",
        ["unknown"],
        "Wikipedia, 'Squeeze theorem' — function and sequence "
        "statements, liminf/limsup proof, direct (ε,δ) proof, "
        "history (Archimedes and Eudoxus geometric use for π; "
        "modern formulation attributed to Gauss)",
        "https://en.wikipedia.org/wiki/Squeeze_theorem",
        "unknown", "Wikipedia community",
        "2026-12-06 (fetched live, Cycle 23: statement verified — "
        "'g(x)≤f(x)≤h(x) and also suppose that lim g(x)=lim "
        "h(x)=L. Then lim f(x)=L'; sequence form verified — 'If "
        "∀n≥N … an ≤ bn ≤ cn, then (bn) also converges to ℓ'; "
        "proofs verified — 'L=lim g ≤ lim inf f ≤ lim sup f ≤ lim "
        "h=L' and 'We can choose δ:=min{δ1,δ2}'; history verified "
        "— 'first used geometrically by the mathematicians "
        "Archimedes and Eudoxus in an effort to compute π, and was "
        "formulated in modern terms by Carl Friedrich Gauss')",
        ["MN-THM-000030"], "wiki",
        "Encyclopedia exposition citing Sohrab, Basic Real "
        "Analysis (2003), p. 104; not peer-reviewed. Used for the "
        "statement, both recorded proof routes and the credit "
        "history.",
        "Cycle 23: admitted with the Squeeze Theorem "
        "(MN-THM-000030)."),
    src("MN-SRC-000075", "book",
        "Strang & Herman, Calculus Volume 1 (OpenStax), §2.3 The Limit Laws",
        ["Gilbert Strang", "Edwin Herman"],
        "OpenStax Calculus Volume 1, §2.3 — Theorem 2.7 (The "
        "Squeeze Theorem) with applications lim x·cos x and "
        "lim sin θ/θ = 1",
        "https://openstax.org/books/calculus-volume-1/pages/2-3-the-limit-laws",
        "2016", "OpenStax / Strang & Herman",
        "2026-12-06 (fetched live, Cycle 23: Theorem 2.7 verified "
        "— 'If f(x)≤g(x)≤h(x) for all x≠a in an open interval "
        "containing a and lim f(x)=L=lim h(x) where L is a real "
        "number, then lim g(x)=L')",
        ["MN-THM-000030"], "textbook",
        "Open textbook; used for the function-form statement and "
        "the standard applications. OpenStax states the theorem "
        "without proof — the recorded proofs are sourced to "
        "MN-SRC-000074.",
        "Cycle 23: admitted with the Squeeze Theorem "
        "(MN-THM-000030)."),
    src("MN-SRC-000076", "other",
        "Wikipedia — Extreme value theorem",
        ["unknown"],
        "Wikipedia, 'Extreme value theorem' — statement, history "
        "(Bolzano 1830s Function Theory, unpublished until 1930; "
        "Weierstrass compact formulation), boundedness + supremum "
        "sequence proof via Bolzano–Weierstrass, compact-image "
        "generalisation",
        "https://en.wikipedia.org/wiki/Extreme_value_theorem",
        "unknown", "Wikipedia community",
        "2026-12-06 (fetched live, Cycle 23: statement verified — "
        "'if a real-valued function f is continuous on the closed "
        "and bounded interval [a,b], then f must attain a maximum "
        "and a minimum, each at least once'; history verified — "
        "'originally proven by Bernard Bolzano in the 1830s in a "
        "work Function Theory but the work remained unpublished "
        "until 1930 … Both proofs involved what is known today as "
        "the Bolzano–Weierstrass theorem'; proof verified — 'by "
        "the Dedekind-completeness of the real numbers, the least "
        "upper bound (supremum) M of f exists … The "
        "Bolzano–Weierstrass theorem tells us that there exists a "
        "subsequence {dnk}, which converges to some d')",
        ["MN-THM-000031"], "wiki",
        "Encyclopedia exposition with references (Rusnock & "
        "Kerr-Lawson 2005 for the Bolzano history), not peer-"
        "reviewed; used for the statement, both proof routes and "
        "the credit history.",
        "Cycle 23: admitted with the Extreme Value Theorem "
        "(MN-THM-000031)."),
    src("MN-SRC-000077", "book",
        "LibreTexts (Hutchinson, College of Southern Nevada), Calculus §4.1 Maxima and Minima",
        ["unknown"],
        "Mathematics LibreTexts, Calculus (Hutchinson) §4.1 — "
        "Definition: Absolute Extrema; Theorem 1: Extreme Value "
        "Theorem; Theorem 2: Fermat's Theorem with proof",
        "https://math.libretexts.org/Courses/College_of_Southern_Nevada/Calculus_(Hutchinson)/04%3A_Applications_of_Derivatives/4.01%3A_Maxima_and_Minima",
        "unknown", "LibreTexts / Hutchinson",
        "2026-12-06 (fetched live, Cycle 23: EVT verified — 'If f "
        "is a continuous function over the closed, bounded "
        "interval [a,b], then there is a point in [a,b] at which f "
        "has an absolute maximum over [a,b] and there is a point "
        "in [a,b] at which f has an absolute minimum over [a,b]'; "
        "Fermat verified — 'If f has a local extremum at c and f "
        "is differentiable at c, then f′(c)=0')",
        ["MN-THM-000031"], "textbook",
        "Open textbook material (OpenStax-derived); used for the "
        "absolute-extremum definitions and the EVT statement. Its "
        "Fermat's-theorem proof is the same stationary-point lemma "
        "the Rolle/MVT main proofs spend (cited there via "
        "MN-SRC-000072).",
        "Cycle 23: admitted with the Extreme Value Theorem "
        "(MN-THM-000031)."),
    src("MN-SRC-000078", "other",
        "University of Massachusetts Boston (MATH 140) — Proof of the Extreme Value Theorem",
        ["unknown"],
        "UMass Boston course proof (MATH 140, Fall 2014) — "
        "statement, then steps: Bolzano–Weierstrass, bounded "
        "range, least upper bound, attainment",
        "https://www.math.umb.edu/~aleising/M140_2014_Fall/ExtremeValueTheorem_Proof.pdf",
        "2014", "University of Massachusetts Boston",
        "2026-12-06 (verified live via search fetch, Cycle 23: "
        "statement verified — 'If f(x) is a function defined and "
        "continuous on the closed interval [a,b], then f attains "
        "its maximum at some point c ∈ [a,b]'; outline verified — "
        "'1. Bolzano-Weierstrass Theorem … 3. There is a least "
        "upper bound for the range … 4. The function … actually "
        "attains its maximum'. Direct PDF open failed in this "
        "session; quotes are from the live search fetch.)",
        ["MN-THM-000031"], "course_notes",
        "University course material, not peer-reviewed; used as "
        "the independent university witness for the "
        "Bolzano–Weierstrass-based proof route of MN-PRF-000057.",
        "Cycle 23: admitted with the Extreme Value Theorem "
        "(MN-THM-000031)."),
]

CONTRIBUTORS = [
    {"id": "MN-CON-000027", "name": "Michel Rolle",
     "role": "author", "affiliation": "unknown",
     "source_url": "https://en.wikipedia.org/wiki/Rolle%27s_theorem",
     "revision_history": rh(
         "Cycle 23: admitted with Rolle's Theorem (MN-THM-000028) "
         "— Michel Rolle (1652–1719); his 1691 proof covered "
         "polynomials only (MN-SRC-000071).")},
]

CONCEPTS = [
    {"id": "c-limit", "label": "Limits & convergence",
     "sub": "definitions",
     "definition": "A sequence xₙ converges to L if its terms "
                   "eventually stay within any prescribed distance "
                   "ε > 0 of L (ε–N form: ∀ε>0 ∃N ∀n≥N, "
                   "|xₙ − L| < ε); a function limit lim f(x) = L "
                   "is the same idea with δ in place of N (ε–δ "
                   "form). Convergence is what 'arbitrarily close' "
                   "means exactly.",
     "x": 600, "y": 80,
     "note": "Definition node — see c-prime note. Added Cycle 23 "
             "for the Squeeze Theorem (MN-THM-000030), whose "
             "statement is entirely in limit language; "
             "Bolzano–Weierstrass (MN-THM-000026) also gains an "
             "edge (its conclusion is convergence of a "
             "subsequence). x/y are provisional staging "
             "coordinates; the Cycle 23 graph layout owns final "
             "placement.",
     "revision_history": rh(
         "Cycle 23: new concept for the Squeeze Theorem "
         "(MN-THM-000030).")},
]

# ---------------------------------------------------------------- theorems
def thm(tid, legacy, discipline, title, informal, plain, formal,
        definitions, assumptions, difficulty, level, author, date,
        author_note, pubref, urls, prereqs, dependents, field,
        technique, levels, status_note, reason):
    return {
        "id": tid, "legacy_id": legacy, "discipline": discipline,
        "title": title, "informal_statement": informal,
        "plain": plain, "formal_statement": formal,
        "definitions": definitions, "assumptions": assumptions,
        "difficulty": difficulty, "level": level, "author": author,
        "author_note": author_note, "date": date,
        "publication_reference": pubref, "source_url": urls,
        "formalisation_status": "formalised_and_verified",
        "verification_status": "verified",
        "human_review_status": "unreviewed", "status": "PROVED",
        "status_sources": pubref + ["MN-SRC-000008"],
        "status_sources_note": status_note,
        "prerequisites": prereqs, "dependents": dependents,
        "field": field, "technique_main": technique,
        "badges": ["human", "repro"],
        "badgeLabels": ["Human-discovered",
                        "Independently reproduced"],
        "checkTag": "lean", "revision_history": rh(reason),
        "levels": levels, "challenge_log": challenge(),
        "computational_checks": comp_placeholder()}


THEOREMS = [
    thm(
        "MN-THM-000027", "sqrt-p", "number theory",
        "Irrationality of √p for Prime p",
        "If p is a prime number, then √p is irrational: there are "
        "no integers a, b with b ≠ 0 and √p = a/b.",
        "The √2 proof shows one number is irrational; this "
        "theorem settles every prime at once. Suppose √p were a "
        "fraction a/b. Squaring gives a² = p·b². Now count how "
        "many times the prime p appears in the prime "
        "factorisations: in a² every prime appears an even number "
        "of times (squaring doubles each count), but in p·b² the "
        "prime p appears an odd number of times (the extra p "
        "plus an even count from b²). Unique factorisation says "
        "the same number cannot have both counts, so no such "
        "fraction exists. A second route reaches the same wall "
        "by descent: take the fraction with the smallest "
        "denominator and show p divides both numerator and "
        "denominator, producing a smaller one. √3, √5, √7, √11 "
        "and every other prime root are irrational by this one "
        "argument.",
        "∀ {p : ℕ}, Nat.Prime p → Irrational (Real.sqrt (p : ℝ))",
        [{"term": "prime number",
          "definition": "A positive integer greater than 1 with "
                        "exactly two positive divisors: 1 and "
                        "itself.",
          "source_id": "MN-SRC-000069"},
         {"term": "valuation (multiplicity of p)",
          "definition": "For a prime p and a positive integer n, "
                        "v_p(n) is the exponent of p in n's "
                        "prime factorisation — how many times p "
                        "appears. Squaring doubles every "
                        "valuation, so v_p(n²) is always even.",
          "source_id": "MN-SRC-000069"}],
        ["p is prime"], "intermediate", 3, "unknown",
        "unknown (standard consequence of unique factorisation; "
        "the √2 case is classical — see MN-THM-000002)",
        "Author unknown — no traced first proof is claimed. The "
        "theorem is the uniform generalisation of the classical "
        "√2 result (MN-THM-000002, earliest surviving reference "
        "Aristotle, Prior Analytics I.23); the recorded sources "
        "present it as the standard valuation argument from "
        "unique factorisation, with no single originator named.",
        ["MN-SRC-000069", "MN-SRC-000070", "MN-SRC-000079"],
        ["https://www.chilimath.com/lessons/basic-math-proofs/proof-the-square-root-of-a-prime-number-is-irrational/",
         "https://en.khanacademy.org/math/algebra-home/alg-intro-to-algebra/alg-proofs-concerning-irrational-numbers/v/proof-that-square-root-of-prime-number-is-irrational",
         "https://mizar.uwb.edu.pl/version/7.11.06_4.150.1103/mml/irrat_1.miz"],
        ["MN-THM-000002", "MN-THM-000005", "MN-THM-000006",
         "MN-THM-000022"], [], "Number theory",
        "Prime-valuation parity via unique factorisation: in "
        "a² = p·b² the prime p occurs an even number of times on "
        "the left and an odd number on the right (FTA) — the "
        "minimal-denominator descent via Euclid's lemma and "
        "well-ordering is recorded as an independent route",
        {
            "0": lvl(
                ["See √p as a length no fraction names",
                 "Feel the even-versus-odd counting clash"],
                [st("A length without a fraction",
                    "√3 is the side of a square of area 3, about "
                    "1.732. Fractions get close — 7/4 = 1.75, "
                    "26/15 ≈ 1.733 — but the theorem says none "
                    "lands exactly, for 3, 5, 7, 11 and every "
                    "prime.",
                    "One theorem covers all primes at once, "
                    "where the √2 parity proof handled 2 alone."),
                 st("Counting one prime",
                    "In 360 = 2³·3²·5 the prime 2 appears 3 "
                    "times, 3 appears 2 times, 5 appears once. "
                    "In 360² = 2⁶·3⁴·5² every count doubles: "
                    "6, 4, 2 — all even.",
                    "Squaring always makes every prime count "
                    "even. That single fact is the whole engine."),
                 st("The clash",
                    "If √5 = a/b then a² = 5·b². Count the 5s: "
                    "a² has an even number; 5·b² has one extra "
                    "5 on top of b²'s even count — odd. A number "
                    "cannot have both counts.",
                    "Unique factorisation makes 'how many 5s' a "
                    "well-defined question with one answer.")],
                "Thinking the argument needs a/b in lowest terms: "
                "the valuation count works for any a, b. Also: "
                "√4 = 2 is rational because 4 is not prime — "
                "in 4 the prime 2 appears an even number of "
                "times, so no clash arises.",
                L01_PROV),
            "1": lvl(
                ["Prove √p irrational by valuation parity",
                 "Recognise where FTA uniqueness is spent"],
                [st("Assume a fraction exists",
                    "Suppose √p = a/b with a, b positive "
                    "integers. Squaring and clearing denominators "
                    "gives a² = p·b².",
                    "Proof by contradiction: the assumed "
                    "fraction will contradict itself."),
                 st("Count p on both sides",
                    "Write v_p(n) for the exponent of p in n's "
                    "prime factorisation. Then v_p(a²) = "
                    "2·v_p(a) is even, while v_p(p·b²) = "
                    "1 + 2·v_p(b) is odd.",
                    "Squaring doubles exponents; the lone p adds "
                    "exactly one."),
                 st("Uniqueness closes the trap",
                    "a² and p·b² are the same number, so by the "
                    "Fundamental Theorem of Arithmetic their "
                    "p-counts agree. Even ≠ odd — contradiction. "
                    "Hence √p is irrational. ∎",
                    "Existence of factorisations is not enough; "
                    "uniqueness is what makes the count a "
                    "property of the number.")],
                "Using only that a and b factor into primes, "
                "without uniqueness: two different factorisations "
                "could carry different p-counts, and the parity "
                "clash would evaporate. FTA (MN-THM-000005) is "
                "load-bearing.",
                L01_PROV),
            "2": lvl(
                ["Prove the theorem rigorously from FTA",
                 "State exactly which prerequisites are spent"],
                [st("Where this proof sits",
                    "Logical ancestry: Prime number + Divisibility "
                    "→ FTA (unique factorisation) → valuation "
                    "parity in a² = p·b² → Theorem — Irrationality "
                    "of √p. The steps below reproduce the recorded "
                    "main proof (MN-PRF-000049) rigorously. The "
                    "theorem generalises MN-THM-000002 (√2 is the "
                    "case p = 2).",
                    "The proof spends FTA uniqueness and "
                    "contradiction; the descent route "
                    "(MN-PRF-000050) spends Euclid's lemma and "
                    "well-ordering instead."),
                 st("Step 1",
                    "Let p be prime and suppose, for "
                    "contradiction, that √p is rational: √p = a/b "
                    "for positive integers a, b. Squaring gives "
                    "p = a²/b², hence a² = p·b².",
                    "√p > 0, so a, b may be taken positive; no "
                    "lowest-terms assumption is needed."),
                 st("Step 2",
                    "For a positive integer n let v_p(n) be the "
                    "exponent of p in the prime factorisation of "
                    "n, well-defined by FTA (MN-THM-000005). "
                    "Then v_p(a²) = 2·v_p(a), an even number.",
                    "Squaring doubles every exponent in the "
                    "factorisation."),
                 st("Step 3",
                    "Also v_p(p·b²) = 1 + v_p(b²) = "
                    "1 + 2·v_p(b), an odd number: the explicit "
                    "factor p contributes one, and b² contributes "
                    "an even count (possibly zero).",
                    "Both cases — p occurring in b or not — give "
                    "an odd total (ChiliMath's Case 1 / Case 2)."),
                 st("Step 4",
                    "But a² = p·b², so v_p(a²) = v_p(p·b²) by "
                    "uniqueness of factorisation. An even number "
                    "cannot equal an odd number — contradiction. "
                    "Therefore √p is irrational. ∎",
                    "The contradiction is between two counts of "
                    "the same prime in the same integer.")],
                "Believing the descent route is the same proof: "
                "it never counts valuations — it manufactures a "
                "smaller denominator from Euclid's lemma, which "
                "is why both routes are recorded.",
                "main-proof")},
        "PROVED rests on the ChiliMath lesson (statement and "
        "even/odd-exponent proof), the Khan Academy transcript "
        "(statement and lowest-terms divisibility argument), the "
        "Mizar IRRAT_1 formal proof (minimal-denominator route, "
        "an independent formal system) and the Mathlib "
        "formalisation — four sources from four distinct "
        "parties.",
        "Cycle 23: admitted (Wave 4, Irrationality of √p) — "
        "generalises MN-THM-000002; author unknown plainly."),
    thm(
        "MN-THM-000028", "rolle", "analysis", "Rolle's Theorem",
        "If f is continuous on the closed interval [a, b], "
        "differentiable on the open interval (a, b), and "
        "f(a) = f(b), then there is a point c ∈ (a, b) with "
        "f′(c) = 0.",
        "A traveller who ends at the same height she started "
        "must, somewhere in between, have a moment of level "
        "flight — provided her height varies smoothly, with no "
        "jumps and no corners. Rolle's theorem makes that "
        "precise: a continuous, differentiable function with "
        "equal endpoint values has a stationary point inside. "
        "The proof looks at the function's highest (or lowest) "
        "point on the interval: the extreme value theorem "
        "guarantees one exists, it cannot be at the endpoints "
        "unless the function is constant, and at an interior "
        "peak the slope must be zero — rising into the peak "
        "would make it higher, falling into it would too. Drop "
        "differentiability at even one interior point and the "
        "conclusion can fail: |x| on [−1, 1] turns around at a "
        "corner without ever levelling off.",
        "∀ {f f' : ℝ → ℝ} {a b : ℝ}, a < b → ContinuousOn f "
        "(Set.Icc a b) → f a = f b → (∀ x ∈ Set.Ioo a b, "
        "HasDerivAt f (f' x) x) → ∃ c ∈ Set.Ioo a b, f' c = 0",
        [{"term": "derivative at a point",
          "definition": "f′(c) is the limit of the difference "
                        "quotients (f(c+h) − f(c))/h as h → 0: "
                        "the slope of the tangent at c. "
                        "HasDerivAt f (f′ c) c is Lean's exact "
                        "form of 'f has derivative f′(c) at c'.",
          "source_id": "MN-SRC-000072"},
         {"term": "stationary point (Fermat)",
          "definition": "An interior point c where f has a "
                        "local maximum or minimum and is "
                        "differentiable must satisfy f′(c) = 0: "
                        "the difference quotients are ≤ 0 from "
                        "one side and ≥ 0 from the other.",
          "source_id": "MN-SRC-000072"}],
        ["a < b", "f is continuous on the whole closed interval "
         "[a, b] (endpoints included)",
         "f is differentiable at every point of the open "
         "interval (a, b)", "f(a) = f(b)"],
        "intermediate", 4, ["MN-CON-000027"],
        "1691 (Rolle, polynomial case); general theorem first "
        "proved by Cauchy, 1823",
        "Named after Michel Rolle, whose 1691 proof covered "
        "only polynomial functions and did not use differential "
        "calculus (which he then considered fallacious); the "
        "general theorem was first proved by Cauchy in 1823 as "
        "a corollary of a proof of the mean value theorem. "
        "Bhāskara II stated an early form in the 12th century "
        "without a modern formal proof (MN-SRC-000071). The "
        "recorded main proof is the modern extreme-value + "
        "Fermat organisation.",
        ["MN-SRC-000071", "MN-SRC-000072"],
        ["https://en.wikipedia.org/wiki/Rolle%27s_theorem",
         "https://openstax.org/books/calculus-volume-1/pages/4-4-the-mean-value-theorem"],
        ["MN-THM-000024", "MN-THM-000026", "MN-THM-000031"],
        ["MN-THM-000029"], "Analysis",
        "Extreme value theorem + Fermat: f attains an interior "
        "extremum (or is constant), and at an interior extremum "
        "the derivative vanishes — the supremum/sequence route "
        "via Bolzano–Weierstrass and completeness, which "
        "re-derives the attainment step, is recorded as an "
        "independent route",
        {
            "0": lvl(
                ["See why equal endpoints force a level point",
                 "Spot why a corner breaks the theorem"],
                [st("Same height at both ends",
                    "Take f(x) = x² − 2x on [0, 2]: f(0) = 0 and "
                    "f(2) = 0. The parabola dips to −1 at x = 1, "
                    "where the tangent is flat: f′(1) = 0.",
                    "To return to its starting height, the graph "
                    "must turn around — and turning means "
                    "levelling."),
                 st("The peak argument",
                    "Either the graph is flat everywhere (done), "
                    "or it rises above (or falls below) the "
                    "endpoint height somewhere inside. Its "
                    "highest point is then interior, and at a "
                    "highest point the slope cannot be positive "
                    "(it would rise further) or negative (it "
                    "came down from higher).",
                    "The extreme value theorem is what "
                    "guarantees a highest point exists at all."),
                 st("A corner escapes",
                    "f(x) = |x| − 1 on [−1, 1] has f(−1) = f(1) "
                    "= 0 but no point with f′ = 0: it turns at "
                    "the corner x = 0, where no derivative "
                    "exists.",
                    "Differentiability inside the interval is "
                    "not decoration; one corner defeats the "
                    "conclusion.")],
                "Thinking the stationary point must be unique, "
                "or must be a maximum: there can be several, and "
                "a minimum serves just as well. Endpoints never "
                "serve — c must lie strictly inside (a, b).",
                L01_PROV),
            "1": lvl(
                ["Prove Rolle from EVT + Fermat",
                 "Handle the constant case separately"],
                [st("Three cases",
                    "Let k = f(a) = f(b). Either f(x) = k "
                    "throughout (a, b), or f(x) > k somewhere "
                    "inside, or f(x) < k somewhere inside.",
                    "The case split isolates exactly when an "
                    "interior extremum is forced."),
                 st("Constant case",
                    "If f(x) = k for all x ∈ (a, b) then "
                    "f′(x) = 0 for every interior x; any c "
                    "works.",
                    "A flat graph is stationary everywhere."),
                 st("Interior maximum",
                    "If f(x) > k somewhere, EVT gives an "
                    "absolute maximum on [a, b]; it exceeds k, "
                    "so it is not at an endpoint: it is at some "
                    "c ∈ (a, b). Fermat's stationary-point "
                    "argument gives f′(c) = 0. The f(x) < k "
                    "case is symmetric with the minimum. ∎",
                    "EVT supplies the point; differentiability "
                    "at that interior point converts 'peak' "
                    "into 'slope zero'.")],
                "Applying Fermat at an endpoint maximum: the "
                "sign argument needs points on both sides of c. "
                "The f(x) > k hypothesis is what pushes the "
                "maximum off the endpoints.",
                L01_PROV),
            "2": lvl(
                ["Prove Rolle's theorem rigorously",
                 "Identify the EVT and Fermat spends"],
                [st("Where this proof sits",
                    "Logical ancestry: Continuity & completeness "
                    "→ Extreme Value Theorem (attainment) → "
                    "Fermat sign argument at an interior "
                    "extremum → Theorem — Rolle's Theorem. The "
                    "steps below reproduce the recorded main "
                    "proof (MN-PRF-000051). The independent route "
                    "(MN-PRF-000052) replaces the EVT citation "
                    "with a supremum + Bolzano–Weierstrass "
                    "sequence argument.",
                    "Rolle is the hinge between EVT and the Mean "
                    "Value Theorem (MN-THM-000029)."),
                 st("Step 1",
                    "Let a < b, f continuous on [a, b], "
                    "differentiable on (a, b), f(a) = f(b) = k. "
                    "If f(x) = k for all x ∈ (a, b), then "
                    "f′(x) = 0 on (a, b) and any c ∈ (a, b) "
                    "concludes the proof.",
                    "The constant case is discharged first so "
                    "the extremum below is strict."),
                 st("Step 2",
                    "Otherwise f(x₀) > k for some x₀ ∈ (a, b) "
                    "(the case f(x₀) < k is symmetric, using "
                    "−f). By the Extreme Value Theorem "
                    "(MN-THM-000031) f attains an absolute "
                    "maximum M on [a, b]; M ≥ f(x₀) > k = f(a) "
                    "= f(b), so the maximum is attained at an "
                    "interior point c ∈ (a, b).",
                    "EVT is spent exactly here: attainment of "
                    "the maximum on the closed interval."),
                 st("Step 3",
                    "At c, f(c+h) − f(c) ≤ 0 for small h. For "
                    "h > 0 the difference quotient is ≤ 0, so "
                    "f′(c) ≤ 0; for h < 0 it is ≥ 0, so "
                    "f′(c) ≥ 0. Hence f′(c) = 0 (Fermat).",
                    "Differentiability at the interior point c "
                    "is what makes both one-sided limits equal "
                    "f′(c)."),
                 st("Step 4",
                    "Thus in all cases there is c ∈ (a, b) with "
                    "f′(c) = 0. ∎",
                    "The conclusion is existence, not location: "
                    "the proof never computes c.")],
                "Reading Mathlib's deriv version "
                "(exists_deriv_eq_zero) as the classical "
                "statement: it drops the differentiability "
                "hypothesis because deriv is defined to be 0 "
                "where f is not differentiable — a weaker, "
                "junk-value statement. The recorded formal "
                "statement is the HasDerivAt version, which "
                "matches the classical hypotheses exactly.",
                "main-proof")},
        "PROVED rests on the Wikipedia article (statement, "
        "1691/1823 credit history, EVT proof), OpenStax "
        "Calculus Volume 1 §4.4 (Theorem 4.4 with the three-case "
        "EVT + Fermat proof) and the Mathlib formalisation — "
        "three sources from three distinct parties.",
        "Cycle 23: admitted (Wave 4, Rolle's Theorem)."),
    thm(
        "MN-THM-000029", "mvt", "analysis",
        "Mean Value Theorem",
        "If f is continuous on the closed interval [a, b] and "
        "differentiable on the open interval (a, b), then "
        "there is a point c ∈ (a, b) with f′(c) = "
        "(f(b) − f(a))/(b − a): somewhere inside, the "
        "instantaneous rate equals the average rate over the "
        "whole interval.",
        "Drive 80 kilometres in one hour and your speedometer "
        "must at some instant have read exactly 80 — not "
        "approximately, exactly — provided your speed varied "
        "smoothly. That is the Mean Value Theorem: the average "
        "rate of change over an interval is achieved as an "
        "instantaneous rate somewhere inside it. Geometrically, "
        "the tangent at that point is parallel to the chord "
        "joining the endpoints. The proof tilts Rolle's "
        "theorem: subtract the chord's line from the function "
        "so the result starts and ends at the same height, "
        "apply Rolle to find a level point of the tilted "
        "function, and translate back. Almost every 'derivative "
        "sign controls shape' fact in calculus — increasing "
        "functions, constant functions, error bounds — is this "
        "theorem at work.",
        "∀ {f f' : ℝ → ℝ} {a b : ℝ}, a < b → ContinuousOn f "
        "(Set.Icc a b) → (∀ x ∈ Set.Ioo a b, HasDerivAt f "
        "(f' x) x) → ∃ c ∈ Set.Ioo a b, f' c = (f b - f a) / "
        "(b - a)",
        [{"term": "average rate of change (secant slope)",
          "definition": "(f(b) − f(a))/(b − a): the slope of "
                        "the chord joining (a, f(a)) to "
                        "(b, f(b)), i.e. total change divided "
                        "by elapsed interval.",
          "source_id": "MN-SRC-000073"},
         {"term": "derivative at a point",
          "definition": "f′(c) is the limit of the difference "
                        "quotients (f(c+h) − f(c))/h as h → 0: "
                        "the instantaneous rate at c. "
                        "HasDerivAt f (f′ c) c is Lean's exact "
                        "form of 'f has derivative f′(c) at c'.",
          "source_id": "MN-SRC-000072"}],
        ["a < b", "f is continuous on the whole closed interval "
         "[a, b] (endpoints included)",
         "f is differentiable at every point of the open "
         "interval (a, b)"],
        "intermediate", 4, ["MN-CON-000018"],
        "1797 (Lagrange); modern form stated and proved by "
        "Cauchy, 1823",
        "Lagrange's mean value theorem: Lagrange introduced "
        "the theorem (and the f′ notation) in Théorie des "
        "fonctions analytiques (1797), where his proof ran "
        "through power series; the modern form was stated and "
        "proved by Cauchy in 1823. A special case for inverse "
        "interpolation of the sine was described by "
        "Parameshvara (1380–1460) (MN-SRC-000073). The recorded "
        "main proof is the standard reduction to Rolle.",
        ["MN-SRC-000072", "MN-SRC-000073"],
        ["https://openstax.org/books/calculus-volume-1/pages/4-4-the-mean-value-theorem",
         "https://en.wikipedia.org/wiki/Mean_value_theorem"],
        ["MN-THM-000028", "MN-THM-000031"], [], "Analysis",
        "Reduction to Rolle's theorem: g(x) = f(x) − r·x with "
        "r = (f(b)−f(a))/(b−a) satisfies g(a) = g(b), so Rolle "
        "gives c with g′(c) = 0 — the direct EVT + Fermat "
        "argument on the secant gap, without citing Rolle, is "
        "recorded as an independent route",
        {
            "0": lvl(
                ["See the speedometer principle",
                 "See the tangent parallel to the chord"],
                [st("Average speed is achieved",
                    "A car covers 80 km in 1 hour, speeding up "
                    "and slowing down smoothly. Its average "
                    "speed is 80 km/h, and at some instant the "
                    "speedometer read exactly 80.",
                    "The theorem turns an average over an "
                    "interval into an exact instantaneous value "
                    "inside it."),
                 st("Parallel tangent",
                    "Draw the chord between the graph's "
                    "endpoints. Somewhere between them the "
                    "tangent line is parallel to that chord — "
                    "same slope, at an interior point.",
                    "Slope of chord = average rate; slope of "
                    "tangent = instantaneous rate. The theorem "
                    "says they meet."),
                 st("Tilt to Rolle",
                    "Subtract the chord's line from the graph: "
                    "the tilted graph starts and ends at height "
                    "0, so Rolle finds a flat point of the "
                    "tilted graph — which is a chord-parallel "
                    "tangent of the original.",
                    "MVT is Rolle with the picture tilted; the "
                    "proof is exactly that tilt.")],
                "Thinking c can be found or is unique: the "
                "theorem guarantees existence only, and there "
                "may be several such points. It also fails "
                "without differentiability inside — a corner "
                "can jump the slope past the average.",
                L01_PROV),
            "1": lvl(
                ["Prove MVT by reduction to Rolle",
                 "Compute g(a) = g(b) from the choice of r"],
                [st("Choose the tilt",
                    "Let r = (f(b) − f(a))/(b − a) and "
                    "g(x) = f(x) − r·x. Then g(b) − g(a) = "
                    "f(b) − f(a) − r(b − a) = 0.",
                    "The constant r is chosen precisely so the "
                    "tilted function has equal endpoint values."),
                 st("Apply Rolle",
                    "g is continuous on [a, b] and "
                    "differentiable on (a, b) because f is, and "
                    "g(a) = g(b). Rolle's theorem gives "
                    "c ∈ (a, b) with g′(c) = 0.",
                    "Every hypothesis of Rolle is inherited "
                    "from f; nothing new is assumed."),
                 st("Translate back",
                    "g′(x) = f′(x) − r, so 0 = g′(c) = "
                    "f′(c) − r and f′(c) = r = "
                    "(f(b) − f(a))/(b − a). ∎",
                    "A flat point of the tilted graph is a "
                    "chord-parallel tangent of the original.")],
                "Writing g(a) = g(b) = 0 for the g(x) = "
                "f(x) − r·x form: the common value need not be "
                "0 (it is 0 for the secant-gap form "
                "h(x) = f(x) − [f(a) + r(x−a)]). Rolle needs "
                "equality, not zero.",
                L01_PROV),
            "2": lvl(
                ["Prove the Mean Value Theorem rigorously",
                 "Distinguish the Rolle route from the direct route"],
                [st("Where this proof sits",
                    "Logical ancestry: Rolle's Theorem "
                    "(MN-THM-000028) → tilt by the secant slope "
                    "→ Theorem — Mean Value Theorem. The steps "
                    "below reproduce the recorded main proof "
                    "(MN-PRF-000053). The independent route "
                    "(MN-PRF-000054) spends EVT + Fermat "
                    "directly on the secant gap and never cites "
                    "Rolle.",
                    "MVT generalises Rolle: f(a) = f(b) is the "
                    "case r = 0."),
                 st("Step 1",
                    "Let a < b, f continuous on [a, b], "
                    "differentiable on (a, b). Set "
                    "r = (f(b) − f(a))/(b − a) (defined since "
                    "b − a ≠ 0) and g(x) = f(x) − r·x.",
                    "r is the secant slope — the average rate "
                    "the conclusion must realise."),
                 st("Step 2",
                    "g is continuous on [a, b] and "
                    "differentiable on (a, b) with "
                    "g′(x) = f′(x) − r. Moreover g(a) = g(b): "
                    "g(b) − g(a) = f(b) − f(a) − r(b − a) = 0 "
                    "by the choice of r.",
                    "The tilt manufactures Rolle's equal-"
                    "endpoint hypothesis."),
                 st("Step 3",
                    "By Rolle's theorem (MN-THM-000028) there "
                    "is c ∈ (a, b) with g′(c) = 0.",
                    "Rolle is spent exactly once, on g."),
                 st("Step 4",
                    "Hence f′(c) − r = 0, i.e. f′(c) = "
                    "(f(b) − f(a))/(b − a). ∎",
                    "Instantaneous rate equals average rate at "
                    "c — the tangent there is parallel to the "
                    "secant.")],
                "Confusing Lagrange's MVT with Cauchy's "
                "generalisation (two functions f, g): the "
                "recorded statement is Lagrange's; Mathlib's "
                "exists_ratio_hasDerivAt_eq_ratio_slope is "
                "Cauchy's, from which the recorded declaration "
                "is derived.",
                "main-proof")},
        "PROVED rests on OpenStax Calculus Volume 1 §4.4 "
        "(Theorem 4.5 with the Rolle-reduction proof), the "
        "Wikipedia article (statement, g(x) = f(x) − r·x proof, "
        "Lagrange/Cauchy history) and the Mathlib formalisation "
        "— three sources from three distinct parties.",
        "Cycle 23: admitted (Wave 4, Mean Value Theorem)."),
]
THEOREMS += [
    thm(
        "MN-THM-000030", "squeeze", "analysis", "Squeeze Theorem",
        "If g ≤ f ≤ h (for all n, in the sequence form) and "
        "both g and h converge to the same limit L, then f "
        "converges to L. The same holds for function limits: "
        "g(x) ≤ f(x) ≤ h(x) near a with lim g = lim h = L "
        "forces lim f = L.",
        "Two policemen escort a drunk between them: wherever "
        "the policemen go, the drunk goes too. The squeeze "
        "theorem is that joke made exact. If a sequence is "
        "trapped between two sequences that both approach L, "
        "it has nowhere else to go: past the point where both "
        "escorts are within ε of L, the trapped sequence is "
        "within ε of L as well. It is the tool that tames "
        "oscillation — x²·sin(1/x) wiggles forever, but it is "
        "trapped between −x² and x², both heading to 0, so it "
        "heads to 0. Archimedes used the geometric form to "
        "trap π between inscribed and circumscribed polygons "
        "two millennia before limits were defined.",
        "∀ {f g h : ℕ → ℝ} {L : ℝ}, Filter.Tendsto g "
        "Filter.atTop (nhds L) → Filter.Tendsto h "
        "Filter.atTop (nhds L) → (∀ n, g n ≤ f n) → "
        "(∀ n, f n ≤ h n) → Filter.Tendsto f Filter.atTop "
        "(nhds L)",
        [{"term": "converges to L (sequence limit)",
          "definition": "xₙ → L means: for every ε > 0 there "
                        "is an N such that |xₙ − L| < ε for "
                        "all n ≥ N. The terms eventually stay "
                        "within any prescribed distance of L.",
          "source_id": "MN-SRC-000074"},
         {"term": "eventually (∀ᶠ)",
          "definition": "A property holds eventually along "
                        "the sequence if it holds for all "
                        "sufficiently large n. The squeeze "
                        "hypotheses only need to hold "
                        "eventually — finitely many early "
                        "violations do not matter.",
          "source_id": "MN-SRC-000074"}],
        ["g n ≤ f n ≤ h n for all n (the eventually form is "
         "the companion formalisation MN-FML-000038)",
         "g and h converge to the same limit L"],
        "introductory", 4, "unknown",
        "unknown (geometric squeeze used by Archimedes and "
        "Eudoxus for π; modern limit formulation attributed "
        "to Gauss — no traced first proof of the limit "
        "statement is claimed)",
        "Author unknown plainly. The squeezing idea was first "
        "used geometrically by Archimedes and Eudoxus in "
        "computing π and was formulated in modern terms by "
        "Gauss (MN-SRC-000074); no traced first proof of the "
        "ε–N limit statement is claimed, so no author is "
        "credited.",
        ["MN-SRC-000074", "MN-SRC-000075"],
        ["https://en.wikipedia.org/wiki/Squeeze_theorem",
         "https://openstax.org/books/calculus-volume-1/pages/2-3-the-limit-laws"],
        ["MN-THM-000024"], [], "Analysis",
        "ε–N comparison: past max(N₁, N₂) the two outer "
        "sequences pin f within ε of L — the liminf/limsup "
        "squeeze (L = lim g ≤ liminf f ≤ limsup f ≤ lim h = "
        "L), which spends completeness for the existence of "
        "liminf/limsup, is recorded as an independent route",
        {
            "0": lvl(
                ["See trapping force a limit",
                 "Apply squeezing to an oscillating example"],
                [st("Two escorts, one destination",
                    "Let gₙ = −1/n and hₙ = 1/n, both heading "
                    "to 0, and trap fₙ = (sin n)/n between "
                    "them. f wiggles, but its wiggle room "
                    "shrinks to nothing: fₙ → 0.",
                    "The trapped sequence cannot escape a "
                    "corridor that closes on L."),
                 st("The corridor in ε terms",
                    "Name any tolerance ε > 0. Eventually both "
                    "escorts are within ε of L; from then on "
                    "everything between them is within ε of L "
                    "too.",
                    "'Eventually within ε' is the definition "
                    "of convergence — the proof is the "
                    "definition read aloud."),
                 st("Taming oscillation",
                    "x²·sin(1/x) has no usable limit law "
                    "(sin(1/x) oscillates), but −x² ≤ "
                    "x²·sin(1/x) ≤ x² and both bounds → 0, so "
                    "the product → 0.",
                    "Squeezing replaces a missing limit with "
                    "two known ones.")],
                "Using squeeze to prove a limit does NOT "
                "exist: it only ever confirms a limit by "
                "comparison. If the two outer limits differ, "
                "the corridor never closes and nothing follows.",
                L01_PROV),
            "1": lvl(
                ["Prove the sequence squeeze from ε–N",
                 "See why finitely many exceptions are harmless"],
                [st("Given ε, get two thresholds",
                    "Let ε > 0. Since g → L there is N₁ with "
                    "|gₙ − L| < ε for n ≥ N₁; since h → L "
                    "there is N₂ with |hₙ − L| < ε for "
                    "n ≥ N₂.",
                    "Convergence of each escort is spent "
                    "exactly once, at the same ε."),
                 st("Take the later threshold",
                    "For n ≥ N = max(N₁, N₂): −ε < gₙ − L ≤ "
                    "fₙ − L ≤ hₙ − L < ε, using gₙ ≤ fₙ ≤ hₙ. "
                    "Hence |fₙ − L| < ε.",
                    "The inequalities gₙ ≤ fₙ ≤ hₙ survive "
                    "subtracting L; the outer bounds do the "
                    "rest."),
                 st("Conclude",
                    "ε was arbitrary, so f → L by the ε–N "
                    "definition. Only the tail matters: the "
                    "inequalities could fail for finitely many "
                    "n and the same proof works past the last "
                    "failure. ∎",
                    "No Archimedean choice is needed — N₁, N₂ "
                    "come from the hypotheses, not from "
                    "1/n → 0.")],
                "Choosing δ = min(δ₁, δ₂) in the sequence "
                "proof (that is the function/ε–δ form), or "
                "insisting the trapping hold for every n: "
                "eventually is enough, which is why the "
                "companion formalisation is the eventually "
                "version.",
                L01_PROV),
            "2": lvl(
                ["Prove the squeeze theorem rigorously",
                 "Distinguish the ε–N and liminf/limsup routes"],
                [st("Where this proof sits",
                    "Logical ancestry: Limits & convergence "
                    "(c-limit) → ε–N comparison past "
                    "max(N₁, N₂) → Theorem — Squeeze Theorem. "
                    "The steps below reproduce the recorded "
                    "main proof (MN-PRF-000055). The "
                    "independent route (MN-PRF-000056) squeezes "
                    "liminf and limsup instead and spends "
                    "completeness (MN-THM-000024) for their "
                    "existence.",
                    "The main route needs no completeness and "
                    "no Archimedean property — only the "
                    "definition of convergence."),
                 st("Step 1",
                    "Let g, f, h : ℕ → ℝ with gₙ ≤ fₙ ≤ hₙ "
                    "for all n, and g → L, h → L. Fix "
                    "ε > 0. By convergence of g there is N₁ "
                    "with |gₙ − L| < ε for all n ≥ N₁; by "
                    "convergence of h there is N₂ with "
                    "|hₙ − L| < ε for all n ≥ N₂.",
                    "Both hypotheses are unpacked at the same "
                    "ε — the corridor has one width."),
                 st("Step 2",
                    "Let N = max(N₁, N₂). For n ≥ N, "
                    "subtracting L from gₙ ≤ fₙ ≤ hₙ gives "
                    "gₙ − L ≤ fₙ − L ≤ hₙ − L, and Step 1 "
                    "bounds the outer terms: −ε < gₙ − L and "
                    "hₙ − L < ε.",
                    "Order is preserved under subtraction; "
                    "the middle term inherits both bounds."),
                 st("Step 3",
                    "Hence −ε < fₙ − L < ε, i.e. |fₙ − L| "
                    "< ε, for all n ≥ N. Since ε > 0 was "
                    "arbitrary, f → L. ∎",
                    "This is the ε–N definition of f → L, "
                    "verified directly. The function form "
                    "replaces N with δ = min(δ₁, δ₂).")],
                "Treating the Mathlib filter statement as "
                "only about sequences: "
                "tendsto_of_tendsto_of_tendsto_of_le_of_le is "
                "filter-general (any filter, any order "
                "topology); the recorded example is its "
                "sequence instance, and the function-limit "
                "form is the same theorem at 𝓝 a.",
                "main-proof")},
        "PROVED rests on the Wikipedia article (statement in "
        "function and sequence forms, both recorded proofs, "
        "Archimedes/Eudoxus/Gauss history), OpenStax Calculus "
        "Volume 1 §2.3 Theorem 2.7 (statement and "
        "applications) and the Mathlib formalisation — three "
        "sources from three distinct parties.",
        "Cycle 23: admitted (Wave 4, Squeeze Theorem) — "
        "author unknown plainly; new c-limit concept."),
    thm(
        "MN-THM-000031", "evt", "analysis",
        "Extreme Value Theorem",
        "If f is continuous on the closed and bounded "
        "interval [a, b], then f attains a maximum and a "
        "minimum on [a, b]: there are points c, d ∈ [a, b] "
        "with f(d) ≤ f(x) ≤ f(c) for all x ∈ [a, b].",
        "A continuous journey over a finite stretch of road "
        "has a highest point — not just heights approaching "
        "some ceiling, but a place where the ceiling is "
        "touched. That sounds obvious until the interval is "
        "opened or the function jumps: x/(1+x) on [0, ∞) "
        "creeps toward 1 forever without reaching it, and "
        "1/x on (0, 1] explodes. On a closed, bounded interval "
        "with no jumps, escape is impossible. The proof "
        "follows a sequence of points whose heights approach "
        "the least upper bound M of all heights; "
        "Bolzano–Weierstrass finds a subsequence converging to "
        "a point d of the interval, and continuity forces "
        "f(d) = M. This attainment step is the engine inside "
        "Rolle's theorem and the Mean Value Theorem.",
        "∀ {f : ℝ → ℝ} {a b : ℝ}, a ≤ b → ContinuousOn f "
        "(Set.Icc a b) → (∃ x ∈ Set.Icc a b, IsMaxOn f "
        "(Set.Icc a b) x) ∧ (∃ x ∈ Set.Icc a b, IsMinOn f "
        "(Set.Icc a b) x)",
        [{"term": "absolute maximum / minimum",
          "definition": "f has an absolute maximum on I at c "
                        "if f(c) ≥ f(x) for all x ∈ I; an "
                        "absolute minimum at c if f(c) ≤ f(x) "
                        "for all x ∈ I. IsMaxOn f s c / "
                        "IsMinOn f s c are Lean's exact forms.",
          "source_id": "MN-SRC-000077"},
         {"term": "closed and bounded interval [a, b]",
          "definition": "The interval including both "
                        "endpoints, with finite length b − a. "
                        "In ℝ, closed + bounded is exactly "
                        "compactness (Heine–Borel): sequences "
                        "inside cannot escape or leak out at "
                        "an endpoint.",
          "source_id": "MN-SRC-000076"}],
        ["a ≤ b", "f is continuous on the whole closed "
         "interval [a, b] (endpoints included)"],
        "intermediate", 4, ["MN-CON-000016", "MN-CON-000026"],
        "1830s (Bolzano, Function Theory, unpublished until "
        "1930); 1860 (Weierstrass)",
        "Originally proved by Bernard Bolzano in the 1830s "
        "in Function Theory (unpublished until 1930); both "
        "his boundedness and attainment arguments involved "
        "what is now the Bolzano–Weierstrass theorem. "
        "Weierstrass independently gave the compact-space "
        "formulation in 1860: a continuous function from a "
        "non-empty compact space to ℝ attains its maximum "
        "and minimum (MN-SRC-000076). The recorded main "
        "proof is Bolzano's sequence route; the independent "
        "route is Weierstrass's compact-image route, which "
        "is also Mathlib's.",
        ["MN-SRC-000076", "MN-SRC-000077", "MN-SRC-000078"],
        ["https://en.wikipedia.org/wiki/Extreme_value_theorem",
         "https://math.libretexts.org/Courses/College_of_Southern_Nevada/Calculus_(Hutchinson)/04%3A_Applications_of_Derivatives/4.01%3A_Maxima_and_Minima",
         "https://www.math.umb.edu/~aleising/M140_2014_Fall/ExtremeValueTheorem_Proof.pdf"],
        ["MN-THM-000024", "MN-THM-000026"],
        ["MN-THM-000028", "MN-THM-000029"], "Analysis",
        "Maximising sequence: boundedness by a "
        "Bolzano–Weierstrass contradiction, M = sup f([a,b]) "
        "by completeness, a sequence f(dₙ) → M with a "
        "Bolzano–Weierstrass subsequence converging in "
        "[a, b], and continuity gives f(d) = M — the "
        "compact-image (Heine–Borel) route is recorded as "
        "an independent route",
        {
            "0": lvl(
                ["See why closed + continuous forces attainment",
                 "Spot the two escape routes the hypotheses block"],
                [st("A highest point exists",
                    "Graph any unbroken curve over [0, 1] — "
                    "say a hill with a wobble. Somewhere it is "
                    "highest: a finger sliding along the curve "
                    "reaches a peak it never exceeds.",
                    "Attainment, not approximation: the "
                    "maximum value is actually taken."),
                 st("Escape by opening the interval",
                    "f(x) = x/(1+x) on [0, ∞) approaches 1 "
                    "but never reaches it; f(x) = 1 − x on "
                    "(0, 1] approaches 1 at the missing "
                    "endpoint. Unbounded or open domains let "
                    "the supremum slip away.",
                    "Closed and bounded is what keeps "
                    "maximising sequences inside."),
                 st("Escape by jumping",
                    "A function with a jump can approach a "
                    "height from below and jump down before "
                    "reaching it. Continuity seals that leak: "
                    "heights near a point are near the height "
                    "at the point.",
                    "The proof's last step — f(d) = M — is "
                    "continuity converting a limit of heights "
                    "into a height.")],
                "Confusing boundedness with attainment: "
                "knowing heights stay below M is weaker than "
                "some point reaching M. EVT is the stronger "
                "statement, and Rolle's theorem needs the "
                "stronger one.",
                L01_PROV),
            "1": lvl(
                ["Prove attainment via a maximising sequence",
                 "Spend BW twice: boundedness, then convergence"],
                [st("First, boundedness",
                    "If f were unbounded above, pick xₙ with "
                    "f(xₙ) > n. A Bolzano–Weierstrass "
                    "subsequence converges to c ∈ [a, b], and "
                    "continuity makes f(xₙₖ) → f(c), finite — "
                    "contradiction. So f is bounded.",
                    "BW + continuity forbid escape to "
                    "infinity inside a closed interval."),
                 st("Take the supremum",
                    "Let M = sup f([a, b]), which exists by "
                    "completeness. Since M − 1/n is not an "
                    "upper bound, choose dₙ with "
                    "M − 1/n < f(dₙ) ≤ M; then f(dₙ) → M.",
                    "Completeness supplies the target M; the "
                    "sequence chases it."),
                 st("Land the sequence",
                    "BW gives dₙₖ → d ∈ [a, b] (closedness "
                    "keeps d inside). Continuity gives "
                    "f(dₙₖ) → f(d); but f(dₙₖ) → M, so "
                    "f(d) = M. The minimum follows by applying "
                    "the argument to −f. ∎",
                    "Two limits of one sequence agree — that "
                    "is attainment.")],
                "Skipping boundedness: sup of an unbounded "
                "set of heights is not a real number. The "
                "boundedness step is where BW is spent the "
                "first time; the maximising sequence spends "
                "it again.",
                L01_PROV),
            "2": lvl(
                ["Prove the Extreme Value Theorem rigorously",
                 "Track the BW and completeness spends"],
                [st("Where this proof sits",
                    "Logical ancestry: Bolzano–Weierstrass "
                    "(MN-THM-000026) + Completeness "
                    "(MN-THM-000024) → maximising sequence → "
                    "Theorem — Extreme Value Theorem. The "
                    "steps below reproduce the recorded main "
                    "proof (MN-PRF-000057). The independent "
                    "route (MN-PRF-000058) replaces sequences "
                    "with compactness of the image f([a, b]).",
                    "EVT is the attainment engine inside "
                    "Rolle (MN-THM-000028) and MVT "
                    "(MN-THM-000029)."),
                 st("Step 1",
                    "Boundedness. Suppose f is not bounded "
                    "above on [a, b]. Choose xₙ ∈ [a, b] "
                    "with f(xₙ) > n. By Bolzano–Weierstrass "
                    "some subsequence xₙₖ → c with "
                    "c ∈ [a, b]. Continuity gives "
                    "f(xₙₖ) → f(c), a finite limit, "
                    "contradicting f(xₙₖ) > nₖ → ∞. Hence f "
                    "is bounded above; applying the same "
                    "argument to −f bounds f below.",
                    "BW is spent here on the domain "
                    "sequence; continuity converts domain "
                    "convergence into value convergence."),
                 st("Step 2",
                    "The set f([a, b]) is non-empty and "
                    "bounded, so by completeness "
                    "(MN-THM-000024) M = sup f([a, b]) "
                    "exists. For each n ≥ 1, M − 1/n is not "
                    "an upper bound, so choose dₙ ∈ [a, b] "
                    "with M − 1/n < f(dₙ) ≤ M. Then "
                    "f(dₙ) → M by squeezing.",
                    "Completeness is spent exactly here: "
                    "the least upper bound of the values."),
                 st("Step 3",
                    "By Bolzano–Weierstrass again, some "
                    "subsequence dₙₖ → d; since [a, b] is "
                    "closed, d ∈ [a, b]. Continuity at d "
                    "gives f(dₙₖ) → f(d). But f(dₙₖ) → M "
                    "as a subsequence of f(dₙ) → M, so "
                    "f(d) = M: f attains its maximum at d.",
                    "Closedness keeps the limit point in "
                    "the domain; uniqueness of limits "
                    "identifies f(d) with M."),
                 st("Step 4",
                    "Applying Steps 1–3 to −f gives a point "
                    "where f attains its minimum. ∎",
                    "Max and min are one argument read in "
                    "two directions — Mathlib's "
                    "exists_isMaxOn is literally "
                    "exists_isMinOn on the order-dual.")],
                "Reading IsMaxOn f (Icc a b) x as a local "
                "maximum: it is global on the interval — "
                "f(x) ≥ f(y) for every y ∈ [a, b]. Local "
                "extrema are IsLocalExtr, a different "
                "predicate (the one Rolle's Mathlib proof "
                "passes through).",
                "main-proof")},
        "PROVED rests on the Wikipedia article (statement, "
        "Bolzano/Weierstrass history, supremum-sequence "
        "proof), the LibreTexts §4.1 text (absolute-extremum "
        "definitions and the EVT statement), the UMass "
        "Boston course proof (Bolzano–Weierstrass route) and "
        "the Mathlib formalisation — four sources from four "
        "distinct parties.",
        "Cycle 23: admitted (Wave 4, Extreme Value "
        "Theorem) — clean admission: both Mathlib "
        "declarations match the classical statement and "
        "the BW route is source-verified."),
]

# ---------------------------------------------------------------- proofs
def evidence(lit_ref, lit_note, peer_note, formal_ref, formal_note,
             indep_ref, indep_note):
    return {
        "established_proof_in_literature": {
            "value": "present", "evidence_ref": lit_ref,
            "note": lit_note},
        "peer_reviewed_publication": {
            "value": "absent", "evidence_ref": None,
            "note": peer_note},
        "formal_lean_verification": {
            "value": "present" if formal_ref else "absent",
            "evidence_ref": formal_ref, "note": formal_note},
        "independent_reproduction": {
            "value": "present", "evidence_ref": indep_ref,
            "note": indep_note},
        "ai_contribution": {
            "value": "absent", "evidence_ref": None,
            "note": "None in the discovery — a classical human "
                    "proof. AI formalisation of a classic like "
                    "this would be translation work, not a new "
                    "discovery, and none is claimed here."}}


PEER_NOTE = ("The result predates the modern peer-review "
             "system, and this record's verified sources are "
             "encyclopedia articles and university textbooks — "
             "no peer-reviewed journal publication is claimed. "
             "Its authority is the literature record itself.")


def ai_block(vrf, decl_text):
    if vrf:
        return {
            "ai_discovery": {"value": "none", "agent_id": None,
                             "evidence_ref": None,
                             "note": "Absent — human discovery."},
            "ai_formalisation": {
                "value": "none", "agent_id": None,
                "evidence_ref": None,
                "note": "Formalised versions exist in "
                        "Lean/Mathlib — translation of an "
                        "existing result, not a new discovery."},
            "ai_verification": {
                "value": "evidenced", "agent_id": AGT,
                "evidence_ref": vrf,
                "note": "PLANNED (pre-pipeline bundle): the "
                        "Cycle 23 WS-B pipeline run will "
                        "type-check the recorded example "
                        "against " + decl_text + " in "
                        "VerifyClassics.lean (Mathlib v4.36.0 "
                        "pre-built cache), executed by a Muse "
                        "AI subagent (Banzai) — an AI-run check "
                        "of existing Mathlib formalisations, "
                        "not an AI discovery and not an "
                        "independent human review. " + vrf +
                        " is the planned mint id; staging is "
                        "blocked until the pipeline PASS and "
                        "mint confirm it."}}
    return {
        "ai_discovery": {"value": "none", "agent_id": None,
                         "evidence_ref": None, "note": "Absent."},
        "ai_formalisation": {"value": "none", "agent_id": None,
                             "evidence_ref": None,
                             "note": "None recorded."},
        "ai_verification": {"value": "none", "agent_id": None,
                            "evidence_ref": None,
                            "note": "None recorded."}}


def prf(pid, tid, title, route, steps, mistakes, technique,
        author, author_note, date, pubref, urls, formalisation,
        vrf, decl_text, lit_ref, lit_note, formal_note,
        indep_ref, indep_note, ancestry, hist, reason):
    return {
        "id": pid, "theorem_id": tid, "title": title,
        "route_class": route, "proof": steps,
        "mistakes": mistakes, "technique": technique,
        "author": author, "author_note": author_note,
        "date": date, "publication_reference": pubref,
        "source_url": urls, "formalisation": formalisation,
        "verification_status": "verified" if vrf
        else "not_attempted",
        "human_review_status": "unreviewed", "status": "PROVED",
        "evidence": evidence(lit_ref, lit_note, PEER_NOTE, vrf,
                             formal_note, indep_ref, indep_note),
        "ai_contribution": ai_block(vrf, decl_text),
        "ancestry_logical": ancestry,
        "ancestry_historical": hist,
        "revision_history": rh(reason)}


def anc_thm(tid, title, desc):
    return {"title": title, "kind": "theorem",
            "theorem_id": tid, "desc": desc}


def anc_con(cid, title, desc):
    return {"title": title, "kind": "concept",
            "concept_id": cid, "desc": desc}


def anc_text(title, desc):
    return {"title": title, "kind": "text", "desc": desc}


PROOFS = [
    prf("MN-PRF-000049", "MN-THM-000027",
        "The valuation-parity proof — the main proof", "main",
        ["<strong>Suppose a fraction exists.</strong> Let p be "
         "prime and suppose √p is rational: √p = a/b for "
         "positive integers a, b. Squaring gives p = a²/b², "
         "hence a² = p·b².",
         "<strong>Count p in a².</strong> By unique "
         "factorisation (FTA) the exponent v_p(n) of p in n is "
         "well-defined. Squaring doubles exponents, so "
         "v_p(a²) = 2·v_p(a) is even: in a² every prime "
         "appears an even number of times.",
         "<strong>Count p in p·b².</strong> "
         "v_p(p·b²) = 1 + 2·v_p(b) is odd: the explicit "
         "factor p contributes one, and b² contributes an "
         "even count — whether or not p occurs in b, the "
         "total is odd (2k+1 or 1).",
         "<strong>Parity contradiction.</strong> a² and "
         "p·b² are the same integer, so FTA uniqueness forces "
         "v_p(a²) = v_p(p·b²). Even cannot equal odd, so the "
         "supposed fraction does not exist: √p is "
         "irrational. ∎"],
        "Assuming lowest terms are needed (the count works "
        "for any a, b); using only the existence of prime "
        "factorisations without FTA uniqueness, which is "
        "what makes 'how many times p appears' a property of "
        "the number; and over-generalising to composite "
        "radicands without checking parity prime by prime "
        "(√4 = 2 because v₂(4) = 2 is even).",
        "prime-valuation parity via unique factorisation "
        "(FTA)",
        "unknown",
        "Standard valuation argument from unique "
        "factorisation; no single traceable originator is "
        "claimed. ChiliMath's lesson is built on exactly "
        "this even/odd-exponent observation ('a² must have "
        "prime factorizations wherein each unique prime "
        "number will have an even exponent').",
        "unknown",
        ["MN-SRC-000069", "MN-SRC-000070"],
        ["https://www.chilimath.com/lessons/basic-math-proofs/proof-the-square-root-of-a-prime-number-is-irrational/",
         "https://en.khanacademy.org/math/algebra-home/alg-intro-to-algebra/alg-proofs-concerning-irrational-numbers/v/proof-that-square-root-of-prime-number-is-irrational"],
        "MN-FML-000031", "MN-VRF-000032",
        "Nat.Prime.irrational_sqrt (Mathlib/NumberTheory/Real/"
        "Irrational.lean:135)",
        "MN-SRC-000069",
        "ChiliMath, 'Proof: The Square Root of a Prime "
        "Number is Irrational': 'If p is a prime number, "
        "then √p is irrational'; the parity core — 'the "
        "prime factorization of a² is a product of unique "
        "prime numbers with even powers', while p·b² gives "
        "p an odd power 2k+1 (Case 1) or 1 (Case 2), 'a "
        "contradiction' in both cases; FTA named as "
        "'central to the proof of this theorem'.",
        "Formalised in Mathlib as Nat.Prime.irrational_sqrt "
        "(Mathlib/NumberTheory/Real/Irrational.lean:135), "
        "proved there via irrational_sqrt_natCast_iff and "
        "hp.not_isSquare — the IsSquare face of the same "
        "parity fact. PLANNED local MATHNET replay: "
        "VerifyClassics.lean will type-check the recorded "
        "example against the Mathlib v4.36.0 pre-built "
        "cache (WS-B pipeline, Cycle 23); MN-VRF-000032 is "
        "the planned mint and staging is blocked until it "
        "exists.",
        "MN-PRF-000050",
        "The minimal-denominator descent (MN-PRF-000050) "
        "never counts valuations: it takes a representation "
        "with least denominator and manufactures a smaller "
        "one from Euclid's lemma — a descent argument, not "
        "a parity count. (No independent re-run of "
        "MATHNET's own Lean check exists yet — backlog "
        "MN-BL-11.)",
        [anc_con("c-prime", "Prime number",
                 "p is prime: the hypothesis that makes "
                 "v_p(p) = 1 odd."),
         anc_thm("MN-THM-000005",
                 "Fundamental Theorem of Arithmetic",
                 "Unique factorisation: v_p(n) is "
                 "well-defined, so the two counts of p in "
                 "a² = p·b² must agree."),
         anc_text("Even versus odd",
                  "v_p(a²) = 2·v_p(a) is even; "
                  "v_p(p·b²) = 1 + 2·v_p(b) is odd."),
         anc_con("c-contra", "Proof by contradiction",
                 "The assumed fraction a/b destroys "
                 "itself on the parity clash."),
         anc_thm("MN-THM-000027",
                 "Theorem — Irrationality of √p",
                 "The conclusion: no fraction squares to "
                 "a prime p.")],
        [{"when": "unknown", "title": "The valuation proof",
          "desc": "Standard number-theory argument from "
                  "unique factorisation; date of first use "
                  "unknown. The p = 2 case is classical "
                  "(MN-THM-000002, MN-PRF-000006 counts the "
                  "factor 2 in the same way)."}],
        "Cycle 23: admitted with the Irrationality of √p "
        "(MN-THM-000027) as the main proof."),
    prf("MN-PRF-000050", "MN-THM-000027",
        "Minimal-denominator descent via Euclid's lemma",
        "independent_route",
        ["<strong>Take the least denominator.</strong> "
         "Suppose √p is rational. Among all representations "
         "√p = a/b with b a positive integer, choose one "
         "with b minimal — possible by well-ordering, since "
         "the set of such denominators is a non-empty set "
         "of naturals. Then a² = p·b².",
         "<strong>p divides a.</strong> p | a², i.e. "
         "p | a·a. By Euclid's lemma for the prime p, "
         "p | a. Write a = p·a₁.",
         "<strong>p divides b.</strong> Substituting: "
         "p²·a₁² = p·b², so b² = p·a₁² and p | b²; Euclid "
         "again gives p | b. Write b = p·b₁.",
         "<strong>A smaller denominator.</strong> Then "
         "√p = a₁/b₁ with 0 < b₁ = b/p < b (p ≥ 2), "
         "contradicting the minimality of b. Hence √p is "
         "irrational. ∎"],
        "Forgetting that the descent needs a least "
        "denominator to exist — that is well-ordering "
        "(MN-THM-000022) doing real work, not a manner of "
        "speaking; and applying 'p | a² ⇒ p | a' to "
        "composite p, where it fails (4 | 2² but 4 ∤ 2): "
        "the step is Euclid's lemma and needs p prime.",
        "infinite descent (minimal denominator) via "
        "Euclid's lemma",
        "unknown",
        "The minimal-denominator organisation is the one "
        "formalised in Mizar's IRRAT_1 (Wiedijk): the "
        "representation is chosen with n minimal (A5) and "
        "p | m, p | n produce a smaller denominator "
        "contradicting minimality. Khan Academy's "
        "lowest-terms version is the same divisibility "
        "argument with gcd(a, b) = 1 in place of "
        "minimality.",
        "unknown",
        ["MN-SRC-000079", "MN-SRC-000070"],
        ["https://mizar.uwb.edu.pl/version/7.11.06_4.150.1103/mml/irrat_1.miz",
         "https://en.khanacademy.org/math/algebra-home/alg-intro-to-algebra/alg-proofs-concerning-irrational-numbers/v/proof-that-square-root-of-prime-number-is-irrational"],
        None, None, "",
        "MN-SRC-000079",
        "Mizar IRRAT_1, Th1: 'p is prime implies sqrt p "
        "is irrational'; A5 chooses n minimal among "
        "denominators ('for i1 being Integer, n1 being "
        "Element of NAT … n<=n1'); 'p divides m^2 … then "
        "p divides m'; closing 'p*n1>1*n1 hence "
        "contradiction by A5'. Khan Academy: 'a squared "
        "is a multiple of p … a is a multiple of p … b "
        "is a multiple of p. And that's our "
        "contradiction'.",
        "No formalisation is claimed for this route. The "
        "theorem's formalisation (MN-FML-000031) verifies "
        "the statement via Mathlib's IsSquare route, not "
        "this descent.",
        "MN-PRF-000049",
        "The valuation-parity proof (MN-PRF-000049) "
        "counts exponents under FTA uniqueness; this "
        "route counts nothing — it descends. Different "
        "prerequisites (Euclid + well-ordering versus "
        "FTA), different contradiction (smaller "
        "denominator versus even = odd).",
        [anc_thm("MN-THM-000022", "Well-Ordering Principle",
                 "The set of denominators has a least "
                 "element b — the descent's floor."),
         anc_thm("MN-THM-000006", "Euclid's Lemma",
                 "p | a·a implies p | a (and then "
                 "p | b): the prime-divides-product "
                 "step, spent twice."),
         anc_con("c-div", "Divisibility & parity",
                 "p | a and p | b are divisibility "
                 "statements; b₁ = b/p < b is the "
                 "descent."),
         anc_thm("MN-THM-000027",
                 "Theorem — Irrationality of √p",
                 "The conclusion: the minimal "
                 "denominator cannot exist.")],
        [{"when": "1999",
          "title": "Mizar formalisation (Wiedijk)",
          "desc": "Freek Wiedijk's Mizar article "
                  "IRRAT_1 (1999) formalises exactly this "
                  "minimal-denominator proof as Th1 "
                  "(MN-SRC-000079). The descent idea "
                  "itself is classical; first use "
                  "unknown."}],
        "Cycle 23: admitted with the Irrationality of √p "
        "(MN-THM-000027) as an independent route."),
    prf("MN-PRF-000051", "MN-THM-000028",
        "The extreme-value proof — the main proof", "main",
        ["<strong>Set up the three cases.</strong> Let "
         "k = f(a) = f(b). Either f(x) = k for all "
         "x ∈ (a, b), or f(x) > k for some x ∈ (a, b), "
         "or f(x) < k for some x ∈ (a, b).",
         "<strong>Constant case.</strong> If f(x) = k "
         "throughout (a, b), then f′(x) = 0 for every "
         "x ∈ (a, b) and any c ∈ (a, b) concludes.",
         "<strong>Interior maximum.</strong> If "
         "f(x₀) > k for some x₀ ∈ (a, b): by the "
         "Extreme Value Theorem f has an absolute "
         "maximum on [a, b]; it is at least f(x₀) > k, "
         "so it does not occur at either endpoint. The "
         "maximum is at an interior point c ∈ (a, b).",
         "<strong>Fermat closes.</strong> At the "
         "interior maximum c, difference quotients "
         "(f(c+h) − f(c))/h are ≤ 0 for h > 0 and ≥ 0 "
         "for h < 0, so f′(c) ≤ 0 and f′(c) ≥ 0: "
         "f′(c) = 0. The f(x) < k case is analogous "
         "with the minimum. ∎"],
        "Applying Fermat's stationary-point argument "
        "at an endpoint extremum (the sign argument "
        "needs both sides of c); omitting the constant "
        "case, where the EVT maximum is attained "
        "everywhere including the endpoints; and "
        "forgetting that differentiability at c is a "
        "hypothesis spent, not a conclusion — |x| − 1 "
        "on [−1, 1] shows the theorem fails without "
        "it.",
        "extreme value theorem + Fermat stationary "
        "point (interior extremum)",
        "unknown",
        "The recorded route is the standard modern "
        "proof (OpenStax §4.4, Theorem 4.4). Rolle's "
        "1691 proof covered polynomials only; Cauchy "
        "gave the first proof of the general theorem "
        "in 1823, as a corollary of the mean value "
        "theorem (MN-SRC-000071) — a different "
        "organisation, so no single author is credited "
        "for this route.",
        "unknown",
        ["MN-SRC-000072", "MN-SRC-000071"],
        ["https://openstax.org/books/calculus-volume-1/pages/4-4-the-mean-value-theorem",
         "https://en.wikipedia.org/wiki/Rolle%27s_theorem"],
        "MN-FML-000033", "MN-VRF-000034",
        "exists_hasDerivAt_eq_zero (Mathlib/Analysis/"
        "Calculus/LocalExtr/Rolle.lean:54)",
        "MN-SRC-000072",
        "OpenStax §4.4, Theorem 4.4: 'Let f be a "
        "continuous function over the closed interval "
        "[a,b] and differentiable over the open "
        "interval (a,b) such that f(a)=f(b). There "
        "then exists at least one c∈(a,b) such that "
        "f′(c)=0'; proof Case 2: 'by the extreme "
        "value theorem, it has an absolute maximum … "
        "the absolute maximum must occur at an "
        "interior point c∈(a,b). Because f has a "
        "maximum at an interior point c, and f is "
        "differentiable at c, by Fermat's theorem, "
        "f′(c)=0'.",
        "Formalised in Mathlib as "
        "exists_hasDerivAt_eq_zero (Mathlib/Analysis/"
        "Calculus/LocalExtr/Rolle.lean:54), the "
        "HasDerivAt version matching the classical "
        "hypotheses; Mathlib proves it via "
        "exists_isLocalExtr_Ioo, whose proof spends "
        "isCompact_Icc.exists_isMinOn/exists_isMaxOn — "
        "the EVT step of this route. PLANNED local "
        "MATHNET replay (WS-B pipeline, Cycle 23); "
        "MN-VRF-000034 is the planned mint and "
        "staging is blocked until it exists.",
        "MN-PRF-000052",
        "The supremum/sequence route "
        "(MN-PRF-000052) never cites EVT: it proves "
        "boundedness and attainment inline from "
        "Bolzano–Weierstrass and completeness, then "
        "applies the same Fermat sign argument. The "
        "attainment machinery differs (sequence "
        "versus packaged EVT), though both end at "
        "an interior extremum. (No independent "
        "re-run of MATHNET's own Lean check exists "
        "yet — backlog MN-BL-11.)",
        [anc_thm("MN-THM-000031",
                 "Extreme Value Theorem",
                 "f attains an absolute maximum (and "
                 "minimum) on [a, b] — the attainment "
                 "step."),
         anc_con("c-cont", "Continuity & completeness",
                 "Continuity on [a, b] is the "
                 "hypothesis EVT and Fermat both "
                 "spend."),
         anc_text("Fermat sign argument",
                  "At an interior maximum the "
                  "difference quotients force "
                  "f′(c) ≤ 0 and f′(c) ≥ 0."),
         anc_thm("MN-THM-000028",
                 "Theorem — Rolle's Theorem",
                 "The conclusion: some interior c "
                 "has f′(c) = 0.")],
        [{"when": "1691", "title": "Rolle's polynomial case",
          "desc": "Michel Rolle's 1691 proof covered "
                  "only polynomial functions, without "
                  "differential calculus "
                  "(MN-SRC-000071)."},
         {"when": "1823",
          "title": "Cauchy's general proof",
          "desc": "'The theorem was first proved by "
                  "Cauchy in 1823 as a corollary of a "
                  "proof of the mean value theorem' "
                  "(MN-SRC-000071). The EVT + Fermat "
                  "organisation recorded here is the "
                  "modern textbook form."}],
        "Cycle 23: admitted with Rolle's Theorem "
        "(MN-THM-000028) as the main proof."),
    prf("MN-PRF-000052", "MN-THM-000028",
        "Supremum and maximising sequence (no EVT citation)",
        "independent_route",
        ["<strong>Boundedness first.</strong> If f "
         "were unbounded above on [a, b], choose xₙ "
         "with f(xₙ) > n. A Bolzano–Weierstrass "
         "subsequence converges to c ∈ [a, b], and "
         "continuity gives f(xₙₖ) → f(c), finite — "
         "contradiction. So f is bounded above, and "
         "similarly below.",
         "<strong>Supremum and maximising sequence.</strong> "
         "M = sup f([a, b]) exists by completeness. "
         "M − 1/n is not an upper bound, so choose "
         "dₙ ∈ [a, b] with M − 1/n < f(dₙ) ≤ M; "
         "then f(dₙ) → M.",
         "<strong>Land the sequence.</strong> A "
         "Bolzano–Weierstrass subsequence "
         "dₙₖ → c ∈ [a, b]; continuity gives "
         "f(dₙₖ) → f(c), hence f(c) = M. Likewise "
         "the infimum m is attained. The attainment "
         "half of EVT is re-derived, not cited.",
         "<strong>Interior extremum, then Fermat.</strong> "
         "If f is constant, f′ = 0 inside. Otherwise "
         "M > f(a) or m < f(a) = f(b), so the "
         "attained extremum is interior; the Fermat "
         "sign argument at that point gives "
         "f′(c) = 0. ∎"],
        "Claiming this route avoids EVT's content: "
        "it re-proves attainment inline, spending "
        "the same Bolzano–Weierstrass + completeness "
        "ingredients EVT packages. The independence "
        "is organisational (no EVT citation, "
        "sequence-first), and the record says so. "
        "Also: the maximising sequence needs "
        "boundedness before M exists.",
        "supremum + Bolzano–Weierstrass maximising "
        "sequence, then Fermat",
        "unknown",
        "Assembled from the supremum-sequence proof "
        "of EVT (MN-SRC-000076: 'Find a sequence so "
        "that its image converges to the supremum "
        "… Show that there exists a subsequence "
        "that converges to a point in the domain') "
        "followed by Rolle's Fermat step "
        "(MN-SRC-000071). No single historical "
        "author is claimed for the assembled route.",
        "unknown",
        ["MN-SRC-000071", "MN-SRC-000076"],
        ["https://en.wikipedia.org/wiki/Rolle%27s_theorem",
         "https://en.wikipedia.org/wiki/Extreme_value_theorem"],
        None, None, "",
        "MN-SRC-000076",
        "Wikipedia EVT proof steps: '2. Find a "
        "sequence so that its image converges to "
        "the supremum of f. 3. Show that there "
        "exists a subsequence that converges to a "
        "point in the domain. 4. Use continuity "
        "to show that the image of the subsequence "
        "converges to the supremum'; Rolle proof: "
        "'by the extreme value theorem attains "
        "both its maximum and its minimum … if "
        "the derivative exists, it must be zero "
        "at c' (MN-SRC-000071).",
        "No formalisation is claimed for this "
        "route. The theorem's formalisation "
        "(MN-FML-000033) follows Mathlib's "
        "exists_isLocalExtr_Ioo route, whose "
        "attainment step is the compactness form "
        "of EVT.",
        "MN-PRF-000051",
        "The main proof (MN-PRF-000051) cites "
        "EVT as a packaged theorem; this route "
        "opens the package and spends "
        "Bolzano–Weierstrass and completeness "
        "directly, twice each. Same Fermat "
        "ending, different attainment machinery.",
        [anc_thm("MN-THM-000026",
                 "Bolzano–Weierstrass Theorem",
                 "Subsequence convergence, spent "
                 "for boundedness and again for "
                 "the maximising sequence."),
         anc_thm("MN-THM-000024",
                 "Completeness of the Real Numbers",
                 "M = sup f([a, b]) and "
                 "m = inf f([a, b]) exist."),
         anc_con("c-cont", "Continuity & completeness",
                 "Continuity converts dₙₖ → c "
                 "into f(dₙₖ) → f(c)."),
         anc_text("Fermat sign argument",
                  "Interior extremum plus "
                  "differentiability gives "
                  "f′(c) = 0."),
         anc_thm("MN-THM-000028",
                 "Theorem — Rolle's Theorem",
                 "The conclusion: some interior "
                 "c has f′(c) = 0.")],
        [{"when": "unknown",
          "title": "The sequence route",
          "desc": "Supremum-sequence attainment "
                  "is Bolzano's 1830s machinery "
                  "(MN-SRC-000076); its assembly "
                  "into a Rolle proof without an "
                  "EVT citation is standard "
                  "textbook practice. Date of "
                  "first use unknown."}],
        "Cycle 23: admitted with Rolle's Theorem "
        "(MN-THM-000028) as an independent route."),
]
PROOFS += [
    prf("MN-PRF-000053", "MN-THM-000029",
        "Reduction to Rolle's theorem — the main proof",
        "main",
        ["<strong>Tilt by the secant slope.</strong> "
         "Let r = (f(b) − f(a))/(b − a) and "
         "g(x) = f(x) − r·x. The constant r is the "
         "average rate of change of f over [a, b].",
         "<strong>g satisfies Rolle's hypotheses.</strong> "
         "g is continuous on [a, b] and "
         "differentiable on (a, b) because f is, "
         "with g′(x) = f′(x) − r. And g(a) = g(b): "
         "g(b) − g(a) = f(b) − f(a) − r(b − a) = 0 "
         "by the choice of r.",
         "<strong>Apply Rolle.</strong> By Rolle's "
         "theorem there is c ∈ (a, b) with "
         "g′(c) = 0.",
         "<strong>Translate back.</strong> "
         "0 = g′(c) = f′(c) − r, so f′(c) = r = "
         "(f(b) − f(a))/(b − a): the tangent at c "
         "is parallel to the secant. ∎"],
        "Dividing by b − a without a < b; "
        "claiming g(a) = g(b) = 0 in the "
        "f(x) − r·x form (the common value is "
        "generally not 0 — Rolle needs equality "
        "only); and treating the conclusion as "
        "locating c, when the proof is pure "
        "existence.",
        "auxiliary function g(x) = f(x) − r·x + "
        "Rolle's theorem",
        ["MN-CON-000015"],
        "Cauchy's 1823 statement and proof of "
        "the modern form (MN-SRC-000073) is the "
        "first rigorous home of this reduction; "
        "Lagrange (1797) has priority for the "
        "theorem itself, proved by him via "
        "power series. The recorded g(x) = "
        "f(x) − r·x form is Wikipedia's "
        "presentation of the standard proof.",
        "1823",
        ["MN-SRC-000073", "MN-SRC-000072"],
        ["https://en.wikipedia.org/wiki/Mean_value_theorem",
         "https://openstax.org/books/calculus-volume-1/pages/4-4-the-mean-value-theorem"],
        "MN-FML-000035", "MN-VRF-000036",
        "exists_hasDerivAt_eq_slope (Mathlib/"
        "Analysis/Calculus/Deriv/MeanValue.lean:124)",
        "MN-SRC-000073",
        "Wikipedia: 'Define g(x)=f(x)-rx … "
        "choose r so that g satisfies the "
        "conditions of Rolle's theorem … "
        "r=(f(b)-f(a))/(b-a). By Rolle's "
        "theorem … g'(c)=0 … f'(c)=r'; "
        "OpenStax §4.4: 'The proof follows "
        "from Rolle's theorem by introducing "
        "an appropriate function that "
        "satisfies the criteria of Rolle's "
        "theorem'.",
        "Formalised in Mathlib as "
        "exists_hasDerivAt_eq_slope (Mathlib/"
        "Analysis/Calculus/Deriv/"
        "MeanValue.lean:124), the HasDerivAt "
        "version matching the classical "
        "hypotheses; Mathlib derives it from "
        "Cauchy's ratio form, itself proved "
        "via exists_hasDerivAt_eq_zero' "
        "(Rolle) — the same reduction. "
        "PLANNED local MATHNET replay (WS-B "
        "pipeline, Cycle 23); MN-VRF-000036 "
        "is the planned mint and staging is "
        "blocked until it exists.",
        "MN-PRF-000054",
        "The direct secant-gap route "
        "(MN-PRF-000054) applies EVT + "
        "Fermat to h(x) = f(x) − [f(a) + "
        "r(x−a)] without citing Rolle: the "
        "attainment step is spent directly "
        "rather than through Rolle's "
        "packaged conclusion. (No "
        "independent re-run of MATHNET's own "
        "Lean check exists yet — backlog "
        "MN-BL-11.)",
        [anc_thm("MN-THM-000028",
                 "Rolle's Theorem",
                 "Applied to g: equal endpoints "
                 "give an interior stationary "
                 "point."),
         anc_con("c-cont", "Continuity & completeness",
                 "Continuity and "
                 "differentiability pass from f "
                 "to g unchanged."),
         anc_text("The tilt",
                  "r chosen so g(b) − g(a) = 0: "
                  "the secant slope becomes the "
                  "derivative value at c."),
         anc_thm("MN-THM-000029",
                 "Theorem — Mean Value Theorem",
                 "The conclusion: f′(c) equals "
                 "the average rate.")],
        [{"when": "1797",
          "title": "Lagrange's theorem",
          "desc": "Lagrange introduced the "
                  "mean value theorem in "
                  "Théorie des fonctions "
                  "analytiques (1797), proved "
                  "via power series."},
         {"when": "1823",
          "title": "Cauchy's modern form",
          "desc": "'The mean value theorem "
                  "in its modern form was "
                  "stated and proved by "
                  "Augustin Louis Cauchy in "
                  "1823' (MN-SRC-000073)."}],
        "Cycle 23: admitted with the Mean "
        "Value Theorem (MN-THM-000029) as "
        "the main proof."),
    prf("MN-PRF-000054", "MN-THM-000029",
        "Direct EVT + Fermat on the secant gap",
        "independent_route",
        ["<strong>Measure the gap to the secant.</strong> "
         "Let r = (f(b) − f(a))/(b − a) and "
         "h(x) = f(x) − [f(a) + r(x − a)], the "
         "vertical distance from the graph to "
         "the secant line. Then h(a) = h(b) = 0, "
         "h is continuous on [a, b], "
         "differentiable on (a, b), and "
         "h′(x) = f′(x) − r.",
         "<strong>Attainment.</strong> By the "
         "Extreme Value Theorem h attains an "
         "absolute maximum and minimum on "
         "[a, b]. If h is identically 0, then "
         "f′(x) = r throughout (a, b) and any "
         "c concludes.",
         "<strong>Interior extremum.</strong> "
         "Otherwise the maximum is positive or "
         "the minimum negative; since h = 0 at "
         "both endpoints, that extremum is "
         "attained at an interior point "
         "c ∈ (a, b).",
         "<strong>Fermat closes.</strong> At "
         "the interior extremum h′(c) = 0 by "
         "the sign argument, so f′(c) = r. "
         "Rolle's theorem is never cited: EVT "
         "and Fermat are spent directly on "
         "the gap function. ∎"],
        "Presenting this as independent of "
        "Rolle's machinery: it is Rolle's "
        "proof re-run on h with the citation "
        "removed — the independence is that "
        "no packaged Rolle conclusion is "
        "used, and the record states the "
        "relationship plainly. Also: h(a) = "
        "h(b) = 0 holds for the gap form, "
        "not for f(x) − r·x.",
        "secant-gap auxiliary function + "
        "EVT + Fermat (no Rolle citation)",
        "unknown",
        "The gap-function organisation is "
        "OpenStax's presentation of the MVT "
        "proof ('Let g(x) denote the "
        "vertical difference between the "
        "point (x,f(x)) and the point "
        "(x,y) on that line'), here carried "
        "through EVT + Fermat directly "
        "instead of the final Rolle "
        "citation. No historical author is "
        "claimed for the reorganisation.",
        "unknown",
        ["MN-SRC-000072"],
        ["https://openstax.org/books/calculus-volume-1/pages/4-4-the-mean-value-theorem"],
        None, None, "",
        "MN-SRC-000072",
        "OpenStax §4.4: 'Let g(x) denote "
        "the vertical difference between "
        "the point (x,f(x)) and the point "
        "(x,y) on that line … Since the "
        "graph of f intersects the secant "
        "line when x=a and x=b, we see "
        "that g(a)=0=g(b)'; the Fermat "
        "step is OpenStax's Rolle Case 2 "
        "('by Fermat's theorem, "
        "f′(c)=0') applied to the gap "
        "function directly.",
        "No formalisation is claimed for "
        "this route. The theorem's "
        "formalisation (MN-FML-000035) "
        "follows Mathlib's Rolle-based "
        "derivation.",
        "MN-PRF-000053",
        "The main proof (MN-PRF-000053) "
        "cites Rolle as a theorem; this "
        "route spends EVT + Fermat "
        "directly. The two routes share "
        "the tilt idea but differ in what "
        "is cited: a packaged theorem "
        "versus its two ingredients.",
        [anc_thm("MN-THM-000031",
                 "Extreme Value Theorem",
                 "h attains its maximum and "
                 "minimum on [a, b]."),
         anc_con("c-cont", "Continuity & completeness",
                 "Continuity passes from f "
                 "to the gap function h."),
         anc_text("Fermat sign argument",
                  "Interior extremum of h "
                  "gives h′(c) = 0, i.e. "
                  "f′(c) = r."),
         anc_thm("MN-THM-000029",
                 "Theorem — Mean Value Theorem",
                 "The conclusion: f′(c) "
                 "equals the average rate.")],
        [{"when": "unknown",
          "title": "The direct gap argument",
          "desc": "Standard textbook "
                  "variant (OpenStax gap "
                  "function with EVT + Fermat "
                  "in place of the Rolle "
                  "citation). Date of first "
                  "use unknown."}],
        "Cycle 23: admitted with the Mean "
        "Value Theorem (MN-THM-000029) "
        "as an independent route."),
    prf("MN-PRF-000055", "MN-THM-000030",
        "The ε–N comparison proof — the main proof",
        "main",
        ["<strong>Unpack both convergences at one ε.</strong> "
         "Let ε > 0. Since g → L, there is "
         "N₁ with |gₙ − L| < ε for all "
         "n ≥ N₁. Since h → L, there is N₂ "
         "with |hₙ − L| < ε for all "
         "n ≥ N₂.",
         "<strong>Pin f between them.</strong> "
         "For n ≥ N = max(N₁, N₂), "
         "subtracting L from gₙ ≤ fₙ ≤ hₙ "
         "gives −ε < gₙ − L ≤ fₙ − L ≤ "
         "hₙ − L < ε.",
         "<strong>Conclude.</strong> Hence "
         "|fₙ − L| < ε for all n ≥ N. ε "
         "was arbitrary, so f → L by the "
         "ε–N definition of convergence. "
         "∎ (The function form is "
         "identical with δ = min(δ₁, δ₂) "
         "in place of N.)"],
        "Demanding the trapping "
        "inequalities for every n (eventually "
        "suffices — see the companion "
        "formalisation MN-FML-000038); "
        "choosing different ε for the two "
        "escorts; and invoking the "
        "Archimedean property to manufacture "
        "N — N₁, N₂ come from the "
        "convergence hypotheses themselves.",
        "ε–N comparison (δ = min(δ₁, δ₂) "
        "in the function form)",
        "unknown",
        "The direct (ε,δ)-definition proof "
        "as given by Wikipedia "
        "(MN-SRC-000074); the sequence "
        "form is 'very similar, using the "
        "ε-definition of the limit of a "
        "sequence'. No single author is "
        "claimed.",
        "unknown",
        ["MN-SRC-000074", "MN-SRC-000075"],
        ["https://en.wikipedia.org/wiki/Squeeze_theorem",
         "https://openstax.org/books/calculus-volume-1/pages/2-3-the-limit-laws"],
        "MN-FML-000037", "MN-VRF-000038",
        "tendsto_of_tendsto_of_tendsto_of_le_of_le "
        "(Mathlib/Topology/Order/Basic.lean:231)",
        "MN-SRC-000074",
        "Wikipedia: 'A direct proof, "
        "using the (ε, δ)-definition of "
        "limit … We can choose "
        "δ:=min{δ1,δ2}. Then … "
        "−ε<g(x)−L≤f(x)−L≤h(x)−L<ε … "
        "which completes the proof. "
        "Q.E.D'; 'The proof for "
        "sequences is very similar, "
        "using the ε-definition of the "
        "limit of a sequence.' OpenStax "
        "Theorem 2.7 states the "
        "function form.",
        "Formalised in Mathlib as "
        "tendsto_of_tendsto_of_tendsto_of_le_of_le "
        "(Mathlib/Topology/Order/"
        "Basic.lean:231), alias "
        "Filter.Tendsto.squeeze — a "
        "filter-general statement; the "
        "recorded example is its "
        "sequence instance with "
        "everywhere inequalities. "
        "PLANNED local MATHNET replay "
        "(WS-B pipeline, Cycle 23); "
        "MN-VRF-000038 is the planned "
        "mint and staging is blocked "
        "until it exists.",
        "MN-PRF-000056",
        "The liminf/limsup route "
        "(MN-PRF-000056) never chooses "
        "an ε: it squeezes liminf f "
        "and limsup f between the two "
        "outer limits, spending "
        "completeness for their "
        "existence. Different "
        "machinery, same corridor. "
        "(No independent re-run of "
        "MATHNET's own Lean check "
        "exists yet — backlog "
        "MN-BL-11.)",
        [anc_con("c-limit",
                 "Limits & convergence",
                 "The ε–N definition of "
                 "convergence is the whole "
                 "proof: both hypotheses "
                 "are unpacked at one ε."),
         anc_text("The later threshold",
                  "N = max(N₁, N₂): past "
                  "N, f is pinned within "
                  "ε of L."),
         anc_thm("MN-THM-000030",
                 "Theorem — Squeeze Theorem",
                 "The conclusion: the "
                 "trapped sequence "
                 "converges to L.")],
        [{"when": "c. 250 BCE",
          "title": "Geometric squeezing",
          "desc": "'It was first used "
                  "geometrically by the "
                  "mathematicians "
                  "Archimedes and Eudoxus "
                  "in an effort to compute "
                  "π' (MN-SRC-000074) — "
                  "bounds from inscribed "
                  "and circumscribed "
                  "polygons."},
         {"when": "unknown",
          "title": "Modern formulation",
          "desc": "'formulated in "
                  "modern terms by Carl "
                  "Friedrich Gauss' "
                  "(MN-SRC-000074); the "
                  "ε–N proof is the "
                  "standard modern form. "
                  "First use unknown."}],
        "Cycle 23: admitted with the "
        "Squeeze Theorem "
        "(MN-THM-000030) as the main "
        "proof."),
    prf("MN-PRF-000056", "MN-THM-000030",
        "The liminf/limsup squeeze",
        "independent_route",
        ["<strong>Liminf and limsup exist.</strong> "
         "g and h converge, hence are "
         "bounded; f is trapped between "
         "them, hence bounded. For a "
         "bounded sequence the tail "
         "suprema and infima exist by "
         "completeness, so liminf f and "
         "limsup f are real numbers with "
         "liminf f ≤ limsup f.",
         "<strong>Order passes to liminf/limsup.</strong> "
         "From gₙ ≤ fₙ ≤ hₙ, tail suprema "
         "and infima preserve the "
         "inequalities, giving lim g ≤ "
         "liminf f ≤ limsup f ≤ lim h.",
         "<strong>The corridor closes.</strong> "
         "Both outer limits equal L, so "
         "L ≤ liminf f ≤ limsup f ≤ L; "
         "hence liminf f = limsup f = L, "
         "which is convergence: f → L. "
         "∎"],
        "Assuming liminf/limsup exist "
        "for free: for an unbounded "
        "sequence they need not be "
        "real — boundedness (from the "
        "trapping) plus completeness "
        "is what licenses them. Also "
        "circularity: defining limsup "
        "via convergent subsequences "
        "would smuggle in "
        "Bolzano–Weierstrass; the "
        "tail-sup/inf definition used "
        "here spends completeness "
        "only.",
        "liminf/limsup comparison "
        "(order preservation)",
        "unknown",
        "Wikipedia's first proof: "
        "'taking the limit inferior "
        "and superior: L=lim g ≤ "
        "lim inf f ≤ lim sup f ≤ "
        "lim h=L, so all the "
        "inequalities are indeed "
        "equalities, and the thesis "
        "immediately follows' "
        "(MN-SRC-000074). No single "
        "author is claimed.",
        "unknown",
        ["MN-SRC-000074"],
        ["https://en.wikipedia.org/wiki/Squeeze_theorem"],
        None, None, "",
        "MN-SRC-000074",
        "Wikipedia: 'According to "
        "the above hypotheses we "
        "have, taking the limit "
        "inferior and superior: "
        "L=limx→ag(x)≤lim "
        "infx→af(x)≤lim "
        "supx→af(x)≤limx→ah(x)=L, "
        "so all the inequalities "
        "are indeed equalities, "
        "and the thesis "
        "immediately follows.'",
        "No formalisation is "
        "claimed for this route. "
        "The theorem's "
        "formalisation "
        "(MN-FML-000037) follows "
        "Mathlib's neighbourhood "
        "(Icc) proof, closer in "
        "spirit to the ε–N main "
        "route.",
        "MN-PRF-000055",
        "The main proof "
        "(MN-PRF-000055) works "
        "directly from the ε–N "
        "definition with no "
        "completeness spend; this "
        "route spends completeness "
        "to obtain liminf/limsup "
        "and never names an ε.",
        [anc_thm("MN-THM-000024",
                 "Completeness of the "
                 "Real Numbers",
                 "Tail suprema/infima "
                 "of the bounded "
                 "sequence f exist, so "
                 "liminf f and limsup "
                 "f are real."),
         anc_con("c-limit",
                 "Limits & convergence",
                 "liminf f = limsup f "
                 "= L is convergence "
                 "in liminf/limsup "
                 "language."),
         anc_text("Order preservation",
                  "gₙ ≤ fₙ ≤ hₙ passes "
                  "to tail suprema and "
                  "infima, hence to "
                  "liminf/limsup."),
         anc_thm("MN-THM-000030",
                 "Theorem — Squeeze "
                 "Theorem",
                 "The conclusion: "
                 "liminf and limsup "
                 "coincide at L.")],
        [{"when": "unknown",
          "title": "The liminf/limsup "
                   "proof",
          "desc": "Standard "
                  "alternative proof "
                  "(MN-SRC-000074, "
                  "citing Sohrab, "
                  "Basic Real "
                  "Analysis, p. 104 "
                  "for the statement). "
                  "Date of first use "
                  "unknown."}],
        "Cycle 23: admitted with "
        "the Squeeze Theorem "
        "(MN-THM-000030) as an "
        "independent route."),
    prf("MN-PRF-000057", "MN-THM-000031",
        "The maximising-sequence proof — the main proof",
        "main",
        ["<strong>Boundedness by contradiction.</strong> "
         "Suppose f is unbounded above "
         "on [a, b]. Choose xₙ ∈ "
         "[a, b] with f(xₙ) > n. By "
         "Bolzano–Weierstrass a "
         "subsequence xₙₖ → c ∈ "
         "[a, b]; continuity gives "
         "f(xₙₖ) → f(c), finite, "
         "contradicting f(xₙₖ) > "
         "nₖ. Hence f is bounded "
         "above; the same argument "
         "for −f bounds f below.",
         "<strong>Supremum.</strong> "
         "M = sup f([a, b]) exists "
         "by completeness, f([a, b]) "
         "being non-empty and "
         "bounded. M − 1/n is not "
         "an upper bound, so choose "
         "dₙ ∈ [a, b] with "
         "M − 1/n < f(dₙ) ≤ M; "
         "then f(dₙ) → M.",
         "<strong>Land the sequence.</strong> "
         "Bolzano–Weierstrass gives "
         "dₙₖ → d with d ∈ [a, b] "
         "([a, b] is closed). "
         "Continuity gives "
         "f(dₙₖ) → f(d); but "
         "f(dₙₖ) → M, so f(d) = "
         "M: the maximum is "
         "attained.",
         "<strong>Minimum.</strong> "
         "Apply the same argument "
         "to −f: f attains its "
         "minimum. ∎"],
        "Taking M = sup f([a, b]) "
        "before boundedness is "
        "proved (the supremum of "
        "an unbounded set is not a "
        "real number); forgetting "
        "closedness when landing "
        "the subsequence (on "
        "(0, 1] the limit point "
        "can be 0, outside the "
        "domain); and confusing "
        "attainment with "
        "boundedness — EVT is "
        "the stronger statement.",
        "boundedness + supremum + "
        "Bolzano–Weierstrass "
        "maximising sequence",
        ["MN-CON-000016"],
        "Bolzano's 1830s proof "
        "'consisted of showing "
        "that a continuous "
        "function on a closed "
        "interval was bounded, "
        "and then showing that "
        "the function attained a "
        "maximum and a minimum "
        "value. Both proofs "
        "involved what is known "
        "today as the "
        "Bolzano–Weierstrass "
        "theorem' "
        "(MN-SRC-000076) — "
        "exactly this route's "
        "shape.",
        "1830s",
        ["MN-SRC-000076",
         "MN-SRC-000078"],
        ["https://en.wikipedia.org/wiki/Extreme_value_theorem",
         "https://www.math.umb.edu/~aleising/M140_2014_Fall/ExtremeValueTheorem_Proof.pdf"],
        "MN-FML-000039", "MN-VRF-000040",
        "IsCompact.exists_isMaxOn "
        "(Mathlib/Topology/Order/"
        "Compact.lean:273) with "
        "IsCompact.exists_isMinOn "
        "(:255)",
        "MN-SRC-000076",
        "Wikipedia: 'By the "
        "boundedness theorem, f "
        "is bounded from above, "
        "hence, by the "
        "Dedekind-completeness "
        "of the real numbers, "
        "the least upper bound "
        "(supremum) M of f "
        "exists … M − 1/n < "
        "f(dn) … The "
        "Bolzano–Weierstrass "
        "theorem tells us that "
        "there exists a "
        "subsequence {dnk}, "
        "which converges to "
        "some d … so M = "
        "f(d)'. UMass Boston "
        "outline: '1. "
        "Bolzano-Weierstrass … "
        "3. There is a least "
        "upper bound … 4. The "
        "function … actually "
        "attains its maximum' "
        "(MN-SRC-000078).",
        "Formalised in Mathlib "
        "as "
        "IsCompact.exists_isMaxOn "
        "(Mathlib/Topology/"
        "Order/Compact.lean:273) "
        "and "
        "IsCompact.exists_isMinOn "
        "(:255), applied at "
        "isCompact_Icc in one "
        "conjunction example. "
        "Mathlib's own proof is "
        "the compact-image "
        "route (MN-PRF-000058), "
        "not this sequence "
        "route; the "
        "formalisation verifies "
        "the statement, and "
        "the route difference "
        "is recorded. PLANNED "
        "local MATHNET replay "
        "(WS-B pipeline, Cycle "
        "23); MN-VRF-000040 is "
        "the planned mint and "
        "staging is blocked "
        "until it exists.",
        "MN-PRF-000058",
        "The compact-image "
        "route (MN-PRF-000058) "
        "never builds a "
        "sequence: compactness "
        "of f([a, b]) plus "
        "closedness puts the "
        "supremum inside the "
        "image directly. "
        "Sequential versus "
        "topological attainment. "
        "(No independent "
        "re-run of MATHNET's "
        "own Lean check exists "
        "yet — backlog "
        "MN-BL-11.)",
        [anc_thm("MN-THM-000026",
                 "Bolzano–Weierstrass "
                 "Theorem",
                 "Subsequence "
                 "convergence, spent "
                 "for boundedness and "
                 "for the maximising "
                 "sequence."),
         anc_thm("MN-THM-000024",
                 "Completeness of "
                 "the Real Numbers",
                 "M = sup f([a, b]) "
                 "exists once "
                 "boundedness is "
                 "proved."),
         anc_con("c-cont",
                 "Continuity & "
                 "completeness",
                 "Continuity "
                 "converts dₙₖ → d "
                 "into f(dₙₖ) → "
                 "f(d)."),
         anc_thm("MN-THM-000031",
                 "Theorem — Extreme "
                 "Value Theorem",
                 "The conclusion: "
                 "max and min are "
                 "attained on "
                 "[a, b].")],
        [{"when": "1830s",
          "title": "Bolzano's "
                   "Function Theory",
          "desc": "'originally "
                  "proven by "
                  "Bernard Bolzano "
                  "in the 1830s in "
                  "a work Function "
                  "Theory but the "
                  "work remained "
                  "unpublished "
                  "until 1930' "
                  "(MN-SRC-000076)."},
         {"when": "1860",
          "title": "Weierstrass's "
                   "formulation",
          "desc": "'In a "
                  "formulation due "
                  "to Karl "
                  "Weierstrass, "
                  "this theorem "
                  "states that a "
                  "continuous "
                  "function from a "
                  "non-empty "
                  "compact space "
                  "to a subset of "
                  "the real numbers "
                  "attains a "
                  "maximum and a "
                  "minimum' "
                  "(MN-SRC-000076)."}],
        "Cycle 23: admitted "
        "with the Extreme "
        "Value Theorem "
        "(MN-THM-000031) as "
        "the main proof."),
    prf("MN-PRF-000058", "MN-THM-000031",
        "The compact-image proof (Heine–Borel)",
        "independent_route",
        ["<strong>[a, b] is compact.</strong> "
         "A closed and bounded "
         "subset of ℝ is compact "
         "(Heine–Borel): every "
         "open cover has a finite "
         "subcover, equivalently "
         "every sequence has a "
         "convergent subsequence "
         "with limit in the set.",
         "<strong>The image is compact.</strong> "
         "Continuous images of "
         "compact sets are "
         "compact, so f([a, b]) "
         "is a compact subset "
         "of ℝ — hence closed "
         "and bounded.",
         "<strong>The supremum is attained.</strong> "
         "M = sup f([a, b]) "
         "exists by "
         "completeness. M is a "
         "limit of values "
         "f(xₙ), so M lies in "
         "the closure of "
         "f([a, b]); closedness "
         "gives M ∈ f([a, b]), "
         "i.e. M = f(c) for "
         "some c ∈ [a, b]. The "
         "infimum is attained "
         "likewise. ∎"],
        "Treating compactness "
        "of [a, b] as free: "
        "Heine–Borel for ℝ "
        "rests on completeness "
        "(it is one of the "
        "equivalent forms of "
        "completeness), so this "
        "route spends "
        "completeness too — "
        "in the compactness "
        "step rather than "
        "only at the supremum. "
        "Also: continuous "
        "image compact needs "
        "continuity on the "
        "whole compact set, "
        "endpoints included.",
        "compact image "
        "(Heine–Borel) + "
        "closedness attains "
        "the supremum",
        ["MN-CON-000026"],
        "Weierstrass's 1860 "
        "compact-space "
        "formulation "
        "(MN-SRC-000076); "
        "the image-compactness "
        "argument is "
        "Wikipedia's "
        "generalisation "
        "section and is "
        "Mathlib's proof "
        "route "
        "(IsCompact.image_of_continuousOn "
        "feeding "
        "exists_isLeast).",
        "1860",
        ["MN-SRC-000076"],
        ["https://en.wikipedia.org/wiki/Extreme_value_theorem"],
        None, None, "",
        "MN-SRC-000076",
        "Wikipedia: 'continuous "
        "functions can be "
        "shown to preserve "
        "compactness … if K "
        "⊂ V is compact, "
        "then f(K) ⊂ W is "
        "also compact … "
        "f(K) is closed and "
        "bounded … f attains "
        "its supremum and "
        "infimum on any "
        "(nonempty) compact "
        "set K'.",
        "No separate "
        "formalisation is "
        "claimed for this "
        "route; it is, "
        "however, Mathlib's "
        "own route behind "
        "MN-FML-000039/40 "
        "(exists_isMinOn "
        "via "
        "hs.image_of_continuousOn "
        "and exists_isLeast), "
        "recorded in the FML "
        "notes.",
        "MN-PRF-000057",
        "The main proof "
        "(MN-PRF-000057) is "
        "sequential "
        "(Bolzano–Weierstrass "
        "twice); this route "
        "is topological "
        "(compact image, "
        "closedness). Both "
        "spend completeness, "
        "at different points.",
        [anc_thm("MN-THM-000024",
                 "Completeness "
                 "of the Real "
                 "Numbers",
                 "Heine–Borel "
                 "compactness "
                 "of [a, b] and "
                 "existence of "
                 "sup f([a, b]) "
                 "both rest on "
                 "completeness."),
         anc_con("c-cont",
                 "Continuity & "
                 "completeness",
                 "Continuity "
                 "is what "
                 "preserves "
                 "compactness "
                 "under f."),
         anc_text("Compact "
                  "image",
                  "f([a, b]) "
                  "compact ⇒ "
                  "closed and "
                  "bounded ⇒ "
                  "supremum "
                  "belongs to "
                  "the image."),
         anc_thm("MN-THM-000031",
                 "Theorem — "
                 "Extreme Value "
                 "Theorem",
                 "The "
                 "conclusion: "
                 "max and min "
                 "are attained "
                 "on [a, b].")],
        [{"when": "1860",
          "title": "Weierstrass's "
                   "compact "
                   "formulation",
          "desc": "The "
                  "compact-space "
                  "statement of "
                  "EVT is due "
                  "to Weierstrass "
                  "(MN-SRC-000076); "
                  "the "
                  "image-compactness "
                  "proof is its "
                  "standard "
                  "modern form."}],
        "Cycle 23: admitted "
        "with the Extreme "
        "Value Theorem "
        "(MN-THM-000031) as "
        "an independent "
        "route."),
]

# ---------------------------------------------------------------- formal proofs
MATHLIB_VERSION = "v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)"
FML_AUTHOR_NOTE = (
    "Formalisation written by a Muse AI subagent (Banzai) as an "
    "application of the named Mathlib declaration — translation of "
    "an existing result, not a discovery. PRE-PIPELINE PLACEHOLDER: "
    "axioms_used is [] only because WS-B has not yet run the Cycle "
    "23 pipeline for this bundle; it is NOT an observed zero-axiom "
    "claim. WS-B must replace it with the observed axiom list from "
    "the pipeline PASS run and mint the planned VRF before staging. "
    "The lean_source text was type-checked in scratch "
    "(cycle23-work/ws-a/lean-examples-scratch.lean) against the "
    "pinned Mathlib v4.36.0 cache on 2026-12-06; the staged "
    "VerifyClassics.lean pipeline run is still pending.")


def fml(fid, proof_id, lean_source, declaration, file, line,
        line_note, vrf, reason):
    return {
        "id": fid, "proof_id": proof_id,
        "lean_source": lean_source,
        "mathlib_declaration": declaration,
        "mathlib_file": file, "mathlib_line": line,
        "mathlib_line_note": line_note,
        "lean_version": "4.36.0",
        "mathlib_version": MATHLIB_VERSION,
        "dependencies": ["Mathlib " + MATHLIB_VERSION],
        "verification_logs": [vrf],
        "verification_status": "verified",
        "axioms_used": [],
        "author": [AGT], "author_note": FML_AUTHOR_NOTE,
        "date": DATE, "status": "FORMALLY VERIFIED",
        "revision_history": rh(reason)}


EVT_LEAN_SOURCE = (
    "example {f : ℝ → ℝ} {a b : ℝ} (hab : a ≤ b) "
    "(hf : ContinuousOn f (Set.Icc a b)) :\n"
    "    (∃ x ∈ Set.Icc a b, IsMaxOn f (Set.Icc a b) x) ∧\n"
    "    (∃ x ∈ Set.Icc a b, IsMinOn f (Set.Icc a b) x) :=\n"
    "  ⟨isCompact_Icc.exists_isMaxOn (Set.nonempty_Icc.2 hab) hf,\n"
    "   isCompact_Icc.exists_isMinOn (Set.nonempty_Icc.2 hab) hf⟩")

FORMAL_PROOFS = [
    fml("MN-FML-000031", "MN-PRF-000049",
        "example {p : ℕ} (hp : Nat.Prime p) : Irrational (√p) := "
        "hp.irrational_sqrt",
        "Nat.Prime.irrational_sqrt",
        "Mathlib/NumberTheory/Real/Irrational.lean", 135,
        "Statement at line 135: theorem Nat.Prime.irrational_sqrt "
        "{p : ℕ} (hp : Nat.Prime p) : Irrational (√p) := "
        "irrational_sqrt_natCast_iff.mpr hp.not_isSquare. In the "
        "example, √p elaborates as Real.sqrt (p : ℝ) (the natural "
        "p cast to ℝ), matching the theorem's formal statement. "
        "Mathlib's proof is the IsSquare face of the parity fact: "
        "a prime is not a square (hp.not_isSquare), and a natural "
        "with irrational square root is exactly a non-square "
        "(MN-FML-000032). Line 139 is irrational_sqrt_two, not "
        "this declaration.",
        "MN-VRF-000032",
        "Cycle 23: admitted with the Irrationality of √p "
        "(MN-THM-000027) — primary formalisation, exact "
        "application of Nat.Prime.irrational_sqrt."),
    fml("MN-FML-000032", "MN-PRF-000049",
        "example {n : ℕ} (hn : ¬IsSquare n) : Irrational (√n) := "
        "irrational_sqrt_natCast_iff.mpr hn",
        "irrational_sqrt_natCast_iff",
        "Mathlib/NumberTheory/Real/Irrational.lean", 127,
        "Companion declaration in the same formalisation. "
        "Statement at line 127: theorem "
        "irrational_sqrt_natCast_iff : Irrational (√n) ↔ "
        "¬IsSquare n. The example is the reverse direction: any "
        "non-square natural has irrational square root. The "
        "prime case (MN-FML-000031) follows because a prime is "
        "not a square; the iff is the exact boundary of the "
        "valuation-parity phenomenon (√n is rational precisely "
        "when every prime valuation of n is even).",
        "MN-VRF-000033",
        "Cycle 23: admitted with the Irrationality of √p "
        "(MN-THM-000027) — companion IsSquare characterisation."),
    fml("MN-FML-000033", "MN-PRF-000051",
        "example {f f' : ℝ → ℝ} {a b : ℝ} (hab : a < b) "
        "(hfc : ContinuousOn f (Set.Icc a b))\n"
        "    (hfI : f a = f b) (hff' : ∀ x ∈ Set.Ioo a b, "
        "HasDerivAt f (f' x) x) :\n"
        "    ∃ c ∈ Set.Ioo a b, f' c = 0 :=\n"
        "  exists_hasDerivAt_eq_zero hab hfc hfI hff'",
        "exists_hasDerivAt_eq_zero",
        "Mathlib/Analysis/Calculus/LocalExtr/Rolle.lean", 54,
        "Statement at line 54: theorem exists_hasDerivAt_eq_zero "
        "(hab : a < b) (hfc : ContinuousOn f (Icc a b)) "
        "(hfI : f a = f b) (hff' : ∀ x ∈ Ioo a b, HasDerivAt f "
        "(f' x) x) : ∃ c ∈ Ioo a b, f' c = 0. This is the "
        "classical-matching primary formalisation: the "
        "HasDerivAt hypothesis is exactly differentiability on "
        "(a, b) with derivative f'. Mathlib proves it via "
        "exists_isLocalExtr_Ioo; that lemma's proof spends "
        "isCompact_Icc.exists_isMinOn / exists_isMaxOn — the "
        "Extreme Value Theorem step of the recorded main route "
        "(MN-PRF-000051).",
        "MN-VRF-000034",
        "Cycle 23: admitted with Rolle's Theorem "
        "(MN-THM-000028) — primary HasDerivAt formalisation."),
    fml("MN-FML-000034", "MN-PRF-000051",
        "example {f : ℝ → ℝ} {a b : ℝ} (hab : a < b) "
        "(hfc : ContinuousOn f (Set.Icc a b))\n"
        "    (hfI : f a = f b) : ∃ c ∈ Set.Ioo a b, deriv f c = 0 "
        ":=\n"
        "  exists_deriv_eq_zero hab hfc hfI",
        "exists_deriv_eq_zero",
        "Mathlib/Analysis/Calculus/LocalExtr/Rolle.lean", 61,
        "Companion declaration in the same formalisation. "
        "Statement at line 61: theorem exists_deriv_eq_zero "
        "(hab : a < b) (hfc : ContinuousOn f (Icc a b)) "
        "(hfI : f a = f b) : ∃ c ∈ Ioo a b, deriv f c = 0. "
        "HONESTY NOTE: this deriv version does NOT assume "
        "differentiability on (a, b). Mathlib's deriv is "
        "defined to be 0 at points where f is not "
        "differentiable (a junk value), so in the "
        "non-differentiable edge case the conclusion can hold "
        "by convention rather than by a genuine stationary "
        "point. It is therefore weaker/different from the "
        "classical statement and is recorded as companion "
        "only; MN-FML-000033 is the classical-matching "
        "primary.",
        "MN-VRF-000035",
        "Cycle 23: admitted with Rolle's Theorem "
        "(MN-THM-000028) — companion deriv version (junk-value "
        "nuance recorded)."),
    fml("MN-FML-000035", "MN-PRF-000053",
        "example {f f' : ℝ → ℝ} {a b : ℝ} (hab : a < b) "
        "(hfc : ContinuousOn f (Set.Icc a b))\n"
        "    (hff' : ∀ x ∈ Set.Ioo a b, HasDerivAt f (f' x) x) :\n"
        "    ∃ c ∈ Set.Ioo a b, f' c = (f b - f a) / (b - a) :=\n"
        "  exists_hasDerivAt_eq_slope f f' hab hfc hff'",
        "exists_hasDerivAt_eq_slope",
        "Mathlib/Analysis/Calculus/Deriv/MeanValue.lean", 124,
        "Statement at line 124: theorem "
        "exists_hasDerivAt_eq_slope (hab : a < b) "
        "(hfc : ContinuousOn f (Icc a b)) (hff' : ∀ x ∈ Ioo a "
        "b, HasDerivAt f (f' x) x) : ∃ c ∈ Ioo a b, f' c = "
        "(f b - f a) / (b - a), with f and f' explicit in the "
        "application. This HasDerivAt version matches the "
        "classical hypotheses exactly and is the primary "
        "formalisation. Mathlib derives it from Cauchy's "
        "ratio form, proved via exists_hasDerivAt_eq_zero' "
        "(Rolle) — the same reduction as the recorded main "
        "route (MN-PRF-000053). Correct file path is "
        "Analysis/Calculus/Deriv/MeanValue.lean.",
        "MN-VRF-000036",
        "Cycle 23: admitted with the Mean Value Theorem "
        "(MN-THM-000029) — primary HasDerivAt formalisation."),
    fml("MN-FML-000036", "MN-PRF-000053",
        "example {f : ℝ → ℝ} {a b : ℝ} (hab : a < b) "
        "(hfc : ContinuousOn f (Set.Icc a b))\n"
        "    (hfd : DifferentiableOn ℝ f (Set.Ioo a b)) :\n"
        "    ∃ c ∈ Set.Ioo a b, deriv f c = (f b - f a) / "
        "(b - a) :=\n"
        "  exists_deriv_eq_slope f hab hfc hfd",
        "exists_deriv_eq_slope",
        "Mathlib/Analysis/Calculus/Deriv/MeanValue.lean", 154,
        "Companion declaration in the same formalisation. "
        "Statement at line 154: theorem exists_deriv_eq_slope "
        "(hab : a < b) (hfc : ContinuousOn f (Icc a b)) "
        "(hfd : DifferentiableOn ℝ f (Ioo a b)) : ∃ c ∈ Ioo a "
        "b, deriv f c = (f b - f a) / (b - a). Unlike Rolle's "
        "deriv companion (MN-FML-000034), this deriv version "
        "still assumes DifferentiableOn on (a, b), so deriv f "
        "c is the genuine derivative at the conclusion point; "
        "it is companion because the primary records the "
        "classical f' (HasDerivAt) formulation.",
        "MN-VRF-000037",
        "Cycle 23: admitted with the Mean Value Theorem "
        "(MN-THM-000029) — companion deriv version."),
    fml("MN-FML-000037", "MN-PRF-000055",
        "example {f g h : ℕ → ℝ} {L : ℝ} (hg : Filter.Tendsto g "
        "Filter.atTop (nhds L))\n"
        "    (hh : Filter.Tendsto h Filter.atTop (nhds L)) "
        "(hgf : ∀ n, g n ≤ f n)\n"
        "    (hfh : ∀ n, f n ≤ h n) :\n"
        "    Filter.Tendsto f Filter.atTop (nhds L) :=\n"
        "  tendsto_of_tendsto_of_tendsto_of_le_of_le hg hh hgf hfh",
        "tendsto_of_tendsto_of_tendsto_of_le_of_le",
        "Mathlib/Topology/Order/Basic.lean", 231,
        "Statement at line 231: theorem "
        "tendsto_of_tendsto_of_tendsto_of_le_of_le "
        "(hg : Tendsto g b (𝓝 a)) (hh : Tendsto h b (𝓝 a)) "
        "(hgf : g ≤ f) (hfh : f ≤ h) : Tendsto f b (𝓝 a), "
        "alias Filter.Tendsto.squeeze (line 238). Argument "
        "order is hg hh hgf hfh, lower bound g ≤ f before "
        "upper bound f ≤ h. The recorded example is the "
        "sequence instance (b = atTop on ℕ): the everywhere "
        "inequalities ∀ n, g n ≤ f n elaborate against g ≤ f "
        "by the Pi order. Mathlib's statement is "
        "filter-general — it also covers function limits; "
        "the theorem record states both forms. Correct file "
        "is Topology/Order/Basic.lean, not "
        "Order/Filter/Tendsto.lean.",
        "MN-VRF-000038",
        "Cycle 23: admitted with the Squeeze Theorem "
        "(MN-THM-000030) — primary everywhere-inequalities "
        "formalisation."),
    fml("MN-FML-000038", "MN-PRF-000055",
        "example {f g h : ℕ → ℝ} {L : ℝ} (hg : Filter.Tendsto g "
        "Filter.atTop (nhds L))\n"
        "    (hh : Filter.Tendsto h Filter.atTop (nhds L)) "
        "(hgf : ∀ᶠ n in Filter.atTop, g n ≤ f n)\n"
        "    (hfh : ∀ᶠ n in Filter.atTop, f n ≤ h n) :\n"
        "    Filter.Tendsto f Filter.atTop (nhds L) :=\n"
        "  tendsto_of_tendsto_of_tendsto_of_le_of_le' hg hh hgf "
        "hfh",
        "tendsto_of_tendsto_of_tendsto_of_le_of_le'",
        "Mathlib/Topology/Order/Basic.lean", 220,
        "Companion declaration in the same formalisation. "
        "Statement at line 220: theorem "
        "tendsto_of_tendsto_of_tendsto_of_le_of_le' with "
        "eventually inequalities (∀ᶠ x in b, g x ≤ f x) and "
        "(∀ᶠ x in b, f x ≤ h x), alias Filter.Tendsto.squeeze' "
        "(line 226). The example is the sequence instance: "
        "the trapping inequalities need hold only eventually "
        "(for all large n), which is the form most "
        "applications use. The everywhere version "
        "(MN-FML-000037) is its special case.",
        "MN-VRF-000039",
        "Cycle 23: admitted with the Squeeze Theorem "
        "(MN-THM-000030) — companion eventually-inequalities "
        "formalisation."),
    fml("MN-FML-000039", "MN-PRF-000057", EVT_LEAN_SOURCE,
        "IsCompact.exists_isMaxOn",
        "Mathlib/Topology/Order/Compact.lean", 273,
        "Statement at line 273: theorem "
        "IsCompact.exists_isMaxOn (hs : IsCompact s) "
        "(ne_s : s.Nonempty) (hf : ContinuousOn f s) : "
        "∃ x ∈ s, IsMaxOn f s x. The recorded example proves "
        "the full EVT conjunction (maximum ∧ minimum) for f "
        "on Set.Icc a b at once, via isCompact_Icc and "
        "Set.nonempty_Icc.2 hab; this record carries the "
        "conjunction so the derived Level 4 shows the whole "
        "statement, and MN-PRF-000057 points here. "
        "Mathlib's proof route is compact-image "
        "(exists_isMaxOn is derived from exists_isMinOn on "
        "the order dual; exists_isMinOn spends "
        "IsCompact.image_of_continuousOn) — the recorded "
        "independent route MN-PRF-000058, not the sequential "
        "main route; the difference is recorded honestly.",
        "MN-VRF-000040",
        "Cycle 23: admitted with the Extreme Value Theorem "
        "(MN-THM-000031) — maximum half, conjunction example."),
    fml("MN-FML-000040", "MN-PRF-000057", EVT_LEAN_SOURCE,
        "IsCompact.exists_isMinOn",
        "Mathlib/Topology/Order/Compact.lean", 255,
        "Companion declaration in the same formalisation. "
        "Statement at line 255: theorem "
        "IsCompact.exists_isMinOn (hs : IsCompact s) "
        "(ne_s : s.Nonempty) (hf : ContinuousOn f s) : "
        "∃ x ∈ s, IsMinOn f s x. Same conjunction "
        "lean_source as MN-FML-000039 (Cycle 22 companion "
        "pattern): the example proves maximum and minimum "
        "together on Set.Icc a b. In Mathlib this minimum "
        "declaration is the primitive one — the maximum "
        "version is proved from it by order duality.",
        "MN-VRF-000041",
        "Cycle 23: admitted with the Extreme Value Theorem "
        "(MN-THM-000031) — minimum half, companion in the "
        "same conjunction example."),
]

# ---------------------------------------------------------------- dependencies
def dep(did, from_id, to_id, to_kind, relationship, source, notes,
        reason):
    return {"id": did, "from_id": from_id,
            "from_kind": "theorem", "to_id": to_id,
            "to_kind": to_kind, "relationship": relationship,
            "date_established": "unknown", "author": "unknown",
            "source": source, "confidence": "traced",
            "notes": notes, "revision_history": rh(reason)}


DEPENDENCIES = [
    dep("MN-DEP-000053", "MN-THM-000027", "MN-THM-000005",
        "theorem", "proves_using", "MN-SRC-000069",
        "Main route MN-PRF-000049 spends FTA uniqueness: "
        "v_p(a²) = 2·v_p(a) is even and v_p(p·b²) = 1 + "
        "2·v_p(b) is odd, and only unique factorisation makes "
        "the two counts comparable. ChiliMath names the FTA "
        "as 'central to the proof of this theorem'.",
        "Cycle 23: Irrationality of √p proved using FTA "
        "(valuation parity)."),
    dep("MN-DEP-000054", "MN-THM-000027", "MN-THM-000002",
        "theorem", "generalises", "MN-SRC-000069",
        "√p irrationality generalises √2 irrationality: "
        "MN-THM-000002 is the case p = 2 of the same "
        "valuation argument (its MN-PRF-000006 already "
        "counts the factor 2). Per T13f semantics the "
        "generalises edge puts MN-THM-000002 in √p's "
        "prerequisites and MN-THM-000027 in √2's dependents; "
        "√2's recorded proofs are unchanged.",
        "Cycle 23: Irrationality of √p generalises √2."),
    dep("MN-DEP-000055", "MN-THM-000027", "MN-THM-000006",
        "theorem", "proves_using", "MN-SRC-000079",
        "Independent route MN-PRF-000050 spends Euclid's "
        "lemma twice: p | a² ⇒ p | a and then p | b² ⇒ p | b. "
        "Mizar IRRAT_1 Th1: 'p divides m^2 … then p divides "
        "m'; Khan Academy: 'a squared is a multiple of p … a "
        "is a multiple of p … b is a multiple of p'.",
        "Cycle 23: Irrationality of √p descent proved using "
        "Euclid's lemma."),
    dep("MN-DEP-000056", "MN-THM-000027", "MN-THM-000022",
        "theorem", "proves_using", "MN-SRC-000079",
        "Independent route MN-PRF-000050 spends well-ordering: "
        "the set of denominators of representations of √p "
        "has a least element, and the descent contradicts "
        "its minimality. Mizar IRRAT_1 A5 chooses n with "
        "'n<=n1' for every competing denominator and closes "
        "with 'p*n1>1*n1 hence contradiction by A5'.",
        "Cycle 23: Irrationality of √p descent proved using "
        "well-ordering."),
    dep("MN-DEP-000057", "MN-THM-000027", "c-prime", "concept",
        "depends_on", "MN-SRC-000069",
        "THEOREM-TO-CONCEPT EDGE. The hypothesis is primality "
        "itself: 'a prime number is a positive integer "
        "greater than 1 that has exactly two positive "
        "divisors, 1 and itself' (MN-SRC-000069). Primality "
        "is what makes v_p(p) = 1 odd and Euclid's lemma "
        "applicable.",
        "Cycle 23: Irrationality of √p depends on the prime "
        "definition."),
    dep("MN-DEP-000058", "MN-THM-000027", "c-div", "concept",
        "uses_definition", "MN-SRC-000070",
        "THEOREM-TO-CONCEPT EDGE. Both routes are "
        "divisibility arguments: a² = p·b², 'a squared is a "
        "multiple of p', p | a and p | b (MN-SRC-000070); "
        "the valuation v_p is divisibility counted with "
        "multiplicity.",
        "Cycle 23: Irrationality of √p uses divisibility."),
    dep("MN-DEP-000059", "MN-THM-000027", "c-contra", "concept",
        "proves_using", "MN-SRC-000069",
        "THEOREM-TO-CONCEPT EDGE. Both recorded routes are "
        "proofs by contradiction: assume √p = a/b and derive "
        "an even/odd clash (main) or a smaller denominator "
        "(independent). ChiliMath: 'This is a contradiction "
        "… Hence, √p is irrational.'",
        "Cycle 23: Irrationality of √p proved by "
        "contradiction."),
    dep("MN-DEP-000060", "MN-THM-000028", "MN-THM-000031",
        "theorem", "proves_using", "MN-SRC-000072",
        "Main route MN-PRF-000051 spends EVT for attainment: "
        "'by the extreme value theorem, it has an absolute "
        "maximum … the absolute maximum must occur at an "
        "interior point c∈(a,b)' (OpenStax §4.4, Case 2). "
        "Mathlib's exists_isLocalExtr_Ioo spends the same "
        "compactness attainment (isCompact_Icc.exists_isMaxOn "
        "/ exists_isMinOn).",
        "Cycle 23: Rolle proved using the Extreme Value "
        "Theorem."),
    dep("MN-DEP-000061", "MN-THM-000028", "MN-THM-000026",
        "theorem", "proves_using", "MN-SRC-000076",
        "Independent route MN-PRF-000052 spends "
        "Bolzano–Weierstrass twice: boundedness by "
        "contradiction (subsequence of xₙ with f(xₙ) > n) "
        "and landing the maximising sequence. Source proof "
        "steps: 'Find a sequence so that its image converges "
        "to the supremum … Show that there exists a "
        "subsequence that converges to a point in the "
        "domain' (MN-SRC-000076).",
        "Cycle 23: Rolle sequence route proved using "
        "Bolzano–Weierstrass."),
    dep("MN-DEP-000062", "MN-THM-000028", "MN-THM-000024",
        "theorem", "proves_using", "MN-SRC-000076",
        "Independent route MN-PRF-000052 spends completeness: "
        "M = sup f([a, b]) and m = inf f([a, b]) exist once "
        "boundedness is proved — 'by the "
        "Dedekind-completeness of the real numbers, the least "
        "upper bound (supremum) M of f exists' "
        "(MN-SRC-000076). Rolle also fails over ℚ without "
        "completeness (MN-SRC-000071).",
        "Cycle 23: Rolle sequence route proved using "
        "completeness."),
    dep("MN-DEP-000063", "MN-THM-000028", "c-cont", "concept",
        "depends_on", "MN-SRC-000072",
        "THEOREM-TO-CONCEPT EDGE. Continuity on the closed "
        "interval [a, b] is a stated hypothesis of Rolle's "
        "theorem (OpenStax Theorem 4.4) and is what EVT and "
        "the Fermat step both spend; differentiability is "
        "recorded in the theorem's definitions (HasDerivAt), "
        "continuity in this concept.",
        "Cycle 23: Rolle depends on continuity."),
    dep("MN-DEP-000064", "MN-THM-000029", "MN-THM-000028",
        "theorem", "proves_using", "MN-SRC-000073",
        "Main route MN-PRF-000053 is a reduction to Rolle: "
        "'Define g(x)=f(x)-rx … By Rolle's theorem … "
        "g'(c)=0 … f'(c)=r' (MN-SRC-000073); OpenStax: 'The "
        "proof follows from Rolle's theorem by introducing "
        "an appropriate function that satisfies the criteria "
        "of Rolle's theorem'. Mathlib's derivation routes "
        "through Rolle (exists_hasDerivAt_eq_zero') likewise.",
        "Cycle 23: Mean Value Theorem proved using Rolle."),
    dep("MN-DEP-000065", "MN-THM-000029", "MN-THM-000031",
        "theorem", "proves_using", "MN-SRC-000072",
        "Independent route MN-PRF-000054 spends EVT directly "
        "on the secant-gap function h(x) = f(x) − [f(a) + "
        "r(x−a)]: OpenStax defines the gap ('Let g(x) denote "
        "the vertical difference between the point (x,f(x)) "
        "and the point (x,y) on that line … g(a)=0=g(b)'), "
        "and EVT + Fermat (OpenStax Rolle Case 2 machinery) "
        "close the argument without citing Rolle.",
        "Cycle 23: Mean Value Theorem direct route proved "
        "using EVT."),
    dep("MN-DEP-000066", "MN-THM-000029", "c-cont", "concept",
        "depends_on", "MN-SRC-000072",
        "THEOREM-TO-CONCEPT EDGE. Continuity on [a, b] is a "
        "stated hypothesis of the Mean Value Theorem "
        "(OpenStax Theorem 4.5) and passes unchanged to the "
        "auxiliary functions g and h in both recorded "
        "routes.",
        "Cycle 23: Mean Value Theorem depends on "
        "continuity."),
    dep("MN-DEP-000067", "MN-THM-000030", "MN-THM-000024",
        "theorem", "proves_using", "MN-SRC-000074",
        "Independent route MN-PRF-000056 spends completeness: "
        "liminf f and limsup f exist as real numbers because "
        "the bounded sequence f has tail suprema/infima "
        "(least-upper-bound property). The route itself: "
        "'L=lim g ≤ lim inf f ≤ lim sup f ≤ lim h=L, so all "
        "the inequalities are indeed equalities' "
        "(MN-SRC-000074). The main ε–N route spends no "
        "completeness; the edge records the independent "
        "route's spend, per house route-ingredient style.",
        "Cycle 23: Squeeze liminf/limsup route proved using "
        "completeness."),
    dep("MN-DEP-000068", "MN-THM-000030", "c-limit", "concept",
        "depends_on", "MN-SRC-000074",
        "THEOREM-TO-CONCEPT EDGE. The Squeeze Theorem's "
        "statement and main proof are entirely limit "
        "language: 'A direct proof, using the (ε, "
        "δ)-definition of limit … We can choose "
        "δ:=min{δ1,δ2}' (MN-SRC-000074); the sequence form "
        "uses 'the ε-definition of the limit of a sequence'. "
        "This edge is the reason the c-limit concept is "
        "admitted in Cycle 23.",
        "Cycle 23: Squeeze depends on limits & convergence."),
    dep("MN-DEP-000069", "MN-THM-000031", "MN-THM-000026",
        "theorem", "proves_using", "MN-SRC-000076",
        "Main route MN-PRF-000057 spends Bolzano–Weierstrass "
        "twice (boundedness, then the maximising sequence): "
        "'The Bolzano–Weierstrass theorem tells us that "
        "there exists a subsequence {dnk}, which converges "
        "to some d … so M = f(d)' (MN-SRC-000076); Bolzano's "
        "1830s proofs 'involved what is known today as the "
        "Bolzano–Weierstrass theorem'.",
        "Cycle 23: Extreme Value Theorem proved using "
        "Bolzano–Weierstrass."),
    dep("MN-DEP-000070", "MN-THM-000031", "MN-THM-000024",
        "theorem", "proves_using", "MN-SRC-000076",
        "Both EVT routes spend completeness: the main route "
        "for M = sup f([a, b]) ('by the "
        "Dedekind-completeness of the real numbers, the "
        "least upper bound (supremum) M of f exists'), the "
        "compact-image route because Heine–Borel "
        "compactness of [a, b] in ℝ rests on completeness "
        "(MN-SRC-000076).",
        "Cycle 23: Extreme Value Theorem proved using "
        "completeness."),
    dep("MN-DEP-000071", "MN-THM-000031", "c-cont", "concept",
        "depends_on", "MN-SRC-000077",
        "THEOREM-TO-CONCEPT EDGE. Continuity on the closed "
        "bounded interval is the theorem's hypothesis: "
        "'f is continuous over the closed, bounded interval "
        "[a,b]' (LibreTexts §4.1, Theorem 1, MN-SRC-000077); "
        "continuity is spent converting dₙₖ → d into "
        "f(dₙₖ) → f(d) and preserving compactness of the "
        "image.",
        "Cycle 23: Extreme Value Theorem depends on "
        "continuity."),
    dep("MN-DEP-000072", "MN-THM-000026", "c-limit", "concept",
        "depends_on", "MN-SRC-000067",
        "THEOREM-TO-CONCEPT EDGE (existing theorem gains a "
        "concept edge in Cycle 23; no T13f prerequisite/"
        "dependent field changes). Bolzano–Weierstrass "
        "concludes convergence of a subsequence — limit "
        "language by statement (MN-SRC-000067). Admitted "
        "with c-limit so the concept serves both its "
        "genuine users; IVT keeps c-cont (continuity is its "
        "statement), and no harmonic-series edge is added "
        "(its recorded proof is block grouping, limit "
        "language secondary).",
        "Cycle 23: Bolzano–Weierstrass depends on limits & "
        "convergence (new c-limit concept)."),
]

# ---------------------------------------------------------------- pathways
def deepcopy(obj):
    return json.loads(json.dumps(obj))


def pathway_with_steps(pid, steps):
    rec = deepcopy(next(p for p in BASE["pathways"]
                        if p["id"] == pid))
    rec["steps"] = steps
    return rec


PATHWAYS_UPDATED = [
    pathway_with_steps("MN-PTH-000003", [
        "MN-THM-000002", "MN-THM-000007", "MN-THM-000006",
        "MN-THM-000008", "MN-THM-000005", "MN-THM-000027",
        "MN-THM-000003", "MN-THM-000010", "MN-THM-000012",
        "MN-THM-000013", "MN-THM-000014", "MN-THM-000017",
        "MN-THM-000018", "MN-THM-000019", "MN-THM-000020"]),
    pathway_with_steps("MN-PTH-000004", [
        "MN-THM-000024", "MN-THM-000025", "MN-THM-000030",
        "MN-THM-000016", "MN-THM-000026", "MN-THM-000031",
        "MN-THM-000028", "MN-THM-000029", "MN-THM-000021"]),
]

# ---------------------------------------------------------------- existing updates
EXISTING_THEOREM_UPDATES = [
    {"record_id": "MN-THM-000002",
     "fields_to_replace": {"dependents": ["MN-THM-000027"]},
     "note": "√2 dependents gain √p (DEP-000054: √p "
             "generalises √2). √2's prerequisites and its "
             "valuation proof MN-PRF-000006 are unchanged — "
             "the generalisation was already in its prose."},
    {"record_id": "MN-THM-000005",
     "fields_to_replace": {"dependents": ["MN-THM-000002",
                                          "MN-THM-000027"]},
     "note": "FTA dependents gain √p (DEP-000053: valuation "
             "parity spends FTA uniqueness)."},
    {"record_id": "MN-THM-000006",
     "fields_to_replace": {"dependents": [
         "MN-THM-000005", "MN-THM-000008", "MN-THM-000017",
         "MN-THM-000018", "MN-THM-000020", "MN-THM-000027"]},
     "note": "Euclid's Lemma dependents gain √p "
             "(DEP-000055: descent route spends p | a² ⇒ "
             "p | a)."},
    {"record_id": "MN-THM-000022",
     "fields_to_replace": {"dependents": ["MN-THM-000023",
                                          "MN-THM-000027"]},
     "note": "Well-Ordering dependents gain √p "
             "(DEP-000056: minimal denominator)."},
    {"record_id": "MN-THM-000024",
     "fields_to_replace": {"dependents": [
         "MN-THM-000025", "MN-THM-000026", "MN-THM-000016",
         "MN-THM-000028", "MN-THM-000030", "MN-THM-000031"]},
     "note": "Completeness dependents gain Rolle "
             "(DEP-000062, sequence route), Squeeze "
             "(DEP-000067, liminf/limsup route) and EVT "
             "(DEP-000070). Existing order preserved, new "
             "dependents appended."},
    {"record_id": "MN-THM-000026",
     "fields_to_replace": {"dependents": ["MN-THM-000028",
                                          "MN-THM-000031"]},
     "note": "Bolzano–Weierstrass dependents gain Rolle "
             "(DEP-000061, sequence route) and EVT "
             "(DEP-000069, maximising sequence). BW also "
             "gains the c-limit concept edge DEP-000072, "
             "which changes no T13f field."},
]

# ---------------------------------------------------------------- guided paths
def guided_update(gid, mutate):
    rec = deepcopy(next(g for g in BASE["guided_paths"]
                        if g["id"] == gid))
    mutate(rec)
    return rec


def _gp3(rec):
    rec["steps"].append({
        "node": "MN-THM-000031", "proof": "MN-PRF-000057",
        "note": "The engine room of the calculus theorems: "
                "a continuous function on a closed interval "
                "actually reaches its highest and lowest "
                "points. The proof is the path in miniature — "
                "Bolzano–Weierstrass lands a maximising "
                "sequence, completeness supplies the "
                "supremum it chases, continuity identifies "
                "the two. EVT is what Rolle's theorem "
                "(MN-THM-000028) and the Mean Value Theorem "
                "(MN-THM-000029) spend next: an interior "
                "peak is where the slope vanishes."})
    rec["closing"] = (
        "One hole at √2 motivated a whole number system; "
        "one property of that system — completeness — plus "
        "its Archimedean consequence then prove the "
        "workhorse theorems of analysis on this path: "
        "functions cross every height, bounded sequences "
        "settle somewhere, and continuous functions on "
        "closed intervals attain their extremes. That is "
        "the economy of foundations: pay once for ℝ, "
        "collect everywhere — EVT is the dividend the "
        "differential calculus theorems spend.")


def _gp1(rec):
    branch = rec["branches"][0]
    branch["steps"].append({
        "node": "MN-THM-000027", "proof": "MN-PRF-000049",
        "note": "The payoff the branch promised: count the "
                "prime p itself. In a² = p·b² the p-count is "
                "even on the left and odd on the right, for "
                "every prime p at once — √3, √5, √7, √11 and "
                "all the rest fall to the one argument the "
                "√2 valuation proof rehearsed."})
    branch["note"] = (
        "The branch rebuilds the result from prime "
        "factorisation. It is longer, but the final step — "
        "counting how many times 2 appears — generalises "
        "to √p for every prime p at once, now admitted as "
        "MN-THM-000027 at the branch's end.")
    rec["closing"] = (
        "Two routes, one summit — and the high road now "
        "continues past it. The parity proof is short and "
        "self-contained but works only for √2-style cases "
        "one at a time; the factorisation route costs "
        "three theorems of machinery and repays it with a "
        "single argument for every √p. That trade — effort "
        "up front, generality after — is the basic economy "
        "of mathematics.")


GUIDED_PATH_UPDATES = [guided_update("MN-GP-000003", _gp3),
                       guided_update("MN-GP-000001", _gp1)]

GRAPH_POSITIONS = {
    "MN-THM-000027": {"x": 330, "y": 1150},
    "MN-THM-000028": {"x": 880, "y": 430},
    "MN-THM-000029": {"x": 880, "y": 560},
    "MN-THM-000030": {"x": 630, "y": 660},
    "MN-THM-000031": {"x": 745, "y": 680},
}

# ---------------------------------------------------------------- bundle notes
BUNDLE_NOTES = {
    "counts": {"theorems": 5, "proofs": 10,
               "formal_proofs": 10, "sources": 11,
               "contributors": 1, "concepts": 1,
               "dependencies": 20, "pathways_updated": 2,
               "existing_theorem_updates": 6,
               "guided_paths": 0, "guided_path_updates": 2,
               "graph_positions": 5, "vrf_mints": 0},
    "axioms_pending": True,
    "vrf_pending": {
        "mapping": "MN-FML-000031→MN-VRF-000032, "
                   "000032→000033, 000033→000034, "
                   "000034→000035, 000035→000036, "
                   "000036→000037, 000037→000038, "
                   "000038→000039, 000039→000040, "
                   "000040→000041",
        "note": "PRE-PIPELINE: proof evidence and FML "
                "verification_logs reference the planned "
                "VRF ids MN-VRF-000032..41. WS-B must run "
                "the pipeline, fill each FML's observed "
                "axioms_used, and supply vrf_mints (10) "
                "before staging; stage23 must refuse to "
                "stage while vrf_mints is empty or any "
                "axioms_used is still the [] placeholder "
                "without an observed-axiom confirmation."},
    "pipeline_run": {
        "status": "pending_ws_b",
        "note": "No Cycle 23 pipeline run exists yet. WS-B: "
                "paste the ten lean_source texts verbatim "
                "into VerifyClassics.lean (imports below), "
                "run the pipeline, then set run_file, "
                "run_file_sha256, result, checks, "
                "verifyclassics_duration_seconds, "
                "verifyclassics_sha256, declarations and "
                "tight_bounds here, mirroring the Cycle 22 "
                "bundle_notes.pipeline_run shape. Staging "
                "is blocked until verifyclassics_sha256 "
                "is present (Cycle 22 stage script "
                "expectation)."},
    "pending_ws_b": [
        "VerifyClassics.lean: add imports "
        "Mathlib.Analysis.Calculus.LocalExtr.Rolle, "
        "Mathlib.Analysis.Calculus.Deriv.MeanValue, "
        "Mathlib.Topology.Order.Basic, "
        "Mathlib.Topology.Order.Compact "
        "(Mathlib.NumberTheory.Real.Irrational already "
        "imported); paste the ten lean_source examples "
        "verbatim.",
        "Run the Lean pipeline; mint MN-VRF-000032..41 "
        "from the PASS run; fill observed axioms_used on "
        "MN-FML-000031..40 (replace the [] placeholders — "
        "they are not zero-axiom claims).",
        "Run computational checks for MN-THM-000027..31; "
        "staging overwrites the computational_checks "
        "placeholders (status pass / PENDING summary) "
        "from the comp-checks run, as in Cycle 22.",
        "Confirm VerifyClassics.lean carries the bundle "
        "lean_source texts verbatim (Cycle 21/22 "
        "precedent) so the pinned SHA matches the "
        "displayed sources."],
    "technique_buckets": {
        "sqrt-p": "Contradiction",
        "rolle": "Direct / Constructive",
        "mvt": "Direct / Constructive",
        "squeeze": "Direct / Constructive",
        "evt": "Direct / Constructive",
        "note": "Coordinator: model/evidence_layers.py "
                "TECHNIQUE_BUCKET must gain these five "
                "legacy_id mappings (R19 asserts every "
                "theorem is mapped). Buckets follow the "
                "main routes (√p by contradiction on the "
                "parity clash; Rolle/MVT/EVT construct the "
                "extremum or stationary point; Squeeze "
                "constructs N = max(N₁, N₂))."},
    "short_labels": "Titles are graph-short as recorded "
                    "('Irrationality of √p for Prime p', "
                    "\"Rolle's Theorem\", 'Mean Value "
                    "Theorem', 'Squeeze Theorem', "
                    "'Extreme Value Theorem'); generator "
                    "derives SHORT_LABEL from titles — "
                    "coordinator may add a '√p "
                    "Irrationality' short label if the "
                    "graph needs it.",
    "companion_fml_label": "Companion FMLs "
                           "(MN-FML-000032 IsSquare iff, "
                           "000034 deriv Rolle, 000036 "
                           "deriv MVT, 000038 eventually "
                           "squeeze, 000040 EVT minimum) "
                           "are labelled 'Companion "
                           "declaration in the same "
                           "formalisation' in "
                           "mathlib_line_note. Main proofs "
                           "point at the primary FMLs "
                           "(000031/33/35/37/39) so derived "
                           "Level 4 shows the classical "
                           "statements; EVT FMLs share one "
                           "conjunction lean_source "
                           "(Cycle 22 pattern).",
    "mathlib_route_honesty": "Four formalisation nuances "
                             "are recorded on the FMLs: "
                             "(1) Rolle's deriv companion "
                             "exists_deriv_eq_zero drops "
                             "the differentiability "
                             "hypothesis because deriv "
                             "is 0 at non-differentiable "
                             "points (junk value) — "
                             "weaker/different in that "
                             "edge case; the HasDerivAt "
                             "declaration is primary. "
                             "(2) MVT's deriv companion "
                             "still assumes "
                             "DifferentiableOn on (a, b), "
                             "so its deriv is genuine. "
                             "(3) Squeeze's Mathlib "
                             "statement is "
                             "filter-general; the "
                             "recorded examples are the "
                             "sequence instances, "
                             "everywhere (primary) and "
                             "eventually (companion). "
                             "(4) EVT's Mathlib proof is "
                             "the compact-image route "
                             "(= independent route "
                             "MN-PRF-000058), not the "
                             "sequential main route; and "
                             "√p's Mathlib proof is the "
                             "IsSquare characterisation, "
                             "the parity fact in "
                             "algebraic dress. "
                             "Literature main routes "
                             "remain the recorded main "
                             "proofs.",
    "pilot_l3_suggestions": {
        "sqrt-p": "How Mathlib actually proves it: "
                  "Nat.Prime.irrational_sqrt is one line — "
                  "irrational_sqrt_natCast_iff.mpr "
                  "hp.not_isSquare. A prime is not a "
                  "square (in a square every prime "
                  "valuation is even; in p it is 1), and "
                  "the iff says √n is irrational exactly "
                  "for non-squares.",
        "rolle": "How Mathlib actually proves it: "
                 "exists_hasDerivAt_eq_zero routes "
                 "through exists_isLocalExtr_Ioo — if "
                 "f is not constant, compactness of "
                 "[a, b] (isCompact_Icc.exists_isMinOn "
                 "/ exists_isMaxOn, the EVT step) "
                 "produces an interior local extremum, "
                 "and IsLocalExtr.hasDerivAt_eq_zero "
                 "(Fermat) closes. Note the deriv "
                 "companion exists_deriv_eq_zero "
                 "needs no differentiability "
                 "hypothesis only because deriv is 0 "
                 "where f is not differentiable.",
        "mvt": "How Mathlib actually proves it: "
               "exists_hasDerivAt_eq_slope is derived "
               "from Cauchy's ratio form "
               "exists_ratio_hasDerivAt_eq_ratio_slope, "
               "itself proved by applying Rolle "
               "(exists_hasDerivAt_eq_zero') to the "
               "tilted function — the recorded "
               "reduction.",
        "squeeze": "How Mathlib actually proves it: "
                   "tendsto_of_tendsto_of_tendsto_of_le_of_le "
                   "is filter-general — the sets where "
                   "g and h lie in Icc (a−ε) (a+ε) "
                   "intersect to trap f; the sequence "
                   "ε–N proof is the atTop instance.",
        "evt": "How Mathlib actually proves it: "
               "IsCompact.exists_isMinOn sends the "
               "compact set through f "
               "(IsCompact.image_of_continuousOn) "
               "and takes the least element of the "
               "compact image (exists_isLeast); the "
               "maximum version is the same proof "
               "on the order dual. Topological, "
               "not sequential."},
    "pathway_rule_check": "PTH-000003 inserts √p "
                          "(MN-THM-000027, level 3) "
                          "immediately after FTA "
                          "(MN-THM-000005): √p's "
                          "prerequisites √2, Euclid and "
                          "FTA are earlier in the "
                          "pathway and Well-Ordering "
                          "sits in prerequisite "
                          "pathway PTH-000002. "
                          "PTH-000004 steps := "
                          "[Completeness, Archimedean, "
                          "Squeeze, IVT, "
                          "Bolzano–Weierstrass, EVT, "
                          "Rolle, MVT, "
                          "Cauchy–Schwarz] — "
                          "topological under the tt "
                          "edges (Squeeze needs only "
                          "Completeness; EVT after "
                          "BW + Completeness; Rolle "
                          "after EVT/BW/Completeness; "
                          "MVT after Rolle + EVT). "
                          "Pre-existing sqrt2/FTA "
                          "ordering anomaly in "
                          "PTH-000003 untouched "
                          "(base state; validator "
                          "notes it).",
    "guided_path_links": "GP-000003 appends EVT after "
                         "Bolzano–Weierstrass: "
                         "adjacency is DEP-backed "
                         "(EVT→BW DEP-000069), no "
                         "motivates link needed. "
                         "GP-000001 branch 'The same "
                         "summit by the high road' "
                         "appends √p after √2 "
                         "(MN-PRF-000006): adjacency "
                         "DEP-backed (√p→√2 "
                         "generalises DEP-000054); "
                         "branch note and closing "
                         "updated so the promised "
                         "generalisation is now an "
                         "admitted theorem. GP-000001 "
                         "update is recommended; "
                         "coordinator may drop it if "
                         "Cycle 23 scope must stay "
                         "GP-C only.",
    "concept_decision": "ADD c-limit ('Limits & "
                        "convergence', sub "
                        "definitions, x 600 y 80 "
                        "provisional). Rationale: "
                        "the Squeeze Theorem's "
                        "statement and main proof "
                        "are entirely limit "
                        "language (ε–N/ε–δ "
                        "convergence); forcing "
                        "c-cont (continuity & "
                        "completeness) would be "
                        "weak and false, and "
                        "admitting Squeeze with no "
                        "concept edge would break "
                        "the house pattern that "
                        "every theorem's ancestry "
                        "names its definitions. "
                        "Edges: Squeeze→c-limit "
                        "(DEP-000068) and "
                        "Bolzano–Weierstrass→c-limit "
                        "(DEP-000072; BW's "
                        "conclusion is convergence "
                        "of a subsequence). "
                        "Rejected: IVT→c-limit "
                        "(IVT's statement is "
                        "continuity; c-cont "
                        "already serves it); "
                        "harmonic→c-limit (recorded "
                        "proof is block grouping; "
                        "limit language secondary — "
                        "scope kept tight); "
                        "Rolle/MVT→c-limit "
                        "(derivative theorems; "
                        "c-cont + definitions "
                        "serve them). Concept "
                        "edges do not affect T13f "
                        "prerequisites/dependents. "
                        "Coordinator: stage23 must "
                        "merge bundle['concepts'] "
                        "(Cycle 22 stage script "
                        "did not need to).",
    "corrections": [
        "√p declaration line: parent brief said "
        "Irrational.lean:137; verified line 135 "
        "(Nat.Prime.irrational_sqrt). Line 139 is "
        "irrational_sqrt_two.",
        "Rolle primary declaration: brief emphasised "
        "exists_deriv_eq_zero (line 61); the "
        "classical-matching primary is "
        "exists_hasDerivAt_eq_zero at line 54. The "
        "deriv version is companion only (junk-value "
        "nuance).",
        "MVT file path: "
        "Mathlib/Analysis/Calculus/Deriv/MeanValue.lean "
        "(not Analysis/Calculus/MeanValue.lean); "
        "primary exists_hasDerivAt_eq_slope line 124, "
        "companion exists_deriv_eq_slope line 154.",
        "Squeeze file path: "
        "Mathlib/Topology/Order/Basic.lean (not "
        "Order/Filter/Tendsto.lean); everywhere "
        "version line 231, eventually version line "
        "220; argument order hg hh hgf hfh with "
        "g ≤ f before f ≤ h.",
        "EVT declarations verified: "
        "IsCompact.exists_isMinOn line 255, "
        "exists_isMaxOn line 273, "
        "Mathlib/Topology/Order/Compact.lean.",
        "Rolle credit: 'Michel Rolle (1691)' needs "
        "the qualification that Rolle's proof was "
        "polynomial-only; the general theorem was "
        "first proved by Cauchy in 1823, with "
        "Bhāskara II's 12th-century early form "
        "noted.",
        "MVT credit: Lagrange 1797 has priority, "
        "but the modern form was stated and proved "
        "by Cauchy in 1823; Parameshvara's special "
        "case is earlier. Theorem author records "
        "Lagrange with the Cauchy note.",
        "EVT credit: stronger than 'Weierstrass "
        "(verify; Bolzano earlier partial)' — "
        "Bolzano originally proved EVT in the "
        "1830s (Function Theory, unpublished until "
        "1930) with BW-involved proofs; Weierstrass "
        "gave the compact formulation. Both are "
        "credited (MN-CON-000016, MN-CON-000026).",
        "Edges beyond the brief's minimal list, "
        "added for route-ingredient honesty: "
        "√p→Euclid and √p→Well-Ordering (descent "
        "route); Rolle→BW and Rolle→Completeness "
        "(sequence route); MVT→EVT (direct route); "
        "Squeeze→Completeness (liminf/limsup "
        "route). Concept edges √p→c-prime/c-div/"
        "c-contra added because the proofs "
        "genuinely use them."],
    "euclid_vi31_note": "Euclid VI.31 re-confirmed "
                        "deferred: WS-A grep of the "
                        "pinned Mathlib (Geometry/) "
                        "on 2026-12-06 found "
                        "similarity material "
                        "(EuclideanGeometry similar "
                        "triangles lemmas) but no "
                        "VI.31 / similar-triangles "
                        "Pythagoras declaration. "
                        "Target queue remains rank 2 "
                        "deferred; coordinator "
                        "updates target-queue.json "
                        "(WS-A only notes).",
    "src000008_update_needed": "Coordinator: "
                               "MN-SRC-000008 "
                               "supports_theorems must "
                               "gain MN-THM-000027..31 "
                               "at staging (all five "
                               "status_sources cite "
                               "it); stage_model22.py "
                               "does this from the "
                               "bundle theorem list — "
                               "stage23 must keep that "
                               "behaviour.",
    "verifyclassics_imports": [
        "Mathlib.NumberTheory.Real.Irrational "
        "(already imported)",
        "Mathlib.Analysis.Calculus.LocalExtr.Rolle",
        "Mathlib.Analysis.Calculus.Deriv.MeanValue",
        "Mathlib.Topology.Order.Basic",
        "Mathlib.Topology.Order.Compact"],
    "verifyclassics_formatting": "Bundle lean_source "
                                 "texts are the "
                                 "scratch-verified "
                                 "texts from "
                                 "cycle23-work/ws-a/"
                                 "lean-examples-scratch.lean "
                                 "(fully-qualified "
                                 "names, no open "
                                 "commands; lake env "
                                 "lean exit 0, "
                                 "2026-12-06). WS-B: "
                                 "paste verbatim "
                                 "(Cycle 21/22 "
                                 "precedent: every "
                                 "FML lean_source "
                                 "appears verbatim "
                                 "in "
                                 "VerifyClassics.lean) "
                                 "and re-run the "
                                 "pipeline so the "
                                 "pinned SHA matches "
                                 "the displayed "
                                 "sources.",
    "level_decisions": "Squeeze is level 4 (not 3): "
                       "it sits in the Level 4 Real "
                       "Analysis pathway, its Lean "
                       "form is filter topology and "
                       "its independent route is "
                       "liminf/limsup — Level 4 "
                       "material alongside IVT/BW; "
                       "difficulty stays "
                       "'introductory' to signal "
                       "the proof's simplicity. "
                       "√p is level 3 with the "
                       "other number-theory "
                       "technique theorems. Rolle, "
                       "MVT and EVT are level 4.",
    "stage23_requirements": [
        "Merge bundle['concepts'] (new c-limit) — "
        "Cycle 22 stage script merged no concepts.",
        "Apply guided_path_updates by replace-by-id "
        "(MN-GP-000003, MN-GP-000001 full "
        "replacement records, old revision_history "
        "carried; regeneration appends revisions) "
        "— Cycle 22 stage only appended new "
        "guided_paths and would refuse duplicate "
        "ids.",
        "Refuse staging until vrf_mints has 10 "
        "records, bundle_notes.pipeline_run."
        "verifyclassics_sha256 is present, every "
        "FML axioms_used is observed (not the [] "
        "placeholder), and the comp-checks run "
        "covers MN-THM-000027..31.",
        "Scope-note replacement: 'Twenty-six "
        "classical theorems (Cycle 22: Path B & "
        "Path C admissions — Well-Ordering, "
        "Division Algorithm, Completeness, "
        "Archimedean Property, "
        "Bolzano–Weierstrass; six-layer evidence "
        "model, Proof Journey Levels 0-4, guided "
        "paths).' → 'Thirty-one classical "
        "theorems (Cycle 23: Wave 4 analysis "
        "admissions — Irrationality of √p, Rolle, "
        "Mean Value, Squeeze, Extreme Value; "
        "six-layer evidence model, Proof Journey "
        "Levels 0-4, guided paths).' Keep the "
        "NQE 8.7 exclusion sentence verbatim.",
        "Expected final counts: theorems 31, "
        "proofs 58, formal_proofs 40, "
        "verification_runs 41, dependencies 72, "
        "sources 79, contributors 27, concepts "
        "8, pathways 4, guided_paths 3.",
        "Coordinator also: add TECHNIQUE_BUCKET "
        "mappings (see technique_buckets), "
        "remove admitted entries from "
        "model/target-queue.json (Euclid VI.31 "
        "stays rank 2 deferred), re-pin T16 in "
        "model/test_model.py, add _PILOT_L3 "
        "entries (see pilot_l3_suggestions), "
        "final graph layout (positions here "
        "are provisional)."],
    "evt_decision": "ADMIT MN-THM-000031. The "
                    "Mathlib declarations match "
                    "the classical statement "
                    "cleanly (max/min "
                    "conjunction on Icc a b via "
                    "isCompact_Icc), both "
                    "routes are source-verified "
                    "(sequential: Wikipedia + "
                    "UMass Boston; compact-image: "
                    "Wikipedia generalisation, "
                    "also Mathlib's route), "
                    "credit is traced (Bolzano "
                    "1830s + Weierstrass), and "
                    "the Guided Path C "
                    "extension adjacency "
                    "(EVT→BW) is DEP-backed. "
                    "No checklist item is "
                    "unclean.",
    "source_substitutions": "UMass Boston EVT proof "
                            "PDF (MN-SRC-000078): "
                            "direct page fetch "
                            "failed in-session; "
                            "verified via live "
                            "search fetch on "
                            "2026-12-06 (statement "
                            "and 4-step outline "
                            "captured) — recorded "
                            "honestly in "
                            "verified_live. Mizar "
                            "IRRAT_1 (MN-SRC-000079) "
                            "likewise verified via "
                            "live search fetch. "
                            "Weierstrass 1860 EVT "
                            "date: the opened "
                            "Wikipedia history "
                            "lines verify the "
                            "compact formulation "
                            "attribution; the 1860 "
                            "year rests on the "
                            "search-captured "
                            "history text and is "
                            "the weakest-dated "
                            "credit in the bundle "
                            "(flagged in notes). "
                            "Source ids: Mizar is "
                            "MN-SRC-000079 (added "
                            "after the initial "
                            "69–78 plan); the id set "
                            "69–79 is contiguous.",
    "credit_deviations": "Rolle theorem author "
                         "records Rolle "
                         "(MN-CON-000027, new) "
                         "with the polynomial-case "
                         "qualification; its main "
                         "proof author is unknown "
                         "(modern EVT + Fermat "
                         "organisation; Cauchy's "
                         "1823 proof was via MVT). "
                         "MVT theorem author "
                         "records Lagrange "
                         "(MN-CON-000018, reused) "
                         "with Cauchy 1823 noted; "
                         "its main proof credits "
                         "Cauchy (MN-CON-000015). "
                         "√p and Squeeze authors "
                         "are 'unknown' plainly. "
                         "Bhāskara II and "
                         "Parameshvara are named "
                         "in author notes/ancestry "
                         "only — no contributor "
                         "records created for "
                         "early-form mentions.",
}

BUNDLE = {
    "theorems": THEOREMS,
    "proofs": PROOFS,
    "formal_proofs": FORMAL_PROOFS,
    "sources": sorted(SOURCES, key=lambda s: s["id"]),
    "contributors": CONTRIBUTORS,
    "concepts": CONCEPTS,
    "dependencies": DEPENDENCIES,
    "pathways_updated": PATHWAYS_UPDATED,
    "existing_theorem_updates": EXISTING_THEOREM_UPDATES,
    "guided_paths": [],
    "guided_path_updates": GUIDED_PATH_UPDATES,
    "graph_positions": GRAPH_POSITIONS,
    "bundle_notes": BUNDLE_NOTES,
    "vrf_mints": [],
}

if __name__ == "__main__":
    OUT.write_text(json.dumps(BUNDLE, indent=1,
                              ensure_ascii=False) + "\n",
                   encoding="utf-8")
    print("wrote", OUT)
    for key in ("theorems", "proofs", "formal_proofs",
                "sources", "contributors", "concepts",
                "dependencies", "pathways_updated",
                "existing_theorem_updates", "guided_paths",
                "guided_path_updates", "vrf_mints"):
        print(key, len(BUNDLE[key]))
    print("graph_positions", len(BUNDLE["graph_positions"]))
