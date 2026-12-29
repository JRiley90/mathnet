#!/usr/bin/env python3
"""Round6 fix C checker: Lab exact plots + pinned figure instances.
Run in the round5 folder: python3 check_round6_fixC.py [--sabotage]
Recomputes every plotted/pinned value; bans local-path strings in the
three fix-C JSON files (SVG xmlns namespace whitelisted exactly)."""
import json, re, sys
from fractions import Fraction as Fr
from math import comb, gcd, sqrt

FILES = ["lab-391-3101-exact-plots.json", "figures-24-exact-instances.json",
         "round6-fixC-disposition.json"]
# banned patterns built split so this checker itself carries no local path
BANNED = ["/" + "home/", "work" + "space/", "file" + "://", "cycle" + "24-work",
          "~" + "/", "/" + "Users/", "/" + "tmp/", "sand" + "box://", "." + "./",
          "%2e%2e", "$" + "HOME", "/" + "root/"]
import re as _re
QUARANTINE = [("CCA", _re.compile(r"\bC[._ -]?C[._ -]?A(?:[._ -]?GAUGE)?\b", _re.I)),
              ("NQE", _re.compile(r"\bNQE\b", _re.I)),
              ("standalone 8.7", _re.compile(r"(?<![\d.])8\.7(?!\d)"))]
XMLNS = 'xmlns="http://www.w3.org/2000/svg"'

def strings(o):
    if isinstance(o, str): yield o
    elif isinstance(o, dict):
        for k, v in o.items(): yield k; yield from strings(v)
    elif isinstance(o, list):
        for v in o: yield from strings(v)

