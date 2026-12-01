# ---------------- Ep 026 scenes: Bell Witch Part 2 - winter tintype (cold blue moonlight, snow, poison-green vial, candle glow, film scratches) ----------------
# helpers shared with ep025 (Part 1)
WJ = json.load(open("words.json"))
def wt(i, k): return WJ[str(i)][k][0]
HL = set("voice see poisoned him kate tennessee hated man john bell december 1820 dying cabinet vial nobody drop cat dies dose 20th dead funeral grave drinking songs ghost murder comment one word betsy engagement 1821 goodbye seven years catch 1894 70 historians invented same ending".split())
REDW = {"poisoned", "dies", "dead", "murder", "hated", "invented", "dose"}
SEP_T, SEP_B = (40, 29, 18), (5, 4, 3)
MOONC = (236, 214, 170); BLK = (7, 6, 5); EMBER = (255, 140, 50); EYE = (255, 70, 30)
def PP(pts, s):
    if isinstance(pts[0], (int, float, np.floating)): return [v * s for v in pts]
    return [(x * s, y * s) for x, y in pts]
NOISE = np.asarray(Image.fromarray((rng.random((240, 135)) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC), np.float32)[..., None] / 255

def finish(arr, t):
    arr *= 1 + 0.035 * math.sin(t * 23) + 0.025 * math.sin(t * 37.3)
    r = np.random.default_rng(int(abs(t) * 30) + (7 if t < 0 else 0))
    for _ in range(2):
        x = int(r.uniform(20, W - 20)); arr[:, x:x + 2] += r.uniform(8, 26)
    for _ in range(6):
        x, y = int(r.uniform(0, W - 6)), int(r.uniform(0, H - 6)); arr[y:y + 5, x:x + 5] *= 0.3

def sil(arr, fn, col=BLK, glowcol=None, blur=30, ga=0.6):
    if glowcol: arr[:] = screen(arr, glow_img(lambda d, s: fn(d, s, glowcol), blur) * ga)
    m = sharp_img(lambda d, s: fn(d, s, (255, 255, 255)))[..., :1] / 255
    arr[:] = arr * (1 - m) + m * np.array(col, np.float32)

def sky(arr, t, mx=700, my=520, mr=170, top=SEP_T, bot=SEP_B):
    arr[:] = grad(top, bot, 0.9)
    arr[:] = screen(arr, glow_img(lambda d, s: d.ellipse(PP((mx - mr * 2.2, my - mr * 2.2, mx + mr * 2.2, my + mr * 2.2), s), fill=(90, 70, 45)), 160, 8) * 0.8)
    arr[:] = screen(arr, glow_img(lambda d, s: d.ellipse(PP((mx - mr, my - mr, mx + mr, my + mr), s), fill=MOONC), 10, 2))

def corn(d, s, t, base, n, h, col, seed):
    r = np.random.default_rng(seed)
    for i in range(n):
        x = r.uniform(-60, W + 60); hh = h * r.uniform(.75, 1.15); ph = r.uniform(0, 6)
        sw = 16 * math.sin(t * 1.2 + ph) * hh / 600
        d.line(PP([(x, base), (x + sw, base - hh)], s), fill=col, width=max(1, int(9 * s * hh / 600)))
        for j in range(5):
            f = 0.22 + 0.14 * j; px, py = x + sw * f, base - hh * f; sd = 1 if (i + j) % 2 else -1; L = hh * 0.34
            d.polygon(PP([(px, py), (px + sd * L * .45, py - L * .3), (px + sd * L * .95 + sw * .4, py + L * .12), (px + sd * L * .4, py - L * .16)], s), fill=col)
        for k in range(-2, 3): d.line(PP([(x + sw, base - hh), (x + sw + k * 9, base - hh - 40 + abs(k) * 12)], s), fill=col, width=max(1, int(3 * s)))

def creature(d, s, x, y, sc, col, ear=0.0):
    def S(pts): return [((x + px * sc) * s, (y + py * sc) * s) for px, py in pts]
    d.ellipse(S([(-170, -240), (150, -120)]), fill=col)
    d.ellipse(S([(-215, -275), (-60, -140)]), fill=col)
    for lx, ang in [(-170, 8), (-120, -6), (90, 10), (125, -8)]:
        d.polygon(S([(lx - 24, -190), (lx + 26, -190), (lx + 14 + ang, 0), (lx - 12 + ang, 0)]), fill=col)
    d.polygon(S([(135, -215), (235, -265), (248, -248), (150, -185)]), fill=col)
    d.polygon(S([(-215, -250), (-160, -210), (-225, -330), (-265, -310)]), fill=col)
    d.ellipse(S([(-310, -385), (-195, -295)]), fill=col)
    d.ellipse(S([(-335, -360), (-270, -310)]), fill=col)
    e = ear * 20
    d.polygon(S([(-262, -370), (-240, -372), (-218 + e, -560), (-250 + e, -572)]), fill=col)
    d.polygon(S([(-238, -365), (-218, -360), (-168 + e, -538), (-196 + e, -552)]), fill=col)
def eyepos(x, y, sc): return (x - 272 * sc, y - 345 * sc)

def eyes(arr, x, y, r, k=1.0):
    arr[:] = screen(arr, glow_img(lambda d, s: d.ellipse(PP((x - r * 3, y - r * 3, x + r * 3, y + r * 3), s), fill=EYE), 30, 4) * 1.3 * k)
    arr[:] = screen(arr, sharp_img(lambda d, s: d.ellipse(PP((x - r, y - r * .7, x + r, y + r * .7), s), fill=(255, 200, 120))) * k)

def cabin(d, s, x, y, sc, col):
    def S(pts): return [((x + px * sc) * s, (y + py * sc) * s) for px, py in pts]
    d.rectangle(S([(-260, -260), (260, 0)]), fill=col); d.polygon(S([(-310, -250), (0, -420), (310, -250)]), fill=col)
    d.rectangle(S([(170, -420), (225, -290)]), fill=col)
def window(arr, x, y, sc, k=1.0):
    arr[:] = screen(arr, glow_img(lambda d, s: d.rectangle(PP((x - 150 * sc, y - 190 * sc, x - 70 * sc, y - 100 * sc), s), fill=EMBER), 40, 4) * k)
    arr[:] = screen(arr, sharp_img(lambda d, s: d.rectangle(PP((x - 150 * sc, y - 190 * sc, x - 70 * sc, y - 100 * sc), s), fill=(255, 175, 90))) * k)

def man(d, s, x, y, sc, col):
    def S(pts): return [((x + px * sc) * s, (y + py * sc) * s) for px, py in pts]
    d.polygon(S([(-290, 560), (-265, 150), (-200, 70), (-70, 30), (70, 30), (200, 70), (265, 150), (290, 560)]), fill=col); d.rectangle(S([(-50, -40), (50, 60)]), fill=col)
    d.ellipse(S([(-82, -240), (82, 20)]), fill=col); d.ellipse(S([(-100, -130), (-70, -70)]), fill=col); d.ellipse(S([(70, -130), (100, -70)]), fill=col)
    d.polygon(S([(-92, -70), (92, -70), (70, 50), (0, 115), (-70, 50)]), fill=col)
    d.ellipse(S([(-200, -205), (200, -150)]), fill=col); d.polygon(S([(-105, -180), (105, -180), (95, -330), (-95, -330)]), fill=col)

LOGS = np.zeros((H, W, 3), np.float32)
for i in range(0, H, 150):
    yy_ = np.arange(150); prof = (0.55 + 0.45 * np.sin(np.pi * yy_ / 150) ** 0.6)
    LOGS[i:i + 150] = (np.array((95, 66, 40), np.float32)[None, None] * prof[:min(150, H - i), None, None])
LOGS *= 0.75 + 0.35 * NOISE[:, ::-1] ** 0.8
for i in range(0, H, 150): LOGS[i:i + 5] *= 0.2
def wall(arr, cx=200, cy=1500, k=1.0):
    fall = np.clip(1 - np.sqrt(((xx - cx) / 1100) ** 2 + ((yy - cy) / 1300) ** 2), 0.05, 1)[..., None] ** 1.5
    arr[:] = LOGS * fall * k * 1.4

def candle(arr, t, x, y, sc=1.0, out=None):
    def body(d, s): d.rectangle(PP((x - 28 * sc, y, x + 28 * sc, y + 260 * sc), s), fill=(200, 180, 150))
    arr[:] = screen(arr, sharp_img(body) * 0.55)
    if out is not None and t > out: return
    fl = 1 + 0.08 * math.sin(t * 17) + 0.05 * math.sin(t * 29)
    h = 70 * sc * fl
    arr[:] = screen(arr, glow_img(lambda d, s: d.ellipse(PP((x - 120 * sc, y - 170 * sc, x + 120 * sc, y + 40 * sc), s), fill=EMBER), 70, 4) * fl)
    arr[:] = screen(arr, glow_img(lambda d, s: d.ellipse(PP((x - 16 * sc, y - h, x + 16 * sc, y + 4), s), fill=(255, 220, 150)), 6, 1))

def handprint(d, s, x, y, sc, col):
    def S(a, b, c, e): return PP((x + a * sc, y + b * sc, x + c * sc, y + e * sc), s)
    d.ellipse(S(-62, -60, 62, 75), fill=col)
    for fx, fy, ln in [(-50, -60, 85), (-17, -70, 105), (17, -70, 110), (50, -60, 95)]: d.ellipse(S(fx - 15, fy - ln, fx + 15, fy + 10), fill=col)
    d.polygon(PP([(x - 55 * sc, y + 10 * sc), (x - 130 * sc, y - 40 * sc), (x - 140 * sc, y - 20 * sc), (x - 60 * sc, y + 50 * sc)], s), fill=col)

def big(img, t, t0, text, x, y, size, col, rot=0, t1=None):
    if t < t0 or (t1 is not None and t > t1): return
    k = eout((t - t0) / 0.15); sc = 1.5 - 0.5 * k
    f = font(FONT_BIG, size); b = f.getbbox(text); lay = Image.new("RGBA", (b[2] + 40, b[3] + 40), (0, 0, 0, 0))
    ImageDraw.Draw(lay).text((20, 10), text, font=f, fill=col + (255,), stroke_width=6, stroke_fill=(0, 0, 0, 230))
    lay = lay.resize((int(lay.width * sc), int(lay.height * sc))).rotate(rot, Image.BILINEAR, expand=True)
    lay.putalpha(lay.split()[3].point(lambda v: int(v * min(1, k * 1.4))))
    img.alpha_composite(lay, (int(x - lay.width / 2), int(y - lay.height / 2)))

def note_(d, s, x, y, sc, c):
    d.ellipse(PP((x - 26 * sc, y - 18 * sc, x + 26 * sc, y + 18 * sc), s), fill=c)
    d.rectangle(PP((x + 18 * sc, y - 130 * sc, x + 28 * sc, y), s), fill=c); d.polygon(PP([(x + 28 * sc, y - 130 * sc), (x + 75 * sc, y - 95 * sc), (x + 28 * sc, y - 100 * sc)], s), fill=c)

WIN_T, WIN_B = (16, 22, 34), (2, 3, 6)
GHOST = (160, 200, 240); POIS = (90, 230, 140)
def wsky(arr, t, mx=760, my=420, mr=110): sky(arr, t, mx, my, mr, WIN_T, WIN_B)
def coldwall(arr, k=0.5):
    wall(arr, 860, 1400, k); arr[:] = arr * np.array((0.55, 0.7, 1.0), np.float32)

def ghost(d, s, x, y, sc, c, ph=0.0):
    def S(pts): return [((x + px * sc) * s, (y + py * sc) * s) for px, py in pts]
    d.ellipse(S([(-110, -330), (110, -100)]), fill=c)
    w = [20 * math.sin(ph + q) for q in range(6)]
    d.polygon(S([(-120, -220), (120, -220), (190, 260 + w[0]), (110, 190 + w[1]), (40, 290 + w[2]), (-30, 200 + w[3]), (-110, 280 + w[4]), (-180, 190 + w[5])]), fill=c)
    d.polygon(S([(-120, -150), (-260, 40 + w[1]), (-230, 70), (-110, -60)]), fill=c); d.polygon(S([(120, -150), (260, 40 + w[2]), (230, 70), (110, -60)]), fill=c)
def ghostfx(arr, x, y, sc, ph, k=1.0):
    arr[:] = screen(arr, glow_img(lambda d, s: ghost(d, s, x, y, sc, GHOST, ph), 70, 4) * 0.9 * k)
    arr[:] = screen(arr, glow_img(lambda d, s: ghost(d, s, x, y, sc, (210, 225, 245), ph), 14, 2) * 0.32 * k)
    m = sharp_img(lambda d, s: [d.polygon(PP([(x + ex * sc - 24 * sc, y - 250 * sc), (x + ex * sc + 22 * sc, y - 244 * sc + ex * 0.4 * sc), (x + ex * sc + 14 * sc, y - 170 * sc), (x + ex * sc - 16 * sc, y - 176 * sc)], s), fill=(255, 255, 255)) for ex in (-45, 45)] + [d.ellipse(PP((x - 20 * sc, y - 160 * sc, x + 20 * sc, y - 60 * sc), s), fill=(255, 255, 255))])[..., :1] / 255
    arr[:] = arr * (1 - m * 0.85 * k)

def vial(d, s, x, y, sc, c, cork=(90, 60, 40)):
    d.rounded_rectangle(PP((x - 60 * sc, y - 150 * sc, x + 60 * sc, y + 60 * sc), s), radius=int(40 * sc * s) + 1, fill=c)
    d.rectangle(PP((x - 24 * sc, y - 230 * sc, x + 24 * sc, y - 140 * sc), s), fill=c)
    d.rectangle(PP((x - 30 * sc, y - 270 * sc, x + 30 * sc, y - 225 * sc), s), fill=cork)
def vialfx(arr, x, y, sc, k=1.0):
    arr[:] = screen(arr, glow_img(lambda d, s: vial(d, s, x, y, sc, POIS, POIS), 60, 4) * 0.8 * k)
    arr[:] = screen(arr, sharp_img(lambda d, s: vial(d, s, x, y, sc, (40, 120, 70))) * k)
    arr[:] = screen(arr, sharp_img(lambda d, s: d.rectangle(PP((x - 40 * sc, y - 120 * sc, x - 28 * sc, y + 30 * sc), s), fill=(200, 255, 220))) * 0.6 * k)

def sickbed(arr, t, warm=1.0, oy=-330):
    coldwall(arr, 0.5)
    arr[:] = screen(arr, glow_img(lambda d, s: d.rectangle(PP((640, 300, 960, 700), s), fill=(110, 140, 190)), 30, 4) * 0.6)
    arr[:] = arr * (1 - sharp_img(lambda d, s: (d.rectangle(PP((792, 300, 808, 700), s), fill=(255, 255, 255)), d.rectangle(PP((640, 492, 960, 508), s), fill=(255, 255, 255))))[..., :1] / 255 * 0.85)
    def bed(d, s, c):
        d.rectangle(PP((60, 1380 + oy, 1020, 1460 + oy), s), fill=c); d.rectangle(PP((40, 1060 + oy, 110, 1640 + oy), s), fill=c); d.rectangle(PP((980, 1300 + oy, 1030, 1640 + oy), s), fill=c)
    sil(arr, bed, (10, 9, 9))
    def body(d, s, c):
        d.ellipse(PP((140, 1190 + oy, 270, 1310 + oy), s), fill=c); d.polygon(PP([(150, 1270 + oy), (170, 1330 + oy), (230, 1345 + oy), (265, 1290 + oy)], s), fill=c)
        d.polygon(PP([(170, 1190 + oy), (255, 1180 + oy), (275, 1215 + oy), (150, 1230 + oy)], s), fill=c)
        d.ellipse(PP((240, 1255 + oy, 980, 1395 + oy), s), fill=c)
    sil(arr, body, (70, 70, 80), (150, 160, 190), 24, 0.35)
    sil(arr, lambda d, s, c: d.polygon(PP([(300, 1270 + oy), (600, 1250 + oy), (960, 1275 + oy), (985, 1400 + oy), (280, 1400 + oy)], s), fill=c), (60, 56, 70))

HX, HY = 560, 700
def s_hook(t, arr, img, u):
    sickbed(arr, u)
    ghostfx(arr, HX + 25 * math.sin(u * 0.7), HY + 15 * math.sin(u * 1.1), 1.0, u * 2)
    sil(arr, lambda d, s, c: d.rectangle(PP((840, 930, 1040, 970), s), fill=c), (20, 16, 14))
    vialfx(arr, 930, 860, 0.55, 0.85 + 0.15 * math.sin(u * 4))
    finish(arr, u)
    return [lambda: tag(img, 1, 0, "REAL HAUNTINGS #1  ·  PART 2", (70, 110), AMBER, 38),
            lambda: label(img, t, 0.0, "THE BELL WITCH", 150, 120, WHITE, "TENNESSEE LEGEND  ·  RECREATION", (170, 210, 255))]

def s_prev(t, arr, img, t0):
    lt = t - t0; sky(arr, t, 700, 520, 150)
    arr[:] = screen(arr, glow_img(lambda d, s: corn(d, s, t, 1180, 22, 330, (34, 26, 18), 3), 3, 2))
    sil(arr, lambda d, s, c: creature(d, s, 600, 1190, 1.25 + 0.05 * lt, c), BLK, (120, 95, 60), 40, 0.7)
    ex, ey = eyepos(600, 1190, 1.25 + 0.05 * lt); eyes(arr, ex, ey, 11)
    arr[:] = arr * 0.75 + arr.mean(2, keepdims=True) * 0.25
    finish(arr, t)
    return [lambda: big(img, t, t0 + 0.05, "PREVIOUSLY", 540, 330, 150, (170, 210, 255), -3), lambda: tag(img, t, t0 + 0.3, "PART 1 = EPISODE 025", (70, 470), WHITE, 38)]

def s_hate(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((8, 10, 14), (1, 1, 2), 1)
    arr[:] = screen(arr, glow_img(lambda d, s: d.ellipse(PP((140, 900, 940, 1900), s), fill=(170, 100, 40)), 120, 8) * 0.8)
    sil(arr, lambda d, s, c: man(d, s, 540, 1180 - 15 * lt, 1.5, c), (4, 3, 2), (255, 150, 70), 26, 0.55)
    ghostfx(arr, 860, 820, 0.6, t * 2, min(1, lt / 0.8) * 0.8)
    finish(arr, t)
    return [lambda: label(img, t, t0 + 0.1, "JOHN BELL", 240, 130, AMBER, "THE ONE MAN KATE HATED (LEGEND)", WHITE)]

def s_dec(t, arr, img, t0):
    lt = t - t0; wsky(arr, t)
    x = 560 - 30 * lt
    sil(arr, lambda d, s, c: cabin(d, s, x, 1200, 1.2, c), (8, 9, 12), (80, 100, 140), 30, 0.5)
    window(arr, x, 1200, 1.2, 0.8)
    sil(arr, lambda d, s, c: d.rectangle(PP((0, 1195, W, H), s), fill=c), (120, 135, 160))
    arr[:] = arr * np.clip(1.2 - (yy[..., None] - 1195) / 1400, 0.3, 1)
    snow(arr, t, 0.05, (0.01, 0.05), 1.0, (220, 230, 245))
    finish(arr, t)
    return [lambda: label(img, t, t0 + 0.05, "DECEMBER  ·  1820", 260, 130, (170, 210, 255), "THE BELL FARM, TENNESSEE", WHITE)]

def s_cabinet(t, arr, img, t0):
    lt = t - t0; coldwall(arr, 0.35)
    def shelves(d, s, c):
        d.rectangle(PP((150, 380, 930, 1500), s), outline=c, width=max(1, int(30 * s)))
        for y in (680, 980): d.rectangle(PP((150, y, 930, y + 26), s), fill=c)
        for j, (x, y, hh) in enumerate([(260, 680, 160), (360, 680, 120), (720, 980, 150), (820, 980, 110), (300, 1500, 140)]):
            d.rectangle(PP((x - 30, y - hh, x + 30, y), s), fill=c)
    sil(arr, shelves, (30, 22, 16))
    k = ease((t - wt(4, 9) + 0.3) / 0.5)
    vialfx(arr, 560, 960 - 0 * lt, 0.85, 0.25 + 0.75 * k)
    finish(arr, t)
    return [lambda: tag(img, t, t0 + 0.1, "FOUND IN JOHN BELL'S CABINET (AS THE STORY GOES)", (60, 240), WHITE, 32)]

def s_vialq(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((6, 10, 9), (1, 2, 2), 1)
    vialfx(arr, 540, 900, 2.2 + 0.2 * lt)
    def swirl(d, s):
        for j in range(30):
            a = j * 0.7 + lt * 2; r = 60 + 2 * j
            x, y = 540 + r * math.cos(a), 760 + 120 * math.sin(a * 0.5) + j * 6
            d.ellipse(PP((x - 10, y - 10, x + 10, y + 10), s), fill=(160, 255, 190))
    arr[:] = screen(arr, glow_img(swirl, 10, 2) * 0.6)
    finish(arr, t)
    return [lambda: big(img, t, t0 + 0.3, "?", 220, 600, 260, (170, 255, 200), -12), lambda: big(img, t, t0 + 0.7, "?", 870, 820, 200, (170, 255, 200), 10)]

def cat(d, s, x, y, sc, c, ang=0.0):
    ca, sa = math.cos(ang), math.sin(ang)
    def S(pts): return [((x + (px * ca - py * sa) * sc) * s, (y + (px * sa + py * ca) * sc) * s) for px, py in pts]
    def E(x0, y0, x1, y1, n=18):
        cx, cy, rx, ry = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2
        d.polygon(S([(cx + rx * math.cos(q), cy + ry * math.sin(q)) for q in np.linspace(0, 2 * math.pi, n)]), fill=c)
    E(-120, -250, 120, 0); E(-85, -380, 85, -220)
    d.polygon(S([(-80, -340), (-70, -440), (-20, -370)]), fill=c); d.polygon(S([(80, -340), (70, -440), (20, -370)]), fill=c)
    d.polygon(S([(90, -30), (230, -60), (250, -150), (270, -140), (250, -40), (100, 10)]), fill=c)

def s_cat(t, arr, img, t0):
    lt = t - t0; coldwall(arr, 0.45); candle(arr, t, 170, 1250, 0.6)
    sil(arr, lambda d, s, c: d.rectangle(PP((0, 1450, W, H), s), fill=c), (14, 12, 12))
    sil(arr, lambda d, s, c: cat(d, s, 560, 1450, 1.6, c), (6, 5, 5), (255, 160, 90), 26, 0.5)
    td = wt(6, 3); dy = 300 + 900 * max(0, t - td - 0.1) ** 2 * 3
    if t > td - 0.2:
        arr[:] = screen(arr, glow_img(lambda d, s: d.ellipse(PP((540 - 22, dy - 30, 540 + 22, dy + 30), s), fill=POIS), 16, 2) * 1.4)
    finish(arr, t)
    return [lambda: big(img, t, wt(6, 2), "ONE DROP", 540, 520 - 0 * lt, 150, (170, 255, 200), 3)]

def s_catdies(t, arr, img, t0):
    lt = t - t0; coldwall(arr, 0.3)
    sil(arr, lambda d, s, c: d.rectangle(PP((0, 1450, W, H), s), fill=c), (14, 12, 12))
    k = ease((t - wt(7, 2)) / 0.35)
    sil(arr, lambda d, s, c: cat(d, s, 560 + 120 * k, 1450 - 40 * k, 1.6, c, k * 1.45), (6, 5, 5), (255, 60, 40), 30, 0.3 + 0.5 * k)
    finish(arr, t)
    return []

def s_dose(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((8, 10, 16), (1, 1, 3), 1)
    ghostfx(arr, 540, 1000, 1.0 + 0.04 * lt, t * 2)
    ts = wt(8, 2)
    def wave(d, s):
        pts = [(x, 1500 + (70 * math.sin(x * 0.03 + t * 9) * math.sin(x * 0.007 + t * 2)) * math.sin(math.pi * x / W)) for x in range(0, W + 1, 12)]
        d.line(PP(pts, s), fill=(170, 210, 255), width=max(1, int(7 * s)))
    if t > ts: arr[:] = screen(arr, glow_img(wave, 20, 2) * 0.8); arr[:] = screen(arr, sharp_img(wave) * 0.8)
    finish(arr, t)
    return [lambda: big(img, t, wt(8, 7), "KATE CLAIMED IT", 540, 360, 130, (255, 70, 60), -3)]

def s_dead(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((8, 10, 14), (1, 1, 2), 1)
    td = wt(9, 6); candle(arr, t, 540, 900, 1.7, out=td)
    if t > td:
        def smoke(d, s):
            for j in range(26):
                q = j / 26; y = 880 - q * 700 * min(1, (t - td) / 1.2); x = 540 + 60 * math.sin(q * 9 + t * 2) * q
                d.ellipse(PP((x - 30 - 50 * q, y - 30, x + 30 + 50 * q, y + 30), s), fill=(120, 120, 130))
        arr[:] = screen(arr, glow_img(smoke, 40, 4) * max(0, 1 - (t - td) / 3))
    finish(arr, t)
    return [lambda: label(img, t, t0 + 0.2, "DECEMBER 20, 1820", 260, 110, WHITE, "JOHN BELL DIES", (255, 90, 80))]

def mourner(d, s, x, y, sc, c, hat=True):
    d.polygon(PP([(x - 70 * sc, y), (x - 55 * sc, y - 260 * sc), (x - 30 * sc, y - 300 * sc), (x + 30 * sc, y - 300 * sc), (x + 55 * sc, y - 260 * sc), (x + 70 * sc, y)], s), fill=c)
    d.ellipse(PP((x - 34 * sc, y - 380 * sc, x + 34 * sc, y - 295 * sc), s), fill=c)
    if hat: d.rectangle(PP((x - 60 * sc, y - 372 * sc, x + 60 * sc, y - 360 * sc), s), fill=c); d.rectangle(PP((x - 34 * sc, y - 430 * sc, x + 34 * sc, y - 365 * sc), s), fill=c)

def s_funeral(t, arr, img, t0):
    lt = t - t0; wsky(arr, t, 300, 380, 90)
    sil(arr, lambda d, s, c: d.rectangle(PP((0, 1250, W, H), s), fill=c), (110, 122, 145))
    arr[:] = arr * np.clip(1.15 - (yy[..., None] - 1250) / 1400, 0.3, 1)
    def scene(d, s, c):
        d.ellipse(PP((330, 1200, 750, 1320), s), fill=c); d.rectangle(PP((525, 900, 555, 1240), s), fill=c); d.rectangle(PP((450, 980, 630, 1008), s), fill=c)
        for j, x in enumerate([140, 250, 820, 930]): mourner(d, s, x + 6 * math.sin(lt + j), 1300, 0.95, c, j % 2 == 0)
    sil(arr, scene, (5, 5, 7), (120, 140, 180), 20, 0.4)
    r = np.random.default_rng(4)
    def notes(d, s, c):
        for j in range(8):
            x = r.uniform(160, 920) + 30 * math.sin(lt * 1.5 + j); y = 1000 - ((lt * 160 + j * 120) % 800); sc = r.uniform(.6, 1.1)
            note_(d, s, x, y, sc, c)
    if t > wt(10, 9):
        a = min(1, (t - wt(10, 9)) / 0.5)
        arr[:] = screen(arr, glow_img(lambda d, s: notes(d, s, (170, 210, 255)), 18, 4) * a)
        arr[:] = screen(arr, sharp_img(lambda d, s: notes(d, s, (220, 235, 255))) * a)
    snow(arr, t, 0.04, (0.01, 0.05), 0.8, (220, 230, 245))
    finish(arr, t)
    return [lambda: big(img, t, wt(10, 11), "DRINKING SONGS", 540, 500, 130, AMBER, -3)]

def s_question(t, arr, img, t0):
    lt = t - t0
    L_ = grad((20, 30, 46), (2, 4, 8), 1); R_ = grad((10, 40, 24), (2, 6, 4), 1)
    m = (xx < 540 + 30 * math.sin(lt * 2))[..., None]; arr[:] = np.where(m, L_, R_)
    ghostfx(arr, 270, 980, 0.85, t * 2)
    vialfx(arr, 810, 1000, 1.3)
    finish(arr, t)
    return [lambda: big(img, t, wt(11, 0), "GHOST?", 270, 330, 150, (170, 210, 255)), lambda: big(img, t, wt(11, 2), "MURDER?", 810, 330, 150, (255, 70, 60)),
            lambda: big(img, t, wt(11, 3), "COMMENT ONE WORD", 540, 1560, 100, AMBER)]

def woman(d, s, x, y, sc, c):
    def S(pts): return [((x + px * sc) * s, (y + py * sc) * s) for px, py in pts]
    d.polygon(S([(-260, 560), (-235, 150), (-170, 70), (-60, 35), (60, 35), (170, 70), (235, 150), (260, 560)]), fill=c)
    d.rectangle(S([(-42, -30), (42, 60)]), fill=c); d.ellipse(S([(-80, -230), (80, 15)]), fill=c)
    d.ellipse(S([(-120, -250), (120, -110)]), fill=c); d.ellipse(S([(70, -250), (170, -150)]), fill=c)

def s_betsy(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((10, 12, 18), (1, 1, 2), 1)
    arr[:] = screen(arr, glow_img(lambda d, s: d.ellipse(PP((140, 900, 940, 1900), s), fill=(120, 140, 190)), 120, 8) * 0.8)
    sil(arr, lambda d, s, c: woman(d, s, 540, 1250 - 10 * lt, 1.3, c), (4, 4, 6), (200, 210, 240), 26, 0.5)
    k = ease((t - wt(12, 9)) / 0.6)
    for sd in (-1, 1):
        cx = 540 + sd * 140 * k; rot = sd * 25 * k
        def half(d, s, c, cx=cx, sd=sd):
            d.arc(PP((cx - 110, 620 - 110, cx + 110, 620 + 110), s), 90 if sd < 0 else -90, 270 if sd < 0 else 90, fill=c, width=max(1, int(26 * s)))
        arr[:] = screen(arr, glow_img(lambda d, s, half=half: half(d, s, (255, 190, 80)), 30, 4) * 0.9)
        arr[:] = screen(arr, sharp_img(lambda d, s, half=half: half(d, s, (255, 215, 140))))
    finish(arr, t)
    return [lambda: label(img, t, t0 + 0.1, "BETSY BELL", 200, 120, AMBER, "ENGAGEMENT BROKEN OFF  ·  1821", WHITE)]

def s_goodbye(t, arr, img, t0):
    lt = t - t0; wsky(arr, t, 760, 420, 110)
    sil(arr, lambda d, s, c: cabin(d, s, 540, 1350, 1.0, c), (8, 9, 12), (80, 100, 140), 30, 0.5)
    window(arr, 540, 1350, 1.0, 0.7)
    sil(arr, lambda d, s, c: d.rectangle(PP((0, 1345, W, H), s), fill=c), (110, 122, 145))
    k = ease((t - wt(13, 5)) / 2.2)
    ghostfx(arr, 540 + 120 * math.sin(k * 3), 1050 - 900 * k, 0.6 * (1 - 0.6 * k), t * 2, 1 - 0.7 * k)
    snow(arr, t, 0.04, (0.01, 0.05), 0.8, (220, 230, 245))
    finish(arr, t)
    return [lambda: big(img, t, wt(13, 12), "1821  >  1828 ?", 540, 450, 150, (170, 210, 255))]

def s_book(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((26, 20, 15), (5, 4, 3), 1)
    arr[:] = screen(arr, glow_img(lambda d, s: d.ellipse(PP((-100, 300, 1180, 1700), s), fill=(120, 80, 40)), 200, 8) * 0.6)
    bk = Image.new("RGBA", (640, 900), (0, 0, 0, 0)); d = ImageDraw.Draw(bk)
    d.rectangle((0, 0, 640, 900), fill=(70, 30, 24, 255)); d.rectangle((0, 0, 60, 900), fill=(50, 20, 16, 255)); d.rectangle((90, 40, 610, 860), outline=(200, 160, 80, 255), width=6)
    f1 = font(FONT_BIG, 46); f2 = font(FONT_BIG, 86); f3 = font(FONT_SM, 30)
    for y, tx, f in [(150, "AN AUTHENTICATED", f1), (210, "HISTORY OF THE", f1), (300, "FAMOUS", f2), (400, "BELL WITCH", f2), (720, "M. V. INGRAM  ·  1894", f3)]:
        b = d.textbbox((0, 0), tx, font=f); d.text((350 - (b[2] - b[0]) / 2, y), tx, font=f, fill=(225, 190, 110, 255))
    k = eout(lt / 0.7); sc = 0.9 + 0.15 * ease(lt / 4)
    bb = bk.resize((int(640 * sc), int(900 * sc))).rotate(-4 + 4 * k, Image.BILINEAR, expand=True)
    def ov():
        img.alpha_composite(bb, (int(540 - bb.width / 2), int(820 - bb.height / 2 + (1 - k) * 600)))
    finish(arr, t)
    return [ov, lambda: big(img, t, wt(14, 11), "PRINTED 1894", 540, 260, 140, AMBER, -2)]

def s_invented(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((26, 20, 15), (5, 4, 3), 1)
    yr = int(1820 + 74 * eout(lt / 1.6))
    finish(arr, t)
    return [lambda: big(img, t, t0 + 0.05, str(yr), 540, 620, 300, AMBER), lambda: tag(img, t, t0 + 0.2, "FROM JOHN BELL'S DEATH TO THE BOOK", (150, 860), WHITE, 38),
            lambda: big(img, t, wt(15, 10), "INVENTED?", 540, 1560, 170, (255, 70, 60), -6)]

def s_end(t, arr, img, t0):
    lt = t - t0; k = ease(lt / (LOOP0 - t0))
    sickbed(arr, t)
    arr *= 0.25 + 0.75 * k
    sil(arr, lambda d, s, c: d.rectangle(PP((840, 930, 1040, 970), s), fill=c), (20, 16, 14))
    vialfx(arr, 930, 860, 0.55, k)
    finish(arr, t)
    return []

def s_loop(t, arr, img, t0):
    u = t - TOTAL
    out = s_hook(t, arr, img, u)
    a = 1 - ease((t - (TOTAL - 0.35)) / 0.3)
    def endtxt():
        if t < t0 + 0.2: return
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); k = eout((t - t0 - 0.2) / 0.3)
        def c(y, s, f, col):
            b = d.textbbox((0, 0), s, font=f); d.text(((W - (b[2] - b[0])) // 2, y), s, font=f, fill=col + (int(255 * k),), stroke_width=6, stroke_fill=(0, 0, 0, int(220 * k)))
        d.rounded_rectangle((60, 1540, 1020, 1850), radius=30, fill=(0, 0, 0, int(170 * k)))
        d.rectangle((530, 1580, 550, 1622), fill=(230, 215, 190, int(255 * k))); d.ellipse((533, 1556, 547, 1580), fill=(255, 190, 90, int(255 * k)))
        c(1630, "FOLLOW FOR EPISODE 027", font(FONT_BIG, 86), AMBER)
        c(1760, "REAL STORIES. UNANSWERED QUESTIONS.", font(FONT_SMB, 40), WHITE)
        lay.putalpha(lay.split()[3].point(lambda v: int(v * a))); img.alpha_composite(lay)
    return out + [endtxt]

def ZOOM(t, a, b, lt, si):
    if si == 0: return 1.005 + 0.05 * ease(t / 4)
    if si == len(SC) - 1: return 1.005 + 0.03 * (1 - ease((t - a) / (b - a)))
    if si == len(SC) - 2: return 1.005 + 0.03 * ease(lt / max(1, b - a))
    return 1.005 + 0.06 * ease(lt / max(1, b - a)) + 0.004 * math.sin(t * 1.3)

LOOP0 = TOTAL - 2.3
_B = [0.0] + [ps(i) - 0.15 for i in range(1, 17)] + [LOOP0, TOTAL]
_F = [lambda t, a, i: s_hook(t, a, i, t), s_prev, s_hate, s_dec, s_cabinet, s_vialq, s_cat, s_catdies, s_dose, s_dead, s_funeral, s_question, s_betsy, s_goodbye, s_book, s_invented, s_end, s_loop]
SC = [(_B[j], _B[j + 1], (_F[0] if j == 0 else (lambda f, t0: (lambda t, a, i: f(t, a, i, t0)))(_F[j], _B[j]))) for j in range(len(_F))]
IMPACTS = [wt(0, 9), wt(7, 2), wt(9, 6), wt(11, 2), wt(15, 10)]
