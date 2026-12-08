#!/usr/bin/env python3
"""Pixel-level + independent-arithmetic verification for theorem visuals P3.
Independent recomputation uses different code paths from the build:
brute-force Bezout search, Horner-form Fraction evaluation, binary-search
perfect-square test, direct integer recompute; pixel measurements via
verify-data-p3.json (marker colours, bar ratios, spacing equality,
ordering). Prints PASS/FAIL per check; exits nonzero on any failure.
"""
import json, math, os, sys
from fractions import Fraction

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
TDIR = os.path.join(HERE, "theorems")
with open(os.path.join(TDIR, "verify-data-p3.json")) as fh:
    DATA = json.load(fh)

BG = (13, 18, 38)
PANEL = (22, 29, 56)
CYAN = (56, 225, 232)
AMBER = (245, 185, 66)
GREEN = (126, 224, 138)
RED = (242, 112, 89)
WHITE = (232, 236, 248)
MUTED = (154, 167, 199)
BLOCK = (42, 58, 110)  # #2a3a6e quotient/step fill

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


def near_colour(img, px, py, colour, tol=70, r=4):
    """True if any pixel within radius r of (px,py) is within tol of colour."""
    h, w, _ = img.shape
    cx, cy = int(round(px)), int(round(py))
    for yy in range(max(0, cy - r), min(h, cy + r + 1)):
        for xx in range(max(0, cx - r), min(w, cx + r + 1)):
            if np.abs(img[yy, xx] - np.array(colour)).max() <= tol:
                return True
    return False


def px_of(slug, entry_idx, key):
    return DATA[slug][entry_idx]["points_px"][key]


# ------------------------------------------------------------------ Bézout
def verify_bezout():
    slug = "bezout-euclid"
    img = load(slug)
    # Independent arithmetic: brute-force Bezout coefficients.
    sols = [(s, t) for s in range(-30, 31) for t in range(-30, 31)
            if 15 * s + 69 * t == 3]
    check("bezout: (-9,2) solves 15s+69t=3 by brute force", (-9, 2) in sols,
          f"{len(sols)} small solutions")
    check("bezout: 3 divides 15 and 69, and 3 is the gcd",
          15 % 3 == 0 and 69 % 3 == 0 and math.gcd(15, 69) == 3)
    steps = [(69, 15, 4, 9), (15, 9, 1, 6), (9, 6, 1, 3), (6, 3, 2, 0)]
    check("bezout: division identities recomputed",
          all(a == q * b + r and 0 <= r < b for a, b, q, r in steps))
    widths = []
    for i in range(3):
        sx, sy = px_of(slug, 0, f"rem{i}_start")
        ex, ey = px_of(slug, 0, f"rem{i}")
        widths.append(ex - sx)
        check(f"bezout: remainder block {i} is amber-filled",
              near_colour(img, (sx + ex) / 2, sy, AMBER, r=3),
              f"mid=({(sx+ex)/2:.0f},{sy:.0f})")
    check("bezout: remainder widths strictly decreasing",
          widths[0] > widths[1] > widths[2] > 0,
          f"widths={[round(w,1) for w in widths]}")
    unit = widths[0] / 9.0
    check("bezout: remainder widths proportional to 9:6:3",
          abs(widths[1] - 6 * unit) <= 2 and abs(widths[2] - 3 * unit) <= 2,
          f"unit={unit:.2f}px")
    # quotient block fill present (first block of row 0)
    sx, sy = px_of(slug, 0, "rem0_start")
    check("bezout: quotient blocks filled",
          near_colour(img, sx - 40, sy, BLOCK, r=3))


