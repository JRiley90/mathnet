#!/usr/bin/env python3
"""MATHNET Cycle 18 evidence-pack builder (slim format).

Assembles cycle-18-evidence-pack.md:
  PART 0  header + verdict disposition + file inventory (SHA-256)
  PART 1  cycle-18-log.md (full)
  PART 2  model evidence at record granularity + anchor (full)
  PART 3  model/build_prototype.py + model/test_prototype.py (full;
          heavily rewritten this cycle — step 16, EDGE_POS retune,
          R13 extension, R15)
  PART 4  small-edit diffs: run_all_checks.py label, backlog.md
          MN-BL-17 (before-states reconstructed and SHA-verified
          against the Cycle 17 pack pins)
  PART 5  cycle18-work scripts (full)
  PART 6  fresh suite outputs (verbatim)
  PART 7  break scripts (full) + outputs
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
PART 0 — CYCLE 18 EVIDENCE PACK: WHAT THIS IS
{EQ}

MATHNET — Cycle 18 Evidence Pack (slim pack, Gemini Cycle 18 (e);
fix cycle). Assembled 6 Dec 2026. Repo head b8d98756 (Cycle 16
workflow commit; CI is no-arg). Live artifact: v16 (deployed
6 Dec 2026 ~08:57am). NOTHING in this cycle has been pushed; no CI
run exists for Cycle 18 yet — do NOT claim CI passes. The parent
uploads ONCE (cycle-18-log.md §10.1, 26 content paths), observes
CI, runs the live check (interactivity + scrolled 390px + touch),
then Jake's deploy yes. Wave 2 follows (Gemini (f)).

CYCLE 18 RESULT: the UI-filter bug from the Cycle 18 verdict (a)
is FIXED (MN-THM-000010.field "Algebra" -> "Algebra & series";
model re-chained ONCE from the Cycle 16 base: chain 103 -> 117,
cumulative 18f05a21e96c -> 0479abc468f0, model SHA
00541f6c16cf...). The parity check (d)1 is implemented as R15 and
break-proven. The v16 live-check defects are fixed: hover-preview
clip (measured placement; old formula reproduced clipping at
left=-91) and edge-label crowding (EDGE_POS retuned to zero hard
violations under desktop + mobile metrics; node-text halo; R13
extended). MN-BL-17 mobile graph usability is IMPLEMENTED, live
re-verify pending (not done). v17 rebuilt: 125,314 bytes, SHA
64dfef8d6cd3...; run_all_checks.py PRE-FLIGHT OK (7/7). Counts
unchanged: 10/18/11/12/19/30/8. No Lean change, no pipeline run.

STEP 0 (Gemini's claim verified on disk first): TRUE on all
points — MN-THM-000010.field was "Algebra"; MN-THM-000003.field
"Algebra & series"; both filter selects offer "Algebra & series"
and not "Algebra"; exact-equality filtering hid geom-sum.
`discipline` ("algebra") is not the filter key and is untouched.

VERDICT DISPOSITION (detail in cycle-18-log.md §2):
- (a) PASS WITH CHANGES: field bug FIXED (PART 2). Admissions
  otherwise verified; the re-chain preserves chain 117 + prev pin
  18f05a21e96c + the run record.
- (b) PASS: no action; live DOM check is the parent's step.
- (c) PASS: no action (run_all_checks label R0-R15, PART 4).
- (d)1 parity check: FIXED as R15 (PART 3), break-proven (PART 7).
- (d)2 T4c accent/name variants: noted, not changed (backlog).
- (d)3 R12 substring vs verbatim axiom list: noted, not changed
  (backlog).
- (e) slim packs standard: this pack.
- (f) order: fixes first (this pack), upload once, CI, live
  check, deploy; Wave 2 after.

SLIM-PACK RULE: full files for new/heavily-rewritten
(build_prototype.py + test_prototype.py PART 3; cycle18-work
scripts PART 5; break scripts PART 7; the log PART 1). Small
edits are diff -u + SHA-256 pins on both sides (PART 4;
before-states reconstructed and SHA-verified against the Cycle 17
pack pins). The model is evidenced at record granularity
(PART 2) — the Cycle 18 delta vs the Cycle 17 pack's model is
one field value + 3 history reasons + chain; the full model file
is in the §10 upload list. generated-prototype-v17.html is pinned
by SHA-256 + size with suite evidence (PART 6) — the generator
(PART 3) + model pin reproduce it; check_committed_html FRESH
proves the committed HTML matches. Unchanged files are pinned by
SHA with pointers to the Cycle 17 pack (PART 8). Suite outputs
are fresh and verbatim (PARTS 6-7).

FILE INVENTORY (changed this cycle; SHA-256 of the current file):
- model/mathnet-model-v1.json     {sha(read('model/mathnet-model-v1.json'))}  (PART 2 record evidence)
- model/chain-anchor.json         {sha(read('model/chain-anchor.json'))}  (full PART 2)
- model/build_prototype.py        {sha(read('model/build_prototype.py'))}  (full PART 3)
- model/test_prototype.py         {sha(read('model/test_prototype.py'))}  (full PART 3)
- model/generated-prototype-v17.html {sha(read('model/generated-prototype-v17.html'))}  (pin + evidence PART 6)
- run_all_checks.py               {sha(read('run_all_checks.py'))}  (diff PART 4)
- backlog.md                      {sha(read('backlog.md'))}  (diff PART 4)
- cycle-18-log.md                 {sha(read('cycle-18-log.md'))}  (full PART 1, NEW)
- cycle18-work/apply_field_fix.py {sha(read('cycle18-work/apply_field_fix.py'))}  (full PART 5, NEW)
- cycle18-work/analyze_labels.py  {sha(read('cycle18-work/analyze_labels.py'))}  (full PART 5, NEW)
- cycle18-work/search_edge_pos.py {sha(read('cycle18-work/search_edge_pos.py'))}  (full PART 5, NEW)
- cycle18-work/build_pack.py      (this builder; SHA in PART 5 header note)
""")

    out.append(part(1, "cycle-18-log.md (full)"))
    out.append(embed("cycle-18-log.md"))

    # PART 2 — model evidence at record granularity
    out.append(part(2, "Model evidence (record granularity) + anchor"))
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

    out.append(part(3, "Generator + HTML suite (full; heavily rewritten)"))
    out.append(embed("model/build_prototype.py"))
    out.append(embed("model/test_prototype.py"))

    # PART 4 — small diffs with reconstructed before-states
    out.append(part(4, "Small-edit diffs (before-states SHA-verified "
                       "against the Cycle 17 pack pins)"))
    rac_now = text("run_all_checks.py")
    rac_before = rac_now.replace('("generated-HTML suite (R0-R15)"',
                                 '("generated-HTML suite (R0-R14)"')
    rac_before_sha = sha(rac_before.encode())
    out.append(f"run_all_checks.py: before SHA {rac_before_sha} "
               f"(Cycle 17 pack pin bbf917ffa5fd0a4e... — match: "
               f"{rac_before_sha.startswith('bbf917ffa5fd0a4e')}); "
               f"after SHA {sha(read('run_all_checks.py'))}\n")
    out.append("".join(difflib.unified_diff(
        rac_before.splitlines(keepends=True),
        rac_now.splitlines(keepends=True),
        "run_all_checks.py (Cycle 17)", "run_all_checks.py (Cycle 18)")))
    bl_now = text("backlog.md")
    bl_before = bl_now.replace(BL_NEW, BL_OLD)
    assert bl_before != bl_now, "backlog before-state reconstruction failed"
    bl_before_sha = sha(bl_before.encode())
    out.append(f"\nbacklog.md: before SHA {bl_before_sha} "
               f"(the backlog as found at Cycle 18 start; the Cycle 17 "
               f"pack pin d02f7331318c484d... predates the parent's "
               f"MN-BL-03-done + MN-BL-17-creation edits of 6 Dec "
               f"~09:01am, so it does not match — the diff below is "
               f"the Cycle 18 change against the as-found state); "
               f"after SHA {sha(read('backlog.md'))}\n")
    out.append("".join(difflib.unified_diff(
        bl_before.splitlines(keepends=True),
        bl_now.splitlines(keepends=True),
        "backlog.md (Cycle 17)", "backlog.md (Cycle 18)")))

    out.append(part(5, "cycle18-work scripts (full)"))
    out.append(f"(build_pack.py, this builder: SHA-256 "
               f"{sha(Path(__file__).read_bytes())} at pack-build time; "
               f"embedded last in this part.)\n\n")
    for p in ("cycle18-work/apply_field_fix.py",
              "cycle18-work/analyze_labels.py",
              "cycle18-work/search_edge_pos.py",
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
            if ln.startswith(("PASS R13", "PASS R14", "PASS R15", "RESULT"))]
    out.append(f"$ python3 model/test_prototype.py (rc={rc}; R13/R14/R15 "
               f"+ RESULT lines)\n" + "\n".join(keep) + "\n\n")
    rc, o = run([sys.executable, "cycle18-work/analyze_labels.py"])
    head = [ln for ln in o.splitlines()
            if ln.startswith(("==", "(i)", "(ii)", "(iii)", "RESULT"))]
    out.append(f"$ python3 cycle18-work/analyze_labels.py (rc={rc}; "
               f"summary lines)\n" + "\n".join(head) + "\n\n")
    rc, o = run([sys.executable, "-c",
                 "import json, re; html=open('model/generated-prototype-v17.html').read(); "
                 "proofs=json.loads(re.search(r'var PROOFS = (\\[.*?\\]);', html, re.S).group(1)); "
                 "[print(p['id'], 'field:', repr(p['field'])) for p in proofs if p['id'] in ('geom-sum','sum')]; "
                 "print('Algebra & series occurrences:', html.count('Algebra & series'), "
                 "'| bare Algebra field occurrences:', html.count('\"field\": \"Algebra\"'))"])
    out.append(f"$ geom-sum field check on the rebuilt v17 (rc={rc})\n{o}\n")

    out.append(part(7, "Break scripts (full) + outputs"))
    for p in ("cycle18-break-scripts/break_parity.py",
              "cycle18-break-scripts/break_r13_labels.py",
              "cycle18-break-scripts/break_field_fix.py",
              "cycle18-break-scripts/test_preview_placement.js",
              "cycle18-break-scripts/test_mobile_graph.js"):
        out.append(embed(p))
    for cmd in ([sys.executable, "cycle18-break-scripts/break_parity.py"],
                [sys.executable, "cycle18-break-scripts/break_r13_labels.py"],
                [sys.executable, "cycle18-break-scripts/break_field_fix.py"],
                ["node", "cycle18-break-scripts/test_preview_placement.js"],
                ["node", "cycle18-break-scripts/test_mobile_graph.js"]):
        rc, o = run(cmd)
        out.append(f"\n$ {' '.join(cmd)}  (rc={rc})\n{o}\n")

    out.append(part(8, "Unchanged files pinned by SHA-256 "
                       "(full text in the Cycle 17 pack)"))
    unchanged = [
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
               "model/README.md.\n")

    out.append("\n--- END OF PACK ---\n")
    PACK.write_text("".join(out), encoding="utf-8")
    print(f"pack written: {PACK} ({PACK.stat().st_size} bytes, "
          f"sha256 {sha(PACK.read_bytes())})")


