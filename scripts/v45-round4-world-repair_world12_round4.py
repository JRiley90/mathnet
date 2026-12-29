#!/usr/bin/env python3
"""MATHNET v45 Round4 WORLD surgical repair (deterministic, £0, no model edit).

Reads Round3 world12-records-round3.json + the Lean pregate stdout
(v44-audit/round2/lean-pregate-stdout.txt: 12 declarations, #check exact
kernel types, #print axioms all [propext, Classical.choice, Quot.sound]).
Writes beside this script only:
  world12-records-round4.json, lean-pregate-stdout-pin.txt (verbatim copy),
  byte-ledger-round4.json (refreshed minified draft_bytes per record).

Fixes: formal_statement_draft placeholder -> exact kernel type verbatim from
the pregate stdout (line breaks and @-prefix exactly as printed); axiom
PENDING -> pregate-passed (admission replay still owed, stated); Mathlib
docs PENDING fetch -> fetch-verified 2026-12-25 (per-record note below is
exact about whether the declaration name itself appeared in fetched text);
stale v44 admission/world provenance -> v45; astral-plane glyphs
(U+1D53C expectation, U+1D4DD nhds-script, U+1D55C double-struck k) outside
formal_statement_draft -> BMP/ASCII equivalents E / nhds / k, because the
4-byte UTF-8 forms mojibake downstream as eth (U+00F0) + C1 controls
(MN-THM-000092/000093, Gemini Round3 blocker 2). The verbatim formal type
keeps its astral k (Hahn-Banach) -- exactness there is the gate; integrator
must verify astral rendering / numeric-reference encoding at build.
SLLN corroborator (MIT, real iid) remains narrower than the Banach pairwise
declaration; boundary_scope discloses it -- no reputable Banach-form
corroborator found 2026-12-25, not downgraded to a weak source.
Still DRAFT_PREP_NOT_ADMITTED, human_review_status unreviewed.
"""
import hashlib, json, pathlib, re

HERE = pathlib.Path(__file__).resolve().parent
CYCLE = HERE.parent.parent
SRC = CYCLE / "v45-round3/world-checker/world12-records-round3.json"
LEAN = CYCLE / "v44-audit/round2/lean-pregate-stdout.txt"
PROJ = CYCLE / "v45-round2/schema-byte-projection.json"
OUT = HERE / "world12-records-round4.json"
PIN = HERE / "lean-pregate-stdout-pin.txt"
LEDGER = HERE / "byte-ledger-round4.json"
AXIOMS = "[propext, Classical.choice, Quot.sound]"

# Mathlib docs fetch 2026-12-25 (browser.open full-text). Value = exact note.
# "name in fetched text" only where the declaration name literally appeared;
# fetched doc text omits most theorem signatures, so three records say so.
MATHLIB_FETCH = {
 "halting-problem-undecidability": "declaration name + statement in fetched text",
 "abel-ruffini-criterion-one-direction": "declaration name in fetched main-results text",
 "galois-correspondence": "module page fetched; declaration name not in fetched text (signatures omitted), pinned-source grep + pregate type are authority",
 "central-limit-theorem-iid": "declaration name (short form) + CLT statement in fetched text",
 "strong-law-of-large-numbers": "declaration name + pairwise/Banach statement in fetched text",
 "hahn-banach-normed-extension": "declaration name + norm-preserving statement in fetched text",
 "stone-weierstrass-real": "module page fetched, compact separates-points statement in fetched text; declaration name not in fetched text (signatures omitted), pinned-source grep + pregate type are authority",
 "tychonoff-product-compactness": "declaration name + arbitrary-product statement in fetched text",
 "holomorphic-implies-analytic": "module page fetched, analyticity statements in fetched text; declaration name not in fetched text (signatures omitted), pinned-source grep + pregate type are authority",
 "stirling-formula": "factorial Stirling statement in fetched text (short declaration name referenced)",
 "irrationality-of-pi": "declaration name in fetched text",
 "minkowski-convex-body": "short declaration name + strict-measure context in fetched text",
}

