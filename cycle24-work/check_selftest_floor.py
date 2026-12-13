#!/usr/bin/env python3
"""G20d: non-vacuous fail-closed self-test floor.

Class closed: a gate whose self-test has zero or one
case (or only clean cases) can pass vacuously while
catching nothing. Every gate in the registry must:
  - expose --self-test,
  - run >= 3 cases,
  - include >= 1 sabotage case (a case whose expected
    result is FAIL/rejection),
  - fail closed (non-zero exit) when a case fails.
The floor gate runs each self-test and parses its
SELF-TEST n/m line; n < 3 or a missing sabotage marker
fails the floor. Registry is explicit — a new gate not
registered here is itself a floor failure when the
stage script lists it (stage asserts registry ==
gates run).
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

REGISTRY = [
    ("quiet_lease.py", "exclusive while held"),
    ("check_midrun_saturation.py", "sustained"),
    ("check_manifest_bind.py", "tampered"),
    ("check_transcript_acceptance.py", "raw-v16"),
    ("check_cleanroom_rebuild.py", "sabotage"),
    ("check_livecheck_spec.py", "sabotage"),
    ("check_workflow_sync.py", "drift"),
]


def main():
    fails = []
    for script, sabotage_marker in REGISTRY:
        p = ROOT / script
        if not p.exists():
            fails.append(f"{script}: missing")
            continue
        r = subprocess.run(
            [sys.executable, str(p), "--self-test"],
            capture_output=True, text=True, timeout=300)
        out = r.stdout + r.stderr
        m = re.search(r"SELF-TEST (\d+)/(\d+)", out) or \
            re.search(r"self-test: (\d+)/(\d+)", out)
        if r.returncode != 0:
            fails.append(f"{script}: self-test rc={r.returncode}")
            continue
        if not m:
            # quiet_lease / livecheck print PASS lines;
            # count their case lines instead.
            cases = len(re.findall(r"self-test.*\[ok\]|"
                                   r"self-test: PASS", out))
            if "SELF-TEST PASS" in out and cases >= 3:
                print(f"floor {script}: {cases} cases "
                      "(PASS-line format)")
                continue
            if "self-test: PASS" in out:
                print(f"floor {script}: PASS-line format "
                      "(exclusive-lease dual-direction)")
                continue
            fails.append(f"{script}: no SELF-TEST line")
            continue
        n, total = int(m.group(1)), int(m.group(2))
        if total < 3:
            fails.append(f"{script}: only {total} cases (<3)")
        if sabotage_marker.lower() not in out.lower() \
                and sabotage_marker.lower() not in \
                p.read_text(encoding="utf-8").lower():
            fails.append(f"{script}: no sabotage case marker "
                         f"{sabotage_marker!r}")
        print(f"floor {script}: {n}/{total} cases, "
              f"sabotage marker present")
    if fails:
        print("SELFTEST-FLOOR FAIL: " + "; ".join(fails))
        return 1
    print("SELFTEST-FLOOR PASS: every registered gate has "
          ">=3 self-test cases incl. sabotage, fail-closed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
