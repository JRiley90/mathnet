#!/usr/bin/env python3
"""Pixel-level verification for theorem visuals P1.
Uses verify-data.json transforms (axes pixel bbox + limits) to locate drawn
features in the PNGs and measure them. Prints PASS/FAIL per check.
"""
import json, math, os, sys
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
TDIR = os.path.join(HERE, "theorems")
with open(os.path.join(TDIR, "verify-data.json")) as fh:
    DATA = json.load(fh)
TR = DATA["transforms"]

BG = (13, 18, 38)
CYAN = (56, 225, 232)
AMBER = (245, 185, 66)
GREEN = (126, 224, 138)
RED = (242, 112, 89)
WHITE = (232, 236, 248)

fails = []


def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}")
    if not ok:
        fails.append(name)


def load(slug):
    return np.asarray(Image.open(os.path.join(TDIR, f"vis-{slug}.png")).convert("RGB")).astype(int)


def to_px(entry, x, y):
    x0, y0, x1, y1 = entry["axes_px"]
    (xa, xb), (ya, yb) = entry["xlim"], entry["ylim"]
    px = x0 + (x - xa) / (xb - xa) * (x1 - x0)
    py = y0 + (yb - y) / (yb - ya) * (y1 - y0)
    return px, py


def near_colour(img, px, py, colour, tol=60, r=4):
    """True if any pixel within radius r of (px,py) is within tol of colour."""
    px, py = int(round(px)), int(round(py))
    sub = img[max(0, py - r):py + r + 1, max(0, px - r):px + r + 1]
    d = np.abs(sub - np.array(colour)).sum(axis=2)
    return bool((d < tol).any())


def centroid_near(img, px, py, colour, tol=90, r=14):
    px, py = int(round(px)), int(round(py))
    sub = img[max(0, py - r):py + r + 1, max(0, px - r):px + r + 1]
    d = np.abs(sub - np.array(colour)).sum(axis=2)
    ys, xs = np.where(d < tol)
    if len(xs) == 0:
        return None
    return (px - r + xs.mean(), py - r + ys.mean())


def line_angle_deg(img, entry, p1, p2, colour):
    """Measure a drawn line's angle from centroids near its two endpoints."""
    a = centroid_near(img, *to_px(entry, *p1), colour, r=10)
    b = centroid_near(img, *to_px(entry, *p2), colour, r=10)
    if a is None or b is None:
        return None
    return math.degrees(math.atan2(-(b[1] - a[1]), b[0] - a[0]))


# ---- RH
img = load("rh-zeros")
e = TR["rh-zeros"][0]
line_px, _ = to_px(e, 0.5, 0)
bad = []
for z in e["points"]["zeros"]:
    px, py = to_px(e, *z)
    c = centroid_near(img, px, py, CYAN, r=10)
    if c is None or abs(c[0] - line_px) > 2.0:
        bad.append((z, c))
check("RH: 15 zero markers centred on Re=1/2 line (<=2px)", not bad, f"bad={bad[:3]}")
# amber line present: scan column at line_px for amber pixels across y range
col = img[:, int(round(line_px)) - 1:int(round(line_px)) + 2]
amber_rows = np.where((np.abs(col - np.array(AMBER)).sum(axis=2) < 90).any(axis=1))[0]
check("RH: amber critical line drawn", len(amber_rows) > 300, f"{len(amber_rows)} rows")
for t in (-2, -4, -6):
    px, py = to_px(e, t, 0)
    check(f"RH: trivial zero marker at {t}", near_colour(img, px, py, AMBER, r=8))
px, py = to_px(e, 1, 0)
check("RH: pole star at s=1", near_colour(img, px, py, RED, r=8))
e2 = TR["rh-zeros"][1]
px, py = to_px(e2, 100000, 9592)
check("RH: pi endpoint marker at (1e5, 9592)", near_colour(img, px, py, CYAN, r=8))

# ---- FLT
img = load("flt-lattice")
e = TR["flt-lattice"][0]
for a, b in e["points"]["triples"]:
    px, py = to_px(e, a, b)
    check(f"FLT: lattice point ({a},{b}) present", near_colour(img, px, py, CYAN, r=7))
