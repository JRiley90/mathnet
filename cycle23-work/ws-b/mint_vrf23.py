#!/usr/bin/env python3
"""Cycle 23 WS-B: mint MN-VRF-000032..39 FROM the pipeline run file.

Mirrors cycle22-work/ws-b/mint_vrf22.py, adapted to Cycle 23:
the WS-A admissions bundle did not exist when WS-B drafted, so
formal-proof records come from cycle23-work/ws-b/fml-drafts.json
(canonical lean_source texts; WS-A/coordinator adopt verbatim)
and the staged model. The canonical model is NOT edited —
minted records go into cycle23-work/ws-b/vrf-mints.json and the
pipeline_run record into cycle23-work/ws-b/pipeline-run.json
for the coordinator to merge. Every number (duration, check
count, timestamp, per-declaration axioms) is read from the run
file, never typed by hand. Refuses non-PASS runs and pin
mismatches. All eight declarations are Mathlib home this
cycle, so no Lean-core sentence is used.

Rolle and the Mean Value Theorem each carry two mints
(HasDerivAt primary + deriv companion, separate examples);
the Extreme Value Theorem carries two mints (maximum +
minimum halves of one conjunction example).
"""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
STAGE = HERE / "stage"
LATEST = STAGE / "lean-test" / "runs" / "latest.json"
STAGED_MODEL = STAGE / "model" / "mathnet-model-v1.json"
STAGED_VERIFY = (STAGE / "lean-test" / "leantest" / "Leantest"
                 / "VerifyClassics.lean")

run = json.loads(LATEST.read_text(encoding="utf-8"))
assert run["result"] == "PASS", \
    f"run result is {run['result']}, refusing to mint"
run_file = run["run_file"]
run_path = STAGE / "lean-test" / "runs" / run_file
run_bytes = run_path.read_bytes()
assert run_bytes == LATEST.read_bytes(), \
    "latest.json is not byte-identical to the run file"
run_sha = hashlib.sha256(run_bytes).hexdigest()

staged = json.loads(STAGED_MODEL.read_text(encoding="utf-8"))
pin = staged["environment"]["verify_file_sha256"]
assert run["environment"]["verify_file_sha256"] == pin, \
    "run verify_file_sha256 != staged model pin"
disk_sha = hashlib.sha256(STAGED_VERIFY.read_bytes()).hexdigest()
assert disk_sha == pin, "staged VerifyClassics.lean != pin"
assert STAGED_VERIFY.read_bytes() == \
    (HERE / "VerifyClassics.lean").read_bytes(), \
    "stage VerifyClassics.lean != ws-b/VerifyClassics.lean"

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

NEW = [("MN-FML-000031", "MN-VRF-000032", "MN-THM-000027",
        "Irrationality of √p", ""),
       ("MN-FML-000032", "MN-VRF-000033", "MN-THM-000028",
        "Rolle's Theorem",
        " (HasDerivAt primary form; the deriv companion is "
        "MN-FML-000033)"),
       ("MN-FML-000033", "MN-VRF-000034", "MN-THM-000028",
        "Rolle's Theorem",
        " (deriv companion form; the HasDerivAt primary is "
        "MN-FML-000032)"),
       ("MN-FML-000034", "MN-VRF-000035", "MN-THM-000029",
        "Mean Value Theorem",
        " (HasDerivAt primary form; the deriv companion is "
        "MN-FML-000035)"),
       ("MN-FML-000035", "MN-VRF-000036", "MN-THM-000029",
        "Mean Value Theorem",
        " (deriv companion form; the HasDerivAt primary is "
        "MN-FML-000034)"),
       ("MN-FML-000036", "MN-VRF-000037", "MN-THM-000030",
        "Squeeze Theorem", ""),
       ("MN-FML-000037", "MN-VRF-000038", "MN-THM-000031",
        "Extreme Value Theorem",
        " (maximum half; the conjunction example also "
        "proves the minimum half, MN-FML-000038)"),
       ("MN-FML-000038", "MN-VRF-000039", "MN-THM-000031",
        "Extreme Value Theorem",
        " (minimum half; the conjunction example also "
        "proves the maximum half, MN-FML-000037)")]
fml = {f["id"]: f for f in json.loads(
    (HERE / "fml-drafts.json").read_text(encoding="utf-8"))}
staged_fml = {f["id"]: f for f in staged["formal_proofs"]}
mints = []
for fml_id, vrf_id, thm_id, title, half_note in NEW:
    f = fml[fml_id]
    decl = f["mathlib_declaration"]
    ax = axioms_by_decl[decl]
    assert staged_fml[fml_id]["axioms_used"] == ax, \
        f"{fml_id}: staged-model axioms != run {ax}"
    assert staged_fml[fml_id]["verification_logs"] == [vrf_id]
    assert staged_fml[fml_id]["lean_source"] == f["lean_source"]
    ax_phrase = (f"with axioms [{', '.join(ax)}] only" if ax
                 else "which depends on no axioms at all")
    log = (f"Cycle 23 pipeline run {run_file} (SHA-256 "
           f"{run_sha[:16]}…): PASS, {n_checks} checks, 0 "
           f"failures. VerifyClassics.lean exit 0 in {dur}s; "
           f"all {n_decls} declarations type-checked against "
           f"the Mathlib v4.36.0 pre-built cache, including "
           f"the new {decl} ({title}){half_note} "
           f"{ax_phrase}. Type-checked locally against "
           f"Mathlib v4.36.0 pre-built .olean cache, upstream "
           f"proofs not recompiled from source. "
           f"Run record in lean-test/runs/{run_file} "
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
            "reason": (f"Cycle 23: minted from the pipeline "
                       f"PASS run {run_file} — the material "
                       f"event that admitted "
                       f"{title} ({thm_id})"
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

(HERE / "vrf-mints.json").write_text(
    json.dumps(mints, indent=1, ensure_ascii=False) + "\n",
    encoding="utf-8")
pipeline_run = {
    "run_file": f"lean-test/runs/{run_file}",
    "run_file_sha256": run_sha,
    "result": "PASS",
    "checks": n_checks,
    "verifyclassics_duration_seconds": dur,
    "verifyclassics_sha256": pin,
    "declarations": n_decls,
    "tight_bounds": run["verifyclassics"]["axioms"],
}
(HERE / "pipeline-run.json").write_text(
    json.dumps(pipeline_run, indent=1, ensure_ascii=False) + "\n",
    encoding="utf-8")
print("vrf-mints.json (8 records) + pipeline-run.json written "
      "(canonical model and canonical lean-test/runs untouched "
      "— coordinator merges at integration)")
