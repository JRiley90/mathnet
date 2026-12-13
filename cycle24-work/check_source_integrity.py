#!/usr/bin/env python3
"""RSI-23 gate: source integrity + killed-mid-restore detection.

Incident class (9 Dec 2026 18:06 VM restart): a source-mutation
break-proof runner was SIGTERM'd mid-case; model/graph_v2.js was
left in the R34-4 mutated state (atmoShouldRun stop-line removed).
Restore lived only in the runner's finally block, which a kill
bypasses. A second agent found and restored it by hand. The same
drift is legitimate WHILE a mutation test is in flight — the gate
must tell "mutation in flight under a live runner" apart from
"killed mid-restore".

Rule: mutation runners write breakproofs/.mutation-active.json
{case, file, orig_sha, backup, pid} BEFORE mutating and delete it
after SHA-verified restore. This gate:
  exit 0 PASS      every manifest file's blob SHA matches expected
  exit 3 IN-FLIGHT drift exists but every drifted file is covered
                   by a mutation manifest whose pid is alive
  exit 1 FAIL      drift with no live mutation manifest (killed
                   mid-restore or unauthorised edit) — restore
                   from the manifest backup / ship-state source
  exit 2           malformed manifest/inputs (fail closed)

Usage:
  check_source_integrity.py --manifest source-integrity.json
  check_source_integrity.py --self-test
"""
import argparse
import hashlib
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MUTATION_MANIFEST = ROOT / "cycle24-work" / "breakproofs" / ".mutation-active.json"


def blob_sha(path):
    d = Path(path).read_bytes()
    return hashlib.sha1(b"blob " + str(len(d)).encode() + b"\0" + d).hexdigest()


def pid_alive(pid):
    try:
        os.kill(int(pid), 0)
        return True
    except (OSError, ValueError, TypeError):
        return False


def evaluate(expected, actual, mutation):
    drifted = [f for f in expected if actual.get(f) != expected[f]]
    if not drifted:
        return 0, f"PASS source integrity: {len(expected)}/{len(expected)} blob SHAs match"
    covered = set()
    if mutation and pid_alive(mutation.get("pid")):
        covered = {mutation.get("file")}
    uncovered = [f for f in drifted if f not in covered]
    if uncovered:
        return 1, ("FAIL source integrity — drifted with no live mutation manifest "
                   "(killed mid-restore?): " + ", ".join(uncovered))
    return 3, ("IN-FLIGHT source mutation under live runner pid "
               f"{mutation.get('pid')} case {mutation.get('case')}: "
               + ", ".join(drifted))


def self_test():
    exp = {"a.js": "aaa", "b.js": "bbb"}
    cases = []
    cases.append(("clean PASS", evaluate(exp, dict(exp), None)[0] == 0))
    code, msg = evaluate(exp, {"a.js": "xxx", "b.js": "bbb"}, None)
    cases.append(("drift FAILs naming file", code == 1 and "a.js" in msg))
    mut = {"case": "R34-4", "file": "a.js", "pid": os.getpid()}
    code, msg = evaluate(exp, {"a.js": "xxx", "b.js": "bbb"}, mut)
    cases.append(("live mutation IN-FLIGHT", code == 3))
    mut_dead = {"case": "R34-4", "file": "a.js", "pid": 999999}
    code, msg = evaluate(exp, {"a.js": "xxx", "b.js": "bbb"}, mut_dead)
    cases.append(("dead-pid mutation FAILs", code == 1))
    code, msg = evaluate(exp, {"a.js": "xxx", "b.js": "yyy"}, mut)
    cases.append(("uncovered drift FAILs despite live mutation",
                  code == 1 and "b.js" in msg))
    failed = [n for n, ok in cases if not ok]
    for n, ok in cases:
        print(("PASS " if ok else "FAIL ") + n)
    print(f"self-test: {len(cases) - len(failed)}/{len(cases)}")
    return 1 if failed else 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest")
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()
    if args.self_test:
        return self_test()
    if not args.manifest:
        print("FAIL-CLOSED: --manifest required")
        return 2
    try:
        expected = json.loads(Path(args.manifest).read_text(encoding="utf-8"))
        if not isinstance(expected, dict) or not expected:
            raise ValueError("manifest must be a non-empty JSON object")
        actual = {f: blob_sha(ROOT / f) for f in expected}
    except (OSError, ValueError) as exc:
        print(f"FAIL-CLOSED: {exc}")
        return 2
    mutation = None
    if MUTATION_MANIFEST.is_file():
        try:
            mutation = json.loads(MUTATION_MANIFEST.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            print("FAIL-CLOSED: malformed .mutation-active.json")
            return 2
    code, msg = evaluate(expected, actual, mutation)
    print(msg)
    return code


if __name__ == "__main__":
    sys.exit(main())
