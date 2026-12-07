import json, re, sys, html as htmlmod
sys.path.insert(0, 'model')
import learn_guide as lg

m=json.load(open('model/mathnet-model-v1.json'))
th={t['id']:t for t in m['theorems']}
# learner-visible text per theorem: primary fields + ancestry descs + comp checks + lean sources
def th_text(tid):
    t=th[tid]; parts=[]
    def add(v):
        if isinstance(v,str): parts.append(htmlmod.unescape(re.sub(r'<[^>]+>',' ',v)))
        elif isinstance(v,list):
            for x in v: add(x)
        elif isinstance(v,dict):
            for x in v.values(): add(x)
    add(t)
    for p in m['proofs']:
        if p['theorem_id']==tid: add(p)
    for f in m['formal_proofs']:
        pr=[p for p in m['proofs'] if p['id']==f['proof_id']][0]
        if pr['theorem_id']==tid: add(f)
    for gp in m['guided_paths']:
        for s in gp.get('steps') or []:
            if s.get('node')==tid: add(s.get('note'))
    return "\n".join(parts)

fails=[]
for g in lg.GLOSSARY:
    ex=g['example']
    if ex['occurrence']=='model':
        txt=th_text(ex['theorem_id'])
        # normalise whitespace for line-wrapped lean sources
        norm=lambda s: re.sub(r'\s+',' ',s)
        if norm(ex['text']) not in norm(txt):
            fails.append((g['symbol'], ex['theorem_id'], ex['text']))
print(f"glossary entries: {len(lg.GLOSSARY)}")
print(f"model-example FAILURES: {len(fails)}")
for f in fails: print(" FAIL", f)

# theorem ids referenced anywhere in module data resolve
ids=set()
def collect(o):
    if isinstance(o,dict):
        for k,v in o.items():
            if k=='theorem_id' and v: ids.add(v)
            else: collect(v)
    elif isinstance(o,list):
        for x in o: collect(x)
    elif isinstance(o,str):
        ids.update(re.findall(r'MN-THM-\d{6}', o))
collect(lg.GLOSSARY); collect(lg.STRUCTURAL_TERMS); collect(lg.ANATOMY)
collect(lg.TECHNIQUES); collect(lg.WALKTHROUGH); collect(lg.MISTAKES); collect(lg.EXERCISES)
collect(lg.PART1_GRAPH); collect(lg.JOURNEY_GUIDE); collect(lg.ASK_GUIDE)
print("referenced theorem ids:", len(ids), "unresolved:", sorted(ids-set(th.keys())))

# render smoke
out=lg.render_learn_html(stats={"theorem_count":26,"l4_absent":26,"lab_count":39,"established_count":26})
print("render bytes:", len(out.encode()))
for needle in ["Reveal answer","data-learn-goto","human checked","Pin proof tree","Filter.Tendsto","IsMaxOn"]:
    print(f" contains {needle!r}:", needle in out)
print(" 'human checked' occurrences:", out.count("human checked"))
# truth bar: affirmative human checked? show contexts
for mm in re.finditer(r'human checked', out):
    print("  ctx:", out[max(0,mm.start()-90):mm.start()+40].replace('\n',' '))
for bad in ["NQE","8.7","Jensen","billions of examples","$"]:
    print(f" token {bad!r} in render:", bad in out, "| in module src:", bad in open('model/learn_guide.py').read())
# hardcoded counts in prose data? search 26/31/39 outside stats handling
src=open('model/learn_guide.py').read()
for n in [" 26"," 31"," 39"]:
    print(f" hardcode probe {n!r}:", src.count(n))
# coverage: primary-scope symbols vs keys+allowlist
import unicodedata
from collections import Counter
def _flatten_strings(obj, out):
    if isinstance(obj, str):
        out.append(obj)
    elif isinstance(obj, list):
        for item in obj:
            _flatten_strings(item, out)
    elif isinstance(obj, dict):
        for val in obj.values():
            _flatten_strings(val, out)


texts = []
for t in m["theorems"]:
    for f in ("informal_statement", "formal_statement", "plain"):
        _flatten_strings(t.get(f), texts)
    _flatten_strings(t.get("definitions"), texts)
    for v in (t.get("levels") or {}).values():
        _flatten_strings(v, texts)
for p in m["proofs"]:
    _flatten_strings(p.get("proof"), texts)
    _flatten_strings(p.get("mistakes"), texts)
for gp in m["guided_paths"]:
    _flatten_strings(gp.get("lede"), texts)
    _flatten_strings(gp.get("closing"), texts)
    for s in gp.get("steps") or []:
        _flatten_strings(s.get("note"), texts)
for c in m["concepts"]:
    _flatten_strings(c.get("definition"), texts)
clean = [htmlmod.unescape(re.sub(r"<[^>]+>", " ", t)) for t in texts]
counter=Counter(ch for t in clean for ch in t if ord(ch)>127)
keys=lg.glossary_keys()
print("\ncoverage (primary scope): distinct non-ASCII:", len(counter))
uncovered=[]
for ch,cnt in counter.most_common():
    if ch in keys: status="KEY"
    elif ch in lg.COVERAGE_ALLOWLIST: status="ALLOWLIST"
    else: status="UNCOVERED"; uncovered.append(ch)
    print(f" {ch!r} U+{ord(ch):04X} x{cnt} {status}")
print("UNCOVERED:", uncovered)
# lean-only
lc=Counter(ch for f in m['formal_proofs'] for ch in (f.get('lean_source') or '') if ord(ch)>127)
print("lean-source symbols uncovered:", [ch for ch in lc if ch not in keys and ch not in lg.COVERAGE_ALLOWLIST])
# exercises numeric re-check
assert 6*7+5==47 and 6*6+11==47
def is_prime(n):
    if n<2: return False
    i=2
    while i*i<=n:
        if n%i==0: return False
        i+=1 if i==2 else 2
    return True
assert all(is_prime(n*n+n+41) for n in range(40))
assert 40*40+40+41==41*41==1681
assert not is_prime(9) and all(is_prime(n) for n in (3,5,7))
print("exercise arithmetic: OK")
