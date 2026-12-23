#!/usr/bin/env python3
"""v43 gate: 131 SI Facts chronological, renamed, all-sections nav, no More.
Sabotage mode mutates copies in memory and proves each check bites."""
import json, pathlib, re, sys
MODEL = pathlib.Path(__file__).resolve().parents[2] / "model"
LABELS = ["Archive","Browse","Dependency Graph","Proof Journeys","Ask MATHNET",
"Verification","Research Lab","Briefings","SI Facts","Mathlib Index","Learn",
"Submit a proof","Settings / Reset Prefs"]

def check(facts, html):
    errs = []
    if len(facts) != 131: errs.append(f"facts {len(facts)} != 131")
    if sorted(e["id"] for e in facts) != [f"FACT-{i:03d}" for i in range(1,132)]:
        errs.append("ids not FACT-001..131")
    def _key(e):
        p = str(e.get("sort_date","")).split("-")
        return (int(p[0]) if p and p[0].isdigit() else 0,
                int(p[1]) if len(p) > 1 else 0,
                int(p[2]) if len(p) > 2 else 0,
                {"year":0,"month":1,"day":2}.get(e.get("date_precision"), 9),
                e["id"])
    if any(not e.get("sort_date") or not e.get("date_precision")
           or not e.get("date_anchor_type") for e in facts):
        errs.append("sort_date/precision/anchor missing")
    if [_key(e) for e in facts] != sorted(_key(e) for e in facts):
        errs.append("not chronological by sort_key")
    _urls = [e["source"]["url"] for e in facts]
    if len(set(_urls)) != len(_urls): errs.append("duplicate primary URLs")
    _blob = json.dumps(facts)
    for _pat in (r"\bNQE\b", r"Theorem\s+8\.7\b", r"Nonlinear\s+Quantum\s+Extensions"):
        if re.search(_pat, _blob): errs.append(f"quarantine in facts JSON: {_pat}")
    for e in facts:
        if int(e["id"][-3:]) > 81:
            for k in ("source","corroborating_source"):
                if not e[k]["url"].startswith("https://"):
                    errs.append(f"{e['id']} {k} not https")
            _nums = " ".join(str(n["value"]) for n in e["numbers"]) + e["fact"]
            for _d in re.findall(r"[\d][\d,]*", e["banzai_line"]):
                if _d not in _nums and _d.rstrip(",") not in _nums:
                    errs.append(f"{e['id']} unsourced banzai digit {_d}")
    if "ai-si-facts" not in html or "si-facts" not in html:
        errs.append("legacy SI Facts hash aliases missing")
    titles = [e["title"].strip().lower() for e in facts]
    if len(set(titles)) != len(titles): errs.append("duplicate titles")
    for e in facts:
        if not e.get("story") or not e.get("credit") or not e.get("numbers"):
            errs.append(f"{e['id']} story/credit/numbers missing")
        s, c = e.get("source") or {}, e.get("corroborating_source") or {}
        if not s.get("url"): errs.append(f"{e['id']} source missing")
        if int(e["id"][-3:]) > 81:  # new 50: two distinct parties (Gemini AC-04)
            if not c.get("url"): errs.append(f"{e['id']} corroborating missing")
            elif s["url"] == c["url"] or s.get("publisher") == c.get("publisher"):
                errs.append(f"{e['id']} sources not distinct parties")
    if "AI/SI Facts" in html: errs.append("old name user-facing")
    if "<h2>SI Facts</h2>" not in html or "<b>131</b> facts" not in html:
        errs.append("SI Facts heading/count missing")
    for gone in ('id="more-sheet"','id="more-popover"','class="more-item"',
                 'id="more-btn"','>More</button>','>More ▾</button>'):
        if gone in html: errs.append(f"More survivor {gone}")
    for nav in ("rail-nav", "bottom-bar"):
        m = re.search(rf'<nav class="{nav}".*?</nav>', html, re.S)
        labels = re.findall(r'class="nav-btn"[^>]*>([^<]+)(?:<|</button>)',
                            m.group(0)) if m else []
        if labels != LABELS: errs.append(f"{nav} labels {labels}")
    if "overflow-x:auto" not in html: errs.append("phone nav not scrollable")
    return errs

def main():
    facts = json.loads((MODEL/"ai-facts.json").read_text())
    html = pathlib.Path(sys.argv[1]).read_text() if len(sys.argv)>1 and not sys.argv[1].startswith("-") else (MODEL/"generated-prototype-v43.html").read_text()
    errs = check(facts, html)
    print("V43 GATE", "FAIL" if errs else "PASS", errs[:8])
    if "--sabotage" in sys.argv:
        import copy
        cases = {}
        f = copy.deepcopy(facts); f.pop(); cases["drop-one-fact"] = (f, html)
        f = copy.deepcopy(facts); f[0], f[-1] = f[-1], f[0]; cases["break-chronology"] = (f, html)
        f = copy.deepcopy(facts); f[-1]["title"] = f[0]["title"]; cases["duplicate-title"] = (f, html)
        f = copy.deepcopy(facts); _n=[e for e in f if int(e["id"][-3:])>81][0]; _n["corroborating_source"]=_n["source"]; cases["same-source"] = (f, html)
        cases["old-name"] = (facts, html.replace("<h2>SI Facts</h2>", "<h2>AI/SI Facts</h2>"))
        cases["more-returns"] = (facts, html.replace("</nav>", '<button class="more-item">More</button></nav>', 1))
        cases["hide-si-facts-phone"] = (facts, html.replace('data-view="facts">SI Facts</button>', 'data-view="facts">Facts</button>', 1))
        cases["count-81"] = (facts, html.replace("<b>131</b> facts", "<b>81</b> facts"))
        f = copy.deepcopy(facts); f[-1]["fact"] += " NQE Theorem 8.7"; cases["quarantine-in-facts-json"] = (f, html)
        f = copy.deepcopy(facts); [e for e in f if int(e["id"][-3:])>81][0]["banzai_line"] += " 999999"; cases["unsourced-banzai-digit"] = (f, html)
        cases["legacy-alias-broken"] = (facts, html.replace("ai-si-facts", "gone"))
        f = copy.deepcopy(facts); f[5]["sort_date"] = "2999"; cases["sort-date-inversion"] = (f, html)
        ok = 0
        for name, (f2, h2) in cases.items():
            caught = bool(check(f2, h2)); ok += caught
            print(f"  sabotage {name}: {'CAUGHT' if caught else 'MISSED'}")
        print(f"SABOTAGE {ok}/{len(cases)}")
        if ok != len(cases): sys.exit(1)
    sys.exit(1 if errs else 0)

if __name__ == "__main__":
    main()
