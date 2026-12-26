#!/usr/bin/env python3
"""MATHNET six-layer evidence derivation (Cycle 20).

Implements Gemini's Cycle 20 audit Part 2(a) exactly:

  L1 Classical / Literature Proof — main proof's
     established_proof_in_literature == "present" AND >= 2 distinct
     source parties among the theorem's status_sources (the T3 rule).
     A peer_reviewed_publication == "present" is shown as an L1
     sub-badge, never a hidden score bonus.
  L2 Structured Modern Proof — main proof has >= 2 steps, documented
     common misconceptions (mistakes non-empty) and a logical
     ancestry (ancestry_logical non-empty).
  L3 Machine Formal Verification — formal_lean_verification ==
     "present" AND the formal proof's latest verification run is a
     PASS (T6a/T6b/T14 bind the records; this module reads them).
  L4 Independent Re-Verification — present ONLY via one of two
     routes (Cycle 23, MN-BL-11):
     (a) Attestation route: a qualifying independent-replay
         attestation in model/attestations/ATT-*.json covers this
         theorem's main formal declaration. Qualifying means ALL
         of: schema_version 1, attestation_type
         "independent_lean_replay", result "PASS",
         independent_party_confirmed true WITH confirmed_by and
         confirmed_at recorded, verify_file_sha256 equal to the
         model's pinned environment.verify_file_sha256,
         mathlib_rev equal to the model's pinned revision,
         declarations_checked consistent with the axioms map, and
         the axioms map containing the theorem's
         mathlib_declaration with axioms a subset of
         {propext, Classical.choice, Quot.sound} (no sorryAx).
         Attestations are produced by scripts/independent_verify.sh;
         the script always writes independent_party_confirmed
         false — confirmation is a separate, out-of-band human
         act (see model/attestations/README.md). Runs by MATHNET's
         own builders (Muse, Gemini) never qualify.
     (b) Legacy record route: the theorem record carries
         independent_reverification.status == "present" with a
         non-empty note AND a named external party (one of the
         attestation_ref / second_assistant / external_party
         fields). An unnamed claim earns nothing.
     Until one route is satisfied the layer is absent for every
     theorem. A second textbook exposition is L1, never L4.
  L5 Computational Verification — the pinned run_comp_checks.py run
     (model/comp-checks-run.json) reports "pass" for the theorem.
     "not_applicable" is an allowlisted honest state (Cantor only,
     L5_NOT_APPLICABLE_ALLOWLIST below): a not_applicable claim for
     any other theorem derives absent, never a renormalised score
     (Cycle 20b, Gemini Cycle 20 verdict Q2).
  L6 Community Challenge Log — the theorem's challenge_log record:
     open with 0 unresolved critical challenges earns the layer;
     >= 1 independent human review earns the second half.

Established gate (generator-enforced): L1 + L2 + L3 present AND
L6.open_critical_challenges == 0. A theorem with open critical
challenges is UNDER_CHALLENGE (amber, not counted as Established).
A theorem failing L1/L2/L3 must not be rendered as Established at
all — the generator refuses the build.

Evidence Strength (deterministic 0-100): L1 20, L2 15, L3 25,
L4 20, L5 10, L6 5 (open, 0 challenges) + 5 (>=1 human review).
If L5 is not_applicable the score renormalises:
round_half_up(earned / 90 * 100), so transfinite theorems are
never penalised for a layer that cannot apply.

Layer Depth k/6 counts present layers (L6 counts present when the
log is open; L5 not_applicable does not count — Cantor is 4/6,
shown honestly with its not-applicable note).

This module is imported by build_prototype.py. test_prototype.py
R19 re-derives everything independently (house rule: guards never
import the code they check).
"""

import json
from pathlib import Path

LAYER_WEIGHTS = {"L1": 20, "L2": 15, "L3": 25, "L4": 20, "L5": 10,
                 "L6": 10}  # L6 = 5 + 5, see derive_layers

LAYER_NAMES = {
    "L1": "Classical / literature proof",
    "L2": "Structured modern proof",
    "L3": "Machine formal verification (Lean)",
    "L4": "Independent re-verification",
    "L5": "Computational instance checks",
    "L6": "Community challenge log",
}

