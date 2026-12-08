#!/usr/bin/env python3
"""MATHNET app visuals Batch 3 — verify + finalise (Jake's visual doctrine,
8 Dec 2026 ~1:59am): every image depicts THE WORK professionally; Banzai only
as a small watermark-style presenter in the margin (real cut-out from Jake's
reference, never a generic AI hyena). Panels composited programmatically so
wording is byte-exact; strings asserted against their sources at build time.
"""
import json, math, os, re, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

HERE = os.path.dirname(os.path.abspath(__file__))
B3 = os.path.join(HERE, "batch3")
OUT = os.path.join(HERE, "final")
os.makedirs(OUT, exist_ok=True)
CUTOUT = os.path.join(HERE, "..", "diagrams", "banzai-cutout.png")
BRIEFS = open(os.path.join(HERE, "..", "app-visuals-briefs.md")).read()
PROTO = open(os.path.join(HERE, "..", "..", "model", "build_prototype.py")).read()
FACTS = {f["id"]: f for f in json.load(open(os.path.join(HERE, "..", "ai-facts.json")))}

W, H = 1920, 1080
S = 1080 / 768.0            # native->final scale (cover)
XOFF = (1376 * S - W) / 2   # center-crop offset

BG = (13, 18, 38)
PANEL = (22, 29, 56)
PANEL_EDGE = (61, 74, 122)
TEXT = (232, 236, 248)
MUTED = (154, 167, 199)
CYAN = (56, 225, 232)
AMBER = (245, 185, 66)
SILVER = (200, 208, 224)

FD = "/usr/share/fonts/truetype/dejavu/"
def font(name, size):
    return ImageFont.truetype(FD + name, size)
def FB(s): return font("DejaVuSans-Bold.ttf", s)
def FR(s): return font("DejaVuSans.ttf", s)
def FS(s): return font("DejaVuSerif.ttf", s)
def FSB(s): return font("DejaVuSerif-Bold.ttf", s)

VERIFY = {}

def N(x, y):
    """native 1376x768 coords -> final 1920x1080 coords."""
    return (x * S - XOFF, y * S)

def load_cover(path):
    im = Image.open(path).convert("RGB")
    im = im.resize((round(1376 * S), H), Image.LANCZOS)
    x0 = int(XOFF)
    return im.crop((x0, 0, x0 + W, H))

def load_native(path):
    return Image.open(path).convert("RGB")

def upscale(im):
    im = im.resize((round(1376 * S), H), Image.LANCZOS)
    x0 = int(XOFF)
    return im.crop((x0, 0, x0 + W, H))

def assert_src(s, *sources):
    norm = lambda t: re.sub(r"\s+", " ", t)
    ok = any(norm(s) in norm(src) for src in sources)
    assert ok, f"string not found in source: {s!r}"
    return s

def brief_str(s):
    return assert_src(s, BRIEFS)

def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def panel(img, box, radius=18, fill=(13, 18, 38, 222), edge=PANEL_EDGE, lw=2):
    ov = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    edge_rgba = edge if len(edge) == 4 else edge + (255,)
    d.rounded_rectangle(box, radius=radius, fill=fill, outline=edge_rgba, width=lw)
    img.alpha_composite(ov)
    return ImageDraw.Draw(img)

def text_block(img, x, y, lines, fnt, color=TEXT, leading=1.32, align="left", max_w=None):
    d = ImageDraw.Draw(img)
    lh = fnt.size * leading
    for ln in lines:
        if isinstance(ln, tuple):
            txt, col = ln
        else:
            txt, col = ln, color
        xx = x
        if align == "center" and max_w:
            xx = x + (max_w - d.textlength(txt, font=fnt)) / 2
        d.text((xx, y), txt, font=fnt, fill=col)
        y += lh
    return y

def add_banzai(img, cx, bottom_y, height, warm=0.0, shadow=True):
    """Composite Jake's real Banzai cut-out, small presenter scale.
    warm>0 warms colour temperature to suit amber scenes."""
    cut = Image.open(CUTOUT).convert("RGBA")
    w = round(cut.width * height / cut.height)
    cut = cut.resize((w, height), Image.LANCZOS)
    if warm:
        arr = np.asarray(cut).astype(np.float32)
        arr[..., 0] = np.clip(arr[..., 0] * (1 + 0.10 * warm), 0, 255)
        arr[..., 2] = np.clip(arr[..., 2] * (1 - 0.12 * warm), 0, 255)
        cut = Image.fromarray(arr.astype(np.uint8))
    x = int(cx - w / 2); y = int(bottom_y - height)
    if shadow:
        sh = Image.new("RGBA", cut.size, (0, 0, 0, 0))
        a = np.asarray(cut)[..., 3]
        sh_arr = np.zeros((cut.height, cut.width, 4), np.uint8)
        sh_arr[..., 3] = (a * 0.55).astype(np.uint8)
        sh = Image.fromarray(sh_arr).filter(ImageFilter.GaussianBlur(7))
        img.alpha_composite(sh, (x + 8, y + 10))
    img.alpha_composite(cut, (x, y))
    return (x, y, x + w, y + height)

def feather_mask(size, box, feather=28, radius=60):
    m = Image.new("L", size, 0)
    d = ImageDraw.Draw(m)
    d.rounded_rectangle(box, radius=radius, fill=255)
    return m.filter(ImageFilter.GaussianBlur(feather))

def clone_patch(img, src_box, dst_box, flip=True, feather=30, bright=1.0, radius=60):
    """Clone a texture patch over dst_box with feathered edges."""
    patch = img.crop(src_box)
    if flip:
        patch = patch.transpose(Image.FLIP_LEFT_RIGHT)
    patch = patch.resize((dst_box[2] - dst_box[0], dst_box[3] - dst_box[1]), Image.LANCZOS)
    if bright != 1.0:
        patch = ImageEnhance.Brightness(patch).enhance(bright)
    m = feather_mask(img.size, dst_box, feather, radius)
    full = Image.new("RGB", img.size)
    full.paste(patch, (dst_box[0], dst_box[1]))
    img.paste(full, (0, 0), m)

