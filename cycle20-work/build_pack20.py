#!/usr/bin/env python3
"""Build cycle-20-evidence-pack.md (full, incl. Cycle 20b).

Slim-pack standard: full files for new/heavily-rewritten code,
real `diff -u` against Cycle 19 repo baselines (fetched
byte-exact at b3beba5c into cycle20-work/c19-baseline/) for
edited files, exact JSON for new/changed model records, fresh
verbatim suite outputs. Ends with --- END OF PACK ---.
"""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path('/home/hatch/workspace/commercial/mathnet')
BASE = ROOT / 'cycle20-work/c19-baseline'
OUT = ROOT / 'cycle-20-evidence-pack.md'


def read(p):
    return Path(p).read_text(encoding='utf-8')


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def fence(text, lang=''):
    # quadruple-backtick fence; bump if content contains it
    f = '````'
    while f in text:
        f += '`'
    return f"{f}{lang}\n{text.rstrip()}\n{f}\n"


def diff_u(old, new, label_old, label_new):
    r = subprocess.run(['diff', '-u', '--label', label_old,
                        '--label', label_new, str(old), str(new)],
                       capture_output=True, text=True)
    return r.stdout


def jdump(obj):
    return json.dumps(obj, indent=1, ensure_ascii=False)


model = json.loads(read(ROOT / 'model/mathnet-model-v1.json'))
anchor = json.loads(read(ROOT / 'model/chain-anchor.json'))
sys.path.insert(0, str(ROOT / 'model'))
import evidence_layers as el  # noqa: E402
comp_run = json.loads(read(ROOT / 'model/comp-checks-run.json'))
stats = el.collection_stats(model, comp_run)

P = []
P.append("# MATHNET — Cycle 20 Evidence Pack (full, incl. Cycle 20b pack-fix)\n")
P.append("This pack replaces the 6,190-byte summary pack Doc "
         "(1y1oBkD6z3S38dBs65mD-tZYkONzciwMvH8ntKOVJRZw) that "
         "Gemini's Cycle 20 verdict blocked on. It contains the "
         "primary evidence Gemini listed, plus §1 answering "
         "Gemini's five embedded questions from disk (Cycle 20b "
         "fixes included). Cycle 19 baselines for every diff "
         "were fetched byte-exact from the repo at commit "
         "b3beba5c06a42cd455f895b7f2ee0ec1ce3e4e19 "
         "(get_file_contents; git blob SHAs verified; "
         "VerifyClassics.lean matches the Cycle 19 pack pin "
         "c01fccbb…; build_prototype.py/test_prototype.py differ "
         "from the Cycle 19 pack §0 pins by the parent's "
         "pre-upload avatar-b64 fallback patch — v19 "
         "byte-identical — so the repo files are the true "
         "baselines).\n")

P.append("## 0. Pins\n")
pins = [
    ("v20", "model/generated-prototype-v20.html"),
    ("Model", "model/mathnet-model-v1.json"),
    ("Chain anchor", "model/chain-anchor.json"),
    ("Generator", "model/build_prototype.py"),
    ("Model tests", "model/test_model.py"),
    ("HTML tests", "model/test_prototype.py"),
    ("Evidence layers", "model/evidence_layers.py"),
    ("Graph layout", "model/graph_layout.py"),
    ("Graph v2 JS", "model/graph_v2.js"),
    ("Comp script (L5)", "model/run_comp_checks.py"),
    ("Comp run (L5)", "model/comp-checks-run.json"),
    ("VerifyClassics.lean",
     "lean-test/leantest/Leantest/VerifyClassics.lean"),
    ("Pipeline run",
     "lean-test/runs/run-20261206T165059156430Z.json"),
    ("Cycle log", "cycle-20-log.md"),
]
for name, p in pins:
    P.append(f"- {name}: `{p}` "
             f"{(ROOT / p).stat().st_size} bytes, "
             f"SHA-256 `{sha(ROOT / p)}`")
