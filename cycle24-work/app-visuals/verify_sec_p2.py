#!/usr/bin/env python3
"""Pixel-level verification for MATHNET section visuals P2 (SEC-VIS-02/03/09).

Uses verify-data-sec-p2.json transforms (axes pixel bbox + limits + recorded
geometry) to locate drawn features in the PNGs and measure them:
- SEC02: layer order top-to-bottom by colour-band y-positions; gate bracket
  spans exactly the L1-L3 bands; amber branch present.
- SEC03: five steps ascending left-to-right with strictly increasing heights.
- SEC09: pipeline three stages left-to-right with arrows between them.
Also checks 1920x1080 size and that key colour bands remain distinguishable
when downscaled to 390px card width (professional-bar legibility proxy).
Prints PASS/FAIL per check; exit 1 on any failure.
"""
import json, os, sys
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, "verify-data-sec-p2.json")) as fh:
    DATA = json.load(fh)
TR = DATA["transforms"]

fails = []


def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}")
    if not ok:
        fails.append(name)


def load(slug):
    return np.asarray(Image.open(os.path.join(HERE, f"{slug}.png")).convert("RGB")).astype(int)


def hex_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def to_px(entry, x, y):
    x0, y0, x1, y1 = entry["axes_px"]
    (xa, xb), (ya, yb) = entry["xlim"], entry["ylim"]
    px = x0 + (x - xa) / (xb - xa) * (x1 - x0)
    py = y0 + (yb - y) / (yb - ya) * (y1 - y0)
    return px, py


def sample(img, px, py, r=2):
    px, py = int(round(px)), int(round(py))
    sub = img[max(0, py - r):py + r + 1, max(0, px - r):px + r + 1]
    return sub.reshape(-1, 3).mean(axis=0)


def colour_dist(a, b):
    return float(np.abs(np.array(a, dtype=float) - np.array(b, dtype=float)).sum())


def near_colour(img, px, py, colour, tol=60, r=4):
    px, py = int(round(px)), int(round(py))
    sub = img[max(0, py - r):py + r + 1, max(0, px - r):px + r + 1]
    d = np.abs(sub - np.array(colour)).sum(axis=2)
    return bool((d < tol).any())


def nearest_in_window(img, px, py, colours, r=2):
    """Best (min) distance to each colour over a small window; returns
    (argmin index, min distance for that colour). Used at 390px scale,
    where resampling blends edges but band centres stay identifiable."""
    px, py = int(round(px)), int(round(py))
    sub = img[max(0, py - r):py + r + 1, max(0, px - r):px + r + 1].reshape(-1, 3)
    mins = [float(np.abs(sub - np.array(c)).sum(axis=1).min()) for c in colours]
    k = int(np.argmin(mins))
    return k, mins[k]


# ---------------------------------------------------------------- SEC02
img = load("sec-vis-02")
check("SEC02: image is 1920x1080", img.shape[1] == 1920 and img.shape[0] == 1080,
      f"{img.shape[1]}x{img.shape[0]}")
e = TR["sec-vis-02"]
layers = e["geometry"]["layers"]
pys, dists = [], []
for lay in layers:
    px, py = to_px(e, *lay["stripe_centre"])
    got = sample(img, px, py, r=2)
    d = colour_dist(got, hex_rgb(lay["colour"]))
    dists.append(d)
    pys.append(py)
    check(f"SEC02: {lay['id']} stripe colour at recorded centre", d < 45,
          f"dist {d:.0f} at ({px:.0f},{py:.0f})")
check("SEC02: layer order top-to-bottom L1..L6 (image y increasing)",
      all(pys[i] < pys[i + 1] for i in range(5)),
      "py=" + ",".join(f"{p:.0f}" for p in pys))
# each band's sampled colour is nearest to its own layer colour (order by colour)
expected = [hex_rgb(l["colour"]) for l in layers]
nearest_ok = True
for i, lay in enumerate(layers):
    px, py = to_px(e, *lay["stripe_centre"])
    got = sample(img, px, py, r=2)
    ds = [colour_dist(got, c) for c in expected]
    if int(np.argmin(ds)) != i:
        nearest_ok = False
check("SEC02: each colour band identifies its own layer (nearest-colour)", nearest_ok)

br = e["geometry"]["bracket"]
bx_px, _ = to_px(e, br["x"], 0)
_, py_top = to_px(e, br["x"], br["y1"])
_, py_bot = to_px(e, br["x"], br["y0"])
col = img[:, int(round(bx_px)) - 2:int(round(bx_px)) + 3]
cyan_rows = np.where((np.abs(col - np.array(hex_rgb(br["colour"]))).sum(axis=2) < 90).any(axis=1))[0]
check("SEC02: gate bracket vertical line drawn", len(cyan_rows) > 200,
      f"{len(cyan_rows)} cyan rows in bracket column")
