#!/usr/bin/env python3
"""Validator for MATHNET v45 Round4 surgical repair of the Lab plots.

Independently recomputes every plotted value from the theorem's stated
formula/bound (FORMULAS below, written from the statements, not imported from
the generator): polyline vertices are inverted through the axis transform
embedded in each SVG and compared with the formula; marker positions and their
exact-value labels are recomputed; reference lines are checked against stated
constants. Also: ASCII-only / no numeric character references (mojibake-proof),
XML validity, no schematic-box regression, text-overflow estimate at 340 width,
caption wording, non-figure byte preservation vs the Round2 draft, individual
SVG files matching the embedded SVGs, and generator determinism.

Round4 gates added for the Gemini Round3 blockers: polyline-bbox (every
vertex inside viewBox AND plot area; RL-112 Round3 had 10 vertices above
PY0, min y=-20.32), whole-file mojibake scan (astral plane, C1 controls
U+0080-U+009F, eth/cp1252 patterns the Round3 checker missed), BANNED
scan over the Lab file (NQE / Theorem 8.7 / banned badges; Round3 never
ran it on Lab), and _meta sanitisation (no document ID, internal
filenames/hashes, stale svg_encoding). Non-figure preservation is proved
against Round3 allowing only _meta and the RL-123 D/X/P glyph fix.

Named sabotage (--sabotage, also run by default): the Round3 eight plus
astral-glyph, mojibake-eth-c1, banned-nqe, banned-theorem87, meta-docid,
meta-stale-encoding and polyline-clipping. Each mutation must be caught.
"""
import copy
import hashlib
import json
import math
import os
import re
import subprocess
import sys
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "..", "v45-round3", "lab",
                   "lab-3102-3119-round3.json")
OUT = os.path.join(HERE, "lab-3102-3119-round4.json")

BANNED = [r"\bNQE\b", r"Theorem\s+8\.7\b"]
BADGE_BANNED = ["Independent proof route", "Second proof route recorded",
                "Independently re-checked (machine - L4)"]
# cp1252 mojibake signatures, incl. eth (astral glyphs) the old checker missed.
MOJIBAKE = ["\ufffd", "\u00f0", "\u00d0", "\u00d1", "\u00c3", "\u00c2",
            "\u00e2\u20ac"]
GLYPH_FIX = {"\U0001d49f": "D", "\U0001d54f": "X", "\U0001d4ab": "P"}
SVG_DIR = os.path.join(HERE, "svg")
NS = "{http://www.w3.org/2000/svg}"


def fmt(v):
    s = f"{v:.4f}"
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def h2(p):
    if p <= 0.0 or p >= 1.0:
        return 0.0
    return -p * math.log2(p) - (1 - p) * math.log2(1 - p)


