#!/usr/bin/env python3
"""MATHNET Cycle 1 — Automated Lean verification pipeline (Step 2).

Re-runs the Lean verification that underpins MATHNET Dimension 3 and
records the run as a machine-readable log, so "Formally Verified" is
never a hand-typed claim again.

What it does, in order:
  1. Checks VerifyClassics.lean's SHA-256 against the pinned value in
     mathnet-model-v1.json (environment.verify_file_sha256).
  2. Checks the file contains no `sorry` / `sorryAx` as code (comment
     mentions of "no sorryAx" do not count — comments are stripped first).
  3. Runs `lake env lean Leantest/VerifyClassics.lean` in leantest/
     (Lean 4.36.0, Mathlib rev fc4f59e, pre-built .olean cache) and
     captures exit code, duration and stdout.
  4. Parses the five `#print axioms` lines from stdout — each must be
     exactly [propext, Classical.choice, Quot.sound], no sorryAx.
  5. Runs the core-Lean smoke test `lean Test.lean` (lean-test/Test.lean)
     and requires exit 0.
  6. Writes a run record JSON to lean-test/runs/run-<UTC timestamp>.json
     and prints a PASS/FAIL summary.

Boundary (frozen, from the model + audit §18.3): this type-checks locally
against the Mathlib v4.36.0 pre-built .olean cache; upstream Mathlib
proofs are NOT recompiled from source. The run record states that
boundary verbatim — it never claims a from-source recompile.

Exit 0 only if every check passes; exit 1 otherwise, with the failing
check named. No model file, prototype HTML or GitHub state is changed
by this script — it only reads them and writes its own run log.

Usage:
  python3 verify_pipeline.py [--timeout 900]
"""
import hashlib
import json
import os
import re
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
LEANTEST = HERE / "leantest"
MODEL = HERE.parent / "model" / "mathnet-model-v1.json"
VERIFY_FILE = LEANTEST / "Leantest" / "VerifyClassics.lean"
TEST_FILE = HERE / "Test.lean"
RUNS_DIR = HERE / "runs"

BOUNDARY = (
    "Type-checked locally against Mathlib v4.36.0 pre-built .olean cache, "
    "upstream proofs not recompiled from source."
)
EXPECTED_AXIOMS = ["propext", "Classical.choice", "Quot.sound"]
EXPECTED_DECLS = [
    "Nat.infinite_setOfPred_prime",
    "irrational_sqrt_two",
    "Finset.sum_range_id",
    "EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two",
    "norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero",
]

ELAN_BIN = Path.home() / ".elan" / "bin"


def env_with_elan():
    env = dict(os.environ)
    if ELAN_BIN.is_dir():
        env["PATH"] = str(ELAN_BIN) + os.pathsep + env.get("PATH", "")
    return env


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def strip_comments(text):
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


def run(cmd, cwd, timeout):
    start = time.monotonic()
    proc = subprocess.run(
        cmd, cwd=str(cwd), env=env_with_elan(),
        capture_output=True, text=True, timeout=timeout,
    )
    return proc, time.monotonic() - start