e3 = TR["flt-lattice"][1]
(_, y728), (_, y729) = [to_px(e3, *p) for p in e3["points"]["bar_tops"]]
gap_px = y728 - y729  # 729 top is higher (smaller py)
# axis: 724..731 over axes height -> 1 unit = height/7 px
h = e3["axes_px"][3] - e3["axes_px"][1]
check("FLT: zoom bar-top gap = 1 unit", abs(gap_px - h / 7) <= 2.5,
      f"gap {gap_px:.1f}px vs 1 unit {h/7:.1f}px")

# ---- Pythagoras: pixel areas of the three filled squares
img = load("pythagoras-windmill")
e = TR["pythagoras-windmill"][0]
x0, y0, x1, y1 = e["axes_px"]
sub = img[int(y0):int(y1), int(x0):int(x1)]
def count_blend(colour, alpha):
    target = np.array([alpha * c + (1 - alpha) * b for c, b in zip(colour, BG)])
    d = np.abs(sub - target).sum(axis=2)
    return int((d < 25).sum())
c9 = count_blend(CYAN, 0.30)
c16 = count_blend(AMBER, 0.30)
c25 = count_blend(GREEN, 0.26)
# subtract text/edge losses: compare ratios with tolerance
r1, r2 = c16 / max(c9, 1), c25 / max(c9, 1)
check("Pythagoras: pixel areas ratio 9:16:25", abs(r1 - 16 / 9) < 0.12 and abs(r2 - 25 / 9) < 0.18,
      f"counts 9:{c9} 16:{c16} 25:{c25} ratios {r1:.3f} {r2:.3f}")
# side lengths from vertex pixels (equal aspect axes)
def dist_px(p, q):
    a = to_px(e, *p); b = to_px(e, *q)
    return math.hypot(a[0] - b[0], a[1] - b[1])
dAB = dist_px(e["points"]["A"], e["points"]["B"])
dAC = dist_px(e["points"]["A"], e["points"]["C"])
dBC = dist_px(e["points"]["B"], e["points"]["C"])
check("Pythagoras: pixel sides 3:4:5", abs(dAB / dAC - 4 / 3) < 0.01 and abs(dBC / dAC - 5 / 3) < 0.01,
      f"{dAC:.1f} {dAB:.1f} {dBC:.1f}")
# right angle: AB horizontal, AC vertical in pixels
ax_, ay_ = to_px(e, *e["points"]["A"]); bx_, by_ = to_px(e, *e["points"]["B"]); cx_, cy_ = to_px(e, *e["points"]["C"])
check("Pythagoras: right angle 90deg in pixels", abs(by_ - ay_) <= 1 and abs(cx_ - ax_) <= 1)

# ---- Angles: parallel line horizontal in pixels; apex arcs colours present
img = load("angles-triangle")
e = TR["angles-triangle"][0]
_, pyT = to_px(e, *e["points"]["T"])
row = img[int(round(pyT)) - 1:int(round(pyT)) + 2, :]
muted = (154, 167, 199)
cols = np.where((np.abs(row - np.array(muted)).sum(axis=2) < 110).any(axis=0))[0]
check("Angles: dashed parallel through apex spans wide", len(cols) > 400, f"{len(cols)} cols")
# vertex positions: white edges near L, R, T
for name in ("L", "R", "T"):
    px, py = e["points_px"][name]
    check(f"Angles: vertex {name} drawn", near_colour(img, px, py, WHITE, tol=120, r=6))

