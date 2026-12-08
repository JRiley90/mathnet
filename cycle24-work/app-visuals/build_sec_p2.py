#!/usr/bin/env python3
"""MATHNET section visuals P2 — SEC-VIS-02, SEC-VIS-03, SEC-VIS-09.

Programmatic exact builds following the P1 house pattern
(cycle24-work/diagrams/build_theorems_p1.py): same palette, figure size,
title/subtitle/footer treatment. Wording is asserted against its sources
at build time (Learn text, LEVEL_NAMES, model guided_paths, brief terms).
Pixel checks live in verify_sec_p2.py, driven by verify-data-sec-p2.json.
Professional bar (Jake, 8 Dec 2026): clean layout, no clutter, main labels
legible at 390px card width; text extents asserted inside the figure.
No Banzai depiction in these three section visuals.
"""
import json, math, os, re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import (Circle, FancyBboxPatch, Polygon as MplPolygon,
                                Rectangle)

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = HERE
MODEL_DIR = os.path.join(HERE, "..", "..", "model")
BRIEFS = os.path.join(HERE, "..", "app-visuals-briefs.md")
os.makedirs(OUT, exist_ok=True)

BG = "#0d1226"
PANEL = "#161d38"
PANEL_EDGE = "#3d4a7a"
TEXT = "#e8ecf8"
MUTED = "#9aa7c7"
CYAN = "#38e1e8"
AMBER = "#f5b942"
GREEN = "#7ee08a"
RED = "#f27059"
GRID = "#232c4d"
BLUE = "#4a9fd8"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "text.color": TEXT,
    "axes.edgecolor": PANEL_EDGE,
    "axes.labelcolor": TEXT,
    "xtick.color": MUTED,
    "ytick.color": MUTED,
    "figure.facecolor": BG,
    "axes.facecolor": BG,
    "savefig.facecolor": BG,
})

VERIFY = {}


def new_fig(title, subtitle):
    fig = plt.figure(figsize=(19.2, 10.8), dpi=100)
    fig.text(0.031, 0.945, title, fontsize=31, fontweight="bold", color=TEXT, va="top")
    fig.text(0.031, 0.898, subtitle, fontsize=15.5, color=MUTED, va="top")
    return fig


def footer(fig, credit, left_note=None):
    fig.text(0.969, 0.022, credit, fontsize=12.5, color=MUTED, ha="right", va="bottom")
    if left_note:
        fig.text(0.031, 0.022, left_note, fontsize=12.5, color=MUTED, ha="left", va="bottom")


def diagram_ax(fig):
    ax = fig.add_axes([0.025, 0.075, 0.95, 0.755])
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis("off")
    return ax


def rbox(ax, x, y, w, h, face=PANEL, edge=PANEL_EDGE, lw=1.4, z=1, rounding=1.1):
    p = FancyBboxPatch((x, y), w, h,
                       boxstyle=f"round,pad=0,rounding_size={rounding}",
                       facecolor=face, edgecolor=edge, linewidth=lw, zorder=z)
    ax.add_patch(p)
    return p


def record(slug, ax, fig, points, geometry):
    fig.canvas.draw()
    bbox = ax.get_position()
    W, H = fig.canvas.get_width_height()
    entry = {
        "axes_px": [bbox.x0 * W, (1 - bbox.y1) * H, bbox.x1 * W, (1 - bbox.y0) * H],
        "xlim": list(ax.get_xlim()), "ylim": list(ax.get_ylim()),
        "points": points, "points_px": {}, "geometry": geometry,
    }

    def _px(v):
        if isinstance(v, (list, tuple)) and len(v) == 2 and all(
                isinstance(c, (int, float)) for c in v):
            p = ax.transData.transform((float(v[0]), float(v[1])))
            return [float(p[0]), float(H - p[1])]
        if isinstance(v, (list, tuple)):
            return [_px(c) for c in v]
        return v

    entry["points_px"] = {k: _px(v) for k, v in points.items()}
    VERIFY[slug] = entry


