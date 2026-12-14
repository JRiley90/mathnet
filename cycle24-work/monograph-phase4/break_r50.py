#!/usr/bin/env python3
"""R50 sabotage proofs: mutate shipped HTML, suite must FAIL R50.
Summary counts EXECUTED cases only."""
import subprocess, sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
HTML = HERE.parent.parent / "model" / "generated-prototype-v33.html"
src = HTML.read_text(encoding="utf-8")
CASES = [
    ("print-ink-flipped",
     lambda s: s[:s.rfind("--ink:#111827")] + "--ink:#F9FAFB" + s[s.rfind("--ink:#111827")+len("--ink:#111827"):]),
    ("print-button-shown",
     lambda s: s.replace("[data-print]{display:none}",
                         "[data-print]{display:block}", 1)),
    ("print-details-hidden",
     lambda s: s.replace("details::details-content{content-visibility:visible}",
                         "details::details-content{content-visibility:hidden}", 1)),
    ("print-url-broken",
     lambda s: s.replace('content:" (" attr(href) ")"',
                         'content:""', 1)),
    ("beforeprint-renamed",
     lambda s: s.replace("beforeprint", "beforepront")),
    ("blueprint-stage-removed",
     lambda s: s.replace("#EEF4FA", "#EDF2F0")),
    ("cyan-glow-reinjected",
     lambda s: s.replace("background:#EEF4FA",
                         "background:radial-gradient(700px 380px at 55% 40%,var(--cyan-faint),transparent 65%),#EEF4FA", 1)),
    ("canvas-token-altered",
     lambda s: s.replace('"#79C0FF"', '"#38E8F0"')),
    ("rain-alpha-altered",
     lambda s: s.replace("rgba(29,53,87,0.20)", "rgba(29,53,87,0.06)")),
    ("tier3-figure-renamed",
     lambda s: s.replace('"theorem_legacy_id":"bertrand"',
                         '"theorem_legacy_id":"bertrand-x"', 1)),
    ("caption-value-altered",
     lambda s: s.replace("47 = 5 × 9 + 2", "47 = 5 × 9 + 3")),
    ("lab-record-removed",
     lambda s: s.replace("RL-045", "RL-999")),
]
only = sys.argv[1] if len(sys.argv) > 1 else None
selected = [c for c in CASES if not only or c[0] == only]
if not selected:
    print(f"R50 break-proofs: 0/0 executed (unknown case {only!r})")
    sys.exit(2)
caught = 0
for name, mut in selected:
    mutated = mut(src)
    assert mutated != src, name
    tmp = HERE / f"break-{name}.html"
    tmp.write_text(mutated, encoding="utf-8")
    r = subprocess.run(
        [sys.executable, str(HTML.parent / "test_prototype.py"),
         str(tmp)], capture_output=True, text=True)
    ok = "FAIL R50" in r.stdout
    print(f"{name}: {'CAUGHT' if ok else 'MISSED'}")
    tmp.unlink()
    caught += 1 if ok else 0
print(f"R50 break-proofs: {caught}/{len(selected)} caught "
      f"({len(selected)} executed of {len(CASES)} defined)")
sys.exit(0 if caught == len(selected) else 1)
