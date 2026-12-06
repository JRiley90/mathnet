#!/usr/bin/env python3
"""Cycle 20b break-proofs: Gemini Cycle 20 verdict Q2-Q5 guards
must FAIL on mutated inputs. Scratch files only — shipped files
are never touched.

Q2: L5 not_applicable allowlist (T16 + evidence_layers derivation)
Q3: run_comp_checks.py SHA pin in T16 (T12e style)
Q4: UNDER_CHALLENGE amber graph state (R20 NODES gate + branch)
Q5: mirrorIds visibility sync (Node assertion + R21 fragment)
"""
import copy
import hashlib
import json
import shutil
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


def run_proto(html_text):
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


def mutate_html(old, new, label, expect_fail, count=1):
    assert old in HTML, f'mutation anchor missing: {label}'
    out = run_proto(HTML.replace(old, new, count)
                    if count > 0 else HTML.replace(old, new))
    check(label, f'FAIL {expect_fail}' in out,
          'expected FAIL not found'
          if f'FAIL {expect_fail}' not in out else 'guard fired')


# ---------- temp tree for test_model breaks (Q2/Q3) ----------
def make_tree(td):
    td = Path(td)
    (td / 'model').mkdir(parents=True)
    (td / 'lean-test' / 'runs').mkdir(parents=True)
    (td / 'lean-test' / 'leantest').mkdir(parents=True)
    for f in ('mathnet-model-v1.json', 'chain-anchor.json',
              'comp-checks-run.json', 'run_comp_checks.py',
              'target-queue.json'):
        shutil.copyfile(ROOT / 'model' / f, td / 'model' / f)
    latest = json.loads((ROOT / 'lean-test/runs/latest.json')
                        .read_text(encoding='utf-8'))
    shutil.copyfile(ROOT / 'lean-test/runs/latest.json',
                    td / 'lean-test/runs/latest.json')
    run_file = latest.get('run_file') or latest.get('file')
    if run_file:
        src = ROOT / 'lean-test/runs' / Path(run_file).name
        if src.is_file():
            shutil.copyfile(src, td / 'lean-test/runs' / src.name)
    (td / 'lean-test' / 'leantest' / 'Leantest').mkdir(parents=True)
    shutil.copyfile(
        ROOT / 'lean-test/leantest/Leantest/VerifyClassics.lean',
        td / 'lean-test/leantest/Leantest/VerifyClassics.lean')
    shutil.copyfile(ROOT / 'lean-test/Test.lean',
                    td / 'lean-test/Test.lean')
    return td


def run_model_suite(td):
    r = subprocess.run(
        [sys.executable, str(ROOT / 'model/test_model.py'),
         str(Path(td) / 'model/mathnet-model-v1.json')],
        capture_output=True, text=True, cwd=str(ROOT))
    return r.stdout + r.stderr


def sha(b):
    return hashlib.sha256(b).hexdigest()


# Q2: set AM-GM (MN-THM-000015) to not_applicable consistently in
# model + comp run (note + detail present) — only the allowlist
# may fire.
with tempfile.TemporaryDirectory() as td:
    make_tree(td)
    td = Path(td)
    comp = json.loads((td / 'model/comp-checks-run.json')
                      .read_text(encoding='utf-8'))
    comp['results']['MN-THM-000015']['status'] = 'not_applicable'
    comp['results']['MN-THM-000015']['note'] = (
        'Break-proof fixture: unjustified N/A claim.')
    comp_bytes = (json.dumps(comp, indent=1, ensure_ascii=False)
                  + '\n').encode('utf-8')
    (td / 'model/comp-checks-run.json').write_bytes(comp_bytes)
    model = json.loads((td / 'model/mathnet-model-v1.json')
                       .read_text(encoding='utf-8'))
    for t in model['theorems']:
        t['computational_checks']['run_sha256'] = sha(comp_bytes)
        if t['id'] == 'MN-THM-000015':
            t['computational_checks']['status'] = 'not_applicable'
            t['computational_checks']['note'] = (
                'Break-proof fixture: unjustified N/A claim.')
    (td / 'model/mathnet-model-v1.json').write_text(
        json.dumps(model, indent=1, ensure_ascii=False) + '\n',
        encoding='utf-8')
    out = run_model_suite(td)
    check('Q2 break: unallowlisted not_applicable (T16)',
          'FAIL T16' in out and 'outside the allowlist' in out,
          'allowlist guard fired' if 'outside the allowlist' in out
          else 'expected allowlist FAIL not found')

# Q2 derivation: evidence_layers must not renormalise an
# unallowlisted N/A; Cantor stays not_applicable.
sys.path.insert(0, str(ROOT / 'model'))
import evidence_layers as el  # noqa: E402

model = json.loads((ROOT / 'model/mathnet-model-v1.json')
                   .read_text(encoding='utf-8'))
comp_run = json.loads((ROOT / 'model/comp-checks-run.json')
                      .read_text(encoding='utf-8'))
amgm = next(t for t in model['theorems']
            if t['id'] == 'MN-THM-000015')
fake = copy.deepcopy(comp_run)
fake['results']['MN-THM-000015'] = {
    'status': 'not_applicable', 'note': 'fixture note',
    'summary': '', 'detail': ''}
