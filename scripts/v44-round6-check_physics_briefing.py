#!/usr/bin/env python3
"""Validator for the v44 physics-bridge briefing pack (Round 6).

Usage: check_physics_briefing.py [--sabotage] [pack.json]
Default pack: physics-bridge.json beside this checker (the canonical,
byte-identical to the Round 4 canonical); pass a path to check
another copy. Superseded copies (e.g. ../round3/physics-bridge.json)
now FAIL the canonical stale/fork gate below by design.
Exit 0 = pass. Sabotage mode mutates in-memory copies and requires
every mutation to be caught by its named gate (expected error
substring), not merely by some incidental check. 28 mutations:
Round 5 set of 26 plus Round 6 cycle24-work leak and
CCA_GAUGE-as-key quarantine.

Round 4 gates retained:
- http:// banned in ANY string; every "url" value anywhere in the
  pack (sources[], card primary/corroborating/additional) must be
  https:// (Round 3 missed additional_sources and non-url strings).
- Local-path leak banned in any string: /home/, workspace/, file://.
- Quarantine leak banned in any string: NQE, Theorem 8.7 (incl.
  Thm 8.7).
- Distinct registrable domain (eTLD+1): briefing_card
  primary_source vs corroborating_source. Scope is deliberately
  that pair only: sources[] legitimately shares doi.org across
  10 of 15 entries, and card additional_sources[0] shares doi.org
  with the corroborating source, so a pairwise-distinct gate over
  sources[]/additional_sources would fail the canonical pack.
  sources[] is instead gated on unique URLs + https (above).

Round 6 gates added:
- Leak scan covers dict KEYS as well as string values (a leak or
  quarantined term used as a key previously escaped).
- Local-leak variants banned in any string/key: ~/ home-relative,
  /Users/, /tmp/, Windows drive paths (C:\\ or C:/), sandbox://,
  localhost / 127.0.0.1, and ../ traversal, on top of Round 4's
  /home/, workspace/, file://.
- CCA quarantine: CCA and CCA_GAUGE / CCA-GAUGE banned in any
  string/key, alongside NQE. Standalone "8.7" is also banned
  (section/result references such as "see 8.7"), with digit/dot
  guards so the legitimate DOI substring in
  10.1103/PhysRev.58.716 and decimals like 8.71 do not trip it.
- Canonical stale/fork lock: the top-level key set must be exactly
  the canonical set. Re-adding any stripped stale/fork field
  (_meta, pack, recommendation, integration_exact, schema_notes)
  or any other extra/missing top-level key fails, as does
  briefing_card.schema_notes. Round 4 deliberately passed the
  Round 3 source; Round 5 is canonical-only, so a forked or stale
  copy can no longer pass as the canonical pack. The Round 4
  recommendation-must-address-AI-026 check is kept underneath so
  that mutation is still caught by its original named gate too.
"""
import copy, hashlib, json, os, re, sys
from pathlib import Path
from urllib.parse import urlparse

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