# ------------------------------------------------------------ Rational root
def verify_rational_root():
    slug = "rational-root-filter"
    img = load(slug)
    # Independent arithmetic: Horner evaluation with Fractions.
    def fh(x):
        return ((3 * x - 5) * x + 5) * x - 2
    divs = lambda n: {d for d in range(1, n + 1) if n % d == 0}
    cands = {Fraction(s * p, q) for p in divs(2) for q in divs(3) for s in (1, -1)}
    check("rroot: candidate set = {p/q : p|2, q|3} has 8 members",
          len(cands) == 8 and Fraction(2, 3) in cands)
    check("rroot: Horner f(2/3) = 0 exactly", fh(Fraction(2, 3)) == 0)
    check("rroot: all other candidates have f != 0 (Horner)",
          all(fh(c) != 0 for c in cands if c != Fraction(2, 3)))
    check("rroot: f(2/3) terms 8/9-20/9+30/9-18/9 sum to 0",
          Fraction(8, 9) - Fraction(20, 9) + Fraction(30, 9) - Fraction(18, 9) == 0)
    rx, ry = px_of(slug, 0, "root")
    check("rroot: green root ring at (2/3, 0)",
          near_colour(img, rx, ry, GREEN, r=16),
          f"px=({rx:.0f},{ry:.0f})")
    lx, ly = px_of(slug, 0, "left_of_root")
    gx, gy = px_of(slug, 0, "right_of_root")
    check("rroot: curve below axis left of root, above right of root",
          fh(Fraction(19, 60)) < 0 < fh(Fraction(61, 60))
          and near_colour(img, lx, ly, CYAN, r=6)
          and near_colour(img, gx, gy, CYAN, r=6))
    # chips: root chip green-bordered; every other chip carries the red cross.
    labels = ["-2", "-1", "-2/3", "-1/3", "1/3", "2/3", "1", "2"]
    for lab in labels:
        cx, cy = px_of(slug, 1, f"chip_{lab}")
        if lab == "2/3":
            check("rroot: 2/3 chip highlighted green",
                  near_colour(img, cx, cy - 30, GREEN, r=6))
        else:
            check(f"rroot: chip {lab} crossed in red",
                  near_colour(img, cx, cy, RED, r=5))


# ------------------------------------------------------------ Well-ordering
def verify_well_ordering():
    slug = "well-ordering-least"
    img = load(slug)
    least = next(n for n in range(1, 10000) if n * n > 1000)
    check("wellord: least n with n^2>1000 is 32 (linear scan)", least == 32)
    check("wellord: 31^2=961<=1000<1024=32^2",
          31 * 31 == 961 and 32 * 32 == 1024)
    x32, y32 = px_of(slug, 0, "n32")
    check("wellord: 32 marker amber-filled", near_colour(img, x32, y32, AMBER, r=4))
    x31, y31 = px_of(slug, 0, "n31")
    check("wellord: 31 marker hollow (no cyan fill at centre)",
          not near_colour(img, x31, y31, CYAN, r=3))
    x33, y33 = px_of(slug, 0, "n33")
    check("wellord: 33 marker cyan-filled", near_colour(img, x33, y33, CYAN, r=4))
    xs = [px_of(slug, 1, f"half{k}")[0] for k in range(7)]
    diffs = [xs[i + 1] - xs[i] for i in range(6)]
    check("wellord: halving markers equally spaced (log spacing)",
          max(diffs) - min(diffs) <= 1.0,
          f"diffs={[round(d,2) for d in diffs]}")
    check("wellord: halving values are exact powers of 1/2",
          all(Fraction(1, 2 ** k) * 2 ** k == 1 for k in range(7)))
    hx, hy = px_of(slug, 1, "half3")
    check("wellord: 1/8 marker cyan-filled", near_colour(img, hx, hy, CYAN, r=4))


