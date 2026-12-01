# ---------------- Ep 025 scenes: Bell Witch Part 1 - frontier tintype (sepia moonlight, black silhouettes, candle glow, film scratches) ----------------
WJ = json.load(open("words.json"))
def wt(i, k): return WJ[str(i)][k][0]
HL = set("dog rabbit corn tennessee 1817 john bell gun fires vanishes knocking scratching walls gnawing dark chains betsy covers hair slapped hands see speaks hymns sermons 13 miles kate spirit trick comment one word hated man dead legend part two".split())
REDW = {"fires", "slapped", "dead", "hated", "chains", "trick"}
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

CX, CY, CS = 600, 1190, 1.25
def s_hook(t, arr, img, u):
    sky(arr, u)
    arr[:] = screen(arr, glow_img(lambda d, s: corn(d, s, u, 1180, 22, 330, (34, 26, 18), 3), 3, 2))
    x = CX + 8 * math.sin(u * 0.4)
    sil(arr, lambda d, s, c: creature(d, s, x, CY, CS, c, 0.3 * math.sin(u * 0.8)), BLK, (120, 95, 60), 40, 0.7)
    ex, ey = eyepos(x, CY, CS); eyes(arr, ex, ey, 11, 0.85 + 0.15 * math.sin(u * 3))
    arr[:] = screen(arr, glow_img(lambda d, s: d.rectangle(PP((-50, 1080, W + 50, 1260), s), fill=(120, 100, 75)), 90, 8) * 0.35)
    sil(arr, lambda d, s, c: corn(d, s, u, 1990, 9, 760, c, 11), (4, 3, 2))
    finish(arr, u)
    return [lambda: tag(img, 1, 0, "REAL HAUNTINGS #1  ·  PART 1", (70, 110), AMBER, 38),
            lambda: label(img, t, 0.0, "THE BELL WITCH", 150, 120, WHITE, "TENNESSEE LEGEND  ·  RECREATION", AMBER)]

def s_tn(t, arr, img, t0):
    lt = t - t0; sky(arr, t, 820, 430, 120)
    x = 500 - 40 * lt
    sil(arr, lambda d, s, c: cabin(d, s, x, 1180, 1.25, c), (12, 9, 7), (90, 70, 45), 30, 0.5)
    window(arr, x, 1180, 1.25, 0.9 + 0.1 * math.sin(t * 9))
    sil(arr, lambda d, s, c: corn(d, s, t, 1990, 9, 640, c, 21), (4, 3, 2))
    finish(arr, t)
    return [lambda: label(img, t, t0 + 0.05, "TENNESSEE  ·  1817", 260, 130, AMBER, "ADAMS, ROBERTSON COUNTY", WHITE)]

def s_gun(t, arr, img, t0):
    lt = t - t0; sky(arr, t, 820, 560, 110)
    arr[:] = screen(arr, glow_img(lambda d, s: corn(d, s, t, 1150, 26, 300, (36, 27, 18), 5), 3, 2))
    cx = 790 + 10 * math.sin(t)
    sil(arr, lambda d, s, c: creature(d, s, cx, 1140, 0.42, c), BLK, (110, 90, 60), 20, 0.6)
    ex, ey = eyepos(cx, 1140, 0.42); eyes(arr, ex, ey, 5)
    sil(arr, lambda d, s, c: (man(d, s, 260 + 20 * lt, 1450, 1.35, c), d.polygon(PP([(300 + 20 * lt, 1560), (930, 1030), (944, 1046), (330 + 20 * lt, 1610)], s), fill=c)), (3, 2, 2))
    ft = wt(2, 7)
    if 0 <= t - ft < 0.5:
        k = 1 - (t - ft) / 0.5
        arr[:] = screen(arr, glow_img(lambda d, s: d.ellipse(PP((870, 960, 1030, 1110), s), fill=(255, 230, 160)), 30, 2) * 2 * k)
        arr[:] = screen(arr, sharp_img(lambda d, s: d.polygon(PP([(940, 1035), (1080, 980), (960, 1030), (1080, 1060), (955, 1045), (1000, 1100)], s), fill=(255, 220, 150))) * k)
    finish(arr, t)
    return [lambda: tag(img, t, t0 + 0.2, "JOHN BELL, FARMER", (70, 240), AMBER, 40)]