# Two-level public suffixes common in source hosts; registrable
# domain is then the last three labels (e.g. st-andrews.ac.uk),
# otherwise the last two (arxiv.org, doi.org, stanford.edu).
TWO_LEVEL_SUFFIXES = {
    "ac.uk", "co.uk", "gov.uk", "org.uk", "me.uk", "net.uk",
    "edu.au", "com.au", "org.au", "net.au", "ac.nz", "co.nz",
    "org.nz", "ac.jp", "co.jp", "ac.kr", "co.kr", "com.br",
    "com.cn", "edu.cn", "com.tw", "edu.tw", "ac.in", "co.in",
    "com.mx", "com.ar", "co.za", "ac.za", "edu.sg", "com.sg",
    "edu.hk", "com.hk", "github.io", "gitlab.io",
}
LEAKS = [
    ("http:// URL", re.compile(r"http://", re.I)),
    ("local-path leak /home/", re.compile(r"/home/", re.I)),
    ("local-path leak workspace/", re.compile(r"workspace/", re.I)),
    ("local-path leak file://", re.compile(r"file://", re.I)),
    # Round 5 local-leak variants (each previously escaped).
    ("local-path leak ~/ home-relative",
     re.compile(r"(?<![\w])~/")),
    ("local-path leak /Users/", re.compile(r"/Users/")),
    ("local-path leak /tmp/", re.compile(r"/tmp/")),
    ("local-path leak Windows drive path",
     re.compile(r"\b[A-Za-z]:[\\/]")),
    ("local-path leak sandbox://", re.compile(r"sandbox://", re.I)),
    ("local-path leak localhost",
     re.compile(r"\blocalhost\b|127\.0\.0\.1", re.I)),
    ("local-path leak ../ traversal", re.compile(r"(?<![\w.])\.\./")),
    # Round 6: internal work-tree name and encoded/backslash/
    # env-var/root forms previously escaped every gate.
    ("local-path leak cycle24-work", re.compile(r"cycle24-work", re.I)),
    ("local-path leak encoded traversal",
     re.compile(r"%2e%2e(?:%2f|%5c|/|\\)|\.\.\\\\", re.I)),
    ("local-path leak env/root path",
     re.compile(r"\$\{?HOME\}?|(?<![\w])~[A-Za-z][\w-]*/|/(?:root|var|etc)/|\\\\[A-Za-z]")),
    ("quarantine leak NQE", re.compile(r"\bNQE\b", re.I)),
    # Round 5 CCA quarantine; [_-]GAUGE form included because
    # \bCCA\b alone does not match CCA_GAUGE (underscore is a
    # word character).
    ("quarantine leak CCA",
     re.compile(r"\bC[._ -]?C[._ -]?A(?:[._ -]?GAUGE)?\b", re.I)),
    ("quarantine leak Theorem 8.7",
     re.compile(r"\b(?:theorem|thm\.?)\s*[- ]?\s*8\.7\b", re.I)),
    # Standalone 8.7 (e.g. "see 8.7"); guards keep the DOI
    # substring 58.716, decimals like 8.71 and versions like
    # 1.8.7 legitimate.
    ("quarantine leak standalone 8.7",
     re.compile(r"(?<![\d.])8\.7(?!\d)")),
]
# Canonical stale/fork lock (Round 5): exact top-level key set of
# the canonical pack. Anything extra is a stale/fork field
# (_meta/pack/recommendation/integration_exact/schema_notes were
# stripped in Round 4); anything missing is a forked truncation.
CANONICAL_TOP_KEYS = {
    "briefing_card", "claims", "honesty_banner", "lab_theorems",
    "sections", "slug", "sources", "spelling_rule", "status",
    "title",
}

def all_strings(obj, path="$"):
    """Yield (json_path, string) for every string value AND every
    dict key in obj (Round 5: a leak/quarantined term used as a
    key must not escape the scan)."""
    if isinstance(obj, str):
        yield path, obj
    elif isinstance(obj, dict):
        for k, v in obj.items():
            yield f"{path}.__key__", k
            yield from all_strings(v, f"{path}.{k}")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from all_strings(v, f"{path}[{i}]")

def all_urls(obj, path="$"):
    """Yield (json_path, value) for every dict entry keyed 'url'."""
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k == "url":
                yield f"{path}.url", v
            yield from all_urls(v, f"{path}.{k}")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from all_urls(v, f"{path}[{i}]")

def registrable_domain(url):
    host = (urlparse(url).hostname or "").lower().rstrip(".")
    if host.startswith("www."):
        host = host[4:]
    labels = host.split(".")
    if len(labels) <= 2 or all(x.isdigit() for x in labels):
        return host
    if ".".join(labels[-2:]) in TWO_LEVEL_SUFFIXES:
        return ".".join(labels[-3:])
    return ".".join(labels[-2:])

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
    # Leak gates over every string in the pack, wherever it sits.
    for path, val in all_strings(pack):
        for label, pat in LEAKS:
            if pat.search(val):
                errs.append(f"{label} at {path}: {val[:80]!r}")
    for path, val in all_urls(pack):
        if not isinstance(val, str) or not re.match(r"https://\S+$", val):
            errs.append(f"non-https url at {path}: {val!r}")
    # Canonical stale/fork lock: exact top-level key set, and no
    # stripped schema_notes back inside the card.
    top = set(pack)
    if top != CANONICAL_TOP_KEYS:
        errs.append(
            "canonical stale/fork top-level keys: "
            f"extra={sorted(top - CANONICAL_TOP_KEYS)} "
            f"missing={sorted(CANONICAL_TOP_KEYS - top)}")
    if "schema_notes" in (pack.get("briefing_card") or {}):
        errs.append(
            "canonical stale/fork briefing_card.schema_notes present")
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
    pd, cd = registrable_domain(pu), registrable_domain(cu)
    if not pd or pd == cd:
        errs.append(
            "card primary/corroborating registrable domains not "
            f"distinct: {pd!r} vs {cd!r} ({pu} / {cu})")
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
    if "recommendation" in pack and \
            "AI-026" not in json.dumps(pack.get("recommendation", {})):
        errs.append("recommendation must address AI-026 explicitly")
    return errs

