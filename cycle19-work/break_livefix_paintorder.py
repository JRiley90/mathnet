#!/usr/bin/env python3
"""Cycle 19 live-fix break-proofs, Defect 1 (paint order + label
geometry): the R13 paint-order structural assertion and the
incident-core clearance check must FAIL the suite (naming the
problem) when mutated, and the pristine v19 must PASS.

Mutations (on a copy of the built v19):
  1. gLabels appended before gNodes (labels under nodes again)
     -> R13 paint-order FAIL.
  2. Label text routed back to the bare group
     (gLabels.appendChild(t) -> g.appendChild(t)) -> R13 FAIL.
  3. Cantor label moved onto the Cantor title box -> R13 FAIL
     (label-vs-title intersection).
  4. Cantor label moved back onto the Cantor core (the original
     frac 0.96 defect position) -> R13 FAIL (incident core).
  5. Edge-label pointer-events:none removed -> R13 FAIL.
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


def swap_groups(h):
    a = '  var gNodes = document.createElementNS(NS,"g"); ' \
        'gNodes.setAttribute("class","g-nodes"); g.appendChild(gNodes);\n'
    b = '  var gLabels = document.createElementNS(NS,"g"); ' \
        'gLabels.setAttribute("class","g-labels"); g.appendChild(gLabels);\n'
    assert a in h and b in h
    return h.replace(a + b, b + a)


def bare_label(h):
    assert "gLabels.appendChild(t)" in h
    return h.replace("gLabels.appendChild(t)", "g.appendChild(t)")


def label_on_title(h):
    # Cantor label centre onto the Cantor title box (839,130):
    # frac 1.0, ox 0, oy 45 from c-contra (645,53).
    old = '["c-contra","cantor","proved by",0.78,34,-18,'
    assert old in h
    return h.replace(old, '["c-contra","cantor","proved by",1.0,0,45,')


def label_on_core(h):
    # The original defect position: frac 0.96 sits on the core.
    old = '["c-contra","cantor","proved by",0.78,34,-18,'
    assert old in h
    return h.replace(old, '["c-contra","cantor","proved by",0.96,0,0,')


def no_pointer_events(h):
    assert "stroke-linejoin:round;pointer-events:none" in h
    return h.replace("stroke-linejoin:round;pointer-events:none",
                     "stroke-linejoin:round")


case("paint order reverted (gLabels before gNodes)", swap_groups,
     "paint-order group appends missing/out of order")
case("label routed to bare group", bare_label,
     "bare-group append survives")
case("Cantor label on Cantor title", label_on_title,
     "overlaps thm-label cantor")
case("Cantor label on Cantor core (original defect)", label_on_core,
     "on incident node core cantor")
case("edge-label pointer-events:none removed", no_pointer_events,
     "pointer-events:none missing")

rc, out = run_suite(HTML)
ok = rc == 0 and "RESULT: ALL CHECKS PASS" in out
results.append(("pristine v19 passes", ok))
print(f"{'PASS' if ok else 'FAIL'}  pristine v19 passes: rc={rc}")

bad = [n for n, ok in results if not ok]
print(f"\n{len(results) - len(bad)}/{len(results)} break-proofs pass")
sys.exit(1 if bad else 0)
