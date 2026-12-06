#!/usr/bin/env python3
"""Cycle 22 model staging (WS-A bundle -> coordinator).

Applies cycle22-work/ws-a/admissions-bundle.json to a copy of
the Cycle 21 base model:
  - merges 5 theorems, 10 proofs, 7 formal proofs,
    10 sources, 4 contributors, 14 dependencies,
    2 guided paths, 7 VRF mints (WS-B adds vrf_mints +
    bundle_notes.pipeline_run to the bundle)
  - replaces pathways MN-PTH-000002 / MN-PTH-000004
  - applies existing-theorem prerequisites updates
    (T13f symmetry: Bézout gains Division Algorithm;
    IVT gains Completeness + Archimedean)
  - MN-SRC-000008 (Mathlib) supports_theorems gains the 5
    new theorems
  - refreshes EVERY theorem's computational_checks from
    model/comp-checks-run.json (WS-B produces it;
    SHA-pinned) and sets the day-1 challenge_log (open,
    0 reviews, 0 challenges)
  - graph_positions from the bundle (provisional; the
    Cycle 22 graph layout verifies geometry)
  - scope_note count Twenty-one -> Twenty-six (NQE
    exclusion sentence kept verbatim)
  - environment VerifyClassics SHA pin from the bundle's
    pipeline_run record (WS-B fills it)

Writes WITHOUT hand-bumping revision_history
(regenerate_chain.py is the only writer). New records
carry revision_history v1 from the bundle. The
coordinator then runs ONE regeneration from the Cycle 21
base:

  python3 model/regenerate_chain.py \
    --previous-model cycle22-work/base-model-cycle21.json \
    --reason "Cycle 22: ..."

Idempotent-safe: always stages from the pristine base
file; refuses duplicate IDs, missing inputs, comp-run
SHA mismatch, a bundle whose VRF mints / pipeline_run
are absent (WS-B has not finished), or a comp run with
no result for any staged theorem. Re-running from the
base reproduces the same staged model byte-for-byte.

Usage:
  python3 cycle22-work/ws-a/stage_model22.py [--out PATH]
Default --out is model/mathnet-model-v1.json
(coordinator). WS-A validation runs it with a scratch
--out only. Optional --bundle / --comp-run /
--comp-script overrides exist ONLY so validation can
exercise the full staging path pre-integration (with a
scratch coordinator-merged bundle and WS-B's comp
artefacts); coordinator runs use the defaults.
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
BASE = ROOT / "cycle22-work/base-model-cycle21.json"
BUNDLE = ROOT / "cycle22-work/ws-a/admissions-bundle.json"
COMP_RUN = ROOT / "model/comp-checks-run.json"
COMP_SCRIPT = ROOT / "model/run_comp_checks.py"

REASON = ("Cycle 22: Path B & Path C admissions "
          "(Well-Ordering Principle, Division Algorithm, "
          "Completeness of the Real Numbers, Archimedean "
          "Property, Bolzano–Weierstrass Theorem) with "
          "Lean verification (30 declarations, incl. two "
          "Lean core declarations for the Division "
          "Algorithm); theorem-to-theorem edges Division "
          "Algorithm to Well-Ordering, Archimedean to "
          "Completeness, Bolzano–Weierstrass to "
          "Completeness and Archimedean, Bézout to "
          "Division Algorithm, IVT to Completeness and "
          "Archimedean; Guided Paths B (Peano to FTA) "
          "and C (Building the Real Numbers); Level 2/4 "
          "pathway steps.")

EXPECTED_COUNTS = {
    "theorems": 26, "proofs": 48, "formal_proofs": 30,
    "verification_runs": 31, "dependencies": 52,
    "sources": 68, "contributors": 26, "concepts": 7,
    "pathways": 4, "guided_paths": 3,
}

NEW_THMS = ["MN-THM-000022", "MN-THM-000023",
            "MN-THM-000024", "MN-THM-000025",
            "MN-THM-000026"]


def fail(msg):
    print(f"STAGE FAIL: {msg}", file=sys.stderr)
    sys.exit(1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(
        ROOT / "model/mathnet-model-v1.json"))
    ap.add_argument("--bundle", default=str(BUNDLE),
                    help="validation-only override")
    ap.add_argument("--comp-run", default=str(COMP_RUN),
                    help="validation-only override")
    ap.add_argument("--comp-script",
                    default=str(COMP_SCRIPT),
                    help="validation-only override")
    args = ap.parse_args()
    out_path = Path(args.out)
    if not out_path.is_absolute():
        out_path = ROOT / out_path
    bundle_path = Path(args.bundle)
    if not bundle_path.is_absolute():
        bundle_path = ROOT / bundle_path
    comp_run_path = Path(args.comp_run)
    if not comp_run_path.is_absolute():
        comp_run_path = ROOT / comp_run_path
    comp_script_path = Path(args.comp_script)
    if not comp_script_path.is_absolute():
        comp_script_path = ROOT / comp_script_path

    for p in (BASE, bundle_path, comp_run_path,
              comp_script_path):
        if not p.is_file():
            fail(f"missing input {p} — WS-B comp-check "
                 f"run / coordinator integration pending?")
    m = json.loads(BASE.read_text(encoding="utf-8"))
    bundle = json.loads(
        bundle_path.read_text(encoding="utf-8"))
    comp = json.loads(
        comp_run_path.read_text(encoding="utf-8"))

    if len(bundle.get("vrf_mints", [])) != 7:
        fail("bundle vrf_mints != 7 — WS-B has not "
             "minted MN-VRF-000025..31 yet (run the "
             "pipeline and WS-B mint step first)")
    vc_sha = (bundle.get("bundle_notes", {})
              .get("pipeline_run", {})
              .get("verifyclassics_sha256"))
    if not vc_sha:
        fail("bundle missing "
             "pipeline_run.verifyclassics_sha256 — WS-B "
             "has not filled bundle_notes.pipeline_run "
             "yet")

    # --- comp run integrity: script SHA must match ---
    script_sha = hashlib.sha256(
        comp_script_path.read_bytes()).hexdigest()
    if comp.get("script_sha256") != script_sha:
        fail("comp-checks-run.json script_sha256 does "
             "not match model/run_comp_checks.py — "
             "coordinator: integrate WS-B's "
             "run_comp_checks.py + comp run together, "
             "then re-stage")
    run_sha = hashlib.sha256(
        comp_run_path.read_bytes()).hexdigest()
    missing_comp = [t for t in NEW_THMS
                    if t not in comp.get("results", {})]
    if missing_comp:
        fail(f"comp-checks-run.json has no result for "
             f"{missing_comp} — WS-B comp run for Cycle "
             f"22 not integrated yet")

    # --- merge bundle records (refuse duplicates) ---
    def merge(coll, records):
        ids = {r["id"] for r in m[coll]}
        for r in records:
            if r["id"] in ids:
                fail(f"duplicate id {r['id']} in {coll} — "
                     f"staging must start from the "
                     f"pristine Cycle 21 base")
            m[coll].append(r)
            ids.add(r["id"])

    merge("theorems", bundle["theorems"])
    merge("proofs", bundle["proofs"])
    merge("formal_proofs", bundle["formal_proofs"])
    merge("sources", bundle["sources"])
    merge("contributors", bundle["contributors"])
    merge("dependencies", bundle["dependencies"])
    merge("guided_paths", bundle["guided_paths"])
    merge("verification_runs", bundle["vrf_mints"])

    # pathways: replace updated, append new
    for pw in bundle["pathways_updated"]:
        for i, old in enumerate(m["pathways"]):
            if old["id"] == pw["id"]:
                m["pathways"][i] = pw
                break
        else:
            m["pathways"].append(pw)

    # existing-theorem updates (T13f prerequisites)
    thm_by_id = {t["id"]: t for t in m["theorems"]}
    for upd in bundle.get("existing_theorem_updates", []):
        rec = thm_by_id.get(upd["record_id"])
        if rec is None:
            fail(f"existing update target "
                 f"{upd['record_id']} not found")
        for k, v in upd["fields_to_replace"].items():
            rec[k] = v
        print(f"{upd['record_id']} update: "
              f"{upd.get('note', '')}")

    # MN-SRC-000008 (Mathlib) reverse binding
    src8 = next(s for s in m["sources"]
                if s["id"] == "MN-SRC-000008")
    for tid in NEW_THMS:
        if tid not in src8["supports_theorems"]:
            src8["supports_theorems"].append(tid)

    # --- per-theorem: challenge log + comp checks ---
    if len(m["theorems"]) != 26:
        fail(f"expected 26 theorems, got "
             f"{len(m['theorems'])}")
    for t in m["theorems"]:
        tid = t["id"]
        if "levels" not in t or set(t["levels"]) != \
                {"0", "1", "2"}:
            fail(f"{tid} levels missing or not exactly "
                 f"0-2 (Levels 3-4 are "
                 f"generator-derived)")
        t["challenge_log"] = {
            "log_status": "open",
            "independent_human_reviews": 0,
            "open_critical_challenges": 0,
            "entries": [],
        }
        res = comp["results"].get(tid)
        if res is None:
            fail(f"comp-check result missing for {tid} "
                 f"— WS-B comp run incomplete")
        t["computational_checks"] = {
            "status": res["status"],
            "summary": res.get("summary", ""),
            "detail": res.get("detail", ""),
            "note": res.get("note", ""),
            "run_sha256": run_sha,
            "script_sha256": script_sha,
        }
        if "prerequisites" not in t or \
                "dependents" not in t:
            fail(f"{tid} missing "
                 f"prerequisites/dependents")

    # --- graph positions (provisional) ---
    for tid, pos in bundle.get("graph_positions",
                               {}).items():
        m["graph_positions"][tid] = {"x": pos["x"],
                                     "y": pos["y"]}
    missing = [t["id"] for t in m["theorems"]
               if t["id"] not in m["graph_positions"]]
    if missing:
        fail(f"graph_positions missing for {missing}")

    # --- scope note: count update, NQE verbatim ---
    sn = m["scope_note"]
    nqe_sentence = ("NQE Theorem 8.7 is NOT in this "
                    "model (pulled out by Jake, 5 Dec "
                    "2026, awaiting human review).")
    if nqe_sentence not in sn:
        fail("scope_note NQE sentence lost or altered")
    old_count = ("Twenty-one classical theorems "
                 "(Cycle 21: Wave 3 admissions — Wilson, "
                 "Chinese Remainder, Euler totient, "
                 "Rational Root, Cauchy–Schwarz; "
                 "six-layer evidence model, Proof "
                 "Journey Levels 0-4, guided paths).")
    if old_count not in sn:
        fail("scope_note Cycle 21 count phrase not "
             "found — base drift?")
    m["scope_note"] = sn.replace(
        old_count,
        "Twenty-six classical theorems (Cycle 22: "
        "Path B & Path C admissions — Well-Ordering, "
        "Division Algorithm, Completeness, "
        "Archimedean Property, Bolzano–Weierstrass; "
        "six-layer evidence model, Proof Journey "
        "Levels 0-4, guided paths).")
    if nqe_sentence not in m["scope_note"]:
        fail("scope_note NQE sentence altered by "
             "staging")

    # --- environment pin: new VerifyClassics SHA ---
    m["environment"]["verify_file_sha256"] = vc_sha

    # --- final counts ---
    for coll, want in EXPECTED_COUNTS.items():
        got = len(m[coll])
        if got != want:
            fail(f"count {coll}: staged {got}, "
                 f"expected {want}")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(m, indent=1,
                                   ensure_ascii=False)
                        + "\n", encoding="utf-8")
    print(f"STAGED {out_path}: 26 theorems, "
          f"{len(m['proofs'])} proofs, "
          f"{len(m['formal_proofs'])} formal, "
          f"{len(m['verification_runs'])} runs, "
          f"{len(m['dependencies'])} deps, "
          f"{len(m['sources'])} sources, "
          f"{len(m['contributors'])} contributors, "
          f"{len(m['concepts'])} concepts, "
          f"{len(m['pathways'])} pathways, "
          f"{len(m['guided_paths'])} guided paths")
    print(f"comp run SHA {run_sha[:16]}… script SHA "
          f"{script_sha[:16]}… verify pin "
          f"{vc_sha[:16]}…")
    print("Next (coordinator, ONE regeneration from "
          "the Cycle 21 base):")
    print("  python3 model/regenerate_chain.py "
          "--previous-model "
          "cycle22-work/base-model-cycle21.json "
          "--reason \"" + REASON + "\"")
    print("Coordinator also: add the five "
          "TECHNIQUE_BUCKET entries in "
          "model/evidence_layers.py (see "
          "bundle_notes.technique_buckets), remove "
          "the five admitted entries from "
          "model/target-queue.json, and re-pin T16 "
          "in model/test_model.py before building.")


if __name__ == "__main__":
    main()