P.append(f"- Chain: {len(model['revision_chain'])} entries, "
         f"cumulative `{anchor['chain_cumulative_sha256'][:12]}` "
         f"(Cycle 19 base: 145, `7d0e180b30c7`); one "
         f"regeneration from the Cycle 19 base including "
         f"MN-DEP-000025 (Cycle 20b Q1).")
P.append(f"- Counts: {len(model['theorems'])} theorems / "
         f"{len(model['proofs'])} proofs / "
         f"{len(model['formal_proofs'])} formal / "
         f"{len(model['verification_runs'])} runs / "
         f"{len(model['dependencies'])} deps / "
         f"{len(model['sources'])} sources / "
         f"{len(model['contributors'])} contributors / "
         f"{len(model['pathways'])} pathways / "
         f"{len(model['guided_paths'])} guided path(s).")
P.append(f"- Status bar (derived, R12/R19-asserted): "
         f"{stats['established']} Established Proven Results · "
         f"0 Conjectures · 0 Open Problems · Average Evidence "
         f"Depth: {stats['mean_depth']:.1f} of 6 layers · "
         f"Mean Strength: {stats['mean_strength']}/100 · Last "
         f"formal verification: 6 Dec 2026, 4:50pm UTC.")
P.append("- Pre-flight: `run_all_checks.py --base-model "
         "cycle20-work/base-model-cycle19.json --base-anchor "
         "cycle20-work/base-anchor-cycle19.json` → PRE-FLIGHT "
         "OK 7/7 (verbatim in §8). Break-proofs: "
         "break_proofs20.py 10/10, break_proofs20b.py 9/9 "
         "(scripts + outputs in §8).")
P.append("- Six-layer derivations (recomputed for this pack "
         "via evidence_layers.collection_stats; R19 recomputes "
         "independently):\n")
P.append("| Theorem | L1 | L2 | L3 | L4 | L5 | L6 | Strength "
         "| Depth | Gate |")
P.append("|---|---|---|---|---|---|---|---|---|---|")
for t in model['theorems']:
    s = stats['per_theorem'][t['id']]
    L = s['layers']
    P.append(f"| {t['id']} {t['title']} | {L['L1']['status']} "
             f"| {L['L2']['status']} | {L['L3']['status']} "
             f"| {L['L4']['status']} | {L['L5']['status']} "
             f"| {L['L6']['status']} | {s['strength']} "
             f"| {s['depth']}/6 | {s['gate']} |")
P.append("")

P.append("## 1. Answers to Gemini's five questions "
         "(Cycle 20 verdict, embedded questions)\n")
