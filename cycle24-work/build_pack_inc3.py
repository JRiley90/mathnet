#!/usr/bin/env python3
"""Assemble the Cycle 24 Increment 3 slim evidence pack."""
import hashlib
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "cycle-24-inc3-evidence-pack.md"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def diff(prefix_rel, cur_rel):
    r = subprocess.run(
        ["diff", "-u", "--label", f"a/{cur_rel}",
         "--label", f"b/{cur_rel}",
         str(ROOT / prefix_rel), str(ROOT / cur_rel)],
        capture_output=True, text=True)
    return r.stdout


P = "cycle24-work/prefix-inc3"
changed = [
    (f"{P}/model_build_prototype.py", "model/build_prototype.py"),
    (f"{P}/model_test_prototype.py", "model/test_prototype.py"),
    (f"{P}/model_learn_guide.py", "model/learn_guide.py"),
    (f"{P}/model_check_committed_html.py",
     "model/check_committed_html.py"),
    (f"{P}/run_all_checks.py", "run_all_checks.py"),
    (f"{P}/model_graph_layout.py", "model/graph_layout.py"),
    (f"{P}/evidence_layers.py", "model/evidence_layers.py"),
    (f"{P}/model_graph_v2.js", "model/graph_v2.js"),
    (f"{P}/model_graph_wiring.js", "model/graph_wiring.js"),
    (f"{P}/model_query_engine.js", "model/query_engine.js"),
    (f"{P}/model_detail_v20.js", "model/detail_v20.js"),
    (f"{P}/model_cycle20.css", "model/cycle20.css"),
    (f"{P}/model_run_comp_checks.py", "model/run_comp_checks.py"),
    (f"{P}/model_test_model.py", "model/test_model.py"),
    (f"{P}/lean-test_verify_pipeline.py",
     "lean-test/verify_pipeline.py"),
    (f"{P}/lean-test_test_verify_pipeline.py",
     "lean-test/test_verify_pipeline.py"),
    (f"{P}/cycle23-work_ws-f_break_l4.py",
     "cycle23-work/ws-f/break_l4.py"),
    (f"{P}/lean-test_leantest_Leantest_VerifyClassics.lean",
     "lean-test/leantest/Leantest/VerifyClassics.lean"),
    (f"{P}/model_target-queue.json", "model/target-queue.json"),
]

preflight = (ROOT / "cycle24-work/preflight-inc3.txt").read_text(
    encoding="utf-8")
bp_log = (ROOT / "cycle24-work/breakproofs"
          / "breakproofs-inc3.log").read_text(encoding="utf-8")
bp_script = (ROOT / "cycle24-work/breakproofs"
             / "break_r31.py").read_text(encoding="utf-8")
stage_script = (ROOT / "cycle24-work/stage_inc3.py").read_text(
    encoding="utf-8")
layout_record = (ROOT / "cycle24-work/layout-inc3.json").read_text(
    encoding="utf-8")
solver5 = (ROOT / "cycle24-work/solve_narrow5.py").read_text(
    encoding="utf-8")
fix_cross = (ROOT / "cycle24-work/fix_last_crossing.py").read_text(
    encoding="utf-8")
log_md = (ROOT / "cycle-24-log.md").read_text(encoding="utf-8")
log_s3 = log_md[log_md.index("## 3. Increment 3"):]

base = json.loads((ROOT / "cycle24-work/base-model-cycle24inc2.json")
                  .read_text(encoding="utf-8"))
new = json.loads((ROOT / "model/mathnet-model-v1.json")
                 .read_text(encoding="utf-8"))
new_records = []
for coll in ("theorems", "proofs", "formal_proofs",
             "verification_runs", "dependencies", "sources",
             "contributors"):
    b_ids = {r["id"] for r in base[coll]}
    for r in new[coll]:
        if r["id"] not in b_ids:
            new_records.append((coll, r))
