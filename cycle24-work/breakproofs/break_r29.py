#!/usr/bin/env python3
"""Cycle 24 Inc 1 R29 break-proofs (Gemini §3.3).

Each mutation is applied to a COPY of generated-prototype-v24.html
and the real suite (model/test_prototype.py) is run against it.
A break-proof passes iff the suite exits non-zero AND reports
"FAIL R29". The shipped v24 file is never mutated.
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "model" / "generated-prototype-v24.html"
OUTDIR = Path(__file__).resolve().parent
html = SRC.read_text(encoding="utf-8")

MUTATIONS = [
    ("R29-1",
     "strip public-mathematics disclaimer phrase from footer",
     lambda h: h.replace(
         "does not claim ownership of the underlying "
         "mathematical theorems",
         "does not claim ownership", 1)),
    ("R29-2",
     "mutate one character of the Google Form URL",
     lambda h: h.replace("DqnbpA/viewform", "DqnbpB/viewform", 1)),
    ("R29-3",
     "insert affirmative 'human checked' claim into Contribute",
     lambda h: h.replace(
         '<section class="view" id="view-contribute" '
         'aria-label="Contribute to MATHNET">',
         '<section class="view" id="view-contribute" '
         'aria-label="Contribute to MATHNET">\n'
         '    <p>All proofs are human checked.</p>', 1)),
    ("R29-4",
     "strip no-ownership-transfer clause from Contribute",
     lambda h: h.replace("transfers no ownership",
                         "transfers ownership", 1)),
]

results = []
for name, desc, mutate in MUTATIONS:
    mutated = mutate(html)
    assert mutated != html, f"{name}: mutation did not apply"
    path = OUTDIR / f"{name.lower()}.html"
    path.write_text(mutated, encoding="utf-8")
    proc = subprocess.run(
        [sys.executable, str(ROOT / "model" / "test_prototype.py"),
         str(path)],
        capture_output=True, text=True, cwd=str(ROOT / "model"))
    caught = proc.returncode != 0 and "FAIL R29" in proc.stdout
    fail_lines = [ln for ln in proc.stdout.splitlines()
                  if ln.startswith("FAIL")]
    results.append((name, desc, caught, proc.returncode, fail_lines))
    print(f"{name} ({desc}): "
          f"{'CAUGHT' if caught else 'NOT CAUGHT'} "
          f"(suite exit {proc.returncode})")
    for ln in fail_lines:
        print(f"    {ln}")
    (OUTDIR / f"{name.lower()}.log").write_text(
        proc.stdout + proc.stderr, encoding="utf-8")

n_caught = sum(1 for r in results if r[2])
print(f"BREAK-PROOFS: {n_caught}/{len(results)} caught")
sys.exit(0 if n_caught == len(results) else 1)
