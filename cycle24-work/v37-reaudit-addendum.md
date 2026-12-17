# MATHNET v37 RE-AUDIT evidence addendum — 63 Established / 49 Research Lab (17 Dec 2026)

Fixes Gemini v37 NO B1-B5. Preflight found REAL faults, fixed and refrozen: dependents/prerequisites T13f, pathway revision versions T10c, T16 comp pins, pipeline fixture emblem decls, anchor prev_* to v36 base, stale marker/freshness. Old SHA 5e914657... superseded. SHA-256 86271753dad19dea5992f2dc2d44e903d0f4d5660310810eec26564ca42a36a6, 2,374,496 bytes (ceiling 2,450,000), critical-path 1,828,946 bytes (cap 2,150,000, R40 verbatim below), marker v37-137642043503, counts 63/49. Lab unchanged 49 human_refereed=false, proofs-only, NQE 8.7 quarantined.

## B2 complete mechanical manifest (sha256, bytes) — staging tree cycle24-work/v37-build/

86271753dad19dea5992f2dc2d44e903d0f4d5660310810eec26564ca42a36a6  2374496  model/generated-prototype-v37.html
96b920596f35c83f81af157e2ea32d1e3de8063a25431c7cf0fec1bb88da4d94  2301070  model/mathnet-model-v1.json
23758627463224bcc38185396455d1eccf91f235f479ca8c3013cd04d3ba70fc  154271  model/research-preprints.json
d82856d8aea19bdc8b0a25e5361ceb1aa0d9dadc06ec06ccc7140451b39c22a2  111145  model/figures.json
7e061b7446ca30c0866fe8bb8f1a62209f6f3dc316ff2e0dd8539dc662b7ed9a  102009  model/graph_layout.py
1bfa1c5e4027dd12c52f3a1e2e1697099286c3f0d755a5da7c3d8cfc32403c1e  328823  model/test_prototype.py
769f37280d4523d0b180728370b06ac4fadd3865748ccdc1f669de5de69193f9  50884  model/layout-cache.json
914f4bfb35888b0d63e58298af748c4ce48b026a03dfd31ea19141ac82e97834  1533  model/chain-anchor.json
c6e13b61a680b7556ea1d4f50d88754aa86e30a551ae3b13fb9f5b4bdb74d5f9  295091  model/build_prototype.py
a9bb041b6f758ed0036d7d9dea1626da9d632e07e37d174894878564e464bd8e  33758  model/evidence_layers.py
720fe7b286b9dbc030ccc14f839a742778b4fc21ce8dc96929bdf1ba65ee583f  171149  model/run_comp_checks.py
208fd827d7aee5b04b0b2045c4eb79eb4e7228f802f0129c9fffe2125e228c85  50702  model/comp-checks-run.json
709861a1bc953927203cfe26cea6f865c8915a84b49cc8dd4dfe1d1e987c419f  60364  model/test_model.py
62e8be49f1ba0fc02778264ea9f0263d7ef5e9a3e1f20590ba2118bc47c25744  16967  model/target-queue.json
75a76078e0356cb0a4d3d5b780956534d5c74e99fed0ddd31450d5a5ff941239  37871  model/query_engine.js
aaff5b3b45abcea9eb281a8e41bd204bf40d10a4c92386ae851e600e5a52fcd5  98809  model/test_load_time.js
878868e51daf04d11d457be11e5370b825eea40e66e689cacc2035f0f5a3c78d  67361  lean-test/leantest/Leantest/VerifyClassics.lean
abfb92cbc06565baf58cd257bbdc30c16d18da7ef75b8428ba7dffdf04cc3d65  77052  lean-test/verify_pipeline.py
f5c041cb15b7b6448de838395eb37d5670667c685e8f6ed78a7feb684ea019b6  51835  lean-test/test_verify_pipeline.py
cfda82b13a40ee32c84f7d2c503508cdcb4d310818ddd60a54b541c70ee108cf  41330  lean-test/runs/latest.json
cfda82b13a40ee32c84f7d2c503508cdcb4d310818ddd60a54b541c70ee108cf  41330  lean-test/runs/run-20261217T005239557293Z.json

Counts mechanically: theorems=63 proofs=98 formal_proofs=84 verification_runs=85 sources=167 dependencies=160 concepts=12 contributors=84 figures=63 chain=765 lab=49 target_queue=18. Deltas vs v36: +6/+6/+6/+6/+12/+14/+2/+3/+6/+55/0/0.

