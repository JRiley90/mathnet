#!/usr/bin/env python3
"""MATHNET Cycle 18 + 18b evidence-pack builder (slim format, final).

Assembles cycle-18-evidence-pack.md (final state after Cycle 18b):
  PART 0  header + Cycle 18 verdict disposition + 18b result +
          file inventory (SHA-256)
  PART 1  cycle-18-log.md (full, incl. the §14 Cycle 18b addendum)
  PART 2  model evidence: Cycle 18 record-granularity delta +
          Cycle 18b unchanged proof + anchor (full)
  PART 3  model/build_prototype.py + model/test_prototype.py +
          model/narrow_layout.py (full; heavily rewritten)
  PART 4  small-edit diffs: run_all_checks.py label, backlog.md
          MN-BL-17 (before-states = cycle18b-work/pre-cycle18b-*
          snapshots, SHA-pinned in pre-cycle18b-shas.txt)
  PART 5  cycle18-work + cycle18b-work scripts (full)
  PART 6  fresh suite outputs (verbatim)
  PART 7  break scripts (full) + outputs (Cycle 18 + 18b)
  PART 8  unchanged files pinned by SHA (Cycle 17 pack pointers)
Embedded files sit between BEGIN/END FILE markers; run with
--verify to re-extract and SHA-compare byte-identical.
"""
import difflib
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "cycle-18-evidence-pack.md"
EQ = "=" * 72


def sha(b):
    return hashlib.sha256(b).hexdigest()


def read(p):
    return (ROOT / p).read_bytes()


def text(p):
    return read(p).decode("utf-8")


def run(cmd):
    proc = subprocess.run(cmd, capture_output=True, text=True, cwd=ROOT)
    return proc.returncode, (proc.stdout + proc.stderr).strip()


def embed(path):
    body = text(path)
    if not body.endswith("\n"):
        body += "\n"
    return (f"----- BEGIN FILE {path} (sha256 {sha(read(path))}) -----\n"
            f"{body}----- END FILE {path} -----\n")


def part(n, title):
    return f"\n{EQ}\nPART {n} — {title}\n{EQ}\n"


