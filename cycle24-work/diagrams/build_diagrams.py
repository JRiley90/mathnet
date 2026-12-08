#!/usr/bin/env python3
"""Build DIAG-01..09 final diagrams (programmatic + composites)."""
import math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np

OUT = "/home/hatch/workspace/commercial/mathnet/cycle24-work/diagrams"
W, H = 1920, 1080
BG = (13, 18, 38); PANEL = (20, 27, 54); PANEL2 = (26, 34, 66)
CYAN = (56, 225, 232); TEXT = (232, 236, 248); MUT = (154, 167, 199)
AMBER = (245, 185, 66); RED = (255, 107, 107); GREEN = (74, 222, 128)
FD = "/usr/share/fonts/truetype/dejavu/"
def F(sz, bold=False): return ImageFont.truetype(FD + ("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"), sz)
def canvas(): return Image.new("RGB", (W, H), BG)
def title(d, t, sub=None):
    d.text((60, 44), t, font=F(52, True), fill=TEXT)
    if sub: d.text((60, 112), sub, font=F(30), fill=MUT)
def panel(d, x0, y0, x1, y1, fill=PANEL):
    d.rounded_rectangle([x0, y0, x1, y1], 24, fill=fill, outline=(52, 64, 110), width=2)
def arrow(d, x0, y0, x1, y1, col=CYAN, wdt=6):
    d.line([x0, y0, x1, y1], fill=col, width=wdt)
    ang = math.atan2(y1 - y0, x1 - x0)
    for da in (2.65, -2.65):
        d.line([x1, y1, x1 + 26 * math.cos(ang + da), y1 + 26 * math.sin(ang + da)], fill=col, width=wdt)
def save(im, name): im.save(f"{OUT}/{name}.png"); print("saved", name)

