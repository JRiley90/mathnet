#!/usr/bin/env python3
"""Cycle 20 model staging (coordinator).

Merges, into a staged copy of the Cycle 19 base model:
  - WS-A admissions bundle (3 theorems + full record sets +
    Book VI source + MN-PRF-000012 update + VRF mints + pathways)
  - WS-C levels (L0-L2 per theorem) + guided Path A record
  - WS-B computational-checks run (per-theorem field, SHA-pinned)
  - challenge_log on every theorem (L6 day-1: open, 0/0)
  - graph_positions from the WS-D layout (desktop positions)
  - scope_note count update (NQE exclusion sentence verbatim)
  - environment VerifyClassics SHA pin from the WS-A run

Writes the staged model to model/mathnet-model-v1.json WITHOUT
hand-bumping revision_history (regenerate_chain.py is the only
writer). Then the coordinator runs:
  python3 model/regenerate_chain.py \
    --previous-model cycle20-work/base-model-cycle19.json \
    --reason "Cycle 20: ..."

Refuses to stage if any input is missing or inconsistent.
"""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "cycle20-work/base-model-cycle19.json"
BUNDLE = ROOT / "cycle20-work/ws-a/admissions-bundle.json"
LEVELS = ROOT / "cycle20-work/ws-c/levels.json"
PATH_A = ROOT / "cycle20-work/ws-c/path-a.json"
COMP_RUN = ROOT / "model/comp-checks-run.json"
COMP_SCRIPT = ROOT / "model/run_comp_checks.py"
LAYOUT_JSON = ROOT / "cycle20-work/ws-d/layout-cycle20.json"
OUT = ROOT / "model/mathnet-model-v1.json"

REASON = ("Cycle 20: Wave 2 Batch 2 admissions (Divergence of "
          "the Harmonic Series, AM-GM Inequality, Intermediate "
          "Value Theorem) with Lean verification; six-layer "
          "evidence fields (challenge logs, computational "
          "checks, Proof Journey levels); guided path to the "
          "irrationality of sqrt(2); Book VI similarity source "
          "for the similar-triangles proof of Pythagoras; "
          "Level 4 pathway.")


def fail(msg):
    print(f"STAGE FAIL: {msg}", file=sys.stderr)
    sys.exit(1)


