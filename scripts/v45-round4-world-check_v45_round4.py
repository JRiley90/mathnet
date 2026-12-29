#!/usr/bin/env python3
"""MATHNET v45 Round4 WORLD deterministic checker (world + lab + schema + lean pin + byte ledger).
Deterministic: sorted errors/output, no timestamps, no randomness, no dict-order
dependence. Hash-pinned inputs (world round4 / lab round3 / schema projection /
round3 provenance / lean pregate pin). Round4 gates: formal_statement_draft
== exact kernel type verbatim from lean pin (no placeholder), no PENDING,
no stale v44 admission/world provenance, mojibake incl. eth U+00F0 (the
4-byte UTF-8 mojibake lead byte, Gemini blocker 2 -- round3 scanned only
capital Eth U+00D0) and C1 controls U+0080-U+009F, no astral glyphs in
world outside formal_statement_draft, BANNED quarantine on lab AND world,
refreshed byte ledger recomputed from records.
Usage: check_v45_round4.py [--sabotage]"""
import copy, hashlib, json, pathlib, re, sys
import xml.etree.ElementTree as ET
from urllib.parse import urlparse
HERE = pathlib.Path(__file__).resolve().parent
CYCLE = HERE.parent.parent
ROUND2 = CYCLE / "v45-round2"
MODEL = HERE / "../../../model/mathnet-model-v1.json"
PINS = {  # sha256 of exact input bytes; update only with a recorded repair
 "world12-records-round4.json": "f97957ee7195194c0223ffc36656a20a3d63595f69c66521702ba193bfad50b9",
 "lab-3102-3119-round3.json": "d1ab267ae1df13b02b362f0db1ccb8a1d0cc16ad3725380c6cb3cd492eb9653c",
 "schema-byte-projection.json": "f46e0b0615a5f2e4e06f90f5eb642b33120f743b971867a46727ad467c38da5e",
 "world12-records-round3.json(round3-provenance)": "8a775ab8fb18c2e66faab63ef1eebdba224d6267b268f7e53f1b825e7de0ae80",
 "lean-pregate-stdout-pin.txt": "2bd8a28de3b49192fba37159c4c9bf1145591314875c9a22ad52f76fd9c4b69b",
}
BANNED = [r"\bNQE\b", r"Theorem\s+8\.7\b"]
BADGE_BANNED = ["Independent proof route", "Second proof route recorded",
                "Independently re-checked (machine - L4)"]
WEAK_DOMAINS = {"wikipedia.org", "wikimedia.org", "libretexts.org", "ncatlab.org",
                "stackexchange.com", "quora.com", "chegg.com", "coursehero.com",
                "brainly.com", "academia.edu"}
WEAK_PARTY = re.compile(r"wikipedia|libretexts|\bnlab\b", re.I)
MULTI_SUFFIX = {"github.io", "ac.uk", "co.uk", "org.uk", "edu.au", "ac.nz", "co.jp"}
MOJIBAKE = ["\ufffd", "Ã", "â€", "Â", "Ð", "ð", "Ñ", "â€™", "â€œ", "Ã©", "Ã¨"]  # ð U+00F0: 4-byte UTF-8 mojibake lead (round3 had only Ð U+00D0)
TITLE_SCOPE = {  # legacy_id -> substrings (lowercase) the scoped title must carry
 "halting-problem-undecidability": ["computability"],
 "abel-ruffini-criterion-one-direction": ["one direction"],
 "galois-correspondence": ["finite-dimensional"],
 "central-limit-theorem-iid": ["iid", "variance", "convergence in distribution"],
 "strong-law-of-large-numbers": ["almost-sure", "pairwise", "identically distributed", "integrable"],
 "hahn-banach-normed-extension": ["norm"],
 "stone-weierstrass-real": ["compact", "real", "separates points"],
 "tychonoff-product-compactness": ["arbitrary", "compact"],
 "holomorphic-implies-analytic": ["open"],
 "stirling-formula": ["asymptotic"],
 "irrationality-of-pi": ["irrationality"],
 "minkowski-convex-body": ["strict", "measure", "lattice"],
}
def registrable(host):
    p = [x for x in host.lower().split(".") if x]
    if len(p) >= 3 and ".".join(p[-2:]) in MULTI_SUFFIX: return ".".join(p[-3:])
    return ".".join(p[-2:]) if len(p) >= 2 else host.lower()