P.append("""**Q1 — AM–GM isolated degree-0 node. REAL GAP, fixed.**
Disk evidence: MN-THM-000015 had zero dependency edges
(`model/mathnet-model-v1.json` dependencies, pre-20b: 24
edges, none from MN-THM-000015). Placement was clean:
desktop (274.5, 517) in a 979.5×1322 stage inside the
Algebra & series cluster (binomial 317, geom-sum 717, sum
917 on the same column), narrow (385, 1088) in 560×1358;
R13/R16 zero hard violations before and after the fix
(§8 outputs). The main proof MN-PRF-000025 (technique
"non-negativity of a square") does not use induction; the
independent route MN-PRF-000026 (technique
"forward–backward induction (Cauchy)") is induction
throughout and concludes the two-variable case. Model
precedent records route-scoped edges (MN-DEP-000011 via
MN-PRF-000006; MN-DEP-000005 via MN-PRF-000004). Fix:
MN-DEP-000025 (MN-THM-000015 → c-induct, proves_using,
traced, MN-SRC-000042, MN-CON-000015, 1821) staged by
`cycle20-work/stage20b.py`, one regeneration from the
Cycle 19 base (chain 145 → 178; §3 carries the record).
Rendered edge: am-gm → c-induct "proved by" (R3/R21 pass;
cones include c-induct).

**Q2 — L5 not_applicable gaming vector. REAL GAP, fixed.**
Before: T16 required only a non-empty note;
evidence_layers renormalised any not_applicable claim.
Now: `L5_NOT_APPLICABLE_ALLOWLIST = {MN-THM-000013}` with
the transfinite justification recorded
(`model/evidence_layers.py:73`); unallowlisted/unjustified
claims derive absent with no renormalisation
(`evidence_layers.py:210-224`); T16 enforces allowlist +
non-empty note + detail (`model/test_model.py:802,835`);
R12/R19 mirror (`model/test_prototype.py:798,1697`).
Break-proofs (§8): consistent AM–GM N/A mutation → FAIL
T16 "outside the allowlist"; derivation unit check →
L5 absent, strength 65 (not renormalised); Cantor control
→ not_applicable, strength 72.

**Q3 — L5 substance + pin. Substance SOUND; pin
strengthened.** Every check exercises real instances
(§5 full script): √2 exhaustive q ≤ 5,000
(`run_comp_checks.py:168`); sum direct addition to 10,000
(:194); Pythagoras 2,713 exact triangles (:226); FTA
two-method factorisation to 10,000 (:356); Euclid's lemma
~1M cases (:392); Bézout pairs to 300 (:445); Fermat all
primes < 500 (:498); angles 780 triangles float (:523);
geom-sum exact fractions (:574); pigeonhole exhaustive
(:626); binomial to n=20 (:671); harmonic exact blocks to
2^10 (:738); AM–GM 65,536 exact pairs (:783); IVT exact
bisection (:859). 63 `require()` calls; no assert-True
stubs; script self-tests a wrong formula fails (:1104).
Pin: T16 now carries the script SHA-256 as a constant
(`model/test_model.py:803`):
`3a79ee5bbe90089134bbda7b3fc18bf8a824df08e5299c07ee953b0a0f0870fe`.
Break-proof: fully-consistent tamper → FAIL T16 "SHA !=
T16 pin" (§8).

**Q4 — UNDER_CHALLENGE split. Count SOUND; colour REAL
GAP, fixed.** Count: `collection_stats` counts gate ==
ESTABLISHED only (`evidence_layers.py`, established_gate);
R20 recomputes the status bar against gate counts
(`model/test_prototype.py` R20); scratch build with an
open challenge renders "<b>15</b> Established Proven
Results" + "<b>1</b> Under Challenge" (§8). Colour: the
canvas previously painted every theorem cyan with no gate
check. Fix: NODES carries gate
(`model/build_prototype.py:370`); draw branches
UNDER_CHALLENGE → amber halo/ring/core
(`model/graph_v2.js:371-387`, `th.amber` in theme());
legend swatch added. R20 asserts NODES gate == proof gate
and the amber fragments (`test_prototype.py:1857`).
Break-proofs: gate drift → FAIL R20; branch removal →
FAIL R20; scratch build carries
`"gate": "UNDER_CHALLENGE"` for Cantor (§8).

**Q5 — Keyboard mirror sync. SOUND, now Node-proven.**
`applyFilters → MathnetGraph.applyVisibility →
buildMirror` already rebuilt the sr-only mirror per
visibility change, skipping invisible nodes. Membership
is now the pure exported `mirrorIds(posObj, visSet)`
(`model/graph_v2.js:168`, used :518); R21's Node suite
asserts all/filtered/none against a Python expectation
(`model/test_prototype.py:2014`). Break-proofs: broken
mirrorIds copy fails the Node assertion; fragment removal
→ FAIL R21 (§8). Search focuses (focusNode) without
changing visibility; filters drive the mirror.
""")

P.append("## 2. Cycle log (full)\n")
P.append(fence(read(ROOT / 'cycle-20-log.md'), 'markdown'))

P.append("## 3. Model records — new + changed (exact JSON)\n")
P.append("New records are exact dumps from "
         "`model/mathnet-model-v1.json` (SHA in §0). Theorem "
         "records include the six-layer fields "
         "(challenge_log, computational_checks, levels, "
         "independent_reverification) inline.\n")