def main():
    timeout = 900
    if "--timeout" in sys.argv:
        timeout = int(sys.argv[sys.argv.index("--timeout") + 1])

    checks = []
    failures = []

    def check(name, ok, detail=""):
        checks.append({"name": name, "ok": bool(ok), "detail": str(detail)})
        if not ok:
            failures.append(name)
        print(f"  {'PASS' if ok else 'FAIL'} {name} {detail}")

    print("MATHNET Lean verification pipeline — Cycle 1 (Step 2)")
    started = datetime.now(timezone.utc).isoformat()

    # --- 1. Pinned file hash ---
    model = json.loads(MODEL.read_text())
    pinned = model["environment"]["verify_file_sha256"]
    actual = sha256(VERIFY_FILE)
    check("verify_file_sha256_matches_model", actual == pinned,
          f"{actual[:12]}… vs pinned {pinned[:12]}…")

    # --- 2. No sorry in code ---
    code = strip_comments(VERIFY_FILE.read_text())
    sorry_hits = re.findall(r"\bsorry\b|\bsorryAx\b", code)
    check("no_sorry_in_verify_file", not sorry_hits, f"hits={sorry_hits}")
    test_code = strip_comments(TEST_FILE.read_text())
    check("no_sorry_in_test_file", not re.findall(r"\bsorry\b", test_code))

    # --- 3. Lean toolchain / Mathlib rev (recorded, from the project files) ---
    toolchain = (LEANTEST / "lean-toolchain").read_text().strip()
    manifest = json.loads((LEANTEST / "lake-manifest.json").read_text())
    mathlib_rev = next(
        (p["rev"] for p in manifest.get("packages", [])
         if p.get("name") == "mathlib"), "unknown")
    print(f"  toolchain={toolchain} mathlib_rev={mathlib_rev}")

    # --- 4. Run VerifyClassics.lean ---
    try:
        proc, dur = run(["lake", "env", "lean", "Leantest/VerifyClassics.lean"],
                        LEANTEST, timeout)
        check("verifyclassics_exit_0", proc.returncode == 0,
              f"exit={proc.returncode} duration={dur:.1f}s")
        stdout = proc.stdout or ""
        stderr = proc.stderr or ""
    except subprocess.TimeoutExpired:
        check("verifyclassics_exit_0", False, f"timeout after {timeout}s")
        stdout, stderr, dur = "", "", float(timeout)

    # --- 5. Parse #print axioms lines ---
    # Lean 4 prints:  'Decl.name' depends on axioms: [propext, ...]
    # Long lines may wrap mid-list, so parse the joined stdout with
    # whitespace normalised, not line by line.
    axioms = {}
    flat = re.sub(r"\s+", " ", stdout)
    for m in re.finditer(r"'([^']+)' depends on axioms: \[([^\]]*)\]", flat):
        axioms[m.group(1)] = [a.strip() for a in m.group(2).split(",") if a.strip()]
    for decl in EXPECTED_DECLS:
        got = axioms.get(decl)
        check(f"axioms_{decl}", got == EXPECTED_AXIOMS, f"got={got}")
    check("axioms_all_five_present", len(axioms) == 5, f"found={len(axioms)}")

    # --- 6. Core-Lean smoke test (Test.lean, independent re-run) ---
    try:
        tproc, tdur = run(["lean", "Test.lean"], HERE, 180)
        check("test_lean_exit_0", tproc.returncode == 0,
              f"exit={tproc.returncode} duration={tdur:.1f}s")
    except subprocess.TimeoutExpired:
        check("test_lean_exit_0", False, "timeout after 180s")
        tproc, tdur = None, 180.0

    passed = not failures
    record = {
        "pipeline": "MATHNET Cycle 1 — automated Lean verification (Step 2)",
        "run_started_utc": started,
        "run_finished_utc": datetime.now(timezone.utc).isoformat(),
        "result": "PASS" if passed else "FAIL",
        "boundary": BOUNDARY,
        "environment": {
            "lean_toolchain": toolchain,
            "mathlib_rev": mathlib_rev,
            "verify_file": "lean-test/leantest/Leantest/VerifyClassics.lean",
            "verify_file_sha256": actual,
            "pinned_sha256": pinned,
            "test_file": "lean-test/Test.lean",
            "test_file_sha256": sha256(TEST_FILE),
        },
        "verifyclassics": {
            "exit_code": proc.returncode if 'proc' in locals() else None,
            "duration_seconds": round(dur, 1),
            "axioms": axioms,
            "stdout": stdout,
            "stderr": stderr,
        },
        "test_lean": {
            "exit_code": tproc.returncode if tproc else None,
            "duration_seconds": round(tdur, 1),
        },
        "checks": checks,
        "failures": failures,
    }

    RUNS_DIR.mkdir(exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    out = RUNS_DIR / f"run-{stamp}.json"
    out.write_text(json.dumps(record, indent=2) + "\n")
    print(f"\nRun record: {out}")
    print(f"RESULT: {'PASS' if passed else 'FAIL'} — {len(checks)} checks, "
          f"{len(failures)} failures: {failures}")
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