## B1 emblem six full records MN-THM-000058..000063
[
 {
  "id": "MN-THM-000058",
  "legacy_id": "bernoulli-inequality",
  "discipline": "algebra",
  "title": "Bernoulli's Inequality",
  "informal_statement": "For a ≥ −2 and every natural n, 1 + n × a ≤ (1 + a)ⁿ, in any linearly ordered ring (in particular for real a). Equality at n = 0, n = 1, or a = 0; otherwise strict on the stated range. Real-exponent variants are literature context only, not admitted.",
  "plain": "Compound growth beats simple growth: (1 + a)ⁿ stays above its tangent line 1 + n × a, and Lean's range reaches a ≥ −2, stronger than the usual a ≥ −1. Sluse had the result in 1668; Bernoulli published it in 1689.",
  "formal_statement": "example {R : Type*} [Ring R] [LinearOrder R] [IsStrictOrderedRing R]\n    {a : R} (H : -2 ≤ a) (n : ℕ) : 1 + n * a ≤ (1 + a) ^ n :=\n  one_add_mul_le_pow H n",
  "definitions": [
   {
    "term": "tangent line",
    "definition": "The line 1 + n × a touching (1+a)ⁿ at a = 0.",
    "source_id": "MN-SRC-000156"
   }
  ],
  "assumptions": [
   "a ≥ −2",
   "n a natural number",
   "linearly ordered ring"
  ],
  "difficulty": "elementary",
  "level": 2,
  "author": [
   "MN-CON-000059"
  ],
  "author_note": "Sluse, Mesolabum (1668), has priority (Hofmann); Jacob Bernoulli, Positiones Arithmeticae de Seriebus Infinitis (Basel, 1689).",
  "date": "1668 (Sluse); 1689 (Bernoulli)",
  "publication_reference": [
   "MN-SRC-000156",
   "MN-SRC-000157"
  ],
  "source_url": [
   "https://courses.maths.ox.ac.uk/pluginfile.php/93461/mod_resource/content/1/AnalysisI_notes_by_Priestley.pdf",
   "https://en.wikipedia.org/wiki/Bernoulli%27s_inequality"
  ],
  "formalisation_status": "formalised_and_verified",
  "verification_status": "verified",
  "human_review_status": "unreviewed",
  "status": "PROVED",
  "status_sources": [
   "MN-SRC-000156",
   "MN-SRC-000157"
  ],
  "status_sources_note": "PROVED rests on 2 opened literature sources from distinct parties plus the Mathlib formalisation at fc4f59e (one_add_mul_le_pow, Mathlib/Algebra/Order/Ring/Pow.lean:99), replayed 16 Dec 2026 with axioms ['propext', 'Classical.choice', 'Quot.sound']. No human review claimed; evidence depth 5/6, strength 75/100 (no L4). Batch C, Gemini APPROVE corrections 1-4.",
  "prerequisites": [],
  "dependents": [],
  "field": "Algebra & series",
  "technique_main": "Induction; two-step induction below −1",
  "badges": [
   "human"
  ],
  "badgeLabels": [
   "Human-discovered"
  ],
  "checkTag": "lean",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   },
   {
    "version": 2,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 preflight fixes: dependents/prereq/pathway versions/T16 pins",
    "changes": "Changed field(s): computational_checks"
   }
  ],
  "levels": {
   "0": {
    "objectives": [
     "See what the theorem says",
     "Meet the worked instance"
    ],
    "steps": [
     {
      "title": "Bernoulli's Inequality",
      "body": "Compound growth beats simple growth: (1 + a)ⁿ stays above its tangent line 1 + n × a, and Lean's range reaches a ≥ −2, stronger than the usual a ≥ −1. Sluse had the result in 1668; Bernoulli published it in 1689.",
      "why": "The claim in plain terms."
     },
     {
      "title": "Worked instance",
      "body": "n=4,a=±1/10 exact; n=3,a=−3/2 and a=−2 boundary; a=−4 fails.",
      "why": "Exact numbers, checked."
     }
    ],
    "misconceptions": "That a ≥ −1 is necessary, or that it holds for all a.",
    "provenance": "authored from plain + main proof (v36 staging)"
   },
   "1": {
    "objectives": [
     "Follow the proof route"
    ],
    "steps": [
     {
      "title": "a ≥ −1.",
      "body": "a ≥ −1. Induction on n: the step multiplies by 1 + a ≥ 0, giving (1+a)ⁿ⁺¹ ≥ 1 + (n+1)a + n × a² ≥ 1 + (n+1)a since n × a² ≥ 0 — the extra term is the whole secret.",
      "why": "One step of the route."
     },
     {
      "title": "−2 ≤ a  Two-step induction (n → n+2) multiplies by (1+a)² ≥ 0; the extra terms are ≥ 0 exactly because a ≥ −2.",
      "body": "−2 ≤ a  Two-step induction (n → n+2) multiplies by (1+a)² ≥ 0; the extra terms are ≥ 0 exactly because a ≥ −2. This is the Mathlib route in substance.",
      "why": "One step of the route."
     }
    ],
    "misconceptions": "That a ≥ −1 is necessary, or that it holds for all a.",
    "provenance": "authored from plain + main proof (v36 staging)"
   },
   "2": {
    "objectives": [
     "Run the full argument",
     "State it exactly"
    ],
    "steps": [
     {
      "title": "a ≥ −1.",
      "body": "a ≥ −1. Induction on n: the step multiplies by 1 + a ≥ 0, giving (1+a)ⁿ⁺¹ ≥ 1 + (n+1)a + n × a² ≥ 1 + (n+1)a since n × a² ≥ 0 — the extra term is the whole secret.",
      "why": "Proof step."
     },
     {
      "title": "−2 ≤ a  Two-step induction (n → n+2) multiplies by (1+a)² ≥ 0; the extra terms are ≥ 0 exactly because a ≥ −2.",
      "body": "−2 ≤ a  Two-step induction (n → n+2) multiplies by (1+a)² ≥ 0; the extra terms are ≥ 0 exactly because a ≥ −2. This is the Mathlib route in substance.",
      "why": "Proof step."
     },
     {
      "title": "Boundary.",
      "body": "Boundary. n=3, a=−3/2: −7/2 ≤ −1/8. Below −2 it fails: a=−4, n=3 gives −11 > −27, so −2 is sharp as a uniform bound.",
      "why": "Proof step."
     },
     {
      "title": "Scope.",
      "body": "For a ≥ −2 and every natural n, 1 + n × a ≤ (1 + a)ⁿ, in any linearly ordered ring (in particular for real a). Equality at n = 0, n = 1, or a = 0; otherwise strict on the stated range. Real-exponent variants are literature context only, not admitted.",
      "why": "Proof step."
     }
    ],
    "misconceptions": "That a ≥ −1 is necessary, or that it holds for all a.",
    "provenance": "main-proof"
   }
  },
  "challenge_log": {
   "log_status": "open",
   "independent_human_reviews": 0,
   "open_critical_challenges": 0,
   "entries": []
  },
  "computational_checks": {
   "status": "pass",
   "summary": "n=4,a=±1/10 exact; n=3,a=−3/2 and a=−2 boundary; a=−4 fails.",
   "detail": "Exact Fraction arithmetic. Controls: below −2 and fractional exponent r=1/2 reverse/fail. Finite instance test — not a proof.",
   "note": "Exact arithmetic; wrong-variant control included. Finite instance test.",
   "run_sha256": "208fd827d7aee5b04b0b2045c4eb79eb4e7228f802f0129c9fffe2125e228c85",
   "script_sha256": "720fe7b286b9dbc030ccc14f839a742778b4fc21ce8dc96929bdf1ba65ee583f"
  }
 },
 {
  "id": "MN-THM-000059",
  "legacy_id": "british-flag",
  "discipline": "geometry",
  "title": "British Flag Theorem",
  "informal_statement": "For a rectangle ABCD and any point P (inside, outside, or off the plane), PA² + PC² = PB² + PD². Mathlib encodes rectangle as diagonals sharing a midpoint plus a right angle at a; p is unrestricted in the torsor, any dimension.",
  "plain": "Opposite corners balance: from any point P, the squared distances to opposite corners of a rectangle add to the same total. Rectangle 6 by 4, P at (2,3): 13 + 17 = 25 + 5 = 30. Putting P on a corner recovers Pythagoras (recorded in prose, not as a generalises edge).",
  "formal_statement": "example {V P : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]\n    [MetricSpace P] [NormedAddTorsor V P] {a b c d : P}\n    (h : midpoint ℝ a c = midpoint ℝ b d)\n    (ha : EuclideanGeometry.angle b a d = Real.pi / 2) (p : P) :\n    dist p a ^ 2 + dist p c ^ 2 = dist p b ^ 2 + dist p d ^ 2 :=\n  EuclideanGeometry.dist_sq_add_dist_sq_eq_dist_sq_add_dist_sq_of_angle_eq_pi_div_two h ha p",
  "definitions": [
   {
    "term": "rectangle (encoded)",
    "definition": "Parallelogram (shared diagonal midpoint) with a right angle.",
    "source_id": "MN-SRC-000158"
   }
  ],
  "assumptions": [
   "diagonals ac and bd share a midpoint",
   "right angle at a",
   "p unrestricted (off-plane allowed)"
  ],
  "difficulty": "elementary",
  "level": 1,
  "author": "unknown",
  "author_note": "Classical result (Lardner 1848 lists it among results inferred from Euclid Book II); no discoverer credited; name from the Union Flag figure. Mathlib file is recent (© 2026 Daniel Liao at the pin) — no antiquity claim for the formalisation.",
  "date": "classical; Lardner 1848",
  "publication_reference": [
   "MN-SRC-000158",
   "MN-SRC-000159"
  ],
  "source_url": [
   "https://en.wikipedia.org/wiki/British_flag_theorem",
   "https://brilliant.org/wiki/british-flag-theorem/"
  ],
  "formalisation_status": "formalised_and_verified",
  "verification_status": "verified",
  "human_review_status": "unreviewed",
  "status": "PROVED",
  "status_sources": [
   "MN-SRC-000158",
   "MN-SRC-000159"
  ],
  "status_sources_note": "PROVED rests on 2 opened literature sources from distinct parties plus the Mathlib formalisation at fc4f59e (EuclideanGeometry.dist_sq_add_dist_sq_eq_dist_sq_add_dist_sq_of_angle_eq_pi_div_two, Mathlib/Geometry/Euclidean/BritishFlag.lean:102), replayed 16 Dec 2026 with axioms ['propext', 'Classical.choice', 'Quot.sound']. No human review claimed; evidence depth 5/6, strength 75/100 (no L4). Batch C, Gemini APPROVE corrections 1-4.",
  "prerequisites": [
   "MN-THM-000004"
  ],
  "dependents": [],
  "field": "Geometry",
  "technique_main": "Coordinates: four Pythagoras splits, regroup",
  "badges": [
   "human"
  ],
  "badgeLabels": [
   "Human-discovered"
  ],
  "checkTag": "lean",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   },
   {
    "version": 2,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 preflight fixes: dependents/prereq/pathway versions/T16 pins",
    "changes": "Changed field(s): computational_checks"
   }
  ],
  "levels": {
   "0": {
    "objectives": [
     "See what the theorem says",
     "Meet the worked instance"
    ],
    "steps": [
     {
      "title": "British Flag Theorem",
      "body": "Opposite corners balance: from any point P, the squared distances to opposite corners of a rectangle add to the same total. Rectangle 6 by 4, P at (2,3): 13 + 17 = 25 + 5 = 30. Putting P on a corner recovers Pythagoras (recorded in prose, not as a generalises edge).",
      "why": "The claim in plain terms."
     },
     {
      "title": "Worked instance",
      "body": "6×4 rectangle P(2,3): 13+17=25+5=30; outside P(8,5): 94=94; parallelogram control 34≠26.",
      "why": "Exact numbers, checked."
     }
    ],
    "misconceptions": "That P must be inside, or any parallelogram works.",
    "provenance": "authored from plain + main proof (v36 staging)"
   },
   "1": {
    "objectives": [
     "Follow the proof route"
    ],
    "steps": [
     {
      "title": "Coordinates.",
      "body": "Coordinates. A=(0,0), B=(w,0), C=(w,h), D=(0,h), P=(x,y): PA²+PC² = x²+y²+(x−w)²+(y−h)².",
      "why": "One step of the route."
     },
     {
      "title": "Regroup.",
      "body": "Regroup. PB²+PD² = (x−w)²+y²+x²+(y−h)² — the same four terms reordered. Each squared distance is Pythagoras (MN-THM-000004); the right angle makes B share coordinates with A and C. Off-plane p adds the same z² to all four terms.",
      "why": "One step of the route."
     }
    ],
    "misconceptions": "That P must be inside, or any parallelogram works.",
    "provenance": "authored from plain + main proof (v36 staging)"
   },
   "2": {
    "objectives": [
     "Run the full argument",
     "State it exactly"
    ],
    "steps": [
     {
      "title": "Coordinates.",
      "body": "Coordinates. A=(0,0), B=(w,0), C=(w,h), D=(0,h), P=(x,y): PA²+PC² = x²+y²+(x−w)²+(y−h)².",
      "why": "Proof step."
     },
     {
      "title": "Regroup.",
      "body": "Regroup. PB²+PD² = (x−w)²+y²+x²+(y−h)² — the same four terms reordered. Each squared distance is Pythagoras (MN-THM-000004); the right angle makes B share coordinates with A and C. Off-plane p adds the same z² to all four terms.",
      "why": "Proof step."
     },
     {
      "title": "Boundary.",
      "body": "Boundary. For a general parallelogram there is a correction term 2⟪b−a, d−a⟫ (Mathlib :69) and an iff characterisation (:92); the admitted declaration is the forward rectangle form.",
      "why": "Proof step."
     },
     {
      "title": "Scope.",
      "body": "For a rectangle ABCD and any point P (inside, outside, or off the plane), PA² + PC² = PB² + PD². Mathlib encodes rectangle as diagonals sharing a midpoint plus a right angle at a; p is unrestricted in the torsor, any dimension.",
      "why": "Proof step."
     }
    ],
    "misconceptions": "That P must be inside, or any parallelogram works.",
    "provenance": "main-proof"
   }
  },
  "challenge_log": {
   "log_status": "open",
   "independent_human_reviews": 0,
   "open_critical_challenges": 0,
   "entries": []
  },
  "computational_checks": {
   "status": "pass",
   "summary": "6×4 rectangle P(2,3): 13+17=25+5=30; outside P(8,5): 94=94; parallelogram control 34≠26.",
   "detail": "Exact integer squared distances. Controls: slanted parallelogram and unsquared variant fail. Finite instance test — not a proof.",
   "note": "Exact arithmetic; wrong-variant control included. Finite instance test.",
   "run_sha256": "208fd827d7aee5b04b0b2045c4eb79eb4e7228f802f0129c9fffe2125e228c85",
   "script_sha256": "720fe7b286b9dbc030ccc14f839a742778b4fc21ce8dc96929bdf1ba65ee583f"
  }
 },
 {
  "id": "MN-THM-000060",
  "legacy_id": "ceva",
  "discipline": "geometry",
  "title": "Ceva's Theorem",
  "informal_statement": "Forward direction only: if cevians AD, BE, CF of triangle ABC are concurrent, then (BD/DC) × (CE/EA) × (AF/FB) = 1 with signed ratios, feet on side lines. The converse is classical but NOT in the admitted declaration — labelled literature, not formalised here. Never state this card as an iff on Lean's authority.",
  "plain": "Three lines from the corners meeting at one point force a product of side ratios to equal exactly 1. Lean proves that necessary condition over any field; the converse (product 1 ⇒ concurrent) is literature only here, so medians/altitudes concurrency applications need the converse and are not claimed from this declaration alone.",
  "formal_statement": "example {k V P : Type*} [Field k] [AddCommGroup V] [Module k V]\n    [AffineSpace V P] {t : Affine.Triangle k P} {r : Fin 3 → k}\n    (hr0 : ∀ i, r i ≠ 0) {p' : P}\n    (hp' : ∀ i : Fin 3, p' ∈ line[k, t.points i,\n      AffineMap.lineMap (t.points (i+1)) (t.points (i+2)) (r i)]) :\n    ∏ i, r i / (1 - r i) = 1 :=\n  Affine.Triangle.prod_div_one_sub_eq_one_of_mem_line_point_lineMap hr0 hp'",
  "definitions": [
   {
    "term": "cevian",
    "definition": "A line from a vertex to a point on the opposite side's line.",
    "source_id": "MN-SRC-000160"
   },
   {
    "term": "signed ratio",
    "definition": "BD/DC with sign from position on the line; r/(1−r) in Lean parameters.",
    "source_id": "MN-SRC-000160"
   }
  ],
  "assumptions": [
   "feet on side lines, signed ratios",
   "concurrency at a finite point p' (all-parallel case not covered)",
   "any field k (affine statement)"
  ],
  "difficulty": "intermediate",
  "level": 2,
  "author": [
   "MN-CON-000082"
  ],
  "author_note": "Proved much earlier by Yusuf al-Mu'taman ibn Hud, 11th-century king of Zaragoza (rediscovered 1985); Giovanni Ceva, De lineis rectis (1678). Card history carries ibn Hud priority.",
  "date": "11th century (ibn Hud); 1678 (Ceva)",
  "publication_reference": [
   "MN-SRC-000160",
   "MN-SRC-000161"
  ],
  "source_url": [
   "https://www.cut-the-knot.org/Generalization/ceva.shtml",
   "https://en.wikipedia.org/wiki/Ceva%27s_theorem"
  ],
  "formalisation_status": "formalised_and_verified",
  "verification_status": "verified",
  "human_review_status": "unreviewed",
  "status": "PROVED",
  "status_sources": [
   "MN-SRC-000160",
   "MN-SRC-000161"
  ],
  "status_sources_note": "PROVED rests on 2 opened literature sources from distinct parties plus the Mathlib formalisation at fc4f59e (Affine.Triangle.prod_div_one_sub_eq_one_of_mem_line_point_lineMap, Mathlib/LinearAlgebra/AffineSpace/Ceva.lean:203), replayed 16 Dec 2026 with axioms ['propext', 'Classical.choice', 'Quot.sound']. No human review claimed; evidence depth 5/6, strength 75/100 (no L4). Batch C, Gemini APPROVE corrections 1-4.",
  "prerequisites": [],
  "dependents": [],
  "field": "Geometry",
  "technique_main": "Areas cancel: BD/DC = [ABP]/[ACP] cyclically",
  "badges": [
   "human"
  ],
  "badgeLabels": [
   "Human-discovered"
  ],
  "checkTag": "lean",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   },
   {
    "version": 2,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 preflight fixes: dependents/prereq/pathway versions/T16 pins",
    "changes": "Changed field(s): computational_checks"
   }
  ],
  "levels": {
   "0": {
    "objectives": [
     "See what the theorem says",
     "Meet the worked instance"
    ],
    "steps": [
     {
      "title": "Ceva's Theorem",
      "body": "Three lines from the corners meeting at one point force a product of side ratios to equal exactly 1. Lean proves that necessary condition over any field; the converse (product 1 ⇒ concurrent) is literature only here, so medians/altitudes concurrency applications need the converse and are not claimed from this declaration alone.",
      "why": "The claim in plain terms."
     },
     {
      "title": "Worked instance",
      "body": "A(0,6) B(−6,0) C(6,0) P(1,2): (5/3)×(4/5)×(3/4)=1 exact.",
      "why": "Exact numbers, checked."
     }
    ],
    "misconceptions": "That product = 1 is what Lean proves implies concurrency (direction reversed).",
    "provenance": "authored from plain + main proof (v36 staging)"
   },
   "1": {
    "objectives": [
     "Follow the proof route"
    ],
    "steps": [
     {
      "title": "Area ratios.",
      "body": "Area ratios. BD/DC = [ABD]/[ACD] = [PBD]/[PCD] (same heights), hence BD/DC = [ABP]/[ACP]; signed areas handle P outside.",
      "why": "One step of the route."
     },
     {
      "title": "Cycle.",
      "body": "Cycle. Likewise CE/EA = [BCP]/[BAP] and AF/FB = [CAP]/[CBP].",
      "why": "One step of the route."
     }
    ],
    "misconceptions": "That product = 1 is what Lean proves implies concurrency (direction reversed).",
    "provenance": "authored from plain + main proof (v36 staging)"
   },
   "2": {
    "objectives": [
     "Run the full argument",
     "State it exactly"
    ],
    "steps": [
     {
      "title": "Area ratios.",
      "body": "Area ratios. BD/DC = [ABD]/[ACD] = [PBD]/[PCD] (same heights), hence BD/DC = [ABP]/[ACP]; signed areas handle P outside.",
      "why": "Proof step."
     },
     {
      "title": "Cycle.",
      "body": "Cycle. Likewise CE/EA = [BCP]/[BAP] and AF/FB = [CAP]/[CBP].",
      "why": "Proof step."
     },
     {
      "title": "Multiply.",
      "body": "Multiply. Every area cancels and the product is 1. Mathlib's formal route is barycentric/affine-combination weights. Converse: literature, not formalised here.",
      "why": "Proof step."
     },
     {
      "title": "Scope.",
      "body": "Forward direction only: if cevians AD, BE, CF of triangle ABC are concurrent, then (BD/DC) × (CE/EA) × (AF/FB) = 1 with signed ratios, feet on side lines. The converse is classical but NOT in the admitted declaration — labelled literature, not formalised here. Never state this card as an iff on Lean's authority.",
      "why": "Proof step."
     }
    ],
    "misconceptions": "That product = 1 is what Lean proves implies concurrency (direction reversed).",
    "provenance": "main-proof"
   }
  },
  "challenge_log": {
   "log_status": "open",
   "independent_human_reviews": 0,
   "open_critical_challenges": 0,
   "entries": []
  },
  "computational_checks": {
   "status": "pass",
   "summary": "A(0,6) B(−6,0) C(6,0) P(1,2): (5/3)×(4/5)×(3/4)=1 exact.",
   "detail": "Exact rational coordinates/ratios; Lean r=(5/8,4/9,3/7). Controls: non-concurrent perturbation 3/5≠1, scrambled order 9/25≠1. Finite instance test — not a proof.",
   "note": "Exact arithmetic; wrong-variant control included. Finite instance test.",
   "run_sha256": "208fd827d7aee5b04b0b2045c4eb79eb4e7228f802f0129c9fffe2125e228c85",
   "script_sha256": "720fe7b286b9dbc030ccc14f839a742778b4fc21ce8dc96929bdf1ba65ee583f"
  }
 },
 {
  "id": "MN-THM-000061",
  "legacy_id": "euler-criterion",
  "discipline": "number theory",
  "title": "Euler's Criterion",
  "informal_statement": "For prime p and a ≠ 0 in ZMod p, IsSquare a ↔ a^(p/2) = 1, where p/2 is Nat division, equal to (p−1)/2 for odd p. For odd p the only other value is −1, exactly for non-residues; at p = 2 the ±1 distinction collapses. The Legendre-symbol form is corollary wording, not the declaration.",
  "plain": "One power decides whether a is a square modulo a prime. Mod 7 the squares are 1, 2, 4 and a³ ≡ 1 exactly for those a, −1 for 3, 5, 6. Euler discovered the criterion in 1748; Fermat's little theorem is its engine.",
  "formal_statement": "example {p : ℕ} [Fact p.Prime] {a : ZMod p} (ha : a ≠ 0) :\n    IsSquare a ↔ a ^ (p / 2) = 1 :=\n  ZMod.euler_criterion ha",
  "definitions": [
   {
    "term": "quadratic residue",
    "definition": "A non-zero square modulo p.",
    "source_id": "MN-SRC-000162"
   },
   {
    "term": "Legendre symbol (a/p)",
    "definition": "0 if p|a, +1 for residues, −1 otherwise (corollary form).",
    "source_id": "MN-SRC-000162"
   }
  ],
  "assumptions": [
   "p prime (Fact instance)",
   "a ≠ 0 in ZMod p",
   "p/2 is Nat division"
  ],
  "difficulty": "intermediate",
  "level": 3,
  "author": [
   "MN-CON-000003"
  ],
  "author_note": "Euler, 1748.",
  "date": "1748 (Euler)",
  "publication_reference": [
   "MN-SRC-000162",
   "MN-SRC-000163"
  ],
  "source_url": [
   "https://math-cs.gordon.edu/ntic/ntic2021-7/section-euler-crit.html",
   "https://brilliant.org/wiki/eulers-criterion/"
  ],
  "formalisation_status": "formalised_and_verified",
  "verification_status": "verified",
  "human_review_status": "unreviewed",
  "status": "PROVED",
  "status_sources": [
   "MN-SRC-000162",
   "MN-SRC-000163"
  ],
  "status_sources_note": "PROVED rests on 2 opened literature sources from distinct parties plus the Mathlib formalisation at fc4f59e (ZMod.euler_criterion, Mathlib/NumberTheory/LegendreSymbol/Basic.lean:62), replayed 16 Dec 2026 with axioms ['propext', 'Classical.choice', 'Quot.sound']. No human review claimed; evidence depth 5/6, strength 75/100 (no L4). Batch C, Gemini APPROVE corrections 1-4.",
  "prerequisites": [
   "MN-THM-000008"
  ],
  "dependents": [],
  "field": "Number theory",
  "technique_main": "Fermat plus root-counting over the field ZMod p",
  "badges": [
   "human"
  ],
  "badgeLabels": [
   "Human-discovered"
  ],
  "checkTag": "lean",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   },
   {
    "version": 2,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 preflight fixes: dependents/prereq/pathway versions/T16 pins",
    "changes": "Changed field(s): computational_checks"
   }
  ],
  "levels": {
   "0": {
    "objectives": [
     "See what the theorem says",
     "Meet the worked instance"
    ],
    "steps": [
     {
      "title": "Euler's Criterion",
      "body": "One power decides whether a is a square modulo a prime. Mod 7 the squares are 1, 2, 4 and a³ ≡ 1 exactly for those a, −1 for 3, 5, 6. Euler discovered the criterion in 1748; Fermat's little theorem is its engine.",
      "why": "The claim in plain terms."
     },
     {
      "title": "Worked instance",
      "body": "Mod 7 table a³: 1 exactly on {1,2,4}; p=17: 2⁸≡1, 3⁸≡−1; composite n=9 control fails.",
      "why": "Exact numbers, checked."
     }
    ],
    "misconceptions": "That it works modulo any n, or includes a = 0.",
    "provenance": "authored from plain + main proof (v36 staging)"
   },
   "1": {
    "objectives": [
     "Follow the proof route"
    ],
    "steps": [
     {
      "title": "Squares give 1.",
      "body": "Squares give 1. a = x² ⇒ a^((p−1)/2) = x^(p−1) = 1 by Fermat's Little Theorem MN-THM-000008.",
      "why": "One step of the route."
     },
     {
      "title": "Count.",
      "body": "Count. Roots pair x/−x (odd p), so exactly (p−1)/2 non-zero residues are squares; they exhaust the roots of t^((p−1)/2) = 1 by the degree bound over the field ZMod p (not the Fundamental Theorem of Algebra).",
      "why": "One step of the route."
     }
    ],
    "misconceptions": "That it works modulo any n, or includes a = 0.",
    "provenance": "authored from plain + main proof (v36 staging)"
   },
   "2": {
    "objectives": [
     "Run the full argument",
     "State it exactly"
    ],
    "steps": [
     {
      "title": "Squares give 1.",
      "body": "Squares give 1. a = x² ⇒ a^((p−1)/2) = x^(p−1) = 1 by Fermat's Little Theorem MN-THM-000008.",
      "why": "Proof step."
     },
     {
      "title": "Count.",
      "body": "Count. Roots pair x/−x (odd p), so exactly (p−1)/2 non-zero residues are squares; they exhaust the roots of t^((p−1)/2) = 1 by the degree bound over the field ZMod p (not the Fundamental Theorem of Algebra).",
      "why": "Proof step."
     },
     {
      "title": "Non-squares give −1.",
      "body": "Non-squares give −1. The power squares to a^(p−1) = 1 (Fermat again) and is not 1, so it is −1. Primitive-root route recorded as alternate.",
      "why": "Proof step."
     },
     {
      "title": "Scope.",
      "body": "For prime p and a ≠ 0 in ZMod p, IsSquare a ↔ a^(p/2) = 1, where p/2 is Nat division, equal to (p−1)/2 for odd p. For odd p the only other value is −1, exactly for non-residues; at p = 2 the ±1 distinction collapses. The Legendre-symbol form is corollary wording, not the declaration.",
      "why": "Proof step."
     }
    ],
    "misconceptions": "That it works modulo any n, or includes a = 0.",
    "provenance": "main-proof"
   }
  },
  "challenge_log": {
   "log_status": "open",
   "independent_human_reviews": 0,
   "open_critical_challenges": 0,
   "entries": []
  },
  "computational_checks": {
   "status": "pass",
   "summary": "Mod 7 table a³: 1 exactly on {1,2,4}; p=17: 2⁸≡1, 3⁸≡−1; composite n=9 control fails.",
   "detail": "Exact modular arithmetic. Controls: composite modulus, a=0, exponent p−1. Finite instance test — not a proof.",
   "note": "Exact arithmetic; wrong-variant control included. Finite instance test.",
   "run_sha256": "208fd827d7aee5b04b0b2045c4eb79eb4e7228f802f0129c9fffe2125e228c85",
   "script_sha256": "720fe7b286b9dbc030ccc14f839a742778b4fc21ce8dc96929bdf1ba65ee583f"
  }
 },
 {
  "id": "MN-THM-000062",
  "legacy_id": "heron",
  "discipline": "geometry",
  "title": "Heron's Formula",
  "informal_statement": "A (non-degenerate) triangle with side lengths a, b, c and semiperimeter s = (a+b+c)/2 has area √(s(s−a)(s−b)(s−c)). Mathlib's a, b, c are pairwise distances in index order, not the opposite-side convention; the product is symmetric so the formula is identical. t.volume is area; the degenerate case is the continuous extension, not this declaration.",
  "plain": "Three sides alone fix a triangle's area — no height, no angles. Sides 13, 14, 15 give s = 21 and area √(21 × 8 × 7 × 6) = 84, Heron's own example. Credited to Heron of Alexandria (Metrica); probably known earlier, with Qin Jiushao's independent equivalent in 1247.",
  "formal_statement": "example {V P : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]\n    [MetricSpace P] [NormedAddTorsor V P] (t : Affine.Triangle ℝ P)\n    {i₁ i₂ i₃ : Fin 3} (h₁₂ : i₁ ≠ i₂) (h₁₃ : i₁ ≠ i₃) (h₂₃ : i₂ ≠ i₃) :\n    letI a := dist (t.points i₁) (t.points i₂)\n    letI b := dist (t.points i₁) (t.points i₃)\n    letI c := dist (t.points i₂) (t.points i₃)\n    letI s := (a + b + c) / 2\n    t.volume = √(s * (s - a) * (s - b) * (s - c)) :=\n  Affine.Triangle.volume_eq_sqrt_mul_sub_mul_sub_mul_sub t h₁₂ h₁₃ h₂₃",
  "definitions": [
   {
    "term": "semiperimeter",
    "definition": "s = (a+b+c)/2, half the perimeter.",
    "source_id": "MN-SRC-000164"
   },
   {
    "term": "volume",
    "definition": "2-simplex volume = area for a triangle.",
    "source_id": "MN-SRC-000164"
   }
  ],
  "assumptions": [
   "non-degenerate affine triangle",
   "s is the semiperimeter (half, not perimeter)"
  ],
  "difficulty": "introductory",
  "level": 2,
  "author": [
   "MN-CON-000083",
   "MN-CON-000020"
  ],
  "author_note": "Credited to Heron (fl. 60 AD), proof in Metrica, probably known earlier (Archimedes per Heath/al-Biruni tradition); Qin Jiushao independent equivalent 1247. Never 'Heron invented it from nothing'. Mathlib file recent (© 2026 Weiyi Wang, Matt Kempster at the pin).",
  "date": "c. 60 AD (Heron); 1247 (Qin Jiushao)",
  "publication_reference": [
   "MN-SRC-000164",
   "MN-SRC-000165"
  ],
  "source_url": [
   "https://en.wikipedia.org/wiki/Heron%27s_formula",
   "https://www.themathdoctors.org/area-of-a-triangle-herons-formula-i/"
  ],
  "formalisation_status": "formalised_and_verified",
  "verification_status": "verified",
  "human_review_status": "unreviewed",
  "status": "PROVED",
  "status_sources": [
   "MN-SRC-000164",
   "MN-SRC-000165"
  ],
  "status_sources_note": "PROVED rests on 2 opened literature sources from distinct parties plus the Mathlib formalisation at fc4f59e (Affine.Triangle.volume_eq_sqrt_mul_sub_mul_sub_mul_sub, Mathlib/Geometry/Euclidean/Volume/Triangle.lean:76), replayed 16 Dec 2026 with axioms ['propext', 'Classical.choice', 'Quot.sound']. No human review claimed; evidence depth 5/6, strength 75/100 (no L4). Batch C, Gemini APPROVE corrections 1-4.",
  "prerequisites": [
   "MN-THM-000004"
  ],
  "dependents": [],
  "field": "Geometry",
  "technique_main": "½ac sin γ plus cosine law collapse; alternate Pythagoras altitude route",
  "badges": [
   "human"
  ],
  "badgeLabels": [
   "Human-discovered"
  ],
  "checkTag": "lean",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   },
   {
    "version": 2,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 preflight fixes: dependents/prereq/pathway versions/T16 pins",
    "changes": "Changed field(s): computational_checks, prerequisites"
   }
  ],
  "levels": {
   "0": {
    "objectives": [
     "See what the theorem says",
     "Meet the worked instance"
    ],
    "steps": [
     {
      "title": "Heron's Formula",
      "body": "Three sides alone fix a triangle's area — no height, no angles. Sides 13, 14, 15 give s = 21 and area √(21 × 8 × 7 × 6) = 84, Heron's own example. Credited to Heron of Alexandria (Metrica); probably known earlier, with Qin Jiushao's independent equivalent in 1247.",
      "why": "The claim in plain terms."
     },
     {
      "title": "Worked instance",
      "body": "3-4-5 area 6; 13-14-15 area 84; 5-7-8 area √300; perimeter control fails.",
      "why": "Exact numbers, checked."
     }
    ],
    "misconceptions": "That s is the perimeter, or a right angle is needed.",
    "provenance": "authored from plain + main proof (v36 staging)"
   },
   "1": {
    "objectives": [
     "Follow the proof route"
    ],
    "steps": [
     {
      "title": "Area via sine.",
      "body": "Area via sine. Area = ½ × a × c × sin γ for the included angle γ (letters aligned to the card's convention).",
      "why": "One step of the route."
     },
     {
      "title": "Cosine law.",
      "body": "Cosine law. The cosine law trades cos γ for the opposite side; sin²γ + cos²γ = 1 eliminates the angle.",
      "why": "One step of the route."
     }
    ],
    "misconceptions": "That s is the perimeter, or a right angle is needed.",
    "provenance": "authored from plain + main proof (v36 staging)"
   },
   "2": {
    "objectives": [
     "Run the full argument",
     "State it exactly"
    ],
    "steps": [
     {
      "title": "Area via sine.",
      "body": "Area via sine. Area = ½ × a × c × sin γ for the included angle γ (letters aligned to the card's convention).",
      "why": "Proof step."
     },
     {
      "title": "Cosine law.",
      "body": "Cosine law. The cosine law trades cos γ for the opposite side; sin²γ + cos²γ = 1 eliminates the angle.",
      "why": "Proof step."
     },
     {
      "title": "Collapse.",
      "body": "Collapse. Algebra collapses 16 × Area² to (a+b+c)(−a+b+c)(a−b+c)(a+b−c) = 16 × s(s−a)(s−b)(s−c). Alternate recorded route: Pythagoras altitude split — the Pythagoras edge is scoped to that route only.",
      "why": "Proof step."
     },
     {
      "title": "Scope.",
      "body": "A (non-degenerate) triangle with side lengths a, b, c and semiperimeter s = (a+b+c)/2 has area √(s(s−a)(s−b)(s−c)). Mathlib's a, b, c are pairwise distances in index order, not the opposite-side convention; the product is symmetric so the formula is identical. t.volume is area; the degenerate case is the continuous extension, not this declaration.",
      "why": "Proof step."
     }
    ],
    "misconceptions": "That s is the perimeter, or a right angle is needed.",
    "provenance": "main-proof"
   }
  },
  "challenge_log": {
   "log_status": "open",
   "independent_human_reviews": 0,
   "open_critical_challenges": 0,
   "entries": []
  },
  "computational_checks": {
   "status": "pass",
   "summary": "3-4-5 area 6; 13-14-15 area 84; 5-7-8 area √300; perimeter control fails.",
   "detail": "Exact integer/surd arithmetic. Controls: degenerate 1-2-3 extension, impossible 1-1-10, perimeter-for-semiperimeter. Finite instance test — not a proof.",
   "note": "Exact arithmetic; wrong-variant control included. Finite instance test.",
   "run_sha256": "208fd827d7aee5b04b0b2045c4eb79eb4e7228f802f0129c9fffe2125e228c85",
   "script_sha256": "720fe7b286b9dbc030ccc14f839a742778b4fc21ce8dc96929bdf1ba65ee583f"
  }
 },
 {
  "id": "MN-THM-000063",
  "legacy_id": "ptolemy",
  "discipline": "geometry",
  "title": "Ptolemy's Theorem",
  "informal_statement": "For ABCD cyclic in order, AC × BD = AB × CD + BC × DA: product of diagonals equals sum of products of opposite sides. Mathlib encodes this as cospherical {a,b,c,d} plus angle a p c = π and angle b p d = π (diagonals cross at p). Converse and Ptolemy's inequality are classical but NOT in the admitted declaration — literature only.",
  "plain": "Four points on one circle: the diagonals know the sides. On x²+y²=25 with A(5,0), B(3,4), C(−4,3), D(−3,−4), both sides equal 30√10 exactly. Ptolemy used it in Almagest Book I for his chord table.",
  "formal_statement": "example {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]\n    {P : Type*} [MetricSpace P] [NormedAddTorsor V P] {a b c d p : P}\n    (h : EuclideanGeometry.Cospherical ({a, b, c, d} : Set P))\n    (hapc : EuclideanGeometry.angle a p c = Real.pi)\n    (hbpd : EuclideanGeometry.angle b p d = Real.pi) :\n    dist a b * dist c d + dist b c * dist d a = dist a c * dist b d :=\n  EuclideanGeometry.mul_dist_add_mul_dist_eq_mul_dist_of_cospherical h hapc hbpd",
  "definitions": [
   {
    "term": "cospherical",
    "definition": "On a common sphere; in a plane, a circle.",
    "source_id": "MN-SRC-000166"
   },
   {
    "term": "cyclic quadrilateral",
    "definition": "Four vertices in order on one circle.",
    "source_id": "MN-SRC-000166"
   }
  ],
  "assumptions": [
   "a, b, c, d cospherical, vertices in order",
   "diagonals ac, bd cross at p (angle-π hypotheses)"
  ],
  "difficulty": "intermediate",
  "level": 2,
  "author": [
   "MN-CON-000084"
  ],
  "author_note": "Ptolemy (c. 100–178), Almagest Book I ch. 10–11, chord table radius 60. Freek Wiedijk No. 95 (Mathlib file header).",
  "date": "2nd century AD (Ptolemy, Almagest I)",
  "publication_reference": [
   "MN-SRC-000166",
   "MN-SRC-000167"
  ],
  "source_url": [
   "https://en.wikipedia.org/wiki/Ptolemy%27s_theorem",
   "https://www.teaching.matf.bg.ac.rs/vol/tm2317.pdf"
  ],
  "formalisation_status": "formalised_and_verified",
  "verification_status": "verified",
  "human_review_status": "unreviewed",
  "status": "PROVED",
  "status_sources": [
   "MN-SRC-000166",
   "MN-SRC-000167"
  ],
  "status_sources_note": "PROVED rests on 2 opened literature sources from distinct parties plus the Mathlib formalisation at fc4f59e (EuclideanGeometry.mul_dist_add_mul_dist_eq_mul_dist_of_cospherical, Mathlib/Geometry/Euclidean/Sphere/Ptolemy.lean:57), replayed 16 Dec 2026 with axioms ['propext', 'Classical.choice', 'Quot.sound']. No human review claimed; evidence depth 5/6, strength 75/100 (no L4). Batch C, Gemini APPROVE corrections 1-4.",
  "prerequisites": [],
  "dependents": [],
  "field": "Geometry",
  "technique_main": "Similar triangles: point K on AC, two AA pairs, add",
  "badges": [
   "human"
  ],
  "badgeLabels": [
   "Human-discovered"
  ],
  "checkTag": "lean",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   },
   {
    "version": 2,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 preflight fixes: dependents/prereq/pathway versions/T16 pins",
    "changes": "Changed field(s): computational_checks"
   }
  ],
  "levels": {
   "0": {
    "objectives": [
     "See what the theorem says",
     "Meet the worked instance"
    ],
    "steps": [
     {
      "title": "Ptolemy's Theorem",
      "body": "Four points on one circle: the diagonals know the sides. On x²+y²=25 with A(5,0), B(3,4), C(−4,3), D(−3,−4), both sides equal 30√10 exactly. Ptolemy used it in Almagest Book I for his chord table.",
      "why": "The claim in plain terms."
     },
     {
      "title": "Worked instance",
      "body": "Circle x²+y²=25 points: both sides 30√10 exact; non-cyclic control strict; asymmetric pairing control 90≠30√10.",
      "why": "Exact numbers, checked."
     }
    ],
    "misconceptions": "That equality holds for any quadrilateral, or the converse is formalised here.",
    "provenance": "authored from plain + main proof (v36 staging)"
   },
   "1": {
    "objectives": [
     "Follow the proof route"
    ],
    "steps": [
     {
      "title": "Point K.",
      "body": "Point K. Choose K on AC with ∠ABK = ∠DBC; inscribed angles give △ABK ∼ △DBC and △KBC ∼ △ABD.",
      "why": "One step of the route."
     },
     {
      "title": "Two products.",
      "body": "Two products. Hence AK × BD = AB × CD and CK × BD = BC × DA.",
      "why": "One step of the route."
     }
    ],
    "misconceptions": "That equality holds for any quadrilateral, or the converse is formalised here.",
    "provenance": "authored from plain + main proof (v36 staging)"
   },
   "2": {
    "objectives": [
     "Run the full argument",
     "State it exactly"
    ],
    "steps": [
     {
      "title": "Point K.",
      "body": "Point K. Choose K on AC with ∠ABK = ∠DBC; inscribed angles give △ABK ∼ △DBC and △KBC ∼ △ABD.",
      "why": "Proof step."
     },
     {
      "title": "Two products.",
      "body": "Two products. Hence AK × BD = AB × CD and CK × BD = BC × DA.",
      "why": "Proof step."
     },
     {
      "title": "Add.",
      "body": "Add. AK + CK = AC, so AC × BD = AB × CD + BC × DA. Mathlib's formal route is cospherical power/similarity. Converse/inequality: literature only.",
      "why": "Proof step."
     },
     {
      "title": "Scope.",
      "body": "For ABCD cyclic in order, AC × BD = AB × CD + BC × DA: product of diagonals equals sum of products of opposite sides. Mathlib encodes this as cospherical {a,b,c,d} plus angle a p c = π and angle b p d = π (diagonals cross at p). Converse and Ptolemy's inequality are classical but NOT in the admitted declaration — literature only.",
      "why": "Proof step."
     }
    ],
    "misconceptions": "That equality holds for any quadrilateral, or the converse is formalised here.",
    "provenance": "main-proof"
   }
  },
  "challenge_log": {
   "log_status": "open",
   "independent_human_reviews": 0,
   "open_critical_challenges": 0,
   "entries": []
  },
  "computational_checks": {
   "status": "pass",
   "summary": "Circle x²+y²=25 points: both sides 30√10 exact; non-cyclic control strict; asymmetric pairing control 90≠30√10.",
   "detail": "Exact surd arithmetic from squared lengths. Controls: non-cyclic quadrilateral, adjacent pairing on asymmetric data. Finite instance test — not a proof.",
   "note": "Exact arithmetic; wrong-variant control included. Finite instance test.",
   "run_sha256": "208fd827d7aee5b04b0b2045c4eb79eb4e7228f802f0129c9fffe2125e228c85",
   "script_sha256": "720fe7b286b9dbc030ccc14f839a742778b4fc21ce8dc96929bdf1ba65ee583f"
  }
 }
]

