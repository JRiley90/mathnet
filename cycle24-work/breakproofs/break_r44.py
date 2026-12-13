#!/usr/bin/env python3
"""R44 break-proofs.

  R42-1  Unapproved entry injected (R42a).
  R42-2  Approved entry without transcript (R42f).
  R42-3  Poster not a real data:image (R42d).
  R42-4  Poster source frame < 2.0s (R42d).
  R42-5  Non-https video URL (R42b no-dead-button).
  R42-6  Entry names no record (R42a).
  R42-7  Watch card rendered with empty registry
         (Option A dead-button class).
"""
import json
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


_BASE = {
    "theorem_id": "MN-THM-000005",
    "legacy_id": "bezout",
    "jake_approved": True,
    "approved_at_utc": "2026-12-09T00:00:00Z",
    "transcript": "Bézout's identity, proved step by step.",
    "poster": "data:image/webp;base64,UklGRg==",
    "poster_source_frame_sec": 3.0,
    "youtube_url": "https://youtu.be/example",
    "duration_sec": 75,
}


def inject(h, **over):
    entry = dict(_BASE)
    entry.update(over)
    payload = json.dumps([entry], ensure_ascii=False)
    return h.replace(
        '<script type="application/json" id="data-videos">[]</script>',
        '<script type="application/json" id="data-videos">'
        + payload + "</script>", 1)


def move_landmark(h):
    # move basel landmark onto RH landmark anchor
    return h.replace('"basel-problem",4,', '"basel-problem",4,', 1)

def overlap_row(h):
    # force two same-row stars together via island edit:
    # set second star rx equal to first in its row
    import json as _j
    m = __import__("re").search(
        r'<script type="application/json" id="data-obs">(.*?)</script>', h, __import__("re").S)
    d = _j.loads(m.group(1))
    rows = {}
    for s in d["s"]:
        rows.setdefault((s[1], s[9]), []).append(s)
    for k, v in rows.items():
        if len(v) >= 2:
            v[1][4] = v[0][4]
            break
    return h[:m.start(1)] + _j.dumps(d, separators=(",", ":")) + h[m.end(1):]

def seven_landmarks(h):
    import json as _j
    m = __import__("re").search(
        r'<script type="application/json" id="data-obs">(.*?)</script>', h, __import__("re").S)
    d = _j.loads(m.group(1))
    n = 0
    for s in d["s"]:
        if not s[8] and n < 6:
            s[8] = 1; n += 1
    return h[:m.start(1)] + _j.dumps(d, separators=(",", ":")) + h[m.end(1):]

HTML_MUTATIONS = [
    ("R44-1", "R44", "altitude-1 row hit overlap", overlap_row),
    ("R44-2", "R44", "fifteen landmark labels", seven_landmarks),
    ("R44-3", "R44", "observatory canvas removed",
     lambda h: h.replace('id="obs-canvas"', 'id="obs-canvas-x"', 1)),
    ("R44-4", "R44", "dock sheet removed",
     lambda h: h.replace('id="obs-dock"', 'id="obs-dock-x"', 1)),
    # Live-check fix 13 Dec sabotage cases:
    ("R44-5", "R44", "falsy-focus bug reintroduced (blank constellation 0)",
     lambda h: h.replace(
         "focus=(c===undefined||c===null)?null:c",
         "focus=c||null", 1)),
    ("R44-6", "R44", "label edge clamp removed (clipping)",
     lambda h: h.replace("W-w/2-4*dpr", "W", 1)),
    ("R44-7", "R44", "trust-strip absolute overlay restored",
     lambda h: h.replace(
         ".trust-strip{position:static",
         ".trust-strip{position:absolute", 1)),
]

LOG_PATH = Path(sys.argv[sys.argv.index("--log") + 1]) \
    if "--log" in sys.argv else \
    ROOT / "cycle24-work" / "revamp-prep" / "break-r44-u2.log"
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

log.summary("R44 break-proofs", sum(1 for _,_,ok in results if ok), len(results))
sys.exit(0 if all(ok for _, _, ok in results) else 1)