if len(cyan_rows):
    b_top, b_bot = int(cyan_rows.min()), int(cyan_rows.max())
    check("SEC02: bracket top = L1 band top", abs(b_top - py_top) <= 4,
          f"bracket {b_top} vs L1 top {py_top:.0f}")
    check("SEC02: bracket bottom = L3 band bottom", abs(b_bot - py_bot) <= 4,
          f"bracket {b_bot} vs L3 bottom {py_bot:.0f}")
    _, l4_centre_py = to_px(e, *layers[3]["stripe_centre"])
    check("SEC02: bracket stops above L4 (covers exactly L1-L3)",
          b_bot < l4_centre_py - 20, f"bracket bottom {b_bot}, L4 centre {l4_centre_py:.0f}")
    # bracket continuous between its ends (no large gaps)
    span = cyan_rows[(cyan_rows >= b_top) & (cyan_rows <= b_bot)]
    gaps = np.diff(span)
    check("SEC02: bracket continuous (max gap <= 3px)", len(gaps) and gaps.max() <= 3,
          f"max gap {int(gaps.max()) if len(gaps) else 'n/a'}")
ar = e["geometry"]["amber_rect"]
ax0, ay1 = to_px(e, ar[0], ar[3])
ax1, ay0 = to_px(e, ar[2], ar[1])
sub = img[int(ay1):int(ay0), int(ax0):int(ax1)]
amber_n = int((np.abs(sub - np.array(hex_rgb("#f5b942"))).sum(axis=2) < 90).sum())
check("SEC02: amber branch panel present (amber pixels)", amber_n > 1500, f"{amber_n} px")

# 390px legibility proxy: downscale, stripe colours still nearest-correct
small = np.asarray(Image.open(os.path.join(HERE, "sec-vis-02.png")).convert("RGB")
                   .resize((390, 219))).astype(int)
scale_x, scale_y = 390 / 1920, 219 / 1080
ok390 = True
for i, lay in enumerate(layers):
    px, py = to_px(e, *lay["stripe_centre"])
    k, d = nearest_in_window(small, px * scale_x, py * scale_y, expected, r=2)
    if k != i or d > 90:
        ok390 = False
check("SEC02: layer bands still distinguishable at 390px width", ok390)

# ---------------------------------------------------------------- SEC03
img = load("sec-vis-03")
check("SEC03: image is 1920x1080", img.shape[1] == 1920 and img.shape[0] == 1080,
      f"{img.shape[1]}x{img.shape[0]}")
e = TR["sec-vis-03"]
steps = e["geometry"]["steps"]
check("SEC03: five steps recorded", len(steps) == 5, f"{len(steps)}")
centres_px, tops_px, heights_px = [], [], []
for i, st in enumerate(steps):
    px, py = to_px(e, *st["bar_centre"])
    got = sample(img, px, py, r=2)
    d = colour_dist(got, hex_rgb(st["colour"]))
    check(f"SEC03: step {i} top-bar colour ('{st['label']}')", d < 45, f"dist {d:.0f}")
    centres_px.append(px)
    _, py_top = to_px(e, st["x"][0], st["top"])
    _, py_bot = to_px(e, st["x"][0], st["bottom"])
    tops_px.append(py_top)
    heights_px.append(py_bot - py_top)
check("SEC03: steps left-to-right (bar x increasing)",
      all(centres_px[i] < centres_px[i + 1] for i in range(4)),
      "x=" + ",".join(f"{c:.0f}" for c in centres_px))
check("SEC03: step tops ascend (image y decreasing)",
      all(tops_px[i] > tops_px[i + 1] for i in range(4)),
      "top y=" + ",".join(f"{t:.0f}" for t in tops_px))
check("SEC03: step heights strictly increase",
      all(heights_px[i] < heights_px[i + 1] for i in range(4)),
      "h=" + ",".join(f"{h:.0f}" for h in heights_px))
# pixel-measured bar rows: scan a window around each recorded bar centre
# (step 0's muted bar colour also appears in header text, so the search is
# local to the bar, as a human measurer would locate the feature first).
meas_rows, meas_err = [], []
for st in steps:
    px, py = to_px(e, *st["bar_centre"])
    lo, hi = int(py) - 10, int(py) + 11
    col = img[lo:hi, int(round(px)) - 2:int(round(px)) + 3]
    rows = np.where((np.abs(col - np.array(hex_rgb(st["colour"]))).sum(axis=2) < 80).any(axis=1))[0]
    if len(rows):
        centre = float(rows.mean()) + lo
        meas_rows.append(centre)
        meas_err.append(abs(centre - py))
    else:
        meas_rows.append(None)
        meas_err.append(999.0)
