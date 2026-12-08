#!/usr/bin/env python3
"""Cycle 24 Theme Increment break-proofs (R34 + R24 theme pairs).

HTML mutations run the real suite against a mutated COPY of
generated-prototype-v28.html. Source mutations back up the
source file, mutate it, run the suite against the pristine
v28, and restore byte-identical (SHA-verified). A
break-proof passes iff the suite exits non-zero AND reports
the target guard's FAIL line.

Mutations:
  R34-1  drift the dark --cyan token off the spec hex.
  R34-2  add a Google Fonts CDN link (offline break).
  R34-3  neuter the reduced-motion CSS guard.
  R34-6  strip the wow-landmark chip id.
  R34-7  flip one NODES community flag vs the model.
  R34-9  drift the Banzai drop-shadow cut-out rule.
  R24-1  fade light --ink-faint below WCAG AA.
  R24-2  remove the .btn --cyan-soft background token.
  R34-4  atmoShouldRun ignores hidden/defer/RM stops.
  R34-5  evidenceArcSegments paints L3 as plain "on".
  R34-8  sanitizePrefs drops the level 0-4 clamp.
  R34-10 evPipsHTML paints challenged layers as "on".
  R34-11 RAIN_SYMBOLS drifts off the glossary symbol set.
"""
import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "model" / "generated-prototype-v28.html"
OUTDIR = Path(__file__).resolve().parent
html = SRC.read_text(encoding="utf-8")


def run_suite(html_path):
    proc = subprocess.run(
        [sys.executable, str(ROOT / "model" / "test_prototype.py"),
         str(html_path)],
        capture_output=True, text=True, cwd=str(ROOT / "model"))
    return proc


HTML_MUTATIONS = [
    ("R34-1", "R34",
     "drift dark --cyan token off spec hex",
     lambda h: h.replace("--cyan:#38E8F0", "--cyan:#38E8F1", 1)),
    ("R34-2", "R34",
     "add Google Fonts CDN link",
     lambda h: h.replace(
         "</head>",
         '<link href="https://fonts.googleapis.com/css2?'
         'family=X" rel="stylesheet"></head>', 1)),
    ("R34-3", "R34",
     "neuter reduced-motion CSS guard",
     lambda h: h.replace("prefers-reduced-motion:reduce",
                         "prefers-reduced-motion:never")),
    ("R34-6", "R34",
     "strip wow-landmark chip id",
     lambda h: h.replace('id="wow-landmark"',
                         'id="wow-landmark-x"', 1)),
    ("R34-7", "R34",
     "flip one NODES community flag",
     lambda h: h.replace('"community": true',
                         '"community": false', 1)),
    ("R34-9", "R34",
     "drift Banzai drop-shadow rule",
     lambda h: h.replace("drop-shadow(0 4px 10px",
                         "drop-shadow(0 4px 11px", 1)),
    ("R32-SH", "R32",
     "reintroduce background:transparent shorthand on .banzai-avatar override",
     lambda h: h.replace(
         ".banzai-avatar{filter:drop-shadow(0 4px 10px",
         ".banzai-avatar{background:transparent;filter:drop-shadow(0 4px 10px",
         1)),
    ("R24-1", "R24",
     "fade light --ink-faint below AA",
     lambda h: h.replace("--ink-faint:#435E59",
                         "--ink-faint:#9AA5A1", 1)),
    ("R24-2", "R24",
     "remove .btn --cyan-soft background",
     lambda h: h.replace(".btn{background:var(--cyan-soft);",
                         ".btn{background:transparent;", 1)),
]

SOURCE_MUTATIONS = [
    ("R34-4", "R34", "model/graph_v2.js",
     "atmoShouldRun ignores stop conditions",
     lambda s: s.replace(
         "if (!s || s.hidden || s.defer || s.reducedMotion) "
         "return false;",
         "if (!s) return false;", 1)),
    ("R34-5", "R34", "model/graph_v2.js",
     "evidenceArcSegments paints L3 as on",
     lambda s: s.replace('k === "L3" ? "lean" : "on"', '"on"', 1)),
    ("R34-8", "R34", "model/prefs_v28.js",
     "sanitizePrefs drops level clamp",
     lambda s: s.replace("lvl >= 0 && lvl <= 4", "lvl >= 0", 1)),
    ("R34-10", "R34", "model/detail_v20.js",
     "evPipsHTML paints challenged as on",
     lambda s: s.replace('cls += " warn"', 'cls += " on"', 1)),
    ("R34-11", "R34", "model/graph_v2.js",
     "RAIN_SYMBOLS drifts off glossary set",
     lambda s: s.replace('"\\u03C6"', '"\\u03C7"', 1)),
]

results = []

for name, guard, desc, mutate in HTML_MUTATIONS:
    mutated = mutate(html)
    assert mutated != html, f"{name}: mutation did not apply"
    path = OUTDIR / f"{name.lower()}.html"
    path.write_text(mutated, encoding="utf-8")
    proc = run_suite(path)
    caught = proc.returncode != 0 and f"FAIL {guard}" in proc.stdout
    fail_lines = [ln for ln in proc.stdout.splitlines()
                  if ln.startswith("FAIL")]
    results.append((name, desc, caught))
    print(f"{name} ({desc}): "
          f"{'CAUGHT' if caught else 'NOT CAUGHT'} "
          f"(suite exit {proc.returncode})", flush=True)
    for ln in fail_lines:
        print(f"    {ln}", flush=True)

for name, guard, rel, desc, mutate in SOURCE_MUTATIONS:
    path = ROOT / rel
    original = path.read_bytes()
    orig_sha = hashlib.sha256(original).hexdigest()
    mutated = mutate(original.decode("utf-8"))
    assert mutated.encode("utf-8") != original, \
        f"{name}: mutation did not apply"
    try:
        path.write_text(mutated, encoding="utf-8")
        proc = run_suite(SRC)
    finally:
        path.write_bytes(original)
        assert hashlib.sha256(
            path.read_bytes()).hexdigest() == orig_sha, \
            f"{name}: restore failed"
    caught = proc.returncode != 0 and f"FAIL {guard}" in proc.stdout
    fail_lines = [ln for ln in proc.stdout.splitlines()
                  if ln.startswith("FAIL")]
    results.append((name, desc, caught))
    print(f"{name} ({desc}): "
          f"{'CAUGHT' if caught else 'NOT CAUGHT'} "
          f"(suite exit {proc.returncode})", flush=True)
    for ln in fail_lines:
        print(f"    {ln}", flush=True)

ok = all(r[2] for r in results)
print(f"Theme break-proofs: {sum(r[2] for r in results)}/"
      f"{len(results)} caught")
sys.exit(0 if ok else 1)