def by_id(coll, ids):
    m = {r['id']: r for r in model[coll]}
    return [m[i] for i in ids]


sections = [
    ("Theorems MN-THM-000014..16", 'theorems',
     ['MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016']),
    ("Proofs MN-PRF-000023..28", 'proofs',
     [f'MN-PRF-0000{n}' for n in range(23, 29)]),
    ("Formal proofs MN-FML-000015..17", 'formal_proofs',
     ['MN-FML-000015', 'MN-FML-000016', 'MN-FML-000017']),
    ("Verification runs MN-VRF-000016..18", 'verification_runs',
     ['MN-VRF-000016', 'MN-VRF-000017', 'MN-VRF-000018']),
    ("Sources MN-SRC-000038..46", 'sources',
     [f'MN-SRC-0000{n}' for n in range(38, 47)]),
    ("Contributors MN-CON-000014..16", 'contributors',
     ['MN-CON-000014', 'MN-CON-000015', 'MN-CON-000016']),
    ("Dependencies MN-DEP-000023..25 (000025 = Cycle 20b Q1)",
     'dependencies',
     ['MN-DEP-000023', 'MN-DEP-000024', 'MN-DEP-000025']),
    ("Pathway MN-PTH-000004 (Level 4)", 'pathways',
     ['MN-PTH-000004']),
    ("Guided path MN-GP-000001", 'guided_paths',
     ['MN-GP-000001']),
]
for _i, (title, coll, ids) in enumerate(sections, 1):
    P.append(f"### 3.{_i} {title}\n")
    for rec in by_id(coll, ids):
        P.append(f"#### {rec['id']}\n")
        P.append(fence(jdump(rec), 'json'))
P.append("### 3.10 Changed existing records (Cycle 20)\n")
for coll, rid in [('proofs', 'MN-PRF-000012'),
                  ('sources', 'MN-SRC-000008'),
                  ('pathways', 'MN-PTH-000002'),
                  ('pathways', 'MN-PTH-000003')]:
    rec = by_id(coll, [rid])[0]
    P.append(f"#### {rid} (changed)\n")
    P.append(fence(jdump(rec), 'json'))
P.append("#### environment + scope_note (changed)\n")
P.append(fence(jdump({'environment': model['environment'],
                      'scope_note': model['scope_note']}),
               'json'))
P.append("### 3.11 chain-anchor.json (full)\n")
P.append(fence(read(ROOT / 'model/chain-anchor.json'), 'json'))

P.append("## 4. Lean — VerifyClassics diff, pipeline run, "
         "pipeline diffs\n")
P.append("### 4.1 VerifyClassics.lean diff -u vs Cycle 19 "
         "(c01fccbb… → 938123ee…)\n")
P.append(fence(diff_u(
    BASE / 'VerifyClassics.lean',
    ROOT / 'lean-test/leantest/Leantest/VerifyClassics.lean',
    'a/lean-test/leantest/Leantest/VerifyClassics.lean (Cycle 19)',
    'b/lean-test/leantest/Leantest/VerifyClassics.lean (Cycle 20)'),
    'diff'))
P.append("### 4.2 Pipeline run "
         "run-20261206T165059156430Z.json (full — checks + "
         "axiom map)\n")
P.append(fence(read(ROOT / 'lean-test/runs/'
                    'run-20261206T165059156430Z.json'), 'json'))
P.append("### 4.3 verify_pipeline.py diff -u vs Cycle 19\n")
P.append(fence(diff_u(
    BASE / 'verify_pipeline.py',
    ROOT / 'lean-test/verify_pipeline.py',
    'a/lean-test/verify_pipeline.py (Cycle 19)',
    'b/lean-test/verify_pipeline.py (Cycle 20)'), 'diff'))
P.append("### 4.4 test_verify_pipeline.py diff -u vs "
         "Cycle 19\n")
P.append(fence(diff_u(
    BASE / 'test_verify_pipeline.py',
    ROOT / 'lean-test/test_verify_pipeline.py',
    'a/lean-test/test_verify_pipeline.py (Cycle 19)',
    'b/lean-test/test_verify_pipeline.py (Cycle 20)'),
    'diff'))

