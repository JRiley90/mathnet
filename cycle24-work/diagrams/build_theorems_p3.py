#!/usr/bin/env python3
"""MATHNET theorem visuals P3 — 5 marginal programmatic exact builds.
THM-VIS-007 Bézout, 020 Rational Root, 022 Well-Ordering, 025 Archimedean,
027 sqrt(p) parity. Every plotted number is computed here; assertions enforce
the briefs' arithmetic verification items. Pixel checks live in
verify_theorems_p3.py, driven by verify-data-p3.json written here.
Style/helpers follow build_theorems_p1.py / p2.py exactly.
"""
import json, math, os
from fractions import Fraction

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import (Polygon as MplPolygon, Circle, FancyBboxPatch,
                                Arc, Wedge, Rectangle, Ellipse, FancyArrowPatch)

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "theorems")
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


def panel_box(fig, rect):
    box = FancyBboxPatch((rect[0], rect[1]), rect[2], rect[3],
                         boxstyle="round,pad=0.004,rounding_size=0.012",
                         transform=fig.transFigure, facecolor=PANEL,
                         edgecolor=PANEL_EDGE, linewidth=1.2, zorder=0)
    fig.patches.append(box)
    return box


def style_ax(ax, xlabel=None, ylabel=None, grid=True):
    # Figure-level panel patches draw above axes; raise axes and make their
    # patch transparent so panel colour shows through behind the content.
    ax.set_zorder(3)
    ax.patch.set_alpha(0)
    for s in ax.spines.values():
        s.set_color(PANEL_EDGE)
        s.set_linewidth(1.2)
    if grid:
        ax.grid(True, color=GRID, linewidth=0.7, zorder=0)
    ax.tick_params(labelsize=12.5)
    if xlabel:
        ax.set_xlabel(xlabel, fontsize=14)
    if ylabel:
        ax.set_ylabel(ylabel, fontsize=14)


def save(fig, slug):
    path = os.path.join(OUT, f"vis-{slug}.png")
    fig.savefig(path, dpi=100)
    plt.close(fig)
    return path