# ---------- DIAG-01 McCulloch-Pitts ----------
def d01():
    im = canvas(); d = ImageDraw.Draw(im)
    title(d, "The McCulloch–Pitts neuron", "An all-or-none logic neuron · 1943")
    cx, cy, r = 960, 470, 150
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=PANEL2, outline=CYAN, width=5)
    d.text((cx, cy - 58), "threshold", font=F(38, True), fill=TEXT, anchor="mm")
    d.text((cx, cy + 2), "unit", font=F(38, True), fill=TEXT, anchor="mm")
    d.text((cx, cy + 62), "Σ inputs ≥ θ ?", font=F(34), fill=CYAN, anchor="mm")
    ys = [240, 350, 460, 570]
    for i, y in enumerate(ys):
        d.ellipse([190, y - 26, 242, y + 26], fill=PANEL2, outline=GREEN, width=4)
        d.text((216, y), "+", font=F(36, True), fill=GREEN, anchor="mm")
        arrow(d, 250, y, cx - r - 12, cy + (y - 405) // 6, GREEN, 5)
    d.text((216, 160), "excitatory inputs", font=F(32, True), fill=GREEN, anchor="mm")
    d.text((216, 640), "each adds to the sum", font=F(26), fill=MUT, anchor="mm")
    vy = 730
    d.ellipse([190, vy - 26, 242, vy + 26], fill=PANEL2, outline=RED, width=4)
    d.text((216, vy), "−", font=F(40, True), fill=RED, anchor="mm")
    d.line([250, vy, cx - 90, cy + 130], fill=RED, width=6)
    d.line([cx - 118, cy + 108, cx - 88, cy + 152], fill=RED, width=8)
    d.text((330, vy + 48), "inhibitory veto — one veto silences the unit", font=F(28, True), fill=RED)
    arrow(d, cx + r + 12, cy - 60, 1400, cy - 120, AMBER, 6)
    d.rounded_rectangle([1405, cy - 185, 1860, cy - 55], 18, fill=(52, 42, 12), outline=AMBER, width=3)
    d.text((1632, cy - 120), "FIRES", font=F(44, True), fill=AMBER, anchor="mm")
    arrow(d, cx + r + 12, cy + 70, 1400, cy + 130, MUT, 5)
    d.rounded_rectangle([1405, cy + 65, 1860, cy + 195], 18, fill=PANEL, outline=MUT, width=3)
    d.text((1632, cy + 130), "does not fire", font=F(38, True), fill=MUT, anchor="mm")
    d.text((1632, cy - 225), "output", font=F(28, True), fill=TEXT, anchor="mm")
    # inset AND OR NOT
    panel(d, 60, 820, 1860, 1030)
    d.text((95, 848), "Networks of these can realise logical expressions:", font=F(30, True), fill=TEXT)
    items = [("AND", "fires only if every input fires"), ("OR", "fires if any input fires"),
             ("NOT", "a veto line: fires only when its input is silent")]
    for i, (h, b) in enumerate(items):
        x = 110 + i * 600
        d.text((x, 905), h, font=F(40, True), fill=CYAN)
        # wrap manually
        words = b.split(); lines = []; cur = ""
        for wd in words:
            if d.textlength(cur + " " + wd, font=F(27)) > 520: lines.append(cur); cur = wd
            else: cur = (cur + " " + wd).strip()
        lines.append(cur)
        for j, ln in enumerate(lines): d.text((x, 958 + j * 34), ln, font=F(27), fill=MUT)
    save(im, "diag-01-mcculloch-pitts-neuron")

# ---------- DIAG-02 Shannon tree ----------
def d02():
    im = canvas(); d = ImageDraw.Draw(im)
    title(d, "Shannon's chess tree", "Why brute force cannot play chess · 1950")
    # cone highlight
    cone = [(300, 540), (1050, 250), (1050, 830)]
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    od.polygon(cone, fill=(56, 225, 232, 36))
    im.paste(Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB"), (0, 0)); d = ImageDraw.Draw(im)
    random.seed(7)
    # tree levels
    levels = [(300, [540]), (520, [380, 540, 700]), (740, [270, 380, 470, 540, 620, 700, 810]),
              (960, [220, 290, 360, 430, 500, 540, 580, 650, 720, 790, 860])]
    for li in range(len(levels) - 1):
        x0, ys0 = levels[li]; x1, ys1 = levels[li + 1]
        for y0 in ys0:
            for y1 in ys1:
                if abs(y1 - y0) <= 180: d.line([x0, y0, x1, y1], fill=(70, 90, 150), width=3)
    for x, ys in levels:
        for y in ys: d.ellipse([x - 13, y - 13, x + 13, y + 13], fill=CYAN, outline=TEXT, width=2)
    # explosion dots beyond
    for i in range(140):
        x = random.randint(1030, 1500); y = random.randint(285, 890)
        d.ellipse([x, y, x + 7, y + 7], fill=(90, 110, 170))
    d.text((300, 600), "one position", font=F(28, True), fill=TEXT, anchor="mm")
    d.text((740, 900), "≈30 legal moves at each turn", font=F(30, True), fill=CYAN, anchor="mm")
    d.text((1290, 160), "≈40 moves deep", font=F(32, True), fill=TEXT, anchor="mm")
    d.text((1290, 210), "≈10¹²⁰ possible games", font=F(44, True), fill=AMBER, anchor="mm")
    panel(d, 1150, 700, 1860, 1030)
    d.text((1185, 728), "Shannon's answer:", font=F(32, True), fill=TEXT)
    lines = ["score positions approximately,", "search a few moves deep —", "the highlighted cone —", "and prune the rest."]
    for i, ln in enumerate(lines): d.text((1185, 780 + i * 42), ln, font=F(30), fill=MUT)
    d.text((600, 290), "searched cone", font=F(26, True), fill=CYAN, anchor="mm")
    d.text((60, 1035), "Tree drawn schematically — the real tree is far too large to draw.", font=F(24), fill=MUT)
    save(im, "diag-02-shannon-chess-tree")

# ---------- DIAG-03 imitation game ----------
def person(d, x, y, col, label):
    # filled person silhouette (professional icon, not a stick figure)
    d.ellipse([x - 24, y - 78, x + 24, y - 30], fill=col)
    d.polygon([(x - 24, y + 48), (x - 24, y - 22), (x + 24, y - 22), (x + 24, y + 48)], fill=col)
    d.line([x - 24, y - 14, x - 40, y + 30], fill=col, width=13)
    d.line([x + 24, y - 14, x + 40, y + 30], fill=col, width=13)
    d.line([x - 12, y + 44, x - 16, y + 98], fill=col, width=14)
    d.line([x + 12, y + 44, x + 16, y + 98], fill=col, width=14)
    d.text((x, y + 125), label, font=F(26, True), fill=col, anchor="mm")

def d03():
    im = canvas(); d = ImageDraw.Draw(im)
    title(d, "The imitation game", "Turing replaces the question · 1950")
    # Panel A interrogator
    panel(d, 60, 200, 560, 800)
    d.text((310, 240), "THE INTERROGATOR", font=F(30, True), fill=CYAN, anchor="mm")
    person(d, 310, 430, TEXT, "asks questions")
    d.rounded_rectangle([160, 620, 460, 720], 12, fill=PANEL2, outline=MUT, width=3)
    d.text((310, 655), "teletype", font=F(28, True), fill=TEXT, anchor="mm")
    d.text((310, 692), "typed text only", font=F(21), fill=MUT, anchor="mm")
    # Panel B two rooms
    panel(d, 610, 200, 1270, 800)
    d.text((940, 240), "TWO HIDDEN ROOMS", font=F(30, True), fill=CYAN, anchor="mm")
    d.rounded_rectangle([650, 300, 920, 740], 14, outline=AMBER, width=3)
    person(d, 785, 480, AMBER, "the man")
    d.text((785, 655), "imitates the woman", font=F(24), fill=MUT, anchor="mm")
    d.rounded_rectangle([960, 300, 1230, 740], 14, outline=GREEN, width=3)
    person(d, 1095, 480, GREEN, "the woman")
    d.text((1095, 655), "helps the", font=F(24), fill=MUT, anchor="mm")
    d.text((1095, 688), "interrogator", font=F(24), fill=MUT, anchor="mm")
    # Panel C machine
    panel(d, 1320, 200, 1860, 800)
    d.text((1590, 240), "THE SWAP", font=F(30, True), fill=CYAN, anchor="mm")
    d.rounded_rectangle([1420, 340, 1760, 560], 14, fill=PANEL2, outline=CYAN, width=4)
    # machine cabinet: dials, vent grille, paper-tape slot
    for i, dx in enumerate([1485, 1560, 1635]):
        d.ellipse([dx - 22, 378, dx + 22, 422], outline=CYAN, width=4)
        d.line([dx, 400, dx + 12, 388], fill=CYAN, width=4)
    for i in range(4):
        d.line([1460, 455 + i * 18, 1720, 455 + i * 18], fill=CYAN, width=4)
    d.rounded_rectangle([1500, 522, 1680, 540], 6, fill=CYAN)
    d.text((1590, 600), "a machine takes", font=F(30, True), fill=TEXT, anchor="mm")
    d.text((1590, 642), "the man's part", font=F(30, True), fill=TEXT, anchor="mm")
    d.text((1590, 700), "can it fool the interrogator", font=F(24), fill=MUT, anchor="mm")
    d.text((1590, 732), "as often as the man did?", font=F(24), fill=MUT, anchor="mm")
    arrow(d, 565, 500, 605, 500); arrow(d, 1275, 500, 1315, 500)
    d.rounded_rectangle([360, 850, 1560, 980], 20, fill=(52, 42, 12), outline=AMBER, width=3)
    d.text((960, 915), "“Can machines think?”  →  “Can it imitate?”", font=F(42, True), fill=AMBER, anchor="mm")
    save(im, "diag-03-imitation-game")

# ---------- DIAG-06 four colour ----------
def d06():
    from scipy.spatial import Voronoi
    rng = np.random.default_rng(42)
    pts = rng.uniform([0, 0], [1150, 780], size=(22, 2))
    # add frame points to bound cells
    frame = np.array([[-200, -200], [1350, -200], [-200, 980], [1350, 980], [575, -200], [575, 980], [-200, 390], [1350, 390]])
    allpts = np.vstack([pts, frame])
    vor = Voronoi(allpts)
    adj = {i: set() for i in range(22)}
    for a, b in vor.ridge_points:
        if a < 22 and b < 22: adj[a].add(b); adj[b].add(a)
    # 4-colour backtracking
    order = sorted(range(22), key=lambda i: -len(adj[i]))
    col = {}
    def bt(k):
        if k == len(order): return True
        i = order[k]
        for c in range(4):
            if all(col.get(j) != c for j in adj[i]):
                col[i] = c
                if bt(k + 1): return True
                del col[i]
        return False
    assert bt(0), "4-colouring failed"
    for i in range(22):
        for j in adj[i]: assert col[i] != col[j]
    im = canvas(); d = ImageDraw.Draw(im)
    title(d, "The four-colour theorem", "Four colours always suffice for a map · 1976")
    ox, oy = 60, 190
    cols = [(56, 225, 232), (245, 185, 66), (74, 222, 128), (255, 107, 107)]
    # fill map box first (corner cell belongs to a frame point; cyan differs from its amber/green neighbours)
    d.rectangle([ox, oy, ox + 1150, oy + 780], fill=cols[0])
    # highlight pair: first adjacent pair; leader to shared border midpoint
    pair = next((i, j) for i in range(22) for j in adj[i] if j > i)
    shared = None
    for (a, b), rv in zip(vor.ridge_points, vor.ridge_vertices):
        if {a, b} == set(pair) and -1 not in rv:
            shared = ((vor.vertices[rv[0]][0] + vor.vertices[rv[1]][0]) / 2 + ox,
                      (vor.vertices[rv[0]][1] + vor.vertices[rv[1]][1]) / 2 + oy)
    for i in range(22):
        reg = vor.regions[vor.point_region[i]]
        if -1 in reg or len(reg) == 0: continue
        poly = [(vor.vertices[v][0] + ox, vor.vertices[v][1] + oy) for v in reg]
        # clip roughly to map box by drawing then covering outside later
        d.polygon(poly, fill=cols[col[i]], outline=(10, 14, 30), width=3)
    # cover outside map box
    d.rectangle([0, 0, W, oy], fill=BG); d.rectangle([0, oy + 780, W, H], fill=BG)
    d.rectangle([0, 0, ox, H], fill=BG); d.rectangle([ox + 1150, 0, W, H], fill=BG)
    title(d, "The four-colour theorem", "Four colours always suffice for a map · 1976")
    d.rectangle([ox, oy, ox + 1150, oy + 780], outline=MUT, width=3)
    for i in pair:
        reg = vor.regions[vor.point_region[i]]
        poly = [(vor.vertices[v][0] + ox, vor.vertices[v][1] + oy) for v in reg]
        d.line(poly + [poly[0]], fill=(255, 255, 255), width=7)
    mx, my = shared if shared else ((pts[pair[0]][0] + pts[pair[1]][0]) / 2 + ox, (pts[pair[0]][1] + pts[pair[1]][1]) / 2 + oy)
    d.ellipse([mx - 9, my - 9, mx + 9, my + 9], fill=(255, 255, 255))
    d.line([mx, my, 1290, 330], fill=TEXT, width=3)
    panel(d, 1260, 200, 1860, 970)
    d.text((1295, 240), "neighbours always", font=F(34, True), fill=TEXT)
    d.text((1295, 284), "differ — checked pair", font=F(34, True), fill=TEXT)
    d.text((1295, 328), "by pair in this map", font=F(34, True), fill=TEXT)
    lines = ["1,936 configurations", "checked", "over 1,000 hours of", "computer time", "1976"]
    y = 470
    for ln in lines:
        d.text((1295, y), ln, font=F(34, True), fill=AMBER); y += 56
    d.text((1295, 775), "Exactly 4 colours used.", font=F(28), fill=MUT)
    d.text((1295, 817), "This diagram itself", font=F(28), fill=MUT)
    d.text((1295, 859), "satisfies the theorem.", font=F(28), fill=MUT)
    print("DIAG-06 adjacency verified:", sum(len(v) for v in adj.values()) // 2, "pairs, colours used:", len(set(col.values())))
    save(im, "diag-06-four-colour-map")

# ---------- DIAG-07 chess ----------
def d07():
    fen = "4r3/8/2p2PPk/1p1r4/pP2p1R1/P1B5/2P2K2/8"
    glyph = {"k": "♚", "q": "♛", "r": "♜", "b": "♝", "n": "♞", "p": "♟"}
    board = {}
    for ri, row in enumerate(fen.split("/")):
        rank = 8 - ri; f = 0
        for ch in row:
            if ch.isdigit(): f += int(ch)
            else:
                board[(f, rank)] = ch; f += 1
    im = canvas(); d = ImageDraw.Draw(im)
    title(d, "Deep Blue — the fail-safe move", "Game 1, Kasparov vs Deep Blue · 3 May 1997")
    bx, by, sq = 120, 190, 104
    light, dark = (238, 220, 190), (160, 110, 70)
    for f in range(8):
        for r in range(1, 9):
            x = bx + f * sq; y = by + (8 - r) * sq
            d.rectangle([x, y, x + sq, y + sq], fill=light if (f + r) % 2 == 0 else dark)
    d.rectangle([bx, by, bx + 8 * sq, by + 8 * sq], outline=TEXT, width=4)
    files = "abcdefgh"
    for f in range(8):
        d.text((bx + f * sq + sq // 2, by + 8 * sq + 28), files[f], font=F(30, True), fill=MUT, anchor="mm")
    for r in range(1, 9):
        d.text((bx - 34, by + (8 - r) * sq + sq // 2), str(r), font=F(30, True), fill=MUT, anchor="mm")
    def sqxy(f, r): return bx + f * sq + sq // 2, by + (8 - r) * sq + sq // 2
    # arrow d5->d1 under pieces? draw arrow first then pieces
    x0, y0 = sqxy(3, 5); x1, y1 = sqxy(3, 1)
    d.line([x0, y0, x1, y1], fill=(220, 40, 40), width=12)
    d.polygon([(x1 - 22, y1 - 40), (x1 + 22, y1 - 40), (x1, y1 + 6)], fill=(220, 40, 40))
    for (f, r), ch in board.items():
        x, y = sqxy(f, r)
        white = ch.isupper()
        fill = (250, 250, 250) if white else (25, 25, 30)
        stroke = (25, 25, 30) if white else (240, 240, 240)
        d.text((x, y + 4), glyph[ch.lower()], font=F(84), fill=fill, anchor="mm", stroke_width=2, stroke_fill=stroke)
    d.text((x0 + 60, (y0 + y1) // 2), "44...Rd1", font=F(34, True), fill=(255, 90, 90))
    panel(d, 1080, 200, 1860, 1020)
    d.text((1115, 245), "44...Rd1 — the", font=F(40, True), fill=TEXT)
    d.text((1115, 295), "fail-safe move", font=F(40, True), fill=TEXT)
    lines = ["200 million positions", "per second", "", "3 May 1997", "", "Kasparov won", "this game"]
    y = 420
    for ln in lines:
        if ln: d.text((1115, y), ln, font=F(36, True), fill=AMBER)
        y += 52
    d.text((1115, 880), "White at bottom.", font=F(28), fill=MUT)
    d.text((1115, 922), "Position after 44.f6,", font=F(28), fill=MUT)
    d.text((1115, 964), "Black to move.", font=F(28), fill=MUT)
    print("DIAG-07 pieces:", len(board), sorted(board.items()))
    save(im, "diag-07-deep-blue-rd1")

# ---------- DIAG-09 log bars ----------
def d09():
    im = canvas(); d = ImageDraw.Draw(im)
    title(d, "Go positions vs atoms", "A logarithmic comparison · 2016")
    x0 = 120
    px = 8  # pixels per decade, exact
    def bar(y, dec, col, label, value):
        x_end = x0 + dec * px - 1  # inclusive end: dec*8 pixels wide
        # label above the bar so text width never sets bar length;
        # value follows the label (right-aligning at a short bar's end would collide)
        d.text((x0, y - 34), label, font=F(32, True), fill=TEXT, anchor="lm")
        vx = x0 + d.textlength(label, font=F(32, True)) + 26
        d.text((vx, y - 34), value, font=F(36, True), fill=col, anchor="lm")
        d.rounded_rectangle([x0, y, x_end, y + 90], 12, fill=col)
        return x_end
    cyan_end = bar(330, 80, CYAN, "atoms in the observable universe", "≈ 10⁸⁰")
    amber_end = bar(540, 170, AMBER, "legal Go positions on 19×19", "≈ 10¹⁷⁰")
    # axis ticks every 20 decades
    for dec in range(0, 181, 20):
        x = x0 + dec * px
        d.line([x, 680, x, 702], fill=MUT, width=3)
        d.text((x, 730), f"10{str(dec).translate(str.maketrans('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹'))}", font=F(24), fill=MUT, anchor="mm")
    d.text(((x0 + x0 + 180 * px) // 2, 775), "each equal step = ten times more (log scale)", font=F(26), fill=MUT, anchor="mm")
    # gap bracket: cyan end -> amber end
    gx0, gx1 = cyan_end, amber_end
    d.line([gx0, 240, gx1, 240], fill=TEXT, width=4)
    d.line([gx0, 228, gx0, 252], fill=TEXT, width=4); d.line([gx1, 228, gx1, 252], fill=TEXT, width=4)
    d.text(((gx0 + gx1) // 2, 198), "≈ 10⁹⁰ times more", font=F(36, True), fill=TEXT, anchor="mm")
    d.rounded_rectangle([120, 800, 980, 930], 18, fill=(52, 42, 12), outline=AMBER, width=3)
    d.text((550, 865), "positions, not games", font=F(44, True), fill=AMBER, anchor="mm")
    # mini 19x19 board icon
    bx, by, s = 1620, 300, 13
    d.rectangle([bx - 14, by - 14, bx + 18 * s + 14, by + 18 * s + 14], fill=(220, 180, 120))
    for i in range(19):
        d.line([bx + i * s, by, bx + i * s, by + 18 * s], fill=(60, 45, 25), width=1)
        d.line([bx, by + i * s, bx + 18 * s, by + i * s], fill=(60, 45, 25), width=1)
    for (i, j, c) in [(3, 3, (20, 20, 20)), (15, 15, (250, 250, 250)), (9, 9, (20, 20, 20)), (15, 3, (250, 250, 250))]:
        d.ellipse([bx + i * s - 6, by + j * s - 6, bx + i * s + 6, by + j * s + 6], fill=c)
    d.text((bx + 9 * s, by + 18 * s + 44), "19×19 board", font=F(26, True), fill=TEXT, anchor="mm")
    print("DIAG-09 bar px: 80->", 80 * px, "170->", 170 * px, "ratio ok:", abs((170 * px) / (80 * px) - 170 / 80) < 1e-9)
    save(im, "diag-09-go-positions-vs-atoms")

# ---------- composites ----------
def load_scene(p):
    im = Image.open(p).convert("RGB")
    # cover-crop to 1920x1080
    s = max(W / im.width, H / im.height)
    im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1))
    x = (im.width - W) // 2; y = (im.height - H) // 2
    return im.crop((x, y, x + W, y + H))

def banzai_inset(im, x, y, size=190):
    # Jake's bar (8 Dec): real reference Banzai cut out and composited in,
    # no square/circle frame, no AI-invented hyena. Bottom-align at y+size.
    bz = Image.open(f"{OUT}/banzai-cutout.png").convert("RGBA")
    h = int(size * 1.18); w = int(bz.width * h / bz.height)
    bz = bz.resize((w, h), Image.LANCZOS)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    sil = Image.new("RGBA", (w, h), (0, 0, 0, 140))
    sil.putalpha(bz.split()[3].point(lambda v: int(v * 0.55)))
    sh.paste(sil, (x + 6, y + size - h + 8), sil)
    im = Image.alpha_composite(im.convert("RGBA"), sh.filter(ImageFilter.GaussianBlur(6))).convert("RGB")
    im.paste(bz, (x, y + size - h), bz)
    return im

def glass_panel(im, x0, y0, x1, y1):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    od.rounded_rectangle([x0, y0, x1, y1], 24, fill=(10, 14, 30, 215), outline=(56, 225, 232, 255), width=3)
    return Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")

def d04():
    im = load_scene(f"{OUT}/media-generation-diag04-z3-scene-0-94f3b56a-8bb1-4af5-81ae-1ed3cbcef7fb.webp")
    im = glass_panel(im, 1170, 150, 1870, 930)
    d = ImageDraw.Draw(im)
    d.text((1210, 195), "Zuse Z3", font=F(54, True), fill=TEXT)
    lines = ["12 May 1941", "more than 2,000 relays", "64 numbers of 22 bits", "destroyed in an air raid, 1943"]
    y = 300
    for ln in lines:
        d.text((1210, y), ln, font=F(37, True), fill=AMBER); y += 64
    d.text((1210, 590), "Rows of relays, a punched-film", font=F(28), fill=MUT)
    d.text((1210, 630), "program tape, and a keyboard", font=F(28), fill=MUT)
    d.text((1210, 670), "panel — a programmable", font=F(28), fill=MUT)
    d.text((1210, 710), "machine built from relays.", font=F(28), fill=MUT)
    im = banzai_inset(im, 1640, 720, 190)
    save(im, "diag-04-zuse-z3")

def d05():
    im = load_scene(f"{OUT}/media-generation-diag05-mark1-scene-0-2f22394c-3922-4437-bbef-39f863d03f79.webp")
    d = ImageDraw.Draw(im)
    # overlay exact 20x20 photocell grid on left panel (relative coords measured on 2048-wide render, scaled)
    gx0, gy0, gx1, gy1 = 150, 150, 660, 745
    d.rounded_rectangle([gx0 - 18, gy0 - 18, gx1 + 18, gy1 + 18], 10, fill=(24, 22, 20), outline=(120, 100, 70), width=3)
    cw = (gx1 - gx0) / 20; ch = (gy1 - gy0) / 20
    for i in range(20):
        for j in range(20):
            cx = gx0 + i * cw + cw / 2; cy = gy0 + j * ch + ch / 2; r = min(cw, ch) * 0.36
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(52, 46, 38), outline=(214, 176, 110), width=2)
            d.ellipse([cx - r * 0.45, cy - r * 0.45, cx + r * 0.45, cy + r * 0.45], fill=(16, 15, 14))
    print("DIAG-05 grid overlay: 20x20 =", 20 * 20)
    im = glass_panel(im, 60, 790, 1860, 1040)
    d = ImageDraw.Draw(im)
    d.text((95, 818), "Mark I Perceptron — 23 June 1960", font=F(40, True), fill=TEXT)
    stages = ["400 photocells\n(20×20 grid)", "random\nplugboard", "512 association\nunits", "8 response\nunits"]
    xs = [120, 560, 980, 1420]
    for i, (x, s) in enumerate(zip(xs, stages)):
        for j, ln in enumerate(s.split("\n")):
            d.text((x, 885 + j * 40), ln, font=F(32, True), fill=AMBER if j == 0 else MUT)
        if i < 3: arrow(d, x + 300, 920, xs[i + 1] - 30, 920, CYAN, 6)
    d.text((95, 990), "Electric motors turned the potentiometer dials as it learned.", font=F(26), fill=MUT)
    im = banzai_inset(im, 1685, 805, 160)
    save(im, "diag-05-mark-i-perceptron")

def d08():
    im = load_scene(f"{OUT}/media-generation-diag08-kepler-scene2-0-04ddb3d5-2e85-4a7f-a94a-73c8b1750179.webp")
    # desaturate the lower gold row -> single highlighted layer (boundary in the dark gap between gold rows)
    a = np.asarray(im).astype(np.float32)
    h = a.shape[0]
    y0 = int(h * 0.61)
    band = a[y0:]
    r, g, b = band[..., 0], band[..., 1], band[..., 2]
    mx = np.maximum(np.maximum(r, g), b); mn = np.minimum(np.minimum(r, g), b)
    sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1), 0)
    amber = (r > b + 18) & (sat > 0.18) & (r > 60)
    lum = 0.299 * r + 0.587 * g + 0.114 * b
    for c in range(3):
        ch = band[..., c]; ch[amber] = np.clip(lum[amber] * 1.06, 0, 255)
    a[y0:] = band
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    print("DIAG-08 desaturated amber px in lower band:", int(amber.sum()))
    im = glass_panel(im, 1170, 150, 1870, 930)
    d = ImageDraw.Draw(im)
    d.text((1210, 195), "Kepler's packing", font=F(50, True), fill=TEXT)
    lines = ["1611 conjecture", "1998 proof", "12 referees: '99% certain'", "11 years: Flyspeck", "10 August 2014", "formal proof complete"]
    y = 300
    for ln in lines:
        d.text((1210, y), ln, font=F(36, True), fill=AMBER); y += 60
    d.text((1210, 700), "Equal spheres, face-centred", font=F(28), fill=MUT)
    d.text((1210, 740), "cubic stacking — one layer", font=F(28), fill=MUT)
    d.text((1210, 780), "highlighted.", font=F(28), fill=MUT)
    im = banzai_inset(im, 1640, 720, 190)
    save(im, "diag-08-kepler-packing")

if __name__ == "__main__":
    d01(); d02(); d03(); d06(); d07(); d09(); d04(); d05(); d08()

# ================= BATCH 2 (DIAG-10..18) =================

# ---------- DIAG-10 Go boards ----------
def sgf_to_xy(s):
    return ord(s[0]) - 97, 20 - (ord(s[1]) - 96)  # x: 0..18 left->right, y: 1..19 bottom->top

def west_to_xy(s):
    cols = "ABCDEFGHJKLMNOPQRST"
    return cols.index(s[0]), int(s[1:])

def go_replay(moves):
    """moves: list of (colour, (x,y1based)). Returns board dict {(x,y):'B'/'W'}, captures count."""
    board = {}
    captures = 0
    def group(sx, sy):
        col = board[(sx, sy)]; seen = set(); stack = [(sx, sy)]; libs = 0
        while stack:
            x, y = stack.pop()
            if (x, y) in seen: continue
            seen.add((x, y))
            for dx, dy in ((1,0),(-1,0),(0,1),(0,-1)):
                nx, ny = x+dx, y+dy
                if not (0 <= nx < 19 and 1 <= ny <= 19): continue
                if (nx, ny) not in board: libs += 1
                elif board[(nx, ny)] == col and (nx, ny) not in seen: stack.append((nx, ny))
        return seen, libs
    for col, (x, y) in moves:
        assert (x, y) not in board, f"occupied {(x,y)}"
        board[(x, y)] = col
        opp = 'W' if col == 'B' else 'B'
        for dx, dy in ((1,0),(-1,0),(0,1),(0,-1)):
            nx, ny = x+dx, y+dy
            if board.get((nx, ny)) == opp:
                g, libs = group(nx, ny)
                if libs == 0:
                    captures += len(g)
                    for p in g: del board[p]
        g, libs = group(x, y)
        assert libs > 0, f"suicide at {(x,y)}"
    return board, captures

G2_B = "Q16 C16 P4 O3 C6 N4 J17 Q5 C4 B3 B4 D5 D3 D2 K4 E16 R15 O16 P10".split()
G2_W = "D4 R4 P3 Q3 F3 R6 D10 R5 C3 C5 B5 B6 E4 C7 C13 R14 Q14 Q11".split()
G4_SGF = ("pd dp cd qp op oq nq pq cn fq mp po iq ec hd cg ed cj dc bp nc qi ep eo dk fp ck dj ej ei fi eh fh "
          "bj fk fg gg ff gf mc md lc nb id hc jg pj pi oj oi ni nh mh ng mg mi nj mf li ne nd mj lf mk me nf lh "
          "qj kk ik ji gh hj ge he fd fc ki").split()

def go_moves_g2():
    mv = []
    for i in range(19):
        mv.append(('B', west_to_xy(G2_B[i])))
        if i < 18: mv.append(('W', west_to_xy(G2_W[i])))
    return mv

def go_moves_g4():
    return [('B' if i % 2 == 0 else 'W', sgf_to_xy(s)) for i, s in enumerate(G4_SGF)]

def draw_go_board(d, ox, oy, cell, board, ring=None, mark=None, file_hl=None, dots=()):
    cols = "ABCDEFGHJKLMNOPQRST"
    bw = cell * 18
    pad = 44
    d.rounded_rectangle([ox-pad, oy-pad, ox+bw+pad, oy+bw+pad], 14, fill=(224, 186, 122), outline=(120, 88, 44), width=3)
    if file_hl is not None:
        fx = ox + file_hl * cell
        d.rectangle([fx-cell//2, oy, fx+cell//2, oy+bw], fill=(240, 120, 90))
    for i in range(19):
        d.line([ox+i*cell, oy, ox+i*cell, oy+bw], fill=(60, 44, 20), width=2)
        d.line([ox, oy+i*cell, ox+bw, oy+i*cell], fill=(60, 44, 20), width=2)
    for hx in (3, 9, 15):
        for hy in (3, 9, 15):
            cx, cy = ox+hx*cell, oy+hy*cell
            d.ellipse([cx-5, cy-5, cx+5, cy+5], fill=(60, 44, 20))
    for i, ch in enumerate(cols):
        d.text((ox+i*cell, oy-26), ch, font=F(21, True), fill=(60, 44, 20), anchor="mm")
        d.text((ox+i*cell, oy+bw+26), ch, font=F(21, True), fill=(60, 44, 20), anchor="mm")
    for r in range(1, 20):
        y = oy + (19-r)*cell
        d.text((ox-26, y), str(r), font=F(21, True), fill=(60, 44, 20), anchor="mm")
        d.text((ox+bw+26, y), str(r), font=F(21, True), fill=(60, 44, 20), anchor="mm")
    def xy(x, y): return ox + x*cell, oy + (19-y)*cell
    r = cell * 0.47
    for (x, y), col in board.items():
        cx, cy = xy(x, y)
        if col == 'B':
            d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=(24, 24, 28), outline=(0, 0, 0), width=2)
            d.ellipse([cx-r*0.45, cy-r*0.55, cx-r*0.05, cy-r*0.15], fill=(90, 95, 110))
        else:
            d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=(246, 244, 238), outline=(120, 115, 100), width=2)
            d.ellipse([cx-r*0.45, cy-r*0.55, cx-r*0.05, cy-r*0.15], fill=(255, 255, 255))
    for (x, y) in dots:
        cx, cy = xy(x, y)
        for k in range(12):
            a = k * math.pi / 6
            px, py = cx + (r+5)*math.cos(a), cy + (r+5)*math.sin(a)
            d.ellipse([px-3, py-3, px+3, py+3], fill=RED)
    if mark is not None:
        cx, cy = xy(*mark)
        d.ellipse([cx-r-7, cy-r-7, cx+r+7, cy+r+7], outline=AMBER, width=5)
    if ring is not None:
        cx, cy = xy(*ring)
        d.ellipse([cx-r-8, cy-r-8, cx+r+8, cy+r+8], outline=RED, width=6)

def d10():
    b2, cap2 = go_replay(go_moves_g2())
    b4, cap4 = go_replay(go_moves_g4())
    assert b2[west_to_xy("P10")] == 'B' and b2[west_to_xy("Q11")] == 'W', "G2 key stones"
    assert len(b2) == 37 - cap2, (len(b2), cap2)
    assert b4[west_to_xy("L11")] == 'W' and b4[west_to_xy("K11")] == 'B' and b4[west_to_xy("M11")] == 'B', "G4 wedge"
    assert west_to_xy("L12") not in b4 and west_to_xy("L10") not in b4, "G4 liberties empty"
    assert len(b4) == 78 - cap4, (len(b4), cap4)
    print(f"DIAG-10 replay: G2 stones={len(b2)} captures={cap2}; G4 stones={len(b4)} captures={cap4}")
    im = canvas(); d = ImageDraw.Draw(im)
    title(d, "Two one-in-ten-thousand moves", "AlphaGo v Lee Sedol · March 2016")
    cell = 37
    d.text((500, 160), "Game 2 — 10 March 2016", font=F(30, True), fill=TEXT, anchor="mm")
    d.text((1420, 160), "Game 4", font=F(30, True), fill=TEXT, anchor="mm")
    draw_go_board(d, 150, 227, cell, b2, ring=west_to_xy("P10"), mark=west_to_xy("Q11"), file_hl=14)
    draw_go_board(d, 1070, 227, cell, b4, ring=west_to_xy("L11"), dots=(west_to_xy("L12"), west_to_xy("L10")))
    panel(d, 70, 950, 930, 1035)
    d.text((500, 993), "Move 37 — P10, fifth-line shoulder hit · 1 in 10,000", font=F(27, True), fill=AMBER, anchor="mm")
    panel(d, 1010, 950, 1830, 1035)
    d.text((1420, 993), "Move 78 — L11 wedge · 1 in 10,000", font=F(29, True), fill=AMBER, anchor="mm")
    d.text((960, 1062), "Both positions replayed stone-by-stone from the match SGFs. Red ring: the move. Dotted points: liberties.", font=F(22), fill=MUT, anchor="mm")
    save(im, "diag-10-go-moves")

# ---------- DIAG-11 attention ----------
def d11():
    im = canvas(); d = ImageDraw.Draw(im)
    title(d, "Attention", "The Transformer idea · 2017")
    tokens = ["The", "cat", "sat", "on", "the", "mat"]
    weights = [0.35, 1.0, 0.8, 0.25, 0.3, 0.65]
    x0, tw, gap, ty = 210, 210, 42, 470
    centres = []
    for i, t in enumerate(tokens):
        x = x0 + i * (tw + gap); centres.append(x + tw // 2)
        hot = (t == "cat")
        d.rounded_rectangle([x, ty, x+tw, ty+84], 14, fill=(16, 44, 66) if hot else PANEL2,
                            outline=CYAN if hot else (90, 105, 160), width=4 if hot else 2)
        d.text((x+tw//2, ty+42), t, font=F(40, True), fill=CYAN if hot else TEXT, anchor="mm")
        chip = "Q·K·V" if hot else "K·V"
        d.text((x+tw//2, ty+118), chip, font=F(24, True), fill=AMBER if hot else MUT, anchor="mm")
    src = centres[1]
    for i, (cx, w) in enumerate(zip(centres, weights)):
        if i == 1:
            d.arc([src-44, ty-6-88, src+44, ty-6+88], start=180, end=360, fill=CYAN, width=7)
            continue
        hgt = 60 + abs(cx - src) * 0.16
        d.arc([min(src, cx), ty-6-hgt, max(src, cx), ty-6+hgt], start=180, end=360,
              fill=CYAN, width=max(3, int(3 + w * 11)))
    d.text((60, 185), "'cat' attends to every word — thicker arc, more weight (illustrative)", font=F(25, True), fill=CYAN)
    # Q/K/V panel
    panel(d, 60, 680, 1010, 1040)
    d.text((95, 712), "Every word carries three vectors:", font=F(30, True), fill=TEXT)
    rows = [("Q", CYAN, "what am I looking for", "the question this word asks"),
            ("K", AMBER, "what do I contain", "the label other words match against"),
            ("V", GREEN, "what do I pass on", "the content handed over when matched")]
    y = 768
    for letter, col, phrase, gloss in rows:
        d.ellipse([95, y, 145, y+50], fill=PANEL2, outline=col, width=3)
        d.text((120, y+25), letter, font=F(28, True), fill=col, anchor="mm")
        d.text((170, y+2), f"{letter} — {phrase}", font=F(29, True), fill=col)
        d.text((170, y+38), gloss, font=F(24), fill=MUT)
        y += 88
    # multi-head strip
    panel(d, 1050, 680, 1860, 1040)
    d.text((1085, 712), "Multi-head attention:", font=F(30, True), fill=TEXT)
    d.text((1085, 752), "several heads run in parallel,", font=F(26), fill=MUT)
    d.text((1085, 786), "each with its own arc pattern.", font=F(26), fill=MUT)
    head_cols = [CYAN, AMBER, GREEN]
    head_w = [[0.9, 0.3, 0.5, 0.2, 0.4, 0.7], [0.3, 0.8, 0.25, 0.6, 0.35, 0.5], [0.5, 0.4, 0.9, 0.3, 0.7, 0.25]]
    for h in range(3):
        yy = 850 + h * 62
        d.text((1085, yy+8), f"head {h+1}", font=F(24, True), fill=head_cols[h])
        sx = 1300
        for j, w in enumerate(head_w[h]):
            cx = sx + j * 92
            d.ellipse([cx-7, yy+8, cx+7, yy+22], fill=TEXT)
            if j > 0:
                d.arc([sx, yy+15-30, cx, yy+15+30], start=180, end=360, fill=head_cols[h], width=max(2, int(2 + w*6)))
    save(im, "diag-11-attention")

# ---------- DIAG-12 AlphaZero ----------
def d12():
    im = canvas(); d = ImageDraw.Draw(im)
    title(d, "AlphaZero — self-play from scratch", "Strength against training time (log scale)")
    px0, px1, py0, py1 = 190, 1150, 230, 860
    def X(t): return px0 + (math.log2(t) / 4.0) * (px1 - px0)
    lines = [("Elmo (shogi)", 640, CYAN, 1.5, "under 2 hours — Elmo (shogi)"),
             ("Stockfish (chess)", 470, GREEN, 4.0, "4 hours — Stockfish (chess)"),
             ("AlphaGo Lee (Go)", 300, AMBER, 8.0, "8 hours — AlphaGo Lee (Go)")]
    # grid
    for t in (1, 2, 4, 8, 16):
        d.line([X(t), py0, X(t), py1], fill=(40, 52, 96), width=2)
        d.text((X(t), py1+34), str(t), font=F(27, True), fill=MUT, anchor="mm")
    d.text(((px0+px1)//2, py1+78), "training hours (log scale)", font=F(27), fill=MUT, anchor="mm")
    d.line([px0, py0, px0, py1], fill=MUT, width=3); d.line([px0, py1, px1, py1], fill=MUT, width=3)
    d.text((px0, py0-34), "playing strength (schematic) ↑", font=F(26, True), fill=MUT)
    for name, ly, col, tc, lab in lines:
        d.line([px0, ly, px1, ly], fill=(120, 130, 170), width=2)
        d.text((430, ly-28), name, font=F(25, True), fill=TEXT)
    # curves: logistic in log2 t, plateau between lines; solve midpoint so curve(tc)=ly
    curves = []
    tops = {"Elmo (shogi)": 560, "Stockfish (chess)": 390, "AlphaGo Lee (Go)": 255}
    games = {"Elmo (shogi)": "shogi", "Stockfish (chess)": "chess", "AlphaGo Lee (Go)": "Go"}
    for name, ly, col, tc, lab in lines:
        top = tops[name]; base = py1 - 8; k = 2.6
        frac = (base - ly) / (base - top)
        m = math.log2(tc) - math.log(frac/(1-frac)) / k
        curves.append((name, ly, col, tc, lab, top, base, k, m))
    for name, ly, col, tc, lab, top, base, k, m in curves:
        pts = []
        for i in range(201):
            lt = 4.0 * i / 200
            t = 2 ** lt
            y = base - (base - top) / (1 + math.exp(-k * (lt - m)))
            pts.append((X(t), y))
        d.line(pts, fill=col, width=6)
        # numeric crossing check
        lo, hi = 0.0, 4.0
        for _ in range(60):
            mid = (lo+hi)/2
            y = base - (base - top) / (1 + math.exp(-k * (mid - m)))
            if y > ly: lo = mid
            else: hi = mid
        tcross = 2 ** ((lo+hi)/2)
        assert abs(tcross - tc) / tc < 0.01, (name, tcross, tc)
        print(f"DIAG-12 crossing {name}: {tcross:.3f}h (target {tc}h)")
        cx, cy = X(tc), ly
        d.ellipse([cx-11, cy-11, cx+11, cy+11], fill=col, outline=TEXT, width=3)
        labpos = {"Elmo (shogi)": (520, 700, "mm"), "Stockfish (chess)": (830, 482, "la"),
                  "AlphaGo Lee (Go)": (636, 338, "mm")}[name]
        d.text((labpos[0], labpos[1]), lab, font=F(24, True), fill=col, anchor=labpos[2])
        d.text((px1-14, top-40), games[name], font=F(26, True), fill=col, anchor="ra")
    panel(d, 1210, 230, 1860, 480)
    d.text((1245, 262), "vs Stockfish:", font=F(32, True), fill=TEXT)
    d.text((1245, 312), "28 wins, 0 losses, 72 draws", font=F(31, True), fill=GREEN)
    d.text((1245, 372), "vs 3-day AlphaGo Zero:", font=F(32, True), fill=TEXT)
    d.text((1245, 422), "60 wins to 40", font=F(31, True), fill=AMBER)
    panel(d, 1210, 510, 1860, 950)
    notes = ["schematic — crossing times", "from the paper.", "",
             "Stockfish and Elmo played", "with limits: 64 threads and", "1 GB of hash memory", "(the paper's conditions).", "",
             "Each curve races its own", "champion; heights are", "schematic, times are not."]
    y = 542
    for ln in notes:
        d.text((1245, y), ln, font=F(27, True) if "schematic" in ln else F(27), fill=AMBER if "schematic" in ln else MUT)
        y += 36
    save(im, "diag-12-alphazero")

# ---------- DIAG-13 parameter ladder ----------
def d13():
    im = canvas(); d = ImageDraw.Draw(im)
    title(d, "The parameter ladder", "Model size 2018–2022 · log scale")
    base_y, top_y = 880, 230
    pxd = (base_y - top_y) / 4.0  # 10^8 .. 10^12
    def Y(v): return base_y - (math.log10(v) - 8) * pxd
    for e, lab in ((8, "100M"), (9, "1B"), (10, "10B"), (11, "100B"), (12, "1T")):
        y = base_y - (e - 8) * pxd
        d.line([230, y, 1760, y], fill=(40, 52, 96), width=2)
        d.text((215, y), lab, font=F(26, True), fill=MUT, anchor="ra")
    d.line([230, top_y-20, 230, base_y], fill=MUT, width=3)
    d.line([230, base_y, 1760, base_y], fill=MUT, width=3)
    d.text((600, top_y-34), "parameters (log scale) ↑", font=F(26, True), fill=MUT)
    bars = [("BERT-Large", "340M", "(2018)", 340e6, CYAN), ("GPT-2", "1.5B", "(2019)", 1.5e9, (200, 130, 255)),
            ("GPT-3", "175B", "(2020)", 175e9, AMBER), ("PaLM", "540B", "(2022)", 540e9, GREEN)]
    xs = [420, 800, 1180, 1560]; bw = 220
    for (name, val, yr, v, col), cx in zip(bars, xs):
        y = Y(v)
        d.rounded_rectangle([cx-bw//2, y, cx+bw//2, base_y], 10, fill=(col[0]//5, col[1]//5, col[2]//5), outline=col, width=4)
        d.text((cx, base_y+36), name, font=F(30, True), fill=TEXT, anchor="mm")
        d.text((cx, base_y+74), val, font=F(28, True), fill=col, anchor="mm")
        d.text((cx, base_y+110), yr, font=F(25), fill=MUT, anchor="mm")
        print(f"DIAG-13 {name}: top y={y:.1f} height={base_y-y:.1f}px log10={math.log10(v):.3f}")
    d.line([xs[0], 185, xs[0], Y(340e6)-16], fill=TEXT, width=3)
    d.line([xs[0], 185, xs[3], 185], fill=TEXT, width=3)
    d.line([xs[3], 185, xs[3], Y(540e9)-16], fill=TEXT, width=3)
    d.text(((xs[0]+xs[3])//2, 158), "about 1,600-fold in four years (computed from the papers)", font=F(31, True), fill=TEXT, anchor="mm")
    d.text((960, 1045), "Log scale: equal height steps mean equal multiplications.", font=F(24), fill=MUT, anchor="mm")
    save(im, "diag-13-parameter-ladder")

# ---------- DIAG-15 cap set ----------
def find_cap9():
    pts = [(x, y, z) for x in range(3) for y in range(3) for z in range(3)]
    def collinear(a, b, c):
        return all((a[i]+b[i]+c[i]) % 3 == 0 for i in range(3))
    cap = []
    def ok(p):
        for i in range(len(cap)):
            for j in range(i+1, len(cap)):
                if collinear(cap[i], cap[j], p): return False
        return True
    def bt(idx):
        if len(cap) == 9: return True
        if idx >= len(pts): return False
        if len(cap) + (len(pts)-idx) < 9: return False
        if ok(pts[idx]):
            cap.append(pts[idx])
            if bt(idx+1): return True
            cap.pop()
        return bt(idx+1)
    assert bt(0), "no 9-cap found"
    # Euclidean check: no three collinear in Z^3 embedding
    for i in range(len(cap)):
        for j in range(i+1, len(cap)):
            for k in range(j+1, len(cap)):
                a, b, c = cap[i], cap[j], cap[k]
                u = [b[t]-a[t] for t in range(3)]; v = [c[t]-a[t] for t in range(3)]
                cross = (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
                assert cross != (0, 0, 0), f"Euclidean collinear {a}{b}{c}"
    print("DIAG-15 cap9:", sorted(cap))
    return set(cap)

def d15():
    cap = find_cap9()
    im = canvas(); d = ImageDraw.Draw(im)
    title(d, "The cap set problem", "FunSearch · 2023")
    cx, cy, s = 560, 640, 175
    def proj(x, y, z):
        return cx + (x - y) * 0.866 * s, cy + (x + y) * 0.42 * s - z * s * 1.15
    pts = [(x, y, z) for x in range(3) for y in range(3) for z in range(3)]
    for p in pts:
        for q in pts:
            if sum(abs(p[i]-q[i]) for i in range(3)) == 1:
                d.line([proj(*p), proj(*q)], fill=(44, 58, 104), width=2)
    for p in pts:
        px, py = proj(*p)
        d.ellipse([px-7, py-7, px+7, py+7], fill=(90, 110, 170))
    for p in sorted(cap, key=lambda p: (p[2], p[0]+p[1])):
        px, py = proj(*p)
        d.ellipse([px-17, py-17, px+17, py+17], fill=AMBER, outline=(255, 230, 170), width=3)
    d.text((560, 190), "illustration in 3 dimensions", font=F(32, True), fill=CYAN, anchor="mm")
    d.text((560, 985), "Highlighted: a cap — no three in line (checked in code).", font=F(27, True), fill=AMBER, anchor="mm")
    d.text((560, 1025), "The real search ran in dimension 8.", font=F(25), fill=MUT, anchor="mm")
    panel(d, 1130, 200, 1860, 470)
    d.text((1165, 232), "512-point cap set", font=F(36, True), fill=TEXT)
    d.text((1165, 282), "in dimension 8", font=F(36, True), fill=TEXT)
    d.text((1165, 348), "capacity bound", font=F(30), fill=MUT)
    d.text((1165, 388), "2.2180 → 2.2202", font=F(38, True), fill=AMBER)
    # layer mini-grids
    d.text((1165, 516), "The same cap, layer by layer:", font=F(27, True), fill=TEXT)
    layers = ["bottom layer", "middle layer", "top layer"]
    for li, lname in enumerate(layers):
        gx, gy, cell = 1165 + li * 235, 610, 62
        d.text((gx+cell, gy-30), lname, font=F(23, True), fill=MUT, anchor="mm")
        for yy in range(3):
            for xx in range(3):
                px, py = gx + xx*cell, gy + (2-yy)*cell
                d.rounded_rectangle([px, py, px+cell-8, py+cell-8], 8, fill=PANEL2, outline=(70, 86, 140), width=2)
                if (xx, yy, li) in cap:
                    d.ellipse([px+12, py+12, px+cell-20, py+cell-20], fill=AMBER)
    d.text((1165, 830), "FunSearch evolved programs", font=F(27), fill=MUT)
    d.text((1165, 868), "that built the 512-point cap.", font=F(27), fill=MUT)
    save(im, "diag-15-cap-set")

# ---------- DIAG-17 AlphaGeometry ----------
def d17():
    import numpy as _np
    A = _np.array([0.0, 5.2]); B = _np.array([-3.6, 0.0]); C = _np.array([3.2, 0.0])
    a = _np.linalg.norm(C-B); b = _np.linalg.norm(A-C); c = _np.linalg.norm(A-B)
    I = (a*A + b*B + c*C) / (a+b+c)
    area = abs(_np.cross(B-A, C-A)) / 2; s = (a+b+c)/2; r = area / s
    def foot(P, U, V):
        t = _np.dot(P-U, V-U) / _np.dot(V-U, V-U); return U + t*(V-U)
    D = foot(I, B, C); E = foot(I, C, A); Ft = foot(I, A, B)
    for nm, T, U, V in (("D", D, B, C), ("E", E, C, A), ("F", Ft, A, B)):
        assert abs(_np.linalg.norm(I-T) - r) < 1e-9, nm
        assert abs(_np.dot(I-T, V-U)) < 1e-9, nm + " perpendicular"
    for Vtx, U, V in ((A, B, C), (B, C, A), (C, A, B)):
        u1 = (U-Vtx)/_np.linalg.norm(U-Vtx); u2 = (V-Vtx)/_np.linalg.norm(V-Vtx)
        bis = u1+u2; w = I-Vtx
        assert abs(bis[0]*w[1]-bis[1]*w[0]) < 1e-9, "incentre on bisector"
    print(f"DIAG-17 geometry asserts PASS: r={r:.4f}, I={I}")
    im = canvas(); d = ImageDraw.Draw(im)
    title(d, "AlphaGeometry", "Olympiad geometry, proved by machine · 2024")
    sc = 105; ox, oy = 700, 820
    def P(p): return ox + p[0]*sc, oy - p[1]*sc
    def dash(p, q, col, wdt=4):
        p, q = P(p), P(q); n = int(math.hypot(q[0]-p[0], q[1]-p[1]) // 22)
        for i in range(n):
            if i % 2 == 0:
                d.line([p[0]+(q[0]-p[0])*i/n, p[1]+(q[1]-p[1])*i/n,
                        p[0]+(q[0]-p[0])*(i+1)/n, p[1]+(q[1]-p[1])*(i+1)/n], fill=col, width=wdt)
    d.line([P(A), P(B)], fill=TEXT, width=5); d.line([P(B), P(C)], fill=TEXT, width=5); d.line([P(C), P(A)], fill=TEXT, width=5)
    ic = P(I); d.ellipse([ic[0]-r*sc, ic[1]-r*sc, ic[0]+r*sc, ic[1]+r*sc], outline=CYAN, width=5)
    for T in (D, E, Ft): dash(I, T, CYAN, 3)
    dash(A, foot(A, B, C) if False else I + (I-A)*0.62, (150, 165, 205), 3)
    dash(B, I + (I-B)*0.62, (150, 165, 205), 3)
    dash(C, I + (I-C)*0.62, (150, 165, 205), 3)
    dash(D, E, AMBER, 4)
    def right_angle(T, U, V):
        u = (U-T)/_np.linalg.norm(U-T); v = (I-T)/_np.linalg.norm(I-T)
        p1 = P(T + u*0.28); p2 = P(T + u*0.28 + v*0.28); p3 = P(T + v*0.28)
        d.line([p1, p2], fill=CYAN, width=3); d.line([p2, p3], fill=CYAN, width=3)
    right_angle(D, C, B); right_angle(E, A, C); right_angle(Ft, B, A)
    for nm, p, dx, dy in (("A", A, 0, -38), ("B", B, -30, 26), ("C", C, 30, 26), ("D", D, 0, 34),
                          ("E", E, 34, -6), ("F", Ft, -34, -6), ("I", I, 26, 22)):
        px, py = P(p)
        d.ellipse([px-7, py-7, px+7, py+7], fill=AMBER if nm in "DEF" else TEXT)
        d.text((px+dx, py+dy), nm, font=F(36, True), fill=TEXT, anchor="mm")
    panel(d, 1180, 230, 1860, 560)
    d.text((1215, 262), "25 of 30 IMO-AG-30 problems", font=F(31, True), fill=TEXT)
    d.text((1215, 322), "previous best: 10", font=F(31, True), fill=MUT)
    d.text((1215, 382), "average gold medallist: 25.9", font=F(31, True), fill=AMBER)
    d.text((1215, 452), "Figure drawn from coordinates:", font=F(25), fill=MUT)
    d.text((1215, 488), "touchpoints, radii and bisectors", font=F(25), fill=MUT)
    d.text((1215, 524), "are exact.", font=F(25), fill=MUT)
    d.text((700, 1035), "Incircle of triangle ABC: D, E, F are the touchpoints; I is the incentre.", font=F(24), fill=MUT, anchor="mm")
    save(im, "diag-17-alphageometry")

# ---------- DIAG-16 / DIAG-18 composites ----------
# ---------- Banzai reference cut-out (Jake's identity, composited) ----------
def banzai_cutout():
    from scipy import ndimage as _ndi
    im = Image.open("/home/hatch/workspace/x-reddit/banzai-look-reference-2-portrait.png").convert("RGB")
    a = np.asarray(im).astype(np.float32)
    bg = np.array([12, 13, 17], dtype=np.float32)
    dist = np.sqrt(((a - bg) ** 2).sum(axis=2))
    near = dist < 22
    lab, _ = _ndi.label(near)
    border = set(np.unique(np.concatenate([lab[0, :], lab[-1, :], lab[:, 0], lab[:, -1]]))) - {0}
    bgmask = np.isin(lab, list(border))
    alpha = np.where(bgmask, 0.0, np.clip((dist - 8) / 22.0, 0.3, 1.0))
    alpha = _ndi.gaussian_filter(alpha, 1.2)
    alpha = np.clip(alpha, 0, 1)
    ys, xs = np.where(alpha > 0.02)
    y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
    rgba = np.dstack([np.asarray(im)[y0:y1+1, x0:x1+1], (alpha[y0:y1+1, x0:x1+1] * 255).astype(np.uint8)])
    cut = Image.fromarray(rgba, "RGBA")
    cut.save(f"{OUT}/banzai-cutout.png")
    print("banzai cutout:", cut.size, "alpha>0.5 px:", int((alpha > 0.5).sum()))
    return cut

def paste_banzai(im, x, y, height=250):
    cut = banzai_cutout()
    w = int(cut.width * height / cut.height)
    cut = cut.resize((w, height), Image.LANCZOS)
    shadow = Image.new("RGBA", im.size, (0, 0, 0, 0))
    sh = Image.new("RGBA", cut.size, (0, 0, 0, 255))
    sh.putalpha(cut.split()[3].point(lambda v: int(v * 0.45)))
    shadow.paste(sh, (x + 7, y + 9), sh)
    shadow = shadow.filter(ImageFilter.GaussianBlur(6))
    out = Image.alpha_composite(im.convert("RGBA"), shadow)
    out.paste(cut, (x, y), cut)
    return out.convert("RGB")


def d16():
    from scipy import ndimage as _ndi
    im = load_scene(f"{OUT}/diag-16.jpg")
    a = np.asarray(im).astype(int)
    h, w, _ = a.shape
    mn = a.min(axis=2); mx = a.max(axis=2)
    nearwhite = (mn > 120) & ((mx - mn) < 70)
    lab, _ = _ndi.label(nearwhite)
    corner = lab[h-5, w-5]
    blob = lab == corner
    blob = _ndi.binary_dilation(blob, iterations=4)
    a[blob] = (3, 3, 6)
    # light edge remnants in the corner (blob anti-alias fringe), Earth is saturated there
    fringe = np.zeros((h, w), bool); fringe[600:, 1630:] = True
    fringe &= (mn > 65) & ((mx - mn) < 85)
    a[fringe] = (3, 3, 6)
    # cartoon hyena zone (Earth limb ends x~1640 here): blacken with feathered top/left edges
    for y in range(688, h):
        ty = min(1.0, (y - 688) / 26.0)
        for fx in range(1690, w):
            tx = min(1.0, (fx - 1690) / 22.0)
            t = ty * tx
            a[y, fx] = (np.array([3, 3, 6]) * t + a[y, fx] * (1 - t)).astype(int)
    print("DIAG-16 blob px:", int(blob.sum()))
    im = Image.fromarray(a.astype(np.uint8))
    im = paste_banzai(im, 1660, 810, 250)
    save(im, "diag-16-graphcast")

def d18():
    im = load_scene(f"{OUT}/diag-18.jpg")
    a = np.asarray(im).astype(float)
    h, w, _ = a.shape
    R, G, B = a[..., 0], a[..., 1], a[..., 2]
    sat = a.max(axis=2) - a.min(axis=2)
    protein = (G > R + 40) & (sat > 70) & (a.max(axis=2) > 120)
    for y in range(620, 921):
        xs = np.where(protein[y, 250:560])[0]
        assert not len(xs) or xs.min() + 250 >= 352, f"protein reaches x={xs.min()+250} at y={y}"
    top_ref = a[608].copy()
    for y in range(600, h):
        end = 460 if y > 920 else 345
        seg = a[y, end+12:end+90]
        dark = seg[seg.max(axis=1) < 95]
        right_ref = np.median(dark, axis=0) if len(dark) else np.array([17., 21., 40.])
        t = np.linspace(0, 1, end)[:, None]
        cover = top_ref[:end] * (1 - t) + right_ref[None, :] * t
        blend = min(1.0, max(0.0, (y - 600) / 44.0))
        a[y, :end] = a[y, :end] * (1 - blend) + cover * blend
        for fx in range(end, min(end+26, w)):
            tt = (fx - end) / 26.0
            a[y, fx] = cover[-1] * (1-tt) + a[y, fx] * tt
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    im = paste_banzai(im, 45, 800, 250)
    save(im, "diag-18-alphafold3")

def batch2():
    d10(); d11(); d12(); d13(); d15(); d17(); d16(); d18()