def s_vanish(t, arr, img, t0):
    lt = t - t0; sky(arr, t, 700, 520, 150)
    arr[:] = screen(arr, glow_img(lambda d, s: corn(d, s, t, 1180, 22, 330, (34, 26, 18), 3), 3, 2))
    k = ease(lt / 1.3)
    m = sharp_img(lambda d, s: creature(d, s, CX, CY, CS, (255, 255, 255)))[..., :1] / 255
    keep = (NOISE > k).astype(np.float32)
    edge = ((NOISE > k) & (NOISE < k + 0.06)).astype(np.float32) * m
    arr[:] = arr * (1 - m * keep) + m * keep * np.array(BLK, np.float32)
    arr += edge * np.array(EMBER, np.float32) * 0.9
    ex, ey = eyepos(CX, CY, CS); eyes(arr, ex, ey, 11, max(0, 1 - lt / 0.8))
    snow(arr, t, 0.04, (0.0, 0.03), 0.8 * k, (255, 160, 80))
    sil(arr, lambda d, s, c: corn(d, s, t, 1990, 9, 760, c, 11), (4, 3, 2))
    finish(arr, t)
    return []

def s_knock(t, arr, img, t0):
    lt = t - t0; wall(arr, 160, 1700, 0.9)
    candle(arr, t, 160, 1560, 0.9)
    outs = []
    for j, dt in enumerate([0, .45, .9]):
        tk = wt(4, 3) + dt
        if t >= tk:
            r = 80 + 900 * (t - tk); a = max(0, 1 - (t - tk) / 0.7)
            arr[:] = screen(arr, glow_img(lambda d, s, r=r: d.ellipse(PP((560 - r, 760 - r, 560 + r, 760 + r), s), outline=(255, 190, 120), width=max(1, int(18 * s))), 20, 4) * a)
            outs.append(lambda tk=tk, j=j: big(img, t, tk, "KNOCK", 300 + 240 * j, 520 + 160 * (j % 2), 130, WHITE, (-8, 6, -4)[j]))
    finish(arr, t)
    return outs

def s_scratch(t, arr, img, t0):
    lt = t - t0; wall(arr, 900, 1600, 0.75)
    def claws(d, s, x, y, prog, col):
        for j in range(4):
            pts = [(x + j * 38 + 40 * math.sin(q * 1.2), y + q * 480) for q in np.linspace(0, prog, 12)]
            if len(pts) > 1: d.line(PP(pts, s), fill=col, width=max(1, int(7 * s)))
    p1 = ease((t - wt(5, 0)) / 1.0); p2 = ease((t - wt(5, 2)) / 1.0); p3 = ease((t - wt(5, 4)) / 1.1)
    for (x, y, p) in [(220, 320, p1), (600, 640, p2), (300, 820, p3)]:
        if p > 0:
            arr[:] = screen(arr, glow_img(lambda d, s, x=x, y=y, p=p: claws(d, s, x, y, p, (255, 120, 50)), 24, 4) * 0.7)
            sil(arr, lambda d, s, c, x=x, y=y, p=p: claws(d, s, x, y, p, c), (10, 6, 4))
    finish(arr, t)
    return [lambda: tag(img, t, t0 + 0.1, "SCRATCHING  ·  GNAWING  ·  NIGHT AFTER NIGHT", (70, 240), AMBER, 34)]