# L5 not_applicable allowlist (Cycle 20b, Gemini Cycle 20 verdict
# Q2): renormalising the Evidence Strength score for a missing L5
# is honest ONLY where finite instance testing cannot apply in
# principle. The allowlist is explicit and justified per theorem;
# test_model T16 enforces the same allowlist on the model records
# and test_prototype R12/R19 mirror this derivation. Adding an
# entry requires a recorded justification here AND in the
# theorem's computational_checks note/detail.
L5_NOT_APPLICABLE_ALLOWLIST = {
    "MN-THM-000013": (
        "Transfinite set-theoretic statement: Cantor's theorem "
        "quantifies over arbitrary sets and their power sets, so "
        "no finite instance test can check it; a finite test "
        "would test a different (finite) statement. Coverage is "
        "L1 + L2 + L3 (Lean, zero axioms)."),
    "MN-THM-000032": (
        "Universal statement over all nontrivial zeros of ζ "
        "in ℂ: no exact finite instance procedure exists "
        "(zero locations are not exactly decidable); finite "
        "zero computations and Robin/Schoenfeld instance "
        "checks verify different (finite / equivalent-theorem) "
        "statements and are recorded under those theorems. "
        "Coverage is L1 + L2 (architecture) + L3 (community "
        "certification) + L4."),
    "MN-THM-000051": (
        "Universal statement over arbitrary smooth proper "
        "varieties of all dimensions d over all finite "
        "fields F_q: no exact finite instance procedure "
        "decides it, and checking finitely many varieties "
        "verifies a different (finite) statement. Coverage "
        "is L1 + L2 + L3 (LeanEval community certification, "
        "not MATHNET-local replay) + L4 (partial)."),
    "MN-THM-000034": (
        "Universal topological statement over arbitrary "
        "closed simply connected 3-manifolds: no exact "
        "finite instance procedure in MATHNET's comp-check "
        "sense decides homeomorphism to S³ for arbitrary "
        "manifolds, and checking finitely many "
        "triangulations verifies a different (finite) "
        "statement. Coverage is L1 + L2 + L3 (community "
        "certification) + L4."),
    "MN-THM-000095": (
        "Universal statement over arbitrary index types and "
        "topological spaces (Tychonoff): no exact finite "
        "instance procedure decides compactness of arbitrary "
        "(possibly uncountable) products, and checking finite "
        "products verifies a different (finite) statement. "
        "Coverage is L1 + L2 + L3 (Lean, standard axioms)."),
}