def parse_lean(text):
    """decl -> (exact #check type block verbatim, axioms line verbatim)."""
    out, lines, i = {}, text.splitlines(), 0
    while i < len(lines):
        m = re.match(r"^'(.+)' depends on axioms: (.*)$", lines[i])
        if m:
            raise SystemExit(f"axiom line without type block at {i}")
        # type block: lines until the matching depends-on-axioms line
        start = i
        while i < len(lines) and not re.match(r"^'.+' depends on axioms:", lines[i]):
            i += 1
        if i >= len(lines):
            raise SystemExit("unterminated type block")
        m = re.match(r"^'(.+)' depends on axioms: (.*)$", lines[i])
        decl, ax = m.group(1), m.group(2)
        # axioms list may wrap onto following indented lines
        while not ax.rstrip().endswith("]"):
            i += 1
            ax += "\n" + lines[i]
        out[decl] = ("\n".join(lines[start:i - (ax.count(chr(10)))]), ax)
        i += 1
    return out

def fix_strings(o, in_formal=False):
    if isinstance(o, str):
        s = o
        s = s.replace("(v44 admission)", "(v45 admission)")
        s = s.replace("(v44 world-12 prep prerequisite)",
                      "(v45 world-12 prep prerequisite)")
        s = s.replace("v44 world pack", "v45 world pack")
        if not in_formal:
            s = s.replace("\U0001d53c", "E")          # expectation
            s = s.replace("\U0001d4dd \u03bc[X 0]", "nhds (\u03bc[X 0])")
            s = s.replace("\U0001d4dd", "nhds")
            s = s.replace("\U0001d55c", "k")          # scalar field
        return s
    if isinstance(o, dict):
        return {k: fix_strings(v, in_formal or k == "formal_statement_draft")
                for k, v in o.items()}
    if isinstance(o, list):
        return [fix_strings(v, in_formal) for v in o]
    return o