## Proofs (new six)
[
 {
  "id": "MN-PRF-000093",
  "theorem_id": "MN-THM-000058",
  "title": "Induction, two regimes",
  "route_class": "main",
  "proof": [
   "<strong>a ≥ −1.</strong> Induction on n: the step multiplies by 1 + a ≥ 0, giving (1+a)ⁿ⁺¹ ≥ 1 + (n+1)a + n × a² ≥ 1 + (n+1)a since n × a² ≥ 0 — the extra term is the whole secret.",
   "<strong>−2 ≤ a < −1.</strong> Two-step induction (n → n+2) multiplies by (1+a)² ≥ 0; the extra terms are ≥ 0 exactly because a ≥ −2. This is the Mathlib route in substance.",
   "<strong>Boundary.</strong> n=3, a=−3/2: −7/2 ≤ −1/8. Below −2 it fails: a=−4, n=3 gives −11 > −27, so −2 is sharp as a uniform bound."
  ],
  "mistakes": "Saying a ≥ −1 is needed (−2 suffices for integer n), that it holds for all a, or that fractional powers behave the same way (the inequality reverses for 0 < r < 1).",
  "technique": "Induction; two-step induction below −1",
  "author": [
   "MN-CON-000059"
  ],
  "author_note": "Sluse, Mesolabum (1668), has priority (Hofmann); Jacob Bernoulli, Positiones Arithmeticae de Seriebus Infinitis (Basel, 1689).",
  "date": "1668 (Sluse); 1689 (Bernoulli)",
  "publication_reference": [
   "MN-SRC-000156",
   "MN-SRC-000157"
  ],
  "source_url": [
   "https://courses.maths.ox.ac.uk/pluginfile.php/93461/mod_resource/content/1/AnalysisI_notes_by_Priestley.pdf",
   "https://en.wikipedia.org/wiki/Bernoulli%27s_inequality"
  ],
  "formalisation": "MN-FML-000079",
  "verification_status": "verified",
  "human_review_status": "unreviewed",
  "status": "PROVED",
  "evidence": {
   "established_proof_in_literature": {
    "value": "present",
    "evidence_ref": "MN-SRC-000156",
    "note": "Opened literature sources ['MN-SRC-000156', 'MN-SRC-000157'] state and prove Bernoulli's Inequality; attribution: Sluse, Mesolabum (1668), has priority (Hofmann); Jacob Bernoulli, Positiones Arithmeticae de Seriebus Infinitis (Basel, 1689)."
   },
   "peer_reviewed_publication": {
    "value": "absent",
    "evidence_ref": null,
    "note": "Classical result; verified sources are encyclopedia/university texts, no peer-reviewed journal publication claimed."
   },
   "formal_lean_verification": {
    "value": "present",
    "evidence_ref": "MN-VRF-000080",
    "note": "Mathlib one_add_mul_le_pow (Mathlib/Algebra/Order/Ring/Pow.lean:99) replayed at fc4f59e 16 Dec 2026, exit 0, axioms ['propext', 'Classical.choice', 'Quot.sound'] only. Type-checked against pre-built .olean cache; upstream proofs not recompiled from source."
   },
   "independent_reproduction": {
    "value": "absent",
    "evidence_ref": null,
    "note": "Single route recorded; no independent re-run attestation yet (L4 absent, honestly). A second textbook would be L1, not L4."
   },
   "ai_contribution": {
    "value": "absent",
    "evidence_ref": null,
    "note": "Classical human proof; AI work here is curation/translation, not discovery."
   }
  },
  "ai_contribution": {
   "ai_discovery": {
    "value": "none",
    "agent_id": null,
    "evidence_ref": null,
    "note": "Absent — human discovery."
   },
   "ai_formalisation": {
    "value": "none",
    "agent_id": null,
    "evidence_ref": null,
    "note": "Mathlib formalisation by its community; MATHNET records it."
   },
   "ai_verification": {
    "value": "none",
    "agent_id": null,
    "evidence_ref": null,
    "note": "Replay is recorded as formal verification, not a separate AI verification claim."
   }
  },
  "ancestry_logical": [
   {
    "kind": "concept",
    "ref": "c-induct",
    "title": "Induction",
    "desc": "Both regimes are inductions."
   }
  ],
  "ancestry_historical": [
   {
    "when": "1668",
    "title": "Sluse",
    "desc": "Mesolabum priority."
   },
   {
    "when": "1689",
    "title": "Bernoulli",
    "desc": "Positiones Arithmeticae."
   }
  ],
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-PRF-000094",
  "theorem_id": "MN-THM-000059",
  "title": "Coordinates and regrouping",
  "route_class": "main",
  "proof": [
   "<strong>Coordinates.</strong> A=(0,0), B=(w,0), C=(w,h), D=(0,h), P=(x,y): PA²+PC² = x²+y²+(x−w)²+(y−h)².",
   "<strong>Regroup.</strong> PB²+PD² = (x−w)²+y²+x²+(y−h)² — the same four terms reordered. Each squared distance is Pythagoras (MN-THM-000004); the right angle makes B share coordinates with A and C. Off-plane p adds the same z² to all four terms.",
   "<strong>Boundary.</strong> For a general parallelogram there is a correction term 2⟪b−a, d−a⟫ (Mathlib :69) and an iff characterisation (:92); the admitted declaration is the forward rectangle form."
  ],
  "mistakes": "Requiring P inside, dropping the squares (√13+√17 ≠ 5+√5), or claiming any parallelogram works (34 ≠ 26 in the L5 control).",
  "technique": "Coordinates: four Pythagoras splits, regroup",
  "author": "unknown",
  "author_note": "Classical result (Lardner 1848 lists it among results inferred from Euclid Book II); no discoverer credited; name from the Union Flag figure. Mathlib file is recent (© 2026 Daniel Liao at the pin) — no antiquity claim for the formalisation.",
  "date": "classical; Lardner 1848",
  "publication_reference": [
   "MN-SRC-000158",
   "MN-SRC-000159"
  ],
  "source_url": [
   "https://en.wikipedia.org/wiki/British_flag_theorem",
   "https://brilliant.org/wiki/british-flag-theorem/"
  ],
  "formalisation": "MN-FML-000080",
  "verification_status": "verified",
  "human_review_status": "unreviewed",
  "status": "PROVED",
  "evidence": {
   "established_proof_in_literature": {
    "value": "present",
    "evidence_ref": "MN-SRC-000158",
    "note": "Opened literature sources ['MN-SRC-000158', 'MN-SRC-000159'] state and prove British Flag Theorem; attribution: Classical result (Lardner 1848 lists it among results inferred from Euclid Book II); no discoverer credited; name from the Union Flag figure. Mathlib file is recent (© 2026 Daniel Liao at the pin) — no antiquity claim for the formalisation."
   },
   "peer_reviewed_publication": {
    "value": "absent",
    "evidence_ref": null,
    "note": "Classical result; verified sources are encyclopedia/university texts, no peer-reviewed journal publication claimed."
   },
   "formal_lean_verification": {
    "value": "present",
    "evidence_ref": "MN-VRF-000081",
    "note": "Mathlib EuclideanGeometry.dist_sq_add_dist_sq_eq_dist_sq_add_dist_sq_of_angle_eq_pi_div_two (Mathlib/Geometry/Euclidean/BritishFlag.lean:102) replayed at fc4f59e 16 Dec 2026, exit 0, axioms ['propext', 'Classical.choice', 'Quot.sound'] only. Type-checked against pre-built .olean cache; upstream proofs not recompiled from source."
   },
   "independent_reproduction": {
    "value": "absent",
    "evidence_ref": null,
    "note": "Single route recorded; no independent re-run attestation yet (L4 absent, honestly). A second textbook would be L1, not L4."
   },
   "ai_contribution": {
    "value": "absent",
    "evidence_ref": null,
    "note": "Classical human proof; AI work here is curation/translation, not discovery."
   }
  },
  "ai_contribution": {
   "ai_discovery": {
    "value": "none",
    "agent_id": null,
    "evidence_ref": null,
    "note": "Absent — human discovery."
   },
   "ai_formalisation": {
    "value": "none",
    "agent_id": null,
    "evidence_ref": null,
    "note": "Mathlib formalisation by its community; MATHNET records it."
   },
   "ai_verification": {
    "value": "none",
    "agent_id": null,
    "evidence_ref": null,
    "note": "Replay is recorded as formal verification, not a separate AI verification claim."
   }
  },
  "ancestry_logical": [
   {
    "title": "Pythagorean Theorem",
    "kind": "theorem",
    "desc": "Coordinate route spends Pythagoras four times.",
    "theorem_id": "MN-THM-000004"
   }
  ],
  "ancestry_historical": [
   {
    "when": "1848",
    "title": "Lardner",
    "desc": "Listed among results inferred from Euclid Book II."
   }
  ],
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-PRF-000095",
  "theorem_id": "MN-THM-000060",
  "title": "Areas cancel",
  "route_class": "main",
  "proof": [
   "<strong>Area ratios.</strong> BD/DC = [ABD]/[ACD] = [PBD]/[PCD] (same heights), hence BD/DC = [ABP]/[ACP]; signed areas handle P outside.",
   "<strong>Cycle.</strong> Likewise CE/EA = [BCP]/[BAP] and AF/FB = [CAP]/[CBP].",
   "<strong>Multiply.</strong> Every area cancels and the product is 1. Mathlib's formal route is barycentric/affine-combination weights. Converse: literature, not formalised here."
  ],
  "mistakes": "Reversing the direction (product 1 ⇒ concurrency is the converse, not this declaration), scrambling ratio order (9/25 ≠ 1), or requiring feet on segments rather than lines.",
  "technique": "Areas cancel: BD/DC = [ABP]/[ACP] cyclically",
  "author": [
   "MN-CON-000082"
  ],
  "author_note": "Proved much earlier by Yusuf al-Mu'taman ibn Hud, 11th-century king of Zaragoza (rediscovered 1985); Giovanni Ceva, De lineis rectis (1678). Card history carries ibn Hud priority.",
  "date": "11th century (ibn Hud); 1678 (Ceva)",
  "publication_reference": [
   "MN-SRC-000160",
   "MN-SRC-000161"
  ],
  "source_url": [
   "https://www.cut-the-knot.org/Generalization/ceva.shtml",
   "https://en.wikipedia.org/wiki/Ceva%27s_theorem"
  ],
  "formalisation": "MN-FML-000081",
  "verification_status": "verified",
  "human_review_status": "unreviewed",
  "status": "PROVED",
  "evidence": {
   "established_proof_in_literature": {
    "value": "present",
    "evidence_ref": "MN-SRC-000160",
    "note": "Opened literature sources ['MN-SRC-000160', 'MN-SRC-000161'] state and prove Ceva's Theorem; attribution: Proved much earlier by Yusuf al-Mu'taman ibn Hud, 11th-century king of Zaragoza (rediscovered 1985); Giovanni Ceva, De lineis rectis (1678). Card history carries ibn Hud priority."
   },
   "peer_reviewed_publication": {
    "value": "absent",
    "evidence_ref": null,
    "note": "Classical result; verified sources are encyclopedia/university texts, no peer-reviewed journal publication claimed."
   },
   "formal_lean_verification": {
    "value": "present",
    "evidence_ref": "MN-VRF-000082",
    "note": "Mathlib Affine.Triangle.prod_div_one_sub_eq_one_of_mem_line_point_lineMap (Mathlib/LinearAlgebra/AffineSpace/Ceva.lean:203) replayed at fc4f59e 16 Dec 2026, exit 0, axioms ['propext', 'Classical.choice', 'Quot.sound'] only. Type-checked against pre-built .olean cache; upstream proofs not recompiled from source."
   },
   "independent_reproduction": {
    "value": "absent",
    "evidence_ref": null,
    "note": "Single route recorded; no independent re-run attestation yet (L4 absent, honestly). A second textbook would be L1, not L4."
   },
   "ai_contribution": {
    "value": "absent",
    "evidence_ref": null,
    "note": "Classical human proof; AI work here is curation/translation, not discovery."
   }
  },
  "ai_contribution": {
   "ai_discovery": {
    "value": "none",
    "agent_id": null,
    "evidence_ref": null,
    "note": "Absent — human discovery."
   },
   "ai_formalisation": {
    "value": "none",
    "agent_id": null,
    "evidence_ref": null,
    "note": "Mathlib formalisation by its community; MATHNET records it."
   },
   "ai_verification": {
    "value": "none",
    "agent_id": null,
    "evidence_ref": null,
    "note": "Replay is recorded as formal verification, not a separate AI verification claim."
   }
  },
  "ancestry_logical": [
   {
    "kind": "concept",
    "ref": "c-affine",
    "title": "Affine triangles & cevians",
    "desc": "Statement is affine; area route recorded."
   }
  ],
  "ancestry_historical": [
   {
    "when": "11th century",
    "title": "ibn Hud",
    "desc": "Earliest proof."
   },
   {
    "when": "1678",
    "title": "Ceva",
    "desc": "De lineis rectis."
   }
  ],
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-PRF-000096",
  "theorem_id": "MN-THM-000061",
  "title": "Fermat + pairing + root count",
  "route_class": "main",
  "proof": [
   "<strong>Squares give 1.</strong> a = x² ⇒ a^((p−1)/2) = x^(p−1) = 1 by Fermat's Little Theorem MN-THM-000008.",
   "<strong>Count.</strong> Roots pair x/−x (odd p), so exactly (p−1)/2 non-zero residues are squares; they exhaust the roots of t^((p−1)/2) = 1 by the degree bound over the field ZMod p (not the Fundamental Theorem of Algebra).",
   "<strong>Non-squares give −1.</strong> The power squares to a^(p−1) = 1 (Fermat again) and is not 1, so it is −1. Primitive-root route recorded as alternate."
  ],
  "mistakes": "Applying it modulo composite n (n=9, a=8 fails), including a=0, reading p/2 as a real number, or claiming a −1 case at p=2.",
  "technique": "Fermat plus root-counting over the field ZMod p",
  "author": [
   "MN-CON-000003"
  ],
  "author_note": "Euler, 1748.",
  "date": "1748 (Euler)",
  "publication_reference": [
   "MN-SRC-000162",
   "MN-SRC-000163"
  ],
  "source_url": [
   "https://math-cs.gordon.edu/ntic/ntic2021-7/section-euler-crit.html",
   "https://brilliant.org/wiki/eulers-criterion/"
  ],
  "formalisation": "MN-FML-000082",
  "verification_status": "verified",
  "human_review_status": "unreviewed",
  "status": "PROVED",
  "evidence": {
   "established_proof_in_literature": {
    "value": "present",
    "evidence_ref": "MN-SRC-000162",
    "note": "Opened literature sources ['MN-SRC-000162', 'MN-SRC-000163'] state and prove Euler's Criterion; attribution: Euler, 1748."
   },
   "peer_reviewed_publication": {
    "value": "absent",
    "evidence_ref": null,
    "note": "Classical result; verified sources are encyclopedia/university texts, no peer-reviewed journal publication claimed."
   },
   "formal_lean_verification": {
    "value": "present",
    "evidence_ref": "MN-VRF-000083",
    "note": "Mathlib ZMod.euler_criterion (Mathlib/NumberTheory/LegendreSymbol/Basic.lean:62) replayed at fc4f59e 16 Dec 2026, exit 0, axioms ['propext', 'Classical.choice', 'Quot.sound'] only. Type-checked against pre-built .olean cache; upstream proofs not recompiled from source."
   },
   "independent_reproduction": {
    "value": "absent",
    "evidence_ref": null,
    "note": "Single route recorded; no independent re-run attestation yet (L4 absent, honestly). A second textbook would be L1, not L4."
   },
   "ai_contribution": {
    "value": "absent",
    "evidence_ref": null,
    "note": "Classical human proof; AI work here is curation/translation, not discovery."
   }
  },
  "ai_contribution": {
   "ai_discovery": {
    "value": "none",
    "agent_id": null,
    "evidence_ref": null,
    "note": "Absent — human discovery."
   },
   "ai_formalisation": {
    "value": "none",
    "agent_id": null,
    "evidence_ref": null,
    "note": "Mathlib formalisation by its community; MATHNET records it."
   },
   "ai_verification": {
    "value": "none",
    "agent_id": null,
    "evidence_ref": null,
    "note": "Replay is recorded as formal verification, not a separate AI verification claim."
   }
  },
  "ancestry_logical": [
   {
    "title": "Fermat's Little Theorem",
    "kind": "theorem",
    "desc": "Presented proof spends Fermat twice.",
    "theorem_id": "MN-THM-000008"
   }
  ],
  "ancestry_historical": [
   {
    "when": "1748",
    "title": "Euler",
    "desc": "Criterion discovered."
   }
  ],
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-PRF-000097",
  "theorem_id": "MN-THM-000062",
  "title": "Cosine-law collapse",
  "route_class": "main",
  "proof": [
   "<strong>Area via sine.</strong> Area = ½ × a × c × sin γ for the included angle γ (letters aligned to the card's convention).",
   "<strong>Cosine law.</strong> The cosine law trades cos γ for the opposite side; sin²γ + cos²γ = 1 eliminates the angle.",
   "<strong>Collapse.</strong> Algebra collapses 16 × Area² to (a+b+c)(−a+b+c)(a−b+c)(a+b−c) = 16 × s(s−a)(s−b)(s−c). Alternate recorded route: Pythagoras altitude split — the Pythagoras edge is scoped to that route only."
  ],
  "mistakes": "Taking s as the perimeter (√6048 ≠ 6 on 3-4-5), requiring a right angle, or giving impossible sides a real area (1-1-10 product −600).",
  "technique": "½ac sin γ plus cosine law collapse; alternate Pythagoras altitude route",
  "author": [
   "MN-CON-000083",
   "MN-CON-000020"
  ],
  "author_note": "Credited to Heron (fl. 60 AD), proof in Metrica, probably known earlier (Archimedes per Heath/al-Biruni tradition); Qin Jiushao independent equivalent 1247. Never 'Heron invented it from nothing'. Mathlib file recent (© 2026 Weiyi Wang, Matt Kempster at the pin).",
  "date": "c. 60 AD (Heron); 1247 (Qin Jiushao)",
  "publication_reference": [
   "MN-SRC-000164",
   "MN-SRC-000165"
  ],
  "source_url": [
   "https://en.wikipedia.org/wiki/Heron%27s_formula",
   "https://www.themathdoctors.org/area-of-a-triangle-herons-formula-i/"
  ],
  "formalisation": "MN-FML-000083",
  "verification_status": "verified",
  "human_review_status": "unreviewed",
  "status": "PROVED",
  "evidence": {
   "established_proof_in_literature": {
    "value": "present",
    "evidence_ref": "MN-SRC-000164",
    "note": "Opened literature sources ['MN-SRC-000164', 'MN-SRC-000165'] state and prove Heron's Formula; attribution: Credited to Heron (fl. 60 AD), proof in Metrica, probably known earlier (Archimedes per Heath/al-Biruni tradition); Qin Jiushao independent equivalent 1247. Never 'Heron invented it from nothing'. Mathlib file recent (© 2026 Weiyi Wang, Matt Kempster at the pin)."
   },
   "peer_reviewed_publication": {
    "value": "absent",
    "evidence_ref": null,
    "note": "Classical result; verified sources are encyclopedia/university texts, no peer-reviewed journal publication claimed."
   },
   "formal_lean_verification": {
    "value": "present",
    "evidence_ref": "MN-VRF-000084",
    "note": "Mathlib Affine.Triangle.volume_eq_sqrt_mul_sub_mul_sub_mul_sub (Mathlib/Geometry/Euclidean/Volume/Triangle.lean:76) replayed at fc4f59e 16 Dec 2026, exit 0, axioms ['propext', 'Classical.choice', 'Quot.sound'] only. Type-checked against pre-built .olean cache; upstream proofs not recompiled from source."
   },
   "independent_reproduction": {
    "value": "absent",
    "evidence_ref": null,
    "note": "Single route recorded; no independent re-run attestation yet (L4 absent, honestly). A second textbook would be L1, not L4."
   },
   "ai_contribution": {
    "value": "absent",
    "evidence_ref": null,
    "note": "Classical human proof; AI work here is curation/translation, not discovery."
   }
  },
  "ai_contribution": {
   "ai_discovery": {
    "value": "none",
    "agent_id": null,
    "evidence_ref": null,
    "note": "Absent — human discovery."
   },
   "ai_formalisation": {
    "value": "none",
    "agent_id": null,
    "evidence_ref": null,
    "note": "Mathlib formalisation by its community; MATHNET records it."
   },
   "ai_verification": {
    "value": "none",
    "agent_id": null,
    "evidence_ref": null,
    "note": "Replay is recorded as formal verification, not a separate AI verification claim."
   }
  },
  "ancestry_logical": [
   {
    "title": "Pythagorean Theorem",
    "kind": "theorem",
    "desc": "Alternate altitude-split route only.",
    "theorem_id": "MN-THM-000004"
   }
  ],
  "ancestry_historical": [
   {
    "when": "c. 60 AD",
    "title": "Heron",
    "desc": "Metrica."
   },
   {
    "when": "1247",
    "title": "Qin Jiushao",
    "desc": "Independent equivalent form."
   }
  ],
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-PRF-000098",
  "theorem_id": "MN-THM-000063",
  "title": "Similar triangles",
  "route_class": "main",
  "proof": [
   "<strong>Point K.</strong> Choose K on AC with ∠ABK = ∠DBC; inscribed angles give △ABK ∼ △DBC and △KBC ∼ △ABD.",
   "<strong>Two products.</strong> Hence AK × BD = AB × CD and CK × BD = BC × DA.",
   "<strong>Add.</strong> AK + CK = AC, so AC × BD = AB × CD + BC × DA. Mathlib's formal route is cospherical power/similarity. Converse/inequality: literature only."
  ],
  "mistakes": "Applying equality to any quadrilateral (strict inequality off the circle), pairing adjacent sides, or claiming the converse is Lean-checked here.",
  "technique": "Similar triangles: point K on AC, two AA pairs, add",
  "author": [
   "MN-CON-000084"
  ],
  "author_note": "Ptolemy (c. 100–178), Almagest Book I ch. 10–11, chord table radius 60. Freek Wiedijk No. 95 (Mathlib file header).",
  "date": "2nd century AD (Ptolemy, Almagest I)",
  "publication_reference": [
   "MN-SRC-000166",
   "MN-SRC-000167"
  ],
  "source_url": [
   "https://en.wikipedia.org/wiki/Ptolemy%27s_theorem",
   "https://www.teaching.matf.bg.ac.rs/vol/tm2317.pdf"
  ],
  "formalisation": "MN-FML-000084",
  "verification_status": "verified",
  "human_review_status": "unreviewed",
  "status": "PROVED",
  "evidence": {
   "established_proof_in_literature": {
    "value": "present",
    "evidence_ref": "MN-SRC-000166",
    "note": "Opened literature sources ['MN-SRC-000166', 'MN-SRC-000167'] state and prove Ptolemy's Theorem; attribution: Ptolemy (c. 100–178), Almagest Book I ch. 10–11, chord table radius 60. Freek Wiedijk No. 95 (Mathlib file header)."
   },
   "peer_reviewed_publication": {
    "value": "absent",
    "evidence_ref": null,
    "note": "Classical result; verified sources are encyclopedia/university texts, no peer-reviewed journal publication claimed."
   },
   "formal_lean_verification": {
    "value": "present",
    "evidence_ref": "MN-VRF-000085",
    "note": "Mathlib EuclideanGeometry.mul_dist_add_mul_dist_eq_mul_dist_of_cospherical (Mathlib/Geometry/Euclidean/Sphere/Ptolemy.lean:57) replayed at fc4f59e 16 Dec 2026, exit 0, axioms ['propext', 'Classical.choice', 'Quot.sound'] only. Type-checked against pre-built .olean cache; upstream proofs not recompiled from source."
   },
   "independent_reproduction": {
    "value": "absent",
    "evidence_ref": null,
    "note": "Single route recorded; no independent re-run attestation yet (L4 absent, honestly). A second textbook would be L1, not L4."
   },
   "ai_contribution": {
    "value": "absent",
    "evidence_ref": null,
    "note": "Classical human proof; AI work here is curation/translation, not discovery."
   }
  },
  "ai_contribution": {
   "ai_discovery": {
    "value": "none",
    "agent_id": null,
    "evidence_ref": null,
    "note": "Absent — human discovery."
   },
   "ai_formalisation": {
    "value": "none",
    "agent_id": null,
    "evidence_ref": null,
    "note": "Mathlib formalisation by its community; MATHNET records it."
   },
   "ai_verification": {
    "value": "none",
    "agent_id": null,
    "evidence_ref": null,
    "note": "Replay is recorded as formal verification, not a separate AI verification claim."
   }
  },
  "ancestry_logical": [
   {
    "kind": "concept",
    "ref": "c-circle",
    "title": "Circles & cyclic quadrilaterals",
    "desc": "Cospherical/cyclic hypothesis."
   }
  ],
  "ancestry_historical": [
   {
    "when": "2nd century AD",
    "title": "Ptolemy",
    "desc": "Almagest I.10–11 chord table."
   }
  ],
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   }
  ]
 }
]

