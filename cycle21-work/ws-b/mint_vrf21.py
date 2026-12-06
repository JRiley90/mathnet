#!/usr/bin/env python3
"""Cycle 21 WS-B: mint MN-VRF-000019..24 FROM the pipeline run file.

Mirrors cycle20-work/ws-a/mint_vrf20.py, adapted to WS-B's
disk-only constraint: the canonical model is NOT edited — minted
records go into admissions-bundle.json vrf_mints for the
coordinator to merge. Every number (duration, check count,
timestamp, per-declaration axioms) is read from the run file,
never typed by hand. Refuses non-PASS runs and pin mismatches.
Also copies the run file + latest.json into the real
lean-test/runs/ so the coordinator's integrated model (pin
updated to the new VerifyClassics SHA, formal_proofs merged)
matches this PASS run.

Rational Root carries two mints (MN-VRF-000022 for
num_dvd_of_is_root, MN-VRF-000023 for den_dvd_of_is_root):
Mathlib proves the theorem in two declarations and the
pipeline checks both.
"""
import hashlib
import json
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
STAGE = HERE / "stage"
LATEST = STAGE / "lean-test" / "runs" / "latest.json"
BUNDLE_PATH = HERE / "admissions-bundle.json"

run = json.loads(LATEST.read_text(encoding="utf-8"))
assert run["result"] == "PASS", \
    f"run result is {run['result']}, refusing to mint"
run_file = run["run_file"]
run_path = STAGE / "lean-test" / "runs" / run_file
run_bytes = run_path.read_bytes()
assert run_bytes == LATEST.read_bytes(), \
    "latest.json is not byte-identical to the run file"
run_sha = hashlib.sha256(run_bytes).hexdigest()

bundle = json.loads(BUNDLE_PATH.read_text(encoding="utf-8"))
staged = json.loads((STAGE / "model" / "mathnet-model-v1.json")
                    .read_text(encoding="utf-8"))
pin = staged["environment"]["verify_file_sha256"]
assert run["environment"]["verify_file_sha256"] == pin, \
    "run verify_file_sha256 != staged model pin"
disk_sha = hashlib.sha256(
    (ROOT / run["environment"]["verify_file"]).read_bytes()
).hexdigest()
assert disk_sha == pin, "VerifyClassics.lean on disk != pin"

n_checks = len(run["checks"])
n_fail = len(run["failures"])
assert n_fail == 0 and all(c["ok"] for c in run["checks"])
dur = run["verifyclassics"]["duration_seconds"]
assert run["verifyclassics"]["exit_code"] == 0
ts = run["run_finished_utc"]
axioms_by_decl = run["verifyclassics"]["axioms"]
n_decls = len(axioms_by_decl)
print(f"run {run_file}: PASS, {n_checks} checks, {n_decls} "
      f"declarations, VerifyClassics {dur}s, finished {ts}")
print(f"run file SHA-256: {run_sha}")

NEW = [("MN-FML-000018", "MN-VRF-000019", "MN-THM-000017", ""),
       ("MN-FML-000019", "MN-VRF-000020", "MN-THM-000018", ""),
       ("MN-FML-000020", "MN-VRF-000021", "MN-THM-000019", ""),
       ("MN-FML-000021", "MN-VRF-000022", "MN-THM-000020",
        " (numerator half; the conjunction example also "
        "proves the denominator half, MN-FML-000022)"),
       ("MN-FML-000022", "MN-VRF-000023", "MN-THM-000020",
        " (denominator half; the conjunction example also "
        "proves the numerator half, MN-FML-000021)"),
       ("MN-FML-000023", "MN-VRF-000024", "MN-THM-000021", "")]
