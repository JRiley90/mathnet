#!/usr/bin/env python3
"""Resume R35 break-proofs after runtime interruption.

Runs only the mutations not yet proven CAUGHT (R35-9, R35-10
re-proven against the strengthened guard pins; R35-11..18
first run). Appends to break-r35.log. The full mutation set
stays in break_r35.py; this script imports its list.
"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import importlib.util

spec = importlib.util.spec_from_file_location(
    "break_r35", HERE / "break_r35.py")
# break_r35.py runs its loop at import; instead re-declare the
# subset by reading its mutation table textually is fragile —
# simpler: exec only the definitions above the runner loop.
src = (HERE / "break_r35.py").read_text(encoding="utf-8")
defs = src.split("results = []")[0]
ns = {"__file__": str(HERE / "break_r35.py")}
exec(defs, ns)
HTML_MUTATIONS = ns["HTML_MUTATIONS"]
html = ns["html"]
run_suite = ns["run_suite"]
OUTDIR = ns["OUTDIR"]

WANT = ["R35-9", "R35-10", "R35-11", "R35-12", "R35-13",
        "R35-14", "R35-15", "R35-16", "R35-17", "R35-18"]
log = HERE / "break-r35.log"
with log.open("a", encoding="utf-8") as lf:
    lf.write("--- resumed run (runtime interruption; "
             "R35-9/10 guard pins strengthened) ---\n")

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
summary = (f"R35 resumed break-proofs: "
           f"{sum(r[2] for r in results)}/{len(results)} caught")
print(summary)
with log.open("a", encoding="utf-8") as lf:
    lf.write(summary + "\n")
sys.exit(0 if ok else 1)
