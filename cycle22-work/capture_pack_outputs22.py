#!/usr/bin/env python3
"""Capture fresh verbatim outputs for the Cycle 22 evidence pack.

Run after staging + regeneration + v22 build:
  python3 cycle22-work/capture_pack_outputs22.py

Writes cycle22-work/pack-outputs22/*.txt. Exits non-zero if any
suite fails (break-proofs run last; they restore state).
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "cycle22-work" / "pack-outputs22"
OUT.mkdir(parents=True, exist_ok=True)

JOBS = [
    ("run_all_checks.txt",
     [sys.executable, "run_all_checks.py",
      "--base-model", "cycle22-work/base-model-cycle21.json",
      "--base-anchor", "cycle22-work/base-anchor-cycle21.json"]),
    ("test_model.txt", [sys.executable, "model/test_model.py"]),
    ("test_prototype.txt",
     [sys.executable, "model/test_prototype.py"]),
    ("pipeline_unit.txt",
     [sys.executable, "lean-test/test_verify_pipeline.py"]),
    ("validate_bundle.txt",
     [sys.executable, "cycle22-work/ws-a/validate_bundle.py"]),
]

NODE_SUITES = [
    "cycle20-work/test_query_engine.js",
    "cycle20-work/test_widgets.js",
    "cycle20-work/ws-d/test_graph_v2.js",
    "cycle21-work/ws-a/test_partA_query.js",
    "cycle21-work/ws-a/test_partA_graph.js",
    "cycle22-work/ws-d/test_polish22_query.js",
    "cycle22-work/ws-c/test_clusters.js",
]


def run(cmd):
    r = subprocess.run(cmd, cwd=str(ROOT), capture_output=True,
                       text=True)
    return r.returncode, r.stdout + r.stderr


def main():
    failed = []
    for name, cmd in JOBS:
        code, out = run(cmd)
        (OUT / name).write_text(out, encoding="utf-8")
        print(f"{name}: exit {code}")
        if code != 0:
            failed.append(name)
    node_out = []
    for suite in NODE_SUITES:
        code, out = run(["node", suite])
        node_out.append(f"$ node {suite}\n{out}\n[exit {code}]\n")
        print(f"{suite}: exit {code}")
        if code != 0:
            failed.append(suite)
    (OUT / "node_suites.txt").write_text("\n".join(node_out),
                                         encoding="utf-8")
    code, out = run([sys.executable,
                     "cycle22-work/breakproofs/run_breakproofs.py"])
    (OUT / "breakproofs.txt").write_text(out, encoding="utf-8")
    print(f"breakproofs: exit {code}")
    if code != 0:
        failed.append("breakproofs")
    if failed:
        print(f"CAPTURE FAILED: {failed}")
        return 1
    print("CAPTURE OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
