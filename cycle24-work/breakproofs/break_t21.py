#!/usr/bin/env python3
"""Cycle 24 Inc 3 fix-pass break-proof for T21 (no
bare-homepage source URLs, added after Gemini's B3 catch).

Mutates a COPY of the model in a temp dir and runs the real
model/test_model.py against it. A break-proof passes iff the
suite exits non-zero AND reports the T21 FAIL line.

Mutations:
  T21-1  MN-SRC-000105 source_url -> bare homepage.
  T21-2  MN-THM-000039 source_url array gains a bare
         homepage entry.
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MODEL = ROOT / "model" / "mathnet-model-v1.json"
OUTDIR = Path(__file__).resolve().parent

model = json.loads(MODEL.read_text(encoding="utf-8"))


def run_suite(model_path):
    return subprocess.run(
        [sys.executable, str(ROOT / "model" / "test_model.py"),
         str(model_path)],
        capture_output=True, text=True, cwd=str(ROOT / "model"))


def mut_src(m):
    for s in m["sources"]:
        if s["id"] == "MN-SRC-000105":
            s["source_url"] = "https://www.math.mcgill.ca/"
    return m


def mut_thm(m):
    for t in m["theorems"]:
        if t["id"] == "MN-THM-000039":
            t["source_url"] = list(t.get("source_url") or []) + [
                "https://www.nonagon.org/"]
    return m


MUTATIONS = [
    ("T21-1", "MN-SRC-000105 -> bare homepage", mut_src),
    ("T21-2", "MN-THM-000039 gains bare homepage", mut_thm),
]

results = []
for name, desc, fn in MUTATIONS:
    import copy
    m = fn(copy.deepcopy(model))
    with tempfile.TemporaryDirectory() as td:
        mp = Path(td) / "model.json"
        mp.write_text(json.dumps(m, ensure_ascii=False),
                      encoding="utf-8")
        proc = run_suite(mp)
    caught = (proc.returncode != 0
              and "FAIL T21" in proc.stdout)
    results.append((name, desc, caught, proc))
    print(f"{name} {desc}: "
          f"{'CAUGHT' if caught else 'MISSED'} "
          f"(exit {proc.returncode})")
    if not caught:
        print(proc.stdout[-2000:])
        print(proc.stderr[-500:])

ok = all(c for _, _, c, _ in results)
log = OUTDIR / "break_t21.log"
log.write_text(
    "\n".join(
        f"{n} {d}: {'CAUGHT' if c else 'MISSED'} "
        f"(exit {p.returncode})"
        for n, d, c, p in results)
    + f"\nRESULT: {sum(1 for _, _, c, _ in results if c)}/"
      f"{len(results)} caught\n",
    encoding="utf-8")
print(f"RESULT: {sum(1 for _, _, c, _ in results if c)}/"
      f"{len(results)} caught")
sys.exit(0 if ok else 1)