## Formal proofs (new six)
[
 {
  "id": "MN-FML-000079",
  "proof_id": "MN-PRF-000093",
  "lean_source": "example {R : Type*} [Ring R] [LinearOrder R] [IsStrictOrderedRing R]\n    {a : R} (H : -2 ≤ a) (n : ℕ) : 1 + n * a ≤ (1 + a) ^ n :=\n  one_add_mul_le_pow H n",
  "mathlib_declaration": "one_add_mul_le_pow",
  "mathlib_file": "Mathlib/Algebra/Order/Ring/Pow.lean",
  "mathlib_line": 99,
  "mathlib_line_note": "Exact statement transcribed from pinned checkout fc4f59e (Mathlib/Algebra/Order/Ring/Pow.lean:99, incl. section variables/Fact instances). Import Mathlib.Algebra.Order.Ring.Pow. Axioms observed ['propext', 'Classical.choice', 'Quot.sound'].",
  "lean_version": "4.36.0",
  "mathlib_version": "v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)",
  "dependencies": [
   "Mathlib v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)"
  ],
  "verification_logs": [
   "MN-VRF-000080"
  ],
  "verification_status": "verified",
  "axioms_used": [
   "propext",
   "Classical.choice",
   "Quot.sound"
  ],
  "author": [
   "MN-AGT-000001"
  ],
  "author_note": "Application of the named Mathlib declaration — translation of an existing result, not a discovery. Replay 16 Dec 2026 against pinned cache (Batch C; VerifyClassics pipeline run at S5).",
  "date": "2026-12-17",
  "status": "FORMALLY VERIFIED",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-FML-000080",
  "proof_id": "MN-PRF-000094",
  "lean_source": "example {V P : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]\n    [MetricSpace P] [NormedAddTorsor V P] {a b c d : P}\n    (h : midpoint ℝ a c = midpoint ℝ b d)\n    (ha : EuclideanGeometry.angle b a d = Real.pi / 2) (p : P) :\n    dist p a ^ 2 + dist p c ^ 2 = dist p b ^ 2 + dist p d ^ 2 :=\n  EuclideanGeometry.dist_sq_add_dist_sq_eq_dist_sq_add_dist_sq_of_angle_eq_pi_div_two h ha p",
  "mathlib_declaration": "EuclideanGeometry.dist_sq_add_dist_sq_eq_dist_sq_add_dist_sq_of_angle_eq_pi_div_two",
  "mathlib_file": "Mathlib/Geometry/Euclidean/BritishFlag.lean",
  "mathlib_line": 102,
  "mathlib_line_note": "Exact statement transcribed from pinned checkout fc4f59e (Mathlib/Geometry/Euclidean/BritishFlag.lean:102, incl. section variables/Fact instances). Import Mathlib.Geometry.Euclidean.BritishFlag. Axioms observed ['propext', 'Classical.choice', 'Quot.sound'].",
  "lean_version": "4.36.0",
  "mathlib_version": "v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)",
  "dependencies": [
   "Mathlib v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)"
  ],
  "verification_logs": [
   "MN-VRF-000081"
  ],
  "verification_status": "verified",
  "axioms_used": [
   "propext",
   "Classical.choice",
   "Quot.sound"
  ],
  "author": [
   "MN-AGT-000001"
  ],
  "author_note": "Application of the named Mathlib declaration — translation of an existing result, not a discovery. Replay 16 Dec 2026 against pinned cache (Batch C; VerifyClassics pipeline run at S5).",
  "date": "2026-12-17",
  "status": "FORMALLY VERIFIED",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-FML-000081",
  "proof_id": "MN-PRF-000095",
  "lean_source": "example {k V P : Type*} [Field k] [AddCommGroup V] [Module k V]\n    [AddTorsor V P] {t : Affine.Triangle k P} {r : Fin 3 → k}\n    (hr0 : ∀ i, r i ≠ 0) {p' : P}\n    (hp' : ∀ i : Fin 3, p' ∈ line[k, t.points i,\n      AffineMap.lineMap (t.points (i+1)) (t.points (i+2)) (r i)]) :\n    ∏ i, r i / (1 - r i) = 1 :=\n  Affine.Triangle.prod_div_one_sub_eq_one_of_mem_line_point_lineMap hr0 hp'",
  "mathlib_declaration": "Affine.Triangle.prod_div_one_sub_eq_one_of_mem_line_point_lineMap",
  "mathlib_file": "Mathlib/LinearAlgebra/AffineSpace/Ceva.lean",
  "mathlib_line": 203,
  "mathlib_line_note": "Exact statement transcribed from pinned checkout fc4f59e (Mathlib/LinearAlgebra/AffineSpace/Ceva.lean:203, incl. section variables/Fact instances). Import Mathlib.LinearAlgebra.AffineSpace.Ceva. Axioms observed ['propext', 'Classical.choice', 'Quot.sound'].",
  "lean_version": "4.36.0",
  "mathlib_version": "v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)",
  "dependencies": [
   "Mathlib v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)"
  ],
  "verification_logs": [
   "MN-VRF-000082"
  ],
  "verification_status": "verified",
  "axioms_used": [
   "propext",
   "Classical.choice",
   "Quot.sound"
  ],
  "author": [
   "MN-AGT-000001"
  ],
  "author_note": "Application of the named Mathlib declaration — translation of an existing result, not a discovery. Replay 16 Dec 2026 against pinned cache (Batch C; VerifyClassics pipeline run at S5).",
  "date": "2026-12-17",
  "status": "FORMALLY VERIFIED",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-FML-000082",
  "proof_id": "MN-PRF-000096",
  "lean_source": "example {p : ℕ} [Fact p.Prime] {a : ZMod p} (ha : a ≠ 0) :\n    IsSquare a ↔ a ^ (p / 2) = 1 :=\n  ZMod.euler_criterion p ha",
  "mathlib_declaration": "ZMod.euler_criterion",
  "mathlib_file": "Mathlib/NumberTheory/LegendreSymbol/Basic.lean",
  "mathlib_line": 62,
  "mathlib_line_note": "Exact statement transcribed from pinned checkout fc4f59e (Mathlib/NumberTheory/LegendreSymbol/Basic.lean:62, incl. section variables/Fact instances). Import Mathlib.NumberTheory.LegendreSymbol.Basic. Axioms observed ['propext', 'Classical.choice', 'Quot.sound'].",
  "lean_version": "4.36.0",
  "mathlib_version": "v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)",
  "dependencies": [
   "Mathlib v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)"
  ],
  "verification_logs": [
   "MN-VRF-000083"
  ],
  "verification_status": "verified",
  "axioms_used": [
   "propext",
   "Classical.choice",
   "Quot.sound"
  ],
  "author": [
   "MN-AGT-000001"
  ],
  "author_note": "Application of the named Mathlib declaration — translation of an existing result, not a discovery. Replay 16 Dec 2026 against pinned cache (Batch C; VerifyClassics pipeline run at S5).",
  "date": "2026-12-17",
  "status": "FORMALLY VERIFIED",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-FML-000083",
  "proof_id": "MN-PRF-000097",
  "lean_source": "example {V P : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]\n    [MetricSpace P] [NormedAddTorsor V P] (t : Affine.Triangle ℝ P)\n    {i₁ i₂ i₃ : Fin 3} (h₁₂ : i₁ ≠ i₂) (h₁₃ : i₁ ≠ i₃) (h₂₃ : i₂ ≠ i₃) :\n    letI a := dist (t.points i₁) (t.points i₂)\n    letI b := dist (t.points i₁) (t.points i₃)\n    letI c := dist (t.points i₂) (t.points i₃)\n    letI s := (a + b + c) / 2\n    t.volume = √(s * (s - a) * (s - b) * (s - c)) :=\n  Affine.Triangle.volume_eq_sqrt_mul_sub_mul_sub_mul_sub t h₁₂ h₁₃ h₂₃",
  "mathlib_declaration": "Affine.Triangle.volume_eq_sqrt_mul_sub_mul_sub_mul_sub",
  "mathlib_file": "Mathlib/Geometry/Euclidean/Volume/Triangle.lean",
  "mathlib_line": 76,
  "mathlib_line_note": "Exact statement transcribed from pinned checkout fc4f59e (Mathlib/Geometry/Euclidean/Volume/Triangle.lean:76, incl. section variables/Fact instances). Import Mathlib.Geometry.Euclidean.Volume.Triangle. Axioms observed ['propext', 'Classical.choice', 'Quot.sound'].",
  "lean_version": "4.36.0",
  "mathlib_version": "v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)",
  "dependencies": [
   "Mathlib v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)"
  ],
  "verification_logs": [
   "MN-VRF-000084"
  ],
  "verification_status": "verified",
  "axioms_used": [
   "propext",
   "Classical.choice",
   "Quot.sound"
  ],
  "author": [
   "MN-AGT-000001"
  ],
  "author_note": "Application of the named Mathlib declaration — translation of an existing result, not a discovery. Replay 16 Dec 2026 against pinned cache (Batch C; VerifyClassics pipeline run at S5).",
  "date": "2026-12-17",
  "status": "FORMALLY VERIFIED",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-FML-000084",
  "proof_id": "MN-PRF-000098",
  "lean_source": "example {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]\n    {P : Type*} [MetricSpace P] [NormedAddTorsor V P] {a b c d p : P}\n    (h : EuclideanGeometry.Cospherical ({a, b, c, d} : Set P))\n    (hapc : EuclideanGeometry.angle a p c = Real.pi)\n    (hbpd : EuclideanGeometry.angle b p d = Real.pi) :\n    dist a b * dist c d + dist b c * dist d a = dist a c * dist b d :=\n  EuclideanGeometry.mul_dist_add_mul_dist_eq_mul_dist_of_cospherical h hapc hbpd",
  "mathlib_declaration": "EuclideanGeometry.mul_dist_add_mul_dist_eq_mul_dist_of_cospherical",
  "mathlib_file": "Mathlib/Geometry/Euclidean/Sphere/Ptolemy.lean",
  "mathlib_line": 57,
  "mathlib_line_note": "Exact statement transcribed from pinned checkout fc4f59e (Mathlib/Geometry/Euclidean/Sphere/Ptolemy.lean:57, incl. section variables/Fact instances). Import Mathlib.Geometry.Euclidean.Sphere.Ptolemy. Axioms observed ['propext', 'Classical.choice', 'Quot.sound'].",
  "lean_version": "4.36.0",
  "mathlib_version": "v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)",
  "dependencies": [
   "Mathlib v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)"
  ],
  "verification_logs": [
   "MN-VRF-000085"
  ],
  "verification_status": "verified",
  "axioms_used": [
   "propext",
   "Classical.choice",
   "Quot.sound"
  ],
  "author": [
   "MN-AGT-000001"
  ],
  "author_note": "Application of the named Mathlib declaration — translation of an existing result, not a discovery. Replay 16 Dec 2026 against pinned cache (Batch C; VerifyClassics pipeline run at S5).",
  "date": "2026-12-17",
  "status": "FORMALLY VERIFIED",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   }
  ]
 }
]

