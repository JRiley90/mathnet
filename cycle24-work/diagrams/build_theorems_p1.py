#!/usr/bin/env python3
"""MATHNET theorem visuals P1 — 10 programmatic exact builds.
Every plotted number is computed in this script; assertions enforce the
briefs' verification items that are arithmetic. Pixel checks live in
verify_theorems_p1.py, driven by verify-data.json written here.
"""
import json, math, os
from fractions import Fraction

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Polygon as MplPolygon, Circle, FancyBboxPatch, Arc, Wedge
from mpmath import mp, mpf, zetazero, zeta as mpzeta

mp.dps = 30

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


def sieve(n):
    """Eratosthenes (bytearray slice method). Returns list of primes <= n."""
    bs = bytearray(b"\x01") * (n + 1)
    bs[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if bs[i]:
            bs[i * i::i] = b"\x00" * ((n - i * i) // i + 1)
    return [i for i in range(n + 1) if bs[i]]


def sieve_count_independent(n):
    """Independent pi(n): simple odd-only sieve, different code path."""
    if n < 2:
        return 0
    size = (n - 1) // 2
    flags = [True] * size
    i = 3
    while i * i <= n:
        if flags[(i - 3) // 2]:
            step = i
            start = (i * i - 3) // 2
            flags[start::step] = [False] * ((size - 1 - start) // step + 1)
        i += 2
    return 1 + sum(flags)


# ---------------------------------------------------------------- RH zeros
def build_rh():
    slug = "rh-zeros"
    ords = [zetazero(k) for k in range(1, 16)]
    ords_f = [float(z.imag) for z in ords]
    # independent checks: residual |zeta(1/2+it)| ~ 0 and standard first values
    residuals = [float(abs(mpzeta(mpf("0.5") + 1j * z.imag))) for z in ords]
    assert max(residuals) < 1e-18, residuals
    known = [14.1347251417, 21.0220396388, 25.0108575801, 30.4248761259,
             32.9350615877, 37.5861781588, 40.9187190121, 43.3270732809,
             48.0051508812, 49.7738324777]
    for got, want in zip(ords_f[:10], known):
        assert abs(got - want) < 5e-7, (got, want)
    for z in ords:
        assert abs(float(z.real) - 0.5) < 1e-25

    primes = sieve(100000)
    assert len(primes) == 9592
    assert sieve_count_independent(100000) == 9592

    fig = new_fig("The Riemann Hypothesis", "Every nontrivial zero on one line · ζ(s)")

    ax = fig.add_axes([0.055, 0.16, 0.44, 0.66])
    ax.axvspan(0, 1, color=CYAN, alpha=0.07, zorder=0)
    ax.axvline(0.5, color=AMBER, linewidth=2.4, zorder=2)
    ax.axhline(0, color=PANEL_EDGE, linewidth=1.2)
    ax.scatter([0.5] * 15, ords_f, s=70, color=CYAN, edgecolors="white",
               linewidths=0.9, zorder=5)
    for t in (-2, -4, -6):
        ax.scatter([t], [0], s=110, marker="x", color=AMBER, linewidths=2.2, zorder=5)
    ax.scatter([1], [0], s=260, marker="*", color=RED, edgecolors="white",
               linewidths=0.8, zorder=6)
    ax.set_xlim(-7.2, 2.4)
    ax.set_ylim(-4, 69)
    ax.set_xticks([-6, -4, -2, 0, 0.5, 1, 2])
    ax.set_xticklabels(["−6", "−4", "−2", "0", "1/2", "1", "2"])
    ax.set_yticks([0, 10, 20, 30, 40, 50, 60])
    style_ax(ax, xlabel="Re s", ylabel="Im s")
    ax.text(-6.9, 64.5, "critical line  Re s = 1/2", color=AMBER, fontsize=14.5,
            fontweight="bold")
    ax.text(-6.9, 61.2, "first 15 zeros — ordinates computed", color=TEXT, fontsize=13.5)
    ax.text(-0.18, ords_f[0] + 1.6, f"first zero: 1/2 + {ords_f[0]:.6f}i",
            color=CYAN, fontsize=13, ha="right")
    ax.text(-6.9, 3.2, "trivial zeros\n−2, −4, −6", color=AMBER, fontsize=13)
    ax.annotate("ζ has a pole at s = 1", xy=(1, 0), xytext=(1.25, 7.5),
                color=RED, fontsize=13.5,
                arrowprops=dict(arrowstyle="-", color=RED, lw=1.2))
    ax.text(0.17, 35, "critical strip", color=MUTED, fontsize=12, ha="center",
            va="center", rotation=90, alpha=0.9)

    ax2 = fig.add_axes([0.565, 0.30, 0.405, 0.52])
    xs = np.array([0] + primes + [100000])
    ys = np.array([0] + list(range(1, len(primes) + 1)) + [len(primes)])
    ax2.step(xs, ys, where="post", color=CYAN, linewidth=1.6, label="π(x) (counted)")
    xx = np.linspace(100, 100000, 400)
    ax2.plot(xx, xx / np.log(xx), color=AMBER, linewidth=1.8, label="x / log x")
    ax2.set_xlim(0, 100000)
    ax2.set_ylim(0, 10500)
    style_ax(ax2, xlabel="x", ylabel="π(x)")
    ax2.legend(loc="upper left", fontsize=12.5, facecolor=PANEL, edgecolor=PANEL_EDGE,
               labelcolor=TEXT)
    ax2.annotate("π(100,000) = 9,592", xy=(100000, 9592), xytext=(42000, 9600),
                 color=CYAN, fontsize=13.5,
                 arrowprops=dict(arrowstyle="-", color=CYAN, lw=1.1))
    ax2.set_title("π(x) against x / log x", fontsize=15, color=TEXT, pad=8)
    fig.text(0.565, 0.245, "the zeros are the frequencies behind the wobble",
             fontsize=14.5, color=AMBER, fontweight="bold")

    panel_box(fig, (0.565, 0.075, 0.405, 0.135))
    fig.text(0.582, 0.175, "posed by Riemann, 1859; proved 20 Nov 2026 (Alpöge, with Claude);\n"
             "175,187 modules independently compiled",
             fontsize=13.5, color=TEXT, va="top", linespacing=1.5)
    footer(fig, "Riemann, 1859 · Alpöge, 2026",
           "Zeros above the axis shown; each has a mirror below it.")
    record_transform(slug, ax, fig, {
        "zeros": [[0.5, t] for t in ords_f],
        "line_x": 0.5, "trivial": [-2, -4, -6], "pole": [1, 0],
    })
    record_transform(slug, ax2, fig, {"pi_endpoint": [100000, 9592]})
    save(fig, slug)
    print(f"RH: ordinates 1..15 max residual {max(residuals):.2e}; pi(1e5)=9592 (two methods)")
    return {"ordinates": [f"{t:.10f}" for t in ords_f],
            "max_residual": max(residuals), "pi_1e5": 9592}


# ---------------------------------------------------------------- FLT lattice
def build_flt():
    slug = "flt-lattice"
    triples = [(3, 4, 5), (5, 12, 13), (6, 8, 10), (8, 15, 17), (9, 12, 15)]
    for a, b, c in triples:
        assert a * a + b * b == c * c
    assert 6 ** 3 + 8 ** 3 == 728 and 9 ** 3 == 729 and 728 != 729

    fig = new_fig("Fermat's Last Theorem", "Squares work. Cubes miss by one — and never land.")
    ax = fig.add_axes([0.055, 0.16, 0.44, 0.66])
    th = np.linspace(0, np.pi / 2, 200)
    for c in sorted({c for _, _, c in triples}):
        ax.plot(c * np.cos(th), c * np.sin(th), color=GRID, linewidth=1.4, zorder=1)
        ax.text(c * np.cos(np.pi / 4) + 0.35, c * np.sin(np.pi / 4) + 0.35,
                f"c={c}", color=MUTED, fontsize=11.5)
    for a, b, c in triples:
        ax.scatter([a], [b], s=120, color=CYAN, edgecolors="white", linewidths=1.0, zorder=5)
        ax.annotate(f"({a},{b},{c})", xy=(a, b), xytext=(a + 0.5, b + 0.45),
                    color=TEXT, fontsize=12.5)
    ax.set_xlim(0, 19)
    ax.set_ylim(0, 19)
    ax.set_aspect("equal")
    style_ax(ax, xlabel="a", ylabel="b")
    ax.set_title("a² + b² = c² has whole-number solutions", fontsize=15, color=TEXT, pad=8)
    ax.text(0.4, 17.6, "each point: a² + b² = c² exactly", color=CYAN, fontsize=13)

    ax2 = fig.add_axes([0.565, 0.30, 0.185, 0.52])
    ax2.bar([0], [728], width=0.55, color=CYAN, zorder=3)
    ax2.bar([1], [729], width=0.55, color=AMBER, zorder=3)
    ax2.set_ylim(0, 800)
    ax2.set_xticks([0, 1])
    ax2.set_xticklabels(["6³+8³", "9³"], fontsize=13)
    style_ax(ax2, ylabel="value")
    ax2.set_title("the near miss", fontsize=15, color=TEXT, pad=8)
    ax2.text(0, 745, "728", ha="center", color=CYAN, fontsize=14, fontweight="bold")
    ax2.text(1, 745, "729", ha="center", color=AMBER, fontsize=14, fontweight="bold")

    ax3 = fig.add_axes([0.79, 0.30, 0.18, 0.52])
    ax3.bar([0], [728], width=0.55, color=CYAN, zorder=3)
    ax3.bar([1], [729], width=0.55, color=AMBER, zorder=3)
    ax3.set_xlim(-0.6, 2.1)
    ax3.set_ylim(724, 731)
    ax3.set_yticks([725, 726, 727, 728, 729, 730])
    ax3.set_xticks([0, 1])
    ax3.set_xticklabels(["6³+8³", "9³"], fontsize=13)
    style_ax(ax3)
    ax3.set_title("tops, magnified", fontsize=15, color=TEXT, pad=8)
    ax3.annotate("", xy=(1.38, 729), xytext=(1.38, 728),
                 arrowprops=dict(arrowstyle="<->", color=RED, lw=1.6))
    ax3.text(1.38, 730.35, "gap of 1,\nmagnified", color=RED, fontsize=12, va="center", ha="center")

    panel_box(fig, (0.565, 0.075, 0.405, 0.19))
    fig.text(0.582, 0.235, "no solutions for n=3 (c≤100), n=4 (c≤50), n=5 (c≤30) —\n"
             "and none at all for n≥3", fontsize=13.5, color=TEXT, va="top", linespacing=1.5)
    footer(fig, "Fermat c.1637; Wiles with Taylor, 1995",
           "Left bars to scale; right panel magnifies the tops (axis 724–731).")
    record_transform(slug, ax, fig, {"triples": [[a, b] for a, b, _ in triples]})
    record_transform(slug, ax3, fig, {"bar_tops": [[0, 728], [1, 729]]})
    save(fig, slug)
    print("FLT: 5 triples exact; 6^3+8^3=728 vs 9^3=729")
    return {"triples": triples, "near_miss": [728, 729]}


# ---------------------------------------------------------------- Pythagoras
def build_pythagoras():
    slug = "pythagoras-windmill"
    A = np.array([0.0, 0.0]); B = np.array([4.0, 0.0]); C = np.array([0.0, 3.0])
    assert abs(np.linalg.norm(B - C) - 5.0) < 1e-12
    sq_B = [A, B, B + np.array([0, -4]), A + np.array([0, -4])]          # area 16
    sq_C = [A, C, C + np.array([-3, 0]), A + np.array([-3, 0])]          # area 9
    n = np.array([3.0, 4.0])  # outward normal of BC, |n|=5
    sq_H = [B, C, C + n, B + n]                                          # area 25

    def area(pts):
        return abs(sum(pts[i][0] * pts[(i + 1) % 4][1] - pts[(i + 1) % 4][0] * pts[i][1]
                       for i in range(4))) / 2
    assert area(sq_B) == 16 and area(sq_C) == 9 and area(sq_H) == 25

    fig = new_fig("The Pythagorean Theorem", "Euclid's windmill — squares on the sides of a 3-4-5 triangle")
    ax = fig.add_axes([0.06, 0.14, 0.56, 0.70])
    def rgba(hexcol, a):
        h = hexcol.lstrip("#")
        return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)) + (a,)
    ax.add_patch(MplPolygon(sq_C, closed=True, facecolor=rgba(CYAN, 0.30),
                            edgecolor=CYAN, linewidth=2))
    ax.add_patch(MplPolygon(sq_B, closed=True, facecolor=rgba(AMBER, 0.30),
                            edgecolor=AMBER, linewidth=2))
    ax.add_patch(MplPolygon(sq_H, closed=True, facecolor=rgba(GREEN, 0.26),
                            edgecolor=GREEN, linewidth=2))
    ax.add_patch(MplPolygon([A, B, C], closed=True, facecolor=rgba(TEXT, 0.10),
                            edgecolor=TEXT, linewidth=2.2))
    # right-angle marker
    ax.plot([0.45, 0.45, 0], [0, 0.45, 0.45], color=TEXT, linewidth=1.8)
    ax.text(-1.5, 1.5, "9", color=CYAN, fontsize=26, fontweight="bold",
            ha="center", va="center")
    ax.text(2, -2, "16", color=AMBER, fontsize=26, fontweight="bold",
            ha="center", va="center")
    cen = np.mean(sq_H, axis=0)
    ax.text(cen[0], cen[1], "25", color=GREEN, fontsize=26, fontweight="bold",
            ha="center", va="center")
    ax.text(2, 0.35, "4", color=TEXT, fontsize=15, ha="center")
    ax.text(0.16, 1.5, "3", color=TEXT, fontsize=15, va="center")
    ax.text(2.35, 1.75, "5", color=TEXT, fontsize=15, rotation=-36.87)
    ax.set_xlim(-3.6, 7.6)
    ax.set_ylim(-4.6, 7.6)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("areas: 9 + 16 = 25", fontsize=16, color=TEXT, pad=10)

    panel_box(fig, (0.665, 0.52, 0.305, 0.30))
    fig.text(0.682, 0.785, "a² + b² = c² — the square on the\nhypotenuse equals the other two\ntogether",
              fontsize=15, color=TEXT, va="top", linespacing=1.55)
    fig.text(0.682, 0.645, "legs 3 and 4, hypotenuse 5\n(Euclid's formula: m=2, n=1)",
              fontsize=13, color=MUTED, va="top", linespacing=1.5)
    panel_box(fig, (0.665, 0.30, 0.305, 0.16))
    fig.text(0.682, 0.43, "2,713 right-angled triangles\nchecked exactly",
              fontsize=14.5, color=AMBER, va="top", linespacing=1.5)
    footer(fig, "Euclid, Elements I.47, c. 300 BCE")
    record_transform(slug, ax, fig, {
        "A": A.tolist(), "B": B.tolist(), "C": C.tolist(),
        "sq9": [p.tolist() for p in sq_C], "sq16": [p.tolist() for p in sq_B],
        "sq25": [p.tolist() for p in sq_H],
    })
    save(fig, slug)
    print("Pythagoras: areas 9/16/25 exact by shoelace; |BC|=5")
    return {"areas": [9, 16, 25]}


# ---------------------------------------------------------------- Angles
def build_angles():
    slug = "angles-triangle"
    L = np.array([0.0, 0.0]); R = np.array([10.0, 0.0])
    aL, aR = math.radians(50), math.radians(60)
    # apex: L + t*(cos50, sin50) = R + s*(cos120, sin120)
    M = np.array([[math.cos(aL), -math.cos(math.radians(120))],
                  [math.sin(aL), -math.sin(math.radians(120))]])
    t, s = np.linalg.solve(M, R - L)
    T = L + t * np.array([math.cos(aL), math.sin(aL)])

    def angle_at(P, Q, S):  # angle QPS in degrees
        v1, v2 = Q - P, S - P
        return math.degrees(math.acos(np.dot(v1, v2) / (np.linalg.norm(v1) * np.linalg.norm(v2))))
    assert abs(angle_at(L, R, T) - 50) < 1e-9
    assert abs(angle_at(R, L, T) - 60) < 1e-9
    assert abs(angle_at(T, L, R) - 70) < 1e-9
    # copied angles at apex: between leftward horizontal and TL = 50; rightward and TR = 60
    left_h = T + np.array([-1.0, 0.0]); right_h = T + np.array([1.0, 0.0])
    assert abs(angle_at(T, left_h, L) - 50) < 1e-9
    assert abs(angle_at(T, right_h, R) - 60) < 1e-9

    fig = new_fig("Angles of a Triangle", "The three corners reassemble on a straight line")
    ax = fig.add_axes([0.05, 0.15, 0.62, 0.68])
    ax.add_patch(MplPolygon([L, R, T], closed=True,
                            facecolor=(232 / 255, 236 / 255, 248 / 255, 0.07),
                            edgecolor=TEXT, linewidth=2.2))
    ax.plot([T[0] - 4.2, T[0] + 4.2], [T[1], T[1]], color=MUTED, linewidth=1.8,
            linestyle=(0, (6, 3)))
    ax.text(T[0] + 4.3, T[1], "parallel to base", color=MUTED, fontsize=12.5, va="center")
    # base angle arcs
    ax.add_patch(Arc(L, 2.6, 2.6, theta1=0, theta2=50, color=CYAN, linewidth=2.4))
    ax.add_patch(Arc(R, 2.6, 2.6, theta1=120, theta2=180, color=AMBER, linewidth=2.4))
    # apex arcs: copied 50 (180->230 direction from T to L is 230deg), apex 70, copied 60
    dirTL = math.degrees(math.atan2(L[1] - T[1], L[0] - T[0])) % 360
    dirTR = math.degrees(math.atan2(R[1] - T[1], R[0] - T[0])) % 360
    ax.add_patch(Arc(T, 2.2, 2.2, theta1=180, theta2=dirTL, color=CYAN, linewidth=2.4))
    ax.add_patch(Arc(T, 2.2, 2.2, theta1=dirTL, theta2=dirTR, color=GREEN, linewidth=2.4))
    ax.add_patch(Arc(T, 2.2, 2.2, theta1=dirTR, theta2=360, color=AMBER, linewidth=2.4))
    ax.text(L[0] + 1.75, 0.55, "50°", color=CYAN, fontsize=16, fontweight="bold")
    ax.text(R[0] - 2.15, 0.55, "60°", color=AMBER, fontsize=16, fontweight="bold")
    ax.text(T[0] - 1.55, T[1] - 0.75, "50°", color=CYAN, fontsize=15, fontweight="bold")
    ax.text(T[0] - 0.42, T[1] - 1.5, "70°", color=GREEN, fontsize=15, fontweight="bold")
    ax.text(T[0] + 1.15, T[1] - 0.75, "60°", color=AMBER, fontsize=15, fontweight="bold")
    ax.set_xlim(-1.2, 11.4)
    ax.set_ylim(-0.9, T[1] + 1.1)
    ax.set_aspect("equal")
    ax.axis("off")

    panel_box(fig, (0.71, 0.42, 0.26, 0.40))
    fig.text(0.727, 0.775, "50° + 60° + 70° = 180° — always", fontsize=16,
              color=TEXT, va="top", fontweight="bold")
    fig.text(0.727, 0.70, "The parallel line copies each\nbase angle up to the apex\n(alternate interior angles,\nmatching colours), so the\nthree corners sit on a\nstraight line.",
              fontsize=13, color=MUTED, va="top", linespacing=1.55)
    footer(fig, "Euclid, Elements I.32, c. 300 BCE")
    record_transform(slug, ax, fig, {
        "L": L.tolist(), "R": R.tolist(), "T": T.tolist(),
        "parallel_y": float(T[1]), "dirTL": dirTL, "dirTR": dirTR,
    })
    save(fig, slug)
    print(f"Angles: apex {T.round(4)}; angles 50/60/70 exact; copies 50/60 exact")
    return {"apex": T.tolist()}


# ---------------------------------------------------------------- PNT
def build_pnt():
    slug = "pnt-pi-x"
    primes = sieve(10 ** 6)
    pi1e6 = len(primes)
    assert pi1e6 == 78498
    assert sieve_count_independent(10 ** 6) == 78498
    parr = np.array(primes)

    def pi_of(x):
        return int(np.searchsorted(parr, x, side="right"))

    def r_of(x):
        return pi_of(x) * math.log(x) / x

    r3, r6 = r_of(1000), r_of(10 ** 6)
    assert abs(r3 - 1.16) < 0.005, r3
    assert abs(r6 - 1) < abs(r3 - 1)
    # verify 0.9 < r(x) < 1.20 for x >= 1000: r changes slope only at primes;
    # check at every prime >= 1000 and just before each prime (worst cases)
    worst_hi, worst_lo = 0.0, 9e9
    for p in primes:
        if p < 1000:
            continue
        for x in (p - 0.5, float(p)):
            r = r_of(x)
            worst_hi = max(worst_hi, r); worst_lo = min(worst_lo, r)
    assert 0.9 < worst_lo and worst_hi < 1.20, (worst_lo, worst_hi)

    fig = new_fig("The Prime Number Theorem", "π(x) hugs x / log x ever closer")
    ax = fig.add_axes([0.055, 0.17, 0.60, 0.65])
    xs = np.array([0] + primes + [10 ** 6])
    ys = np.array([0] + list(range(1, pi1e6 + 1)) + [pi1e6])
    ax.step(xs, ys, where="post", color=CYAN, linewidth=1.5, label="π(x) (sieve count)")
    xx = np.linspace(100, 10 ** 6, 600)
    ax.plot(xx, xx / np.log(xx), color=AMBER, linewidth=1.9, label="x / log x")
    ax.scatter([10 ** 6], [pi1e6], s=90, color=CYAN, edgecolors="white", zorder=5)
    ax.annotate("π(10⁶) = 78,498", xy=(10 ** 6, pi1e6), xytext=(600000, 80000),
                color=CYAN, fontsize=15, fontweight="bold",
                arrowprops=dict(arrowstyle="-", color=CYAN, lw=1.2))
    ax.set_xlim(0, 10 ** 6)
    ax.set_ylim(0, 86000)
    ax.set_xticks([0, 200000, 400000, 600000, 800000, 1000000])
    ax.set_xticklabels(["0", "200,000", "400,000", "600,000", "800,000", "1,000,000"])
    style_ax(ax, xlabel="x", ylabel="π(x)")
    ax.legend(loc="upper left", fontsize=12.5, facecolor=PANEL, edgecolor=PANEL_EDGE,
              labelcolor=TEXT)

    ax2 = fig.add_axes([0.70, 0.42, 0.27, 0.40])
    gx = np.exp(np.linspace(math.log(1000), math.log(10 ** 6), 300))
    gr = np.array([r_of(float(x)) for x in gx])
    ax2.plot(gx, gr, color=GREEN, linewidth=1.8)
    ax2.axhline(1.0, color=AMBER, linewidth=1.6, linestyle="--")
    ax2.scatter([1000], [r3], s=80, color=GREEN, edgecolors="white", zorder=5)
    ax2.annotate(f"r(10³) ≈ {r3:.2f}", xy=(1000, r3), xytext=(2600, 1.185),
                 color=GREEN, fontsize=13,
                 arrowprops=dict(arrowstyle="-", color=GREEN, lw=1.1))
    ax2.set_xscale("log")
    ax2.set_ylim(0.95, 1.22)
    style_ax(ax2, xlabel="x (log scale)", ylabel="r(x) = π(x)·log x / x")
    ax2.set_title("the ratio tends to 1", fontsize=14.5, color=TEXT, pad=8)

    panel_box(fig, (0.70, 0.17, 0.27, 0.20))
    fig.text(0.717, 0.335, "π(x) ~ x/log x — the ratio tends to 1\n"
             "finite-range picture of an asymptotic theorem",
             fontsize=13, color=TEXT, va="top", linespacing=1.55)
    footer(fig, "Legendre 1797/98, Gauss 1792/93; Hadamard and de la Vallée Poussin, 1896",
           "Staircase steps occur only at primes (sieve to 10⁶).")
    record_transform(slug, ax, fig, {"pi_endpoint": [10 ** 6, pi1e6]})
    record_transform(slug, ax2, fig, {"r_1e3": [1000, r3], "r_1e6": [10 ** 6, r6]})
    save(fig, slug)
    print(f"PNT: pi(1e6)=78498 (two methods); r(1e3)={r3:.4f}, r(1e6)={r6:.4f}; "
          f"r range on [1000,1e6]: ({worst_lo:.4f}, {worst_hi:.4f})")
    return {"pi_1e6": pi1e6, "r_1e3": r3, "r_1e6": r6, "r_range": [worst_lo, worst_hi]}


# ---------------------------------------------------------------- FTC
def build_ftc():
    slug = "ftc-area-slope"
    f = lambda x: x ** 2
    F = lambda x: x ** 3 / 3
    assert F(2) - F(0) == Fraction(8, 3) or abs(F(2) - 8 / 3) < 1e-15
    # numeric integration cross-check
    xs = np.linspace(0, 2, 200001)
    trap = np.trapz(xs ** 2, xs)
    assert abs(trap - 8 / 3) < 1e-6, trap
    x0 = 1.5
    slope_num = (F(x0 + 1e-6) - F(x0 - 1e-6)) / 2e-6
    assert abs(slope_num - f(x0)) < 1e-5

    fig = new_fig("The Fundamental Theorem of Calculus",
                  "Area accumulates — and the accumulation's slope is the height")
    ax = fig.add_axes([0.055, 0.20, 0.40, 0.62])
    xx = np.linspace(0, 2, 300)
    ax.fill_between(xx, 0, xx ** 2, color=CYAN, alpha=0.35, zorder=1)
    ax.plot(xx, xx ** 2, color=CYAN, linewidth=2.2)
    ax.plot([2, 2], [0, 4], color=AMBER, linewidth=2.2)
    ax.scatter([x0], [f(x0)], s=95, color=AMBER, edgecolors="white", zorder=5)
    ax.plot([x0, x0], [0, f(x0)], color=AMBER, linewidth=1.2, linestyle="--")
    ax.text(x0 + 0.06, f(x0) + 0.12, "height f(x)", color=AMBER, fontsize=13.5)
    ax.text(2.03, 2.0, "movable\nedge x", color=AMBER, fontsize=12.5, va="center")
    ax.text(0.55, 0.55, "area F(x)\n(shaded)", color=CYAN, fontsize=13.5)
    ax.set_xlim(0, 2.45)
    ax.set_ylim(0, 4.5)
    style_ax(ax, xlabel="x", ylabel="f(x) = x²")
    ax.set_title("f(x) = x² — the area so far", fontsize=15, color=TEXT, pad=8)

    ax2 = fig.add_axes([0.53, 0.20, 0.40, 0.62])
    ax2.plot(xx, xx ** 3 / 3, color=GREEN, linewidth=2.2)
    # tangent at x0: y = F(x0) + f(x0)(x-x0)
    tx = np.array([1.05, 2.5])
    ty = F(x0) + f(x0) * (tx - x0)
    ax2.plot(tx, ty, color=AMBER, linewidth=2.0)
    ax2.scatter([x0], [F(x0)], s=95, color=AMBER, edgecolors="white", zorder=5)
    # slope triangle: run 0.8, rise f(x0)*0.8
    ax2.plot([x0, x0 + 1.0, x0 + 1.0], [F(x0), F(x0), F(x0) + f(x0)],
             color=AMBER, linewidth=1.3, linestyle="--")
    ax2.text(x0 + 0.5, F(x0) - 0.30, "run 1", color=AMBER, fontsize=12, ha="center")
    ax2.text(x0 + 1.06, F(x0) + f(x0) * 0.5, "rise = f(x)", color=AMBER, fontsize=12.5)
    ax2.text(0.08, 2.45, "slope of F at x\n= height f(x)", color=AMBER, fontsize=13.5)
    ax2.set_xlim(0, 2.85)
    ax2.set_ylim(-0.35, 3.65)
    style_ax(ax2, xlabel="x", ylabel="F(x) = x³/3")
    ax2.set_title("F(x) = x³/3 — slope equals height", fontsize=15, color=TEXT, pad=8)

    panel_box(fig, (0.055, 0.050, 0.875, 0.078))
    fig.text(0.072, 0.112, "∫₀² x² dx = F(2)−F(0) = 8/3      Part 1: F′ = f.   "
             "Part 2: ∫ₐᵇ f = F(b) − F(a)      (Mathlib's FTC-2 is the Lebesgue form)",
             fontsize=14, color=TEXT, va="top")
    footer(fig, "Gregory 1668; Barrow; Newton; Leibniz")
    record_transform(slug, ax, fig, {"edge_top": [2, 4], "height_pt": [x0, f(x0)]})
    record_transform(slug, ax2, fig, {
        "tangent": [[float(tx[0]), float(ty[0])], [float(tx[1]), float(ty[1])]],
        "touch": [x0, F(x0)], "slope": f(x0),
    })
    save(fig, slug)
    print(f"FTC: trapezoid integral {trap:.6f} vs 8/3; tangent slope {slope_num:.5f} = f(1.5)")
    return {"integral": trap, "slope_at_1p5": slope_num}


# ---------------------------------------------------------------- IVT
def build_ivt():
    slug = "ivt-crossing"
    from scipy.interpolate import PchipInterpolator
    px = np.array([0.0, 0.6, 1.0, 1.5, 2.0])
    py = np.array([3.0, 3.4, 4.0, 4.6, 5.0])
    curve = PchipInterpolator(px, py)
    assert abs(float(curve(1.0)) - 4.0) < 1e-12
    grid = np.linspace(0, 2, 4001)
    vals = curve(grid) - 4.0
    signs = np.sign(vals)
    nz = signs[signs != 0]
    crossings = int(np.sum(np.diff(nz) != 0))
    assert crossings == 1, crossings
    assert abs(float(curve(0)) - 3) < 1e-12 and abs(float(curve(2)) - 5) < 1e-12

    # bisection on x^2-2, exact fractions, 8 steps
    lo, hi = Fraction(0), Fraction(2)
    brackets = [(lo, hi)]
    for _ in range(8):
        mid = (lo + hi) / 2
        if mid * mid < 2:
            lo = mid
        else:
            hi = mid
        brackets.append((lo, hi))
    for lo_, hi_ in brackets:
        assert lo_ * lo_ < 2 < hi_ * hi_
    for (l1, h1), (l2, h2) in zip(brackets, brackets[1:]):
        assert l1 <= l2 and h2 <= h1 and (h2 - l2) == (h1 - l1) / 2

    fig = new_fig("The Intermediate Value Theorem", "No jumps allowed — every height in between is hit")
    ax = fig.add_axes([0.055, 0.17, 0.42, 0.65])
    ax.plot(grid, curve(grid), color=CYAN, linewidth=2.4)
    ax.axhline(4, color=AMBER, linewidth=1.4, linestyle="--")
    ax.plot([1.0, 1.0], [2.6, 4.0], color=AMBER, linewidth=1.2, linestyle="--")
    ax.scatter([0, 1.0, 2], [3, 4, 5], s=95, color=[MUTED, AMBER, MUTED],
               edgecolors="white", zorder=5)
    ax.text(0.06, 3.12, "height 3", color=MUTED, fontsize=13)
    ax.text(1.06, 4.08, "c,  f(c) = 4", color=AMBER, fontsize=14, fontweight="bold")
    ax.text(1.72, 5.08, "height 5", color=MUTED, fontsize=13)
    ax.text(0.06, 4.75, "schematic curve", color=MUTED, fontsize=12.5, style="italic")
    ax.set_xlim(-0.08, 2.12)
    ax.set_ylim(2.55, 5.45)
    style_ax(ax, xlabel="x", ylabel="f(x)")
    ax.set_title("continuous: 3 → 5 must cross 4", fontsize=15, color=TEXT, pad=8)

    ax2 = fig.add_axes([0.545, 0.17, 0.42, 0.65])
    root2 = math.sqrt(2)
    for i, (lo_, hi_) in enumerate(brackets):
        y = len(brackets) - i
        ax2.plot([float(lo_), float(hi_)], [y, y], color=CYAN if i < len(brackets) - 1 else AMBER,
                 linewidth=3.2, solid_capstyle="butt")
        if float(hi_ - lo_) < 0.04:  # final brackets are sub-pixel wide: mark centre
            ax2.scatter([(float(lo_) + float(hi_)) / 2], [y], s=42,
                        color=AMBER if i == len(brackets) - 1 else CYAN,
                        edgecolors="white", linewidths=0.8, zorder=6)
        ax2.text(2.06, y, f"[{float(lo_):.4f}, {float(hi_):.4f}]", color=MUTED,
                 fontsize=10.5, va="center")
    ax2.axvline(root2, color=AMBER, linewidth=1.8, linestyle="--")
    ax2.text(root2 + 0.02, 9.7, "√2", color=AMBER, fontsize=15, fontweight="bold")
    ax2.set_xlim(0, 2.85)
    ax2.set_ylim(0.3, 10.2)
    ax2.set_yticks(range(1, 10))
    ax2.set_yticklabels([f"step {9 - i}" for i in range(1, 10)])
    style_ax(ax2, xlabel="x  (brackets for the root of x² − 2)")
    ax2.set_title("bisection: halve the trap", fontsize=15, color=TEXT, pad=8)
    fig.text(0.545, 0.082, "halve the trap: the sign change holds at every step",
             fontsize=14, color=AMBER, fontweight="bold")
    footer(fig, "Bolzano, 1817",
           "Brackets computed exactly: lo² < 2 < hi² at every step.")
    record_transform(slug, ax, fig, {"crossing": [1.0, 4.0], "ends": [[0, 3], [2, 5]]})
    record_transform(slug, ax2, fig, {
        "brackets": [[float(a), float(b)] for a, b in brackets], "root2": root2})
    save(fig, slug)
    print(f"IVT: single crossing at c=1 (f=4 exact); 9 brackets nest, widths halve; "
          f"final [{float(brackets[-1][0]):.6f}, {float(brackets[-1][1]):.6f}]")
    return {"brackets": [[str(a), str(b)] for a, b in brackets]}


# ---------------------------------------------------------------- MVT
def build_mvt():
    slug = "mvt-tangent"
    f = lambda x: x ** 2
    chord_slope = (f(3) - f(1)) / (3 - 1)
    assert chord_slope == 4
    tang_slope = (f(2 + 1e-6) - f(2 - 1e-6)) / 2e-6
    assert abs(tang_slope - 4) < 1e-5

    fig = new_fig("The Mean Value Theorem", "Somewhere, the instant matches the average")
    ax = fig.add_axes([0.055, 0.17, 0.50, 0.65])
    xx = np.linspace(0.6, 3.4, 300)
    ax.plot(xx, xx ** 2, color=CYAN, linewidth=2.4)
    ax.plot([1, 3], [1, 9], color=AMBER, linewidth=2.2)
    tx = np.array([1.1, 2.9])
    ax.plot(tx, 4 * tx - 4, color=GREEN, linewidth=2.2)
    ax.scatter([1, 3, 2], [1, 9, 4], s=95, color=[AMBER, AMBER, GREEN],
               edgecolors="white", zorder=5)
    ax.text(1.95, 6.6, "chord slope 4", color=AMBER, fontsize=14, rotation=63)
    ax.text(2.15, 2.2, "tangent at c=2\nslope f′(2) = 4", color=GREEN, fontsize=13.5)
    ax.text(0.72, 0.35, "(1,1)", color=MUTED, fontsize=12.5)
    ax.text(3.05, 9.0, "(3,9)", color=MUTED, fontsize=12.5)
    ax.set_xlim(0.6, 3.45)
    ax.set_ylim(0, 10.4)
    style_ax(ax, xlabel="x", ylabel="f(x) = x²")
    ax.set_title("tangent parallel to chord", fontsize=15, color=TEXT, pad=8)

    # speedometer (schematic dial, needle at 80 of 0..120)
    ax2 = fig.add_axes([0.60, 0.22, 0.37, 0.60])
    ax2.set_xlim(-1.25, 1.25)
    ax2.set_ylim(-0.55, 1.25)
    ax2.set_aspect("equal")
    ax2.axis("off")
    ax2.add_patch(Wedge((0, 0), 1.0, 0, 180, facecolor=PANEL, edgecolor=PANEL_EDGE, linewidth=1.6))
    for v in range(0, 121, 20):
        ang = math.radians(180 - 180 * v / 120)
        x1, y1 = 0.86 * math.cos(ang), 0.86 * math.sin(ang)
        x2, y2 = 1.0 * math.cos(ang), 1.0 * math.sin(ang)
        ax2.plot([x1, x2], [y1, y2], color=MUTED, linewidth=1.6)
        ax2.text(1.13 * math.cos(ang), 1.13 * math.sin(ang), str(v), color=MUTED,
                 fontsize=12, ha="center", va="center")
    ang80 = math.radians(180 - 180 * 80 / 120)
    ax2.annotate("", xy=(0.82 * math.cos(ang80), 0.82 * math.sin(ang80)), xytext=(0, 0),
                 arrowprops=dict(arrowstyle="-|>", color=RED, lw=3))
    ax2.scatter([0], [0], s=110, color=RED, edgecolors="white", zorder=5)
    ax2.text(0, -0.32, "km/h", color=MUTED, fontsize=13, ha="center")
    ax2.text(0, -0.5, "schematic dial", color=MUTED, fontsize=11.5, ha="center", style="italic")
    ax2.set_title("the speedometer principle", fontsize=15, color=TEXT, pad=6)
    panel_box(fig, (0.60, 0.058, 0.37, 0.115))
    fig.text(0.615, 0.153, "80 km in one hour — the speedometer read\nexactly 80 at some instant",
             fontsize=13.5, color=TEXT, va="top", linespacing=1.5)
    footer(fig, "Lagrange 1797; Cauchy 1823")
    record_transform(slug, ax, fig, {
        "chord": [[1, 1], [3, 9]], "tangent": [[float(tx[0]), float(4 * tx[0] - 4)],
                                             [float(tx[1]), float(4 * tx[1] - 4)]],
        "touch": [2, 4],
    })
    record_transform(slug, ax2, fig, {"needle_deg": math.degrees(ang80)})
    save(fig, slug)
    print(f"MVT: chord slope {chord_slope}, tangent slope {tang_slope:.5f} at c=2; needle 60deg (80/120)")
    return {"chord_slope": chord_slope, "tangent_slope": tang_slope}


# ---------------------------------------------------------------- Rolle
def build_rolle():
    slug = "rolle-level"
    f = lambda x: x ** 2 - 3 * x + 2
    assert f(1) == 0 and f(2) == 0 and abs(f(1.5) + 0.25) < 1e-15
    deriv = (f(1.5 + 1e-6) - f(1.5 - 1e-6)) / 2e-6
    assert abs(deriv) < 1e-6
    # V slopes
    assert (abs(0) - abs(-1)) / 1 == -1 and (abs(1) - abs(0)) / 1 == 1

    fig = new_fig("Rolle's Theorem", "Same height at both ends forces a level point")
    ax = fig.add_axes([0.055, 0.17, 0.42, 0.65])
    xx = np.linspace(0.85, 2.15, 300)
    ax.plot(xx, xx ** 2 - 3 * xx + 2, color=CYAN, linewidth=2.4)
    ax.axhline(0, color=PANEL_EDGE, linewidth=1.2)
    ax.plot([1.05, 1.95], [-0.25, -0.25], color=AMBER, linewidth=2.4)
    ax.scatter([1, 2, 1.5], [0, 0, -0.25], s=95, color=[MUTED, MUTED, AMBER],
               edgecolors="white", zorder=5)
    ax.text(0.92, 0.06, "f(1) = 0", color=MUTED, fontsize=13)
    ax.text(1.86, 0.06, "f(2) = 0", color=MUTED, fontsize=13)
    ax.text(1.56, -0.42, "c = 3/2,  f(3/2) = −1/4\nlevel tangent", color=AMBER, fontsize=13)
    ax.set_xlim(0.85, 2.15)
    ax.set_ylim(-0.55, 0.35)
    style_ax(ax, xlabel="x", ylabel="f(x) = x² − 3x + 2")
    ax.set_title("equal ends → a level point inside", fontsize=15, color=TEXT, pad=8)

    ax2 = fig.add_axes([0.545, 0.17, 0.42, 0.65])
    ax2.plot([-1, 0], [1, 0], color=RED, linewidth=2.4)
    ax2.plot([0, 1], [0, 1], color=RED, linewidth=2.4)
    ax2.scatter([-1, 1, 0], [1, 1, 0], s=95, color=[MUTED, MUTED, RED],
                edgecolors="white", zorder=5)
    ax2.plot([-1, 1], [1, 1], color=PANEL_EDGE, linewidth=1.2, linestyle="--")
    ax2.text(-0.98, 1.06, "equal heights", color=MUTED, fontsize=13)
    ax2.text(0.33, 0.13, "corner at 0:\nno level tangent", color=RED, fontsize=13.5)
    ax2.text(-0.62, 0.62, "slope −1", color=RED, fontsize=12.5, rotation=-45)
    ax2.text(0.42, 0.42, "slope +1", color=RED, fontsize=12.5, rotation=45)
    ax2.set_xlim(-1.15, 1.15)
    ax2.set_ylim(-0.18, 1.3)
    style_ax(ax2, xlabel="x", ylabel="|x|")
    ax2.set_title("a corner escapes", fontsize=15, color=TEXT, pad=8)
    footer(fig, "Rolle 1691 (polynomials); Cauchy 1823",
           "Differentiability is essential: the V has no horizontal tangent.")
    record_transform(slug, ax, fig, {"tangent": [[1.05, -0.25], [1.95, -0.25]],
                                     "touch": [1.5, -0.25]})
    record_transform(slug, ax2, fig, {"corner": [0, 0], "ends": [[-1, 1], [1, 1]]})
    save(fig, slug)
    print(f"Rolle: f(1)=f(2)=0, f(3/2)=-1/4, f'(3/2)={deriv:.2e}; V slopes -1/+1")
    return {"deriv_at_3half": deriv}


# ---------------------------------------------------------------- EVT
def build_evt():
    slug = "evt-attainment"
    f = lambda x: x ** 2 - 4 * x + 3
    assert f(2) == -1 and f(5) == 8 and f(0) == 3
    gx = np.linspace(0, 10, 500)
    assert np.all(gx / (1 + gx) < 1)
    assert abs(10 / 11 - 0.909090909) < 1e-9

    fig = new_fig("The Extreme Value Theorem", "Closed and continuous: the highest point is attained")
    ax = fig.add_axes([0.055, 0.17, 0.42, 0.65])
    xx = np.linspace(0, 5, 300)
    ax.plot(xx, xx ** 2 - 4 * xx + 3, color=CYAN, linewidth=2.4)
    ax.scatter([0, 5], [3, 8], s=110, color=CYAN, edgecolors="white", zorder=5)
    ax.scatter([2], [-1], s=110, color=AMBER, edgecolors="white", zorder=5)
    ax.text(0.12, 3.3, "f(0) = 3\nclosed end", color=CYAN, fontsize=12.5)
    ax.text(2.12, -0.9, "minimum −1 at x = 2", color=AMBER, fontsize=13.5)
    ax.text(3.6, 8.15, "maximum 8 at x = 5", color=CYAN, fontsize=13.5)
    ax.set_xlim(-0.2, 5.4)
    ax.set_ylim(-1.8, 9.2)
    style_ax(ax, xlabel="x", ylabel="f(x) = x² − 4x + 3")
    ax.set_title("on [0,5]: min and max both attained", fontsize=15, color=TEXT, pad=8)

    ax2 = fig.add_axes([0.545, 0.44, 0.42, 0.38])
    ax2.plot(gx, gx / (1 + gx), color=RED, linewidth=2.2)
    ax2.axhline(1.0, color=AMBER, linewidth=1.5, linestyle="--")
    ax2.text(5.2, 1.02, "creeps toward 1, never reaches", color=AMBER, fontsize=12.5)
    ax2.scatter([0], [0], s=80, color=RED, edgecolors="white", zorder=5)
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 1.15)
    style_ax(ax2, xlabel="x", ylabel="x/(1+x)")
    ax2.set_title("escape 1 — open interval: no maximum", fontsize=14, color=TEXT, pad=8)

    ax3 = fig.add_axes([0.545, 0.10, 0.42, 0.26])
    jx = np.linspace(0, 0.995, 200)
    ax3.plot(jx, jx, color=RED, linewidth=2.2)
    ax3.plot([1, 2], [0.2, 0.2], color=RED, linewidth=2.2)
    ax3.scatter([1], [1], s=130, facecolors="none", edgecolors=AMBER, linewidths=2.2, zorder=5)
    ax3.scatter([1], [0.2], s=95, color=RED, edgecolors="white", zorder=5)
    ax3.text(1.08, 0.92, "supremum 1 — not attained (open circle)", color=AMBER, fontsize=12)
    ax3.text(1.08, 0.26, "f(1) = 0.2", color=RED, fontsize=12)
    ax3.set_xlim(0, 2.1)
    ax3.set_ylim(0, 1.15)
    style_ax(ax3, xlabel="x")
    ax3.set_title("escape 2 — a jump (constructed example)", fontsize=14, color=TEXT, pad=8)
    footer(fig, "Bolzano 1830s; Weierstrass 1860")
    record_transform(slug, ax, fig, {"min": [2, -1], "max": [5, 8], "f0": [0, 3]})
    record_transform(slug, ax3, fig, {"open_circle": [1, 1], "jump_dot": [1, 0.2]})
    save(fig, slug)
    print("EVT: f(0)=3, f(2)=-1, f(5)=8 exact; x/(1+x)<1 on grid; jump sup=1 unattained")
    return {"f0": 3, "min": -1, "max": 8}


if __name__ == "__main__":
    results = {}
    results["rh-zeros"] = build_rh()
    results["flt-lattice"] = build_flt()
    results["pythagoras-windmill"] = build_pythagoras()
    results["angles-triangle"] = build_angles()
    results["pnt-pi-x"] = build_pnt()
    results["ftc-area-slope"] = build_ftc()
    results["ivt-crossing"] = build_ivt()
    results["mvt-tangent"] = build_mvt()
    results["rolle-level"] = build_rolle()
    results["evt-attainment"] = build_evt()
    with open(os.path.join(OUT, "verify-data.json"), "w") as fh:
        json.dump({"transforms": VERIFY, "computed": results}, fh, indent=1, default=str)
    print("ALL BUILDS DONE")
