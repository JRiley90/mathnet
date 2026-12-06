#!/usr/bin/env python3
"""Page-data query smoke: run the shipped query engine against
the shipped page's own PROOFS/EDGES/CONCEPTS/TARGET_QUEUE."""
import json
import re
import subprocess
import tempfile
from pathlib import Path

ROOT = Path('/home/hatch/workspace/commercial/mathnet')
html = (ROOT / 'model/generated-prototype-v20.html').read_text(
    encoding='utf-8')


def extract(var):
    m = re.search(r'var ' + re.escape(var) + r' = ', html)
    i = m.end()
    depth = 0
    in_str = False
    esc = False
    j = i
    while j < len(html):
        ch = html[j]
        if in_str:
            if esc:
                esc = False
            elif ch == '\\':
                esc = True
            elif ch == '"':
                in_str = False
        else:
            if ch == '"':
                in_str = True
            elif ch in '[{':
                depth += 1
            elif ch in ']}':
                depth -= 1
                if depth == 0:
                    return json.loads(html[i:j + 1])
        j += 1
    raise SystemExit(f'extract {var} failed')


data = {'proofs': extract('PROOFS'),
        'concepts': extract('CONCEPTS'),
        'edges': extract('EDGES'),
        'targetQueue': extract('TARGET_QUEUE')}
JS = r'''
const QE = require(process.argv[2]);
const fs = require('fs');
const data = JSON.parse(fs.readFileSync(process.argv[3], 'utf8'));
let fail = 0;
function ask(q, mustCite, mustInclude) {
  const a = QE.answerQuery(data, q);
  const text = (a.title||'') + ' ' + (a.lines||[]).join(' ');
  const okCite = !mustCite || (a.citations && a.citations.length > 0
    && a.citations.every(c => c));
  const okInc = !mustInclude || text.includes(mustInclude);
  const ok = okCite && okInc && a.kind !== 'refusal'
    && !text.includes('undefined');
  console.log((ok?'PASS':'FAIL') + ' ask: ' + q + ' -> [' + a.kind
    + '] ' + (a.title||'').slice(0,50));
  if (!ok) { fail++;
    console.log('  lines: ' + (a.lines||[]).join(' | ').slice(0,300)); }
}
ask("Explain Cantor's Theorem at level 1", true, 'Cantor');
ask('Shortest path from Pythagoras to the Fundamental Theorem of Arithmetic', true, 'Path');
ask('Which theorems are most foundational?', true, '');
ask('Which theorems have the weakest evidence?', true, 'Missing: L4');
ask('Which theorems are zero-axiom?', true, 'Cantor');
ask('What are the highest-value missing theorems?', true, 'Well-Ordering');
ask('Search: induction', true, '');
const r = QE.answerQuery(data, 'What is the weather in Rotherham?');
const rok = r.kind === 'refusal'
  && r.lines.join(' ').includes('Not in the current MATHNET graph');
console.log((rok?'PASS':'FAIL') + ' refusal for unknown question');
if (!rok) fail++;
process.exit(fail ? 1 : 0);
'''
with tempfile.TemporaryDirectory() as td:
    dp = Path(td) / 'data.json'
    jp = Path(td) / 'smoke.js'
    dp.write_text(json.dumps(data), encoding='utf-8')
    jp.write_text(JS, encoding='utf-8')
    r = subprocess.run(
        ['node', str(jp),
         str((ROOT / 'model/query_engine.js').resolve()), str(dp)],
        capture_output=True, text=True)
    print(r.stdout)
    if r.stderr:
        print(r.stderr[-800:])
    print('smoke exit', r.returncode)
    raise SystemExit(r.returncode)