P.append("## 5. Computational checks (L5) — script + run\n")
P.append("### 5.1 model/run_comp_checks.py (full)\n")
P.append(fence(read(ROOT / 'model/run_comp_checks.py'),
               'python'))
P.append("### 5.2 model/comp-checks-run.json (full, "
         "2026-12-06T16:47:01Z)\n")
P.append(fence(read(ROOT / 'model/comp-checks-run.json'),
               'json'))

P.append("## 6. Generator + guards — diffs and new modules\n")
diffs = [
    ("6.1 model/test_model.py diff -u vs Cycle 19 "
     "(T15–T19 + Cycle 20b T16 allowlist/pin)",
     'test_model.py', 'model/test_model.py'),
    ("6.2 model/test_prototype.py diff -u vs Cycle 19 "
     "(R13/R16 graph-v2 geometry, R19–R24, Cycle 20b "
     "R12/R19 mirrors + R20 amber + R21 mirrorIds)",
     'test_prototype.py', 'model/test_prototype.py'),
    ("6.3 model/build_prototype.py diff -u vs Cycle 19 "
     "(gate, six-layer scoring embed, Graph v2 block, "
     "query embed, light mode, Cycle 20b NODES gate + "
     "legend)",
     'build_prototype.py', 'model/build_prototype.py'),
    ("6.4 model/check_committed_html.py diff -u",
     'check_committed_html.py', 'model/check_committed_html.py'),
    ("6.5 model/regenerate_chain.py diff -u",
     'regenerate_chain.py', 'model/regenerate_chain.py'),
    ("6.6 run_all_checks.py diff -u",
     'run_all_checks.py', 'run_all_checks.py'),
]
for title, base_name, cur in diffs:
    P.append(f"### {title}\n")
    d = diff_u(BASE / base_name, ROOT / cur,
               f'a/{cur} (Cycle 19)', f'b/{cur} (Cycle 20)')
    P.append(fence(d if d.strip() else '(no differences)',
                   'diff'))
P.append("### 6.7 model/check_anchor_history.py — "
         "unchanged vs Cycle 19 (SHA "
         f"`{sha(ROOT / 'model/check_anchor_history.py')}` "
         "both sides)\n")
new_mods = [
    ("6.8 model/evidence_layers.py (new — six-layer model, "
     "gate, scoring; Cycle 20b allowlist)",
     'model/evidence_layers.py', 'python'),
    ("6.9 model/graph_layout.py (new — Graph v2 layout + "
     "geometry verification)",
     'model/graph_layout.py', 'python'),
    ("6.10 model/graph_v2.js (new — canvas graph, mirror, "
     "cones; Cycle 20b amber + mirrorIds)",
     'model/graph_v2.js', 'javascript'),
    ("6.11 model/graph_wiring.js (new — filters/search/"
     "inspector wiring)", 'model/graph_wiring.js',
     'javascript'),
    ("6.12 model/detail_v20.js (new — 7-tab inspector, "
     "Levels 0–4 rendering)", 'model/detail_v20.js',
     'javascript'),
    ("6.13 model/query_engine.js (new — deterministic "
     "graph-AI queries)", 'model/query_engine.js',
     'javascript'),
    ("6.14 model/query_ui.js (new)", 'model/query_ui.js',
     'javascript'),
    ("6.15 model/widgets.js (new — interactive "
     "mini-widgets)", 'model/widgets.js', 'javascript'),
    ("6.16 model/cycle20.css (new — Cycle 20 styles + "
     "light-mode palette)", 'model/cycle20.css', 'css'),
    ("6.17 model/level4-copy.json (new — Level 4 "
     "pedagogical copy, MN-BL-10)", 'model/level4-copy.json',
     'json'),
    ("6.18 model/target-queue.json (new — Lean Centre "
     "queue / contribution targets)",
     'model/target-queue.json', 'json'),
]
for title, p, lang in new_mods:
    P.append(f"### {title}\n")
    P.append(fence(read(ROOT / p), lang))

