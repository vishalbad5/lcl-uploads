# ---------------- Ep 031 scenes: Kaspar Hauser - 1828 copper-engraving / ink-on-parchment style (sepia ink, hatching, lantern amber, blood red) ----------------
WJ = json.load(open("words.json"))
def wt(i, k): return WJ[str(i)][k][0]
HL = set("boy stumbles city square barely walk repeats one sentence nuremberg germany 1828 letter keep hang kaspar hauser anything know horse story years dark cell bread water morning man never face rumor stolen prince swapped birth lost liar comment word 1833 staggers stabbed chest stranger purse struck note backwards mirror three days dead himself 2024 dna hair proved no nobody knows began day".split())
REDW = {"hang", "liar", "stabbed", "struck", "dead", "no", "never"}
INK_T, INK_B = (34, 24, 16), (8, 6, 4)
PAPER = (214, 190, 146); LANT = (255, 168, 70); BLOOD = (190, 30, 24); INKC = (18, 12, 8)
def PP(pts, s):
    if isinstance(pts[0], (int, float, np.floating)): return [v * s for v in pts]
    return [(x * s, y * s) for x, y in pts]
HATCH = ((np.sin(yy * math.pi / 3.2 + 0.6 * np.sin(xx / 90)) > 0.55).astype(np.float32))[..., None]
HATCH2 = ((np.sin((xx + yy) * math.pi / 4.1) > 0.7).astype(np.float32))[..., None]
_r = np.random.default_rng(31)
PAPERTEX = np.asarray(Image.fromarray((_r.random((H // 8, W // 8)) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC), np.float32)[..., None] / 255

def finish(arr, t):
    lum = arr.mean(2, keepdims=True)
    arr[:] = lum * np.array([1.10, 0.92, 0.68], np.float32) * 0.55 + arr * 0.45   # sepia ink toning
    dark = np.clip(1 - lum / 140, 0, 1)
    arr *= 1 - 0.38 * HATCH * dark - 0.25 * HATCH2 * dark ** 2                         # engraving hatching in shadows
    arr *= 0.9 + 0.2 * PAPERTEX
    fr = int(t * FPS); r = np.random.default_rng(fr)
    arr *= 0.95 + 0.05 * math.sin(t * 9.0) * r.random()                                # candle flicker

def sil(arr, fn, col, glowcol=None, blur=30, ga=0.6):
    if glowcol: arr[:] = screen(arr, glow_img(lambda d, s: fn(d, s, glowcol), blur) * ga)
    m = sharp_img(lambda d, s: fn(d, s, (255, 255, 255)))[..., :1] / 255
    arr[:] = arr * (1 - m) + m * np.array(col, np.float32)

def lantern_glow(arr, x, y, r, k=1.0, col=LANT):
    arr[:] = screen(arr, glow_img(lambda d, s: d.ellipse(PP((x - r, y - r, x + r, y + r), s), fill=col), r * 0.9, 8) * k)

def boy(d, s, x, y, sc, c, step=0.0, arm=1.0, lean=0.0):
    def P(px, py): return ((x + (px + lean * (-py) / 900) * sc) * s, (y + py * sc) * s)
    a = 60 * math.sin(step); b = -a
    d.polygon([P(-30, -470), P(-60 + a, -40), P(-30 + a, 0), P(-8, -460)], fill=c)
    d.polygon([P(30, -470), P(60 + b, -40), P(30 + b, 0), P(8, -460)], fill=c)
    d.polygon([P(-95, -800), P(95, -800), P(120, -430), P(-120, -430)], fill=c)        # coat
    d.ellipse([*P(-58, -930), *P(58, -800)], fill=c)                                    # head
    d.ellipse([*P(-105, -925), *P(105, -880)], fill=c)                                  # hat brim
    d.polygon([P(-62, -905), P(-55, -990), P(55, -990), P(62, -905)], fill=c)           # hat crown
    d.polygon([P(70, -780), P(95, -770), P(150 + 90 * arm, -620 - 60 * arm), P(125 + 90 * arm, -600 - 60 * arm)], fill=c)  # arm
    d.polygon([P(-70, -780), P(-95, -770), P(-130, -560), P(-105, -550)], fill=c)

def letter_at(arr, x, y, sc, k=1.0):
    def f(d, s, c): d.polygon(PP([(x - 60 * sc, y - 40 * sc), (x + 60 * sc, y - 52 * sc), (x + 66 * sc, y + 40 * sc), (x - 54 * sc, y + 52 * sc)], s), fill=c)
    sil(arr, f, tuple(int(v * k) for v in PAPER), (255, 220, 160), 30 * sc, 0.5 * k)

def houses(d, s, c, base=1500, shift=0.0, seed=4, hmin=380, hmax=700):
    r = np.random.default_rng(seed); x = -150 + shift % 260 - 260
    while x < W + 200:
        w_ = r.uniform(170, 260); h_ = r.uniform(hmin, hmax); rf = w_ * r.uniform(0.7, 1.0)
        d.polygon(PP([(x, base), (x, base - h_), (x + w_ / 2, base - h_ - rf), (x + w_, base - h_), (x + w_, base)], s), fill=c)
        x += w_ + r.uniform(-10, 20)

def windows(arr, k=1.0, base=1500, shift=0.0, seed=4):
    r = np.random.default_rng(seed + 100)
    def f(d, s, c=(255, 170, 80)):
        for _ in range(14):
            wx = (r.uniform(0, W) + shift) % W; wy = base - r.uniform(120, 420)
            d.rectangle(PP((wx, wy, wx + 34, wy + 48), s), fill=c)
    arr[:] = screen(arr, glow_img(f, 22, 2) * k)

def big(img, t, t0, text, x, y, size, col, rot=0, t1=None):
    if t < t0 or (t1 is not None and t > t1): return
    k = eout((t - t0) / 0.15); sc = 1.5 - 0.5 * k
    f = font(FONT_BIG, size); b = f.getbbox(text); lay = Image.new("RGBA", (b[2] + 40, b[3] + 40), (0, 0, 0, 0))
    ImageDraw.Draw(lay).text((20, 10), text, font=f, fill=col + (255,), stroke_width=6, stroke_fill=(0, 0, 0, 230))
    lay = lay.resize((int(lay.width * sc), int(lay.height * sc))).rotate(rot, Image.BILINEAR, expand=True)
    lay.putalpha(lay.split()[3].point(lambda v: int(v * min(1, k * 1.4))))
    img.alpha_composite(lay, (int(x - lay.width / 2), int(y - lay.height / 2)))

def series(img):
    tag(img, 1, 0, "STRANGE PEOPLE #1", (70, 110), AMBER, 38)

def ground(arr, y=1500, col=(22, 16, 11)):
    sil(arr, lambda d, s, c: d.rectangle(PP((0, y, W, H), s), fill=c), col)
    def cob(d, s, c):
        for j in range(9):
            yy_ = y + 30 + j * j * 7; d.line(PP([(0, yy_), (W, yy_)], s), fill=c, width=2)
    arr[:] = screen(arr, sharp_img(lambda d, s: cob(d, s, (40, 30, 20))))

# ---------------- hook ----------------
CUT1, CUT2 = wt(0, 7) - 0.05, wt(0, 11) - 0.05
def shot_close(t, arr, u):
    arr[:] = grad(INK_T, INK_B, 0.8)
    lantern_glow(arr, 820, 700, 520, 0.9)
    sil(arr, lambda d, s, c: houses(d, s, c, 1900, 0, 4, 500, 750), (16, 11, 8))
    windows(arr, 0.8, 1900, 0, 4)
    bx = 470 + 6 * math.sin(u * 1.1)
    sil(arr, lambda d, s, c: boy(d, s, bx, 2900, 2.05, c, 0.15 * math.sin(u * 2), 1.0, 18 * math.sin(u * 1.7)), (10, 7, 5), (255, 180, 100), 26, 0.55)
    letter_at(arr, bx + (150 + 90 * 1.0) * 2.05, 2900 - (620 + 60 * 1.0) * 2.05 + 60, 1.9)
def shot_wide(t, arr, u):
    arr[:] = grad((46, 34, 22), INK_B, 1.0)
    sil(arr, lambda d, s, c: houses(d, s, c, 1450, -u * 40, 7, 420, 650), (20, 14, 10))
    windows(arr, 0.7, 1450, -u * 40, 7)
    ground(arr, 1450)
    lantern_glow(arr, 540, 1350, 380, 0.5)
    lt = u - CUT1
    sil(arr, lambda d, s, c: boy(d, s, 380 + 40 * lt, 1640, 0.62, c, lt * 4.5, 0.2, 70 * math.sin(lt * 3)), (8, 6, 4), (255, 180, 100), 16, 0.4)
def shot_quote(t, arr, u):
    arr[:] = grad((40, 28, 18), INK_B, 0.8)
    lantern_glow(arr, 540, 1100, 600, 0.6)
    sil(arr, lambda d, s, c: boy(d, s, 540, 3050, 2.3, c, 0, 0.0), (10, 7, 5), (255, 180, 100), 26, 0.5)
def quote_txt(img, t, u):
    if u < CUT2: return
    n = 1 + int((u - CUT2) / 0.75)
    d = ImageDraw.Draw(img); f = font(FONT_SMB, 40)
    for j in range(min(n, 5)):
        a = int(255 * (1 - j * 0.17)); y = 330 + j * 92
        s_ = "\"I WANT TO BE A RIDER, AS MY FATHER WAS.\""
        b = d.textbbox((0, 0), s_, font=f)
        d.text(((W - (b[2] - b[0])) // 2 + 10 * math.sin(j * 2.1), y), s_, font=f, fill=(PAPER if j else AMBER) + (a,), stroke_width=4, stroke_fill=(0, 0, 0, a))

def s_hook(t, arr, img, u):
    if u < CUT1: shot_close(t, arr, u)
    elif u < CUT2: shot_wide(t, arr, u)
    else: shot_quote(t, arr, u)
    finish(arr, t)
    out = [lambda: series(img)]
    if u >= -0.01:
        if u < CUT1: out.append(lambda: tag(img, t, 0.3, "TRUE STORY · RECREATION", (70, 170), WHITE, 30))
        if CUT1 <= u < CUT2: out.append(lambda: big(img, t, wt(0, 9), "BARELY WALKS", 540, 560, 130, AMBER))
        if u >= CUT2: out.append(lambda: quote_txt(img, t, u))
    return out

def s_date(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((70, 50, 30), (14, 10, 7), 0.9)
    def castle(d, s, c):
        d.polygon(PP([(-50, 1300), (200, 1050), (520, 980), (880, 1060), (1130, 1300)], s), fill=c)
        for x, w_, h_ in ((260, 120, 330), (420, 300, 210), (620, 90, 420), (760, 160, 260)):
            d.rectangle(PP((x, 1000 - h_, x + w_, 1060), s), fill=c)
        d.polygon(PP([(620, 580), (665, 470), (710, 580)], s), fill=c)
    sil(arr, castle, (26, 18, 12), (255, 170, 90), 40, 0.25)
    sil(arr, lambda d, s, c: houses(d, s, c, 1650, -lt * 30, 11, 260, 420), (14, 10, 7))
    windows(arr, 0.8, 1650, -lt * 30, 11)
    finish(arr, t)
    return [lambda: series(img), lambda: big(img, t, wt(1, 0), "NUREMBERG", 540, 430, 170, PAPER),
            lambda: big(img, t, wt(1, 2), "26 MAY 1828", 540, 640, 120, AMBER)]

def write_lines(d, s, x0, y0, n, wdt, c, seed=2):
    r = np.random.default_rng(seed)
    for j in range(n):
        x = x0
        while x < x0 + wdt * r.uniform(0.75, 1):
            ln = r.uniform(30, 110); d.line(PP([(x, y0 + j * 62), (x + ln * 0.5, y0 + j * 62 - 12 * r.random()), (x + ln, y0 + j * 62)], s), fill=c, width=max(1, int(6 * s)))
            x += ln + 22

def s_letter(t, arr, img, t0):
    lt = t - t0; arr[:] = grad(INK_T, INK_B)
    lantern_glow(arr, 540, 900, 700, 0.6)
    sk = 3 * math.sin(lt * 0.8)
    sil(arr, lambda d, s, c: d.polygon(PP([(150, 420 + sk), (940, 380), (980, 1460), (120, 1500 - sk)], s), fill=c), PAPER, (255, 210, 150), 50, 0.5)
    m = sharp_img(lambda d, s: write_lines(d, s, 210, 560, 12, 680, (255, 255, 255)))[..., :1] / 255
    arr[:] = arr * (1 - m * 0.85) + m * 0.85 * np.array(INKC, np.float32)
    finish(arr, t)
    return [lambda: series(img), lambda: tag(img, t, t0 + 0.2, "THE LETTER HE CARRIED (RECREATION)", (70, 240), AMBER, 34),
            lambda: big(img, t, wt(2, 5), "KEEP HIM", 540, 1600, 130, PAPER),
            lambda: big(img, t, wt(2, 7), "OR HANG HIM", 540, 1790, 150, RED)]

def profile(d, s, x, y, sc, c):
    def P(px, py): return ((x + px * sc) * s, (y + py * sc) * s)
    d.polygon([P(-200, 0), P(-200, -420), P(-150, -640), P(-40, -720), P(80, -700), P(130, -620), P(150, -540), P(200, -500), P(160, -470), P(170, -420), P(150, -390), P(160, -350), P(120, -300), P(60, -290), P(40, -220), P(160, -120), P(260, 0)], fill=c)
    d.polygon([P(-170, -650), P(-60, -760), P(110, -740), P(150, -660)], fill=c)

def s_name(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((60, 44, 28), (10, 7, 5))
    lantern_glow(arr, 760, 900, 520, 0.8)
    sil(arr, lambda d, s, c: profile(d, s, 470 + 15 * lt, 1750, 1.5, c), (12, 8, 6), (255, 190, 110), 24, 0.6)
    finish(arr, t)
    return [lambda: series(img), lambda: big(img, t, wt(3, 5), "KASPAR", 540, 420, 200, PAPER), lambda: big(img, t, wt(3, 6), "HAUSER", 540, 640, 200, AMBER)]

def horse(d, s, x, y, sc, c):
    def P(px, py): return ((x + px * sc) * s, (y + py * sc) * s)
    d.ellipse([*P(-230, -330), *P(200, -160)], fill=c)
    d.polygon([P(120, -300), P(200, -520), P(250, -540), P(330, -440), P(300, -420), P(230, -450), P(200, -250)], fill=c)
    d.polygon([P(190, -520), P(205, -575), P(225, -525)], fill=c)
    for lx in (-190, -120, 110, 170): d.line([P(lx, -200), P(lx + 10, 0)], fill=c, width=max(1, int(26 * sc * s)))
    d.polygon([P(-225, -290), P(-300, -150), P(-270, -140), P(-215, -250)], fill=c)

def s_horse(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((40, 30, 20), (8, 6, 4))
    k = ease((t - wt(4, 6) + 0.1) / 0.5) if t >= wt(4, 6) - 0.1 else 0
    if k > 0:
        arr[:] = screen(arr, glow_img(lambda d, s: horse(d, s, 620, 1560, 1.55, (150, 110, 70)), 40, 4) * k)
        sil(arr, lambda d, s, c: horse(d, s, 620, 1560, 1.55, c), tuple(int(v * k) for v in (60, 44, 30)))
    sil(arr, lambda d, s, c: boy(d, s, 230, 1900, 1.05, c, 0, 0.1), (8, 6, 4), (255, 170, 90), 18, 0.5)
    finish(arr, t)
    return [lambda: series(img), lambda: big(img, t, wt(4, 3), "\"I DON'T KNOW.\"", 540, 420, 130, PAPER, t1=wt(4, 6) - 0.05),
            lambda: big(img, t, wt(4, 6), "\"HORSE! HORSE!\"", 540, 420, 140, AMBER)]

def s_cell(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((22, 16, 11), (4, 3, 2))
    def walls(d, s, c):
        d.polygon(PP([(0, 0), (260, 380), (260, 1500), (0, H)], s), fill=c); d.polygon(PP([(W, 0), (820, 380), (820, 1500), (W, H)], s), fill=c)
    sil(arr, walls, (12, 9, 6))
    for j in range(7):  # stone courses
        arr[380 + j * 160: 383 + j * 160, 260:820] *= 0.5
    arr[:] = screen(arr, glow_img(lambda d, s: d.rectangle(PP((470, 470, 610, 560), s), fill=(160, 140, 110)), 40, 2) * 0.7)  # tiny window light
    sil(arr, lambda d, s, c: d.rectangle(PP((470, 470, 610, 560), s), fill=c), (120, 105, 85))
    sil(arr, lambda d, s, c: d.polygon(PP([(180, 1600), (900, 1600), (980, 1760), (100, 1760)], s), fill=c), (70, 56, 30), (140, 110, 60), 20, 0.3)  # straw
    snow(arr, t, 0.03, (0.0, 0.01), 0.35, (180, 150, 110))
    phase = 0 if t < wt(5, 7) - 0.1 else (1 if t < wt(5, 12) - 0.1 else 2)
    out = [lambda: series(img), lambda: tag(img, t, t0 + 0.2, "HIS CLAIM · NEVER PROVEN", (70, 240), AMBER, 34)]
    if phase == 0:
        out.append(lambda: big(img, t, wt(5, 5), "DARK CELL", 540, 1000, 160, PAPER))
    if phase >= 1:
        sil(arr, lambda d, s, c: d.ellipse(PP((300, 1480, 560, 1620), s), fill=c), (120, 84, 44), (200, 150, 80), 20, 0.5)  # bread
        sil(arr, lambda d, s, c: d.polygon(PP([(640, 1620), (650, 1440), (700, 1400), (760, 1400), (800, 1440), (810, 1620)], s), fill=c), (60, 62, 60), (160, 170, 170), 20, 0.4)  # jug
        if phase == 1: out.append(lambda: big(img, t, wt(5, 7), "BREAD + WATER", 540, 1000, 130, AMBER))
    if phase == 2:
        ap = ease((t - wt(5, 12)) / 1.0)
        sil(arr, lambda d, s, c: boy(d, s, 540, 1480, 1.2 + 0.1 * ap, c, 0, 0.0), tuple(int(v * ap) for v in (4, 3, 2)))
        def mask(d, s, c): d.ellipse(PP((480, 1480 - 1.2 * 930, 600, 1480 - 1.2 * 800), s), fill=c)
        sil(arr, mask, tuple(int(v * ap) for v in (40, 36, 30)))
        out.append(lambda: big(img, t, wt(5, 15), "NEVER SHOWED HIS FACE", 540, 1780, 100, RED))
    finish(arr, t)
    return out

def crown(d, s, x, y, sc, c):
    def P(px, py): return ((x + px * sc) * s, (y + py * sc) * s)
    d.polygon([P(-200, 0), P(-220, -180), P(-120, -80), P(-60, -230), P(0, -100), P(60, -230), P(120, -80), P(220, -180), P(200, 0)], fill=c)
    d.rectangle([*P(-200, -10), *P(200, 50)], fill=c)

def cradle(d, s, x, y, sc, c):
    def P(px, py): return ((x + px * sc) * s, (y + py * sc) * s)
    d.chord([*P(-220, -200), *P(220, 160)], 0, 180, fill=c); d.arc([*P(-260, 60), *P(260, 200)], 0, 180, fill=c, width=max(1, int(18 * s)))

def s_rumor(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((50, 36, 24), (8, 6, 4))
    lantern_glow(arr, 540, 700, 500, 0.7, (255, 200, 90))
    sil(arr, lambda d, s, c: crown(d, s, 540, 900 + 20 * math.sin(lt * 2), 1.3, c), (210, 160, 60), (255, 210, 100), 30, 0.7)
    sw = ease((t - wt(6, 7)) / 1.0) if t > wt(6, 7) else 0
    for j, x in enumerate((300, 780)):
        xx_ = x + (780 - x if j == 0 else 300 - x) * sw
        sil(arr, lambda d, s, c, xx_=xx_: cradle(d, s, xx_, 1500 - 120 * math.sin(math.pi * sw) * (1 if j == 0 else -1), 0.9, c), (60, 44, 30), (200, 150, 90), 20, 0.3)
    finish(arr, t)
    return [lambda: series(img), lambda: tag(img, t, t0 + 0.2, "RUMOR: HEIR TO THE THRONE OF BADEN", (70, 240), AMBER, 34),
            lambda: big(img, t, wt(6, 5), "STOLEN PRINCE?", 540, 420, 140, PAPER), lambda: big(img, t, wt(6, 7), "SWAPPED AT BIRTH", 540, 1820, 100, RED)]

def s_question(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((30, 20, 14), (4, 3, 2))
    sil(arr, lambda d, s, c: crown(d, s, 290, 1000, 0.9, c), (210, 160, 60), (255, 210, 100), 30, 0.6)
    def mask(d, s, c):
        d.ellipse(PP((660, 720, 940, 1080), s), fill=c)
    sil(arr, mask, (200, 190, 170), (255, 230, 200), 30, 0.4)
    sil(arr, lambda d, s, c: [d.ellipse(PP((x - 34, 850, x + 34, 890), s), fill=c) for x in (740, 860)] + [d.arc(PP((730, 920, 870, 1020), s), 200, 340, fill=c, width=8)], (10, 8, 6))
    arr[:, 535:545] = 200
    finish(arr, t)
    return [lambda: series(img), lambda: big(img, t, wt(7, 0), "LOST PRINCE", 290, 560, 110, AMBER),
            lambda: big(img, t, wt(7, 3), "LIAR?", 800, 560, 140, RED), lambda: big(img, t, wt(7, 4), "COMMENT ONE WORD", 540, 1750, 90, WHITE)]

def stranger(d, s, x, y, sc, c):
    def P(px, py): return ((x + px * sc) * s, (y + py * sc) * s)
    d.polygon([P(-170, 0), P(-90, -760), P(90, -760), P(170, 0)], fill=c)
    d.ellipse([*P(-60, -900), *P(60, -760)], fill=c)
    d.rectangle([*P(-60, -1060), *P(60, -880)], fill=c); d.ellipse([*P(-115, -905), *P(115, -865)], fill=c)
    d.polygon([P(-80, -700), P(-260, -560), P(-240, -530), P(-60, -640)], fill=c)

def s_park(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((26, 26, 30), (4, 4, 6))
    def tree(d, s, c, x, h):
        d.rectangle(PP((x - 20, 1600 - h, x + 20, 1600), s), fill=c)
        for j in range(6):
            a = -math.pi / 2 + (j - 2.5) * 0.4; d.line(PP([(x, 1600 - h * 0.6), (x + 260 * math.cos(a), 1600 - h * 0.6 + 260 * math.sin(a) - 120)], s), fill=c, width=max(1, int(10 * s)))
    sil(arr, lambda d, s, c: [tree(d, s, c, x, h) for x, h in ((120, 900), (960, 1000), (700, 700))], (12, 12, 14))
    ground(arr, 1600, (16, 15, 16))
    arr[:] = screen(arr, glow_img(lambda d, s: d.rectangle(PP((0, 1350, W, 1650), s), fill=(70, 70, 80)), 120, 8) * (0.5 + 0.2 * math.sin(lt)))  # fog
    stab = t >= wt(8, 16) - 0.05
    gx = 360 + (60 if stab else 0) * ease((t - wt(8, 16)) / 0.2)
    sil(arr, lambda d, s, c: boy(d, s, 360, 1650, 0.95, c, 0, 0.9 if t > wt(8, 12) else 0.1, -60 if stab else 0), (8, 8, 9), (170, 180, 200), 16, 0.3)
    sil(arr, lambda d, s, c: stranger(d, s, 760, 1650, 1.0, c), (4, 4, 5))
    if t > wt(8, 12):
        sil(arr, lambda d, s, c: d.ellipse(PP((480, 980, 560, 1080), s), fill=c), (130, 30, 40), (220, 60, 60), 20, 0.5)  # purse (violet silk)
    if stab and t < wt(8, 16) + 0.25: arr += 90
    finish(arr, t)
    return [lambda: series(img), lambda: tag(img, t, t0 + 0.1, "ANSBACH · COURT GARDEN · 14 DEC 1833", (70, 240), AMBER, 34),
            lambda: big(img, t, wt(8, 0), "1833", 540, 430, 160, PAPER, t1=wt(8, 4) - 0.05),
            lambda: big(img, t, wt(8, 4), "STABBED", 540, 430, 170, RED, t1=wt(8, 9) - 0.05),
            lambda: big(img, t, wt(8, 9), "\"A STRANGER\"", 540, 430, 140, PAPER, t1=wt(8, 14) - 0.05),
            lambda: big(img, t, wt(8, 14), "A PURSE...", 540, 430, 150, AMBER)]

def s_note(t, arr, img, t0):
    lt = t - t0; arr[:] = grad(INK_T, INK_B)
    lantern_glow(arr, 540, 1000, 600, 0.6)
    flip = ease((t - wt(9, 6)) / 0.6) if t > wt(9, 6) else 0.0
    sil(arr, lambda d, s, c: d.polygon(PP([(200, 400), (880, 380), (900, 1080), (180, 1100)], s), fill=c), PAPER, (255, 210, 150), 50, 0.5)
    def txt():
        lay = Image.new("RGBA", (700, 560), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        f = font(FONT_SMB, 110); d.text((150, 330), "M. L. Ö.", font=f, fill=(30, 20, 14, 255))
        write_lines(d, 1.0, 40, 60, 4, 600, (50, 36, 26, 255), 9)
        sx = abs(1 - 2 * flip); lay2 = lay if flip < 0.5 else lay
        if flip < 0.5: lay2 = lay.transpose(Image.FLIP_LEFT_RIGHT)
        lay2 = lay2.resize((max(1, int(700 * max(0.03, sx))), 560))
        img.alpha_composite(lay2, (int(540 - lay2.width / 2), 460))
    finish(arr, t)
    return [lambda: series(img), txt, lambda: tag(img, t, t0 + 0.2, "THE NOTE IN THE PURSE: MIRROR WRITING", (70, 240), AMBER, 34),
            lambda: big(img, t, wt(9, 5), "BACKWARDS", 540, 1600, 150, RED)]

def candle(arr, t, x, y, lit=1.0, sc=1.0):
    sil(arr, lambda d, s, c: d.rectangle(PP((x - 40 * sc, y, x + 40 * sc, y + 420 * sc), s), fill=c), (200, 186, 160), (255, 200, 140), 20, 0.3 * lit)
    if lit > 0:
        fl = 1 + 0.08 * math.sin(t * 23) + 0.05 * math.sin(t * 37)
        arr[:] = screen(arr, glow_img(lambda d, s: d.ellipse(PP((x - 220, y - 300, x + 220, y + 100), s), fill=LANT), 120, 8) * lit * 0.7)
        arr[:] = screen(arr, sharp_img(lambda d, s: d.ellipse(PP((x - 20 * sc, y - 90 * sc * fl, x + 20 * sc, y), s), fill=(255, 230, 170))) * lit)
    else:
        arr[:] = screen(arr, glow_img(lambda d, s: d.line(PP([(x, y), (x + 30, y - 200), (x - 20, y - 420)], s), fill=(90, 90, 90), width=10), 30, 2) * 0.6)

def s_dead(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((20, 14, 10), (3, 2, 2))
    lit = 1.0 if t < wt(10, 4) else 0.0
    candle(arr, t, 540, 1000, lit, 1.4)
    if lit == 0: arr *= 0.75
    finish(arr, t)
    return [lambda: series(img), lambda: big(img, t, wt(10, 0), "3 DAYS LATER", 540, 430, 140, PAPER),
            lambda: tag(img, t, wt(10, 5), "THE COURT SUSPECTED A SELF-INFLICTED WOUND", (70, 1640), AMBER, 32),
            lambda: big(img, t, wt(10, 10), "HIMSELF?", 540, 1800, 130, RED)]

def s_dna(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((16, 12, 10), (3, 2, 2))
    def helix(d, s, c, ph):
        for j in range(60):
            y = 300 + j * 22; a = j * 0.32 + ph
            x1 = 540 + 230 * math.sin(a); x2 = 540 - 230 * math.sin(a)
            d.ellipse(PP((x1 - 12, y - 12, x1 + 12, y + 12), s), fill=c); d.ellipse(PP((x2 - 12, y - 12, x2 + 12, y + 12), s), fill=c)
            if j % 3 == 0: d.line(PP([(x1, y), (x2, y)], s), fill=c, width=max(1, int(4 * s)))
    arr[:] = screen(arr, glow_img(lambda d, s: helix(d, s, (255, 160, 60), lt * 1.6), 26, 4) * 0.8)
    arr[:] = screen(arr, sharp_img(lambda d, s: helix(d, s, (255, 210, 140), lt * 1.6)))
    def hair(d, s, c):
        for j in range(30): d.arc(PP((300 + j * 6, 1500, 800 + j * 4, 1800), s), 190, 340, fill=c, width=3)
    arr[:] = screen(arr, sharp_img(lambda d, s: hair(d, s, (150, 110, 60))))
    no = t >= wt(11, 8) - 0.05
    if no: arr *= np.array([1.25, 0.6, 0.5], np.float32)
    finish(arr, t)
    return [lambda: series(img), lambda: tag(img, t, t0 + 0.2, "2024 STUDY · HAIR SAMPLES vs HOUSE OF BADEN", (70, 240), AMBER, 32),
            lambda: big(img, t, wt(11, 1), "2024", 540, 430, 170, PAPER, t1=wt(11, 8) - 0.05), lambda: big(img, t, wt(11, 8), "NO PRINCE", 540, 430, 180, RED)]

def s_grave(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((40, 40, 44), (6, 6, 8))
    def stone(d, s, c):
        d.rectangle(PP((200, 700, 880, 1700), s), fill=c); d.pieslice(PP((200, 360, 880, 1040), s), 180, 360, fill=c)
    sil(arr, stone, (88, 82, 74), (200, 190, 170), 40, 0.3)
    ground(arr, 1650, (14, 14, 12))
    def ins():
        d = ImageDraw.Draw(img); f = font(FONT_SMB, 48)
        for j, ln in enumerate(("CASPARUS HAUSER", "AENIGMA", "SUI TEMPORIS", "IGNOTA NATIVITAS", "OCCULTA MORS", "MDCCCXXXIII")):
            b = d.textbbox((0, 0), ln, font=f); d.text(((W - (b[2] - b[0])) // 2, 600 + j * 78), ln, font=f, fill=(36, 32, 28, 255))
    finish(arr, t)
    return [lambda: series(img), ins, lambda: tag(img, t, t0 + 0.2, "HIS GRAVE: \"RIDDLE OF HIS TIME\"", (70, 240), AMBER, 34),
            lambda: big(img, t, wt(12, 4), "NOBODY KNOWS", 540, 1820, 120, PAPER)]

def s_began(t, arr, img, t0):
    lt = t - t0; shot_wide(t, arr, CUT1 + lt * 0.6)
    finish(arr, t)
    return [lambda: series(img)]

def s_loop(t, arr, img, t0):
    u = t - TOTAL
    out = s_hook(t, arr, img, u)
    a = 1 - ease((t - (TOTAL - 0.35)) / 0.3)
    def endtxt():
        if t < t0 + 0.2: return
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); k = eout((t - t0 - 0.2) / 0.3)
        def c(y, s, f, col):
            b = d.textbbox((0, 0), s, font=f); d.text(((W - (b[2] - b[0])) // 2, y), s, font=f, fill=col + (int(255 * k),), stroke_width=6, stroke_fill=(0, 0, 0, int(220 * k)))
        d.rounded_rectangle((40, 1540, 1040, 1850), radius=30, fill=(0, 0, 0, int(170 * k)))
        d.rectangle((530, 1580, 550, 1622), fill=(230, 215, 190, int(255 * k))); d.ellipse((533, 1556, 547, 1580), fill=(255, 190, 90, int(255 * k)))
        c(1630, "FOLLOW FOR EPISODE 032", font(FONT_BIG, 84), AMBER)
        c(1760, "REAL STORIES. UNANSWERED QUESTIONS.", font(FONT_SMB, 40), WHITE)
        lay.putalpha(lay.split()[3].point(lambda v: int(v * a))); img.alpha_composite(lay)
    return out + [endtxt]

def ZOOM(t, a, b, lt, si):
    if si == 0: return 1.005 + 0.05 * ease(t / 5)
    if si == len(SC) - 1: return 1.005 + 0.05 * ease((t - TOTAL) / 5 + 0) if t < TOTAL else 1.005
    return 1.005 + 0.06 * ease(lt / max(1, b - a)) + 0.004 * math.sin(t * 1.3)

LOOP0 = TOTAL - 2.2
_B = [0.0, ps(1) - 0.1, ps(2) - 0.1, ps(3) - 0.1, ps(4) - 0.1, ps(5) - 0.1, ps(6) - 0.1, ps(7) - 0.1, ps(8) - 0.1, ps(9) - 0.1, ps(10) - 0.1, ps(11) - 0.1, ps(12) - 0.1, ps(13) - 0.1, LOOP0, TOTAL]
_F = [lambda t, a, i: s_hook(t, a, i, t), s_date, s_letter, s_name, s_horse, s_cell, s_rumor, s_question, s_park, s_note, s_dead, s_dna, s_grave, s_began, s_loop]
SC = [(_B[j], _B[j + 1], (_F[0] if j == 0 else (lambda f, t0: (lambda t, a, i: f(t, a, i, t0)))(_F[j], _B[j]))) for j in range(len(_F))]
IMPACTS = [wt(2, 7), wt(8, 4), wt(8, 16), wt(10, 4), wt(11, 8)]
