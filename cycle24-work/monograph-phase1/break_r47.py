#!/usr/bin/env python3
"""R47 sabotage proofs: mutate shipped HTML, suite must FAIL R47."""
import subprocess, sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
HTML = HERE.parent.parent / "model" / "generated-prototype-v30.html"
src = HTML.read_text(encoding="utf-8")
CASES = [
    ("catalogue-row-removed",
     lambda s: s.replace('data-cat-row data-id="MN-THM-000001"',
                         'data-cat-row-x data-id="MN-THM-000001"', 1)),
    ("observatory-remnant",
     lambda s: s.replace('class="mono-mast"',
                         'class="mono-mast" id="obs-canvas"', 1)),
    ("banzai-in-header",
     lambda s: s.replace('<h1 class="title">MATHNET</h1>',
                         '<span class="banzai-avatar"></span>'
                         '<h1 class="title">MATHNET</h1>', 1)),
    ("figure-alt-removed",
     lambda s: __import__("re").sub(
         r'"alt_text":"[^"]*"', '"alt_text":""', s, count=1)),
    ("figure-provenance-invalid",
     lambda s: s.replace('"provenance_type":"deterministic-svg"',
                         '"provenance_type":"generative"', 1)),
    ("print-css-removed",
     lambda s: s.replace("@media print", "@media screen", 1)),
]
fails = 0
only = sys.argv[1] if len(sys.argv) > 1 else None
for name, mut in [c for c in CASES if not only or c[0] == only]:
    mutated = mut(src)
    assert mutated != src, name
    tmp = HERE / f"break-{name}.html"
    tmp.write_text(mutated, encoding="utf-8")
    r = subprocess.run(
        [sys.executable, str(HTML.parent / "test_prototype.py"),
         str(tmp)], capture_output=True, text=True)
    caught = "FAIL R47" in r.stdout
    print(f"{name}: {'CAUGHT' if caught else 'MISSED'}")
    tmp.unlink()
    fails += 0 if caught else 1
print(f"R47 break-proofs: done, fails={fails}")
sys.exit(1 if fails else 0)
