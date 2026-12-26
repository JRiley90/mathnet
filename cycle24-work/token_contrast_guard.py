#!/usr/bin/env python3
"""R36 token-contrast guard (agent-H, 9 Dec 2026; hardened per
Gemini verdict 12:20pm).

Parses :root + [data-theme="light"] token blocks from
model/cycle20.css (CSS comments stripped first), resolves var()
chains with real CSS cascade (light inherits :root), composites
alpha over explicit backing surfaces, and checks declared fg/bg
pairs: 4.5:1 for ALL text-bearing pairs, 3.0:1 only for non-text
UI borders/focus outlines. Missing/unresolvable tokens and
translucent backgrounds without an explicit @--backdrop fail
closed (exit 2).

Bone shell in BOTH themes, dark plates only for code/graph/
stage: shell ink/teal/ochre/red/silver/focus are never text on a
plate, and plate ink/cyan/amber are never text on the shell, so
cross-surface pairs check the plate tokens on --stage-bg/--code-bg
(plus the vermilion seal on the shell), never shell tokens on a
plate. PAIRS are binding now (real v28 tokens). V29A_PAIRS reference Part C
tokens v28 does not define yet: reported as PENDING until every
referenced token exists, then binding — v29a wiring flips them on
by adding the tokens, never by editing this list down.

Usage:
  python3 cycle24-work/token_contrast_guard.py [--css <path>]
  python3 cycle24-work/token_contrast_guard.py --self-test
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSS = ROOT / "model/cycle20.css"
SEALED_CSS = ROOT / "model/sealed.css"

# Binding v28 pairs: (fg, bg, floor, role). Text floors 4.5.
PAIRS = [
    ("--ink", "--bg", 4.5, "body text on page"),
    ("--ink", "--panel", 4.5, "body text on panel"),
    ("--ink", "--panel2", 4.5, "body text on raised panel"),
    ("--ink", "--panel-hover", 4.5, "body text on hover panel"),
    ("--ink-dim", "--bg", 4.5, "secondary text on page"),
    ("--ink-dim", "--panel", 4.5, "secondary text on panel"),
    ("--ink-dim", "--panel2", 4.5, "secondary text on raised panel"),
    ("--ink-faint", "--bg", 4.5, "faint text on page"),
    ("--ink-faint", "--panel", 4.5, "faint text on panel"),
    ("--ink-faint", "--panel2", 4.5, "faint text on raised panel"),
    ("--code-ink", "--code-bg", 4.5, "code text on code surface"),
    ("--plate-ink", "--stage-bg", 4.5, "plate text on graph stage"),
    ("--plate-ink", "--code-bg", 4.5, "plate text on code surface"),
    ("--plate-cyan", "--stage-bg", 4.5, "plate cyan text on graph stage"),
    ("--plate-cyan", "--code-bg", 4.5, "plate cyan text on code surface"),
    ("--plate-amber", "--stage-bg", 4.5, "plate amber text on graph stage"),
    ("--plate-amber", "--code-bg", 4.5, "plate amber text on code surface"),
    # Sealed10 (Gemini CHANGES 1): every plate text token AA-checked
    # on BOTH plate surfaces, hex logged in the role.
    ("--plate-ink", "--plate", 4.5, "plate text on plate #101216"),
    ("--plate-ink", "--plate-elev", 4.5, "plate text on plate-elev #181C22"),
    ("--plate-cyan", "--plate", 4.5, "plate cyan text on plate #101216"),
    ("--plate-cyan", "--plate-elev", 4.5, "plate cyan text on plate-elev #181C22"),
    ("--plate-amber", "--plate", 4.5, "plate amber text on plate #101216"),
    ("--plate-amber", "--plate-elev", 4.5, "plate amber text on plate-elev #181C22"),
    ("--plate-muted", "--plate", 4.5, "plate muted text on plate #101216"),
    ("--plate-muted", "--plate-elev", 4.5, "plate muted text on plate-elev #181C22"),
    ("--alert", "--plate", 4.5, "plate alert text on plate #101216"),
    ("--alert", "--plate-elev", 4.5, "plate alert text on plate-elev #181C22"),
    ("--seal", "--bg", 4.5, "vermilion seal text/marker on shell"),
    ("--seal-ink", "--seal", 4.5, "text on vermilion seal fill"),
    ("--human-ink", "--bg", 4.5, "human-discovered text on page"),
    ("--human-ink", "--panel", 4.5, "human-discovered text on panel"),
    ("--cyan", "--bg", 4.5, "cyan text/UI on page"),
    ("--cyan", "--panel", 4.5, "cyan text/UI on panel"),
    ("--phosphor", "--bg", 4.5, "verified/Lean text on page"),
    ("--phosphor", "--panel", 4.5, "verified/Lean text on panel"),
    ("--teal", "--bg", 4.5, "teal text on page"),
    ("--green", "--bg", 4.5, "success text on page"),
    ("--amber", "--bg", 4.5, "amber text on page"),
    ("--amber", "--panel", 4.5, "amber text on panel"),
    ("--red", "--bg", 4.5, "error text on page"),
    ("--silver", "--bg", 4.5, "silver text on page"),
    ("--green", "--green-soft@--panel", 4.5, "success badge text"),
    ("--red", "--red-soft@--panel", 4.5, "error badge text"),
    ("--amber", "--amber-soft@--panel", 4.5, "amber badge text"),
    ("--human-ink", "--human-soft@--panel", 4.5, "human badge text"),
    ("--cyan", "--cyan-soft@--panel", 4.5, "cyan chip text"),
    ("--cyan", "--cyan-hover@--panel", 4.5, "cyan hover chip text"),
]

# Part C pairs: binding once every referenced token exists (v29a).
V29A_PAIRS = [
    ("--ink", "--bg-elev-glass@--bg", 4.5, "glass header text"),
    ("--ink-dim", "--bg-elev-glass@--bg", 4.5, "glass header secondary"),
    ("--cyan", "--bg-elev-glass@--bg", 4.5, "glass header cyan text"),
    ("--phosphor", "--bg-elev-glass@--bg", 4.5, "glass header verified text"),
    ("--ink-on-accent", "--accent", 4.5, "text on accent fill"),
    ("--ink-on-danger", "--red-solid", 4.5, "text on danger fill"),
    ("--amber", "--lab-bg", 4.5, "Lab amber text"),
    ("--amber-ink", "--lab-bg", 4.5, "Lab text"),
    ("--ink", "--lab-bg", 4.5, "Lab body text"),
    ("--ink-dim", "--lab-bg", 4.5, "Lab secondary text"),
    ("--amber-border@--lab-bg", "--lab-bg", 3.0, "Lab border (non-text)"),
    ("--focus-outline", "--bg", 3.0, "focus outline on page (non-text)"),
    ("--focus-outline", "--panel", 3.0, "focus outline on panel (non-text)"),
    ("--plate-cyan", "--stage-bg", 3.0, "plate focus outline on stage (non-text)"),
]

V29A_REQUIRED = ["--ink-on-accent", "--accent", "--focus-ring",
                 "--focus-outline", "--lab-bg", "--amber-ink",
                 "--amber-border", "--inset-hi", "--bg-elev-glass",
                 "--backdrop", "--red-solid", "--ink-on-danger",
                 "--green-border", "--red-border", "--human-border",
                 "--cyan-border", "--cyan-faint", "--amber-tint",
                 "--phosphor-line", "--header-top", "--tint-subtle"]

BLOCK_RE = re.compile(r"(:root|\[data-theme\s*=\s*[\"']?light[\"']?\])\s*\{([^}]*)\}", re.S)
DECL_RE = re.compile(r"(--[\w-]+)\s*:\s*([^;]+);")
COMMENT_RE = re.compile(r"/\*.*?\*/", re.S)
HEX_RE = re.compile(r"^#([0-9a-f]{3,8})$", re.I)
RGBA_RE = re.compile(
    r"^rgba?\(\s*(\d+)\s*[, ]\s*(\d+)\s*[, ]\s*(\d+)"
    r"(?:\s*[,/]\s*(\d*\.?\d+%?))?\s*\)$", re.I)
VAR_RE = re.compile(r"^var\(\s*(--[\w-]+)\s*\)$")


def parse_tokens(css):
    """Return {'dark': {...}, 'light': {...}} raw token dicts (comments stripped)."""
    clean = COMMENT_RE.sub("", css)
    themes = {"dark": {}, "light": {}}
    for sel, body in BLOCK_RE.findall(clean):
        theme = "light" if "light" in sel else "dark"
        for name, value in DECL_RE.findall(body):
            themes[theme][name] = value.strip()
    return themes


def resolve(value, tokens, depth=0):
    if depth > 8 or value is None:
        return None
    m = VAR_RE.match(value.strip())
    if m:
        nxt = tokens.get(m.group(1))
        return resolve(nxt, tokens, depth + 1) if nxt is not None else None
    return value.strip()


def to_rgba(value):
    """Parse hex (3/4/6/8-digit) or rgb()/rgba() -> (r, g, b, alpha) or None."""
    if not value:
        return None
    v = value.strip()
    m = HEX_RE.match(v)
    if m:
        h = m.group(1)
        if len(h) == 3:
            h = "".join(c * 2 for c in h) + "ff"
        elif len(h) == 4:
            h = "".join(c * 2 for c in h)
        elif len(h) == 6:
            h = h + "ff"
        elif len(h) != 8:
            return None
        return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16),
                int(h[6:8], 16) / 255.0)
    m = RGBA_RE.match(v)
    if m:
        r, g, b = int(m.group(1)), int(m.group(2)), int(m.group(3))
        if not (0 <= r <= 255 and 0 <= g <= 255 and 0 <= b <= 255):
            return None
        raw_a = m.group(4)
        if raw_a is None:
            a = 1.0
        elif raw_a.endswith("%"):
            a = float(raw_a[:-1]) / 100.0
        else:
            a = float(raw_a)
        if not (0.0 <= a <= 1.0):
            return None
        return (r, g, b, a)
    return None


def composite_over(fg_rgba, bg_rgb):
    r, g, b, a = fg_rgba
    br, bg_, bb = bg_rgb
    return (round(r * a + br * (1.0 - a)),
            round(g * a + bg_ * (1.0 - a)),
            round(b * a + bb * (1.0 - a)))


def resolve_surface(spec, tokens):
    """Resolve '--tok' or '--fg@--backdrop' (compositing alpha chain)."""
    parts = [p.strip() for p in spec.split("@")]
    if len(parts) == 1:
        v = resolve(tokens.get(parts[0], ""), tokens) if parts[0] in tokens else None
        rgba = to_rgba(v) if v else None
        if rgba is None or rgba[3] < 0.999:
            return None  # translucent token without @--backdrop fails closed
        return rgba[:3]
    base_rgb = resolve_surface("@".join(parts[1:]), tokens)
    if base_rgb is None:
        return None
    v = resolve(tokens.get(parts[0], ""), tokens) if parts[0] in tokens else None
    rgba = to_rgba(v) if v else None
    return composite_over(rgba, base_rgb) if rgba is not None else None


def luminance(rgb):
    def chan(c):
        c = c / 255.0
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = rgb
    return 0.2126 * chan(r) + 0.7152 * chan(g) + 0.0722 * chan(b)


def contrast(a, b):
    la, lb = luminance(a), luminance(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def effective_themes(themes):
    dark_raw = themes.get("dark", {})
    light_raw = themes.get("light", {})
    return {"dark": dict(dark_raw), "light": {**dark_raw, **light_raw}}


def check(themes, pairs=PAIRS):
    """Return (exit_code, lines). Missing/unresolvable -> exit 2."""
    lines, worst = [], 0
    if not themes.get("dark"):
        return 2, ["FAIL-CLOSED: no root token block parsed"]
    if not themes.get("light"):
        return 2, ["FAIL-CLOSED: no light token block parsed"]
    effective = effective_themes(themes)
    for theme in ("dark", "light"):
        label = "root" if theme == "dark" else theme  # :root block, not a dark theme
        tokens = effective[theme]
        for fg, bg, floor, role in pairs:
            brgb = resolve_surface(bg, tokens)
            frgb = resolve_surface(fg, tokens) if "@" in fg else None
            if frgb is None and "@" not in fg:
                fv = resolve(tokens.get(fg, ""), tokens) if fg in tokens else None
                frgba = to_rgba(fv) if fv else None
                if frgba is not None and brgb is not None:
                    frgb = composite_over(frgba, brgb)
            if frgb is None or brgb is None:
                lines.append(f"FAIL-CLOSED {label} {fg} on {bg} ({role}): unresolvable")
                worst = 2
                continue
            cr = contrast(frgb, brgb)
            ok = cr >= floor
            if not ok and worst == 0:
                worst = 1
            lines.append(f"{'PASS' if ok else 'FAIL'} {label} {fg} on {bg} "
                         f"({role}): {cr:.2f}:1 (floor {floor})")
    return worst, lines


def v29a_status(themes):
    """V29A_PAIRS are binding once every referenced token exists in
    both effective themes; until then report PENDING with the
    missing list (never silently skipped)."""
    effective = effective_themes(themes)
    referenced = set()
    for fg, bg, _, _ in V29A_PAIRS:
        referenced.update(p.strip() for p in (fg + "@" + bg).split("@"))
    missing = sorted(t for t in referenced
                     if t not in effective["dark"] or t not in effective["light"])
    if missing:
        return None, missing
    code, lines = check(themes, V29A_PAIRS)
    return (code, lines), []


def self_test():
    base = {"--bg": "#0a0f0d", "--panel": "#101815", "--panel2": "#14201b",
            "--panel-hover": "#182620", "--stage-bg": "#050807",
            "--code-bg": "#040b0a", "--code-ink": "#d9f5ec",
            "--ink": "#e8f2ec", "--ink-dim": "#b9cdc2",
            "--ink-faint": "#9db8ad", "--human-ink": "#c8dcd7",
            "--cyan": "#38e8f0", "--cyan-soft": "rgba(56,232,240,.09)",
            "--cyan-hover": "rgba(56,232,240,.16)",
            "--phosphor": "#34f59a", "--teal": "#2dd4bf",
            "--green": "#34f59a", "--green-soft": "rgba(52,245,154,.12)",
            "--amber": "#f2c15a", "--amber-soft": "rgba(242,193,90,.13)",
            "--red": "#ff7b7b", "--red-soft": "rgba(255,123,123,.12)",
            "--human-soft": "rgba(169,190,196,.12)", "--silver": "#a9bec4",
            "--plate-ink": "#ede8df", "--plate-cyan": "#4cc9d6",
            "--plate-amber": "#e6a835", "--seal": "#ff9a8a",
            "--seal-ink": "#2b0a06", "--alert": "#f87171", "--plate": "#101216", "--plate-elev": "#181c22", "--plate-muted": "#9ba3b0", "--red-solid": "#8f1d13", "--ink-on-danger": "#f4efe6"}
    light = {"--bg": "#f4f7f6", "--panel": "#ffffff", "--panel2": "#eaf0ee",
             "--panel-hover": "#f0f6f4", "--stage-bg": "#101216",
             "--code-bg": "#101216", "--code-ink": "#ede8df",
             "--ink": "#0b1a18", "--ink-dim": "#2b423e",
             "--ink-faint": "#435e59", "--human-ink": "#2b423e",
             "--cyan": "#096573", "--cyan-soft": "rgba(9,101,115,.08)",
             "--cyan-hover": "rgba(9,101,115,.14)",
             "--phosphor": "#0e6f45", "--teal": "#0b6b5e",
             "--green": "#0e6f45", "--green-soft": "#dcfce7",
             "--amber": "#8f4700", "--amber-soft": "#fef3c7",
             "--red": "#a61b1b", "--red-soft": "#fee2e2",
             "--human-soft": "#e4ecea", "--silver": "#425464",
             "--plate-ink": "#ede8df", "--plate-cyan": "#4cc9d6",
             "--plate-amber": "#e6a835", "--seal": "#b52a1c",
             "--seal-ink": "#f4efe6", "--alert": "#f87171", "--plate": "#101216", "--plate-elev": "#181c22", "--plate-muted": "#9ba3b0", "--red-solid": "#8f1d13", "--ink-on-danger": "#f4efe6"}
    good = {"dark": base, "light": light}
    fails = 0

    def report(name, ok, detail=""):
        nonlocal fails
        print(f"{'PASS' if ok else 'FAIL'} {name} {detail}")
        fails += 0 if ok else 1

    code, _ = check(good)
    report("known-good-themes", code == 0, f"exit {code} (want 0)")
    bad = {t: dict(v) for t, v in good.items()}
    bad["dark"]["--ink"] = "#2a3530"
    code, lines = check(bad)
    report("sabotage/low-contrast-ink",
           code == 1 and any("FAIL root --ink" in ln for ln in lines),
           f"exit {code} (want 1)")
    missing = {t: dict(v) for t, v in good.items()}
    del missing["dark"]["--phosphor"], missing["light"]["--phosphor"]
    code, _ = check(missing)
    report("sabotage/missing-token-failclosed", code == 2, f"exit {code} (want 2)")
    chained = {t: dict(v) for t, v in good.items()}
    chained["dark"]["--ink"] = "var(--ink-dim)"
    code, _ = check(chained)
    report("var-chain-resolution", code == 0, f"exit {code} (want 0)")
    plate = {t: dict(v) for t, v in good.items()}
    plate["dark"]["--plate-cyan"] = plate["light"]["--plate-cyan"] = "#0e5b6b"
    code, lines = check(plate)
    report("sabotage/shell-teal-on-plate",
           code == 1 and any("FAIL root --plate-cyan on --stage-bg" in ln
                             for ln in lines),
           f"exit {code} (want 1)")
    report("anchor/black-white-21",
           abs(contrast((0, 0, 0), (255, 255, 255)) - 21.0) < 0.01)
    report("anchor/white-white-1",
           abs(contrast((255, 255, 255), (255, 255, 255)) - 1.0) < 0.001)
    # Alpha compositing: cyan on cyan-soft@panel must not be 1.00:1.
    code, lines = check(good, [("--cyan", "--cyan-soft@--panel", 4.5, "badge")])
    cr_line = [ln for ln in lines if "root" in ln][0]
    report("alpha-composited-badge", code == 0 and "1.00:1" not in cr_line, cr_line)
    code, _ = check(good, [("--cyan", "--cyan-soft", 4.5, "no backdrop")])
    report("sabotage/translucent-no-backdrop-failclosed", code == 2,
           f"exit {code} (want 2)")
    css = ":root{--ink:#ffffff; /* --ink:#111111; */ --bg:#000000;}" \
          "[data-theme=\"light\"]{--ink:#000000; --bg:#ffffff;}"
    parsed = parse_tokens(css)
    report("commented-declaration-ignored",
           parsed["dark"].get("--ink") == "#ffffff",
           f"root --ink={parsed['dark'].get('--ink')!r}")
    sealed10 = {(fg, bg) for fg, bg, floor, _ in PAIRS if floor == 4.5}
    want10 = {(fg, bg) for fg in ("--plate-ink", "--plate-cyan", "--plate-amber",
              "--plate-muted", "--alert") for bg in ("--plate", "--plate-elev")}
    report("sealed10-plate-aa-coverage-5x2", want10 <= sealed10,
           f"missing {sorted(want10 - sealed10)}")
    for tok, name in (("--plate-muted", "sabotage/low-plate-muted-on-elev"),
                      ("--alert", "sabotage/low-alert-on-elev")):
        bad10 = {t: dict(v) for t, v in good.items()}
        bad10["dark"][tok] = bad10["light"][tok] = "#3a3f47"
        code, lines = check(bad10)
        report(name, code == 1 and any(
            f"FAIL root {tok} on --plate-elev" in ln and "#181C22" in ln
            for ln in lines), f"exit {code} (want 1)")
    print(f"self-test: {13 - fails}/13 PASS")
    return 0 if fails == 0 else 1


def main(argv):
    if "--self-test" in argv:
        return self_test()
    css_path = Path(argv[argv.index("--css") + 1]) if "--css" in argv else CSS
    if not css_path.is_file():
        print(f"FAIL-CLOSED: missing CSS {css_path}")
        return 2
    css_text = css_path.read_text(encoding="utf-8", errors="replace")
    if css_path == CSS and SEALED_CSS.is_file():
        css_text += "\n" + SEALED_CSS.read_text(encoding="utf-8", errors="replace")
    themes = parse_tokens(css_text)
    eff = effective_themes(themes)
    print(f"tokens parsed: root={len(themes['dark'])} light={len(themes['light'])} effective-root={len(eff['dark'])} effective-light={len(eff['light'])}")
    shell_keys = ["--bg","--panel","--ink","--cyan","--amber","--seal","--plate","--plate-elev","--plate-muted","--alert","--red","--red-solid"]
    same = all(eff["dark"].get(k)==eff["light"].get(k) for k in shell_keys)
    print(f"sealed shell tokens identical root/light: {same} keys={shell_keys}")
    distinct = len({eff["light"].get(k) for k in ("--red","--red-solid","--alert")}) == 3
    print(f"distinct --red/--red-solid/--alert: {distinct} red={eff['light'].get('--red')} red-solid={eff['light'].get('--red-solid')} alert={eff['light'].get('--alert')}")
    if not same or not distinct:
        print("FAIL-CLOSED sealed token identity/distinctness"); return 2
    code, lines = check(themes)
    for ln in lines:
        print(ln)
    result, missing = v29a_status(themes)
    if result is None:
        print(f"V29A PAIRS PENDING (binding in v29a; missing tokens: {missing})")
    else:
        vcode, vlines = result
        for ln in vlines:
            print(ln)
        code = max(code, vcode)
    for theme in ("dark", "light"):
        miss = [t for t in V29A_REQUIRED if t not in themes[theme]]
        print(f"V29A-REQUIRED missing in {'root' if theme == 'dark' else theme} (v29a work): "
              f"{miss if miss else 'none'}")
    print(f"verdict: exit {code} (0 pass, 1 contrast fail, 2 fail-closed)")
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