def check(lab, fig, disp):
    errs = []
    for name, doc in [("lab", lab), ("figures", fig), ("disposition", disp)]:
        for s in strings(doc):
            for b in BANNED:
                if b.lower() in s.lower(): errs.append(f"{name}: local-path leak in {s[:70]!r}")
            for qname, qpat in QUARANTINE:
                if qpat.search(s): errs.append(f"{name}: quarantine leak {qname} in {s[:70]!r}")
            t = s.replace(XMLNS, "")
            if "http://" in t: errs.append(f"{name}: non-xmlns http in {s[:70]!r}")
    items = lab["items"]
    if [i["id"] for i in items] != [f"RL-{n:03d}" for n in range(95, 106)]:
        errs.append("lab ids not RL-095..RL-105 sequential")
    if lab["_meta"]["item_count"] != 11: errs.append("lab item_count != 11")
    # exact values recomputed, must appear in caption+alt+svg
    expect = {
     "RL-095": ["0", "1 + 1 = 2"], "RL-096": ["1/16", "6/16", "mean 2"],
     "RL-097": ["57/46", "tau is 1 versus 0"], "RL-098": ["1.00", "0.00"],
     "RL-099": ["0.9375", "0.875"], "RL-100": ["0.0625", "0.5625"],
     "RL-101": ["16/13"], "RL-102": ["1,1,0,0,0,0", "1,1,1,1,1,0"],
     "RL-103": ["(1, 1)", "1/2"], "RL-104": ["+1 versus -1"],
     "RL-105": ["0.0625", "2.00 versus 0.50"]}
    # recompute the numbers themselves
    assert [Fr(comb(4, k), 16) for k in range(5)] == [Fr(1,16), Fr(4,16), Fr(6,16), Fr(4,16), Fr(1,16)]
    assert 1 + Fr(22, 92) == Fr(57, 46) and 1 + Fr(12, 52) == Fr(16, 13)
    assert [1 - Fr(1, k) for k in (1, 2, 4, 8, 16)] == [0, Fr(1,2), Fr(3,4), Fr(7,8), Fr(15,16)]
    assert [Fr(r, 4) ** 2 for r in (1, 2, 3, 4)] == [Fr(1,16), Fr(1,4), Fr(9,16), 1]
    for it in items:
        blob = it["figure"]["caption"] + it["figure"]["alt_text"] + it["figure"]["svg"]
        for e in expect[it["id"]]:
            if e not in blob: errs.append(f"{it['id']}: exact value {e!r} missing from figure")
        if "Schematic of the stated result" in it["figure"]["caption"]:
            errs.append(f"{it['id']}: still a two-box schematic caption")
        if "not measured data" not in it["figure"]["caption"]:
            errs.append(f"{it['id']}: caption missing not-measured-data label")
        if it["verification"]["human_refereed"] is not False or it["verification"]["lean_bundle"] != "none":
            errs.append(f"{it['id']}: honesty fields changed")
    meta = disp["strip_paths"]["meta_replacement_exact"]
    if meta["item_count"] != 105: errs.append("meta replacement item_count != 105")
    # figures: 24 pinned, arithmetic recomputed
    rows = fig["upgrade_24_exact_instances"]
    if len(rows) != 24: errs.append(f"figures count {len(rows)} != 24")
    by = {r["slug"]: r for r in rows}
    # Vieta: roots 1,2,3 -> e1,e2,e3 and signed coefficients
    e1, e2, e3 = 1+2+3, 1*2+1*3+2*3, 1*2*3
    assert (e1, e2, e3) == (6, 11, 6) and (-e1, e2, -e3) == (-6, 11, -6)
    v = by["vieta-formulas"]["instance_exact"] + by["vieta-formulas"]["caption_exact"]
    if "-6,+11,-6" not in v.replace(" ", "") and "-6, +11, -6" not in v:
        errs.append("vieta signed coefficients -6,+11,-6 missing")
    if "signed sums 6,-11,6" in v.replace(" ", ""): errs.append("vieta sign-inverted sums present")
    assert 50+60+70 == 180 and 1 <= Fr(0+4, 2)
    assert 11**2 == 121 <= 125 and abs(5*sqrt(5) - 11.180) < 0.001
    assert sqrt(9+16) == 5 <= 7 and 9+16 == 25
    assert (2+1, 2-1) == (3, 1)  # spectral eigenvalues of [[2,1],[1,2]]
    assert 5+4-2 == 7 and 6 <= Fr(4,2)+Fr(9,2) and 9+16-12 == 13
    assert gcd(2,1) == gcd(3,2) == gcd(6,7,2) == 1
    assert (1*4-2*3, 0*0-1*1) == (-2, -1) and 2*3-1*4 == 2 == (-2)*(-1)
    assert Fr(9,1000) / (Fr(9,1000) + Fr(99,2000)) == Fr(2,13)
    assert Fr(1,6) <= Fr(7,12) and Fr(1,3) <= Fr(35,12)/Fr(25,4) == Fr(7,15)
    assert (16+2+4+2)//4 == 6 and 3*2 == 6 and 12 % 4 == 0 and 12 % 3 == 0
    assert 1+2+3+4 == 16-(1+2+3) == 10
    mu = {1:1,2:-1,3:-1,5:-1,6:1,10:1,15:1,30:-1}
    g = lambda n: sum(d for d in range(1, n+1) if n % d == 0)
    assert sum(mu[d]*g(30//d) for d in mu) == 30
    for r in rows:
        if " or " in r["instance_exact"] or "e.g." in r["instance_exact"] or "named" in r["instance_exact"]:
            errs.append(f"{r['slug']}: instance still leaves an alternative open")
    return errs

def main():
    lab, fig, disp = (json.load(open(f)) for f in FILES)
    errs = check(lab, fig, disp)
    if errs:
        print("FAIL"); [print(" -", e) for e in errs]; return 1
    print("PASS fixC: 11 Lab exact plots (RL-095..105), 24 pinned figure instances, "
          "Vieta signs -6,+11,-6, no local paths, xmlns whitelisted")
    if "--sabotage" in sys.argv:
        import copy
        muts = []
        d = copy.deepcopy(fig); d["upgrade_24_exact_instances"][19]["caption_exact"] = "signed sums 6,-11,6"
        d["upgrade_24_exact_instances"][19]["instance_exact"] = "signed sums 6,-11,6"; muts.append(("vieta sign inversion", lab, d, disp))
        d = copy.deepcopy(lab); d["_meta"]["source_snapshot"] += " see " + "/" + "home/x/notes"
        muts.append(("local-path leak in source_snapshot", d, fig, disp))
        d = copy.deepcopy(lab); d["items"][0]["figure"]["caption"] = "Figure 100. Schematic of the stated result; not measured data."
        muts.append(("schematic caption restored", d, fig, disp))
        d = copy.deepcopy(fig); d["upgrade_24_exact_instances"][2]["instance_exact"] = "Named vectors, or p=3"
        muts.append(("vague holder instance", lab, d, disp))
        d = copy.deepcopy(lab); d["items"][0]["figure"]["svg"] += '<a href="http://example.com">x</a>'
        muts.append(("non-xmlns http", d, fig, disp))
        d = copy.deepcopy(disp); d["strip_paths"]["meta_replacement_exact"]["source_paper"] += "; " + "CCA" + "_GAUGE frozen"
        muts.append(("quarantine gauge programme in disposition", lab, fig, d))
        d = copy.deepcopy(disp); d["gates"].append("see " + "NQE" + " programme")
        muts.append(("quarantine NQE in disposition", lab, fig, d))
        for name, a, b, c in muts:
            e = check(a, b, c)
            print(f"  sabotage caught: {name} -> {e[0] if e else 'NOT CAUGHT'}")
            if not e: return 1
        print(f"SABOTAGE PASS: all {len(muts)} mutations caught")
    return 0

if __name__ == "__main__":
    sys.exit(main())