# Independent recomputation of each stated formula/bound, keyed (id, series).
FORMULAS = {
    ("RL-106", "err"): lambda k: k * 0.01,                       # kappa*delta/||A||
    ("RL-107", "base"): lambda t: math.cos(math.pi * t),         # f=0.5, dt=0.5
    ("RL-107", "alias"): lambda t: math.cos(5 * math.pi * t),    # f+fs=2.5
    ("RL-108", "err"): lambda T: 0.01 * 1.5 ** T,                # rho^T delta
    ("RL-109", "rho0"): lambda N: 1.0 / N,
    ("RL-109", "rho01"): lambda N: 0.1 + 0.9 / N,
    ("RL-109", "rho05"): lambda N: 0.5 + 0.5 / N,
    ("RL-110", "gamma"): lambda s: min(1.0, math.sqrt(s)),
    ("RL-110", "leak"): lambda s: max(0.0, (1 - math.sqrt(s)) / 2),
    ("RL-111", "helstrom"): lambda c: (1 - math.sqrt(1 - c ** 2)) / 2,
    ("RL-111", "unamb"): lambda c: c,
    ("RL-112", "qsl"): lambda r: max(math.pi / (2 * r), math.pi / 2),
    ("RL-113", "eta1"): lambda v: max(2.0, 2 * math.sqrt(2) * v),
    ("RL-113", "eta085"): lambda v: max(2.0, 2 * math.sqrt(2) * v * 0.7225 + 0.045),
    ("RL-114", "landauer"): lambda s: s,
    ("RL-114", "finite"): lambda s: s + s ** 2,                  # d_B=2: dS + dS^2
    ("RL-115", "hl"): lambda N: float(N),
    ("RL-115", "deph"): lambda N: N * 0.81 / (0.19 * N + 0.81),  # F_ub(eta=.9)/N
    ("RL-115", "sql"): lambda N: 1.0,
    ("RL-116", "clone"): lambda M: (2 * M + 1) / (3 * M),        # K=2
    ("RL-117", "ceil"): lambda x: math.exp(-x),
    ("RL-117", "quench"): lambda x: math.exp(-x) / (1 + math.exp(-2)),
    ("RL-118", "lr"): lambda t: min(2.0, (4 * math.e * t / 5) ** 5),
    ("RL-119", "chi"): lambda d: h2((1 + math.cos(math.radians(d))) / 2),
    ("RL-119", "iacc"): lambda d: 1 - h2((1 + math.sin(math.radians(d))) / 2),
    ("RL-119", "gap"): lambda d: h2((1 + math.cos(math.radians(d))) / 2)
                                - 1 + h2((1 + math.sin(math.radians(d))) / 2),
    ("RL-120", "a08"): lambda n: min(1.0, 2 * (1 - 0.8 ** n)),
    ("RL-120", "a06"): lambda n: min(1.0, 2 * (1 - 0.6 ** n)),
    ("RL-121", "frontier"): lambda c: math.sqrt(max(0.0, 1 - c ** 2)),
    ("RL-122", "d2"): lambda p: max(2 / 3, (1 + p) / 2),
    ("RL-122", "d3"): lambda p: max(0.5, (1 + 2 * p) / 3),
    ("RL-123", "bb84"): lambda Q: max(0.0, 1 - 2 * h2(Q)),
    ("RL-123", "six"): lambda Q: max(0.0, 1 - h2(1 - 1.5 * Q) - 1.5 * Q * math.log2(3)),
}
# Stated constants for reference lines / special labels.
HLINES = {("RL-108", 0.1), ("RL-116", 5 / 6), ("RL-116", 2 / 3)}
VLINES = {("RL-118", 5 / (4 * math.e))}
SPECIAL_LABEL = {("RL-123", "bb84", 0.110028): "0.110028"}  # stated threshold root


def text_width(text, fs):
    """Conservative Georgia width estimate (px) with safety factor."""
    w = 0.0
    for ch in text:
        if ch in "ilj.,:;'|!":
            w += 0.30
        elif ch == " ":
            w += 0.30
        elif ch in "mwMW":
            w += 0.88
        elif ch.isdigit():
            w += 0.56
        elif ch.isupper():
            w += 0.70
        elif ch in "-/()[]":
            w += 0.38
        elif ch in "=+<>":
            w += 0.60
        elif ch in "*^_":
            w += 0.52
        else:
            w += 0.54
    return w * fs * 1.10


def fix_glyphs(obj):
    if isinstance(obj, str):
        for bad, good in GLYPH_FIX.items():
            obj = obj.replace(bad, good)
        return obj
    if isinstance(obj, list):
        return [fix_glyphs(v) for v in obj]
    if isinstance(obj, dict):
        return {k: fix_glyphs(v) for k, v in obj.items()}
    return obj


def masked(data):
    """Mask _meta and figure caption/alt_text/svg/verified_by, and apply
    the RL-123 glyph fix, so equality proves every other byte matches
    Round3 (non-figure fields unchanged except _meta + glyph fix)."""
    d = fix_glyphs(copy.deepcopy(data))
    d["_meta"] = "<MASKED>"
    for it in d["items"]:
        for k in ("caption", "alt_text", "svg", "verified_by"):
            it["figure"][k] = "<MASKED>"
    return json.dumps(d, indent=1, ensure_ascii=False) + "\n"


def all_strings(obj, path=""):
    if isinstance(obj, str):
        yield path, obj
    elif isinstance(obj, dict):
        for k in sorted(obj):
            yield from all_strings(obj[k], f"{path}/{k}")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from all_strings(v, f"{path}[{i}]")