def main():
    lean_bytes = LEAN.read_bytes()
    lean_sha = hashlib.sha256(lean_bytes).hexdigest()
    types = parse_lean(lean_bytes.decode("utf-8"))
    assert len(types) == 12, sorted(types)
    for decl, (_, ax) in types.items():
        assert ax.replace("\n", " ").split() == \
            "[propext, Classical.choice, Quot.sound]".split(), (decl, ax)
    d = json.loads(SRC.read_text(encoding="utf-8"))
    assert len(d["records"]) == 12
    d["pack"] = "MATHNET v45 Round4 WORLD — world 12 draft records (surgical repair)"
    d["date"] = "2026-12-25"
    d["status"] = ("DRAFT ONLY — model not edited; no record admitted; axiom pregate "
                   "standard 12/12 (lean pin), admission replay owed")
    d.pop("round3_repair_note", None)
    d["round4_repair_note"] = (
        "Formal types verbatim from v44-audit/round2/lean-pregate-stdout.txt "
        f"(sha256 {lean_sha}; copy lean-pregate-stdout-pin.txt); axioms standard "
        "12/12 pregate, admission replay owed. Mathlib docs fetch-verified "
        "2026-12-25. v44 provenance -> v45. Astral glyphs outside formal type "
        "-> E/nhds/k (4-byte mojibake fix, THM-092/093). Still DRAFT, not admitted.")
    for r in d["records"]:
        lid, decl = r["legacy_id"], r["declaration"]["mathlib_declaration"]
        assert decl in types, (lid, decl)
        exact, _ = types[decl]
        r = fix_strings(r)
        # fix_strings rebuilt the dict; put it back in the list
        d["records"][d["records"].index(
            next(x for x in d["records"] if x["legacy_id"] == lid))] = r
        r["formal_statement_draft"] = exact
        r["declaration"]["verified"] = (
            "grep-verified in pinned Mathlib source on disk at "
            "fc4f59e577feb1a4956671bc04ac18aaaf8cd842 (24 Dec 2026); exact kernel "
            "type + #print axioms in lean-pregate-stdout.txt "
            f"(sha256 {lean_sha}), axioms {AXIOMS}, no sorryAx; admission "
            "VerifyClassics replay still owed")
        r["formal_proof_stub"]["verification_status"] = \
            "PREGATE_AXIOM_CHECK_PASSED_NOT_ADMITTED"
        r["formal_proof_stub"]["axioms_used"] = (
            f"{AXIOMS} (lean-pregate-stdout.txt sha256 {lean_sha}; no sorryAx; "
            "admission replay owed)")
        r["proof"]["evidence_projection"]["formal_lean_verification"] = (
            "pregate passed: exact kernel type + #print axioms standard-only at "
            "fc4f59e (lean-pregate-stdout.txt); admission VerifyClassics replay owed")
        if r["evidence_projection_if_admitted"].get("L3", "").startswith("present iff"):
            r["evidence_projection_if_admitted"]["L3"] = \
                "present (axiom pregate passed; admission replay owed)"
        r["sources"][0]["verified_live"] = (
            "2026-12-25 fetch-verified (Mathlib docs page opened full-text): "
            + MATHLIB_FETCH[lid]
            + "; declaration+line grep-verified in pinned source fc4f59e; "
              "docs are current Mathlib, pinned source is authority for the pin")
        r["admission_gates"][0] = (
            "Admission replay: VerifyClassics example := @decl + #print axioms "
            "subset of {propext, Classical.choice, Quot.sound} at fc4f59e "
            "(pregate already passed 12/12, lean-pregate-stdout.txt; replay at "
            "integration still owed, astral formal glyph rendering checked)")
        r["admission_gates"][1] = (
            "both source URLs fetch-verified 2026-12-25 (Mathlib docs + "
            "corroborator); re-verify live at admission; 2 distinct parties "
            "in status_sources")
    blob = json.dumps(d, ensure_ascii=False)
    assert "v44 admission" not in blob and "v44 world" not in blob
    assert "PENDING" not in blob, [s for s in blob.split('"') if "PENDING" in s][:3]
    assert "integrator: replace" not in blob
    OUT.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n",
                   encoding="utf-8")
    PIN.write_bytes(lean_bytes)
    # refreshed byte ledger: draft_bytes = minified record bytes (Round2 def)
    old = {x["legacy_id"]: x["draft_bytes"]
           for x in json.loads(PROJ.read_text())["world12_draft_records"]}
    rows = []
    for r in d["records"]:
        n = len(json.dumps(r, ensure_ascii=False,
                           separators=(",", ":")).encode())
        rows.append({"legacy_id": r["legacy_id"], "id_proposed": r["id_proposed"],
                     "draft_bytes_round2_projection": old[r["legacy_id"]],
                     "draft_bytes_round4": n,
                     "formal_statement_draft_bytes":
                         len(r["formal_statement_draft"].encode())})
    ledger = {
        "pack": "MATHNET v45 Round4 WORLD byte ledger (refreshed, not estimated)",
        "date": "2026-12-25",
        "method": "draft_bytes = len(json.dumps(record, ensure_ascii=False, "
                  "separators=(',',':')).encode()) -- same definition as "
                  "v45-round2/schema-byte-projection.json world12_draft_records, "
                  "whose Round2 sizes were stale for Round3/4 records",
        "world12_draft_records": rows,
        "world12_draft_total_bytes_round2_projection": sum(old.values()),
        "world12_draft_total_bytes_round4": sum(x["draft_bytes_round4"] for x in rows),
        "formal_statement_draft_total_bytes":
            sum(x["formal_statement_draft_bytes"] for x in rows),
        "records_file": OUT.name,
        "records_file_bytes": len(OUT.read_bytes()),
        "records_file_sha256": hashlib.sha256(OUT.read_bytes()).hexdigest(),
        "lean_pregate_stdout": "v44-audit/round2/lean-pregate-stdout.txt",
        "lean_pregate_stdout_sha256": lean_sha,
        "note": "Schema projection file itself is outside this leg's scope; "
                "integrator/schema leg must consume these refreshed sizes. "
                "build_schema_measured rerun on Round4 records is in this "
                "directory (schema-measured-round4.json).",
    }
    LEDGER.write_text(json.dumps(ledger, ensure_ascii=False, indent=1) + "\n",
                      encoding="utf-8")
    print(f"wrote {OUT.name} records=12 bytes={len(OUT.read_bytes())} "
          f"sha256={ledger['records_file_sha256']}")
    print(f"draft_total round2proj={ledger['world12_draft_total_bytes_round2_projection']} "
          f"round4={ledger['world12_draft_total_bytes_round4']} "
          f"formal_total={ledger['formal_statement_draft_total_bytes']}")

if __name__ == "__main__":
    main()
