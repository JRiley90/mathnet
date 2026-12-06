#!/usr/bin/env python3
"""Cycle 20 break-proofs: every new guard must FAIL on a mutated
input, and the Established gate must refuse a doctored build.
Scratch files only — shipped files are never touched."""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path('/home/hatch/workspace/commercial/mathnet')
HTML = (ROOT / 'model/generated-prototype-v20.html').read_text(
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
          'expected FAIL not found' if f'FAIL {expect_fail}' not in out
          else 'guard fired')


mutate('"strength": 75', '"strength": 74',
       'R19 break: strength drift', 'R19')
mutate('"gate": "ESTABLISHED"', '"gate": "NOT_ESTABLISHED"',
       'R20 break: NOT_ESTABLISHED rendered', 'R20')
mutate('"depth": 4, "gate": "ESTABLISHED", "mnId": "MN-THM-000002"',
       '"depth": 2, "gate": "ESTABLISHED", "mnId": "MN-THM-000002"',
       'R21 break: NODES depth drift', 'R21')
mutate('Irrational.lean#L139', 'Irrational.lean#L140',
       'R22 break: permalink line drift', 'R22', count=0)
mutate('only from verified model records.',
       'only from verified records.',
       'R23 break: refusal text drift', 'R23')
mutate('--ink:#111827', '--ink:#9AA3B2',
       'R24 break: light ink contrast', 'R24')
mutate('"fonts": {"title": 16.0', '"fonts": {"title": 8.0',
       'R13 break: desktop title size', 'R13')
mutate('"fonts": {"title": 18.0', '"fonts": {"title": 10.0',
       'R16 break: narrow title size', 'R16')

# --- Gate refusal + UNDER_CHALLENGE renderability (scratch builds) ---
src = (ROOT / 'model/build_prototype.py').read_text(encoding='utf-8')
cut = src.index('# ---- 13. Generated-HTML test suite')
base_src = src[:cut]
model = json.loads((ROOT / 'model/mathnet-model-v1.json')
                   .read_text(encoding='utf-8'))


def scratch_build(mutated_model):
    with tempfile.TemporaryDirectory() as td:
        mp = Path(td) / 'model.json'
        mp.write_text(json.dumps(mutated_model), encoding='utf-8')
        s = base_src.replace(
            'MODEL = str(_HERE / "mathnet-model-v1.json")',
            f'MODEL = {str(mp)!r}')
        s = s.replace(
            'open(_HERE / (OUT + ".tmp"), "w").write(html)',
            f'open({str(Path(td) / "out.html")!r}, "w").write(html)')
        g = {'__file__': str(ROOT / 'model/build_prototype.py'),
             '__name__': '__main__'}
        try:
            exec(compile(s, 'build_prototype.py', 'exec'), g)
        except AssertionError as e:
            return None, str(e)
        out = Path(td) / 'out.html'
        return (out.read_text(encoding='utf-8')
                if out.exists() else ''), ''


import copy
m1 = copy.deepcopy(model)
for p in m1['proofs']:
    if (p['theorem_id'] == 'MN-THM-000001'
            and p['route_class'] == 'main'):
        p['evidence']['formal_lean_verification']['value'] = 'absent'
html1, err1 = scratch_build(m1)
check('Gate refusal: L3 absent build refused',
      html1 is None and 'ESTABLISHED GATE REFUSAL' in err1,
      err1[:120])

m2 = copy.deepcopy(model)
for t in m2['theorems']:
    if t['id'] == 'MN-THM-000013':
        t['challenge_log'] = {
            'log_status': 'open',
            'independent_human_reviews': 0,
            'open_critical_challenges': 1,
            'entries': [{'kind': 'challenge', 'status': 'open',
                         'note': 'break-proof fixture'}]}
html2, err2 = scratch_build(m2)
check('UNDER_CHALLENGE renders amber (build succeeds)',
      bool(html2) and '"Under challenge"' in html2
      and '<b>1</b> Under Challenge' in html2
      and '<b>15</b> Established Proven Results' in html2,
      err2[:120])

fails = [n for n, ok in results if not ok]
print(f'\\n{len(results) - len(fails)}/{len(results)} break-proofs pass')
sys.exit(1 if fails else 0)
