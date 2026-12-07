#!/usr/bin/env python3
"""Cycle 23 WS-B: build the staged tree for the pipeline run.

Mirrors the Cycle 22 WS-B stage layout. The canonical model is
NOT edited: the staged model is a copy carrying the new
VerifyClassics SHA pin and the eight new formal-proof records
(cycle23-work/ws-b/fml-drafts.json, axioms_used corrected from
axioms-observed.json when present). The staged lean-test tree
carries the WS-B draft VerifyClassics.lean / verify_pipeline.py /
test_verify_pipeline.py; leantest/.lake is symlinked to the
canonical pre-built cache (the pipeline's olean presence check
and `lake env lean` resolve through it).

Run AFTER the direct scratch type-check passes and
axioms-observed.json + tightened VERIFY_MAX_AXIOMS are final.
Refuses to stage if the draft VerifyClassics SHA does not match
the SHA recorded in direct-lean-run.txt (the file that was
actually type-checked).
"""
import hashlib
import json
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
STAGE = HERE / "stage"
DRAFT_VERIFY = HERE / "VerifyClassics.lean"
OBSERVED = HERE / "axioms-observed.json"
FML_DRAFTS = HERE / "fml-drafts.json"

draft_sha = hashlib.sha256(DRAFT_VERIFY.read_bytes()).hexdigest()
direct = (HERE / "direct-lean-run.txt").read_text(encoding="utf-8")
assert f"verifyclassics_sha256: {draft_sha}" in direct, (
    "draft VerifyClassics.lean SHA != SHA type-checked in "
    "direct-lean-run.txt — re-run the direct check first")
assert "exit_code: 0" in direct, "direct run did not exit 0"

observed = json.loads(OBSERVED.read_text(encoding="utf-8"))
fmls = json.loads(FML_DRAFTS.read_text(encoding="utf-8"))
for f in fmls:
    decl = f["mathlib_declaration"]
    assert decl in observed, f"{decl} missing from observed axioms"
    f["axioms_used"] = observed[decl]
    f["author_note"] = (
        "Formalisation written by a Muse AI subagent (Banzai) "
        "as an application of the named Mathlib declaration — "
        "translation of an existing result, not a discovery. "
        "axioms_used is set from the direct type-check of "
        "VerifyClassics.lean (6 Dec 2026, exit 0) and corrected "
        "to the pipeline run's actual values by the mint step "
        "if they differ.")

model = json.loads(
    (ROOT / "model" / "mathnet-model-v1.json").read_text(
        encoding="utf-8"))
assert len(model["formal_proofs"]) == 30, (
    "canonical model formal_proofs != 30 — stage base moved")
model["environment"]["verify_file_sha256"] = draft_sha
model["formal_proofs"].extend(fmls)
assert len(model["formal_proofs"]) == 38

if STAGE.exists():
    shutil.rmtree(STAGE)
(STAGE / "model").mkdir(parents=True)
(STAGE / "lean-test" / "leantest" / "Leantest").mkdir(parents=True)
(STAGE / "lean-test" / "runs").mkdir(parents=True)
(STAGE / "model" / "mathnet-model-v1.json").write_text(
    json.dumps(model, indent=1, ensure_ascii=False) + "\n",
    encoding="utf-8")
shutil.copy(HERE / "verify_pipeline.py",
            STAGE / "lean-test" / "verify_pipeline.py")
shutil.copy(HERE / "test_verify_pipeline.py",
            STAGE / "lean-test" / "test_verify_pipeline.py")
shutil.copy(ROOT / "lean-test" / "Test.lean",
            STAGE / "lean-test" / "Test.lean")
for name in ("Leantest.lean", "Main.lean", "lakefile.toml",
             "lake-manifest.json", "lean-toolchain"):
    shutil.copy(ROOT / "lean-test" / "leantest" / name,
                STAGE / "lean-test" / "leantest" / name)
shutil.copy(ROOT / "lean-test" / "leantest" / "Leantest"
            / "Basic.lean",
            STAGE / "lean-test" / "leantest" / "Leantest"
            / "Basic.lean")
shutil.copy(DRAFT_VERIFY,
            STAGE / "lean-test" / "leantest" / "Leantest"
            / "VerifyClassics.lean")
(STAGE / "lean-test" / "leantest" / ".lake").symlink_to(
    ROOT / "lean-test" / "leantest" / ".lake",
    target_is_directory=True)
print(f"stage built: pin {draft_sha}, 38 formal proofs, "
      f".lake symlinked")