# Proof-technique filter buckets (Gemini audit Part 2(b)3). The map
# is explicit per theorem (legacy_id -> bucket) so the bucketing is
# a recorded judgement, never a keyword guess. R19 asserts every
# theorem is mapped and every bucket is in TECHNIQUE_BUCKETS.
TECHNIQUE_BUCKETS = (
    "Contradiction", "Induction", "Direct / Constructive",
    "Counting / Combinatorial", "Modular / Algebraic",
    "Geometric", "Diagonalisation",
)
TECHNIQUE_BUCKET = {
    "primes": "Direct / Constructive",      # Euclid's construction
    "sqrt2": "Contradiction",               # parity contradiction
    "sum": "Induction",
    "pythagoras": "Geometric",
    "fta": "Contradiction",                 # minimal counterexample
    "euclid-lemma": "Modular / Algebraic",  # gcd case argument
    "bezout": "Direct / Constructive",      # extended Euclid builds x,y
    "fermat": "Modular / Algebraic",        # residue permutation
    "angle-sum": "Geometric",
    "geom-sum": "Modular / Algebraic",      # telescoping algebra
    "pigeonhole": "Counting / Combinatorial",
    "binomial": "Induction",                # main route (Pascal)
    "cantor": "Diagonalisation",
    "harmonic": "Direct / Constructive",    # Oresme block bound
    "am-gm": "Direct / Constructive",       # square >= 0
    "ivt": "Direct / Constructive",         # completeness gives the point
    "wilson": "Modular / Algebraic",        # self-inverse residues
    "crt": "Direct / Constructive",         # Bézout mixture builds x
    "euler": "Modular / Algebraic",         # unit-group permutation
    "rational-root": "Modular / Algebraic", # divisibility of coefficients
    "cauchy-schwarz": "Direct / Constructive",  # discriminant argument
    "well-ordering": "Induction",            # induction gives least witness
    "division-algorithm": "Direct / Constructive",  # least remainder
    "completeness": "Direct / Constructive",  # cut/Cauchy construction
    "archimedean": "Contradiction",          # supremum argument
    "bolzano-weierstrass": "Direct / Constructive",  # bisection
    "sqrt-p": "Contradiction",               # prime-count parity contradiction
    "rolle": "Direct / Constructive",        # EVT + Fermat stationary point
    "mvt": "Direct / Constructive",          # tilts to Rolle
    "squeeze": "Direct / Constructive",      # epsilon bounds inherited
    "evt": "Direct / Constructive",          # supremum + BW subsequence
    "riemann-hypothesis": "Contradiction",   # Landau criterion excludes off-line zero (WS-I F2)
    "fermat-last-theorem": "Contradiction",  # Frey curve: modular (Wiles) vs non-modular (Ribet)
    "poincare-conjecture-3d": "Geometric",   # Ricci flow deformation to round metric
    "weil-conjectures": "Modular / Algebraic",  # ℓ-adic cohomology, Frobenius weights
    "fundamental-theorem-of-calculus": "Direct / Constructive",  # squeeze + constant difference
    "euler-product": "Direct / Constructive",  # geometric-series expansion via FTA
    "basel-problem": "Direct / Constructive",  # sine-product coefficient comparison
    "prime-reciprocals": "Direct / Constructive",  # log of Euler product diverges
    "chebyshev-bounds": "Counting / Combinatorial",  # T(x)/S(x) counting comparison
    "bertrand": "Counting / Combinatorial",  # Chebyshev theta counting forces a prime
    "prime-number-theorem": "Counting / Combinatorial",  # ψ/θ prime-weighing sharpened by analysis
    "dirichlet-theorem": "Modular / Algebraic",  # Dirichlet characters isolate the class
    "quadratic-reciprocity": "Modular / Algebraic",
    "sum-two-squares": "Modular / Algebraic",
    "four-squares": "Counting / Combinatorial",
    "flt-four": "Contradiction",
    "taylor-remainder": "Direct / Constructive",
    "exp-limit": "Direct / Constructive",
    "heine-cantor": "Direct / Constructive",
    "banach-fixed-point": "Direct / Constructive",
    "lagrange-group": "Counting / Combinatorial",
    "fundamental-theorem-of-algebra": "Direct / Constructive",
    "cayley-hamilton": "Modular / Algebraic",
    "rank-nullity": "Direct / Constructive",
    "schroeder-bernstein": "Direct / Constructive",
    "thales-theorem": "Geometric",
    "bernoulli-inequality": "Direct / Constructive",
    "british-flag": "Geometric",
    "ceva": "Geometric",
    "euler-criterion": "Modular / Algebraic",
    "heron": "Geometric",
    "ptolemy": "Geometric",
    "jensen-inequality": "Induction",
    "holder-inequality": "Direct / Constructive",
    "minkowski-inequality": "Direct / Constructive",
    "bessel-inequality": "Direct / Constructive",
    "spectral-theorem-hermitian": "Direct / Constructive",
    "halls-marriage-theorem": "Counting / Combinatorial",
    "inclusion-exclusion": "Counting / Combinatorial",
    "mobius-inversion": "Modular / Algebraic",
    "handshaking-lemma": "Counting / Combinatorial",
    "youngs-inequality-products": "Direct / Constructive",
    "law-of-cosines": "Geometric",
    "gauss-lemma-primitive-product": "Modular / Algebraic",
    "determinant-multiplicativity": "Modular / Algebraic",
    "de-moivre-theorem": "Induction",
    "bayes-theorem": "Direct / Constructive",
    "markov-inequality": "Direct / Constructive",
    "chebyshev-inequality": "Direct / Constructive",
    "liouville-theorem-complex": "Direct / Constructive",
    "eisenstein-criterion": "Modular / Algebraic",
    "vieta-formulas": "Modular / Algebraic",
    "orbit-stabilizer": "Counting / Combinatorial",
    "burnside-lemma": "Counting / Combinatorial",
    "sylow-first-existence": "Counting / Combinatorial",
    "abel-summation": "Modular / Algebraic",
    "halting-problem-undecidability": "Diagonalisation",
    "abel-ruffini-criterion-one-direction": "Induction",
    "galois-correspondence": "Modular / Algebraic",
    "central-limit-theorem-iid": "Direct / Constructive",
    "strong-law-of-large-numbers": "Direct / Constructive",
    "hahn-banach-normed-extension": "Direct / Constructive",
    "stone-weierstrass-real": "Direct / Constructive",
    "tychonoff-product-compactness": "Direct / Constructive",
    "holomorphic-implies-analytic": "Direct / Constructive",
    "stirling-formula": "Direct / Constructive",
    "irrationality-of-pi": "Contradiction",
    "minkowski-convex-body": "Counting / Combinatorial",
}


