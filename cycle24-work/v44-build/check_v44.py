#!/usr/bin/env python3
import json, re, sys, pathlib
ROOT=pathlib.Path(__file__).resolve().parents[2]; M=ROOT/'model'
def load(p): return json.load(open(p))
def checks(shell=None, lab=None, brief=None, facts=None, model=None):
    f=[]
    shell=shell if shell is not None else (M/'generated-prototype-v44.html').read_text(errors='ignore') if (M/'generated-prototype-v44.html').exists() else (M/'generated-prototype-v44.html.tmp').read_text(errors='ignore')
    lab=lab or load(M/'research-preprints.json')['items']
    brief=brief or load(M/'ai-breakthroughs.json')
    facts=facts or load(M/'ai-facts.json')
    model=model or load(M/'mathnet-model-v1.json')
    if len(lab)!=105: f.append(f'lab {len(lab)}')
    if lab[-1].get('id')!='RL-105': f.append('lab last')
    if any(x.get('verification',{}).get('human_refereed') for x in lab[-11:]): f.append('lab refereed claim')
    if len(brief)!=26 or brief[-1].get('id')!='AI-026': f.append(f'brief {len(brief)}')
    if len(facts)!=135 or facts[-1].get('id')!='FACT-135': f.append(f'facts {len(facts)}')
    dates=[x.get('sort_date','') for x in facts]
    if dates!=sorted(dates): f.append('facts chronology')
    if 'PHYS-BRIDGE-001' not in shell and 'PHYS-BRIDGE-001' not in (M/'assets/island-ai-v44.json').read_text(): f.append('physics shelf')
    if 'Rigor Scales With the Audience' not in (M/'assets/island-ai-v44.json').read_text() and 'Rigor Scales With the Audience' not in shell: f.append('physics title')
    s=json.dumps(model)
    _badges=[]
    def _walk(o):
        if isinstance(o,dict):
            for k,v in o.items():
                if k=='badgeLabels' and isinstance(v,list): _badges.extend(v)
                else: _walk(v)
        elif isinstance(o,list):
            for x in o: _walk(x)
    _walk(model)
    if _badges.count('Multiple proof routes')!=31: f.append(f"badge31 {_badges.count('Multiple proof routes')}")
    if _badges.count('Independent machine replay (L4)')!=4: f.append(f"badge4 {_badges.count('Independent machine replay (L4)')}")
    if 'Independent proof route' in s: f.append('old badge')
    for _sup in ('Second proof route recorded','Independently re-checked (machine - L4)'):
        if _sup in s or _sup in shell: f.append(f'superseded badge {_sup}')
    if shell.count('Multiple proof routes')!=31: f.append(f"shell badge31 {shell.count('Multiple proof routes')}")
    if shell.count('Independent machine replay (L4)')!=4: f.append(f"shell badge4 {shell.count('Independent machine replay (L4)')}")
    if re.search(r'\bNQE\b|Theorem\s+8\.7\b', shell): f.append('quarantine shell')
    if not re.search(r'v44-[a-f0-9]{12}', shell): f.append('marker')
    return f
if __name__=='__main__':
    if '--sabotage' in sys.argv:
        import copy
        base=dict(lab=load(M/'research-preprints.json')['items'],brief=load(M/'ai-breakthroughs.json'),facts=load(M/'ai-facts.json'),model=load(M/'mathnet-model-v1.json'))
        shell=(M/'generated-prototype-v44.html').read_text(errors='ignore') if (M/'generated-prototype-v44.html').exists() else (M/'generated-prototype-v44.html.tmp').read_text(errors='ignore')
        cases=[]
        def mut(name,fn):
            kw=copy.deepcopy(base); sh=shell; r=fn(kw,sh); sh=r if isinstance(r,str) else sh; cases.append((name, bool(checks(shell=sh,**kw))))
        mut('lab-drop',lambda kw,sh: kw['lab'].pop())
        mut('brief-drop',lambda kw,sh: kw['brief'].pop())
        mut('facts-drop',lambda kw,sh: kw['facts'].pop())
        mut('facts-order',lambda kw,sh: kw['facts'].reverse())
        mut('badge-old',lambda kw,sh: kw['model'].__setitem__('x','Independent proof route'))
        mut('quarantine',lambda kw,sh: sh+' NQE')
        mut('marker',lambda kw,sh: re.sub(r'v44-[a-f0-9]{12}','v44-000',sh))
        mut('badge-count',lambda kw,sh: kw['model'].__setitem__('x',{'badgeLabels':['Multiple proof routes']}))
        mut('badge-superseded-31',lambda kw,sh: kw['model'].__setitem__('x','Second proof route recorded'))
        mut('badge-superseded-4',lambda kw,sh: sh+' Independently re-checked (machine - L4)')
        ok=sum(v for _,v in cases); print(f'SABOTAGE {ok}/{len(cases)}',cases); sys.exit(0 if ok==len(cases) else 1)
    f=checks(); print('V44 GATE', 'PASS' if not f else 'FAIL '+str(f)); sys.exit(1 if f else 0)
