#!/usr/bin/env python3
"""Cycle 19 live-fix break-proofs, Gemini hardening (i) R17
HTML-region segregation + (iii) R2 spelled-out/abbreviated
bypasses: each guard must FAIL the suite (naming the problem)
when mutated, and the pristine v19 must PASS.

Mutations (on a copy of the built v19):
  1. "RL-001" injected into the Explore view -> R17 FAIL
     (RL id outside the Research Lab view).
  2. "MN-THM-000001" injected into the Lab view -> R17 FAIL
     (MN id inside the Research Lab view).
  3. "Nonlinear Quantum Extensions" injected -> R2 FAIL.
  4. "Thm 8.7" injected -> R2 FAIL.
  5. "Thm. 8.7" injected -> R2 FAIL.
Positive controls: the pristine page lawfully contains
"Jensen's inequality" and "78.7%" and must still PASS R2
(asserted in the pristine run).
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


def rl_leak(h):
    anchor = '<section class="view" id="view-explore"'
    assert anchor in h
    return h.replace(anchor, anchor + ' data-leak="RL-001"', 1)


def mn_leak(h):
    anchor = 'id="view-lab"'
    assert anchor in h
    return h.replace(anchor, anchor + ' data-leak="MN-THM-000001"', 1)


def inject(text):
    def _m(h):
        anchor = '<section class="view" id="view-explore"'
        assert anchor in h
        return h.replace(anchor, anchor + f' data-x="{text}"', 1)
    return _m


case("RL id leaked into Explore view", rl_leak,
     "an RL id appears outside the Research Lab view")
case("MN id leaked into Lab view", mn_leak,
     "an MN id appears in the Research Lab view")
case("spelled-out NQE injected", inject("Nonlinear Quantum Extensions"),
     "R2 0 quarantine matches")
case("abbreviated Thm 8.7 injected", inject("Thm 8.7"),
     "R2 0 quarantine matches")
case("abbreviated Thm. 8.7 injected", inject("Thm. 8.7"),
     "R2 0 quarantine matches")

# Positive control: lawful Jensen's inequality / 78.7% present.
assert "Jensen" in pristine and "78.7%" in pristine, \
    "positive-control content missing from pristine v19"
rc, out = run_suite(HTML)
ok = rc == 0 and "RESULT: ALL CHECKS PASS" in out
results.append(("pristine v19 passes (lawful Jensen content)", ok))
print(f"{'PASS' if ok else 'FAIL'}  pristine v19 passes "
      f"(lawful Jensen content): rc={rc}")

bad = [n for n, ok in results if not ok]
print(f"\n{len(results) - len(bad)}/{len(results)} break-proofs pass")
sys.exit(1 if bad else 0)
