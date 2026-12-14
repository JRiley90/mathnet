#!/usr/bin/env python3
"""R49 sabotage proofs: mutate shipped HTML, suite must FAIL R49.
Summary counts EXECUTED cases only (RSI 14 Dec: never overstate)."""
import subprocess, sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
HTML = HERE.parent.parent / "model" / "generated-prototype-v32.html"
src = HTML.read_text(encoding="utf-8")
CASES = [
    ("briefings-masthead-removed",
     lambda s: s.replace("<h2>Briefings</h2>", "<h2>News</h2>", 1)),
    ("briefings-count-altered",
     lambda s: s.replace("<b>14</b> documented milestones",
                         "<b>25</b> documented milestones", 1)),
    ("learn-masthead-removed",
     lambda s: s.replace("<h2>Learn</h2>", "<h2>Guide</h2>", 1)),
    ("learn-count-altered",
     lambda s: s.replace("<b>42</b> Established theorems linked",
                         "<b>41</b> Established theorems linked", 1)),
    ("hairline-css-removed",
     lambda s: s.replace("#view-ai .ai-card{border:0;border-top:1px solid",
                         "#view-ai .ai-card{border:1px solid", 1)),
    ("tier2-figure-removed",
     lambda s: s.replace('"theorem_legacy_id":"ivt"',
                         '"theorem_legacy_id":"ivt-x"', 1)),
    ("basel-value-altered",
     lambda s: s.replace("π²/6 ≈ 1.6449", "π²/6 ≈ 1.9999")),
    ("banzai-in-masthead",
     lambda s: s.replace("<h2>Briefings</h2>",
                         "<h2>Briefings</h2><!-- banzai -->", 1)),
]
only = sys.argv[1] if len(sys.argv) > 1 else None
selected = [c for c in CASES if not only or c[0] == only]
if not selected:
    print(f"R49 break-proofs: 0/0 executed (unknown case {only!r})")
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
    ok = "FAIL R49" in r.stdout
    print(f"{name}: {'CAUGHT' if ok else 'MISSED'}")
    tmp.unlink()
    caught += 1 if ok else 0
print(f"R49 break-proofs: {caught}/{len(selected)} caught "
      f"({len(selected)} executed of {len(CASES)} defined)")
sys.exit(0 if caught == len(selected) else 1)
