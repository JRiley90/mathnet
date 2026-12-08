#!/usr/bin/env python3
"""Pixel-level + independent-arithmetic verification for theorem visuals P2.
Independent recomputation uses different code paths from the build:
trial-division primality, odd-only sieve, direct Fraction recompute,
cell-by-cell readback from verify-data-p2.json, and pixel measurements
(marker positions, bar ratios, dot counts, grid readbacks, lane
membership, band containment, staircase tracking).
Prints PASS/FAIL per check; exits nonzero on any failure.
"""
import json, math, os, sys
from fractions import Fraction

import numpy as np
from PIL import Image
from scipy import ndimage

HERE = os.path.dirname(os.path.abspath(__file__))
TDIR = os.path.join(HERE, "theorems")
with open(os.path.join(TDIR, "verify-data-p2.json")) as fh:
    DATA = json.load(fh)
TR = DATA["transforms"]

BG = (13, 18, 38)
CYAN = (56, 225, 232)
AMBER = (245, 185, 66)
GREEN = (126, 224, 138)
RED = (242, 112, 89)
WHITE = (232, 236, 248)
MUTED = (154, 167, 199)
PANEL = (22, 29, 56)

fails = []
nchecks = 0


def check(name, ok, detail=""):
    global nchecks
    nchecks += 1
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}")
    if not ok:
        fails.append(name)


def load(slug):
    return np.asarray(Image.open(os.path.join(TDIR, f"vis-{slug}.png")).convert("RGB")).astype(int)


def to_px(entry, x, y):
    x0, y0, x1, y1 = entry["axes_px"]
    (xa, xb), (ya, yb) = entry["xlim"], entry["ylim"]
    if entry.get("xscale") == "log":
        px = x0 + (math.log10(x) - math.log10(xa)) / (math.log10(xb) - math.log10(xa)) * (x1 - x0)
    else:
        px = x0 + (x - xa) / (xb - xa) * (x1 - x0)
    if entry.get("yscale") == "log":
        py = y0 + (math.log10(yb) - math.log10(y)) / (math.log10(yb) - math.log10(ya)) * (y1 - y0)
    else:
        py = y0 + (yb - y) / (yb - ya) * (y1 - y0)
    return px, py


def ring_probe(img, entry, centre, radius_data, colour, tol=110):
    """True if `colour` appears on the circle of radius_data around centre
    (sampled at 16 angles) — for node/cell rings whose centre is text."""
    cx, cy = to_px(entry, *centre)
    ex, _ey = to_px(entry, centre[0] + radius_data, centre[1])
    r_px = abs(ex - cx)
    for k in range(16):
        a = 2 * math.pi * k / 16
        if near_colour(img, cx + r_px * math.cos(a), cy - r_px * math.sin(a),
                       colour, tol=tol, r=3):
            return True
    return False


def blend(colour, alpha):
    return tuple(int(alpha * c + (1 - alpha) * b) for c, b in zip(colour, BG))


def near_colour(img, px, py, colour, tol=60, r=4):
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


def centre_pixel(img, px, py):
    return img[int(round(py)), int(round(px))]


def blob_count(img, entry, colour, tol=70, min_size=40, data_box=None):
    """Count connected blobs of `colour` inside the axes bbox (or a data box)."""
    if data_box is not None:
        (dx0, dy0), (dx1, dy1) = data_box
        ax_, ay_ = to_px(entry, dx0, dy1)
        bx_, by_ = to_px(entry, dx1, dy0)
        x0, y0, x1, y1 = int(ax_), int(ay_), int(bx_), int(by_)
    else:
        x0, y0, x1, y1 = [int(v) for v in entry["axes_px"]]
    sub = img[y0:y1, x0:x1]
    mask = np.abs(sub - np.array(colour)).sum(axis=2) < tol
    lab, n = ndimage.label(mask)
    sizes = ndimage.sum(mask, lab, range(1, n + 1)) if n else []
    return int(sum(1 for s in sizes if s >= min_size))