## Verification runs (new six)
[
 {
  "id": "MN-VRF-000080",
  "formal_proof_id": "MN-FML-000079",
  "formal_proof_version": 1,
  "environment": {
   "lean_toolchain": "4.36.0",
   "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
   "manifest": "VerifyClassics.lean Batch C snippet (6 imports/examples/#print axioms)",
   "worker": "local MATHNET replay, Muse AI subagent (Banzai)"
  },
  "build_result": "success",
  "axioms": [
   "propext",
   "Classical.choice",
   "Quot.sound"
  ],
  "assumptions": [],
  "log": "Batch C Lean replay 16 Dec 2026: one_add_mul_le_pow type-checked at exact transcribed statement, exit 0, axioms ['propext', 'Classical.choice', 'Quot.sound'] only, against Mathlib v4.36.0 pre-built .olean cache at fc4f59e; upstream proofs not recompiled from source. Batch C: RSI-91 probe + pack re-verification. Pipeline VerifyClassics snippet run still owed at single-writer apply.",
  "log_hash": "4eb10fac0580601618c9248026175245b5cdedfba383fbf1e1bc6f6c4664a13d",
  "timestamp": "2026-12-16T16:30:00+00:00",
  "worker_id": "muse-subagent-banzai",
  "duration_seconds": 10,
  "status": "FORMALLY VERIFIED",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-VRF-000081",
  "formal_proof_id": "MN-FML-000080",
  "formal_proof_version": 1,
  "environment": {
   "lean_toolchain": "4.36.0",
   "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
   "manifest": "VerifyClassics.lean Batch C snippet (6 imports/examples/#print axioms)",
   "worker": "local MATHNET replay, Muse AI subagent (Banzai)"
  },
  "build_result": "success",
  "axioms": [
   "propext",
   "Classical.choice",
   "Quot.sound"
  ],
  "assumptions": [],
  "log": "Batch C Lean replay 16 Dec 2026: EuclideanGeometry.dist_sq_add_dist_sq_eq_dist_sq_add_dist_sq_of_angle_eq_pi_div_two type-checked at exact transcribed statement, exit 0, axioms ['propext', 'Classical.choice', 'Quot.sound'] only, against Mathlib v4.36.0 pre-built .olean cache at fc4f59e; upstream proofs not recompiled from source. Batch C: RSI-91 probe + pack re-verification. Pipeline VerifyClassics snippet run still owed at single-writer apply.",
  "log_hash": "9a6896796ccc9daf4f98056471831ac6ba68e9db04ebf0afd11135aa2792485c",
  "timestamp": "2026-12-16T16:30:00+00:00",
  "worker_id": "muse-subagent-banzai",
  "duration_seconds": 10,
  "status": "FORMALLY VERIFIED",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-VRF-000082",
  "formal_proof_id": "MN-FML-000081",
  "formal_proof_version": 1,
  "environment": {
   "lean_toolchain": "4.36.0",
   "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
   "manifest": "VerifyClassics.lean Batch C snippet (6 imports/examples/#print axioms)",
   "worker": "local MATHNET replay, Muse AI subagent (Banzai)"
  },
  "build_result": "success",
  "axioms": [
   "propext",
   "Classical.choice",
   "Quot.sound"
  ],
  "assumptions": [],
  "log": "Batch C Lean replay 16 Dec 2026: Affine.Triangle.prod_div_one_sub_eq_one_of_mem_line_point_lineMap type-checked at exact transcribed statement, exit 0, axioms ['propext', 'Classical.choice', 'Quot.sound'] only, against Mathlib v4.36.0 pre-built .olean cache at fc4f59e; upstream proofs not recompiled from source. Batch C: RSI-91 probe + pack re-verification. Pipeline VerifyClassics snippet run still owed at single-writer apply.",
  "log_hash": "669d7cfb566d22097ab4718f589c52481ba82747981cee95d66bf37a7ec02516",
  "timestamp": "2026-12-16T16:30:00+00:00",
  "worker_id": "muse-subagent-banzai",
  "duration_seconds": 10,
  "status": "FORMALLY VERIFIED",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-VRF-000083",
  "formal_proof_id": "MN-FML-000082",
  "formal_proof_version": 1,
  "environment": {
   "lean_toolchain": "4.36.0",
   "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
   "manifest": "VerifyClassics.lean Batch C snippet (6 imports/examples/#print axioms)",
   "worker": "local MATHNET replay, Muse AI subagent (Banzai)"
  },
  "build_result": "success",
  "axioms": [
   "propext",
   "Classical.choice",
   "Quot.sound"
  ],
  "assumptions": [],
  "log": "Batch C Lean replay 16 Dec 2026: ZMod.euler_criterion type-checked at exact transcribed statement, exit 0, axioms ['propext', 'Classical.choice', 'Quot.sound'] only, against Mathlib v4.36.0 pre-built .olean cache at fc4f59e; upstream proofs not recompiled from source. Batch C: RSI-91 probe + pack re-verification. Pipeline VerifyClassics snippet run still owed at single-writer apply.",
  "log_hash": "7bf7301ca68308fccf9d7e599fe84e6b7eb2c3ff5ce58ddd002901926822c737",
  "timestamp": "2026-12-16T16:30:00+00:00",
  "worker_id": "muse-subagent-banzai",
  "duration_seconds": 10,
  "status": "FORMALLY VERIFIED",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-VRF-000084",
  "formal_proof_id": "MN-FML-000083",
  "formal_proof_version": 1,
  "environment": {
   "lean_toolchain": "4.36.0",
   "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
   "manifest": "VerifyClassics.lean Batch C snippet (6 imports/examples/#print axioms)",
   "worker": "local MATHNET replay, Muse AI subagent (Banzai)"
  },
  "build_result": "success",
  "axioms": [
   "propext",
   "Classical.choice",
   "Quot.sound"
  ],
  "assumptions": [],
  "log": "Batch C Lean replay 16 Dec 2026: Affine.Triangle.volume_eq_sqrt_mul_sub_mul_sub_mul_sub type-checked at exact transcribed statement, exit 0, axioms ['propext', 'Classical.choice', 'Quot.sound'] only, against Mathlib v4.36.0 pre-built .olean cache at fc4f59e; upstream proofs not recompiled from source. Batch C: RSI-91 probe + pack re-verification. Pipeline VerifyClassics snippet run still owed at single-writer apply.",
  "log_hash": "5b6894c7b1cfb9e19c80599bd7a37e629ae2b60e98ee9d20f1319327acc66bed",
  "timestamp": "2026-12-16T16:30:00+00:00",
  "worker_id": "muse-subagent-banzai",
  "duration_seconds": 10,
  "status": "FORMALLY VERIFIED",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-VRF-000085",
  "formal_proof_id": "MN-FML-000084",
  "formal_proof_version": 1,
  "environment": {
   "lean_toolchain": "4.36.0",
   "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
   "manifest": "VerifyClassics.lean Batch C snippet (6 imports/examples/#print axioms)",
   "worker": "local MATHNET replay, Muse AI subagent (Banzai)"
  },
  "build_result": "success",
  "axioms": [
   "propext",
   "Classical.choice",
   "Quot.sound"
  ],
  "assumptions": [],
  "log": "Batch C Lean replay 16 Dec 2026: EuclideanGeometry.mul_dist_add_mul_dist_eq_mul_dist_of_cospherical type-checked at exact transcribed statement, exit 0, axioms ['propext', 'Classical.choice', 'Quot.sound'] only, against Mathlib v4.36.0 pre-built .olean cache at fc4f59e; upstream proofs not recompiled from source. Batch C: RSI-91 probe + pack re-verification. Pipeline VerifyClassics snippet run still owed at single-writer apply.",
  "log_hash": "fcdec9c38590a672a1f9d80ca2e46b99012aa63395ad3097655854e551961036",
  "timestamp": "2026-12-16T16:30:00+00:00",
  "worker_id": "muse-subagent-banzai",
  "duration_seconds": 10,
  "status": "FORMALLY VERIFIED",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   }
  ]
 }
]

## Sources (12 new)
[
 {
  "id": "MN-SRC-000156",
  "type": "other",
  "title": "Bernoulli's Inequality §2.4",
  "authors": [
   "unknown"
  ],
  "publication_reference": "Oxford Analysis I (Priestley) — Bernoulli's Inequality: statement/proof/attribution opened and quote-checked 16 Dec 2026 (v36 packs). x > −1 form with induction proof and n·x² extra term.",
  "source_url": "https://courses.maths.ox.ac.uk/pluginfile.php/93461/mod_resource/content/1/AnalysisI_notes_by_Priestley.pdf",
  "second_url": "https://leansearch.net/doc/one_add_mul_le_pow.html",
  "date": "unknown",
  "peer_reviewed": "no",
  "source_party": "Oxford Analysis I (Priestley)",
  "verified_live": "2026-12-16 (opened and quote-checked in v36 pack leg)",
  "supports_theorems": [
   "MN-THM-000058"
  ],
  "source_type": "web",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   }
  ],
  "note": "Deep URL (exact page/section), not a homepage. Mathlib docs second_url is a labelled mirror, not official docs; formal authority is the pinned fc4f59e replay."
 },
 {
  "id": "MN-SRC-000157",
  "type": "other",
  "title": "Bernoulli's inequality",
  "authors": [
   "unknown"
  ],
  "publication_reference": "Wikipedia — Bernoulli's Inequality: statement/proof/attribution opened and quote-checked 16 Dec 2026 (v36 packs). Case 2 is exactly x ≥ −2 with two-step induction; Sluse/Bernoulli history.",
  "source_url": "https://en.wikipedia.org/wiki/Bernoulli%27s_inequality",
  "second_url": "https://leansearch.net/doc/one_add_mul_le_pow.html",
  "date": "unknown",
  "peer_reviewed": "no",
  "source_party": "Wikipedia",
  "verified_live": "2026-12-16 (opened and quote-checked in v36 pack leg)",
  "supports_theorems": [
   "MN-THM-000058"
  ],
  "source_type": "web",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   }
  ],
  "note": "Deep URL (exact page/section), not a homepage. Mathlib docs second_url is a labelled mirror, not official docs; formal authority is the pinned fc4f59e replay."
 },
 {
  "id": "MN-SRC-000158",
  "type": "other",
  "title": "British flag theorem",
  "authors": [
   "unknown"
  ],
  "publication_reference": "Wikipedia — British Flag Theorem: statement/proof/attribution opened and quote-checked 16 Dec 2026 (v36 packs). Statement, outside/space generality, parallelogram difference, Pythagoras corner case, naming and refs.",
  "source_url": "https://en.wikipedia.org/wiki/British_flag_theorem",
  "second_url": "https://leansearch.net/doc/EuclideanGeometry.dist_sq_add_dist_sq_eq_dist_sq_add_dist_sq_of_angle_eq_pi_div_two.html",
  "date": "unknown",
  "peer_reviewed": "no",
  "source_party": "Wikipedia",
  "verified_live": "2026-12-16 (opened and quote-checked in v36 pack leg)",
  "supports_theorems": [
   "MN-THM-000059"
  ],
  "source_type": "web",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   }
  ],
  "note": "Deep URL (exact page/section), not a homepage. Mathlib docs second_url is a labelled mirror, not official docs; formal authority is the pinned fc4f59e replay."
 },
 {
  "id": "MN-SRC-000159",
  "type": "other",
  "title": "British Flag Theorem",
  "authors": [
   "unknown"
  ],
  "publication_reference": "Brilliant — British Flag Theorem: statement/proof/attribution opened and quote-checked 16 Dec 2026 (v36 packs). Projection proof in full with worked example.",
  "source_url": "https://brilliant.org/wiki/british-flag-theorem/",
  "second_url": "https://leansearch.net/doc/EuclideanGeometry.dist_sq_add_dist_sq_eq_dist_sq_add_dist_sq_of_angle_eq_pi_div_two.html",
  "date": "unknown",
  "peer_reviewed": "no",
  "source_party": "Brilliant",
  "verified_live": "2026-12-16 (opened and quote-checked in v36 pack leg)",
  "supports_theorems": [
   "MN-THM-000059"
  ],
  "source_type": "web",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   }
  ],
  "note": "Deep URL (exact page/section), not a homepage. Mathlib docs second_url is a labelled mirror, not official docs; formal authority is the pinned fc4f59e replay."
 },
 {
  "id": "MN-SRC-000160",
  "type": "other",
  "title": "Ceva's Theorem",
  "authors": [
   "unknown"
  ],
  "publication_reference": "cut-the-knot — Ceva's Theorem: statement/proof/attribution opened and quote-checked 16 Dec 2026 (v36 packs). Iff statement, similar-triangle and area proofs, corollaries. Fence: barycenter section misprints CE/EA = wA/wA for wA/wC — not cited.",
  "source_url": "https://www.cut-the-knot.org/Generalization/ceva.shtml",
  "second_url": "https://leansearch.net/doc/Affine.Triangle.prod_div_one_sub_eq_one_of_mem_line_point_lineMap.html",
  "date": "unknown",
  "peer_reviewed": "no",
  "source_party": "cut-the-knot",
  "verified_live": "2026-12-16 (opened and quote-checked in v36 pack leg)",
  "supports_theorems": [
   "MN-THM-000060"
  ],
  "source_type": "web",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   }
  ],
  "note": "Deep URL (exact page/section), not a homepage. Mathlib docs second_url is a labelled mirror, not official docs; formal authority is the pinned fc4f59e replay."
 },
 {
  "id": "MN-SRC-000161",
  "type": "other",
  "title": "Ceva's theorem",
  "authors": [
   "unknown"
  ],
  "publication_reference": "Wikipedia — Ceva's Theorem: statement/proof/attribution opened and quote-checked 16 Dec 2026 (v36 packs). Signed-length statement, affine nature, adapted converse, ibn Hud/Ceva history.",
  "source_url": "https://en.wikipedia.org/wiki/Ceva%27s_theorem",
  "second_url": "https://leansearch.net/doc/Affine.Triangle.prod_div_one_sub_eq_one_of_mem_line_point_lineMap.html",
  "date": "unknown",
  "peer_reviewed": "no",
  "source_party": "Wikipedia",
  "verified_live": "2026-12-16 (opened and quote-checked in v36 pack leg)",
  "supports_theorems": [
   "MN-THM-000060"
  ],
  "source_type": "web",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   }
  ],
  "note": "Deep URL (exact page/section), not a homepage. Mathlib docs second_url is a labelled mirror, not official docs; formal authority is the pinned fc4f59e replay."
 },
 {
  "id": "MN-SRC-000162",
  "type": "other",
  "title": "§16.5 Euler's Criterion",
  "authors": [
   "unknown"
  ],
  "publication_reference": "Number Theory: In Context (Gordon) — Euler's Criterion: statement/proof/attribution opened and quote-checked 16 Dec 2026 (v36 packs). Theorem 16.5.2, primitive-root proof spending Fermat, p=17 examples.",
  "source_url": "https://math-cs.gordon.edu/ntic/ntic2021-7/section-euler-crit.html",
  "second_url": "https://leansearch.net/doc/ZMod.euler_criterion.html",
  "date": "unknown",
  "peer_reviewed": "no",
  "source_party": "Number Theory: In Context (Gordon)",
  "verified_live": "2026-12-16 (opened and quote-checked in v36 pack leg)",
  "supports_theorems": [
   "MN-THM-000061"
  ],
  "source_type": "web",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   }
  ],
  "note": "Deep URL (exact page/section), not a homepage. Mathlib docs second_url is a labelled mirror, not official docs; formal authority is the pinned fc4f59e replay."
 },
 {
  "id": "MN-SRC-000163",
  "type": "other",
  "title": "Euler's Criterion",
  "authors": [
   "unknown"
  ],
  "publication_reference": "Brilliant — Euler's Criterion: statement/proof/attribution opened and quote-checked 16 Dec 2026 (v36 packs). Legendre form, Euler 1748, Fermat + root-counting proof.",
  "source_url": "https://brilliant.org/wiki/eulers-criterion/",
  "second_url": "https://leansearch.net/doc/ZMod.euler_criterion.html",
  "date": "unknown",
  "peer_reviewed": "no",
  "source_party": "Brilliant",
  "verified_live": "2026-12-16 (opened and quote-checked in v36 pack leg)",
  "supports_theorems": [
   "MN-THM-000061"
  ],
  "source_type": "web",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   }
  ],
  "note": "Deep URL (exact page/section), not a homepage. Mathlib docs second_url is a labelled mirror, not official docs; formal authority is the pinned fc4f59e replay."
 },
 {
  "id": "MN-SRC-000164",
  "type": "other",
  "title": "Heron's formula",
  "authors": [
   "unknown"
  ],
  "publication_reference": "Wikipedia — Heron's Formula: statement/proof/attribution opened and quote-checked 16 Dec 2026 (v36 packs). Statement, 4-13-15 example, Heron/Archimedes/Qin history, proofs, needle-triangle stability.",
  "source_url": "https://en.wikipedia.org/wiki/Heron%27s_formula",
  "second_url": "https://leansearch.net/doc/Affine.Triangle.volume_eq_sqrt_mul_sub_mul_sub_mul_sub.html",
  "date": "unknown",
  "peer_reviewed": "no",
  "source_party": "Wikipedia",
  "verified_live": "2026-12-16 (opened and quote-checked in v36 pack leg)",
  "supports_theorems": [
   "MN-THM-000062"
  ],
  "source_type": "web",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   }
  ],
  "note": "Deep URL (exact page/section), not a homepage. Mathlib docs second_url is a labelled mirror, not official docs; formal authority is the pinned fc4f59e replay."
 },
 {
  "id": "MN-SRC-000165",
  "type": "other",
  "title": "Area of a Triangle: Heron's Formula I",
  "authors": [
   "unknown"
  ],
  "publication_reference": "The Math Doctors — Heron's Formula: statement/proof/attribution opened and quote-checked 16 Dec 2026 (v36 packs). Statement, three full proofs, worked 5-7-8 example.",
  "source_url": "https://www.themathdoctors.org/area-of-a-triangle-herons-formula-i/",
  "second_url": "https://leansearch.net/doc/Affine.Triangle.volume_eq_sqrt_mul_sub_mul_sub_mul_sub.html",
  "date": "unknown",
  "peer_reviewed": "no",
  "source_party": "The Math Doctors",
  "verified_live": "2026-12-16 (opened and quote-checked in v36 pack leg)",
  "supports_theorems": [
   "MN-THM-000062"
  ],
  "source_type": "web",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   }
  ],
  "note": "Deep URL (exact page/section), not a homepage. Mathlib docs second_url is a labelled mirror, not official docs; formal authority is the pinned fc4f59e replay."
 },
 {
  "id": "MN-SRC-000166",
  "type": "other",
  "title": "Ptolemy's theorem",
  "authors": [
   "unknown"
  ],
  "publication_reference": "Wikipedia — Ptolemy's Theorem: statement/proof/attribution opened and quote-checked 16 Dec 2026 (v36 packs). Statement, converse, similar-triangles proof, corollaries, chord-table use.",
  "source_url": "https://en.wikipedia.org/wiki/Ptolemy%27s_theorem",
  "second_url": "https://leansearch.net/doc/EuclideanGeometry.mul_dist_add_mul_dist_eq_mul_dist_of_cospherical.html",
  "date": "unknown",
  "peer_reviewed": "no",
  "source_party": "Wikipedia",
  "verified_live": "2026-12-16 (opened and quote-checked in v36 pack leg)",
  "supports_theorems": [
   "MN-THM-000063"
  ],
  "source_type": "web",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   }
  ],
  "note": "Deep URL (exact page/section), not a homepage. Mathlib docs second_url is a labelled mirror, not official docs; formal authority is the pinned fc4f59e replay."
 },
 {
  "id": "MN-SRC-000167",
  "type": "other",
  "title": "Some remarks on Ptolemy's theorem and its applications",
  "authors": [
   "unknown"
  ],
  "publication_reference": "Knežević & Savić (Teaching of Mathematics) — Ptolemy's Theorem: statement/proof/attribution opened and quote-checked 16 Dec 2026 (v36 packs). History, general inequality form with equality iff cyclic, similar-triangle proof, Bretschneider.",
  "source_url": "https://www.teaching.matf.bg.ac.rs/vol/tm2317.pdf",
  "second_url": "https://leansearch.net/doc/EuclideanGeometry.mul_dist_add_mul_dist_eq_mul_dist_of_cospherical.html",
  "date": "unknown",
  "peer_reviewed": "no",
  "source_party": "Knežević & Savić (Teaching of Mathematics)",
  "verified_live": "2026-12-16 (opened and quote-checked in v36 pack leg)",
  "supports_theorems": [
   "MN-THM-000063"
  ],
  "source_type": "web",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   }
  ],
  "note": "Deep URL (exact page/section), not a homepage. Mathlib docs second_url is a labelled mirror, not official docs; formal authority is the pinned fc4f59e replay."
 }
]

## Dependency edges MN-DEP-000147..000160 (14)
[
 {
  "id": "MN-DEP-000147",
  "from_id": "MN-THM-000058",
  "from_kind": "theorem",
  "to_id": "c-induct",
  "to_kind": "concept",
  "relationship": "proves_using",
  "date_established": "1668 (Sluse); 1689 (Bernoulli)",
  "author": "MN-AGT-000001",
  "source": "MN-SRC-000156",
  "confidence": "traced",
  "notes": "Both regimes are inductions.",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-DEP-000148",
  "from_id": "MN-THM-000059",
  "from_kind": "theorem",
  "to_id": "MN-THM-000004",
  "to_kind": "theorem",
  "relationship": "proves_using",
  "date_established": "classical; Lardner 1848",
  "author": "MN-AGT-000001",
  "source": "MN-SRC-000158",
  "confidence": "traced",
  "notes": "Coordinate route spends Pythagoras four times.",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-DEP-000149",
  "from_id": "MN-THM-000059",
  "from_kind": "theorem",
  "to_id": "c-right",
  "to_kind": "concept",
  "relationship": "uses_definition",
  "date_established": "classical; Lardner 1848",
  "author": "MN-AGT-000001",
  "source": "MN-SRC-000158",
  "confidence": "traced",
  "notes": "Right angle is a hypothesis.",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-DEP-000150",
  "from_id": "MN-THM-000060",
  "from_kind": "theorem",
  "to_id": "c-affine",
  "to_kind": "concept",
  "relationship": "uses_definition",
  "date_established": "11th century (ibn Hud); 1678 (Ceva)",
  "author": "MN-AGT-000001",
  "source": "MN-SRC-000160",
  "confidence": "traced",
  "notes": "Affine triangle / cevian statement.",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-DEP-000151",
  "from_id": "MN-THM-000060",
  "from_kind": "theorem",
  "to_id": "c-right",
  "to_kind": "concept",
  "relationship": "uses_definition",
  "date_established": "11th century (ibn Hud); 1678 (Ceva)",
  "author": "MN-AGT-000001",
  "source": "MN-SRC-000160",
  "confidence": "traced",
  "notes": "Area is the presented proof's currency (Right angle & area).",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-DEP-000152",
  "from_id": "MN-THM-000061",
  "from_kind": "theorem",
  "to_id": "MN-THM-000008",
  "to_kind": "theorem",
  "relationship": "depends_on",
  "date_established": "1748 (Euler)",
  "author": "MN-AGT-000001",
  "source": "MN-SRC-000162",
  "confidence": "traced",
  "notes": "Presented proof spends Fermat twice.",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-DEP-000153",
  "from_id": "MN-THM-000061",
  "from_kind": "theorem",
  "to_id": "c-prime",
  "to_kind": "concept",
  "relationship": "uses_definition",
  "date_established": "1748 (Euler)",
  "author": "MN-AGT-000001",
  "source": "MN-SRC-000162",
  "confidence": "traced",
  "notes": "Primality is the hypothesis.",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-DEP-000154",
  "from_id": "MN-THM-000061",
  "from_kind": "theorem",
  "to_id": "c-div",
  "to_kind": "concept",
  "relationship": "uses_definition",
  "date_established": "1748 (Euler)",
  "author": "MN-AGT-000001",
  "source": "MN-SRC-000162",
  "confidence": "traced",
  "notes": "Congruence/residue language.",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-DEP-000155",
  "from_id": "MN-THM-000062",
  "from_kind": "theorem",
  "to_id": "c-right",
  "to_kind": "concept",
  "relationship": "uses_definition",
  "date_established": "c. 60 AD (Heron); 1247 (Qin Jiushao)",
  "author": "MN-AGT-000001",
  "source": "MN-SRC-000164",
  "confidence": "traced",
  "notes": "Area language.",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-DEP-000156",
  "from_id": "MN-THM-000062",
  "from_kind": "theorem",
  "to_id": "c-affine",
  "to_kind": "concept",
  "relationship": "uses_definition",
  "date_established": "c. 60 AD (Heron); 1247 (Qin Jiushao)",
  "author": "MN-AGT-000001",
  "source": "MN-SRC-000164",
  "confidence": "traced",
  "notes": "Affine.Triangle/volume statement.",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-DEP-000157",
  "from_id": "MN-THM-000062",
  "from_kind": "theorem",
  "to_id": "MN-THM-000004",
  "to_kind": "theorem",
  "relationship": "proves_using",
  "date_established": "c. 60 AD (Heron); 1247 (Qin Jiushao)",
  "author": "MN-AGT-000001",
  "source": "MN-SRC-000164",
  "confidence": "traced",
  "notes": "Route-scoped to the alternate Pythagoras altitude proof only.",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-DEP-000158",
  "from_id": "MN-THM-000063",
  "from_kind": "theorem",
  "to_id": "c-circle",
  "to_kind": "concept",
  "relationship": "uses_definition",
  "date_established": "2nd century AD (Ptolemy, Almagest I)",
  "author": "MN-AGT-000001",
  "source": "MN-SRC-000166",
  "confidence": "traced",
  "notes": "Circles and cyclic quadrilaterals.",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-DEP-000159",
  "from_id": "MN-THM-000057",
  "from_kind": "theorem",
  "to_id": "c-circle",
  "to_kind": "concept",
  "relationship": "uses_definition",
  "date_established": "1891",
  "author": "MN-AGT-000001",
  "source": "MN-SRC-000154",
  "confidence": "traced",
  "notes": "Thales inscribed angle in a semicircle; circle definitions shared with Ptolemy.",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-DEP-000160",
  "from_id": "MN-THM-000013",
  "from_kind": "theorem",
  "to_id": "c-cardinality",
  "to_kind": "concept",
  "relationship": "uses_definition",
  "date_established": "1891",
  "author": "MN-AGT-000001",
  "source": "MN-SRC-000008",
  "confidence": "traced",
  "notes": "Cantor compares cardinalities of a set and its power set; honest live-theorem edge connecting Schröder–Bernstein through the shared concept.",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   }
  ]
 }
]

