#!/usr/bin/env python3
"""Assemble the Cycle 24 Increment 4 slim evidence pack."""
import hashlib
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "cycle-24-inc4-evidence-pack.md"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def diff(prefix_rel, cur_rel):
    r = subprocess.run(
        ["diff", "-u", "--label", f"a/{cur_rel}",
         "--label", f"b/{cur_rel}",
         str(ROOT / prefix_rel), str(ROOT / cur_rel)],
        capture_output=True, text=True)
    return r.stdout


P = "cycle24-work/prefix-inc4"
changed = [
    (f"{P}/model_build_prototype.py", "model/build_prototype.py"),
    (f"{P}/model_test_prototype.py", "model/test_prototype.py"),
    (f"{P}/model_learn_guide.py", "model/learn_guide.py"),
    (f"{P}/model_check_committed_html.py",
     "model/check_committed_html.py"),
    (f"{P}/run_all_checks.py", "run_all_checks.py"),
    (f"{P}/model_graph_layout.py", "model/graph_layout.py"),
    (f"{P}/evidence_layers.py", "model/evidence_layers.py"),
    (f"{P}/model_query_engine.js", "model/query_engine.js"),
    (f"{P}/model_run_comp_checks.py", "model/run_comp_checks.py"),
    (f"{P}/model_test_model.py", "model/test_model.py"),
    (f"{P}/lean-test_verify_pipeline.py",
     "lean-test/verify_pipeline.py"),
    (f"{P}/lean-test_test_verify_pipeline.py",
     "lean-test/test_verify_pipeline.py"),
    (f"{P}/lean-test_leantest_Leantest_VerifyClassics.lean",
     "lean-test/leantest/Leantest/VerifyClassics.lean"),
    (f"{P}/model_target-queue.json", "model/target-queue.json"),
]

preflight = (ROOT / "cycle24-work/preflight-inc4.txt").read_text(
    encoding="utf-8")
bp_log = (ROOT / "cycle24-work/breakproofs"
          / "break-r32.log").read_text(encoding="utf-8")
bp_script = (ROOT / "cycle24-work/breakproofs"
             / "break_r32.py").read_text(encoding="utf-8")
stage_script = (ROOT / "cycle24-work/stage_inc4.py").read_text(
    encoding="utf-8")
layout_record = (ROOT / "cycle24-work/layout-inc4.json").read_text(
    encoding="utf-8")
solver1 = (ROOT / "cycle24-work/solve_narrow_inc4.py").read_text(
    encoding="utf-8")
solver5 = (ROOT / "cycle24-work/solve_narrow_inc4_v5.py").read_text(
    encoding="utf-8")
solver6 = (ROOT / "cycle24-work/solve_narrow_inc4_v6.py").read_text(
    encoding="utf-8")
log_md = (ROOT / "cycle-24-log.md").read_text(encoding="utf-8")
log_s4 = log_md[log_md.index("## 4. Increment 4"):]

