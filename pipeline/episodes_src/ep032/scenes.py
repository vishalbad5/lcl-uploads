# ---------------- Ep 032 scenes: Mary Toft, the rabbit hoax (1726) - Georgian broadsheet woodcut style (cream rag paper, black ink cuts, printer's red) ----------------
WJ = json.load(open("words.json"))
def wt(i, k): return WJ[str(i)][k][0]
HL = set("woman birth rabbits king's surgeon believes england 1726 godalming mary toft labour doctor john howard pieces 9 baby dead king george first nathaniel st andré convinced explanation pregnant rabbit startled field craving liar pawn comment one word porter caught sneaking sister-in-law smallest december 7th confesses hoax prison ruined london news".split())
REDW = {"rabbits", "dead", "liar", "caught", "hoax", "prison", "ruined"}
PAPERC = (236, 224, 196); INK = (22, 18, 16); PRED = (178, 28, 24)
FONT_SER = "/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf"
def PP(pts, s):
    if isinstance(pts[0], (int, float, np.floating)): return [v * s for v in pts]
    return [(x * s, y * s) for x, y in pts]
_r = np.random.default_rng(32)
FIB = np.asarray(Image.fromarray((_r.random((H // 6, W // 6)) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(1)), np.float32)[..., None] / 255
CUTS = ((np.sin(yy / 4.2 + np.sin(xx / 47) * 2.5) > 0.86).astype(np.float32))[..., None]
BORDER = np.zeros((H, W, 1), np.float32)
BORDER[40:52, 40:W - 40] = 1; BORDER[H - 52:H - 40, 40:W - 40] = 1; BORDER[40:H - 40, 40:52] = 1; BORDER[40:H - 40, W - 52:W - 40] = 1
BORDER[66:70, 66:W - 66] = 1; BORDER[H - 70:H - 66, 66:W - 66] = 1; BORDER[66:H - 66, 66:70] = 1; BORDER[66:H - 66, W - 70:W - 66] = 1

def paper(arr, tone=1.0):
    arr[:] = np.array(PAPERC, np.float32) * tone
def finish(arr, t):
    arr *= 0.9 + 0.12 * FIB
    arr[:] = arr * (1 - BORDER) + BORDER * np.array(INK, np.float32)
    fr = int(t * 10); r = np.random.default_rng(fr)
    arr += r.normal(0, 3, (1, 1, 1))  # slight print flicker

def ink(arr, fn, col=INK, cuts=True):
    m = sharp_img(lambda d, s: fn(d, s, (255, 255, 255)))[..., :1] / 255
    arr[:] = arr * (1 - m) + m * np.array(col, np.float32)
    if cuts: arr[:] = arr * (1 - m * CUTS * 0.75) + m * CUTS * 0.75 * np.array(PAPERC, np.float32)

def woman(d, s, x, y, sc, c, arm=0.0):
    def P(px, py): return ((x + px * sc) * s, (y + py * sc) * s)
    d.polygon([P(-260, 0), P(-150, -420), P(-80, -560), P(80, -560), P(150, -420), P(260, 0)], fill=c)   # skirt
    d.polygon([P(-80, -560), P(-90, -780), P(90, -780), P(80, -560)], fill=c)                          # bodice
    d.ellipse([*P(-55, -905), *P(55, -780)], fill=c)                                                    # head
    d.ellipse([*P(-95, -960), *P(95, -820)], fill=c)                                                    # bonnet
    d.polygon([P(-85, -760), P(-120 - 60 * arm, -560 - 140 * arm), P(-90 - 60 * arm, -545 - 140 * arm), P(-60, -740)], fill=c)
    d.polygon([P(85, -760), P(120 + 60 * arm, -560 - 140 * arm), P(90 + 60 * arm, -545 - 140 * arm), P(60, -740)], fill=c)

def doctor(d, s, x, y, sc, c, hat=True, lean=0.0):
    def P(px, py): return ((x + (px + lean * -py / 900) * sc) * s, (y + py * sc) * s)
    for lx in (-40, 40): d.polygon([P(lx - 22, -380), P(lx + 22, -380), P(lx + 18, -20), P(lx - 18, -20)], fill=c)
    for lx in (-40, 40): d.ellipse([*P(lx - 35, -30), *P(lx + 45, 5)], fill=c)
    d.polygon([P(-110, -760), P(110, -760), P(170, -330), P(-170, -330)], fill=c)                      # coat
    d.ellipse([*P(-55, -900), *P(55, -770)], fill=c)
    for j in range(4): d.ellipse([*P(-80 + j * 4, -850 + j * 25), *P(-30 + j * 4, -800 + j * 25)], fill=c)  # wig curls
    for j in range(4): d.ellipse([*P(30 - j * 4, -850 + j * 25), *P(80 - j * 4, -800 + j * 25)], fill=c)
    if hat: d.polygon([P(-120, -880), P(0, -1010), P(120, -880), P(0, -910)], fill=c)              # tricorn
    d.polygon([P(100, -730), P(130, -720), P(160, -480), P(130, -470)], fill=c)
    d.polygon([P(-100, -730), P(-130, -720), P(-160, -480), P(-130, -470)], fill=c)

def rabbit(d, s, x, y, sc, c, hop=0.0, flip=1):
    def P(px, py): return ((x + flip * px * sc) * s, (y + (py - hop) * sc) * s)
    def E(a, b, **kw):
        (x0, y0), (x1, y1) = P(*a), P(*b); d.ellipse([min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1)], **kw)
    E((-120, -135), (95, 0), fill=c)
    E((-140, -150), (-10, 10), fill=c)
    E((55, -200), (170, -100), fill=c)
    d.polygon([P(85, -185), P(-5, -330), P(30, -345), P(115, -190)], fill=c)
    d.polygon([P(110, -190), P(55, -350), P(90, -360), P(140, -190)], fill=c)
    E((-170, -110), (-120, -60), fill=c)
    d.polygon([P(60, -40), P(110, -40), P(130, 0), P(70, 0)], fill=c)

def crown(d, s, x, y, sc, c):
    def P(px, py): return ((x + px * sc) * s, (y + py * sc) * s)
    d.polygon([P(-120, 0), P(-140, -130), P(-70, -60), P(-35, -160), P(0, -70), P(35, -160), P(70, -60), P(140, -130), P(120, 0)], fill=c)

def big(img, t, t0, text, x, y, size, col, rot=0, t1=None, stroke=(0, 0, 0), fnt=FONT_BIG):
    if t < t0 or (t1 is not None and t > t1): return
    k = eout((t - t0) / 0.15); sc = 1.5 - 0.5 * k
    f = font(fnt, size); b = f.getbbox(text); lay = Image.new("RGBA", (b[2] + 40, b[3] + 40), (0, 0, 0, 0))
    ImageDraw.Draw(lay).text((20, 10), text, font=f, fill=col + (255,), stroke_width=6, stroke_fill=stroke + (230,))
    lay = lay.resize((int(lay.width * sc), int(lay.height * sc))).rotate(rot, Image.BILINEAR, expand=True)
    lay.putalpha(lay.split()[3].point(lambda v: int(v * min(1, k * 1.4))))
    img.alpha_composite(lay, (int(x - lay.width / 2), int(y - lay.height / 2)))

def stamp(img, t, t0, text, x, y, size=150, rot=-12, t1=None):
    if t < t0 or (t1 is not None and t > t1): return
    k = eout((t - t0) / 0.12); sc = 1.8 - 0.8 * k
    f = font(FONT_BIG, size); b = f.getbbox(text); lay = Image.new("RGBA", (b[2] + 80, b[3] + 70), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rectangle((8, 8, lay.width - 8, lay.height - 8), outline=PRED + (230,), width=12)
    d.text((40, 22), text, font=f, fill=PRED + (235,))
    lay = lay.resize((int(lay.width * sc), int(lay.height * sc))).rotate(rot, Image.BILINEAR, expand=True)
    img.alpha_composite(lay, (int(x - lay.width / 2), int(y - lay.height / 2)))

def series(img):
    d = ImageDraw.Draw(img); f = font(FONT_SMB, 36)
    d.rectangle((90, 100, 520, 156), fill=INK + (255,)); d.text((108, 106), "REAL OR HOAX? #1", font=f, fill=PAPERC + (255,))

def tg(img, t, t0, text, y=180, col=PRED):
    if t < t0: return
    n = int(len(text) * min(1, (t - t0) / 0.5)); d = ImageDraw.Draw(img)
    d.text((96, y), text[:n], font=font(FONT_SMB, 34), fill=col + (255,))

def ground(arr, y=1650):
    ink(arr, lambda d, s, c: d.rectangle(PP((70, y, W - 70, y + 14), s), fill=c), INK, False)
    def tufts(d, s, c):
        for j in range(16): x = 100 + j * 58; d.line(PP([(x, y), (x + 12, y - 30)], s), fill=c, width=3)
    ink(arr, tufts, INK, False)

# ---------------- hook ----------------
RB = [(170, 1560, 1.0, 1), (900, 1580, 1.0, -1), (300, 1790, 1.1, 1), (790, 1800, 1.1, -1), (160, 1150, 0.8, 1), (930, 1120, 0.8, -1)]
CUT1 = wt(1, 0) - 0.1
def shot_mary(t, arr, u):
    paper(arr)
    ink(arr, lambda d, s, c: woman(d, s, 540, 1600, 1.3, c, 0.15 + 0.05 * math.sin(u * 2)))
    for j, (x, y, sc, fl) in enumerate(RB):
        hop = 60 * abs(math.sin(u * 3.2 + j * 1.3))
        ink(arr, lambda d, s, c, x=x, y=y, sc=sc, fl=fl, hop=hop: rabbit(d, s, x, y, sc, c, hop, fl), INK, False)
def shot_surgeon(t, arr, u):
    paper(arr)
    ink(arr, lambda d, s, c: doctor(d, s, 540, 1820, 1.6, c, True, 20 * math.sin(u * 2)))

def s_hook(t, arr, img, u):
    if u < CUT1: shot_mary(t, arr, u)
    else: shot_surgeon(t, arr, u)
    finish(arr, t)
    out = [lambda: series(img)]
    if u >= -0.01:
        if u < CUT1:
            out.append(lambda: tg(img, t, 0.3, "TRUE STORY · RECREATION"))
            out.append(lambda: big(img, t, wt(0, 7), "RABBITS?!", 540, 420, 200, PRED))
        else:
            out.append(lambda: big(img, t, wt(1, 2), "THE KING'S SURGEON", 540, 900 - 520 + 120, 110, INK, stroke=PAPERC))
    return out

def s_date(t, arr, img, t0):
    lt = t - t0; paper(arr)
    def roofs(d, s, c):
        x = 70
        while x < W - 70:
            w_ = 150 + (x * 37) % 80; h_ = 200 + (x * 13) % 160
            d.polygon(PP([(x, 1700), (x, 1700 - h_), (x + w_ / 2, 1700 - h_ - 120), (x + w_, 1700 - h_), (x + w_, 1700)], s), fill=c); x += w_ + 10
    ink(arr, roofs)
    finish(arr, t)
    def mast():
        d = ImageDraw.Draw(img); d.line((110, 330, 970, 330), fill=INK + (255,), width=6); d.line((110, 760, 970, 760), fill=INK + (255,), width=6)
    return [lambda: series(img), mast, lambda: big(img, t, wt(2, 0), "ENGLAND", 540, 440, 170, INK, stroke=PAPERC, fnt=FONT_BIG),
            lambda: big(img, t, wt(2, 1), "1726", 540, 640, 150, PRED, stroke=PAPERC)]

def cottage(d, s, x, y, sc, c):
    def P(px, py): return ((x + px * sc) * s, (y + py * sc) * s)
    d.rectangle([*P(-260, -320), *P(260, 0)], fill=c); d.polygon([P(-320, -300), P(0, -560), P(320, -300)], fill=c)
    d.rectangle([*P(140, -620), *P(200, -420)], fill=c)
def s_town(t, arr, img, t0):
    lt = t - t0; paper(arr)
    ink(arr, lambda d, s, c: cottage(d, s, 380 - 15 * lt, 1650, 1.3, c))
    ground(arr)
    ink(arr, lambda d, s, c: woman(d, s, 800 - 25 * lt, 1660, 0.8, c, 0.05))
    finish(arr, t)
    return [lambda: series(img), lambda: tg(img, t, t0 + 0.1, "GODALMING, SURREY"),
            lambda: big(img, t, wt(3, 10), "MARY TOFT", 540, 470, 170, PRED, stroke=INK)]

def s_howard(t, arr, img, t0):
    lt = t - t0; paper(arr)
    ink(arr, lambda d, s, c: doctor(d, s, 360, 1820, 1.25, c, True, 10 * math.sin(lt * 2)))
    k = ease((t - wt(4, 7)) / 0.5) if t > wt(4, 7) else 0
    if k > 0:
        ink(arr, lambda d, s, c: d.rectangle(PP((560, 1300, 940, 1330), s), fill=c), INK, False)
        for j in range(3):
            ink(arr, lambda d, s, c, j=j: rabbit(d, s, 620 + j * 110, 1300, 0.45 * k, c, 0, 1), INK, False)
    finish(arr, t)
    return [lambda: series(img), lambda: tg(img, t, t0 + 0.1, "SURGEON JOHN HOWARD, GUILDFORD"),
            lambda: big(img, t, wt(4, 7), "PIECES OF RABBITS", 540, 470, 120, PRED, stroke=INK)]

def s_nine(t, arr, img, t0):
    lt = t - t0; paper(arr)
    n = 0 if t < wt(5, 6) - 0.1 else min(9, 1 + int((t - wt(5, 6) + 0.1) / 0.12))
    for j in range(n):
        x = 250 + (j % 3) * 290; y = 1000 + (j // 3) * 300
        ink(arr, lambda d, s, c, x=x, y=y: rabbit(d, s, x, y, 0.85, c, 0, 1), INK, False)
    finish(arr, t)
    def tally():
        d = ImageDraw.Draw(img)
        for j in range(n):
            x = 250 + (j % 3) * 290; y = 1000 + (j // 3) * 300
            if t > wt(5, 9): d.line((x - 120, y - 200, x + 140, y + 10), fill=PRED + (255,), width=12)
    return [lambda: series(img), tally, lambda: big(img, t, wt(5, 2), "IN ONE DAY", 540, 430, 120, INK, stroke=PAPERC, t1=wt(5, 6) - 0.1),
            lambda: big(img, t, wt(5, 6), "9 RABBITS", 540, 430, 160, INK, stroke=PAPERC, t1=wt(5, 9) - 0.1),
            lambda: big(img, t, wt(5, 9), "ALL DEAD", 540, 430, 170, PRED, stroke=INK)]

def s_king(t, arr, img, t0):
    lt = t - t0; paper(arr)
    ink(arr, lambda d, s, c: d.ellipse(PP((190, 640, 890, 1340), s), fill=c))
    arr[:] = arr  # medallion
    def bust(d, s, c):
        d.ellipse(PP((420, 800, 640, 1040), s), fill=c); d.polygon(PP([(330, 1300), (430, 1020), (640, 1020), (750, 1300)], s), fill=c)
        for j in range(5): d.ellipse(PP((380 + j * 12, 860 + j * 45, 450 + j * 12, 930 + j * 45), s), fill=c)
    ink(arr, bust, PAPERC, False)
    ink(arr, lambda d, s, c: crown(d, s, 530, 820, 0.9, c), PRED, False)
    finish(arr, t)
    return [lambda: series(img), lambda: big(img, t, wt(6, 3), "KING GEORGE I", 540, 470, 140, INK, stroke=PAPERC)]

def s_standre(t, arr, img, t0):
    lt = t - t0; paper(arr)
    ink(arr, lambda d, s, c: doctor(d, s, 540, 1850, 1.45, c, False, 30 * math.sin(lt)))
    def glass(d, s, c):
        d.ellipse(PP((700, 900, 880, 1080), s), outline=c, width=int(18 * s) or 1); d.line(PP([(720, 1060), (640, 1170)], s), fill=c, width=int(22 * s) or 1)
    ink(arr, glass, INK, False)
    finish(arr, t)
    return [lambda: series(img), lambda: tg(img, t, t0 + 0.1, "NATHANIEL ST. ANDRE, THE KING'S SURGEON-ANATOMIST"),
            lambda: big(img, t, wt(7, 4), "ST. ANDRÉ", 540, 440, 160, INK, stroke=PAPERC),
            lambda: stamp(img, t, wt(7, 11), "CONVINCED", 540, 1560, 120)]

def s_field(t, arr, img, t0):
    lt = t - t0; paper(arr)
    ground(arr, 1600)
    ink(arr, lambda d, s, c: woman(d, s, 330, 1600, 0.9, c, 0.6 if t > wt(8, 7) else 0.0))
    rx = 1000 - 140 * lt
    ink(arr, lambda d, s, c: rabbit(d, s, rx, 1600, 0.8, c, 120 * abs(math.sin(lt * 4)), -1), INK, False)
    if t > wt(8, 13):
        def bubble(d, s, c):
            for j, (x, y, r) in enumerate(((420, 760, 220), (560, 1050, 40), (500, 1120, 24))): d.ellipse(PP((x - r * 1.3, y - r, x + r * 1.3, y + r), s), outline=c, width=int(10 * s) or 1)
        ink(arr, bubble, INK, False)
        for j in range(3): ink(arr, lambda d, s, c, j=j: rabbit(d, s, 290 + j * 120, 840, 0.45, c, 25 * abs(math.sin(lt * 5 + j)), 1), INK, False)
    finish(arr, t)
    return [lambda: series(img), lambda: tg(img, t, t0 + 0.1, "HER CLAIM"),
            lambda: big(img, t, wt(8, 6), "STARTLED", 540, 420 if t < wt(8, 13) else 360, 130, PRED, stroke=INK)]

def strings(d, s, c):
    for x in (380, 540, 700): d.line(PP([(x, 300), (540 + (x - 540) * 0.3, 900)], s), fill=c, width=4)
def s_question(t, arr, img, t0):
    lt = t - t0; paper(arr)
    ink(arr, lambda d, s, c: woman(d, s, 290, 1600, 0.85, c, 0.1))
    ink(arr, lambda d, s, c: woman(d, s, 790, 1600, 0.85, c, 0.6))
    ink(arr, lambda d, s, c: [d.line(PP([(x, 380), (790 + (x - 790) * 0.5, 930 + abs(x - 790))], s), fill=c, width=4) for x in (640, 790, 940)], INK, False)
    ink(arr, lambda d, s, c: d.rectangle(PP((620, 360, 960, 390), s), fill=c), INK, False)
    ink(arr, lambda d, s, c: d.rectangle(PP((537, 300, 543, 1700), s), fill=c), INK, False)
    finish(arr, t)
    return [lambda: series(img), lambda: big(img, t, wt(9, 0), "LIAR", 290, 560, 150, PRED, stroke=INK),
            lambda: big(img, t, wt(9, 2), "PAWN?", 790, 560, 150, INK, stroke=PAPERC), lambda: big(img, t, wt(9, 3), "COMMENT ONE WORD", 540, 1790, 90, PRED, stroke=INK)]

def door(d, s, c, x=760):
    d.rectangle(PP((x - 170, 800, x + 170, 1660), s), outline=c, width=int(16 * s) or 1); d.ellipse(PP((x - 140, 1220, x - 110, 1250), s), fill=c)
def porter(d, s, x, y, sc, c):
    def P(px, py): return ((x + px * sc) * s, (y + py * sc) * s)
    d.polygon([P(-110, -760), P(110, -760), P(140, 0), P(-140, 0)], fill=c); d.ellipse([*P(-55, -900), *P(55, -770)], fill=c)
    d.chord([*P(-70, -940), *P(70, -840)], 180, 360, fill=c)
def s_porter(t, arr, img, t0):
    lt = t - t0; paper(arr)
    ink(arr, door)
    px = 120 + 260 * ease(lt / 2.6)
    ink(arr, lambda d, s, c: porter(d, s, px, 1660, 1.0, c))
    ink(arr, lambda d, s, c: rabbit(d, s, px + 70, 1100, 0.5, c, 0, 1), PAPERC, False)
    finish(arr, t)
    return [lambda: series(img), lambda: tg(img, t, t0 + 0.1, "LONDON · LACY'S BAGNIO, LEICESTER FIELDS"),
            lambda: stamp(img, t, wt(10, 4), "CAUGHT", 540, 520, 170)]

def s_sister(t, arr, img, t0):
    lt = t - t0; paper(arr)
    ink(arr, lambda d, s, c: woman(d, s, 330, 1750, 1.1, c, 0.3))
    ink(arr, lambda d, s, c: porter(d, s, 780, 1750, 1.05, c))
    k = ease((t - wt(11, 8)) / 0.6) if t > wt(11, 8) else 0
    if k: ink(arr, lambda d, s, c: rabbit(d, s, 540, 900, 0.35 + 0.25 * k, c, 0, 1), PRED, False)
    finish(arr, t)
    return [lambda: series(img), lambda: tg(img, t, t0 + 0.1, "MARGARET TOFT, HER SISTER-IN-LAW"),
            lambda: big(img, t, wt(11, 8), "THE SMALLEST ONE", 540, 460, 130, PRED, stroke=INK)]

def s_confess(t, arr, img, t0):
    lt = t - t0; paper(arr)
    def page(d, s, c):
        for j in range(16): d.rectangle(PP((150, 700 + j * 52, 930 - (j * 37) % 200, 718 + j * 52), s), fill=c)
    ink(arr, page, (90, 80, 70), False)
    finish(arr, t)
    return [lambda: series(img), lambda: big(img, t, wt(12, 0), "7 DEC 1726", 540, 430, 140, INK, stroke=PAPERC),
            lambda: big(img, t, wt(12, 3), "CONFESSES", 540, 600, 110, INK, stroke=PAPERC),
            lambda: stamp(img, t, wt(12, 8), "HOAX", 540, 1550, 230, -10)]

def s_prison(t, arr, img, t0):
    lt = t - t0; paper(arr)
    ink(arr, lambda d, s, c: woman(d, s, 540, 1700, 1.15, c, 0.0))
    if t < wt(13, 4) - 0.1:
        k = eout((t - t0) / 0.3)
        ink(arr, lambda d, s, c: [d.rectangle(PP((x - 14, 300, x + 14, 300 + 1450 * k), s), fill=c) for x in range(170, 960, 110)], INK, False)
    else:
        paper(arr); ink(arr, lambda d, s, c: doctor(d, s, 540, 1820, 1.4, c, False, -90 * ease((t - wt(13, 4)) / 1.0)))
    finish(arr, t)
    return [lambda: series(img), lambda: big(img, t, wt(13, 3), "PRISON", 540, 470, 170, PRED, stroke=INK, t1=wt(13, 4) - 0.1),
            lambda: stamp(img, t, wt(13, 8), "RUINED", 540, 520, 160, 8)]

def s_london(t, arr, img, t0):
    lt = t - t0; paper(arr)
    def sky(d, s, c):
        d.rectangle(PP((70, 1300, W - 70, 1700), s), fill=c)
        d.chord(PP((390, 900, 690, 1200), s), 180, 360, fill=c); d.rectangle(PP((400, 1050, 680, 1310), s), fill=c); d.rectangle(PP((525, 820, 555, 910), s), fill=c)
        for x in range(90, W - 90, 140): d.polygon(PP([(x, 1310), (x + 50, 1150 - (x * 7) % 90), (x + 100, 1310)], s), fill=c)
    ink(arr, sky)
    for j, x in enumerate((200, 420, 660, 880)):
        ink(arr, lambda d, s, c, x=x, j=j: doctor(d, s, x, 1900, 0.55, c, j % 2 == 0), INK, False)
    finish(arr, t)
    return [lambda: series(img), lambda: big(img, t, wt(14, 4), "LONDON", 540, 470, 180, INK, stroke=PAPERC)]

def s_loop(t, arr, img, t0):
    u = t - TOTAL
    out = s_hook(t, arr, img, u)
    a = 1 - ease((t - (TOTAL - 0.35)) / 0.3)
    def endtxt():
        if t < t0 + 0.2: return
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); k = eout((t - t0 - 0.2) / 0.3)
        def c(y, s, f, col):
            b = d.textbbox((0, 0), s, font=f); d.text(((W - (b[2] - b[0])) // 2, y), s, font=f, fill=col + (int(255 * k),), stroke_width=6, stroke_fill=(0, 0, 0, int(220 * k)))
        d.rounded_rectangle((40, 1540, 1040, 1850), radius=30, fill=(0, 0, 0, int(190 * k)))
        d.rectangle((530, 1580, 550, 1622), fill=(230, 215, 190, int(255 * k))); d.ellipse((533, 1556, 547, 1580), fill=(255, 190, 90, int(255 * k)))
        c(1630, "FOLLOW FOR EPISODE 033", font(FONT_BIG, 84), AMBER)
        c(1760, "REAL STORIES. UNANSWERED QUESTIONS.", font(FONT_SMB, 40), WHITE)
        lay.putalpha(lay.split()[3].point(lambda v: int(v * a))); img.alpha_composite(lay)
    return out + [endtxt]

def ZOOM(t, a, b, lt, si):
    if si == 0: return 1.005 + 0.05 * ease(t / 5)
    if si == len(SC) - 1: return 1.005 + 0.05 * ease((t - TOTAL) / 5 + 0) if t < TOTAL else 1.005
    return 1.005 + 0.06 * ease(lt / max(1, b - a)) + 0.004 * math.sin(t * 1.3)

LOOP0 = TOTAL - 2.2
_B = [0.0, ps(2) - 0.15, ps(3) - 0.1, ps(4) - 0.1, ps(5) - 0.1, ps(6) - 0.1, ps(7) - 0.1, ps(8) - 0.1, ps(9) - 0.1, ps(10) - 0.15, ps(11) - 0.1, ps(12) - 0.1, ps(13) - 0.1, ps(14) - 0.1, LOOP0, TOTAL]
_F = [lambda t, a, i: s_hook(t, a, i, t), s_date, s_town, s_howard, s_nine, s_king, s_standre, s_field, s_question, s_porter, s_sister, s_confess, s_prison, s_london, s_loop]
SC = [(_B[j], _B[j + 1], (_F[0] if j == 0 else (lambda f, t0: (lambda t, a, i: f(t, a, i, t0)))(_F[j], _B[j]))) for j in range(len(_F))]
IMPACTS = [wt(0, 7), wt(5, 9), wt(7, 11), wt(10, 4), wt(12, 8)]
