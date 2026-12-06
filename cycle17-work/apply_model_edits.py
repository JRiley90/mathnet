#!/usr/bin/env python3
"""MATHNET Cycle 17 — apply ALL model edits in one staged pass.

Two modes (Cycle 13 lesson: one regeneration per cycle, and the
pipeline needs the staged model BEFORE it runs):
  STAGE: python3 cycle17-work/apply_model_edits.py --stage
    Applies every edit EXCEPT the MN-VRF-000011 / MN-VRF-000012 mints.
    The staged model is intentionally incomplete (FML-000010/000011
    reference the not-yet-minted VRFs; T9b/T6b fail on it by design)
    — it is NEVER committed and never built from. The pipeline reads
    its expected declarations and the verify-file SHA pin from this
    staged model.
  MINT:  python3 cycle17-work/apply_model_edits.py --mint <run-json>
    Appends MN-VRF-000011 + MN-VRF-000012 from the real pipeline PASS
    run file only (one combined run covers both declarations).
    Duration and check count are read FROM THE RUN FILE (Cycle 15
    lesson — never hardcode run facts). The axioms for the two new
    declarations are ALSO read from the run file and written into
    the FML records here: the direct type-check that would have
    fixed them in advance is BLOCKED (execution-risk notice on the
    leantest/ directory, 6 Dec 2026 — see cycle-17-log.md §9), so
    STAGE writes the expected standard set and MINT corrects it to
    the run's actual values, asserting each is within the allowed
    set {propext, Classical.choice, Quot.sound} and contains no
    sorryAx. Run this only AFTER Jake's explicit plain-words
    go-ahead to run the Lean toolchain on the leantest/ directory.

Edits applied in STAGE (all in this single pass):
  Wave 1 completion, batched (per Admission Checklist):
    - NO new contributor (Euclid is MN-CON-000001 — reuse; the
      Cycle 16 duplicate-contributor lesson, now guarded by T4c).
    - NEW MN-THM-000009 Sum of Angles of a Triangle (Euclid I.32,
      Level 1, MN-PTH-000001), MN-PRF-000017, MN-FML-000010,
      MN-SRC-000027 (Joyce I.32), MN-SRC-000028 (Wikipedia),
      MN-DEP-000018 (angle-sum -> c-right, uses_definition)
    - NEW MN-THM-000010 Sum of a Geometric Series (Euclid IX.35,
      Level 3, MN-PTH-000003), MN-PRF-000018, MN-FML-000011,
      MN-SRC-000029 (Joyce IX.35), MN-SRC-000030 (OpenStax §5.2),
      MN-DEP-000019 (geom-sum -> c-induct, proves_using)
    - EDIT MN-PTH-000001 steps += MN-THM-000009
    - EDIT MN-PTH-000003 steps += MN-THM-000010
    - EDIT MN-SRC-000008 supports_theorems += both theorems
    - environment.verify_file_sha256 -> new VerifyClassics SHA
      (from cycle17-work/verifyclassics-17.patch, applied first)
    - scope_note "Eight" -> "Ten"
    - graph_positions: angle-sum (105,210), geom-sum (740,185)
      (searched layout — 0 label problems by the R13 suite +
      the PIL checker; see cycle17-work/verify_layout17.py +
      search_geom_layout.py. geom-sum sits off the x=775 column:
      at (775,185) the c-induct->sum vertical passed through the
      node and its label sat on the circle. No new
      line-through-node crossings: the sqrt2->fta line through
      bezout is the one pre-existing crossing, unchanged.)
"""
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
MODEL = HERE / "model" / "mathnet-model-v1.json"
VERIFY = HERE / "lean-test" / "leantest" / "Leantest" / "VerifyClassics.lean"

MATHLIB_REV = "fc4f59e577feb1a4956671bc04ac18aaaf8cd842"
NEW_VERIFY_SHA = hashlib.sha256(VERIFY.read_bytes()).hexdigest()
# Expected axiom sets, STAGE only (see the module docstring): the
# pipeline's <= gate and the MINT step both check the run's actual
# axioms against the allowed set; MINT overwrites these with the
# actual values. Both declarations are expected to use the full
# standard set, as every other VerifyClassics declaration does.
ANGLE_AXIOMS_EXPECTED = ["propext", "Classical.choice", "Quot.sound"]
GEOM_AXIOMS_EXPECTED = ["propext", "Classical.choice", "Quot.sound"]
ALLOWED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
ANGLE_DECL = "EuclideanGeometry.angle_add_angle_add_angle_eq_pi"
GEOM_DECL = "geom_sum_eq"


def by_id(m, coll, rid):
    return next(r for r in m[coll] if r["id"] == rid)


def load():
    return json.loads(MODEL.read_text(encoding="utf-8"))


def save(m):
    MODEL.write_text(json.dumps(m, indent=1, ensure_ascii=False) + "\n",
                     encoding="utf-8")


