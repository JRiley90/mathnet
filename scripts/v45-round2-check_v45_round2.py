#!/usr/bin/env python3
"""MATHNET v45 Round2 lock validator. Named sabotage cases.
Validates world12 vs CURRENT v44 model (badge lock 31/4/drop8 applied),
lab draft ASCII-only SVGs, schema byte projection arithmetic."""
import copy, json, pathlib, re, sys
import xml.etree.ElementTree as ET
HERE=pathlib.Path(__file__).resolve().parent
ROOT=HERE.parents[1]
BANNED=[r"\bNQE\b",r"Theorem\s+8\.7\b"]
BADGE_BANNED=["Independent proof route","Second proof route recorded","Independently re-checked (machine - L4)"]
KNOWN_HTTP_OWED={"http://faculty.etsu.edu/gardnerr/5210/notes/12-2.pdf"}  # fetch-verify https at admission, never blind-replace
def load(p): return json.loads(pathlib.Path(p).read_text())
def validate(world,lab,proj,model):
    e=[]
    recs=world["records"]
    if len(recs)!=12: e.append("world count !=12")
    legacy={t["legacy_id"] for t in model["theorems"]}
    titles={t["title"].lower() for t in model["theorems"]}
    for r in recs:
        if r["legacy_id"] in legacy: e.append(f"{r['legacy_id']} collision")
        if r["title"].lower() in titles: e.append(f"{r['legacy_id']} title dup")
        if r["status"]!="DRAFT_PREP_NOT_ADMITTED": e.append(f"{r['legacy_id']} admitted early")
        parties=[s["source_party"] for s in r["sources"]]
        if len(parties)!=2 or len(set(parties))!=2: e.append(f"{r['legacy_id']} source parties")
        for s in r["sources"]:
            if not s["source_url"].startswith("https://") and s["source_url"] not in KNOWN_HTTP_OWED: e.append(f"{r['legacy_id']} non-https source {s['source_url']}")
        if len(r["proof"]["steps"])<2: e.append(f"{r['legacy_id']} proof steps")
        if r["human_review_status"]!="unreviewed": e.append(f"{r['legacy_id']} human review")
        blob=json.dumps(r,ensure_ascii=False)
        for pat in BANNED:
            if re.search(pat,blob): e.append(f"{r['legacy_id']} banned {pat}")
        for blab in r.get("badgeLabels_proposed",[]):
            if blab in BADGE_BANNED: e.append(f"{r['legacy_id']} banned badge {blab}")
    by={r["legacy_id"]:r for r in recs}
    if "one direction" not in by.get("abel-ruffini-criterion-one-direction",{}).get("title","").lower(): e.append("abel scope")
    if "norm" not in by.get("hahn-banach-normed-extension",{}).get("title","").lower(): e.append("hahn scope")
    # current badge lock in model
    labels=[l for t in model["theorems"] for l in t.get("badgeLabels",[])]
    if labels.count("Multiple proof routes")!=31: e.append(f"badge Multiple={labels.count('Multiple proof routes')} !=31")
    if labels.count("Independent machine replay (L4)")!=4: e.append("badge L4 !=4")
    # lab
    if len(lab["items"])!=18: e.append("lab count !=18")
    for it in lab["items"]:
        svg=it["figure"]["svg"]
        if not svg.isascii(): e.append(f"{it['id']} svg non-ascii/mojibake risk")
        if any(x in svg for x in ("�","Ã","â€","Â")): e.append(f"{it['id']} svg mojibake")
        try: ET.fromstring(svg)
        except Exception: e.append(f"{it['id']} svg xml")
        if it["verification"]["human_refereed"] is not False: e.append(f"{it['id']} refereed")
        if it["verification"]["lean_bundle"]!="none": e.append(f"{it['id']} lean claim")
    # projection arithmetic
    sp=proj["shell_projection"]; shell=proj["basis"]["v44_shell_bytes"]; budget=proj["basis"]["budget_bytes"]
    if sp["shell_without_slimming_range"]!=[shell+180000,shell+205000]: e.append("projection shell range")
    if sp["shell_with_90k_slimming_range"][1]>budget: e.append("90k slimming still over budget")
    if proj["world12_draft_total_bytes"]!=sum(x["draft_bytes"] for x in proj["world12_draft_records"]): e.append("world bytes sum")
    return e
def main():
    world=load(ROOT/"cycle24-work/v44-audit/prep-world/world12-records.json")
    lab=load(HERE/"lab-3102-3119-draft.json")
    proj=load(HERE/"schema-byte-projection.json")
    model=load(ROOT/"model/mathnet-model-v1.json")
    errs=validate(world,lab,proj,model)
    print("FAIL "+"; ".join(errs) if errs else "PASS v45 round2 lock: world12 draft, badge 31/4, lab18 ASCII SVG, projection under budget at 90k slimming")
    if "--sabotage" in sys.argv and not errs:
        cases=[]
        def mut(name,fn):
            w,l,p,m=[copy.deepcopy(x) for x in (world,lab,proj,model)]; fn(w,l,p,m)
            cases.append((name,validate(w,l,p,m)))
        mut("world-drop-record",lambda w,l,p,m:w["records"].pop())
        mut("world-legacy-collision",lambda w,l,p,m:w["records"][0].update(legacy_id="primes"))
        mut("world-same-source-party",lambda w,l,p,m:w["records"][0]["sources"][1].update(source_party=w["records"][0]["sources"][0]["source_party"]))
        mut("world-http-source",lambda w,l,p,m:w["records"][0]["sources"][0].update(source_url="http://example.com"))
        mut("abel-loses-one-direction",lambda w,l,p,m:w["records"][1].update(title="Abel-Ruffini Theorem"))
        mut("hahn-loses-normed-scope",lambda w,l,p,m:w["records"][5].update(title="Hahn-Banach Theorem"))
        mut("banned-quarantine-injected",lambda w,l,p,m:w["records"][0].update(informal_statement="NQE Theorem 8.7"))
        mut("superseded-badge-literal",lambda w,l,p,m:w["records"][0].update(badgeLabels_proposed=["Second proof route recorded"]))
        mut("badge-lock-count-drift",lambda w,l,p,m:[t.update(badgeLabels=[x for x in t["badgeLabels"] if x!="Multiple proof routes"]) for t in m["theorems"][:1]])
        mut("lab-svg-mojibake",lambda w,l,p,m:l["items"][0]["figure"].update(svg=l["items"][0]["figure"]["svg"].replace("Figure","â€” Figure",1)))
        mut("lab-svg-nonascii",lambda w,l,p,m:l["items"][0]["figure"].update(svg=l["items"][0]["figure"]["svg"].replace("Figure","δ Figure",1)))
        mut("lab-refereed-overclaim",lambda w,l,p,m:l["items"][0]["verification"].update(human_refereed=True))
        mut("projection-over-budget",lambda w,l,p,m:p["shell_projection"].update(shell_with_90k_slimming_range=[0,9999999]))
        mut("world-admitted-early",lambda w,l,p,m:w["records"][0].update(status="ADMITTED"))
        bad=[]
        for name,e in cases:
            print(("PASS sabotage caught: " if e else "FAIL sabotage MISSED: ")+name+(" — "+"; ".join(e[:2]) if e else ""))
            if not e: bad.append(name)
        print(f"SABOTAGE {len(cases)-len(bad)}/{len(cases)} named cases caught")
        return 1 if bad else 0
    return 1 if errs else 0
if __name__=="__main__": sys.exit(main())
