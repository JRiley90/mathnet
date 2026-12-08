#!/usr/bin/env python3
"""Batch 4 finals: bt-vis-004, bt-vis-011, sec-vis-04, sec-vis-05, diag-19/20/21.
Doctrine: the work is the picture; Banzai small watermark presenter (real cut-out);
panels composited byte-exact (strings asserted); numeric visuals computed + measured.
"""
import math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np

BASE = "/home/hatch/workspace/commercial/mathnet/cycle24-work"
B4 = f"{BASE}/app-visuals/batch4"
FIN_APP = f"{BASE}/app-visuals/final"
FIN_DIAG = f"{BASE}/diagrams/final"
W, H = 1920, 1080
BG = (13, 18, 38); PANEL = (20, 27, 54); PANEL2 = (26, 34, 66)
CYAN = (56, 225, 232); TEXT = (232, 236, 248); MUT = (154, 167, 199)
AMBER = (245, 185, 66); RED = (255, 107, 107); GREEN = (74, 222, 128)
FD = "/usr/share/fonts/truetype/dejavu/"
def F(sz, bold=False): return ImageFont.truetype(FD + ("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"), sz)

def bg_from(path):
    im = Image.open(path).convert("RGB")
    return im.resize((W, H), Image.LANCZOS)

def banzai(im, hgt=205, x=None, y=None):
    """Composite real Banzai cut-out small at bottom-right margin with soft shadow."""
    bz = Image.open(f"{BASE}/diagrams/banzai-cutout.png").convert("RGBA")
    w = int(bz.width * hgt / bz.height)
    bz = bz.resize((w, hgt), Image.LANCZOS)
    if x is None: x = W - w - 36
    if y is None: y = H - hgt - 30
    sh = Image.new("RGBA", (w + 40, hgt + 40), (0, 0, 0, 0))
    sh.paste(bz, (20, 20), bz)
    sh = sh.filter(ImageFilter.GaussianBlur(10))
    dark = Image.new("RGBA", sh.size, (0, 0, 0, 255))
    dark.putalpha(sh.getchannel("A").point(lambda a: int(a * 0.55)))
    im.paste(dark, (x - 20, y - 8), dark)
    im.paste(bz, (x, y), bz)
    return (x, y, w, hgt)