def build():
    out = []
    out.append(f"""
{EQ}
PART 0 — CYCLE 18 + 18b EVIDENCE PACK: WHAT THIS IS
{EQ}

MATHNET — Cycle 18 Evidence Pack (slim pack; FINAL state after
Cycle 18b). Assembled 6 Dec 2026. Repo head d2b2b96b (the Cycle 18
content push; CI run #20 GREEN for Cycle 18). Live artifact: v16
(deployed 6 Dec 2026 ~08:57am); the v17 artifact build is shipped
but NOT shared — the public link still serves v16. Cycle 18b has
NOT been pushed: no CI run exists for 18b — do NOT claim CI passes
for 18b. The parent re-pushes ONCE (cycle-18-log.md §14.5, 12
content paths vs d2b2b96b), observes CI, re-runs the live 390px
check (scrolled capture + real touch test), then Jake's deploy
yes. Wave 2 follows.

CYCLE 18 RESULT (detail cycle-18-log.md §§1-13): the UI-filter
bug from the Cycle 18 verdict (a) FIXED (MN-THM-000010.field
"Algebra" -> "Algebra & series"; model re-chained ONCE from the
Cycle 16 base: chain 103 -> 117, cumulative 18f05a21e96c ->
0479abc468f0, model SHA 00541f6c16cf...). Parity check (d)1
implemented as R15, break-proven. v16 live-check defects fixed:
hover-preview clip (measured placement) and edge-label crowding
(EDGE_POS retune, halo, R13 (i)/(ii)). Counts 10/18/11/12/19/30/8.

CYCLE 18b RESULT (detail cycle-18-log.md §14): the post-upload
390px inspection found the Cycle 18 narrow view (k=1.95 centred)
cropped 11 of 15 nodes off-screen at 390px (incl. angle-sum
x=105, geom-sum x=740) inside a ~201px letterboxed band. 18b
replaces it with a portrait narrow layout computed from the model
(model/narrow_layout.py): viewBox 560x928, columns by field, rows
by level + model order, concepts packed into a top band; stage
aspect-ratio 560/928 (577px at 390px, no letterbox); fit-all
default view on both layouts; rendered sizes at 390px titles
11.19px / subs 10.25px / edge labels 10.25px; ALL 15 nodes
visible at load. Narrow edge labels tuned to hard=0 under R16 +
PIL metrics (one narrow-only abbreviation: "modern uses" for
"modern telling uses", search-proven, PART 5). New R16 verifies
the narrow geometry (break-proven, PART 7). v17 rebuilt:
128,130 bytes, SHA 6a644a57a77b...; run_all_checks.py PRE-FLIGHT
OK (7/7). Desktop presentation byte-unchanged (POS/CONCEPTS/
EDGE_POS, 900x520, 12.5/10/10.5px). NO model change in 18b (no
regeneration, no pipeline run, latest.json untouched). MN-BL-17:
"portrait re-layout implemented, live re-verify pending" — NOT
done until the live touch check passes. Honest limit: no DOM
test on this VM.

CYCLE 18 VERDICT DISPOSITION (detail cycle-18-log.md §2):
- (a) PASS WITH CHANGES: field bug FIXED (PART 2).
- (b) PASS: no action; live DOM check is the parent's step.
- (c) PASS: no action.
- (d)1 parity check: FIXED as R15 (PART 3), break-proven (PART 7).
- (d)2 T4c accent/name variants: noted, not changed (backlog).
- (d)3 R12 substring vs verbatim axiom list: noted, not changed
  (backlog).
- (e) slim packs standard: this pack.
- (f) order: fixes first, upload once, CI, live check, deploy;
  Wave 2 after. (18b inserted after the live 390px check found
  the crop; the order otherwise stands.)

SLIM-PACK RULE: full files for new/heavily-rewritten
(build_prototype.py + test_prototype.py + narrow_layout.py
PART 3; cycle18-work + cycle18b-work scripts PART 5; break
scripts PART 7; the log PART 1). Small edits are diff -u +
SHA-256 pins on both sides (PART 4; before-states are the
cycle18b-work/pre-cycle18b-* snapshots, pinned in
pre-cycle18b-shas.txt). The model is evidenced at record
granularity (PART 2). generated-prototype-v17.html is pinned by
SHA-256 + size with suite evidence (PART 6) — the generator
(PART 3) + model pin reproduce it; check_committed_html FRESH
proves the committed HTML matches. Unchanged files are pinned by
SHA with pointers to the Cycle 17 pack (PART 8). Suite outputs
are fresh and verbatim (PARTS 6-7).

FILE INVENTORY (changed in Cycle 18/18b; SHA-256 of current file):
- model/mathnet-model-v1.json     {sha(read('model/mathnet-model-v1.json'))}  (PART 2; unchanged in 18b)
- model/chain-anchor.json         {sha(read('model/chain-anchor.json'))}  (full PART 2; unchanged in 18b)
- model/build_prototype.py        {sha(read('model/build_prototype.py'))}  (full PART 3)
- model/test_prototype.py         {sha(read('model/test_prototype.py'))}  (full PART 3)
- model/narrow_layout.py          {sha(read('model/narrow_layout.py'))}  (full PART 3, NEW in 18b)
- model/generated-prototype-v17.html {sha(read('model/generated-prototype-v17.html'))}  (pin + evidence PART 6)
- run_all_checks.py               {sha(read('run_all_checks.py'))}  (diff PART 4)
- backlog.md                      {sha(read('backlog.md'))}  (diff PART 4)
- cycle-18-log.md                 {sha(read('cycle-18-log.md'))}  (full PART 1, incl. §14)
- cycle18-work/apply_field_fix.py {sha(read('cycle18-work/apply_field_fix.py'))}  (full PART 5)
- cycle18-work/analyze_labels.py  {sha(read('cycle18-work/analyze_labels.py'))}  (full PART 5)
- cycle18-work/search_edge_pos.py {sha(read('cycle18-work/search_edge_pos.py'))}  (full PART 5)
- cycle18b-work/search_narrow_edge_pos.py {sha(read('cycle18b-work/search_narrow_edge_pos.py'))}  (full PART 5, NEW)
- cycle18b-work/diagnose_stuck.py {sha(read('cycle18b-work/diagnose_stuck.py'))}  (full PART 5, NEW)
- cycle18b-work/analyze_narrow_labels.py {sha(read('cycle18b-work/analyze_narrow_labels.py'))}  (full PART 5, NEW)
- cycle18-work/build_pack.py      (this builder; SHA in PART 5 header note)
""")

    out.append(part(1, "cycle-18-log.md (full, incl. §14 Cycle 18b)"))
    out.append(embed("cycle-18-log.md"))

    # PART 2 — model evidence: Cycle 18 delta + 18b unchanged proof
    out.append(part(2, "Model evidence (record granularity) + anchor"))
    out.append("CYCLE 18b MODEL STATE: UNCHANGED. Model SHA-256 "
               f"{sha(read('model/mathnet-model-v1.json'))} and anchor "
               f"SHA-256 {sha(read('model/chain-anchor.json'))} are "
               "the Cycle 18 pins (model 00541f6c16cf..., anchor "
               "c173ea82378a...); no regeneration, no pipeline run, "
               "latest.json untouched (SHA "
               f"{sha(read('lean-test/runs/latest.json'))}).\n\n")
    old = json.loads(text("cycle18-work/pre-cycle18-model.json"))
    new = json.loads(text("model/mathnet-model-v1.json"))
    old_anchor = json.loads(text("cycle18-work/pre-cycle18-anchor.json"))
    new_anchor = json.loads(text("model/chain-anchor.json"))
    o_thm = {t["id"]: t for t in old["theorems"]}
    n_thm = {t["id"]: t for t in new["theorems"]}
    lines = []
    lines.append("Cycle 18 model delta vs the Cycle 17 final model "
                 "(cycle18-work/pre-cycle18-model.json, the Cycle 17 "
                 "pack's model):")
    lines.append(f"- model SHA-256: {sha(read('cycle18-work/pre-cycle18-model.json'))}"
                 f" -> {sha(read('model/mathnet-model-v1.json'))}")
    lines.append(f"- anchor SHA-256: {sha(read('cycle18-work/pre-cycle18-anchor.json'))}"
                 f" -> {sha(read('model/chain-anchor.json'))}")
    for tid in sorted(n_thm):
        o, n = o_thm[tid], n_thm[tid]
        for k in sorted(set(o) | set(n)):
            if o.get(k) != n.get(k):
                lines.append(f"- {tid}.{k}: {o.get(k)!r} -> {n.get(k)!r}")
    for coll in ("pathways", "sources"):
        oc = {r["id"]: r for r in old[coll]}
        nc = {r["id"]: r for r in new[coll]}
        for rid in sorted(nc):
            o, n = oc[rid], nc[rid]
            if o.get("revision_history") != n.get("revision_history"):
                lines.append(f"- {rid}.revision_history last entry:")
                lines.append(f"  old: {json.dumps(o['revision_history'][-1], ensure_ascii=False)}")
                lines.append(f"  new: {json.dumps(n['revision_history'][-1], ensure_ascii=False)}")
            rest_o = {k: v for k, v in o.items() if k != "revision_history"}
            rest_n = {k: v for k, v in n.items() if k != "revision_history"}
            if rest_o != rest_n:
                lines.append(f"- {rid}: NON-HISTORY CONTENT CHANGED (unexpected)")
    for coll in ("proofs", "formal_proofs", "dependencies",
                 "contributors", "concepts", "verification_runs"):
        same = old.get(coll) == new.get(coll)
        lines.append(f"- collection {coll}: {'identical' if same else 'DIFFERS (unexpected)'}")
    for key in sorted(set(old) | set(new)):
        if key in ("theorems", "pathways", "sources", "proofs",
                   "formal_proofs", "dependencies", "contributors",
                   "concepts", "verification_runs", "revision_chain",
                   "record_manifest"):
            continue
        same = old.get(key) == new.get(key)
        lines.append(f"- top-level {key}: {'identical' if same else 'DIFFERS (unexpected)'}")
    lines.append(f"- record_manifest: old {json.dumps(old['record_manifest'])}"
                 f" -> new {json.dumps(new['record_manifest'])}")
    oc, nc = old["revision_chain"], new["revision_chain"]
    first_diff = next((i for i, (a, b) in enumerate(zip(oc, nc)) if a != b), None)
    lines.append(f"- chain: {len(oc)} -> {len(nc)} entries; first differing entry "
                 f"index {first_diff} (record {nc[first_diff]['record_id'] if first_diff is not None else '-'}); "
                 f"entries before it identical")
    lines.append(f"- chain cumulative: {old_anchor['chain_cumulative_sha256']}"
                 f" -> {new_anchor['chain_cumulative_sha256']}")
    lines.append(f"- anchor prev pins: prev_chain_length "
                 f"{new_anchor['prev_chain_length']}, prev_cumulative "
                 f"{new_anchor['prev_chain_cumulative_sha256']} "
                 f"(the Cycle 16 base / repo head state — unchanged)")
    lines.append(f"- manifest counts: {json.dumps(new_anchor['manifest_counts'])}")
    lines.append(f"- regeneration reason (all 3 new history entries): "
                 f"{new['pathways'][0]['revision_history'][-1]['reason']!r}")
    out.append("\n".join(lines) + "\n\n")
    out.append(embed("model/chain-anchor.json"))

    out.append(part(3, "Generator + HTML suite + narrow layout "
                       "(full; heavily rewritten)"))
    out.append(embed("model/build_prototype.py"))
    out.append(embed("model/test_prototype.py"))
    out.append(embed("model/narrow_layout.py"))

    # PART 4 — small diffs vs pre-cycle18b snapshots
    out.append(part(4, "Small-edit diffs (before-states = "
                       "cycle18b-work/pre-cycle18b-* snapshots)"))
    out.append("Snapshot pins (cycle18b-work/pre-cycle18b-shas.txt):\n"
               + text("cycle18b-work/pre-cycle18b-shas.txt") + "\n")
    for path, snap in (("run_all_checks.py",
                        "cycle18b-work/pre-cycle18b-run_all_checks.py"),
                       ("backlog.md",
                        "cycle18b-work/pre-cycle18b-backlog.md")):
        before, now = text(snap), text(path)
        out.append(f"\n{path}: before SHA {sha(read(snap))} "
                   f"(snapshot {snap}); after SHA {sha(read(path))}\n")
        out.append("".join(difflib.unified_diff(
            before.splitlines(keepends=True),
            now.splitlines(keepends=True),
            f"{path} (pre-18b)", f"{path} (18b)")))
    out.append("\n(Cycle 18's PART 4 diffs — run_all_checks R0-R14 -> "
               "R0-R15 and the MN-BL-17 creation — are in the "
               "previous version of this pack; the snapshot pins "
               "above chain from that state.)\n")

    out.append(part(5, "cycle18-work + cycle18b-work scripts (full)"))
    out.append(f"(build_pack.py, this builder: SHA-256 "
               f"{sha(Path(__file__).read_bytes())} at pack-build time; "
               f"embedded last in this part.)\n\n")
    for p in ("cycle18-work/apply_field_fix.py",
              "cycle18-work/analyze_labels.py",
              "cycle18-work/search_edge_pos.py",
              "cycle18b-work/search_narrow_edge_pos.py",
              "cycle18b-work/diagnose_stuck.py",
              "cycle18b-work/analyze_narrow_labels.py",
              "cycle18-work/build_pack.py"):
        out.append(embed(p))

    out.append(part(6, "Fresh suite outputs (verbatim)"))
    rc, o = run([sys.executable, "run_all_checks.py", "--base-model",
                 "cycle17-work/base-model-cycle16.json", "--base-anchor",
                 "cycle17-work/base-anchor-cycle16.json"])
    out.append(f"$ python3 run_all_checks.py --base-model "
               f"cycle17-work/base-model-cycle16.json --base-anchor "
               f"cycle17-work/base-anchor-cycle16.json  (rc={rc})\n{o}\n\n")
    rc, o = run([sys.executable, "model/test_prototype.py"])
    keep = [ln for ln in o.splitlines()
            if ln.startswith(("PASS R13", "PASS R14", "PASS R15",
                              "PASS R16", "RESULT"))]
    out.append(f"$ python3 model/test_prototype.py (rc={rc}; "
               f"R13/R14/R15/R16 + RESULT lines)\n"
               + "\n".join(keep) + "\n\n")
    rc, o = run([sys.executable, "cycle18b-work/analyze_narrow_labels.py"])
    out.append(f"$ python3 cycle18b-work/analyze_narrow_labels.py "
               f"(rc={rc})\n{o}\n\n")
    out.append("$ narrow edge-label search (recorded output, "
               "cycle18b-work/search-output.txt)\n"
               + text("cycle18b-work/search-output.txt") + "\n")
    rc, o = run([sys.executable, "model/narrow_layout.py"])
    out.append(f"$ python3 model/narrow_layout.py (rc={rc})\n{o}\n\n")
    rc, o = run([sys.executable, "-c",
                 "import json, re; html=open('model/generated-prototype-v17.html').read(); "
                 "proofs=json.loads(re.search(r'var PROOFS = (\\[.*?\\]);', html, re.S).group(1)); "
                 "[print(p['id'], 'field:', repr(p['field'])) for p in proofs if p['id'] in ('geom-sum','sum')]; "
                 "print('Algebra & series occurrences:', html.count('Algebra & series'), "
                 "'| bare Algebra field occurrences:', html.count('\"field\": \"Algebra\"')); "
                 "print('Ten records hero:', 'Ten records' in html); "
                 "print('desktop viewBox default 900x520:', 'viewBox=\"0 0 900 520\"' in html); "
                 "print('narrow viewBox 560x928:', '\"w\": 560, \"h\": 928' in html); "
                 "print('aspect-ratio 560/928:', 'aspect-ratio:560/928' in html); "
                 "print('k=1.95 crop gone:', '1.95' not in html); "
                 "pos=json.loads(re.search(r'var POS = (\\{.*?\\});', html, re.S).group(1)); "
                 "print('desktop POS unchanged:', pos)"])
    out.append(f"$ preservation checks on the rebuilt v17 (rc={rc})\n{o}\n")

    out.append(part(7, "Break scripts (full) + outputs"))
    for p in ("cycle18-break-scripts/break_parity.py",
              "cycle18-break-scripts/break_r13_labels.py",
              "cycle18-break-scripts/break_field_fix.py",
              "cycle18-break-scripts/test_preview_placement.js",
              "cycle18-break-scripts/test_mobile_graph.js",
              "cycle18b-break-scripts/break_r16_narrow.py",
              "cycle18b-break-scripts/test_narrow_layout.js"):
        out.append(embed(p))
    for cmd in ([sys.executable, "cycle18-break-scripts/break_parity.py"],
                [sys.executable, "cycle18-break-scripts/break_r13_labels.py"],
                [sys.executable, "cycle18-break-scripts/break_field_fix.py"],
                ["node", "cycle18-break-scripts/test_preview_placement.js"],
                [sys.executable, "cycle18b-break-scripts/break_r16_narrow.py"],
                ["node", "cycle18b-break-scripts/test_narrow_layout.js"]):
        rc, o = run(cmd)
        out.append(f"\n$ {' '.join(cmd)}  (rc={rc})\n{o}\n")
    rc, o = run(["node", "cycle18-break-scripts/test_mobile_graph.js"])
    out.append(f"\n$ node cycle18-break-scripts/test_mobile_graph.js  "
               f"(rc={rc} — EXPECTED: its 3 narrow-defaultView "
               f"assertions assert the Cycle 18 k=1.95 cropped view "
               f"and FAIL by design against the 18b fit-all build; "
               f"its pinch/svgPoint/desktop assertions still PASS. "
               f"Superseded by test_narrow_layout.js above; recorded "
               f"in cycle-18-log.md §14.3.)\n{o}\n")

    out.append(part(8, "Unchanged files pinned by SHA-256 "
                       "(full text in the Cycle 17 pack)"))
    unchanged = [
        ("model/mathnet-model-v1.json", "PART 2 record evidence; unchanged in 18b"),
        ("model/chain-anchor.json", "PART 2 full; unchanged in 18b"),
        ("model/test_model.py", "Cycle 17 pack PART 2 diff"),
        ("model/check_committed_html.py", "Cycle 17 pack PART 2 diff"),
        ("lean-test/verify_pipeline.py", "Cycle 17 pack PART 3 diff"),
        ("lean-test/test_verify_pipeline.py", "Cycle 17 pack PART 3 diff"),
        ("lean-test/leantest/Leantest/VerifyClassics.lean", "Cycle 17 pack PART 10 full"),
        ("lean-test/runs/run-20261206T033733310315Z.json", "Cycle 17 pack PART 10 full"),
        ("lean-test/runs/latest.json", "byte-identical to the run file"),
        ("cycle17-work/apply_model_edits.py", "Cycle 17 pack PART 6 full"),
        ("cycle17-work/verifyclassics-17.patch", "Cycle 17 pack PART 6 full"),
        ("cycle17-work/verify_layout17.py", "Cycle 17 pack PART 6"),
        ("cycle17-work/search_geom_layout.py", "Cycle 17 pack PART 6"),
        ("cycle-17-log.md", "Cycle 17 pack PART 1 full"),
        ("cycle-17-evidence-pack.md", "the Cycle 17 pack itself"),
    ]
    for p, where in unchanged:
        out.append(f"- {p}  {sha(read(p))}  ({where})\n")
    out.append("\nAlso unchanged: the workflow (.github/workflows/*, "
               "no-arg at b8d98756), the spec, the template, "
               "model/README.md, desktop graph data (POS/CONCEPTS/"
               "EDGE_POS) and desktop CSS.\n")

    out.append("\n--- END OF PACK ---\n")
    PACK.write_text("".join(out), encoding="utf-8")
    print(f"pack written: {PACK} ({PACK.stat().st_size} bytes, "
          f"sha256 {sha(PACK.read_bytes())})")


def verify():
    pack = PACK.read_text(encoding="utf-8")
    ok = True
    for m in re.finditer(r"----- BEGIN FILE (\S+) \(sha256 ([0-9a-f]{64})\) -----\n"
                         r"(.*?)----- END FILE \1 -----", pack, re.S):
        path, pin, body = m.group(1), m.group(2), m.group(3)
        real = read(path)
        body_bytes = body.encode("utf-8")
        if not body_bytes.endswith(b"\n"):
            body_bytes += b"\n"
        match = sha(real) == pin and body_bytes.rstrip(b"\n") == real.rstrip(b"\n")
        print(f"{'OK  ' if match else 'FAIL'} {path}")
        ok = ok and match
    tail = pack.rstrip().endswith("--- END OF PACK ---")
    print(f"{'OK  ' if tail else 'FAIL'} tail '--- END OF PACK ---'")
    ok = ok and tail
    print("RESULT:", "PACK VERIFIED" if ok else "PACK VERIFY FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    if "--verify" in sys.argv:
        sys.exit(verify())
    build()
    sys.exit(verify())
