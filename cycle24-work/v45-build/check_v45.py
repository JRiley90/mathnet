#!/usr/bin/env python3
"""Itemised fail-closed v45 sealed gates (Gemini 7 fixes + Gemini 5 hue/plate/lab/graph)."""
import json,re,sys,pathlib,copy
ROOT=pathlib.Path(__file__).resolve().parents[2];M=ROOT/'model'
def load(p):return json.load(open(p))
def shell_text():
 for n in ('generated-prototype-v45.html','generated-prototype-v45.html.tmp'):
  if (M/n).exists():return (M/n).read_text(errors='ignore')
 return ''
def island(name):
 p=M/'assets'/name
 try:
  v=json.loads(p.read_text());return v if isinstance(v,str) else json.dumps(v)
 except Exception:return ''
ISLANDS=('island-ai-v45.json','island-contribute-v45.json','island-journey-v45.json','island-lab-v45.json','island-lean-v45.json','island-learn-v45.json')
def island_texts():return {n:((M/'assets'/n).read_text(errors='ignore') if (M/'assets'/n).exists() else '') for n in ISLANDS}
def checks(shell=None,lab=None,brief=None,facts=None,model=None,detail=None,ai_island=None,manifest=None,islands=None):
 f=[];shell=shell_text() if shell is None else shell
 lab=lab or load(M/'research-preprints.json')['items'];brief=brief or load(M/'ai-breakthroughs.json');facts=facts or load(M/'ai-facts.json');model=model or load(M/'mathnet-model-v1.json')
 ai_island=island('island-ai-v45.json') if ai_island is None else ai_island
 def req(name,cond):
  print(('PASS ' if cond else 'FAIL ')+name)
  if not cond:f.append(name)
 req('counts established=99',len(model['theorems'])==99)
 req('counts lab=123 RL-123',len(lab)==123 and lab[-1].get('id')=='RL-123')
 req('lab last18 not human-refereed',not any(x.get('verification',{}).get('human_refereed') for x in lab[-18:]))
 req('counts briefings=26',len(brief)==26)
 req('counts facts=135 chronological',len(facts)==135 and [x.get('sort_date','') for x in facts]==sorted(x.get('sort_date','') for x in facts))
 markers=re.findall(r'v45-[a-f0-9]{12}',shell)
 req('marker single x2, superseded barred',len(markers)==2 and len(set(markers))==1 and markers[0] not in {'v45-04da8b22fa02','v45-40dcfbf80c43','v45-befbda02ff0e','v45-f30bb73af610','v45-7ef8bd8d0bc3','v45-07ad49c3cb3b','v45-da328596a536'})
 req('shell slim cap <1,000,000',len(shell.encode())<1000000)
 req('detail asset ref','established-detail-v45.json' in shell)
 if detail is None and (M/'assets/established-detail-v45.json').exists():detail=load(M/'assets/established-detail-v45.json')
 req('detail count=99',bool(detail) and detail.get('count')==99 and len(detail.get('detail',{}))==99)
 req('quarantine NQE/8.7 absent',not re.search(r'\bNQE\b|Theorem\s+8\.7\b',shell))
 req('pi sign not reversed','355/113 < π' not in json.dumps(model,ensure_ascii=False))
 req('fix1 no theme-toggle element','id="theme-toggle"' not in shell)
 req('fix1 permanent light init','setAttribute("data-theme","light")' in shell)
 css=' '.join(re.findall(r'<style[^>]*>(.*?)</style>',shell,re.S|re.I))
 seal_rules=[r.rsplit('{',1)[0] for r in css.split('}') if 'var(--seal' in r]
 allowed=('.card','mono-mast','mono-ledger','mono-cat','mono-id','mono-stmtbox',':root','data-theme')
 bad=[s.strip()[-120:] for s in seal_rules if not any(a in s for a in allowed) or any(x in s for x in ('lab','phys','fact','ai-card','mathlib','term','pre'))]
 print('seal rules:',len(seal_rules),'bad:',bad)
 req('fix2 seal exclusivity selectors',not bad and len(seal_rules)>=5)
 plate_rules=[r.rsplit('{',1)[0] for r in css.split('}') if re.search(r'background:\s*var\(--(?:plate|stage-bg|graph-stage-bg|code-bg)\)',r)]
 badp=[s.strip()[-120:] for s in plate_rules if not any(a in s for a in ('graph','stage','term','pre','code','obs-canvas','plate'))]
 print('plate rules:',len(plate_rules),'bad:',badp)
 req('fix2 plate bounding selectors',not badp and len(plate_rules)>=3)
 def sel_list(rs):return [' '.join(re.sub(r'/\*.*?\*/','',x,flags=re.S).split()) for x in rs]
 print('seal selector list (%d):'%len(seal_rules));[print('  seal[%d] %s'%(i,x)) for i,x in enumerate(sel_list(seal_rules),1)]
 req('sealed10 seal selector list exact 9',len(seal_rules)==9)
 print('plate selector list (%d):'%len(plate_rules));[print('  plate[%d] %s'%(i,x)) for i,x in enumerate(sel_list(plate_rules),1)]
 req('sealed10 plate selector list exact 18',len(plate_rules)==18)
 req('fix2 plate tokens 101216/181C22/9BA3B0/F87171',all(x in shell for x in ('#101216','#181C22','#9BA3B0','#F87171')))
 req('fix2 lab dashed border+stripe','border:1px dashed var(--amber)' in css and 'border-left:3px dashed var(--amber)' in css)
 req('fix2 lab emblem/banner text','UNREFEREED LAB' in css and 'Research Lab (Unrefereed)' in shell)
 req('fix2 lab no seal selector',not any('lab' in s for s in seal_rules))
 req('fix2 no merged headline 222 theorems',not re.search(r'\b222\s+(theorems|results|proofs)\b',shell,re.I))
 req('fix2 separate counts present',all(x in shell for x in ('99','123','135')))
 # --- Gemini 5: exact hues, plate chrome/modal, lab segregation, mobile graph ---
 # Non-print shell: @media print token overrides (paper-white) never count
 # toward screen hues, and pure black is barred outside print only.
 def strip_print(text):
  out='';i=0
  while True:
   m=re.search(r'@media[^{]*\bprint\b[^{]*\{',text[i:],re.I)
   if not m:out+=text[i:];break
   out+=text[i:i+m.start()];j=i+m.end();depth=1
   while j<len(text) and depth:
    depth+= (text[j]=='{')-(text[j]=='}');j+=1
   i=j
  return out
 shell_np=strip_print(shell)
 def token_vals(name):
  return [v.upper() for v in re.findall(re.escape(name)+r'["\']?\s*:\s*["\']?(#[0-9a-fA-F]{3,8})\b',shell_np)]
 def token_last(name,hexv):
  v=token_vals(name);return bool(v) and v[-1]==hexv
 def token_all(name,hexv):
  v=token_vals(name);return bool(v) and all(x==hexv for x in v)
 def js_vals(key):
  return [v.upper() for v in re.findall(r'\b'+key+r'\s*:\s*["\'](#[0-9a-fA-F]{3,8})["\']',shell_np)]
 def js_all(key,hexv):
  v=js_vals(key);return all(x==hexv for x in v)
 # Seal/plate tokens: every non-print declaration exact. Legacy-mapped shell
 # tokens (--cyan/--amber/...): effective value = last non-print declaration.
 req('gem5 hue seal #B52A1C exact',token_all('--seal','#B52A1C'))
 req('gem5 hue verified shell #0E5B6B exact',all(token_last(t,'#0E5B6B') for t in ('--teal','--cyan','--phosphor','--green','--accent')))
 req('gem5 hue verified plate #4CC9D6 exact',token_all('--plate-cyan','#4CC9D6') and js_all('cyan','#4CC9D6') and js_all('phosphor','#4CC9D6'))
 req('gem5 hue lab shell #8C5100 exact',all(token_last(t,'#8C5100') for t in ('--amber','--amber-ink','--amber-border')))
 req('gem5 hue lab plate #E6A835 exact',token_all('--plate-amber','#E6A835') and js_all('amber','#E6A835'))
 css_nc=re.sub(r'/\*.*?\*/','',css,flags=re.S)
 rules=[(s.strip(),b) for s,b in re.findall(r'([^{}]+)\{([^{}]*)\}',css_nc)]
 lab_lean=re.compile(r'(?:^|[\s.#\[:_-])(?:lab|lean)(?:$|[\s.#\[:_-])')
 seal_bad=[s[-100:] for s,b in rules if lab_lean.search(s.lower()) and ('var(--seal' in b or '#B52A1C' in b.upper())]
 print('seal lab/lean selectors:',seal_bad)
 req('gem5 seal absent lab/lean selectors',not seal_bad)
 def class_used(cls):
  return bool(re.search(r'class(?:Name)?\s*=\s*["\'][^"\']*\b'+cls+r'\b',shell) or re.search(r'classList\.add\(["\']'+cls+r'["\']\)',shell))
 req('gem5 plate chrome plate-head/status',bool(re.search(r'\.plate-head\s*[,{]',css_nc)) and bool(re.search(r'\.plate-status\s*[,{.]',css_nc)) and class_used('plate-head') and class_used('plate-status'))
 def control_label(word):
  return bool(re.search(r'>\s*'+word+r'\b[^<]*<',shell) or re.search(r'(?:aria-label|title)\s*=\s*["\'][^"\']*\b'+word+r'\b',shell) or re.search(r'textContent\s*=\s*["\']'+word+r'\b',shell))
 req('gem5 plate chrome Wrap/Copy/Expand controls',all(control_label(w) for w in ('Wrap','Copy','Expand')))
 modal_marks=[m for m in re.finditer(r'(?:plate|expand)[-_a-z0-9]*modal|modal[-_a-z0-9]*(?:plate|expand)',shell,re.I)]
 modal_ok=bool(modal_marks) and ('setAttribute("aria-modal", "true")' in shell or 'aria-modal="true"' in shell) and ('setAttribute("role", "dialog")' in shell or 'role="dialog"' in shell)
 req('gem5 expand modal aria',modal_ok)
 req('gem5 expand modal Return to Ledger','Return to Ledger' in shell)
 esc_ok=bool(re.search(r'key\s*===?\s*["\']Escape["\']|["\']Escape["\']\s*===?\s*\w*\.?key|keyCode\s*===?\s*27\b|which\s*===?\s*27\b|>\s*Esc\s*<|Esc to close',shell))
 req('gem5 expand modal Esc close',bool(modal_marks) and esc_ok)
 req('gem5 plate canvas #101216 exact',all(token_all(t,'#101216') for t in ('--plate','--stage-bg','--graph-stage-bg','--code-bg')) and js_all('bg','#101216'))
 req('gem5 plate elev #181C22 exact',token_all('--plate-elev','#181C22') and js_all('bgCenter','#181C22') and js_all('cyanFill','#181C22') and js_all('silverFill','#181C22'))
 pure_black=re.findall(r'#(?:000|000f|000000|000000ff)\b|rgba?\(\s*0\s*[, ]\s*0\s*[, ]\s*0\b|hsla?\(\s*0(?:deg)?\s*[, ]\s*0%\s*[, ]\s*0%|:\s*black\s*[;}]|=\s*["\']black["\']',shell_np,re.I)
 print('pure black non-print:',pure_black[:5])
 req('gem5 no pure black non-print',not pure_black)
 def last_border_rule(cls):
  cand=[b for s,b in rules if cls in s and '::before' not in s and re.search(r'border(?:-left)?\s*:',b)]
  return cand[-1] if cand else ''
 lab_card=last_border_rule('.lab-card')
 req('gem5 lab dashed border/stripe effective',bool(re.search(r'border\s*:\s*1px dashed var\(--amber(?:-border)?\)',lab_card)) and bool(re.search(r'border-left\s*:\s*3px dashed var\(--amber(?:-border)?\)',lab_card)))
 emblem=any('lab-card::before' in s and 'UNREFEREED LAB' in b for s,b in rules)
 banner=bool(re.search(r'\.lab-banner\s*[,{]',css_nc)) and 'Research Lab (Unrefereed)' in shell
 req('gem5 lab emblem/banner no-seal',emblem and banner and not any('lab' in s for s in seal_rules) and not seal_bad)
 lab_m=re.search(r'Include Unrefereed',shell,re.I)
 lab_win=shell[max(0,lab_m.start()-600):lab_m.end()+600] if lab_m else ''
 toggle_off=bool(re.search(r'aria-checked\s*=\s*["\']false|includeUnrefereed\s*[:=]\s*false|\.checked\s*=\s*false|data-default\s*=\s*["\']off',lab_win)) or bool(re.search(r'<input[^>]*type\s*=\s*["\']checkbox["\'][^>]*>',lab_win) and not re.search(r'<input[^>]*\bchecked\b[^>]*>',lab_win))
 toggle_on=bool(re.search(r'aria-checked\s*=\s*["\']true|includeUnrefereed\s*[:=]\s*true',lab_win)) or bool(re.search(r'<input[^>]*\bchecked\b[^>]*>',lab_win))
 segregated=bool(re.search(r'segregat\w*[^<]{0,80}(?:search|lab|unrefereed)|(?:search|lab|unrefereed)[^<]{0,80}segregat\w*|established-only\s+(?:search|scope)|data-search-scope\s*=\s*["\']established-only',shell,re.I))
 req('gem5 lab search Include Unrefereed default-off or segregated',(bool(lab_m) and toggle_off and not toggle_on) or (segregated and not toggle_on))
 mobile_ctx=bool(re.search(r'mobile-graph|graph-mobile|data-mobile|isNarrow|matchMedia\(\s*["\']\(max-width',shell))
 one_hop=bool(re.search(r'\b1-hop\b|\bone-hop\b|data-[a-z-]*hops?\s*=\s*["\']1["\']|\b(?:maxHops|hopLimit|hops?)\s*[:=]\s*1\b',shell,re.I))
 req('gem5 mobile graph 1-hop',mobile_ctx and one_hop)
 def ui_label(text):
  return bool(re.search(r'>\s*'+text+r'\s*<',shell) or re.search(r'(?:aria-label|title)\s*=\s*["\']'+text+r'["\']',shell) or re.search(r'textContent\s*=\s*["\']'+text+r'["\']',shell))
 req('gem5 mobile graph Adjacency/Proof Path labels',ui_label('Adjacency List') and ui_label('Proof Path'))
 full_expand=bool(re.search(r'full-only|expand-only|full graph[^<]{0,60}expand|expand[^<]{0,60}full graph|data-[a-z-]*full[a-z-]*\s*=\s*["\']expand',shell,re.I))
 req('gem5 mobile graph full-only-expand marker',full_expand)
 req('fix5 PHYS-BRIDGE-001 present','PHYS-BRIDGE-001' in ai_island)
 req('fix5 physics split badges','Formal mathematical bound' in ai_island and 'PHYSICS BRIDGE · INTERPRETATION' in ai_island)
 req('fix5 briefing provenance strips=26',ai_island.count('provenance-strip')>=26 and ai_island.count('Provenance:')>=26)
 rows=re.findall(r'data-cat-row data-id="([^"]+)"',shell)
 req('fix6 catalogue rows=99 model order',rows==[t['id'] for t in model['theorems']])
 # --- Sealed10 (Gemini CHANGES 1): islands, si-facts, physics, external src ---
 islands=island_texts() if islands is None else islands
 isl_bad=[]
 for n in ISLANDS:
  t=islands.get(n,'');c1=len(re.findall(r'#B52A1C',t,re.I));c2=len(re.findall(r'\.seal(?![\w-])',t));c3=t.count('var(--seal')
  print('island scan %s bytes=%d #B52A1C=%d .seal=%d var(--seal=%d'%(n,len(t.encode()),c1,c2,c3))
  if not t or c1 or c2 or c3:isl_bad.append(n)
 req('sealed10 island JSON seal scan 0 #B52A1C/.seal (6 islands, superset of four)',not isl_bad)
 si_prov='Provenance: documented SI fact \u2014 not a proof, not Established, not Research Lab.'
 si_src=sum(1 for x in facts if isinstance(x.get('source'),dict) and x['source'].get('url') and x['source'].get('title') and x.get('credit'))
 print('si-facts provenance template=%d facts source+credit=%d/%d'%(shell.count(si_prov),si_src,len(facts)))
 req('sealed10 si-facts provenance strip + sourced 135',shell.count(si_prov)==1 and 'provenance-strip' in shell and 'd.map(card)' in shell and si_src==135 and len(facts)==135)
 phys=[(a,b) for a,b in rules if 'phys' in a.lower()]
 print('physics rules (%d):'%len(phys));[print('  phys %s {%s}'%(a[-80:],b[:120])) for a,b in phys]
 def phys_ok(sel,pat):return any(a.strip()==sel and re.search(pat,b) for a,b in phys)
 phys_css=(phys_ok('.phys-card',r'background:\s*var\(--panel\)') and phys_ok('.phys-split',r'border-left:\s*3px solid var\(--teal\)') and phys_ok('.phys-split',r'background:\s*var\(--panel2\)') and phys_ok('.phys-split.bridge',r'border-left-color:\s*var\(--ink-dim\)') and phys_ok('.phys-badge',r'color:\s*var\(--teal\)') and phys_ok('.phys-split.bridge .phys-badge',r'color:\s*var\(--ink-dim\)'))
 phys_clean=bool(phys) and not any('var(--seal' in b or '#B52A1C' in b.upper() or 'var(--plate' in b for a,b in phys)
 phys_html=all(x in ai_island for x in ('class="phys-card"','class="phys-split"','class="phys-split bridge"','class="phys-badge"'))
 req('sealed10 Physics styling phys-card/split/badge no-seal/no-plate',phys_css and phys_clean and phys_html)
 ext=[]
 for tag in ('script','img','iframe'):
  srcs=[next(g for g in m.groups() if g is not None) for m in re.finditer(r'<'+tag+r'\b[^>]*?\bsrc\s*=\s*(?:"([^"]*)"|\'([^\']*)\'|([^\s>]+))',shell,re.I)]
  bad=[v for v in srcs if re.match(r'\s*(?:https?:)?//',v,re.I)];ext+= [(tag,v) for v in bad]
  print('external-src scan <%s> src=%d external=%d values=%r'%(tag,len(srcs),len(bad),[v[:80] for v in srcs]))
 print('external script/img/iframe src:',ext)
 req('sealed10 0 external script/img/iframe src',not ext)
 if manifest is None:
  mp=ROOT/'cycle24-work/v45-build/v45-push-manifest.txt';manifest=mp.read_text().splitlines() if mp.exists() else []
 for need in ('model/widgets.js','model/graph_wiring.js','model/u2_shell.js','model/check_committed_html.py','model/generated-prototype-v45.html','model/sealed_plates.js'):
  req('fix7 manifest includes '+need,need in manifest)
 req('fix7 manifest files exist',all((ROOT/p).is_file() for p in manifest if p.strip()))
 return f
