#!/usr/bin/env python3
"""R48 sabotage proofs: mutate shipped HTML, suite must FAIL R48."""
import re, subprocess, sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
HTML = HERE.parent.parent / "model" / "generated-prototype-v32.html"
src = HTML.read_text(encoding="utf-8")
CASES = [
    ("light-default-key-removed",
     lambda s: s.replace("mathnet-theme-v31", "mathnet-theme-old")),
    ("serif-title-css-removed",
     lambda s: s.replace(".mono-thm-title{font-family:var(--serif)",
                         ".mono-thm-title{font-family:var(--sans)", 1)),
    ("bottom-nav-browse-back",
     lambda s: s.replace(
         '<button class="nav-btn" data-view="lean" '
         'aria-selected="false">Verification</button>'
         '<button class="nav-btn" data-view="learn"',
         '<button class="nav-btn" data-view="explore" '
         'aria-selected="false">Browse</button>'
         '<button class="nav-btn" data-view="learn"', 1)
     if 'data-view="learn"' in s else s),
    ("axioms-table-removed",
     lambda s: s.replace("Axiom footprint", "Axiom summary", 1)),
    ("tier1-figure-removed",
     lambda s: s.replace('"theorem_legacy_id":"primes"',
                         '"theorem_legacy_id":"primes-x"', 1)),
    ("rh-zero-altered",
     lambda s: s.replace("14.13", "14.99")),
]
fails = 0
only = sys.argv[1] if len(sys.argv) > 1 else None
selected = [c for c in CASES if not only or c[0] == only]
if not selected:
    print(f"R48 break-proofs: 0/0 caught (unknown case {only!r})")
    sys.exit(2)
for name, mut in selected:
    mutated = mut(src)
    assert mutated != src, name
    tmp = HERE / f"break-{name}.html"
    tmp.write_text(mutated, encoding="utf-8")
    r = subprocess.run(
        [sys.executable, str(HTML.parent / "test_prototype.py"),
         str(tmp)], capture_output=True, text=True)
    caught = "FAIL R48" in r.stdout
    print(f"{name}: {'CAUGHT' if caught else 'MISSED'}")
    tmp.unlink()
    fails += 0 if caught else 1
print(f"R48 break-proofs: {len(selected)-fails}/{len(selected)} caught")
sys.exit(1 if fails else 0)