check("SEC03: pixel-measured bar rows ascend left-to-right (<=4px from recorded)",
      all(v is not None for v in meas_rows)
      and all(meas_rows[i] > meas_rows[i + 1] for i in range(4))
      and max(meas_err) <= 4,
      f"measured rows {[round(v) if v is not None else None for v in meas_rows]}, "
      f"max err {max(meas_err):.1f}px")
rr = e["geometry"]["ribbon_rect"]
rx0, ry1 = to_px(e, rr[0], rr[3])
rx1, ry0 = to_px(e, rr[2], rr[1])
sub = img[int(ry1):int(ry0), int(rx0):int(rx1)]
cyan_n = int((np.abs(sub - np.array(hex_rgb("#38e1e8"))).sum(axis=2) < 90).sum())
check("SEC03: Guided Paths ribbon present (route dots drawn)", cyan_n > 200, f"{cyan_n} px")
small = np.asarray(Image.open(os.path.join(HERE, "sec-vis-03.png")).convert("RGB")
                   .resize((390, 219))).astype(int)
ok390 = True
step_cols = [hex_rgb(s["colour"]) for s in steps]
for i, st in enumerate(steps):
    px, py = to_px(e, *st["bar_centre"])
    k, d = nearest_in_window(small, px * scale_x, py * scale_y, step_cols, r=2)
    if k != i or d > 90:
        ok390 = False
check("SEC03: step bars still distinguishable at 390px width", ok390)

# ---------------------------------------------------------------- SEC09
img = load("sec-vis-09")
check("SEC09: image is 1920x1080", img.shape[1] == 1920 and img.shape[0] == 1080,
      f"{img.shape[1]}x{img.shape[0]}")
e = TR["sec-vis-09"]
cards = e["geometry"]["cards"]
check("SEC09: three pipeline stages recorded", len(cards) == 3, f"{len(cards)}")
card_xs = []
for i, card in enumerate(cards):
    px, py = to_px(e, *card["bar_centre"])
    got = sample(img, px, py, r=2)
    d = colour_dist(got, hex_rgb(card["accent"]))
    check(f"SEC09: stage {i + 1} accent bar ('{card['stage'][:28]}...')", d < 45,
          f"dist {d:.0f} at ({px:.0f},{py:.0f})")
    card_xs.append(px)
    # card body present: panel fill near card centre offset (avoid icon/text)
    cx, cy = to_px(e, card["x"][0] + 2.0, card["y"][0] + 2.0)
    check(f"SEC09: stage {i + 1} card body drawn", near_colour(img, cx, cy, (22, 29, 56),
                                                              tol=70, r=5))
check("SEC09: stages left-to-right (accent x increasing)",
      all(card_xs[i] < card_xs[i + 1] for i in range(2)),
      "x=" + ",".join(f"{c:.0f}" for c in card_xs))
for i, mid in enumerate(e["geometry"]["arrows"]):
    px, py = to_px(e, *mid)
    check(f"SEC09: arrow {i + 1} between stages present",
          near_colour(img, px, py, hex_rgb("#38e1e8"), tol=90, r=7),
          f"at ({px:.0f},{py:.0f})")
sr = e["geometry"]["side_rect"]
sx0, sy1 = to_px(e, sr[0], sr[3])
sx1, sy0 = to_px(e, sr[2], sr[1])
sub = img[int(sy1):int(sy0), int(sx0):int(sx1)]
amber_n = int((np.abs(sub - np.array(hex_rgb("#f5b942"))).sum(axis=2) < 90).sum())
check("SEC09: ownership side-note panel present (amber pixels)", amber_n > 1000,
      f"{amber_n} px")
small = np.asarray(Image.open(os.path.join(HERE, "sec-vis-09.png")).convert("RGB")
                   .resize((390, 219))).astype(int)
ok390 = True
card_cols = [hex_rgb(c["accent"]) for c in cards]
for i, card in enumerate(cards):
    px, py = to_px(e, *card["bar_centre"])
    k, d = nearest_in_window(small, px * scale_x, py * scale_y, card_cols, r=2)
    if k != i or d > 90:
        ok390 = False
check("SEC09: stage accents still distinguishable at 390px width", ok390)

print()
print("FAILURES:", fails if fails else "none")
sys.exit(1 if fails else 0)
