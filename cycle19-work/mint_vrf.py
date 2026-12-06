#!/usr/bin/env python3
"""Cycle 19: mint MN-VRF-000013/14/15 FROM the pipeline run file.

The pipeline never edits the model; minting is the operator step
(cycle-06-log §3). Every number in the minted records is read
from lean-test/runs/latest.json — duration, check count,
timestamp, per-declaration axioms — never typed by hand. The
script refuses to mint unless the run is a PASS whose
verify_file_sha256 matches the model pin and the file on disk.

Also fills the three new formal proofs' verification_logs and
asserts their staged axioms_used against the run file (the run
file wins; a mismatch is corrected and reported)."""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model" / "mathnet-model-v1.json"
LATEST = ROOT / "lean-test" / "runs" / "latest.json"

run = json.loads(LATEST.read_text(encoding="utf-8"))
assert run["result"] == "PASS", f"run result is {run['result']}, refusing to mint"
run_file = run["run_file"]
run_path = ROOT / "lean-test" / "runs" / run_file
run_bytes = run_path.read_bytes()
assert run_bytes == LATEST.read_bytes(), "latest.json is not byte-identical to the run file"
run_sha = hashlib.sha256(run_bytes).hexdigest()

m = json.loads(MODEL.read_text(encoding="utf-8"))
pin = m["environment"]["verify_file_sha256"]
assert run["environment"]["verify_file_sha256"] == pin, \
    "run verify_file_sha256 != model pin"
disk_sha = hashlib.sha256(
    (ROOT / run["environment"]["verify_file"]).read_bytes()).hexdigest()
assert disk_sha == pin, "VerifyClassics.lean on disk != model pin"

n_checks = len(run["checks"])
n_fail = len(run["failures"])
assert n_fail == 0 and all(c["ok"] for c in run["checks"])
dur = run["verifyclassics"]["duration_seconds"]
assert run["verifyclassics"]["exit_code"] == 0
ts = run["run_finished_utc"]
axioms_by_decl = run["verifyclassics"]["axioms"]
n_decls = len(axioms_by_decl)
print(f"run {run_file}: PASS, {n_checks} checks, {n_decls} declarations, "
      f"VerifyClassics {dur}s, finished {ts}")
print(f"run file SHA-256: {run_sha}")

NEW = [("MN-FML-000012", "MN-VRF-000013", "MN-THM-000011"),
       ("MN-FML-000013", "MN-VRF-000014", "MN-THM-000012"),
       ("MN-FML-000014", "MN-VRF-000015", "MN-THM-000013")]
thm_title = {t["id"]: t["title"] for t in m["theorems"]}
fml = {f["id"]: f for f in m["formal_proofs"]}
existing = {v["id"] for v in m["verification_runs"]}

for fml_id, vrf_id, thm_id in NEW:
    assert vrf_id not in existing, f"{vrf_id} already exists"
    f = fml[fml_id]
    decl = f["mathlib_declaration"]
    ax = axioms_by_decl[decl]
    if f["axioms_used"] != ax:
        print(f"  {fml_id}: staged axioms {f['axioms_used']} != run "
              f"{ax} — correcting from the run file")
        f["axioms_used"] = ax
    if ax:
        ax_phrase = (f"with axioms [{', '.join(ax)}] only")
    else:
        ax_phrase = ("which depends on no axioms at all — the "
                     "diagonal argument is constructive")
    log = (f"Cycle 19 pipeline run {run_file} (SHA-256 "
           f"{run_sha[:16]}…): PASS, {n_checks} checks, 0 failures. "
           f"VerifyClassics.lean exit 0 in {dur}s; all {n_decls} "
           f"declarations type-checked against the Mathlib v4.36.0 "
           f"pre-built cache, including the new {decl} "
           f"({thm_title[thm_id].split(' — ')[0]}) {ax_phrase}. "
           f"Upstream proofs not recompiled from source. Run "
           f"record in lean-test/runs/{run_file} (+ latest.json, "
           f"byte-identical).")
    rec = {
        "id": vrf_id,
        "formal_proof_id": fml_id,
        "formal_proof_version": 1,
        "environment": {
            "lean_toolchain": "4.36.0",
            "mathlib_rev": run["environment"]["mathlib_rev"],
            "manifest": f"VerifyClassics.lean, SHA-256 {pin}",
            "worker": "local MATHNET replay, Muse AI subagent (Banzai)",
        },
        "build_result": "success",
        "axioms": ax,
        "assumptions": [],
        "log": log,
        "log_hash": f"not recorded as a separate hash — see lean-test/runs/{run_file}",
        "timestamp": ts,
        "worker_id": "muse-subagent-banzai",
        "duration_seconds": dur,
        "status": "FORMALLY VERIFIED",
        "revision_history": [{
            "version": 1,
            "date": "2026-12-06",
            "by": "MN-AGT-000001",
            "reason": (f"Cycle 19: minted from the pipeline PASS run "
                       f"{run_file} — the material event that admitted "
                       f"{thm_title[thm_id].split(' — ')[0]} "
                       f"({thm_id}). Manual operator mint: the "
                       f"pipeline never mints and never edits the "
                       f"model (Cycle 6 structural gap, recorded "
                       f"honestly)."),
            "changes": "Created.",
        }],
    }
    m["verification_runs"].append(rec)
    f["verification_logs"] = [vrf_id]
    print(f"  minted {vrf_id} for {fml_id} ({decl}), axioms={ax}")

MODEL.write_text(json.dumps(m, indent=1, ensure_ascii=False) + "\n",
                 encoding="utf-8")
print(f"verification_runs now: {len(m['verification_runs'])}")
print("model written (chain regeneration is the next step)")