changed_records = []
for coll in ("theorems", "sources", "pathways"):
    b_by = {r["id"]: r for r in base[coll]}
    for r in new[coll]:
        b = b_by.get(r["id"])
        if b is not None and b != r:
            fields = sorted(k for k in set(b) | set(r)
                            if b.get(k) != r.get(k)
                            and k != "revision_history")
            changed_records.append((coll, r["id"], fields))

pins = "\n".join(
    f"- `{cur}`: pre `{sha(ROOT / pre)[:16]}…` → "
    f"post `{sha(ROOT / cur)[:16]}…`"
    for pre, cur in changed)
v26 = ROOT / "model/generated-prototype-v26.html"
model_pre = sha(ROOT / "cycle24-work/base-model-cycle24inc2.json")
model_post = sha(ROOT / "model/mathnet-model-v1.json")
anchor_pre = sha(ROOT / "cycle24-work/base-anchor-cycle24inc2.json")
anchor_post = sha(ROOT / "model/chain-anchor.json")

parts = []
parts.append(f"""# MATHNET Cycle 24 Increment 3 — Evidence Pack

## 0. What Gemini is asked to verify
Cycle 24 Increment 3: BATCH A SIX ADMISSIONS (34 → 40 theorems: FTC, Euler product, Basel, Σ1/p divergence, Chebyshev bounds, Bertrand) plus the app-review additions Muse decided under Jake's delegation from your app-review turn (Proposals 1, 2, 4, 5, citation copy from Proposal 3, Flag 6). Admissions follow `cycle24-work/batch-a-prep.md` exactly (declarations verified at Mathlib fc4f59e, doc-gen4 live-checked 7 Dec 2026 21:09 UTC; Lean pipeline PASS 67/67 on 50 declarations; comp-checks 37 pass / 3 n/a / 0 fail). Model staged from the v25 base, ONE regeneration (chain 427 → 501). Disk only — NOT uploaded, NOT deployed. Verdict wanted: (a) six admissions vs prep + primary sources (statements, routes, credits, dependency edges incl. traced Bertrand→Chebyshev and Σ1/p→FTA); (b) honesty notes (Basel n=0 junk value, Gregory 1668, Chebyshev weaker constants 0.92129/1.1056 + Erdős 1932, Bertrand n=1/p=2, Euler Re s>1); (c) staging/single regeneration/scores (75/5 each, mean 76/5.0, queue 41→35 + Flag 6, pathways, scope note); (d) glossary + guide tidy-up (6 entries, π(x) disambiguation, Proposal 1 limb derived not hardcoded); (e) geometry/bundling (hard=0 before/after both layouts, MN-BL-19 concept toggle + alpha hierarchy, solver-found narrow layout); (f) guards + PRE-FLIGHT (R21/R23/R28c/R30 extensions, new R31, break-proofs 10/10, integration fixes in log §3.4 items 6–11); (g) app-review Proposals 1/2/4/5 + citation button + Flag 6 fix as implemented; (h) cleared for upload or fixes required. WORKING-SPLIT (Jake, 7 Dec 2026): for every flag, write the FULL FIX (complete replacement code/text) in the shared Doc — not just a description. Muse applies + re-verifies.

Build under audit: `model/generated-prototype-v26.html`, {v26.stat().st_size:,} bytes, SHA-256 `{sha(v26)}`. Model: pre (v25 base) `{model_pre}` → post `{model_post}`; chain 427 → 501, cumulative `c3b666388807…` → `406e9675c5e6…`. Status bar recomputed: 40 Established · depth 5.0 of 6 · strength 76/100 (six new theorems 75/5 each — L4 absent, honestly).

## 1. Changed files (SHA pins, pre → post)
{pins}
- `model/mathnet-model-v1.json`: pre `{model_pre[:16]}…` → post `{model_post[:16]}…`
- `model/chain-anchor.json`: pre `{anchor_pre[:16]}…` → post `{anchor_post[:16]}…`
- `model/generated-prototype-v26.html`: new, `{sha(v26)[:16]}…` ({v26.stat().st_size:,} bytes)
- `model/layout-cache.json`: post `{sha(ROOT / 'model/layout-cache.json')[:16]}…` (layout record in Appendix B)
- `model/comp-checks-run.json`: post `{sha(ROOT / 'model/comp-checks-run.json')[:16]}…`
- `cycle-24-log.md`: §3 appended, `{sha(ROOT / 'cycle-24-log.md')[:16]}…`
- `cycle24-work/stage_inc3.py`: new, `{sha(ROOT / 'cycle24-work/stage_inc3.py')[:16]}…`
- `cycle24-work/breakproofs/break_r31.py`: new, `{sha(ROOT / 'cycle24-work/breakproofs/break_r31.py')[:16]}…`
- `cycle24-work/solve_narrow5.py`: new, `{sha(ROOT / 'cycle24-work/solve_narrow5.py')[:16]}…`; `cycle24-work/fix_last_crossing.py`: new, `{sha(ROOT / 'cycle24-work/fix_last_crossing.py')[:16]}…`; `cycle24-work/solve_narrow.py` / `solve_narrow2.py` / `solve_narrow3.py` / `solve_narrow4.py`: superseded narrow solvers, SHAs `{sha(ROOT / 'cycle24-work/solve_narrow.py')[:16]}…` / `{sha(ROOT / 'cycle24-work/solve_narrow2.py')[:16]}…` / `{sha(ROOT / 'cycle24-work/solve_narrow3.py')[:16]}…` / `{sha(ROOT / 'cycle24-work/solve_narrow4.py')[:16]}…` (method summary in log §3.2; final solver in Appendix B).
- Pre-increment copies in `cycle24-work/prefix-inc3/` (local pre-edit copies where taken before editing; graph_v2/graph_wiring/query_engine/detail_v20/cycle20.css/test_verify_pipeline/break_l4 recovered from repo head, the v25 ship, via the GitHub read API).
""")

