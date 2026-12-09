# ---------------- Ep 038 scenes: Phineas Gage (Vermont 1848) - dark cinematic storm/fog, candle-orange rim light, iron rod through a profile silhouette, x-ray skull inserts ----------------
WJ = json.load(open("words.json"))
def wt(i, k): return WJ[str(i)][k][0]
HL = set("13pound iron bar straight skull vermont 1848 phineas gage blasting rock railroad spark powder explodes rod metre cheekbone flies top head lands 25 metres away talking minutes ox cart friends no longer changed man exaggerated legend comment one word stagecoaches chile years harvard proof".split())
REDW = {"skull", "explodes", "head", "no", "longer", "changed", "exaggerated"}
SIL = (8, 7, 9); ORG = (255, 140, 40); IRON = (70, 64, 60)
def PP(pts, s):
    if isinstance(pts[0], (int, float, np.floating)): return [v * s for v in pts]
    return [(x * s, y * s) for x, y in pts]
def paint(arr, fn, col, a=1.0):
    m = sharp_img(lambda d, s: fn(d, s, (255, 255, 255)))[..., :1] / 255 * a
    arr[:] = arr * (1 - m) + m * np.array(col, np.float32)
def glow(arr, fn, col, blur=40, k=1.0):
    g = glow_img(lambda d, s: fn(d, s, (255, 255, 255)), blur)[..., :1] / 255
    arr[:] = screen(arr, g * np.array(col, np.float32) * k)
def fin_(arr, t):
    r = np.random.default_rng(int(t * 30)); arr += r.normal(0, 2.0, (1, 1, 1))
def storm(arr, t, top=(14, 16, 24), bot=(34, 24, 20), fl=True):
    arr[:] = grad(top, bot)
    for j in range(3):
        x = ((t * (25 + j * 12) + j * 400) % 1600) - 260
        glow(arr, lambda d, s, c, x=x, j=j: d.ellipse(PP((x, 1350 + j * 140, x + 700, 1600 + j * 140), s), fill=c), (60, 58, 62), 90, 0.5)
    if fl:
        ph = (t * 0.37) % 1
        if ph < 0.05 or 0.09 < ph < 0.12: arr[:] += 38
    snow(arr, t, speed=0.5, drift=(-0.25, 0.9), bright=0.45, color=(150, 160, 180))
HEAD = [(-230, -120), (-200, -260), (-120, -330), (0, -352), (110, -322), (190, -250), (222, -160), (226, -80), (272, -18), (242, 12), (238, 60), (252, 90),
        (236, 122), (230, 152), (200, 200), (150, 232), (90, 242), (70, 330), (90, 420), (300, 520), (330, 760), (-420, 760), (-390, 520), (-170, 430), (-110, 360), (-160, 250), (-232, 120), (-252, 0)]
ROD_A, ROD_B = (205, 520), (-40, -470)
def head(arr, t, x=540, y=880, sc=1.0, rod=1.0, rim=1.0, alive=0.0):
    def P(px, py): return (x + px * sc, y + py * sc)
    hp = [P(*p) for p in HEAD]
    glow(arr, lambda d, s, c: d.polygon(PP([(a + 18 * sc, b - 10 * sc) for a, b in hp], s), fill=c), ORG, 46, 1.25 * rim)
    paint(arr, lambda d, s, c: d.polygon(PP(hp, s), fill=c), SIL)
    paint(arr, lambda d, s, c: d.line(PP([P(-200, -250), P(-90, -340), P(60, -350), P(160, -290), P(218, -170), P(228, -80), P(272, -18)], s), fill=c, width=max(1, int(7 * sc * s))), (255, 170, 80), 0.75 * rim)
    if alive > 0:
        paint(arr, lambda d, s, c: d.ellipse(PP((*P(150, -120), *P(178, -100)), s), fill=c), (255, 210, 150), alive)
    if rod > 0:
        ax, ay = P(*ROD_A); bx, by = P(*ROD_B)
        ex, ey = ax + (bx - ax) * rod, ay + (by - ay) * rod
        glow(arr, lambda d, s, c: d.line(PP([(ax, ay), (ex, ey)], s), fill=c, width=max(1, int(40 * sc * s))), ORG, 30, 0.9)
        paint(arr, lambda d, s, c: d.line(PP([(ax, ay), (ex, ey)], s), fill=c, width=max(1, int(36 * sc * s))), (95, 86, 80))
        paint(arr, lambda d, s, c: d.line(PP([(ax + 6 * sc, ay), (ex + 6 * sc, ey)], s), fill=c, width=max(1, int(9 * sc * s))), (255, 200, 120), 0.95)
