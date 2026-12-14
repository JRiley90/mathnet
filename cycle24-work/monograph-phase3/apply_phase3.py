#!/usr/bin/env python3
"""Phase 3 (v32) source edits: Briefings/Learn monograph
mastheads (patched before U1 island extraction), mono.css
hairline restyle, version pins v31->v32, R49 guard.
Exact-once replacements; aborts on any mismatch."""
import pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent.parent

def sub(path, old, new, label):
    p = ROOT / path
    s = p.read_text(encoding="utf-8")
    assert s.count(old) == 1, f"{label}: count {s.count(old)} in {path}"
    p.write_text(s.replace(old, new), encoding="utf-8")
    print("OK", label)

# --- version pins ---
sub("model/build_prototype.py", 'OUT = "generated-prototype-v31.html"',
    'OUT = "generated-prototype-v32.html"', "OUT-v32")
sub("model/build_prototype.py", '_BUILD_MARKER = "v31-"',
    '_BUILD_MARKER = "v32-"', "MARKER-v32")
sub("model/test_prototype.py",
    'else str(_HERE / "generated-prototype-v31.html")',
    'else str(_HERE / "generated-prototype-v32.html")', "TEST-DEFAULT-v32")
sub("model/test_prototype.py", r"""r'content="(v31-[0-9a-f]{12})" />'""",
    r"""r'content="(v32-[0-9a-f]{12})" />'""", "TEST-MARKER-v32")
sub("cycle24-work/monograph-phase2/break_r48.py",
    '"model" / "generated-prototype-v31.html"',
    '"model" / "generated-prototype-v32.html"', "BREAK48-v32")

# --- Phase 3 mastheads, before U1 island extraction ---
phase3 = '''
# ---- Monograph Phase 3 (v32): Briefings + Learn restyle.
# Mastheads + model/data-derived ledger strips; entry and
# guide content unchanged (R18/R28c still guard it). Banzai
# out of masthead chrome; per-entry Banzai lines are R18
# content and stay. Patched here, before U1 island
# extraction, so both islands carry the mastheads.
_ai_years = [e["year"] for e in _ai]
patch_once(
    '<div class="ai-head"><span class="banzai-avatar" role="img" '
    'aria-label="Banzai, the MATHNET mascot"></span>'
    '<h2 class="section">AI/SI Breakthroughs</h2></div>',
    '<div class="mono-mast mono-mast-sub"><h2>Briefings</h2>'
    '<p class="mono-scope">AI/SI Breakthroughs: documented '
    'milestones in artificial intelligence, each with a primary '
    'source and an independent corroborating source. Historical '
    'record, not proofs — nothing here enters the Established '
    'collection.</p>'
    '<div class="mono-ledger">'
    f'<span><b>{len(_ai)}</b> documented milestones</span>'
    f'<span>{min(_ai_years)}–{max(_ai_years)}</span>'
    '<span>Primary + corroborating source per entry</span>'
    '<span>Not proofs</span></div></div>'
    '<h2 class="section">AI/SI Breakthroughs</h2>',
    "MONO3-BRIEFINGS-MAST")
patch_once(
    '<h2 class="block">Learn — The Beginner’s Guide '
    'to MATHNET &amp; Proofs</h2>',
    '<div class="mono-mast mono-mast-sub"><h2>Learn</h2>'
    '<p class="mono-scope">The Beginner’s Guide to MATHNET '
    '&amp; Proofs: how to use the archive, how to read '
    'mathematical statements and symbols, and how to build '
    'proofs yourself.</p>'
    '<div class="mono-ledger">'
    '<span><b>3</b> parts</span>'
    f'<span><b>{len(_lg.GLOSSARY)}</b> glossary entries</span>'
    f'<span><b>{_EST_COUNT}</b> Established theorems linked</span>'
    f'<span><b>{len(m["guided_paths"])}</b> guided paths</span>'
    '</div></div>'
    '<h2 class="block">Learn — The Beginner’s Guide '
    'to MATHNET &amp; Proofs</h2>',
    "MONO3-LEARN-MAST")
'''
sub("model/build_prototype.py",
    "# U1 islands: extract each secondary view's inner HTML",
    phase3 + "\n# U1 islands: extract each secondary view's inner HTML",
    "MONO3-PATCHES")

# --- mono.css Phase 3 hairline restyle ---
css = """
/* Phase 3 (v32): Briefings + Learn */
#view-ai h2.section,#view-learn h2.block{font-family:var(--serif)}
#view-ai h3,#view-learn h3.block,#view-learn h4.sub-block{font-family:var(--serif)}
#view-ai .ai-card{border:0;border-top:1px solid var(--line);border-radius:0;background:transparent;padding:22px 0;margin:0}
#view-ai .ai-year{font-family:var(--mono);color:var(--ink-dim);letter-spacing:.14em}
#view-ai .ai-status{border-radius:4px}
#view-ai .ai-legend{border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding:10px 0}
#view-ai .speech-bubble{border-radius:6px}
#view-learn .learn-nav{border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding:10px 0;margin:14px 0}
#view-learn h3.block{border-bottom:1px solid var(--line);padding-bottom:6px;margin-top:30px}
#view-learn table.evidence{border-collapse:collapse}
#view-learn table.evidence td,#view-learn table.evidence th{border-bottom:1px solid var(--line-soft);padding:8px 10px;text-align:left}
"""
p = ROOT / "model/mono.css"
s = p.read_text(encoding="utf-8")
assert "Phase 3 (v32)" not in s
p.write_text(s.rstrip("\n") + "\n" + css, encoding="utf-8")
print("OK MONO-CSS-PHASE3")

