#!/usr/bin/env python3
"""Validator for the v44 physics-bridge briefing pack.

Usage: check_physics_briefing.py [--sabotage] [pack.json]
Exit 0 = pass. Sabotage mode mutates in-memory copies and requires
every mutation to be caught.
"""
import copy, json, re, sys
from pathlib import Path

TITLE = "Rigor Scales With the Audience"
LAB_EXPECT = [
    ("RL-097", "3.93", "Non-Identifiability of Causal Interchange Under Accuracy-and-Norm-Monitor Certificates"),
    ("RL-098", "3.94", "Exact Depth-1 Parity Obstruction and Depth-2 Exact Representation for Skew-Symmetric Bilinear Operators"),
    ("RL-099", "3.95", "Fibre-Cardinality Bayes Error Floor Under Stale-Context Conditioning Mismatch"),
    ("RL-100", "3.96", "Exact Residual-Bypass Row-Space Sufficiency and ρ² Suppression Error"),
    ("RL-101", "3.97", "Two-Channel Telemetry Contradiction Under Shared Norm-Monitor Equivalence"),
    ("RL-102", "3.98", "ε-Approximate Gauge-Invariance Threshold Floor"),
    ("RL-103", "3.99", "Cross-Chart Gauge-Drift Indistinguishability and Discrepancy Identity"),
    ("RL-104", "3.100", "Phase-Sensitive versus Energy-Averaged Identifiability"),
    ("RL-105", "3.101", "Minimax Calibration-Bias Floor and Exact Calibration Gain"),
]
COVERAGE = ["Noether", "conserved", "spin-statistics", "Coleman",
            "falsifier", "Archimedes", "mirror symmetry",
            "causality", "not human-refereed", "rigour",
            "assumption", "consequence", "experiment"]
BANNED = [r"experiments? (were|was|have been) (done|performed|run) for (them|3\.)",
          r"\b(is|are|was|were) human-refereed\b",
          r"proves string theory", r"discovered a new law", r"\bTODO\b", r"placeholder"]
AI_STATUSES = {"peer-reviewed", "preprint", "industry report",
               "competition result"}
CARD_FIELDS = ("id", "year", "title", "people", "organisation",
               "what_happened", "why_it_matters", "banzai_line",
               "key_numbers", "status", "primary_source",
               "corroborating_source", "caveats")

def body_text(pack):
    parts = []
    for s in pack.get("sections", []):
        parts.append(s.get("heading", ""))
        parts += [p.get("text", "") for p in s.get("paragraphs", [])]
    for t in pack.get("lab_theorems", []):
        parts += [t.get(k, "") for k in
                  ("assumption", "consequence", "falsifier_or_remedy")]
    c = pack.get("briefing_card", {})
    parts += [str(c.get(k, "")) for k in
              ("what_happened", "why_it_matters", "caveats")]
    return "\n".join(parts)