def xray(arr, t, rod=1.0, x=540, y=880, sc=1.15):
    arr[:] = grad((4, 12, 22), (2, 4, 10))
    def P(px, py): return (x + px * sc, y + py * sc)
    def skull(d, s, c):
        d.ellipse(PP((*P(-230, -360), *P(210, 120)), s), outline=c, width=max(1, int(10 * s)))
        d.ellipse(PP((*P(80, -120), *P(170, -30)), s), outline=c, width=max(1, int(8 * s)))
        d.line(PP([P(200, -40), P(250, 40), P(200, 80), P(220, 150), P(150, 230), P(40, 240), P(-40, 140)], s), fill=c, width=max(1, int(8 * s)))
        for j in range(6): d.line(PP([P(90 + j * 20, 150), P(90 + j * 20, 185)], s), fill=c, width=max(1, int(6 * s)))
        d.line(PP([P(40, 0), P(170, 10)], s), fill=c, width=max(1, int(7 * s)))
    glow(arr, skull, (120, 200, 255), 30, 0.9); paint(arr, skull, (190, 230, 255), 0.9)
    for j in range(0, H, 6): arr[j:j + 2] *= 0.85
    if rod > 0:
        ax, ay = P(*ROD_A); bx, by = P(*ROD_B); ex, ey = ax + (bx - ax) * rod, ay + (by - ay) * rod
        glow(arr, lambda d, s, c: d.line(PP([(ax, ay), (ex, ey)], s), fill=c, width=max(1, int(44 * s))), (255, 60, 40), 30, 1.0)
        paint(arr, lambda d, s, c: d.line(PP([(ax, ay), (ex, ey)], s), fill=c, width=max(1, int(22 * s))), (255, 90, 60))
def big(img, t, t0, text, x, y, size, col, t1=None, stroke=(0, 0, 0)):
    if t < t0 or (t1 is not None and t > t1): return
    k = 1.0 if t0 < 0 else eout((t - t0) / 0.15); sc = 1.4 - 0.4 * k
    f = font(FONT_BIG, size); b = f.getbbox(text); lay = Image.new("RGBA", (b[2] + 40, b[3] + 40), (0, 0, 0, 0))
    ImageDraw.Draw(lay).text((20, 10), text, font=f, fill=col + (255,), stroke_width=8, stroke_fill=stroke + (235,))
    lay = lay.resize((int(lay.width * sc), int(lay.height * sc)))
    lay.putalpha(lay.split()[3].point(lambda v: int(v * min(1, k * 1.4))))
    img.alpha_composite(lay, (int(x - lay.width / 2), int(y - lay.height / 2)))
def hud(img, t):
    d = ImageDraw.Draw(img); f = font(FONT_SMB, 32)
    if int(t * 2) % 2 == 0: d.ellipse((92, 112, 116, 136), fill=RED + (255,))
    d.text((130, 106), "CASE FILE · VERMONT 1848 · RECREATION", font=f, fill=WHITE + (230,), stroke_width=3, stroke_fill=(0, 0, 0, 200))
def tg(img, t, t0, text, y=170, col=AMBER):
    if t < t0: return
    n = int(len(text) * min(1, (t - t0) / 0.45)); ImageDraw.Draw(img).text((96, y), text[:n], font=font(FONT_SMB, 36), fill=col + (255,), stroke_width=3, stroke_fill=(0, 0, 0, 220))

# ---------------- hook / loop target (u = 0 at the first frame; the loop scene feeds u slightly < 0) ----------------
CUT1 = wt(0, 5) - 0.1
def s_hook(t, arr, img, u):
    if u < CUT1: storm(arr, t, fl=False); head(arr, t, 540, 900, 1.25 + 0.02 * max(u, 0))
    else: xray(arr, t, 1.0, 540, 860, 1.25)
    fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, -1, "THROUGH", 540, 250, 190, WHITE), lambda: big(img, t, -1, "HIS SKULL", 540, 455, 190, RED)]

