#!/usr/bin/env python3
"""Cycle 21 model staging (WS-B bundle -> coordinator).

Applies cycle21-work/ws-b/admissions-bundle.json to a copy of
the Cycle 20b base model:
  - merges 5 theorems, 10 proofs, 6 formal proofs, 12 sources,
    6 contributors, 13 dependencies, 1 concept, 6 VRF mints
  - replaces pathways MN-PTH-000003 / MN-PTH-000004
  - applies existing-theorem dependents updates (T13f symmetry:
    Bézout, Euclid's lemma, Fermat)
  - MN-SRC-000008 (Mathlib) supports_theorems gains the 5 new
    theorems
  - refreshes EVERY theorem's computational_checks from
    model/comp-checks-run.json (SHA-pinned; T16) and sets the
    day-1 challenge_log (open, 0 reviews, 0 challenges)
  - graph_positions from the bundle (provisional; the Cycle 21
    graph layout verifies geometry)
  - scope_note count Sixteen -> Twenty-one (NQE exclusion
    sentence kept verbatim)
  - environment VerifyClassics SHA pin from the bundle's
    pipeline_run record

Writes WITHOUT hand-bumping revision_history
(regenerate_chain.py is the only writer). The coordinator then
runs ONE regeneration from the Cycle 20b base:

  python3 model/regenerate_chain.py \
    --previous-model cycle21-work/base-model-cycle20b.json \
    --reason "Cycle 21: ..."

Idempotent-safe: always stages from the pristine base file;
refuses duplicate IDs, missing inputs, comp-run SHA mismatch,
or a bundle whose VRF mints are absent (run mint_vrf21.py
first). Re-running from the base reproduces the same staged
model byte-for-byte.

Usage:
  python3 cycle21-work/ws-b/stage_model21.py [--out PATH]
Default --out is model/mathnet-model-v1.json (coordinator).
WS-B validation runs it with a scratch --out only.
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
BASE = ROOT / "cycle21-work/base-model-cycle20b.json"
BUNDLE = ROOT / "cycle21-work/ws-b/admissions-bundle.json"
COMP_RUN = ROOT / "model/comp-checks-run.json"
COMP_SCRIPT = ROOT / "model/run_comp_checks.py"

REASON = ("Cycle 21: Wave 3 admissions (Wilson's Theorem, "
          "Chinese Remainder Theorem, Euler's Totient Theorem, "
          "Rational Root Theorem, Cauchy–Schwarz Inequality) "
          "with Lean verification (23 declarations); "
          "theorem-to-theorem edges Wilson/CRT/Euler/Rational "
          "Root to Bézout, Euclid's lemma and Fermat; new "
          "c-inner concept; Level 3/4 pathway steps.")

EXPECTED_COUNTS = {
    "theorems": 21, "proofs": 38, "formal_proofs": 23,
    "verification_runs": 24, "dependencies": 38,
    "sources": 58, "contributors": 22, "concepts": 7,
    "pathways": 4, "guided_paths": 1,
}


def fail(msg):
    print(f"STAGE FAIL: {msg}", file=sys.stderr)
    sys.exit(1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(
        ROOT / "model/mathnet-model-v1.json"))
    args = ap.parse_args()
    out_path = Path(args.out)
    if not out_path.is_absolute():
        out_path = ROOT / out_path

    for p in (BASE, BUNDLE, COMP_RUN, COMP_SCRIPT):
        if not p.is_file():
            fail(f"missing input {p}")
    m = json.loads(BASE.read_text(encoding="utf-8"))
    bundle = json.loads(BUNDLE.read_text(encoding="utf-8"))
    comp = json.loads(COMP_RUN.read_text(encoding="utf-8"))

    if len(bundle.get("vrf_mints", [])) != 6:
        fail("bundle vrf_mints != 6 — run the pipeline and "
             "mint_vrf21.py first")
    vc_sha = (bundle.get("bundle_notes", {})
              .get("pipeline_run", {})
              .get("verifyclassics_sha256"))
    if not vc_sha:
        fail("bundle missing pipeline_run.verifyclassics_sha256 "
             "— run mint_vrf21.py first")

    # --- comp run integrity: script SHA must match the run ---
    script_sha = hashlib.sha256(
        COMP_SCRIPT.read_bytes()).hexdigest()
    if comp.get("script_sha256") != script_sha:
        fail("comp-checks-run.json script_sha256 does not match "
             "model/run_comp_checks.py — re-run the checks")
    run_sha = hashlib.sha256(COMP_RUN.read_bytes()).hexdigest()

    # --- merge bundle records (refuse duplicates) ---
    def merge(coll, records):
        ids = {r["id"] for r in m[coll]}
        for r in records:
            if r["id"] in ids:
                fail(f"duplicate id {r['id']} in {coll} — "
                     f"staging must start from the pristine "
                     f"Cycle 20b base")
            m[coll].append(r)
            ids.add(r["id"])

    merge("theorems", bundle["theorems"])
    merge("proofs", bundle["proofs"])
    merge("formal_proofs", bundle["formal_proofs"])
    merge("sources", bundle["sources"])
    merge("contributors", bundle["contributors"])
    merge("dependencies", bundle["dependencies"])
    merge("concepts", bundle.get("concepts", []))
    merge("verification_runs", bundle["vrf_mints"])

    # pathways: replace updated, append new
    for pw in bundle["pathways_updated"]:
        for i, old in enumerate(m["pathways"]):
            if old["id"] == pw["id"]:
                m["pathways"][i] = pw
                break
        else:
            m["pathways"].append(pw)

    # existing-theorem updates (T13f dependents symmetry)
    thm_by_id = {t["id"]: t for t in m["theorems"]}
    for upd in bundle.get("existing_theorem_updates", []):
        rec = thm_by_id.get(upd["record_id"])
        if rec is None:
            fail(f"existing update target {upd['record_id']} "
                 f"not found")
        for k, v in upd["fields_to_replace"].items():
            rec[k] = v
        print(f"{upd['record_id']} update: {upd.get('note', '')}")

    # MN-SRC-000008 (Mathlib) reverse binding
    src8 = next(s for s in m["sources"]
                if s["id"] == "MN-SRC-000008")
    for tid in ("MN-THM-000017", "MN-THM-000018",
                "MN-THM-000019", "MN-THM-000020",
                "MN-THM-000021"):
        if tid not in src8["supports_theorems"]:
            src8["supports_theorems"].append(tid)

    # --- per-theorem fields: challenge log + comp checks ---
    if len(m["theorems"]) != 21:
        fail(f"expected 21 theorems, got {len(m['theorems'])}")
    for t in m["theorems"]:
        tid = t["id"]
        if "levels" not in t or set(t["levels"]) != {"0", "1", "2"}:
            fail(f"{tid} levels missing or not exactly 0-2 "
                 f"(Levels 3-4 are generator-derived)")
        t["challenge_log"] = {
            "log_status": "open",
            "independent_human_reviews": 0,
            "open_critical_challenges": 0,
            "entries": [],
        }
        res = comp["results"].get(tid)
        if res is None:
            fail(f"comp-check result missing for {tid}")
        t["computational_checks"] = {
            "status": res["status"],
            "summary": res.get("summary", ""),
            "detail": res.get("detail", ""),
            "note": res.get("note", ""),
            "run_sha256": run_sha,
            "script_sha256": script_sha,
        }
        if "prerequisites" not in t or "dependents" not in t:
            fail(f"{tid} missing prerequisites/dependents")

    # --- graph positions (provisional; layout verifies) ---
    for tid, pos in bundle.get("graph_positions", {}).items():
        m["graph_positions"][tid] = {"x": pos["x"], "y": pos["y"]}
    missing = [t["id"] for t in m["theorems"]
               if t["id"] not in m["graph_positions"]]
    if missing:
        fail(f"graph_positions missing for {missing}")

    # --- scope note: count update, NQE sentence verbatim ---
    sn = m["scope_note"]
    nqe_sentence = ("NQE Theorem 8.7 is NOT in this model "
                    "(pulled out by Jake, 5 Dec 2026, awaiting "
                    "human review).")
    if nqe_sentence not in sn:
        fail("scope_note NQE sentence lost or altered")
    old_count = ("Sixteen classical theorems (Cycle 20: "
                 "six-layer evidence model, Proof Journey "
                 "Levels 0-4, guided paths).")
    if old_count not in sn:
        fail("scope_note Cycle 20 count phrase not found — "
             "base drift?")
    m["scope_note"] = sn.replace(
        old_count,
        "Twenty-one classical theorems (Cycle 21: Wave 3 "
        "admissions — Wilson, Chinese Remainder, Euler "
        "totient, Rational Root, Cauchy–Schwarz; six-layer "
        "evidence model, Proof Journey Levels 0-4, guided "
        "paths).")
    if nqe_sentence not in m["scope_note"]:
        fail("scope_note NQE sentence altered by staging")

    # --- environment pin: new VerifyClassics SHA ---
    m["environment"]["verify_file_sha256"] = vc_sha

    # --- final counts ---
    for coll, want in EXPECTED_COUNTS.items():
        got = len(m[coll])
        if got != want:
            fail(f"count {coll}: staged {got}, expected {want}")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(m, indent=1,
                                   ensure_ascii=False) + "\n",
                        encoding="utf-8")
    print(f"STAGED {out_path}: 21 theorems, "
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
          f"{script_sha[:16]}… verify pin {vc_sha[:16]}…")
    print("Next (coordinator, ONE regeneration from the "
          "Cycle 20b base):")
    print("  python3 model/regenerate_chain.py "
          "--previous-model "
          "cycle21-work/base-model-cycle20b.json --reason \""
          + REASON + "\"")
    print("Coordinator also: add the five TECHNIQUE_BUCKET "
          "entries in model/evidence_layers.py (see "
          "bundle_notes.technique_buckets) before building.")


if __name__ == "__main__":
    main()
