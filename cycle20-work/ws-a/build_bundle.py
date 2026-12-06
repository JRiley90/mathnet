#!/usr/bin/env python3
"""Cycle 20 WS-A: build admissions-bundle.json (Wave 2 Batch 2 + Book VI).

Records mirror the Cycle 19 admission shapes exactly (key sets checked
against model/mathnet-model-v1.json by validate_bundle.py). Axioms are
the sets observed in the Cycle 20 direct type-check
(cycle20-work/ws-a/direct-lean-run.txt, exit 0, 6 Dec 2026).
vrf_mints is filled by mint_vrf20.py after the pipeline run.
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
MODEL = json.loads((ROOT / "model" / "mathnet-model-v1.json").read_text(encoding="utf-8"))
DATE = "2026-12-06"
AGT = "MN-AGT-000001"
AX3 = ["propext", "Classical.choice", "Quot.sound"]

def rev(reason):
    return [{"version": 1, "date": DATE, "by": AGT, "reason": reason, "changes": "Created."}]

def ev(lit, peer, formal, indep, ai_note):
    return {
        "established_proof_in_literature": lit,
        "peer_reviewed_publication": peer,
        "formal_lean_verification": formal,
        "independent_reproduction": indep,
        "ai_contribution": {"value": "absent", "evidence_ref": None, "note": ai_note},
    }

def ai_main(vrf, discovery_note):
    return {
        "ai_discovery": {"value": "none", "agent_id": None, "evidence_ref": None,
                         "note": discovery_note},
        "ai_formalisation": {"value": "none", "agent_id": None, "evidence_ref": None,
                             "note": "Formalised versions exist in Lean/Mathlib — translation of an existing result, not a new discovery."},
        "ai_verification": {"value": "evidenced", "agent_id": AGT, "evidence_ref": vrf,
                            "note": "The local MATHNET Lean replay (VerifyClassics.lean, 6 Dec 2026) was executed by a Muse AI subagent (Banzai) — an AI-run check of existing Mathlib formalisations, not an AI discovery and not an independent human review."},
    }

AI_ALT = {
    "ai_discovery": {"value": "none", "agent_id": None, "evidence_ref": None, "note": "Absent."},
    "ai_formalisation": {"value": "none", "agent_id": None, "evidence_ref": None, "note": "None recorded."},
    "ai_verification": {"value": "none", "agent_id": None, "evidence_ref": None, "note": "None recorded."},
}

# ---------------------------------------------------------------- sources
sources = [
    {
        "id": "MN-SRC-000038", "type": "other",
        "title": "Wikipedia — Harmonic series (mathematics)",
        "authors": ["unknown"],
        "publication_reference": "Wikipedia, 'Harmonic series (mathematics)' — definition, Oresme's comparison proof (∑_{n=1}^{2^k} 1/n ≥ 1 + k/2) and the integral-test proof",
        "source_url": "https://en.wikipedia.org/wiki/Zeta(1)",
        "date": "unknown", "peer_reviewed": "no", "source_party": "Wikipedia community",
        "verified_live": "2026-12-06 (fetched live, Cycle 20: statement verified — 'It is a divergent series: as more terms of the series are included in partial sums of the series, the values of these partial sums grow arbitrarily large, beyond any finite limit.'; 'The divergence of the harmonic series was first proven in 1350 by Nicole Oresme.'; comparison proof: 'for every positive integer k, ∑_{n=1}^{2^k} 1/n ≥ 1 + k/2. This is the original proof given by Nicole Oresme in around 1350.')",
        "supports_theorems": ["MN-THM-000014"], "source_type": "wiki",
        "note": "Encyclopedia exposition with references (incl. Kifowit & Stamps 2006 survey of divergence proofs). Not peer-reviewed; used for the statement, Oresme's grouping proof and the 1350 attribution.",
        "revision_history": rev("Cycle 20: admitted with Divergence of the Harmonic Series (MN-THM-000014)."),
    },
    {
        "id": "MN-SRC-000039", "type": "book",
        "title": "OpenStax Calculus, §9.3 The Divergence and Integral Tests",
        "authors": ["unknown"],
        "publication_reference": "OpenStax, Calculus (Strang & Herman), §9.3 'The Divergence and Integral Tests' (Mathematics LibreTexts) — harmonic series proved divergent by partial sums S_{2^k} > 1 + k/2 and again by the integral test (S_k > ln(k+1))",
        "source_url": "https://math.libretexts.org/Bookshelves/Calculus/Calculus_(OpenStax)/09:_Sequences_and_Series/9.03:_The_Divergence_and_Integral_Tests",
        "date": "unknown", "peer_reviewed": "no", "source_party": "OpenStax",
        "verified_live": "2026-12-06 (fetched live, Cycle 20: 'the harmonic series ∑_{n=1}^∞ 1/n diverges'; 'we proved that the harmonic series diverges by looking at the sequence of partial sums {S_k} and showing that S_{2^k} > 1 + k/2 for all positive integers k'; integral route: S_k > ∫_1^{k+1} dx/x = ln(k+1), 'the sequence of partial sums {S_k} is unbounded. Therefore … the series ∑ 1/n also diverges.')",
        "supports_theorems": ["MN-THM-000014"], "source_type": "textbook",
        "note": "University textbook treatment; the integral-comparison route (MN-PRF-000024) is documented here, independently of Oresme's grouping route.",
        "revision_history": rev("Cycle 20: admitted with Divergence of the Harmonic Series (MN-THM-000014)."),
    },
    {
        "id": "MN-SRC-000040", "type": "other",
        "title": "Weisstein, Harmonic Series (Wolfram MathWorld)",
        "authors": ["Eric W. Weisstein"],
        "publication_reference": "Weisstein, E. W. 'Harmonic Series.' From MathWorld — A Wolfram Resource — Oresme's block proof and the history (Mengoli 1647, Johann Bernoulli 1687, Jakob Bernoulli)",
        "source_url": "https://mathworld.wolfram.com/HarmonicSeries.html",
        "date": "unknown", "peer_reviewed": "no", "source_party": "Wolfram MathWorld / Eric W. Weisstein",
        "verified_live": "2026-12-06 (fetched live, Cycle 20: 'Divergence of the harmonic series was first demonstrated by Nicole d'Oresme (ca. 1323-1382), but was mislaid for several centuries (Havil 2003, p. 23; Derbyshire 2004, pp. 9-10). The result was proved again by Pietro Mengoli in 1647, by Johann Bernoulli in 1687, and by Jakob Bernoulli shortly thereafter'; 'Oresme's proof groups the harmonic terms by taking 2, 4, 8, 16, … terms (after the first two) and noting that each such block has a sum larger than 1/2 … and since an infinite sum of 1/2's diverges, so does the harmonic series.')",
        "supports_theorems": ["MN-THM-000014"], "source_type": "other",
        "note": "Reference encyclopedia with scholarly citations; used for Oresme's proof form and the 17th-century reproofs. Not peer-reviewed.",
        "revision_history": rev("Cycle 20: admitted with Divergence of the Harmonic Series (MN-THM-000014)."),
    },
    {
        "id": "MN-SRC-000041", "type": "other",
        "title": "Wikipedia — Inequality of arithmetic and geometric means (AM–GM inequality)",
        "authors": ["unknown"],
        "publication_reference": "Wikipedia, 'Inequality of arithmetic and geometric means' — two-variable statement (x+y)/2 ≥ √(xy), the square proof, Euclid V.25 note, and Cauchy's forward–backward induction (Cours d'analyse, 1821, Note II Thm 17, pp. 457–459)",
        "source_url": "https://en.wikipedia.org/wiki/Inequality_of_arithmetic_and_geometric_means",
        "date": "unknown", "peer_reviewed": "no", "source_party": "Wikipedia community",
        "verified_live": "2026-12-06 (fetched live, Cycle 20: 'the AM–GM inequality, states that the arithmetic mean of a list of non-negative real numbers is greater than or equal to the geometric mean of the same list'; 'The simplest non-trivial case is for two non-negative numbers x and y, that is, (x+y)/2 ≥ √(xy) with equality if and only if x = y. This follows from the fact that the square of a real number is always non-negative'; 'The simplest case is implicit in Euclid's Elements, Book V, Proposition 25.'; Cauchy section: 'It is essentially from Augustin Louis Cauchy and can be found in his Cours d'analyse', ref: 'Cauchy, Augustin-Louis (1821). Note II, Theorem 17. Cours d'analyse … Paris. pp. 457–459.')",
        "supports_theorems": ["MN-THM-000015"], "source_type": "wiki",
        "note": "Encyclopedia exposition with references; used for the statement, the square proof, the Euclid V.25 note and the Cauchy 1821 attribution. Not peer-reviewed.",
        "revision_history": rev("Cycle 20: admitted with the AM–GM Inequality (MN-THM-000015)."),
    },
    {
        "id": "MN-SRC-000042", "type": "other",
        "title": "Brilliant Math & Science Wiki — Arithmetic Mean - Geometric Mean",
        "authors": ["unknown"],
        "publication_reference": "Brilliant, 'Arithmetic Mean - Geometric Mean' — statement, the (√x − √y)² ≥ 0 two-variable proof, and Cauchy's forward–backward induction (P(2), P(n)⇒P(2n), P(n)⇒P(n−1))",
        "source_url": "https://brilliant.org/wiki/arithmetic-mean-geometric-mean/",
        "date": "unknown", "peer_reviewed": "no", "source_party": "Brilliant",
        "verified_live": "2026-12-06 (fetched live, Cycle 20: 'The geometric mean cannot exceed the arithmetic mean, and they will be equal if and only if all the chosen numbers are equal'; two-variable case: 'x − 2√(xy) + y ≥ 0 or (√x − √y)² ≥ 0. This is true because squares are always non-negative'; 'We state the proof by Cauchy below' — forward–backward induction: P(2) holds, P(n)⇒P(2n), P(n)⇒P(n−1), 'known as forward-backward induction'.)",
        "supports_theorems": ["MN-THM-000015"], "source_type": "other",
        "note": "Independent exposition documenting both the square proof and Cauchy's induction route (MN-PRF-000026). Not peer-reviewed.",
        "revision_history": rev("Cycle 20: admitted with the AM–GM Inequality (MN-THM-000015)."),
    },
    {
        "id": "MN-SRC-000043", "type": "other",
        "title": "Wikipedia — Intermediate value theorem",
        "authors": ["unknown"],
        "publication_reference": "Wikipedia, 'Intermediate value theorem' — statement (Versions I–II), dependence on completeness of ℝ, supremum proof (Proof version A), Bolzano 1817",
        "source_url": "https://en.wikipedia.org/wiki/Intermediate_value_theorem",
        "date": "unknown", "peer_reviewed": "no", "source_party": "Wikipedia community",
        "verified_live": "2026-12-06 (fetched live, Cycle 20: 'if f is a continuous function whose domain contains the interval [a, b] and s is a number such that f(a) < s < f(b), then there exists some x between a and b such that f(x) = s'; 'The theorem depends on, and is equivalent to, the completeness of the real numbers'; Proof version A: 'Let S be the set of all x ∈ [a,b] such that f(x) < u … by completeness, the supremum c = sup S exists'; 'The theorem was first proved by Bernard Bolzano in 1817.')",
        "supports_theorems": ["MN-THM-000016"], "source_type": "wiki",
        "note": "Encyclopedia exposition with references; used for the statement, the completeness dependence (MN-DEP-000024) and the supremum proof form. Not peer-reviewed.",
        "revision_history": rev("Cycle 20: admitted with the Intermediate Value Theorem (MN-THM-000016)."),
    },
    {
        "id": "MN-SRC-000044", "type": "lecture_notes",
        "title": "UCLA MATH 131BH notes, Chapter 26 — Intermediate Value Theorem and Connectedness",
        "authors": ["unknown"],
        "publication_reference": "MATH 131BH notes (UCLA), Ch. 26 'Intermediate Value Theorem and Connectedness' — Theorem 26.1 with the supremum proof (x := sup{z ∈ [a,b] : f(z) ≤ y}) and Remark 26.2, the bisection proof",
        "source_url": "https://www.math.ucla.edu/~biskup/131bh.1.26s/PDFs/ch26.pdf",
        "date": "2026", "peer_reviewed": "no", "source_party": "UCLA (MATH 131BH course notes)",
        "verified_live": "2026-12-06 (fetched live, Cycle 20: 'We start with the classical result dating back to B. Bolzano in 1817'; 'Theorem 26.1 (Intermediate Value Theorem) … a continuous function on a bounded closed interval achieves all values between the values at the endpoints'; supremum proof via x := sup{z : f(z) ≤ y}; Remark 26.2 bisection: nested intervals with f(a_n) ≤ y ≤ f(b_n) converging to a common x with f(x) = y. The notes are marked 'Preliminary version (subject to change anytime!) Typeset: April 6, 2026' — recorded honestly.)",
        "supports_theorems": ["MN-THM-000016"], "source_type": "lecture_notes",
        "note": "University lecture notes documenting BOTH the supremum route (main proof) and the bisection route (MN-PRF-000028) as distinct proofs. Preliminary-version caveat recorded in verified_live.",
        "revision_history": rev("Cycle 20: admitted with the Intermediate Value Theorem (MN-THM-000016)."),
    },
    {
        "id": "MN-SRC-000045", "type": "book",
        "title": "Bolzano, Rein analytischer Beweis … (1817)",
        "authors": ["MN-CON-000016"],
        "publication_reference": "Bolzano, B. Rein analytischer Beweis des Lehrsatzes, dass zwischen je zwey Werthen, die ein entgegengesetztes Resultat gewähren, wenigstens eine reelle Wurzel der Gleichung liege. Prag: Gottlieb Haase, 1817 (DML-CZ record 400016) — 'Purely analytic proof of the theorem that between any two values which give results of opposite sign, there lies at least one real root of the equation'",
        "source_url": "https://dml.cz/handle/10338.dmlcz/400016",
        "date": "1817", "peer_reviewed": "no", "source_party": "Bernard Bolzano / DML-CZ (Czech Digital Mathematics Library)",
        "verified_live": "2026-12-06 (DML-CZ bibliographic record fetched live, Cycle 20: 'Bolzano, Bernard: Rein analytischer Beweis des Lehrsatzes daß zwischen je zwey Werthen, die ein entgegengesetzetes Resultat gewähren, wenigstens eine reelle Wurzel der Gleichung liege. (German). Prag: Gottlieb Haase, 1817.'; nLab 'intermediate value theorem' references, fetched live the same day: 'Early rigorous proof of the intermediate value theorem … Bernard Bolzano: Rein analytischer Beweis …, Gottlieb Haase, Prague (1817)'.)",
        "supports_theorems": ["MN-THM-000016"], "source_type": "published_monograph",
        "note": "The primary source: Bolzano's 1817 analytic proof — the statement is in its title (between any two values giving opposite-sign results lies a real root). A book/academy-era publication, not a modern peer-reviewed journal article; no peer-review claim is made for it.",
        "revision_history": rev("Cycle 20: admitted with the Intermediate Value Theorem (MN-THM-000016)."),
    },
    {
        "id": "MN-SRC-000046", "type": "book",
        "title": "Euclid, Elements, Book VI, Propositions 4, 8 and 31 (similarity; generalised Pythagoras)",
        "authors": ["MN-CON-000001"],
        "publication_reference": "Euclid, Elements, Book VI (Heath translation, ed. D. E. Joyce): VI.4 (equiangular triangles — sides about the equal angles proportional), VI.8 (perpendicular from the right angle: the two triangles similar to the whole and to one another), VI.31 (the figure on the hypotenuse equals the sum of the similar figures on the legs — the generalised Pythagoras)",
        "source_url": "https://math.clarku.edu/~djoyce/java/elements/bookVI/propVI31.html",
        "date": "c. 300 BCE", "peer_reviewed": "no", "source_party": "Euclid / Heath-Joyce edition",
        "verified_live": "2026-12-06 (Joyce Book VI pages fetched live, Cycle 20: VI.31 statement verified verbatim — 'In right-angled triangles the figure on the side opposite the right angle equals the sum of the similar and similarly described figures on the sides containing the right angle.'; its proof: 'Draw the perpendicular AD. Then … the triangles DBA and DAC adjoining the perpendicular are similar both to the whole ABC and to one another … BC is to BA as BA is to BD … therefore the figure on BC equals the sum of the similar and similarly described figures on BA and AC.'; VI.31 Guide: 'This proposition is a generalization of I.47 where the squares in I.47 are replaced by any similar rectilinear figures.'; VI.8 Guide (Joyce mirror): 'This proposition may be used to give an alternate proof of proposition I.47 … This proposition and its corollary are used in propositions VI.13, VI.31, X.33'; VI.4 Guide: 'This proposition implies that equiangular triangles are similar, a fact proved in detail in the proof of proposition VI.8.')",
        "supports_theorems": ["MN-THM-000004"], "source_type": "critical_edition",
        "note": "Closes MN-BL-07: the Book VI similarity theory that MN-PRF-000012 (the similar-triangles proof of Pythagoras) rests on is now a sourced record — VI.8 is exactly the altitude-similarity step, and VI.31 carries the similar-triangles proof of the generalised Pythagoras. VI.4/VI.8 pages were read on the Joyce mirror (webspace.ship.edu) and VI.31 at math.clarku.edu; the mirror fetch returned the Guides, the Clark page the full VI.31 text.",
        "revision_history": rev("Cycle 20: Book VI similarity source for MN-PRF-000012 (MN-BL-07 remainder)."),
    },
]

# ------------------------------------------------------------ contributors
contributors = [
    {"id": "MN-CON-000014", "name": "Nicole Oresme", "role": ["author"],
     "affiliation": "14th century",
     "source_url": "https://mathworld.wolfram.com/HarmonicSeries.html",
     "revision_history": rev("Cycle 20: admitted with Divergence of the Harmonic Series (MN-THM-000014) — first proof of divergence, c. 1350.")},
    {"id": "MN-CON-000015", "name": "Augustin-Louis Cauchy", "role": ["author"],
     "affiliation": "early 19th century",
     "source_url": "https://en.wikipedia.org/wiki/Inequality_of_arithmetic_and_geometric_means",
     "revision_history": rev("Cycle 20: admitted with the AM–GM Inequality (MN-THM-000015) — forward–backward induction proof, Cours d'analyse (1821).")},
    {"id": "MN-CON-000016", "name": "Bernard Bolzano", "role": ["author"],
     "affiliation": "early 19th century",
     "source_url": "https://dml.cz/handle/10338.dmlcz/400016",
     "revision_history": rev("Cycle 20: admitted with the Intermediate Value Theorem (MN-THM-000016) — first rigorous proof, 1817.")},
]

# --------------------------------------------------------------- theorems
theorems = [
    {
        "id": "MN-THM-000014", "legacy_id": "harmonic", "discipline": "analysis",
        "title": "Divergence of the Harmonic Series",
        "informal_statement": "The harmonic series ∑ₙ₌₁^∞ 1/n = 1 + 1/2 + 1/3 + 1/4 + … diverges: its partial sums H_N = 1 + 1/2 + … + 1/N grow without bound (H_{2^k} ≥ 1 + k/2), even though the terms 1/n themselves tend to 0.",
        "plain": "Add up the fractions 1, 1/2, 1/3, 1/4, … forever. Each new term is tinier than the last, so you might expect the total to settle down somewhere. It never does. Group the terms in doubling blocks — (1/3 + 1/4), (1/5 + … + 1/8), (1/9 + … + 1/16) — and every block adds at least a half, because each block has twice as many terms as the one before, each at least half as big. Halves keep arriving forever, so the total passes 10, passes 100, passes anything — just very, very slowly. Shrinking terms are not enough for a sum to settle; this series is the classic proof of that.",
        "formal_statement": "¬ Summable (fun n => 1 / n : ℕ → ℝ)",
        "definitions": [
            {"term": "harmonic series", "definition": "The infinite series ∑_{n=1}^∞ 1/n = 1 + 1/2 + 1/3 + 1/4 + 1/5 + …, formed by summing all positive unit fractions.", "source_id": "MN-SRC-000038"},
            {"term": "partial sum", "definition": "The sum of the first N terms, H_N = ∑_{k=1}^N 1/k (the Nth harmonic number). A series converges exactly when its partial sums settle to a finite limit; here they grow arbitrarily large.", "source_id": "MN-SRC-000038"},
            {"term": "divergent series", "definition": "A series whose partial sums do not approach any finite limit — here they exceed every bound, so the series has no finite sum.", "source_id": "MN-SRC-000039"},
        ],
        "assumptions": [], "difficulty": "intermediate", "level": 3,
        "author": ["MN-CON-000014"],
        "author_note": "Nicole Oresme first proved the divergence in the 14th century (Wikipedia: 'first proven in 1350 by Nicole Oresme'; MathWorld: 'first demonstrated by Nicole d'Oresme (ca. 1323-1382), but was mislaid for several centuries'). The result was proved again by Pietro Mengoli in 1647, by Johann Bernoulli in 1687, and by Jakob Bernoulli shortly thereafter (MathWorld, citing Derbyshire 2004).",
        "date": "c. 1350",
        "publication_reference": ["MN-SRC-000038", "MN-SRC-000039"],
        "source_url": ["https://en.wikipedia.org/wiki/Zeta(1)", "https://math.libretexts.org/Bookshelves/Calculus/Calculus_(OpenStax)/09:_Sequences_and_Series/9.03:_The_Divergence_and_Integral_Tests"],
        "formalisation_status": "formalised_and_verified", "verification_status": "verified",
        "human_review_status": "unreviewed", "status": "PROVED",
        "status_sources": ["MN-SRC-000038", "MN-SRC-000039", "MN-SRC-000040", "MN-SRC-000008"],
        "status_sources_note": "PROVED rests on the Wikipedia article (statement, Oresme's comparison proof, 1350 attribution), the OpenStax calculus text (partial-sum bound S_{2^k} > 1 + k/2 and the integral-test proof), Wolfram MathWorld (Oresme's block proof and the 17th-century reproofs), and the Mathlib formalisation — four sources from four distinct parties. The Two-Person, Two-Source Rule needs two; this record has four.",
        "prerequisites": [], "dependents": [], "field": "Analysis",
        "technique_main": "Block grouping (Oresme) — doubling blocks of terms each contribute at least 1/2, so the partial sums are unbounded (the integral comparison is recorded as an independent route)",
        "badges": ["human", "repro"], "badgeLabels": ["Human-discovered", "Independently reproduced"],
        "checkTag": "lean",
        "revision_history": rev("Cycle 20: admitted (Wave 2 Batch 2, Divergence of the Harmonic Series) — Oresme, c. 1350."),
    },
    {
        "id": "MN-THM-000015", "legacy_id": "am-gm", "discipline": "algebra",
        "title": "AM–GM Inequality",
        "informal_statement": "For non-negative real numbers a and b, √(ab) ≤ (a + b)/2 — the geometric mean of a and b never exceeds their arithmetic mean — with equality if and only if a = b. This is the two-variable case of the general AM–GM inequality: for any list of non-negative numbers, the arithmetic mean is at least the geometric mean, with equality only when all the numbers are equal.",
        "plain": "Take two non-negative numbers. Their average (add them, halve) is always at least the square root of their product — and the two match only when the numbers themselves match. A rectangle and a square with the same area say it geometrically: the square always has the smaller perimeter, so for a fixed product the sum is smallest when the numbers are equal. The proof for two numbers is one line: (√a − √b)² is a square, so it cannot be negative, and expanding it gives exactly the inequality. Cauchy's forward–backward induction (recorded as the alternative route) stretches the same fact to any number of terms.",
        "formal_statement": "∀ (a b : ℝ), 0 ≤ a → 0 ≤ b → Real.sqrt (a * b) ≤ (a + b) / 2",
        "definitions": [
            {"term": "arithmetic mean", "definition": "The sum of a list of numbers divided by how many there are: (x₁ + … + xₙ)/n. For two numbers, (a + b)/2.", "source_id": "MN-SRC-000041"},
            {"term": "geometric mean", "definition": "For non-negative numbers, the nth root of their product: ⁿ√(x₁···xₙ). For two numbers, √(ab).", "source_id": "MN-SRC-000041"},
            {"term": "equality case", "definition": "The two means are equal if and only if every number in the list is the same; for two numbers, equality holds exactly when a = b.", "source_id": "MN-SRC-000042"},
        ],
        "assumptions": ["a ≥ 0 and b ≥ 0 (the geometric mean is only defined for non-negative numbers)"], "difficulty": "elementary", "level": 2,
        "author": ["MN-CON-000015"],
        "author_note": "The two-variable case is implicit in Euclid's Elements, Book V, Proposition 25 (Wikipedia). The general inequality's classical proof is Augustin-Louis Cauchy's forward–backward induction, in his Cours d'analyse (1821, Note II, Theorem 17, pp. 457–459 — Wikipedia; Brilliant states the proof as Cauchy's). No single inventor of the two-variable inequality is claimed.",
        "date": "1821 (Cauchy's general proof); two-variable case implicit in Euclid, Elements V.25",
        "publication_reference": ["MN-SRC-000041", "MN-SRC-000042"],
        "source_url": ["https://en.wikipedia.org/wiki/Inequality_of_arithmetic_and_geometric_means", "https://brilliant.org/wiki/arithmetic-mean-geometric-mean/"],
        "formalisation_status": "formalised_and_verified", "verification_status": "verified",
        "human_review_status": "unreviewed", "status": "PROVED",
        "status_sources": ["MN-SRC-000041", "MN-SRC-000042", "MN-SRC-000008"],
        "status_sources_note": "PROVED rests on the Wikipedia article (statement, the square proof, Euclid V.25 and Cauchy 1821) and the Brilliant exposition (statement, the (√x − √y)² ≥ 0 proof and Cauchy's forward–backward induction), plus the Mathlib formalisation — three sources from three distinct parties. The Two-Person, Two-Source Rule needs two; this record has three.",
        "prerequisites": [], "dependents": [], "field": "Algebra & series",
        "technique_main": "A square is non-negative — (√a − √b)² ≥ 0 expands to the inequality (Cauchy's forward–backward induction to n variables is recorded as an independent route)",
        "badges": ["human", "repro"], "badgeLabels": ["Human-discovered", "Independently reproduced"],
        "checkTag": "lean",
        "revision_history": rev("Cycle 20: admitted (Wave 2 Batch 2, AM–GM Inequality) — two-variable case implicit in Euclid V.25; Cauchy's general proof 1821."),
    },
    {
        "id": "MN-THM-000016", "legacy_id": "ivt", "discipline": "analysis",
        "title": "Intermediate Value Theorem",
        "informal_statement": "If f is continuous on the closed interval [a, b] and s lies between f(a) and f(b), then there is a point c in [a, b] with f(c) = s: a continuous function on an interval takes every value between its endpoint values — its image contains the whole interval [f(a), f(b)] (for f(a) ≤ f(b)). In particular (Bolzano's theorem), if f(a) and f(b) have opposite signs, f has a root in (a, b).",
        "plain": "Draw the graph of a continuous function from a to b without lifting your pen. If it starts at height 3 and ends at height 5, it must pass through height 4 somewhere — and through every height in between. There is no way to jump over a value: jumping is exactly what continuity forbids. The theorem looks obvious from a picture, but the picture smuggles in something deep about the real numbers: they have no gaps. Over the rationals the theorem fails (x² goes from 0 to 4 without ever equalling 2), so the real content of the proof is completeness — the supremum of the points still below the target height is itself a point where the function equals the target.",
        "formal_statement": "∀ {a b : ℝ} (hab : a ≤ b) {f : ℝ → ℝ}, ContinuousOn f (Set.Icc a b) → Set.Icc (f a) (f b) ⊆ f '' Set.Icc a b",
        "definitions": [
            {"term": "continuous function", "definition": "A function with no jumps: small changes in the input give small changes in the output, at every point of the interval (including the endpoints, from inside the interval).", "source_id": "MN-SRC-000043"},
            {"term": "completeness of the real numbers", "definition": "The real numbers have no gaps: every non-empty set of reals that is bounded above has a least upper bound (supremum). The theorem depends on, and is equivalent to, this completeness.", "source_id": "MN-SRC-000043"},
            {"term": "supremum", "definition": "The least upper bound of a set S: the smallest number greater than or equal to every member of S. In the main proof, c = sup{x ∈ [a,b] : f(x) < s} is the crossing point.", "source_id": "MN-SRC-000044"},
        ],
        "assumptions": ["f is continuous on the whole closed interval [a, b] (continuity at the endpoints included)", "a ≤ b"], "difficulty": "intermediate", "level": 4,
        "author": ["MN-CON-000016"],
        "author_note": "Bernard Bolzano first proved the theorem in 1817 (Wikipedia: 'The theorem was first proved by Bernard Bolzano in 1817'; UCLA notes: 'the classical result dating back to B. Bolzano in 1817 (although attributions to K. Weierstrass are made as well)'). His Rein analytischer Beweis (Gottlieb Haase, Prague, 1817) is the primary source (MN-SRC-000045): between any two values giving opposite-sign results lies a real root.",
        "date": "1817",
        "publication_reference": ["MN-SRC-000045", "MN-SRC-000044"],
        "source_url": ["https://dml.cz/handle/10338.dmlcz/400016", "https://www.math.ucla.edu/~biskup/131bh.1.26s/PDFs/ch26.pdf"],
        "formalisation_status": "formalised_and_verified", "verification_status": "verified",
        "human_review_status": "unreviewed", "status": "PROVED",
        "status_sources": ["MN-SRC-000045", "MN-SRC-000044", "MN-SRC-000043", "MN-SRC-000008"],
        "status_sources_note": "PROVED rests on Bolzano's 1817 primary source (the opposite-sign root theorem in his own title), a modern university treatment (UCLA MATH 131BH Ch. 26 — Theorem 26.1 with both the supremum and bisection proofs), the Wikipedia article (statement, completeness dependence, supremum proof), and the Mathlib formalisation — four sources from four distinct parties. The Two-Person, Two-Source Rule needs two; this record has four.",
        "prerequisites": [], "dependents": [], "field": "Analysis",
        "technique_main": "Supremum argument — c = sup{x : f(x) < s} exists by completeness, and continuity forces f(c) = s (bisection is recorded as an independent route)",
        "badges": ["human", "repro"], "badgeLabels": ["Human-discovered", "Independently reproduced"],
        "checkTag": "lean",
        "revision_history": rev("Cycle 20: admitted (Wave 2 Batch 2, Intermediate Value Theorem) — Bolzano, 1817."),
    },
]

# ------------------------------------------------------------------ proofs
proofs = [
    {
        "id": "MN-PRF-000023", "theorem_id": "MN-THM-000014",
        "title": "Oresme's grouping proof — the main proof", "route_class": "main",
        "proof": [
            "<strong>Group the terms in doubling blocks.</strong> Write the series as 1 + 1/2 + (1/3 + 1/4) + (1/5 + 1/6 + 1/7 + 1/8) + (1/9 + … + 1/16) + … — after the first two terms, blocks of 2, 4, 8, 16, … terms, each block ending at a power of two.",
            "<strong>Every block is worth more than a half.</strong> In a block of 2^k terms ending at 1/2^{k+1}, every term is at least the block's smallest term, 1/2^{k+1} — so the block sums to at least 2^k × 1/2^{k+1} = 1/2. Check the first blocks: 1/3 + 1/4 > 1/4 + 1/4 = 1/2; 1/5 + … + 1/8 > 4 × 1/8 = 1/2.",
            "<strong>So the partial sums outgrow every bound.</strong> After k blocks the partial sum is at least 1 + k/2: S_{2^k} ≥ 1 + k/2 for every positive integer k. The bound is proved block by block — each new block adds another half — which is an induction on the number of blocks.",
            "<strong>Therefore the series diverges.</strong> A convergent series would have bounded partial sums; these exceed 1 + k/2 for every k, so they are unbounded. The terms 1/n tend to 0, but the total does not settle — shrinking terms are necessary for convergence, never sufficient.",
        ],
        "mistakes": "The classic mistake is concluding convergence from 1/n → 0: terms tending to zero is necessary for a series to converge, not sufficient — this series is the standard counterexample. A subtler slip is bounding a block by its largest term (which bounds nothing from below); the block bound must use the smallest term, and the count of terms must double exactly as fast as the terms halve.",
        "technique": "block grouping / comparison (Oresme)",
        "author": ["MN-CON-000014"],
        "author_note": "Nicole Oresme's proof, c. 1350 — 'the original proof given by Nicole Oresme in around 1350' (Wikipedia), 'considered to be a high point of medieval mathematics'. MathWorld gives the same block form (2, 4, 8, 16, … terms, each block > 1/2) and notes the result was mislaid and reproved in the 17th century.",
        "date": "c. 1350",
        "publication_reference": ["MN-SRC-000038", "MN-SRC-000040"],
        "source_url": ["https://en.wikipedia.org/wiki/Zeta(1)", "https://mathworld.wolfram.com/HarmonicSeries.html"],
        "formalisation": "MN-FML-000015", "verification_status": "verified",
        "human_review_status": "unreviewed", "status": "PROVED",
        "evidence": ev(
            {"value": "present", "evidence_ref": "MN-SRC-000038", "note": "Wikipedia 'Harmonic series (mathematics)', Comparison test: replacing each denominator by the next power of two gives 1 + 1/2 + 1/2 + 1/2 + …, and 'for every positive integer k, ∑_{n=1}^{2^k} 1/n ≥ 1 + k/2. This is the original proof given by Nicole Oresme in around 1350.' MathWorld states the same block proof."},
            {"value": "absent", "evidence_ref": None, "note": "Oresme's 14th-century proof predates the modern peer-review system by centuries, and this record's verified sources are an encyclopedia article, a textbook and MathWorld — no peer-reviewed journal publication is claimed. Its authority is the literature record itself."},
            {"value": "present", "evidence_ref": "MN-VRF-000016", "note": "Formalised in Mathlib as Real.not_summable_one_div_natCast (Mathlib/Analysis/PSeries.lean:355: ¬Summable (fun n => 1 / n : ℕ → ℝ)). Local MATHNET replay: VerifyClassics.lean type-checked it against the Mathlib v4.36.0 pre-built cache, exit 0, standard axioms only; upstream proofs not recompiled from source. Separate from the core-Lean demonstration run shown in the Lean Centre."},
            {"value": "present", "evidence_ref": "MN-PRF-000024", "note": "The integral-comparison proof (MN-PRF-000024) reaches divergence by a genuinely different route — area under y = 1/x instead of term grouping — documented independently by OpenStax (MN-SRC-000039). (No independent re-run of MATHNET's own Lean check exists yet — backlog MN-BL-11.)"},
            "None in the discovery — the proof is Oresme's, c. 1350. AI formalisation of a classic like this would be translation work, not a new discovery, and none is claimed here."),
        "ai_contribution": ai_main("MN-VRF-000016", "Absent — human discovery, c. 1350."),
        "ancestry_logical": [
            {"title": "Definition — induction", "kind": "concept", "concept_id": "c-induct", "desc": "The block bound S_{2^k} ≥ 1 + k/2 is established for every k by adding one block at a time: each doubling block contributes at least another 1/2."},
            {"title": "Partial sums", "kind": "text", "desc": "H_N = 1 + 1/2 + … + 1/N. The series converges exactly when these partial sums stay bounded and settle."},
            {"title": "The block bound", "kind": "text", "desc": "A block of 2^k terms ending at 1/2^{k+1} has every term ≥ 1/2^{k+1}, so it sums to at least 2^k × 1/2^{k+1} = 1/2."},
            {"title": "Infinitely many halves", "kind": "text", "desc": "There are infinitely many blocks, so S_{2^k} ≥ 1 + k/2 for every k — the partial sums exceed every bound."},
            {"title": "Theorem — harmonic series diverges", "kind": "theorem", "theorem_id": "MN-THM-000014", "desc": "The conclusion: ∑ 1/n has no finite sum, although 1/n → 0."},
        ],
        "ancestry_historical": [
            {"when": "c. 1350", "title": "Oresme's grouping proof", "desc": "Nicole Oresme proves divergence by grouping terms in doubling blocks, each worth more than 1/2 — a precursor of the Cauchy condensation test. The achievement fell into obscurity (Wikipedia; MathWorld: 'mislaid for several centuries')."},
            {"when": "1647", "title": "Mengoli reproves it", "desc": "Pietro Mengoli proves the divergence again (MathWorld, citing Derbyshire 2004)."},
            {"when": "1687", "title": "The Bernoullis reprove it", "desc": "Johann Bernoulli (1687) and Jakob Bernoulli shortly thereafter give further proofs (MathWorld); Wikipedia notes Jacob Bernoulli credited his brother Johann."},
        ],
        "revision_history": rev("Cycle 20: admitted with Divergence of the Harmonic Series (MN-THM-000014)."),
    },
    {
        "id": "MN-PRF-000024", "theorem_id": "MN-THM-000014",
        "title": "The integral-comparison proof", "route_class": "independent_route",
        "proof": [
            "<strong>Draw the rectangles.</strong> Stand a rectangle of width 1 and height 1/n over each interval [n, n+1]. The rectangles' total area is exactly the harmonic series: 1 + 1/2 + 1/3 + ….",
            "<strong>The rectangles cover the curve.</strong> The curve y = 1/x is decreasing, so on [n, n+1] it lies below the rectangle of height 1/n. Hence the partial sum beats the area under the curve: S_k = ∑_{n=1}^k 1/n > ∫_1^{k+1} dx/x.",
            "<strong>The area is a logarithm.</strong> ∫_1^{k+1} dx/x = ln(k+1), and ln(k+1) → ∞ as k → ∞. So S_k > ln(k+1) for every k.",
            "<strong>Therefore the series diverges.</strong> The partial sums are unbounded — they outgrow ln(k+1) — so {S_k} diverges and with it ∑ 1/n. This is the integral test applied to f(x) = 1/x: ∫_1^∞ dx/x = ∞.",
        ],
        "mistakes": "The slip to avoid is claiming the integral EQUALS the series: the integral test compares convergence, not values — S_k and ln(k+1) differ (by an amount approaching the Euler–Mascheroni constant γ ≈ 0.577). Only the inequality S_k > ln(k+1) is needed, and only in that direction: rectangles must overhang the curve (left endpoints), not sit under it.",
        "technique": "integral comparison (area under 1/x)",
        "author": "unknown",
        "author_note": "Standard calculus argument (the integral test); documented in OpenStax Calculus §9.3 and Wikipedia's Integral test section. No single traceable author is claimed for this route.",
        "date": "unknown",
        "publication_reference": ["MN-SRC-000039"],
        "source_url": ["https://math.libretexts.org/Bookshelves/Calculus/Calculus_(OpenStax)/09:_Sequences_and_Series/9.03:_The_Divergence_and_Integral_Tests"],
        "formalisation": None, "verification_status": "not_attempted",
        "human_review_status": "unreviewed", "status": "PROVED",
        "evidence": ev(
            {"value": "present", "evidence_ref": "MN-SRC-000039", "note": "OpenStax Calculus §9.3: 'S_k = ∑_{n=1}^k 1/n > ∫_1^{k+1} dx/x = ln(k+1) … the sequence of partial sums {S_k} is unbounded. Therefore, {S_k} diverges, and, consequently, the series ∑ 1/n also diverges.'"},
            {"value": "absent", "evidence_ref": None, "note": "Textbook literature, not a journal publication."},
            {"value": "absent", "evidence_ref": None, "note": "No separate formalisation of this route is recorded; the theorem's formal verification is recorded on the main proof (MN-PRF-000023) via MN-VRF-000016."},
            {"value": "present", "evidence_ref": "MN-PRF-000023", "note": "Independent of Oresme's grouping route: continuous area comparison instead of discrete term blocks. Two routes with different logical foundations — one arithmetic, one geometric/analytic."},
            "None."),
        "ai_contribution": AI_ALT,
        "ancestry_logical": [
            {"title": "Rectangles for the terms", "kind": "text", "desc": "Each term 1/n is the area of a unit-width rectangle of height 1/n over [n, n+1]; the series is the total rectangle area."},
            {"title": "Rectangles cover the curve", "kind": "text", "desc": "y = 1/x decreases, so each rectangle contains the curve segment beneath it: S_k > ∫_1^{k+1} dx/x."},
            {"title": "The integral is ln(k+1)", "kind": "text", "desc": "∫_1^{k+1} dx/x = ln(k+1) → ∞, so the partial sums are unbounded."},
            {"title": "Theorem — harmonic series diverges", "kind": "theorem", "theorem_id": "MN-THM-000014", "desc": "The conclusion: ∑ 1/n diverges (the integral test: ∫_1^∞ dx/x = ∞)."},
        ],
        "ancestry_historical": [
            {"when": "unknown", "title": "The integral-comparison proof", "desc": "Standard calculus proof via the integral test, comparing the series with ∫_1^∞ dx/x = ∞. Date of first use unknown; documented in OpenStax Calculus §9.3 and Wikipedia."},
        ],
        "revision_history": rev("Cycle 20: admitted with Divergence of the Harmonic Series (MN-THM-000014) as an independent route."),
    },
    {
        "id": "MN-PRF-000025", "theorem_id": "MN-THM-000015",
        "title": "The square proof — the main proof", "route_class": "main",
        "proof": [
            "<strong>A square cannot be negative.</strong> For non-negative a and b, √a and √b are real numbers, so (√a − √b)² ≥ 0 — the square of a real number is always non-negative.",
            "<strong>Expand the square.</strong> (√a − √b)² = (√a)² − 2√a√b + (√b)² = a − 2√(ab) + b, using √a√b = √(ab) for non-negative a, b.",
            "<strong>Rearrange.</strong> a − 2√(ab) + b ≥ 0 gives a + b ≥ 2√(ab), and dividing by 2: (a + b)/2 ≥ √(ab) — the arithmetic mean is at least the geometric mean.",
            "<strong>Equality exactly when a = b.</strong> Equality needs (√a − √b)² = 0, i.e. √a = √b, i.e. a = b. Geometrically: of all rectangles with a given area, only the square has the smallest perimeter.",
        ],
        "mistakes": "Two slips to avoid: applying the inequality to negative numbers (the geometric mean √(ab) is not a real mean when a or b is negative — the hypothesis a, b ≥ 0 is load-bearing, and √a√b = √(ab) needs it too); and claiming equality whenever the product is fixed — equality holds only at a = b, which is exactly where (√a − √b)² vanishes.",
        "technique": "non-negativity of a square",
        "author": "unknown",
        "author_note": "The two-variable proof is elementary and standard; Wikipedia derives it from '(x+y)² ≥ 4xy' via the non-negativity of (x−y)², and Brilliant from '(√x − √y)² ≥ 0'. The simplest case is implicit in Euclid's Elements V.25 (Wikipedia). No single traceable author is claimed for the two-variable proof; Cauchy's 1821 induction proof of the general case is recorded as MN-PRF-000026.",
        "date": "unknown",
        "publication_reference": ["MN-SRC-000041", "MN-SRC-000042"],
        "source_url": ["https://en.wikipedia.org/wiki/Inequality_of_arithmetic_and_geometric_means", "https://brilliant.org/wiki/arithmetic-mean-geometric-mean/"],
        "formalisation": "MN-FML-000016", "verification_status": "verified",
        "human_review_status": "unreviewed", "status": "PROVED",
        "evidence": ev(
            {"value": "present", "evidence_ref": "MN-SRC-000041", "note": "Wikipedia 'Inequality of arithmetic and geometric means': 'The simplest non-trivial case is for two non-negative numbers x and y, that is, (x+y)/2 ≥ √(xy) with equality if and only if x = y. This follows from the fact that the square of a real number is always non-negative' — 0 ≤ (x−y)² = (x+y)² − 4xy, then take square roots and divide by 2. Brilliant gives the same proof as (√x − √y)² ≥ 0."},
            {"value": "absent", "evidence_ref": None, "note": "Cauchy's Cours d'analyse (1821) gave the general proof, but it is a book predating the modern peer-review system and is not among this record's verified sources as a journal publication; the record cites an encyclopedia article and the Brilliant exposition, so no peer-reviewed journal publication is claimed. Its authority is the literature record itself."},
            {"value": "present", "evidence_ref": "MN-VRF-000017", "note": "Formalised in Mathlib as Real.geom_mean_le_arith_mean2_weighted (Mathlib/Analysis/MeanInequalities.lean:389: p₁^w₁ · p₂^w₂ ≤ w₁p₁ + w₂p₂). The VerifyClassics example proves the classical form √(ab) ≤ (a+b)/2 from it at weights 1/2, 1/2 via Real.sqrt_eq_rpow and Real.mul_rpow. Local MATHNET replay: type-checked against the Mathlib v4.36.0 pre-built cache, exit 0, standard axioms only; upstream proofs not recompiled from source."},
            {"value": "present", "evidence_ref": "MN-PRF-000026", "note": "Cauchy's forward–backward induction (MN-PRF-000026) proves the general n-variable inequality by a genuinely different route — induction on the number of variables, with no appeal to (√a − √b)² beyond the base case — documented by Brilliant (MN-SRC-000042) and Wikipedia (MN-SRC-000041). (No independent re-run of MATHNET's own Lean check exists yet — backlog MN-BL-11.)"},
            "None in the discovery — the two-variable case is implicit in Euclid (Elements V.25) and the general proof is Cauchy's (1821). AI formalisation of a classic like this would be translation work, not a new discovery, and none is claimed here."),
        "ai_contribution": ai_main("MN-VRF-000017", "Absent — human discovery (Euclid V.25 implicit; Cauchy 1821)."),
        "ancestry_logical": [
            {"title": "Squares are non-negative", "kind": "text", "desc": "For any real number t, t² ≥ 0. Applied to t = √a − √b (real because a, b ≥ 0)."},
            {"title": "Expand (√a − √b)²", "kind": "text", "desc": "(√a − √b)² = a − 2√(ab) + b, using √a√b = √(ab) for non-negative a, b."},
            {"title": "Rearrange and halve", "kind": "text", "desc": "a + b ≥ 2√(ab), so (a + b)/2 ≥ √(ab): arithmetic mean ≥ geometric mean."},
            {"title": "Equality case", "kind": "text", "desc": "Equality needs (√a − √b)² = 0, i.e. a = b — the square is the rectangle of least perimeter for its area."},
            {"title": "Theorem — AM–GM inequality", "kind": "theorem", "theorem_id": "MN-THM-000015", "desc": "The conclusion: √(ab) ≤ (a+b)/2 for a, b ≥ 0, equality iff a = b."},
        ],
        "ancestry_historical": [
            {"when": "c. 300 BCE", "title": "Implicit in Euclid V.25", "desc": "The simplest case of the inequality is implicit in Euclid's Elements, Book V, Proposition 25 (Wikipedia)."},
            {"when": "1821", "title": "Cauchy's general proof", "desc": "Augustin-Louis Cauchy proves the inequality for any number of terms by forward–backward induction in his Cours d'analyse (Note II, Theorem 17, pp. 457–459) — recorded as the independent route MN-PRF-000026."},
        ],
        "revision_history": rev("Cycle 20: admitted with the AM–GM Inequality (MN-THM-000015)."),
    },
    {
        "id": "MN-PRF-000026", "theorem_id": "MN-THM-000015",
        "title": "Cauchy's forward–backward induction", "route_class": "independent_route",
        "proof": [
            "<strong>Set up the induction that goes both ways.</strong> Let P(n) be AM–GM for n non-negative numbers. Ordinary induction (P(n) ⇒ P(n+1)) is awkward here; Cauchy instead proves three things: P(2) holds; P(n) ⇒ P(2n); and P(n) ⇒ P(n−1).",
            "<strong>Forward: double the variables.</strong> P(2) is the square proof: (x+y)/2 ≥ √(xy). Given P(n), split 2n numbers into two groups of n, apply P(n) to each group's mean, then P(2) to the two means: the overall mean is at least √((group means' product)) ≥ the 2n-th root of the full product. So P(n) ⇒ P(2n), and by repetition P holds for every power of two.",
            "<strong>Backward: step down one.</strong> Given P(n), prove P(n−1): adjoin an nth number equal to the arithmetic mean of the other n−1. The n-number mean then equals that same value, and P(n) rearranges to give P(n−1). So from each power of two the inequality descends to fill every gap below it.",
            "<strong>Every n is covered.</strong> Every positive integer lies between two powers of two: forward induction reaches the higher power, backward induction descends to n itself. Hence (x₁ + … + xₙ)/n ≥ ⁿ√(x₁···xₙ) for every n, with equality iff all xᵢ are equal — in particular the two-variable case √(ab) ≤ (a+b)/2.",
        ],
        "mistakes": "The backward step is where this proof is usually fumbled: the adjoined nth value must be the arithmetic mean of the other n−1 numbers (not 1, and not the geometric mean) — only then does the n-variable mean collapse to the (n−1)-variable mean so the inequality can be solved for the product. Skipping the backward step leaves only powers of two proved.",
        "technique": "forward–backward induction (Cauchy)",
        "author": ["MN-CON-000015"],
        "author_note": "Augustin-Louis Cauchy's proof, Cours d'analyse (1821), Note II, Theorem 17, pp. 457–459 (Wikipedia: 'It is essentially from Augustin Louis Cauchy and can be found in his Cours d'analyse'; Brilliant: 'We state the proof by Cauchy below', with the P(2) / P(n)⇒P(2n) / P(n)⇒P(n−1) structure).",
        "date": "1821",
        "publication_reference": ["MN-SRC-000042", "MN-SRC-000041"],
        "source_url": ["https://brilliant.org/wiki/arithmetic-mean-geometric-mean/", "https://en.wikipedia.org/wiki/Inequality_of_arithmetic_and_geometric_means"],
        "formalisation": None, "verification_status": "not_attempted",
        "human_review_status": "unreviewed", "status": "PROVED",
        "evidence": ev(
            {"value": "present", "evidence_ref": "MN-SRC-000042", "note": "Brilliant 'Arithmetic Mean - Geometric Mean': 'We state the proof by Cauchy below' — P(2) holds, P(n)⇒P(2n), P(n)⇒P(n−1), 'known as forward-backward induction', with both steps proved in full. Wikipedia's 'Proof by Cauchy using forward–backward induction' section attributes it to Cauchy's Cours d'analyse (1821)."},
            {"value": "absent", "evidence_ref": None, "note": "Cauchy's Cours d'analyse (1821) is a book predating the modern peer-review system; the verified sources here are expositions of it, not a peer-reviewed journal publication."},
            {"value": "absent", "evidence_ref": None, "note": "No separate formalisation of this route is recorded; the theorem's formal verification is recorded on the main proof (MN-PRF-000025) via MN-VRF-000017 (the Mathlib weighted declaration in fact generalises this route's conclusion)."},
            {"value": "present", "evidence_ref": "MN-PRF-000025", "note": "Independent of the square proof as a route to the general inequality: it inducts on the number of variables (forward to powers of two, backward down the gaps) instead of expanding one square. It proves the stronger n-variable statement, of which the two-variable case is P(2)."},
            "None."),
        "ai_contribution": AI_ALT,
        "ancestry_logical": [
            {"title": "Definition — induction", "kind": "concept", "concept_id": "c-induct", "desc": "Cauchy's variant: prove P(2), then P(n) ⇒ P(2n) (forward, reaching every power of two) and P(n) ⇒ P(n−1) (backward, filling the gaps)."},
            {"title": "Forward step P(n) ⇒ P(2n)", "kind": "text", "desc": "Apply P(n) to each half's mean, then the two-variable case to the two means, to bound the 2n-th root of the full product."},
            {"title": "Backward step P(n) ⇒ P(n−1)", "kind": "text", "desc": "Adjoin the arithmetic mean of the n−1 numbers as an nth value; P(n) then rearranges into P(n−1)."},
            {"title": "Theorem — AM–GM inequality", "kind": "theorem", "theorem_id": "MN-THM-000015", "desc": "The conclusion: AM ≥ GM for every n (hence √(ab) ≤ (a+b)/2), equality iff all numbers equal."},
        ],
        "ancestry_historical": [
            {"when": "1821", "title": "Cauchy's Cours d'analyse proof", "desc": "Cauchy proves AM–GM for any number of terms by forward–backward induction (Cours d'analyse, Note II, Theorem 17, pp. 457–459) — still the standard textbook proof of the general case."},
        ],
        "revision_history": rev("Cycle 20: admitted with the AM–GM Inequality (MN-THM-000015) as an independent route."),
    },
    {
        "id": "MN-PRF-000027", "theorem_id": "MN-THM-000016",
        "title": "The supremum proof — the main proof", "route_class": "main",
        "proof": [
            "<strong>Reduce to one crossing.</strong> Suppose f(a) < s < f(b) (the reversed case is symmetric, applying the argument to −f; the endpoint cases s = f(a) or s = f(b) are immediate). We find c with f(c) = s.",
            "<strong>Collect the points still below the target.</strong> Let S = {x ∈ [a, b] : f(x) < s}. S is non-empty (a ∈ S, since f(a) < s) and bounded above by b.",
            "<strong>Completeness supplies the crossing point.</strong> By completeness of ℝ, c = sup S exists — the least upper bound of S — and c ∈ [a, b]. This is the step that fails over ℚ: the supremum of a bounded set of rationals need not be rational.",
            "<strong>Continuity forces f(c) = s, from below.</strong> Points of S approach c from below (that is what supremum means), and f is below s at all of them; continuity at c gives f(c) ≤ s — the strict inequality weakens to ≤ in the limit.",
            "<strong>And from above.</strong> If f(c) < s, continuity would keep f below s on a whole interval [c, c+δ), putting points beyond c into S and contradicting c = sup S. So f(c) is not < s; with f(c) ≤ s, f(c) = s. Every intermediate value is taken.",
        ],
        "mistakes": "Two classic slips: arguing from the picture ('the graph must cross') without completeness — over ℚ, f(x) = x² on [0, 2] goes from 0 to 4 yet never equals 2, so the picture alone proves nothing; and concluding f(c) < s directly from f(x) < s on S — limits only preserve weak inequalities (f(c) ≤ s), so the second, from-above argument (continuity pushing S past c) is essential.",
        "technique": "supremum / completeness argument",
        "author": ["MN-CON-000016"],
        "author_note": "The supremum proof is the standard modern form of Bolzano's 1817 argument: Bolzano's Rein analytischer Beweis proved that between opposite-sign values a real root lies, using a greatest-lower-bound principle. UCLA's notes (Theorem 26.1) prove it via x := sup{z ∈ [a,b] : f(z) ≤ y}; Wikipedia's Proof version A is the same completeness argument.",
        "date": "1817",
        "publication_reference": ["MN-SRC-000044", "MN-SRC-000045"],
        "source_url": ["https://www.math.ucla.edu/~biskup/131bh.1.26s/PDFs/ch26.pdf", "https://dml.cz/handle/10338.dmlcz/400016"],
        "formalisation": "MN-FML-000017", "verification_status": "verified",
        "human_review_status": "unreviewed", "status": "PROVED",
        "evidence": ev(
            {"value": "present", "evidence_ref": "MN-SRC-000044", "note": "UCLA MATH 131BH Ch. 26, Theorem 26.1: 'a continuous function on a bounded closed interval achieves all values between the values at the endpoints', proved by x := sup{z ∈ [a,b] : f(z) ≤ y} with continuity giving f(x) ≤ y and the supremum definition excluding f(x) < y. Bolzano's 1817 primary source (MN-SRC-000045) states the opposite-sign root form in its title."},
            {"value": "absent", "evidence_ref": None, "note": "Bolzano's 1817 Rein analytischer Beweis is a book (Gottlieb Haase, Prague) from before the modern peer-review system, and this record's other verified sources are lecture notes and an encyclopedia article — no peer-reviewed journal publication is claimed. Its authority is the literature record itself."},
            {"value": "present", "evidence_ref": "MN-VRF-000018", "note": "Formalised in Mathlib as intermediate_value_Icc (Mathlib/Topology/Order/IntermediateValue.lean:586: Icc (f a) (f b) ⊆ f '' Icc a b for f continuous on Icc a b), instantiated at ℝ in VerifyClassics.lean. Local MATHNET replay: type-checked against the Mathlib v4.36.0 pre-built cache, exit 0, standard axioms only; upstream proofs not recompiled from source."},
            {"value": "present", "evidence_ref": "MN-PRF-000028", "note": "The bisection proof (MN-PRF-000028) reaches the crossing point by a genuinely different route — nested halving intervals converging to c instead of a single supremum — documented as a distinct proof (Remark 26.2) in the same UCLA notes. (No independent re-run of MATHNET's own Lean check exists yet — backlog MN-BL-11.)"},
            "None in the discovery — the theorem is Bolzano's, 1817. AI formalisation of a classic like this would be translation work, not a new discovery, and none is claimed here."),
        "ai_contribution": ai_main("MN-VRF-000018", "Absent — human discovery, 1817."),
        "ancestry_logical": [
            {"title": "Continuity & completeness", "kind": "concept", "concept_id": "c-cont", "desc": "The two ingredients: f has no jumps (continuity), and ℝ has no gaps — every bounded set has a supremum (completeness)."},
            {"title": "The set below the target", "kind": "text", "desc": "S = {x ∈ [a,b] : f(x) < s} is non-empty (a ∈ S) and bounded above by b."},
            {"title": "Supremum exists", "kind": "text", "desc": "Completeness gives c = sup S ∈ [a,b] — the boundary point where f stops being below s. Over ℚ this point can be missing."},
            {"title": "Continuity pins f(c) = s", "kind": "text", "desc": "From below, continuity gives f(c) ≤ s; from above, f(c) < s would push S past c, contradicting the supremum. Hence f(c) = s."},
            {"title": "Theorem — intermediate value theorem", "kind": "theorem", "theorem_id": "MN-THM-000016", "desc": "The conclusion: every s between f(a) and f(b) is f(c) for some c ∈ [a,b]."},
        ],
        "ancestry_historical": [
            {"when": "1817", "title": "Bolzano's analytic proof", "desc": "Bernard Bolzano's Rein analytischer Beweis (Gottlieb Haase, Prague, 1817) proves purely analytically that between two values giving opposite-sign results a real root lies — the first rigorous proof, resting on a least-upper-bound principle (MN-SRC-000045)."},
            {"when": "unknown", "title": "The modern supremum form", "desc": "The textbook proof via c = sup{x : f(x) < s} (UCLA MATH 131BH Theorem 26.1; Wikipedia Proof version A) is Bolzano's completeness idea in modern dress; attributions to Weierstrass are also made (UCLA notes)."},
        ],
        "revision_history": rev("Cycle 20: admitted with the Intermediate Value Theorem (MN-THM-000016)."),
    },
    {
        "id": "MN-PRF-000028", "theorem_id": "MN-THM-000016",
        "title": "The bisection proof", "route_class": "independent_route",
        "proof": [
            "<strong>Halve the interval, keep the crossing.</strong> Start with [a₀, b₀] = [a, b] and f(a) < s < f(b) (other cases are symmetric or immediate). Look at the midpoint m = (a₀ + b₀)/2: if f(m) = s, done; if f(m) < s, keep the right half [m, b₀]; if f(m) > s, keep the left half [a₀, m].",
            "<strong>Repeat.</strong> Each step produces [aₙ, bₙ] with f(aₙ) < s < f(bₙ) and length bₙ − aₙ = (b − a)/2ⁿ — the sign change is preserved while the interval halves. Either some midpoint hits s exactly, or the process never stops.",
            "<strong>The intervals close on one point.</strong> (aₙ) increases, (bₙ) decreases, both stay in [a, b], and bₙ − aₙ → 0 — so by completeness (bounded monotone sequences converge) both tend to a common limit c ∈ [a, b]. Over ℚ this limit could be irrational and missing from the domain.",
            "<strong>Continuity finishes it.</strong> f(aₙ) → f(c) and f(bₙ) → f(c) by continuity at c. Every f(aₙ) is < s, so f(c) ≤ s; every f(bₙ) is > s, so f(c) ≥ s. Hence f(c) = s — the strict inequalities become weak ones in the limit, and together they pin the value.",
        ],
        "mistakes": "The slip to avoid is concluding f(c) < s (or > s) from one sequence alone: strict inequalities weaken to ≤ / ≥ in limits, so neither sequence settles it — both are needed, squeezing f(c) to s. A second slip is forgetting completeness: the nested intervals converge in ℝ, but over ℚ their common limit may not exist in the domain.",
        "technique": "bisection (nested intervals)",
        "author": "unknown",
        "author_note": "Standard alternative proof, documented as a distinct route in UCLA MATH 131BH Ch. 26, Remark 26.2 ('Another way to prove Theorem 26.1 would be to imitate the proof of the Bolzano-Weierstrass theorem' — recursive halving with f(a_n) ≤ y ≤ f(b_n)). It is also the basis of the bisection root-finding algorithm. No single traceable author is claimed.",
        "date": "unknown",
        "publication_reference": ["MN-SRC-000044"],
        "source_url": ["https://www.math.ucla.edu/~biskup/131bh.1.26s/PDFs/ch26.pdf"],
        "formalisation": None, "verification_status": "not_attempted",
        "human_review_status": "unreviewed", "status": "PROVED",
        "evidence": ev(
            {"value": "present", "evidence_ref": "MN-SRC-000044", "note": "UCLA MATH 131BH Ch. 26, Remark 26.2: recursive bisection defining sequences a_n, b_n with a_n ≤ a_{n+1} ≤ b_{n+1} ≤ b_n, b_{n+1} − a_{n+1} = (1/2)(b_n − a_n) and f(a_n) ≤ y ≤ f(b_n); 'As both sequences converge to the same x ∈ [a,b], continuity of f tells us (by a Squeeze Theorem argument) that y = f(x).'"},
            {"value": "absent", "evidence_ref": None, "note": "Lecture-notes literature, not a journal publication."},
            {"value": "absent", "evidence_ref": None, "note": "No separate formalisation of this route is recorded; the theorem's formal verification is recorded on the main proof (MN-PRF-000027) via MN-VRF-000018."},
            {"value": "present", "evidence_ref": "MN-PRF-000027", "note": "Independent of the supremum route: it constructs the crossing point as the common limit of nested intervals rather than as a least upper bound — a constructive approximation (the bisection algorithm) instead of a single completeness appeal, though completeness still underwrites the limit's existence."},
            "None."),
        "ai_contribution": AI_ALT,
        "ancestry_logical": [
            {"title": "Continuity & completeness", "kind": "concept", "concept_id": "c-cont", "desc": "Continuity preserves the sign change in the limit; completeness makes the nested intervals converge to a point of [a,b]."},
            {"title": "Halve and keep the sign change", "kind": "text", "desc": "At each midpoint, keep the half whose endpoints still straddle s: f(aₙ) < s < f(bₙ), with length (b−a)/2ⁿ."},
            {"title": "Nested intervals converge", "kind": "text", "desc": "aₙ ↑ and bₙ ↓ with bₙ − aₙ → 0, so both converge to a common c ∈ [a,b] (completeness)."},
            {"title": "Theorem — intermediate value theorem", "kind": "theorem", "theorem_id": "MN-THM-000016", "desc": "The conclusion: continuity gives f(c) ≤ s and f(c) ≥ s, hence f(c) = s."},
        ],
        "ancestry_historical": [
            {"when": "unknown", "title": "The bisection proof", "desc": "Standard alternative proof by successive bisection, doubling as the bisection root-finding algorithm; documented as Remark 26.2 in UCLA's MATH 131BH notes. Date of first use unknown."},
        ],
        "revision_history": rev("Cycle 20: admitted with the Intermediate Value Theorem (MN-THM-000016) as an independent route."),
    },
]

# ----------------------------------------------------------- formal proofs
def fml(id_, proof_id, lean_source, decl, file_, line, note, vrf, reason):
    return {
        "id": id_, "proof_id": proof_id, "lean_source": lean_source,
        "mathlib_declaration": decl, "mathlib_file": file_, "mathlib_line": line,
        "mathlib_line_note": note, "lean_version": "4.36.0",
        "mathlib_version": "v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)",
        "dependencies": ["Mathlib v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)"],
        "verification_logs": [vrf], "verification_status": "verified",
        "axioms_used": list(AX3), "author": [AGT],
        "author_note": "Formalisation written by a Muse AI subagent (Banzai) as an application of the named Mathlib declaration — translation of an existing result, not a discovery. axioms_used is set from the direct type-check of VerifyClassics.lean (6 Dec 2026, exit 0) and corrected to the pipeline run's actual values by the mint step if they differ.",
        "date": DATE, "status": "FORMALLY VERIFIED", "revision_history": rev(reason),
    }

formal_proofs = [
    fml("MN-FML-000015", "MN-PRF-000023",
        "example : ¬ Summable (fun n => 1 / n : ℕ → ℝ) := Real.not_summable_one_div_natCast",
        "Real.not_summable_one_div_natCast", "Mathlib/Analysis/PSeries.lean", 355,
        "Statement: theorem not_summable_one_div_natCast : ¬Summable (fun n => 1 / n : ℕ → ℝ) (doc comment: 'Harmonic series is not unconditionally summable.'). The companion Real.tendsto_sum_range_one_div_nat_succ_atTop, same file line 359 (doc comment: '**Divergence of the Harmonic Series**'), states Tendsto (fun n => ∑ i ∈ Finset.range n, (1 / (i + 1) : ℝ)) atTop atTop — the partial sums tend to infinity; Mathlib derives it from not_summable_one_div_natCast, which is therefore the primary declaration used here.",
        "MN-VRF-000016", "Cycle 20: admitted with Divergence of the Harmonic Series (MN-THM-000014) — exact application of Real.not_summable_one_div_natCast."),
    fml("MN-FML-000016", "MN-PRF-000025",
        "example (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) : Real.sqrt (a * b) ≤ (a + b) / 2 := by\n  have h := Real.geom_mean_le_arith_mean2_weighted (w₁ := (1 : ℝ) / 2) (w₂ := (1 : ℝ) / 2) (p₁ := a) (p₂ := b) (by norm_num) (by norm_num) ha hb (by norm_num)\n  calc Real.sqrt (a * b) = a ^ ((1 : ℝ) / 2) * b ^ ((1 : ℝ) / 2) := by\n        rw [Real.sqrt_eq_rpow, Real.mul_rpow ha hb]\n    _ ≤ (1 : ℝ) / 2 * a + (1 : ℝ) / 2 * b := h\n    _ = (a + b) / 2 := by ring",
        "Real.geom_mean_le_arith_mean2_weighted", "Mathlib/Analysis/MeanInequalities.lean", 389,
        "Statement: theorem geom_mean_le_arith_mean2_weighted {w₁ w₂ p₁ p₂ : ℝ} (hw₁ : 0 ≤ w₁) (hw₂ : 0 ≤ w₂) (hp₁ : 0 ≤ p₁) (hp₂ : 0 ≤ p₂) (hw : w₁ + w₂ = 1) : p₁ ^ w₁ * p₂ ^ w₂ ≤ w₁ * p₁ + w₂ * p₂. The example proves the CLASSICAL form √(ab) ≤ (a+b)/2 from it at w₁ = w₂ = 1/2: Real.sqrt_eq_rpow (√x = x^(1/(2:ℝ)), Mathlib/Analysis/SpecialFunctions/Pow/Real.lean:990) and Real.mul_rpow ((x*y)^z = x^z * y^z for 0 ≤ x, 0 ≤ y, same file line 476) convert √(a*b) to a^(1/2) * b^(1/2), and ring closes (1/2)a + (1/2)b = (a+b)/2. The classical-form derivation compiled (Cycle 20 direct type-check, exit 0) — the weighted-form fallback was not needed. NOT the NNReal version (MeanInequalities.lean:364) and NOT the ENNReal version (line 461).",
        "MN-VRF-000017", "Cycle 20: admitted with the AM–GM Inequality (MN-THM-000015) — classical √(ab) ≤ (a+b)/2 derived from Real.geom_mean_le_arith_mean2_weighted at weights 1/2, 1/2."),
    fml("MN-FML-000017", "MN-PRF-000027",
        "example {a b : ℝ} (hab : a ≤ b) {f : ℝ → ℝ} (hf : ContinuousOn f (Set.Icc a b)) : Set.Icc (f a) (f b) ⊆ f '' Set.Icc a b := intermediate_value_Icc hab hf",
        "intermediate_value_Icc", "Mathlib/Topology/Order/IntermediateValue.lean", 586,
        "Statement: theorem intermediate_value_Icc {a b : α} (hab : a ≤ b) {f : α → δ} (hf : ContinuousOn f (Icc a b)) : Icc (f a) (f b) ⊆ f '' Icc a b (doc comment: '**Intermediate Value Theorem** for continuous functions on closed intervals, case f a ≤ t ≤ f b'). The declaration is general (α a conditionally complete linear order with the order topology, δ a linear order with the order topology); the example instantiates it at ℝ → ℝ. NOT intermediate_value_Icc' (same file, line 592 — the f a ≥ t ≥ f b case) and NOT intermediate_value_uIcc (the unordered case).",
        "MN-VRF-000018", "Cycle 20: admitted with the Intermediate Value Theorem (MN-THM-000016) — intermediate_value_Icc instantiated at ℝ."),
]

# -------------------------------------------------------------- concept
concepts = [
    {"id": "c-cont", "label": "Continuity & completeness", "sub": "definitions",
     "definition": "Continuity: a function with no jumps — small changes in input give small changes in output. Completeness: the real numbers have no gaps — every non-empty bounded set of reals has a least upper bound (supremum). Together they are why a continuous graph cannot skip a height.",
     "x": 450, "y": 60,
     "note": "Definition node — see c-prime note. Added Cycle 20 for the Intermediate Value Theorem (MN-THM-000016), whose proof needs both continuity and completeness. x/y are provisional staging coordinates; the Cycle 20 graph layout (WS-D) owns final placement.",
     "revision_history": rev("Cycle 20: new concept for the Intermediate Value Theorem (MN-THM-000016).")},
]

# ------------------------------------------------------------ dependencies
dependencies = [
    {"id": "MN-DEP-000023", "from_id": "MN-THM-000014", "from_kind": "theorem",
     "to_id": "c-induct", "to_kind": "concept", "relationship": "proves_using",
     "date_established": "c. 1350", "author": ["MN-CON-000014"], "source": "MN-SRC-000038",
     "confidence": "inferred_from_source",
     "notes": "Oresme's grouping proof establishes the bound S_{2^k} ≥ 1 + k/2 for every positive integer k (Wikipedia; OpenStax: 'S_{2^k} > 1 + k/2 for all positive integers k') — proved block by block, each doubling block adding at least another 1/2, which is induction on the number of blocks. Confidence is inferred_from_source, not traced: the sources state the all-k bound and the block argument, but do not use the word 'induction' for this proof (the induction reading is MATHNET's, made explicit here).",
     "revision_history": rev("Cycle 20: admitted with Divergence of the Harmonic Series (MN-THM-000014).")},
    {"id": "MN-DEP-000024", "from_id": "MN-THM-000016", "from_kind": "theorem",
     "to_id": "c-cont", "to_kind": "concept", "relationship": "depends_on",
     "date_established": "1817", "author": ["MN-CON-000016"], "source": "MN-SRC-000043",
     "confidence": "traced",
     "notes": "The IVT depends on both halves of c-cont: continuity of f (no jumps to skip a value) and completeness of ℝ (the supremum c = sup{x : f(x) < s} exists). Wikipedia: 'The theorem depends on, and is equivalent to, the completeness of the real numbers' and its Proof version A derives the crossing point from completeness ('by completeness, the supremum c = sup S exists'). Over ℚ the theorem fails (x² on [0,2] never equals 2) — the dependence is genuine, not decorative.",
     "revision_history": rev("Cycle 20: admitted with the Intermediate Value Theorem (MN-THM-000016).")},
]

# --------------------------------------------------------------- pathways
pth = {p["id"]: p for p in MODEL["pathways"]}
p2 = json.loads(json.dumps(pth["MN-PTH-000002"]))
p2["steps"] = p2["steps"] + ["MN-THM-000015"]
p3 = json.loads(json.dumps(pth["MN-PTH-000003"]))
p3["steps"] = p3["steps"] + ["MN-THM-000014"]
p4 = {"id": "MN-PTH-000004", "title": "Level 4 — Real Analysis", "discipline": "analysis",
      "level": 4, "steps": ["MN-THM-000016"], "prerequisites": ["MN-PTH-000003"],
      "author": ["MN-CON-000001"], "status": "PROVED",
      "revision_history": rev("Cycle 20: new Level 4 pathway for the Intermediate Value Theorem (MN-THM-000016); prerequisites chain from MN-PTH-000003 as MN-PTH-000003 chains from MN-PTH-000002.")}
pathways_updated = [p2, p3, p4]

# ----------------------------------------------------------- PRF-000012
prf12 = [r for r in MODEL["proofs"] if r["id"] == "MN-PRF-000012"][0]
anc_l = json.loads(json.dumps(prf12["ancestry_logical"]))
anc_l[0] = {"title": "Definition of similar triangles (Euclid, Book VI)", "kind": "text",
            "desc": "Euclid's Book VI theory of similarity, now sourced (MN-SRC-000046): VI.4 proves the sides about the equal angles of equiangular triangles proportional; VI.8 proves the triangles cut off by the perpendicular from the right angle are similar to the whole triangle and to one another; VI.31 uses exactly this to prove the generalised Pythagoras. Joyce's VI.8 Guide: 'This proposition may be used to give an alternate proof of proposition I.47.'"}
anc_h = json.loads(json.dumps(prf12["ancestry_historical"])) + [
    {"when": "c. 300 BCE", "title": "Euclid, Elements Book VI (VI.4, VI.8, VI.31)",
     "desc": "Book VI develops similarity: VI.4 (proportional sides in equiangular triangles), VI.8 (the altitude from the right angle creates triangles similar to the whole and to each other — the exact step this proof uses), and VI.31 (the figure on the hypotenuse equals the sum of the similar figures on the legs — the generalised Pythagoras, proved by dropping the perpendicular AD and adding the proportions). Source: MN-SRC-000046 (Joyce edition, verified live 6 Dec 2026)."}]
prf000012_update = {
    "record_id": "MN-PRF-000012",
    "fields_to_replace": {
        "publication_reference": ["MN-SRC-000002", "MN-SRC-000046"],
        "source_url": ["https://webspace.ship.edu/mrcohe/inside-out/vu1/d_joyce/elements/bookI/propI47.html",
                       "https://math.clarku.edu/~djoyce/java/elements/bookVI/propVI31.html",
                       "https://webspace.ship.edu/mrcohe/inside-out/vu1/d_joyce/elements/bookVI/propVI8.html",
                       "https://webspace.ship.edu/mrcohe/inside-out/vu1/d_joyce/elements/bookVI/propVI4.html"],
        "ancestry_logical": anc_l,
        "ancestry_historical": anc_h,
    },
    "note": "MN-BL-07 remainder: MN-PRF-000012 previously cited only Joyce I.47 (MN-SRC-000002) while resting on Book VI similarity theory flagged as an unmodelled dependency. MN-SRC-000046 (Joyce Book VI: VI.4, VI.8, VI.31, verified live 6 Dec 2026) now sources that dependence: VI.8 is the altitude-similarity step itself, VI.31 carries the similar-triangles proof of the generalised Pythagoras, and VI.4 underwrites the proportionality of similar triangles. The ancestry_logical first entry no longer calls Book VI unmodelled; an ancestry_historical entry dates the dependence to Euclid. No other field changes (proof text, evidence and status stand — the route was already PROVED; this sources its ancestry).",
}

bundle = {
    "theorems": theorems, "proofs": proofs, "formal_proofs": formal_proofs,
    "sources": sources, "contributors": contributors, "dependencies": dependencies,
    "concepts": concepts, "pathways_updated": pathways_updated,
    "prf000012_update": prf000012_update, "vrf_mints": [],
    "bundle_notes": {
        "short_labels": {
            "harmonic": "Divergence of the Harmonic Series",
            "am-gm": "AM–GM Inequality",
            "ivt": "Intermediate Value Theorem",
            "note": "SHORT_LABEL is derived from the theorem title by the generator (override only for titles containing ', by '); all three titles are already graph-short, so the proposed short labels equal the titles — no override needed.",
        },
        "counts": {"theorems": 3, "proofs": 6, "formal_proofs": 3, "sources": 9,
                   "contributors": 3, "dependencies": 2, "concepts": 1,
                   "pathways_updated": 3, "vrf_mints": 3},
        "am_gm_edges": "No MN-DEP edge for MN-THM-000015: the main (square) proof uses no named concept in the model, and a theorem-level edge to c-induct would misstate the main route. Cauchy's induction is recorded where it belongs — in MN-PRF-000026's ancestry_logical (concept c-induct, sourced by MN-SRC-000042) — without a graph edge. Standing alone is the honest graph state.",
        "am_gm_formal": "Classical form √(ab) ≤ (a+b)/2 proved from Real.geom_mean_le_arith_mean2_weighted at w₁=w₂=1/2 via Real.sqrt_eq_rpow + Real.mul_rpow; compiled exit 0 — weighted fallback NOT used.",
        "pathway_rule_check": "New theorems have no theorem prerequisites (prerequisites []), so pathway order cannot violate the prerequisite-earlier rule. MN-PTH-000002 += MN-THM-000015 (level 2) at the end; MN-PTH-000003 += MN-THM-000014 (level 3) at the end; new MN-PTH-000004 (level 4) steps [MN-THM-000016], prerequisites [MN-PTH-000003], mirroring the existing chain PTH-000003 → PTH-000002 → PTH-000001.",
        "src000008_update_needed": "Coordinator: MN-SRC-000008 (Mathlib) supports_theorems must gain MN-THM-000014/15/16 at integration (all three status_sources cite it), as in Cycle 19.",
        "verify_pin_update_needed": "Coordinator: environment.verify_file_sha256 must be updated to the new VerifyClassics.lean SHA (see admissions-notes.md) at integration; the pipeline run in lean-test/runs/ was produced against a staged model copy carrying that pin + the three new formal_proofs (canonical model untouched by WS-A).",
    },
}

out = HERE / "admissions-bundle.json"
out.write_text(json.dumps(bundle, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"wrote {out}")
for k in ("theorems", "proofs", "formal_proofs", "sources", "contributors", "dependencies", "concepts", "pathways_updated"):
    print(k, len(bundle[k]))