def s_date(t, arr, img, t0):
    lt = t - t0; ts = wt(1, 2) - 0.05
    storm(arr, t, (16, 20, 30), (40, 30, 22))
    def hills(d, s, c):
        d.polygon(PP([(0, 1150), (250, 980), (520, 1080), (800, 940), (1080, 1060), (1080, 1920), (0, 1920)], s), fill=c)
    paint(arr, hills, (12, 12, 16))
    if t < ts:
        for j in range(12):
            y = 1200 + j * 60; w_ = 40 + j * 70
            paint(arr, lambda d, s, c, y=y, w_=w_: d.rectangle(PP((540 - w_, y, 540 + w_, y + 12), s), fill=c), (60, 44, 30))
        paint(arr, lambda d, s, c: (d.line(PP([(500, 1180), (80, 1920)], s), fill=c, width=int(10 * s) + 1), d.line(PP([(580, 1180), (1000, 1920)], s), fill=c, width=int(10 * s) + 1)), (110, 100, 90))
    else:
        paint(arr, lambda d, s, c: d.polygon(PP([(560, 1500), (640, 1240), (900, 1180), (1080, 1300), (1080, 1600)], s), fill=c), (26, 24, 26))
        sw = 30 * math.sin(lt * 6)
        def man(d, s, c):
            d.ellipse(PP((300, 1000, 380, 1090), s), fill=c); d.polygon(PP([(290, 1090), (390, 1090), (420, 1350), (270, 1350)], s), fill=c)
            d.rectangle(PP((290, 1350, 330, 1560), s), fill=c); d.rectangle(PP((360, 1350, 400, 1560), s), fill=c)
            d.polygon(PP([(270, 1040), (330, 1000), (340, 960), (290, 960)], s), fill=c)
        glow(arr, man, ORG, 30, 0.8); paint(arr, man, SIL)
        paint(arr, lambda d, s, c: d.line(PP([(380, 1150), (640, 1260 + sw)], s), fill=c, width=int(14 * s) + 1), IRON)
    fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(1, 0), "VERMONT", 540, 380, 200, WHITE, t1=ts), lambda: big(img, t, wt(1, 1), "1848", 540, 600, 200, AMBER, t1=ts),
            lambda: big(img, t, ts, "PHINEAS GAGE", 540, 420, 170, AMBER), lambda: tg(img, t, wt(1, 6), "RAILROAD BLASTING CREW · FOREMAN", 640, WHITE)]

def s_blast(t, arr, img, t0):
    lt = t - t0; te = wt(2, 4) - 0.05
    arr[:] = grad((6, 6, 10), (20, 14, 10))
    if t < te:
        for j in range(14):
            a_ = j / 14 * 2 * math.pi + lt * 9; r_ = 40 + 90 * ((lt * 3 + j * 0.37) % 1)
            paint(arr, lambda d, s, c, a_=a_, r_=r_: d.line(PP([(540, 1000), (540 + r_ * math.cos(a_), 1000 + r_ * math.sin(a_))], s), fill=c, width=max(1, int(5 * s))), (255, 220, 120))
        glow(arr, lambda d, s, c: d.ellipse(PP((500, 960, 580, 1040), s), fill=c), (255, 200, 90), 30, 1.3)
        paint(arr, lambda d, s, c: d.polygon(PP([(0, 1100), (1080, 1040), (1080, 1920), (0, 1920)], s), fill=c), (28, 24, 24))
    else:
        k = ease((t - te) / 0.6); r_ = 200 + 900 * k
        glow(arr, lambda d, s, c: d.ellipse(PP((540 - r_, 1000 - r_ * 1.2, 540 + r_, 1000 + r_ * 0.6), s), fill=c), (255, 120, 30), 120, 1.6 * (1 - 0.5 * k))
        glow(arr, lambda d, s, c: d.ellipse(PP((540 - r_ / 2, 1000 - r_ / 2, 540 + r_ / 2, 1000 + r_ / 3), s), fill=c), (255, 230, 150), 60, 1.2 * (1 - k))
        r = np.random.default_rng(5)
        for j in range(30):
            a_ = r.uniform(-3.0, -0.1); v = r.uniform(300, 900) * k
            paint(arr, lambda d, s, c, a_=a_, v=v: d.rectangle(PP((540 + v * math.cos(a_), 1000 + v * math.sin(a_), 540 + v * math.cos(a_) + 22, 1000 + v * math.sin(a_) + 18), s), fill=c), (20, 16, 14))
    fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(2, 0), "SPARK", 540, 420, 200, AMBER, t1=te), lambda: big(img, t, te, "BOOM", 540, 420, 280, RED)]

