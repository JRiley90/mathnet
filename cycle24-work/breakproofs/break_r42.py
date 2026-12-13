#!/usr/bin/env python3
"""Revamp U2 break-proofs (R42 Watch-the-proof locks).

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


HTML_MUTATIONS = [
    ("R42-1", "R42", "unapproved entry (R42a)",
     lambda h: inject(h, jake_approved=False)),
    ("R42-2", "R42", "no transcript (R42f)",
     lambda h: inject(h, transcript="")),
    ("R42-3", "R42", "poster not data:image (R42d)",
     lambda h: inject(h, poster="https://example.invalid/p.png")),
    ("R42-4", "R42", "poster frame < 2.0s (R42d)",
     lambda h: inject(h, poster_source_frame_sec=0.5)),
    ("R42-5", "R42", "non-https URL (R42b)",
     lambda h: inject(h, youtube_url="http://youtu.be/example")),
    ("R42-6", "R42", "entry names no record (R42a)",
     lambda h: inject(h, theorem_id="MN-THM-999999",
                      legacy_id="nope")),
    ("R42-7", "R42", "watch card with empty registry",
     lambda h: h.replace(
         "</main>",
         '<div class="watch-card">dead</div></main>', 1)),
]

LOG_PATH = Path(sys.argv[sys.argv.index("--log") + 1]) \
    if "--log" in sys.argv else \
    ROOT / "cycle24-work" / "revamp-prep" / "break-r42-u2.log"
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

log.summary("R42 break-proofs", sum(1 for _,_,ok in results if ok), len(results))
sys.exit(0 if all(ok for _, _, ok in results) else 1)