def check(pack):
    errs = []
    if pack.get("title") != TITLE:
        errs.append(f"title != {TITLE!r}")
    if pack.get("briefing_card", {}).get("title") != TITLE:
        errs.append("card title mismatch")
    body = body_text(pack)
    if re.search(r"\bRigor\b", body):
        errs.append("Rigor leaked into body (title only)")
    if "rigour" not in body.lower():
        errs.append("UK rigour absent from body")
    essay = "\n".join(
        [s.get("heading", "") for s in pack.get("sections", [])] +
        [pp.get("text", "") for s in pack.get("sections", [])
         for pp in s.get("paragraphs", [])])
    for kw in COVERAGE:
        if kw.lower() not in essay.lower():
            errs.append(f"coverage keyword missing: {kw}")
    for pat in BANNED:
        if re.search(pat, body, re.I):
            errs.append(f"banned overclaim pattern: {pat}")
    # sections
    secs = pack.get("sections", [])
    if [s.get("n") for s in secs] != list(range(1, 10)):
        errs.append("sections must be numbered 1..9")
    # sources + claims
    src = {s["id"]: s for s in pack.get("sources", [])}
    if len(src) < 12:
        errs.append("fewer than 12 sources")
    urls = [s.get("url", "") for s in src.values()]
    if len(urls) != len(set(urls)):
        errs.append("duplicate source urls")
    for s in src.values():
        if not re.match(r"https://\S+$", s.get("url", "")):
            errs.append(f"source {s.get('id')} url malformed")
        if not s.get("verified"):
            errs.append(f"source {s.get('id')} missing verified note")
    claim_ids = set()
    for cl in pack.get("claims", []):
        claim_ids.add(cl["id"])
        if cl.get("kind") == "factual" and not cl.get("source_ids"):
            errs.append(f"factual claim {cl['id']} unsourced")
        for sid in cl.get("source_ids", []):
            if sid not in src:
                errs.append(f"claim {cl['id']} bad source {sid}")
    for s in secs:
        for p in s.get("paragraphs", []):
            for cid in p.get("claim_ids", []):
                if cid not in claim_ids:
                    errs.append(f"section {s.get('n')} bad claim {cid}")
    # lab table
    lab = pack.get("lab_theorems", [])
    got = [(t.get("lab_id"), t.get("theorem"), t.get("title"))
           for t in lab]
    if got != LAB_EXPECT:
        errs.append(f"lab mapping mismatch: {got}")
    for t in lab:
        if t.get("human_refereed") is not False:
            errs.append(f"{t.get('lab_id')} human_refereed not False")
        if t.get("experiments_claimed") is not False:
            errs.append(f"{t.get('lab_id')} experiments_claimed not False")
        for k in ("assumption", "consequence", "falsifier_or_remedy"):
            if not t.get(k):
                errs.append(f"{t.get('lab_id')} missing {k}")
    if "not human-refereed" not in body.lower():
        errs.append("not-human-refereed label absent from body")
    if "no experiments" not in body.lower():
        errs.append("no-experiments label absent from body")
    # briefing card schema
    card = pack.get("briefing_card", {})
    for f in CARD_FIELDS:
        if not card.get(f):
            errs.append(f"card field missing/empty: {f}")
    if re.fullmatch(r"AI-\d{3}", card.get("id", "")):
        errs.append("card id must not be an AI-### id (not AI-026)")
    if card.get("status") in AI_STATUSES:
        errs.append("card status must not reuse AI status enum")
    pu = (card.get("primary_source") or {}).get("url", "")
    cu = (card.get("corroborating_source") or {}).get("url", "")
    if not pu.startswith("https://") or not cu.startswith("https://") or pu == cu:
        errs.append("card primary/corroborating urls bad or identical")
    for k in card.get("key_numbers", []):
        ref = k.get("source_ref", "")
        m = re.fullmatch(r"additional_sources\[(\d+)\]", ref)
        ok = ref in ("primary_source", "corroborating_source") or (
            m and int(m.group(1)) < len(card.get("additional_sources") or []))
        if not ok or not k.get("label") or not k.get("value"):
            errs.append(f"card key number unresolved: {k}")
    line = card.get("banzai_line", "")
    if len(line.split()) > 25:
        errs.append("banzai_line over 25 words")
    kn = {t.rstrip(".,") for k in card.get("key_numbers", [])
          for t in re.findall(r"\d[\d,.]*", k["label"] + " " + k["value"])}
    for num in re.findall(r"\d[\d,.]*", line):
        if num.rstrip(".,") not in kn:
            errs.append(f"banzai_line digit {num} not in key_numbers")
    if "AI-026" not in json.dumps(pack.get("recommendation", {})):
        errs.append("recommendation must address AI-026 explicitly")
    return errs

def sabotage(pack):
    muts = {}
    def mut(name, fn):
        p = copy.deepcopy(pack); fn(p); muts[name] = p
    mut("title respelled to Rigour",
        lambda p: p.update(title="Rigour Scales With the Audience"))
    mut("honesty label dropped",
        lambda p: p["lab_theorems"][0].update(human_refereed=True))
    mut("experiment invented",
        lambda p: p["sections"][7]["paragraphs"][0].update(
            text=p["sections"][7]["paragraphs"][0]["text"] +
            " Experiments were done for them."))
    mut("source ref broken",
        lambda p: p["claims"][4].update(source_ids=["SRC-NOPE"]))
    mut("section dropped",
        lambda p: p.update(sections=p["sections"][:-1]))
    mut("lab title altered",
        lambda p: p["lab_theorems"][3].update(title="Residual Bypass"))
    mut("Rigor leaked into body",
        lambda p: p["sections"][0]["paragraphs"][0].update(
            text="Rigor " + p["sections"][0]["paragraphs"][0]["text"]))
    mut("card id forced to AI-026",
        lambda p: p["briefing_card"].update(id="AI-026"))
    mut("card status peer-reviewed",
        lambda p: p["briefing_card"].update(status="peer-reviewed"))
    mut("factual claim unsourced",
        lambda p: p["claims"][4].update(source_ids=[]))
    mut("coverage gutted (Noether removed)",
        lambda p: p["sections"].__setitem__(2, {
            "n": 3, "heading": "Symmetry",
            "paragraphs": [{"text": "rigour assumption consequence "
                            "experiment falsifier causality",
                            "claim_ids": []}]}))
    bad = []
    for name, p in muts.items():
        if not check(p):
            bad.append(name)
        else:
            print(f"  sabotage caught: {name}")
    return bad

def main():
    args = [a for a in sys.argv[1:] if a != "--sabotage"]
    path = Path(args[0]) if args else Path(__file__).with_name(
        "physics-bridge-briefing.json")
    pack = json.loads(path.read_text(encoding="utf-8"))
    errs = check(pack)
    if errs:
        print("FAIL"); [print(" -", e) for e in errs]; return 1
    print(f"PASS {path.name}: title exact, {len(pack['sections'])} "
          f"sections, {len(pack['claims'])} claims, "
          f"{len(pack['sources'])} sources, "
          f"{len(pack['lab_theorems'])} lab theorems")
    if "--sabotage" in sys.argv:
        bad = sabotage(pack)
        if bad:
            print("SABOTAGE FAIL, uncaught:", bad); return 1
        print("SABOTAGE PASS: all mutations caught")
    return 0

if __name__ == "__main__":
    sys.exit(main())