def s_enter(t, arr, img, t0):
    lt = t - t0; k = ease((t - wt(3, 9)) / 1.0) * 0.55
    xray(arr, t, max(0.05, k), 540, 880, 1.15 + 0.03 * lt)
    fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(3, 4), "OVER 1 METRE", 540, 330, 170, WHITE), lambda: tg(img, t, wt(3, 2), "TAMPING IRON · 3 FT 7 IN · 13 LB", 520, AMBER),
            lambda: tg(img, t, wt(3, 9), "ENTRY: UNDER LEFT CHEEKBONE", 1500, CYAN)]

def s_exit(t, arr, img, t0):
    lt = t - t0; k = 0.55 + 0.45 * ease((t - wt(4, 1)) / 0.5)
    if t < wt(4, 4): xray(arr, t, k, 540, 900, 1.2)
    else: storm(arr, t, fl=False); head(arr, t, 540, 940, 1.15, 1.0); glow(arr, lambda d, s, c: d.ellipse(PP((440, 330, 560, 450), s), fill=c), (255, 80, 40), 40, 1.0)
    fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(4, 1), "OUT THE TOP", 540, 300, 190, RED)]

def s_land(t, arr, img, t0):
    lt = t - t0; storm(arr, t, (20, 22, 30), (36, 28, 22))
    paint(arr, lambda d, s, c: d.polygon(PP([(0, 1400), (1080, 1350), (1080, 1920), (0, 1920)], s), fill=c), (20, 16, 14))
    k = ease(lt / 1.2); x = 120 + 600 * k; y = 300 + 1080 * k - 500 * math.sin(math.pi * k) * 0.6; a_ = -1.2 + 2.2 * k
    paint(arr, lambda d, s, c: d.line(PP([(x - 260 * math.cos(a_), y - 260 * math.sin(a_)), (x + 260 * math.cos(a_), y + 260 * math.sin(a_))], s), fill=c, width=max(1, int(22 * s))), IRON)
    glow(arr, lambda d, s, c: d.line(PP([(x - 260 * math.cos(a_), y - 260 * math.sin(a_)), (x + 260 * math.cos(a_), y + 260 * math.sin(a_))], s), fill=c, width=max(1, int(30 * s))), ORG, 26, 0.6)
    fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(5, 2), "25 METRES", 540, 400, 200, AMBER), lambda: tg(img, t, wt(5, 0), "ABOUT 25-30 YARDS, PER EARLY ACCOUNTS", 560, WHITE)]

def s_talk(t, arr, img, t0):
    lt = t - t0; storm(arr, t, fl=False); head(arr, t, 500 + 20 * lt, 920, 1.05, 0.0, 1.0, 1.0)
    glow(arr, lambda d, s, c: d.ellipse(PP((360, 560, 460, 660), s), fill=c), (255, 60, 30), 50, 0.7)
    if t > wt(6, 6):
        for j in range(3):
            r_ = 60 + ((lt * 160 + j * 60) % 180)
            paint(arr, lambda d, s, c, r_=r_: d.arc(PP((800 - r_, 880 - r_, 800 + r_, 880 + r_), s), -40, 40, fill=c, width=max(1, int(8 * s))), AMBER, max(0, 1 - r_ / 240))
    fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(6, 0), "ALIVE", 540, 330, 220, AMBER, t1=wt(6, 6) - 0.05), lambda: big(img, t, wt(6, 6), "TALKING", 540, 330, 220, WHITE)]

def s_cart(t, arr, img, t0):
    lt = t - t0; storm(arr, t, (18, 18, 26), (40, 30, 22))
    paint(arr, lambda d, s, c: d.rectangle(PP((0, 1380, W, H), s), fill=c), (16, 14, 14))
    x = -200 + 260 * lt
    def cart(d, s, c):
        d.ellipse(PP((x + 460, 1150, x + 700, 1330), s), fill=c); d.rectangle(PP((x + 640, 1220, x + 700, 1400), s), fill=c); d.rectangle(PP((x + 480, 1270, x + 520, 1400), s), fill=c)
        d.polygon(PP([(x + 690, 1170), (x + 780, 1140), (x + 800, 1240), (x + 700, 1250)], s), fill=c)
        d.rectangle(PP((x + 60, 1180, x + 420, 1300), s), fill=c); d.line(PP([(x + 420, 1260), (x + 480, 1260)], s), fill=c, width=int(10 * s) + 1)
        d.ellipse(PP((x + 120, 1240, x + 260, 1380), s), outline=c, width=int(14 * s) + 1)
        d.ellipse(PP((x + 200, 1000, x + 260, 1060), s), fill=c); d.rectangle(PP((x + 195, 1060, x + 265, 1185), s), fill=c)
    glow(arr, cart, ORG, 30, 0.5); paint(arr, cart, SIL)
    glow(arr, lambda d, s, c: d.ellipse(PP((x + 380, 1120, x + 420, 1170), s), fill=c), (255, 170, 60), 40, 1.6)
    fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(7, 6), "SITTING UP", 540, 400, 190, WHITE), lambda: tg(img, t, wt(7, 8), "BY OX CART, TO THE TOWN OF CAVENDISH", 600, AMBER)]