## Concepts (2 new: c-affine, c-circle)
[
 {
  "id": "c-affine",
  "label": "Affine triangles & cevians",
  "sub": "definitions",
  "definition": "An affine triangle is three affinely independent points; a cevian joins a vertex to a point on the opposite side's line; ratios along one line and barycentric weights need no angles or lengths.",
  "x": 820,
  "y": 740,
  "note": "Definition node — see c-prime note. Added Batch C admission.",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "c-circle",
  "label": "Circles & cyclic quadrilaterals",
  "sub": "definitions",
  "definition": "Points on a common circle/sphere (cospherical), cyclic quadrilateral, inscribed angles subtending the same chord are equal.",
  "x": 820,
  "y": 960,
  "note": "Definition node — see c-prime note. Added Batch C admission.",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   }
  ]
 }
]

## Contributors (3 new)
[
 {
  "id": "MN-CON-000082",
  "name": "Giovanni Ceva",
  "role": [
   "author"
  ],
  "affiliation": "17th/18th century",
  "source_url": "https://en.wikipedia.org/wiki/Giovanni_Ceva",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-CON-000083",
  "name": "Heron of Alexandria",
  "role": [
   "author"
  ],
  "affiliation": "1st century AD",
  "source_url": "https://en.wikipedia.org/wiki/Heron_of_Alexandria",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-CON-000084",
  "name": "Ptolemy",
  "role": [
   "author"
  ],
  "affiliation": "2nd century AD",
  "source_url": "https://en.wikipedia.org/wiki/Ptolemy",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-17",
    "by": "MN-AGT-000001",
    "reason": "v37 emblem six admission: Established 58-63, Lab 49 unchanged",
    "changes": "Created."
   }
  ]
 }
]

## Figures 58-63 registry entries
[
 {
  "theorem_legacy_id": "bernoulli-inequality",
  "caption": "Figure 1. Bernoulli for n = 4: the curve (1 + x)⁴ stays above its tangent line 1 + 4 × x, touching at x = 0. The theorem reaches x ≥ −2; the picture shows the tangent behaviour near zero.",
  "alt_text": "Curve (1+x) to the fourth above tangent line 1+4x, touching at x=0.",
  "provenance_type": "deterministic-svg",
  "svg": "<svg viewBox=\"0 0 320 200\" width=\"420\" role=\"img\" aria-label=\"Bernoulli curve above tangent line touching at zero\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.5\"><path d=\"M187.3 20 V170 M40 130.7 H300\"/><polyline points=\"40.0,130.7 48.7,130.7 57.3,130.6 66.0,130.6 74.7,130.5 83.3,130.3 92.0,130.1 100.7,129.8 109.3,129.3 118.0,128.8 126.7,128.1 135.3,127.2 144.0,126.1 152.7,124.7 161.3,123.1 170.0,121.1 178.7,118.8 187.3,116.1 196.0,113.0 204.7,109.4 213.3,105.2 222.0,100.5 230.7,95.1 239.3,89.1 248.0,82.3 256.7,74.7 265.3,66.3 274.0,57.0 282.7,46.6 291.3,35.2 300.0,22.7\"/><path d=\"M40.0 165.6 L300.0 78.3\" stroke-dasharray=\"5 3\"/><circle cx=\"187.3\" cy=\"116.1\" r=\"4\" fill=\"currentColor\"/><text x=\"235.0\" y=\"45.0\" font-family=\"Georgia,serif\" font-size=\"13\" fill=\"currentColor\" stroke=\"none\">(1 + x)⁴</text><text x=\"60.0\" y=\"175.0\" font-family=\"Georgia,serif\" font-size=\"13\" fill=\"currentColor\" stroke=\"none\">1 + 4 × x</text><text x=\"195.3\" y=\"108.1\" font-family=\"Georgia,serif\" font-size=\"12\" fill=\"currentColor\" stroke=\"none\">touch at x = 0</text></g></svg>",
  "verified_by": "Muse staging (31 curve points generated by formula (1+x)^4; touch point exact)"
 },
 {
  "theorem_legacy_id": "british-flag",
  "caption": "Figure 1. Rectangle 6 by 4, P at (2, 3): PA² + PC² = 13 + 17 = 30 and PB² + PD² = 25 + 5 = 30.",
  "alt_text": "Rectangle ABCD with point P; squared distances 13, 17, 25, 5 balance in opposite pairs.",
  "provenance_type": "deterministic-svg",
  "svg": "<svg viewBox=\"0 0 320 220\" width=\"420\" role=\"img\" aria-label=\"British Flag rectangle with point P\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.5\"><rect x=\"40\" y=\"40\" width=\"210\" height=\"140\"/><path d=\"M110 75 L40 180 M110 75 L250 40\"/><path d=\"M110 75 L250 180 M110 75 L40 40\" stroke-dasharray=\"5 3\"/><path d=\"M40 160 H60 V180\"/><circle cx=\"110\" cy=\"75\" r=\"4\" fill=\"currentColor\"/><text x=\"32.0\" y=\"196.0\" font-family=\"Georgia,serif\" font-size=\"13\" fill=\"currentColor\" stroke=\"none\">A</text><text x=\"252.0\" y=\"196.0\" font-family=\"Georgia,serif\" font-size=\"13\" fill=\"currentColor\" stroke=\"none\">B</text><text x=\"252.0\" y=\"36.0\" font-family=\"Georgia,serif\" font-size=\"13\" fill=\"currentColor\" stroke=\"none\">C</text><text x=\"32.0\" y=\"36.0\" font-family=\"Georgia,serif\" font-size=\"13\" fill=\"currentColor\" stroke=\"none\">D</text><text x=\"118.0\" y=\"72.0\" font-family=\"Georgia,serif\" font-size=\"13\" fill=\"currentColor\" stroke=\"none\">P</text><text x=\"40.0\" y=\"214.0\" font-family=\"Georgia,serif\" font-size=\"12\" fill=\"currentColor\" stroke=\"none\">13 + 17 = 25 + 5 = 30</text></g></svg>",
  "verified_by": "Muse staging (coordinates exact multiples of scale 35; squared distances recomputed)"
 },
 {
  "theorem_legacy_id": "ceva",
  "caption": "Figure 1. Cevians through P(1, 2): (BD/DC) × (CE/EA) × (AF/FB) = (5/3) × (4/5) × (3/4) = 1. Forward direction only; converse is literature, not formalised here.",
  "alt_text": "Triangle ABC, cevians through P(1,2), feet D, E, F with ratios 5/3, 4/5, 3/4.",
  "provenance_type": "deterministic-svg",
  "svg": "<svg viewBox=\"0 0 320 230\" width=\"420\" role=\"img\" aria-label=\"Ceva cevians concurrent at P\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.5\"><path d=\"M160.0 68.0 L28.0 200.0\"/><path d=\"M28.0 200.0 L292.0 200.0\"/><path d=\"M292.0 200.0 L160.0 68.0\"/><path d=\"M160.0 68.0 L193.0 200.0\" stroke-dasharray=\"4 3\"/><path d=\"M28.0 200.0 L233.3 141.3\" stroke-dasharray=\"4 3\"/><path d=\"M292.0 200.0 L103.4 124.6\" stroke-dasharray=\"4 3\"/><circle cx=\"182.0\" cy=\"156.0\" r=\"4\" fill=\"currentColor\"/><text x=\"156.0\" y=\"60.0\" font-family=\"Georgia,serif\" font-size=\"13\" fill=\"currentColor\" stroke=\"none\">A</text><text x=\"14.0\" y=\"216.0\" font-family=\"Georgia,serif\" font-size=\"13\" fill=\"currentColor\" stroke=\"none\">B</text><text x=\"298.0\" y=\"216.0\" font-family=\"Georgia,serif\" font-size=\"13\" fill=\"currentColor\" stroke=\"none\">C</text><text x=\"190.0\" y=\"150.0\" font-family=\"Georgia,serif\" font-size=\"13\" fill=\"currentColor\" stroke=\"none\">P</text><text x=\"189.0\" y=\"216.0\" font-family=\"Georgia,serif\" font-size=\"13\" fill=\"currentColor\" stroke=\"none\">D</text><text x=\"239.3\" y=\"141.3\" font-family=\"Georgia,serif\" font-size=\"13\" fill=\"currentColor\" stroke=\"none\">E</text><text x=\"87.4\" y=\"124.6\" font-family=\"Georgia,serif\" font-size=\"13\" fill=\"currentColor\" stroke=\"none\">F</text><text x=\"55.0\" y=\"226.0\" font-family=\"Georgia,serif\" font-size=\"12\" fill=\"currentColor\" stroke=\"none\">(5/3) × (4/5) × (3/4) = 1</text></g></svg>",
  "verified_by": "Muse staging (coordinates generated from exact fractions; E, F rounded to 0.1px)"
 },
 {
  "theorem_legacy_id": "euler-criterion",
  "caption": "Figure 1. Mod 7 the squares are 1, 2, 4; a³ ≡ 1 (mod 7) exactly for those a, and −1 for 3, 5, 6.",
  "alt_text": "Residues 1 to 6 mod 7; squares 1, 2, 4 ringed with a cubed congruent 1, others minus 1.",
  "provenance_type": "deterministic-svg",
  "svg": "<svg viewBox=\"0 0 320 210\" width=\"420\" role=\"img\" aria-label=\"Euler criterion mod 7 table\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.5\"><circle cx=\"60\" cy=\"50\" r=\"34\" fill=\"currentColor\" fill-opacity=\"0.25\"/><circle cx=\"60\" cy=\"50\" r=\"28\"/><text x=\"60.0\" y=\"55.0\" font-family=\"Georgia,serif\" font-size=\"16\" fill=\"currentColor\" stroke=\"none\" text-anchor=\"middle\">1</text><text x=\"60.0\" y=\"102.0\" font-family=\"Georgia,serif\" font-size=\"11\" fill=\"currentColor\" stroke=\"none\" text-anchor=\"middle\">a³ ≡ 1 (mod 7)</text><circle cx=\"160\" cy=\"50\" r=\"34\" fill=\"currentColor\" fill-opacity=\"0.25\"/><circle cx=\"160\" cy=\"50\" r=\"28\"/><text x=\"160.0\" y=\"55.0\" font-family=\"Georgia,serif\" font-size=\"16\" fill=\"currentColor\" stroke=\"none\" text-anchor=\"middle\">2</text><text x=\"160.0\" y=\"102.0\" font-family=\"Georgia,serif\" font-size=\"11\" fill=\"currentColor\" stroke=\"none\" text-anchor=\"middle\">a³ ≡ 1 (mod 7)</text><circle cx=\"260\" cy=\"50\" r=\"34\"/><text x=\"260.0\" y=\"55.0\" font-family=\"Georgia,serif\" font-size=\"16\" fill=\"currentColor\" stroke=\"none\" text-anchor=\"middle\">3</text><text x=\"260.0\" y=\"102.0\" font-family=\"Georgia,serif\" font-size=\"11\" fill=\"currentColor\" stroke=\"none\" text-anchor=\"middle\">a³ ≡ −1 (mod 7)</text><circle cx=\"60\" cy=\"140\" r=\"34\" fill=\"currentColor\" fill-opacity=\"0.25\"/><circle cx=\"60\" cy=\"140\" r=\"28\"/><text x=\"60.0\" y=\"145.0\" font-family=\"Georgia,serif\" font-size=\"16\" fill=\"currentColor\" stroke=\"none\" text-anchor=\"middle\">4</text><text x=\"60.0\" y=\"192.0\" font-family=\"Georgia,serif\" font-size=\"11\" fill=\"currentColor\" stroke=\"none\" text-anchor=\"middle\">a³ ≡ 1 (mod 7)</text><circle cx=\"160\" cy=\"140\" r=\"34\"/><text x=\"160.0\" y=\"145.0\" font-family=\"Georgia,serif\" font-size=\"16\" fill=\"currentColor\" stroke=\"none\" text-anchor=\"middle\">5</text><text x=\"160.0\" y=\"192.0\" font-family=\"Georgia,serif\" font-size=\"11\" fill=\"currentColor\" stroke=\"none\" text-anchor=\"middle\">a³ ≡ −1 (mod 7)</text><circle cx=\"260\" cy=\"140\" r=\"34\"/><text x=\"260.0\" y=\"145.0\" font-family=\"Georgia,serif\" font-size=\"16\" fill=\"currentColor\" stroke=\"none\" text-anchor=\"middle\">6</text><text x=\"260.0\" y=\"192.0\" font-family=\"Georgia,serif\" font-size=\"11\" fill=\"currentColor\" stroke=\"none\" text-anchor=\"middle\">a³ ≡ −1 (mod 7)</text></g></svg>",
  "verified_by": "Muse staging (mod-7 table recomputed exactly)"
 },
 {
  "theorem_legacy_id": "heron",
  "caption": "Figure 1. Sides 13, 14, 15 (opposite-side convention): s = 21, area = √(21 × 8 × 7 × 6) = 84 — Heron's own example. Altitude 12 on base 14 agrees: ½ × 14 × 12 = 84.",
  "alt_text": "13-14-15 triangle, altitude 12 on base 14, area 84 by Heron and by base times height.",
  "provenance_type": "deterministic-svg",
  "svg": "<svg viewBox=\"0 0 320 230\" width=\"420\" role=\"img\" aria-label=\"Heron 13 14 15 triangle\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.5\"><path d=\"M40 204 L264 204 L120 24 Z\"/><path d=\"M120 24 V204\" stroke-dasharray=\"4 3\"/><path d=\"M120 190 H134 V204\"/><text x=\"28.0\" y=\"220.0\" font-family=\"Georgia,serif\" font-size=\"13\" fill=\"currentColor\" stroke=\"none\">B</text><text x=\"268.0\" y=\"220.0\" font-family=\"Georgia,serif\" font-size=\"13\" fill=\"currentColor\" stroke=\"none\">C</text><text x=\"128.0\" y=\"28.0\" font-family=\"Georgia,serif\" font-size=\"13\" fill=\"currentColor\" stroke=\"none\">A</text><text x=\"58.0\" y=\"100.0\" font-family=\"Georgia,serif\" font-size=\"13\" fill=\"currentColor\" stroke=\"none\">13</text><text x=\"205.0\" y=\"100.0\" font-family=\"Georgia,serif\" font-size=\"13\" fill=\"currentColor\" stroke=\"none\">15</text><text x=\"140.0\" y=\"220.0\" font-family=\"Georgia,serif\" font-size=\"13\" fill=\"currentColor\" stroke=\"none\">14</text><text x=\"126.0\" y=\"115.0\" font-family=\"Georgia,serif\" font-size=\"12\" fill=\"currentColor\" stroke=\"none\">12</text></g></svg>",
  "verified_by": "Muse staging (all coordinates exact integers at scale 16; both area computations exact)"
 },
 {
  "theorem_legacy_id": "ptolemy",
  "caption": "Figure 1. A, B, C, D on one circle: AC × BD = AB × CD + BC × DA. For the drawn points both sides equal 30√10 exactly.",
  "alt_text": "Cyclic quadrilateral A(5,0) B(3,4) C(-4,3) D(-3,-4) on circle radius 5; both sides 30 root 10.",
  "provenance_type": "deterministic-svg",
  "svg": "<svg viewBox=\"0 0 320 220\" width=\"420\" role=\"img\" aria-label=\"Ptolemy cyclic quadrilateral\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.5\"><circle cx=\"160\" cy=\"110\" r=\"88\"/><path d=\"M248.0 110.0 L212.8 39.6\"/><path d=\"M212.8 39.6 L89.6 57.2\"/><path d=\"M89.6 57.2 L107.2 180.4\"/><path d=\"M107.2 180.4 L248.0 110.0\"/><path d=\"M248.0 110.0 L89.6 57.2\" stroke-dasharray=\"5 3\"/><path d=\"M212.8 39.6 L107.2 180.4\" stroke-dasharray=\"5 3\"/><text x=\"254.0\" y=\"114.0\" font-family=\"Georgia,serif\" font-size=\"13\" fill=\"currentColor\" stroke=\"none\">A</text><text x=\"218.8\" y=\"35.6\" font-family=\"Georgia,serif\" font-size=\"13\" fill=\"currentColor\" stroke=\"none\">B</text><text x=\"73.6\" y=\"53.2\" font-family=\"Georgia,serif\" font-size=\"13\" fill=\"currentColor\" stroke=\"none\">C</text><text x=\"91.2\" y=\"194.4\" font-family=\"Georgia,serif\" font-size=\"13\" fill=\"currentColor\" stroke=\"none\">D</text><text x=\"70.0\" y=\"216.0\" font-family=\"Georgia,serif\" font-size=\"12\" fill=\"currentColor\" stroke=\"none\">both sides = 30√10</text></g></svg>",
  "verified_by": "Muse staging (point coordinates from exact data times scale; surd equality exact)"
 }
]

Strict XML parse new figures:
None: ET.fromstring OK 1072 chars
None: ET.fromstring OK 1080 chars
None: ET.fromstring OK 1408 chars
None: ET.fromstring OK 2232 chars
None: ET.fromstring OK 1046 chars
None: ET.fromstring OK 1018 chars

## Comp checks new six (wrong-variant controls in summary/note)
{
 "MN-THM-000058": {
  "status": "pass",
  "summary": "Bernoulli exact instances + below -2 control fails",
  "detail": "",
  "note": "Exact Fraction; below -2 control. Finite instance test."
 },
 "MN-THM-000059": {
  "status": "pass",
  "summary": "British Flag 30=30; parallelogram control fails",
  "detail": "",
  "note": "Exact squared distances; parallelogram control. Finite instance test."
 },
 "MN-THM-000060": {
  "status": "pass",
  "summary": "Ceva product 1; perturbed control 3/5",
  "detail": "",
  "note": "Exact Fraction ratios; perturbed control. Finite instance test."
 },
 "MN-THM-000061": {
  "status": "pass",
  "summary": "Euler mod7 table; composite mod9 control",
  "detail": "",
  "note": "Exact mod7 table; composite control. Finite instance test."
 },
 "MN-THM-000062": {
  "status": "pass",
  "summary": "Heron 13-14-15 area84; perimeter control fails",
  "detail": "",
  "note": "Exact integer areas; perimeter control. Finite instance test."
 },
 "MN-THM-000063": {
  "status": "pass",
  "summary": "Ptolemy both sides 30sqrt10 exact; pairing control",
  "detail": "",
  "note": "Exact surd equality; pairing control. Finite instance test."
 }
}
comp totals: 59 pass / 4 not_applicable / 0 fail; script_sha256 720fe7b286b9dbc030ccc14f839a742778b4fc21ce8dc96929bdf1ba65ee583f

## VerifyClassics.lean diff vs v36 (emblem six)
--- /home/hatch/workspace/commercial/mathnet/lean-test/leantest/Leantest/VerifyClassics.lean	2026-12-16 20:31:48.689509939 +0000
+++ /home/hatch/workspace/commercial/mathnet/cycle24-work/v37-build/lean-test/leantest/Leantest/VerifyClassics.lean	2026-12-17 00:52:12.044709721 +0000
@@ -25,6 +25,12 @@
 -- (>14 min, still loading); the verification below is identical in
 -- strength — the kernel still checks each `example` against the exact
 -- Mathlib declaration named in its comment.
+import Mathlib.Algebra.Order.Ring.Pow
+import Mathlib.Geometry.Euclidean.BritishFlag
+import Mathlib.LinearAlgebra.AffineSpace.Ceva
+import Mathlib.NumberTheory.LegendreSymbol.Basic
+import Mathlib.Geometry.Euclidean.Volume.Triangle
+import Mathlib.Geometry.Euclidean.Sphere.Ptolemy
 import Mathlib.Data.Nat.PrimeFin
 import Mathlib.Data.Nat.Prime.Defs
 import Mathlib.Data.Nat.Factors