if __name__=='__main__':
 if '--sabotage' in sys.argv:
  base=dict(lab=load(M/'research-preprints.json')['items'],brief=load(M/'ai-breakthroughs.json'),facts=load(M/'ai-facts.json'),model=load(M/'mathnet-model-v1.json'),detail=load(M/'assets/established-detail-v45.json'),ai_island=island('island-ai-v45.json'),manifest=(ROOT/'cycle24-work/v45-build/v45-push-manifest.txt').read_text().splitlines(),islands=island_texts());sh=shell_text();cases=[]
  def mut(n,fn):
   kw={k:(copy.deepcopy(v) if k in ('lab','model','detail','facts') else v) for k,v in base.items()};r=fn(kw,sh);print('SABOTAGE-CASE',n);cases.append((n,bool(checks(shell=r if isinstance(r,str) else sh,**kw))))
  mut('lab-drop',lambda kw,sh:kw['lab'].pop());mut('est-drop',lambda kw,sh:kw['model']['theorems'].pop());mut('facts-order',lambda kw,sh:kw['facts'].reverse());mut('detail-drop',lambda kw,sh:kw['detail'].__setitem__('count',98));mut('quarantine',lambda kw,sh:sh+' NQE');mut('marker-barred',lambda kw,sh:re.sub(r'v45-[a-f0-9]{12}','v45-04da8b22fa02',sh));mut('cap',lambda kw,sh:sh+'x'*200000);mut('pi-sign',lambda kw,sh:kw['model'].__setitem__('x','355/113 < π'))
  mut('toggle',lambda kw,sh:sh+'<button id="theme-toggle"></button>');mut('seal-lab',lambda kw,sh:sh+'<style>.lab-card{color:var(--seal)}</style>');mut('plate-shell',lambda kw,sh:sh+'<style>body{background:var(--plate)}</style>');mut('merged-222',lambda kw,sh:sh+' 222 theorems');mut('phys-drop',lambda kw,sh:kw.__setitem__('ai_island',kw['ai_island'].replace('PHYS-BRIDGE-001','')));mut('provenance-drop',lambda kw,sh:kw.__setitem__('ai_island',kw['ai_island'].replace('Provenance:','')));mut('manifest-gap',lambda kw,sh:kw.__setitem__('manifest',[p for p in kw['manifest'] if p!='model/widgets.js']))
  def mut_gate(n,gate,fn):
   kw={k:(copy.deepcopy(v) if k in ('lab','model','detail','facts') else v) for k,v in base.items()};r=fn(kw,sh);print('SABOTAGE-CASE',n);cases.append((n,gate in checks(shell=r if isinstance(r,str) else sh,**kw)))
  mut_gate('marker-barred-07ad','marker single x2, superseded barred',lambda kw,sh:re.sub(r'v45-[a-f0-9]{12}','v45-07ad49c3cb3b',sh))
  mut_gate('hue-seal','gem5 hue seal #B52A1C exact',lambda kw,sh:re.sub(r'#B52A1C','#B52A1D',sh,flags=re.I))
  mut_gate('hue-verified-shell','gem5 hue verified shell #0E5B6B exact',lambda kw,sh:re.sub(r'#0E5B6B','#0E5B6C',sh,flags=re.I))
  mut_gate('hue-verified-plate','gem5 hue verified plate #4CC9D6 exact',lambda kw,sh:re.sub(r'#4CC9D6','#4CC9D7',sh,flags=re.I))
  mut_gate('hue-lab-shell','gem5 hue lab shell #8C5100 exact',lambda kw,sh:re.sub(r'#8C5100','#8C5101',sh,flags=re.I))
  mut_gate('hue-lab-plate','gem5 hue lab plate #E6A835 exact',lambda kw,sh:re.sub(r'#E6A835','#E6A836',sh,flags=re.I))
  mut_gate('seal-lab-lean','gem5 seal absent lab/lean selectors',lambda kw,sh:sh+'<style>.lab-card{color:var(--seal)}#view-lean .term{border-color:#B52A1C}</style>')
  mut_gate('plate-chrome-head-status','gem5 plate chrome plate-head/status',lambda kw,sh:sh.replace('plate-head','plate-hed').replace('plate-status','plate-statuz'))
  mut_gate('plate-chrome-controls','gem5 plate chrome Wrap/Copy/Expand controls',lambda kw,sh:re.sub(r'\bExpand\b','Expamd',re.sub(r'\bCopy\b','Copx',re.sub(r'\bWrap\b','Wrop',sh))))
  mut_gate('expand-modal-aria','gem5 expand modal aria',lambda kw,sh:re.sub(r'modal','modol',sh,flags=re.I))
  mut_gate('expand-modal-return','gem5 expand modal Return to Ledger',lambda kw,sh:sh.replace('Return to Ledger','Return to Ledgar'))
  mut_gate('expand-modal-esc','gem5 expand modal Esc close',lambda kw,sh:re.sub(r'\bEsc\b','Esx',re.sub(r'(keyCode|which)(\s*===?\s*)27\b',r'\g<1>\g<2>28',sh.replace('Escape','EscX'))))
  mut_gate('plate-canvas','gem5 plate canvas #101216 exact',lambda kw,sh:re.sub(r'#101216','#101217',sh,flags=re.I))
  mut_gate('plate-elev','gem5 plate elev #181C22 exact',lambda kw,sh:re.sub(r'#181C22','#181C23',sh,flags=re.I))
  mut_gate('pure-black','gem5 no pure black non-print',lambda kw,sh:sh+'<style>body{background:#000}</style>')
  mut_gate('lab-dashed-stripe','gem5 lab dashed border/stripe effective',lambda kw,sh:sh.replace('dashed','solid'))
  mut_gate('lab-emblem-banner','gem5 lab emblem/banner no-seal',lambda kw,sh:sh.replace('UNREFEREED LAB','UNREFEREED L4B').replace('lab-banner','lab-bannar'))
  mut_gate('lab-search-segregation','gem5 lab search Include Unrefereed default-off or segregated',lambda kw,sh:re.sub(r'established-only','established-xnly',re.sub(r'segregat\w*','separated',re.sub(r'Include Unrefereed','Include X',sh.replace('includeUnrefereed','includeX'),flags=re.I),flags=re.I),flags=re.I))
  mut_gate('mobile-graph-1hop','gem5 mobile graph 1-hop',lambda kw,sh:re.sub(r'\b(?:maxHops|hopLimit|hops?)(\s*[:=]\s*)1\b',r'hops\g<1>2',re.sub(r'data-([a-z-]*hops?\s*=\s*["\'])1(["\'])',r'data-\g<1>2\g<2>',re.sub(r'\bone-hop\b','two-hop',re.sub(r'\b1-hop\b','2-hop',sh,flags=re.I),flags=re.I),flags=re.I),flags=re.I))
  mut_gate('mobile-graph-labels','gem5 mobile graph Adjacency/Proof Path labels',lambda kw,sh:sh.replace('Adjacency','Adjacemcy').replace('Proof Path','Proof Poth'))
  mut_gate('mobile-graph-full-expand','gem5 mobile graph full-only-expand marker',lambda kw,sh:re.sub(r'-full(?=[-="])','-xull',re.sub(r'full graph','full groph',re.sub(r'full-only|expand-only','x-only',sh,flags=re.I),flags=re.I),flags=re.I))
  mut_gate('seal-selector-extra','sealed10 seal selector list exact 9',lambda kw,sh:sh+'<style>.card{color:var(--seal)}</style>')
  mut_gate('plate-selector-extra','sealed10 plate selector list exact 18',lambda kw,sh:sh+'<style>.plate-btn{background:var(--plate)}</style>')
  mut_gate('island-seal-inject','sealed10 island JSON seal scan 0 #B52A1C/.seal (6 islands, superset of four)',lambda kw,sh:kw.__setitem__('islands',{**kw['islands'],'island-lab-v45.json':kw['islands']['island-lab-v45.json']+' .seal{color:#B52A1C}'}))
  mut_gate('si-facts-provenance-drop','sealed10 si-facts provenance strip + sourced 135',lambda kw,sh:sh.replace('Provenance: documented SI fact','Provenance: SI fact'))
  mut_gate('phys-split-drop','sealed10 Physics styling phys-card/split/badge no-seal/no-plate',lambda kw,sh:(kw.__setitem__('ai_island',kw['ai_island'].replace('phys-split','phys-xplit')),sh.replace('phys-split','phys-xplit'))[1])
  mut_gate('external-script-src','sealed10 0 external script/img/iframe src',lambda kw,sh:sh+'<script src="https://example.invalid/x.js"></script>')
  mut_gate('external-img-src','sealed10 0 external script/img/iframe src',lambda kw,sh:sh+'<img src="//example.invalid/x.png">')
  mut_gate('external-iframe-src','sealed10 0 external script/img/iframe src',lambda kw,sh:sh+'<iframe src="http://example.invalid/"></iframe>')
  mut_gate('manifest-gap-sealed-plates','fix7 manifest includes model/sealed_plates.js',lambda kw,sh:kw.__setitem__('manifest',[x for x in kw['manifest'] if x!='model/sealed_plates.js']))
  ok=sum(v for _,v in cases);print(f'SABOTAGE {ok}/{len(cases)}',cases);sys.exit(0 if ok==len(cases) else 1)
 f=checks();print('V45 GATE','PASS' if not f else 'FAIL '+str(f));sys.exit(1 if f else 0)
