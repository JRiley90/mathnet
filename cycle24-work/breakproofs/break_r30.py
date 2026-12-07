#!/usr/bin/env python3
"""Cycle 24 Inc 2 R30 break-proofs.

Each mutation is applied to a COPY of generated-prototype-v25.html
and the real suite (model/test_prototype.py) is run against it.
A break-proof passes iff the suite exits non-zero AND reports
"FAIL R30". The shipped v25 file is never mutated.

Mutations (each attacks one R30 clause):
  R30-1  reintroduce a local-type-check claim into the RH L3
         axioms step ("Not type-checked locally" ->
         "Type-checked locally").
  R30-2  strip the verified module count from the RH L3 pilot
         step (175,187 -> 175,186).
  R30-3  insert an affirmative 'human checked' claim into the
         RH L3 pilot step.
  R30-4  point the RH L4 "Run it yourself" step back at
         VerifyClassics.lean.
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "model" / "generated-prototype-v25.html"
OUTDIR = Path(__file__).resolve().parent
html = SRC.read_text(encoding="utf-8")

MUTATIONS = [
    ("R30-1",
     "RH L3 axioms step claims a local type-check",
     lambda h: h.replace(
         "Not type-checked locally: MATHNET's pipeline did "
         "not replay this proof.",
         "Type-checked locally against Mathlib v4.36.0 "
         "pre-built .olean cache.", 1)),
    ("R30-2",
     "strip verified module count 175,187 from RH L3",
     lambda h: h.replace("All 175,187 modules",
                         "All 175,186 modules", 1)),
    ("R30-3",
     "insert affirmative 'human checked' claim into RH L3",
     lambda h: h.replace(
         "How this proof was checked",
         "How this proof was checked — every step human "
         "checked", 1)),
    ("R30-4",
     "RH L4 run-it-yourself points at VerifyClassics.lean",
     lambda h: h.replace(
         "Reproduction is external: clone the proof "
         "repository linked in the Formal tab",
         "The example lives in lean-test/leantest/"
         "VerifyClassics.lean in the MATHNET repository; "
         "clone the proof repository linked in the Formal "
         "tab", 1)),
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
    caught = proc.returncode != 0 and "FAIL R30" in proc.stdout
    fail_lines = [ln for ln in proc.stdout.splitlines()
                  if ln.startswith("FAIL")]
    results.append((name, desc, caught, proc.returncode, fail_lines))
    print(f"{name} ({desc}): "
          f"{'CAUGHT' if caught else 'NOT CAUGHT'} "
          f"(suite exit {proc.returncode})")
    for ln in fail_lines:
        print(f"    {ln}")

ok = all(r[2] for r in results)
print(f"R30 break-proofs: {sum(r[2] for r in results)}/"
      f"{len(results)} caught")
sys.exit(0 if ok else 1)