P.append("## 7. Proof Journey Levels 0–2 (exact JSON)\n")
P.append("Extracted verbatim from each theorem record's "
         "`levels` field (also inside §3 theorem records; "
         "repeated here as Gemini listed them separately).\n")
for _i, tid in enumerate(['MN-THM-000005', 'MN-THM-000002', 'MN-THM-000014',
            'MN-THM-000015', 'MN-THM-000016'], 1):
    t = next(x for x in model['theorems'] if x['id'] == tid)
    P.append(f"### 7.{_i} {tid} — {t['title']}\n")
    P.append(fence(jdump({'id': tid, 'levels': t['levels']}),
                   'json'))

P.append("## 8. Fresh suite outputs + break-proofs\n")
P.append("All outputs captured fresh for this pack "
         "(6 Dec 2026, after the Cycle 20b rebuild). "
         "run_all_checks.txt is summarised by its step "
         "verdicts; steps 1–3 outputs follow in full.\n")
P.append("### 8.1 run_all_checks.py step verdicts "
         "(verbatim)\n")
ra = read(ROOT / 'cycle20-work/pack-outputs20/'
          'run_all_checks.txt')
verdicts = [ln for ln in ra.splitlines()
            if ln.startswith(('[PASS]', '[FAIL]',
                               'PRE-FLIGHT', 'RESULT:'))]
P.append(fence('\n'.join(verdicts)))
for title, fn, lang in [
        ("8.2 model/test_model.py output (full)",
         'test_model.txt', ''),
        ("8.3 lean-test/test_verify_pipeline.py output (full)",
         'pipeline_unit.txt', ''),
        ("8.4 model/test_prototype.py output (full)",
         'test_prototype.txt', ''),
        ("8.5 Node: cycle20-work/test_query_engine.js output",
         'node_query_engine.txt', ''),
        ("8.6 Node: cycle20-work/test_widgets.js output",
         'node_widgets.txt', ''),
        ("8.7 Node: cycle20-work/ws-d/test_graph_v2.js output",
         'node_graph_v2.txt', '')]:
    P.append(f"### {title}\n")
    P.append(fence(read(ROOT / 'cycle20-work/pack-outputs20'
                        / fn), lang))
P.append("### 8.8 cycle20-work/break_proofs20.py (full)\n")
P.append(fence(read(ROOT / 'cycle20-work/break_proofs20.py'),
               'python'))
P.append("### 8.9 break_proofs20.py output (verbatim "
         "verdict lines)\n")
b20 = read(ROOT / 'cycle20-work/pack-outputs20/break20.txt')
P.append(fence('\n'.join(
    ln for ln in b20.splitlines()
    if ln.startswith(('PASS ', 'FAIL ')) or 'break-proofs'
    in ln)))
P.append("### 8.10 cycle20-work/break_proofs20b.py (full)\n")
P.append(fence(read(ROOT / 'cycle20-work/break_proofs20b.py'),
               'python'))
P.append("### 8.11 break_proofs20b.py output (verbatim "
         "verdict lines)\n")
b20b = read(ROOT / 'cycle20-work/pack-outputs20/break20b.txt')
P.append(fence('\n'.join(
    ln for ln in b20b.splitlines()
    if ln.startswith(('PASS ', 'FAIL ')) or 'break-proofs'
    in ln)))
P.append("### 8.12 cycle20-work/stage20b.py (full — Q1 "
         "staging)\n")
P.append(fence(read(ROOT / 'cycle20-work/stage20b.py'),
               'python'))

P.append("\n--- END OF PACK ---\n")
text = '\n'.join(P)
OUT.write_text(text, encoding='utf-8')
print(f"pack written: {OUT} {len(text.encode())} bytes, "
      f"SHA-256 {hashlib.sha256(text.encode()).hexdigest()}")
print("tail ok:", text.rstrip().endswith('--- END OF PACK ---'))