def round_half_up(x):
    """Deterministic rounding matching JS Math.round for x >= 0
    (Python's round() is banker's rounding; the app and the guard
    must agree bit-for-bit)."""
    return int(x + 0.5)


def main_proof(model, theorem_id):
    return next(p for p in model["proofs"]
                if p["theorem_id"] == theorem_id
                and p["route_class"] == "main")


def source_parties(model, theorem):
    srcs = {s["id"]: s for s in model["sources"]}
    return {srcs[s]["source_party"]
            for s in theorem.get("status_sources", []) if s in srcs}


def latest_run_result(model, formal):
    """Latest verification run's build_result for the formal proof
    ("success" on a PASS), or None. Mirrors test_model T6a's
    binding: runs are found via the formal proof's
    verification_logs, latest = last in mint order."""
    runs = {v["id"]: v for v in model["verification_runs"]}
    logs = [runs[r] for r in formal.get("verification_logs", [])
            if r in runs]
    if not logs:
        return None
    return logs[-1].get("build_result")


# --- L4 attestation machinery (Cycle 23, MN-BL-11) ----------------
# Attestations live in model/attestations/ATT-*.json and are
# produced by scripts/independent_verify.sh. The loader is
# fail-closed: a malformed attestation file RAISES (the build
# refuses) rather than being silently ignored — a broken
# attestation must be fixed or removed by a human, never skipped
# past. Qualification (whether an attestation earns L4 for a
# given theorem) is separate from loading: FAIL results,
# unconfirmed runs and stale SHAs load fine and simply do not
# qualify. See model/attestations/README.md for the full flow.
ATTESTATION_SCHEMA_VERSION = 1
ATTESTATION_TYPE = "independent_lean_replay"
ALLOWED_AXIOMS = frozenset({"propext", "Classical.choice",
                            "Quot.sound"})
DEFAULT_ATTESTATIONS_DIR = (Path(__file__).resolve().parent
                            / "attestations")
_ATTESTATION_REQUIRED_FIELDS = (
    "schema_version", "attestation_type", "verifier_identity",
    "independent_party_confirmed", "timestamp_utc",
    "verify_file_sha256", "mathlib_rev", "declarations_checked",
    "axioms", "result",
)


def _validate_attestation(data, source_label):
    """Structural validation of one attestation record. Raises
    ValueError on anything malformed (fail-closed). Returns a
    shallow copy tagged with _source_file. Qualification fields
    (confirmed_by / confirmed_at) are deliberately NOT required
    here: an attestation whose confirmation is incomplete loads
    and then fails to qualify, with the reason shown in the L4
    note — it does not break the build."""
    if not isinstance(data, dict):
        raise ValueError(
            f"{source_label}: attestation is not a JSON object")
    for field in _ATTESTATION_REQUIRED_FIELDS:
        if field not in data:
            raise ValueError(
                f"{source_label}: attestation missing required "
                f"field {field!r}")
    if data["schema_version"] != ATTESTATION_SCHEMA_VERSION:
        raise ValueError(
            f"{source_label}: unknown attestation schema_version "
            f"{data['schema_version']!r} (this build understands "
            f"version {ATTESTATION_SCHEMA_VERSION} only)")
    if data["attestation_type"] != ATTESTATION_TYPE:
        raise ValueError(
            f"{source_label}: unknown attestation_type "
            f"{data['attestation_type']!r} (expected "
            f"{ATTESTATION_TYPE!r})")
    if not isinstance(data["independent_party_confirmed"], bool):
        raise ValueError(
            f"{source_label}: independent_party_confirmed must "
            f"be true or false, got "
            f"{data['independent_party_confirmed']!r}")
    if not isinstance(data["declarations_checked"], int) \
            or isinstance(data["declarations_checked"], bool):
        raise ValueError(
            f"{source_label}: declarations_checked must be an "
            f"integer, got {data['declarations_checked']!r}")
    axioms = data["axioms"]
    if not isinstance(axioms, dict):
        raise ValueError(
            f"{source_label}: axioms must be an object mapping "
            f"declaration names to axiom lists")
    for decl, ax_list in axioms.items():
        if not isinstance(ax_list, list) or not all(
                isinstance(a, str) for a in ax_list):
            raise ValueError(
                f"{source_label}: axioms[{decl!r}] must be a "
                f"list of axiom name strings")
    record = dict(data)
    record["_source_file"] = source_label
    return record