def record_transform(slug, ax, fig, points):
    """Store axes pixel bbox + limits + key data points for the pixel verifier."""
    fig.canvas.draw()
    bbox = ax.get_position()
    W, H = fig.canvas.get_width_height()
    entry = {
        "axes_px": [bbox.x0 * W, (1 - bbox.y1) * H, bbox.x1 * W, (1 - bbox.y0) * H],
        "xlim": list(ax.get_xlim()), "ylim": list(ax.get_ylim()),
        "xscale": ax.get_xscale(), "yscale": ax.get_yscale(),
        "points": points,
        "points_px": {},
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
    VERIFY.setdefault(slug, []).append(entry)


# ---------------------------------------------------------------- THM-VIS-007
def build_bezout():
    slug = "bezout-euclid"
    # Euclid's algorithm on (69, 15), computed.
    steps = []
    a, b = 69, 15
    while b:
        q, r = divmod(a, b)
        steps.append((a, b, q, r))
        a, b = b, r
    assert steps == [(69, 15, 4, 9), (15, 9, 1, 6), (9, 6, 1, 3), (6, 3, 2, 0)], steps
    rems = [r for (_, _, _, r) in steps]
    assert rems == [9, 6, 3, 0] and all(rems[i] > rems[i + 1] for i in range(3))
    g = math.gcd(15, 69)
    assert g == 3 and 15 * (-9) + 69 * 2 == 3
    # Back-substitution chain, each line recomputed exactly.
    chain = [
        ("3 = 9 − 6", 9 - 6),
        ("= 9 − (15 − 9) = 2·9 − 15", 2 * 9 - 15),
        ("= 2·(69 − 4·15) − 15", 2 * (69 - 4 * 15) - 15),
        ("= 2·69 − 9·15", 2 * 69 - 9 * 15),
    ]
    assert all(v == 3 for _, v in chain)

    fig = new_fig("Bézout's Identity",
                  "Euclid's algorithm shrinks to the gcd — then runs backwards")
    panel_box(fig, (0.031, 0.13, 0.55, 0.72))
    panel_box(fig, (0.605, 0.13, 0.364, 0.72))
    fig.text(0.045, 0.815, "Divide, keep the remainder", fontsize=17,
             fontweight="bold", color=TEXT, va="top")
    fig.text(0.619, 0.815, "Run it backwards", fontsize=17,
             fontweight="bold", color=TEXT, va="top")

    ax = fig.add_axes([0.045, 0.20, 0.52, 0.56])
    ax.set_xlim(0, 87)
    ax.set_ylim(-0.7, 4.3)
    ax.set_yticks([])
    ax.set_xticks([0, 15, 30, 45, 60, 69])
    style_ax(ax, xlabel="length", grid=False)
    ax.grid(True, axis="x", color=GRID, linewidth=0.7, zorder=0)
    rem_edges = {}
    for i, (a_, b_, q_, r_) in enumerate(steps):
        y = 3.55 - i * 1.02
        # quotient blocks of length b_
        for k in range(q_):
            ax.add_patch(Rectangle((k * b_, y - 0.3), b_, 0.6,
                                   facecolor="#2a3a6e", edgecolor=CYAN,
                                   linewidth=1.4, zorder=2))
            ax.text(k * b_ + b_ / 2, y, str(b_), ha="center", va="center",
                    fontsize=13, color=TEXT, zorder=3)
        # remainder block
        if r_ > 0:
            ax.add_patch(Rectangle((q_ * b_, y - 0.3), r_, 0.6,
                                   facecolor=AMBER, edgecolor="#0d1226",
                                   linewidth=1.0, zorder=2))
            ax.text(q_ * b_ + r_ / 2, y, str(r_), ha="center", va="center",
                    fontsize=13, fontweight="bold", color="#0d1226", zorder=3)
        else:
            ax.plot([q_ * b_], [y], marker="|", markersize=26, color=AMBER,
                    markeredgewidth=2.4, zorder=3)
        ax.text(a_ + 2.2, y, f"{a_} = {q_}·{b_} + {r_}", ha="left",
                va="center", fontsize=14.5, color=TEXT, zorder=3)
        rem_edges[f"rem{i}"] = [q_ * b_ + r_, y]
        rem_edges[f"rem{i}_start"] = [q_ * b_, y]
    ax.text(37, -0.62, "remainders 9, 6, 3, 0 — strictly shrinking",
            ha="center", va="center", fontsize=13.5, color=MUTED)
    record_transform(slug, ax, fig, rem_edges)

    axr = fig.add_axes([0.619, 0.20, 0.336, 0.56])
    axr.axis("off")
    axr.set_zorder(3)
    axr.patch.set_alpha(0)
    axr.set_xlim(0, 10)
    axr.set_ylim(0, 10)
    for i, (line, _) in enumerate(chain):
        axr.text(0.2, 8.6 - i * 1.55, line, fontsize=17.5, color=TEXT,
                 va="center", ha="left")
    axr.add_patch(FancyBboxPatch((0.1, 0.7), 9.8, 1.7,
                                 boxstyle="round,pad=0.12,rounding_size=0.25",
                                 facecolor="#12351f", edgecolor=GREEN,
                                 linewidth=1.6, zorder=1))
    axr.text(5.0, 1.55, "15×(−9) + 69×2 = 3", ha="center", va="center",
             fontsize=21, fontweight="bold", color=GREEN, zorder=2)
    axr.text(5.0, 3.05, "the gcd, built from 15 and 69", ha="center",
             va="center", fontsize=13.5, color=MUTED)
    footer(fig, "Bachet 1624; Bézout 1779",
           left_note="gcd(15, 69) = 3 — every division step recomputed exactly")
    return save(fig, slug)


# ---------------------------------------------------------------- THM-VIS-020
def build_rational_root():
    slug = "rational-root-filter"
    # f(x) = 3x^3 - 5x^2 + 5x - 2, exact Fraction evaluation.
    def f(x):
        return 3 * x ** 3 - 5 * x ** 2 + 5 * x - 2
    # Candidate set {p/q : p | 2, q | 3}, computed.
    divs = lambda n: [d for d in range(1, n + 1) if n % d == 0]
    cands = sorted({Fraction(s * p, q) for p in divs(2) for q in divs(3)
                    for s in (1, -1)})
    assert cands == [Fraction(-2), Fraction(-1), Fraction(-2, 3),
                     Fraction(-1, 3), Fraction(1, 3), Fraction(2, 3),
                     Fraction(1), Fraction(2)], cands
    vals = {c: f(c) for c in cands}
    assert f(Fraction(2, 3)) == 0
    # 8/9 - 20/9 + 30/9 - 18/9 = 0, term by term.
    x = Fraction(2, 3)
    assert (3 * x ** 3, -5 * x ** 2, 5 * x, Fraction(-2)) == \
        (Fraction(8, 9), Fraction(-20, 9), Fraction(30, 9), Fraction(-18, 9))
    assert all(v != 0 for c, v in vals.items() if c != Fraction(2, 3))
    roots = [c for c in cands if vals[c] == 0]
    assert roots == [Fraction(2, 3)]

    def chip_label(c):
        if c.denominator == 1:
            return str(c.numerator)
        return f"{c.numerator}/{c.denominator}"

    def val_label(v):
        if v.denominator == 1:
            return str(v.numerator)
        return f"{v.numerator}/{v.denominator}"

    fig = new_fig("Rational Root Theorem",
                  "The candidate filter: any rational root of 3x³−5x²+5x−2 is on a short list")
    panel_box(fig, (0.031, 0.30, 0.62, 0.55))
    panel_box(fig, (0.675, 0.30, 0.294, 0.55))
    panel_box(fig, (0.031, 0.13, 0.938, 0.14))
    fig.text(0.045, 0.815, "The graph crosses zero at x = 2/3", fontsize=17,
             fontweight="bold", color=TEXT, va="top")
    fig.text(0.689, 0.815, "The candidates, tested", fontsize=17,
             fontweight="bold", color=TEXT, va="top")

    ax = fig.add_axes([0.065, 0.36, 0.55, 0.40])
    xs = np.linspace(-2.6, 2.6, 800)
    ys = 3 * xs ** 3 - 5 * xs ** 2 + 5 * xs - 2
    ax.plot(xs, ys, color=CYAN, linewidth=2.6, zorder=3)
    ax.axhline(0, color=PANEL_EDGE, linewidth=1.2, zorder=1)
    ax.axvline(0, color=PANEL_EDGE, linewidth=1.0, zorder=1)
    ax.set_xlim(-2.6, 2.6)
    ax.set_ylim(-22, 22)
    style_ax(ax, xlabel="x", ylabel="f(x) = 3x³−5x²+5x−2")
    rx = float(Fraction(2, 3))
    ax.plot([rx], [0], marker="o", markersize=15, markerfacecolor="none",
            markeredgecolor=GREEN, markeredgewidth=2.6, zorder=5)
    ax.annotate("2/3 — the root", (rx, 0), (1.25, 7.5), fontsize=15,
                color=GREEN, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=GREEN, lw=1.8))
    # candidate positions on the x-axis (non-roots: small grey ticks)
    for c in cands:
        if c == Fraction(2, 3):
            continue
        ax.plot([float(c)], [0], marker="x", markersize=9, color=MUTED,
                markeredgewidth=1.8, zorder=4)
    record_transform(slug, ax, fig, {
        "root": [rx, 0],
        "left_of_root": [rx - 0.35, float(f(Fraction(19, 60)))],
        "right_of_root": [rx + 0.35, float(f(Fraction(61, 60)))],
    })

    axc = fig.add_axes([0.689, 0.36, 0.266, 0.40])
    axc.axis("off")
    axc.set_zorder(3)
    axc.patch.set_alpha(0)
    axc.set_xlim(0, 10)
    axc.set_ylim(0, 10)
    order = [Fraction(-2), Fraction(-1), Fraction(-2, 3), Fraction(-1, 3),
             Fraction(1, 3), Fraction(2, 3), Fraction(1), Fraction(2)]
    chip_centres = {}
    for i, c in enumerate(order):
        col = i % 2
        row = 3 - i // 2
        cx, cy = 2.6 + col * 4.9, 1.55 + row * 2.15
        is_root = (c == Fraction(2, 3))
        fc = "#12351f" if is_root else "#1d2748"
        ec = GREEN if is_root else PANEL_EDGE
        axc.add_patch(FancyBboxPatch((cx - 2.05, cy - 0.72), 4.1, 1.44,
                                     boxstyle="round,pad=0.06,rounding_size=0.22",
                                     facecolor=fc, edgecolor=ec, linewidth=1.6,
                                     zorder=1))
        axc.text(cx, cy + 0.28, chip_label(c), ha="center", va="center",
                 fontsize=17, fontweight="bold",
                 color=GREEN if is_root else TEXT, zorder=2)
        axc.text(cx, cy - 0.42, f"f = {val_label(vals[c])}", ha="center",
                 va="center", fontsize=11.5,
                 color=GREEN if is_root else MUTED, zorder=2)
        if not is_root:
            axc.plot([cx - 1.95, cx + 1.95], [cy - 0.62, cy + 0.62],
                     color=RED, linewidth=1.6, zorder=3)
            axc.plot([cx - 1.95, cx + 1.95], [cy + 0.62, cy - 0.62],
                     color=RED, linewidth=1.6, zorder=3)
        chip_centres[f"chip_{chip_label(c)}"] = [cx, cy]
    record_transform(slug, axc, fig, chip_centres)

    fig.text(0.5, 0.205, "p divides 2, q divides 3 — a filter, not a promise",
             ha="center", va="center", fontsize=19, fontweight="bold",
             color=AMBER)
    fig.text(0.5, 0.158, "2/3 is the root; the rest were tested, not roots — "
                          "f(2/3) = 8/9 − 20/9 + 30/9 − 18/9 = 0 exactly",
             ha="center", va="center", fontsize=13.5, color=MUTED)
    footer(fig, "Author unknown — test usually credited to Descartes",
           left_note="candidate set {p/q : p|2, q|3} computed; every f-value exact")
    return save(fig, slug)


