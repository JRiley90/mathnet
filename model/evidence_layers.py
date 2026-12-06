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
  L4 Independent Re-Verification — present ONLY when the theorem
     record carries independent_reverification.status == "present"
     (an external party's attestation or a second-assistant
     formalisation). Day-1: absent for every theorem (MN-BL-11).
     A second textbook exposition is L1, never L4.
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


def derive_layers(model, theorem, comp_run):
    """Six layers for one theorem. comp_run is the parsed
    comp-checks-run.json dict (or None if unavailable — L5 then
    derives absent, never present)."""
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
    layers["L2"] = {
        "status": "present" if l2 else "absent",
        "note": (f"Structured proof in {steps} steps with documented "
                 f"common misconceptions and a clickable logical "
                 f"ancestry ({len(main.get('ancestry_logical') or [])} "
                 f"entries)."),
        "steps": steps,
    }

    formal = next((f for f in model["formal_proofs"]
                   if f["id"] == main.get("formalisation")), None)
    run_result = latest_run_result(model, formal) if formal else None
    l3 = (ev["formal_lean_verification"]["value"] == "present"
          and formal is not None
          and formal.get("verification_status") == "verified"
          and run_result == "success")
    layers["L3"] = {
        "status": "present" if l3 else "absent",
        "note": ev["formal_lean_verification"]["note"],
        "declaration": formal["mathlib_declaration"] if formal else None,
        "run_result": run_result,
    }

    reverify = theorem.get("independent_reverification") or {}
    l4 = reverify.get("status") == "present"
    layers["L4"] = {
        "status": "present" if l4 else "absent",
        "note": (reverify.get("note") if l4 else
                 "Pending independent re-verification (MN-BL-11): no "
                 "external party has yet re-run the Lean verification "
                 "with a signed attestation, and no second proof "
                 "assistant formalisation is on record. A second "
                 "textbook exposition would be L1, not L4."),
    }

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


def collection_stats(model, comp_run):
    """Status-bar derivations: established count, mean depth,
    mean strength, last formal verification timestamp."""
    per = {}
    for t in model["theorems"]:
        layers = derive_layers(model, t, comp_run)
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