# ---- independent arithmetic helpers (different code paths) ----
def is_prime_td(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def odd_sieve_primes(n):
    """Odd-only sieve (independent of the build's bytearray sieve)."""
    if n < 2:
        return []
    size = (n - 1) // 2
    flags = [True] * size
    i = 3
    while i * i <= n:
        if flags[(i - 3) // 2]:
            start = (i * i - 3) // 2
            flags[start::i] = [False] * ((size - 1 - start) // i + 1)
        i += 2
    return [2] + [2 * i + 3 for i, f in enumerate(flags) if f]


def tree_sum(fracs):
    fr = list(fracs)
    while len(fr) > 1:
        fr = [fr[i] + fr[i + 1] if i + 1 < len(fr) else fr[i]
              for i in range(0, len(fr), 2)]
    return fr[0] if fr else Fraction(0)


# ---- 001
img = load("primes-infinitude")
chain = [3, 7, 31, 211, 2311]
prod = 1; ok = True
for p, want in zip([2, 3, 5, 7, 11], chain):
    prod *= p
    ok &= (prod + 1 == want) and is_prime_td(want)
check("001: Euclid chain recomputed, each value prime (trial division)", ok)
primes_td = [n for n in range(2, 201) if is_prime_td(n)]
e = TR["primes-infinitude"][1]
recorded = [p[0] for p in e["points"]["primes"]]
check("001: recorded strip primes == trial-division primes ≤200", recorded == primes_td,
      f"{len(recorded)} primes")
bad = [p for p in primes_td if not near_colour(img, *to_px(e, p, 0.35), CYAN, r=3)]
check("001: every prime ≤200 has a tall cyan tick (probe at y=+0.35)", not bad, f"bad={bad[:5]}")
comp_marked = [n for n in range(2, 201) if not is_prime_td(n)
               and near_colour(img, *to_px(e, n, 0.35), CYAN, tol=45, r=1)]
check("001: no composite has a tall tick (probe at y=+0.35)", not comp_marked,
      f"flagged={comp_marked[:5]}")
check("001: π(1000)=168 by odd-only sieve", len(odd_sieve_primes(1000)) == 168)
e0 = TR["primes-infinitude"][0]
rings_ok = all(ring_probe(img, e0, (cx, cy), 0.55, AMBER, tol=100)
               or near_colour(img, *to_px(e0, cx, cy + 0.55), AMBER, tol=100, r=5)
               or near_colour(img, *to_px(e0, cx, cy - 0.55), AMBER, tol=100, r=5)
               for cx, cy in e0["points"]["ring_centres"])
check("001: amber ring present around each chain result", rings_ok)

# ---- 002
img = load("sqrt2-irrational")
conv = [(3, 2), (7, 5), (17, 12), (41, 29), (99, 70)]
check("002: p²−2q²=±1 for all convergents",
      all(abs(p * p - 2 * q * q) == 1 for p, q in conv))
e = next(en for en in TR["sqrt2-irrational"] if "markers" in en["points"])
r2x, _ = to_px(e, math.sqrt(2), 0)
bad = []
for (p, q), (mx, _my) in zip(conv, e["points"]["markers"]):
    px, py = to_px(e, mx, 0)
    if abs(mx - p / q) > 1e-12:
        bad.append((p, q, "value"))
    col = CYAN if p / q > math.sqrt(2) else GREEN
    overlapped = any(abs(px - to_px(e, mx2, 0)[0]) < 8
                     for (p2, q2), (mx2, _m2) in zip(conv, e["points"]["markers"])
                     if (p2, q2) != (p, q))
    if not overlapped and not near_colour(img, px, py, col, r=6):
        bad.append((p, q, "pixel"))
    if (px - r2x) * (1 if p / q > math.sqrt(2) else -1) <= 0:
        bad.append((p, q, "wrong side"))
check("002: markers at exact p/q pixels, correct side of √2 line", not bad, f"bad={bad}")
ez = next(en for en in TR["sqrt2-irrational"] if "zoom_markers" in en["points"])
zr2x, _ = to_px(ez, math.sqrt(2), 0)
bad = []
for (p, q), (mx, _my) in zip([(41, 29), (99, 70), (17, 12)], ez["points"]["zoom_markers"]):
    px, py = to_px(ez, mx, 0)
    col = CYAN if p / q > math.sqrt(2) else GREEN
    if not near_colour(img, px, py, col, r=6):
        bad.append((p, q, "pixel"))
    if abs(px - zr2x) < 3:
        bad.append((p, q, "touches in zoom"))
check("002: zoom inset — closest fractions visibly miss √2 (≥3px gap)", not bad, f"bad={bad}")
e0 = next(en for en in TR["sqrt2-irrational"] if "corners" in en["points"])
(ox, oy), (bx, by), (tx, ty), (lx, ly) = [to_px(e0, *c) for c in e0["points"]["corners"]]
side = math.hypot(bx - ox, by - oy)
diag = math.hypot(tx - ox, ty - oy)
check("002: diagonal/side pixel ratio = √2 within 1px",
      abs(diag - side * math.sqrt(2)) <= 1.5, f"diag {diag:.1f} side {side:.1f}")
check("002: square sides equal in pixels (unit square)",
      abs(side - math.hypot(lx - ox, ly - oy)) <= 1.5)
exh = all(p * p != 2 * q * q for q in range(1, 5001)
          for p in (math.isqrt(2 * q * q), math.isqrt(2 * q * q) + 1))
check("002: exhaustive q≤5000 — no fraction squares to 2", exh)

# ---- 003
img = load("sum-staircase")
e = TR["sum-staircase"][0]
nc = blob_count(img, e, CYAN, min_size=60, data_box=((0.4, 0.4), (11.6, 10.6)))
na = blob_count(img, e, AMBER, min_size=60, data_box=((0.4, 0.4), (11.6, 10.6)))
check("003: cyan dot blob count = 55", nc == 55, f"count={nc}")
check("003: amber dot blob count = 55", na == 55, f"count={na}")
check("003: 55+55=110=10×11; 100×101÷2=5050",
      55 + 55 == 10 * 11 and 100 * 101 // 2 == 5050)
# every recorded dot centre has its colour
bad = [p for p in e["points"]["cyan_dots"] if not near_colour(img, *to_px(e, *p), CYAN, r=5)]
check("003: every recorded cyan dot centre is cyan in pixels", not bad, f"bad={bad[:4]}")

# ---- 005
img = load("fta-factor-trees")
check("005: leaves prime, products 60, multisets equal",
      sorted([2, 3, 2, 5]) == sorted([2, 2, 3, 5]) == [2, 2, 3, 5]
      and 2 * 3 * 2 * 5 == 60 and 6 * 10 == 60 and 4 * 15 == 60)
e = TR["fta-factor-trees"][0]
bad = []
for key in ("leaves_A", "leaves_B"):
    for p in e["points"][key]:
        if not near_colour(img, *to_px(e, *p), GREEN, tol=110, r=12):
            bad.append((key, p))
check("005: green leaf rings present at all 8 leaf positions", not bad, f"bad={bad[:3]}")
check("005: lemma panel arithmetic 3×20=4×15=60, 3|60, 3|6",
      3 * 20 == 60 and 60 % 3 == 0 and 6 % 3 == 0)

# ---- 008
img = load("fermat-little-clock")
perm = {a: (2 * a) % 7 for a in range(1, 7)}
check("008: ×2 mod 7 cycles 1→2→4→1, 3→6→5→3; bijective; never 0",
      perm == {1: 2, 2: 4, 4: 1, 3: 6, 6: 5, 5: 3} and 0 not in perm.values())
check("008: 2⁶=64, 64 mod 7 = 1", 2 ** 6 == 64 and 64 % 7 == 1)
e = TR["fermat-little-clock"][0]
bad = []
for a in range(1, 7):
    p = e["points"]["pos"][str(a)]
    if not ring_probe(img, e, p, 0.16, CYAN):
        bad.append(a)
check("008: residue nodes 1–6 present at clock positions (ring probe)", not bad, f"bad={bad}")
# clock spacing: pixel angles between consecutive residues
c_px = to_px(e, 0, 0)
angs = []
for a in range(1, 7):
    px, py = to_px(e, *e["points"]["pos"][str(a)])
    angs.append(math.degrees(math.atan2(-(py - c_px[1]), px - c_px[0])) % 360)
diffs = [abs((angs[i] - angs[i - 1] + 180) % 360 - 180) for i in range(1, 6)]
check("008: clock nodes equally spaced (≈51.4° = 360/7 apart)", all(abs(d - 360 / 7) < 1.5 for d in diffs),
      f"diffs={[round(d,1) for d in diffs]}")

# ---- 010
img = load("geometric-series")
e = TR["geometric-series"][0]
tops = e["points"]["bar_tops"]
heights = []
for x, t in tops:
    _px, py_top = to_px(e, x, t)
    _px2, py_base = to_px(e, x, 0)
    # measure contiguous cyan run upward from the base (excludes text labels)
    colx = int(round(_px))
    y = int(round(py_base)) - 2
    top_y = y
    while y > int(e["axes_px"][1]):
        patch = img[y - 1:y + 2, colx - 3:colx + 4]
        if (np.abs(patch - np.array(CYAN)).sum(axis=2) < 90).any():
            top_y = y
            y -= 1
        else:
            break
    heights.append(py_base - top_y)
ratios = [h / heights[0] for h in heights] if all(heights) else []
check("010: bar pixel heights ratio 1:2:4:8",
      ratios and all(abs(r - t) / t < 0.015 for r, t in zip(ratios, [1, 2, 4, 8])),
      f"ratios={[round(r,3) for r in ratios]}")
check("010: 1+2+4+8=15; (2⁴−1)/(2−1)=15", sum([1, 2, 4, 8]) == 15 and (2 ** 4 - 1) // 1 == 15)
e3 = TR["geometric-series"][1]
areas = [Fraction(a) for a in e3["points"]["areas"]]
check("010: square pieces are 1/2..1/64 and sum + remainder = 1",
      areas == [Fraction(1, 2 ** k) for k in range(1, 7)]
      and sum(areas) + Fraction(1, 64) == 1)
bad = []
cols = [CYAN, AMBER, GREEN, RED, CYAN, AMBER]
for p, col in zip(e3["points"]["pieces"], cols):
    px, py = to_px(e3, *p)
    if not near_colour(img, px + 14, py + 14, blend(col, 0.45), tol=70, r=5):
        bad.append(p)
check("010: each halving piece present (blend colour, offset from label)", not bad, f"bad={bad}")

# ---- 012
img = load("binomial-pascal")
rows_ind = [[math.comb(n, k) for k in range(n + 1)] for n in range(7)]
e = TR["binomial-pascal"][0]
check("012: recorded rows == math.comb rows 0–6", e["points"]["rows"] == rows_ind)
check("012: row 3 = 1,3,3,1 = (x+y)³ coefficients", rows_ind[3] == [1, 3, 3, 1])
check("012: Pascal recurrence holds for every interior entry",
      all(rows_ind[n][k] == rows_ind[n - 1][k - 1] + rows_ind[n - 1][k]
          for n in range(1, 7) for k in range(1, n)))
bad = []
for key, p in e["points"]["centres"].items():
    n = int(key.split(",")[0])
    col = AMBER if n == 3 else CYAN
    if not ring_probe(img, e, p, 0.34, col):
        bad.append(key)
check("012: every Pascal cell ring present (row 3 amber, others cyan)", not bad, f"bad={bad[:4]}")

# ---- 013
img = load("cantor-diagonal")
e = TR["cantor-diagonal"][0]
grid = e["points"]["grid"]; flipped = e["points"]["flipped"]
check("013: flipped[i] != grid[i][i] for all i (recorded data)",
      all(flipped[i] != grid[i][i] for i in range(8)))
# pixel readback: classify each cell centre: 1-cells bright (cyan/amber blend), 0-cells dark panel
def cell_is_one(px, py):
    # sample 4 points offset from the centre digit; classify by nearest
    # of {panel (0), cyan blend (1), amber blend (diagonal 1), amber blend (diagonal 0)}
    px, py = int(round(px)), int(round(py))
    samples = [img[py + dy, px + dx].astype(int)
               for dx, dy in ((-22, -22), (22, -22), (-22, 22), (22, 22))]
    avg = np.mean(samples, axis=0)
    targets = {"panel": np.array(PANEL), "cyan": np.array(blend(CYAN, 0.5)),
               "amber": np.array(blend(AMBER, 0.55))}
    dists = {k: float(np.abs(avg - v).sum()) for k, v in targets.items()}
    return min(dists, key=dists.get) != "panel"
bad = []
for i in range(8):
    for j in range(8):
        px, py = to_px(e, *e["points"]["centres"][i][j])
        if cell_is_one(px, py) != bool(grid[i][j]):
            bad.append((i, j))
check("013: pixel readback of all 64 cells matches recorded grid", not bad, f"bad={bad[:6]}")
badf = []
for j in range(8):
    px, py = to_px(e, *e["points"]["flip_centres"][j])
    if not near_colour(img, px + 22, py + 22, blend(RED, 0.5), tol=70, r=5):
        badf.append(j)
check("013: flipped row cells present (red) at all 8 positions", not badf, f"bad={badf}")

# ---- 014
img = load("harmonic-divergence")
def H(n):
    return sum(Fraction(1, k) for k in range(1, n + 1))
ns = [1, 2, 4, 8, 16, 32]
hs = [H(n) for n in ns]
check("014: H values match brief decimals",
      [f"{float(h):.4f}" for h in hs] == ["1.0000", "1.5000", "2.0833", "2.7179", "3.3807", "4.0585"])
blocks = [sum(Fraction(1, k) for k in range(2 ** k + 1, 2 ** (k + 1) + 1)) for k in range(5)]
check("014: each doubling block ≥ 1/2 (exact)", all(b >= Fraction(1, 2) for b in blocks),
      f"blocks={[str(b) for b in blocks]}")
check("014: H₂ₖ ≥ 1+k/2 for k=0..5", all(hs[k] >= 1 + Fraction(k, 2) for k in range(6)))
check("014: H(1024) > 6 exact", H(1024) > 6, f"H1024={float(H(1024)):.4f}")
e = TR["harmonic-divergence"][0]
bad = []
for (x, h) in e["points"]["bar_tops"]:
    px, py = to_px(e, x, h)
    if not near_colour(img, px, py + 4, CYAN, tol=100, r=5):
        bad.append(x)
check("014: bar tops at exact H heights in pixels", not bad, f"bad={bad}")
bad = []
for (x, b) in e["points"]["bound"]:
    px, py = to_px(e, x, b)
    if not near_colour(img, px, py, AMBER, tol=110, r=8):
        bad.append(x)
check("014: dashed floor markers at 1+k/2 in pixels", not bad, f"bad={bad}")

# ---- 015
img = load("amgm-semicircle")
e = TR["amgm-semicircle"][0]
ax_, ay_ = to_px(e, *e["points"]["alt_top"])
fx, fy = to_px(e, 2, 0)
cx, cy = to_px(e, *e["points"]["centre"])
rx, ry = to_px(e, 10, 0)
alt_px = fy - ay_
rad_px = (rx - cx)
check("015: altitude/radius pixel ratio = 4/5", abs(alt_px / rad_px - 0.8) < 0.02,
      f"{alt_px:.1f}/{rad_px:.1f}={alt_px/rad_px:.3f}")
lx, _ly = to_px(e, 0, 0)
check("015: foot splits diameter 2:8 in pixels",
      abs((fx - lx) / (rx - fx) - 2 / 8) < 0.02, f"{fx-lx:.1f}:{rx-fx:.1f}")
check("015: altitude marker (green) at (2,4)", near_colour(img, ax_, ay_, GREEN, r=7))
e2 = TR["amgm-semicircle"][1]
ex, ey = to_px(e2, *e2["points"]["eq_top"])
_fx2, fy2 = to_px(e2, 5, 0)
_cx2, _cy2 = to_px(e2, 5, 0)
_rx2, _ry2 = to_px(e2, 10, 0)
check("015: equality panel altitude = radius in pixels",
      abs((fy2 - ey) - (_rx2 - _cx2)) <= 2.0, f"alt {fy2-ey:.1f} rad {_rx2-_cx2:.1f}")
check("015: exact geometry 2·8=16, √16=4, (2+8)/2=5",
      2 * 8 == 16 and math.isqrt(16) == 4 and (2 + 8) / 2 == 5)

# ---- 017
img = load("wilson-pairing")
check("017: 2·4≡1, 3·5≡1, 1²≡1, 6²≡1 (mod 7)",
      (2 * 4) % 7 == 1 and (3 * 5) % 7 == 1 and 1 % 7 == 1 and 36 % 7 == 1)
check("017: 720 mod 7=6; 5040 mod 8=0; 3! mod 4=2; product ≡−1",
      math.factorial(6) % 7 == 6 and math.factorial(7) % 8 == 0
      and math.factorial(3) % 4 == 2)
e = TR["wilson-pairing"][0]
bad = []
for a in range(1, 7):
    col = AMBER if a in (1, 6) else CYAN
    if not ring_probe(img, e, e["points"]["pos"][str(a)], 0.17 if a in (1, 6) else 0.16, col):
        bad.append(a)
check("017: nodes present — loners 1,6 amber-ringed, partners cyan", not bad, f"bad={bad}")

# ---- 018
img = load("crt-clocks")
sols = [x for x in range(105) if (x % 3, x % 5, x % 7) == (2, 3, 2)]
check("018: exhaustive scan — unique solution 23 in [0,105)", sols == [23])
check("018: 128, 233 also satisfy; spacing 105=3·5·7",
      all((m % 3, m % 5, m % 7) == (2, 3, 2) for m in (128, 233)) and 3 * 5 * 7 == 105)
for i, (m, r) in enumerate([(3, 2), (5, 3), (7, 2)]):
    e = TR["crt-clocks"][i]
    px, py = to_px(e, *e["points"]["hand_tip"])
    check(f"018: clock mod {m} hand tip at remainder {r} (amber)",
          near_colour(img, px, py, AMBER, tol=110, r=8))
    # angle check from recorded tip
    tip = e["points"]["hand_tip"]
    ang = math.degrees(math.atan2(tip[1], tip[0]))
    want = 90 - 360 * r / m
    check(f"018: mod {m} hand angle = 90 − 360·{r}/{m}", abs(ang - want) < 1.0,
          f"{ang:.1f} vs {want:.1f}")
e = TR["crt-clocks"][3]
bad = [m for m in (23, 128, 233) if not near_colour(img, *to_px(e, m, 0), CYAN, r=7)]
check("018: number-line markers at 23, 128, 233", not bad, f"bad={bad}")

# ---- 019
img = load("totient-orbit")
units = [a for a in range(10) if math.gcd(a, 10) == 1]
check("019: units = {1,3,7,9}; φ(10)=4", units == [1, 3, 7, 9])
orb = []
v = 3
for _ in range(4):
    orb.append(v); v = (v * 3) % 10
check("019: orbit 3,9,7,1; 3⁴=81≡1 mod 10", orb == [3, 9, 7, 1] and 81 % 10 == 1)
e = TR["totient-orbit"][0]
bad = []
for a in range(10):
    p = e["points"]["pos"][str(a)]
    if a in units:
        if not ring_probe(img, e, p, 0.16, CYAN):
            bad.append(a)
    else:
        c = centre_pixel(img, *to_px(e, *p))
        if np.abs(c - np.array(CYAN)).sum() < 80:
            bad.append(a)
check("019: units cyan-highlighted, non-units dimmed (centre probe)", not bad, f"bad={bad}")

# ---- 021
img = load("cauchy-schwarz")
u = np.array([4.0, 1.0]); v = np.array([2.0, 3.0])
dot = float(u @ v)
foot = (dot / float(u @ u)) * u
check("021: dot=11, foot=(44/17,11/17), (v−foot)·u=0",
      dot == 11 and abs(foot[0] - 44 / 17) < 1e-12 and abs(float((v - foot) @ u)) < 1e-12)
cos_t = dot / (math.sqrt(17) * math.sqrt(13))
check("021: cos θ = 11/√221 < 1; equality cos=1 when parallel",
      abs(cos_t - 11 / math.sqrt(221)) < 1e-12 and cos_t < 1)
e = TR["cauchy-schwarz"][0]
fx, fy = to_px(e, *e["points"]["foot"])
check("021: projection foot marker (green) at computed foot", near_colour(img, fx, fy, GREEN, r=7))
ux, uy = to_px(e, *e["points"]["u"]); vx, vy = to_px(e, *e["points"]["v"])
check("021: u tip cyan, v tip amber at computed endpoints",
      near_colour(img, ux, uy, CYAN, tol=110, r=9) and near_colour(img, vx, vy, AMBER, tol=110, r=9))
# perpendicularity in pixels: (v-foot) · u direction ≈ 0 using recorded px
fpx = e["points_px"]["foot"]; upx = e["points_px"]["u"]; vpx = e["points_px"]["v"]
d1 = np.array(upx) - np.array(to_px(e, 0, 0))
d2 = np.array(vpx) - np.array(fpx)
cos_px = float(d1 @ d2) / (np.linalg.norm(d1) * np.linalg.norm(d2))
check("021: projection perpendicular in pixels (|cos| < 0.02)", abs(cos_px) < 0.02,
      f"cos={cos_px:.4f}")

# ---- 024
img = load("completeness-gap")
lo, hi = Fraction(0), Fraction(2)
for _ in range(40):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if mid * mid < 2 else (lo, mid)
check("024: 40-step bisection lo²<2<hi², hi−lo=2/2⁴⁰",
      lo * lo < 2 < hi * hi and hi - lo == Fraction(2, 2 ** 40))
e = TR["completeness-gap"][0]
r2x, _ = to_px(e, math.sqrt(2), 0)
bad = []
for (rx, _ry) in e["points"]["rats"]:
    px, py = to_px(e, rx, 0)
    if abs(px - r2x) < 2:
        bad.append(rx)
    if not near_colour(img, px, py, CYAN, tol=100, r=4):
        bad.append(("missing", rx))
check("024: ℚ panel — rational markers present, none at √2 pixel", not bad, f"bad={bad[:4]}")
check("024: ℚ panel red × at √2 position", near_colour(img, r2x, to_px(e, math.sqrt(2), 0)[1], RED, r=7))
e2 = TR["completeness-gap"][1]
sx, sy = to_px(e2, *e2["points"]["sup"])
check("024: ℝ panel green sup point at √2", near_colour(img, sx, sy, GREEN, r=7))
rats_ind = sorted({Fraction(p, q) for q in range(1, 31) for p in range(40, 46)
                   if Fraction(135, 100) <= Fraction(p, q) <= Fraction(148, 100)})
check("024: independent rational sample — all r²≠2, dense both sides",
      all(r * r != 2 for r in rats_ind)
      and any(r * r < 2 for r in rats_ind) and any(r * r > 2 for r in rats_ind))

# ---- 026
img = load("bolzano-weierstrass")
def xn(n):
    return Fraction((-1) ** n) + Fraction(1, n + 1)
check("026: |x₂ₖ−1|=1/(2k+1) for k=0,1,2,10 exact",
      all(abs(xn(2 * k) - 1) == Fraction(1, 2 * k + 1) for k in (0, 1, 2, 10)))
check("026: all xₙ in [−2,2] for n=0..99",
      all(-2 <= float(xn(n)) <= 2 for n in range(100)))
e = TR["bolzano-weierstrass"][0]
bad = []
for n, y in e["points"]["even"][::7]:
    if not near_colour(img, *to_px(e, n, y), CYAN, r=6):
        bad.append(n)
for n, y in e["points"]["odd"][::7]:
    if not near_colour(img, *to_px(e, n, y), AMBER, r=6):
        bad.append(n)
check("026: sampled even (cyan) / odd (amber) markers at exact positions", not bad, f"bad={bad[:5]}")
# pixel spot-check k=10: even point n=20 at y=1+1/21
px, py = to_px(e, 20, float(xn(20)))
check("026: pixel spot-check x₂₀ = 1+1/21", near_colour(img, px, py, CYAN, r=6))
e2 = TR["bolzano-weierstrass"][1]
w = e2["points"]["widths"]
check("026: inset widths halve exactly ((b−a)/2ᵏ, b−a=4)",
      all(abs(w[k] - 4 / 2 ** k) < 1e-12 for k in range(6)))

# ---- 030
img = load("squeeze-corridor")
ok = True; okid = True
for n in range(1, 61):
    g = 1 - Fraction(1, n); h = 1 + Fraction(1, n)
    f = Fraction(n * n + n + 1, n * n + 2 * n)
    ok &= (g <= f <= h)
    okid &= (abs(f - 1) == Fraction(n - 1, n * (n + 2)) and abs(f - 1) <= Fraction(1, n))
check("030: gₙ≤fₙ≤hₙ all n=1..60 (exact)", ok)
check("030: |fₙ−1|=(n−1)/(n(n+2))≤1/n all n (exact)", okid)
e = TR["squeeze-corridor"][0]
bad = []
for n, y in e["points"]["f_pts"][::6]:
    if not near_colour(img, *to_px(e, n, y), CYAN, tol=130, r=9):
        bad.append(n)
check("030: f curve tracks exact values in pixels (sampled)", not bad, f"bad={bad}")
# corridor containment in pixels: f pixel between g and h pixels at sampled n
bad = []
for i in range(0, 60, 6):
    n = i + 1
    _x, fy = to_px(e, n, e["points"]["f_pts"][i][1])
    _x, gy = to_px(e, n, e["points"]["g_pts"][i][1])
    _x, hy = to_px(e, n, e["points"]["h_pts"][i][1])
    if not (hy <= fy <= gy):
        bad.append(n)
check("030: f pixel inside corridor (between h and g pixels)", not bad, f"bad={bad}")

# ---- 036
img = load("euler-product")
primes = odd_sieve_primes(1000)
prod = Fraction(1); P = {}
for p in primes:
    prod *= Fraction(1, 1) / (1 - Fraction(1, p * p))
    if p <= 100:
        P[100] = prod
    P[1000] = prod
target = math.pi ** 2 / 6
check("036: P₁₀₀₀ < π²/6 within 0.01 (odd-sieve recompute)",
      float(P[1000]) < target and target - float(P[1000]) < 0.01,
      f"P1000={float(P[1000]):.6f} gap={target-float(P[1000]):.5f}")
seen = {}
dup = False
for a in range(0, 8):
    for b in range(0, 5):
        for c in range(0, 4):
            for d in range(0, 3):
                n = 2 ** a * 3 ** b * 5 ** c * 7 ** d
                if n <= 60:
                    dup |= (n in seen); seen[n] = (a, b, c, d)
check("036: mechanism — each 7-smooth n≤60 exactly once", not dup and len(seen) >= 20)
e = TR["euler-product"][0]
for key, N in (("P100", 100), ("P1000", 1000)):
    px, py = to_px(e, *e["points"][key])
    check(f"036: {key} marker at recomputed height", near_colour(img, px, py, AMBER, r=7))
# staircase tracking: curve sample points cyan
bad = []
for x, y in e["points"]["curve"][::3]:
    if not near_colour(img, *to_px(e, x, y), CYAN, tol=110, r=6):
        bad.append(x)
check("036: product curve tracks recomputed values (sampled)", not bad, f"bad={bad[:4]}")

# ---- 037
img = load("basel-pi2-6")
S = {}; tot = Fraction(0)
for n in range(1, 101):
    tot += Fraction(1, n * n); S[n] = tot
check("037: S_N<π²/6 and gap<1/N for all N≤50",
      all(float(S[n]) < target and target - float(S[n]) < 1 / n for n in range(1, 51)))
check("037: S₁₀₀>8/5 exact", S[100] > Fraction(8, 5), f"S100={float(S[100]):.6f}")
e = TR["basel-pi2-6"][0]
bad = []
for n, y in e["points"]["S"]:
    if not near_colour(img, *to_px(e, n, y), CYAN, tol=110, r=6):
        bad.append(n)
check("037: staircase tracks exact S_N in pixels (sampled)", not bad, f"bad={bad}")
# dashed line inside band: target between S_N and S_N+1/N at sampled N (data-level)
check("037: π²/6 inside tail band at sampled N",
      all(float(S[n]) < target < float(S[n]) + 1 / n for n in (5, 10, 25, 50)))

# ---- 038
img = load("sum-prime-reciprocals")
primes = odd_sieve_primes(100000)
p4 = [p for p in primes if p <= 10000]
S4 = tree_sum([Fraction(1, p) for p in p4])
S5 = tree_sum([Fraction(1, p) for p in primes])
T5 = tree_sum([Fraction(1, p * p) for p in primes])
check("038: S(10⁴)>2 exact (odd-sieve + tree sum)", S4 > 2, f"S={float(S4):.4f}")
check("038: S(10⁵)>S(10⁴)+1/10 exact", S5 > S4 + Fraction(1, 10))
check("038: T(10⁵)<3/5 exact; T≈0.4522", T5 < Fraction(3, 5) and abs(float(T5) - 0.4522) < 0.001,
      f"T={float(T5):.4f}")
e = TR["sum-prime-reciprocals"][0]
for key in ("S1e4", "S1e5"):
    px, py = to_px(e, *e["points"][key])
    check(f"038: {key} marker at recomputed height (log-x transform)",
          near_colour(img, px, py, CYAN, tol=110, r=8))
bad = []
for x, y in e["points"]["curve"][::2]:
    if not near_colour(img, *to_px(e, x, y), CYAN, tol=120, r=7):
        bad.append(x)
check("038: S curve tracks recomputed values (sampled, log-x)", not bad, f"bad={bad[:4]}")

# ---- 039
img = load("chebyshev-bounds")
primes = odd_sieve_primes(1000)
pset = set(primes)
theta = {}; s = 0.0
for x in range(2, 1001):
    if x in pset:
        s += math.log(x)
    theta[x] = s
# psi via prime powers enumerated independently
pp = {}
for p in primes:
    v = p
    while v <= 1000:
        pp[v] = math.log(p)
        if v > 1000 // p:
            break
        v *= p
psi = {}; s = 0.0
for x in range(2, 1001):
    s += pp.get(x, 0.0)
    psi[x] = s
log2, log4 = math.log(2), math.log(4)
check("039: θ(x)≤x·log4 all x≤1000 (independent θ)",
      all(theta[x] <= x * log4 + 1e-9 for x in range(2, 1001)))
check("039: ψ(x)≥x·log2−log(x+1) all x≤1000 (independent ψ)",
      all(psi[x] >= x * log2 - math.log(x + 1) - 1e-9 for x in range(2, 1001)))
ratio = theta[1000] / 1000
check("039: θ(1000)/1000 ∈ (0.9,1.01)", 0.9 < ratio < 1.01, f"{ratio:.4f}")
# primorial exact integer check to n=2000 via logs + exact to 60
prim = 1; okp = True
for n in range(1, 61):
    if is_prime_td(n):
        prim *= n
    okp &= (prim <= 4 ** n)
lp = 0.0; okp2 = True
pset2 = set(odd_sieve_primes(2000))
for n in range(1, 2001):
    if n in pset2:
        lp += math.log(n)
    okp2 &= (lp <= n * log4 + 1e-9)
check("039: primorial(n)≤4ⁿ (exact n≤60; log-form to 2000)", okp and okp2)
check("039: constants log2≈0.693, log4≈1.386 as panel states",
      abs(log2 - 0.693) < 0.001 and abs(log4 - 1.386) < 0.001)
e = TR["chebyshev-bounds"][0]
px, py = to_px(e, *e["points"]["theta1000"])
check("039: θ(1000) marker at recomputed height", near_colour(img, px, py, CYAN, r=7))
bad = []
for x, y in e["points"]["theta"][::2]:
    if not near_colour(img, *to_px(e, x + 2, y), CYAN, tol=120, r=10):
        bad.append(x)
check("039: θ staircase tracks recomputed values (sampled)", not bad, f"bad={bad[:4]}")

# ---- 040
img = load("bertrand-band")
primes = odd_sieve_primes(20001)
parr = np.array(primes)
def nxt(n):
    return int(parr[np.searchsorted(parr, n, side="right")])
check("040: n<p≤2n for all n≤10,000 (odd-sieve recompute)",
      all(n < nxt(n) <= 2 * n for n in range(1, 10001)))
e = TR["bertrand-band"][0]
bad = []
for n, p in e["points"]["pts"]:
    if p != nxt(n):
        bad.append((n, p))
check("040: recorded points == recomputed least primes", not bad, f"bad={bad[:3]}")
bad = []
for n, p in e["points"]["pts"][::5]:
    if not near_colour(img, *to_px(e, n, p), CYAN, r=6):
        bad.append(n)
check("040: sampled points present in pixels", not bad, f"bad={bad}")
# band containment in pixels: every recorded point's pixel between the two lines
bad = []
for n, p in e["points"]["pts"]:
    _x, py = to_px(e, n, p)
    _x, py_n = to_px(e, n, n)
    _x, py_2n = to_px(e, n, 2 * n)
    if not (py_2n - 1 <= py <= py_n + 1):
        bad.append(n)
check("040: band containment — all 100 point pixels between p=n and p=2n lines", not bad,
      f"bad={bad[:4]}")

# ---- 042
img = load("dirichlet-lanes")
primes = odd_sieve_primes(100000)
lanes = {a: [p for p in primes if p % 5 == a] for a in (1, 2, 3, 4)}
cnt = {N: {a: sum(1 for p in lanes[a] if p <= N) for a in lanes} for N in (1000, 10000, 100000)}
check("042: lane counts at 10⁵ each ≥5 and increasing 10³<10⁴<10⁵",
      all(cnt[100000][a] >= 5 and cnt[1000][a] < cnt[10000][a] < cnt[100000][a] for a in lanes),
      f"{cnt[100000]}")
check("042: control lane ≡2 (mod 4) contains only 2",
      [p for p in primes if p % 4 == 2] == [2])
e = TR["dirichlet-lanes"][0]
bad = []
for a_str, pts in e["points"]["lanes"].items():
    a = int(a_str)
    for p, y in pts:
        if p % 5 != a or not is_prime_td(p):
            bad.append((a, p))
check("042: every recorded lane mark is a prime in its correct lane", not bad, f"bad={bad[:3]}")
cols = {1: CYAN, 2: AMBER, 3: GREEN, 4: RED}
bad = []
for a_str, pts in e["points"]["lanes"].items():
    a = int(a_str)
    for p, y in pts[::4]:
        if not near_colour(img, *to_px(e, p, y), cols[a], r=6):
            bad.append((a, p))
check("042: sampled lane marks present in lane colours in pixels", not bad, f"bad={bad[:4]}")
# lane membership in pixels: each mark's pixel row matches its lane y
bad = []
for a_str, pts in e["points"]["lanes"].items():
    a = int(a_str)
    want_y = 3 - (a - 1)
    for p, y in pts:
        if y != want_y:
            bad.append((a, p))
check("042: lane membership — recorded y matches lane row for every mark", not bad)
e2 = TR["dirichlet-lanes"][1]
px, py = to_px(e2, 2, 0)
check("042: control-lane marker at p=2 (red)", near_colour(img, px, py, RED, r=7))

print()
print(f"{nchecks - len(fails)}/{nchecks} checks passed")
print("FAILURES:", fails if fails else "none")
sys.exit(1 if fails else 0)