def strings(o, path=""):
    if isinstance(o, str): yield path, o
    elif isinstance(o, dict):
        for k in sorted(o): yield from strings(o[k], f"{path}/{k}")
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from strings(v, f"{path}[{i}]")
def parse_lean(text):
    out, lines, i = {}, text.splitlines(), 0
    while i < len(lines):
        start = i
        while i < len(lines) and not re.match(r"^'.+' depends on axioms:", lines[i]): i += 1
        m = re.match(r"^'(.+)' depends on axioms: (.*)$", lines[i]); decl, ax = m.group(1), m.group(2)
        while not ax.rstrip().endswith("]"): i += 1; ax += "\n" + lines[i]
        out[decl] = ("\n".join(lines[start:i - ax.count(chr(10))]), ax); i += 1
    return out
def validate(world, lab, proj, model, lean_text="", ledger=None):
    e = []
    for name, obj in (("world", world), ("lab", lab), ("schema", proj)):
        for path, s in strings(obj):
            for m in MOJIBAKE:
                if m in s: e.append(f"{name} mojibake {m!r} at {path}")
            if any(ord(c) < 32 and c not in "\n\t" for c in s):
                e.append(f"{name} control-char at {path}")
            for c in sorted({c for c in s if 0x80 <= ord(c) <= 0x9f}):
                e.append(f"{name} mojibake C1 U+{ord(c):04X} at {path}")
    recs = world.get("records", [])
    if len(recs) != 12: e.append("world count !=12")
    legacy_model = {t["legacy_id"] for t in model["theorems"]}
    titles_model = {t["title"].lower() for t in model["theorems"]}
    seen_legacy, seen_src, seen_title = set(), set(), set()
    for r in sorted(recs, key=lambda x: x.get("legacy_id", "")):
        lid = r.get("legacy_id", "?")
        if lid in seen_legacy: e.append(f"{lid} duplicate legacy_id")
        seen_legacy.add(lid)
        if lid in legacy_model: e.append(f"{lid} collision with model")
        if r.get("title", "").lower() in titles_model: e.append(f"{lid} title dup with model")
        if r.get("title", "").lower() in seen_title: e.append(f"{lid} duplicate title")
        seen_title.add(r.get("title", "").lower())
        if r.get("status") != "DRAFT_PREP_NOT_ADMITTED": e.append(f"{lid} admitted early")
        if r.get("human_review_status") != "unreviewed": e.append(f"{lid} human review")
        for need in TITLE_SCOPE.get(lid, []):
            if need not in r.get("title", "").lower():
                e.append(f"{lid} title-scope missing {need!r}")
        srcs = r.get("sources", [])
        if len(srcs) != 2: e.append(f"{lid} source count !=2")
        parties = [s.get("source_party", "") for s in srcs]
        if len(set(parties)) != len(parties): e.append(f"{lid} same source_party")
        domains = []
        for s in srcs:
            if s.get("id_proposed") in seen_src: e.append(f"{lid} duplicate source id {s.get('id_proposed')}")
            seen_src.add(s.get("id_proposed"))
            u = urlparse(s.get("source_url", ""))
            if u.scheme != "https": e.append(f"{lid} non-https source {s.get('source_url')}")
            dom = registrable(u.hostname or "")
            domains.append(dom)
            if dom in WEAK_DOMAINS: e.append(f"{lid} weak-source domain {dom}")
            if WEAK_PARTY.search(s.get("source_party", "")): e.append(f"{lid} weak-source party {s.get('source_party')}")
            if s.get("supports_theorems") != [r.get("id_proposed")]:
                e.append(f"{lid} source supports_theorems mismatch")
        if len(set(domains)) != len(domains):
            e.append(f"{lid} source domain collision {sorted(domains)}")
        if len(srcs) == 2 and "fetch-verified" not in srcs[1].get("verified_live", ""):
            e.append(f"{lid} corroborator not fetch-verified")
        for d in r.get("definitions", []):
            if d.get("source_id_proposed") not in {s.get("id_proposed") for s in srcs}:
                e.append(f"{lid} definition source ref dangling")
        if len(r.get("proof", {}).get("steps", [])) < 2: e.append(f"{lid} proof steps")
        blob = json.dumps(r, ensure_ascii=False, sort_keys=True)
        for pat in BANNED:
            if re.search(pat, blob): e.append(f"{lid} banned {pat}")
        for blab in r.get("badgeLabels_proposed", []):
            if blab in BADGE_BANNED: e.append(f"{lid} banned badge {blab}")
        formal = r.get("formal_statement_draft", "")
        if "example :=" in formal or "integrator: replace" in formal or "placeholder" in formal.lower():
            e.append(f"{lid} formal placeholder-return")
        decl = r.get("declaration", {}).get("mathlib_declaration", "")
        pin = parse_lean(lean_text).get(decl) if lean_text else None
        if pin is None: e.append(f"{lid} formal decl not in lean pin {decl}")
        elif formal != pin[0]: e.append(f"{lid} formal-type-mismatch vs stdout pin")
        elif pin[1].replace("\n", " ").split() != "[propext, Classical.choice, Quot.sound]".split():
            e.append(f"{lid} lean pin axioms non-standard")
        blob_noformal = json.dumps({k: v for k, v in r.items() if k != "formal_statement_draft"},
                                   ensure_ascii=False, sort_keys=True)
        if any(ord(c) > 0xffff for c in blob_noformal):
            e.append(f"{lid} astral glyph outside formal_statement_draft")
        if "PENDING" in blob: e.append(f"{lid} PENDING remains")
        if "v44 admission" in blob or "v44 world" in blob:
            e.append(f"{lid} stale-provenance v44 admission/world")
        if len(srcs) == 2 and "fetch-verified" not in srcs[0].get("verified_live", ""):
            e.append(f"{lid} mathlib source not fetch-verified")
    labels = [l for t in model["theorems"] for l in t.get("badgeLabels", [])]
    if labels.count("Multiple proof routes") != 31: e.append(f"badge Multiple={labels.count('Multiple proof routes')} !=31")
    if labels.count("Independent machine replay (L4)") != 4: e.append("badge L4 !=4")
    items = lab.get("items", [])
    if len(items) != 18: e.append("lab count !=18")
    if sorted(i.get("id", "") for i in items) != [f"RL-{n}" for n in range(106, 124)]:
        e.append("lab ids != RL-106..RL-123")
    for it in sorted(items, key=lambda x: x.get("id", "")):
        svg = it.get("figure", {}).get("svg", "")
        if not svg.isascii(): e.append(f"{it['id']} svg non-ascii/mojibake risk")
        try: ET.fromstring(svg)
        except Exception: e.append(f"{it['id']} svg xml")
        if it.get("verification", {}).get("human_refereed") is not False: e.append(f"{it['id']} refereed")
        if it.get("verification", {}).get("lean_bundle") != "none": e.append(f"{it['id']} lean claim")
    sp, shell, budget = proj["shell_projection"], proj["basis"]["v44_shell_bytes"], proj["basis"]["budget_bytes"]
    if sp["shell_without_slimming_range"] != [shell + 180000, shell + 205000]: e.append("projection shell range")
    if sp["shell_with_90k_slimming_range"][1] > budget: e.append("90k slimming still over budget")
    if proj["world12_draft_total_bytes"] != sum(x["draft_bytes"] for x in proj["world12_draft_records"]):
        e.append("world bytes sum")
    if sorted(x["legacy_id"] for x in proj["world12_draft_records"]) != sorted(seen_legacy):
        e.append("schema world legacy set != world records")
    lab_blob = json.dumps(lab, ensure_ascii=False, sort_keys=True)
    for pat in BANNED:
        if re.search(pat, lab_blob): e.append(f"lab banned {pat}")
    if ledger is not None:
        rows = {x["legacy_id"]: x for x in ledger.get("world12_draft_records", [])}
        for r in recs:
            n = len(json.dumps(r, ensure_ascii=False, separators=(",", ":")).encode())
            row = rows.get(r.get("legacy_id"), {})
            if row.get("draft_bytes_round4") != n:
                e.append(f"{r.get('legacy_id')} byte-ledger stale draft_bytes {row.get('draft_bytes_round4')} != {n}")
            if row.get("formal_statement_draft_bytes") != len(r.get("formal_statement_draft", "").encode()):
                e.append(f"{r.get('legacy_id')} byte-ledger stale formal bytes")
        if ledger.get("world12_draft_total_bytes_round4") != sum(
                len(json.dumps(r, ensure_ascii=False, separators=(",", ":")).encode()) for r in recs):
            e.append("byte-ledger total stale")
    return sorted(e)
