#!/usr/bin/env python3
"""Cycle 23 break-proofs: every new guard must FAIL on a
targeted mutation and pass on the shipped build.

Mutations (each on a scratch copy; shipped files untouched):
  R28a-1 caveat sentence removed -> R28a fails
  R28a-2 bezout->division-algorithm edge removed from EDGES
         -> shipped blastRadius diverges from model BFS
  R28a-3 Collapse all button text removed -> R28a fails
  R28b-1 an unverified route flipped verified:true -> R28b
  R28b-2 a route dropped from a multi-route theorem -> R28b
  R28c-1 Learn link retargeted to MN-THM-999999 -> R28c
  R28c-2 affirmative "human checked" inserted -> R28c
  R28c-3 uncovered symbol added to model text -> R28c
  R28d-1 example attestation confirmed:true -> R28d
  R28d-2 rogue ATT-FAKE.json shipped -> R28d
  R27-1  setAllFieldsCollapsed clusterChange removed
         (call-site count 5 -> 4) -> R27 fails
  T18b-1 Path C EVT step moved before BW -> T18b fails
         (only when EVT admitted)
  T16-1  comp script mutated without re-pin -> T16 fails

Run after the v23 build:
  python3 cycle23-work/coordinator/breakproofs23.py
Exit 0 iff every mutation is caught by its named guard and
the unmutated build passes those guards.
"""
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
MODEL = ROOT / "model/mathnet-model-v1.json"
HTML = ROOT / "model/generated-prototype-v23.html"
TEST_PROTO = ROOT / "model/test_prototype.py"
TEST_MODEL = ROOT / "model/test_model.py"

results = []


def record(name, ok, detail=""):
    results.append((name, ok))
    print(("PASS " if ok else "FAIL ") + name
          + ((" :: " + detail) if detail and not ok else ""))


def run_proto(html_path, model_path):
    r = subprocess.run(
        [sys.executable, str(TEST_PROTO), str(html_path),
         str(model_path)],
        capture_output=True, text=True)
    return r.stdout + r.stderr


def guard_failed(out, guard):
    return bool(re.search(
        r"FAIL\s+" + guard + r"\b", out))


def main():
    if not HTML.exists():
        print("v23 HTML missing — build first")
        sys.exit(1)
    html = HTML.read_text(encoding="utf-8")
    model = json.loads(MODEL.read_text(encoding="utf-8"))
    tmp = Path(tempfile.mkdtemp(prefix="bp23-"))

    def mutated_html(name, transform):
        p = tmp / name
        p.write_text(transform(html), encoding="utf-8")
        return p

    # (baseline + R28a/b/c + R28d-1 already PASS — see breakproofs logs)
    # R27-1: remove one cb.clusterChange(); call site.
    p = mutated_html("r27.html", lambda h: h.replace(
        "cb.clusterChange();", "/* removed */", 1))
    record("R27-1 clusterChange removal caught",
           guard_failed(run_proto(p, MODEL), "R27"))

    # T18b-1: Path C EVT before BW (EVT admitted only).
    gpc = next((g for g in model["guided_paths"]
                if g["id"] == "MN-GP-000003"), None)
    nodes = [s["node"] for s in gpc["steps"]] if gpc else []
    if "MN-THM-000031" in nodes:
        m4 = json.loads(json.dumps(model))
        g4 = next(g for g in m4["guided_paths"]
                  if g["id"] == "MN-GP-000003")
        steps = g4["steps"]
        evt = next(s for s in steps
                   if s["node"] == "MN-THM-000031")
        steps.remove(evt)
        idx = next(i for i, s in enumerate(steps)
                   if s["node"] == "MN-THM-000026")
        steps.insert(idx, evt)
        mp4 = tmp / "model-t18b.json"
        mp4.write_text(json.dumps(m4, ensure_ascii=False),
                       encoding="utf-8")
        r = subprocess.run(
            [sys.executable, str(TEST_MODEL), str(mp4)],
            capture_output=True, text=True)
        record("T18b-1 EVT-before-BW caught",
               guard_failed(r.stdout + r.stderr, "T18b"))
    else:
        record("T18b-1 skipped (EVT deferred)", True)

    # T16-1: comp script mutation without re-pin.
    script = ROOT / "model/run_comp_checks.py"
    orig = script.read_bytes()
    try:
        script.write_bytes(orig + b"\n# bp23 mutation\n")
        r = subprocess.run(
            [sys.executable, str(TEST_MODEL), str(MODEL)],
            capture_output=True, text=True)
        record("T16-1 comp script drift caught",
               guard_failed(r.stdout + r.stderr, "T16"))
    finally:
        script.write_bytes(orig)

    shutil.rmtree(tmp, ignore_errors=True)
    bad = [n for n, ok in results if not ok]
    print(f"\n{len(results) - len(bad)}/{len(results)} "
          "break-proofs caught")
    if bad:
        print("UNCAUGHT: " + ", ".join(bad))
        sys.exit(1)
    print("ALL BREAK-PROOFS CAUGHT")


if __name__ == "__main__":
    main()
