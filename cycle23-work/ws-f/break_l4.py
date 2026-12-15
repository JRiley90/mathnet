#!/usr/bin/env python3
"""WS-F break-tests for the Cycle 23 L4 attestation rule.

Exercises model/evidence_layers.py L4 derivation against
synthetic attestations (in-memory lists and temp directories —
the real model/attestations/ is never written). Every case
asserts derive_layers / collection_stats outcomes. Exits 1 if
any case fails.

Run: python3 cycle23-work/ws-f/break_l4.py
"""

import copy
import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "model"))
import evidence_layers as el  # noqa: E402

MODEL = json.loads((ROOT / "model/mathnet-model-v1.json")
                   .read_text(encoding="utf-8"))
COMP = json.loads((ROOT / "model/comp-checks-run.json")
                  .read_text(encoding="utf-8"))
BASELINE = json.loads((ROOT / "cycle23-work/ws-f/baseline/"
                       "baseline-stats.json").read_text(
                           encoding="utf-8"))
REAL_ATT = json.loads((ROOT / "cycle23-work/ws-f/"
                       "test-attestation-repo-root.json")
                      .read_text(encoding="utf-8"))

RESULTS = []


def case(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print(f"{'PASS' if ok else 'FAIL'}  {name}"
          + (f" — {detail}" if detail else ""))


def theorem(legacy_id):
    return next(t for t in MODEL["theorems"]
                if t["legacy_id"] == legacy_id)


def layers_for(legacy_id, attestations, model=None):
    return el.derive_layers(model or MODEL, theorem(legacy_id),
                            COMP, attestations)


def synth(**overrides):
    """A qualifying attestation built from the real test-run
    attestation, confirmed by a fictional external party.
    The axioms map + verify-file SHA are refreshed from the
    current model so the fixture qualifies at any theorem
    count (Cycle 24 Inc 3: VerifyClassics changed and 10
    declarations were added; the stale Cycle 23 fixture
    correctly stopped qualifying)."""
    att = copy.deepcopy(REAL_ATT)
    axioms = {}
    for f in MODEL["formal_proofs"]:
        axioms[f["mathlib_declaration"]] = list(
            f.get("axioms_used") or [])
    att.update({
        "verifier_identity": "Dr Test External, Example University",
        "independent_party_confirmed": True,
        "confirmed_by": "MATHNET maintainers (break-test)",
        "confirmed_at": "2026-12-07T00:00:00Z",
        "timestamp_utc": "2026-12-06T23:00:00Z",
        "_source_file": "ATT-TEST.json",
        "verify_file_sha256":
            MODEL["environment"]["verify_file_sha256"],
        "mathlib_rev": MODEL["environment"]["mathlib_rev"],
        "axioms": axioms,
        "declarations_checked": len(axioms),
    })
    att.update(overrides)
    return att


def set_axioms(att, axioms):
    att["axioms"] = axioms
    att["declarations_checked"] = len(axioms)
    return att


def l4_present_count(attestations, model=None):
    stats = el.collection_stats(model or MODEL, COMP, attestations)
    return sum(1 for v in stats["per_theorem"].values()
               if v["layers"]["L4"]["status"] == "present"), stats


real_dir_before = sorted(
    p.name for p in (ROOT / "model/attestations").iterdir())

# --- Case 1: shipped example (confirmed=false) earns nothing ---
loaded = el.load_attestations()
case("1a loader reads shipped dir (ATT-EXAMPLE only)",
     [a["_source_file"] for a in loaded] == ["ATT-EXAMPLE.json"],
     f"loaded={[a['_source_file'] for a in loaded]}")
n, stats = l4_present_count(None)
case("1b example attestation -> L4 only via community certification (4 landmarks)", n == 4,
     f"present={n}")
case("1c stats identical to pre-change baseline",
     stats["established"] == len(MODEL["theorems"])
     and all(stats["per_theorem"][tid]["strength"]
             == BASELINE["per_theorem"][tid]["strength"]
             and stats["per_theorem"][tid]["depth"]
             == BASELINE["per_theorem"][tid]["depth"]
             for tid in BASELINE["per_theorem"]))
note1 = stats["per_theorem"]["MN-THM-000001"]["layers"]["L4"]["note"]
case("1d absent note names script + unconfirmed blocker",
     "scripts/independent_verify.sh" in note1
     and "ATT-EXAMPLE.json" in note1
     and "independence not confirmed" in note1)

# --- Case 2: qualifying attestation earns L4 ---
n, stats = l4_present_count([synth()])
case("2a confirmed PASS covering all -> L4 present for every theorem",
     n == len(MODEL["theorems"]),
     f"present={n}")
primes = stats["per_theorem"]["MN-THM-000001"]
base_primes = BASELINE["per_theorem"]["MN-THM-000001"]
case("2b primes strength +20 exactly, depth +1",
     primes["strength"] == base_primes["strength"] + 20
     and primes["depth"] == base_primes["depth"] + 1,
     f"{base_primes['strength']}->{primes['strength']}, "
     f"{base_primes['depth']}->{primes['depth']}")
cantor = stats["per_theorem"]["MN-THM-000013"]
case("2c Cantor renormalised: depth 4->5, strength 72->94",
     cantor["depth"] == 5 and cantor["strength"] == 94,
     f"depth={cantor['depth']} strength={cantor['strength']}")
case("2d established count unchanged (L4 not in gate)",
     stats["established"] == len(MODEL["theorems"]))
case("2e mean strength 95, mean depth (201+6*6)/40 derived",
     stats["mean_strength"] == 95
     and abs(stats["mean_depth"]
             - sum(v["depth"] for v in
                   stats["per_theorem"].values())
             / len(MODEL["theorems"])) < 1e-12,
     f"{stats['mean_strength']}, {stats['mean_depth']}")
l4p = primes["layers"]["L4"]
case("2f present note names verifier, file, confirmer; via set",
     l4p["via"] == "attestation"
     and "Dr Test External" in l4p["note"]
     and "ATT-TEST.json" in l4p["note"]
     and "MATHNET maintainers (break-test)" in l4p["note"]
     and l4p["declaration"] == "Nat.infinite_setOfPred_prime")

# --- Case 3: SHA mismatch ---
n, _ = l4_present_count([synth(verify_file_sha256="0" * 64)])
case("3 SHA mismatch -> local absent (community 4 remain)", n == 4)
note3 = layers_for("primes", [synth(verify_file_sha256="0" * 64)]
                   )["L4"]["note"]
case("3b note explains SHA mismatch", "SHA-256 mismatch" in note3)

# --- Case 4: FAIL result ---
n, _ = l4_present_count([synth(result="FAIL")])
case("4 result FAIL -> local absent (community 4 remain)", n == 4)

# --- Case 5: confirmation incomplete ---
att5 = synth()
del att5["confirmed_by"]
n, _ = l4_present_count([att5])
case("5a confirmed=true without confirmed_by -> local absent (community 4 remain)", n == 4)
note5 = layers_for("primes", [att5])["L4"]["note"]
case("5b note says confirmation incomplete",
     "confirmation incomplete" in note5)
att5c = synth()
del att5c["confirmed_at"]
n, _ = l4_present_count([att5c])
case("5c confirmed=true without confirmed_at -> local absent (community 4 remain)", n == 4)

# --- Case 6: declaration not covered ---
att6 = synth()
ax6 = dict(att6["axioms"])
del ax6["Nat.infinite_setOfPred_prime"]
set_axioms(att6, ax6)
n, stats6 = l4_present_count([att6])
case("6a missing declaration -> that theorem absent, all others present",
     n == len(MODEL["theorems"]) - 1
     and stats6["per_theorem"]["MN-THM-000001"]["layers"]["L4"]
     ["status"] == "absent"
     and stats6["per_theorem"]["MN-THM-000002"]["layers"]["L4"]
     ["status"] == "present", f"present={n}")
note6 = stats6["per_theorem"]["MN-THM-000001"]["layers"]["L4"]["note"]
case("6b note names uncovered declaration",
     "Nat.infinite_setOfPred_prime not covered" in note6)

# --- Case 7: dirty axioms ---
att7 = synth()
ax7 = dict(att7["axioms"])
ax7["Nat.infinite_setOfPred_prime"] = ["propext", "sorryAx"]
set_axioms(att7, ax7)
n, stats7 = l4_present_count([att7])
case("7a sorryAx -> primes absent, all others present",
     n == len(MODEL["theorems"]) - 1
     and stats7["per_theorem"]["MN-THM-000001"]["layers"]["L4"]
     ["status"] == "absent", f"present={n}")
att7b = synth()
ax7b = dict(att7b["axioms"])
ax7b["irrational_sqrt_two"] = ["propext", "Lean.ofReduceBool"]
set_axioms(att7b, ax7b)
l4_7b = layers_for("sqrt2", [att7b])["L4"]
case("7b non-standard axiom -> absent with reason",
     l4_7b["status"] == "absent"
     and "Lean.ofReduceBool" in l4_7b["note"])
att7c = synth()
ax7c = dict(att7c["axioms"])
ax7c["Function.cantor_surjective"] = []
set_axioms(att7c, ax7c)
case("7c zero-axiom declaration still qualifies",
     layers_for("cantor", [att7c])["L4"]["status"] == "present")

# --- Case 8: malformed JSON raises ---
with tempfile.TemporaryDirectory() as td:
    Path(td, "ATT-BROKEN.json").write_text("{not json",
                                           encoding="utf-8")
    try:
        el.load_attestations(td)
        case("8 malformed JSON raises", False, "no exception")
    except ValueError as exc:
        case("8 malformed JSON raises ValueError",
             "malformed" in str(exc), str(exc)[:80])
    try:
        el.collection_stats(MODEL, COMP, td)
        case("8b collection_stats(dir) propagates raise", False)
    except ValueError:
        case("8b collection_stats(dir) propagates raise", True)

# --- Loader edge cases ---
def expect_raise(name, mutate):
    att = synth()
    mutate(att)
    try:
        el._resolve_attestations([att])
        case(name, False, "no exception")
    except ValueError as exc:
        case(name, True, str(exc)[:70])


expect_raise("9 unknown schema_version raises",
             lambda a: a.update(schema_version=2))
expect_raise("10 missing required field raises",
             lambda a: a.pop("result"))
expect_raise("11a axioms not a dict raises",
             lambda a: a.update(axioms=["propext"]))
expect_raise("11b axioms value not a list raises",
             lambda a: a["axioms"].update(
                 {"irrational_sqrt_two": "propext"}))
expect_raise("11c confirmed flag not bool raises",
             lambda a: a.update(independent_party_confirmed="yes"))
expect_raise("11d unknown attestation_type raises",
             lambda a: a.update(attestation_type="something_else"))

with tempfile.TemporaryDirectory() as td:
    Path(td, "README.md").write_text("# not an attestation")
    Path(td, "notes.json").write_text("{broken but ignored")
    Path(td, "ATT-EXAMPLE.json").write_text(json.dumps(
        {k: v for k, v in synth().items()
         if not k.startswith("_")}))
    got = el.load_attestations(td)
    case("12 non-ATT files ignored, ATT-*.json loaded",
         [a["_source_file"] for a in got] == ["ATT-EXAMPLE.json"])
case("13 missing directory -> [] (no raise)",
     el.load_attestations("/nonexistent/attestations") == [])

att14 = synth()
ax14 = dict(att14["axioms"])
del ax14["Nat.mod_lt"]
att14["axioms"] = ax14  # declarations_checked stays 30: stale
n, _ = l4_present_count([att14])
case("14 declarations_checked inconsistent -> local absent (community 4 remain)", n == 4)

n, _ = l4_present_count([synth(mathlib_rev="0" * 40)])
case("15 Mathlib rev mismatch -> local absent (community 4 remain)", n == 4)

# --- Legacy route (b) ---
model16 = copy.deepcopy(MODEL)
t16 = next(t for t in model16["theorems"]
           if t["legacy_id"] == "primes")
t16["independent_reverification"] = {
    "status": "present",
    "note": "Re-verified independently (no party named)."}
l4_16 = el.derive_layers(model16, t16, COMP, [])["L4"]
case("16a legacy present without named party -> absent",
     l4_16["status"] == "absent"
     and "does not name the external party" in l4_16["note"])
t16["independent_reverification"]["second_assistant"] = (
    "Isabelle/HOL formalisation by Dr Test External")
l4_16b = el.derive_layers(model16, t16, COMP, [])["L4"]
case("16b legacy present with named party -> present",
     l4_16b["status"] == "present"
     and l4_16b["via"] == "legacy_record")
t16["independent_reverification"]["note"] = "  "
l4_16c = el.derive_layers(model16, t16, COMP, [])["L4"]
case("16c legacy present with blank note -> absent",
     l4_16c["status"] == "absent")

# --- Multiple attestations ---
unconf = synth(independent_party_confirmed=False)
del unconf["confirmed_by"], unconf["confirmed_at"]
unconf["_source_file"] = "ATT-UNCONFIRMED.json"
l4_17 = layers_for("primes", [unconf, synth()])["L4"]
case("17a unconfirmed + confirmed -> present via confirmed",
     l4_17["status"] == "present"
     and l4_17["attestation_file"] == "ATT-TEST.json")
older = synth(timestamp_utc="2026-12-01T00:00:00Z",
              verifier_identity="Older Verifier")
older["_source_file"] = "ATT-OLDER.json"
l4_17b = layers_for("primes", [older, synth()])["L4"]
case("17b two qualifying -> latest timestamp carries note",
     l4_17b["attestation_file"] == "ATT-TEST.json"
     and "Dr Test External" in l4_17b["note"])

# --- Param forms + real dir untouched ---
with tempfile.TemporaryDirectory() as td:
    Path(td, "ATT-TEST.json").write_text(json.dumps(
        {k: v for k, v in synth().items()
         if not k.startswith("_")}))
    n, _ = l4_present_count(Path(td))
    case("18 Path dir param threads through collection_stats",
         n == len(MODEL["theorems"]), f"present={n}")
real_dir_after = sorted(
    p.name for p in (ROOT / "model/attestations").iterdir())
case("19 real attestations dir untouched by break-tests",
     real_dir_before == real_dir_after == ["ATT-EXAMPLE.json",
                                           "README.md"],
     f"{real_dir_after}")

failed = [r for r in RESULTS if not r[1]]
print(f"\n{len(RESULTS) - len(failed)}/{len(RESULTS)} cases pass")
if failed:
    print("FAILED:", ", ".join(r[0] for r in failed))
    sys.exit(1)
print("ALL BREAK-TESTS PASS")