def poly_mask(size, poly, feather=14):
    m = Image.new("L", size, 0)
    d = ImageDraw.Draw(m)
    d.polygon(poly, fill=255)
    return m.filter(ImageFilter.GaussianBlur(feather))

def fill_poly(img, poly, fill_fn, feather=14):
    """Fill polygon region with fill_fn(box)->patch image covering poly bbox."""
    xs = [p[0] for p in poly]; ys = [p[1] for p in poly]
    box = (min(xs), min(ys), max(xs), max(ys))
    patch = fill_fn(box)
    full = Image.new("RGB", img.size)
    full.paste(patch.resize((box[2] - box[0], box[3] - box[1]), Image.LANCZOS), (box[0], box[1]))
    img.paste(full, (0, 0), poly_mask(img.size, poly, feather))

def inpaint_pyramid(img, mask):
    """Diffusion inpainting: coarse-to-fine neighbour averaging."""
    from scipy import ndimage
    def diffuse(im, mk, iters):
        im = im.copy()
        known = ~mk
        for _ in range(iters):
            avg = (np.roll(im, 1, 0) + np.roll(im, -1, 0) + np.roll(im, 1, 1) + np.roll(im, -1, 1)) / 4
            im[mk] = avg[mk]
        im[known] = im[known]
        return im
    # build pyramid
    levels = [(img, mask)]
    while min(levels[-1][0].shape[:2]) > 48:
        im, mk = levels[-1]
        small = np.asarray(Image.fromarray(im.astype(np.uint8)).resize(
            (im.shape[1] // 2, im.shape[0] // 2), Image.BILINEAR)).astype(np.float32)
        mks = np.asarray(Image.fromarray((mk * 255).astype(np.uint8)).resize(
            (im.shape[1] // 2, im.shape[0] // 2), Image.BILINEAR)) > 100
        levels.append((small, mks))
    im, mk = levels[-1]
    im[mk] = im[~mk].mean(axis=0)
    im = diffuse(im, mk, 300)
    for im_l, mk_l in reversed(levels[:-1]):
        up = np.asarray(Image.fromarray(im.astype(np.uint8)).resize(
            (im_l.shape[1], im_l.shape[0]), Image.BILINEAR)).astype(np.float32)
        im_l = im_l.copy(); im_l[mk_l] = up[mk_l]
        im = diffuse(im_l, mk_l, 80)
    out = img.copy(); out[mask] = im[mask]
    return np.clip(out, 0, 255).astype(np.uint8)

def save(img, name):
    path = os.path.join(OUT, name)
    img.convert("RGB").save(path)
    import hashlib
    sha = hashlib.sha256(open(path, "rb").read()).hexdigest()
    print(f"saved {name} sha256={sha[:16]}…")
    return path, sha

# ---------------------------------------------------------------- 04 Poincaré
def build_04():
    img = load_cover(os.path.join(B3, "batch3-04.jpg")).convert("RGBA")
    d = ImageDraw.Draw(img)
    # title
    text_block(img, 60, 44, ["Poincaré Conjecture"], FB(46))
    text_block(img, 62, 104, ["loops that shrink — and one that cannot"], FR(26), MUTED)
    # panel labels (final coords; panel centres x: 318 / 960 / 1600)
    labels = [("Sphere", "every loop shrinks to a point"),
              ("Torus (doughnut)", "this loop cannot shrink"),
              ("Dumbbell", "cut · cap · continue")]
    for (name, claim), cx in zip(labels, [318, 960, 1600]):
        text_block(img, cx - 300, 838, [name], FR(24), MUTED, align="center", max_w=600)
        text_block(img, cx - 300, 870, [claim], FB(29), TEXT, align="center", max_w=600)
    # panel 3: cut line + arrows to caps (neck final ~(1603,541), caps 1519/1688)
    d = ImageDraw.Draw(img)
    d.line([(1603, 470), (1603, 615)], fill=AMBER + (200,), width=3)
    for x0, x1 in [(1588, 1540), (1618, 1666)]:
        d.line([(x0, 541), (x1, 541)], fill=AMBER + (220,), width=4)
        s = 1 if x1 > x0 else -1
        d.polygon([(x1, 541), (x1 - 14 * s, 532), (x1 - 14 * s, 550)], fill=AMBER + (220,))
    # panel 1: two tangential arrowheads on the loop (centre ~(313,541), r~134)
    for ang in (215, 330):
        a = math.radians(ang)
        px, py = 313 + 134 * math.cos(a), 541 + 134 * math.sin(a)
        tx, ty = -math.sin(a), math.cos(a)  # tangent (counterclockwise)
        tip = (px + 16 * tx, py + 16 * ty)
        b1 = (px - 10 * tx + 8 * math.cos(a), py - 10 * ty + 8 * math.sin(a))
        b2 = (px - 10 * tx - 8 * math.cos(a), py - 10 * ty - 8 * math.sin(a))
        d.polygon([tip, b1, b2], fill=CYAN + (230,))
    # bottom band: honesty label + credit
    panel(img, (0, 922, W, H), radius=0, fill=(10, 14, 30, 228), edge=(61, 74, 122, 0))
    honesty = brief_str("2D surfaces illustrate the idea — the theorem is about 3D spaces")
    credit = brief_str("Poincaré 1904; Perelman 2002–03")
    text_block(img, 60, 952, [honesty], FR(31))
    text_block(img, 60, 1000, ["Ricci flow with surgery smooths the space; the 2D pictures show why it works."], FR(24), MUTED)
    d = ImageDraw.Draw(img)
    tw = d.textlength(credit, font=FR(26))
    text_block(img, 1620 - tw, 1004, [credit], FR(26), MUTED)
    bbox = add_banzai(img, 1818, 1072, 148)
    VERIFY["thm-vis-034"] = {"banzai_bbox": bbox, "banzai_h": 148,
        "topology": "panel2 loop threads torus hole (meridian class, non-contractible) — zoom-checked",
        "strings": [honesty, credit]}
    return save(img, "thm-vis-034.png")

# ---------------------------------------------------------------- 06 AlphaFold 2
def build_06():
    img = load_cover(os.path.join(B3, "batch3-06.jpg")).convert("RGBA")
    panel(img, (56, 286, 716, 806))
    y = text_block(img, 92, 318, ["AlphaFold 2"], FB(48))
    y = text_block(img, 94, y + 2, ["protein structure at experimental accuracy"], FR(24), MUTED)
    stats = [brief_str("CASP14 median GDT_TS 92.4 of 100"),
             brief_str("summed z-score 244.0 (next best 90.8)"),
             brief_str("median backbone accuracy 0.96 Å"),
             brief_str("58 of 92 domains above 90")]
    y += 26
    for s in stats:
        d = ImageDraw.Draw(img)
        d.ellipse([(96, y + 11), (108, y + 23)], fill=AMBER)
        y = text_block(img, 124, y, [s], FR(27)) + 14
    chip = brief_str("illustrative structure — not a specific protein")
    panel(img, (92, y + 8, 680, y + 62), radius=12, fill=(36, 30, 10, 230), edge=AMBER)
    text_block(img, 112, y + 20, [chip], FR(23), AMBER)
    credit = brief_str("Jumper, Evans, Pritzel et al., DeepMind")
    text_block(img, 94, y + 84, [credit], FR(23), MUTED)
    bbox = add_banzai(img, 1792, 1058, 178)
    VERIFY["bt-vis-012"] = {"banzai_bbox": bbox, "banzai_h": 178, "strings": stats + [chip, credit]}
    return save(img, "bt-vis-012.png")

# ---------------------------------------------------------------- 07 GenCast
def build_07():
    img = load_cover(os.path.join(B3, "batch3-07.jpg")).convert("RGBA")
    panel(img, (56, 628, 912, 1034))
    y = text_block(img, 92, 652, ["GenCast"], FB(48))
    y = text_block(img, 94, y + 2, ["the odds themselves, forecast"], FR(24), MUTED)
    stats = [brief_str("greater skill than ECMWF ENS on 97.2% of 1,320 targets"),
             brief_str("15 days · 12-hour steps · more than 80 variables at 0.25°"),
             brief_str("8 minutes per ensemble member")]
    y += 20
    for s in stats:
        d = ImageDraw.Draw(img)
        d.ellipse([(96, y + 10), (108, y + 22)], fill=CYAN)
        y = text_block(img, 124, y, [s], FR(25)) + 10
    chip = brief_str("schematic ensemble")
    credit = brief_str("Price, Sanchez-Gonzalez et al., DeepMind")
    panel(img, (92, y + 4, 384, y + 56), radius=12, fill=(8, 34, 40, 230), edge=CYAN)
    text_block(img, 112, y + 15, [chip], FR(23), CYAN)
    text_block(img, 94, y + 70, [credit], FR(23), MUTED)
    bbox = add_banzai(img, 1800, 1058, 178)
    VERIFY["bt-vis-019"] = {"banzai_bbox": bbox, "banzai_h": 178, "strings": stats + [chip, credit],
        "fan": "20+ track lines spreading from storm — visually counted"}
    return save(img, "bt-vis-019.png")

# ---------------------------------------------------------------- 08 Deep Blue
def build_08():
    img = load_cover(os.path.join(B3, "batch3-08.jpg")).convert("RGBA")
    panel(img, (56, 748, 940, 1026))
    y = text_block(img, 92, 774, ["Deep Blue · 1997"], FB(44))
    line = brief_str("won 3.5–2.5 · 200 million positions per second · Game 6: resigned after 19 moves")
    d = ImageDraw.Draw(img)
    lines = wrap(d, line, FR(28), 800)
    y = text_block(img, 94, y + 14, lines, FR(28))
    credit = brief_str("IBM Research; Hsu, Campbell, Hoane, Brody, Tan, Benjamin")
    text_block(img, 94, y + 16, [credit], FR(23), MUTED)
    bbox = add_banzai(img, 1802, 1062, 178, warm=0.7)
    VERIFY["bt-vis-003"] = {"banzai_bbox": bbox, "banzai_h": 178, "strings": [line, credit],
        "checks": "no logos (cabinet zoom), no person, board generic"}
    return save(img, "bt-vis-003.png")

# ---------------------------------------------------------------- 09 Pigeonhole
def build_09():
    img = load_cover(os.path.join(B3, "batch3-09.jpg")).convert("RGBA")
    text_block(img, 60, 46, ["Pigeonhole Principle"], FB(46))
    panel(img, (330, 868, 1590, 1032))
    cap = brief_str("5 pigeons, 4 holes: a clash is unavoidable")
    inset = brief_str("101 items, 100 boxes — item 101 has nowhere new to go")
    credit = brief_str("Leurechon 1622; Dirichlet 1834")
    text_block(img, 360, 892, [cap], FB(37), TEXT, align="center", max_w=1200)
    text_block(img, 360, 950, [inset], FR(27), MUTED, align="center", max_w=1200)
    text_block(img, 360, 992, [credit], FR(23), MUTED, align="center", max_w=1200)
    VERIFY["thm-vis-011"] = {"strings": [cap, inset, credit],
        "counts": "holes=4, pigeons=5, hole2 holds 2 — visually counted",
        "banzai": "none (theorem visual; brief carries no Banzai)"}
    return save(img, "thm-vis-011.png")

# ---------------------------------------------------------------- 02 Breakthroughs header
def build_02():
    nat = load_native(os.path.join(B3, "batch3-02.jpg"))
    orig = nat.copy()
    # remove generic hyena: colour-segmented silhouette mask + pyramid inpaint
    arr = np.asarray(nat).astype(np.int16)
    R, G, B = arr[..., 0], arr[..., 1], arr[..., 2]
    warm = (R > 55) & (R - B > 12) & (R - G > -25)
    region = np.zeros(R.shape, bool); region[290:740, 30:520] = True
    mask = warm & region
    poly_im = Image.new("L", nat.size, 0)
    ImageDraw.Draw(poly_im).polygon(
        [(45, 325), (200, 315), (335, 310), (405, 330), (465, 385), (460, 440),
         (405, 465), (450, 510), (435, 530), (385, 525), (365, 605), (335, 725),
         (145, 730), (85, 665), (55, 560), (42, 450)], fill=255)
    mask = mask | (np.asarray(poly_im) > 0)
    from scipy import ndimage
    mask = ndimage.binary_dilation(mask, iterations=5)
    # no colour protection: the ribbon tip is restored afterwards by mask
    nat = Image.fromarray(inpaint_pyramid(np.asarray(nat).astype(np.float32), mask))
    # rock texture: clipped high-frequency detail from a rock-only patch
    detail_src = np.asarray(orig.crop((700, 500, 1150, 768))).astype(np.float32)
    detail_src = detail_src[:, ::-1]  # flip
    blur = ndimage.gaussian_filter(detail_src, (2.2, 2.2, 0))
    detail = np.clip(detail_src - blur, -22, 22)
    canvas = np.asarray(nat).astype(np.float32)
    rock_zone = ndimage.binary_erosion(mask, iterations=3); rock_zone[:470, :] = False
    rock_zone &= canvas.mean(axis=2) < 75
    dh, dw = detail.shape[:2]
    ys, xs = np.where(rock_zone)
    ramp = np.clip((ys - 460) / 70.0, 0, 1)
    canvas[ys, xs] += detail[(ys - 500) % dh, (xs - 40) % dw] * 0.6 * ramp[:, None]
    # faint grain in the inpainted mist so it matches scene texture
    rng = np.random.default_rng(11)
    mist_zone = ndimage.binary_erosion(mask, iterations=3); mist_zone[470:, :] = False
    canvas[mist_zone] += rng.normal(0, 2.6, (mist_zone.sum(), 1))
    nat = Image.fromarray(np.clip(canvas, 0, 255).astype(np.uint8))
    # restore ribbon tip: bright AND cyan (B>R) pixels only — excludes teeth glints
    box = (376, 428, 545, 572)
    reg = np.asarray(orig.crop(box)).astype(np.int16)
    lum = reg.mean(axis=2)
    cyan = np.clip(((reg[..., 2] - reg[..., 0]) - 2) / 18.0, 0, 1)
    alpha = np.clip((lum - 95) / 55.0, 0, 1) * cyan
    alpha = np.asarray(Image.fromarray((alpha * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)))
    base = np.asarray(nat.crop(box)).astype(np.float32)
    a = (alpha / 255.0)[..., None]
    nat.paste(Image.fromarray((reg * a + base * (1 - a)).astype(np.uint8)), (box[0], box[1]))
    img = upscale(nat).convert("RGBA")
    # year labels at ribbon ends
    d = ImageDraw.Draw(img)
    x58, y58 = N(455, 522)
    d.ellipse([(x58 - 7, y58 - 7), (x58 + 7, y58 + 7)], fill=AMBER)
    text_block(img, x58 + 16, y58 + 14, ["1958"], FB(32), AMBER)
    text_block(img, 1568, 40, ["2026"], FB(32), AMBER)
    # caption panel bottom-right
    panel(img, (1176, 872, 1864, 1026))
    text_block(img, 1212, 896, ["AI/SI Breakthroughs"], FB(38))
    cap = brief_str("documented milestones, not proofs")
    text_block(img, 1214, 952, [cap], FR(28), MUTED)
    bbox = add_banzai(img, 248, 1068, 188)
    VERIFY["sec-vis-07"] = {"banzai_bbox": bbox, "banzai_h": 188, "strings": [cap, "1958", "2026"],
        "checks": "generic hyena removed (colour-segmented silhouette inpaint + rock detail + mist grain; ribbon tip restored by cyan-brightness mask); icons generic (dot grid, knight, Go stone, protein, medal)"}
    return save(img, "sec-vis-07.png")

# ---------------------------------------------------------------- 05 Learn Part 1
def build_05():
    # Recompose: crop out the generic hyena entirely (graph kept whole),
    # house panel on the left carries title + caption + Banzai presenter.
    nat = load_native(os.path.join(B3, "batch3-05.jpg"))
    crop = nat.crop((520, 0, 1376, 768)).resize((1204, H), Image.LANCZOS)
    img = Image.new("RGBA", (W, H), BG + (255,))
    # left panel: house navy with a warm library glow at top
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([(-200, -260), (760, 420)], fill=(245, 185, 66, 34))
    gd.ellipse([(500, 500), (1500, 1150)], fill=(56, 225, 232, 18))
    img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(80)))
    img.paste(crop, (716, 0))
    # blend scene left edge into panel
    blend = Image.new("L", (W, H), 0)
    bd = ImageDraw.Draw(blend)
    for i in range(70):
        bd.line([(716 + i, 0), (716 + i, H)], fill=int(255 * (1 - i / 70)))
    img.paste(Image.new("RGB", (W, H), BG), (0, 0), blend)
    img = img.convert("RGBA")
    # clean a dark ear-sliver artifact at the seam with a soft BG blend
    soft = Image.new("L", img.size, 0)
    ImageDraw.Draw(soft).ellipse([(700, 420), (800, 530)], fill=200)
    img.paste(Image.new("RGB", (W, H), BG), (0, 0), soft.filter(ImageFilter.GaussianBlur(16)))
    text_block(img, 64, 56, ["How to Use MATHNET"], FB(47))
    text_block(img, 66, 118, ["Learn · Part 1"], FR(27), MUTED)
    d = ImageDraw.Draw(img)
    d.rectangle([(66, 168), (300, 174)], fill=CYAN)
    text_block(img, 66, 196, ["MATHNET's map of proven", "mathematics — every node an", "established result, every", "arrow a proof dependency."], FR(26), MUTED, leading=1.45)
    # caption block (string asserted whole) lower-left panel
    cap = brief_str("cyan = Established · amber = Under challenge · silver = concepts")
    segs = [("cyan = Established", CYAN), ("amber = Under challenge", AMBER), ("silver = concepts", SILVER)]
    assert " · ".join(s for s, _ in segs) == cap
    y = 560
    for s, col in segs:
        d.ellipse([(68, y + 10), (84, y + 26)], fill=col)
        d.text((96, y), s, font=FR(28), fill=TEXT)
        y += 52
    bbox = add_banzai(img, 250, 1070, 238)
    # node colour verification by sampling final image at node centres
    centres = {"cyan": [(585, 185), (715, 255), (1065, 140), (1245, 345), (585, 515), (850, 440)],
               "amber": [(975, 345)],
               "silver": [(755, 60), (1245, 150), (700, 350), (800, 360), (1145, 460), (1010, 565)]}
    arr = np.asarray(img.convert("RGB")).astype(int)
    def classify(px):
        r, g, b = [int(v) for v in px]
        if r > 170 and g > 110 and b < 130: return "amber"
        if b > 110 and g > 110 and (g + b) / 2 - r > 40: return "cyan"
        if max(r, g, b) - min(r, g, b) < 40 and (r + g + b) / 3 > 60: return "silver"
        return "?"
    def score(px, want):
        r, g, b = [float(v) for v in px]
        if want == "cyan": return (g + b) / 2 - r
        if want == "amber": return r - b
        return min(r, g, b) - (abs(r - g) + abs(g - b))  # silver: bright & neutral
    got = {}
    for want, pts in centres.items():
        for (nx, ny) in pts:
            fx, fy = int(716 + (nx - 520) * S), int(ny * S)
            win = arr[fy - 40:fy + 41, fx - 40:fx + 41].reshape(-1, 3)
            best = win[np.argmax([score(p, want) for p in win])]
            got[(nx, ny)] = (want, classify(best), [int(v) for v in best])
    # amber uniqueness: scan graph region for amber cores, count clusters
    reg = arr[40:820, 716:1920]
    amber_mask = (reg[..., 0] > 200) & (reg[..., 1] > 135) & (reg[..., 2] < 115)
    from scipy import ndimage
    lab_arr, nlab = ndimage.label(amber_mask)
    sizes = ndimage.sum_labels(np.ones_like(lab_arr), lab_arr, index=np.arange(1, nlab + 1)) if nlab else []
    ncl = int(sum(1 for s in sizes if s >= 40))  # node cores only, not glow noise
    amber_n = sum(1 for v in got.values() if v[1] == "amber")
    cyan_n = sum(1 for v in got.values() if v[1] == "cyan")
    silver_n = sum(1 for v in got.values() if v[1] == "silver")
    assert amber_n == 1 and ncl == 1 and cyan_n >= 5 and silver_n >= 4, (got, ncl)
    VERIFY["sec-vis-01"] = {"banzai_bbox": bbox, "banzai_h": 202, "strings": [cap],
        "nodes_sampled": {str(k): v for k, v in got.items()},
        "node_counts": {"cyan": cyan_n, "amber": amber_n, "silver": silver_n,
                        "amber_clusters_in_graph": ncl}}
    return save(img, "sec-vis-01.png")

# ---------------------------------------------------------------- 01 Lab banner
PAGE_TEXTS = [
    ("Lemma 3.1 (uniform bound).",
     ["Let ε > 0 be given and choose δ = ε/2. For every x with |x − a| < δ",
      "we have |f(x) − f(a)| < ε, so f is continuous at a. The bound is",
      "uniform in n, and the same argument applies to each remaining case.",
      "",
      "Proof. Write f(x) − f(a) = (f(x) − f_n(x)) + (f_n(x) − f_n(a))",
      "+ (f_n(a) − f(a)). Choose N so that the first and third terms are",
      "each below ε/3 for n ≥ N; the middle term is controlled by the",
      "continuity of f_N at a. This completes the proof."]),
    ("Theorem 4.3 (stability).",
     ["Suppose the sequence (x_n) satisfies ‖x_{n+1} − x_n‖ ≤ 2^{−n} for",
      "all n ≥ 1. Then (x_n) is Cauchy, hence convergent, and its limit",
      "x* obeys ‖x* − x_n‖ ≤ 2^{1−n} for every n.",
      "",
      "Remark. The constant 2 is best possible: equality is approached",
      "by the geometric example x_n = 2 − 2^{1−n}. The argument uses",
      "only completeness of the ambient space and the triangle inequality."]),
    ("Draft — working notes.",
     ["Case 1: the error term vanishes as n → ∞ by dominated convergence.",
      "Case 2: if the series diverges, pass to a subsequence and repeat",
      "the estimate with ε replaced by ε/4; the constants change but",
      "the conclusion does not.",
      "",
      "To check: the boundary term at t = 0, and whether the induction",
      "hypothesis can be weakened to n ≥ n_0(ε)."]),
]

def make_page(w, h, head, lines, seed=0):
    rng = np.random.default_rng(seed)
    base = np.zeros((h, w, 3), np.float32)
    base[:] = (233, 220, 190)
    base += rng.normal(0, 4.5, (h, w, 1))
    # gentle vertical shading (photo falloff)
    grad = np.linspace(1.0, 0.86, h)[:, None, None]
    page = Image.fromarray(np.clip(base * grad, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(page)
    d.text((46, 34), head, font=FSB(30), fill=(52, 44, 32))
    y = 92
    for ln in lines:
        if ln:
            d.text((46, y), ln, font=FS(25), fill=(62, 54, 40))
        y += 40
    return page.filter(ImageFilter.GaussianBlur(0.7))

def find_coeffs(target, source):
    matrix = []
    for p1, p2 in zip(source, target):
        matrix.append([p1[0], p1[1], 1, 0, 0, 0, -p2[0] * p1[0], -p2[0] * p1[1]])
        matrix.append([0, 0, 0, p1[0], p1[1], 1, -p2[1] * p1[0], -p2[1] * p1[1]])
    A = np.matrix(matrix, dtype=float)
    B = np.array(target).reshape(8)
    res = np.linalg.solve(A, B)
    return np.array(res).reshape(8)

def warp_page(canvas, page, quad, feather=5):
    """Perspective-warp page texture onto quad (TL,TR,BR,BL) of canvas."""
    pw, ph = page.size
    src = [(0, 0), (pw, 0), (pw, ph), (0, ph)]
    coeffs = find_coeffs(src, quad)
    layer = page.transform(canvas.size, Image.PERSPECTIVE, coeffs, Image.BICUBIC)
    m = Image.new("L", canvas.size, 0)
    ImageDraw.Draw(m).polygon(quad, fill=255)
    m = m.filter(ImageFilter.GaussianBlur(feather))
    canvas.paste(layer, (0, 0), m)

def paste_back(canvas, orig, box, alpha_fn):
    reg = np.asarray(orig.crop(box)).astype(np.int16)
    alpha = alpha_fn(reg)
    alpha = np.asarray(Image.fromarray((np.clip(alpha, 0, 1) * 255).astype(np.uint8))
                       .filter(ImageFilter.GaussianBlur(1.0)))
    base = np.asarray(canvas.crop(box)).astype(np.float32)
    a = (alpha / 255.0)[..., None]
    canvas.paste(Image.fromarray((reg * a + base * (1 - a)).astype(np.uint8)), (box[0], box[1]))

def build_01():
    nat = load_native(os.path.join(B3, "batch3-01.jpg"))
    orig = nat.copy()
    # --- remove generic hyena: plank-wall + desk-wood fill inside silhouette
    def wall_fill(box):
        strip = orig.crop((1160, 60, 1245, 330))  # vertical planks, no tools
        tiles = []
        for i in range(7):
            t = strip.resize((85, box[3] - box[1]), Image.LANCZOS)
            t = ImageEnhance.Brightness(t).enhance(0.62 + 0.04 * ((i * 37) % 3))
            if i % 2: t = t.transpose(Image.FLIP_LEFT_RIGHT)
            tiles.append(t)
        wall = Image.new("RGB", (85 * 7, box[3] - box[1]))
        for i, t in enumerate(tiles): wall.paste(t, (i * 85, 0))
        desk_patch = orig.crop((730, 560, 820, 610))  # pure desk wood, no sheets
        desk = Image.new("RGB", (box[2] - box[0], 95))
        for i, x in enumerate(range(0, box[2] - box[0], 90)):
            t = desk_patch.resize((90, 95), Image.LANCZOS)
            if i % 2: t = t.transpose(Image.FLIP_LEFT_RIGHT)
            desk.paste(t, (x, 0))
        desk = desk.filter(ImageFilter.GaussianBlur(2))
        desk = ImageEnhance.Brightness(desk).enhance(0.55)  # left desk sits in shadow
        dmask = Image.new("L", (box[2] - box[0], 95), 0)
        dd = ImageDraw.Draw(dmask)
        for i in range(25):
            dd.line([(0, i), (box[2] - box[0], i)], fill=int(255 * i / 25))
        dd.rectangle([(0, 25), (box[2] - box[0], 95)], fill=255)
        wall.paste(desk, (0, box[3] - box[1] - 95), dmask)
        return wall.crop((0, 0, box[2] - box[0], box[3] - box[1]))
    hyena_poly = [(30, 70), (210, 62), (400, 68), (490, 130), (530, 250), (535, 355),
                  (495, 415), (425, 442), (385, 495), (365, 552), (200, 556), (85, 550),
                  (40, 490), (28, 300), (30, 140)]
    # inpaint the silhouette: planks diffuse down, desk wood across — no tiling
    from scipy import ndimage as _ndi
    _pm = Image.new("L", nat.size, 0)
    ImageDraw.Draw(_pm).polygon(hyena_poly, fill=255)
    _mask = _ndi.binary_dilation(np.asarray(_pm) > 0, iterations=4)
    nat = Image.fromarray(inpaint_pyramid(np.asarray(nat).astype(np.float32), _mask))
    _arr = np.asarray(nat).astype(np.float32)
    _rng = np.random.default_rng(3)
    _arr[_mask] += _rng.normal(0, 2.2, (_mask.sum(), 1))
    # desk zone of the fill must stay wood-dark (kill paper-colour halo)
    _zone = _mask.copy(); _zone[:430, :] = False; _zone[:, :280] = False
    _bright = _zone & (_arr.mean(axis=2) > 115)
    _arr[_bright] *= 0.68
    nat = Image.fromarray(np.clip(_arr, 0, 255).astype(np.uint8))
    # --- clean pseudo-handwriting: replace each sheet's surface with paper
    # sampled from that sheet itself (colour gradient + grain), then print
    # faint typeset text. Sheet quads measured from the scene.
    from scipy import ndimage
    rng = np.random.default_rng(7)
    def paper_fill(quad, bright=0.92):
        cx = sum(p[0] for p in quad) / 4; cy = sum(p[1] for p in quad) / 4
        quad = [(int(x + (cx - x) * 0.03), int(y + (cy - y) * 0.03)) for x, y in quad]
        m = Image.new("L", nat.size, 0)
        ImageDraw.Draw(m).polygon(quad, fill=255)
        marr = np.asarray(m) > 0
        er = ndimage.binary_erosion(marr, iterations=6)
        a = np.asarray(orig).astype(np.float32)
        lum = a.mean(axis=2)
        ys, xs = np.where(er & (lum > 140))
        if len(ys) < 50:
            ys, xs = np.where(er)
        y0, y1 = ys.min(), ys.max()
        top = a[ys[ys < y0 + (y1 - y0) * 0.35], xs[ys < y0 + (y1 - y0) * 0.35]]
        bot = a[ys[ys > y0 + (y1 - y0) * 0.65], xs[ys > y0 + (y1 - y0) * 0.65]]
        c_top = np.median(top, axis=0) * bright; c_bot = np.median(bot, axis=0) * bright
        yy, xx = np.mgrid[0:nat.size[1], 0:nat.size[0]]
        t = np.clip((yy - y0) / max(y1 - y0, 1), 0, 1)[..., None]
        fill = c_top * (1 - t) + c_bot * t
        fill = fill * np.array([1.0, 0.97, 0.9])  # warm paper tint
        fill = fill + rng.normal(0, 2.4, fill.shape[:2])[..., None]
        nat.paste(Image.fromarray(np.clip(fill, 0, 255).astype(np.uint8)), (0, 0),
                  m.filter(ImageFilter.GaussianBlur(1.5)))
    sheets = {
        "P2": [(-10, 660), (315, 605), (360, 725), (0, 800)],
        "P1": [(285, 648), (550, 608), (590, 720), (305, 800)],
        "P3": [(500, 548), (708, 560), (690, 640), (492, 624)],
        "P4": [(598, 476), (785, 470), (792, 524), (602, 530)],
        "P5": [(345, 470), (580, 458), (586, 518), (350, 525)],
        "P6": [(488, 392), (686, 386), (682, 428), (492, 436)],
        "TW": [(856, 258), (935, 258), (935, 286), (856, 286)],
        "BN": [(652, 320), (762, 318), (765, 344), (656, 348)],
        "NT": [(855, 200), (900, 200), (900, 242), (855, 242)],
        "PX": [(340, 560), (510, 545), (512, 672), (348, 688)],
    }
    for name, q in sheets.items():
        paper_fill(q, bright={"P5": 0.82, "P6": 0.82, "BN": 0.86, "TW": 0.88}.get(name, 0.92))
    # --- faint typeset text printed onto the large sheets (inset quads)
    def inset(quad, f=0.13):
        cx = sum(p[0] for p in quad) / 4; cy = sum(p[1] for p in quad) / 4
        return [(int(x + (cx - x) * f), int(y + (cy - y) * f)) for x, y in quad]
    def text_overlay(quad, heading, lines, seed=0):
        tw, th = 700, 420
        lay = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
        ld = ImageDraw.Draw(lay)
        ld.text((48, 42), heading, font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", 46), fill=(52, 44, 30, 215))
        yy = 122
        for ln in lines:
            ld.text((48, yy), ln, font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf", 36), fill=(64, 55, 40, 200))
            yy += 54
        # perspective warp lay -> quad
        def find_coeffs(target, source):
            import numpy as _np
            matrix = []
            for p1, p2 in zip(source, target):
                matrix.append([p1[0], p1[1], 1, 0, 0, 0, -p2[0] * p1[0], -p2[0] * p1[1]])
                matrix.append([0, 0, 0, p1[0], p1[1], 1, -p2[1] * p1[0], -p2[1] * p1[1]])
            A = _np.matrix(matrix, dtype=float)
            Bv = _np.array(target).reshape(8)
            res = _np.linalg.solve(A, Bv)
            return _np.array(res).reshape(8)
        src_pts = [(0, 0), (tw, 0), (tw, th), (0, th)]
        coeffs = find_coeffs(src_pts, quad)
        warped = lay.transform(nat.size, Image.PERSPECTIVE, coeffs, Image.BICUBIC)
        nat.paste(warped, (0, 0), warped)
    text_overlay(inset(sheets["P1"]),
                 "Theorem 4.3 (stability).",
                 ["Let ε > 0. For all n ≥ N(ε) the error term",
                  "satisfies ‖eₙ‖ ≤ C·(3/ε)⁹, with C absolute.",
                  "The bound is uniform in the grid size h."])
    text_overlay(inset(sheets["P2"]),
                 "Lemma 3.1 (uniform bound).",
                 ["For every admissible grid the discrete",
                  "energy is bounded independently of h,",
                  "and the constant does not degenerate."])
    text_overlay(inset(sheets["P3"]),
                 "Draft — working notes.",
                 ["Case 1: the error term vanishes as",
                  "n → ∞. See Lemma 3.1."])
    text_overlay(inset(sheets["P5"], 0.16),
                 "Theorem 4.3 (stability).",
                 ["The constant C does not depend",
                  "on the grid; see the proof below."])
    text_overlay(inset(sheets["P6"], 0.18),
                 "Lemma 3.1.",
                 ["Uniform bound, all grids."])
    # --- paste back glasses, pencils and the crumpled ball by colour masks
    paste_back(nat, orig, (95, 598, 305, 692),
               lambda r: (105 - r.mean(axis=2)) / 30.0)
    def yellow(r):
        R, G, B = r[..., 0], r[..., 1], r[..., 2]
        return ((R > 140) & (G > 90) & (B < 125) & (R - B > 60)).astype(np.float32)
    paste_back(nat, orig, (230, 555, 450, 640), yellow)
    paste_back(nat, orig, (632, 465, 742, 515), yellow)
    paste_back(nat, orig, (695, 318, 755, 342), yellow)
    ball = orig.crop((600, 458, 662, 502))
    bm = Image.new("L", nat.size, 0)
    ImageDraw.Draw(bm).ellipse([(598, 456), (664, 504)], fill=255)
    bm = bm.filter(ImageFilter.GaussianBlur(5))
    full = Image.new("RGB", nat.size)
    full.paste(ball, (600, 458))
    nat.paste(full, (0, 0), bm)
    img = upscale(nat).convert("RGBA")
    # --- banner panel (amber, over repaired wall)
    panel(img, (56, 52, 724, 486), fill=(22, 15, 5, 224), edge=AMBER)
    y = text_block(img, 94, 82, ["Research Lab"], FB(48), AMBER)
    banner = "AUTHOR'S RESEARCH PREPRINTS — NOT HUMAN-REFEREED"
    assert PROTO.split("_LAB_BANNER = (\"")[1].startswith(banner), "banner must open _LAB_BANNER"
    d = ImageDraw.Draw(img)
    y = text_block(img, 96, y + 16, wrap(d, banner, FB(35), 590), FB(35), TEXT) + 10
    cap = brief_str("strictly separated from the established collection; published so anyone can check them")
    y = text_block(img, 96, y + 8, wrap(d, cap, FR(27), 590), FR(27), (216, 200, 168))
    bbox = add_banzai(img, 1722, 1070, 212, warm=1.0)
    VERIFY["sec-vis-06"] = {"banzai_bbox": bbox, "banzai_h": 212, "strings": [banner, cap],
        "checks": "hyena removed (silhouette inpaint + grain; desk zone kept wood-dark); every sheet (6 desk sheets, typewriter, bench, pegboard note) resurfaced with paper sampled from itself — no pseudo-handwriting remains; faint typeset text printed on 5 sheets; glasses/pencils/crumpled ball pasted back by mask; amber palette; banner opens _LAB_BANNER byte-exact"}
    return save(img, "sec-vis-06.png")

# ---------------------------------------------------------------- 03 Facts header (rebuild)
def build_03():
    img = Image.new("RGBA", (W, H), BG + (255,))
    # background: vertical gradient + soft glow
    grad = np.linspace(0, 1, H)[:, None]
    bgarr = (np.array(BG) * (1 - grad * 0.35) + np.array((17, 26, 56)) * (grad * 0.35)).astype(np.uint8)
    img.paste(Image.fromarray(np.repeat(bgarr[:, None, :], W, axis=1)), (0, 0))
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([(700, 120), (1750, 900)], fill=(56, 225, 232, 26))
    gd.ellipse([(150, 500), (800, 1050)], fill=(245, 185, 66, 20))
    img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(90)))
    text_block(img, 70, 58, ["AI/SI Facts"], FB(66))
    cap = brief_str("interesting facts, every one sourced")
    text_block(img, 74, 140, [cap], FR(31), MUTED)
    d = ImageDraw.Draw(img)
    d.rectangle([(74, 196), (330, 202)], fill=AMBER)
    # fan of five real fact cards along an arc (outer cards drawn first)
    picks = ["FACT-001", "FACT-005", "FACT-023", "FACT-051", "FACT-081"]
    card_w, card_h = 350, 500
    centres = [(600, 615), (875, 565), (1150, 545), (1425, 565), (1700, 615)]
    angles = [9, 4.5, 0, -4.5, -9]  # PIL rotate is counter-clockwise
    used = []
    order = [0, 4, 1, 3, 2]  # draw outer first, centre last (front)
    for idx in order:
        f = FACTS[picks[idx]]
        layer = Image.new("RGBA", (card_w + 60, card_h + 60), (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        cx0, cy0 = 30, 30
        # shadow
        ld.rounded_rectangle((cx0 + 10, cy0 + 14, cx0 + card_w + 10, cy0 + card_h + 14),
                             radius=24, fill=(0, 0, 0, 150))
        ld.rounded_rectangle((cx0, cy0, cx0 + card_w, cy0 + card_h), radius=24,
                             fill=PANEL + (255,), outline=PANEL_EDGE + (255,), width=3)
        ld.rounded_rectangle((cx0, cy0, cx0 + card_w, cy0 + 13), radius=6, fill=AMBER + (255,))
        # text block sits on the side away from the neighbour overlap
        tw = 286 if idx == 2 else 238
        tx = cx0 + 28 if idx <= 2 else cx0 + card_w - 28 - tw
        ld.text((tx, cy0 + 28), str(f["year"]), font=FB(48), fill=AMBER)
        ty = cy0 + 104
        for ln in wrap(ld, f["title"], FR(25), tw):
            ld.text((tx, ty), ln, font=FR(25), fill=TEXT); ty += 34
        ld.rectangle([(tx, ty + 10), (tx + tw, ty + 13)], fill=PANEL_EDGE + (255,))
        ty += 28
        for ln in wrap(ld, ", ".join(f["credit"]), FR(19), tw):
            ld.text((tx, ty), ln, font=FR(19), fill=MUTED); ty += 26
        for ln in wrap(ld, f["organisation"], FR(18), tw):
            ld.text((tx, ty), ln, font=FR(18), fill=(120, 134, 168)); ty += 25
        id_x = tx if idx <= 2 else tx + tw - ld.textlength(f["id"], font=FR(19))
        ld.text((id_x, cy0 + card_h - 44), f["id"], font=FR(19), fill=(120, 134, 168))
        dot_x = tx + tw - 12 if idx <= 2 else tx
        ld.ellipse([(dot_x, cy0 + card_h - 40), (dot_x + 12, cy0 + card_h - 28)], fill=AMBER)
        used.append((f["id"], str(f["year"]), f["title"], ", ".join(f["credit"]), f["organisation"]))
        rot = layer.rotate(angles[idx], resample=Image.BICUBIC, expand=True)
        ccx, ccy = centres[idx]
        img.alpha_composite(rot, (ccx - rot.width // 2, ccy - rot.height // 2))
    bbox = add_banzai(img, 215, 1072, 215)
    VERIFY["sec-vis-08"] = {"banzai_bbox": bbox, "banzai_h": 215, "strings": [cap],
        "cards": used, "checks": "AI card-fan scene rejected; programmatic rebuild, card text read verbatim from ai-facts.json; no baked fact count"}
    return save(img, "sec-vis-08.png")

BUILDERS = {"04": build_04, "06": build_06, "07": build_07, "08": build_08,
            "09": build_09, "02": build_02, "05": build_05, "01": build_01, "03": build_03}

if __name__ == "__main__":
    names = sys.argv[1:] or list(BUILDERS)
    for n in names:
        BUILDERS[n]()
    with open(os.path.join(HERE, "batch3-verify.json"), "w") as fh:
        json.dump(VERIFY, fh, indent=1, ensure_ascii=False)
    print("verify json written:", list(VERIFY))