def check(data, src, svg_files):
    """Return list of named failures; empty means pass."""
    fails = []

    def fail(tag, msg):
        fails.append(f"{tag}: {msg}")

    items = data.get("items", [])
    if len(items) != 18:
        fail("count", f"{len(items)} items, want 18")
        return fails
    if [i["id"] for i in items] != [f"RL-{n}" for n in range(106, 124)]:
        fail("count", "id sequence is not RL-106..RL-123")
    # Whole-file mojibake / BANNED / _meta gates (Gemini Round3 blockers).
    for path, text in all_strings(data):
        for pat in MOJIBAKE:
            if pat in text:
                fail("mojibake", f"mojibake pattern U+{ord(pat[0]):04X} at {path}")
        if any(ord(c) > 0xFFFF for c in text):
            fail("mojibake", f"astral-plane glyph at {path}")
        if any(0x80 <= ord(c) <= 0x9F for c in text):
            fail("mojibake", f"C1 control character at {path}")
        for pat in BANNED:
            if re.search(pat, text):
                fail("banned", f"banned pattern {pat!r} at {path}")
        for badge in BADGE_BANNED:
            if badge in text:
                fail("banned", f"banned badge {badge!r} at {path}")
    meta = data.get("_meta", {})
    for key in ("source_snapshot", "exclusions", "svg_encoding"):
        val = str(meta.get(key, ""))
        if re.search(r"\.(json|md|txt|py)\b", val) or "Google Doc" in val \
                or re.search(r"[0-9a-f]{64}", val) \
                or re.search(r"[A-Za-z0-9_-]{25,}", val):
            fail("meta", f"_meta.{key} unsanitised (internal id/filename/hash)")
    enc = str(meta.get("svg_encoding", ""))
    if "ASCII" not in enc or "exact-value" not in enc \
            or "decoded SVG text identical" in enc:
        fail("meta", "_meta.svg_encoding stale / not ASCII exact-plot truth")
    # Non-figure byte preservation (both files round-trip through the same
    # serialisation, so masked equality proves every non-figure byte matches).
    if masked(data) != masked(src):
        fail("non-figure-change", "masked serialisation differs from Round3 file")
    for it, sit in zip(items, src["items"]):
        if it["figure"]["provenance_type"] != sit["figure"]["provenance_type"]:
            fail("non-figure-change", f'{it["id"]} provenance_type changed')

    for it in items:
        iid, fig = it["id"], it["figure"]
        svg = fig["svg"]
        if "Exact plot; not measured data" not in fig["caption"] \
                or "Schematic" in fig["caption"]:
            fail("caption", f"{iid} caption lacks exact-plot wording: {fig['caption']}")
        if any(ord(c) > 127 for c in svg):
            fail("nonascii", f"{iid} svg contains non-ASCII characters")
        if "&#" in svg or re.search(r"Ã.|Â.|â€", svg):
            fail("mojibake", f"{iid} svg contains numeric refs / mojibake pattern")
        if "Exact plot; not measured data" not in svg:
            fail("caption", f"{iid} svg lacks in-plot exact-plot caption")
        fname = [f for f in svg_files if f.startswith(iid + "-")]
        if len(fname) != 1 or svg_files[fname[0]].rstrip("\n") != svg:
            fail("svg-file", f"{iid} individual svg file missing or differs")
        try:
            root = ET.fromstring(svg)
        except ET.ParseError as e:
            fail("xml", f"{iid} svg not XML-valid: {e}")
            continue
        if root.get("viewBox") != "0 0 340 200" or root.get("width") != "340":
            fail("xml", f"{iid} viewBox/width changed")
        # Schematic-box regression: no large rects; real computed polylines.
        for rect in root.iter(NS + "rect"):
            if float(rect.get("width", 0)) > 60 and float(rect.get("height", 0)) > 40:
                fail("schematic-box-regression", f"{iid} contains a large schematic rect")
        polys = list(root.iter(NS + "polyline"))
        if not polys or max(len(p.get("points").split()) for p in polys) < 10:
            fail("schematic-box-regression", f"{iid} has no computed polyline (>=10 pts)")
        circles = list(root.iter(NS + "circle"))
        if len(circles) < 2:
            fail("schematic-box-regression", f"{iid} has <2 exact markers")
        # Axis transform for recomputation.
        try:
            xmin, xmax = float(root.get("data-xmin")), float(root.get("data-xmax"))
            ymin, ymax = float(root.get("data-ymin")), float(root.get("data-ymax"))
            px0, px1 = float(root.get("data-px0")), float(root.get("data-px1"))
            py0, py1 = float(root.get("data-py0")), float(root.get("data-py1"))
        except (TypeError, ValueError):
            fail("axis-meta", f"{iid} missing axis transform metadata")
            continue

        def inv_x(px):
            return xmin + (px - px0) / (px1 - px0) * (xmax - xmin)

        def inv_y(py):
            return ymin + (py1 - py) / (py1 - py0) * (ymax - ymin)

        def fwd_y(v):
            return py1 - (v - ymin) / (ymax - ymin) * (py1 - py0)

        ytol = (ymax - ymin) / (py1 - py0) * 1.6  # ~1.6px in data units
        texts = [(float(t.get("x")), float(t.get("y")), t.get("text-anchor", "start"),
                  float(t.get("font-size", 11)), t.text or "",
                  "rotate(-90" in (t.get("transform") or ""))
                 for t in root.iter(NS + "text")]
        # Text overflow at 340 width; rotated y-label spans vertically.
        for x, y, anchor, fs, txt, rotated in texts:
            w = text_width(txt, fs)
            if rotated:
                if y - w / 2 < 0.5 or y + w / 2 > 199.5 or not (0 < x < 340):
                    fail("overflow", f"{iid} rotated text {txt!r} est. height {w:.1f}")
                continue
            lo = x - (w / 2 if anchor == "middle" else w if anchor == "end" else 0)
            hi = lo + w
            if lo < 0.5 or hi > 339.5 or y < 8 or y > 199.5:
                fail("overflow", f"{iid} text {txt!r} est. span [{lo:.1f},{hi:.1f}] y={y}")
        # Label-collision gate: estimated text boxes must not overlap.
        boxes = []
        for x, y, anchor, fs, txt, rotated in texts:
            if rotated:
                continue
            w = text_width(txt, fs)
            lo = x - (w / 2 if anchor == "middle" else w if anchor == "end" else 0)
            boxes.append((lo, y - fs, lo + w, y, txt))
        for i in range(len(boxes)):
            for j in range(i + 1, len(boxes)):
                a, b = boxes[i], boxes[j]
                if a[0] < b[2] - 2 and b[0] < a[2] - 2 \
                        and a[1] < b[3] - 2 and b[1] < a[3] - 2:
                    fail("label-overlap", f"{iid} labels {a[4]!r} / {b[4]!r} overlap")
        # Recompute every polyline vertex.
        for p in polys:
            name = p.get("data-series")
            fn = FORMULAS.get((iid, name))
            if fn is None:
                fail("wrong-curve", f"{iid} unknown series {name!r}")
                continue
            for pair in p.get("points").split():
                px, py = (float(v) for v in pair.split(","))
                if not (0 <= px <= 340 and 0 <= py <= 200) or not (
                        px0 - 0.02 <= px <= px1 + 0.02
                        and py0 - 0.02 <= py <= py1 + 0.02):
                    fail("polyline-bbox",
                         f"{iid}/{name} vertex ({px:.2f},{py:.2f}) outside "
                         f"plot area x[{px0},{px1}] y[{py0},{py1}]")
                    break
                x, y = inv_x(px), inv_y(py)
                if abs(y - fn(x)) > ytol:
                    fail("wrong-curve",
                         f"{iid}/{name} vertex x={x:.4f} plotted y={y:.4f} "
                         f"recomputed {fn(x):.4f}")
                    break
        # Reference lines against stated constants.
        for path in root.iter(NS + "path"):
            if path.get("data-hline") is not None:
                v = float(path.get("data-hline"))
                if not any(i == iid and abs(v - c) < 1e-9 for i, c in HLINES):
                    fail("wrong-value-label", f"{iid} hline {v} not a stated constant")
            if path.get("data-vline") is not None:
                v = float(path.get("data-vline"))
                if not any(i == iid and abs(v - c) < 1e-9 for i, c in VLINES):
                    fail("wrong-value-label", f"{iid} vline {v} not a stated constant")
        # Markers: position and exact-value label recomputed.
        for c in circles:
            name, x = c.get("data-marker"), float(c.get("data-x"))
            cx, cy = float(c.get("cx")), float(c.get("cy"))
            if not (px0 - 0.02 <= cx <= px1 + 0.02
                    and py0 - 0.02 <= cy <= py1 + 0.02):
                fail("polyline-bbox", f"{iid} marker ({cx},{cy}) outside plot area")
            if name == "point":
                y = float(c.get("data-y"))
            else:
                fn = FORMULAS.get((iid, name))
                if fn is None:
                    fail("wrong-curve", f"{iid} marker on unknown series {name!r}")
                    continue
                y = fn(x)
            if abs(cy - fwd_y(y)) > 0.8 or abs(inv_x(cx) - x) > (xmax - xmin) * 0.01:
                fail("wrong-curve", f"{iid}/{name} marker at x={x} misplaced")
            want = SPECIAL_LABEL.get((iid, name, x), fmt(y))
            near = [t for tx, ty, a, fs, t, rot in texts
                    if abs(tx - cx) < 130 and abs(ty - cy) < 26]
            pat = r"(?<![0-9.])" + re.escape(want) + r"(?![0-9])"
            if not any(re.search(pat, t) for t in near):
                fail("wrong-value-label",
                     f"{iid}/{name} marker x={x} recomputed y={y:.6f}, "
                     f"no nearby label contains {want!r} (near: {near})")
    return fails


