#!/usr/bin/env python3
"""R43 v2 break-proofs (scroll-reachability invariants,
RSI-49 re-scoped per agent-V adjudication).

  R43-1  .wrap bottom clearance zeroed (72 -> 0).
  R43-2  graph-toolbar made position:fixed.
  R43-3  mirror buttons de-sr-onlyed (1px -> 24px).
  R43-4  footer bottom clearance removed.
Each must FAIL R43 (real occlusion class), proving the
guard catches occlusion rather than pinning cosmetics.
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
    ("R43-1", "R43", "wrap clearance zeroed",
     lambda h: h.replace(
         ".wrap{padding-bottom:calc(72px + "
         "env(safe-area-inset-bottom))}",
         ".wrap{padding-bottom:calc(0px + "
         "env(safe-area-inset-bottom))}", 1)),
    ("R43-2", "R43", "toolbar position:fixed",
     lambda h: h.replace(
         "</style>",
         ".graph-toolbar{position:fixed;top:56px}\n</style>",
         1)),
    ("R43-3", "R43", "mirror de-sr-onlyed",
     lambda h: h.replace(
         ".graph-mirror-btn{position:absolute;width:1px;"
         "height:1px",
         ".graph-mirror-btn{position:absolute;width:24px;"
         "height:24px", 1)),
    ("R43-4", "R43", "footer clearance removed",
     lambda h: h.replace(
         "footer{padding-bottom:calc(72px + "
         "env(safe-area-inset-bottom))}",
         "footer{padding-bottom:0}", 1)),
]

LOG_PATH = Path(sys.argv[sys.argv.index("--log") + 1]) \
    if "--log" in sys.argv else \
    ROOT / "cycle24-work" / "revamp-prep" / "break-r43-u2.log"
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

log.summary("R43 break-proofs", sum(1 for _,_,ok in results if ok), len(results))
sys.exit(0 if all(ok for _, _, ok in results) else 1)