def s_friends(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((10, 8, 8), (30, 18, 10))
    glow(arr, lambda d, s, c: d.ellipse(PP((440, 980, 640, 1180), s), fill=c), (255, 150, 50), 90, 1.2)
    paint(arr, lambda d, s, c: (d.rectangle(PP((525, 1040, 555, 1120), s), fill=c)), (230, 215, 190))
    def ppl(d, s, c):
        for x0, sgn in ((240, 1), (840, -1)):
            d.ellipse(PP((x0 - 70, 720, x0 + 70, 880), s), fill=c); d.polygon(PP([(x0 - 140, 1500), (x0 - 110, 900), (x0 + 110, 900), (x0 + 140, 1500)], s), fill=c)
    paint(arr, ppl, SIL)
    if t > ps(9) - 0.05: arr[:] *= np.array([1.25, 0.7, 0.6], np.float32)
    fin_(arr, t)
    return [lambda: hud(img, t), lambda: tg(img, t, ps(9), "— HIS FRIENDS —", 1420, AMBER), lambda: big(img, t, ps(9), "NO LONGER", 540, 330, 200, WHITE), lambda: big(img, t, wt(9, 2), "GAGE", 540, 560, 220, RED)]

def s_question(t, arr, img, t0):
    lt = t - t0; storm(arr, t, fl=False); head(arr, t, 540, 900, 1.15, 1.0)
    arr[:, :W // 2] *= np.array([1.35, 0.8, 0.55], np.float32); arr[:, W // 2:] *= np.array([0.6, 0.85, 1.4], np.float32)
    fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(10, 0), "CHANGED", 540, 300, 190, AMBER), lambda: big(img, t, wt(10, 3), "OR LEGEND?", 540, 500, 170, CYAN),
            lambda: big(img, t, wt(10, 5), "COMMENT ONE WORD", 540, 1740, 110, AMBER)]

def s_chile(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((30, 26, 40), (90, 50, 30))
    glow(arr, lambda d, s, c: d.ellipse(PP((380, 600, 700, 920), s), fill=c), (255, 150, 60), 80, 1.1)
    paint(arr, lambda d, s, c: d.polygon(PP([(0, 1000), (180, 760), (330, 900), (560, 640), (760, 880), (920, 720), (1080, 860), (1080, 1920), (0, 1920)], s), fill=c), (36, 26, 32))
    paint(arr, lambda d, s, c: d.polygon(PP([(0, 1300), (1080, 1180), (1080, 1920), (0, 1920)], s), fill=c), (16, 12, 14))
    x = 1100 - 300 * lt
    def coach(d, s, c):
        d.rectangle(PP((x, 1060, x + 260, 1200), s), fill=c); d.ellipse(PP((x + 10, 1170, x + 90, 1250), s), outline=c, width=int(12 * s) + 1); d.ellipse(PP((x + 170, 1170, x + 250, 1250), s), outline=c, width=int(12 * s) + 1)
        d.rectangle(PP((x - 60, 1080, x, 1100), s), fill=c)
        for k_ in range(2): d.polygon(PP([(x - 300 + k_ * 140, 1080), (x - 170 + k_ * 140, 1090), (x - 180 + k_ * 140, 1180), (x - 290 + k_ * 140, 1180)], s), fill=c)
        d.ellipse(PP((x + 20, 1000, x + 70, 1050), s), fill=c)
    paint(arr, coach, SIL); fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(11, 3), "STAGECOACH DRIVER", 540, 360, 140, WHITE), lambda: big(img, t, wt(11, 5), "CHILE", 540, 560, 220, AMBER),
            lambda: tg(img, t, wt(11, 6), "ABOUT 7 YEARS · DIED 1860", 700, WHITE)]