def load_all():
    with open(SRC, encoding="utf-8") as fh:
        src_raw = fh.read()
    with open(OUT, encoding="utf-8") as fh:
        out_raw = fh.read()
    svg_files = {}
    for f in sorted(os.listdir(SVG_DIR)):
        with open(os.path.join(SVG_DIR, f), encoding="utf-8") as fh:
            svg_files[f] = fh.read()
    return json.loads(src_raw), json.loads(out_raw), src_raw, out_raw, svg_files


def sabotage(src, data, svg_files):
    """Each named mutation must produce a failure with the named tag."""
    results = []

    def run(name, mutate, tag):
        d, files = copy.deepcopy(data), dict(svg_files)
        mutate(d, files)
        fails = check(d, src, files)
        caught = any(f.startswith(tag + ":") for f in fails)
        results.append((name, caught, fails[:2]))
        print(f"SABOTAGE {name}: {'CAUGHT' if caught else 'MISSED'} "
              f"({tag})" + (f" e.g. {fails[0]}" if fails else ""))

    def mut_mojibake(d, files):
        d["items"][0]["figure"]["svg"] = d["items"][0]["figure"]["svg"].replace(
            "err = kappa", "err &#195;&#169; kappa", 1)
        files[[f for f in files if f.startswith("RL-106-")][0]] = \
            d["items"][0]["figure"]["svg"] + "\n"
    run("mojibake", mut_mojibake, "mojibake")

    def mut_nonascii(d, files):
        d["items"][0]["figure"]["svg"] = d["items"][0]["figure"]["svg"].replace(
            "delta", "δ", 1)
        files[[f for f in files if f.startswith("RL-106-")][0]] = \
            d["items"][0]["figure"]["svg"] + "\n"
    run("nonascii", mut_nonascii, "nonascii")

    def mut_schematic(d, files):
        svg = d["items"][5]["figure"]["svg"].replace(
            "</g></svg>", '<rect width="200" height="100"/></g></svg>', 1)
        d["items"][5]["figure"]["svg"] = svg
        files[[f for f in files if f.startswith("RL-111-")][0]] = svg + "\n"
    run("schematic-box-regression", mut_schematic, "schematic-box-regression")

    def mut_label(d, files):
        d["items"][5]["figure"]["svg"] = d["items"][5]["figure"]["svg"].replace(
            "Helstrom=0.1", "Helstrom=0.9", 1)
        files[[f for f in files if f.startswith("RL-111-")][0]] = \
            d["items"][5]["figure"]["svg"] + "\n"
    run("wrong-value-label", mut_label, "wrong-value-label")

    def mut_overflow(d, files):
        d["items"][0]["figure"]["svg"] = d["items"][0]["figure"]["svg"].replace(
            'x="170" y="13"', 'x="338" y="13"', 1)
        files[[f for f in files if f.startswith("RL-106-")][0]] = \
            d["items"][0]["figure"]["svg"] + "\n"
    run("overflow", mut_overflow, "overflow")

    def mut_caption(d, files):
        d["items"][2]["figure"]["caption"] = d["items"][2]["figure"]["caption"].replace(
            "Exact plot; not measured data", "Schematic of the stated result")
    run("caption-regression", mut_caption, "caption")

    def mut_nonfigure(d, files):
        d["items"][3]["statement_plain"] += " Tampered."
    run("non-figure-change", mut_nonfigure, "non-figure-change")

    def mut_curve(d, files):
        svg = d["items"][5]["figure"]["svg"]
        m = re.search(r'(data-series="helstrom" points=")([^"]+)', svg)
        pts = m.group(2).split()
        px, py = pts[60].split(",")
        pts[60] = f"{px},{float(py) - 12:.2f}"  # lift one vertex 12px
        d["items"][5]["figure"]["svg"] = svg[:m.start(2)] + " ".join(pts) + svg[m.end(2):]
        files[[f for f in files if f.startswith("RL-111-")][0]] = \
            d["items"][5]["figure"]["svg"] + "\n"
    run("wrong-curve", mut_curve, "wrong-curve")

    def mut_astral(d, files):
        d["items"][17]["statement"] += " \U0001d49f"
    run("astral-glyph", mut_astral, "mojibake")

    def mut_eth_c1(d, files):
        # cp1252 mojibake of an astral glyph: eth + C1 control.
        d["items"][17]["statement"] += " \u00f0\u009d\u2019\u0178"
    run("mojibake-eth-c1", mut_eth_c1, "mojibake")

    def mut_banned_nqe(d, files):
        d["items"][0]["notes"] = str(d["items"][0].get("notes", "")) + " NQE"
    run("banned-nqe", mut_banned_nqe, "banned")

    def mut_banned_thm(d, files):
        d["items"][0]["notes"] = str(d["items"][0].get("notes", "")) \
            + " Theorem 8.7"
    run("banned-theorem87", mut_banned_thm, "banned")

    def mut_meta_docid(d, files):
        d["_meta"]["source_snapshot"] += \
            " Google Doc 1_-K9cD3la-YI4AsjpRJNCY1PCZZMEXmqMXDkr-aH9vs" \
            " paper-doc-live.json"
    run("meta-docid", mut_meta_docid, "meta")

    def mut_meta_stale(d, files):
        d["_meta"]["svg_encoding"] = (
            "ASCII-only numeric character references (mojibake-proof); "
            "decoded SVG text identical to draft")
    run("meta-stale-encoding", mut_meta_stale, "meta")

    def mut_clipping(d, files):
        # Reproduce the Round3 RL-112 defect: vertex above PY0, off-viewBox.
        svg = d["items"][6]["figure"]["svg"]
        m = re.search(r'(data-series="qsl" points=")([^"]+)', svg)
        pts = m.group(2).split()
        pts[0] = pts[0].split(",")[0] + ",-20.32"
        d["items"][6]["figure"]["svg"] = \
            svg[:m.start(2)] + " ".join(pts) + svg[m.end(2):]
        files[[f for f in files if f.startswith("RL-112-")][0]] = \
            d["items"][6]["figure"]["svg"] + "\n"
    run("polyline-clipping", mut_clipping, "polyline-bbox")

    return results