def sabotage(pack):
    muts = {}
    def mut(name, fn, expect):
        p = copy.deepcopy(pack); fn(p); muts[name] = (p, expect)
    mut("title respelled to Rigour",
        lambda p: p.update(title="Rigour Scales With the Audience"),
        "title !=")
    mut("honesty label dropped",
        lambda p: p["lab_theorems"][0].update(human_refereed=True),
        "human_refereed not False")
    mut("experiment invented",
        lambda p: p["sections"][7]["paragraphs"][0].update(
            text=p["sections"][7]["paragraphs"][0]["text"] +
            " Experiments were done for them."),
        "banned overclaim pattern")
    mut("source ref broken",
        lambda p: p["claims"][4].update(source_ids=["SRC-NOPE"]),
        "bad source SRC-NOPE")
    mut("section dropped",
        lambda p: p.update(sections=p["sections"][:-1]),
        "sections must be numbered")
    mut("lab title altered",
        lambda p: p["lab_theorems"][3].update(title="Residual Bypass"),
        "lab mapping mismatch")
    mut("Rigor leaked into body",
        lambda p: p["sections"][0]["paragraphs"][0].update(
            text="Rigor " + p["sections"][0]["paragraphs"][0]["text"]),
        "Rigor leaked into body")
    mut("card id forced to AI-026",
        lambda p: p["briefing_card"].update(id="AI-026"),
        "card id must not be an AI-### id")
    mut("card status peer-reviewed",
        lambda p: p["briefing_card"].update(status="peer-reviewed"),
        "card status must not reuse AI status enum")
    mut("factual claim unsourced",
        lambda p: p["claims"][4].update(source_ids=[]),
        "unsourced")
    mut("coverage gutted (Noether removed)",
        lambda p: p["sections"].__setitem__(2, {
            "n": 3, "heading": "Symmetry",
            "paragraphs": [{"text": "rigour assumption consequence "
                            "experiment falsifier causality",
                            "claim_ids": []}]}),
        "coverage keyword missing: Noether")
    # Round 4 gates. Each mutation sits where Round 3 was blind
    # (additional_sources, non-body strings, same-host/different-
    # path), so only the new gate can catch it.
    mut("http:// source url (sources[0])",
        lambda p: p["sources"][0].update(
            url=p["sources"][0]["url"].replace("https://", "http://", 1)),
        "http:// URL at $.sources[0].url")
    mut("http:// card additional_source url",
        lambda p: p["briefing_card"]["additional_sources"][0].update(
            url=p["briefing_card"]["additional_sources"][0]["url"]
            .replace("https://", "http://", 1)),
        "http:// URL at $.briefing_card.additional_sources[0].url")
    mut("http:// in section text string",
        lambda p: p["sections"][0]["paragraphs"][0].update(
            text=p["sections"][0]["paragraphs"][0]["text"] +
            " See http://example.org/bridge."),
        "http:// URL at $.sections[0].paragraphs[0].text")
    mut("local-path /home/ in honesty_banner string",
        lambda p: p.update(
            honesty_banner=p["honesty_banner"] +
            " Draft: /home/jake/notes.md."),
        "local-path leak /home/ at $.honesty_banner")
    mut("local-path workspace/ in card caveats string",
        lambda p: p["briefing_card"].update(
            caveats=p["briefing_card"]["caveats"] +
            " See workspace/commercial/mathnet/notes.md."),
        "local-path leak workspace/ at $.briefing_card.caveats")
    mut("local-path file:// in claim text string",
        lambda p: p["claims"][0].update(
            text=p["claims"][0]["text"] + " file:///tmp/bridge.json"),
        "local-path leak file:// at $.claims[0].text")
    mut("quarantine NQE in section text string",
        lambda p: p["sections"][0]["paragraphs"][0].update(
            text=p["sections"][0]["paragraphs"][0]["text"] +
            " Compare the NQE programme."),
        "quarantine leak NQE at $.sections[0].paragraphs[0].text")
    mut("quarantine Theorem 8.7 in lab source string",
        lambda p: p["lab_theorems"][0].update(
            source=p["lab_theorems"][0]["source"] + "; see Theorem 8.7"),
        "quarantine leak Theorem 8.7 at $.lab_theorems[0].source")
    mut("same-host corroborating (primary host, other path)",
        lambda p: p["briefing_card"]["corroborating_source"].update(
            url="https://arxiv.org/abs/0000.00000"),
        "registrable domains not distinct")
    mut("same registrable domain via subdomain corroborating",
        lambda p: p["briefing_card"]["corroborating_source"].update(
            url="https://export.arxiv.org/abs/0000.00000"),
        "registrable domains not distinct")
    mut("stale recommendation re-added without AI-026",
        lambda p: p.update(recommendation={
            "primary": "Append to the AI milestones."}),
        "recommendation must address AI-026 explicitly")
    mut("duplicate source url in sources[]",
        lambda p: p["sources"][1].update(url=p["sources"][0]["url"]),
        "duplicate source urls")
    # Round 6 gates (23 -> 26). Each mutation is a form the
    # Round 4 checker passed: a home-relative local path (no
    # /home/, workspace/ or file:// substring), the CCA_GAUGE
    # quarantine form, and a re-added stale/fork integration field
    # carrying the old 25-mount separate-file instruction.
    mut("local-path ~/ home-relative variant in honesty_banner string",
        lambda p: p.update(
            honesty_banner=p["honesty_banner"] +
            " Draft: ~/notes/bridge.md."),
        "local-path leak ~/ home-relative at $.honesty_banner")
    mut("quarantine CCA_GAUGE in section text string",
        lambda p: p["sections"][0]["paragraphs"][0].update(
            text=p["sections"][0]["paragraphs"][0]["text"] +
            " Compare the CCA_GAUGE programme."),
        "quarantine leak CCA at $.sections[0].paragraphs[0].text")
    mut("canonical stale/fork integration_exact re-added",
        lambda p: p.update(integration_exact={
            "mount": "separate physics-briefings file, 25 milestones"}),
        "canonical stale/fork top-level keys: "
        "extra=['integration_exact']")
    # Round 6 (26 -> 28): internal tree path, and quarantine as key.
    mut("local-path cycle24-work in honesty_banner string",
        lambda p: p.update(honesty_banner=p["honesty_banner"] +
            " Draft: cycle24-work/v44-audit/notes.md."),
        "local-path leak cycle24-work at $.honesty_banner")
    mut("quarantine CCA_GAUGE as dict key",
        lambda p: p["briefing_card"].update(CCA_GAUGE="programme"),
        "quarantine leak CCA at $.briefing_card.__key__")
    bad = []
    for name, (p, expect) in muts.items():
        errs = check(p)
        hit = next((e for e in errs if expect in e), None)
        if hit is None:
            bad.append(f"{name} (expected {expect!r}, got {errs})")
        else:
            print(f"  sabotage caught: {name} -> {hit[:160]}")
    return bad, len(muts)

