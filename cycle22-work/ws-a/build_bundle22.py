#!/usr/bin/env python3
"""Cycle 22 WS-A: build admissions-bundle.json (disk-only).

Re-runnable: reads cycle22-work/ws-b/divalg-example.final.txt and
cycle22-work/ws-b/axioms-observed.json when present (WS-B owns
them); otherwise uses the WS-A proposal + standard axiom bounds
and reports PENDING items. Final bundle must be rebuilt after
WS-B lands so FML lean_source/axioms equal WS-B's observed text.
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
BASE = json.loads((ROOT / "cycle22-work/base-model-cycle21.json")
                  .read_text(encoding="utf-8"))

PENDING = []

def rev(reason):
    return [{"version": 1, "date": "2026-12-06",
             "by": "MN-AGT-000001", "reason": reason,
             "changes": "Created."}]

WO_LEAN = ("example {s : Set ℕ} (hs : s.Nonempty) :\n"
           "    ∃ a ∈ s, ∀ x ∈ s, a ≤ x := by\n"
           "  classical\n"
           "  exact ⟨Nat.find hs, Nat.find_spec hs, "
           "fun x hx => Nat.find_min' hs hx⟩")
COMP_LEAN = ("example {s : Set ℝ} (hs : s.Nonempty) "
             "(hb : BddAbove s) :\n"
             "    ∃ x, IsLUB s x :=\n"
             "  Real.exists_isLUB hs hb")
ARCH_LEAN = ("example (x : ℝ) : ∃ n : ℕ, x < n :=\n"
             "  exists_nat_gt x")
BW_LEAN = ("example {s : Set ℝ} (hs : Bornology.IsBounded s)\n"
           "    {x : ℕ → ℝ} (hx : ∀ n, x n ∈ s) :\n"
           "    ∃ a ∈ closure s, ∃ φ : ℕ → ℕ, StrictMono φ ∧\n"
           "      Filter.Tendsto (x ∘ φ) Filter.atTop (nhds a) :=\n"
           "  tendsto_subseq_of_bounded hs hx")

final_path = ROOT / "cycle22-work/ws-b/divalg-example.final.txt"
if final_path.is_file():
    DIV_LEAN = final_path.read_text(encoding="utf-8").strip("\n")
    DIV_LEAN_SRC = "WS-B final (divalg-example.final.txt)"
else:
    DIV_LEAN = (HERE / "divalg-example.lean.txt") \
        .read_text(encoding="utf-8").strip("\n")
    DIV_LEAN_SRC = "WS-A proposal (WS-B final pending)"
    PENDING.append("divalg final text (ws-b/divalg-example.final.txt)")

ax_path = ROOT / "cycle22-work/ws-b/axioms-observed.json"
AXOBS = {}
if ax_path.is_file():
    AXOBS = json.loads(ax_path.read_text(encoding="utf-8"))
else:
    PENDING.append("axioms-observed.json (WS-B)")

def ax_for(decl, default):
    v = AXOBS.get(decl)
    return list(v) if v is not None else list(default)

STD3 = ["propext", "Classical.choice", "Quot.sound"]
MLV = "v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)"

# ---------------- sources ----------------
def src(id_, type_, title, authors, pubref, url, date, party,
        verified, supports, stype, note, thm_label):
    return {"id": id_, "type": type_, "title": title,
            "authors": authors, "publication_reference": pubref,
            "source_url": url, "date": date,
            "peer_reviewed": "no", "source_party": party,
            "verified_live": verified, "supports_theorems": supports,
            "source_type": stype, "note": note,
            "revision_history": rev(
                f"Cycle 22: admitted with the {thm_label}.")}

sources = [
 src("MN-SRC-000059", "other", "Wikipedia — Well-ordering principle",
     ["unknown"],
     "Wikipedia, 'Well-ordering principle' — statement for the "
     "nonnegative integers, derivation from mathematical induction "
     "in Peano arithmetic, smallest-counterexample proof form, "
     "prime-factorisation and summation applications",
     "https://en.wikipedia.org/wiki/Well-ordering_principle",
     "unknown", "Wikipedia community",
     "2026-12-06 (fetched live, Cycle 22: statement verified — "
     "'the well-ordering principle states that every non-empty "
     "subset of nonnegative integers contains a least element'; "
     "induction derivation verified — 'in Peano arithmetic … the "
     "principle is derived from the principle of mathematical "
     "induction, which is itself taken as basic'; "
     "smallest-counterexample form verified — 'the set of "
     "counterexamples is non-empty and thus contains a smallest "
     "counterexample … This mode of argument is the "
     "contrapositive of proof by complete induction')",
     ["MN-THM-000022"], "wiki",
     "Encyclopedia exposition with references (Apostol 1976, "
     "Introduction to Analytic Number Theory, p. 13). Not "
     "peer-reviewed; used for the statement, the "
     "induction-derivation status and the "
     "smallest-counterexample proof form.",
     "Well-Ordering Principle (MN-THM-000022)"),
 src("MN-SRC-000060", "other",
     "Brilliant — The Well-ordering Principle",
     ["unknown"],
     "Brilliant.org wiki, 'The Well-ordering Principle' — "
     "statement, uses in proofs by contradiction, equivalence "
     "with induction (both directions), well-ordering theorem "
     "disambiguation",
     "https://brilliant.org/wiki/the-well-ordering-principle/",
     "2019", "Brilliant",
     "2026-12-06 (fetched live, Cycle 22: statement verified — "
     "'Every nonempty subset S of the positive integers has a "
     "least element'; failure cases verified — 'not true for "
     "subsets of the integers (in which there are arbitrarily "
     "small negative numbers) or the positive real numbers (in "
     "which there are elements arbitrarily close to zero)'; "
     "equivalence verified — 'First, here is a proof of the "
     "well-ordering principle using induction' by strong "
     "induction on the complement, and conversely induction "
     "from well-ordering via the least counterexample; page "
     "states Updated: 2019-01-08)",
     ["MN-THM-000022"], "wiki",
     "Expository wiki (archived resource). Not peer-reviewed; "
     "second independent party for the statement and the "
     "recorded main proof (induction ⟹ well-ordering).",
     "Well-Ordering Principle (MN-THM-000022)"),
 src("MN-SRC-000061", "other", "Wikipedia — Euclidean division",
     ["unknown"],
     "Wikipedia, 'Euclidean division' — division theorem "
     "(existence and uniqueness), history (Euclid and repeated "
     "subtraction), minimal-remainder proof and uniqueness "
     "proof, Euclidean algorithm and modulo operation",
     "https://en.wikipedia.org/wiki/Euclidean_division",
     "unknown", "Wikipedia community",
     "2026-12-06 (fetched live, Cycle 22: statement verified — "
     "'Given two integers a and b, with b≠0, there exist unique "
     "integers q and r such that a=bq+r and 0≤r<|b|'; history "
     "verified — 'Although \"Euclidean division\" is named "
     "after Euclid, it seems that he did not know the existence "
     "and uniqueness theorem, and that the only computation "
     "method that he knew was the division by repeated "
     "subtraction'; existence verified — 'Let q and r be such "
     "a pair of numbers for which r is nonnegative and "
     "minimal' and 'Other proofs use the well-ordering "
     "principle'; uniqueness verified — 'b(q−q′)=r′−r … "
     "|r′−r|<|b| … r′−r=0')",
     ["MN-THM-000023"], "wiki",
     "Encyclopedia exposition with references (Burton 2010, "
     "Elementary Number Theory, pp. 17–19 for the division "
     "theorem). Not peer-reviewed; used for the statement, "
     "both recorded proof ideas (minimal remainder / "
     "well-ordering, subtraction uniqueness) and the Euclid "
     "history.",
     "Division Algorithm (MN-THM-000023)"),
 src("MN-SRC-000062", "lecture_notes",
     "Lutz, Number Theory Notes (University of Oklahoma) — "
     "The Division Algorithm & Euclidean Algorithm",
     ["Andrew Lutz"],
     "University of Oklahoma number theory notes (Andrew Lutz, "
     "Summer 2016): The Division Algorithm, The Euclidean "
     "Algorithm, Bézout's Identity and the Extended Euclidean "
     "Algorithm, Mathematical Induction (first and second "
     "principles)",
     "https://math.ou.edu/~alutz/andrews-notes-0617.pdf",
     "2016", "Andrew Lutz / University of Oklahoma",
     "2026-12-06 (fetched live, Cycle 22: statement verified — "
     "'The division algorithm for integers says the following: "
     "Given two positive integers a and b … there exists unique "
     "integers q and r such that a = qb + r where 0 ≤ r < |b|' "
     "(PDF text extraction garbles the ≠ and |·| glyphs; "
     "statement read in context); example verified — 'Given "
     "a = 18 and b = 4, we can write 18 = 4 · 4 + 2'; "
     "Euclidean-algorithm link verified — 'The Euclidean "
     "algorithm uses the division algorithm for integers "
     "repeatedly'; Bézout link verified — 'The proof of "
     "Bezout's identity also follows from the extended "
     "Euclidean algorithm'; strong induction verified — 'The "
     "Second Principle of Mathematical Induction … is also "
     "sometimes called strong induction')",
     ["MN-THM-000023"], "lecture_notes",
     "University course notes. Not peer-reviewed; second "
     "independent party for the statement, and the traced "
     "source for the Bézout → Division Algorithm edge and the "
     "strong-induction independent route.",
     "Division Algorithm (MN-THM-000023)"),
 src("MN-SRC-000063", "other",
     "Wikipedia — Least-upper-bound property",
     ["unknown"],
     "Wikipedia, 'Least-upper-bound property' — statement for "
     "ℝ, Dedekind completeness, proof using Cauchy sequences, "
     "applications (intermediate value theorem, "
     "Bolzano–Weierstrass theorem), Bolzano 1817 history",
     "https://en.wikipedia.org/wiki/Least-upper-bound_property",
     "unknown", "Wikipedia community",
     "2026-12-06 (fetched live, Cycle 22: statement verified — "
     "'Every non-empty subset M of the real numbers R which is "
     "bounded from above has a least upper bound' and 'any "
     "non-empty set of real numbers that has an upper bound "
     "must have a least upper bound in real numbers'; ℚ failure "
     "verified — '{x∈Q : x²≤2} … does not have a least upper "
     "bound in Q (since the square root of two is irrational)'; "
     "history verified — 'The importance of the "
     "least-upper-bound property was first recognized by "
     "Bernard Bolzano in his 1817 paper Rein analytischer "
     "Beweis'; applications verified — 'It can be used to "
     "prove many of the fundamental results of real analysis, "
     "such as the intermediate value theorem, the "
     "Bolzano–Weierstrass theorem')",
     ["MN-THM-000024"], "wiki",
     "Encyclopedia exposition with references. Not "
     "peer-reviewed; used for the statement, the Bolzano 1817 "
     "credit, the Cauchy-sequence proof form and the IVT / "
     "Bolzano–Weierstrass applications behind two dependency "
     "edges.",
     "Completeness of the Real Numbers (MN-THM-000024)"),
 src("MN-SRC-000064", "book",
     "Dumas & McCarthy, Transition to Higher Mathematics — "
     "§8.5 The Least Upper Bound Property (LibreTexts)",
     ["Bob Dumas", "John E. McCarthy"],
     "LibreTexts (university textbook), Transition to Higher "
     "Mathematics: Structure and Proof (Dumas & McCarthy), "
     "§8.5 The Least Upper Bound Property — definitions of "
     "upper bound and least upper bound, Theorem 8.3 with the "
     "Dedekind-cut union proof",
     "https://math.libretexts.org/Bookshelves/Mathematical_Logic_and_Proof/Transition_to_Higher_Mathematics_(Dumas_and_McCarthy)/08%3A_New_Page/8.05%3A_New_Page",
     "2022", "LibreTexts / Dumas & McCarthy",
     "2026-12-06 (fetched live, Cycle 22: definitions verified "
     "— 'We say that X is bounded above if there is M … such "
     "that (∀x∈X) x ≤ M' and 'M is called the least upper "
     "bound for X' when M ≤ N for every upper bound N; "
     "Theorem 8.3 verified — 'If X is a non-empty subset of D "
     "and is bounded above, then X has a least upper bound'; "
     "proof verified — 'Let M=⋃_{L∈X} L ⊆ Q … Therefore M is "
     "a Dedekind cut … It follows that M is the least upper "
     "bound for X'; significance verified — 'The least upper "
     "bound property is the essential property of real numbers "
     "that permits the main theorems of calculus'. The brief's "
     "URL (…/8.05%3A_The_Least_Upper_Bound_Property) returned "
     "404 live; this corrected §8.5 URL was found by search "
     "and opened — substitution recorded in admissions-notes)",
     ["MN-THM-000024"], "textbook",
     "University textbook exposition. Not peer-reviewed; "
     "second independent party for the statement and the "
     "recorded main proof (Dedekind cut boundary).",
     "Completeness of the Real Numbers (MN-THM-000024)"),
 src("MN-SRC-000065", "other",
     "Wikipedia — Archimedean property",
     ["unknown"],
     "Wikipedia, 'Archimedean property' — axiom of Archimedes "
     "(n > x), Eudoxus credit and Elements V Definition 4, "
     "Stolz naming, least-upper-bound proof of no "
     "infinitesimals, construction of ℝ is Archimedean, "
     "non-Archimedean fields",
     "https://en.wikipedia.org/wiki/Archimedean_property",
     "unknown", "Wikipedia community",
     "2026-12-06 (fetched live, Cycle 22: statement verified — "
     "'Let x be any element of K. Then there exists a natural "
     "number n such that n>x' (axiom of Archimedes) and 'given "
     "two positive numbers x and y, there is a positive "
     "integer n such that nx>y'; history verified — 'Because "
     "Archimedes credited it to Eudoxus of Cnidus it is also "
     "known as the \"Theorem of Eudoxus\"', Elements V "
     "Definition 4 'Magnitudes are said to have a ratio to one "
     "another which can, when multiplied, exceed one another', "
     "and 'It was Otto Stolz who gave the axiom of Archimedes "
     "its name because it appears as Axiom V of Archimedes' On "
     "the Sphere and Cylinder' (named 'in the 1880s'); "
     "completeness route verified — 'the non-existence of "
     "nonzero infinitesimal real numbers is implied by the "
     "least upper bound property'; construction route verified "
     "— 'By this construction, the field of real numbers is "
     "Archimedean both as an ordered field and as a normed "
     "field')",
     ["MN-THM-000025"], "wiki",
     "Encyclopedia exposition with references. Not "
     "peer-reviewed; used for the statement, the "
     "Eudoxus/Archimedes/Stolz attribution and both recorded "
     "proof routes' framing.",
     "Archimedean Property (MN-THM-000025)"),
 src("MN-SRC-000066", "book",
     "Zakon, Mathematical Analysis — §2.5 Some Consequences "
     "of the Completeness Axiom (LibreTexts)",
     ["Elias Zakon"],
     "LibreTexts (university textbook), Mathematical Analysis "
     "(Zakon), §2.5 Some Consequences of the Completeness "
     "Axiom — Theorem 1 (complete ⟹ Archimedean, proof by "
     "contradiction via sup), Corollary 1 (−m < y < n), "
     "density of rationals",
     "https://math.libretexts.org/Bookshelves/Analysis/Mathematical_Analysis_(Zakon)/02%3A_Real_Numbers_and_Fields/2.05%3A_Some_Consequences_of_the_Completeness_Axiom",
     "2019", "LibreTexts / Zakon",
     "2026-12-06 (fetched live, Cycle 22: Theorem 1 verified — "
     "'Any complete field F (e.g., E¹) is Archimedean … there "
     "is a natural n∈F such that nx>y'; proof verified — "
     "'(by contradiction) Suppose this fails … A={nx | n∈N} … "
     "by the assumed completeness of F, A has a supremum, say, "
     "q=sup A … q−x is another upper bound … This is "
     "impossible, however, since q=sup A is the least upper "
     "bound of A'; Corollary 1 verified — '(∀y∈F)(∃m,n∈N) "
     "−m<y<n'; framing verified — 'Archimedes was first to "
     "observe that even a large distance y can be measured by "
     "a small yardstick x')",
     ["MN-THM-000025"], "textbook",
     "University textbook exposition. Not peer-reviewed; "
     "second independent party for the statement and the "
     "recorded main proof (completeness ⟹ Archimedean by "
     "contradiction).",
     "Archimedean Property (MN-THM-000025)"),
 src("MN-SRC-000067", "other",
     "Wikipedia — Bolzano–Weierstrass theorem",
     ["unknown"],
     "Wikipedia, 'Bolzano–Weierstrass theorem' — statement "
     "(bounded sequence in ℝⁿ has a convergent subsequence), "
     "history (Bolzano 1817 lemma; Weierstrass fifty years "
     "later), monotone-subsequence (peak) proof, nested-"
     "intervals proof, sequential compactness",
     "https://en.wikipedia.org/wiki/Bolzano%E2%80%93Weierstrass_theorem",
     "unknown", "Wikipedia community",
     "2026-12-06 (fetched live, Cycle 22: statement verified — "
     "'The theorem states that each infinite bounded sequence "
     "in ℝn has a convergent subsequence'; history verified — "
     "'It was actually first proved by Bolzano in 1817 as a "
     "lemma in the proof of the intermediate value theorem. "
     "Some fifty years later the result was identified as "
     "significant in its own right, and proven again by "
     "Weierstrass'; peak proof verified — 'Every infinite "
     "sequence (xn) in R has an infinite monotone subsequence' "
     "via 'peak index', then 'It follows from the monotone "
     "convergence theorem that this subsequence converges'; "
     "nested-intervals proof verified — 'Because we halve the "
     "length of an interval at each step, the limit of the "
     "interval's length is zero … Thus there is a subsequence "
     "of (xn) that converges to x')",
     ["MN-THM-000026"], "wiki",
     "Encyclopedia exposition with references (Bartle & "
     "Sherbert 2000, pp. 78–79; Fitzpatrick 2006). Not "
     "peer-reviewed; used for the statement, the "
     "Bolzano/Weierstrass attribution and both recorded proof "
     "routes.",
     "Bolzano–Weierstrass Theorem (MN-THM-000026)"),
 src("MN-SRC-000068", "book",
     "Boman & Rogers, Real Analysis — §7.3 The "
     "Bolzano-Weierstrass Theorem (LibreTexts)",
     ["Eugene Boman", "Robert Rogers"],
     "LibreTexts (university textbook), Real Analysis (Boman "
     "& Rogers), §7.3 The Bolzano-Weierstrass Theorem — "
     "subsequence definition, Theorem 2 (x_n ∈ [a,b] ⟹ "
     "convergent subsequence), bisection sketch via the "
     "Nested Interval Property, (−1)ⁿ example",
     "https://math.libretexts.org/Bookshelves/Analysis/Real_Analysis_(Boman_and_Rogers)/07%3A_Intermediate_and_Extreme_Values/7.03%3A_The_Bolzano-Weierstrass_Theorem",
     "2018", "LibreTexts / Boman & Rogers",
     "2026-12-06 (fetched live, Cycle 22 via the brief's "
     "Chapter 7 URL, §7.3 opened within it: statement "
     "verified — 'Let (xn) be a sequence of real numbers such "
     "that xn∈[a,b], ∀n. Then there exists c∈[a,b] and a "
     "subsequence (xnk), such that lim xnk = c'; bisection "
     "verified — 'either xn∈[a1,m1] for infinitely many n or "
     "xn∈[m1,b1] for infinitely many n … b2−a2=½(b1−a1)' and "
     "'lim (bk−ak) = (1/2^{k−1})(b1−a1) = 0 … By properties "
     "1-5 and the NIP, there exists a unique c'; example "
     "verified — '(−1)^n = (−1,1,−1,1,…) does not converge, "
     "but the subsequence (−1)^{2k} = (1,1,1,…) converges'; "
     "attribution verified — 'introduced by Bernhard Bolzano "
     "and, later, independently proven by Karl Weierstrass')",
     ["MN-THM-000026"], "textbook",
     "University textbook exposition. Not peer-reviewed; "
     "second independent party for the statement and the "
     "recorded main proof (bisection / nested intervals).",
     "Bolzano–Weierstrass Theorem (MN-THM-000026)"),
]

# ---------------- contributors ----------------
def con(id_, name, affiliation, url, reason):
    return {"id": id_, "name": name, "role": ["author"],
            "affiliation": affiliation, "source_url": url,
            "revision_history": rev(reason)}

contributors = [
 con("MN-CON-000023", "Richard Dedekind",
     "Germany, 19th century",
     "https://en.wikipedia.org/wiki/Dedekind_cut",
     "Cycle 22: admitted with the Completeness of the Real "
     "Numbers (MN-THM-000024) — Dedekind cuts construction, "
     "1872 (Continuity and Irrational Numbers)."),
 con("MN-CON-000024", "Eudoxus of Cnidus",
     "4th century BCE",
     "https://en.wikipedia.org/wiki/Archimedean_property",
     "Cycle 22: admitted with the Archimedean Property "
     "(MN-THM-000025) — credited by Archimedes; Elements V "
     "Definition 4."),
 con("MN-CON-000025", "Archimedes",
     "3rd century BCE",
     "https://en.wikipedia.org/wiki/Archimedean_property",
     "Cycle 22: admitted with the Archimedean Property "
     "(MN-THM-000025) — Axiom V of On the Sphere and Cylinder."),
 con("MN-CON-000026", "Karl Weierstrass",
     "19th century",
     "https://en.wikipedia.org/wiki/Bolzano%E2%80%93Weierstrass_theorem",
     "Cycle 22: admitted with the Bolzano–Weierstrass Theorem "
     "(MN-THM-000026) — independent proof, 1860s."),
]

# ---------------- theorems + levels ----------------
def lvl(objectives, steps, misconceptions, provenance):
    return {"objectives": objectives,
            "steps": [{"title": t, "body": b, "why": w}
                      for t, b, w in steps],
            "misconceptions": misconceptions,
            "provenance": provenance}

AUTHORED = "authored from plain + main proof (Cycle 22 WS-A)"

def thm(id_, legacy, discipline, title, informal, plain, formal,
        definitions, difficulty, level, author, author_note, date,
        pubref, urls, status_note, prereq, dependents, field,
        technique, levels, reason):
    return {"id": id_, "legacy_id": legacy,
            "discipline": discipline, "title": title,
            "informal_statement": informal, "plain": plain,
            "formal_statement": formal, "definitions": definitions,
            "assumptions": [], "difficulty": difficulty,
            "level": level, "author": author,
            "author_note": author_note, "date": date,
            "publication_reference": pubref, "source_url": urls,
            "formalisation_status": "formalised_and_verified",
            "verification_status": "verified",
            "human_review_status": "unreviewed", "status": "PROVED",
            "status_sources": pubref + ["MN-SRC-000008"],
            "status_sources_note": status_note,
            "prerequisites": prereq, "dependents": dependents,
            "field": field, "technique_main": technique,
            "badges": ["human", "repro"],
            "badgeLabels": ["Human-discovered",
                            "Independently reproduced"],
            "checkTag": "lean",
            "revision_history": rev(reason), "levels": levels,
            "challenge_log": {"log_status": "open",
                              "independent_human_reviews": 0,
                              "open_critical_challenges": 0,
                              "entries": []},
            "computational_checks": {
                "status": "pass",
                "summary": "PENDING: refreshed by stage_model22.py "
                           "from WS-B's comp-checks run.",
                "detail": "", "note": "",
                "run_sha256": "", "script_sha256": ""}}

theorems = [
 thm("MN-THM-000022", "well-ordering", "set theory",
     "Well-Ordering Principle",
     "Every non-empty set of natural numbers contains a least "
     "element: if S ⊆ ℕ is non-empty, there is an a ∈ S with "
     "a ≤ x for every x ∈ S.",
     "Take any collection of counting numbers — evens, squares, "
     "numbers bigger than a million, numbers satisfying some "
     "complicated condition. As long as the collection is not "
     "empty, it has a smallest member. That sounds obvious, "
     "but it is false for the positive real numbers: there is "
     "no smallest positive real, because half of any candidate "
     "is smaller still. For natural numbers the descent cannot "
     "continue forever. The proof: suppose a set S of naturals "
     "had no least element. Then 0 ∉ S, and whenever every "
     "number below n is outside S, n must be outside too — "
     "otherwise n would be the least element. Strong induction "
     "then puts every natural outside S, so S is empty. This "
     "is why 'take the smallest counterexample' proofs work: "
     "well-ordering and induction are the same strength in "
     "different clothes.",
     "∀ {s : Set ℕ}, s.Nonempty → ∃ a ∈ s, ∀ x ∈ s, a ≤ x",
     [{"term": "least element",
       "definition": "An element a of a set S with a ≤ x for "
                     "every x ∈ S: a member of the set that no "
                     "other member undercuts.",
       "source_id": "MN-SRC-000059"},
      {"term": "well-ordered",
       "definition": "An ordered set is well-ordered if each "
                     "and every nonempty subset has a smallest "
                     "or least element. The natural numbers "
                     "with their usual order are well-ordered; "
                     "the integers and the positive reals are "
                     "not.",
       "source_id": "MN-SRC-000060"}],
     "introductory", 2, "unknown",
     "Author unknown — no traced first proof is claimed. The "
     "well-ordering principle is a classical property of ℕ, "
     "equivalent to mathematical induction: Wikipedia notes "
     "that in Peano arithmetic it 'is derived from the "
     "principle of mathematical induction, which is itself "
     "taken as basic', and Brilliant proves the equivalence "
     "in both directions. It is not the set-theoretic "
     "well-ordering theorem (every set can be well-ordered, "
     "equivalent to the axiom of choice) — Brilliant's "
     "disambiguation is recorded to keep the two apart.",
     "unknown (classical property of the natural numbers, "
     "equivalent to induction)",
     ["MN-SRC-000059", "MN-SRC-000060"],
     ["https://en.wikipedia.org/wiki/Well-ordering_principle",
      "https://brilliant.org/wiki/the-well-ordering-principle/"],
     "PROVED rests on the Wikipedia article (statement, "
     "derivation from induction, smallest-counterexample "
     "form), the Brilliant wiki (statement, failure cases, "
     "equivalence with induction in both directions) and the "
     "Mathlib formalisation — three sources from three "
     "distinct parties.",
     [], ["MN-THM-000023"], "Set theory & logic",
     "Strong induction by contradiction: if S has no least "
     "element then every n ∉ S (the first member would be "
     "least), contradicting non-emptiness — the least-witness "
     "search (Nat.find) is recorded as an independent route",
     {"0": lvl(
        ["See that scattered sets of naturals still have a "
         "smallest member",
         "Feel why the positive reals fail: halving never "
         "stops"],
        [("A scattered set",
          "S = {11, 3, 7, 25, 3, 18} has least element 3: "
          "3 ∈ S and 3 ≤ 7, 11, 18, 25. Order of listing does "
          "not matter — the least element is a property of "
          "the set.",
          "The theorem claims such an a always exists when S "
          "is a non-empty set of naturals."),
         ("Why naturals cannot descend forever",
          "Try to build S with no least element: pick 10, "
          "then something smaller, say 4, then smaller, say "
          "1, then smaller — only 0 is left, and below 0 "
          "there are no naturals. Every descent stops, and "
          "where it stops is a least element.",
          "ℕ is bounded below by 0 and steps are whole: "
          "infinite descent is impossible."),
         ("The reals fail",
          "Positive reals: candidate least element 0.1 is "
          "beaten by 0.05 = 0.1/2, beaten by 0.025, and so "
          "on. There is no smallest positive real number.",
          "Well-ordering is special to ℕ (and well-ordered "
          "sets), not a general fact about ordered sets.")],
        "Applying the principle to ℤ or to positive reals: "
        "the integers have arbitrarily small negative numbers "
        "and the positive reals have elements arbitrarily "
        "close to zero, so neither has least elements for "
        "arbitrary non-empty subsets (Brilliant). The empty "
        "set also has no least element — non-emptiness is "
        "essential.",
        AUTHORED),
      "1": lvl(
        ["Prove well-ordering from strong induction",
         "Recognise the smallest-counterexample proof shape"],
        [("Suppose there is no least element",
          "Let S ⊆ ℕ be non-empty. Suppose, for "
          "contradiction, that S has no least element.",
          "Proof by contradiction: the assumption will empty "
          "S."),
         ("0 stays out, and each next number stays out",
          "0 ∉ S, else 0 would be least (0 ≤ x for all x). "
          "Now fix n and suppose every m < n is outside S. "
          "If n ∈ S, then every x ∈ S satisfies x ≥ n (x < n "
          "is impossible), so n would be the least element "
          "— contradiction. Hence n ∉ S.",
          "This is the strong-induction step: all smaller "
          "cases outside forces n outside."),
         ("S is empty — contradiction",
          "Strong induction gives n ∉ S for every n, so S "
          "is empty, contradicting non-emptiness. Therefore "
          "S has a least element. ∎",
          "Induction and well-ordering have the same "
          "strength; this direction is recorded as the main "
          "proof."),
         ("Smallest counterexamples",
          "To prove every n has property P: if not, the "
          "counterexample set is non-empty, so it has a "
          "least element c; then derive a smaller "
          "counterexample or a contradiction at c.",
          "This 'minimal criminal' shape is well-ordering "
          "used in anger (Wikipedia).")],
        "Circularity slip: using well-ordering itself (e.g. "
        "'take the least element of S') inside the proof "
        "that least elements exist. The recorded proof uses "
        "only induction plus contradiction.",
        AUTHORED),
      "2": lvl(
        ["Prove the well-ordering principle rigorously from "
         "strong induction",
         "State the equivalence with induction precisely"],
        [("Where this proof sits",
          "Logical ancestry: Induction + Proof by "
          "contradiction → no least element empties S by "
          "strong induction → Theorem — Well-Ordering "
          "Principle. The steps below reproduce the recorded "
          "main proof (MN-PRF-000039) rigorously.",
          "The proof spends exactly two ingredients: strong "
          "induction and contradiction."),
         ("Step 1",
          "Let S ⊆ ℕ with S non-empty. Suppose S has no "
          "least element: for every a ∈ S there is x ∈ S "
          "with x < a.",
          "The assumption to be refuted, stated exactly."),
         ("Step 2",
          "Claim: ∀ n, n ∉ S, by strong induction on n. "
          "Fix n and assume ∀ m < n, m ∉ S. If n ∈ S, then "
          "for every x ∈ S, x ∉ {m : m < n}, so x ≥ n; "
          "hence n ≤ x for all x ∈ S, i.e. n is a least "
          "element of S — contradicting Step 1. So n ∉ S. "
          "(The case n = 0 is included: the induction "
          "hypothesis is vacuous and 0 ∈ S would make 0 "
          "least since 0 ≤ x ∀x.)",
          "Strong induction: the hypothesis covers all "
          "smaller cases at once, which is what 'first "
          "member' needs."),
         ("Step 3",
          "Hence S = ∅, contradicting S non-empty. The "
          "supposition fails: S has a least element a with "
          "a ∈ S and ∀ x ∈ S, a ≤ x. ∎",
          "Contradiction closes the proof; non-emptiness "
          "is used exactly here."),
         ("Step 4 — equivalence",
          "Conversely, well-ordering implies induction: if "
          "P(0) holds and P(k) ⟹ P(k+1), the counterexample "
          "set {k : ¬P(k)}, if non-empty, has a least "
          "element k ≠ 0 with P(k−1) true, forcing P(k) — "
          "contradiction (Brilliant). The two principles "
          "are equivalent over the basic facts about ℕ.",
          "Equivalence is why 'derived from induction' "
          "(Wikipedia, Peano arithmetic) loses no strength.")],
        "Confusing this principle with the well-ordering "
        "theorem of set theory (every set admits a "
        "well-ordering, equivalent to the axiom of choice). "
        "The recorded statement is only about ℕ with its "
        "natural order, and needs no choice principle — the "
        "formal proof's axioms are empty.",
        "main-proof")},
     "Cycle 22: admitted (Path B, Well-Ordering Principle) — "
     "classical property of ℕ, equivalent to induction; "
     "author unknown plainly."),
 thm("MN-THM-000023", "division-algorithm", "number theory",
     "Division Algorithm",
     "For natural numbers m and n with n > 0, there are "
     "unique natural numbers q (the quotient) and r (the "
     "remainder) with m = nq + r and r < n.",
     "Division with remainder: 17 divided by 3 is 5 groups "
     "of 3 with 2 left over — 17 = 3·5 + 2, and the "
     "leftover 2 is smaller than the divisor 3. The theorem "
     "says this always works and the answer is unique: the "
     "leftover must be smaller than n, because if n or more "
     "were left over, another whole group would fit. The "
     "proof takes the smallest possible remainder: among "
     "all numbers of the form m − nq, well-ordering gives a "
     "least one, and it must be < n. Uniqueness follows "
     "because two remainders would differ by a multiple of "
     "n smaller than n — only 0 qualifies. This one theorem "
     "is the engine of the Euclidean algorithm, and through "
     "it of Bézout's identity, Euclid's lemma and unique "
     "factorisation.",
     "∀ (m n : ℕ), 0 < n → ∃ q r : ℕ, m = n * q + r ∧ r < n ∧ "
     "∀ q' r' : ℕ, m = n * q' + r' → r' < n → q' = q ∧ r' = r",
     [{"term": "quotient and remainder",
       "definition": "In a = bq + r with 0 ≤ r < |b|: a is "
                     "the dividend, b the divisor, q the "
                     "quotient (whole groups) and r the "
                     "remainder (what is left over).",
       "source_id": "MN-SRC-000061"},
      {"term": "division with remainder",
       "definition": "Dividing an integer a by a non-zero "
                     "integer b to get a quotient and a "
                     "remainder smaller than the number being "
                     "divided by; the remainder is 0 exactly "
                     "when b divides a.",
       "source_id": "MN-SRC-000062"}],
     "introductory", 2, "unknown",
     "Author unknown — no traced first proof is claimed. "
     "Division by repeated subtraction is implicit in "
     "Euclid's Elements VII (c. 300 BCE): propositions "
     "VII.1–2 find the greatest common measure by "
     "anthyphairesis, 'the less being continually subtracted "
     "in turn from the greater', and the Book VII gcd "
     "machinery built on it underlies later results such as "
     "VII.30. Wikipedia is explicit that Euclid apparently "
     "did not know the existence-and-uniqueness theorem as "
     "stated ('the only computation method that he knew was "
     "the division by repeated subtraction'); the stated "
     "theorem with uniqueness is the later textbook form "
     "(e.g. Burton 2010, Elementary Number Theory, "
     "pp. 17–19, cited by Wikipedia). The name 'Euclidean "
     "division' itself is 20th-century (Wikipedia).",
     "unknown (implicit in Euclid, Elements VII, c. 300 BCE; "
     "stated form later)",
     ["MN-SRC-000061", "MN-SRC-000062"],
     ["https://en.wikipedia.org/wiki/Euclidean_division",
      "https://math.ou.edu/~alutz/andrews-notes-0617.pdf"],
     "PROVED rests on the Wikipedia article (division "
     "theorem, minimal-remainder and uniqueness proofs, "
     "Euclid history), the University of Oklahoma notes "
     "(statement, Euclidean-algorithm use, Bézout link) and "
     "the Lean core formalisation (MN-SRC-000008 Mathlib "
     "source record; the declarations themselves are Lean "
     "core — see MN-FML-000026/27) — three sources from "
     "three distinct parties.",
     ["MN-THM-000022"], ["MN-THM-000007"], "Number theory",
     "Well-ordering: the least element r of {r : ∃ q, "
     "m = nq + r} satisfies r < n (else r − n is a smaller "
     "member); uniqueness because two remainders differ by "
     "a multiple of n with absolute value < n — strong "
     "induction on m is recorded as an independent route",
     {"0": lvl(
        ["Divide with remainder and read off q and r",
         "See why the remainder must be smaller than the "
         "divisor"],
        [("Groups and leftovers",
          "17 = 3·5 + 2: five groups of 3, leftover 2. "
          "18 = 4·4 + 2 (Oklahoma notes): four groups of 4, "
          "leftover 2. In each case the leftover is smaller "
          "than the group size.",
          "q counts whole groups; r is what cannot make "
          "another group."),
         ("Why r < n is forced",
          "17 = 3·4 + 5 also 'works' arithmetically, but "
          "leftover 5 still contains a group of 3: "
          "5 = 3 + 2, giving 17 = 3·5 + 2. Demanding r < 3 "
          "removes the ambiguity.",
          "The bound r < n is what makes the pair (q, r) "
          "unique."),
         ("Remainder zero means divides",
          "9 = 3·3 + 0: remainder 0, so 3 divides 9 "
          "exactly. Remainder 0 is the divisibility test "
          "used throughout number theory.",
          "Division with remainder underwrites the "
          "divisibility definition (c-div).")],
        "Thinking the theorem is the long-division "
        "procedure: it is 'frequently referred to as the "
        "division algorithm (although it is a theorem and "
        "not an algorithm)' (Wikipedia) — existence and "
        "uniqueness first, computation second. Division by "
        "n = 0 is excluded: no q, r can satisfy the bound.",
        AUTHORED),
      "1": lvl(
        ["Prove existence by taking the least remainder",
         "Prove uniqueness by subtracting two divisions"],
        [("Collect all candidate remainders",
          "Fix m and n > 0. Let R = {r : ∃ q, m = nq + r}. "
          "R is non-empty: m ∈ R with q = 0. For m = 17, "
          "n = 3: R = {17, 14, 11, 8, 5, 2} (subtracting 3s).",
          "Every way of writing m as groups-plus-leftover "
          "contributes one candidate remainder."),
         ("Take the least one",
          "By well-ordering, R has a least element r, with "
          "m = nq + r. In the example the least is 2. Claim "
          "r < n: if r ≥ n then m = n(q+1) + (r−n) puts "
          "r−n ∈ R with r−n < r, contradicting leastness.",
          "Well-ordering (MN-THM-000022) is spent exactly "
          "here — this is the theorem→theorem edge."),
         ("Uniqueness",
          "Suppose m = nq + r = nq' + r' with r, r' < n. "
          "Subtracting: n(q−q') = r'−r. But |r'−r| < n and "
          "n divides r'−r, so r'−r = 0; then n(q−q') = 0 "
          "with n ≠ 0 gives q = q'.",
          "A multiple of n strictly between −n and n must "
          "be 0 (Wikipedia's uniqueness proof).")],
        "Proving existence for one pair (q, r) and assuming "
        "uniqueness is automatic: without the subtraction "
        "argument, 17 = 3·4 + 5 shows other pairs exist — "
        "only the bound r < n excludes them, and uniqueness "
        "needs its own proof.",
        AUTHORED),
      "2": lvl(
        ["Prove the division algorithm rigorously (existence "
         "and uniqueness over ℕ)",
         "Identify exactly where well-ordering is used"],
        [("Where this proof sits",
          "Logical ancestry: Well-Ordering Principle → "
          "least candidate remainder → r < n by minimality "
          "→ uniqueness by subtraction → Theorem — Division "
          "Algorithm. The steps below reproduce the "
          "recorded main proof (MN-PRF-000041) rigorously.",
          "One appeal to well-ordering does all the "
          "existence work."),
         ("Step 1",
          "Fix m, n ∈ ℕ with n > 0. Let R = {r ∈ ℕ : "
          "∃ q ∈ ℕ, m = nq + r}. Then m ∈ R (q = 0), so R "
          "is a non-empty subset of ℕ.",
          "Candidate remainders: m minus a whole number of "
          "groups of n."),
         ("Step 2",
          "By the well-ordering principle (MN-THM-000022), "
          "R has a least element r; choose q with "
          "m = nq + r. If r ≥ n, then r − n ∈ ℕ and "
          "m = n(q+1) + (r−n), so r−n ∈ R with r−n < r, "
          "contradicting the leastness of r. Hence r < n.",
          "Minimality forces the remainder below the "
          "divisor — the heart of the proof."),
         ("Step 3",
          "Uniqueness: let q', r' ∈ ℕ with m = nq' + r' "
          "and r' < n. In ℤ, nq + r = nq' + r' gives "
          "n(q − q') = r' − r, so n ∣ (r' − r). Since "
          "0 ≤ r, r' < n, |r' − r| < n; a multiple of n "
          "with absolute value < n is 0, so r' = r, and "
          "then n(q − q') = 0 with n > 0 gives q' = q.",
          "Subtraction turns two divisions into one "
          "divisibility fact (Wikipedia)."),
         ("Step 4",
          "Hence there exist q, r with m = nq + r, r < n, "
          "and every such pair equals (q, r): the quotient "
          "and remainder exist and are unique. ∎",
          "Existence from Step 2, uniqueness from Step 3 — "
          "the full stated theorem.")],
        "Stating the theorem over ℤ with 0 ≤ r < |b| and "
        "proving only the ℕ case without comment: the "
        "recorded statement is over ℕ (n > 0), which is "
        "what the formalisation proves; the integer form "
        "follows by sign bookkeeping (Wikipedia reduces "
        "b < 0 to −b > 0) but is not separately recorded.",
        "main-proof")},
     "Cycle 22: admitted (Path B, Division Algorithm) — "
     "implicit in Euclid VII c. 300 BCE; author unknown "
     "plainly."),
 thm("MN-THM-000024", "completeness", "analysis",
     "Completeness of the Real Numbers",
     "Every non-empty set of real numbers that is bounded "
     "above has a least upper bound (supremum) in ℝ.",
     "The real numbers have no gaps. Take any non-empty set "
     "of reals with a ceiling — some number at or above "
     "every member. Completeness says there is a smallest "
     "such ceiling, the least upper bound, and it is itself "
     "a real number. The rationals fail this: the set "
     "{x ∈ ℚ : x² ≤ 2} is bounded above (1.5 works, since "
     "1.5² = 2.25), but it has no least rational bound — "
     "1.45 and 1.42 are smaller bounds, and the bounds "
     "shrink toward √2, which ℚ does not contain. ℝ fills "
     "exactly that gap: the supremum is √2. Dedekind's "
     "proof builds the supremum as a cut: the union of all "
     "the cuts in the set is itself a cut, and it is the "
     "least upper bound. This single property is what makes "
     "the intermediate value theorem, Bolzano–Weierstrass "
     "and the extreme value theorem true.",
     "∀ {s : Set ℝ}, s.Nonempty → BddAbove s → ∃ x, IsLUB s x",
     [{"term": "upper bound",
       "definition": "A number M is an upper bound for a set "
                     "X if x ≤ M for every x ∈ X; X is then "
                     "called bounded above.",
       "source_id": "MN-SRC-000064"},
      {"term": "least upper bound (supremum)",
       "definition": "An upper bound x of S that is ≤ every "
                     "other upper bound of S: the smallest "
                     "ceiling. The least-upper-bound property "
                     "states that any non-empty bounded-above "
                     "set of reals has one in ℝ.",
       "source_id": "MN-SRC-000063"}],
     "intermediate", 4,
     ["MN-CON-000016", "MN-CON-000023", "MN-CON-000013"],
     "Bernard Bolzano (MN-CON-000016, existing contributor) "
     "first recognised the importance of the least-upper-"
     "bound property in his 1817 Rein analytischer Beweis "
     "(Wikipedia), whose intermediate-value proof rests on "
     "a least-upper-bound principle. Richard Dedekind "
     "(MN-CON-000023) and Georg Cantor (MN-CON-000013, "
     "existing contributor) independently constructed ℝ in "
     "1872 — Dedekind by cuts (Continuity and Irrational "
     "Numbers, 1872: 'to every definite cut there "
     "corresponds a definite rational or irrational "
     "number'), Cantor by fundamental (Cauchy) sequences "
     "(Mathematische Annalen 5, 1872) — turning completeness "
     "from an assumed principle into a proved theorem about "
     "the constructed reals. (Cuts had been anticipated by "
     "Joseph Bertrand in 1849; Dedekind's 1872 construction "
     "is the recorded one.)",
     "1817 (Bolzano); 1872 (Dedekind, Cantor)",
     ["MN-SRC-000063", "MN-SRC-000064"],
     ["https://en.wikipedia.org/wiki/Least-upper-bound_property",
      "https://math.libretexts.org/Bookshelves/Mathematical_Logic_and_Proof/Transition_to_Higher_Mathematics_(Dumas_and_McCarthy)/08%3A_New_Page/8.05%3A_New_Page"],
     "PROVED rests on the Wikipedia article (statement, "
     "Bolzano 1817 history, Cauchy-sequence proof, IVT and "
     "Bolzano–Weierstrass applications), the Dumas & "
     "McCarthy textbook (definitions, Theorem 8.3, "
     "Dedekind-cut union proof) and the Mathlib "
     "formalisation — three sources from three distinct "
     "parties.",
     [], ["MN-THM-000025", "MN-THM-000026", "MN-THM-000016"],
     "Analysis",
     "Dedekind cut boundary: the supremum is the cut point "
     "— for cuts, sup X = ⋃X is a cut and the least upper "
     "bound (Dumas–McCarthy Theorem 8.3) — the "
     "Cauchy-sequence construction (Mathlib's route) is "
     "recorded as an independent route",
     {"0": lvl(
        ["Find least upper bounds for concrete sets",
         "See the rational gap at √2 with exact numbers"],
        [("A smallest ceiling",
          "S = {x ∈ ℝ : x < 2} has upper bounds 2, 2.1, 5, "
          "… and least upper bound 2 — even though 2 ∉ S. "
          "The supremum need not belong to the set.",
          "sup S is the smallest ceiling, member or not."),
         ("The rational gap",
          "S = {x ∈ ℚ : x² ≤ 2}: 1.5 is an upper bound "
          "(1.5² = 2.25 ≥ 2), but so is 1.45 "
          "(1.45² = 2.1025 ≥ 2), and 1.42 "
          "(1.42² = 2.0164 ≥ 2). Meanwhile 1.41 ∈ S "
          "(1.41² = 1.9881 < 2). Bounds shrink toward "
          "√2 ≈ 1.414, which ℚ lacks — so S has no least "
          "upper bound in ℚ.",
          "ℚ fails completeness exactly at irrational "
          "gaps (Wikipedia)."),
         ("ℝ fills the gap",
          "The same set in ℝ, {x ∈ ℝ : x² < 2}, has "
          "supremum √2: every member is < √2, and any "
          "smaller number is beaten by a member (e.g. "
          "1.41 < √2 with 1.41² < 2).",
          "Completeness is the promise that such suprema "
          "always exist in ℝ.")],
        "Assuming sup S ∈ S (a maximum): sup{x : x < 2} = 2 "
        "is not in the set. Also assuming ℚ is complete "
        "because it is dense: density gives approximations "
        "like 1.41, 1.414, 1.4142 but no limit point in ℚ "
        "itself.",
        AUTHORED),
      "1": lvl(
        ["Prove completeness for Dedekind cuts by taking "
         "the union",
         "Distinguish axiom status from theorem status"],
        [("Reals as cuts",
          "A Dedekind cut is a set of rationals closed "
          "downward with no greatest element — think "
          "(−∞, α) ∩ ℚ. ℝ is built from these cuts, "
          "ordered by inclusion: L ≤ M iff L ⊆ M.",
          "In the cut construction, 'real number' means "
          "cut; completeness becomes provable."),
         ("The union is the supremum",
          "Let X be a non-empty set of cuts, bounded "
          "above. Form M = ⋃_{L∈X} L. M is a cut: it is "
          "not all of ℚ (boundedness), has no largest "
          "element (each element lies in some L, which "
          "has none), and is downward closed.",
          "The candidate supremum is built, not assumed "
          "(Dumas–McCarthy Theorem 8.3)."),
         ("Least, not just an upper bound",
          "Each L ⊆ M, so M bounds X above. If K < M, "
          "some a ∈ M∖K lies in some L₀ ∈ X, so L₀ ⊄ K "
          "and K is not an upper bound. Hence M is the "
          "least upper bound. ∎",
          "Anything smaller than the union misses part of "
          "some member cut."),
         ("Axiom or theorem?",
          "In synthetic treatments completeness is taken "
          "as an axiom; in constructions (cuts, Cauchy "
          "sequences) it is proved. The statement is the "
          "same; the logical status depends on the "
          "construction (Wikipedia).",
          "MATHNET records the construction proof; the "
          "formalisation proves it from Mathlib's Cauchy "
          "construction.")],
        "Proving completeness of ℝ from the Archimedean "
        "property alone: Archimedean is strictly weaker "
        "(ℚ is Archimedean but incomplete). The Cauchy-"
        "sequence proof needs Cauchy convergence plus "
        "Archimedean together (Wikipedia).",
        AUTHORED),
      "2": lvl(
        ["Prove the least upper bound property rigorously "
         "in the Dedekind-cut construction",
         "Track exactly where boundedness and "
         "non-emptiness are used"],
        [("Where this proof sits",
          "Logical ancestry: Continuity & completeness "
          "(definitions) → Dedekind cuts of ℚ → union of "
          "cuts is a cut → least upper bound → Theorem — "
          "Completeness of the Real Numbers. The steps "
          "below reproduce the recorded main proof "
          "(MN-PRF-000043) rigorously.",
          "The proof is Dedekind's construction doing its "
          "designed job: filling every cut."),
         ("Step 1",
          "Let 𝒟 be the set of Dedekind cuts of ℚ "
          "(non-empty proper downward-closed subsets with "
          "no greatest element), ordered by inclusion. "
          "Let X ⊆ 𝒟 be non-empty and bounded above: "
          "some cut U has L ⊆ U for all L ∈ X.",
          "ℝ-as-cuts setup (Dumas–McCarthy §8.5); "
          "boundedness gives a ceiling cut U ≠ ℚ."),
         ("Step 2",
          "Let M = ⋃_{L∈X} L ⊆ ℚ. M is a cut: M ≠ ℚ "
          "since M ⊆ U ≠ ℚ; M has no largest element, "
          "for any a ∈ M lies in some L ∈ X and L has an "
          "element > a; M is downward closed, for c < a "
          "∈ L implies c ∈ L ⊆ M; M is non-empty since X "
          "is.",
          "Each cut axiom for M is inherited from the "
          "member cuts; boundedness and non-emptiness are "
          "spent here."),
         ("Step 3",
          "M is an upper bound for X: every L ∈ X "
          "satisfies L ⊆ M by construction of the union.",
          "Inclusion order: L ≤ M for all L ∈ X."),
         ("Step 4",
          "M is least: if K ∈ 𝒟 with K < M (K ⊊ M), "
          "pick a ∈ M∖K; then a ∈ L₀ for some L₀ ∈ X, "
          "so L₀ ⊄ K, i.e. K is not an upper bound for "
          "X. Hence every upper bound is ≥ M, and M is "
          "the least upper bound of X. Identifying 𝒟 "
          "with ℝ, every non-empty bounded-above set of "
          "reals has a supremum. ∎",
          "Leastness: anything below the union fails to "
          "cover some member cut.")],
        "Claiming the union argument works inside ℚ: the "
        "union of rational cuts at √2 is not a rational "
        "number — it is a new object (the cut itself). "
        "Completeness holds because ℝ is defined to "
        "include all cuts; that is the construction's "
        "content, not a free lunch.",
        "main-proof")},
     "Cycle 22: admitted (Path C, Completeness of the Real "
     "Numbers) — Bolzano 1817; Dedekind and Cantor 1872."),
 thm("MN-THM-000025", "archimedean", "analysis",
     "Archimedean Property",
     "For every real number x there is a natural number n "
     "with x < n: the natural numbers are unbounded in ℝ. "
     "Equivalently, given x > 0 and any y, some n has "
     "nx > y.",
     "No real number is infinitely large, and none is "
     "infinitesimally small. However big y is, marking off "
     "a yardstick x > 0 enough times passes it: some n has "
     "nx > y. With x = 1 this says every real is below "
     "some natural number — x = 100.7 is below 101. The "
     "proof from completeness is a trap: if every nx "
     "stayed ≤ y, the set {nx} would have a supremum q; "
     "but then q − x would also bound every nx (since "
     "(n+1)x ≤ q), contradicting q being the least bound. "
     "So the multiples escape. This is what makes 1/n → 0, "
     "rationals dense, and bisection intervals shrink to "
     "a point: lengths (b−a)/2ᵏ eventually fall below any "
     "ε > 0.",
     "∀ (x : ℝ), ∃ n : ℕ, x < n",
     [{"term": "Archimedean property",
       "definition": "Given any x > 0 and any y, there is a "
                     "natural n with nx > y; equivalently "
                     "(x = 1) every real y is below some "
                     "natural n. A field with this property "
                     "is called Archimedean.",
       "source_id": "MN-SRC-000066"},
      {"term": "infinitesimal",
       "definition": "x is infinitesimal with respect to y "
                     "if nx < y for every natural n. ℝ has "
                     "no non-zero infinitesimals and no "
                     "infinite elements — that is the "
                     "Archimedean property restated.",
       "source_id": "MN-SRC-000065"}],
     "intermediate", 4,
     ["MN-CON-000024", "MN-CON-000025"],
     "Eudoxus of Cnidus (MN-CON-000024; c. 390–c. 340 BCE, "
     "4th century BCE) is credited by Archimedes himself: "
     "the property is Elements V Definition 4 ('Magnitudes "
     "are said to have a ratio to one another which can, "
     "when multiplied, exceed one another') and 'Because "
     "Archimedes credited it to Eudoxus of Cnidus it is "
     "also known as the \"Theorem of Eudoxus\"' (Wikipedia). "
     "Archimedes (MN-CON-000025; c. 287–c. 212 BCE) states "
     "it as Axiom V of On the Sphere and Cylinder; Zakon "
     "credits Archimedes as 'first to observe' the "
     "yardstick form. Otto Stolz gave it the name "
     "'Archimedean' in the 1880s (Wikipedia; the Cycle 22 "
     "brief said 1883 — the opened source gives the "
     "decade, recorded here).",
     "c. 4th century BCE (Eudoxus); c. 225 BCE (Archimedes)",
     ["MN-SRC-000065", "MN-SRC-000066"],
     ["https://en.wikipedia.org/wiki/Archimedean_property",
      "https://math.libretexts.org/Bookshelves/Analysis/Mathematical_Analysis_(Zakon)/02%3A_Real_Numbers_and_Fields/2.05%3A_Some_Consequences_of_the_Completeness_Axiom"],
     "PROVED rests on the Wikipedia article (axiom of "
     "Archimedes, Eudoxus/Archimedes/Stolz attribution, "
     "least-upper-bound and construction routes), the "
     "Zakon textbook (Theorem 1: complete ⟹ Archimedean, "
     "with the supremum-contradiction proof) and the "
     "Mathlib formalisation — three sources from three "
     "distinct parties.",
     ["MN-THM-000024"], ["MN-THM-000026", "MN-THM-000016"],
     "Analysis",
     "From completeness by contradiction (Zakon Theorem "
     "1): if nx ≤ y for all n, q = sup{nx} exists and "
     "q − x is a smaller upper bound — the "
     "Cauchy-construction route (bounded rational "
     "sequences have integer bounds) is recorded as an "
     "independent route",
     {"0": lvl(
        ["Beat any real with a natural number",
         "Mark off a small yardstick past a large distance"],
        [("Naturals are unbounded",
          "x = 100.7: n = 101 works, 101 > 100.7. "
          "x = −50: n = 0 already works, 0 > −50. No real "
          "sits above all naturals.",
          "This is the recorded statement: ∀ x ∃ n, "
          "x < n."),
         ("The yardstick form",
          "Yardstick x = 0.3, distance y = 1: 3·0.3 = 0.9 "
          "falls short, 4·0.3 = 1.2 > 1. Four markings "
          "pass the distance — some n always does.",
          "nx > y is the same property with a general "
          "yardstick (Zakon)."),
         ("Small fractions",
          "1/n < 0.01 needs n > 100: n = 101 gives "
          "1/101 ≈ 0.0099 < 0.01. Fractions 1/n eventually "
          "fall below any positive ε — no positive real "
          "is smaller than every 1/n.",
          "No infinitesimals: ε > 0 is never below all "
          "1/n.")],
        "Thinking some reals are 'infinite' or that "
        "0.000…1 (infinitely many zeros) is a positive "
        "real below every 1/n: in ℝ every positive number "
        "exceeds some 1/n. Non-Archimedean fields exist "
        "(rational functions, where 1/x is infinitesimal) "
        "but ℝ is not one.",
        AUTHORED),
      "1": lvl(
        ["Prove Archimedean from completeness by "
         "contradiction",
         "Derive −m < y < n and 1/n → 0 consequences"],
        [("Suppose the multiples are trapped",
          "Fix x > 0 and y. Suppose no n has nx > y: then "
          "nx ≤ y for all n, so A = {nx : n ∈ ℕ} is "
          "non-empty and bounded above by y.",
          "The negation to be refuted (Zakon Theorem 1)."),
         ("Completeness gives a supremum",
          "By completeness (MN-THM-000024), q = sup A "
          "exists. Every (n+1)x ≤ q, hence nx ≤ q − x "
          "for all n: q − x is an upper bound for A.",
          "Shifting the index by one moves the bound "
          "down by x."),
         ("Contradiction",
          "q − x < q (x > 0), contradicting q being the "
          "least upper bound. So some n has nx > y. With "
          "x = 1: every y is below some natural n. ∎",
          "The trap springs: a least bound cannot have "
          "a smaller bound beneath it."),
         ("Consequences",
          "Applying the result to −y gives m with "
          "−m < y, so −m < y < n (Zakon Corollary 1): "
          "ℕ has no upper bound and ℤ neither bound. "
          "Also 1/n → 0: given ε > 0, pick n > 1/ε, "
          "then 1/n < ε.",
          "These consequences power density of ℚ and "
          "shrinking bisection lengths.")],
        "Proving the converse: Archimedean does not imply "
        "completeness — ℚ is Archimedean (every rational "
        "is below some natural) yet incomplete. "
        "Completeness ⟹ Archimedean is one-way.",
        AUTHORED),
      "2": lvl(
        ["Prove the Archimedean property of ℝ rigorously "
         "from completeness",
         "Make the nx > y and n > x forms equivalent "
         "explicitly"],
        [("Where this proof sits",
          "Logical ancestry: Completeness of the Real "
          "Numbers + Proof by contradiction → q = sup{nx} "
          "→ q − x is a smaller bound → Theorem — "
          "Archimedean Property. The steps below "
          "reproduce the recorded main proof "
          "(MN-PRF-000045) rigorously.",
          "Completeness is spent once, on the set of "
          "multiples."),
         ("Step 1",
          "Let x, y ∈ ℝ with x > 0. Suppose, for "
          "contradiction, that nx ≤ y for every n ∈ ℕ. "
          "Then A = {nx : n ∈ ℕ} is non-empty and "
          "bounded above by y.",
          "Negation of '∃ n, nx > y', for fixed x > 0 "
          "and y (Zakon)."),
         ("Step 2",
          "By completeness (MN-THM-000024), q = sup A "
          "exists in ℝ. For every n, (n+1)x ∈ A, so "
          "(n+1)x ≤ q, i.e. nx ≤ q − x. Hence q − x is "
          "an upper bound for A.",
          "The successor multiple is still in A; the "
          "bound shifts down by exactly x."),
         ("Step 3",
          "Since x > 0, q − x < q, contradicting the "
          "leastness of q = sup A. Therefore the "
          "supposition fails: ∃ n ∈ ℕ with nx > y.",
          "Contradiction: least upper bound beaten by a "
          "smaller upper bound."),
         ("Step 4",
          "Taking x = 1 gives the recorded form: for "
          "every y ∈ ℝ there is n ∈ ℕ with n·1 > y, "
          "i.e. y < n. Conversely n > y for all y "
          "implies nx > y (apply to y/x). The two forms "
          "are equivalent, and ℝ is Archimedean. ∎",
          "x = 1 specialises the yardstick form to the "
          "formal statement ∃ n, x < n.")],
        "Using completeness of ℚ-style suprema inside "
        "the proof (e.g. sup{nx} 'in ℚ'): the supremum q "
        "must be a real number for q − x < q to "
        "contradict leastness in ℝ. The proof is about "
        "complete fields (Zakon Theorem 1); ℚ needs its "
        "own elementary argument (floor).",
        "main-proof")},
     "Cycle 22: admitted (Path C, Archimedean Property) — "
     "Eudoxus 4th century BCE; Archimedes c. 225 BCE."),
 thm("MN-THM-000026", "bolzano-weierstrass", "analysis",
     "Bolzano–Weierstrass Theorem",
     "Every bounded sequence of real numbers has a "
     "convergent subsequence: if s ⊆ ℝ is bounded and "
     "x : ℕ → ℝ takes values in s, then some subsequence "
     "x∘φ converges to a point a in the closure of s (for "
     "sequences in [a, b], the limit lies in [a, b]).",
     "A bounded sequence cannot run away, so infinitely "
     "many of its terms must crowd near some point — and "
     "those terms form a convergent subsequence. The "
     "sequence (−1)ⁿ = (−1, 1, −1, 1, …) never settles, "
     "but its even subsequence (1, 1, 1, …) converges to "
     "1 and its odd subsequence to −1. Boundedness is "
     "essential: the sequence (n) = (1, 2, 3, …) has no "
     "convergent subsequence at all. The bisection proof "
     "halves the interval [a, b] again and again, always "
     "keeping a half that contains infinitely many terms; "
     "completeness supplies the single point common to "
     "all the nested intervals, the Archimedean property "
     "shrinks their lengths (b−a)/2ᵏ to 0, and picking "
     "terms with increasing indices gives a subsequence "
     "converging to that point.",
     "∀ {s : Set ℝ}, Bornology.IsBounded s → ∀ {x : ℕ → ℝ}, "
     "(∀ n, x n ∈ s) → ∃ a ∈ closure s, ∃ φ : ℕ → ℕ, "
     "StrictMono φ ∧ Filter.Tendsto (x ∘ φ) Filter.atTop "
     "(nhds a)",
     [{"term": "subsequence",
       "definition": "For a strictly increasing sequence of "
                     "indices n₁ < n₂ < ⋯, the sequence "
                     "(x_{n₁}, x_{n₂}, …) formed by taking "
                     "those terms of (xₙ) in order. Indices "
                     "may skip but never go backwards.",
       "source_id": "MN-SRC-000068"},
      {"term": "bounded sequence",
       "definition": "A sequence whose terms all lie in "
                     "some bounded set — in the classical "
                     "form, xₙ ∈ [a, b] for all n. "
                     "Bolzano–Weierstrass: each bounded "
                     "sequence in ℝⁿ has a convergent "
                     "subsequence.",
       "source_id": "MN-SRC-000067"}],
     "intermediate", 4,
     ["MN-CON-000016", "MN-CON-000026"],
     "Bernard Bolzano (MN-CON-000016, existing contributor) "
     "first proved the theorem in 1817 as a lemma in the "
     "proof of the intermediate value theorem; 'some fifty "
     "years later the result was identified as significant "
     "in its own right, and proven again by Weierstrass' "
     "(Wikipedia). Karl Weierstrass (MN-CON-000026) gave "
     "the independent proof in the 1860s; Boman & Rogers "
     "state the theorem was 'introduced by Bernhard "
     "Bolzano and, later, independently proven by Karl "
     "Weierstrass'.",
     "1817 (Bolzano); 1860s (Weierstrass)",
     ["MN-SRC-000067", "MN-SRC-000068"],
     ["https://en.wikipedia.org/wiki/Bolzano%E2%80%93Weierstrass_theorem",
      "https://math.libretexts.org/Bookshelves/Analysis/Real_Analysis_(Boman_and_Rogers)/07%3A_Intermediate_and_Extreme_Values/7.03%3A_The_Bolzano-Weierstrass_Theorem"],
     "PROVED rests on the Wikipedia article (statement, "
     "Bolzano 1817 / Weierstrass history, peak and "
     "nested-intervals proofs), the Boman & Rogers "
     "textbook (subsequence definition, Theorem 2, "
     "bisection sketch) and the Mathlib formalisation — "
     "three sources from three distinct parties.",
     ["MN-THM-000024", "MN-THM-000025"], [], "Analysis",
     "Bisection (nested intervals): repeatedly keep a "
     "half containing infinitely many terms; completeness "
     "gives the common point and the Archimedean property "
     "shrinks lengths (b−a)/2ᵏ → 0; choose terms with "
     "increasing indices — the monotone-subsequence "
     "(peak) route is recorded as an independent route",
     {"0": lvl(
        ["Find convergent subsequences of concrete "
         "bounded sequences",
         "See why unbounded sequences can fail"],
        [("Oscillation still settles in part",
          "(−1)ⁿ = (−1, 1, −1, 1, …) does not converge, "
          "but the even subsequence (−1)²ᵏ = (1, 1, 1, …) "
          "converges to 1 (Boman & Rogers). Boundedness "
          "in [−1, 1] forces some part to settle.",
          "The theorem promises a convergent part, not "
          "convergence of the whole."),
         ("Crowding toward π",
          "3, 3.1, 3.14, 3.141, 3.1415, … stays in [3, 4] "
          "and converges to π; every subsequence does "
          "too. Bounded sequences crowd somewhere in "
          "[a, b].",
          "Decimal approximations are Cauchy in ℚ but "
          "need ℝ for their limit — completeness again."),
         ("Unbounded failure",
          "(n) = (1, 2, 3, …): every subsequence still "
          "grows without bound, so none converges. "
          "Without boundedness the theorem is false.",
          "Boundedness is a hypothesis, not a technicality.")],
        "Claiming the whole sequence converges: (−1)ⁿ is "
        "the standing counterexample — only a subsequence "
        "is promised. Also claiming the limit lies in s "
        "itself: for s = (0, 1), xₙ = 1/(n+1) → 0 with "
        "0 ∉ s; the limit lies in the closure of s (in "
        "[a, b] for interval sequences, since [a, b] is "
        "closed).",
        AUTHORED),
      "1": lvl(
        ["Prove Bolzano–Weierstrass by bisection",
         "Track where completeness and Archimedean are "
         "spent"],
        [("Halve, keeping infinitely many terms",
          "Let xₙ ∈ [a, b] for all n. I₁ = [a, b] "
          "contains xₙ for infinitely many n (all of "
          "them). Halve at the midpoint: one half still "
          "contains xₙ for infinitely many n — otherwise "
          "both halves would contain only finitely many, "
          "contradicting infinitely many in total. Keep "
          "that half as I₂ and repeat.",
          "Pigeonhole on two halves: infinitely many "
          "terms cannot split into two finite piles."),
         ("Nested intervals shrink to a point",
          "The nested intervals Iₖ have lengths "
          "(b−a)/2^{k−1} → 0 (Archimedean: 2^{k−1} "
          "eventually exceeds (b−a)/ε). By the nested "
          "interval property (completeness) there is a "
          "unique c in every Iₖ.",
          "Completeness gives the point; Archimedean "
          "gives length → 0, hence uniqueness."),
         ("Pick the subsequence",
          "Choose n₁ < n₂ < ⋯ with x_{nₖ} ∈ Iₖ — "
          "possible since each Iₖ contains xₙ for "
          "infinitely many n. Then |x_{nₖ} − c| ≤ "
          "(b−a)/2^{k−1} → 0, so x_{nₖ} → c by squeeze. "
          "∎",
          "Increasing indices make (x_{nₖ}) a genuine "
          "subsequence; shared intervals force "
          "convergence.")],
        "Choosing x_{nₖ} ∈ Iₖ without n₁ < n₂ < ⋯: "
        "indices must strictly increase or the result is "
        "not a subsequence (Boman: after x₁₀₀ the next "
        "index must exceed 100). 'Infinitely many n' at "
        "each stage is what makes increasing choices "
        "possible.",
        AUTHORED),
      "2": lvl(
        ["Prove Bolzano–Weierstrass rigorously for "
         "sequences in [a, b]",
         "Extend honestly to the recorded bounded-set "
         "statement"],
        [("Where this proof sits",
          "Logical ancestry: Completeness + Archimedean "
          "Property → nested intervals with lengths → 0 "
          "→ common point c → subsequence squeezed to c "
          "→ Theorem — Bolzano–Weierstrass Theorem. The "
          "steps below reproduce the recorded main proof "
          "(MN-PRF-000047) rigorously.",
          "Two prerequisites, two distinct jobs: "
          "existence of c, smallness of lengths."),
         ("Step 1",
          "Let x : ℕ → ℝ with xₙ ∈ [a, b] for all n. "
          "Set I₁ = [a, b]. Given Iₖ = [aₖ, bₖ] "
          "containing xₙ for infinitely many n, let "
          "mₖ be its midpoint. At least one of "
          "[aₖ, mₖ], [mₖ, bₖ] contains xₙ for "
          "infinitely many n (else their union Iₖ "
          "would contain only finitely many); take it "
          "as I_{k+1}. Then a₁ ≤ a₂ ≤ ⋯ ≤ b₂ ≤ b₁ and "
          "bₖ − aₖ = (b−a)/2^{k−1}.",
          "Bisection invariant: nested, halving, "
          "infinitely populated (Boman & Rogers)."),
         ("Step 2",
          "Lengths tend to 0: (b−a)/2^{k−1} → 0 since "
          "2^{k−1} ≥ k (induction) and 1/k → 0 by the "
          "Archimedean property (MN-THM-000025). By "
          "completeness (nested intervals: sup{aₖ} "
          "exists and lies in every Iₖ), ⋂Iₖ contains "
          "a point c; length → 0 makes it unique, and "
          "c ∈ [a, b].",
          "sup{aₖ} via MN-THM-000024; smallness via "
          "MN-THM-000025 — both edges spent here."),
         ("Step 3",
          "Choose inductively nₖ with n₁ < n₂ < ⋯ and "
          "x_{nₖ} ∈ Iₖ: given n₁,…,n_{k−1}, infinitely "
          "many indices n have xₙ ∈ Iₖ, so one exceeds "
          "n_{k−1}. Let φ(k) = nₖ; φ is strictly "
          "monotone.",
          "'Infinitely many' is exactly the licence to "
          "choose ever-larger indices."),
         ("Step 4",
          "Both x_{nₖ} and c lie in Iₖ, so "
          "|x_{nₖ} − c| ≤ bₖ − aₖ = (b−a)/2^{k−1} → 0; "
          "by squeeze x∘φ → c. For a general bounded "
          "s, enclose s in some [a, b]; the limit c "
          "then lies in closure s (every neighbourhood "
          "of c contains terms of s), giving the "
          "recorded statement. ∎",
          "Squeeze closes the proof; the [a, b] case "
          "implies the bounded-set case as stated.")],
        "Presenting the monotone-subsequence proof as "
        "needing no completeness: bounded monotone "
        "convergence is completeness in disguise (the "
        "limit is sup of the range). Both recorded "
        "routes spend completeness; they differ in "
        "construction (bisection vs peaks), not in "
        "foundations.",
        "main-proof")},
     "Cycle 22: admitted (Path C, Bolzano–Weierstrass "
     "Theorem) — Bolzano 1817; Weierstrass 1860s."),
]

# ---------------- proofs ----------------
def ev_main(l1_ref, l1_note, peer_note, fml_note, vrf, indep_id,
            indep_note, ai_note):
    return {
     "established_proof_in_literature":
        {"value": "present", "evidence_ref": l1_ref,
         "note": l1_note},
     "peer_reviewed_publication":
        {"value": "absent", "evidence_ref": None,
         "note": peer_note},
     "formal_lean_verification":
        {"value": "present", "evidence_ref": vrf,
         "note": fml_note},
     "independent_reproduction":
        {"value": "present", "evidence_ref": indep_id,
         "note": indep_note},
     "ai_contribution":
        {"value": "absent", "evidence_ref": None,
         "note": ai_note}}

def ev_indep(l1_ref, l1_note, main_id, main_vrf, indep_note):
    return {
     "established_proof_in_literature":
        {"value": "present", "evidence_ref": l1_ref,
         "note": l1_note},
     "peer_reviewed_publication":
        {"value": "absent", "evidence_ref": None,
         "note": "Textbook/encyclopedia literature, not a "
                 "journal publication."},
     "formal_lean_verification":
        {"value": "absent", "evidence_ref": None,
         "note": f"No separate formalisation of this route "
                 f"is recorded; the theorem's formal "
                 f"verification is recorded on the main "
                 f"proof ({main_id}) via {main_vrf}."},
     "independent_reproduction":
        {"value": "present", "evidence_ref": main_id,
         "note": indep_note},
     "ai_contribution":
        {"value": "absent", "evidence_ref": None,
         "note": "None."}}

def ai_main(vrf, disc_note):
    return {
     "ai_discovery": {"value": "none", "agent_id": None,
                      "evidence_ref": None, "note": disc_note},
     "ai_formalisation":
        {"value": "none", "agent_id": None,
         "evidence_ref": None,
         "note": "Formalised versions exist in Lean/Mathlib "
                 "— translation of an existing result, not a "
                 "new discovery."},
     "ai_verification":
        {"value": "evidenced", "agent_id": "MN-AGT-000001",
         "evidence_ref": vrf,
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

def prf(id_, thm_id, title, route, proof, mistakes, technique,
        author, author_note, date, pubref, urls, fml, vstatus,
        evidence, ai, anc_l, anc_h, reason):
    return {"id": id_, "theorem_id": thm_id, "title": title,
            "route_class": route, "proof": proof,
            "mistakes": mistakes, "technique": technique,
            "author": author, "author_note": author_note,
            "date": date, "publication_reference": pubref,
            "source_url": urls, "formalisation": fml,
            "verification_status": vstatus,
            "human_review_status": "unreviewed",
            "status": "PROVED", "evidence": evidence,
            "ai_contribution": ai, "ancestry_logical": anc_l,
            "ancestry_historical": anc_h,
            "revision_history": rev(reason)}

PEER_CLASSICAL = ("The result predates the modern peer-review "
                  "system, and this record's verified sources "
                  "are encyclopedia articles and university "
                  "textbooks — no peer-reviewed journal "
                  "publication is claimed. Its authority is "
                  "the literature record itself.")
AI_CLASSICAL = ("None in the discovery — a classical human "
                "proof. AI formalisation of a classic like "
                "this would be translation work, not a new "
                "discovery, and none is claimed here.")

proofs = [
 prf("MN-PRF-000039", "MN-THM-000022",
     "Induction implies well-ordering — the main proof",
     "main",
     ["<strong>Suppose S has no least element.</strong> Let "
      "S ⊆ ℕ be non-empty and suppose, for contradiction, "
      "that S has no least element.",
      "<strong>Every natural stays out.</strong> We show "
      "n ∉ S for every n by strong induction. Fix n and "
      "suppose every m &lt; n is outside S. If n ∈ S, then "
      "every x ∈ S satisfies x ≥ n (x &lt; n is impossible "
      "by the induction hypothesis), so n would be the "
      "least element of S — contradiction. Hence n ∉ S. "
      "(For n = 0: 0 ∈ S would make 0 least, since 0 ≤ x "
      "for all x.)",
      "<strong>Contradiction.</strong> Strong induction "
      "gives S = ∅, contradicting non-emptiness. Therefore "
      "S has a least element a ∈ S with a ≤ x for all "
      "x ∈ S. ∎"],
     "Two slips recur: applying the principle where it "
     "fails — subsets of ℤ (arbitrarily small negatives) "
     "or of the positive reals (elements arbitrarily close "
     "to zero) need have no least element (Brilliant) — "
     "and circularity: 'take the least element' cannot be "
     "used inside the proof that least elements exist. "
     "The empty set has no least element; non-emptiness "
     "is essential.",
     "strong induction by contradiction (induction ⟹ "
     "well-ordering)",
     "unknown",
     "Standard equivalence proof: Brilliant's 'proof of "
     "the well-ordering principle using induction' (S with "
     "no least element, complement T, strong induction "
     "that every positive integer is in T); Wikipedia "
     "records that in Peano arithmetic the principle 'is "
     "derived from the principle of mathematical "
     "induction'. No single traceable author is claimed.",
     "unknown",
     ["MN-SRC-000060", "MN-SRC-000059"],
     ["https://brilliant.org/wiki/the-well-ordering-principle/",
      "https://en.wikipedia.org/wiki/Well-ordering_principle"],
     "MN-FML-000024", "verified",
     ev_main("MN-SRC-000060",
       "Brilliant, 'The Well-ordering Principle': 'Every "
       "nonempty subset S of the positive integers has a "
       "least element', proved from induction — 'Let S be "
       "a subset of the positive integers with no least "
       "element … every positive integer is in T, by "
       "strong induction. So S is the empty set.' "
       "Wikipedia: in Peano arithmetic 'the principle is "
       "derived from the principle of mathematical "
       "induction'.",
       PEER_CLASSICAL,
       "Formalised in Mathlib as Nat.find_spec + "
       "Nat.find_min' (Mathlib/Data/Nat/Find.lean:70, :78) "
       "in one conjunction example. Local MATHNET replay: "
       "VerifyClassics.lean type-checked it against the "
       "Mathlib v4.36.0 pre-built cache, exit 0, no axioms "
       "used; upstream proofs not recompiled from source.",
       "MN-VRF-000025", "MN-PRF-000040",
       "The least-witness search (MN-PRF-000040) "
       "constructs the least element by testing 0, 1, 2, "
       "… in turn (Nat.find) — a search procedure, not "
       "an induction over the complement. (No independent "
       "re-run of MATHNET's own Lean check exists yet — "
       "backlog MN-BL-11.)",
       AI_CLASSICAL),
     ai_main("MN-VRF-000025",
             "Absent — human discovery (classical property "
             "of ℕ)."),
     [{"title": "Induction", "kind": "concept",
       "concept_id": "c-induct",
       "desc": "Strong induction: if every m < n is "
               "outside S then n is outside S. The engine "
               "of the proof."},
      {"title": "Proof by contradiction", "kind": "concept",
       "concept_id": "c-contra",
       "desc": "Assume S non-empty with no least element "
               "and derive S = ∅."},
      {"title": "No least element empties S", "kind": "text",
       "desc": "The first member of S would be least; "
               "with no least member there is no first "
               "member, so S is empty."},
      {"title": "Theorem — Well-Ordering Principle",
       "kind": "theorem", "theorem_id": "MN-THM-000022",
       "desc": "The conclusion: every non-empty S ⊆ ℕ "
               "has a least element."}],
     [{"when": "unknown",
       "title": "Classical property of ℕ",
       "desc": "Well-ordering of the naturals, equivalent "
               "to induction; in Peano arithmetic derived "
               "from induction taken as basic (Wikipedia). "
               "No first proof traced."}],
     "Cycle 22: admitted with the Well-Ordering Principle "
     "(MN-THM-000022) as the main proof."),
 prf("MN-PRF-000040", "MN-THM-000022",
     "The least-witness search (Nat.find)",
     "independent_route",
     ["<strong>Search upward from 0.</strong> Given "
      "S ⊆ ℕ non-empty with decidable membership, test "
      "0, 1, 2, … in turn for membership in S. "
      "Non-emptiness supplies a witness w ∈ S, so the "
      "search stops no later than w.",
      "<strong>The first hit is in S.</strong> Let a be "
      "the first number the search accepts. By "
      "construction a ∈ S (Mathlib: Nat.find_spec — "
      "'Nat.find_spec is the proof that Nat.find hp "
      "satisfies p').",
      "<strong>The first hit is least.</strong> If "
      "x ∈ S with x &lt; a, the search would have "
      "accepted x earlier. Hence a ≤ x for every x ∈ S "
      "(Mathlib: Nat.find_min' — 'if m does satisfy p "
      "then Nat.find hp ≤ m'). For arbitrary S, "
      "classical logic supplies the decidability the "
      "search tests. ∎"],
     "The search needs decidable membership to test "
     "candidates; for arbitrary sets of naturals that "
     "decidability is classical, not computational — "
     "Nat.find is noncomputable in general (the "
     "formalisation opens `classical`). Presenting the "
     "search as an algorithm for arbitrary S would "
     "overstate it; it is a least-witness construction "
     "relative to a membership test.",
     "least-witness search (Nat.find / Nat.findX upward "
     "search)",
     "unknown",
     "Mathlib's Nat.find API (Mathlib/Data/Nat/Find.lean): "
     "Nat.findX searches upward by well-founded recursion, "
     "testing p m at each m and returning the first "
     "success with proofs Nat.find_spec and "
     "Nat.find_min'. The route is the constructive "
     "content of those declarations; no single traceable "
     "historical author is claimed.",
     "unknown",
     ["MN-SRC-000008"],
     ["https://github.com/leanprover-community/mathlib4"],
     None, "not_attempted",
     ev_indep("MN-SRC-000008",
       "Mathlib, Mathlib/Data/Nat/Find.lean: 'Nat.find_spec "
       "is the proof that Nat.find hp satisfies p' and "
       "'Nat.find_min' is the proof that if m does satisfy "
       "p then Nat.find hp ≤ m'; Nat.findX is defined by "
       "upward search ('if pm : p m then ⟨m, pm, al⟩ else "
       "… IH …'), i.e. the least witness is constructed "
       "by testing candidates in order.",
       "MN-PRF-000039", "MN-VRF-000025",
       "Independent of the induction route: it exhibits "
       "the least element by an explicit upward search "
       "bounded by any witness, rather than emptying S "
       "by strong induction."),
     AI_NONE,
     [{"title": "Upward search", "kind": "text",
       "desc": "Test 0, 1, 2, … for membership; a witness "
               "w ∈ S bounds the search."},
      {"title": "First hit is least", "kind": "text",
       "desc": "Nat.find_spec gives a ∈ S; Nat.find_min' "
               "gives a ≤ x for all x ∈ S."},
      {"title": "Theorem — Well-Ordering Principle",
       "kind": "theorem", "theorem_id": "MN-THM-000022",
       "desc": "The conclusion: the search returns a "
               "least element of any non-empty S ⊆ ℕ."}],
     [{"when": "unknown",
       "title": "The least-witness search",
       "desc": "Constructive least-witness search, "
               "formalised as Nat.find in Mathlib "
               "(Find.lean). Date of first use unknown."}],
     "Cycle 22: admitted with the Well-Ordering Principle "
     "(MN-THM-000022) as an independent route."),
 prf("MN-PRF-000041", "MN-THM-000023",
     "The least-remainder proof — the main proof",
     "main",
     ["<strong>Collect candidate remainders.</strong> "
      "Fix m, n ∈ ℕ with n &gt; 0. Let R = {r : ∃ q, "
      "m = nq + r}. R is non-empty: m ∈ R (q = 0).",
      "<strong>Take the least remainder.</strong> By the "
      "well-ordering principle (MN-THM-000022), R has a "
      "least element r, with m = nq + r for some q. Then "
      "r &lt; n: if r ≥ n, then m = n(q+1) + (r−n) puts "
      "r−n ∈ R with r−n &lt; r, contradicting leastness.",
      "<strong>Uniqueness by subtraction.</strong> If "
      "also m = nq' + r' with r' &lt; n, then in ℤ "
      "n(q−q') = r'−r, so n divides r'−r. But "
      "|r'−r| &lt; n, forcing r'−r = 0; hence r' = r "
      "and n(q−q') = 0 with n &gt; 0 gives q' = q. The "
      "quotient and remainder exist and are unique. ∎"],
     "The classic slip is omitting the bound: pairs like "
     "17 = 3·4 + 5 satisfy the equation but not r &lt; n, "
     "so existence of some pair is not uniqueness. A "
     "second slip is treating the theorem as the "
     "long-division procedure — it is 'a theorem and not "
     "an algorithm' (Wikipedia); the algorithm is what "
     "the proof licenses. n = 0 is excluded throughout.",
     "well-ordering (least remainder) + subtraction "
     "uniqueness",
     "unknown",
     "Standard textbook proof: Wikipedia's existence "
     "proof takes 'q and r … for which r is nonnegative "
     "and minimal' and notes 'Other proofs use the "
     "well-ordering principle … to make the reasoning "
     "simpler'; uniqueness by b(q−q′) = r′−r with "
     "|r′−r| &lt; |b|. The Oklahoma notes state the "
     "theorem (unique q, r with a = qb + r, 0 ≤ r &lt; "
     "|b|). No single traceable author is claimed.",
     "unknown",
     ["MN-SRC-000061", "MN-SRC-000062"],
     ["https://en.wikipedia.org/wiki/Euclidean_division",
      "https://math.ou.edu/~alutz/andrews-notes-0617.pdf"],
     "MN-FML-000026", "verified",
     ev_main("MN-SRC-000061",
       "Wikipedia, 'Euclidean division': division theorem "
       "— 'there exist unique integers q and r such that "
       "a=bq+r and 0≤r<|b|'; existence by minimal "
       "remainder ('Let q and r be such a pair of numbers "
       "for which r is nonnegative and minimal'), with "
       "well-ordering proofs noted; uniqueness by "
       "'b(q−q′)=r′−r … |r′−r|<|b| … r′−r=0'. Oklahoma "
       "notes state the same theorem with example "
       "18 = 4·4 + 2.",
       PEER_CLASSICAL,
       "Formalised with Lean core declarations "
       "Nat.div_add_mod (Init/Data/Nat/Div/Basic.lean:241) "
       "and Nat.mod_lt (Init/Prelude.lean:2418) in one "
       "existence-and-uniqueness example. Local MATHNET "
       "replay: VerifyClassics.lean type-checked it "
       "against the Lean 4.36.0 / Mathlib v4.36.0 cache, "
       "exit 0; upstream proofs not recompiled from "
       "source.",
       "MN-VRF-000027", "MN-PRF-000042",
       "The strong-induction proof (MN-PRF-000042) "
       "descends on m (m &lt; n trivial; else divide "
       "m−n) instead of taking a least remainder — a "
       "genuinely different existence argument sharing "
       "only the subtraction uniqueness. (No independent "
       "re-run of MATHNET's own Lean check exists yet — "
       "backlog MN-BL-11.)",
       AI_CLASSICAL),
     ai_main("MN-VRF-000027",
             "Absent — human discovery (implicit in Euclid, "
             "c. 300 BCE)."),
     [{"title": "Well-Ordering Principle", "kind": "theorem",
       "theorem_id": "MN-THM-000022",
       "desc": "Every non-empty set of naturals has a "
               "least element — applied to the candidate "
               "remainders R."},
      {"title": "Divisibility & parity", "kind": "concept",
       "concept_id": "c-div",
       "desc": "Remainder 0 is exact divisibility; the "
               "uniqueness step is n ∣ (r′−r)."},
      {"title": "Least remainder is < n", "kind": "text",
       "desc": "If r ≥ n then r−n ∈ R is smaller, "
               "contradicting leastness."},
      {"title": "Uniqueness by subtraction", "kind": "text",
       "desc": "n(q−q′) = r′−r with |r′−r| < n forces "
               "r′ = r and q′ = q."},
      {"title": "Theorem — Division Algorithm",
       "kind": "theorem", "theorem_id": "MN-THM-000023",
       "desc": "The conclusion: unique q, r with "
               "m = nq + r and r < n."}],
     [{"when": "c. 300 BCE",
       "title": "Euclid's repeated subtraction",
       "desc": "Elements VII.1–2 find the greatest "
               "common measure by anthyphairesis, 'the "
               "less being continually subtracted in turn "
               "from the greater'; Euclid apparently did "
               "not know the existence-and-uniqueness "
               "theorem as stated (Wikipedia)."},
      {"when": "20th century",
       "title": "The name 'Euclidean division'",
       "desc": "The term was introduced in the 20th "
               "century as shorthand for division of "
               "Euclidean rings (Wikipedia); the stated "
               "theorem is the textbook form (Burton "
               "2010, pp. 17–19)."}],
     "Cycle 22: admitted with the Division Algorithm "
     "(MN-THM-000023) as the main proof."),
 prf("MN-PRF-000042", "MN-THM-000023",
     "Strong induction on m",
     "independent_route",
     ["<strong>Small m is trivial.</strong> Fix n &gt; 0 "
      "and prove the claim by strong induction on m. If "
      "m &lt; n, take q = 0, r = m: m = n·0 + m with "
      "r = m &lt; n.",
      "<strong>Otherwise divide m−n.</strong> If m ≥ n, "
      "then m−n &lt; m, so the induction hypothesis "
      "gives m−n = nq + r with r &lt; n. Then "
      "m = n(q+1) + r, exhibiting quotient q+1 and "
      "remainder r for m.",
      "<strong>Uniqueness.</strong> As in the main "
      "proof: two divisions subtract to n(q−q') = r'−r "
      "with |r'−r| &lt; n, forcing r' = r and q' = q. ∎"],
     "Weak induction (m → m+1) does not directly work: "
     "the step reduces m to m−n, skipping n−1 cases, so "
     "the hypothesis must cover all smaller values — "
     "strong (second-principle) induction. Forgetting "
     "the m &lt; n base case leaves the descent with "
     "nowhere to land.",
     "strong induction on m (descent by n)",
     "unknown",
     "Standard descent proof: the Oklahoma notes state "
     "the Second Principle of Mathematical Induction "
     "('also sometimes called strong induction') and "
     "the division theorem it is applied to; Wikipedia's "
     "existence proof 'relies on the fact that a "
     "decreasing sequence of non-negative integers stops "
     "eventually' — the same descent. No single "
     "traceable author is claimed.",
     "unknown",
     ["MN-SRC-000062"],
     ["https://math.ou.edu/~alutz/andrews-notes-0617.pdf"],
     None, "not_attempted",
     ev_indep("MN-SRC-000062",
       "Oklahoma notes (Lutz): division theorem stated "
       "('there exists unique integers q and r such that "
       "a = qb + r where 0 ≤ r < |b|') and the Second "
       "Principle of Mathematical Induction stated and "
       "used ('also sometimes called strong induction'; "
       "hypothesis covers all k with 1 ≤ k ≤ n). "
       "Wikipedia's existence proof rests on 'a "
       "decreasing sequence of non-negative integers "
       "stops eventually' — descent on m by steps of n.",
       "MN-PRF-000041", "MN-VRF-000027",
       "Independent of the least-remainder route: "
       "existence is built by descent on m (subtract n "
       "until below n) rather than by well-ordering a "
       "set of remainders; only the subtraction "
       "uniqueness is shared."),
     AI_NONE,
     [{"title": "Induction", "kind": "concept",
       "concept_id": "c-induct",
       "desc": "Strong induction on m: assume the "
               "theorem for all smaller values."},
      {"title": "Descent by n", "kind": "text",
       "desc": "m ≥ n reduces to m−n < m; m < n is the "
               "base case q = 0, r = m."},
      {"title": "Theorem — Division Algorithm",
       "kind": "theorem", "theorem_id": "MN-THM-000023",
       "desc": "The conclusion: unique q, r with "
               "m = nq + r and r < n."}],
     [{"when": "unknown",
       "title": "The strong-induction proof",
       "desc": "Standard descent proof of the division "
               "theorem by strong induction on m. Date of "
               "first use unknown."}],
     "Cycle 22: admitted with the Division Algorithm "
     "(MN-THM-000023) as an independent route."),
 prf("MN-PRF-000043", "MN-THM-000024",
     "The Dedekind cut proof — the main proof",
     "main",
     ["<strong>Reals as cuts.</strong> Build ℝ as "
      "Dedekind cuts of ℚ: downward-closed sets of "
      "rationals with no greatest element, ordered by "
      "inclusion. Let X be a non-empty set of cuts, "
      "bounded above by some cut U.",
      "<strong>The union is a cut.</strong> Let "
      "M = ⋃_{L∈X} L. M ≠ ℚ since M ⊆ U ≠ ℚ; M has no "
      "largest element (each a ∈ M lies in some L ∈ X, "
      "which has an element above a); M is downward "
      "closed (c &lt; a ∈ L gives c ∈ L ⊆ M). So M is "
      "a cut — a real number.",
      "<strong>The union is the least upper bound.</strong> "
      "Every L ∈ X satisfies L ⊆ M, so M bounds X. If "
      "K &lt; M, some a ∈ M∖K lies in some L₀ ∈ X, so "
      "L₀ ⊄ K and K is not an upper bound. Hence M is "
      "the least upper bound of X: every non-empty "
      "bounded-above set of reals has a supremum. ∎"],
     "Two slips recur: running the union argument "
     "inside ℚ (the union at √2 is a cut, not a rational "
     "— completeness holds because ℝ includes all cuts "
     "by construction), and claiming sup S ∈ S (suprema "
     "need not be members: sup{x : x &lt; 2} = 2 ∉ S). "
     "In synthetic treatments completeness is an axiom; "
     "this proof is the construction theorem.",
     "Dedekind cut boundary (supremum as union of cuts)",
     ["MN-CON-000023"],
     "Richard Dedekind's cut construction (Continuity "
     "and Irrational Numbers, 1872); the recorded proof "
     "is Dumas & McCarthy Theorem 8.3: 'Let "
     "M=⋃_{L∈X} L … Therefore M is a Dedekind cut … It "
     "follows that M is the least upper bound for X.' "
     "Bolzano (1817) first recognised the property's "
     "importance (Wikipedia); Cantor's 1872 Cauchy "
     "construction is the independent route.",
     "1872",
     ["MN-SRC-000064", "MN-SRC-000063"],
     ["https://math.libretexts.org/Bookshelves/Mathematical_Logic_and_Proof/Transition_to_Higher_Mathematics_(Dumas_and_McCarthy)/08%3A_New_Page/8.05%3A_New_Page",
      "https://en.wikipedia.org/wiki/Least-upper-bound_property"],
     "MN-FML-000028", "verified",
     ev_main("MN-SRC-000064",
       "Dumas & McCarthy §8.5, Theorem 8.3: 'If X is a "
       "non-empty subset of D and is bounded above, then "
       "X has a least upper bound', proved by "
       "'M=⋃_{L∈X} L … Therefore M is a Dedekind cut … "
       "M is the least upper bound for X'; 'The least "
       "upper bound property is the essential property "
       "of real numbers that permits the main theorems "
       "of calculus.' Wikipedia: importance 'first "
       "recognized by Bernard Bolzano in his 1817 "
       "paper'.",
       PEER_CLASSICAL,
       "Formalised in Mathlib as Real.exists_isLUB "
       "(Mathlib/Algebra/Order/Archimedean/Real/Basic.lean:54). "
       "Local MATHNET replay: VerifyClassics.lean "
       "type-checked it against the Mathlib v4.36.0 "
       "pre-built cache, exit 0, standard axioms only; "
       "upstream proofs not recompiled from source. "
       "Mathlib's proof follows the Cauchy-construction "
       "route (see MN-PRF-000044), not the cut route "
       "recorded here.",
       "MN-VRF-000029", "MN-PRF-000044",
       "The Cauchy-sequence route (MN-PRF-000044) "
       "builds the supremum as the limit of rational "
       "approximations f(n)/n — Cantor's construction, "
       "and Mathlib's actual proof of exists_isLUB — "
       "rather than as a union of cuts. (No independent "
       "re-run of MATHNET's own Lean check exists yet — "
       "backlog MN-BL-11.)",
       AI_CLASSICAL),
     ai_main("MN-VRF-000029",
             "Absent — human discovery (Bolzano 1817; "
             "Dedekind/Cantor 1872)."),
     [{"title": "Continuity & completeness",
       "kind": "concept", "concept_id": "c-cont",
       "desc": "Completeness: ℝ has no gaps — every "
               "non-empty bounded set has a least upper "
               "bound. The definitions this theorem "
               "makes true."},
      {"title": "Dedekind cuts of ℚ", "kind": "text",
       "desc": "Reals as downward-closed sets of "
               "rationals with no greatest element, "
               "ordered by inclusion."},
      {"title": "Union of cuts is a cut", "kind": "text",
       "desc": "M = ⋃X inherits cut-hood from its "
               "members; boundedness keeps M ≠ ℚ."},
      {"title": "Union is least", "kind": "text",
       "desc": "Any K < M misses part of some member "
               "cut, so K is not an upper bound."},
      {"title": "Theorem — Completeness of the Real "
                "Numbers", "kind": "theorem",
       "theorem_id": "MN-THM-000024",
       "desc": "The conclusion: every non-empty "
               "bounded-above set of reals has a least "
               "upper bound."}],
     [{"when": "1817", "title": "Bolzano recognises the "
       "property",
       "desc": "Bernard Bolzano's Rein analytischer "
               "Beweis (1817) first recognised the "
               "importance of the least-upper-bound "
               "property (Wikipedia)."},
      {"when": "1872", "title": "Dedekind's cuts",
       "desc": "Richard Dedekind, Continuity and "
               "Irrational Numbers (1872): every cut "
               "corresponds to a rational or irrational "
               "number — completeness by construction."},
      {"when": "1872", "title": "Cantor's sequences",
       "desc": "Georg Cantor (Mathematische Annalen 5, "
               "1872) constructs ℝ from fundamental "
               "(Cauchy) sequences — the independent "
               "route's construction."}],
     "Cycle 22: admitted with the Completeness of the "
     "Real Numbers (MN-THM-000024) as the main proof."),
 prf("MN-PRF-000044", "MN-THM-000024",
     "The Cauchy-sequence construction (Mathlib's route)",
     "independent_route",
     ["<strong>Approximate the supremum from below.</strong> "
      "Let S ⊆ ℝ be non-empty, bounded above by U. For "
      "each n ≥ 1 let f(n) be the greatest integer with "
      "f(n) ≤ n·y for some y ∈ S (such integers are "
      "bounded above, so a greatest one exists). The "
      "rationals f(n)/n satisfy: f(n)/n ≤ y for some "
      "y ∈ S, and y &lt; f(n)/n + 1/n for every y ∈ S — "
      "within 1/n of the supremum from below.",
      "<strong>The approximations are Cauchy.</strong> "
      "For j, k large, |f(j)/j − f(k)/k| is small: each "
      "is within 1/j (resp. 1/k) of every member bound, "
      "so the sequence (f(n)/n) is a Cauchy sequence of "
      "rationals (Mathlib: IsCauSeq, with "
      "|f(j)/j − f(k)/k| &lt; ε for j, k ≥ ⌈ε⁻¹⌉).",
      "<strong>The limit is the supremum.</strong> In "
      "Cantor's construction the Cauchy sequence defines "
      "a real L = mk⟨f(n)/n⟩. L bounds S: if x ∈ S then "
      "x &lt; f(n)/n + 1/n for all n, forcing x ≤ L. L "
      "is least: f(n)/n ≤ y ≤ any upper bound, forcing "
      "L ≤ that bound. Hence L = sup S. This is "
      "Mathlib's proof of Real.exists_isLUB. ∎"],
     "The Cauchy route needs the Archimedean property "
     "as well as Cauchy convergence (Wikipedia: LUB 'can "
     "be proved from the Archimedean property together "
     "with the assumption that every Cauchy sequence … "
     "converges'); Cauchy completeness alone is weaker "
     "for ordered fields. In Mathlib there is no "
     "circularity: the Archimedean instance for ℝ is "
     "proved first, directly from CauSeq boundedness.",
     "Cauchy-sequence construction (supremum as limit "
     "of f(n)/n)",
     ["MN-CON-000013"],
     "Georg Cantor's construction of ℝ by fundamental "
     "(Cauchy) sequences (Mathematische Annalen 5, "
     "1872, pp. 123–132: 'each real number is "
     "represented as a Cauchy sequence of rational "
     "numbers'). Mathlib's Real.exists_isLUB proof "
     "follows this route literally: it builds "
     "g = ⟨fun n => f n / n, hg⟩ : CauSeq ℚ abs and "
     "takes the supremum to be mk g. Wikipedia's "
     "'Proof using Cauchy sequences' (halving "
     "Aₙ, Bₙ to a common limit) is the same "
     "construction idea in bisection form.",
     "1872",
     ["MN-SRC-000063", "MN-SRC-000008"],
     ["https://en.wikipedia.org/wiki/Least-upper-bound_property",
      "https://github.com/leanprover-community/mathlib4"],
     None, "not_attempted",
     ev_indep("MN-SRC-000063",
       "Wikipedia, 'Least-upper-bound property', Proof "
       "using Cauchy sequences: 'The least-upper-bound "
       "property can be proved from the Archimedean "
       "property together with the assumption that every "
       "Cauchy sequence of real numbers converges' — "
       "halving sequences Aₙ ≤ Bₙ with |Aₙ−Bₙ| → 0 "
       "share a limit L 'which must be the least upper "
       "bound for S'. Mathlib's exists_isLUB constructs "
       "the supremum as mk g for a rational Cauchy "
       "sequence g(n) = f(n)/n (Real/Basic.lean:54).",
       "MN-PRF-000043", "MN-VRF-000029",
       "Independent of the cut route: the supremum is "
       "built as a limit of rational approximations "
       "(Cantor/Mathlib) rather than as a union of cuts "
       "(Dedekind). The two 1872 constructions prove "
       "the same property by different objects."),
     AI_NONE,
     [{"title": "Rational approximations f(n)/n",
       "kind": "text",
       "desc": "Greatest integers f(n) ≤ n·y give "
               "rationals within 1/n below the supremum."},
      {"title": "Cauchy sequence", "kind": "text",
       "desc": "(f(n)/n) is Cauchy: gaps < ε once "
               "j, k ≥ ⌈ε⁻¹⌉ (Mathlib's hg)."},
      {"title": "Theorem — Completeness of the Real "
                "Numbers", "kind": "theorem",
       "theorem_id": "MN-THM-000024",
       "desc": "The conclusion: the Cauchy limit mk g "
               "is the least upper bound of S."}],
     [{"when": "1872", "title": "Cantor's fundamental "
       "sequences",
       "desc": "Cantor defines reals as equivalence "
               "classes of fundamental (Cauchy) sequences "
               "of rationals (Math. Annalen 5, 1872) — "
               "the construction Mathlib's ℝ follows."}],
     "Cycle 22: admitted with the Completeness of the "
     "Real Numbers (MN-THM-000024) as an independent "
     "route."),
 prf("MN-PRF-000045", "MN-THM-000025",
     "From completeness by contradiction — the main proof",
     "main",
     ["<strong>Suppose the multiples are trapped.</strong> "
      "Fix x &gt; 0 and y ∈ ℝ. Suppose no n ∈ ℕ has "
      "nx &gt; y. Then nx ≤ y for all n, so "
      "A = {nx : n ∈ ℕ} is non-empty and bounded above "
      "by y.",
      "<strong>Completeness gives q = sup A.</strong> "
      "By completeness (MN-THM-000024), q = sup A "
      "exists. Every (n+1)x ∈ A satisfies (n+1)x ≤ q, "
      "hence nx ≤ q − x for all n: q − x is an upper "
      "bound for A.",
      "<strong>Contradiction.</strong> q − x &lt; q "
      "(x &gt; 0), contradicting q being the least upper "
      "bound. Hence some n has nx &gt; y. Taking x = 1: "
      "every real y is below some natural n. ∎"],
     "The converse fails: Archimedean does not imply "
     "completeness (ℚ is Archimedean but incomplete), "
     "so this proof cannot be run backwards. A second "
     "slip is proving only the n &gt; x form and "
     "assuming nx &gt; y is automatic — the equivalence "
     "needs the y/x step (or Zakon's general-x proof "
     "as recorded).",
     "completeness + contradiction (sup{nx} trap)",
     "unknown",
     "Standard textbook proof: Zakon §2.5 Theorem 1, "
     "'Any complete field F is Archimedean', proved "
     "'(by contradiction)' via q = sup A and the "
     "smaller bound q−x. Wikipedia's variant excludes "
     "positive infinitesimals from the least upper "
     "bound property. Eudoxus/Archimedes own the "
     "statement (axiom), not this completeness proof; "
     "no single traceable proof author is claimed.",
     "unknown",
     ["MN-SRC-000066", "MN-SRC-000065"],
     ["https://math.libretexts.org/Bookshelves/Analysis/Mathematical_Analysis_(Zakon)/02%3A_Real_Numbers_and_Fields/2.05%3A_Some_Consequences_of_the_Completeness_Axiom",
      "https://en.wikipedia.org/wiki/Archimedean_property"],
     "MN-FML-000029", "verified",
     ev_main("MN-SRC-000066",
       "Zakon §2.5, Theorem 1: 'Any complete field F "
       "(e.g., E¹) is Archimedean … there is a natural "
       "n∈F such that nx>y', proved '(by contradiction) "
       "Suppose this fails … A={nx | n∈N} … by the "
       "assumed completeness of F, A has a supremum, "
       "say, q=sup A … q−x is another upper bound … "
       "impossible, since q=sup A is the least upper "
       "bound'; Corollary 1: '(∀y∈F)(∃m,n∈N) −m<y<n'.",
       PEER_CLASSICAL,
       "Formalised in Mathlib as exists_nat_gt "
       "(Mathlib/Algebra/Order/Archimedean/Defs.lean:76) "
       "instantiated at ℝ. Local MATHNET replay: "
       "VerifyClassics.lean type-checked it against the "
       "Mathlib v4.36.0 pre-built cache, exit 0, "
       "standard axioms only; upstream proofs not "
       "recompiled from source. Mathlib's ℝ instance "
       "follows the construction route (MN-PRF-000046); "
       "the completeness route recorded here is the "
       "classical literature proof.",
       "MN-VRF-000030", "MN-PRF-000046",
       "The construction route (MN-PRF-000046) bounds a "
       "rational Cauchy representative directly — no "
       "supremum, no contradiction — and is Mathlib's "
       "actual instance proof. (No independent re-run "
       "of MATHNET's own Lean check exists yet — "
       "backlog MN-BL-11.)",
       AI_CLASSICAL),
     ai_main("MN-VRF-000030",
             "Absent — human discovery (Eudoxus / "
             "Archimedes, antiquity)."),
     [{"title": "Completeness of the Real Numbers",
       "kind": "theorem", "theorem_id": "MN-THM-000024",
       "desc": "Every non-empty bounded-above set has "
               "a supremum — applied to A = {nx}."},
      {"title": "Proof by contradiction", "kind": "concept",
       "concept_id": "c-contra",
       "desc": "Assume nx ≤ y for all n; the assumed "
               "trap produces its own smaller bound."},
      {"title": "q − x is a smaller bound", "kind": "text",
       "desc": "(n+1)x ≤ q for all n gives nx ≤ q−x; "
               "q−x < q contradicts leastness."},
      {"title": "Theorem — Archimedean Property",
       "kind": "theorem", "theorem_id": "MN-THM-000025",
       "desc": "The conclusion: some n has nx > y; "
               "with x = 1, every real is below a "
               "natural."}],
     [{"when": "4th century BCE", "title": "Eudoxus and "
       "Elements V",
       "desc": "Elements V Definition 4: magnitudes "
               "have a ratio when multiples can exceed "
               "one another; Archimedes credited the "
               "property to Eudoxus (Wikipedia)."},
      {"when": "c. 225 BCE", "title": "Archimedes' Axiom V",
       "desc": "Axiom V of On the Sphere and Cylinder; "
               "Stolz named it 'Archimedean' in the "
               "1880s (Wikipedia)."},
      {"when": "unknown", "title": "The completeness "
       "proof",
       "desc": "Modern textbook derivation of "
               "Archimedean from completeness (Zakon "
               "Theorem 1). Date of first use unknown."}],
     "Cycle 22: admitted with the Archimedean Property "
     "(MN-THM-000025) as the main proof."),
 prf("MN-PRF-000046", "MN-THM-000025",
     "The Cauchy-construction route (Mathlib's instance)",
     "independent_route",
     ["<strong>A real is a limit of rationals.</strong> "
      "In Cantor's construction (Mathlib's ℝ), x is "
      "represented by a rational Cauchy sequence f. "
      "Cauchy sequences are bounded: there is a "
      "rational M with |f(i)| &lt; M for all i "
      "(Mathlib: CauSeq.bounded').",
      "<strong>Bound the bound by a natural.</strong> "
      "Rationals are Archimedean elementarily: some "
      "n ∈ ℕ has M &lt; n (take n above the numerator "
      "of M, e.g. via floor). Since every f(i) ≤ M, "
      "the limit satisfies x ≤ M.",
      "<strong>Conclusion.</strong> x ≤ M &lt; n, so "
      "x &lt; n: every real is below a natural number. "
      "No supremum and no contradiction — the bound "
      "is read off the representing sequence. This is "
      "Mathlib's Real.instArchimedean. ∎"],
     "Boundedness of Cauchy sequences is the step to "
     "check: a Cauchy sequence is eventually within 1 "
     "of some term, and finitely many early terms are "
     "bounded separately — skipping the finite head "
     "leaves the bound unjustified. The route also "
     "needs ℚ Archimedean (elementary, via floor); it "
     "does not prove that from nothing.",
     "Cauchy construction (bounded representative ⟹ "
     "integer bound)",
     ["MN-CON-000013"],
     "Cantor's construction (1872) makes every real a "
     "limit of rationals; Mathlib's instance "
     "Real.instArchimedean proves Archimedean ℝ "
     "exactly this way: 'archimedean_iff_rat_le.2 fun "
     "x => Real.ind_mk x fun f => let ⟨M, _, H⟩ := "
     "f.bounded' 0 …' (Real/Basic.lean). Wikipedia: "
     "'By this construction, the field of real numbers "
     "is Archimedean both as an ordered field and as "
     "a normed field.'",
     "1872",
     ["MN-SRC-000065", "MN-SRC-000008"],
     ["https://en.wikipedia.org/wiki/Archimedean_property",
      "https://github.com/leanprover-community/mathlib4"],
     None, "not_attempted",
     ev_indep("MN-SRC-000065",
       "Wikipedia, 'Archimedean property': 'The "
       "completion with respect to the usual absolute "
       "value … is the field of real numbers. By this "
       "construction, the field of real numbers is "
       "Archimedean both as an ordered field and as a "
       "normed field.' Mathlib's instance is the "
       "construction proof: bounded' gives M with "
       "|f(i)| bounded, and mk_le_of_forall_le lifts "
       "the rational bound to ℝ (Real/Basic.lean, "
       "instArchimedean).",
       "MN-PRF-000045", "MN-VRF-000030",
       "Independent of the completeness route: the "
       "integer bound is extracted from a bounded "
       "rational representative instead of deriving a "
       "contradiction from sup{nx}. It also explains "
       "why Mathlib's exists_isLUB may use "
       "exists_nat_gt without circularity."),
     AI_NONE,
     [{"title": "Bounded Cauchy representative",
       "kind": "text",
       "desc": "x = lim f, f rational Cauchy, hence "
               "|f(i)| < M for some rational M "
               "(bounded')."},
      {"title": "Integer bound", "kind": "text",
       "desc": "Some n ∈ ℕ exceeds M (ℚ Archimedean "
               "by floor); x ≤ M < n."},
      {"title": "Theorem — Archimedean Property",
       "kind": "theorem", "theorem_id": "MN-THM-000025",
       "desc": "The conclusion: every real x satisfies "
               "x < n for some natural n."}],
     [{"when": "1872", "title": "Cantor's construction "
       "is Archimedean",
       "desc": "Reals as Cauchy classes: bounded "
               "representatives give integer bounds "
               "directly (Cantor 1872; Mathlib "
               "instArchimedean)."}],
     "Cycle 22: admitted with the Archimedean Property "
     "(MN-THM-000025) as an independent route."),
 prf("MN-PRF-000047", "MN-THM-000026",
     "The bisection proof — the main proof",
     "main",
     ["<strong>Halve, keeping infinitely many terms.</strong> "
      "Let xₙ ∈ [a, b] for all n (a bounded s lies in "
      "some [a, b]). I₁ = [a, b] contains xₙ for "
      "infinitely many n. Halve at the midpoint: one "
      "half contains xₙ for infinitely many n (else "
      "both halves finitely many, contradicting "
      "infinitely many in total). Keep it as I₂; "
      "repeat to get nested Iₖ with bₖ − aₖ = "
      "(b−a)/2^{k−1}, each containing xₙ for infinitely "
      "many n.",
      "<strong>The intervals close on one point.</strong> "
      "Lengths (b−a)/2^{k−1} → 0 by the Archimedean "
      "property (MN-THM-000025: 2^{k−1} eventually "
      "exceeds (b−a)/ε). By completeness "
      "(MN-THM-000024, nested intervals via sup{aₖ}), "
      "there is a unique c in every Iₖ, with "
      "c ∈ [a, b].",
      "<strong>Choose the subsequence.</strong> Pick "
      "n₁ &lt; n₂ &lt; ⋯ with x_{nₖ} ∈ Iₖ — possible "
      "since each Iₖ holds xₙ for infinitely many n. "
      "Then |x_{nₖ} − c| ≤ (b−a)/2^{k−1} → 0, so "
      "x_{nₖ} → c. For general bounded s the limit "
      "lies in closure s. ∎"],
     "Three slips recur: concluding the whole sequence "
     "converges ((−1)ⁿ refutes it — only a subsequence "
     "is promised); choosing x_{nₖ} ∈ Iₖ without "
     "strictly increasing indices (after x₁₀₀ the next "
     "index must exceed 100, Boman & Rogers); and "
     "dropping boundedness ((n) has no convergent "
     "subsequence). The limit lies in closure s, not "
     "necessarily in s.",
     "bisection (nested intervals; completeness + "
     "Archimedean)",
     ["MN-CON-000016"],
     "Bolzano first proved the theorem in 1817 as a "
     "lemma for the intermediate value theorem "
     "(Wikipedia); the recorded bisection form is the "
     "standard nested-intervals proof: Boman & Rogers "
     "§7.3 ('either xn∈[a1,m1] for infinitely many n "
     "or xn∈[m1,b1] for infinitely many n … By "
     "properties 1-5 and the NIP, there exists a "
     "unique c') and Wikipedia's alternative proof "
     "('Because we halve the length of an interval at "
     "each step, the limit of the interval's length "
     "is zero'). Weierstrass's independent proof "
     "(1860s) is credited on the theorem record.",
     "1817",
     ["MN-SRC-000068", "MN-SRC-000067"],
     ["https://math.libretexts.org/Bookshelves/Analysis/Real_Analysis_(Boman_and_Rogers)/07%3A_Intermediate_and_Extreme_Values/7.03%3A_The_Bolzano-Weierstrass_Theorem",
      "https://en.wikipedia.org/wiki/Bolzano%E2%80%93Weierstrass_theorem"],
     "MN-FML-000030", "verified",
     ev_main("MN-SRC-000068",
       "Boman & Rogers §7.3, Theorem 2: 'Let (xn) be a "
       "sequence of real numbers such that xn∈[a,b], "
       "∀n. Then there exists c∈[a,b] and a "
       "subsequence (xnk), such that lim xnk = c', "
       "proved by bisection: 'b2−a2=½(b1−a1) … "
       "lim (bk−ak) = (1/2^{k−1})(b1−a1) = 0 … By "
       "properties 1-5 and the NIP, there exists a "
       "unique c'; (−1)ⁿ example included. Wikipedia "
       "gives the same nested-intervals proof.",
       PEER_CLASSICAL,
       "Formalised in Mathlib as "
       "tendsto_subseq_of_bounded "
       "(Mathlib/Topology/MetricSpace/Sequences.lean:39) "
       "at ℝ. Local MATHNET replay: VerifyClassics.lean "
       "type-checked it against the Mathlib v4.36.0 "
       "pre-built cache, exit 0, standard axioms only; "
       "upstream proofs not recompiled from source. "
       "Mathlib's proof runs through sequential "
       "compactness of closed bounded sets, not "
       "bisection — recorded honestly on MN-FML-000030.",
       "MN-VRF-000031", "MN-PRF-000048",
       "The monotone-subsequence proof (MN-PRF-000048) "
       "extracts a monotone subsequence by the peak "
       "argument and converges it by monotone "
       "convergence — no interval halving. (No "
       "independent re-run of MATHNET's own Lean check "
       "exists yet — backlog MN-BL-11.)",
       AI_CLASSICAL),
     ai_main("MN-VRF-000031",
             "Absent — human discovery (Bolzano 1817; "
             "Weierstrass 1860s)."),
     [{"title": "Completeness of the Real Numbers",
       "kind": "theorem", "theorem_id": "MN-THM-000024",
       "desc": "Nested intervals meet: sup{aₖ} lies in "
               "every Iₖ (nested interval property)."},
      {"title": "Archimedean Property", "kind": "theorem",
       "theorem_id": "MN-THM-000025",
       "desc": "Lengths (b−a)/2^{k−1} → 0: 2^{k−1} "
               "exceeds any bound, so intervals shrink "
               "to the point."},
      {"title": "Continuity & completeness",
       "kind": "concept", "concept_id": "c-cont",
       "desc": "Limits and closure: the subsequence "
               "converges to a point of closure s."},
      {"title": "Halve and keep infinitely many terms",
       "kind": "text",
       "desc": "One half always retains infinitely "
               "many terms; nested Iₖ with lengths "
               "(b−a)/2^{k−1}."},
      {"title": "Theorem — Bolzano–Weierstrass Theorem",
       "kind": "theorem", "theorem_id": "MN-THM-000026",
       "desc": "The conclusion: x_{nₖ} → c with "
               "n₁ < n₂ < ⋯ and c ∈ closure s."}],
     [{"when": "1817", "title": "Bolzano's lemma",
       "desc": "Bolzano first proved the theorem in "
               "1817 as a lemma in the proof of the "
               "intermediate value theorem (Wikipedia)."},
      {"when": "1860s", "title": "Weierstrass's "
       "independent proof",
       "desc": "'Some fifty years later the result was "
               "identified as significant in its own "
               "right, and proven again by Weierstrass' "
               "(Wikipedia); Boman & Rogers: "
               "'independently proven by Karl "
               "Weierstrass'."}],
     "Cycle 22: admitted with the Bolzano–Weierstrass "
     "Theorem (MN-THM-000026) as the main proof."),
 prf("MN-PRF-000048", "MN-THM-000026",
     "The monotone subsequence (peak) proof",
     "independent_route",
     ["<strong>Peaks.</strong> Call n a peak index of "
      "(xₙ) if xₘ ≤ xₙ for every m &gt; n — no later "
      "term exceeds xₙ.",
      "<strong>Infinitely many peaks:</strong> the peak "
      "terms x_{n₁} ≥ x_{n₂} ≥ ⋯ form a "
      "non-increasing subsequence. <strong>Finitely "
      "many peaks:</strong> past the last peak, every "
      "index is beaten later, so choose "
      "n₁ &lt; n₂ &lt; ⋯ with x_{n₁} &lt; x_{n₂} &lt; "
      "⋯ — a strictly increasing subsequence. Either "
      "way (xₙ) has a monotone subsequence.",
      "<strong>Bounded monotone converges.</strong> "
      "The monotone subsequence is bounded (the "
      "original sequence is), so by monotone "
      "convergence — completeness: its supremum (or "
      "infimum) is its limit — it converges. ∎"],
     "Monotone convergence is completeness in disguise: "
     "the limit is sup of the subsequence's range, so "
     "this route spends completeness just as bisection "
     "does — the independence is in construction "
     "(peaks vs halving), not foundations. Also: peaks "
     "give a non-increasing (not necessarily strictly "
     "decreasing) subsequence; equal terms are allowed.",
     "monotone subsequence via peaks + bounded monotone "
     "convergence",
     "unknown",
     "Standard proof: Wikipedia's main proof ('Lemma: "
     "Every infinite sequence (xn) in R has an infinite "
     "monotone subsequence' via 'peak index', then "
     "'It follows from the monotone convergence "
     "theorem that this subsequence converges'), "
     "citing Bartle & Sherbert (2000, pp. 78–79) and "
     "Fitzpatrick (2006). No single traceable author "
     "for this route is claimed; Weierstrass's "
     "independent proof is credited on the theorem "
     "record.",
     "unknown",
     ["MN-SRC-000067"],
     ["https://en.wikipedia.org/wiki/Bolzano%E2%80%93Weierstrass_theorem"],
     None, "not_attempted",
     ev_indep("MN-SRC-000067",
       "Wikipedia, 'Bolzano–Weierstrass theorem': "
       "'Lemma: Every infinite sequence (xn) in R has "
       "an infinite monotone subsequence'; peak proof "
       "— 'call a positive integer n … a \"peak index\" "
       "… when xm≤xn for every m>n' — infinitely many "
       "peaks give x_{n1}≥x_{n2}≥⋯, finitely many give "
       "x_{n1}<x_{n2}<⋯ past the final peak; 'It "
       "follows from the monotone convergence theorem "
       "that this subsequence converges.'",
       "MN-PRF-000047", "MN-VRF-000031",
       "Independent of bisection: monotonicity is "
       "extracted combinatorially (peaks) and "
       "convergence comes from monotone convergence "
       "(supremum of the range), not from nested "
       "intervals shrinking to a point."),
     AI_NONE,
     [{"title": "Peak indices", "kind": "text",
       "desc": "n is a peak if no later term exceeds "
               "xₙ; infinitely many peaks ⟹ "
               "non-increasing subsequence."},
      {"title": "Past the last peak", "kind": "text",
       "desc": "Finitely many peaks ⟹ every later "
               "index is beaten, building a strictly "
               "increasing subsequence."},
      {"title": "Theorem — Bolzano–Weierstrass Theorem",
       "kind": "theorem", "theorem_id": "MN-THM-000026",
       "desc": "The conclusion: the bounded monotone "
               "subsequence converges (monotone "
               "convergence = completeness)."}],
     [{"when": "unknown", "title": "The peak proof",
       "desc": "Standard monotone-subsequence proof "
               "(Wikipedia; Bartle & Sherbert pp. "
               "78–79). Date of first use unknown."}],
     "Cycle 22: admitted with the Bolzano–Weierstrass "
     "Theorem (MN-THM-000026) as an independent route."),
]

# ---------------- formal proofs ----------------
FML_AUTHOR_NOTE = (
    "Formalisation written by a Muse AI subagent (Banzai) "
    "as an application of the named declaration — "
    "translation of an existing result, not a discovery. "
    "axioms_used is set from the direct type-check of "
    "VerifyClassics.lean (6 Dec 2026, exit 0) and "
    "corrected to the pipeline run's actual values by the "
    "mint step if they differ.")

def fml(id_, proof_id, lean_source, decl, file_, line, note,
        vrf, axioms, reason, core=False):
    r = {"id": id_, "proof_id": proof_id,
         "lean_source": lean_source,
         "mathlib_declaration": decl,
         "mathlib_file": file_, "mathlib_line": line,
         "mathlib_line_note": note, "lean_version": "4.36.0",
         "mathlib_version": MLV,
         "dependencies": [f"Mathlib {MLV}"],
         "verification_logs": [vrf],
         "verification_status": "verified",
         "axioms_used": axioms, "author": ["MN-AGT-000001"],
         "author_note": FML_AUTHOR_NOTE,
         "date": "2026-12-06", "status": "FORMALLY VERIFIED",
         "revision_history": rev(reason)}
    if core:
        r = {"id": r["id"], "proof_id": r["proof_id"],
             "lean_source": r["lean_source"],
             "mathlib_declaration": r["mathlib_declaration"],
             "mathlib_file": r["mathlib_file"],
             "mathlib_line": r["mathlib_line"],
             "mathlib_line_note": r["mathlib_line_note"],
             "declaration_home": "lean_core",
             "lean_version": r["lean_version"],
             "mathlib_version": r["mathlib_version"],
             "dependencies": r["dependencies"],
             "verification_logs": r["verification_logs"],
             "verification_status": r["verification_status"],
             "axioms_used": r["axioms_used"],
             "author": r["author"],
             "author_note": r["author_note"],
             "date": r["date"], "status": r["status"],
             "revision_history": r["revision_history"]}
    return r

CORE_NOTE_TAIL = (
    " This declaration is Lean core (toolchain 4.36.0, "
    "commit 611c117b), NOT Mathlib: mathlib_file records "
    "the true Init path and mathlib_version records the "
    "library the verification file is checked against. "
    "Core is the honest home because Mathlib has no "
    "EuclideanDomain ℕ instance (EuclideanDomain "
    "requires a ring; ℕ is only a semiring), so the "
    "division algorithm for naturals lives in core's "
    "Nat.div/Nat.mod API.")

formal_proofs = [
 fml("MN-FML-000024", "MN-PRF-000039", WO_LEAN,
     "Nat.find_spec", "Mathlib/Data/Nat/Find.lean", 70,
     "Statement: protected theorem find_spec : "
     "p (Nat.find H), with variables {p : ℕ → Prop} "
     "[DecidablePred p] (H : ∃ n, p n) (doc: "
     "'Nat.find_spec is the proof that Nat.find hp "
     "satisfies p'). The example opens `classical` to "
     "supply decidability for an arbitrary set s, takes "
     "a := Nat.find hs, membership from Nat.find_spec "
     "and minimality from Nat.find_min' "
     "(MN-FML-000025, companion declaration in the same "
     "formalisation). This record carries the "
     "conjunction example so the derived Level 4 shows "
     "the full statement.",
     "MN-VRF-000025", [],
     "Cycle 22: admitted with the Well-Ordering "
     "Principle (MN-THM-000022) — membership half, "
     "exact application of Nat.find_spec."),
 fml("MN-FML-000025", "MN-PRF-000039", WO_LEAN,
     "Nat.find_min'", "Mathlib/Data/Nat/Find.lean", 78,
     "Statement: protected theorem find_min' {m : ℕ} "
     "(h : p m) : Nat.find H ≤ m (doc: 'Nat.find_min' "
     "is the proof that if m does satisfy p then "
     "Nat.find hp ≤ m'). Companion declaration in the "
     "same formalisation as MN-FML-000024: the "
     "lean_source is the same conjunction example, "
     "whose minimality component is Nat.find_min'. Two "
     "FML records exist because the verification "
     "pipeline derives its expected declarations from "
     "FML records and requires unique declarations — "
     "both halves need #print-axioms coverage.",
     "MN-VRF-000026", [],
     "Cycle 22: admitted with the Well-Ordering "
     "Principle (MN-THM-000022) — minimality half, "
     "exact application of Nat.find_min'."),
 fml("MN-FML-000026", "MN-PRF-000041", DIV_LEAN,
     "Nat.div_add_mod", "Init/Data/Nat/Div/Basic.lean",
     241,
     "Statement: theorem div_add_mod (m n : Nat) : "
     "n * (m / n) + m % n = m (namespace Nat; "
     "Init/Data/Nat/Div/Basic.lean:241, verified by "
     "grep at toolchain 4.36.0). The example takes "
     "q := m / n, r := m % n: existence from "
     "(Nat.div_add_mod m n).symm, the bound r < n "
     "from Nat.mod_lt (MN-FML-000027, companion "
     "declaration in the same formalisation), and "
     "uniqueness by the division bounds. This record "
     "carries the full existence-and-uniqueness "
     "example so the derived Level 4 shows the "
     "recorded statement." + CORE_NOTE_TAIL,
     "MN-VRF-000027", ["propext"],
     "Cycle 22: admitted with the Division Algorithm "
     "(MN-THM-000023) — existence half, exact "
     "application of Lean core Nat.div_add_mod.",
     core=True),
 fml("MN-FML-000027", "MN-PRF-000041", DIV_LEAN,
     "Nat.mod_lt", "Init/Prelude.lean", 2418,
     "Statement: theorem Nat.mod_lt : (x : Nat) → "
     "{y : Nat} → (hy : LT.lt 0 y) → "
     "LT.lt (HMod.hMod x y) y, i.e. x % y < y when "
     "0 < y (Init/Prelude.lean:2418, verified by grep "
     "at toolchain 4.36.0). Companion declaration in "
     "the same formalisation as MN-FML-000026: the "
     "lean_source is the same "
     "existence-and-uniqueness example, whose bound "
     "component is Nat.mod_lt. Two FML records exist "
     "because the verification pipeline requires "
     "unique declarations with #print-axioms coverage "
     "for both parts." + CORE_NOTE_TAIL,
     "MN-VRF-000028", [],
     "Cycle 22: admitted with the Division Algorithm "
     "(MN-THM-000023) — bound half, exact application "
     "of Lean core Nat.mod_lt.",
     core=True),
 fml("MN-FML-000028", "MN-PRF-000043", COMP_LEAN,
     "Real.exists_isLUB",
     "Mathlib/Algebra/Order/Archimedean/Real/Basic.lean",
     54,
     "Statement: theorem exists_isLUB (hne : "
     "s.Nonempty) (hbdd : BddAbove s) : ∃ x, IsLUB s x "
     "(namespace Real). Mathlib's proof follows the "
     "Cauchy-construction route recorded as "
     "MN-PRF-000044: it builds the rational Cauchy "
     "sequence g(n) = f(n)/n from greatest integers "
     "f(n) (Int.exists_greatest_of_bdd) and takes the "
     "supremum to be mk g. The proof internally uses "
     "exists_int_gt / exists_nat_gt — no circularity "
     "with the recorded Archimedean → Completeness "
     "literature edge, because Mathlib's Archimedean "
     "instance for ℝ is proved first, directly from "
     "CauSeq boundedness (Real.instArchimedean). The "
     "recorded main proof (Dedekind cuts) is the "
     "classical literature route; the formalisation "
     "proves the same statement from the construction.",
     "MN-VRF-000029",
     ax_for("Real.exists_isLUB", STD3),
     "Cycle 22: admitted with the Completeness of the "
     "Real Numbers (MN-THM-000024) — exact application "
     "of Real.exists_isLUB."),
 fml("MN-FML-000029", "MN-PRF-000045", ARCH_LEAN,
     "exists_nat_gt",
     "Mathlib/Algebra/Order/Archimedean/Defs.lean", 76,
     "Statement: theorem exists_nat_gt (x : R) : "
     "∃ n : ℕ, x < n for [Semiring R] [PartialOrder R] "
     "[IsStrictOrderedRing R] [Archimedean R] — the "
     "example instantiates R := ℝ. The ℝ instance "
     "Real.instArchimedean "
     "(Mathlib/Algebra/Order/Archimedean/Real/Basic.lean) "
     "follows the construction route recorded as "
     "MN-PRF-000046 (archimedean_iff_rat_le via "
     "CauSeq.bounded'); the recorded main proof "
     "(completeness ⟹ Archimedean, Zakon Theorem 1) "
     "is the classical literature route to the same "
     "statement.",
     "MN-VRF-000030",
     ax_for("exists_nat_gt", STD3),
     "Cycle 22: admitted with the Archimedean Property "
     "(MN-THM-000025) — exact application of "
     "exists_nat_gt at ℝ."),
 fml("MN-FML-000030", "MN-PRF-000047", BW_LEAN,
     "tendsto_subseq_of_bounded",
     "Mathlib/Topology/MetricSpace/Sequences.lean", 39,
     "Statement: theorem tendsto_subseq_of_bounded "
     "(hs : IsBounded s) {x : ℕ → X} (hx : ∀ n, x n ∈ s) "
     ": ∃ a ∈ closure s, ∃ φ : ℕ → ℕ, StrictMono φ ∧ "
     "Tendsto (x ∘ φ) atTop (𝓝 a), for X a proper "
     "metric space (doc: 'A version of "
     "Bolzano-Weierstrass: in a proper metric space "
     "(e.g. ℝ^n), every bounded sequence has a "
     "converging subsequence') — the example "
     "instantiates X := ℝ. Mathlib's proof runs "
     "through sequential compactness "
     "(hs.isCompact_closure.isSeqCompact), not "
     "bisection or peaks; the recorded literature "
     "routes (MN-PRF-000047/48) prove the same "
     "statement by interval halving and by monotone "
     "subsequences. The recorded statement is the "
     "bounded-set form with limit in closure s, "
     "exactly as formalised.",
     "MN-VRF-000031",
     ax_for("tendsto_subseq_of_bounded", STD3),
     "Cycle 22: admitted with the Bolzano–Weierstrass "
     "Theorem (MN-THM-000026) — exact application of "
     "tendsto_subseq_of_bounded at ℝ."),
]

# ---------------- dependencies ----------------
def dep(id_, frm, to, to_kind, rel, date, author, source,
        notes, reason):
    return {"id": id_, "from_id": frm, "from_kind": "theorem",
            "to_id": to, "to_kind": to_kind,
            "relationship": rel, "date_established": date,
            "author": author, "source": source,
            "confidence": "traced", "notes": notes,
            "revision_history": rev(reason)}

dependencies = [
 dep("MN-DEP-000039", "MN-THM-000022", "c-induct", "concept",
     "proves_using", "unknown", "unknown", "MN-SRC-000060",
     "THEOREM-TO-CONCEPT EDGE. The recorded main proof "
     "(MN-PRF-000039) proves well-ordering by strong "
     "induction: Brilliant's equivalence proof — 'First, "
     "here is a proof of the well-ordering principle "
     "using induction … every positive integer is in T, "
     "by strong induction' — and Wikipedia: in Peano "
     "arithmetic the principle 'is derived from the "
     "principle of mathematical induction'.",
     "Cycle 22: admitted with the Well-Ordering "
     "Principle (MN-THM-000022) — proved using "
     "induction."),
 dep("MN-DEP-000040", "MN-THM-000022", "c-contra", "concept",
     "proves_using", "unknown", "unknown", "MN-SRC-000060",
     "THEOREM-TO-CONCEPT EDGE. The recorded main proof "
     "is by contradiction (assume no least element, "
     "derive S = ∅): Brilliant — well-ordering 'is "
     "usually used in a proof by contradiction; that "
     "is, construct a set S, suppose S is nonempty, "
     "obtain a contradiction from the well-ordering "
     "principle, and conclude that S must be empty'; "
     "Wikipedia: the smallest-counterexample form is "
     "'the contrapositive of proof by complete "
     "induction'.",
     "Cycle 22: admitted with the Well-Ordering "
     "Principle (MN-THM-000022) — proved by "
     "contradiction."),
 dep("MN-DEP-000041", "MN-THM-000023", "MN-THM-000022",
     "theorem", "proves_using", "unknown", "unknown",
     "MN-SRC-000061",
     "THEOREM-TO-THEOREM EDGE. The recorded main proof "
     "(MN-PRF-000041) takes the least candidate "
     "remainder by well-ordering. Wikipedia: existence "
     "by minimal remainder — 'Let q and r be such a "
     "pair of numbers for which r is nonnegative and "
     "minimal' — and 'Other proofs use the "
     "well-ordering principle (i.e., the assertion "
     "that every non-empty set of non-negative "
     "integers has a smallest element) to make the "
     "reasoning simpler'. from_id is the dependent, "
     "to_id the prerequisite (MN-DEP-000013 "
     "convention).",
     "Cycle 22: admitted with the Division Algorithm "
     "(MN-THM-000023) — least remainder by "
     "well-ordering."),
 dep("MN-DEP-000042", "MN-THM-000023", "c-div", "concept",
     "uses_definition", "unknown", "unknown",
     "MN-SRC-000061",
     "THEOREM-TO-CONCEPT EDGE. The statement is "
     "divisibility language: quotient and remainder "
     "with a = bq + r, 0 ≤ r < |b|; remainder 0 is "
     "exact divisibility — '3 evenly divides 9, or "
     "that 3 divides 9' when the remainder is zero "
     "(Wikipedia). Same pattern as MN-DEP-000014 "
     "(Bézout -> c-div).",
     "Cycle 22: admitted with the Division Algorithm "
     "(MN-THM-000023)."),
 dep("MN-DEP-000043", "MN-THM-000023", "c-induct", "concept",
     "proves_using", "unknown", "unknown", "MN-SRC-000062",
     "Route-scoped edge (MN-DEP-000025 precedent). The "
     "main proof (MN-PRF-000041, least remainder) does "
     "not use induction. The recorded independent route "
     "MN-PRF-000042 proves the theorem by strong "
     "induction on m (m < n trivial; else apply the "
     "hypothesis to m−n). The Oklahoma notes state the "
     "Second Principle ('also sometimes called strong "
     "induction') alongside the division theorem; "
     "Wikipedia's existence proof rests on 'a "
     "decreasing sequence of non-negative integers "
     "stops eventually'. The edge records that a "
     "recorded proof uses induction; it does not claim "
     "the main proof does.",
     "Cycle 22: admitted with the Division Algorithm "
     "(MN-THM-000023) — independent route by strong "
     "induction."),
 dep("MN-DEP-000044", "MN-THM-000024", "c-cont", "concept",
     "depends_on", "1872", ["MN-CON-000023"],
     "MN-SRC-000064",
     "THEOREM-TO-CONCEPT EDGE. Completeness is the "
     "second half of the c-cont concept ('Completeness: "
     "the real numbers have no gaps — every non-empty "
     "bounded set of reals has a least upper bound'): "
     "the theorem is that definition made true for ℝ. "
     "Dumas & McCarthy: 'The least upper bound "
     "property is the essential property of real "
     "numbers that permits the main theorems of "
     "calculus.' Mirrors MN-DEP-000024 (IVT depends_on "
     "c-cont).",
     "Cycle 22: admitted with the Completeness of the "
     "Real Numbers (MN-THM-000024)."),
 dep("MN-DEP-000045", "MN-THM-000025", "MN-THM-000024",
     "theorem", "proves_using", "unknown", "unknown",
     "MN-SRC-000066",
     "THEOREM-TO-THEOREM EDGE. The recorded main proof "
     "(MN-PRF-000045) derives Archimedean from "
     "completeness: Zakon Theorem 1, 'Any complete "
     "field F is Archimedean', proved by taking "
     "q = sup{nx} 'by the assumed completeness of F' "
     "and deriving the smaller bound q−x. Wikipedia: "
     "'the non-existence of nonzero infinitesimal real "
     "numbers is implied by the least upper bound "
     "property'. from_id is the dependent, to_id the "
     "prerequisite.",
     "Cycle 22: admitted with the Archimedean Property "
     "(MN-THM-000025) — proved from completeness."),
 dep("MN-DEP-000046", "MN-THM-000025", "c-contra",
     "concept", "proves_using", "unknown", "unknown",
     "MN-SRC-000066",
     "THEOREM-TO-CONCEPT EDGE. The recorded main proof "
     "is by contradiction: Zakon Theorem 1 proof is "
     "headed '(by contradiction) Suppose this fails' "
     "and closes 'This contradiction completes the "
     "proof.' The independent construction route "
     "(MN-PRF-000046) does not use contradiction; the "
     "edge records the main route's method.",
     "Cycle 22: admitted with the Archimedean Property "
     "(MN-THM-000025) — main proof by contradiction."),
 dep("MN-DEP-000047", "MN-THM-000026", "MN-THM-000024",
     "theorem", "proves_using", "1817", ["MN-CON-000016"],
     "MN-SRC-000068",
     "THEOREM-TO-THEOREM EDGE. The recorded main proof "
     "(MN-PRF-000047, bisection) obtains the limit "
     "point from completeness: Boman & Rogers — 'By "
     "properties 1-5 and the NIP, there exists a "
     "unique c such that c∈[ak,bk] for all k' (the "
     "Nested Interval Property is completeness: "
     "sup{aₖ}); the monotone route likewise converges "
     "by monotone convergence (supremum of the "
     "range). Wikipedia lists Bolzano–Weierstrass "
     "among the theorems the least-upper-bound "
     "property proves. from_id is the dependent, "
     "to_id the prerequisite.",
     "Cycle 22: admitted with the Bolzano–Weierstrass "
     "Theorem (MN-THM-000026) — nested intervals meet "
     "by completeness."),
 dep("MN-DEP-000048", "MN-THM-000026", "MN-THM-000025",
     "theorem", "proves_using", "1817", ["MN-CON-000016"],
     "MN-SRC-000068",
     "THEOREM-TO-THEOREM EDGE. The bisection proof "
     "needs interval lengths to shrink to 0: Boman & "
     "Rogers property 4, 'lim (bk−ak) = "
     "(1/2^{k−1})(b1−a1) = 0' — the step "
     "(b−a)/2^{k−1} → 0 is Archimedean (2^{k−1} "
     "exceeds any bound; equivalently 1/n → 0). "
     "Wikipedia's nested-intervals proof: 'Because we "
     "halve the length of an interval at each step, "
     "the limit of the interval's length is zero.' "
     "Without Archimedean the nested point need not "
     "attract the subsequence. from_id is the "
     "dependent, to_id the prerequisite.",
     "Cycle 22: admitted with the Bolzano–Weierstrass "
     "Theorem (MN-THM-000026) — lengths shrink by the "
     "Archimedean property."),
 dep("MN-DEP-000049", "MN-THM-000026", "c-cont", "concept",
     "depends_on", "1817", ["MN-CON-000016"],
     "MN-SRC-000067",
     "THEOREM-TO-CONCEPT EDGE. The statement is about "
     "convergence and closure in ℝ: 'each infinite "
     "bounded sequence in ℝn has a convergent "
     "subsequence', with limit an accumulation point "
     "('there is a subsequence of (xn) that converges "
     "to x', Wikipedia) — the c-cont territory of "
     "limits in a complete continuum. Mirrors "
     "MN-DEP-000024/000038 concept-dependence "
     "pattern.",
     "Cycle 22: admitted with the Bolzano–Weierstrass "
     "Theorem (MN-THM-000026)."),
 dep("MN-DEP-000050", "MN-THM-000007", "MN-THM-000023",
     "theorem", "proves_using", "1624 / 1779",
     ["MN-CON-000006", "MN-CON-000007"], "MN-SRC-000062",
     "THEOREM-TO-THEOREM EDGE (existing theorem gains "
     "a prerequisite). Bézout's recorded main proof "
     "(MN-PRF-000015, extended Euclidean algorithm) "
     "runs Euclid's algorithm — repeated division "
     "with remainder (69 = 4×15 + 9; 15 = 1×9 + 6; "
     "…) — each step an application of the division "
     "algorithm. Oklahoma notes: 'The Euclidean "
     "algorithm uses the division algorithm for "
     "integers repeatedly' and 'The proof of Bezout's "
     "identity also follows from the extended "
     "Euclidean algorithm'. Cycle 22 admits the "
     "division algorithm, closing this previously "
     "unmodelled dependency (cf. Cycle 13 FTA "
     "precedent). from_id is the dependent (Bézout), "
     "to_id the prerequisite (Division Algorithm).",
     "Cycle 22: Bézout's Identity (MN-THM-000007) "
     "gains the Division Algorithm prerequisite — "
     "Euclid's algorithm is repeated division."),
 dep("MN-DEP-000051", "MN-THM-000016", "MN-THM-000024",
     "theorem", "proves_using", "1817", ["MN-CON-000016"],
     "MN-SRC-000063",
     "THEOREM-TO-THEOREM EDGE (existing theorem gains "
     "a prerequisite). IVT's recorded main proof "
     "(MN-PRF-000027, supremum proof) takes "
     "c = sup{x : f(x) < s} — 'By completeness of ℝ, "
     "c = sup S exists … This is the step that fails "
     "over ℚ'. Wikipedia's LUB applications prove IVT "
     "the same way ('the least upper bound must be a "
     "root of f') and list IVT among the results the "
     "least-upper-bound property proves. Cycle 22 "
     "admits completeness, closing the dependency "
     "previously carried only by concept c-cont "
     "(MN-DEP-000024, retained). from_id is the "
     "dependent (IVT), to_id the prerequisite "
     "(Completeness).",
     "Cycle 22: Intermediate Value Theorem "
     "(MN-THM-000016) gains the Completeness "
     "prerequisite — supremum proof."),
 dep("MN-DEP-000052", "MN-THM-000016", "MN-THM-000025",
     "theorem", "proves_using", "unknown", "unknown",
     "MN-SRC-000044",
     "Route-scoped edge (MN-DEP-000025 precedent; "
     "existing theorem gains a prerequisite). IVT's "
     "main proof (MN-PRF-000027) does not use the "
     "Archimedean property. The recorded independent "
     "route MN-PRF-000028 (bisection) needs interval "
     "lengths (b−a)/2ⁿ → 0 so the nested intervals "
     "close on one point: UCLA MATH 131BH Remark 26.2 "
     "defines the bisection with "
     "b_{n+1} − a_{n+1} = (1/2)(b_n − a_n) and "
     "concludes 'both sequences converge to the same "
     "x' — lengths tending to 0 is the Archimedean "
     "step (2ⁿ ≥ n+1, and 1/n → 0 by Archimedean). "
     "The edge records that a recorded IVT proof "
     "uses Archimedean; it does not claim the main "
     "proof does. from_id is the dependent (IVT), "
     "to_id the prerequisite (Archimedean).",
     "Cycle 22: Intermediate Value Theorem "
     "(MN-THM-000016) gains the Archimedean "
     "prerequisite via the bisection route "
     "(MN-PRF-000028)."),
]

# ---------------- pathways / updates / guided paths -------
base_pth = {p["id"]: p for p in BASE["pathways"]}
pth2 = json.loads(json.dumps(base_pth["MN-PTH-000002"]))
pth2["steps"] = pth2["steps"] + ["MN-THM-000022",
                                 "MN-THM-000023"]
pth4 = json.loads(json.dumps(base_pth["MN-PTH-000004"]))
pth4["steps"] = ["MN-THM-000024", "MN-THM-000025",
                 "MN-THM-000016", "MN-THM-000026",
                 "MN-THM-000021"]
pathways_updated = [pth2, pth4]

existing_theorem_updates = [
 {"record_id": "MN-THM-000007",
  "fields_to_replace": {"prerequisites": ["MN-THM-000023"]},
  "note": "Bézout prerequisites gain the Division "
          "Algorithm (DEP-000050: extended Euclidean "
          "algorithm is repeated division). Dependents "
          "unchanged."},
 {"record_id": "MN-THM-000016",
  "fields_to_replace": {"prerequisites": ["MN-THM-000024",
                                          "MN-THM-000025"]},
  "note": "IVT prerequisites gain Completeness "
          "(DEP-000051, supremum main proof) and "
          "Archimedean (DEP-000052, route-scoped "
          "bisection proof MN-PRF-000028). Dependents "
          "unchanged ([])."},
]

def gp_step(node, note, proof=None, link=None):
    s = {"node": node}
    if proof:
        s["proof"] = proof
    if link:
        s["link"] = link
    s["note"] = note
    return s

guided_paths = [
 {"id": "MN-GP-000002",
  "title": "From Peano Axioms to FTA",
  "lede": "Start with counting and induction, and climb "
          "to unique prime factorisation. Each step "
          "earns the next: induction gives least "
          "elements, least elements give division with "
          "remainder, division powers Euclid's algorithm "
          "and Bézout's identity, Bézout makes primes "
          "behave, and that behaviour is exactly "
          "uniqueness of factorisation.",
  "steps": [
   gp_step("c-induct",
     "Begin with induction itself: prove P(0), prove "
     "P(k) forces P(k+1), conclude P(n) for all n — "
     "in its strong form, assume all smaller cases. "
     "Everything on this path is built from this one "
     "principle about the natural numbers."),
   gp_step("MN-THM-000022",
     "Induction in disguise: if a set of naturals had "
     "no least element, strong induction would empty "
     "it. The payoff is a new tool — whenever a "
     "non-empty set of naturals appears, you may take "
     "its least element.",
     proof="MN-PRF-000039"),
   gp_step("MN-THM-000023",
     "Spend the least element immediately: among all "
     "candidate remainders m − nq, take the least. "
     "It must be < n, and subtraction shows it is the "
     "only one. Division with remainder now exists "
     "as a theorem, ready to be iterated.",
     proof="MN-PRF-000041"),
   gp_step("MN-THM-000007",
     "Iterate division: Euclid's algorithm divides, "
     "then divides by the remainder, until nothing "
     "is left — the last remainder is the gcd. "
     "Working backwards expresses that gcd as a "
     "mixture of the two starting numbers. Notice "
     "every single step is the division algorithm.",
     proof="MN-PRF-000015"),
   gp_step("MN-THM-000006",
     "Bézout makes primes multiplicative: if a prime "
     "p divides ab, write 1 as a mixture of p and a "
     "(when p ∤ a) and multiply by b — p must divide "
     "b. This is Euclid's lemma, the hinge between "
     "additive gcd facts and multiplicative "
     "factorisation.",
     proof="MN-PRF-000014"),
   gp_step("MN-THM-000005",
     "The summit: every integer factors into primes "
     "(existence by descent) and the factorisation "
     "is unique (Euclid's lemma matches primes one "
     "by one). Counting 'how many times p appears' "
     "is now unambiguous — the fact the √2 "
     "valuation proof spends.",
     proof="MN-PRF-000013")],
  "branches": [],
  "closing": "Five theorems, one chain of custody: "
             "induction → least elements → division → "
             "gcd mixtures → prime behaviour → unique "
             "factorisation. Nothing on this path is "
             "decorative — remove the division "
             "algorithm and Euclid's algorithm has no "
             "steps; remove well-ordering and the "
             "division proof has no least remainder. "
             "Foundations are load-bearing.",
  "status": "PROVED",
  "revision_history": rev(
    "Cycle 22: guided Path B admitted (Well-Ordering + "
    "Division Algorithm admissions unlock Peano → FTA).")},
 {"id": "MN-GP-000003",
  "title": "Building the Real Numbers",
  "lede": "The rationals have a hole at √2. This path "
          "builds the number system that fills every "
          "such hole, then spends the filling: "
          "completeness gives suprema, suprema tame "
          "infinitesimals, and together they make "
          "continuous functions cross every height and "
          "bounded sequences settle somewhere.",
  "steps": [
   gp_step("MN-THM-000002",
     "Start with the hole: √2 is a length (the "
     "diagonal of a unit square) that no fraction "
     "names — the parity proof shows a/b in lowest "
     "terms would force a and b both even. ℚ is "
     "missing a point its own approximations "
     "(1.41, 1.414, 1.4142, …) point at.",
     proof="MN-PRF-000005"),
   gp_step("MN-THM-000024",
     "Motivates, honestly labelled: irrationality "
     "of √2 does not logically imply completeness "
     "— it shows why a bigger number system is "
     "needed. Completeness is the filling "
     "property: every non-empty bounded-above set "
     "of reals has a least upper bound (Dedekind: "
     "the union of cuts; Cantor: the Cauchy "
     "limit). The √2 set's supremum now exists.",
     proof="MN-PRF-000043", link="motivates"),
   gp_step("MN-THM-000025",
     "Completeness leaves no room for "
     "infinitesimals: if every nx stayed ≤ y, "
     "sup{nx} would have a smaller bound beneath "
     "it. So naturals are unbounded, 1/n → 0, and "
     "interval lengths (b−a)/2ᵏ shrink below any "
     "ε — the smallness engine analysis runs on.",
     proof="MN-PRF-000045"),
   gp_step("MN-THM-000016",
     "First dividend: a continuous function "
     "cannot skip a height. The supremum proof "
     "takes c = sup{x : f(x) < s} (completeness "
     "supplies c); the bisection proof halves "
     "toward c (Archimedean shrinks the "
     "intervals). Both recorded routes are "
     "visible from here — that is why IVT sits "
     "after both prerequisites.",
     proof="MN-PRF-000027"),
   gp_step("MN-THM-000026",
     "Motivates, honestly labelled: "
     "Bolzano–Weierstrass does not depend on IVT "
     "(its prerequisites are completeness and "
     "Archimedean, spent directly in bisection) "
     "— IVT comes first to show completeness at "
     "work on functions before sequences. The "
     "theorem: every bounded sequence has a "
     "convergent subsequence; boundedness plus "
     "completeness force crowding somewhere.",
     proof="MN-PRF-000047", link="motivates")],
  "branches": [],
  "closing": "One hole at √2 motivated a whole "
             "number system; one property of that "
             "system — completeness — plus its "
             "Archimedean consequence then prove the "
             "two workhorse theorems of analysis on "
             "this path. That is the economy of "
             "foundations: pay once for ℝ, collect "
             "everywhere.",
  "status": "PROVED",
  "revision_history": rev(
    "Cycle 22: guided Path C admitted (Completeness + "
    "Archimedean + Bolzano–Weierstrass admissions "
    "unlock Building the Real Numbers).")},
]

graph_positions = {
 "MN-THM-000022": {"x": 620, "y": 430},
 "MN-THM-000023": {"x": 300, "y": 330},
 "MN-THM-000024": {"x": 745, "y": 290},
 "MN-THM-000025": {"x": 745, "y": 410},
 "MN-THM-000026": {"x": 745, "y": 540},
}

bundle = {
 "theorems": theorems,
 "proofs": proofs,
 "formal_proofs": formal_proofs,
 "sources": sources,
 "contributors": contributors,
 "dependencies": dependencies,
 "pathways_updated": pathways_updated,
 "existing_theorem_updates": existing_theorem_updates,
 "guided_paths": guided_paths,
 "graph_positions": graph_positions,
 "bundle_notes": {
  "counts": {"theorems": 5, "proofs": 10,
             "formal_proofs": 7, "sources": 10,
             "contributors": 4, "dependencies": 14,
             "pathways_updated": 2, "guided_paths": 2},
  "pipeline_run": {"status": "pending_ws_b",
    "note": "WS-B fills: run_file, run_sha256, "
            "verifyclassics_sha256, declarations, "
            "checks. stage_model22.py fails clearly "
            "until verifyclassics_sha256 is present."},
  "pending_ws_b": PENDING,
  "divalg_lean_source": DIV_LEAN_SRC,
  "technique_buckets": {
    "well-ordering": "Induction",
    "division-algorithm": "Direct / Constructive",
    "completeness": "Direct / Constructive",
    "archimedean": "Contradiction",
    "bolzano-weierstrass": "Direct / Constructive",
    "note": "Coordinator: model/evidence_layers.py "
            "TECHNIQUE_BUCKET must gain these five "
            "legacy_id mappings (R19 asserts every "
            "theorem is mapped). Buckets follow the "
            "main routes (well-ordering by strong "
            "induction; division builds q, r; "
            "completeness builds the cut union; "
            "Archimedean by contradiction; "
            "Bolzano–Weierstrass by bisection "
            "construction)."},
  "core_declarations": "MN-FML-000026/27 carry "
    "declaration_home=lean_core: Nat.div_add_mod "
    "(Init/Data/Nat/Div/Basic.lean:241) and "
    "Nat.mod_lt (Init/Prelude.lean:2418) are Lean "
    "core (toolchain 4.36.0, commit 611c117b), NOT "
    "Mathlib — Mathlib has no EuclideanDomain ℕ "
    "instance. mathlib_file records the true Init "
    "paths; coordinator: View-in-Lean permalinks "
    "for these two must point at lean4 core, not "
    "mathlib4.",
  "companion_fml_label": "Companion FMLs "
    "(MN-FML-000025 find_min', MN-FML-000027 "
    "mod_lt) are labelled 'Companion declaration "
    "in the same formalisation' in mathlib_line_note "
    "(Gemini Cycle 21 cosmetic note applied). Main "
    "proofs point at MN-FML-000024 / 000026 so "
    "derived Level 4 shows the conjunction / full "
    "statement.",
  "mathlib_route_honesty": "Three formalisations "
    "prove the recorded statements by Mathlib's "
    "construction routes, not the recorded main "
    "literature routes — recorded on each FML: "
    "exists_isLUB via CauSeq mk g (= independent "
    "route MN-PRF-000044; internally uses "
    "exists_nat_gt, safe because instArchimedean "
    "is proved from CauSeq boundedness first); "
    "exists_nat_gt via instArchimedean (= "
    "MN-PRF-000046); tendsto_subseq_of_bounded via "
    "sequential compactness of closure s (neither "
    "bisection nor peaks). Literature main routes "
    "remain the recorded main proofs.",
  "pathway_rule_check": "PTH-000002 appends "
    "Well-Ordering, Division Algorithm (both "
    "level 2): Division's prerequisite "
    "Well-Ordering is earlier in the same pathway. "
    "Bézout (PTH-000003) gains prerequisite "
    "Division Algorithm, which sits in the earlier "
    "pathway PTH-000002 (PTH-000003 prerequisites "
    "[PTH-000002]). PTH-000004 steps := "
    "[Completeness, Archimedean, IVT, "
    "Bolzano–Weierstrass, Cauchy–Schwarz] "
    "(topological: Archimedean after Completeness; "
    "IVT after both new prerequisites; BW after "
    "Completeness + Archimedean). Pre-existing "
    "anomaly untouched: sqrt2 (MN-THM-000002) sits "
    "in PTH-000002/000003 with prerequisite FTA "
    "later in PTH-000003 (base state since Cycle "
    "13; validator notes it).",
  "guided_path_links": "GP-000002 adjacency is "
    "fully DEP-backed (Div→WO DEP-000041, "
    "Bézout→Div DEP-000050, Euclid→Bézout "
    "DEP-000013, FTA→Euclid DEP-000012; c-induct "
    "opening step is a concept). GP-000003 has "
    "exactly two motivates links, each labelled "
    "in words: Completeness after √2 (motivation: "
    "the rational gap; no DEP Comp→√2 exists) and "
    "BW after IVT (BW's DEPs are to Completeness "
    "+ Archimedean, not IVT). Arch→Comp "
    "(DEP-000045) and IVT→Arch (DEP-000052) "
    "back the middle adjacencies.",
  "source_substitutions": "Dumas §8.5: brief URL "
    "(…/8.05%3A_The_Least_Upper_Bound_Property) "
    "returned 404 live 6 Dec 2026; corrected URL "
    "…/8.05%3A_New_Page found by search and opened "
    "(same §8.5, Theorem 8.3). Boman: brief "
    "Chapter 7 URL opened, §7.3 opened within it; "
    "SRC-000068 records the §7.3 URL. OU PDF "
    "opened successfully — no LibreTexts fallback "
    "needed for SRC-000062.",
  "credit_deviations": "Stolz naming: brief said "
    "1883; opened Wikipedia source says Stolz "
    "named it 'in the 1880s' — source wording "
    "recorded on MN-THM-000025 (1883 is within "
    "the sourced decade; not asserted without a "
    "source). Euclid VII.30: brief's clause "
    "softened — VII.1–2 anthyphairesis verified "
    "live ('the less being continually subtracted "
    "in turn from the greater'); VII.30 rests on "
    "the Book VII gcd machinery indirectly, "
    "recorded as such. Bertrand 1849 cut "
    "anticipation noted on MN-THM-000024 "
    "(Dedekind-cut article); author list "
    "unchanged (Bertrand did not construct ℝ). "
    "Archimedes c. 225 BCE: coordinator-fixed "
    "dating of On the Sphere and Cylinder within "
    "the live-verified lifespan c. 287–212 BCE; "
    "Axiom V verified live.",
  "short_labels": "Titles are graph-short except "
    "'Completeness of the Real Numbers' (legacy "
    "completeness); generator derives SHORT_LABEL "
    "from titles (override only for ', by ' "
    "titles) — coordinator may add a 'Completeness' "
    "short label if the graph needs it.",
  "src000008_update_needed": "Coordinator: "
    "MN-SRC-000008 supports_theorems must gain "
    "MN-THM-000022..26 at integration (all five "
    "status_sources cite it); stage_model22.py "
    "does this. Note: DivAlg's declarations are "
    "Lean core; SRC-000008 remains the formal-"
    "source party record (see core_declarations).",
  "vrf_mapping": "VRF 25↔FML24, 26↔25, 27↔26, "
    "28↔27, 29↔28, 30↔29, 31↔30 (WS-B mints "
    "MN-VRF-000025..31). Proof evidence refs use "
    "the main-proof VRFs (25, 27, 29, 30, 31).",
  "verifyclassics_formatting": "Bundle "
    "lean_source texts follow the coordinator-fixed "
    "texts verbatim (WO/Comp/Arch/BW multi-line "
    "forms; DivAlg = WS-B final). WS-B's staged "
    "VerifyClassics.lean (19:58) currently writes "
    "the WO/Comp/Arch/BW examples in single-line "
    "forms — semantically identical, whitespace "
    "only. Cycle 21 precedent: every FML "
    "lean_source appears verbatim in "
    "VerifyClassics.lean (checked 6 Dec 2026). "
    "Coordinator/WS-B: reformat the four examples "
    "in VerifyClassics.lean to the bundle texts "
    "verbatim (or update the bundle) and re-run "
    "the pipeline so the pinned SHA matches the "
    "file that carries the displayed sources.",
 },
}

out = HERE / "admissions-bundle.json"
out.write_text(json.dumps(bundle, indent=1,
                          ensure_ascii=False) + "\n",
               encoding="utf-8")
print(f"WROTE {out}")
print("counts:", {k: len(bundle[k]) for k in
      ("theorems", "proofs", "formal_proofs", "sources",
       "contributors", "dependencies",
       "pathways_updated", "guided_paths")})
print("PENDING:", PENDING if PENDING else "none")