@@ -1029,3 +1035,51 @@
 #print axioms LinearMap.finrank_range_add_finrank_ker
 #print axioms Function.Embedding.antisymm
 #print axioms EuclideanGeometry.Sphere.angle_eq_pi_div_two_iff_mem_sphere_of_isDiameter
+
+-- v37 emblem six
+example {R : Type*} [Ring R] [LinearOrder R] [IsStrictOrderedRing R]
+    {a : R} (H : -2 ≤ a) (n : ℕ) : 1 + n * a ≤ (1 + a) ^ n :=
+  one_add_mul_le_pow H n
+
+example {V P : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
+    [MetricSpace P] [NormedAddTorsor V P] {a b c d : P}
+    (h : midpoint ℝ a c = midpoint ℝ b d)
+    (ha : EuclideanGeometry.angle b a d = Real.pi / 2) (p : P) :
+    dist p a ^ 2 + dist p c ^ 2 = dist p b ^ 2 + dist p d ^ 2 :=
+  EuclideanGeometry.dist_sq_add_dist_sq_eq_dist_sq_add_dist_sq_of_angle_eq_pi_div_two h ha p
+
+example {k V P : Type*} [Field k] [AddCommGroup V] [Module k V]
+    [AddTorsor V P] {t : Affine.Triangle k P} {r : Fin 3 → k}
+    (hr0 : ∀ i, r i ≠ 0) {p' : P}
+    (hp' : ∀ i : Fin 3, p' ∈ line[k, t.points i,
+      AffineMap.lineMap (t.points (i+1)) (t.points (i+2)) (r i)]) :
+    ∏ i, r i / (1 - r i) = 1 :=
+  Affine.Triangle.prod_div_one_sub_eq_one_of_mem_line_point_lineMap hr0 hp'
+
+example {p : ℕ} [Fact p.Prime] {a : ZMod p} (ha : a ≠ 0) :
+    IsSquare a ↔ a ^ (p / 2) = 1 :=
+  ZMod.euler_criterion p ha
+
+example {V P : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
+    [MetricSpace P] [NormedAddTorsor V P] (t : Affine.Triangle ℝ P)
+    {i₁ i₂ i₃ : Fin 3} (h₁₂ : i₁ ≠ i₂) (h₁₃ : i₁ ≠ i₃) (h₂₃ : i₂ ≠ i₃) :
+    letI a := dist (t.points i₁) (t.points i₂)
+    letI b := dist (t.points i₁) (t.points i₃)
+    letI c := dist (t.points i₂) (t.points i₃)
+    letI s := (a + b + c) / 2
+    t.volume = √(s * (s - a) * (s - b) * (s - c)) :=
+  Affine.Triangle.volume_eq_sqrt_mul_sub_mul_sub_mul_sub t h₁₂ h₁₃ h₂₃
+
+example {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
+    {P : Type*} [MetricSpace P] [NormedAddTorsor V P] {a b c d p : P}
+    (h : EuclideanGeometry.Cospherical ({a, b, c, d} : Set P))
+    (hapc : EuclideanGeometry.angle a p c = Real.pi)
+    (hbpd : EuclideanGeometry.angle b p d = Real.pi) :
+    dist a b * dist c d + dist b c * dist d a = dist a c * dist b d :=
+  EuclideanGeometry.mul_dist_add_mul_dist_eq_mul_dist_of_cospherical h hapc hbpd
+#print axioms one_add_mul_le_pow
+#print axioms EuclideanGeometry.dist_sq_add_dist_sq_eq_dist_sq_add_dist_sq_of_angle_eq_pi_div_two
+#print axioms Affine.Triangle.prod_div_one_sub_eq_one_of_mem_line_point_lineMap
+#print axioms ZMod.euler_criterion
+#print axioms Affine.Triangle.volume_eq_sqrt_mul_sub_mul_sub_mul_sub
+#print axioms EuclideanGeometry.mul_dist_add_mul_dist_eq_mul_dist_of_cospherical


## Lean pipeline verbatim (97 checks, 80 declarations, axiom map)
MATHNET Lean verification pipeline — Cycle 23 (Step 2, v6)
  PASS verify_file_path_resolves 'lean-test/leantest/Leantest/VerifyClassics.lean' (repo-relative)
  PASS test_file_path_resolves 'lean-test/Test.lean' (repo-relative)
  PASS formal_proofs_carry_lean_declarations mathlib_declaration values: ['Nat.infinite_setOfPred_prime', 'irrational_sqrt_two', 'Finset.sum_range_id', 'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two', 'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero', 'Nat.primeFactorsList_unique', 'Nat.Prime.dvd_mul', 'Int.gcd_eq_gcd_ab', 'ZMod.pow_card_sub_one_eq_one', 'EuclideanGeometry.angle_add_angle_add_angle_eq_pi', 'geom_sum_eq', 'Fintype.exists_ne_map_eq_of_card_lt', 'add_pow', 'Function.cantor_surjective', 'Real.not_summable_one_div_natCast', 'Real.geom_mean_le_arith_mean2_weighted', 'intermediate_value_Icc', 'Nat.prime_iff_fac_equiv_neg_one', 'ZMod.chineseRemainder', 'Nat.ModEq.pow_totient', 'num_dvd_of_is_root', 'den_dvd_of_is_root', 'abs_real_inner_le_norm', 'Nat.find_spec', "Nat.find_min'", 'Nat.div_add_mod', 'Nat.mod_lt', 'Real.exists_isLUB', 'exists_nat_gt', 'tendsto_subseq_of_bounded', 'Nat.Prime.irrational_sqrt', 'irrational_sqrt_natCast_iff', 'exists_hasDerivAt_eq_zero', 'exists_deriv_eq_zero', 'exists_hasDerivAt_eq_slope', 'exists_deriv_eq_slope', 'tendsto_of_tendsto_of_tendsto_of_le_of_le', "tendsto_of_tendsto_of_tendsto_of_le_of_le'", 'IsCompact.exists_isMaxOn', 'IsCompact.exists_isMinOn', 'Continuous.deriv_integral', 'intervalIntegral.integral_deriv_eq_sub', 'riemannZeta_eulerProduct_hasProd', 'hasSum_zeta_two', 'Nat.Primes.not_summable_one_div', 'Chebyshev.theta_le_log4_mul_x', 'Chebyshev.psi_le', 'Chebyshev.psi_le_const_mul_self', 'Chebyshev.psi_ge', 'Nat.exists_prime_lt_and_le_two_mul', 'Nat.isEquivalent_primeCounting', 'Chebyshev.isEquivalent_theta_id', 'Chebyshev.isEquivalent_psi_id', 'Nat.forall_exists_prime_gt_and_modEq', 'Nat.isEquivalent_card_prime_modEq', 'legendreSym.quadratic_reciprocity', 'Nat.eq_sq_add_sq_iff', 'Nat.sum_four_squares', 'fermatLastTheoremFour', 'taylor_mean_remainder_lagrange', 'Real.tendsto_one_add_div_pow_exp', 'IsCompact.uniformContinuousOn_of_continuous', 'ContractingWith.exists_fixedPoint', 'Nat.Prime.sq_add_sq', 'not_fermat_42', 'taylor_mean_remainder_lagrange_iteratedDeriv', 'ContractingWith.eq_or_edist_eq_top_of_fixedPoints', "ContractingWith.fixedPoint_unique'", 'Subgroup.card_subgroup_dvd_card', 'Complex.exists_root', 'Matrix.aeval_self_charpoly', 'LinearMap.finrank_range_add_finrank_ker', 'Function.Embedding.antisymm', 'EuclideanGeometry.Sphere.angle_eq_pi_div_two_iff_mem_sphere_of_isDiameter', 'one_add_mul_le_pow', 'EuclideanGeometry.dist_sq_add_dist_sq_eq_dist_sq_add_dist_sq_of_angle_eq_pi_div_two', 'Affine.Triangle.prod_div_one_sub_eq_one_of_mem_line_point_lineMap', 'ZMod.euler_criterion', 'Affine.Triangle.volume_eq_sqrt_mul_sub_mul_sub_mul_sub', 'EuclideanGeometry.mul_dist_add_mul_dist_eq_mul_dist_of_cospherical']
  PASS verify_file_sha256_matches_model 878868e51daf… vs pinned 878868e51daf…
  PASS lean_toolchain_matches_model 'leanprover/lean4:v4.36.0' vs pinned 'leanprover/lean4:v4.36.0'
  PASS mathlib_rev_matches_model fc4f59e577fe… vs pinned fc4f59e577fe…
  PASS test_file_sha256_matches_model 6aba60dad635… vs pinned 6aba60dad635…
  PASS olean_cache_present 2 expected .olean files present
  PASS no_sorry_in_verify_file hits=[]
  PASS no_sorry_in_test_file hits=[]
  PASS verifyclassics_exit_0 exit=0 duration=6.7s
  PASS axioms_parse parsed 80 declarations
  PASS axioms_every_declaration_has_explicit_max_bound 80 declarations, all with explicit max bounds
  PASS axioms_Nat.infinite_setOfPred_prime_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_irrational_sqrt_two_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Finset.sum_range_id_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Nat.primeFactorsList_unique_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Nat.Prime.dvd_mul_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Int.gcd_eq_gcd_ab_within_max got=['propext', 'Quot.sound'] max=['propext', 'Quot.sound']
  PASS axioms_ZMod.pow_card_sub_one_eq_one_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_EuclideanGeometry.angle_add_angle_add_angle_eq_pi_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_geom_sum_eq_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Fintype.exists_ne_map_eq_of_card_lt_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_add_pow_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Function.cantor_surjective_within_max got=[] max=[]
  PASS axioms_Real.not_summable_one_div_natCast_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Real.geom_mean_le_arith_mean2_weighted_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_intermediate_value_Icc_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Nat.prime_iff_fac_equiv_neg_one_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_ZMod.chineseRemainder_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Nat.ModEq.pow_totient_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_num_dvd_of_is_root_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_den_dvd_of_is_root_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_abs_real_inner_le_norm_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Nat.find_spec_within_max got=[] max=[]
  PASS axioms_Nat.find_min'_within_max got=[] max=[]
  PASS axioms_Nat.div_add_mod_within_max got=['propext'] max=['propext']
  PASS axioms_Nat.mod_lt_within_max got=[] max=[]
  PASS axioms_Real.exists_isLUB_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_exists_nat_gt_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_tendsto_subseq_of_bounded_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Nat.Prime.irrational_sqrt_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_irrational_sqrt_natCast_iff_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_exists_hasDerivAt_eq_zero_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_exists_deriv_eq_zero_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_exists_hasDerivAt_eq_slope_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_exists_deriv_eq_slope_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_tendsto_of_tendsto_of_tendsto_of_le_of_le_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_tendsto_of_tendsto_of_tendsto_of_le_of_le'_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_IsCompact.exists_isMaxOn_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_IsCompact.exists_isMinOn_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Continuous.deriv_integral_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_intervalIntegral.integral_deriv_eq_sub_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_riemannZeta_eulerProduct_hasProd_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_hasSum_zeta_two_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Nat.Primes.not_summable_one_div_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Chebyshev.theta_le_log4_mul_x_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Chebyshev.psi_le_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Chebyshev.psi_le_const_mul_self_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Chebyshev.psi_ge_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Nat.exists_prime_lt_and_le_two_mul_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Nat.isEquivalent_primeCounting_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Chebyshev.isEquivalent_theta_id_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Chebyshev.isEquivalent_psi_id_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Nat.forall_exists_prime_gt_and_modEq_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Nat.isEquivalent_card_prime_modEq_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_legendreSym.quadratic_reciprocity_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Nat.eq_sq_add_sq_iff_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Nat.sum_four_squares_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_fermatLastTheoremFour_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_taylor_mean_remainder_lagrange_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Real.tendsto_one_add_div_pow_exp_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_IsCompact.uniformContinuousOn_of_continuous_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_ContractingWith.exists_fixedPoint_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Nat.Prime.sq_add_sq_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_not_fermat_42_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_taylor_mean_remainder_lagrange_iteratedDeriv_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_ContractingWith.eq_or_edist_eq_top_of_fixedPoints_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_ContractingWith.fixedPoint_unique'_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Subgroup.card_subgroup_dvd_card_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Complex.exists_root_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Matrix.aeval_self_charpoly_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_LinearMap.finrank_range_add_finrank_ker_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Function.Embedding.antisymm_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_EuclideanGeometry.Sphere.angle_eq_pi_div_two_iff_mem_sphere_of_isDiameter_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_one_add_mul_le_pow_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_EuclideanGeometry.dist_sq_add_dist_sq_eq_dist_sq_add_dist_sq_of_angle_eq_pi_div_two_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Affine.Triangle.prod_div_one_sub_eq_one_of_mem_line_point_lineMap_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_ZMod.euler_criterion_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Affine.Triangle.volume_eq_sqrt_mul_sub_mul_sub_mul_sub_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_EuclideanGeometry.mul_dist_add_mul_dist_eq_mul_dist_of_cospherical_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_all_expected_present found=80 expected=80
  PASS test_lean_exit_0 exit=0 duration=0.8s
  PASS test_axioms_parse parsed 4 declarations
  PASS test_axioms_within_max axioms={'three_dvd_twelve': ['propext'], 'two_plus_two': [], 'add_comm_example': [], 'sum_first_three': []} violations={} max_bounds={'two_plus_two': [], 'three_dvd_twelve': ['propext'], 'add_comm_example': [], 'sum_first_three': []} (documented expectations, not a gate: {'two_plus_two': [], 'three_dvd_twelve': ['propext'], 'add_comm_example': [], 'sum_first_three': []})

Run record: /home/hatch/workspace/commercial/mathnet/cycle24-work/v37-build/lean-test/runs/run-20261217T005239557293Z.json (sha256 cfda82b13a40…) + latest.json
RESULT: PASS (pass) — 97 checks, 0 failures: []


## chain-anchor.json full
{
 "anchor_version": 1,
 "model_file": "model/mathnet-model-v1.json",
 "model_sha256": "96b920596f35c83f81af157e2ea32d1e3de8063a25431c7cf0fec1bb88da4d94",
 "chain_tip_record_id": "MN-GP-000003",
 "chain_tip_sha256": "3fa4ad582726901a1dc63de2bbc615feabe8046c4be309fcdba7681490c43956",
 "chain_cumulative_sha256": "46b5f1e6130e05427430e274d387db05a3c106bf8a38c9ee4839e0be29b08fea",
 "chain_length": 765,
 "manifest_counts": {
  "theorems": 63,
  "proofs": 98,
  "formal_proofs": 84,
  "verification_runs": 85,
  "sources": 167,
  "dependencies": 160,
  "contributors": 84,
  "pathways": 4,
  "concepts": 12,
  "ai_agents": 5,
  "guided_paths": 3
 },
 "prev_chain_tip_sha256": "3fa4ad582726901a1dc63de2bbc615feabe8046c4be309fcdba7681490c43956",
 "prev_chain_cumulative_sha256": "02e4478f77138de368c2204acd286e09437c5fa176be1b1839fca52bd53761f0",
 "prev_chain_length": 710,
 "tombstones_sha256": "3f7472b17ed6b2a126b620f2a385c752c673dcd3884312423954c8d50187b478",
 "environment_sha256": "aed624e742826a9545b089b27e51ac9e08df28bc4dd290a486d1e11ef54a6553",
 "tombstone_count": 1,
 "tombstone_hashes": [
  "64ef62fe1cc5779b67b9c23605ceb4110d6adcd94ca72f96b8fbb1aaf3366424"
 ],
 "prev_tombstones_sha256": "3f7472b17ed6b2a126b620f2a385c752c673dcd3884312423954c8d50187b478",
 "prev_environment_sha256": "7ad0e2182364a6c95d97230eec5c05a0c92b0337d71aa597262137b15c5cae78",
 "anchored_utc": "2026-12-17T05:04:41.004625+00:00",
 "anchored_by": "MN-AGT-000001",
 "anchor_reason": "v37 preflight fixes: dependents/prereq/pathway versions/T16 pins"
}

## B5 target queue
count=18 unchanged from v36 (SHA in manifest). Titles: Generalised Riemann Hypothesis for Dirichlet L-functions; Robin's inequality; Euclid VI.31 (similarity proof of Pythagoras); Smooth 4D Poincaré Conjecture (disproof claim); Navier–Stokes: Forced Blow-Up (Clay C/D); Navier–Stokes: Unforced Blow-Up (negates A/B); Yang–Mills Existence (Clay, Jaffe–Witten standard); Faltings's Theorem (Mordell Conjecture); Ramanujan τ Conjecture; Weyl Bound for Dirichlet L-Functions; Topological Reconstruction of Varieties; Chowla + Twin Primes over 𝔽_q[T]; Absolute Profinite Rigidity of PSL(2,ℤ[ω]); 5-Transitive Groups; Nikolov–Segal Theorem; Ore Conjecture; Schreier Conjecture; Classification of Finite Simple Groups

## B4 cap/descent evidence
Verbatim R13/R16/R26/R40 from suite-v37-refreeze.log:

PASS R13 desktop graph geometry (LAYOUT glyph boxes + 2-unit margin, zero curve crossings, >=11px titles at 804px, canvas paint order labels last) — counts={'a_outside': 0, 'b_overlap': 0, 'c_core': 0, 'd_edge_label': 0, 'e_edge_overlap': 0, 'f_curve_crossings': 59}; archimedean->c-contra crosses angle-sum; archimedean->c-contra crosses poincare-conjecture-3d; bernoulli-inequality->c-induct crosses riemann-hypothesis; binomial->c-induct crosses bezout; cayley-hamilton->c-linalg crosses c-prime
PASS R16 narrow portrait layout (zero hard geometry violations, >=11px titles at 350px, aspect-fit stage, scroll pass-through) — counts={'a_outside': 0, 'b_overlap': 0, 'c_core': 0, 'd_edge_label': 0, 'e_edge_overlap': 0, 'f_curve_crossings': 127}; archimedean->c-contra crosses c-cont; archimedean->c-contra crosses flt-four; archimedean->c-contra crosses primes; banach-fixed-point->c-cont crosses prime-number-theorem; banach-fixed-point->c-cont crosses primes
PASS R26 Cycle 22 paths/clusters/polish bundle — stepper+clusters+companion pass; synthetic30 f={'desktop': 57, 'narrow': 153}
PASS R40 performance engine structure (Revamp U1) — islands inert + sections empty; total 2374496B <= 2,450,000B (Gemini GO v33 re-pin); critical-path 1828946B <= 2,150,000B (two methods agree); anchors resolve over DOM+islands; perf medians of 3 inside hard spec {'parseMs': 35, 'evalMs': 111, 'firstPaintMs': 204, 'settleMs': 542, 'tabSwitchMaxMs': 64, 'tabSwitchFirstChunkMs': 64, 'tabSwitchFullMountMs': 66, 'searchLatencyMs': 9, 'detailOpenMaxMs': 228, 'frameAvgMs': 4.216666666666667, 'loadMax1': 2.28}

Descent trigger exact: desktop large = len(edges) > 90 (160 edges at v37, so large=True); bounded desktop descent_kw max_iter=48, pair_moves=False, route_budget=4000, starts[:2]. Narrow descent max_iter=48, pair_moves=False, route_budget=4000, small shifts. NOTE vs v36 root graph_layout.py: desktop bound was LOOSENED for v37 (route_budget 1200->4000, starts 1->2, max_iter 48 unchanged); narrow gained route_budget=4000 (was None). Shipped layout-cache.json mtime 2026-12-17 01:07 UTC, SHA 769f3728...; graph_layout.py speed edits after (exact-output pruning) did not change cache/HTML.
A/B bounded (current code) vs unbounded (desktop max_iter=96 pair_moves=True route_budget=None; narrow route_budget=None) on 63-theorem graph:

shipped cache desktop {'a_outside': 0, 'b_overlap': 0, 'c_core': 0, 'd_edge_label': 0, 'e_edge_overlap': 0, 'f_curve_crossings': 59}
shipped cache narrow {'a_outside': 0, 'b_overlap': 0, 'c_core': 0, 'd_edge_label': 0, 'e_edge_overlap': 0, 'f_curve_crossings': 127}
narrow pre-descent f=152 a-e=0
bounded route_budget=4000 secs 50.0 counts f=152 a-e=0 accepted False (descent result rejected, pre-descent kept)
unbounded route_budget=None: still running after >480s, terminated for evidence run; no improved layout produced in that window
Conclusion: shipped cache narrow f=127 is BETTER than current bounded-descent path result (152); bounded descent did not degrade shipped cache. Desktop bound loosened vs v36 (route_budget 1200->4000, starts 1->2).


## Sabotage verbatim
CAUGHT established 63
CAUGHT emblem six present
CAUGHT ceva forward-only labelled
CAUGHT deps 160 edges 147-160
CAUGHT figures 63 strict XML new six
CAUGHT lab 49 human_refereed false
CAUGHT no 8.7 in lab inject caught
CAUGHT marker v37 in html
CAUGHT cap pins 59/127 suite
CAUGHT target queue 18
CAUGHT chain 765 anchor
RESULT PASS 11/11


## Unified preflight 7/7 summary verbatim full-log-sha256=7efd989c191279ab711218bfcfc436b9c4f1813f2bb5184d5ff9176899b736b8
RESULT: ALL TESTS PASS
[PASS] model suite (T1-T19)
[PASS] pipeline unit suite
RESULT: ALL CHECKS PASS
[PASS] generated-HTML suite (R0-R35)
latest.json: PASS — run-20261217T005239557293Z.json (2026-12-17T00:52:39.557185+00:00)
committed SHA-256: 86271753dad19dea5992f2dc2d44e903d0f4d5660310810eec26564ca42a36a6
rebuild   SHA-256: 86271753dad19dea5992f2dc2d44e903d0f4d5660310810eec26564ca42a36a6
RESULT: FRESH — generated-prototype-v37.html is byte-identical to a fresh rebuild and matches latest.json.
[PASS] committed HTML freshness
QUERY OK: complete correct list for all 63 theorems and all 160 edges.
[PASS] model query
chain (Cycle 20 (11 collections)): OK — 765 entries verify
anchor: OK — tip=3fa4ad582726 model tip=3fa4ad582726 cumulative=46b5f1e6130e model cumulative=46b5f1e6130e tombstones=3f7472b17ed6 env=aed624e74282 tombstone_count=1
[PASS] chain verify-only
RESULT: ANCHOR HISTORY OK — anchor pins the HEAD model, continuity holds, no count decreased
[PASS] anchor history
PRE-FLIGHT OK: all 7 checks passed.

## Suite verbatim suite-v37-refreeze.log
Interned strings: 749 refs: 2361
Back-nav fix (§19.1) confirmed present in template — not re-applied.
  [skip card MN id: already applied]
  [skip detail MN id: already applied]
v6 fixes confirmed in generated output (scroll restoration + evidence wrap).
v7 fix confirmed in generated output (lean code block wrap).
U1 MOUNT_EXPECT: {'explore': {'sel': '.card', 'count': 63}, 'journey': {'sel': '.guided-path', 'count': 3}, 'learn': {'sel': '[id^="learn-part"]', 'count': 3}, 'lean': {'sel': '.term', 'count': 4}, 'lab': {'sel': '.lab-card', 'count': 49}, 'ai': {'sel': '.ai-card', 'count': 14}, 'contribute': {'sel': '.contrib-card', 'count': 4}}
Monograph catalogue rows: 63 figures: 63
U2 decoder symbols: 148 videos: 0
WROTE generated-prototype-v37.html.tmp (2374496 bytes; 2344255 chars)
Checks:
  MN ids present: 63 / 63
  theorem->theorem edge present: True
  quarantine regex counts (must be 0): {'\\bNQE\\b': 0, 'Theorem\\s+8\\.7\\b': 0, 'Jensen\\s+stability': 0, 'Theorem\\s+8(?![.\\d])': 0, 'Nonlinear\\s+Quantum\\s+Extensions': 0, '\\bThm\\.?\\s*8\\.7\\b': 0}
  back-nav fix present: True
  detailOrigin occurrences: 8
MATHNET generated-HTML code/data test suite — MN-BL-02 (Cycle 4)
  html=generated-prototype-v37.html.tmp model=/home/hatch/workspace/commercial/mathnet/cycle24-work/v37-build/model/mathnet-model-v1.json
PASS R0 PROOFS/CONCEPTS/EDGES parse as JSON — proofs=list concepts=list edges=list
PASS R1 theorem count matches the model, MN- IDs match the model — 63 proofs, mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021', 'MN-THM-000022', 'MN-THM-000023', 'MN-THM-000024', 'MN-THM-000025', 'MN-THM-000026', 'MN-THM-000027', 'MN-THM-000028', 'MN-THM-000029', 'MN-THM-000030', 'MN-THM-000031', 'MN-THM-000032', 'MN-THM-000033', 'MN-THM-000034', 'MN-THM-000035', 'MN-THM-000036', 'MN-THM-000037', 'MN-THM-000038', 'MN-THM-000039', 'MN-THM-000040', 'MN-THM-000041', 'MN-THM-000042', 'MN-THM-000043', 'MN-THM-000044', 'MN-THM-000045', 'MN-THM-000046', 'MN-THM-000047', 'MN-THM-000048', 'MN-THM-000049', 'MN-THM-000050', 'MN-THM-000051', 'MN-THM-000052', 'MN-THM-000053', 'MN-THM-000054', 'MN-THM-000055', 'MN-THM-000056', 'MN-THM-000057', 'MN-THM-000058', 'MN-THM-000059', 'MN-THM-000060', 'MN-THM-000061', 'MN-THM-000062', 'MN-THM-000063'], model=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021', 'MN-THM-000022', 'MN-THM-000023', 'MN-THM-000024', 'MN-THM-000025', 'MN-THM-000026', 'MN-THM-000027', 'MN-THM-000028', 'MN-THM-000029', 'MN-THM-000030', 'MN-THM-000031', 'MN-THM-000032', 'MN-THM-000033', 'MN-THM-000034', 'MN-THM-000035', 'MN-THM-000036', 'MN-THM-000037', 'MN-THM-000038', 'MN-THM-000039', 'MN-THM-000040', 'MN-THM-000041', 'MN-THM-000042', 'MN-THM-000043', 'MN-THM-000044', 'MN-THM-000045', 'MN-THM-000046', 'MN-THM-000047', 'MN-THM-000048', 'MN-THM-000049', 'MN-THM-000050', 'MN-THM-000051', 'MN-THM-000052', 'MN-THM-000053', 'MN-THM-000054', 'MN-THM-000055', 'MN-THM-000056', 'MN-THM-000057', 'MN-THM-000058', 'MN-THM-000059', 'MN-THM-000060', 'MN-THM-000061', 'MN-THM-000062', 'MN-THM-000063']
PASS R2 0 quarantine matches (NQE / Theorem 8.7 / Jensen stability / Theorem 8 / Nonlinear Quantum Extensions / Thm 8.7, regex-scoped) — counts={'\\bNQE\\b': 0, 'Theorem\\s+8\\.7\\b': 0, 'Jensen\\s+stability': 0, 'Theorem\\s+8(?!\\.\\d|\\d)': 0, 'Nonlinear\\s+Quantum\\s+Extensions': 0, '\\bThm\\.?\\s*8\\.7\\b': 0} self_test=True
PASS R3 edges count matches model, all endpoints resolve — 160 edges in page, 160 in model, unresolved=[], field errors=[]
PASS R3b theorem->theorem edge sqrt2 -> pythagoras present — model theorem->theorem edges=76
PASS R4 evidence 5 rows per proof, labels + values match model — 63 proofs x 5 rows, values match model
PASS R5 back-nav + scroll-restoration code present (code-presence only, not a rendering check) — 11 needles present
PASS R6 lean code-block wrapping CSS present (.term pre) (code-presence only) — rule=found
PASS R6b evidence-cell wrapping CSS present (td.note) (code-presence only) — rule=found
PASS R7 footer model counts match the model — footer=('63', '98', '160', '76', '84', '85') expected=(63, 98, 160, 76, 84, 85); 'Data model:' paragraphs=1 (must be 1)
PASS R8 LEVELS visit arrays + POS (parsed) contain all theorem legacy ids — POS ids=['am-gm', 'angle-sum', 'archimedean', 'banach-fixed-point', 'basel-problem', 'bernoulli-inequality', 'bertrand', 'bezout', 'binomial', 'bolzano-weierstrass', 'british-flag', 'cantor', 'cauchy-schwarz', 'cayley-hamilton', 'ceva', 'chebyshev-bounds', 'completeness', 'crt', 'dirichlet-theorem', 'division-algorithm', 'euclid-lemma', 'euler', 'euler-criterion', 'euler-product', 'evt', 'exp-limit', 'fermat', 'fermat-last-theorem', 'flt-four', 'four-squares', 'fta', 'fundamental-theorem-of-algebra', 'fundamental-theorem-of-calculus', 'geom-sum', 'harmonic', 'heine-cantor', 'heron', 'ivt', 'lagrange-group', 'mvt', 'pigeonhole', 'poincare-conjecture-3d', 'prime-number-theorem', 'prime-reciprocals', 'primes', 'ptolemy', 'pythagoras', 'quadratic-reciprocity', 'rank-nullity', 'rational-root', 'riemann-hypothesis', 'rolle', 'schroeder-bernstein', 'sqrt-p', 'sqrt2', 'squeeze', 'sum', 'sum-two-squares', 'taylor-remainder', 'thales-theorem', 'weil-conjectures', 'well-ordering', 'wilson'] visit ids=['am-gm', 'angle-sum', 'archimedean', 'banach-fixed-point', 'basel-problem', 'bernoulli-inequality', 'bertrand', 'bezout', 'binomial', 'bolzano-weierstrass', 'british-flag', 'cantor', 'cauchy-schwarz', 'cayley-hamilton', 'ceva', 'chebyshev-bounds', 'completeness', 'crt', 'dirichlet-theorem', 'division-algorithm', 'euclid-lemma', 'euler', 'euler-criterion', 'euler-product', 'evt', 'exp-limit', 'fermat', 'fermat-last-theorem', 'flt-four', 'four-squares', 'fta', 'fundamental-theorem-of-algebra', 'fundamental-theorem-of-calculus', 'geom-sum', 'harmonic', 'heine-cantor', 'heron', 'ivt', 'lagrange-group', 'mvt', 'pigeonhole', 'poincare-conjecture-3d', 'prime-number-theorem', 'prime-reciprocals', 'primes', 'ptolemy', 'pythagoras', 'quadratic-reciprocity', 'rank-nullity', 'rational-root', 'riemann-hypothesis', 'rolle', 'schroeder-bernstein', 'sqrt-p', 'sqrt2', 'squeeze', 'sum', 'sum-two-squares', 'taylor-remainder', 'thales-theorem', 'weil-conjectures', 'well-ordering', 'wilson'] legacy=['am-gm', 'angle-sum', 'archimedean', 'banach-fixed-point', 'basel-problem', 'bernoulli-inequality', 'bertrand', 'bezout', 'binomial', 'bolzano-weierstrass', 'british-flag', 'cantor', 'cauchy-schwarz', 'cayley-hamilton', 'ceva', 'chebyshev-bounds', 'completeness', 'crt', 'dirichlet-theorem', 'division-algorithm', 'euclid-lemma', 'euler', 'euler-criterion', 'euler-product', 'evt', 'exp-limit', 'fermat', 'fermat-last-theorem', 'flt-four', 'four-squares', 'fta', 'fundamental-theorem-of-algebra', 'fundamental-theorem-of-calculus', 'geom-sum', 'harmonic', 'heine-cantor', 'heron', 'ivt', 'lagrange-group', 'mvt', 'pigeonhole', 'poincare-conjecture-3d', 'prime-number-theorem', 'prime-reciprocals', 'primes', 'ptolemy', 'pythagoras', 'quadratic-reciprocity', 'rank-nullity', 'rational-root', 'riemann-hypothesis', 'rolle', 'schroeder-bernstein', 'sqrt-p', 'sqrt2', 'squeeze', 'sum', 'sum-two-squares', 'taylor-remainder', 'thales-theorem', 'weil-conjectures', 'well-ordering', 'wilson']
PASS R8b no duplicate MN- IDs or proof ids — mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021', 'MN-THM-000022', 'MN-THM-000023', 'MN-THM-000024', 'MN-THM-000025', 'MN-THM-000026', 'MN-THM-000027', 'MN-THM-000028', 'MN-THM-000029', 'MN-THM-000030', 'MN-THM-000031', 'MN-THM-000032', 'MN-THM-000033', 'MN-THM-000034', 'MN-THM-000035', 'MN-THM-000036', 'MN-THM-000037', 'MN-THM-000038', 'MN-THM-000039', 'MN-THM-000040', 'MN-THM-000041', 'MN-THM-000042', 'MN-THM-000043', 'MN-THM-000044', 'MN-THM-000045', 'MN-THM-000046', 'MN-THM-000047', 'MN-THM-000048', 'MN-THM-000049', 'MN-THM-000050', 'MN-THM-000051', 'MN-THM-000052', 'MN-THM-000053', 'MN-THM-000054', 'MN-THM-000055', 'MN-THM-000056', 'MN-THM-000057', 'MN-THM-000058', 'MN-THM-000059', 'MN-THM-000060', 'MN-THM-000061', 'MN-THM-000062', 'MN-THM-000063']
PASS R9 footer latest Lean re-run matches latest.json exactly (result + run file + run_finished_utc + sha prefix; banner iff FAIL/ERROR with result + timestamp + wording; FAIL banner only when no proof still claims verified and no formalised proof's dim3 is still present; footer note iff not PASS) — footer shows PASS — run-20261217T005239557293Z.json (2026-12-17T00:52:39.557185+00:00, sha 878868e51daf…); banner absent with result wording; footer note absent as required for PASS
PASS R10 checkTag matches the model (lean iff formal Lean verification present, else none) — 63 proofs, checkTag derived from dim3
PASS R11 emitted JavaScript parses (node --check on <script> + JSON parse of data blocks) — node --check OK (2 script block(s))
PASS R12 hero + Lean Centre + ticker/trust copy derived from the model (counts, evidence depth, last verification, manifesto verbatim, avatar once, VerifyClassics examples, axiom audit, run date) — 63 theorems, 63 formalised, 80 formal proofs
PASS R13 desktop graph geometry (LAYOUT glyph boxes + 2-unit margin, zero curve crossings, >=11px titles at 804px, canvas paint order labels last) — counts={'a_outside': 0, 'b_overlap': 0, 'c_core': 0, 'd_edge_label': 0, 'e_edge_overlap': 0, 'f_curve_crossings': 59}; archimedean->c-contra crosses angle-sum; archimedean->c-contra crosses poincare-conjecture-3d; bernoulli-inequality->c-induct crosses riemann-hypothesis; binomial->c-induct crosses bezout; cayley-hamilton->c-linalg crosses c-prime
PASS R14 graph + inspector interactivity present (canvas, mirror keyboard list, cones, pin-path, 7 tabs, levels, query box, filters) — 57 fragments + 7 tabs + levels ok
PASS R15 field-filter parity (options derived from the model: set equality, "All areas" first, model == page, both selects agree) — 63 fields, options == model fields ['Number theory', 'Algebra & series', 'Geometry', 'Combinatorics', 'Set theory & logic', 'Analysis']
PASS R16 narrow portrait layout (zero hard geometry violations, >=11px titles at 350px, aspect-fit stage, scroll pass-through) — counts={'a_outside': 0, 'b_overlap': 0, 'c_core': 0, 'd_edge_label': 0, 'e_edge_overlap': 0, 'f_curve_crossings': 127}; archimedean->c-contra crosses c-cont; archimedean->c-contra crosses flt-four; archimedean->c-contra crosses primes; banach-fixed-point->c-cont crosses prime-number-theorem; banach-fixed-point->c-cont crosses primes
PASS R17 Research Lab segregation + honesty (disjoint ids, counts exclude preprints, banner verbatim, per-item chips + statements, quarantine regexes, RL-036 failure stated) — 49 preprints, 6 with Lean bundles, 0 human-refereed
PASS R18 AI/SI Breakthroughs guards (schema, two distinct sources, status enum, sourced numbers, Banzai bubbles verbatim, segregation, no proof language) — 14 breakthroughs, bubbles verbatim, sources linked
PASS R19 six-layer evidence derivations recomputed (layers, strength, depth, gate, ticker/trust) — 63 theorems recomputed, ticker/trust match
PASS R20 Established gate integrity in rendered data — gate counts {'ESTABLISHED': 63, 'UNDER_CHALLENGE': 0, 'NOT_ESTABLISHED': 0}
PASS R21 graph structural contract + cones vs Python BFS + concept-link hierarchy (Cycle 24 Inc 3) — cones + pin rows match BFS
PASS R22 View-in-Lean links pinned + Lean Centre queue — 84 queue rows, all permalinks pinned
PASS R23 query engine catalogue + Node suites + queue embed + Inc 3 derived resolution (Cycle 24 Inc 3) — catalogue + 6 Node suites pass; every theorem resolves from an unaccented query; qLandmarks/qKnockout agree with the graph
PASS R24 light-mode WCAG AA contrast + toggle persistence — all light pairs >= 4.5
PASS R25 Cycle 21 Part A live-test fix bundle — focus/search/refit/hash/evidence/redraw/copy guards pass
PASS R26 Cycle 22 paths/clusters/polish bundle — stepper+clusters+companion pass; synthetic30 f={'desktop': 57, 'narrow': 153}
PASS R27 Cycle 22 live-fix init-order counter/cluster refresh contract — counter/chips/mirror consistent pre+post init, toggles/search/filter refresh, deferred layout ok
PASS R28a knockout blast radius == model BFS + caveat + collapse-all (Cycle 23) — JS blastRadius matches Python BFS for bezout=22, completeness=14, cantor=0, well-ordering=24, c-contra=39, c-div=26, sqrt2=1, fta=11
PASS R28b proof route comparator data + badge honesty (Cycle 23) — routes == model proofs for all theorems (31 multi-route), verified flags re-derived, badge strings + WS-D checker pass
PASS R28c Beginner's Guide Learn: symbol coverage, example occurrence, links, truth bar (Cycle 23) — 93 model symbols covered, 151 theorem links resolve, examples occur, negation intact, exercise arithmetic recomputed
PASS R28d L4 attestation rule: shipped tree cannot self-certify (Cycle 23) — example attestation unconfirmed, L4 present only for 4 community-certified landmark(s) (absent for all other theorems), replay script + break-tests pass
PASS R29 copyright/licence footer + Contribute form + truth bar (Cycle 24 Inc 1) — footer copyright/public-math notice verbatim, Contribute form URL + terms present, zero affirmative 'human checked' claims
PASS R30 community-certification L3/L4 honesty + RH deepening + pilot-title ban + route-card strip (Cycle 24 Inc 2-3) — 4 community theorems carry the not-locally-checked boundary; RH L3 verified fragments present; zero affirmative 'human checked' in RH L3
PASS R31 Batch A honesty fragments + citation + tab cue + glossary (Cycle 24 Inc 3) — six Batch A honesty notes verbatim; citation format exact; tab fade + Inc 3 glossary present
PASS R32 Inc 4 honesty fragments + Banzai cut-out (Cycle 24 Inc 4) — PNT/Dirichlet honesty notes verbatim; Banzai is the transparent cut-out (no white box, no plate)
PASS R34 Theme Increment integrity (Cycle 24 Theme) — Observatory tokens pinned, offline, reduced-motion, micro-arcs/orbits from model data, layout untouched
LOADMAX load1max=1.37 cores=4 (R35 harness run)
PASS R35 load-time execution guard (Cycle 24 Theme live-check fix) — page executes clean (0 pageerrors, every card/chip/link lands, filters+Ask+deep links ok); weight 2374496B of 2600000B budget (headroom 225504B); perf settle=578ms firstPaint=228ms tab=90ms detail=182ms frame=4.97ms
PASS R36 design-token integrity (Revamp U1) — strict inventory 0 unallowlisted (sources + compiled); contrast v2 pass; Lab quarantine dashed amber, zero cyan/phosphor; grid alpha <=0.04; backdrop rationed
PASS R37 navigation shell geometry (Revamp U1) — bottom bar 4x48px + 8px gaps + 72px clearance; rail single-row 5-item incl. Full Map at 768/901/960/1280 (+10% labels); More sheet 8 / popover 7; every destination <=2 taps
PASS R43 scroll-reachability occlusion invariants (RSI-49 v2) — clearance 72px >= bar 66px; toolbar never fixed; mirror sr-only 1px; footer cleared (adjudicated invariants)
LOADMAX load1max=2.28 cores=4 (R40 median-of-3 window)
PASS R40 performance engine structure (Revamp U1) — islands inert + sections empty; total 2374496B <= 2,450,000B (Gemini GO v33 re-pin); critical-path 1828946B <= 2,150,000B (two methods agree); anchors resolve over DOM+islands; perf medians of 3 inside hard spec {'parseMs': 35, 'evalMs': 111, 'firstPaintMs': 204, 'settleMs': 542, 'tabSwitchMaxMs': 64, 'tabSwitchFirstChunkMs': 64, 'tabSwitchFullMountMs': 66, 'searchLatencyMs': 9, 'detailOpenMaxMs': 228, 'frameAvgMs': 4.216666666666667, 'loadMax1': 2.28}
PASS R40-IDX boot indexes recomputed (Revamp U1) — adjacency/cones/depth/facets/era/tokenIndex exactly match independent Python recomputation from the model
PASS R38 Layered Proof Sheet (Revamp U2) — sheet Big Idea->Watch->Dial->Formal; Trust Pill + decoder + drawer present; 7-tab inspector retired; paused Home markup absent; Full Map button visible
PASS R39 Local Constellation parity (Revamp U2) — Built on/Current/Unlocks + Knockout caveat + Pin-a-Path consume U1 indexes; Bézout cone 22 recomputed from model dependencies
PASS R42 Watch-the-proof locks (Revamp U2) — data-videos [] (Option A: hosting unauthorised); slot + renderer locks present; zero cards, zero dead buttons
PASS R47 Monograph Phase 1 (v30) — catalogue 42 model-order rows; masthead/ledger/facets; no observatory; Banzai excluded from header+catalogue; figures provenance/alt/SVG; print stylesheet
PASS R48 Monograph Phase 2 + fixes + Tier 1 figures (v31) — light default + explicit toggle; serif title; bottom nav parity; axioms table; Lab/Verification restyle; 6 Tier 1 figures
PASS R49 Monograph Phase 3 + Tier 2 figures (v32) — Briefings/Learn mastheads + derived ledgers; hairline/serif CSS; no Banzai/observatory chrome; 11 Tier 2 exact figures, registry 63 unique
PASS R50 Lab49 Established51 Weil StudySheet print figures — Lab 49 unrefereed + RL-038 fix; Established 51 (Weil, Betti excluded); figures 51/51; blueprint palette + rain alphas; print exact values + light cascade; Study Sheet guarded print
PASS R51 v35 lossless string interning — table 749 strings, 2361 refs, saving 263845B vs uninterned PROOFS; expansion sentinel-free, counts unchanged

RESULT: ALL CHECKS PASS
SHIPPED generated-prototype-v37.html
Generated-HTML test suite (MN-BL-02) PASS on generated output.


Re-audit ask: stamp UPLOAD CLEARED YES/NO exact SHA 86271753dad19dea5992f2dc2d44e903d0f4d5660310810eec26564ca42a36a6 marker v37-137642043503 counts 63/49, with explicit cap ruling 59/127. No push/share without Jake taps. £0.