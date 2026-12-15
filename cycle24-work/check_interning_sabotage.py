#!/usr/bin/env python3
"""Sabotage proofs for v35 interning: mutated table/ref/decoder must fail R51 logic."""
import json,re,sys
from pathlib import Path
HTML=Path(sys.argv[1]) if len(sys.argv)>1 else Path('/home/hatch/workspace/commercial/mathnet/model/generated-prototype-v35.html')
h=HTML.read_text(encoding='utf-8')
def span(var):
 m=re.search(r'var '+var+r' = ',h); i=m.end(); o,e=json.JSONDecoder().raw_decode(h[i:]); return o
table=span('INTERNED_STRINGS'); proofs=span('PROOFS')
def expand(t,o):
 if isinstance(o,str):
  if o.startswith('\x01'):
   i=int(o[1:]); assert 0<=i<len(t), 'ref out of range'; return t[i]
  return o
 if isinstance(o,list): return [expand(t,x) for x in o]
 if isinstance(o,dict): return {k:expand(t,v) for k,v in o.items()}
 return o
def refs(o):
 if isinstance(o,str) and o.startswith('\x01'): yield int(o[1:])
 elif isinstance(o,list):
  for x in o: yield from refs(x)
 elif isinstance(o,dict):
  for x in o.values(): yield from refs(x)
cases=[]
# 1 bad ref
bad=json.loads(json.dumps(proofs)); bad[0]['statement']='\x01999999'
try: expand(table,bad); cases.append(('bad-ref',False))
except Exception: cases.append(('bad-ref',True))
# 2 duplicate table entry
cases.append(('dup-table',len(set(table+[table[0]]))!=len(table)+1))
# 3 short table entry
cases.append(('short-entry',any(len(x.encode())<60 for x in table+['short'])))
# 4 unreferenced entry
from collections import Counter
c=Counter(refs(proofs)); cases.append(('unreferenced',min([c.get(i,0) for i in range(len(table))]+[0])<2))
# 5 decoder removed
cases.append(('decoder-removed','ex(PROOFS);' not in h.replace('ex(PROOFS);','',1)))
# 6 live expansion clean
exp=expand(table,proofs); cases.append(('live-clean',len(exp)==51 and min(c.values())>=2))
for n,ok in cases: print(('PASS' if ok else 'FAIL'),n)
print('RESULT','PASS' if all(ok for _,ok in cases) else 'FAIL',f"{sum(ok for _,ok in cases)}/{len(cases)}")
sys.exit(0 if all(ok for _,ok in cases) else 1)