# ---------------------------------------------------------------- THM-VIS-022
def build_well_ordering():
    slug = "well-ordering-least"
    assert 31 ** 2 == 961 and 961 <= 1000 < 1024 and 32 ** 2 == 1024
    least = min(n for n in range(1, 500) if n * n > 1000)
    assert least == 32
    halves = [Fraction(1, 2 ** k) for k in range(7)]  # 1 .. 1/64

    fig = new_fig("Well-Ordering Principle",
                  "Naturals always have a smallest member — reals can halve forever")
    panel_box(fig, (0.031, 0.52, 0.938, 0.33))
    panel_box(fig, (0.031, 0.13, 0.938, 0.33))
    fig.text(0.045, 0.815, "The set {n : n² > 1000} — least member 32",
             fontsize=17, fontweight="bold", color=TEXT, va="top")
    fig.text(0.045, 0.425, "Positive reals 1, 1/2, 1/4, 1/8, … — no smallest",
             fontsize=17, fontweight="bold", color=TEXT, va="top")

    ax = fig.add_axes([0.065, 0.58, 0.88, 0.17])
    ax.set_xlim(28.4, 40.6)
    ax.set_ylim(-1.15, 1.35)
    ax.set_yticks([])
    ax.set_xticks(list(range(29, 41)))
    style_ax(ax, grid=False)
    ax.axhline(0, color=PANEL_EDGE, linewidth=1.4, zorder=1)
    pts = {}
    for n in range(29, 41):
        inside = n * n > 1000
        if n == 32:
            ax.plot([n], [0], marker="o", markersize=21, markerfacecolor=AMBER,
                    markeredgecolor=TEXT, markeredgewidth=1.6, zorder=5)
            ax.annotate("least member 32\n32² = 1024", (32, 0), (33.1, 0.78),
                        fontsize=14.5, color=AMBER, fontweight="bold",
                        arrowprops=dict(arrowstyle="->", color=AMBER, lw=1.7))
        elif inside:
            ax.plot([n], [0], marker="o", markersize=11, markerfacecolor=CYAN,
                    markeredgecolor="#0d1226", markeredgewidth=0.8, zorder=4)
        else:
            ax.plot([n], [0], marker="o", markersize=11, markerfacecolor="none",
                    markeredgecolor=MUTED, markeredgewidth=1.6, zorder=4)
        pts[f"n{n}"] = [n, 0]
    ax.annotate("31² = 961 — not in the set", (31, 0), (28.7, 0.78),
                fontsize=13.5, color=MUTED,
                arrowprops=dict(arrowstyle="->", color=MUTED, lw=1.4))
    ax.text(40.4, -0.85, "every later natural is in the set →", ha="right",
            va="center", fontsize=13, color=MUTED)
    record_transform(slug, ax, fig, pts)

    axb = fig.add_axes([0.065, 0.19, 0.88, 0.17])
    # log2 axis: position = -log2(value) so halving steps are equal.
    axb.set_xlim(-0.7, 7.3)
    axb.set_ylim(-1.15, 1.35)
    axb.set_yticks([])
    axb.set_xticks([])
    style_ax(axb, grid=False)
    axb.axhline(0, color=PANEL_EDGE, linewidth=1.4, zorder=1)
    labels = ["1", "1/2", "1/4", "1/8", "1/16", "1/32", "1/64"]
    hpts = {}
    for k, h in enumerate(halves):
        x = float(k)  # -log2(1/2^k) = k exactly
        assert Fraction(1, 2 ** k) == h
        axb.plot([x], [0], marker="o", markersize=12, markerfacecolor=CYAN,
                 markeredgecolor="#0d1226", markeredgewidth=0.8, zorder=4)
        axb.text(x, 0.42, labels[k], ha="center", va="bottom", fontsize=14,
                 color=TEXT)
        hpts[f"half{k}"] = [x, 0]
    axb.annotate("", (7.05, 0), (6.35, 0),
                 arrowprops=dict(arrowstyle="->", color=AMBER, lw=2.0))
    axb.text(6.7, 0.42, "…", ha="center", va="bottom", fontsize=20, color=AMBER)
    axb.text(7.25, -0.85, "0 is never reached — halving never stops",
             ha="right", va="center", fontsize=13.5, color=AMBER)
    axb.text(0, -0.85, "equal steps: each point is half the one before",
             ha="left", va="center", fontsize=13, color=MUTED)
    record_transform(slug, axb, fig, hpts)

    footer(fig, "Author unknown — classical property of ℕ, equivalent to induction",
           left_note="31² = 961 ≤ 1000 < 1024 = 32² — recomputed exactly")
    return save(fig, slug)


