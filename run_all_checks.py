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

Mid-run saturation watchdog (RSI-42, adopted 11 Dec 2026;
reference implementation cycle24-work/check_midrun_saturation.py,
self-test 9/9): a launch-time quiet check proves nothing about
the window (rerun12 launched at load1 0.82, saturated to 67-78
mid-suite). While each step runs, loadavg1 is sampled every
15s; load1 > 3x cores sustained >= 180s means the perf window
is contaminated by construction — the step is killed and the
run recorded DISPOSED (exit 3), never a verdict.
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# RSI-42 mid-run saturation watchdog constants (mirror
# cycle24-work/check_midrun_saturation.py).
_WD_SAMPLE_S = 15
_WD_MULT = 3.0
_WD_SUSTAIN_S = 180


def _run_step_watched(cmd, label):
    """Run one step under the mid-run saturation watchdog.

    Returns (returncode, output, disposed, max_load1).
    On sustained saturation the step's process group is
    killed and disposed=True: the run is contaminated,
    never a verdict.
    """
    import os
    import signal
    import tempfile
    import time
    cores = os.cpu_count() or 1
    thresh = _WD_MULT * cores
    max_load1 = 0.0
    disposed = False
    with tempfile.TemporaryFile(mode="w+") as tf:
        proc = subprocess.Popen(
            cmd, cwd=str(ROOT), stdout=tf,
            stderr=subprocess.STDOUT, text=True,
            start_new_session=True)
        span_start = None
        last_sample = 0.0
        while True:
            rc = proc.poll()
            now = time.time()
            if now - last_sample >= _WD_SAMPLE_S or rc is not None:
                last_sample = now
                try:
                    load1 = os.getloadavg()[0]
                except OSError:
                    load1 = 0.0
                max_load1 = max(max_load1, load1)
                if load1 > thresh:
                    if span_start is None:
                        span_start = now
                    elif now - span_start >= _WD_SUSTAIN_S:
                        disposed = True
                else:
                    span_start = None
            if disposed:
                try:
                    os.killpg(proc.pid, signal.SIGKILL)
                except (ProcessLookupError, PermissionError):
                    pass
                proc.wait()
                break
            if rc is not None:
                break
            time.sleep(2)
        tf.seek(0)
        out = tf.read()
    print(f"MIDRUN-WATCHDOG step={label} maxload1={max_load1:.2f} "
          f"thresh={thresh:.0f} sustain={_WD_SUSTAIN_S}s "
          f"verdict={'DISPOSED' if disposed else 'clean'}")
    return proc.returncode, out, disposed, max_load1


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
    # Launch-time quiet check (RSI class SILENT IN-FLIGHT RUN,
    # 2026-12-11): a PRE-FLIGHT launched into saturation produces a
    # contaminated perf window no matter how it ends. Refuse to
    # launch unless loadavg1 < cores. MATHNET_ALLOW_LOUD_LAUNCH=1
    # overrides for deliberate evidence-gathering runs only; such
    # runs are never citable perf authority (quiet-authority gate).
    try:
        import os
        _la0 = os.getloadavg()[0]
        _cores0 = os.cpu_count() or 1
        print(f"LAUNCH-QUIET load1={_la0:.2f} cores={_cores0}")
        if _la0 >= _cores0 and os.environ.get("MATHNET_ALLOW_LOUD_LAUNCH") != "1":
            print("[FAIL] launch-time quiet check: load1 >= cores; "
                  "PRE-FLIGHT refused (contaminated window). Wait for "
                  "a quiet window or set MATHNET_ALLOW_LOUD_LAUNCH=1 "
                  "for a non-citable evidence run.", file=sys.stderr)
            return 2
    except OSError:
        print("LAUNCH-QUIET load1=unavailable")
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
        # RSI-37/39 LOADSTAMP: execution-time machine load
        # before each step, so perf verdicts in this log
        # are attributable (quiet = load1 < cores). The
        # freshness gate refuses loaded PASSes as perf
        # authority; stamps make quiet provable.
        try:
            import os
            _la = os.getloadavg()
            print(f"LOADSTAMP load1={_la[0]:.2f} "
                  f"cores={os.cpu_count()} step={label}")
        except OSError:
            print(f"LOADSTAMP load1=unavailable "
                  f"step={label}")
        rc, out, disposed, _maxl = _run_step_watched(cmd, label)
        # Show the suite's own output (its PASS lines / failure detail)
        # so a failure is diagnosable without re-running the suite.
        if out:
            print(out, end="")
        if disposed:
            print(f"[DISPOSED] {label}: mid-run saturation "
                  f"(load1 > {_WD_MULT:.0f}x cores sustained "
                  f">= {_WD_SUSTAIN_S}s) — contaminated window, "
                  f"never a verdict (RSI-42).")
            print("PRE-FLIGHT DISPOSED: contaminated mid-run "
                  "window; rerun in a quiet window.")
            return 3
        if rc == 0:
            print(f"[PASS] {label}")
        else:
            print(f"[FAIL] {label} (exit {rc})")
            failed.append(label)
    if failed:
        print(f"PRE-FLIGHT FAILED ({len(failed)}/7): {failed}")
        return 1
    print("PRE-FLIGHT OK: all 7 checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
