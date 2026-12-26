#!/usr/bin/env python3
"""R36 design-token inventory + strict gate for the v29a Part C theme system.

Classifies every colour literal as TOKEN or STRAY. TOKEN means exactly:
  - a custom-property declaration (--x: <colour>) at the TOP LEVEL of a
    :root / [data-theme=...] token block (per-declaration: a non-custom
    declaration on the same line or nested deeper is a STRAY);
  - a colour inside the JS CANVAS_THEME object (canvas cannot consume
    CSS variables; CANVAS_THEME only, no *PALETTE wildcard).
Colours inside @media print blocks are print-exempt (counted separately,
never strays). Everything else is STRAY: hardcoded hex/rgb/hsl/hwb/
oklch/lab/color()/color-mix() (numeric-channel syntax required, so JS
helpers like rgba(hex, a) are not false positives), CSS4 named colours
in colour-bearing declarations and SVG/JS assignments, var() fallbacks
(balanced-paren scan; functional and named fallbacks both caught), and
Lab quarantine violations (var(--cyan)/--phosphor/--glow-cyan/--line-glow
or currentColor on border/background inside Lab-scoped rules, including
multi-line selectors).

Allowlist: {(file, literal): {"count": N, "reason": ...}} — strict mode
subtracts at most N occurrences; extras FAIL. The compiled-HTML sweep
applies the same counted budget by literal value.

Sources include the base HTML template build_prototype.py starts from
(scanned as HTML: style/script blocks + inline style/SVG attributes).

Usage:
  python3 cycle24-work/token_inventory.py [--strict] [--json <path>]
  python3 cycle24-work/token_inventory.py --html <compiled.html> [--strict]
  python3 cycle24-work/token_inventory.py --self-test

Fail-closed (exit 2): any missing source, missing --html/--json argument,
unreadable file. --strict exits 1 on any unallowlisted stray.
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCES = [
    "model/cycle20.css",
    "model/build_prototype.py",
    "model/graph_v2.js",
    "model/boot_v28.js",
    "model/u1_shell.js",
    "model/detail_v20.js",
    "model/query_ui.js",
    "model/prefs_v28.js",
    "model/widgets.js",
    "model/graph_wiring.js",
    "model/learn_guide.py",
    "model/u2.css",
    "model/u2_shell.js",
    "model/obs.js",
    "model/mono.css",
    "model/mono.js",
    "model/sealed.css",
    "model/sealed_plates.js",  # sealed10: plate chrome JS, 19/19 sources
]
# Fix U1-3 (11 Dec 2026): the base template must live in the repo so CI
# checkouts can scan it; the your_files path exists only on this VM and
# made --strict FAIL-CLOSED (exit 2) anywhere else. Repo-local copy is
# byte-identical (SHA-256 27bc06eb...); legacy path kept as fallback.
TEMPLATE_REL = "cycle24-work/base-template/mathnet-mathematical-intelligence-network.html"
TEMPLATE_REL_LEGACY = "../../your_files/mathnet-mathematical-intelligence-network/mathnet-mathematical-intelligence-network.html"
TEMPLATE_NAME = "base-template/mathnet-mathematical-intelligence-network.html"

ALLOWLIST = {
    ("model/boot_v28.js", "#5b1414"): {"count": 1, "reason": "boot-fail banner fallback must render if stylesheets fail"},
    ("model/boot_v28.js", "#ffe9e9"): {"count": 1, "reason": "boot-fail banner fallback must render if stylesheets fail"},
    ("model/boot_v28.js", "#ff7b7b"): {"count": 1, "reason": "boot-fail banner fallback must render if stylesheets fail"},
    ("model/build_prototype.py", "#f4efe6"): {"count": 1, "reason": "theme-color must equal light --bg bone-shell token; meta/JS cannot use CSS var"},
    ("model/build_prototype.py", "#101216"): {"count": 1, "reason": "theme-color must equal dark-toggle plate token (--stage-bg/--code-bg); meta/JS cannot use CSS var"},
}

FUNC_COLOUR = re.compile(
    r"#[0-9a-fA-F]{3,8}\b|"
    r"(?:rgba?|hsla?|hwb)\(\s*(?:\d|\.\d|from\b)[^)]*\)|"
    r"(?:oklch|oklab|lab|lch|color-mix|color)\([^)]*\)", re.I)
NAMED = (
    "aliceblue|antiquewhite|aqua|aquamarine|azure|beige|bisque|black|"
    "blanchedalmond|blue|blueviolet|brown|burlywood|cadetblue|chartreuse|"
    "chocolate|coral|cornflowerblue|cornsilk|crimson|cyan|darkblue|"
    "darkcyan|darkgoldenrod|darkgray|darkgreen|darkgrey|darkkhaki|"
    "darkmagenta|darkolivegreen|darkorange|darkorchid|darkred|darksalmon|"
    "darkseagreen|darkslateblue|darkslategray|darkslategrey|darkturquoise|"
    "darkviolet|deeppink|deepskyblue|dimgray|dimgrey|dodgerblue|firebrick|"
    "floralwhite|forestgreen|fuchsia|gainsboro|ghostwhite|gold|goldenrod|"
    "gray|green|greenyellow|grey|honeydew|hotpink|indianred|indigo|ivory|"
    "khaki|lavender|lavenderblush|lawngreen|lemonchiffon|lightblue|"
    "lightcoral|lightcyan|lightgoldenrodyellow|lightgray|lightgreen|"
    "lightgrey|lightpink|lightsalmon|lightseagreen|lightskyblue|"
    "lightslategray|lightslategrey|lightsteelblue|lightyellow|lime|"
    "limegreen|linen|magenta|maroon|mediumaquamarine|mediumblue|"
    "mediumorchid|mediumpurple|mediumseagreen|mediumslateblue|"
    "mediumspringgreen|mediumturquoise|mediumvioletred|midnightblue|"
    "mintcream|mistyrose|moccasin|navajowhite|navy|oldlace|olive|"
    "olivedrab|orange|orangered|orchid|palegoldenrod|palegreen|"
    "paleturquoise|palevioletred|papayawhip|peachpuff|peru|pink|plum|"
    "powderblue|purple|rebeccapurple|red|rosybrown|royalblue|saddlebrown|"
    "salmon|sandybrown|seagreen|seashell|sienna|silver|skyblue|slateblue|"
    "slategray|slategrey|snow|springgreen|steelblue|tan|teal|thistle|"
    "tomato|turquoise|violet|wheat|white|whitesmoke|yellow|yellowgreen"
)
NAMED_RE = re.compile(r"\b(" + NAMED + r")\b", re.I)
COLOUR_DECL = re.compile(
    r"(color|background|background-color|border|border-color|border-top|"
    r"border-bottom|border-left|border-right|outline|outline-color|fill|"
    r"stroke|box-shadow|text-shadow|caret-color|accent-color|"
    r"scrollbar-color|stop-color)\s*:", re.I)
SVG_JS_NAMED = re.compile(
    r"(?:fill|stroke|stop-color|fillStyle|strokeStyle|shadowColor)\s*=\s*['\"]\s*(" + NAMED + r")\s*['\"]", re.I)
TOKEN_BLOCK_OPEN = re.compile(
    r"^\s*(?::root|\[data-theme[^\]]*\])(?:\s*,\s*(?::root|\[data-theme[^\]]*\]))*\s*\{")
CANVAS_OPEN = re.compile(r"CANVAS_THEME\s*=\s*\{")
PRINT_OPEN = re.compile(r"@media\s+print\b")
LAB_SELECTOR = re.compile(r"(#view-lab|\.lab[\w-]*|\.research-lab[\w-]*)\b")
LAB_BANNED_VAR = re.compile(r"var\(\s*--(cyan|phosphor|glow-cyan|line-glow)\b", re.I)
CURRENTCOLOR_BAD = re.compile(r"(border|background|outline)[\w-]*\s*:[^;{}]*currentColor", re.I)
CUSTOM_DECL = re.compile(r"^\s*--[\w-]+\s*:")


def iter_var_calls(line):
    """Yield (start, end, var_name, fallback_or_none) with balanced parens."""
    i = 0
    while True:
        m = re.search(r"var\(\s*(--[\w-]+)", line[i:], re.I)
        if not m:
            break
        s = i + m.start()
        j = i + m.end()
        depth = 1
        while j < len(line) and depth > 0:
            if line[j] == "(":
                depth += 1
            elif line[j] == ")":
                depth -= 1
            j += 1
        body = line[i + m.end():j - 1]
        fb = body.split(",", 1)[1].strip() if "," in body else None
        yield (s, j, m.group(1).lower(), fb)
        i = j


def scan_text(name, text):
    token, stray, print_exempt = [], [], []
    depth = 0
    token_depth = None
    canvas_depth = None
    print_depth = None
    lab_depth = None
    pending_lab = False

    def rec(value, kind, lineno):
        {"token": token, "stray": stray, "print": print_exempt}[kind].append(
            {"file": name, "line": lineno, "value": value.lower()})

    for lineno, line in enumerate(text.splitlines(), 1):
        if TOKEN_BLOCK_OPEN.search(line) and token_depth is None:
            token_depth = depth
        if CANVAS_OPEN.search(line) and canvas_depth is None:
            canvas_depth = depth
        if PRINT_OPEN.search(line) and "{" in line and print_depth is None:
            print_depth = depth
        if LAB_SELECTOR.search(line):
            if "{" in line:
                if lab_depth is None:
                    lab_depth = depth
            elif line.rstrip().endswith(","):
                pending_lab = True
        elif pending_lab and "{" in line:
            lab_depth = depth
            pending_lab = False

        in_canvas = canvas_depth is not None
        in_print = print_depth is not None
        in_lab = lab_depth is not None

        # var() handling: record fallbacks, blank var spans for other scans
        var_calls = list(iter_var_calls(line))
        blanked = list(line)
        for (s, e, vname, fb) in var_calls:
            if fb and (FUNC_COLOUR.search(fb) or NAMED_RE.search(fb)):
                rec(f"var-fallback:{vname}", "print" if in_print else "stray", lineno)
            for k in range(s, min(e, len(blanked))):
                blanked[k] = " "
        scan_line = "".join(blanked)

        # per-declaration scan (segments split on ';', braces tracked)
        seg_depth = depth
        for seg in re.split(r"(?<=;)", scan_line):
            if not seg.strip():
                seg_depth += seg.count("{") - seg.count("}")
                continue
            seg_opens = seg.count("{")
            decl_depth = seg_depth + (1 if seg_opens and token_depth is not None and seg_depth == token_depth else 0)
            at_token_top = token_depth is not None and decl_depth == token_depth + 1
            is_custom = bool(CUSTOM_DECL.search(seg.split("{")[-1]))
            for m in FUNC_COLOUR.finditer(seg):
                if in_print:
                    rec(m.group(0), "print", lineno)
                elif in_canvas or (at_token_top and is_custom):
                    rec(m.group(0), "token", lineno)
                else:
                    rec(m.group(0), "stray", lineno)
            if COLOUR_DECL.search(seg):
                value_part = seg.split(":", 1)[1] if ":" in seg else ""
                for m in NAMED_RE.finditer(value_part):
                    rec(f"named:{m.group(1).lower()}", "print" if in_print else "stray", lineno)
            for m in SVG_JS_NAMED.finditer(seg):
                rec(f"named:{m.group(1).lower()}", "print" if in_print else "stray", lineno)
            seg_depth += seg.count("{") - seg.count("}")

        if in_lab:
            for m in LAB_BANNED_VAR.finditer(line):
                rec(f"lab-banned-var:--{m.group(1).lower()}", "stray", lineno)
            if CURRENTCOLOR_BAD.search(line):
                rec("lab-currentcolor", "stray", lineno)

        depth += line.count("{") - line.count("}")
        if token_depth is not None and depth <= token_depth:
            token_depth = None
        if canvas_depth is not None and depth <= canvas_depth:
            canvas_depth = None
        if print_depth is not None and depth <= print_depth:
            print_depth = None
        if lab_depth is not None and depth <= lab_depth:
            lab_depth = None
    return token, stray, print_exempt


def apply_allowlist(stray, by_value=False):
    remaining, allowed = [], []
    if by_value:
        budget = {}
        for (_f, v), spec in ALLOWLIST.items():
            budget[v] = budget.get(v, 0) + spec["count"]
        key = lambda r: r["value"]
    else:
        budget = {k: v["count"] for k, v in ALLOWLIST.items()}
        key = lambda r: (r["file"], r["value"])
    for r in stray:
        k = key(r)
        if budget.get(k, 0) > 0:
            budget[k] -= 1
            allowed.append(r)
        else:
            remaining.append(r)
    return remaining, allowed


def scan_html_text(name, text):
    token, stray, pr = [], [], []
    blocks = re.findall(r"<style[^>]*>(.*?)</style>", text, re.S | re.I)
    blocks += re.findall(r"<script[^>]*>(.*?)</script>", text, re.S | re.I)
    blocks += re.findall(r"style\s*=\s*\"([^\"]*)\"", text, re.I)
    blocks += re.findall(r"style\s*=\s*'([^']*)'", text, re.I)
    for b in blocks:
        t, s, p = scan_text(name, b)
        token += t; stray += s; pr += p
    for m in SVG_JS_NAMED.finditer(text):
        stray.append({"file": name, "line": 0, "value": f"named:{m.group(1).lower()}"})
    return token, stray, pr


def scan(root):
    token, stray, pr, per_file, missing = [], [], [], {}, []
    for rel in SOURCES:
        p = root / rel
        if not p.is_file():
            missing.append(rel)
            continue
        t, s, pp = scan_text(rel, p.read_text(encoding="utf-8", errors="ignore"))
        token += t; stray += s; pr += pp
        per_file[rel] = {"token": len(t), "stray": len(s)}
    tp = (root / TEMPLATE_REL).resolve()
    if not tp.is_file():
        tp = (root / TEMPLATE_REL_LEGACY).resolve()
    if not tp.is_file():
        missing.append(TEMPLATE_REL)
    else:
        t, s, pp = scan_html_text(TEMPLATE_NAME, tp.read_text(encoding="utf-8", errors="ignore"))
        token += t; stray += s; pr += pp
        per_file[TEMPLATE_NAME] = {"token": len(t), "stray": len(s)}
    return token, stray, pr, per_file, missing


def self_test():
    cases = [
        ("token-only", ":root{--bg:#0a0f0d;--ink:#e8f5ee}\nbody{background:var(--bg);color:var(--ink)}\n", 0),
        ("stray-hex", "body{background:#123456}\n", 1),
        ("stray-rgba", ".card{box-shadow:0 0 4px rgba(0,0,0,.4)}\n", 1),
        ("custom-prop-bypass", ".card{--c:#ff00ff;color:var(--c)}\n", 1),
        ("theme-block-noncustom-stray", '[data-theme="light"]{color:#fff}\n', 1),
        ("theme-block-custom-token", '[data-theme="light"]{--bg:#f5f9f7}\np{color:var(--bg)}\n', 0),
        ("stray-after-token-block", ":root{--bg:#000}\np{color:#fff}\n", 1),
        ("canvas-theme-object", "const CANVAS_THEME={dark:{rain:'rgba(52,245,154,0.11)'}}\nctx.fillStyle='#fff'\n", 1),
        ("palette-wildcard-closed", "const FOO_PALETTE={a:'#123456'}\n", 1),
        ("named-colour", "p{color:white}\n", 1),
        ("named-noncolour-keyword-ok", "p{color:inherit;background:transparent}\n", 0),
        ("modern-syntax", "p{color:oklch(0.7 0.1 180)}\n", 1),
        ("space-rgb", "p{color:rgb(56 232 240 / 0.2)}\n", 1),
        ("gradient-colour", "p{background:linear-gradient(#000,#fff)}\n", 2),
        ("var-fallback-stray", "p{color:var(--ink,#123456)}\n", 1),
        ("lab-banned-var", "#view-lab .x{color:var(--cyan)}\n", 1),
        ("lab-currentcolor-border", ".lab-card{border:1px solid currentColor}\n", 1),
        ("eight-digit-hex", "p{color:#030807cc}\n", 1),
        ("var-fallback-nested-rgba", "p{color:var(--bg, rgba(0,0,0,0.5))}\n", 1),
        ("var-fallback-named", "p{color:var(--ink, white)}\n", 1),
        ("gradient-named-before-var", "p{background:linear-gradient(red, var(--cyan))}\n", 1),
        ("svg-named-fill", '<rect fill="red"/>\n', 1),
        ("root-mixed-decl", ":root{--bg:#000;color:#fff}\n", 1),
        ("js-rgba-helper-not-literal", "function rgba(hex, a){ return rgba(colour, 0.35); }\n", 0),
        ("compound-selector-not-token", ".card, :root{--c:#ff00ff}\n", 1),
        ("print-exempt", "@media print{p{color:#000;background:#fff}}\n", 0),
        ("multiline-lab-selector", "#view-lab .card,\n.other{color:var(--cyan)}\n", 1),
        ("media-screen-token-block", "@media screen{\n:root{--bg:#f4efe6;--ink:#171614}\n}\n", 0),
        ("media-screen-stray", "@media screen{\np{color:#ffffff}\n}\n", 1),
    ]
    fails = 0
    for name, css, want in cases:
        _, stray, _ = scan_text("synthetic.css", css)
        ok = len(stray) == want
        fails += 0 if ok else 1
        print(f"{'PASS' if ok else 'FAIL'} {name}: strays={len(stray)} (want {want})")
    rem, allowed = apply_allowlist([
        {"file": "model/boot_v28.js", "line": 1, "value": "#5b1414"},
        {"file": "model/boot_v28.js", "line": 2, "value": "#5b1414"},
    ])
    ok = len(allowed) == 1 and len(rem) == 1
    fails += 0 if ok else 1
    print(f"{'PASS' if ok else 'FAIL'} allowlist-budget: allowed={len(allowed)} remaining={len(rem)} (want 1/1)")
    total = len(cases) + 1
    print(f"self-test: {total - fails}/{total} PASS")
    return 0 if fails == 0 else 1


def _arg(argv, flag):
    i = argv.index(flag)
    if i + 1 >= len(argv):
        return None
    return argv[i + 1]


def main(argv):
    if "--self-test" in argv:
        return self_test()
    if "--html" in argv:
        arg = _arg(argv, "--html")
        if arg is None:
            print("FAIL-CLOSED: --html needs a path")
            return 2
        path = Path(arg)
        if not path.is_file():
            print(f"FAIL-CLOSED: missing html {path}")
            return 2
        token, stray, pr = scan_html_text(path.name, path.read_text(encoding="utf-8", errors="ignore"))
        remaining, allowed = apply_allowlist(stray, by_value=True)
        print(f"compiled-html sweep {path.name}: TOKEN {len(token)}, STRAY {len(stray)}, allowlisted {len(allowed)}, unallowlisted {len(remaining)}, print-exempt {len(pr)}")
        print("allowlisted stray literals (itemised):")
        for r in allowed: print(f"  {r['file']}:{r['line']} {r['value']}")
        black = [r for r in token+stray if r["value"] in ("#000000","#000")]
        print(f"pure-black #000000/#000 in non-print compiled HTML: {len(black)}")
        for val, n in Counter(r["value"] for r in remaining).most_common(15):
            print(f"  {val} x{n}")
        if black: return 1
        if "--json" in argv:
            jarg = _arg(argv, "--json")
            if jarg is None:
                print("FAIL-CLOSED: --json needs a path")
                return 2
            out = Path(jarg)
            out.write_text(json.dumps({
                "compiled_html": path.name,
                "token_total": len(token), "stray_total": len(stray),
                "allowlisted": allowed, "unallowlisted_total": len(remaining),
                "print_exempt_total": len(pr),
                "stray_records": stray, "unallowlisted_records": remaining,
            }, indent=1), encoding="utf-8")
            print(f"json written: {out}")
        if "--strict" in argv and remaining:
            print(f"STRICT FAIL: {len(remaining)} unallowlisted stray literals in compiled HTML")
            return 1
        return 0
    if "--json" in argv and _arg(argv, "--json") is None:
        print("FAIL-CLOSED: --json needs a path")
        return 2
    token, stray, pr, per_file, missing = scan(ROOT)
    if missing:
        print(f"FAIL-CLOSED: missing sources {missing}")
        return 2
    remaining, allowed = apply_allowlist(stray)
    print(f"sources scanned: {len(per_file)}/{len(SOURCES) + 1} (incl. base template)")
    print(f"TOKEN literals: {len(token)} ({len(set(r['value'] for r in token))} distinct)")
    print(f"STRAY literals: {len(stray)} ({len(set(r['value'] for r in stray))} distinct); allowlisted {len(allowed)}; unallowlisted {len(remaining)}; print-exempt {len(pr)}")
    for rel, c in per_file.items():
        print(f"  {rel}: token={c['token']} stray={c['stray']}")
    sp = per_file.get("model/sealed_plates.js")
    print(f"sealed_plates source scanned: model/sealed_plates.js token={sp['token'] if sp else 'MISSING'} stray={sp['stray'] if sp else 'MISSING'}")
    print("allowlisted stray literals (itemised):")
    for r in allowed:
        spec = ALLOWLIST.get((r["file"], r["value"]), {})
        print(f"  {r['file']}:{r['line']} {r['value']} — {spec.get('reason','')}")
    black = [r for r in token+stray if r["value"] in ("#000000","#000")]
    print(f"pure-black #000000/#000 in non-print CSS/JS sources: {len(black)} {black}")
    if black:
        print("STRICT FAIL: pure black present in non-print sources"); return 1
    print("top unallowlisted stray values:")
    for val, n in Counter(r["value"] for r in remaining).most_common(15):
        print(f"  {val} x{n}")
    if "--json" in argv:
        out = Path(_arg(argv, "--json"))
        out.write_text(json.dumps({
            "per_file": per_file,
            "token_total": len(token), "stray_total": len(stray),
            "allowlisted": allowed, "unallowlisted_total": len(remaining),
            "print_exempt_total": len(pr),
            "stray_records": stray, "unallowlisted_records": remaining,
        }, indent=1), encoding="utf-8")
        print(f"json written: {out}")
    if "--strict" in argv and remaining:
        print(f"STRICT FAIL: {len(remaining)} unallowlisted stray literals (R36 requires 0)")
        return 1
    print("STRICT PASS" if "--strict" in argv else "report mode: baseline only, R36 strict gate lands with v29a")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