def s_chain(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((30, 22, 15), (70, 50, 32), 1.0)
    def floor(d, s):
        for j in range(-12, 13): d.line(PP([(540 + j * 18, 700), (540 + j * 240, 1950)], s), fill=(12, 9, 6), width=max(1, int(6 * s)))
    arr[:] = arr * (1 - sharp_img(floor)[..., :1] / 255 * 0.8)
    arr[:] = arr * np.clip((yy[..., None] - 650) / 900, 0.05, 1)
    candle(arr, t, 880, 900, 0.6)
    def chain(d, s, col):
        x0 = 1150 - 520 * lt
        for j in range(18):
            x = x0 + j * 112; y = 1640 + 30 * math.sin(j * 0.6 + lt * 3)
            if j % 2: d.ellipse(PP((x - 70, y - 34, x + 70, y + 34), s), outline=col, width=max(1, int(20 * s)))
            else: d.ellipse(PP((x - 64, y - 16, x + 64, y + 16), s), fill=col)
    arr[:] = screen(arr, glow_img(lambda d, s: chain(d, s, (255, 160, 90)), 16, 4) * 0.5)
    arr[:] = screen(arr, sharp_img(lambda d, s: chain(d, s, (150, 140, 130))))
    finish(arr, t)
    return [lambda: big(img, t, wt(5, 8), "CHAINS", 540, 470, 170, (255, 70, 60), -4)]

def bedroom(arr, t, blank=0.0, hair=0.0):
    wall(arr, 900, 1400, 0.55)
    arr[:] = screen(arr, glow_img(lambda d, s: d.rectangle(PP((640, 300, 960, 700), s), fill=(120, 130, 150)), 30, 4) * 0.6)
    arr[:] = arr * (1 - sharp_img(lambda d, s: (d.rectangle(PP((792, 300, 808, 700), s), fill=(255, 255, 255)), d.rectangle(PP((640, 492, 960, 508), s), fill=(255, 255, 255))))[..., :1] / 255 * 0.85)
    candle(arr, t, 170, 1180, 0.7)
    def bed(d, s, c):
        d.rectangle(PP((60, 1380, 1020, 1460), s), fill=c); d.rectangle(PP((40, 1060, 110, 1640), s), fill=c); d.rectangle(PP((980, 1300, 1030, 1640), s), fill=c)
    sil(arr, bed, (14, 10, 7))
    def girl(d, s, c):
        d.ellipse(PP((150, 1200, 270, 1310), s), fill=c)
        hx = 140 - 260 * hair
        d.polygon(PP([(160, 1215), (hx, 1150 - 90 * hair), (hx - 20, 1210 - 40 * hair), (165, 1290)], s), fill=c)
        d.ellipse(PP((240, 1260, 960, 1395), s), fill=c)
    sil(arr, girl, (88, 68, 52), (200, 160, 110), 24, 0.45)
    bx, by, br = 620 + 400 * blank, 1320 - 900 * blank, -30 * blank
    def blanket(d, s, c):
        cx, cy = bx, by; ca, sa = math.cos(math.radians(br)), math.sin(math.radians(br))
        pts = [(-380, -40), (-200, -75), (100, -85), (360, -50), (380, 70), (-380, 70)]
        d.polygon(PP([(cx + px * ca - py * sa, cy + px * sa + py * ca) for px, py in pts], s), fill=c)
    sil(arr, blanket, (92, 62, 40), (200, 140, 80), 25, 0.2 + 0.4 * blank)

def s_betsy(t, arr, img, t0):
    bedroom(arr, t); finish(arr, t)
    return [lambda: label(img, t, t0 + 0.1, "BETSY BELL", 240, 130, AMBER, "JOHN'S DAUGHTER", WHITE)]

def s_attack(t, arr, img, t0):
    bl = ease((t - wt(7, 1)) / 0.45); hr = ease((t - wt(7, 5)) / 0.4) * (1 - ease((t - wt(7, 7) + 0.2) / 0.4))
    bedroom(arr, t, bl, hr); finish(arr, t)
    return [lambda: big(img, t, wt(7, 2), "TORN OFF", 540, 520, 150, WHITE, 5), lambda: big(img, t, wt(7, 5), "PULLED", 560, 740, 150, (255, 70, 60), -5)]

def s_slap(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((30, 8, 6), (6, 2, 2), 1)
    ts = wt(7, 9)
    if t >= ts - 0.05:
        k = max(0.45, 1 - (t - ts) / 1.5)
        arr[:] = screen(arr, glow_img(lambda d, s: handprint(d, s, 540, 780, 2.6, (255, 60, 40)), 50, 4) * k)
        arr[:] = screen(arr, sharp_img(lambda d, s: handprint(d, s, 540, 780, 2.6, (200, 40, 30))) * k)
    for j, (x, y, sc, rot) in enumerate([(200, 400, 1.0, 0), (880, 520, 0.9, 0), (260, 1560, 1.1, 0), (850, 1620, 0.8, 0)]):
        tj = wt(7, 12) + j * 0.3
        if t > tj:
            a = min(1, (t - tj) / 0.4) * 0.45
            arr[:] = screen(arr, glow_img(lambda d, s, x=x, y=y, sc=sc: handprint(d, s, x, y, sc, (200, 200, 220)), 14, 2) * a)
    finish(arr, t)
    return [lambda: big(img, t, ts, "SLAPPED", 540, 330, 170, (255, 70, 60), -3)]

def s_speak(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((14, 10, 7), (3, 2, 2), 1)
    candle(arr, t, 540, 1480, 1.0)
    ts = wt(8, 3)
    if t > ts - 0.1:
        a = min(1, (t - ts + 0.1) / 0.3)
        def wave(d, s):
            pts = [(x, 760 + (90 * math.sin(x * 0.03 + t * 9) * math.sin(x * 0.007 + t * 2)) * math.sin(math.pi * x / W)) for x in range(0, W + 1, 12)]
            d.line(PP(pts, s), fill=(255, 190, 120), width=max(1, int(8 * s)))
        arr[:] = screen(arr, glow_img(wave, 24, 2) * a); arr[:] = screen(arr, sharp_img(wave) * a)
    finish(arr, t)
    return [lambda: big(img, t, ts, "IT SPOKE", 540, 480, 170, WHITE)]

def note_(d, s, x, y, sc, c):
    d.ellipse(PP((x - 26 * sc, y - 18 * sc, x + 26 * sc, y + 18 * sc), s), fill=c)
    d.rectangle(PP((x + 18 * sc, y - 130 * sc, x + 28 * sc, y), s), fill=c); d.polygon(PP([(x + 28 * sc, y - 130 * sc), (x + 75 * sc, y - 95 * sc), (x + 28 * sc, y - 100 * sc)], s), fill=c)

def s_hymn(t, arr, img, t0):
    lt = t - t0; wall(arr, 540, 1500, 0.45); candle(arr, t, 540, 1400, 0.8)
    r = np.random.default_rng(4)
    def notes(d, s, c):
        for j in range(9):
            x = r.uniform(120, 960) + 30 * math.sin(lt * 1.5 + j); y = 1300 - ((lt * 170 + j * 140) % 1000); sc = r.uniform(.7, 1.3)
            note_(d, s, x, y, sc, c)
    arr[:] = screen(arr, glow_img(lambda d, s: notes(d, s, (255, 180, 110)), 20, 4) * 0.9)
    arr[:] = screen(arr, sharp_img(lambda d, s: notes(d, s, (255, 215, 170))) * 0.9)
    finish(arr, t)
    return [lambda: tag(img, t, t0 + 0.1, "IT SANG HYMNS (AS THE STORY GOES)", (70, 240), AMBER, 36)]

def church(d, s, x, y, sc, c):
    d.rectangle(PP((x - 120 * sc, y - 220 * sc, x + 120 * sc, y), s), fill=c); d.polygon(PP([(x - 140 * sc, y - 210 * sc), (x, y - 330 * sc), (x + 140 * sc, y - 210 * sc)], s), fill=c)
    d.rectangle(PP((x - 35 * sc, y - 470 * sc, x + 35 * sc, y - 300 * sc), s), fill=c); d.polygon(PP([(x - 45 * sc, y - 460 * sc), (x, y - 600 * sc), (x + 45 * sc, y - 460 * sc)], s), fill=c)
    d.rectangle(PP((x - 4 * sc, y - 680 * sc, x + 4 * sc, y - 590 * sc), s), fill=c); d.rectangle(PP((x - 25 * sc, y - 655 * sc, x + 25 * sc, y - 645 * sc), s), fill=c)

def s_sermon(t, arr, img, t0):
    lt = t - t0; sky(arr, t, 540, 420, 90)
    sil(arr, lambda d, s, c: (church(d, s, 170, 1150, 0.7, c), church(d, s, 910, 1150, 0.7, c)), (6, 5, 4), (110, 90, 60), 20, 0.5)
    sil(arr, lambda d, s, c: cabin(d, s, 540, 1150, 0.45, c), (6, 5, 4))
    window(arr, 540, 1150, 0.45)
    p = ease(lt / 1.6)
    def dots(d, s):
        for q in np.linspace(0, p, 18):
            x = 170 + (910 - 170) * q; d.ellipse(PP((x - 7, 1235 - 7, x + 7, 1235 + 7), s), fill=(255, 190, 110))
    arr[:] = screen(arr, sharp_img(dots))
    for j, cx in enumerate([170, 910]):
        r = 60 + (lt * 260 + j * 90) % 360
        arr[:] = screen(arr, glow_img(lambda d, s, r=r, cx=cx: d.ellipse(PP((cx - r, 700 - r, cx + r, 700 + r), s), outline=(255, 190, 120), width=max(1, int(10 * s))), 12, 4) * (1 - ((lt * 260 + j * 90) % 360) / 360))
    sil(arr, lambda d, s, c: d.rectangle(PP((0, 1150, W, H), s), fill=c), (6, 5, 4))
    finish(arr, t)
    return [lambda: big(img, t, t0 + 0.6, "13 MILES APART", 540, 1500, 120, AMBER), lambda: tag(img, t, t0 + 0.1, "TWO SERMONS, REPEATED BY THE VOICE (CLAIMED)", (70, 240), WHITE, 32)]

def s_question(t, arr, img, t0):
    lt = t - t0
    L_ = grad((20, 30, 46), (2, 4, 8), 1); R_ = grad((46, 30, 16), (8, 5, 2), 1)
    m = (xx < 540 + 30 * math.sin(lt * 2))[..., None]
    arr[:] = np.where(m, L_, R_)
    def ghost(d, s, c):
        x, y = 270, 900 + 20 * math.sin(lt * 2.3)
        d.ellipse(PP((x - 110, y - 330, x + 110, y - 110), s), fill=c)
        d.polygon(PP([(x - 120, y - 210), (x + 120, y - 210), (x + 170, y + 260), (x + 90, y + 200), (x + 30, y + 270), (x - 40, y + 200), (x - 110, y + 270), (x - 170, y + 200)], s), fill=c)
    arr[:] = screen(arr, glow_img(lambda d, s: ghost(d, s, (150, 190, 230)), 60, 4) * 0.9)
    arr[:] = screen(arr, glow_img(lambda d, s: ghost(d, s, (190, 215, 240)), 8, 2) * 0.5)
    sil(arr, lambda d, s, c: man(d, s, 810, 1020, 0.8, c), (3, 2, 2), (230, 140, 60), 30, 0.6)
    def string(d, s):
        d.line(PP([(870, 1150), (700, 300 + 30 * math.sin(lt * 4))], s), fill=(230, 220, 200), width=max(1, int(3 * s)))
    arr[:] = screen(arr, sharp_img(string) * 0.7)
    finish(arr, t)
    return [lambda: big(img, t, wt(10, 0), "SPIRIT?", 270, 330, 150, (170, 210, 255)), lambda: big(img, t, wt(10, 2), "TRICK?", 810, 330, 150, (255, 70, 60)),
            lambda: big(img, t, wt(10, 3), "COMMENT ONE WORD", 540, 1560, 100, AMBER)]

def s_kate(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((20, 10, 6), (3, 2, 1), 1)
    tk = wt(11, 6)
    snow(arr, t, 0.03, (0.0, 0.04), 0.9, (255, 140, 60))
    if t > tk - 0.1:
        k = ease((t - tk + 0.1) / 0.6)
        def nm(d, s, c):
            f = font(FONT_BIG, int(430 * s)); b = d.textbbox((0, 0), "KATE", font=f); d.text(((W * s - (b[2] - b[0])) / 2, 520 * s), "KATE", font=f, fill=c)
        arr[:] = screen(arr, glow_img(lambda d, s: nm(d, s, (255, 110, 30)), 60, 4) * 1.2 * k)
        arr[:] = screen(arr, sharp_img(lambda d, s: nm(d, s, (255, 200, 130))) * k)
    finish(arr, t)
    return [lambda: tag(img, t, t0 + 0.1, "THE NAME IT GAVE ITSELF", (70, 240), AMBER, 38)]

def s_hate(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((12, 9, 6), (2, 2, 1), 1)
    arr[:] = screen(arr, glow_img(lambda d, s: d.ellipse(PP((140, 900, 940, 1900), s), fill=(170, 100, 40)), 120, 8) * 0.9)
    sil(arr, lambda d, s, c: man(d, s, 540, 1180 - 15 * lt, 1.5, c), (4, 3, 2), (255, 150, 70), 26, 0.55)
    if lt > 0.8:
        a = min(1, (lt - 0.8) / 0.8)
        for ex in (380, 460): eyes(arr, ex + 330, 520, 9, a)
    finish(arr, t)
    return [lambda: label(img, t, t0 + 0.1, "JOHN BELL", 240, 130, AMBER, "THE ONE MAN KATE HATED (LEGEND)", WHITE)]

def s_dead(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((12, 9, 6), (2, 2, 1), 1)
    td = wt(13, 8)
    candle(arr, t, 540, 900, 1.7, out=td)
    if t > td:
        def smoke(d, s):
            for j in range(26):
                q = j / 26; y = 880 - q * 700 * min(1, (t - td) / 1.2); x = 540 + 60 * math.sin(q * 9 + t * 2) * q
                d.ellipse(PP((x - 30 - 50 * q, y - 30, x + 30 + 50 * q, y + 30), s), fill=(120, 110, 100))
        arr[:] = screen(arr, glow_img(smoke, 40, 4) * max(0, 1 - (t - td) / 3))
    finish(arr, t)
    return []

def s_part2(t, arr, img, t0):
    lt = t - t0; sky(arr, t, 820, 430, 120)
    sil(arr, lambda d, s, c: cabin(d, s, 620, 1150, 1.0, c), (12, 9, 7), (90, 70, 45), 30, 0.5)
    window(arr, 620, 1150, 1.0, 0.9)
    sil(arr, lambda d, s, c: corn(d, s, t, 1990, 9, 700, c, 31), (4, 3, 2))
    for ex in (200, 260): eyes(arr, ex, 1480, 8, min(1, lt / 0.6))
    finish(arr, t)
    return [lambda: big(img, t, ps(14) + 0.1, "PART 2 NEXT", 540, 420, 150, AMBER)]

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
        c(1630, "PART 2 = EPISODE 026 - FOLLOW", font(FONT_BIG, 76), AMBER)
        c(1760, "REAL STORIES. UNANSWERED QUESTIONS.", font(FONT_SMB, 40), WHITE)
        lay.putalpha(lay.split()[3].point(lambda v: int(v * a))); img.alpha_composite(lay)
    return out + [endtxt]

def ZOOM(t, a, b, lt, si):
    if si == 0: return 1.005 + 0.05 * ease(t / 5)
    if si == len(SC) - 1: return 1.005 + 0.03 * (1 - ease((t - a) / (b - a)))
    return 1.005 + 0.06 * ease(lt / max(1, b - a)) + 0.004 * math.sin(t * 1.3)

LOOP0 = TOTAL - 2.3
_B = [0.0, ps(1) - 0.15, ps(2) - 0.15, ps(3) - 0.15, ps(4) - 0.15, ps(5) - 0.3, wt(5, 8) - 0.15, ps(6) - 0.15, ps(7) - 0.15, wt(7, 7) - 0.15, ps(8) - 0.15, ps(9) - 0.15, wt(9, 3) - 0.15, ps(10) - 0.15, ps(11) - 0.15, ps(12) - 0.15, ps(13) - 0.15, ps(14) - 0.15, LOOP0, TOTAL]
_F = [lambda t, a, i: s_hook(t, a, i, t), s_tn, s_gun, s_vanish, s_knock, s_scratch, s_chain, s_betsy, s_attack, s_slap, s_speak, s_hymn, s_sermon, s_question, s_kate, s_hate, s_dead, s_part2, s_loop]
SC = [(_B[j], _B[j + 1], (_F[0] if j == 0 else (lambda f, t0: (lambda t, a, i: f(t, a, i, t0)))(_F[j], _B[j]))) for j in range(len(_F))]
IMPACTS = [wt(2, 7), wt(4, 3), wt(7, 9), wt(11, 6), wt(13, 8)]
