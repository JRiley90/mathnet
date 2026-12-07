#!/usr/bin/env python3
"""Assemble the Cycle 24 Increment 2 slim evidence pack."""
import hashlib
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "cycle-24-inc2-evidence-pack.md"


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
    ("cycle24-work/prefix-inc2/model/build_prototype.py",
     "model/build_prototype.py"),
    ("cycle24-work/prefix-inc2/model/test_prototype.py",
     "model/test_prototype.py"),
    ("cycle24-work/prefix-inc2/model/learn_guide.py",
     "model/learn_guide.py"),
    ("cycle24-work/prefix-inc2/model/check_committed_html.py",
     "model/check_committed_html.py"),
    ("cycle24-work/prefix-inc2/run_all_checks.py",
     "run_all_checks.py"),
]

preflight = (ROOT / "cycle24-work/preflight-inc2.log").read_text(
    encoding="utf-8")
bp_summary = (ROOT / "cycle24-work/breakproofs"
              / "breakproofs-inc2-summary.log").read_text(
                  encoding="utf-8")
bp_script = (ROOT / "cycle24-work/breakproofs"
             / "break_r30.py").read_text(encoding="utf-8")
stage_script = (ROOT / "cycle24-work/stage_inc2.py").read_text(
    encoding="utf-8")
log_md = (ROOT / "cycle-24-log.md").read_text(encoding="utf-8")
log_s2 = log_md[log_md.index("## 2. Increment 2"):]

# Model record-level diff (base Cycle 23 -> staged)
base = json.loads((ROOT / "cycle24-work/base-model-cycle23.json")
                  .read_text(encoding="utf-8"))
new = json.loads((ROOT / "model/mathnet-model-v1.json")
                 .read_text(encoding="utf-8"))
new_records = []
for coll in ("contributors", "sources"):
    b_ids = {r["id"] for r in base[coll]}
    for r in new[coll]:
        if r["id"] not in b_ids:
            new_records.append((coll, r))
changed_records = []
for coll in ("theorems", "formal_proofs"):
    b_by = {r["id"]: r for r in base[coll]}
    for r in new[coll]:
        b = b_by.get(r["id"])
        if b is not None and b != r:
            fields = sorted(k for k in set(b) | set(r)
                            if b.get(k) != r.get(k)
                            and k != "revision_history")
            changed_records.append((coll, r["id"], fields, b, r))

pins = "\n".join(
    f"- `{cur}`: pre `{sha(ROOT / pre)[:16]}…` → "
    f"post `{sha(ROOT / cur)[:16]}…`"
    for pre, cur in changed)
v25 = ROOT / "model/generated-prototype-v25.html"

parts = []
parts.append(f"""# MATHNET Cycle 24 Increment 2 — Evidence Pack

## 0. What Gemini is asked to verify
Cycle 24 Increment 2: RH DEEPENING (Gemini Part 3 Increment 2 build in the shared Doc). Muse verified every claim in Gemini's build against primary sources before integrating (Sutherland's grh/shortgrh verification pages, the Lean FRO + Mathlib Initiative joint statement, the Robin1984 and schoenfeld-rh-lean repositories, Schoenfeld 1976, the pinned Mathlib checkout, recomputed arithmetic) — claim-by-claim verdicts in §4 (log §2.1), with two attribution corrections (Schoenfeld composition split; comparator/pp.all scope), one precision fix (code lines), one relabel (π-form). Integration: RH Level 3 pilot text ("How this proof was checked"); community-certification branch in the derived L3/L4 text (fixes a pre-existing false "Type-checked locally" claim for RH/FLT/Poincaré); 3 new sources + 2 contributors; FML-000041 certification arithmetic_consequences; RH Level 1 precision edits; 3 glossary entries; new guard R30 + 4 break-proofs. Model staged from the Cycle 23 base, ONE regeneration (chain 422 → 427). Disk only — NOT uploaded, NOT deployed. Verdict wanted: (a) RH L3 text accurate against the primary sources (statement, 175,187 modules, sandbox rebuild, three comparators, kernels incl. formally verified con-leche/con-ron, zeta-free compositions, Robin boundary arithmetic, Schoenfeld ψ vs π attribution, honest boundary); (b) community L3/L4 branch correct and complete (no local-type-check claim remains for any community theorem; statement-declaration framing right); (c) model staging sound (new sources/contributors, status_sources binding, FML certification extension, Level 1 edits, single regeneration, T20 intact, scores unchanged justified); (d) glossary entries accurate, examples verbatim, R28c χ/Λ extension sound; (e) R30 guard sound and break-proofs adequate; (f) deviations in log §2.4 acceptable; (g) cleared for upload or fixes required. WORKING-SPLIT (Jake, 7 Dec 2026): for every flag, write the FULL FIX (complete replacement code/text) in the shared Doc — not just a description. Muse applies + re-verifies.

Build under audit: `model/generated-prototype-v25.html`, {v25.stat().st_size:,} bytes, SHA-256 `{sha(v25)}`. Model: pre (Cycle 23 base) `{sha(ROOT / 'cycle24-work/base-model-cycle23.json')}` → post `{sha(ROOT / 'model/mathnet-model-v1.json')}`; chain 422 → 427, cumulative `84ce0d1677aa…` → `c3b666388807…`. Status bar recomputed, unchanged: 34 Established · depth 5.0 of 6 · strength 77/100 (RH 94/5 — no evidence-dimension change, no score change).

## 1. Changed files (SHA pins, pre → post)
{pins}
- `model/mathnet-model-v1.json`: pre `{sha(ROOT / 'cycle24-work/base-model-cycle23.json')[:16]}…` → post `{sha(ROOT / 'model/mathnet-model-v1.json')[:16]}…`
- `model/chain-anchor.json`: pre `{sha(ROOT / 'cycle24-work/base-anchor-cycle23.json')[:16]}…` → post `{sha(ROOT / 'model/chain-anchor.json')[:16]}…`
- `model/generated-prototype-v25.html`: new, `{sha(v25)[:16]}…` ({v25.stat().st_size:,} bytes)
- `cycle-24-log.md`: §2 appended, `{sha(ROOT / 'cycle-24-log.md')[:16]}…`
- `cycle24-work/stage_inc2.py`: new, `{sha(ROOT / 'cycle24-work/stage_inc2.py')[:16]}…`
- `cycle24-work/breakproofs/break_r30.py`: new, `{sha(ROOT / 'cycle24-work/breakproofs/break_r30.py')[:16]}…`
- Pre-increment code files recovered from repo head `2cc0d8b896df6fea2614fca483d35521a9994ec6` (Increment 1 ship) into `cycle24-work/prefix-inc2/`.

## 2. Diffs (pre-increment → shipped)
""")