def main():
    src, data, src_raw, out_raw, svg_files = load_all()
    fails = []
    if json.dumps(src, indent=1, ensure_ascii=False) + "\n" != src_raw:
        fails.append("roundtrip: Round3 file does not round-trip")
    if json.dumps(data, indent=1, ensure_ascii=False) + "\n" != out_raw:
        fails.append("roundtrip: Round4 json does not round-trip")
    fails += check(data, src, svg_files)
    total_pts = 0
    for it in data["items"]:
        for m in re.finditer(r'data-series="[^"]+" points="([^"]+)"', it["figure"]["svg"]):
            total_pts += len(m.group(1).split())
        print(f'{it["id"]} svg_bytes={len(it["figure"]["svg"])} '
              f'series={len(re.findall("data-series=", it["figure"]["svg"]))} '
              f'markers={len(re.findall("data-marker=", it["figure"]["svg"]))}')
    print(f"plotted vertices recomputed: {total_pts}")
    if fails:
        print("FAIL")
        for f in fails:
            print(" -", f)
        return 1
    print("PASS exact-value plots: 18/18 ASCII XML-valid, values recomputed, "
          "polyline bbox in plot area, mojibake/BANNED/meta gates clean, "
          "non-figure fields byte-identical except _meta + RL-123 glyph fix")
    # Determinism: rerun generator, hashes must not change.
    def hashes():
        h = {}
        for p in [OUT] + [os.path.join(SVG_DIR, f) for f in sorted(os.listdir(SVG_DIR))]:
            h[p] = hashlib.sha256(open(p, "rb").read()).hexdigest()
        return h
    before = hashes()
    subprocess.run([sys.executable, os.path.join(HERE, "generate_lab_plots.py")],
                   check=True, capture_output=True, text=True)
    if hashes() != before:
        print("FAIL determinism: generator rerun changed outputs")
        return 1
    print("PASS determinism: generator rerun byte-identical")
    results = sabotage(src, data, svg_files)
    caught = sum(1 for _, c, _ in results if c)
    print(f"SABOTAGE {caught}/{len(results)} named mutations caught")
    return 0 if caught == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