layers = el.derive_layers(model, amgm, fake)
check('Q2 break: derivation treats unallowlisted N/A as absent',
      layers['L5']['status'] == 'absent'
      and el.evidence_strength(layers) == 65,
      f"L5={layers['L5']['status']} "
      f"strength={el.evidence_strength(layers)}")
cantor = next(t for t in model['theorems']
              if t['id'] == 'MN-THM-000013')
layers_c = el.derive_layers(model, cantor, comp_run)
check('Q2 control: Cantor N/A honoured + renormalised',
      layers_c['L5']['status'] == 'not_applicable'
      and el.evidence_strength(layers_c) == 72,
      f"L5={layers_c['L5']['status']} "
      f"strength={el.evidence_strength(layers_c)}")

# Q3: tamper the comp script and update every cross-reference
# consistently — only the hardcoded T16 pin may fire.
with tempfile.TemporaryDirectory() as td:
    make_tree(td)
    td = Path(td)
    script = (td / 'model/run_comp_checks.py').read_bytes() \
        + b'\n# break-proof tamper\n'
    (td / 'model/run_comp_checks.py').write_bytes(script)
    comp = json.loads((td / 'model/comp-checks-run.json')
                      .read_text(encoding='utf-8'))
    comp['script_sha256'] = sha(script)
    comp_bytes = (json.dumps(comp, indent=1, ensure_ascii=False)
                  + '\n').encode('utf-8')
    (td / 'model/comp-checks-run.json').write_bytes(comp_bytes)
    model = json.loads((td / 'model/mathnet-model-v1.json')
                       .read_text(encoding='utf-8'))
    for t in model['theorems']:
        t['computational_checks']['script_sha256'] = sha(script)
        t['computational_checks']['run_sha256'] = sha(comp_bytes)
    (td / 'model/mathnet-model-v1.json').write_text(
        json.dumps(model, indent=1, ensure_ascii=False) + '\n',
        encoding='utf-8')
    out = run_model_suite(td)
    check('Q3 break: tampered comp script vs T16 pin',
          'FAIL T16' in out and 'SHA != T16 pin' in out,
          'pin guard fired' if 'SHA != T16 pin' in out
          else 'expected pin FAIL not found')

# Q4a: NODES gate drift vs proof gate.
mutate_html('"gate": "ESTABLISHED", "mnId": "MN-THM-000015"',
            '"gate": "UNDER_CHALLENGE", "mnId": "MN-THM-000015"',
            'Q4 break: NODES gate drift (R20)', 'R20')
# Q4b: amber branch removed from emitted draw code.
mutate_html("gate === 'UNDER_CHALLENGE'", "gate === 'NEVER'",
            'Q4 break: amber branch removed (R20)', 'R20')

# Q4c: scratch UNDER_CHALLENGE build — bar excludes it, NODES
# carries the gate, badge present (extends break_proofs20).
src = (ROOT / 'model/build_prototype.py').read_text(
    encoding='utf-8')
cut = src.index('# ---- 13. Generated-HTML test suite')
base_src = src[:cut]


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
check('Q4 scratch: UNDER_CHALLENGE excluded + amber-gated',
      bool(html2)
      and '<b>15</b> Established Proven Results' in html2
      and '<b>1</b> Under Challenge' in html2
      and '"gate": "UNDER_CHALLENGE", "mnId": "MN-THM-000013"'
      in html2
      and "gate === 'UNDER_CHALLENGE'" in html2,
      err2[:120])

# Q5a: Node mirrorIds assertion bites on a broken copy.
with tempfile.TemporaryDirectory() as td:
    td = Path(td)
    broken = (ROOT / 'model/graph_v2.js').read_text(
        encoding='utf-8').replace(
        "return !visSet || !!visSet[id];", "return true;")
    assert broken != (ROOT / 'model/graph_v2.js').read_text(
        encoding='utf-8')
    (td / 'graph_v2_broken.js').write_text(broken,
                                           encoding='utf-8')
    js = (
        "const G=require(process.argv[2]);"
        "const pos={a:{},b:{},c:{},d:{}};"
        "const vis={a:true,c:true};"
        "const got=G.mirrorIds(pos,vis);"
        "const exp=['a','c'];"
        "if(JSON.stringify(got)!==JSON.stringify(exp)){"
        "console.error('MISMATCH '+JSON.stringify(got));"
        "process.exit(1);}"
        "console.log('OK');")
    (td / 't.js').write_text(js, encoding='utf-8')
    r_good = subprocess.run(
        ['node', str(td / 't.js'),
         str(ROOT / 'model/graph_v2.js')],
        capture_output=True, text=True)
    r_bad = subprocess.run(
        ['node', str(td / 't.js'),
         str(td / 'graph_v2_broken.js')],
        capture_output=True, text=True)
    check('Q5 break: mirrorIds Node assertion bites',
          r_good.returncode == 0 and r_bad.returncode != 0,
          f"good={r_good.returncode} broken={r_bad.returncode}")

# Q5b: mirrorIds fragment removed from shipped HTML.
mutate_html('mirrorIds', 'mirrorIdx',
            'Q5 break: mirrorIds fragment absent (R21)', 'R21',
            count=0)

fails = [n for n, ok in results if not ok]
print(f'\n{len(results) - len(fails)}/{len(results)} '
      'break-proofs pass')
sys.exit(1 if fails else 0)