def load_attestations(attestations_dir=None):
    """Load every ATT-*.json attestation from a directory
    (default: model/attestations/ beside this file). Files not
    matching ATT-*.json (README.md etc.) are ignored. A missing
    directory yields no attestations. Malformed JSON, an unknown
    schema_version or any structural defect raises ValueError —
    attestations are never silently ignored."""
    directory = (Path(attestations_dir)
                 if attestations_dir is not None
                 else DEFAULT_ATTESTATIONS_DIR)
    if not directory.is_dir():
        return []
    records = []
    for path in sorted(directory.glob("ATT-*.json")):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError,
                json.JSONDecodeError) as exc:
            raise ValueError(
                f"{path.name}: malformed attestation JSON "
                f"({exc}) — fix or remove the file; the build "
                f"refuses to guess") from exc
        records.append(_validate_attestation(data, path.name))
    return records


def _resolve_attestations(attestations):
    """Normalise the attestations argument accepted by
    derive_layers / collection_stats: None loads the default
    directory; a str/Path loads that directory; a list of dicts
    is validated in place (each record keeps its _source_file
    if it carries one). Anything else raises TypeError."""
    if attestations is None:
        return load_attestations()
    if isinstance(attestations, (str, Path)):
        return load_attestations(attestations)
    if isinstance(attestations, list):
        resolved = []
        for i, record in enumerate(attestations):
            label = (record.get("_source_file")
                     if isinstance(record, dict) else None) \
                or f"<in-memory attestation {i}>"
            resolved.append(_validate_attestation(record, label))
        return resolved
    raise TypeError(
        "attestations must be None, a directory path, or a list "
        f"of attestation dicts; got {type(attestations).__name__}")


def _attestation_blockers(att, model, declaration):
    """Why attestation `att` does not earn L4 for `declaration`
    (the theorem's main mathlib_declaration, or None). An empty
    list means the attestation qualifies for this theorem. The
    per-theorem binding is the axioms map: a collection-wide
    replay earns L4 only for the declarations it actually
    checked with clean axioms."""
    blockers = []
    if att.get("result") != "PASS":
        blockers.append(
            f"result is {att.get('result')!r}, not PASS")
    if att.get("independent_party_confirmed") is not True:
        blockers.append("independence not confirmed "
                        "(independent_party_confirmed is false)")
    elif not (isinstance(att.get("confirmed_by"), str)
              and att["confirmed_by"].strip()) \
            or not (isinstance(att.get("confirmed_at"), str)
                    and att["confirmed_at"].strip()):
        blockers.append("confirmation incomplete "
                        "(confirmed_by/confirmed_at missing)")
    env = model.get("environment") or {}
    pinned_sha = env.get("verify_file_sha256")
    if not pinned_sha:
        blockers.append("model records no pinned "
                        "verify_file_sha256 to match against")
    elif att.get("verify_file_sha256") != pinned_sha:
        blockers.append("verify-file SHA-256 mismatch (the "
                        "replay ran on a different "
                        "VerifyClassics.lean than the model pins)")
    pinned_rev = env.get("mathlib_rev")
    if pinned_rev and att.get("mathlib_rev") != pinned_rev:
        blockers.append("Mathlib revision mismatch (the replay "
                        "ran against a different Mathlib than "
                        "the model pins)")
    axioms = att.get("axioms") or {}
    if att.get("declarations_checked") != len(axioms):
        blockers.append("declarations_checked is inconsistent "
                        "with the axioms map")
    if declaration is None:
        blockers.append("theorem has no formal declaration for "
                        "an attestation to cover")
    elif declaration not in axioms:
        blockers.append(f"declaration {declaration} not covered "
                        f"by the replay")
    else:
        ax_set = set(axioms[declaration])
        if "sorryAx" in ax_set:
            blockers.append(f"{declaration} depends on sorryAx")
        extra = sorted(ax_set - ALLOWED_AXIOMS)
        if extra:
            blockers.append(
                f"{declaration} uses non-standard axioms: "
                + ", ".join(extra))
    return blockers