parts.append("\n## 2. Diffs (pre-increment → shipped)\n")
for pre, cur in changed:
    d = diff(pre, cur)
    parts.append(f"### Diff: {cur}\n```diff\n{d}```\n")

parts.append("### Model record diff (v25 base → staged)\n")
parts.append(f"New records: {len(new_records)}; changed "
             f"records (theorems/sources/pathways): "
             f"{len(changed_records)} (computational_checks "
             f"refresh on all 34 existing theorems from the "
             f"new comp-checks run; dependents updates on "
             f"MN-THM-000001/000005/000010/000029; "
             f"MN-SRC-000008 supports_theorems +6; pathway "
             f"steps MN-PTH-000003/000004).\n")
for coll, r in new_records:
    parts.append(f"#### {coll}: {r['id']}\n```json\n"
                 + json.dumps(r, indent=1, ensure_ascii=False)
                 + "\n```\n")
for coll, rid, fields in changed_records:
    parts.append(f"#### changed {coll}: {rid} — fields: "
                 f"{', '.join(fields)}\n")

parts.append(f"""
## 3. Break-proofs — script in full + results verbatim
```python
{bp_script}```
```
{bp_log}```

## 4. Cycle log (cycle-24-log.md §3, verbatim)
{log_s3}
## 5. Suite outputs (verbatim)
### PRE-FLIGHT (run_all_checks.py, v25 base)
```
{preflight}```

## Appendix A. Staging script (cycle24-work/stage_inc3.py, in full)
```python
{stage_script}```

## Appendix B. Layout record + final narrow solver
`cycle24-work/layout-inc3.json`:
```json
{layout_record}```
Desktop last-crossing fix (`cycle24-work/fix_last_crossing.py`, in full):
```python
{fix_cross}```
Narrow seg-gradient solver (`cycle24-work/solve_narrow5.py`, in full; solve_narrow.py/2/3/4 are the superseded attempts summarised in log §3.2, SHA-pinned in §1):
```python
{solver5}```
--- END OF PACK ---
""")

OUT.write_text("".join(parts), encoding="utf-8")
print("wrote", OUT, OUT.stat().st_size, "bytes")
