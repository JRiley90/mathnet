#!/usr/bin/env python3
"""v43 polish N8-N28 gate rerun (BL-3). 23 checks + sabotage."""
import pathlib, re, sys, json
root=pathlib.Path('/home/hatch/workspace/commercial/mathnet')
shell=(root/'model/generated-prototype-v43.html').read_text(errors='ignore')
model=(root/'model/mathnet-model-v1.json').read_text(errors='ignore')
lab=(root/'model/assets/island-lab-v43.json').read_text(errors='ignore')
islands=''.join(p.read_text(errors='ignore') for p in sorted((root/'model/assets').glob('*v43*')) if p.suffix in ('.json','.txt'))
def checks(s,m,l,i):
 return [
  ('N8 old label 0', 'Independently reproduced' not in m and 'Independently reproduced' not in s),
  ('N8 new label 43 model', m.count('Independent proof route')>=43),
  ('N9 formalisation 3', m.count('AI-assisted formalisation')==3),
  ('N9 proof kept 1', m.count('"AI-assisted proof"')==1),
  ('N11 badge 0 shipped', 'HUMAN MATHEMATICAL REVIEW ONGOING' not in s and 'HUMAN MATHEMATICAL REVIEW ONGOING' not in i),
  ('N12 0 /edit lab', '/edit' not in l),
  ('N12 /view present', '/view' in l),
  ('N13 no fixed count banner', '87 Established' not in s.split('<body')[0] if '<body' in s else True),
  ('N14 aria-selected 0', 'aria-selected' not in s),
  ('N14 role=tab 0', 'role="tab"' not in s and "role='tab'" not in s),
  ('N14 aria-current present', 'aria-current' in s),
  ('N15 Esc handler', 'Escape' in s),
  ('N15 focus return', bool(re.search(r'focus\(\)',s))),
  ('N16 clipboard fallback', 'clipboard' in s.lower()),
  ('N18 matchMedia', 'matchMedia' in s),
  ('N21 ask-input', 'ask-input' in s),
  ('N22 theme-color', 'theme-color' in s),
  ('N22 title MATHNET', '<title>' in s and 'MATHNET' in s.split('</title>')[0]),
  ('N23 history pushState', 'pushState' in s),
  ('N23 popstate', 'popstate' in s),
  ('N28 aria-live polite', 'aria-live="polite"' in s or "aria-live='polite'" in s),
  ('SI Facts present, old name 0', 'SI Facts' in s and 'AI/SI Facts' not in s),
  ('More deleted', 'more-popover' not in s and 'more-btn' not in s),
 ]
res=checks(shell,model,lab,islands)
for n,ok in res: print(('PASS' if ok else 'FAIL'),n)
print(f"POLISH {sum(ok for _,ok in res)}/{len(res)}")
if '--sabotage' in sys.argv:
 muts=[shell.replace('aria-current','x'),shell+' aria-selected',shell.replace('theme-color','x'),shell.replace('pushState','x'),shell.replace('SI Facts','AI/SI Facts'),shell+' more-btn',shell.replace('Escape','x'),shell.replace('matchMedia','x')]
 caught=sum(1 for m in muts if not all(ok for _,ok in checks(m,model,lab,islands)))
 # model/lab mutations
 caught+= 0 if all(ok for _,ok in checks(shell,model+' Independently reproduced',lab,islands)) else 1
 caught+= 0 if all(ok for _,ok in checks(shell,model,lab+'/edit',islands)) else 1
 print(f"SABOTAGE {caught}/10")
sys.exit(0 if all(ok for _,ok in res) else 1)