def _derive_l4(model, theorem, formal, attestations):
    """L4 for one theorem (Cycle 23 rule; see module docstring).
    `attestations` is a resolved list from
    _resolve_attestations."""
    declaration = formal["mathlib_declaration"] if formal else None
    qualifying = [a for a in attestations
                  if not _attestation_blockers(a, model,
                                               declaration)]
    if qualifying:
        # Most recent qualifying attestation carries the note.
        att = max(qualifying,
                  key=lambda a: (str(a.get("timestamp_utc", "")),
                                 a["_source_file"]))
        ax_list = att["axioms"][declaration]
        ax_text = (", ".join(ax_list) if ax_list
                   else "no axioms at all")
        return {
            "status": "present",
            "via": "attestation",
            "note": (
                f"Independent re-verification on record: "
                f"{att['verifier_identity']} replayed "
                f"VerifyClassics.lean against the pinned Mathlib "
                f"revision on {str(att['timestamp_utc'])[:10]} "
                f"(attestation {att['_source_file']}), confirmed "
                f"independent by {att['confirmed_by']} on "
                f"{str(att['confirmed_at'])[:10]}. The replay "
                f"covers {declaration} with standard axioms only "
                f"({ax_text})."),
            "attestation_file": att["_source_file"],
            "verifier_identity": att["verifier_identity"],
            "timestamp_utc": att["timestamp_utc"],
            "confirmed_by": att["confirmed_by"],
            "confirmed_at": att["confirmed_at"],
            "declaration": declaration,
            "axioms": list(ax_list),
        }

    reverify = theorem.get("independent_reverification") or {}
    party = next((reverify[k] for k in
                  ("attestation_ref", "second_assistant",
                   "external_party")
                  if isinstance(reverify.get(k), str)
                  and reverify[k].strip()), None)
    if reverify.get("status") == "present" and party \
            and (reverify.get("note") or "").strip():
        return {
            "status": "present",
            "via": "legacy_record",
            "note": reverify["note"],
            "external_party": party,
            "declaration": declaration,
        }

    note = ("Pending independent re-verification (MN-BL-11): no "
            "external party has yet re-run the Lean verification "
            "with a confirmed attestation, and no second proof "
            "assistant formalisation is on record. A turnkey "
            "replay script (scripts/independent_verify.sh) now "
            "exists so any external party can produce an "
            "attestation in one run; until a confirmed "
            "attestation covering this theorem's declaration is "
            "filed in model/attestations/, this layer stays "
            "absent. A second textbook exposition would be L1, "
            "not L4.")
    if reverify.get("status") == "present":
        note += (" An independent_reverification record claims "
                 "'present' but does not name the external party "
                 "(attestation_ref / second_assistant / "
                 "external_party) with a note, so it does not "
                 "earn the layer.")
    if attestations:
        reasons = sorted({
            b for a in attestations
            for b in _attestation_blockers(a, model, declaration)})
        files = ", ".join(a["_source_file"] for a in attestations)
        note += (f" Attestation file(s) on record: {files}; "
                 f"none qualifies for "
                 f"{declaration or 'this theorem'} ("
                 + "; ".join(reasons) + ").")
    return {
        "status": "absent",
        "via": None,
        "note": note,
        "declaration": declaration,
        "attestation_files": [a["_source_file"]
                              for a in attestations],
    }


