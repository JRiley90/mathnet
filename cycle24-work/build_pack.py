#!/usr/bin/env python3
"""Assemble the Cycle 24 Increment 1 slim evidence pack."""
import hashlib
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "cycle-24-inc1-evidence-pack.md"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def diff(prefix_rel, cur_rel):
    r = subprocess.run(
        ["diff", "-u", "--label", f"a/{cur_rel}",
         "--label", f"b/{cur_rel}",
         str(ROOT / prefix_rel), str(ROOT / cur_rel)],
        capture_output=True, text=True)
    return r.stdout


changed = [
    ("cycle24-work/prefix/build_prototype.py",
     "model/build_prototype.py"),
    ("cycle24-work/prefix/cycle20.css", "model/cycle20.css"),
    ("cycle24-work/prefix/test_prototype.py",
     "model/test_prototype.py"),
    ("cycle24-work/prefix/check_committed_html.py",
     "model/check_committed_html.py"),
    ("cycle24-work/prefix/run_all_checks.py",
     "run_all_checks.py"),
]

preflight = (ROOT / "cycle24-work/preflight.log").read_text(
    encoding="utf-8")
bp_summary = (ROOT / "cycle24-work/breakproofs"
              / "breakproofs-summary.log").read_text(
                  encoding="utf-8")
bp_script = (ROOT / "cycle24-work/breakproofs"
             / "break_r29.py").read_text(encoding="utf-8")
log_md = (ROOT / "cycle-24-log.md").read_text(encoding="utf-8")

pins = "\n".join(
    f"- `{cur}`: pre `{sha(ROOT / pre)[:16]}…` → "
    f"post `{sha(ROOT / cur)[:16]}…`"
    for pre, cur in changed)

parts = []
parts.append(f"""# MATHNET Cycle 24 Increment 1 — Evidence Pack

## 0. What Gemini is asked to verify
Cycle 24 Increment 1 (Jake's ownership + open-contributions directive, 7 Dec 2026 ~10:46am; Gemini build "CYCLE 24 — INCREMENT 1 BUILD" in the shared Doc, 7 Dec 2026 ~3:30pm GMT): copyright/licence footer + public proof submission channel. Generator + CSS + test-guard ONLY — model, chain anchor and VerifyClassics.lean untouched, no regeneration. Muse integrated Gemini's build on disk, verified the copy against the truth bar, rebuilt as v24, and ran PRE-FLIGHT + the four R29 break-proofs. Disk only — NOT uploaded, NOT deployed. Verdict wanted: (a) footer legal copy correct and complete (copyright, free viewing, no-copying, public-mathematics disclaimer, third-party licences); (b) Contribute submission box correct (exact form URL, full-bar / proven-only / credit / no-ownership-transfer terms) and no stale contradictory copy remains; (c) R29 guard sound (regions, needles, human-checked scan) and break-proofs adequate; (d) R24 `.btn` extension sound; (e) deviations in §1.4 of the log acceptable; (f) cleared for upload or fixes required. WORKING-SPLIT (Jake, 7 Dec 2026): for every flag, write the FULL FIX (complete replacement code/text) in the shared Doc — not just a description. Muse applies + re-verifies.

Build under audit: `model/generated-prototype-v24.html`, 1,603,764 bytes, SHA-256 `534895f9032770ac1d4fa5aff98bcac9f0306a80e59c538b4ace650182e6994c`. Model `840b59db684db8fa4929c22f1bd140160efc80dcd5ddb3eb0e1af93b5bfb3ac1` and anchor `111cd7e4bba68cee7a78cfb3d75127039b5757707bd944b82d92bbedbeabba7a` byte-identical before/after. Status bar unchanged: 34 Established · depth 5.0 of 6 · strength 77/100.

## 1. Changed files (SHA pins, pre → post)
{pins}
- `model/generated-prototype-v24.html`: new, `534895f9032770ac…` (1,603,764 bytes)
- `cycle-24-log.md`: new, `{sha(ROOT / 'cycle-24-log.md')[:16]}…`
- `cycle24-work/breakproofs/break_r29.py`: new, `{sha(ROOT / 'cycle24-work/breakproofs/break_r29.py')[:16]}…`
- Unchanged (recomputed): `model/mathnet-model-v1.json` `840b59db684db8fa…`, `model/chain-anchor.json` `111cd7e4bba68cee…`

## 2. Diffs (pre-increment → shipped)
""")

for pre, cur in changed:
    parts.append(f"### Diff: {cur}\n```diff\n{diff(pre, cur)}```\n")

parts.append(f"""## 3. Break-proofs (Gemini §3.3) — script in full + results verbatim
Script: `cycle24-work/breakproofs/break_r29.py` (mutates copies of the shipped v24; the shipped file is never mutated). Each run is the real suite (`model/test_prototype.py`) against the mutated copy; a break-proof is caught iff the suite exits non-zero AND reports `FAIL R29`.

```python
{bp_script}```

Results (verbatim, `cycle24-work/breakproofs/breakproofs-summary.log`):
```
{bp_summary}```

## 4. Cycle log (cycle-24-log.md §1, verbatim)
{log_md}

## 5. Suite outputs (verbatim)
PRE-FLIGHT command: `python3 run_all_checks.py --base-model cycle23-work/base-model-cycle22.json --base-anchor cycle23-work/base-anchor-cycle22.json` — exit 0. Key lines verbatim:
```
PASS R2 0 quarantine matches (NQE / Theorem 8.7 / Jensen stability / Theorem 8 / Nonlinear Quantum Extensions / Thm 8.7, regex-scoped) — counts={{'\\\\bNQE\\\\b': 0, 'Theorem\\\\s+8\\\\.7\\\\b': 0, 'Jensen\\\\s+stability': 0, 'Theorem\\\\s+8(?!\\\\.\\\\d|\\\\d)': 0, 'Nonlinear\\\\s+Quantum\\\\s+Extensions': 0, '\\\\bThm\\\\.?\\\\s*8\\\\.7\\\\b': 0}} self_test=True
PASS R7 footer model counts match the model — footer=('34', '61', '78', '33', '43', '44') expected=(34, 61, 78, 33, 43, 44); 'Data model:' paragraphs=1 (must be 1)
PASS R24 light-mode WCAG AA contrast + toggle persistence — all light pairs >= 4.5
PASS R29 copyright/licence footer + Contribute form + truth bar (Cycle 24 Inc 1) — footer copyright/public-math notice verbatim, Contribute form URL + terms present, zero affirmative 'human checked' claims
RESULT: ALL CHECKS PASS
[PASS] generated-HTML suite (R0-R29)
[PASS] committed HTML freshness
RESULT: ANCHOR HISTORY OK — anchor pins the HEAD model, continuity holds, no count decreased
[PASS] anchor history
PRE-FLIGHT OK: all 7 checks passed.
```
Full PRE-FLIGHT log (197,746 bytes, SHA-256 `{sha(ROOT / 'cycle24-work/preflight.log')}`) verbatim in Appendix A.

## Appendix A. Full PRE-FLIGHT log (verbatim)
```
{preflight}```

--- END OF PACK ---
""")

OUT.write_text("\n".join(parts), encoding="utf-8")
print(f"pack written: {OUT} {OUT.stat().st_size} bytes "
      f"sha256={sha(OUT)}")
