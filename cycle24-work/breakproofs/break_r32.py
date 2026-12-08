#!/usr/bin/env python3
"""Cycle 24 Inc 4 break-proofs (R32 + R23/R28c extensions).

HTML mutations run the real suite against a mutated COPY of
generated-prototype-v27.html. Source mutations back up the
source file, mutate it, run the suite against the pristine
v27, and restore byte-identical (SHA-verified). A
break-proof passes iff the suite exits non-zero AND reports
the target guard's FAIL line.

Mutations:
  R32-1 strip "Wiener–Ikehara" from the PNT record.
  R32-2 strip "gcd(a, q) = 1" from the Dirichlet record.
  R32-3 reintroduce the retired white-box avatar b64 head.
  R32-4 add border-radius to the .banzai-avatar rule.
  R32-5 strip "strengthening" from the Dirichlet record.
  R32-6 strip "do not suffice" from the PNT record.
  R23-1 remove the "pnt" synonym (alias query must fail).
  R23-2 remove the "pnt in ap" synonym (alias query must fail).
  R28c-1 mutate the L(s, χ) glossary example text.
  R28c-2 mutate the ~[atTop] glossary example text.
"""
import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "model" / "generated-prototype-v27.html"
OUTDIR = Path(__file__).resolve().parent
html = SRC.read_text(encoding="utf-8")

RETIRED_HEAD = ("UklGRqZdAABXRUJQVlA4IJpdAABw8gCdASpAAUABPj0"
                "aikOiIaEiLNhLOEAHiWdu")


def run_suite(html_path):
    proc = subprocess.run(
        [sys.executable, str(ROOT / "model" / "test_prototype.py"),
         str(html_path)],
        capture_output=True, text=True, cwd=str(ROOT / "model"))
    return proc


HTML_MUTATIONS = [
    ("R32-1", "R32",
     "strip Wiener–Ikehara from the PNT record",
     lambda h: h.replace("Wiener–Ikehara", "Wiener-Ikehara")),
    ("R32-2", "R32",
     "strip gcd(a, q) = 1 from the Dirichlet record",
     lambda h: h.replace("gcd(a, q) = 1", "gcd(a,q)=1")),
    ("R32-3", "R32",
     "reintroduce the retired white-box avatar b64 head",
     lambda h: h.replace(
         "</body>",
         f"<!-- data:image/webp;base64,{RETIRED_HEAD} -->"
         "</body>", 1)),
    ("R32-4", "R32",
     "add border-radius to the .banzai-avatar rule",
     lambda h: h.replace(
         ".banzai-avatar{display:inline-block;",
         ".banzai-avatar{border-radius:50%;"
         "display:inline-block;", 1)),
    ("R32-5", "R32",
     "strip strengthening from the Dirichlet record",
     lambda h: h.replace("strengthening", "strengthen ing")),
    ("R32-6", "R32",
     "strip do not suffice from the PNT record",
     lambda h: h.replace("do not suffice",
                         "do not quite suffice")),
]

SOURCE_MUTATIONS = [
    ("R23-1", "R23", "model/query_engine.js",
     "remove the pnt synonym",
     lambda s: s.replace(
         '  "pnt": "prime-number-theorem",\n', "", 1)),
    ("R23-2", "R23", "model/query_engine.js",
     "remove the pnt in ap synonym",
     lambda s: s.replace(
         '  "pnt in ap": "dirichlet-theorem"\n', "", 1)),
    ("R28c-1", "R28c", "model/learn_guide.py",
     "mutate the L(s, χ) glossary example text",
     lambda s: s.replace(
         '"example": {"text": "L(s, χ)",',
         '"example": {"text": "L(s, χ)qqq",', 1)),
    ("R28c-2", "R28c", "model/learn_guide.py",
     "mutate the ~[atTop] glossary example text",
     lambda s: s.replace(
         '"example": {"text": "π(⌊x⌋₊) ~[atTop] x / log x",',
         '"example": {"text": "π(⌊x⌋₊) ~[atTop] x / log xqqq",',
         1)),
]

results = []

for name, guard, desc, mutate in HTML_MUTATIONS:
    mutated = mutate(html)
    assert mutated != html, f"{name}: mutation did not apply"
    path = OUTDIR / f"{name.lower()}.html"
    path.write_text(mutated, encoding="utf-8")
    proc = run_suite(path)
    caught = proc.returncode != 0 and f"FAIL {guard}" in proc.stdout
    fail_lines = [ln for ln in proc.stdout.splitlines()
                  if ln.startswith("FAIL")]
    results.append((name, desc, caught))
    print(f"{name} ({desc}): "
          f"{'CAUGHT' if caught else 'NOT CAUGHT'} "
          f"(suite exit {proc.returncode})")
    for ln in fail_lines:
        print(f"    {ln}")

for name, guard, rel, desc, mutate in SOURCE_MUTATIONS:
    path = ROOT / rel
    original = path.read_bytes()
    orig_sha = hashlib.sha256(original).hexdigest()
    mutated = mutate(original.decode("utf-8"))
    assert mutated.encode("utf-8") != original, \
        f"{name}: mutation did not apply"
    try:
        path.write_text(mutated, encoding="utf-8")
        proc = run_suite(SRC)
    finally:
        path.write_bytes(original)
        assert hashlib.sha256(
            path.read_bytes()).hexdigest() == orig_sha, \
            f"{name}: restore failed"
    caught = proc.returncode != 0 and f"FAIL {guard}" in proc.stdout
    fail_lines = [ln for ln in proc.stdout.splitlines()
                  if ln.startswith("FAIL")]
    results.append((name, desc, caught))
    print(f"{name} ({desc}): "
          f"{'CAUGHT' if caught else 'NOT CAUGHT'} "
          f"(suite exit {proc.returncode})")
    for ln in fail_lines:
        print(f"    {ln}")

ok = all(r[2] for r in results)
print(f"Inc 4 break-proofs: {sum(r[2] for r in results)}/"
      f"{len(results)} caught")
sys.exit(0 if ok else 1)