base = json.loads((ROOT / "cycle24-work/base-model-cycle24inc3.json")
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
v27 = ROOT / "model/generated-prototype-v27.html"
model_pre = sha(ROOT / "cycle24-work/base-model-cycle24inc3.json")
model_post = sha(ROOT / "model/mathnet-model-v1.json")
anchor_pre = sha(ROOT / "cycle24-work/base-anchor-cycle24inc3.json")
anchor_post = sha(ROOT / "model/chain-anchor.json")

parts = []
parts.append(f"""# MATHNET Cycle 24 Increment 4 — Evidence Pack

## 0. What Gemini is asked to verify
Cycle 24 Increment 4: PNT + DIRICHLET DEEP PAIR (40 → 42 theorems: Prime Number Theorem MN-THM-000041, Dirichlet's theorem on primes in arithmetic progressions MN-THM-000042) plus Jake's BANZAI CUT-OUT FIX (Banzai is always the transparent cut-out, never in a white box or on a background plate). Admissions follow `cycle24-work/batch-a-prep.md` §§1–2 (declarations verified at Mathlib fc4f59e, doc-gen4 + source URLs live-checked HTTP 200; Lean pipeline PASS 72/72 on 55 declarations; comp-checks 39 pass / 3 n/a / 0 fail). Model staged from the v26 base, ONE regeneration (chain 501 → 534). Disk only — NOT uploaded, NOT deployed. Verdict wanted: (a) both admissions vs prep + primary sources (statements, routes, credits, dependency edges incl. the traced PNT→Chebyshev, PNT/Dirichlet→Euler Product and Dirichlet→Totient edges, and the NO-edge calls: no PNT→RH, no Dirichlet→PNT, declined PNT→Completeness); (b) honesty notes (ψ→θ→π equivalence chain, Chebyshev bounds do not suffice, Re s = 1 nonvanishing only + √x log²x text-only, gcd(a, q) = 1 essentiality with the (4,2)={{2}} control, L(1, χ) ≠ 0, PNT-in-AP as strengthening, Euler 1775 / Legendre conjecture credits); (c) Banzai cut-out (transparent PNG asset, no white box / plate / circle frame anywhere, retired webp absent); (d) staging/single regeneration/scores (75/5 each, mean 76/5.0, queue 35→33, pathways, scope note, glossary L(s, χ) + ~[atTop], synonyms); (e) geometry (canonical hard 6/50 disclosed, solver-assist method + final hard=0 both layouts, place_edge_labels post-pass); (f) guards + PRE-FLIGHT (new R32, R23 alias-query extension, R12 PNG count, T16 re-pin, pipeline fixture 55, break-proofs 10/10, integration fixes in log §4.4); (g) cleared for upload or fixes required. WORKING-SPLIT (Jake, 7 Dec 2026): for every flag, write the FULL FIX (complete replacement code/text) in the shared Doc — not just a description. Muse applies + re-verifies.

Build under audit: `model/generated-prototype-v27.html`, {v27.stat().st_size:,} bytes, SHA-256 `{sha(v27)}`. Model: pre (v26 base) `{model_pre}` → post `{model_post}`; chain 501 → 534, cumulative `cd13487717c0…` → `a50fea571bf3…`. Status bar recomputed: 42 Established · depth 5.0 of 6 · strength 76/100 (both new theorems 75/5 — L4 absent, honestly).

## 1. Changed files (SHA pins, pre → post)
{pins}
- `model/mathnet-model-v1.json`: pre `{model_pre[:16]}…` → post `{model_post[:16]}…`
- `model/chain-anchor.json`: pre `{anchor_pre[:16]}…` → post `{anchor_post[:16]}…`
- `model/generated-prototype-v27.html`: new, `{sha(v27)[:16]}…` ({v27.stat().st_size:,} bytes)
- `model/layout-cache.json`: post `{sha(ROOT / 'model/layout-cache.json')[:16]}…` (layout record in Appendix B)
- `model/comp-checks-run.json`: post `{sha(ROOT / 'model/comp-checks-run.json')[:16]}…`
- `model/assets/banzai-cutout.png`: new, `{sha(ROOT / 'model/assets/banzai-cutout.png')[:16]}…` (154×168 RGBA, 53,699 bytes; source `cycle24-work/diagrams/banzai-cutout.png` 923×1010)
- `cycle-24-log.md`: §4 appended, `{sha(ROOT / 'cycle-24-log.md')[:16]}…`
- `cycle24-work/stage_inc4.py`: new, `{sha(ROOT / 'cycle24-work/stage_inc4.py')[:16]}…`
- `cycle24-work/breakproofs/break_r32.py`: new, `{sha(ROOT / 'cycle24-work/breakproofs/break_r32.py')[:16]}…`
- Narrow solvers: `solve_narrow_inc4.py` `{sha(ROOT / 'cycle24-work/solve_narrow_inc4.py')[:16]}…`, `_v5` `{sha(ROOT / 'cycle24-work/solve_narrow_inc4_v5.py')[:16]}…`, `_v6` `{sha(ROOT / 'cycle24-work/solve_narrow_inc4_v6.py')[:16]}…` (accepted path, in full in Appendix B); `_v2` `{sha(ROOT / 'cycle24-work/solve_narrow_inc4_v2.py')[:16]}…`, `_v3` `{sha(ROOT / 'cycle24-work/solve_narrow_inc4_v3.py')[:16]}…`, `_v4` `{sha(ROOT / 'cycle24-work/solve_narrow_inc4_v4.py')[:16]}…` superseded (method summary in log §4.2).
- Pre-increment copies in `cycle24-work/prefix-inc4/` recovered from repo head (the v26 ship, commit 8ae5a47d) via the GitHub read API; queue + layout-cache copies verified byte-identical against the local pre-Inc-4 snapshots (`target-queue-pre-inc4.json`, `layout-cache-inc3.json`).
""")

parts.append("\n## 2. Diffs (pre-increment → shipped)\n")
for pre, cur in changed:
    d = diff(pre, cur)
    parts.append(f"### Diff: {cur}\n```diff\n{d}```\n")

parts.append("### Model record diff (v26 base → staged)\n")
parts.append(f"New records: {len(new_records)}; changed "
             f"records (theorems/sources/pathways): "
             f"{len(changed_records)} (computational_checks "
             f"refresh on all 40 existing theorems from the "
             f"new comp-checks run; dependents updates on "
             f"MN-THM-000001/000019/000036/000039; "
             f"MN-SRC-000008 supports_theorems +2; pathway "
             f"steps MN-PTH-000003).\n")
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

## 4. Cycle log (cycle-24-log.md §4, verbatim)
{log_s4}
## 5. Suite outputs (verbatim)
### PRE-FLIGHT (run_all_checks.py, v26 base)
```
{preflight}```

## Appendix A. Staging script (cycle24-work/stage_inc4.py, in full)
```python
{stage_script}```

## Appendix B. Layout record + accepted narrow solvers
`cycle24-work/layout-inc4.json`:
```json
{layout_record}```
Narrow solver v1 — warm20 reproduction + repair (`cycle24-work/solve_narrow_inc4.py`, in full):
```python
{solver1}```
Narrow solver v5 — full-route scoring, accepted solve (`cycle24-work/solve_narrow_inc4_v5.py`, in full; v2 teleport / v3 beautify / v4 restricted search are the superseded attempts summarised in log §4.2, SHA-pinned in §1):
```python
{solver5}```
Narrow solver v6 — harmonic beautify (`cycle24-work/solve_narrow_inc4_v6.py`, in full):
```python
{solver6}```
--- END OF PACK ---
""")

OUT.write_text("".join(parts), encoding="utf-8")
print("wrote", OUT, OUT.stat().st_size, "bytes")
