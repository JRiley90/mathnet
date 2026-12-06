#!/usr/bin/env python3
"""Cycle 19 live-fix break-proofs, Defect 2 (mobile sticky-header
deep-link clearance): the R14 <=640px CSS assertions must FAIL
the suite (naming the problem) when mutated, and the pristine
v19 must PASS.

Mutations (on a copy of the built v19):
  1. scroll-margin-top 180px -> 100px (the defect class: card
     lands under the ~168px sticky block) -> R14 FAIL.
  2. tabs flex-wrap:nowrap -> flex-wrap:wrap (tabs wrap to
     multiple rows again, sticky block grows) -> R14 FAIL.
  3. .tab flex:0 0 auto removed -> R14 FAIL.
  4. Desktop .tabs-inner wrapping rule altered (flex-wrap:wrap
     -> nowrap) -> R14 FAIL (mobile fix must not change desktop).
Pristine control must PASS.
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HTML = ROOT / "model" / "generated-prototype-v19.html"
WORK = ROOT / "cycle19-work" / "break-mutant.html"
SUITE = ROOT / "model" / "test_prototype.py"

pristine = HTML.read_text(encoding="utf-8")
results = []


def run_suite(html_path):
    r = subprocess.run([sys.executable, str(SUITE), str(html_path)],
                       capture_output=True, text=True,
                       cwd=str(ROOT / "model"))
    return r.returncode, r.stdout + r.stderr


def case(name, mutate, expect_substr):
    mutant = mutate(pristine)
    assert mutant != pristine, f"{name}: mutation did not change the HTML"
    WORK.write_text(mutant, encoding="utf-8")
    rc, out = run_suite(WORK)
    named = expect_substr in out
    failed = rc != 0 and "FAIL" in out
    ok = failed and named
    results.append((name, ok))
    print(f"{'PASS' if ok else 'FAIL'}  {name}: suite rc={rc}, "
          f"named={named} (looking for {expect_substr!r})")
    if not ok:
        for line in out.splitlines():
            if "FAIL" in line:
                print("   ", line[:240])


def small_margin(h):
    assert ".lab-card,.ai-card{scroll-margin-top:180px}" in h
    return h.replace(".lab-card,.ai-card{scroll-margin-top:180px}",
                     ".lab-card,.ai-card{scroll-margin-top:100px}")


def wrapping_tabs(h):
    assert ".tabs-inner{flex-wrap:nowrap;overflow-x:auto" in h
    return h.replace(".tabs-inner{flex-wrap:nowrap;overflow-x:auto",
                     ".tabs-inner{flex-wrap:wrap;overflow-x:auto")


def no_tab_flex(h):
    assert ".tab{flex:0 0 auto}" in h
    return h.replace("    .tab{flex:0 0 auto}\n", "")


def desktop_changed(h):
    old = ".tabs-inner{max-width:1180px;margin:0 auto;padding:8px 20px;" \
          "display:flex;gap:6px;flex-wrap:wrap}"
    assert old in h
    return h.replace(old, old.replace("flex-wrap:wrap",
                                      "flex-wrap:nowrap"))


case("scroll-margin-top shrunk to 100px", small_margin,
     "scroll-margin-top missing or < 180px")
case("mobile tabs wrap again", wrapping_tabs,
     "not a single scrollable row")
case(".tab flex:0 0 auto removed", no_tab_flex,
     "flex:0 0 auto missing")
case("desktop tab row altered", desktop_changed,
     "desktop .tabs-inner wrapping rule changed")

rc, out = run_suite(HTML)
ok = rc == 0 and "RESULT: ALL CHECKS PASS" in out
results.append(("pristine v19 passes", ok))
print(f"{'PASS' if ok else 'FAIL'}  pristine v19 passes: rc={rc}")

bad = [n for n, ok in results if not ok]
print(f"\n{len(results) - len(bad)}/{len(results)} break-proofs pass")
sys.exit(1 if bad else 0)