thm_title = {t["id"]: t["title"] for t in bundle["theorems"]}
fml = {f["id"]: f for f in bundle["formal_proofs"]}
mints = []
for fml_id, vrf_id, thm_id, half_note in NEW:
    f = fml[fml_id]
    decl = f["mathlib_declaration"]
    ax = axioms_by_decl[decl]
    assert f["axioms_used"] == ax, \
        (f"{fml_id}: staged axioms {f['axioms_used']} != run "
         f"{ax} — bundle must be corrected from the run file")
    assert f["verification_logs"] == [vrf_id]
    ax_phrase = (f"with axioms [{', '.join(ax)}] only" if ax
                 else "which depends on no axioms at all")
    log = (f"Cycle 21 pipeline run {run_file} (SHA-256 "
           f"{run_sha[:16]}…): PASS, {n_checks} checks, 0 "
           f"failures. VerifyClassics.lean exit 0 in {dur}s; "
           f"all {n_decls} declarations type-checked against "
           f"the Mathlib v4.36.0 pre-built cache, including "
           f"the new {decl} ({thm_title[thm_id]}){half_note} "
           f"{ax_phrase}. Upstream proofs not recompiled from "
           f"source. Run record in lean-test/runs/{run_file} "
           f"(+ latest.json, byte-identical). The run was "
           f"executed by WS-B against a staged model copy "
           f"carrying the new pin and formal proofs "
           f"(canonical model integration is the "
           f"coordinator's step); the run file itself pins "
           f"the VerifyClassics SHA and the {n_decls} "
           f"declarations it verified.")
    rec = {
        "id": vrf_id,
        "formal_proof_id": fml_id,
        "formal_proof_version": 1,
        "environment": {
            "lean_toolchain": "4.36.0",
            "mathlib_rev": run["environment"]["mathlib_rev"],
            "manifest": f"VerifyClassics.lean, SHA-256 {pin}",
            "worker": "local MATHNET replay, Muse AI subagent "
                      "(Banzai)",
        },
        "build_result": "success",
        "axioms": ax,
        "assumptions": [],
        "log": log,
        "log_hash": f"not recorded as a separate hash — see "
                    f"lean-test/runs/{run_file}",
        "timestamp": ts,
        "worker_id": "muse-subagent-banzai",
        "duration_seconds": dur,
        "status": "FORMALLY VERIFIED",
        "revision_history": [{
            "version": 1,
            "date": "2026-12-06",
            "by": "MN-AGT-000001",
            "reason": (f"Cycle 21: minted from the pipeline "
                       f"PASS run {run_file} — the material "
                       f"event that admitted "
                       f"{thm_title[thm_id]} ({thm_id})"
                       f"{half_note}. Manual operator mint: "
                       f"the pipeline never mints and never "
                       f"edits the model (Cycle 6 structural "
                       f"gap, recorded honestly)."),
            "changes": "Created.",
        }],
    }
    mints.append(rec)
    print(f"  minted {vrf_id} for {fml_id} ({decl}), "
          f"axioms={ax}")

bundle["vrf_mints"] = mints
bundle["bundle_notes"]["pipeline_run"] = {
    "run_file": f"lean-test/runs/{run_file}",
    "run_file_sha256": run_sha,
    "result": "PASS",
    "checks": n_checks,
    "verifyclassics_duration_seconds": dur,
    "verifyclassics_sha256": pin,
    "declarations": n_decls,
    "tight_bounds": run["verifyclassics"]["axioms"],
}
BUNDLE_PATH.write_text(json.dumps(bundle, indent=1,
                                  ensure_ascii=False) + "\n",
                       encoding="utf-8")

# Publish the run into the real runs directory (pipeline's own
# output location); latest.json must stay byte-identical.
real_runs = ROOT / "lean-test" / "runs"
shutil.copy(run_path, real_runs / run_file)
shutil.copy(LATEST, real_runs / "latest.json")
assert (real_runs / run_file).read_bytes() == \
    (real_runs / "latest.json").read_bytes()
print(f"copied {run_file} + latest.json to lean-test/runs/")
print("bundle vrf_mints written (canonical model untouched)")
