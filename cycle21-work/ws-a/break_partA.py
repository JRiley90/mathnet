#!/usr/bin/env python3
"""Cycle 21 Part A break-proofs: every new/changed guard must
FAIL on a mutated input naming the problem, and PASS pristine.

Guards covered: R25 (focus visibility, live search, refit,
MN-id deep links, evidence stacking, redraw resilience,
Levels 0-4 copy, selection->hash), R24 extension (badge/chip
contrast both themes), R23 extension (dependency catalogue),
plus the two Part A Node suites (mutated engine/graph copies
must fail their suites).

Scratch files only — shipped files are never touched. Note:
the real tree currently carries a stale comp-check SHA (a
parallel workstream edited run_comp_checks.py at 19:08 without
re-running it), so R19 fails environmentally in the real tree;
pristine assertions here therefore target R23/R24/R25 PASS
lines specifically. The scratch build (baseline comp state)
passes the full suite including R19.
"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path('/home/hatch/workspace/commercial/mathnet')
HTML = (ROOT / 'model/generated-prototype-v21.html').read_text(
    encoding='utf-8')
results = []


def check(name, ok, detail=''):
    results.append((name, ok))
    print(('PASS ' if ok else 'FAIL ') + name
          + (f' — {detail}' if detail else ''))


def run_suite(html_text):
    with tempfile.NamedTemporaryFile(
            'w', suffix='.html', delete=False,
            encoding='utf-8') as tf:
        tf.write(html_text)
        path = tf.name
    r = subprocess.run(
        [sys.executable, 'model/test_prototype.py', path],
        capture_output=True, text=True, cwd=str(ROOT))
    Path(path).unlink(missing_ok=True)
    return r.stdout + r.stderr


def mutate(old, new, label, expect_fail, count=1):
    assert old in HTML, f'mutation anchor missing: {label}'
    out = run_suite(HTML.replace(old, new, count)
                    if count > 0 else HTML.replace(old, new))
    check(label, f'FAIL {expect_fail}' in out,
          'expected FAIL not found'
          if f'FAIL {expect_fail}' not in out else 'guard fired')


# --- pristine: new guards PASS on the shipped provisional ---
out = run_suite(HTML)
for guard in ('R23', 'R24', 'R25'):
    check(f'pristine {guard} PASS', f'PASS {guard}' in out)

# --- R25 breaks ---
mutate('.graph-mirror-btn:focus-visible',
       '.graph-mirror-btn:focus-never',
       'R25 break: focus-visible CSS removed', 'R25')
mutate("_searchEl.addEventListener('input'",
       "_searchEl.addEventListener('inpuX'",
       'R25 break: live search listener removed', 'R25')
mutate('refitToVisible();', 'void 0;',
       'R25 break: auto-refit call removed', 'R25')
mutate('proofs[i].mnId.toLowerCase() === r',
       'proofs[i].mnId === r',
       'R25 break: MN-id resolution case-sensitive', 'R25')
mutate('.insp-body table.evidence tr{',
       '.insp-body table.evidence trX{',
       'R25 break: inspector evidence stacking removed', 'R25')
mutate('ResizeObserver', 'Resize0bserver',
       'R25 break: ResizeObserver redraw removed', 'R25',
       count=0)
mutate('Proof Journey · Levels 0–4',
       'Proof Journey · Levels 1–4',
       'R25 break: stale Levels 1-4 nav copy', 'R25')
mutate('{ n:4, name:', '{ n:5, name:',
       'R25 break: maturity ladder level drift', 'R25')
mutate("if (p && typeof setHash === 'function') "
       "setHash('#proof=' + id);",
       "if (p && typeof setHash === 'function') void 0;",
       'R25 break: selection->hash wiring removed', 'R25')

# --- R24 extension break: revert the HUMAN-DISCOVERED fix ---
mutate('[data-theme="light"] .badge.human{color:#334155',
       '[data-theme="light"] .badge.human{color:#cfe0e4',
       'R24 break: HUMAN-DISCOVERED light contrast reverted',
       'R24')

# --- R23 extension break: dependency catalogue drift ---
mutate('What does <theorem> depend on?',
       'What does <theorem> depend on',
       'R23 break: dependency catalogue entry drift', 'R23',
       count=0)

# --- Node suite breaks: mutated copies must fail ---
def node_break(src_rel, old, new, test_rel, label, extra_files):
    src = (ROOT / src_rel).read_text(encoding='utf-8')
    assert old in src, f'node mutation anchor missing: {label}'
    with tempfile.TemporaryDirectory() as td:
        base = Path(td)
        (base / 'model').mkdir()
        (base / 'cycle21-work' / 'ws-a').mkdir(parents=True)
        (base / src_rel).write_text(src.replace(old, new, 1),
                                    encoding='utf-8')
        shutil.copy(ROOT / test_rel,
                    base / 'cycle21-work' / 'ws-a' /
                    Path(test_rel).name)
        for rel in extra_files:
            dst = base / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(ROOT / rel, dst)
        r = subprocess.run(
            ['node', str(base / 'cycle21-work' / 'ws-a' /
                         Path(test_rel).name)],
            capture_output=True, text=True)
        check(label, r.returncode != 0 and 'FAIL' in r.stdout,
              (r.stdout.strip().splitlines() or [''])[-1])


node_break(
    'model/query_engine.js',
    'what does (.+?) (?:depend|rely) on',
    'what does (.+?) (?:dependX|rely) on',
    'cycle21-work/ws-a/test_partA_query.js',
    'Node break: deps dispatcher pattern broken',
    ['cycle21-work/base-model-cycle20b.json'])
node_break(
    'model/query_engine.js',
    'function searchTheorems(data, raw) {',
    'function searchTheorems(data, raw) { return []; //',
    'cycle21-work/ws-a/test_partA_query.js',
    'Node break: search matcher gutted',
    ['cycle21-work/base-model-cycle20b.json'])
node_break(
    'model/graph_v2.js',
    'var k = clampNum(Math.min(stageW / bw, stageH / bh), '
    'kMinV, kMaxV);',
    'var k = Math.min(stageW / bw, stageH / bh);',
    'cycle21-work/ws-a/test_partA_graph.js',
    'Node break: refit zoom clamp removed', [])
node_break(
    'model/graph_v2.js',
    "return (w > 0 && h > 0) ? 'draw' : 'defer';",
    "return 'draw';",
    'cycle21-work/ws-a/test_partA_graph.js',
    'Node break: zero-size draw guard removed', [])

fails = [n for n, ok in results if not ok]
print(f'\n{len(results) - len(fails)} PASS, {len(fails)} FAIL')
sys.exit(1 if fails else 0)