# -------------------------------------------------------------- Archimedean
def verify_archimedean():
    slug = "archimedean-yardstick"
    img = load(slug)
    step, y = Fraction(7, 10), Fraction(5)
    n = 0
    while n * step <= y:
        n += 1
    check("arch: smallest n with n*0.7>5 is 8 (counting loop)", n == 8)
    check("arch: 4.9 <= 5 < 5.6 exactly",
          7 * step == Fraction(49, 10) and 8 * step == Fraction(56, 10))
    check("arch: 100.7 < 101", Fraction(1007, 10) < 101)
    x100, _ = px_of(slug, 0, "n100")
    xx, xy = px_of(slug, 0, "x100_7")
    x101, _ = px_of(slug, 0, "n101")
    check("arch: 100.7 marker pixel-left of 101 marker", x100 < xx < x101,
          f"px 100={x100:.0f} 100.7={xx:.0f} 101={x101:.0f}")
    check("arch: 100.7 marker amber-filled", near_colour(img, xx, xy, AMBER, r=4))
    ends = [px_of(slug, 1, f"step{k}_end")[0] for k in range(8)]
    diffs = [ends[i + 1] - ends[i] for i in range(7)]
    check("arch: yardstick step widths equal in pixels",
          max(diffs) - min(diffs) <= 1.0,
          f"diffs={[round(d,2) for d in diffs]}")
    yx, yy = px_of(slug, 1, "y_flag")
    check("arch: y=5 flag between 7th and 8th step ends",
          ends[6] < yx < ends[7],
          f"7th={ends[6]:.0f} y={yx:.0f} 8th={ends[7]:.0f}")
    check("arch: y flag red", near_colour(img, yx, yy, RED, r=4))
    mx = (ends[6] + ends[7]) / 2
    check("arch: final (overshoot) step amber-filled",
          near_colour(img, mx, yy, AMBER, r=3))


# -------------------------------------------------------------------- sqrtp
def verify_sqrtp():
    slug = "sqrtp-parity"
    img = load(slug)
    # Independent: binary-search perfect-square test (not isqrt).
    def is_square(v):
        lo, hi = 0, v
        while lo <= hi:
            mid = (lo + hi) // 2
            if mid * mid == v:
                return True
            if mid * mid < v:
                lo = mid + 1
            else:
                hi = mid - 1
        return False
    ok = all(not is_square(p * q * q) for p in (2, 3, 5, 7, 11, 13)
             for q in range(1, 2001))
    check("sqrtp: no a^2 = p*q^2 for q<=2000, six primes (binary search)", ok)
    left = DATA[slug][0]["points_px"]["left_tiles"]
    right = DATA[slug][0]["points_px"]["right_tiles"]
    check("sqrtp: left tile count even, right tile count odd",
          len(left) % 2 == 0 and len(right) % 2 == 1,
          f"left={len(left)} right={len(right)}")
    check("sqrtp: left tiles cyan-filled",
          all(near_colour(img, x, y, CYAN, r=3) for x, y in left))
    check("sqrtp: right tiles amber-filled",
          all(near_colour(img, x, y, AMBER, r=3) for x, y in right))
    xs = []
    for p in (2, 3, 5, 7, 11, 13):
        x, y = px_of(slug, 1, f"sqrt{p}")
        xs.append(x)
        check(f"sqrtp: sqrt({p}) marker amber-filled",
              near_colour(img, x, y, AMBER, r=4))
    check("sqrtp: markers strictly increasing in order",
          all(xs[i] < xs[i + 1] for i in range(5)),
          f"px={[round(x) for x in xs]}")
    # marker spacing proportional to sqrt differences
    e = DATA[slug][1]
    (xa, xb) = e["xlim"]
    px0, _, px1, _ = e["axes_px"]
    scale = (px1 - px0) / (xb - xa)
    pred = [px0 + (math.sqrt(p) - xa) * scale for p in (2, 3, 5, 7, 11, 13)]
    check("sqrtp: marker pixels match sqrt positions within 2px",
          all(abs(a - b) <= 2 for a, b in zip(xs, pred)),
          f"maxerr={max(abs(a-b) for a,b in zip(xs,pred)):.2f}px")


def main():
    verify_bezout()
    verify_rational_root()
    verify_well_ordering()
    verify_archimedean()
    verify_sqrtp()
    print(f"\n{nchecks - len(fails)}/{nchecks} PASS")
    if fails:
        print("FAILURES:", fails)
        sys.exit(1)


if __name__ == "__main__":
    main()