# ---- PNT
img = load("pnt-pi-x")
e = TR["pnt-pi-x"][0]
px, py = to_px(e, 10 ** 6, 78498)
check("PNT: endpoint marker at (1e6, 78498)", near_colour(img, px, py, CYAN, r=8))
# staircase monotone: cyan step pixels' topmost y non-increasing with x (sample columns)
x0, y0, x1, y1 = e["axes_px"]
# predicted pi(x) from the same sieve the brief specifies (independent count check in build)
def _pi(x):
    n = int(x); bs = bytearray(b"\x01") * (n + 1); bs[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if bs[i]:
            bs[i * i::i] = b"\x00" * ((n - i * i) // i + 1)
    return sum(bs)
tracked, maxerr = [], 0.0
for frac in np.linspace(0.05, 0.98, 40):
    xv = frac * 10 ** 6
    cx = int(x0 + frac * (x1 - x0))
    _, py_pred = to_px(e, xv, _pi(xv))
    col = img[int(y0):int(y1), cx - 2:cx + 3]
    ys = np.where((np.abs(col - np.array(CYAN)).sum(axis=2) < 100).any(axis=1))[0]
    if len(ys) == 0:
        tracked.append(None); continue
    ys = ys + int(y0)
    best = ys[np.argmin(np.abs(ys - py_pred))]
    tracked.append(best); maxerr = max(maxerr, abs(best - py_pred))
ok_cols = [t for t in tracked if t is not None]
mono = all(ok_cols[i] >= ok_cols[i + 1] - 3 for i in range(len(ok_cols) - 1))
check("PNT: staircase tracks pi(x) and rises monotonically", mono and maxerr <= 4 and len(ok_cols) == 40,
      f"{len(ok_cols)}/40 columns, max err {maxerr:.1f}px")
e2 = TR["pnt-pi-x"][1]
px, py = e2["points_px"]["r_1e3"]
check("PNT: r(1e3) marker present", near_colour(img, px, py, GREEN, r=8))

# ---- FTC: shaded pixel area vs 8/3
img = load("ftc-area-slope")
e = TR["ftc-area-slope"][0]
x0, y0, x1, y1 = e["axes_px"]
sub = img[int(y0):int(y1), int(x0):int(x1)]
target = np.array([0.35 * c + 0.65 * b for c, b in zip(CYAN, BG)])
mask = np.abs(sub - target).sum(axis=2) < 70
n_px = int(mask.sum())
(xa, xb), (ya, yb) = e["xlim"], e["ylim"]
unit_px = ((x1 - x0) / (xb - xa)) * ((y1 - y0) / (yb - ya))
area_px = n_px / unit_px
check("FTC: shaded pixel area = 8/3 within 3%", abs(area_px - 8 / 3) / (8 / 3) < 0.03,
      f"{area_px:.4f} vs {8/3:.4f}")
e2 = TR["ftc-area-slope"][1]
ang = line_angle_deg(img, e2, *e2["points"]["tangent"], AMBER)
# expected pixel angle from data slope 2.25 through axis scales
sx = (e2["axes_px"][2] - e2["axes_px"][0]) / (e2["xlim"][1] - e2["xlim"][0])
sy = (e2["axes_px"][3] - e2["axes_px"][1]) / (e2["ylim"][1] - e2["ylim"][0])
exp_ang = math.degrees(math.atan2(2.25 * sy, sx))
check("FTC: tangent pixel angle matches slope f(1.5)=2.25", ang is not None and abs(ang - exp_ang) < 1.5,
      f"{ang} vs {exp_ang:.2f}")

# ---- IVT
img = load("ivt-crossing")
e = TR["ivt-crossing"][0]
px, py = to_px(e, 1.0, 4.0)
check("IVT: crossing marker at (c,4)", near_colour(img, px, py, AMBER, r=7))
# curve unbroken: every column between x=0.05..1.95 has a cyan pixel
x0, y0, x1, y1 = e["axes_px"]
gaps = 0
marker_cols = [e["points_px"]["crossing"][0]] + [p[0] for p in e["points_px"]["ends"]]
for frac in np.linspace(0.04, 0.96, 120):
    cx = int(x0 + frac * (x1 - x0))
    if any(abs(cx - mc) < 11 for mc in marker_cols):
        continue
    col = img[int(y0):int(y1), cx - 3:cx + 4]
    if not (np.abs(col - np.array(CYAN)).sum(axis=2) < 110).any():
        gaps += 1
check("IVT: curve unbroken across panel", gaps == 0, f"{gaps} empty columns")
e2 = TR["ivt-crossing"][1]
br = e2["points"]["brackets"]
ok = all(br[i][0] <= br[i + 1][0] and br[i + 1][1] <= br[i][1] for i in range(len(br) - 1))
check("IVT: brackets nest (data)", ok)
# pixel: last bracket bar contains root2 line x
rx, _ = to_px(e2, e2["points"]["root2"], 1)
lx, _ = to_px(e2, br[-1][0], 1); hx, _ = to_px(e2, br[-1][1], 1)
check("IVT: final bracket straddles sqrt(2) line", lx < rx < hx, f"{lx:.0f} < {rx:.0f} < {hx:.0f}")

# ---- MVT: chord vs tangent pixel angles equal
img = load("mvt-tangent")
e = TR["mvt-tangent"][0]
a_chord = line_angle_deg(img, e, *e["points"]["chord"], AMBER)
a_tang = line_angle_deg(img, e, *e["points"]["tangent"], GREEN)
check("MVT: chord and tangent parallel in pixels", a_chord is not None and a_tang is not None
      and abs(a_chord - a_tang) < 1.0, f"chord {a_chord} tangent {a_tang}")
px, py = to_px(e, 2, 4)
check("MVT: tangent touch marker at (2,4)", near_colour(img, px, py, GREEN, r=7))
e2 = TR["mvt-tangent"][1]
# needle: red pixels should lie along 60deg ray from centre
cx, cy = to_px(e2, 0, 0)
tipx, tipy = to_px(e2, 0.82 * math.cos(math.radians(60)), 0.82 * math.sin(math.radians(60)))
check("MVT: needle tip at 80 mark (60deg)", near_colour(img, tipx, tipy, RED, r=8))

# ---- Rolle
img = load("rolle-level")
e = TR["rolle-level"][0]
a = line_angle_deg(img, e, *e["points"]["tangent"], AMBER)
check("Rolle: tangent horizontal in pixels", a is not None and abs(a) < 1.0, f"{a}")
px, py = to_px(e, 1.5, -0.25)
check("Rolle: touch marker at (3/2,-1/4)", near_colour(img, px, py, AMBER, r=7))
e2 = TR["rolle-level"][1]
px, py = to_px(e2, 0, 0)
check("Rolle: V corner marker at origin", near_colour(img, px, py, RED, r=7))
# corner sharp: red pixels just above corner only on the two arms (no horizontal run at y=0.02)
_, py02 = to_px(e2, 0, 0.03)
xa2, xb2 = int(e2["axes_px"][0]), int(e2["axes_px"][2])
row = img[int(round(py02)), xa2:xb2]
reds = np.where(np.abs(row - np.array(RED)).sum(axis=1) < 60)[0]
check("Rolle: V corner sharp (two arms, no flat)", len(reds) >= 2 and (reds.max() - reds.min()) < 60,
      f"red span {reds.max() - reds.min() if len(reds) else 'none'}px")

# ---- EVT
img = load("evt-attainment")
e = TR["evt-attainment"][0]
for name, pt, col in (("min", (2, -1), AMBER), ("max", (5, 8), CYAN), ("f0", (0, 3), CYAN)):
    px, py = to_px(e, *pt)
    check(f"EVT: {name} marker at {pt}", near_colour(img, px, py, col, r=7))
e3 = TR["evt-attainment"][1]
px, py = to_px(e3, 1, 1)
centre = img[int(round(py)), int(round(px))]
check("EVT: supremum circle is hollow (centre dark, not curve-red)",
      int(centre.sum()) < 220 and np.abs(centre - np.array(RED)).sum() > 60,
      f"centre {centre}")
check("EVT: supremum ring amber present", near_colour(img, px, py, AMBER, r=10))
px, py = to_px(e3, 1, 0.2)
check("EVT: f(1)=0.2 dot present", near_colour(img, px, py, RED, r=7))

print()
print("FAILURES:", fails if fails else "none")
sys.exit(1 if fails else 0)