def stage():
    m = load()
    # Guard: stage runs exactly once, on the Cycle 16 base.
    assert not any(t["id"] == "MN-THM-000009" for t in m["theorems"]), \
        "MN-THM-000009 already present — stage already applied?"
    assert not any(t["id"] == "MN-THM-000010" for t in m["theorems"]), \
        "MN-THM-000010 already present — stage already applied?"
    # The Lean patch must be applied first: the staged pin has to be
    # the NEW file's SHA, and this assert refuses to stage against
    # the old file (the patch is cycle17-work/verifyclassics-17.patch).
    assert m["environment"]["verify_file_sha256"] != NEW_VERIFY_SHA, \
        "staged pin already equals the live Lean file — patch not applied?"

    # ---------- New sources ----------
    m["sources"].append({
        "id": "MN-SRC-000027",
        "type": "book",
        "title": "Euclid, Elements, Book I, Proposition 32",
        "authors": ["unknown"],
        "publication_reference": "Euclid, Elements, Book I, Proposition "
            "32 — 'In any triangle, if one of the sides be produced, "
            "the exterior angle is equal to the two interior and "
            "opposite angles, and the three interior angles of the "
            "triangle are equal to two right angles.' (Heath-Joyce "
            "edition, David E. Joyce, Clark University.)",
        "source_url": "http://aleph0.clarku.edu/~djoyce/elements/bookI/propI32.html",
        "date": "c. 300 BCE",
        "peer_reviewed": "no",
        "source_party": "Euclid / Heath-Joyce edition",
        "verified_live": "2026-12-06 (Joyce I.32 page fetched live: "
            "the proposition verbatim — 'the sum of the three "
            "interior angles of the triangle equals two right "
            "angles' — plus the full proof and the guide)",
        "supports_theorems": ["MN-THM-000009"],
        "source_type": "critical_edition",
        "note": "The primary source for the theorem's PROVED status — "
            "the earliest surviving written proof of the angle sum.",
        "revision_history": [{
            "version": 1, "date": "2026-12-06", "by": "MN-AGT-000001",
            "reason": "Cycle 17: admitted with the Sum of Angles of a "
                "Triangle (MN-THM-000009) — the primary source, "
                "Euclid I.32.",
            "changes": "Created."}],
    })
    m["sources"].append({
        "id": "MN-SRC-000028",
        "type": "other",
        "title": "Wikipedia — Sum of angles of a triangle",
        "authors": ["unknown"],
        "publication_reference": "Wikipedia, 'Sum of angles of a "
            "triangle' — 'In a Euclidean space, the sum of angles of "
            "a triangle equals a straight angle (180 degrees, π "
            "radians, two right angles, or a half-turn)'; the "
            "Euclidean proof via a line through a vertex parallel to "
            "the opposite side; the history (Proclus attributes the "
            "theorem to the Pythagoreans).",
        "source_url": "https://en.wikipedia.org/wiki/Sum_of_angles_of_a_triangle",
        "date": "unknown",
        "peer_reviewed": "no",
        "source_party": "Wikipedia community",
        "verified_live": "2026-12-06 (Wikipedia page fetched live: "
            "the angle-sum statement verbatim, the parallel-line "
            "proof, the Proclus/Pythagorean attribution)",
        "supports_theorems": ["MN-THM-000009"],
        "source_type": "wiki",
        "note": "Secondary exposition, not the primary text — used "
            "only as a second independent source for the statement "
            "and history, never as the primary source for its PROVED "
            "status.",
        "revision_history": [{
            "version": 1, "date": "2026-12-06", "by": "MN-AGT-000001",
            "reason": "Cycle 17: admitted with the Sum of Angles of a "
                "Triangle (MN-THM-000009) — second independent source "
                "for the statement and the Proclus attribution.",
            "changes": "Created."}],
    })
    m["sources"].append({
        "id": "MN-SRC-000029",
        "type": "book",
        "title": "Euclid, Elements, Book IX, Proposition 35",
        "authors": ["unknown"],
        "publication_reference": "Euclid, Elements, Book IX, "
            "Proposition 35 — 'If as many numbers as we please be in "
            "continued proportion, and there be subtracted from the "
            "second and the last numbers equal to the first, then the "
            "excess of the second is to the first as the excess of "
            "the last is to the sum of all those before it.' "
            "(Heath-Joyce edition, David E. Joyce, Clark University.) "
            "The guide states it in modern form: the sum of a finite "
            "geometric progression with first term a and ratio r.",
        "source_url": "http://aleph0.clarku.edu/~djoyce/java/elements/bookIX/propIX35.html",
        "date": "c. 300 BCE",
        "peer_reviewed": "no",
        "source_party": "Euclid / Heath-Joyce edition",
        "verified_live": "2026-12-06 (Joyce IX.35 page fetched live: "
            "the proposition verbatim plus the guide giving the "
            "geometric-sum formula for first term a and ratio r)",
        "supports_theorems": ["MN-THM-000010"],
        "source_type": "critical_edition",
        "note": "The primary source for the theorem's PROVED status — "
            "the earliest surviving general finite geometric-sum "
            "proof.",
        "revision_history": [{
            "version": 1, "date": "2026-12-06", "by": "MN-AGT-000001",
            "reason": "Cycle 17: admitted with the Sum of a Geometric "
                "Series (MN-THM-000010) — the primary source, "
                "Euclid IX.35.",
            "changes": "Created."}],
    })
    m["sources"].append({
        "id": "MN-SRC-000030",
        "type": "book",
        "title": "Strang & Herman, Calculus Volume 2 (OpenStax), §5.2 "
                 "Infinite Series",
        "authors": ["unknown"],
        "publication_reference": "Gilbert Strang & Edwin Herman, "
            "Calculus Volume 2 (OpenStax), §5.2 Infinite Series — "
            "the geometric series section: the finite partial sum "
            "S_k = a(1−r^k)/(1−r) for r ≠ 1, worked through with "
            "examples before the infinite sum is taken.",
        "source_url": "https://openstax.org/books/calculus-volume-2/pages/5-2-infinite-series",
        "date": "unknown",
        "peer_reviewed": "no",
        "source_party": "OpenStax / Strang & Herman",
        "verified_live": "2026-12-06 (OpenStax §5.2 page fetched "
            "live: the geometric series section with the finite "
            "partial sum S_k = a(1−r^k)/(1−r) for r ≠ 1)",
        "supports_theorems": ["MN-THM-000010"],
        "source_type": "textbook",
        "note": "A modern university textbook treatment of the same "
            "finite sum — used as the second independent source for "
            "the statement, never as the primary source for its "
            "PROVED status.",
        "revision_history": [{
            "version": 1, "date": "2026-12-06", "by": "MN-AGT-000001",
            "reason": "Cycle 17: admitted with the Sum of a Geometric "
                "Series (MN-THM-000010) — second independent source, "
                "a university textbook.",
            "changes": "Created."}],
    })

    # ---------- New theorems ----------
    m["theorems"].append({
        "id": "MN-THM-000009",
        "legacy_id": "angle-sum",
        "discipline": "geometry",
        "title": "Sum of Angles of a Triangle",
        "informal_statement": "The three interior angles of any "
            "triangle add up to two right angles — a straight angle, "
            "180 degrees, π radians.",
        "plain": "Draw any triangle — skinny, fat, right-angled, it "
            "doesn't matter. Measure the three corners and add them "
            "up: you always get exactly 180 degrees. A triangle with "
            "corners of 50°, 60° and 70° adds to 180°; so does one "
            "with 90°, 45° and 45°. It's why a triangle can never "
            "have two right angles, and why knowing two corners tells "
            "you the third.",
        "formal_statement": "∀ {V P : Type*} [NormedAddCommGroup V] "
            "[InnerProductSpace ℝ V] [MetricSpace P] "
            "[NormedAddTorsor V P] {p₁ p₂ : P} (p₃ : P) (h : p₂ ≠ p₁), "
            "EuclideanGeometry.angle p₁ p₂ p₃ + "
            "EuclideanGeometry.angle p₂ p₃ p₁ + "
            "EuclideanGeometry.angle p₃ p₁ p₂ = Real.pi",
        "definitions": [
            {"term": "interior angle",
             "definition": "The angle inside a triangle at one of its "
                 "corners, between the two sides that meet there.",
             "source_id": "MN-SRC-000027"},
            {"term": "right angle",
             "definition": "A quarter of a full turn — 90 degrees, "
                 "π/2 radians. Two right angles make a straight line.",
             "source_id": "MN-SRC-000027"},
        ],
        "assumptions": [],
        "difficulty": "elementary",
        "level": 1,
        "author": ["MN-CON-000001"],
        "author_note": "Euclid's Elements I.32 (c. 300 BCE) is the "
            "earliest surviving written proof. Proclus, in his "
            "Commentary on Euclid's Elements Book I, attributes the "
            "theorem to the Pythagoreans — the same attribution "
            "nuance as I.47 (Pythagoras): the discovery may be older "
            "than the written proof, but Euclid's text is the first "
            "proof we still have.",
        "date": "c. 300 BCE",
        "publication_reference": ["MN-SRC-000027", "MN-SRC-000028"],
        "source_url": [
            "http://aleph0.clarku.edu/~djoyce/elements/bookI/propI32.html",
            "https://en.wikipedia.org/wiki/Sum_of_angles_of_a_triangle",
        ],
        "formalisation_status": "formalised_and_verified",
        "verification_status": "verified",
        "human_review_status": "unreviewed",
        "status": "PROVED",
        "status_sources": ["MN-SRC-000027", "MN-SRC-000028",
                           "MN-SRC-000008"],
        "status_sources_note": "PROVED rests on Euclid I.32 in the "
            "Heath-Joyce critical edition (the primary text) plus "
            "Wikipedia as a second independent source for the "
            "statement and the Proclus attribution, and the Mathlib "
            "formalisation — three sources from three distinct "
            "parties. The Two-Person, Two-Source Rule needs two; "
            "this record has three.",
        "prerequisites": [],
        "dependents": [],
        "field": "Geometry",
        "technique_main": "Parallel line through a vertex (alternate "
            "interior angles) — Euclid I.32",
        "badges": ["human", "repro"],
        "badgeLabels": ["Human-discovered", "Independently reproduced"],
        "checkTag": "lean",
        "revision_history": [{
            "version": 1, "date": "2026-12-06", "by": "MN-AGT-000001",
            "reason": "Cycle 17: admitted (Wave 1 completion, "
                "batched — Sum of Angles of a Triangle first) — "
                "Euclid I.32, the exterior-angle/parallel-line proof.",
            "changes": "Created."}],
    })
    m["theorems"].append({
        "id": "MN-THM-000010",
        "legacy_id": "geom-sum",
        "discipline": "algebra",
        "title": "Sum of a Geometric Series",
        "informal_statement": "For any ratio x ≠ 1 and any whole "
            "number n, the finite sum 1 + x + x² + … + xⁿ⁻¹ equals "
            "(xⁿ − 1) / (x − 1).",
        "plain": "Add up a doubling run: 1 + 2 + 4 + 8 = 15. The "
            "formula gives the same answer without adding: "
            "(2⁴ − 1) / (2 − 1) = 15. It works for any ratio and any "
            "number of terms — multiply the sum by the ratio, "
            "subtract the original, and everything in the middle "
            "cancels, leaving just the two ends. It's the same "
            "cancellation trick that powers loan and compound-"
            "interest calculations.",
        "formal_statement": "∀ {K : Type*} [DivisionRing K] {x : K} "
            "(h : x ≠ 1) (n : ℕ), ∑ i ∈ Finset.range n, x ^ i = "
            "(x ^ n - 1) / (x - 1)",
        "definitions": [
            {"term": "geometric progression",
             "definition": "A sequence where each term is the "
                 "previous one multiplied by the same fixed ratio: "
                 "1, x, x², x³, …",
             "source_id": "MN-SRC-000029"},
            {"term": "partial sum",
             "definition": "The sum of the first n terms of a "
                 "series: 1 + x + x² + … + xⁿ⁻¹.",
             "source_id": "MN-SRC-000030"},
        ],
        "assumptions": [],
        "difficulty": "intermediate",
        "level": 3,
        "author": ["MN-CON-000001"],
        "author_note": "Euclid's Elements IX.35 (c. 300 BCE) is the "
            "earliest surviving general finite proof of the geometric "
            "sum — stated for numbers in continued proportion and "
            "proved by Euclid's own route. The multiply-and-subtract "
            "(telescoping) proof used in modern textbooks is the "
            "same result in algebraic dress.",
        "date": "c. 300 BCE",
        "publication_reference": ["MN-SRC-000029", "MN-SRC-000030"],
        "source_url": [
            "http://aleph0.clarku.edu/~djoyce/java/elements/bookIX/propIX35.html",
            "https://openstax.org/books/calculus-volume-2/pages/5-2-infinite-series",
        ],
        "formalisation_status": "formalised_and_verified",
        "verification_status": "verified",
        "human_review_status": "unreviewed",
        "status": "PROVED",
        "status_sources": ["MN-SRC-000029", "MN-SRC-000030",
                           "MN-SRC-000008"],
        "status_sources_note": "PROVED rests on Euclid IX.35 in the "
            "Heath-Joyce critical edition (the primary text) plus a "
            "modern university textbook (OpenStax Calculus Vol. 2 "
            "§5.2, the finite partial sum S_k = a(1−r^k)/(1−r)) and "
            "the Mathlib formalisation — three sources from three "
            "distinct parties. The Two-Person, Two-Source Rule needs "
            "two; this record has three.",
        "prerequisites": [],
        "dependents": [],
        "field": "Algebra",
        "technique_main": "Multiply by the ratio and subtract — the "
            "middle terms telescope away",
        "badges": ["human", "repro"],
        "badgeLabels": ["Human-discovered", "Independently reproduced"],
        "checkTag": "lean",
        "revision_history": [{
            "version": 1, "date": "2026-12-06", "by": "MN-AGT-000001",
            "reason": "Cycle 17: admitted (Wave 1 completion, "
                "batched — Sum of a Geometric Series second) — "
                "Euclid IX.35, the earliest surviving general finite "
                "geometric-sum proof.",
            "changes": "Created."}],
    })

    # ---------- New proofs (the main proof of each theorem) ----------
    m["proofs"].append({
        "id": "MN-PRF-000017",
        "theorem_id": "MN-THM-000009",
        "title": "The parallel-line proof — the main proof",
        "route_class": "main",
        "proof": [
            "<strong>Take any triangle ABC — say the corners measure "
            "50° at A, 60° at B and 70° at C.</strong> Draw a line "
            "through C parallel to the base AB (Euclid I.31 builds "
            "it). The line AC crosses the two parallels, so the "
            "alternate interior angles are equal (I.29): the angle "
            "between the new line and AC on the left equals the 50° "
            "at A. The same trick with BC: the angle between the new "
            "line and BC on the right equals the 60° at B.",
            "<strong>Now look at the straight line through C.</strong> "
            "Three angles sit on it side by side: the 50° copy, the "
            "triangle's own 70° at C, and the 60° copy. Angles on a "
            "straight line add to two right angles — 180°. So "
            "50 + 70 + 60 = 180.",
            "<strong>Nothing about 50, 60 and 70 was special:</strong> "
            "the parallel line copies the two base angles up to the "
            "third vertex, and the three of them fill a straight "
            "line. So for every triangle, the three interior angles "
            "add to two right angles. ∎",
        ],
        "mistakes": "The classic slip is thinking the angles add to "
            "180° on a sphere too — on a curved surface the sum is "
            "more than 180°, because there are no parallel lines. "
            "Another is mixing up the exterior angle (which equals "
            "the sum of the two opposite interior angles) with the "
            "interior sum itself.",
        "technique": "parallel line / alternate interior angles",
        "author": ["MN-CON-000001"],
        "author_note": "Euclid's Elements I.32 (c. 300 BCE) is the "
            "earliest surviving written proof. Proclus attributes "
            "the theorem to the Pythagoreans; the parallel-line "
            "argument is the standard textbook route.",
        "date": "c. 300 BCE",
        "publication_reference": ["MN-SRC-000027"],
        "source_url": [
            "http://aleph0.clarku.edu/~djoyce/elements/bookI/propI32.html",
        ],
        "formalisation": "MN-FML-000010",
        "verification_status": "verified",
        "human_review_status": "unreviewed",
        "status": "PROVED",
        "evidence": {
            "established_proof_in_literature": {
                "value": "present",
                "evidence_ref": "MN-SRC-000027",
                "note": "Euclid, Elements, Book I, Proposition 32 "
                    "(Heath-Joyce edition) — 'the three interior "
                    "angles of the triangle are equal to two right "
                    "angles', stated verbatim and proved by the "
                    "parallel-line construction (I.31 + I.29).",
            },
            "peer_reviewed_publication": {
                "value": "absent",
                "evidence_ref": None,
                "note": "A textbook result taught in every school "
                    "geometry course, not a journal article — there "
                    "is no single peer-reviewed journal publication "
                    "to cite. Its authority is the literature record "
                    "itself.",
            },
            "formal_lean_verification": {
                "value": "present",
                "evidence_ref": "MN-VRF-000011",
                "note": "Formalised in Mathlib as "
                    "EuclideanGeometry.angle_add_angle_add_angle_eq_pi "
                    "(Mathlib/Geometry/Euclidean/Triangle.lean:315, "
                    "doc comment '**sum of the angles of a "
                    "triangle**'). Local MATHNET replay: "
                    "VerifyClassics.lean type-checked it against the "
                    "Mathlib v4.36.0 pre-built cache, exit 0, "
                    "standard axioms only; upstream proofs not "
                    "recompiled from source. Separate from the "
                    "core-Lean demonstration run shown in the Lean "
                    "Centre.",
            },
            "independent_reproduction": {
                "value": "present",
                "evidence_ref": "MN-SRC-000028",
                "note": "Wikipedia's 'Sum of angles of a triangle' "
                    "gives the same statement (a straight angle, "
                    "180 degrees, π radians) and the parallel-line "
                    "proof, with the Proclus/Pythagorean history — "
                    "an independent modern exposition of the same "
                    "result.",
            },
            "ai_contribution": {
                "value": "absent",
                "evidence_ref": None,
                "note": "None in the discovery — this is a "
                    "23rd-century-old result. AI formalisation of a "
                    "classic like this would be translation work, "
                    "not a new discovery, and none is claimed here.",
            },
        },
        "ai_contribution": {
            "ai_discovery": {
                "value": "none",
                "agent_id": None,
                "evidence_ref": None,
                "note": "Absent — human discovery, c. 300 BCE.",
            },
            "ai_formalisation": {
                "value": "none",
                "agent_id": None,
                "evidence_ref": None,
                "note": "Formalised versions exist in Lean/Mathlib — "
                    "translation of an existing result, not a new "
                    "discovery.",
            },
            "ai_verification": {
                "value": "evidenced",
                "agent_id": "MN-AGT-000001",
                "evidence_ref": "MN-VRF-000011",
                "note": "The local MATHNET Lean replay "
                    "(VerifyClassics.lean, 6 Dec 2026) was executed "
                    "by a Muse AI subagent (Banzai) — an AI-run "
                    "check of existing Mathlib formalisations, not "
                    "an AI discovery and not an independent human "
                    "review.",
            },
        },
        "ancestry_logical": [
            {"title": "Definition — right angle", "kind": "concept",
             "concept_id": "c-right",
             "desc": "A quarter of a full turn — 90 degrees. Two of "
                 "them make a straight line."},
            {"title": "Angles on a straight line", "kind": "text",
             "desc": "Angles that sit side by side on a straight "
                 "line add to two right angles (Euclid I.13)."},
            {"title": "The parallel through the vertex", "kind": "text",
             "desc": "Through the top corner, draw the line parallel "
                 "to the base (Euclid I.31). The two sides cross it, "
                 "and alternate interior angles are equal (I.29) — "
                 "so the two base angles are copied up to the top "
                 "vertex."},
            {"title": "Theorem — sum of angles of a triangle",
             "kind": "theorem",
             "theorem_id": "MN-THM-000009",
             "desc": "The conclusion: the three interior angles add "
                 "to two right angles, because at the top vertex "
                 "they fill a straight line."},
        ],
        "ancestry_historical": [
            {"when": "c. 300 BCE", "title": "Euclid I.32",
             "desc": "Euclid proves in Elements I.32 that the three "
                 "interior angles of a triangle equal two right "
                 "angles, by the parallel-line construction — the "
                 "earliest surviving written proof."},
            {"when": "5th century CE", "title": "Proclus attributes it",
             "desc": "Proclus, commenting on Euclid's Book I, "
                 "attributes the angle-sum theorem to the "
                 "Pythagoreans — the discovery may predate the "
                 "written proof, as with Pythagoras' theorem."},
            {"when": "19th century", "title": "The parallel postulate",
             "desc": "The angle sum turns out to depend on Euclid's "
                 "parallel postulate: on a sphere or in hyperbolic "
                 "geometry the sum differs from 180°, which is how "
                 "non-Euclidean geometry was discovered."},
        ],
        "revision_history": [{
            "version": 1, "date": "2026-12-06", "by": "MN-AGT-000001",
            "reason": "Cycle 17: admitted with the Sum of Angles of "
                "a Triangle (MN-THM-000009) — parallel-line proof, "
                "the main proof.",
            "changes": "Created."}],
    })
    m["proofs"].append({
        "id": "MN-PRF-000018",
        "theorem_id": "MN-THM-000010",
        "title": "The multiply-and-subtract proof — the main proof",
        "route_class": "main",
        "proof": [
            "<strong>Write the sum down: S = 1 + x + x² + … + xⁿ⁻¹ — "
            "say x = 2 and n = 4, so S = 1 + 2 + 4 + 8.</strong> "
            "Multiply everything by x: xS = x + x² + … + xⁿ — for "
            "the example, 2S = 2 + 4 + 8 + 16.",
            "<strong>Subtract S from xS.</strong> Every middle term "
            "appears in both lists and cancels: xS − S = xⁿ − 1. "
            "In the example: 2S − S = 16 − 1 = 15 — and indeed "
            "1 + 2 + 4 + 8 = 15.",
            "<strong>Divide:</strong> xS − S = (x − 1)S, so "
            "(x − 1)S = xⁿ − 1, and since x ≠ 1 we can divide both "
            "sides by (x − 1): S = (xⁿ − 1) / (x − 1). The "
            "cancellation works for every ratio and every number of "
            "terms. ∎",
        ],
        "mistakes": "The classic slip is using the formula when "
            "x = 1 — then every term is 1 and the sum is simply n; "
            "the formula would divide by zero. Another is mixing "
            "the finite sum up with the infinite one: the infinite "
            "sum a/(1−r) only works when |r| < 1, while the finite "
            "formula works for every x ≠ 1.",
        "technique": "telescoping / multiply and subtract",
        "author": ["MN-CON-000001"],
        "author_note": "Euclid's Elements IX.35 (c. 300 BCE) is the "
            "earliest surviving general finite proof, stated for "
            "numbers in continued proportion. The "
            "multiply-and-subtract route is the modern textbook "
            "form of the same result.",
        "date": "c. 300 BCE",
        "publication_reference": ["MN-SRC-000030"],
        "source_url": [
            "https://openstax.org/books/calculus-volume-2/pages/5-2-infinite-series",
        ],
        "formalisation": "MN-FML-000011",
        "verification_status": "verified",
        "human_review_status": "unreviewed",
        "status": "PROVED",
        "evidence": {
            "established_proof_in_literature": {
                "value": "present",
                "evidence_ref": "MN-SRC-000030",
                "note": "Strang & Herman, Calculus Volume 2 "
                    "(OpenStax), §5.2 — the geometric series "
                    "section works through the finite partial sum "
                    "S_k = a(1−r^k)/(1−r) for r ≠ 1, the same "
                    "closed form proved by the "
                    "multiply-and-subtract argument.",
            },
            "peer_reviewed_publication": {
                "value": "absent",
                "evidence_ref": None,
                "note": "A textbook result taught in every calculus "
                    "course, not a journal article — there is no "
                    "single peer-reviewed journal publication to "
                    "cite. Its authority is the literature record "
                    "itself.",
            },
            "formal_lean_verification": {
                "value": "present",
                "evidence_ref": "MN-VRF-000012",
                "note": "Formalised in Mathlib as geom_sum_eq "
                    "(Mathlib/Algebra/Field/GeomSum.lean:43: "
                    "∑ i ∈ range n, x^i = (x^n − 1)/(x − 1) for "
                    "x ≠ 1). Local MATHNET replay: "
                    "VerifyClassics.lean type-checked it against "
                    "the Mathlib v4.36.0 pre-built cache, exit 0, "
                    "standard axioms only; upstream proofs not "
                    "recompiled from source. Separate from the "
                    "core-Lean demonstration run shown in the Lean "
                    "Centre.",
            },
            "independent_reproduction": {
                "value": "present",
                "evidence_ref": "MN-SRC-000029",
                "note": "Euclid IX.35 (Heath-Joyce edition) proves "
                    "the same finite sum for numbers in continued "
                    "proportion by Euclid's own route — a genuinely "
                    "different proof of the same result, 2,300 years "
                    "older than the textbook form.",
            },
            "ai_contribution": {
                "value": "absent",
                "evidence_ref": None,
                "note": "None in the discovery — this is a "
                    "23rd-century-old result. AI formalisation of a "
                    "classic like this would be translation work, "
                    "not a new discovery, and none is claimed here.",
            },
        },
        "ai_contribution": {
            "ai_discovery": {
                "value": "none",
                "agent_id": None,
                "evidence_ref": None,
                "note": "Absent — human discovery, c. 300 BCE.",
            },
            "ai_formalisation": {
                "value": "none",
                "agent_id": None,
                "evidence_ref": None,
                "note": "Formalised versions exist in Lean/Mathlib — "
                    "translation of an existing result, not a new "
                    "discovery.",
            },
            "ai_verification": {
                "value": "evidenced",
                "agent_id": "MN-AGT-000001",
                "evidence_ref": "MN-VRF-000012",
                "note": "The local MATHNET Lean replay "
                    "(VerifyClassics.lean, 6 Dec 2026) was executed "
                    "by a Muse AI subagent (Banzai) — an AI-run "
                    "check of existing Mathlib formalisations, not "
                    "an AI discovery and not an independent human "
                    "review.",
            },
        },
        "ancestry_logical": [
            {"title": "Definition — induction", "kind": "concept",
             "concept_id": "c-induct",
             "desc": "Prove a statement for the first case, then "
                 "show each case forces the next — the engine "
                 "behind the telescoping cancellation."},
            {"title": "Multiply by the ratio", "kind": "text",
             "desc": "S = 1 + x + … + xⁿ⁻¹ becomes xS = x + … + xⁿ — "
                 "the same list shifted one step."},
            {"title": "Subtract and watch it telescope", "kind": "text",
             "desc": "xS − S cancels every middle term, leaving "
                 "xⁿ − 1. So (x − 1)S = xⁿ − 1."},
            {"title": "Theorem — sum of a geometric series",
             "kind": "theorem",
             "theorem_id": "MN-THM-000010",
             "desc": "The conclusion: for x ≠ 1, "
                 "S = (xⁿ − 1) / (x − 1)."},
        ],
        "ancestry_historical": [
            {"when": "c. 300 BCE", "title": "Euclid IX.35",
             "desc": "Euclid proves the geometric sum for numbers "
                 "in continued proportion in Elements IX.35 — the "
                 "earliest surviving general finite proof."},
            {"when": "Modern era", "title": "The telescoping form",
             "desc": "The multiply-and-subtract proof becomes the "
                 "standard textbook route, and the finite formula "
                 "grows into the infinite geometric series "
                 "a/(1−r) for |r| < 1 — the basis of compound "
                 "interest and loan calculations."},
        ],
        "revision_history": [{
            "version": 1, "date": "2026-12-06", "by": "MN-AGT-000001",
            "reason": "Cycle 17: admitted with the Sum of a "
                "Geometric Series (MN-THM-000010) — "
                "multiply-and-subtract proof, the main proof.",
            "changes": "Created."}],
    })

    # ---------- New formal proofs ----------
    m["formal_proofs"].append({
        "id": "MN-FML-000010",
        "proof_id": "MN-PRF-000017",
        "lean_source": "example {V : Type*} {P : Type*} "
            "[NormedAddCommGroup V] [InnerProductSpace ℝ V] "
            "[MetricSpace P] [NormedAddTorsor V P] "
            "(p₁ p₂ p₃ : P) (h : p₂ ≠ p₁) : "
            "EuclideanGeometry.angle p₁ p₂ p₃ + "
            "EuclideanGeometry.angle p₂ p₃ p₁ + "
            "EuclideanGeometry.angle p₃ p₁ p₂ = Real.pi := "
            "EuclideanGeometry.angle_add_angle_add_angle_eq_pi p₃ h",
        "mathlib_declaration": ANGLE_DECL,
        "mathlib_file": "Mathlib/Geometry/Euclidean/Triangle.lean",
        "mathlib_line": 315,
        "mathlib_line_note": "Inside namespace EuclideanGeometry "
            "(file lines 224–534); variables {V P : Type*} "
            "[NormedAddCommGroup V] [InnerProductSpace ℝ V] "
            "[MetricSpace P] [NormedAddTorsor V P] (line 236). "
            "Statement: theorem angle_add_angle_add_angle_eq_pi "
            "{p₁ p₂ : P} (p₃ : P) (h : p₂ ≠ p₁) : ∠ p₁ p₂ p₃ + "
            "∠ p₂ p₃ p₁ + ∠ p₃ p₁ p₂ = π. The non-degeneracy "
            "hypothesis is p₂ ≠ p₁ — NOT p₂ ≠ p₃ (Gemini's Cycle 17 "
            "pre-research candidate, corrected against rev "
            "fc4f59e). The doc comment reads 'The **sum of the "
            "angles of a triangle** (possibly degenerate, where "
            "two given vertices are distinct), angle-at-point.' No "
            "Fact (finrank = 2) is needed — that is only in the "
            "Orientation section.",
        "lean_version": "4.36.0",
        "mathlib_version": f"v4.36.0 ({MATHLIB_REV})",
        "dependencies": [f"Mathlib v4.36.0 ({MATHLIB_REV})"],
        "verification_logs": ["MN-VRF-000011"],
        "verification_status": "verified",
        "axioms_used": list(ANGLE_AXIOMS_EXPECTED),
        "author": ["MN-AGT-000001"],
        "author_note": "Formalisation written by a Muse AI "
            "subagent (Banzai) as an exact application of the named "
            "Mathlib declaration — translation of an existing "
            "result, not a discovery. axioms_used is set to the "
            "expected standard set at staging and corrected to the "
            "run's actual values by the mint step (the direct "
            "type-check is blocked — see cycle-17-log.md §9).",
        "date": "2026-12-06",
        "status": "FORMALLY VERIFIED",
        "revision_history": [{
            "version": 1, "date": "2026-12-06", "by": "MN-AGT-000001",
            "reason": "Cycle 17: admitted with the Sum of Angles of "
                "a Triangle (MN-THM-000009) — exact application of "
                "EuclideanGeometry.angle_add_angle_add_angle_eq_pi.",
            "changes": "Created."}],
    })
    m["formal_proofs"].append({
        "id": "MN-FML-000011",
        "proof_id": "MN-PRF-000018",
        "lean_source": "example {K : Type*} [DivisionRing K] (x : K) "
            "(hx : x ≠ 1) (n : ℕ) : ∑ i ∈ Finset.range n, x ^ i = "
            "(x ^ n - 1) / (x - 1) := geom_sum_eq hx n",
        "mathlib_declaration": GEOM_DECL,
        "mathlib_file": "Mathlib/Algebra/Field/GeomSum.lean",
        "mathlib_line": 43,
        "mathlib_line_note": "Statement: theorem geom_sum_eq "
            "(h : x ≠ 1) (n : ℕ) : ∑ i ∈ range n, x ^ i = "
            "(x ^ n - 1) / (x - 1), with variables {K : Type*} "
            "[DivisionRing K] {x y : K} and `open Finset` (so "
            "`range` is Finset.range). geom_sum_eq is the primary "
            "declaration because it states the classical closed "
            "form directly; the companion geom_sum_mul is a "
            "`lemma` (not a theorem) at "
            "Mathlib/Algebra/Ring/GeomSum.lean line 233, the "
            "multiplied-out form (∑ i ∈ range n, x^i) * (x − 1) = "
            "x^n − 1.",
        "lean_version": "4.36.0",
        "mathlib_version": f"v4.36.0 ({MATHLIB_REV})",
        "dependencies": [f"Mathlib v4.36.0 ({MATHLIB_REV})"],
        "verification_logs": ["MN-VRF-000012"],
        "verification_status": "verified",
        "axioms_used": list(GEOM_AXIOMS_EXPECTED),
        "author": ["MN-AGT-000001"],
        "author_note": "Formalisation written by a Muse AI "
            "subagent (Banzai) as an exact application of the named "
            "Mathlib declaration — translation of an existing "
            "result, not a discovery. axioms_used is set to the "
            "expected standard set at staging and corrected to the "
            "run's actual values by the mint step (the direct "
            "type-check is blocked — see cycle-17-log.md §9).",
        "date": "2026-12-06",
        "status": "FORMALLY VERIFIED",
        "revision_history": [{
            "version": 1, "date": "2026-12-06", "by": "MN-AGT-000001",
            "reason": "Cycle 17: admitted with the Sum of a "
                "Geometric Series (MN-THM-000010) — exact "
                "application of geom_sum_eq.",
            "changes": "Created."}],
    })

    # ---------- New dependency edges ----------
    m["dependencies"].append({
        "id": "MN-DEP-000018",
        "from_id": "MN-THM-000009",
        "from_kind": "theorem",
        "to_id": "c-right",
        "to_kind": "concept",
        "relationship": "uses_definition",
        "date_established": "c. 300 BCE",
        "author": ["MN-CON-000001"],
        "source": "MN-SRC-000027",
        "confidence": "traced",
        "notes": "The angle sum is stated in right angles: the three "
            "interior angles equal two right angles — the theorem "
            "uses the right-angle concept as its unit. Same pattern "
            "as MN-DEP-000007 (pythagoras -> c-right, depends_on), "
            "here uses_definition because the conclusion is phrased "
            "as 'two right angles'.",
        "revision_history": [{
            "version": 1, "date": "2026-12-06", "by": "MN-AGT-000001",
            "reason": "Cycle 17: admitted with the Sum of Angles of "
                "a Triangle (MN-THM-000009).",
            "changes": "Created."}],
    })
    m["dependencies"].append({
        "id": "MN-DEP-000019",
        "from_id": "MN-THM-000010",
        "from_kind": "theorem",
        "to_id": "c-induct",
        "to_kind": "concept",
        "relationship": "proves_using",
        "date_established": "c. 300 BCE",
        "author": ["MN-CON-000001"],
        "source": "MN-SRC-000030",
        "confidence": "traced",
        "notes": "The geometric sum is proved by the "
            "multiply-and-subtract cancellation, whose term-by-term "
            "cancellation is the induction idea at work (each term "
            "forces the next; the middle telescopes away). Same "
            "pattern as MN-DEP-000006 (sum -> c-induct, "
            "proves_using).",
        "revision_history": [{
            "version": 1, "date": "2026-12-06", "by": "MN-AGT-000001",
            "reason": "Cycle 17: admitted with the Sum of a "
                "Geometric Series (MN-THM-000010).",
            "changes": "Created."}],
    })

    # ---------- Edits to existing records ----------
    pth1 = by_id(m, "pathways", "MN-PTH-000001")
    assert pth1["steps"] == ["MN-THM-000004"], pth1["steps"]
    pth1["steps"] = ["MN-THM-000004", "MN-THM-000009"]
    # No manual revision bump (regenerate_chain is the only writer).

    pth3 = by_id(m, "pathways", "MN-PTH-000003")
    assert pth3["steps"] == ["MN-THM-000002", "MN-THM-000007",
                             "MN-THM-000006", "MN-THM-000008",
                             "MN-THM-000005", "MN-THM-000003"], pth3["steps"]
    pth3["steps"] = ["MN-THM-000002", "MN-THM-000007", "MN-THM-000006",
                     "MN-THM-000008", "MN-THM-000005", "MN-THM-000003",
                     "MN-THM-000010"]
    # No manual revision bump (regenerate_chain is the only writer).

    src8 = by_id(m, "sources", "MN-SRC-000008")
    assert "MN-THM-000009" not in src8["supports_theorems"]
    assert "MN-THM-000010" not in src8["supports_theorems"]
    src8["supports_theorems"] += ["MN-THM-000009", "MN-THM-000010"]
    # No manual revision bump (regenerate_chain is the only writer).

    # ---------- Environment / scope / graph ----------
    m["environment"]["verify_file_sha256"] = NEW_VERIFY_SHA
    assert m["scope_note"].startswith(
        "Proven, checkable world proofs only. Eight classical theorems.")
    m["scope_note"] = m["scope_note"].replace(
        "Eight classical theorems.", "Ten classical theorems.", 1)
    # Cycle 17 searched layout (verify_layout17.py, R13 metrics +
    # PIL): angle-sum takes the free left-column cell (105,210)
    # above c-right; geom-sum takes (740,185), off the x=775
    # column — at (775,185) the c-induct->sum vertical passed
    # through the node and its label sat on the circle (search:
    # cycle17-work/search_geom_layout.py). 0 label problems,
    # 0 edge-label overlaps, no new line-through-node crossings
    # (the sqrt2->fta line through bezout is the one
    # pre-existing crossing, unchanged).
    m["graph_positions"]["MN-THM-000009"] = {"x": 105, "y": 210}
    m["graph_positions"]["MN-THM-000010"] = {"x": 740, "y": 185}

    save(m)
    print("STAGE done — model staged (VRF-000011/000012 not yet minted).")
    print("theorems:", len(m["theorems"]), "proofs:", len(m["proofs"]),
          "formal:", len(m["formal_proofs"]), "verif:",
          len(m["verification_runs"]), "deps:", len(m["dependencies"]),
          "sources:", len(m["sources"]))
    print("new verify SHA:", NEW_VERIFY_SHA)