def main():
    args = [a for a in sys.argv[1:] if a != "--sabotage"]
    path = Path(args[0]) if args else Path(__file__).with_name(
        "physics-bridge.json")
    raw = path.read_bytes()
    pack = json.loads(raw.decode("utf-8"))
    errs = check(pack)
    if errs:
        print("FAIL"); [print(" -", e) for e in errs]; return 1
    card = pack.get("briefing_card", {})
    pd = registrable_domain((card.get("primary_source") or {}).get("url", ""))
    cd = registrable_domain(
        (card.get("corroborating_source") or {}).get("url", ""))
    print(f"PASS {os.path.relpath(path)} sha256={hashlib.sha256(raw).hexdigest()}: "
          f"title exact, {len(pack['sections'])} sections, "
          f"{len(pack['claims'])} claims, "
          f"{len(pack['sources'])} sources, "
          f"{len(pack['lab_theorems'])} lab theorems, "
          f"{sum(1 for _ in all_strings(pack))} strings leak-scanned, "
          f"card domains {pd} != {cd}")
    if "--sabotage" in sys.argv:
        bad, n_mut = sabotage(pack)
        if bad:
            print("SABOTAGE FAIL, uncaught:", bad); return 1
        print(f"SABOTAGE PASS: all {n_mut} mutations caught by named gate")
    return 0

if __name__ == "__main__":
    sys.exit(main())
