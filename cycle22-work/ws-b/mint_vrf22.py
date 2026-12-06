#!/usr/bin/env python3
"""Cycle 22 WS-B: mint MN-VRF-000025..31 FROM the pipeline run file.

Mirrors cycle21-work/ws-b/mint_vrf21.py, adapted to the Cycle 22
disk-only constraint: the canonical model, canonical lean-test/
files and the WS-A admissions bundle are NOT edited — minted
records go into cycle22-work/ws-b/vrf-mints.json and the
pipeline_run record into cycle22-work/ws-b/pipeline-run.json for
the coordinator to merge (bundle vrf_mints +
bundle_notes.pipeline_run) at integration. Every number
(duration, check count, timestamp, per-declaration axioms) is
read from the run file, never typed by hand. Refuses non-PASS
runs and pin mismatches.

Well-Ordering (Nat.find_spec + Nat.find_min') and the Division
Algorithm (Nat.div_add_mod + Nat.mod_lt) each carry two mints:
each theorem's formalisation rests on two declarations and the
pipeline checks both. Nat.div_add_mod and Nat.mod_lt are Lean
core declarations (Init), so their logs carry the core-toolchain
boundary sentence as well as the Mathlib-cache sentence.
"""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
STAGE = HERE / "stage"
LATEST = STAGE / "lean-test" / "runs" / "latest.json"
BUNDLE_PATH = ROOT / "cycle22-work" / "ws-a" / "admissions-bundle.json"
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

bundle = json.loads(BUNDLE_PATH.read_text(encoding="utf-8"))
staged = json.loads(STAGED_MODEL.read_text(encoding="utf-8"))
pin = staged["environment"]["verify_file_sha256"]
assert run["environment"]["verify_file_sha256"] == pin, \
    "run verify_file_sha256 != staged model pin"
disk_sha = hashlib.sha256(STAGED_VERIFY.read_bytes()).hexdigest()
assert disk_sha == pin, "staged VerifyClassics.lean != pin"
# The staged VerifyClassics must be byte-identical to the WS-B
# deliverable the coordinator will install canonically.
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

CORE_SENTENCE = ("Lean core declarations type-checked against "
                 "the Lean 4.36.0 toolchain (commit 611c117b). ")
NEW = [("MN-FML-000024", "MN-VRF-000025", "MN-THM-000022",
        " (membership half; the conjunction example also "
        "proves the minimality half, MN-FML-000025)", False),
       ("MN-FML-000025", "MN-VRF-000026", "MN-THM-000022",
        " (minimality half; the conjunction example also "
        "proves the membership half, MN-FML-000024)", False),
       ("MN-FML-000026", "MN-VRF-000027", "MN-THM-000023",
        " (existence half; the same example also proves "
        "the remainder bound, MN-FML-000027)", True),
       ("MN-FML-000027", "MN-VRF-000028", "MN-THM-000023",
        " (remainder-bound half; the same example also "
        "proves existence, MN-FML-000026)", True),
       ("MN-FML-000028", "MN-VRF-000029", "MN-THM-000024",
        "", False),
       ("MN-FML-000029", "MN-VRF-000030", "MN-THM-000025",
        "", False),
       ("MN-FML-000030", "MN-VRF-000031", "MN-THM-000026",
        "", False)]
thm_title = {t["id"]: t["title"] for t in bundle["theorems"]}
fml = {f["id"]: f for f in bundle["formal_proofs"]}
staged_fml = {f["id"]: f for f in staged["formal_proofs"]}
mints = []
for fml_id, vrf_id, thm_id, half_note, is_core in NEW:
    f = fml[fml_id]
    decl = f["mathlib_declaration"]
    ax = axioms_by_decl[decl]
    assert f["axioms_used"] == ax, \
        (f"{fml_id}: bundle axioms {f['axioms_used']} != run "
         f"{ax} — bundle must be corrected from the run file")
    assert staged_fml[fml_id]["axioms_used"] == ax, \
        f"{fml_id}: staged-model axioms != run {ax}"
    assert f["verification_logs"] == [vrf_id]
    ax_phrase = (f"with axioms [{', '.join(ax)}] only" if ax
                 else "which depends on no axioms at all")
    log = (f"Cycle 22 pipeline run {run_file} (SHA-256 "
           f"{run_sha[:16]}…): PASS, {n_checks} checks, 0 "
           f"failures. VerifyClassics.lean exit 0 in {dur}s; "
           f"all {n_decls} declarations type-checked against "
           f"the Mathlib v4.36.0 pre-built cache, including "
           f"the new {decl} ({thm_title[thm_id]}){half_note} "
           f"{ax_phrase}. Type-checked locally against "
           f"Mathlib v4.36.0 pre-built .olean cache, upstream "
           f"proofs not recompiled from source. "
           + (CORE_SENTENCE if is_core else "")
           + f"Run record in lean-test/runs/{run_file} "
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
            "reason": (f"Cycle 22: minted from the pipeline "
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
print("vrf-mints.json (7 records) + pipeline-run.json written "
      "(canonical model, canonical lean-test/runs and WS-A "
      "bundle untouched — coordinator merges at integration)")