# ---------------------------------------------------------------- THM-VIS-025
def build_archimedean():
    slug = "archimedean-yardstick"
    x100 = Fraction(1007, 10)  # 100.7
    assert x100 < 101 and Fraction(100) < x100
    step = Fraction(7, 10)     # 0.7 (build param)
    y = Fraction(5)
    n = y // step + 1
    assert n == 8
    assert (n - 1) * step <= y < n * step
    assert (n - 1) * step == Fraction(49, 10) and n * step == Fraction(56, 10)

    fig = new_fig("Archimedean Property",
                  "Mark off a yardstick past any distance")
    panel_box(fig, (0.031, 0.55, 0.938, 0.30))
    panel_box(fig, (0.031, 0.13, 0.938, 0.36))
    fig.text(0.045, 0.815, "100.7 sits below 101", fontsize=17,
             fontweight="bold", color=TEXT, va="top")
    fig.text(0.045, 0.455, "A 0.7 yardstick, marked off 8 times, passes 5",
             fontsize=17, fontweight="bold", color=TEXT, va="top")

    ax = fig.add_axes([0.065, 0.61, 0.88, 0.14])
    ax.set_xlim(99.9, 102.1)
    ax.set_ylim(-1.2, 1.3)
    ax.set_yticks([])
    ax.set_xticks([100, 101, 102])
    style_ax(ax, grid=False)
    ax.axhline(0, color=PANEL_EDGE, linewidth=1.4, zorder=1)
    for v, lab, col in [(100, "100", MUTED), (101, "101", TEXT), (102, "102", MUTED)]:
        ax.plot([v], [0], marker="|", markersize=22, color=col,
                markeredgewidth=2.0, zorder=3)
    ax.plot([float(x100)], [0], marker="o", markersize=15,
            markerfacecolor=AMBER, markeredgecolor=TEXT, markeredgewidth=1.4,
            zorder=5)
    ax.annotate("x = 100.7", (float(x100), 0), (100.28, 0.72), fontsize=15,
                color=AMBER, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=AMBER, lw=1.7))
    ax.text(101.55, 0.72, "every real is below some natural number",
            ha="left", va="center", fontsize=13.5, color=MUTED)
    record_transform(slug, ax, fig, {
        "x100_7": [float(x100), 0], "n101": [101, 0], "n100": [100, 0]})

    axb = fig.add_axes([0.065, 0.19, 0.88, 0.20])
    axb.set_xlim(-0.25, 6.1)
    axb.set_ylim(-1.35, 1.5)
    axb.set_yticks([])
    axb.set_xticks([0, 1, 2, 3, 4, 5, 6])
    style_ax(axb, grid=False)
    axb.axhline(0, color=PANEL_EDGE, linewidth=1.4, zorder=1)
    spts = {}
    for k in range(int(n)):
        x0 = float(k * step)
        x1 = float((k + 1) * step)
        last = (k == int(n) - 1)
        axb.add_patch(Rectangle((x0, -0.28), float(step), 0.56,
                                facecolor=AMBER if last else "#2a3a6e",
                                edgecolor=CYAN if not last else "#0d1226",
                                linewidth=1.3, zorder=2))
        axb.text((x0 + x1) / 2, 0, "0.7", ha="center", va="center",
                 fontsize=11.5, color="#0d1226" if last else TEXT, zorder=3)
        spts[f"step{k}_end"] = [x1, 0]
    axb.plot([float(y)], [0], marker="|", markersize=30, color=RED,
             markeredgewidth=2.6, zorder=5)
    axb.annotate("y = 5", (float(y), 0), (4.55, 0.95), fontsize=15,
                 color=RED, fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color=RED, lw=1.7))
    axb.annotate("7 × 0.7 = 4.9 — not yet past", (float(7 * step), 0),
                 (2.6, 0.95), fontsize=13.5, color=MUTED,
                 arrowprops=dict(arrowstyle="->", color=MUTED, lw=1.4))
    axb.annotate("8 × 0.7 = 5.6 > 5", (float(n * step), 0), (5.35, -0.95),
                 fontsize=14.5, color=AMBER, fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color=AMBER, lw=1.7))
    spts["y_flag"] = [float(y), 0]
    record_transform(slug, axb, fig, spts)

    fig.text(0.5, 0.095,
             "some n has nx > y — no real is infinitely large, none infinitesimally small",
             ha="center", va="center", fontsize=15, color=TEXT)
    footer(fig, "Eudoxus, 4th century BCE; Archimedes, c. 225 BCE",
           left_note="n = ⌊y/x⌋ + 1 computed exactly: 4.9 ≤ 5 < 5.6")
    return save(fig, slug)