def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
def check_pins(pins, actual):
    return sorted(f"hash-pin drift {k}" for k in sorted(pins) if pins[k] != actual.get(k))
def load_inputs():
    paths = {"world": HERE / "world12-records-round4.json",
             "lab": CYCLE / "v45-round3/lab/lab-3102-3119-round3.json",
             "schema": ROUND2 / "schema-byte-projection.json", "model": MODEL,
             "lean_pin": HERE / "lean-pregate-stdout-pin.txt",
             "ledger": HERE / "byte-ledger-round4.json"}
    actual = {"world12-records-round4.json": sha(paths["world"]),
              "lab-3102-3119-round3.json": sha(paths["lab"]),
              "schema-byte-projection.json": sha(paths["schema"]),
              "world12-records-round3.json(round3-provenance)":
                  sha(CYCLE / "v45-round3/world-checker/world12-records-round3.json"),
              "lean-pregate-stdout-pin.txt": sha(paths["lean_pin"])}
    pins = {k: v for k, v in PINS.items() if k in actual}
    objs = {k: json.loads(paths[k].read_text(encoding="utf-8"))
            for k in ("world", "lab", "schema", "model", "ledger")}
    objs["lean_text"] = paths["lean_pin"].read_text(encoding="utf-8")
    return paths, objs, pins, actual