def derive_layers(model, theorem, comp_run, attestations=None):
    """Six layers for one theorem. comp_run is the parsed
    comp-checks-run.json dict (or None if unavailable — L5 then
    derives absent, never present). attestations feeds L4: None
    loads model/attestations/, a path loads that directory, a
    list supplies records directly (see _resolve_attestations)."""
    resolved_attestations = _resolve_attestations(attestations)
    main = main_proof(model, theorem["id"])
    ev = main["evidence"]
    layers = {}

    parties = source_parties(model, theorem)
    l1 = (ev["established_proof_in_literature"]["value"] == "present"
          and len(parties) >= 2)
    layers["L1"] = {
        "status": "present" if l1 else "absent",
        "note": ev["established_proof_in_literature"]["note"],
        "parties": sorted(parties),
        "peer_reviewed": ev["peer_reviewed_publication"]["value"]
        == "present",
        "peer_reviewed_note": ev["peer_reviewed_publication"]["note"],
    }

    steps = len(main.get("proof") or [])
    l2 = (steps >= 2
          and bool((main.get("mistakes") or "").strip())
          and len(main.get("ancestry_logical") or []) >= 1)
    # Cycle 23 F5 (WS-I dossier): for a community-certified
    # formal proof the auto L2 note would overclaim a
    # human-followable structured proof. The recorded steps
    # are a sourced architecture of the formal proof.
    _fml_main = next((f for f in model["formal_proofs"]
                      if f["id"] == main.get("formalisation")), None)
    if (_fml_main or {}).get("verification_basis") \
            == "community_certification":
        if theorem.get("legacy_id") == "riemann-hypothesis":
            _l2_note = (
                f"Structured architecture of the formal proof in "
                f"{steps} sourced steps (Alpöge's Remark; Sernau "
                f"GUIDE/INDEX). This is a map of the Lean "
                f"formalisation, not a human-readable proof: no "
                f"complete human-readable proof exists yet and no "
                f"mathematician has read the formal proof through.")
        else:
            _l2_note = (
                f"Structured proof in {steps} steps following "
                f"the human-readable literature route recorded "
                f"in the proof steps, with documented common "
                f"misconceptions. The Lean formalisation "
                f"itself was verified by the external "
                f"community process (see L3), not type-checked "
                f"locally.")
    else:
        _l2_note = (f"Structured proof in {steps} steps with "
                    f"documented common misconceptions and a "
                    f"clickable logical ancestry "
                    f"({len(main.get('ancestry_logical') or [])} "
                    f"entries).")
    layers["L2"] = {
        "status": "present" if l2 else "absent",
        "note": _l2_note,
        "steps": steps,
    }

    formal = next((f for f in model["formal_proofs"]
                   if f["id"] == main.get("formalisation")), None)
    run_result = latest_run_result(model, formal) if formal else None
    l3 = (ev["formal_lean_verification"]["value"] == "present"
          and formal is not None
          and formal.get("verification_status") == "verified"
          and run_result == "success")
    _l3_basis = (formal or {}).get("verification_basis",
                                   "local_pipeline")
    layers["L3"] = {
        "status": "present" if l3 else "absent",
        "note": ev["formal_lean_verification"]["note"],
        "declaration": formal["mathlib_declaration"] if formal else None,
        "run_result": run_result,
        "basis": _l3_basis,
    }

    layers["L4"] = _derive_l4(model, theorem, formal,
                              resolved_attestations)

    comp = ((comp_run or {}).get("results") or {}).get(theorem["id"])
    if comp is None:
        layers["L5"] = {
            "status": "absent",
            "note": "No computational check run is on record for "
                    "this theorem.",
        }
    elif comp.get("status") == "not_applicable":
        if (theorem["id"] in L5_NOT_APPLICABLE_ALLOWLIST
                and (comp.get("note") or "").strip()):
            layers["L5"] = {"status": "not_applicable",
                            "note": comp.get("note", "")}
        else:
            # Unallowlisted (or unjustified) not_applicable: the
            # layer is absent and the score is NOT renormalised.
            layers["L5"] = {
                "status": "absent",
                "note": "Computational checks were marked "
                        "not_applicable without an allowlisted "
                        "justification (Cycle 20b Q2 guard); the "
                        "layer counts as absent.",
            }
    elif comp.get("status") == "pass":
        layers["L5"] = {
            "status": "present",
            "note": comp.get("summary", ""),
            "detail": comp.get("detail", ""),
            "honesty": comp.get("note", ""),
        }
    else:
        layers["L5"] = {
            "status": "absent",
            "note": "The latest computational check run did not pass "
                    "for this theorem.",
        }

    log = theorem.get("challenge_log") or {}
    challenges = int(log.get("open_critical_challenges", 0))
    reviews = int(log.get("independent_human_reviews", 0))
    layers["L6"] = {
        "status": "present" if log.get("log_status") == "open"
        else "absent",
        "open_critical_challenges": challenges,
        "independent_human_reviews": reviews,
        "entries": log.get("entries", []),
        "note": (f"Challenge log open: {reviews} independent human "
                 f"review(s), {challenges} open critical "
                 f"challenge(s)."),
    }
    return layers