# ---------------------------------------------------------------- THM-VIS-027
def build_sqrtp():
    slug = "sqrtp-parity"
    primes = [2, 3, 5, 7, 11, 13]
    # Independent recomputation of the compcheck claim: no fraction with
    # denominator <= 2000 squares to any of these primes.
    for p in primes:
        for q in range(1, 2001):
            v = p * q * q
            a = math.isqrt(v)
            assert a * a != v, (p, q)
    # Parity core: v_p(a^2) is even, v_p(p*b^2) is odd — spot-check exactly.
    def vp(n, p):
        c = 0
        while n % p == 0:
            n //= p
            c += 1
        return c
    for p in primes:
        for a in (p, p * p, 2 * p, 3 * p * p):
            assert vp(a * a, p) % 2 == 0
            assert vp(p * a * a, p) % 2 == 1
    roots = {p: math.sqrt(p) for p in primes}
    assert all(roots[primes[i]] < roots[primes[i + 1]] for i in range(5))

    fig = new_fig("Irrationality of √p",
                  "The even-versus-odd counting clash")
    panel_box(fig, (0.031, 0.40, 0.938, 0.45))
    panel_box(fig, (0.031, 0.13, 0.938, 0.22))
    fig.text(0.045, 0.815, "Suppose √p = a/b — then a² = p·b². Count the p's:",
             fontsize=17, fontweight="bold", color=TEXT, va="top")

    ax = fig.add_axes([0.045, 0.44, 0.91, 0.33])
    ax.axis("off")
    ax.set_zorder(3)
    ax.patch.set_alpha(0)
    ax.set_xlim(0, 20)
    ax.set_ylim(0, 10)

    def tiles(x0, count, colour, pair_gap=0.22):
        """Draw `count` p-tiles in pairs; return tile centre x positions."""
        centres = []
        x = x0
        for i in range(count):
            if i and i % 2 == 0:
                x += pair_gap
            ax.add_patch(FancyBboxPatch((x, 4.1), 0.95, 1.8,
                                        boxstyle="round,pad=0.02,rounding_size=0.12",
                                        facecolor=colour, edgecolor="#0d1226",
                                        linewidth=1.0, zorder=2))
            ax.text(x + 0.475, 5.0, "p", ha="center", va="center",
                    fontsize=17, fontweight="bold", color="#0d1226", zorder=3)
            centres.append(x + 0.475)
            x += 1.07
        return centres

    ax.text(4.6, 8.6, "in a²", ha="center", va="center", fontsize=17,
            fontweight="bold", color=CYAN)
    ax.text(4.6, 7.55, "p appears an even number of times", ha="center",
            va="center", fontsize=13.5, color=TEXT)
    left = tiles(1.9, 4, CYAN)
    ax.text(4.6, 3.15, "pairs only — even: 2k", ha="center", va="center",
            fontsize=13.5, color=MUTED)
    ax.text(15.4, 8.6, "in p·b²", ha="center", va="center", fontsize=17,
            fontweight="bold", color=AMBER)
    ax.text(15.4, 7.55, "p appears an odd number of times", ha="center",
            va="center", fontsize=13.5, color=TEXT)
    right = tiles(12.55, 5, AMBER)
    ax.text(15.4, 3.15, "one extra p — odd: 2k+1", ha="center", va="center",
            fontsize=13.5, color=MUTED)
    # clash marker between the bars (ellipse sized to render as a circle:
    # x-unit ~87px, y-unit ~36px on this axes)
    ax.add_patch(Ellipse((10.0, 5.0), 1.3, 3.1, facecolor="#3a1620",
                         edgecolor=RED, linewidth=2.0, zorder=3))
    ax.text(10.0, 5.0, "≠", ha="center", va="center", fontsize=26,
            fontweight="bold", color=RED, zorder=4)
    ax.text(10.0, 2.0, "even ≠ odd — impossible", ha="center", va="center",
            fontsize=16.5, fontweight="bold", color=RED)
    ax.text(10.0, 9.55, "schematic counts", ha="center", va="center",
            fontsize=12, color=MUTED)
    assert len(left) % 2 == 0 and len(right) % 2 == 1
    record_transform(slug, ax, fig, {
        "left_tiles": [[c, 5.0] for c in left],
        "right_tiles": [[c, 5.0] for c in right],
    })

    axb = fig.add_axes([0.065, 0.185, 0.88, 0.10])
    axb.set_xlim(0.9, 4.0)
    axb.set_ylim(-1.2, 1.3)
    axb.set_yticks([])
    axb.set_xticks([1, 2, 3, 4])
    style_ax(axb, grid=False)
    axb.axhline(0, color=PANEL_EDGE, linewidth=1.4, zorder=1)
    rpts = {}
    for p in primes:
        r = roots[p]
        axb.plot([r], [0], marker="o", markersize=13, markerfacecolor=AMBER,
                 markeredgecolor=TEXT, markeredgewidth=1.2, zorder=4)
        axb.text(r, 0.55, f"√{p}", ha="center", va="bottom", fontsize=14.5,
                 color=AMBER, fontweight="bold")
        rpts[f"sqrt{p}"] = [r, 0]
    axb.text(3.95, -0.9, "no fraction squares to any of them "
                         "(denominators to 2,000 checked)",
             ha="right", va="center", fontsize=13.5, color=TEXT)
    record_transform(slug, axb, fig, rpts)

    footer(fig, "Author unknown — generalises the classical √2 proof",
           left_note="2,000-denominator claim recomputed exactly for all six primes")
    return save(fig, slug)


def main():
    paths = [build_bezout(), build_rational_root(), build_well_ordering(),
             build_archimedean(), build_sqrtp()]
    with open(os.path.join(OUT, "verify-data-p3.json"), "w") as fh:
        json.dump(VERIFY, fh, indent=1)
    for p in paths:
        print("built", p, os.path.getsize(p), "bytes")


if __name__ == "__main__":
    main()
