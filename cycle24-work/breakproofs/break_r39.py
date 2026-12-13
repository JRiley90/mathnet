#!/usr/bin/env python3
"""Revamp U2 break-proofs (R39 Local Constellation).

  R39-1  Knockout caveat text altered (verbatim pin).
  R39-2  Knockout toggle removed.
  R39-3  Constellation desc-cone consumption broken
         (idx.desc -> idx.descX in constellation code).
  R39-4  Pin-a-Path toggle removed.
  R39-5  Built-on row label altered.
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


def break_desc(h):
    i = h.index("function constellationHTML")
    region = h[i:i + 9000].replace("idx.desc", "idx.coneDesc")
    return h[:i] + region + h[i + 9000:]


HTML_MUTATIONS = [
    ("R39-1", "R39", "Knockout caveat altered",
     lambda h: h.replace(
         "Independent proof routes outside the recorded "
         "chain may still exist",
         "Other proof routes may exist", 1)),
    ("R39-2", "R39", "Knockout toggle removed",
     lambda h: h.replace("data-knockout-local",
                         "data-knockout-x")),
    ("R39-3", "R39", "desc-cone consumption broken",
     break_desc),
    ("R39-4", "R39", "Pin-a-Path toggle removed",
     lambda h: h.replace("data-pin-toggle", "data-pin-x")),
    ("R39-5", "R39", "Built-on label altered",
     lambda h: h.replace("Built on", "Built from")),
]

LOG_PATH = Path(sys.argv[sys.argv.index("--log") + 1]) \
    if "--log" in sys.argv else \
    ROOT / "cycle24-work" / "revamp-prep" / "break-r39-u2.log"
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

log.summary("R39 break-proofs", sum(1 for _,_,ok in results if ok), len(results))
sys.exit(0 if all(ok for _, _, ok in results) else 1)