def evidence_strength(layers):
    earned = 0
    if layers["L1"]["status"] == "present":
        earned += LAYER_WEIGHTS["L1"]
    if layers["L2"]["status"] == "present":
        earned += LAYER_WEIGHTS["L2"]
    if layers["L3"]["status"] == "present":
        earned += LAYER_WEIGHTS["L3"]
    if layers["L4"]["status"] == "present":
        earned += LAYER_WEIGHTS["L4"]
    if layers["L5"]["status"] == "present":
        earned += LAYER_WEIGHTS["L5"]
    if layers["L6"]["status"] == "present":
        if layers["L6"]["open_critical_challenges"] == 0:
            earned += 5
        if layers["L6"]["independent_human_reviews"] >= 1:
            earned += 5
    if layers["L5"]["status"] == "not_applicable":
        return round_half_up(earned / 90 * 100)
    return earned


def layer_depth(layers):
    return sum(1 for k in ("L1", "L2", "L3", "L4", "L5", "L6")
               if layers[k]["status"] == "present")


def established_gate(layers):
    """Returns (state, reason): state is ESTABLISHED,
    UNDER_CHALLENGE or NOT_ESTABLISHED."""
    missing = [k for k in ("L1", "L2", "L3")
               if layers[k]["status"] != "present"]
    if missing:
        return ("NOT_ESTABLISHED",
                "missing required layer(s): " + ", ".join(missing))
    if layers["L6"]["open_critical_challenges"] > 0:
        return ("UNDER_CHALLENGE",
                f"{layers['L6']['open_critical_challenges']} open "
                f"critical challenge(s) in the L6 log")
    return ("ESTABLISHED", "L1+L2+L3 present, 0 open challenges")


def foundational_depths(model):
    """depth(concept)=0; depth(t)=1+max(depth(prereq)) (Gemini
    audit Part 2(b)1). Prerequisites naming concepts count 0."""
    concepts = {c["id"] for c in model["concepts"]}
    theorems = {t["id"]: t for t in model["theorems"]}
    depth = {}

    def dep(tid, stack=()):
        if tid in depth:
            return depth[tid]
        if tid in stack:
            raise ValueError(f"prerequisite cycle at {tid}")
        t = theorems[tid]
        d = 1 + max(
            [0 if p in concepts else dep(p, stack + (tid,))
             for p in t.get("prerequisites", [])],
            default=0)
        depth[tid] = d
        return d

    return {t["id"]: dep(t["id"]) for t in model["theorems"]}


def collection_stats(model, comp_run, attestations=None):
    """Status-bar derivations: established count, mean depth,
    mean strength, last formal verification timestamp.
    attestations is resolved once and shared across theorems
    (see _resolve_attestations)."""
    resolved_attestations = _resolve_attestations(attestations)
    per = {}
    for t in model["theorems"]:
        layers = derive_layers(model, t, comp_run,
                               resolved_attestations)
        state, reason = established_gate(layers)
        per[t["id"]] = {
            "layers": layers,
            "strength": evidence_strength(layers),
            "depth": layer_depth(layers),
            "gate": state,
            "gate_reason": reason,
        }
    n = len(per)
    established = sum(1 for v in per.values()
                      if v["gate"] == "ESTABLISHED")
    mean_depth = sum(v["depth"] for v in per.values()) / n
    mean_strength = round_half_up(
        sum(v["strength"] for v in per.values()) / n)
    return {"per_theorem": per, "established": established,
            "mean_depth": mean_depth,
            "mean_strength": mean_strength}