LOOPCUT = 1.6
def s_loop(t, arr, img, t0):
    u = t - TOTAL
    if t < TOTAL - LOOPCUT:
        arr[:] = grad((10, 10, 14), (24, 18, 14))
        glow(arr, lambda d, s, c: d.rectangle(PP((220, 560, 860, 1500), s), fill=c), (110, 120, 140), 60, 0.5)
        paint(arr, lambda d, s, c: d.rectangle(PP((220, 560, 860, 1500), s), outline=c, width=int(8 * s) + 1), (150, 160, 170), 0.8)
        def sk(d, s, c):
            d.ellipse(PP((380, 760, 680, 1080), s), fill=c); d.rectangle(PP((440, 1040, 640, 1140), s), fill=c)
        paint(arr, sk, (200, 190, 170))
        paint(arr, lambda d, s, c: [d.ellipse(PP((x0, 880, x0 + 75, 950), s), fill=c) for x0 in (430, 575)], (30, 26, 24))
        paint(arr, lambda d, s, c: d.polygon(PP([(530, 975), (510, 1030), (550, 1030)], s), fill=c), (30, 26, 24))
        paint(arr, lambda d, s, c: d.ellipse(PP((485, 765, 545, 815), s), fill=c), (60, 50, 44))
        paint(arr, lambda d, s, c: d.line(PP([(260, 1420), (820, 640)], s), fill=c, width=int(18 * s) + 1), IRON)
        paint(arr, lambda d, s, c: d.rectangle(PP((160, 1500, 920, 1560), s), fill=c), (40, 34, 30))
        fin_(arr, t)
        return [lambda: hud(img, t), lambda: big(img, t, wt(12, 0), "STILL KEPT", 540, 330, 190, WHITE), lambda: big(img, t, wt(12, 8), "HARVARD", 540, 540, 190, AMBER)]
    out = s_hook(t, arr, img, u)
    a = 1 - ease((t - (TOTAL - 0.35)) / 0.3)
    def endtxt():
        if t < TOTAL - 2.1: return
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); k = eout((t - TOTAL + 2.1) / 0.3)
        def c(y, s, f, col):
            b = d.textbbox((0, 0), s, font=f); d.text(((W - (b[2] - b[0])) // 2, y), s, font=f, fill=col + (int(255 * k),), stroke_width=6, stroke_fill=(0, 0, 0, int(220 * k)))
        d.rounded_rectangle((40, 1560, 1040, 1830), radius=30, fill=(0, 0, 0, int(190 * k)))
        d.rectangle((530, 1600, 550, 1640), fill=(230, 215, 190, int(255 * k))); d.ellipse((533, 1576, 547, 1600), fill=(255, 190, 90, int(255 * k)))
        c(1650, "FOLLOW", font(FONT_BIG, 90), AMBER)
        c(1760, "NEW DECLASSIFIED CASE EVERY DAY", font(FONT_SMB, 42), WHITE)
        lay.putalpha(lay.split()[3].point(lambda v: int(v * a))); img.alpha_composite(lay)
    return out + [endtxt]

def ZOOM(t, a, b, lt, si):
    if si == 0: return 1.045 + 0.04 * ease(t / 5)
    if si == len(SC) - 1: return 1.005 + 0.04 * ease((t - TOTAL + 5) / 5)
    punch = 0.12 if int(lt / 1.5) % 2 else 0.0
    return 1.005 + punch + 0.04 * ease(lt / max(1, b - a))

_B = [0.0, ps(1) - 0.15, ps(2) - 0.1, ps(3) - 0.1, ps(4) - 0.05, ps(5) - 0.1, ps(6) - 0.15, ps(7) - 0.1, ps(8) - 0.1, ps(10) - 0.1, ps(11) - 0.15, ps(12) - 0.1, TOTAL]
_F = [lambda t, a, i: s_hook(t, a, i, t), s_date, s_blast, s_enter, s_exit, s_land, s_talk, s_cart, s_friends, s_question, s_chile, s_loop]
SC = [(_B[j], _B[j + 1], (_F[0] if j == 0 else (lambda f, t0: (lambda t, a, i: f(t, a, i, t0)))(_F[j], _B[j]))) for j in range(len(_F))]
IMPACTS = [wt(0, 6), wt(2, 4), wt(4, 1), wt(5, 1), wt(9, 2), wt(10, 0), wt(12, 8)]