def mint(run_path):
    run = json.loads(Path(run_path).read_text(encoding="utf-8"))
    assert run.get("result") == "PASS", \
        f"pipeline run is not PASS: {run.get('result')}"
    run_sha = hashlib.sha256(
        Path(run_path).read_bytes()).hexdigest()
    # Duration, check count and axioms come FROM THE RUN FILE
    # (Cycle 15 lesson — never hardcode run facts).
    n_checks = len(run["checks"])
    assert run["failures"] == [], run["failures"]
    vc_dur = run["verifyclassics"]["duration_seconds"]
    vc_axioms = run["verifyclassics"]["axioms"]
    n_decls = len(vc_axioms)
    for decl in (ANGLE_DECL, GEOM_DECL):
        assert decl in vc_axioms, f"{decl} missing from the run axioms"
        got = set(vc_axioms[decl])
        assert got <= ALLOWED_AXIOMS, \
            f"{decl} uses axioms outside the allowed set: {got}"
        assert "sorryAx" not in got, f"{decl} depends on sorryAx"
    run_file = run["run_file"]
    run_finished = run["run_finished_utc"]

    m = load()
    assert not any(v["id"] == "MN-VRF-000011"
                   for v in m["verification_runs"]), \
        "MN-VRF-000011 already minted?"
    assert not any(v["id"] == "MN-VRF-000012"
                   for v in m["verification_runs"]), \
        "MN-VRF-000012 already minted?"
    assert any(f["id"] == "MN-FML-000010"
               for f in m["formal_proofs"]), \
        "stage not applied — FML-000010 missing"
    assert any(f["id"] == "MN-FML-000011"
               for f in m["formal_proofs"]), \
        "stage not applied — FML-000011 missing"
    assert m["environment"]["verify_file_sha256"] == NEW_VERIFY_SHA, \
        "staged model pin does not match the Lean file on disk"

    # Correct the FML axioms to the run's actual values (STAGE wrote
    # the expected standard set; the direct type-check that would
    # have fixed them in advance is blocked — cycle-17-log.md §9).
    for fml_id, decl in (("MN-FML-000010", ANGLE_DECL),
                         ("MN-FML-000011", GEOM_DECL)):
        fml = by_id(m, "formal_proofs", fml_id)
        actual = list(vc_axioms[decl])
        if fml["axioms_used"] != actual:
            print(f"axioms_used corrected: {fml_id} "
                  f"{fml['axioms_used']} -> {actual}")
        fml["axioms_used"] = actual

    for vrf_id, fml_id, decl, title, thm in (
            ("MN-VRF-000011", "MN-FML-000010", ANGLE_DECL,
             "Sum of Angles of a Triangle", "MN-THM-000009"),
            ("MN-VRF-000012", "MN-FML-000011", GEOM_DECL,
             "Sum of a Geometric Series", "MN-THM-000010")):
        axioms = list(vc_axioms[decl])
        m["verification_runs"].append({
            "id": vrf_id,
            "formal_proof_id": fml_id,
            "formal_proof_version": 1,
            "environment": {
                "lean_toolchain": "4.36.0",
                "mathlib_rev": MATHLIB_REV,
                "manifest": f"VerifyClassics.lean, SHA-256 {NEW_VERIFY_SHA}",
                "worker": "local MATHNET replay, Muse AI subagent (Banzai)",
            },
            "build_result": "success",
            "axioms": axioms,
            "assumptions": [],
            "log": f"Cycle 17 pipeline run {run_file} (SHA-256 "
                f"{run_sha[:12]}…): PASS, {n_checks} checks, 0 "
                f"failures. VerifyClassics.lean exit 0 in "
                f"{vc_dur}s; all {n_decls} declarations type-checked "
                f"against the Mathlib v4.36.0 pre-built cache, "
                f"including the new {decl} ({title}) with axioms "
                f"[{', '.join(axioms)}] only. Upstream proofs not "
                f"recompiled from source. Run record in "
                f"lean-test/runs/{run_file} (+ latest.json, "
                f"byte-identical).",
            "log_hash": "not recorded as a separate hash — see "
                f"lean-test/runs/{run_file}",
            "timestamp": run_finished,
            "worker_id": "muse-subagent-banzai",
            "duration_seconds": vc_dur,
            "status": "FORMALLY VERIFIED",
            "revision_history": [{
                "version": 1, "date": "2026-12-06", "by": "MN-AGT-000001",
                "reason": f"Cycle 17: minted from the pipeline PASS "
                    f"run {run_file} — the material event that "
                    f"admitted the {title} ({thm}). Manual operator "
                    f"mint: the pipeline never mints and never edits "
                    f"the model (Cycle 6 structural gap, recorded "
                    f"honestly).",
                "changes": "Created."}],
        })
    save(m)
    print("MINT done — MN-VRF-000011 + MN-VRF-000012 minted from", run_file)
    print("duration:", vc_dur, "checks:", n_checks,
          "timestamp:", run_finished)
    print("angle axioms:", vc_axioms[ANGLE_DECL],
          "geom axioms:", vc_axioms[GEOM_DECL])


if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1] == "--stage":
        stage()
    elif len(sys.argv) == 3 and sys.argv[1] == "--mint":
        mint(sys.argv[2])
    else:
        raise SystemExit(
            "usage: apply_model_edits.py --stage | --mint <run-json>")