def main():
    for p in (BASE, BUNDLE, LEVELS, PATH_A, COMP_RUN, COMP_SCRIPT):
        if not p.is_file():
            fail(f"missing input {p}")
    m = json.loads(BASE.read_text(encoding="utf-8"))
    bundle = json.loads(BUNDLE.read_text(encoding="utf-8"))
    levels = json.loads(LEVELS.read_text(encoding="utf-8"))
    path_a = json.loads(PATH_A.read_text(encoding="utf-8"))
    comp = json.loads(COMP_RUN.read_text(encoding="utf-8"))

    # --- comp run integrity: script SHA must match the run ---
    script_sha = hashlib.sha256(COMP_SCRIPT.read_bytes()).hexdigest()
    if comp.get("script_sha256") != script_sha:
        fail("comp-checks-run.json script_sha256 does not match "
             "model/run_comp_checks.py — re-run the checks")
    run_sha = hashlib.sha256(COMP_RUN.read_bytes()).hexdigest()

    # --- merge WS-A records ---
    def merge(coll, records):
        ids = {r["id"] for r in m[coll]}
        for r in records:
            if r["id"] in ids:
                fail(f"duplicate id {r['id']} in {coll}")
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

    # MN-PRF-000012 Book VI update (bundle shape:
    # {record_id, fields_to_replace, note})
    upd = bundle.get("prf000012_update") or {}
    if upd.get("fields_to_replace"):
        prf = next(p for p in m["proofs"]
                   if p["id"] == upd.get("record_id",
                                         "MN-PRF-000012"))
        for k, v in upd["fields_to_replace"].items():
            prf[k] = v
        print(f"PRF-000012 update: {upd.get('note', '')[:120]}")

    # MN-SRC-000008 (Mathlib) reverse binding (WS-A note):
    # supports_theorems gains the three new theorems.
    src8 = next(s for s in m["sources"] if s["id"] == "MN-SRC-000008")
    for tid in ("MN-THM-000014", "MN-THM-000015", "MN-THM-000016"):
        if tid not in src8["supports_theorems"]:
            src8["supports_theorems"].append(tid)

    # MN-SRC-000046 (Joyce Book VI) reverse binding: it supports
    # MN-THM-000004, so Pythagoras status_sources gains it (same
    # party as the existing Joyce sources — L1 parties unchanged).
    pyth = next(t for t in m["theorems"] if t["id"] == "MN-THM-000004")
    if "MN-SRC-000046" not in pyth["status_sources"]:
        pyth["status_sources"].append("MN-SRC-000046")

    # --- per-theorem Cycle 20 fields ---
    if len(m["theorems"]) != 16:
        fail(f"expected 16 theorems, got {len(m['theorems'])}")
    for t in m["theorems"]:
        tid = t["id"]
        if tid not in levels:
            fail(f"levels missing for {tid}")
        t["levels"] = levels[tid].get("levels", levels[tid])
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
        # prerequisites/dependents symmetry is T13f's job; the
        # bundle carries both sides — assert presence here.
        if "prerequisites" not in t or "dependents" not in t:
            fail(f"{tid} missing prerequisites/dependents")

    # --- guided paths collection (WS-C shape: route/branch) ---
    _branch = path_a.get("branch") or {}
    m["guided_paths"] = [{
        "id": "MN-GP-000001",
        "title": path_a["title"],
        "lede": path_a["lede"],
        "steps": path_a["route"],
        "branches": ([{
            "title": _branch.get("title", ""),
            "note": _branch.get("note", ""),
            "steps": _branch.get("route", []),
        }] if _branch else []),
        "closing": path_a.get("closing_note", ""),
        "status": "PROVED",
        "revision_history": [{
            "version": 1, "date": "2026-12-06", "by": "MN-AGT-000001",
            "reason": ("Cycle 20: guided Path A admitted (Gemini "
                       "Cycle 20 audit Part 2(d); zero new theorem "
                       "admissions needed)."),
            "changes": "Created.",
        }],
    }]

    # --- graph positions from WS-D layout (desktop) ---
    if LAYOUT_JSON.is_file():
        layout = json.loads(LAYOUT_JSON.read_text(encoding="utf-8"))
        nodes = layout["desktop"]["nodes"]
        legacy = {t["legacy_id"]: t["id"] for t in m["theorems"]}
        for lid, pos in nodes.items():
            if lid in legacy:
                m["graph_positions"][legacy[lid]] = {
                    "x": pos["x"], "y": pos["y"]}
        missing = [t["id"] for t in m["theorems"]
                   if t["id"] not in m["graph_positions"]]
        if missing:
            fail(f"graph_positions missing for {missing}")
    else:
        print("WARN: no WS-D layout JSON yet — graph_positions "
              "left at Cycle 19 values (generator step 3 needs "
              "entries for new theorems; staging must re-run "
              "with the layout before build)")

    # --- scope note: count update, NQE sentence verbatim ---
    sn = m["scope_note"]
    assert "NQE Theorem 8.7" in sn, "scope_note NQE sentence lost"
    m["scope_note"] = sn.replace(
        "Thirteen classical theorems.",
        "Sixteen classical theorems (Cycle 20: six-layer "
        "evidence model, Proof Journey Levels 0-4, guided "
        "paths).")

    # --- environment pin: new VerifyClassics SHA ---
    vc_sha = (bundle.get("bundle_notes", {}).get("pipeline_run", {})
              .get("verifyclassics_sha256")
              or bundle.get("verifyclassics_sha256"))
    if not vc_sha:
        fail("bundle missing verifyclassics_sha256")
    m["environment"]["verify_file_sha256"] = vc_sha

    OUT.write_text(json.dumps(m, indent=1, ensure_ascii=False) + "\n",
                   encoding="utf-8")
    print(f"STAGED {OUT}: 16 theorems, "
          f"{len(m['proofs'])} proofs, "
          f"{len(m['formal_proofs'])} formal, "
          f"{len(m['verification_runs'])} runs, "
          f"{len(m['dependencies'])} deps, "
          f"{len(m['sources'])} sources, "
          f"{len(m['contributors'])} contributors, "
          f"{len(m['pathways'])} pathways, "
          f"{len(m['guided_paths'])} guided paths")
    print(f"comp run SHA {run_sha[:16]}… script SHA "
          f"{script_sha[:16]}…")
    print("Next: regenerate_chain.py --previous-model "
          "cycle20-work/base-model-cycle19.json --reason \"" +
          REASON + "\"")


if __name__ == "__main__":
    main()