BL_OLD = """## MN-BL-17 — Mobile graph usability (from the 390px check, 6 Dec 2026)
- **Status:** todo — Cycle 18 fix scope (with the hover-preview clip
  and edge-label overlap fixes from the v16 live check)
- **Problem:** at 390px the graph renders at ~0.39× (900×520 viewBox"""
BL_NEW = """## MN-BL-17 — Mobile graph usability (from the 390px check, 6 Dec 2026)
- **Status:** implemented, live re-verify pending (Cycle 18,
  6 Dec 2026 — generator step 16; NOT done until the parent's
  post-upload scrolled 390px capture + real touch test passes).
  Implemented: narrow default view k=1.95 centred (titles render
  11.31px at 390px with the 15px narrow CSS), two-finger pinch
  zoom, invisible hit circles (r=34/26; 51.3px/39.2px tap
  diameters at the initial view), 1:1 pan via the CTM scale,
  `touch-action:pan-y` scroll pass-through at default zoom
  (`graph-zoomed` class captures when zoomed), detail-panel
  scrollIntoView on node tap, breakpoint-resize view reset.
  Verified on disk: Node pure-function tests (pinch anchor
  invariance, letterbox maths, defaultView), R13/R14/R15 green,
  PRE-FLIGHT OK. Honest limit: no DOM test on this VM — the live
  touch check decides. See cycle-18-log.md §7–§8.
  Also fixed in Cycle 18 (v16 live-check defects, same scope):
  hover-preview clip (measured placement) and edge-label crowding
  (EDGE_POS retune + node-text halo + R13 (i)/(ii)).
- **Parity guard (Cycle 18, Gemini (d)1):** R15 in
  test_prototype.py asserts every theorem's field is one of the
  emitted field-filter `<option>` values (both selects agree;
  model == page). Break-proven. Wave 2 note: "Combinatorics"
  (Pigeonhole) is not yet an option — add it with the admission
  (unused options are lawful in advance).
- **Test-hardening notes (Gemini (d)2/(d)3, non-blocking, todo):**
  T4c duplicate-name check misses accent/name variants ("L. Euler"
  vs "Leonhard Euler"); R12 checks substring presence rather than
  the verbatim axiom list vs latest.json. Harden when the
  contributor/axiom sets next change.
- **Problem (original):** at 390px the graph renders at ~0.39× (900×520 viewBox"""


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
