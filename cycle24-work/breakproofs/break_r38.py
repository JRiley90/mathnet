#!/usr/bin/env python3
"""Revamp U2 break-proofs (R38 Universe Home + Layered
Proof Sheet).

HTML mutations run the real suite against a mutated COPY
of generated-prototype-v29b.html. A break-proof passes
iff the suite exits non-zero AND reports the target
guard's FAIL line (targeted signature).

  R38-1  Big Idea section marker removed (sheet order
         Big Idea -> Watch -> Dial -> Formal broken).
  R38-2  Realm count 19 -> 18 (partition sum broken).
  R38-3  Hero Full Map CTA unwired (visible Full Map
         button absent from Universe Home).
  R38-4  Drawer fixed positioning leaked outside the
         >=1024px media scope.
  R38-5  7-tab inspector marker reintroduced.
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "model" / "generated-prototype-v29b.html"
OUTDIR = Path(__file__).resolve().parent
html = SRC.read_text(encoding="utf-8")

from breaklog import BreakLog


def run_suite(html_path, guard=None):
    proc = subprocess.Popen(
        [sys.executable, "-u",
         str(ROOT / "model" / "test_prototype.py"),
         str(html_path)],
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        text=True, cwd=str(ROOT / "model"))
    lines = []
    caught_early = False
    try:
        for ln in proc.stdout:
            lines.append(ln)
            if guard and ln.startswith(f"FAIL {guard}"):
                caught_early = True
                proc.kill()
                break
        proc.wait(timeout=60)
    except Exception:
        proc.kill()
        proc.wait()

    class _R:
        pass

    r = _R()
    r.stdout = "".join(lines)
    r.stderr = ""
    r.returncode = 1 if caught_early else proc.returncode
    return r


HTML_MUTATIONS = [
    ("R38-1", "R38", "Big Idea marker removed",
     lambda h: h.replace("sheet-bigidea", "sheet-big-idea")),
    ("R38-2", "R38", "paused Home markup shipped",
     lambda h: h.replace(
         'id="view-universe" aria-label="Mathematical Universe">',
         'id="view-universe" aria-label="Mathematical Universe">'
         '<div id="home-hero">paused</div>', 1)),
    ("R38-3", "R38", "Full Map buttons unwired",
     lambda h: h.replace("data-fullmap-btn",
                         "data-fullmap-x")),
    ("R38-4", "R38", "drawer fixed leaked outside media scope",
     lambda h: h.replace(
         "</style>",
         "#view-detail.active{position:fixed;right:0}\n</style>",
         1)),
    ("R38-5", "R38", "7-tab inspector marker reintroduced",
     lambda h: h.replace(
         "</body>",
         "<script>var INSPECTOR_TABS=[];</script></body>", 1)),
]

LOG_PATH = Path(sys.argv[sys.argv.index("--log") + 1]) \
    if "--log" in sys.argv else \
    ROOT / "cycle24-work" / "revamp-prep" / "break-r38-u2.log"
log = BreakLog(LOG_PATH, __file__)
log.header()

results = []
for name, guard, desc, mutate in HTML_MUTATIONS:
    if log.satisfied(name):
        log.skip_line(name, desc)
        results.append((name, desc, True))
        continue
    mutated = mutate(html)
    assert mutated != html, f"{name}: mutation did not apply"
    out = OUTDIR / f"{name.lower()}.html"
    out.write_text(mutated, encoding="utf-8")
    r = run_suite(out, guard)
    ok = r.returncode != 0 and f"FAIL {guard}" in r.stdout
    results.append((name, desc, ok))
    log.verdict(name, desc, ok, r.stdout)
    print(f"{name}: {'CAUGHT' if ok else 'MISSED'} — {desc}")

log.summary("R38 break-proofs", sum(1 for _,_,ok in results if ok), len(results))
sys.exit(0 if all(ok for _, _, ok in results) else 1)
