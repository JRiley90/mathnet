#!/usr/bin/env python3
"""Re-prove R35-11 + R35-17 after guard repairs.

R35-11 first run was killed (R32 regex backtracking on the
700KB brace-free pad; R32 now scans style blocks only).
R35-17 exposed a label-only token pin; R35 now pins the
assertion condition itself. Appends to break-r35.log.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
src = (HERE / "break_r35.py").read_text(encoding="utf-8")
defs = src.split("results = []")[0]
ns = {"__file__": str(HERE / "break_r35.py")}
exec(defs, ns)
HTML_MUTATIONS = ns["HTML_MUTATIONS"]
html = ns["html"]
run_suite = ns["run_suite"]
OUTDIR = ns["OUTDIR"]

WANT = ["R35-11", "R35-17"]
log = HERE / "break-r35.log"
with log.open("a", encoding="utf-8") as lf:
    lf.write("--- re-prove run (R32 regex scoped to styles; "
             "R35 token pin = assertion condition) ---\n")

results = []
for name, guard, desc, mutate in HTML_MUTATIONS:
    if name not in WANT:
        continue
    mutated = mutate(html)
    assert mutated != html, f"{name}: mutation did not apply"
    path = OUTDIR / f"{name.lower()}.html"
    path.write_text(mutated, encoding="utf-8")
    proc = run_suite(path)
    caught = proc.returncode != 0 and f"FAIL {guard}" in proc.stdout
    fail_lines = [ln for ln in proc.stdout.splitlines()
                  if ln.startswith("FAIL")]
    results.append((name, desc, caught))
    line = (f"{name} ({desc}): "
            f"{'CAUGHT' if caught else 'NOT CAUGHT'} "
            f"(suite exit {proc.returncode})")
    print(line, flush=True)
    with log.open("a", encoding="utf-8") as lf:
        lf.write(line + "\n")
        for ln in fail_lines:
            lf.write(f"    {ln}\n")
    for ln in fail_lines:
        print(f"    {ln}", flush=True)

ok = all(r[2] for r in results)
summary = (f"R35 re-prove break-proofs: "
           f"{sum(r[2] for r in results)}/{len(results)} caught")
print(summary)
with log.open("a", encoding="utf-8") as lf:
    lf.write(summary + "\n")
sys.exit(0 if ok else 1)
