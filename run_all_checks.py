#!/usr/bin/env python3
"""MATHNET single local pre-flight command (Cycle 17, Gemini Cycle 17 (b)).

Runs all 7 local suites + the anchor-history check in one command,
before pack assembly — so a broken suite is caught locally instead of
in CI after the upload.

  python3 run_all_checks.py [--base-model <path> --base-anchor <path>]

The --base-model / --base-anchor pair is passed through to the
anchor-history step (check_anchor_history.py). Without them that step
runs in its no-arg git HEAD~1 mode, which FAILS LOUDLY in this
workspace (it is not a git checkout) — pass the explicit Cycle N-1
base files instead, e.g. for Cycle 17:

  python3 run_all_checks.py --base-model cycle17-work/base-model-cycle16.json \
      --base-anchor cycle17-work/base-anchor-cycle16.json

Steps (sequential, each run with sys.executable, cwd = repo root):
  1. model/test_model.py
  2. lean-test/test_verify_pipeline.py
  3. model/test_prototype.py
  4. model/check_committed_html.py
  5. model/query_model.py
  6. model/regenerate_chain.py --verify-only
  7. model/check_anchor_history.py [--base-model ... --base-anchor ...]

Prints [PASS] / [FAIL] per step. Exits 0 only if all 7 pass
("PRE-FLIGHT OK: all 7 checks passed."); otherwise prints
"PRE-FLIGHT FAILED (k/7): [failed labels]" and exits 1.
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def _parse_base_args(argv):
    base_model = None
    base_anchor = None
    i = 0
    while i < len(argv):
        if argv[i] == "--base-model" and i + 1 < len(argv):
            base_model = argv[i + 1]
            i += 2
        elif argv[i] == "--base-anchor" and i + 1 < len(argv):
            base_anchor = argv[i + 1]
            i += 2
        else:
            print(f"run_all_checks.py: unknown argument: {argv[i]}",
                  file=sys.stderr)
            print(__doc__, file=sys.stderr)
            sys.exit(2)
    if bool(base_model) != bool(base_anchor):
        print("run_all_checks.py: --base-model and --base-anchor must "
              "be given together.", file=sys.stderr)
        sys.exit(2)
    return base_model, base_anchor


def main():
    base_model, base_anchor = _parse_base_args(sys.argv[1:])
    if not base_model and not base_anchor and not (ROOT / ".git").exists():
        print(
            "[FAIL] check_anchor_history: no .git directory in this VM \u2014 "
            "pass --base-model <path> --base-anchor <path> explicitly",
            file=sys.stderr,
        )
        return 2
    anchor_cmd = [sys.executable, "model/check_anchor_history.py"]
    if base_model and base_anchor:
        anchor_cmd += ["--base-model", base_model,
                       "--base-anchor", base_anchor]
    steps = [
        ("model suite (T1-T19)", [sys.executable, "model/test_model.py"]),
        ("pipeline unit suite",
         [sys.executable, "lean-test/test_verify_pipeline.py"]),
        ("generated-HTML suite (R0-R35)",
         [sys.executable, "model/test_prototype.py"]),
        ("committed HTML freshness",
         [sys.executable, "model/check_committed_html.py"]),
        ("model query", [sys.executable, "model/query_model.py"]),
        ("chain verify-only",
         [sys.executable, "model/regenerate_chain.py", "--verify-only"]),
        ("anchor history", anchor_cmd),
    ]
    failed = []
    for label, cmd in steps:
        proc = subprocess.run(cmd, cwd=str(ROOT),
                              capture_output=True, text=True)
        # Show the suite's own output (its PASS lines / failure detail)
        # so a failure is diagnosable without re-running the suite.
        if proc.stdout:
            print(proc.stdout, end="")
        if proc.stderr:
            print(proc.stderr, end="", file=sys.stderr)
        if proc.returncode == 0:
            print(f"[PASS] {label}")
        else:
            print(f"[FAIL] {label} (exit {proc.returncode})")
            failed.append(label)
    if failed:
        print(f"PRE-FLIGHT FAILED ({len(failed)}/7): {failed}")
        return 1
    print("PRE-FLIGHT OK: all 7 checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