for pre, cur in changed:
    parts.append(f"### Diff: {cur}\n```diff\n{diff(pre, cur)}```\n")

parts.append("### Model record diff (Cycle 23 base → staged)\n\n")
parts.append("New records (full):\n")
for coll, r in new_records:
    parts.append(f"#### {coll}: {r['id']}\n```json\n"
                 f"{json.dumps(r, indent=1, ensure_ascii=False)}\n```\n")
parts.append("Changed records (fields changed; revision_history "
             "v2 appended by regenerate_chain):\n")
for coll, rid, fields, b, r in changed_records:
    parts.append(f"#### {coll}: {rid} — fields: {', '.join(fields)}\n")
    for k in fields:
        parts.append(
            f"- `{k}` before:\n```json\n"
            f"{json.dumps(b.get(k), indent=1, ensure_ascii=False)[:3000]}\n```\n"
            f"- `{k}` after:\n```json\n"
            f"{json.dumps(r.get(k), indent=1, ensure_ascii=False)[:6000]}\n```\n")

parts.append(f"""## 3. Break-proofs — script in full + results verbatim
Script: `cycle24-work/breakproofs/break_r30.py` (mutates copies of the shipped v25; the shipped file is never mutated). Each run is the real suite (`model/test_prototype.py`) against the mutated copy; a break-proof is caught iff the suite exits non-zero AND reports `FAIL R30`.

```python
{bp_script}```

Results (verbatim, `cycle24-work/breakproofs/breakproofs-inc2-summary.log`):
```
{bp_summary}```

## 4. Cycle log (cycle-24-log.md §2, verbatim)
{log_s2}

## 5. Suite outputs (verbatim)
PRE-FLIGHT (`python3 run_all_checks.py --base-model cycle24-work/base-model-cycle23.json --base-anchor cycle24-work/base-anchor-cycle23.json`, exit 0):
```
{preflight}```

## Appendix A. Staging script (cycle24-work/stage_inc2.py, in full)
```python
{stage_script}```

## Appendix B. Regeneration record
```
staged: +2 contributors, +3 sources, RH status_sources now 10, FML cert consequences 3
record diff vs previous model: changed=['MN-FML-000041', 'MN-THM-000032'] added=['MN-CON-000045', 'MN-CON-000046', 'MN-SRC-000099', 'MN-SRC-000100', 'MN-SRC-000101'] removed=[]
  MN-THM-000032: revision_history v2 appended (fields: levels, status_sources, status_sources_note)
  MN-FML-000041: revision_history v2 appended (fields: certification)
revision_history v1 added to 0 record(s): []
chain: 422 -> 427 entries; tip 3fa4ad582726 -> 3fa4ad582726; cumulative 84ce0d1677aa -> c3b666388807
anchor written: model_sha256=2f033f319862… chain_length=427
chain verify after regeneration: OK — 427 entries verify
```

--- END OF PACK ---
""")

OUT.write_text("".join(parts), encoding="utf-8")
print(f"pack written: {OUT} {OUT.stat().st_size} bytes "
      f"sha256 {sha(OUT)}")
