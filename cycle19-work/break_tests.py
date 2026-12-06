#!/usr/bin/env python3
"""Cycle 19 break-proofs: every guard added/changed this cycle
must FAIL the suite (naming the problem) when its invariant is
mutated, and the pristine v18 must PASS.

Each case: copy the built v18 HTML, apply one mutation, run
model/test_prototype.py on the copy, assert the suite FAILS and
the named check/message appears. The shipped file is never
touched.

Usage: python3 cycle19-work/break_tests.py [html]
(default: model/generated-prototype-v18.html)"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HTML = Path(sys.argv[1]) if len(sys.argv) > 1 else \
    ROOT / "model" / "generated-prototype-v18.html"
WORK = ROOT / "cycle19-work" / "break-mutant.html"
SUITE = ROOT / "model" / "test_prototype.py"

pristine = HTML.read_text(encoding="utf-8")
results = []


def run_suite(path):
    r = subprocess.run([sys.executable, str(SUITE), str(path)],
                       capture_output=True, text=True, cwd=str(ROOT / "model"))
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
                print("   ", line[:220])


def swap_pos(html, a, b):
    """Swap two POS entries (desktop geometry break)."""
    m = re.search(r"var POS = (\{.*?\});", html, re.S)
    pos = json.loads(m.group(1))
    pos[a], pos[b] = pos[b], pos[a]
    return html[:m.start(1)] + json.dumps(pos) + html[m.end(1):]


def move_narrow(html, nid, x, y):
    m = re.search(r"var NARROW_POS = (\{.*?\});", html, re.S)
    pos = json.loads(m.group(1))
    pos[nid] = {"x": x, "y": y}
    return html[:m.start(1)] + json.dumps(pos) + html[m.end(1):]


# R13: a non-incident line through a node label (swap two theorem
# positions -> geometry collapses; R13 must name a crossing /
# overlap).
case("R13 geometry (POS swap)",
     lambda h: swap_pos(h, "bezout", "sum"),
     "FAIL R13")
# R13/R16: edge-label halo removed.
case("R13 edge-label halo",
     lambda h: h.replace(
         "paint-order:stroke;stroke:#020304;stroke-width:4px",
         "paint-order:stroke;stroke:#020304;stroke-width:0px", 1),
     "edge-label halo CSS missing")
# R15: orphan option added (set equality must fail).
case("R15 orphan option",
     lambda h: h.replace(
         '<option value="all">All areas</option>',
         '<option value="all">All areas</option>\n'
         '            <option value="Topology">Topology</option>', 1),
     "FAIL R15")
# R15: a real option removed (theorem field left optionless).
case("R15 missing option",
     lambda h: h.replace(
         '<option value="Combinatorics">Combinatorics</option>', "", 1),
     "FAIL R15")
# R16: max-height cap re-added.
case("R16 max-height cap",
     lambda h: re.sub(r"(aspect-ratio:\d+/\d+)\}",
                      r"\1;max-height:92vh}", h, count=1),
     "max-height:92vh")
# R16: narrow halo widened value removed.
case("R16 narrow halo",
     lambda h: h.replace("font-size:18px;stroke-width:5px",
                         "font-size:18px", 1),
     "narrow node-text halo (5px) missing")
# R16: crossings bound — move angle-sum into the c-div/c-contra
# fans' path (its wide label box gains >=5 crossings: 88 -> 93).
case("R16 crossings bound",
     lambda h: move_narrow(h, "angle-sum", 280, 423),
     "exceed the Cycle 19 bound")
# R14: Bug 1 fix removed (zoomBy renamed away).
case("R14 zoomBy (Bug 1)",
     lambda h: h.replace("function zoomBy", "function zoom_By", 1),
     "missing: function zoomBy")
# R14: Bug 2 guard removed.
case("R14 pinch guard (Bug 2)",
     lambda h: h.replace("pinch && pinch.d0>1", "pinch", 1),
     "missing: pinch.d0>1")
# R14: Bug 3 guard removed.
case("R14 narrow scroll guard (Bug 3)",
     lambda h: h.replace(
         "if (narrowGraph() && view.k <= defaultView().k + 0.01) return;",
         "", 1),
     "missing: narrowGraph() && view.k <= defaultView().k + 0.01")
# R14: hash deep-linking removed.
case("R14 parseHash",
     lambda h: h.replace("function parseHash", "function parse_Hash", 1),
     "missing: function parseHash")
# R14: chain banner removed.
case("R14 chain banner",
     lambda h: h.replace('id="chain-banner"', 'id="chain-banner-gone"', 1),
     'missing: id="chain-banner"')
# R14: keyboard nav removed.
case("R14 keyboard nav",
     lambda h: h.replace('setAttribute("tabindex","0")',
                         'setAttribute("tabindex","-1")', 1),
     'missing: setAttribute("tabindex","0")')
# R14 derived: a Builds-on chip pointed at the wrong theorem.
def _break_builds(h):
    m = re.search(r'"id": "sqrt2".*?"buildsOn": (\[.*?\])', h, re.S)
    assert m, "sqrt2 buildsOn not found"
    seg = m.group(1).replace('"pythagoras"', '"primes"', 1)
    return h[:m.start(1)] + seg + h[m.end(1):]
case("R14 buildsOn derivation", _break_builds, "buildsOn theorems")
# R14 derived: formal declaration drifted from the model.
case("R14 formal derivation",
     lambda h: h.replace('"declaration": "add_pow"',
                         '"declaration": "add_powX"', 1),
     "formal block does not match")

# Pristine file must PASS.
rc, out = run_suite(HTML)
ok = rc == 0
results.append(("pristine v18 PASS", ok))
print(f"{'PASS' if ok else 'FAIL'}  pristine v18: suite rc={rc}")
if not ok:
    for line in out.splitlines():
        if "FAIL" in line:
            print("   ", line[:220])

WORK.unlink(missing_ok=True)
bad = [n for n, ok in results if not ok]
print(f"\n{len(results) - len(bad)}/{len(results)} break-proofs pass")
sys.exit(1 if bad else 0)