def check_text_extents(fig, ax, slug):
    """Assert every text artist renders inside the figure (no clipping)."""
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    W, H = fig.canvas.get_width_height()
    bad = []
    for t in list(fig.texts) + list(ax.texts):
        bb = t.get_window_extent(renderer=renderer)
        if bb.x0 < 1 or bb.y0 < 1 or bb.x1 > W - 1 or bb.y1 > H - 1:
            bad.append((t.get_text()[:40], [round(v) for v in (bb.x0, bb.y0, bb.x1, bb.y1)]))
    assert not bad, f"{slug}: clipped text {bad}"
    return len(fig.texts) + len(ax.texts)


def save(fig, slug):
    path = os.path.join(OUT, f"{slug}.png")
    fig.savefig(path, dpi=100)
    plt.close(fig)
    return path


def read_text(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def normalised(text):
    return re.sub(r"\s+", " ", text)


# ------------------------------------------------------------- SEC-VIS-02
LAYERS = [
    ("L1", "Classical / literature proof",
     "main proof established in the literature", "#38e1e8"),
    ("L2", "Structured modern proof",
     "structured proof — clear step-by-step argument", "#3fb8d8"),
    ("L3", "Machine formal verification (Lean)",
     "Lean — type-checked, standard axioms only", "#4a9fd8"),
    ("L4", "Independent re-verification",
     "a second, independent re-verification", "#5a86d8"),
    ("L5", "Computational instance checks",
     "computational checks — exact tests, finite ranges", "#6a6fd8"),
    ("L6", "Community challenge log",
     "challenge log — permanent public log", "#8a6fe8"),
]
GATE_CONDITION = "0 open critical challenges"
AMBER_BRANCH = "open critical challenge → Under challenge, not counted"


def build_sec02():
    slug = "sec-vis-02"
    learn = read_text(os.path.join(MODEL_DIR, "learn_guide.py"))
    briefs = normalised(read_text(BRIEFS))
    for _lid, name, _desc, _col in LAYERS:
        assert name in learn, f"layer name not verbatim in Learn text: {name}"
    assert GATE_CONDITION in briefs
    assert AMBER_BRANCH in briefs
    assert [l[0] for l in LAYERS] == ["L1", "L2", "L3", "L4", "L5", "L6"]

    fig = new_fig("The Six Evidence Layers",
                  "Learn §1.3 — every theorem graded layer by layer, never one green tick")
    ax = diagram_ax(fig)
    ax.text(3, 95.5, "THE SIX LAYERS", fontsize=13, fontweight="bold", color=MUTED, va="center")
    ax.text(63.5, 95.5, "THE GATE", fontsize=13, fontweight="bold", color=MUTED, va="center")

    top, row_h, gap = 90.0, 12.4, 2.0
    layers_geo = []
    for i, (lid, name, desc, col) in enumerate(LAYERS):
        y1 = top - i * (row_h + gap)
        y0 = y1 - row_h
        cy = (y0 + y1) / 2
        rbox(ax, 3, y0, 54, row_h, face=PANEL, edge=PANEL_EDGE, lw=1.3, z=1)
        rbox(ax, 5.2, cy - 3.1, 7.6, 6.2, face=col, edge="none", lw=0, z=3, rounding=0.9)
        ax.text(9.0, cy, lid, fontsize=17, fontweight="bold", color=BG,
                ha="center", va="center", zorder=4)
        ax.text(14.6, cy + 2.7, name, fontsize=20.5, fontweight="bold", color=TEXT, va="center")
        ax.text(14.6, cy - 3.0, desc, fontsize=14.5, color=MUTED, va="center")
        layers_geo.append({"id": lid, "name": name, "colour": col,
                           "band": [y0, y1], "stripe_centre": [6.3, cy]})

    # Gate bracket: exactly L1 top .. L3 bottom.
    l1_top = layers_geo[0]["band"][1]
    l3_bot = layers_geo[2]["band"][0]
    bx = 60.2
    ax.plot([bx, bx], [l3_bot, l1_top], color=CYAN, linewidth=3.5, zorder=5,
            solid_capstyle="butt")
    ax.plot([58.2, bx], [l1_top, l1_top], color=CYAN, linewidth=3.5, zorder=5)
    ax.plot([58.2, bx], [l3_bot, l3_bot], color=CYAN, linewidth=3.5, zorder=5)
    ax.plot([bx, 62.4], [(l1_top + l3_bot) / 2] * 2, color=CYAN, linewidth=3.0, zorder=5)

    # Gate panel.
    rbox(ax, 63.5, 63, 33.5, 27, face=PANEL, edge=CYAN, lw=1.8, z=1)
    ax.text(65.6, 86.4, "Established gate", fontsize=22, fontweight="bold", color=CYAN, va="center")
    ax.text(65.6, 81.4, "L1 + L2 + L3 present", fontsize=18, fontweight="bold", color=TEXT, va="center")
    rbox(ax, 65.6, 73.0, 29.3, 6.4, face=CYAN, edge="none", lw=0, z=2, rounding=1.0)
    ax.text(80.25, 76.2, GATE_CONDITION, fontsize=16.5, fontweight="bold", color=BG,
            ha="center", va="center", zorder=3)
    ax.text(65.6, 69.2, "→ Established", fontsize=19, fontweight="bold", color=CYAN, va="center")
    ax.text(65.6, 65.4, "cyan in the Universe Graph", fontsize=13.5, color=MUTED, va="center")

    # Amber branch, fed from L6 up the channel left of the panels.
    l6_cy = layers_geo[5]["stripe_centre"][1]
    ax.plot([57, 60.2], [l6_cy, l6_cy], color=AMBER, linewidth=2.6, zorder=4)
    ax.plot([60.2, 60.2], [l6_cy, 46.5], color=AMBER, linewidth=2.6, zorder=4)
    ax.annotate("", xy=(63.3, 46.5), xytext=(60.2, 46.5),
                arrowprops=dict(arrowstyle="-|>", color=AMBER, lw=2.6), zorder=4)
    rbox(ax, 63.5, 36, 33.5, 21.5, face=PANEL, edge=AMBER, lw=1.8, z=1)
    ax.text(65.6, 54.2, "THE OTHER WAY", fontsize=12.5, fontweight="bold", color=AMBER, va="center")
    ax.text(65.6, 49.4, "open critical challenge →", fontsize=18.5, fontweight="bold",
            color=AMBER, va="center")
    ax.text(65.6, 44.4, "Under challenge, not counted", fontsize=18.5, fontweight="bold",
            color=AMBER, va="center")
    ax.text(65.6, 39.6, "amber — held out of the count", fontsize=14, color=MUTED, va="center")

    # Beyond-the-gate panel.
    rbox(ax, 63.5, 5.6, 33.5, 26.4, face=PANEL, edge=PANEL_EDGE, lw=1.3, z=1)
    ax.text(65.6, 29.3, "Beyond the gate", fontsize=18, fontweight="bold", color=TEXT, va="center")
    ax.text(65.6, 22.8, "L4–L6 add strength and transparency\n"
            "Evidence Strength adds all six layers\n"
            "Layer Depth counts the layers present",
            fontsize=14.5, color=MUTED, va="center", linespacing=1.55)
    ax.plot([65.6, 94.9], [16.8, 16.8], color=PANEL_EDGE, linewidth=1.1, zorder=2)
    ax.text(65.6, 13.2, "never merged into one green tick", fontsize=13.5,
            color=MUTED, va="center", style="italic")

    footer(fig, "MATHNET · Learn §1.3", "Layer names verbatim from the model / Learn text.")
    n_text = check_text_extents(fig, ax, slug)
    record(slug, ax, fig,
           {"stripe_centres": [g["stripe_centre"] for g in layers_geo],
            "bracket": [bx, l3_bot, l1_top]},
           {"layers": layers_geo,
            "bracket": {"x": bx, "y0": l3_bot, "y1": l1_top, "colour": CYAN},
            "gate_rect": [63.5, 63, 97, 90], "amber_rect": [63.5, 36, 97, 57.5]})
    save(fig, slug)
    print(f"SEC02: 6 layers verbatim; bracket y {l3_bot}..{l1_top} = L3 bottom..L1 top; "
          f"{n_text} texts inside figure")
    return {"layers": [g["name"] for g in layers_geo], "bracket_span": [l3_bot, l1_top]}


# ------------------------------------------------------------- SEC-VIS-03
def _step_motif(ax, i, cx, cy, col):
    """Small base motif per level: picture / words / checklist / formal / code."""
    if i == 0:
        ax.add_patch(Rectangle((cx - 3.2, cy - 2.1), 6.4, 4.2, facecolor=BG,
                               edgecolor=MUTED, linewidth=1.8, zorder=3))
        ax.scatter([cx - 1.7], [cy + 1.0], s=42, color=AMBER, zorder=4)
        ax.add_patch(MplPolygon([(cx - 2.6, cy - 1.5), (cx - 0.4, cy + 0.5),
                                 (cx + 0.9, cy - 1.5)], closed=True,
                                facecolor=col, edgecolor="none", zorder=4))
        ax.add_patch(MplPolygon([(cx + 0.2, cy - 1.5), (cx + 1.7, cy + 0.0),
                                 (cx + 2.7, cy - 1.5)], closed=True,
                                facecolor=col, edgecolor="none", zorder=4))
    elif i == 1:
        for k, w in enumerate((6.2, 5.2, 5.8)):
            ly = cy + 1.7 - 1.7 * k
            ax.plot([cx - w / 2, cx + w / 2], [ly, ly], color=MUTED, linewidth=2.4,
                    zorder=3, solid_capstyle="round")
    elif i == 2:
        for k in range(3):
            ly = cy + 1.9 - 1.9 * k
            ax.plot([cx - 2.9, cx - 2.45, cx - 1.5], [ly + 0.2, ly - 0.75, ly + 0.95],
                    color=GREEN, linewidth=2.2, zorder=4, solid_capstyle="round")
            ax.plot([cx - 0.6, cx + 2.9], [ly, ly], color=MUTED, linewidth=2.2,
                    zorder=3, solid_capstyle="round")
    elif i == 3:
        ax.text(cx, cy, "{ ⊢ }", fontsize=25, fontweight="bold", color=col,
                ha="center", va="center")
    else:
        ax.text(cx, cy + 0.6, "</>", fontsize=25, fontweight="bold", color=col,
                ha="center", va="center")
        ax.plot([cx - 2.4, cx + 2.4], [cy - 2.2, cy - 2.2], color=col, linewidth=2.2,
                zorder=3, solid_capstyle="round")


LEVEL_LABELS = ["Level 0 — Intuition", "Level 1 — Informal proof",
                "Level 2 — Rigorous proof", "Level 3 — Formal statement",
                "Level 4 — Lean code"]
LEVEL_DESCS = ["the picture\nfirst", "the idea\nin words", "every step\njustified",
               "Lean's exact\nterms", "code that was\ntype-checked"]
STEP_COLOURS = ["#9aa7c7", "#38e1e8", "#4fd1a5", "#7ee08a", "#f5b942"]


def build_sec03():
    slug = "sec-vis-03"
    detail = read_text(os.path.join(MODEL_DIR, "detail_v20.js"))
    m = re.search(r"LEVEL_NAMES\s*=\s*\[(.*?)\];", detail, re.S)
    assert m, "LEVEL_NAMES not found"
    source_names = re.findall(r'"([^"]+)"', m.group(1))
    assert source_names == LEVEL_LABELS, f"LEVEL_NAMES mismatch: {source_names}"
    with open(os.path.join(MODEL_DIR, "mathnet-model-v1.json"), encoding="utf-8") as fh:
        model = json.load(fh)
    paths = model["guided_paths"]
    assert len(paths) == 3, f"guided_paths count at build: {len(paths)}"
    titles = [p["title"] for p in paths]
    wrapped = ["The Road to the\nIrrationality of √2",
               "From Peano Axioms\nto FTA", "Building the\nReal Numbers"]
    for w, t in zip(wrapped, titles):
        assert normalised(w) == normalised(t), (w, t)

    fig = new_fig("The Proof Journey",
                  "Learn §1.4 — from intuition to Lean code, level by level")
    ax = diagram_ax(fig)
    ax.text(2, 97.2, "ONE PROOF, LEVEL BY LEVEL", fontsize=13, fontweight="bold",
            color=MUTED, va="center")

    baseline = 22.0
    tops = [42.0, 54.0, 66.0, 78.0, 90.0]
    mid_details = [None, None, ("rigorous steps,\nno gaps", 40.0),
                   ("declaration &\naxiom footprint", 48.0),
                   ("exact code,\nre-runnable", 56.0)]
    steps_geo = []
    ax.plot([2, 98.6], [baseline, baseline], color=PANEL_EDGE, linewidth=2.2, zorder=1)
    for i, (label, desc, col, top) in enumerate(zip(LEVEL_LABELS, LEVEL_DESCS,
                                                    STEP_COLOURS, tops)):
        x0 = 2 + i * 19.5
        x1 = x0 + 18.6
        cx = (x0 + x1) / 2
        rbox(ax, x0, baseline, 18.6, top - baseline, face=PANEL, edge=PANEL_EDGE, lw=1.3, z=2)
        hcol = col.lstrip("#")
        rgba = tuple(int(hcol[k:k + 2], 16) / 255 for k in (0, 2, 4)) + (0.10,)
        rbox(ax, x0 + 1.1, baseline + 1.1, 16.4, top - baseline - 2.2,
             face=rgba, edge="none", lw=0, z=2, rounding=0.9)
        ax.add_patch(Rectangle((x0 + 0.8, top - 2.3), 17.0, 1.5,
                               facecolor=col, edgecolor="none", zorder=3))
        ax.text(cx, top + 3.4, label, fontsize=15.5, fontweight="bold", color=TEXT,
                ha="center", va="center")
        if i == 0:
            ax.text(cx, top - 6.8, str(i), fontsize=30, fontweight="bold", color=col,
                    ha="center", va="center")
            ax.text(cx, top - 11.6, "the picture first", fontsize=13.5, color=MUTED,
                    ha="center", va="center")
            _step_motif(ax, i, cx, 25.7, col)
        else:
            ax.text(cx, top - 7.6, str(i), fontsize=30, fontweight="bold", color=col,
                    ha="center", va="center")
            ax.text(cx, top - 14.2, desc, fontsize=14, color=MUTED,
                    ha="center", va="center", linespacing=1.45)
            if mid_details[i] is not None:
                mtext, my = mid_details[i]
                ax.plot([cx, cx], [my + 3.6, top - 17.5], color=col, linewidth=1.2,
                        linestyle=(0, (2, 3)), alpha=0.55, zorder=2)
                ax.plot([cx, cx], [33.5, my - 3.6], color=col, linewidth=1.2,
                        linestyle=(0, (2, 3)), alpha=0.55, zorder=2)
                ax.text(cx, my, mtext, fontsize=13.5, color=MUTED,
                        ha="center", va="center", linespacing=1.45)
            else:
                ax.plot([cx, cx], [33.5, top - 17.5], color=col, linewidth=1.2,
                        linestyle=(0, (2, 3)), alpha=0.55, zorder=2)
            _step_motif(ax, i, cx, 29.5, col)
        steps_geo.append({"label": label, "colour": col, "x": [x0, x1],
                          "top": top, "bottom": baseline,
                          "bar_centre": [cx, top - 1.55]})
    assert all(steps_geo[i]["top"] < steps_geo[i + 1]["top"] for i in range(4))
    assert all(steps_geo[i]["x"][0] < steps_geo[i + 1]["x"][0] for i in range(4))

    # Guided Paths ribbon (no baked count; titles verbatim from the model).
    rbox(ax, 2, 2, 96.6, 15, face=PANEL, edge=PANEL_EDGE, lw=1.3, z=1)
    ax.text(4.2, 12.2, "Guided Paths", fontsize=19, fontweight="bold", color=TEXT, va="center")
    ax.text(4.2, 7.0, "Curated journeys\nthrough the graph", fontsize=12.5,
            color=MUTED, va="center", linespacing=1.45)
    ax.plot([24.8, 24.8], [4.5, 14.5], color=PANEL_EDGE, linewidth=1.2, zorder=2)
    for i, title in enumerate(wrapped):
        cx0 = 26.5 + i * 24.0
        rbox(ax, cx0, 4.2, 23.0, 10.6, face=BG, edge=PANEL_EDGE, lw=1.2, z=2, rounding=0.9)
        ccx = cx0 + 11.5
        ax.plot([ccx - 2.6, ccx + 2.6], [12.6, 12.6], color=CYAN, linewidth=1.4, zorder=2)
        ax.scatter([ccx - 2.6, ccx, ccx + 2.6], [12.6, 12.6, 12.6], s=55,
                   color=CYAN, zorder=3)
        ax.text(ccx, 8.2, title, fontsize=14.5, color=TEXT, ha="center",
                va="center", linespacing=1.4)

    footer(fig, "MATHNET · Learn §1.4",
           "Level names verbatim · Guided Path titles verbatim from the model.")
    n_text = check_text_extents(fig, ax, slug)
    record(slug, ax, fig,
           {"bar_centres": [s["bar_centre"] for s in steps_geo]},
           {"steps": steps_geo, "ribbon_rect": [2, 2, 98.6, 17],
            "path_titles": titles})
    save(fig, slug)
    print(f"SEC03: LEVEL_NAMES byte-identical; tops {tops}; paths {titles}; "
          f"{n_text} texts inside figure")
    return {"level_names": LEVEL_LABELS, "tops": tops, "path_titles": titles}


# ------------------------------------------------------------- SEC-VIS-09
STAGE1 = "Submit a proof"
STAGE2 = "verified at the full bar (sources checked, Lean type-check where possible)"
STAGE3 = "admitted and credited by name"
OWNERSHIP = "submitting transfers no ownership — MATHNET belongs to Jake Riley"


def _doc_icon(ax, cx, cy, s, col):
    # Aspect-compensated: axes are ~18.2 px per x-unit, ~8.2 px per y-unit.
    w, h = 3.3, 8.6
    x, y = cx - w / 2, cy - h / 2
    ax.add_patch(Rectangle((x, y), w, h, facecolor=BG,
                           edgecolor=col, linewidth=2.4, zorder=4))
    ax.add_patch(MplPolygon([(x + w - 0.85, y + h), (x + w, y + h - 2.0),
                             (x + w - 0.85, y + h - 2.0)], closed=True,
                            facecolor=col, edgecolor="none", zorder=5))
    for k in range(3):
        ly = cy + 1.9 - 1.7 * k
        ax.plot([cx - 1.05, cx + 1.05], [ly, ly], color=MUTED, linewidth=2.0, zorder=5)


def _shield_icon(ax, cx, cy, s, col):
    pts = [(cx - 2.25, cy + 3.5), (cx + 2.25, cy + 3.5),
           (cx + 2.25, cy - 0.6), (cx, cy - 4.3),
           (cx - 2.25, cy - 0.6)]
    ax.add_patch(MplPolygon(pts, closed=True, facecolor=BG, edgecolor=col,
                            linewidth=2.4, zorder=4))
    ax.plot([cx - 1.25, cx - 0.3, cx + 1.35],
            [cy + 0.3, cy - 0.95, cy + 1.45],
            color=GREEN, linewidth=3.2, zorder=5, solid_capstyle="round")


def _badge_icon(ax, cx, cy, s, col):
    from matplotlib.patches import Ellipse
    ax.add_patch(Ellipse((cx, cy + 0.7), 3.75, 8.3, facecolor=BG,
                         edgecolor=col, linewidth=2.4, zorder=4))
    star = []
    for k in range(10):
        r = 17.0 if k % 2 == 0 else 7.2
        a = math.pi / 2 + k * math.pi / 5
        star.append((cx + (r / 18.24) * math.cos(a),
                     cy + 0.7 + (r / 8.15) * math.sin(a)))
    ax.add_patch(MplPolygon(star, closed=True, facecolor=col, edgecolor="none", zorder=5))
    ax.add_patch(MplPolygon([(cx - 1.0, cy - 2.7), (cx - 0.25, cy - 3.4),
                             (cx - 0.6, cy - 5.6)], closed=True,
                            facecolor=col, edgecolor="none", zorder=3))
    ax.add_patch(MplPolygon([(cx + 1.0, cy - 2.7), (cx + 0.25, cy - 3.4),
                             (cx + 0.6, cy - 5.6)], closed=True,
                            facecolor=col, edgecolor="none", zorder=3))


def build_sec09():
    slug = "sec-vis-09"
    briefs = normalised(read_text(BRIEFS))
    for phrase in (STAGE1, STAGE2, STAGE3, OWNERSHIP):
        assert normalised(phrase) in briefs, f"phrase not in brief terms: {phrase}"

    fig = new_fig("Submit a Proof",
                  "Contribute — verified at the full bar before admission")
    ax = diagram_ax(fig)
    ax.text(3, 95.5, "THE PIPELINE", fontsize=13, fontweight="bold", color=MUTED, va="center")
    ax.text(97, 95.5, "no verification → no admission", fontsize=13.5, fontweight="bold",
            color=AMBER, va="center", ha="right")

    cards = [
        {"stage": STAGE1, "accent": BLUE, "x": (3, 29), "y": (36, 80),
         "kicker": "SEND", "icon": _doc_icon},
        {"stage": STAGE2, "accent": CYAN, "x": (35.5, 64.5), "y": (34, 82),
         "kicker": "THE GATE", "icon": _shield_icon},
        {"stage": STAGE3, "accent": GREEN, "x": (71, 97), "y": (36, 80),
         "kicker": "ADMISSION", "icon": _badge_icon},
    ]
    cards_geo = []
    for c in cards:
        (x0, x1), (y0, y1) = c["x"], c["y"]
        cx = (x0 + x1) / 2
        rbox(ax, x0, y0, x1 - x0, y1 - y0, face=PANEL, edge=PANEL_EDGE, lw=1.4, z=1)
        ax.add_patch(Rectangle((x0 + 0.9, y1 - 2.4), x1 - x0 - 1.8, 1.5,
                               facecolor=c["accent"], edgecolor="none", zorder=3))
        c["icon"](ax, cx, y1 - 9.5, 11, c["accent"])
        ax.text(cx, y1 - 17.5, c["kicker"], fontsize=12.5, fontweight="bold",
                color=c["accent"], ha="center", va="center")
        cards_geo.append({"stage": c["stage"], "accent": c["accent"],
                          "x": [x0, x1], "y": [y0, y1], "centre": [cx, (y0 + y1) / 2],
                          "bar_centre": [cx, y1 - 1.65]})

    ax.text(16, 55.5, STAGE1, fontsize=23, fontweight="bold", color=TEXT,
            ha="center", va="center")
    ax.text(16, 48.5, "through the\nsubmission form", fontsize=14.5, color=MUTED,
            ha="center", va="center", linespacing=1.45)
    ax.text(16, 41.5, "your work, your name", fontsize=13, color=MUTED,
            ha="center", va="center", style="italic")

    ax.text(50, 58.5, "verified at the full bar", fontsize=20, fontweight="bold",
            color=TEXT, ha="center", va="center")
    ax.text(50, 53.0, "(sources checked, Lean\ntype-check where possible)",
            fontsize=15, color=TEXT, ha="center", va="center", linespacing=1.45)
    ax.plot([39.5, 60.5], [48.6, 48.6], color=PANEL_EDGE, linewidth=1.1, zorder=2)
    for ly, lab in ((45.6, "sources checked"), (41.9, "Lean type-check where possible")):
        ax.text(41.2, ly, "✓", fontsize=15, fontweight="bold", color=GREEN, va="center")
        ax.text(43.2, ly, lab, fontsize=14, color=TEXT, va="center")
    ax.text(50, 37.6, "admission only after this gate", fontsize=14.5, fontweight="bold",
            color=AMBER, ha="center", va="center")

    ax.text(84, 56.5, "admitted and\ncredited by name", fontsize=20, fontweight="bold",
            color=TEXT, ha="center", va="center", linespacing=1.4)
    ax.text(84, 48.0, "only after passing\nverification", fontsize=14.5, color=MUTED,
            ha="center", va="center", linespacing=1.45)
    ax.text(84, 41.5, "credited by name", fontsize=13, color=MUTED,
            ha="center", va="center", style="italic")

    ax.annotate("", xy=(35.2, 58), xytext=(29.3, 58),
                arrowprops=dict(arrowstyle="-|>", color=CYAN, lw=3.2), zorder=5)
    ax.annotate("", xy=(70.7, 58), xytext=(64.8, 58),
                arrowprops=dict(arrowstyle="-|>", color=CYAN, lw=3.2), zorder=5)
    ax.text(67.75, 63.5, "only if\nverified", fontsize=12.5, fontweight="bold",
            color=AMBER, ha="center", va="center", linespacing=1.4)

    rbox(ax, 3, 10, 94, 18, face=PANEL, edge=AMBER, lw=1.6, z=1)
    rbox(ax, 5, 23.6, 13.5, 3.6, face=AMBER, edge="none", lw=0, z=2, rounding=0.7)
    ax.text(11.75, 25.4, "OWNERSHIP", fontsize=11, fontweight="bold", color=BG,
            ha="center", va="center", zorder=3)
    ax.text(50, 19.0, OWNERSHIP, fontsize=18.5, fontweight="bold", color=TEXT,
            ha="center", va="center")
    ax.text(50, 13.8, "Credit is by name on admission — ownership stays with you.",
            fontsize=13.5, color=MUTED, ha="center", va="center")

    footer(fig, "MATHNET · Contribute", "Stage wording from the live submission form terms.")
    n_text = check_text_extents(fig, ax, slug)
    record(slug, ax, fig,
           {"card_centres": [g["centre"] for g in cards_geo],
            "arrow_mids": [[32.25, 58], [67.75, 58]]},
           {"cards": cards_geo, "side_rect": [3, 10, 97, 28],
            "arrows": [[32.25, 58], [67.75, 58]]})
    save(fig, slug)
    print(f"SEC09: 3 stages verbatim; ownership note present; {n_text} texts inside figure")
    return {"stages": [STAGE1, STAGE2, STAGE3], "ownership": OWNERSHIP}


if __name__ == "__main__":
    results = {}
    results["sec-vis-02"] = build_sec02()
    results["sec-vis-03"] = build_sec03()
    results["sec-vis-09"] = build_sec09()
    with open(os.path.join(OUT, "verify-data-sec-p2.json"), "w") as fh:
        json.dump({"transforms": VERIFY, "computed": results}, fh, indent=1, default=str)
    print("ALL SEC P2 BUILDS DONE")
