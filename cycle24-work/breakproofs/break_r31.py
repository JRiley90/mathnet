#!/usr/bin/env python3
"""Cycle 24 Inc 3 break-proofs (R28c extension, R23 extension,
R21 extension, R30 extension, R31).

HTML mutations run the real suite against a mutated COPY of
generated-prototype-v26.html. Source mutations (the Node
harnesses in R21/R23/R30/R31 execute the shipped JS from
model/*.js) back up the source file, mutate it, run the
suite against the pristine v26, and restore byte-identical
(SHA-verified). A break-proof passes iff the suite exits
non-zero AND reports the target guard's FAIL line.

Mutations:
  R28c-1 strip "community-certified landmarks" from the
         Learn L3 row.
  R28c-2 drop the community MN ids from the L4 status cell.
  R23-1  remove the "poincare" synonym (derived unaccented
         resolution must fail).
  R23-2  alter the qKnockout scope caveat.
  R21-1  conceptEdgeAlpha 0.30 -> 0.55.
  R21-2  toggle-concepts loses its default checked.
  R30-1  remove the <em> strip in renderRouteCardHTML.
  R30-2  FLT L3 regains "How Mathlib actually proves it".
  R31-1  strip Chebyshev's 0.92129 constant from the record.
  R31-2  citation format drift ("Established Result").
"""
import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "model" / "generated-prototype-v26.html"
OUTDIR = Path(__file__).resolve().parent
html = SRC.read_text(encoding="utf-8")


def run_suite(html_path):
    proc = subprocess.run(
        [sys.executable, str(ROOT / "model" / "test_prototype.py"),
         str(html_path)],
        capture_output=True, text=True, cwd=str(ROOT / "model"))
    return proc


def flt_l3_title_mutation(h):
    # Target the FLT proof object: after its mnId, replace
    # the statement-declaration step title with the banned
    # local-pipeline pilot title.
    i = h.find('"mnId": "MN-THM-000033"')
    assert i >= 0
    j = h.find("The Mathlib statement declaration", i)
    assert j >= 0
    return (h[:j] + "How Mathlib actually proves it"
            + h[j + len("The Mathlib statement declaration"):])


HTML_MUTATIONS = [
    ("R28c-1", "R28c",
     "strip community-certified limb from Learn L3 row",
     lambda h: h.replace(
         "community-certified landmarks (such as",
         "landmarks (such as", 1)),
    ("R28c-2", "R28c",
     "drop community MN ids from the L4 status cell",
     lambda h: h.replace(
         "Riemann Hypothesis (MN-THM-000032), "
         "Fermat&#x27;s Last Theorem (MN-THM-000033), "
         "Poincaré Conjecture (Three-Dimensional) "
         "(MN-THM-000034)",
         "Riemann Hypothesis, Fermat&#x27;s Last Theorem, "
         "Poincaré Conjecture (Three-Dimensional)", 1)),
    ("R21-2", "R21",
     "toggle-concepts loses default checked",
     lambda h: h.replace('id="toggle-concepts" checked',
                         'id="toggle-concepts"', 1)),
    ("R30-2", "R30",
     "FLT L3 regains 'How Mathlib actually proves it'",
     flt_l3_title_mutation),
    ("R31-1", "R31",
     "strip Chebyshev constant 0.92129 from the record",
     lambda h: h.replace("0.92129", "0.92")),
]

SOURCE_MUTATIONS = [
    ("R23-1", "R23", "model/query_engine.js",
     "remove the poincare synonym",
     lambda s: s.replace(
         '  "poincare": "poincare-conjecture-3d",\n', "", 1)),
    ("R23-2", "R23", "model/query_engine.js",
     "alter the qKnockout scope caveat",
     lambda s: s.replace(
         "routes outside the recorded chain may still exist.",
         "routes may exist.", 1)),
    ("R21-1", "R21", "model/graph_v2.js",
     "conceptEdgeAlpha concept alpha 0.30 -> 0.55",
     lambda s: s.replace(
         "if (isConcept) return 0.30;",
         "if (isConcept) return 0.55;", 1)),
    ("R30-1", "R30", "model/detail_v20.js",
     "remove the <em> strip in renderRouteCardHTML",
     lambda s: s.replace(
         'escHTML(String(r.mistakes).replace(/<\\/?em>/gi, ""))',
         "escHTML(r.mistakes)", 1)),
    ("R31-2", "R31", "model/detail_v20.js",
     "citation format drift",
     lambda s: s.replace(
         "MATHNET Established Proven Result",
         "MATHNET Established Result", 1)),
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
print(f"Inc 3 break-proofs: {sum(r[2] for r in results)}/"
      f"{len(results)} caught")
sys.exit(0 if ok else 1)