def report(paths, objs, pins, actual):
    errs = sorted(validate(objs["world"], objs["lab"], objs["schema"], objs["model"], objs["lean_text"], objs["ledger"])
                  + check_pins(pins, actual))
    lines = [f"input {k} sha256={sha(paths[k])}" for k in sorted(paths)]
    lines += [f"pin {k} {'OK' if pins[k] == actual[k] else 'DRIFT'}" for k in sorted(pins)]
    lines.append("FAIL " + "; ".join(errs) if errs else
                 "PASS v45 round4 world: formal types verbatim vs lean pin (no placeholder), "
                 "https/no weak/fetch-verified both sources, scoped titles, distinct domains, "
                 "no eth/C1/astral-outside-formal mojibake, no stale v44 provenance, no PENDING, "
                 "BANNED lab+world clean, byte ledger refreshed, lab18 ASCII SVG, badge 31/4, pins OK")
    return lines, errs
def main():
    paths, objs, pins, actual = load_inputs()
    lines, errs = report(paths, objs, pins, actual)
    for l in lines: print(l)
    if "--sabotage" not in sys.argv or errs: return 1 if errs else 0
    world, lab, proj, model = objs["world"], objs["lab"], objs["schema"], objs["model"]
    lean_text, ledger = objs["lean_text"], objs["ledger"]
    by = {r["legacy_id"]: i for i, r in enumerate(world["records"])}
    cases = []
    def mut(name, fn):
        w, l, p, m, led = [copy.deepcopy(x) for x in (world, lab, proj, model, ledger)]
        fn(w, l, p, m, led)
        if not name.startswith("byte-ledger"):  # keep ledger fresh so the named gate is what fires
            rows = {x["legacy_id"]: x for x in led["world12_draft_records"]}
            for r in w["records"]:
                if r.get("legacy_id") in rows:
                    rows[r["legacy_id"]]["draft_bytes_round4"] = len(json.dumps(r, ensure_ascii=False, separators=(",", ":")).encode())
                    rows[r["legacy_id"]]["formal_statement_draft_bytes"] = len(r.get("formal_statement_draft", "").encode())
            led["world12_draft_total_bytes_round4"] = sum(len(json.dumps(r, ensure_ascii=False, separators=(",", ":")).encode()) for r in w["records"])
        errs2 = validate(w, l, p, m, lean_text, led)
        cases.append((name, bool(errs2), "; ".join(errs2[:3])))
    mut("world-drop-record", lambda w,l,p,m,led: w["records"].pop())
    mut("world-duplicate-legacy", lambda w,l,p,m,led: w["records"][1].update(legacy_id=w["records"][0]["legacy_id"]))
    mut("world-legacy-collision", lambda w,l,p,m,led: w["records"][0].update(legacy_id="primes"))
    mut("world-http-source", lambda w,l,p,m,led: w["records"][by["tychonoff-product-compactness"]]["sources"][1].update(source_url="http://faculty.etsu.edu/gardnerr/5210/notes/12-2.pdf"))
    mut("weak-source-wikipedia", lambda w,l,p,m,led: w["records"][by["central-limit-theorem-iid"]]["sources"][1].update(source_url="https://en.wikipedia.org/wiki/Central_Limit_Theorem", source_party="Wikipedia"))
    mut("weak-source-libretexts", lambda w,l,p,m,led: w["records"][by["stirling-formula"]]["sources"][1].update(source_url="https://chem.libretexts.org/x", source_party="LibreTexts"))
    mut("weak-source-nlab", lambda w,l,p,m,led: w["records"][by["stone-weierstrass-real"]]["sources"][1].update(source_url="https://ncatlab.org/nlab/show/x", source_party="nLab"))
    mut("world-same-source-party", lambda w,l,p,m,led: w["records"][0]["sources"][1].update(source_party=w["records"][0]["sources"][0]["source_party"]))
    mut("world-domain-collision-subdomains", lambda w,l,p,m,led: w["records"][0]["sources"][1].update(source_url="https://math.washington.edu/x", source_party="Other") or w["records"][0]["sources"][0].update(source_url="https://courses.cs.washington.edu/x"))
    mut("world-domain-collision-github-io", lambda w,l,p,m,led: w["records"][0]["sources"][1].update(source_url="https://leanprover-community.github.io/other"))
    mut("corroborator-not-fetch-verified", lambda w,l,p,m,led: w["records"][0]["sources"][1].update(verified_live="PENDING integrator fetch"))
    mut("duplicate-source-id", lambda w,l,p,m,led: w["records"][1]["sources"][0].update(id_proposed=w["records"][0]["sources"][0]["id_proposed"]))
    mut("mojibake-in-plain-idea", lambda w,l,p,m,led: w["records"][0].update(plain_big_idea="cafÃ© â€” broken"))
    mut("mojibake-in-lab-statement", lambda w,l,p,m,led: l["items"][0].update(statement=str(l["items"][0].get("statement","")) + " â€”"))
    mut("mojibake-in-schema", lambda w,l,p,m,led: p["shell_projection"].update(method="Ã©"))
    mut("title-scope-clt-variance", lambda w,l,p,m,led: w["records"][by["central-limit-theorem-iid"]].update(title="Central Limit Theorem (iid)"))
    mut("title-scope-minkowski-lattice", lambda w,l,p,m,led: w["records"][by["minkowski-convex-body"]].update(title="Minkowski's Convex Body Theorem"))
    mut("title-scope-stone-weierstrass", lambda w,l,p,m,led: w["records"][by["stone-weierstrass-real"]].update(title="Stone-Weierstrass Theorem (real)"))
    mut("title-scope-slln-pairwise", lambda w,l,p,m,led: w["records"][by["strong-law-of-large-numbers"]].update(title="Strong Law of Large Numbers"))
    mut("title-scope-abel-one-direction", lambda w,l,p,m,led: w["records"][by["abel-ruffini-criterion-one-direction"]].update(title="Abel-Ruffini Theorem"))
    mut("banned-quarantine-injected", lambda w,l,p,m,led: w["records"][0].update(informal_statement="NQE Theorem 8.7"))
    mut("superseded-badge-literal", lambda w,l,p,m,led: w["records"][0].update(badgeLabels_proposed=["Second proof route recorded"]))
    mut("badge-lock-count-drift", lambda w,l,p,m,led: [t.update(badgeLabels=[x for x in t["badgeLabels"] if x != "Multiple proof routes"]) for t in m["theorems"][:1]])
    mut("lab-svg-mojibake", lambda w,l,p,m,led: l["items"][0]["figure"].update(svg=l["items"][0]["figure"]["svg"].replace("Figure", "â€” Figure", 1)))
    mut("lab-svg-nonascii", lambda w,l,p,m,led: l["items"][0]["figure"].update(svg=l["items"][0]["figure"]["svg"].replace("Figure", "δ Figure", 1)))
    mut("lab-refereed-overclaim", lambda w,l,p,m,led: l["items"][0]["verification"].update(human_refereed=True))
    mut("projection-over-budget", lambda w,l,p,m,led: p["shell_projection"].update(shell_with_90k_slimming_range=[0, 9999999]))
    mut("world-admitted-early", lambda w,l,p,m,led: w["records"][0].update(status="ADMITTED"))
    mut("placeholder-return", lambda w,l,p,m,led: w["records"][0].update(formal_statement_draft="example := @ComputablePred.halting_problem  -- integrator: replace with exact kernel type"))
    mut("stale-provenance-v44-admission", lambda w,l,p,m,led: w["records"][0].update(levels_0_2_spec="Provenance 'authored from plain + main proof (v44 admission)'."))
    mut("formal-type-mismatch-vs-stdout-pin", lambda w,l,p,m,led: w["records"][10].update(formal_statement_draft="irrational_pi : Irrational Real.pi -- tampered"))
    mut("mojibake-eth-u00f0", lambda w,l,p,m,led: w["records"][by["strong-law-of-large-numbers"]].update(informal_statement="expectation \u00f0\u009d\u0093\u00bc[X_0]"))
    mut("mojibake-c1-control", lambda w,l,p,m,led: w["records"][by["hahn-banach-normed-extension"]].update(informal_statement="field \u009d k"))
    mut("astral-outside-formal", lambda w,l,p,m,led: w["records"][by["strong-law-of-large-numbers"]].update(informal_statement="expectation \U0001d53c[X_0]"))
    mut("banned-quarantine-in-lab", lambda w,l,p,m,led: l["items"][0].update(statement=str(l["items"][0].get("statement","")) + " NQE Theorem 8.7"))
    mut("mathlib-source-pending-fetch", lambda w,l,p,m,led: w["records"][0]["sources"][0].update(verified_live="PENDING integrator fetch"))
    mut("byte-ledger-stale-draft-bytes", lambda w,l,p,m,led: led["world12_draft_records"][0].update(draft_bytes_round4=8232))
    bad_pins = dict(pins); bad_pins[sorted(bad_pins)[0]] = "0" * 64
    pin_errs = check_pins(bad_pins, actual)
    cases.append(("hash-pin-drift", bool(pin_errs), "; ".join(pin_errs[:2])))
    r1, _ = report(paths, objs, pins, actual); r2, _ = report(paths, objs, pins, actual)
    shuffled = copy.deepcopy(world); shuffled["records"] = list(reversed(shuffled["records"]))
    det_ok = (r1 == r2 and validate(world, lab, proj, model, lean_text, ledger) == validate(shuffled, lab, proj, model, lean_text, ledger)
              and validate(world, lab, proj, model, lean_text, ledger) == validate(world, lab, proj, model, lean_text, ledger))
    cases.append(("nondeterminism-double-run-equality", det_ok,
                  "report x2 identical; validate x2 identical; reversed record order identical errors"))
    bad = []
    for name, caught, detail in cases:
        print(("PASS sabotage caught: " if caught else "FAIL sabotage MISSED: ") + name + (" — " + detail if detail else ""))
        if not caught: bad.append(name)
    print(f"SABOTAGE {len(cases)-len(bad)}/{len(cases)} named cases caught")
    return 1 if bad else 0
if __name__ == "__main__": sys.exit(main())