# --- R49 guard after R48 check ---
r49 = '''
    # --- R49: Monograph Phase 3 + Tier 2 figures (v32) ---
    r49_detail = []
    # Islands carry the mastheads (JSON-escaped quotes).
    _ai49 = re.search(r'id="data-ai">(.*?)</script>',
                      html_shipped, re.S)
    _learn49 = re.search(r'id="data-learn">(.*?)</script>',
                         html_shipped, re.S)
    _ai49t = json.loads(_ai49.group(1)) if _ai49 else ""
    _learn49t = json.loads(_learn49.group(1)) if _learn49 else ""
    if not _ai49t or not _learn49t:
        r49_detail.append("Briefings/Learn island absent")
    for _frag49, _why49 in (
            ('mono-mast mono-mast-sub"><h2>Briefings</h2>',
             "Briefings masthead"),
            ("documented milestones</span>", "Briefings ledger"),
            ("Not proofs</span>", "Briefings not-proofs label"),
            ('mono-mast mono-mast-sub"><h2>Learn</h2>',
             "Learn masthead"),
            ("glossary entries</span>", "Learn ledger")):
        if _frag49 not in _ai49t and _frag49 not in _learn49t:
            r49_detail.append(f"{_why49} absent")
    # Ledger counts derived from data files, not hardcoded.
    _ai_data49 = json.loads((_HERE / "ai-breakthroughs.json")
                            .read_text(encoding="utf-8"))
    if f"<b>{len(_ai_data49)}</b> documented milestones" \\
            not in _ai49t:
        r49_detail.append("Briefings count not data-derived")
    _yrs49 = [e["year"] for e in _ai_data49]
    if f"{min(_yrs49)}–{max(_yrs49)}" not in _ai49t:
        r49_detail.append("Briefings year range not derived")
    if f"<b>{len(model['theorems'])}</b> Established theorems linked" \\
            not in _learn49t:
        r49_detail.append("Learn Established count not derived")
    # No Banzai / observatory chrome in either masthead.
    for _name49, _txt49 in (("Briefings", _ai49t),
                            ("Learn", _learn49t)):
        _mast49 = _txt49[:_txt49.find("mono-ledger") + 400]
        if "banzai" in _mast49.lower():
            r49_detail.append(f"Banzai in {_name49} masthead")
        if "observatory" in _txt49.lower():
            r49_detail.append(f"observatory remnant in {_name49}")
    for _frag49, _why49 in (
            ('#view-ai .ai-card{border:0;border-top:1px solid',
             "Briefings hairline CSS"),
            ('#view-learn h3.block{border-bottom:1px solid',
             "Learn hairline CSS"),
            ('#view-ai h2.section,#view-learn h2.block'
             '{font-family:var(--serif)}', "serif titles CSS")):
        if _frag49 not in html_shipped:
            r49_detail.append(f"{_why49} absent")
    # Tier 2 figures: exact registry set + spot exact values.
    _tier2 = {"ivt", "rolle", "mvt", "squeeze", "evt",
              "fundamental-theorem-of-calculus",
              "bolzano-weierstrass", "completeness",
              "archimedean", "harmonic", "basel-problem"}
    _figm49 = re.search(r'var FIGURES = (\\[.*?\\]);\\n',
                        html_shipped, re.S)
    _figs49 = json.loads(_figm49.group(1)) if _figm49 else []
    _have49 = {f["theorem_legacy_id"] for f in _figs49}
    if not _tier2 <= _have49:
        r49_detail.append(f"Tier 2 figures missing {_tier2 - _have49}")
    if len(_figs49) != len(_have49):
        r49_detail.append("figure registry has duplicate ids")
    _cap49 = {f["theorem_legacy_id"]: f.get("caption", "")
              for f in _figs49}
    for _tid49, _val49 in (("ivt", "√2 ≈ 1.414"),
                           ("rolle", "c = 1"),
                           ("mvt", "secant slope is"),
                           ("evt", "M = 2"),
                           ("fundamental-theorem-of-calculus",
                            "F(2) − F(0) = 4"),
                           ("archimedean", "7 × ½ = 3.5 > 3"),
                           ("harmonic", "761/280"),
                           ("basel-problem", "π²/6 ≈ 1.6449")):
        if _val49 not in _cap49.get(_tid49, ""):
            r49_detail.append(f"{_tid49} exact value absent")
    check("R49 Monograph Phase 3 + Tier 2 figures (v32)",
          not r49_detail,
          "; ".join(r49_detail[:6]) if r49_detail else
          "Briefings/Learn mastheads + derived ledgers; "
          "hairline/serif CSS; no Banzai/observatory chrome; "
          "11 Tier 2 exact figures, registry "
          f"{len(_figs49)} unique")
'''
anchor = '''          "6 Tier 1 figures")'''
sub("model/test_prototype.py", anchor, anchor + "\n" + r49, "R49-GUARD")
print("ALL PHASE3 EDITS APPLIED")