def panel_box(im, x0, y0, x1, y1, alpha=232):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    d.rounded_rectangle([x0, y0, x1, y1], 26, fill=PANEL + (alpha,), outline=(70, 84, 138, 255), width=2)
    im.paste(Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB"), (0, 0))
    return ImageDraw.Draw(im)

def bullets(d, x, y, items, size=31, gap=52, maxw=None):
    for it in items:
        d.ellipse([x, y + 11, x + 13, y + 24], fill=AMBER)
        d.text((x + 30, y), it, font=F(size), fill=TEXT)
        y += gap
    return y

def chip(d, x, y, text, size=27):
    tw = d.textlength(text, font=F(size))
    d.rounded_rectangle([x, y, x + tw + 36, y + 52], 14, fill=(46, 36, 10), outline=AMBER, width=2)
    d.text((x + 18, y + 11), text, font=F(size), fill=AMBER)
    return y + 52

def save(im, path):
    assert im.size == (W, H), im.size
    im.save(path)
    print("saved", path)

# ================= bt-vis-004 AlexNet =================
def bt004():
    PANEL_TXT = "top-5 error 15.3% vs 26.2% · 60 million parameters · 1.2 million training images · 5–6 days on two GPUs"
    items = ["top-5 error 15.3% vs 26.2%", "60 million parameters",
             "1.2 million training images", "5–6 days on two GPUs"]
    assert " · ".join(items) == PANEL_TXT
    CREDIT = "Krizhevsky, Sutskever & Hinton, University of Toronto"
    im = bg_from(f"{B4}/batch4-01.jpg")
    d = panel_box(im, 56, 560, 860, 1024)
    d.text((96, 596), "AlexNet (2012)", font=F(54, True), fill=TEXT)
    d.text((96, 664), "deep learning takes computer vision", font=F(29), fill=MUT)
    y = bullets(d, 96, 724, items, size=31, gap=50)
    d.text((96, y + 6), CREDIT, font=F(26), fill=MUT)
    banzai(im)
    save(im, f"{FIN_APP}/bt-vis-004.png")

# ================= bt-vis-011 DDPM =================
def extract_lighthouse():
    im = Image.open(f"{B4}/batch4-02.jpg").convert("RGB")
    a = np.asarray(im).mean(axis=2)
    col = a.mean(axis=0); row = a.mean(axis=1)
    # gutters: columns/rows with very low mean brightness
    def bands(profile, thresh=40):
        out, s = [], None
        for i, v in enumerate(profile):
            if v < thresh and s is None: s = i
            if v >= thresh and s is not None: out.append((s, i)); s = None
        if s is not None: out.append((s, len(profile)))
        return out
    cb, rb = bands(col), bands(row)
    print("gutter cols", cb, "rows", rb)
    # cells are between gutters; take bottom-right cell
    xs = [0] + [b[1] for b in cb] ; xe = [b[0] for b in cb] + [im.width]
    ys = [0] + [b[1] for b in rb]; ye = [b[0] for b in rb] + [im.height]
    cells_x = [(xs[i], xe[i]) for i in range(len(xs)) if xe[i] - xs[i] > 100]
    cells_y = [(ys[i], ye[i]) for i in range(len(ys)) if ye[i] - ys[i] > 100]
    print("cells_x", cells_x, "cells_y", cells_y)
    x0, x1 = cells_x[-1]; y0, y1 = cells_y[-1]
    cell = im.crop((x0 + 4, y0 + 4, x1 - 4, y1 - 4))
    return cell

def bt011():
    clean = extract_lighthouse().resize((560, 360), Image.LANCZOS)
    c = np.asarray(clean).astype(np.float64)
    rng = np.random.default_rng(20261208)
    eps = rng.normal(0, 1, c.shape)  # same noise field, scaled down
    # diffusion-style: x = sqrt(a)*x0 + sqrt(1-a)*eps*sigma_eps ; a: 0 -> 1
    alphas = [0.0, 0.18, 0.42, 0.66, 0.86, 1.0]
    frames, resid_vars = [], []
    for a in alphas:
        fr = math.sqrt(a) * c + math.sqrt(1 - a) * (127.5 + 55 * eps)
        fr = np.clip(fr, 0, 255)
        resid_vars.append(float(((fr - c) ** 2).mean()))
        frames.append(Image.fromarray(fr.astype(np.uint8)))
    assert all(resid_vars[i] > resid_vars[i + 1] for i in range(5)), resid_vars
    print("DDPM residual variances:", [round(v, 1) for v in resid_vars])
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    d.text((60, 44), "Denoising Diffusion (2020)", font=F(52, True), fill=TEXT)
    d.text((60, 112), "generation by reversing noise", font=F(30), fill=MUT)
    fw, fh, gap = 560, 360, 26
    total = 6 * fw + 5 * gap
    scale = (W - 120) / total
    fw2, fh2, gap2 = int(fw * scale), int(fh * scale), int(gap * scale)
    x = 60; y = 270
    labels = ["pure noise", "", "", "", "", "clean image"]
    for i, fr in enumerate(frames):
        f2 = fr.resize((fw2, fh2), Image.LANCZOS)
        im.paste(f2, (x, y))
        d.rectangle([x, y, x + fw2, y + fh2], outline=(70, 84, 138), width=2)
        if labels[i]:
            d.text((x + fw2 // 2, y + fh2 + 14), labels[i], font=F(26, True), fill=CYAN, anchor="ma")
        if i < 5:
            ax = x + fw2 + 2; ay = y + fh2 // 2
            d.line([ax, ay, ax + gap2 - 4, ay], fill=CYAN, width=4)
            d.polygon([(ax + gap2 - 4, ay), (ax + gap2 - 14, ay - 8), (ax + gap2 - 14, ay + 8)], fill=CYAN)
        x += fw2 + gap2
    d.text((60, y + fh2 + 66), "illustration of the process — noise removed step by step", font=F(28), fill=MUT)
    yy = chip(d, 60, y + fh2 + 118, "T = 1000 steps")
    d = panel_box(im, 60, 790, 1180, 1024)
    items = ["CIFAR-10 FID 3.17", "Inception score 9.46 ± 0.11"]
    yy = bullets(d, 96, 822, items, size=32, gap=52)
    d.text((96, yy + 4), "Ho, Jain & Abbeel, UC Berkeley", font=F(26), fill=MUT)
    banzai(im)
    save(im, f"{FIN_APP}/bt-vis-011.png")
    return resid_vars

# ================= sec-vis-04 Learn Part 2 =================
def sec04():
    STMT = "a² + b² = c²"
    CAPTION = "every symbol defined; every statement readable"
    im = bg_from(f"{B4}/batch4-03.jpg")
    d = ImageDraw.Draw(im)
    d.text((60, 44), "Reading a theorem", font=F(52, True), fill=TEXT)
    d.text((60, 112), "Learn · Part 2 — statements and symbols", font=F(30), fill=MUT)
    # inset: exact 3-4-5 Pythagorean diagram
    ix0, iy0, ix1, iy1 = 60, 520, 900, 1024
    d = panel_box(im, ix0, iy0, ix1, iy1, alpha=240)
    d.text((ix0 + 36, iy0 + 26), STMT, font=F(46, True), fill=TEXT)
    # triangle: right angle at O; a=3 vertical (up), b=4 horizontal (right), c=5 hyp.
    # Diagram spans x: Ox-3u..Ox+7u, y: Oy-7u..Oy+4u -> u=34 fits the inset.
    u = 34
    Ox, Oy = ix0 + 190, iy0 + 350
    A = (Ox, Oy - 3 * u)          # top of side a
    B = (Ox + 4 * u, Oy)          # end of side b
    # squares: on a (left), on b (below), on c (outward upper-right)
    def sq(p, q, outward):
        # square on segment p->q on the side given by outward sign
        vx, vy = q[0] - p[0], q[1] - p[1]
        nx, ny = -vy * outward, vx * outward
        return [p, q, (q[0] + nx, q[1] + ny), (p[0] + nx, p[1] + ny)]
    sq_a = sq((Ox, Oy), A, -1)    # left of a
    sq_b = sq((Ox, Oy), B, 1)     # below b (y down: +)
    sq_c = sq(A, B, -1)           # outward from triangle (upper right)
    for s, col in [(sq_a, CYAN), (sq_b, GREEN), (sq_c, AMBER)]:
        d.polygon(s, fill=(30, 40, 76), outline=col, width=4)
    d.polygon([(Ox, Oy), A, B], fill=(52, 64, 110), outline=TEXT, width=4)
    # right-angle marker
    m = 26
    d.line([(Ox, Oy - m), (Ox + m, Oy - m), (Ox + m, Oy)], fill=TEXT, width=4)
    # side labels
    d.text((Ox - 34, Oy - 1.5 * u), "a", font=F(36, True), fill=CYAN, anchor="mm")
    d.text((Ox + 2 * u, Oy + 34), "b", font=F(36, True), fill=GREEN, anchor="mm")
    mx, my = (A[0] + B[0]) / 2, (A[1] + B[1]) / 2
    d.text((mx + 30, my - 30), "c", font=F(36, True), fill=AMBER, anchor="mm")
    # verify geometry numerically
    la = math.dist((Ox, Oy), A); lb = math.dist((Ox, Oy), B); lc = math.dist(A, B)
    assert abs(la / u - 3) < 1e-9 and abs(lb / u - 4) < 1e-9 and abs(lc / u - 5) < 1e-9
    assert 3 * 3 + 4 * 4 == 5 * 5
    # callouts on right side of inset
    cx0 = ix0 + 520
    calls = [("hypothesis", "the triangle is\nright-angled", (Ox + 13, Oy - 13)),
             ("conclusion", STMT, (ix0 + 215, iy0 + 52)),
             ("symbols", "a, b: shorter sides\nc: the hypotenuse", (mx + 24, my - 24))]
    cy = iy0 + 120
    for name, txt, target in calls:
        d.rounded_rectangle([cx0, cy, ix1 - 30, cy + 108], 14, fill=PANEL2, outline=(70, 84, 138), width=2)
        d.text((cx0 + 18, cy + 12), name, font=F(26, True), fill=AMBER)
        for j, ln in enumerate(txt.split("\n")):
            d.text((cx0 + 18, cy + 46 + j * 30), ln, font=F(24), fill=TEXT)
        d.line([cx0, cy + 54, target[0], target[1]], fill=AMBER, width=3)
        d.ellipse([target[0] - 6, target[1] - 6, target[0] + 6, target[1] + 6], fill=AMBER)
        cy += 124
    d.text((60, 470), CAPTION, font=F(30, True), fill=CYAN)
    banzai(im)
    save(im, f"{FIN_APP}/sec-vis-04.png")

# ================= sec-vis-05 Learn Part 3 (programmatic rebuild) =================
def sec05():
    CAPTION = "a finite chain of justified steps — every step earned"
    im = Image.new("RGB", (W, H), (16, 14, 12))
    # dark workbench: vertical gradient + plank lines + vignette
    arr = np.zeros((H, W, 3), dtype=np.float64)
    for yy in range(H):
        t = yy / H
        arr[yy, :, :] = (26 - 10 * t, 22 - 8 * t, 18 - 6 * t)
    rng = np.random.default_rng(7)
    arr += rng.normal(0, 3.2, arr.shape)
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im, "RGBA")
    for i, py in enumerate(range(700, H, 95)):
        d.line([0, py, W, py + 26], fill=(0, 0, 0, 120), width=3)
        d.line([0, py + 3, W, py + 29], fill=(90, 74, 52, 60), width=2)
    d.text((60, 44), "Doing proofs yourself", font=F(52, True), fill=TEXT)
    d.text((60, 112), "Learn · Part 3 — a proof is a chain of justified steps", font=F(30), fill=MUT)
    # 7 interlocking links, left -> right, alternating orientation (spacing < link
    # length so neighbours overlap and read as one chain)
    N = 7
    yc = 540
    centres = [400 + 155 * i for i in range(N)]
    assert len(centres) == 7
    # soft shadow under chain
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    sd.rounded_rectangle([centres[0] - 120, yc + 66, centres[-1] + 120, yc + 128], 40, fill=(0, 0, 0, 150))
    im.paste(Image.alpha_composite(im.convert("RGBA"), sh.filter(ImageFilter.GaussianBlur(14))).convert("RGB"), (0, 0))
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    for i, cx in enumerate(centres):
        horiz = (i % 2 == 0)
        lw, lh = (215, 128) if horiz else (128, 215)
        gd.rounded_rectangle([cx - lw / 2, yc - lh / 2, cx + lw / 2, yc + lh / 2], 64,
                             outline=(255, 140, 40, 150), width=26)
    im.paste(Image.alpha_composite(im.convert("RGBA"), glow.filter(ImageFilter.GaussianBlur(16))).convert("RGB"), (0, 0))
    d = ImageDraw.Draw(im, "RGBA")
    # draw vertical links first, then horizontal links over them (weave)
    order = [1, 3, 5, 0, 2, 4, 6]
    for i in order:
        cx = centres[i]
        horiz = (i % 2 == 0)
        lw, lh = (215, 128) if horiz else (128, 215)
        d.rounded_rectangle([cx - lw / 2, yc - lh / 2, cx + lw / 2, yc + lh / 2], 64,
                            outline=(52, 50, 48, 255), width=34)
        d.rounded_rectangle([cx - lw / 2, yc - lh / 2, cx + lw / 2, yc + lh / 2], 64,
                            outline=(150, 146, 140, 255), width=24)
        d.rounded_rectangle([cx - lw / 2 + 14, yc - lh / 2 + 14, cx + lw / 2 - 14, yc + lh / 2 - 14], 52,
                            outline=(255, 170, 70, 255), width=7)
    for i, cx in enumerate(centres):
        d.text((cx, yc + 150), str(i + 1), font=F(34, True), fill=CYAN, anchor="mm")
    # end tags
    d.rounded_rectangle([120, yc - 240, 560, yc - 172], 14, fill=PANEL + (235,), outline=(70, 84, 138), width=2)
    d.text((340, yc - 206), "axioms & definitions", font=F(29, True), fill=TEXT, anchor="mm")
    d.line([340, yc - 172, centres[0], yc - 72], fill=CYAN, width=4)
    d.rounded_rectangle([1360, yc - 240, 1800, yc - 172], 14, fill=PANEL + (235,), outline=(70, 84, 138), width=2)
    d.text((1580, yc - 206), "the statement", font=F(29, True), fill=TEXT, anchor="mm")
    d.line([1580, yc - 172, centres[-1], yc - 72], fill=CYAN, width=4)
    d.text((W // 2, 820), CAPTION, font=F(36, True), fill=AMBER, anchor="mm")
    d.text((W // 2, 876), "seven links — one for each technique; no step is skipped, no example is a proof",
           font=F(27), fill=MUT, anchor="mm")
    banzai(im)
    save(im, f"{FIN_APP}/sec-vis-05.png")

# ================= diag-19 Chinook (FACT-038) =================
def diag19():
    # record numbers (FACT-038): 10^14 evaluated of 5x10^20; 1994 title; 2007 solved
    import math as m
    log_total = m.log10(5e20); log_eval = 14.0
    assert abs(log_total - 20.699) < 0.001
    ratio = 5e20 / 1e14
    assert ratio == 5e6
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    d.text((60, 44), "Checkers: champion, then solved", font=F(52, True), fill=TEXT)
    d.text((60, 112), "Chinook — the search that finished a game · FACT-038", font=F(30), fill=MUT)
    # log bars
    bx0, bx1 = 120, 1500
    dec_px = (bx1 - bx0) / 21.0
    def bar(y, decades, col, label, val):
        wpx = decades * dec_px
        d.rounded_rectangle([bx0, y, bx0 + wpx, y + 74], 12, fill=col)
        d.text((bx0, y - 46), label, font=F(30, True), fill=TEXT)
        d.text((bx0 + wpx - 20, y + 16), val, font=F(34, True), fill=(13, 18, 38), anchor="ra")
        return bx0 + wpx
    end_total = bar(300, log_total, (90, 104, 160), "possible positions in checkers", "5×10²⁰")
    end_eval = bar(500, log_eval, CYAN, "positions evaluated in the proof", "10¹⁴")
    # decade axis (superscript labels)
    SUP = {"0": "⁰", "1": "¹", "2": "²", "3": "³", "4": "⁴", "5": "⁵", "6": "⁶", "7": "⁷", "8": "⁸", "9": "⁹"}
    def sup(n): return "10" + "".join(SUP[ch] for ch in str(n))
    ay = 640
    d.line([bx0, ay, bx1, ay], fill=MUT, width=3)
    for dec in range(0, 22):
        x = bx0 + dec * dec_px
        d.line([x, ay, x, ay + 12], fill=MUT, width=3)
        if dec % 2 == 0:
            d.text((x, ay + 20), sup(dec), font=F(20), fill=MUT, anchor="ma")
    d.text((bx0, ay + 58), "logarithmic scale — each step is ten times the last", font=F(25), fill=MUT)
    # bracket: evaluated is 1 in 5 million
    d.line([end_eval, 452, end_total, 452], fill=AMBER, width=4)
    d.line([end_eval, 440, end_eval, 464], fill=AMBER, width=4)
    d.line([end_total, 440, end_total, 464], fill=AMBER, width=4)
    d.text(((end_eval + end_total) / 2, 404), "the proof needed only one in every five million positions",
           font=F(28, True), fill=AMBER, anchor="mm")
    # checkers board motif (generic 8x8, top right)
    bs, bx, by = 30, 1580, 140
    for r in range(8):
        for c in range(8):
            col = (232, 220, 196) if (r + c) % 2 == 0 else (110, 76, 48)
            d.rectangle([bx + c * bs, by + r * bs, bx + (c + 1) * bs, by + (r + 1) * bs], fill=col)
            if (r + c) % 2 == 1 and r < 3:
                d.ellipse([bx + c * bs + 5, by + r * bs + 5, bx + (c + 1) * bs - 5, by + (r + 1) * bs - 5], fill=(40, 40, 48))
            if (r + c) % 2 == 1 and r > 4:
                d.ellipse([bx + c * bs + 5, by + r * bs + 5, bx + (c + 1) * bs - 5, by + (r + 1) * bs - 5], fill=(216, 60, 60))
    d.rectangle([bx, by, bx + 8 * bs, by + 8 * bs], outline=(70, 84, 138), width=3)
    # panel
    d = panel_box(im, 60, 760, 1420, 1024)
    items = ["1994 — Man-Machine World Champion", "2007 — checkers proved a draw with perfect play"]
    y = bullets(d, 96, 792, items, size=31, gap=50)
    y = chip(d, 96, y + 2, "Chinook never beat Tinsley in a match — the 1994 title came on his withdrawal", size=24)
    d.text((96, y + 14), "Jonathan Schaeffer and team, University of Alberta", font=F(26), fill=MUT)
    banzai(im)
    save(im, f"{FIN_DIAG}/diag-19.png")
    # pixel-measure bars
    a = np.asarray(im)
    def bar_end(y, col):
        # rightmost bar-colour pixel in the text-free top strip of the bar
        best = None
        for yy in range(y + 5, y + 15):
            row = a[yy]
            xs = [x for x in range(bx0, W) if tuple(row[x]) == col]
            if xs: best = max(xs) if best is None else max(best, max(xs))
        return best
    e1 = bar_end(300, (90, 104, 160)); e2 = bar_end(500, CYAN)
    print("diag19 measured ends:", e1, e2, "expected:", round(end_total), round(end_eval))
    assert abs(e1 - end_total) <= 14 and abs(e2 - end_eval) <= 14
    print("diag19 log ratio measured:", round((e2 - bx0) / (e1 - bx0), 4), "expected:", round(14 / log_total, 4))

# ================= diag-20 ImageNet (FACT-047) =================
def diag20():
    im = bg_from(f"{B4}/batch4-06.jpg")
    # darken slightly for panel legibility
    ov = Image.new("RGBA", (W, H), (8, 10, 24, 70))
    im.paste(Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB"), (0, 0))
    d = panel_box(im, 56, 220, 920, 1052)
    d.text((96, 252), "The dataset that fed", font=F(52, True), fill=TEXT)
    d.text((96, 314), "deep learning", font=F(52, True), fill=TEXT)
    d.text((96, 384), "ImageNet · FACT-047", font=F(29), fill=MUT)
    items = ["14,197,122 annotated images", "21,841 WordNet synsets (categories)",
             "about 650 manually verified images per synset", "figures as of August 2014"]
    y = bullets(d, 96, 440, items, size=30, gap=48)
    d.text((96, y + 2), "Olga Russakovsky, Jia Deng, Li Fei-Fei and the ImageNet team", font=F(24), fill=MUT)
    y = chip(d, 96, y + 46, "tiles are generic drawings — no real ImageNet photographs", size=24)
    # 650-dot inset: one category drawn to count (26 x 25 = 650)
    ix, iy, cell, pitch = 96, y + 24, 8, 11
    assert 26 * 25 == 650
    cnt = 0
    for r in range(25):
        for c in range(26):
            x = ix + c * pitch; yy = iy + r * pitch
            d.ellipse([x, yy, x + cell, yy + cell], fill=CYAN)
            cnt += 1
    assert cnt == 650
    d.text((ix + 26 * pitch + 24, iy + 100), "≈650 images in one\ncategory — drawn\nto count (650 dots)", font=F(25), fill=TEXT)
    banzai(im)
    save(im, f"{FIN_DIAG}/diag-20.png")

# ================= diag-21 Hopfield (FACT-027) =================
def diag21():
    # Real Hopfield demo: 3 stored 8x8 patterns, Hebbian weights, fragment -> settle
    def pat(rows): return np.array([[1 if ch == "#" else -1 for ch in r] for r in rows], dtype=float).ravel()
    P_ring = pat([".####...", "#....#..", "#....#..", "#....#..", "#....#..", ".####...", "........", "........"])
    P_cross = pat(["...##...", "...##...", ".######.", ".######.", "...##...", "...##...", "........", "........"])
    P_diag = pat(["#.......", ".#......", "..#.....", "...#....", "....#...", ".....#..", "......#.", ".......#"])
    pats = [P_ring, P_cross, P_diag]
    Wm = sum(np.outer(p, p) for p in pats); np.fill_diagonal(Wm, 0)
    rng = np.random.default_rng(42)
    frag = P_ring.copy()
    flip_idx = rng.choice(64, size=22, replace=False)
    frag[flip_idx] *= -1
    s = frag.copy()
    for _ in range(200):
        order = rng.permutation(64); changed = False
        for i in order:
            v = 1.0 if Wm[i] @ s >= 0 else -1.0
            if v != s[i]: s[i] = v; changed = True
        if not changed: break
    assert np.array_equal(s, P_ring), "Hopfield demo did not converge to stored pattern"
    nflip = int((frag != P_ring).sum())
    print(f"Hopfield: {nflip} pixels flipped, converged exactly to stored pattern")
    im = bg_from(f"{B4}/batch4-07.jpg")
    d = panel_box(im, 56, 560, 1180, 1024)
    d.text((96, 592), "A memory that completes patterns", font=F(44, True), fill=TEXT)
    d.text((96, 648), "Hopfield network · FACT-027", font=F(28), fill=MUT)
    items = ["1982 — patterns stored in a network of simple units",
             "a fragment settles into the closest stored pattern",
             "2024 — Hopfield and Hinton share the Nobel Prize in Physics"]
    y = bullets(d, 96, 700, items, size=28, gap=48)
    y = chip(d, 96, y + 2, "the 1982 network stored patterns it was given — it did not learn from examples", size=23)
    d.text((96, y + 12), "John Hopfield, California Institute of Technology", font=F(25), fill=MUT)
    # inset: stored -> fragment -> settled (real demo grids)
    gx, gy, cell = 1210, 660, 22
    def grid(x0, y0, vec, title):
        d.text((x0 + 4 * cell, y0 - 40), title, font=F(23, True), fill=CYAN, anchor="mm")
        for r in range(8):
            for c in range(8):
                v = vec[r * 8 + c]
                col = CYAN if v > 0 else (34, 42, 74)
                d.rectangle([x0 + c * cell, y0 + r * cell, x0 + (c + 1) * cell - 2, y0 + (r + 1) * cell - 2], fill=col)
    grid(gx, gy, P_ring, "stored")
    grid(gx + 200, gy, frag, "fragment")
    grid(gx + 400, gy, s, "settled")
    d.text((gx, gy + 8 * cell + 24), f"{nflip} of 64 pixels flipped · run live in the build",
           font=F(21), fill=MUT)
    banzai(im)
    save(im, f"{FIN_DIAG}/diag-21.png")

if __name__ == "__main__":
    bt004(); bt011(); sec04(); sec05(); diag19(); diag20(); diag21()
    print("ALL BATCH4 FINALS BUILT")
