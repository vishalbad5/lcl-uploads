# ---------------- Ep 034 scenes: Kuchisake-onna, Japan 1979 - "Showa night" style: sodium streetlights, blue-black night, CRT scanlines, red coat ----------------
WJ = json.load(open("words.json"))
def wt(i, k): return WJ[str(i)][k][0]
HL = set("woman surgical mask home question pretty japan 1979 children gifu real yes pulls down mouth slit ear 100 metres 6 seconds months country parents patrol kids groups rumor comment one word hard candy run summer panic legend never died tonight somewhere".split())
REDW = {"mask", "slit", "pretty", "died", "real", "down"}
SKY0 = (6, 9, 22); SKY1 = (22, 16, 26); SOD = (255, 170, 70); BLK = (8, 7, 10); MASKC = (232, 234, 228); COAT = (150, 18, 22)
SCAN = (0.9 + 0.1 * (np.arange(H) % 4 < 2))[:, None, None].astype(np.float32)
def PP(pts, s):
    if isinstance(pts[0], (int, float, np.floating)): return [v * s for v in pts]
    return [(x * s, y * s) for x, y in pts]
def paint(arr, fn, col, a=1.0):
    m = sharp_img(lambda d, s: fn(d, s, (255, 255, 255)))[..., :1] / 255 * a
    arr[:] = arr * (1 - m) + m * np.array(col, np.float32)
def night(arr, t, k=1.0):
    arr[:] = grad([c * k for c in SKY0], [c * k for c in SKY1], 1.2)
def lamp(arr, x, y, k=1.0, flick=0.0):
    f = 1 - flick
    arr[:] = screen(arr, glow_img(lambda d, s: d.polygon(PP([(x - 30, y), (x + 30, y), (x + 330, 1920), (x - 330, 1920)], s), fill=(150, 95, 40)), 60) * k * f)
    arr[:] = screen(arr, glow_img(lambda d, s: d.ellipse(PP((x - 70, y - 50, x + 70, y + 50), s), fill=SOD), 40) * k * f)
    paint(arr, lambda d, s, c: d.rectangle(PP((x - 10, y - 20, x + 10, 1920), s), fill=c), (30, 26, 30))
    paint(arr, lambda d, s, c: d.rectangle(PP((x - 50, y - 30, x + 50, y - 10), s), fill=c), (30, 26, 30))
    paint(arr, lambda d, s, c: d.ellipse(PP((x - 34, y - 14, x + 34, y + 18), s), fill=c), (255, 225, 170), f)
def street(arr, y=1500):
    paint(arr, lambda d, s, c: d.rectangle(PP((0, y, W, H), s), fill=c), (18, 15, 18))
    paint(arr, lambda d, s, c: [d.line(PP([(540, y), (540 + (j - 3) * 400, H)], s), fill=c, width=3) for j in range(7)], (34, 30, 34))
    def houses(d, s, c):
        x = -40
        while x < W:
            w_ = 180 + (x * 31) % 90; h_ = 260 + (x * 17) % 140
            d.polygon(PP([(x, y), (x, y - h_), (x + w_ / 2, y - h_ - 90), (x + w_, y - h_), (x + w_, y)], s), fill=c); x += w_ + 16
    paint(arr, houses, (12, 12, 20))
def woman(d, s, x, y, sc, c):
    def P(px, py): return ((x + px * sc) * s, (y + py * sc) * s)
    d.polygon([P(-170, 0), P(-120, -620), P(-90, -820), P(90, -820), P(120, -620), P(170, 0)], fill=c)   # long coat
    d.polygon([P(-95, -830), P(-120, -980), P(-80, -1060), P(80, -1060), P(120, -980), P(95, -830), P(110, -600), P(-110, -600)], fill=c)  # long hair
    d.ellipse([*P(-62, -1060), *P(62, -900)], fill=c)
def wmask(d, s, x, y, sc, c):
    def P(px, py): return ((x + px * sc) * s, (y + py * sc) * s)
    d.rounded_rectangle([*P(-44, -975), *P(44, -915)], radius=max(1, int(14 * sc * s)), fill=c)
def child(d, s, x, y, sc, c):
    def P(px, py): return ((x + px * sc) * s, (y + py * sc) * s)
    d.ellipse([*P(-60, -520), *P(60, -400)], fill=c); d.polygon([P(-70, -400), P(70, -400), P(85, -160), P(-85, -160)], fill=c)
    for lx in (-35, 35): d.rectangle([*P(lx - 18, -170), *P(lx + 18, 0)], fill=c)
def bag(d, s, x, y, sc, c):
    def P(px, py): return ((x + px * sc) * s, (y + py * sc) * s)
    d.rounded_rectangle([*P(-80, -410), *P(80, -210)], radius=max(1, int(18 * sc * s)), fill=c)
def kid(arr, x, y, sc, lit=(40, 34, 40)):
    paint(arr, lambda d, s, c: child(d, s, x, y, sc, c), BLK); paint(arr, lambda d, s, c: bag(d, s, x, y, sc, c), (120, 20, 24))
def lady(arr, x, y, sc, coat=False):
    paint(arr, lambda d, s, c: woman(d, s, x, y, sc, c), COAT if coat else BLK)
    if coat: paint(arr, lambda d, s, c: d.polygon([((x - 95 * sc) * s, (y - 830 * sc) * s), ((x - 120 * sc) * s, (y - 980 * sc) * s), ((x - 80 * sc) * s, (y - 1060 * sc) * s), ((x + 80 * sc) * s, (y - 1060 * sc) * s), ((x + 120 * sc) * s, (y - 980 * sc) * s), ((x + 95 * sc) * s, (y - 830 * sc) * s), ((x + 110 * sc) * s, (y - 600 * sc) * s), ((x - 110 * sc) * s, (y - 600 * sc) * s)], fill=c), BLK)
    paint(arr, lambda d, s, c: d.ellipse([(x - 40 * sc) * s, (y - 1040 * sc) * s, (x + 40 * sc) * s, (y - 905 * sc) * s], fill=c), (170, 150, 140))
    paint(arr, lambda d, s, c: d.rectangle([(x - 44 * sc) * s, (y - 1062 * sc) * s, (x + 44 * sc) * s, (y - 1010 * sc) * s], fill=c), BLK)
    paint(arr, lambda d, s, c: [d.ellipse([(x + ex * sc - 7 * sc) * s, (y - 1000 * sc) * s, (x + ex * sc + 7 * sc) * s, (y - 988 * sc) * s], fill=c) for ex in (-17, 17)], (20, 10, 12))
    paint(arr, lambda d, s, c: wmask(d, s, x, y, sc, c), MASKC)
def face(arr, t, drop=0.0, eyes=1.0):
    arr[:] = grad((10, 10, 20), (30, 12, 18), 1.0)
    arr[:] = screen(arr, glow_img(lambda d, s: d.ellipse(PP((140, 300, 940, 1500), s), fill=(90, 60, 40)), 120))
    paint(arr, lambda d, s, c: d.polygon(PP([(160, 1920), (150, 700), (300, 330), (540, 260), (780, 330), (930, 700), (920, 1920)], s), fill=c), BLK)  # hair
    paint(arr, lambda d, s, c: d.ellipse(PP((330, 470, 750, 1110), s), fill=c), (205, 190, 180))  # face
    paint(arr, lambda d, s, c: d.rectangle(PP((330, 470, 750, 560), s), fill=c), BLK)  # fringe
    for ex in (440, 640):
        paint(arr, lambda d, s, c, ex=ex: d.ellipse(PP((ex - 50, 640, ex + 50, 690), s), fill=c), (20, 14, 16))
        paint(arr, lambda d, s, c, ex=ex: d.ellipse(PP((ex - 12, 652, ex + 12, 678), s), fill=c), (200, 40, 40), eyes)
    my = 760 + drop * 420
    if drop > 0.35:  # implied only: thin red lines beyond the mask edge, mask covers the rest
        paint(arr, lambda d, s, c: [d.line(PP([(395, 900), (335, 840)], s), fill=c, width=6), d.line(PP([(685, 900), (745, 840)], s), fill=c, width=6)], (190, 20, 24), min(1, (drop - 0.35) * 3))
    paint(arr, lambda d, s, c: d.rounded_rectangle(PP((350, my, 730, my + 300), s), radius=int(60 * s), fill=c), MASKC)
    paint(arr, lambda d, s, c: [d.line(PP([(360, my + 60), (300, 640)], s), fill=c, width=8), d.line(PP([(720, my + 60), (780, 640)], s), fill=c, width=8)], (200, 200, 195))
    paint(arr, lambda d, s, c: [d.line(PP([(370, my + 100 + j * 60), (710, my + 100 + j * 60)], s), fill=c, width=4) for j in range(3)], (190, 192, 186))
def fin(arr, t):
    arr *= SCAN
    fr = int(t * 30); r = np.random.default_rng(fr); arr += r.normal(0, 2.5, (1, 1, 1))

def big(img, t, t0, text, x, y, size, col, t1=None, stroke=(0, 0, 0)):
    if t < t0 or (t1 is not None and t > t1): return
    k = eout((t - t0) / 0.15); sc = 1.4 - 0.4 * k
    f = font(FONT_BIG, size); b = f.getbbox(text); lay = Image.new("RGBA", (b[2] + 40, b[3] + 40), (0, 0, 0, 0))
    ImageDraw.Draw(lay).text((20, 10), text, font=f, fill=col + (255,), stroke_width=7, stroke_fill=stroke + (230,))
    lay = lay.resize((int(lay.width * sc), int(lay.height * sc)))
    lay.putalpha(lay.split()[3].point(lambda v: int(v * min(1, k * 1.4))))
    img.alpha_composite(lay, (int(x - lay.width / 2), int(y - lay.height / 2)))
def hud(img, t, text="CASE FILE · JAPAN 1979 · RECREATION"):
    d = ImageDraw.Draw(img); f = font(FONT_SMB, 32)
    if int(t * 2) % 2 == 0: d.ellipse((92, 112, 116, 136), fill=RED + (255,))
    d.text((130, 106), text, font=f, fill=WHITE + (230,), stroke_width=3, stroke_fill=(0, 0, 0, 200))
def tg(img, t, t0, text, y=170, col=AMBER):
    if t < t0: return
    n = int(len(text) * min(1, (t - t0) / 0.45)); ImageDraw.Draw(img).text((96, y), text[:n], font=font(FONT_SMB, 36), fill=col + (255,), stroke_width=3, stroke_fill=(0, 0, 0, 220))

# ---------------- hook (also the loop target) ----------------
CUT1 = wt(1, 3) - 0.1
def shot_street(t, arr, u):
    night(arr, t); street(arr); lamp(arr, 760, 520, 1.0, 0.25 * (math.sin(u * 23) > 0.85))
    lady(arr, 560, 1520, 0.95 + 0.01 * u, True); kid(arr, 250, 1990, 1.7)
def s_hook(t, arr, img, u):
    if u < CUT1: shot_street(t, arr, u)
    else: face(arr, t, 0.0, 1.0)
    fin(arr, t)
    out = [lambda: hud(img, t)]
    if u >= CUT1: out.append(lambda: big(img, t, wt(1, 4), "AM I PRETTY?", 540, 300, 170, WHITE, stroke=(120, 0, 0)))
    return out

def s_date(t, arr, img, t0):
    lt = t - t0; night(arr, t, 0.7)
    def grid(d, s, c):
        for j in range(12): d.line(PP([(0, 600 + j * 90), (W, 600 + j * 90)], s), fill=c, width=2)
    paint(arr, grid, (25, 30, 50))
    fin(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(2, 0), "JAPAN", 540, 640, 230, WHITE), lambda: big(img, t, wt(2, 1), "1979", 540, 900, 200, SOD)]

def s_kids(t, arr, img, t0):
    lt = t - t0; night(arr, t); street(arr, 1450); lamp(arr, 840, 560, 0.9)
    for j, x in enumerate((220, 470, 720)): kid(arr, x - 30 * lt, 1700 + (j % 2) * 30, 1.0 + 0.1 * j)
    fin(arr, t)
    return [lambda: hud(img, t), lambda: tg(img, t, t0 + 0.1, "GIFU PREFECTURE"), lambda: big(img, t, wt(3, 6), "SHE IS REAL", 540, 430, 150, AMBER)]

def s_yes(t, arr, img, t0):
    lt = t - t0; dr = ease((t - wt(4, 4)) / 1.2) if t > wt(4, 4) else 0
    face(arr, t, dr * 0.3, 1.0); fin(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(4, 1), "SAY YES...", 540, 300, 150, WHITE)]

def s_mouth(t, arr, img, t0):
    lt = t - t0; face(arr, t, 0.3 + 0.15 * ease(lt / 1.5), 1.0)
    if lt > 1.6: arr *= 0.25  # look away before the reveal
    fin(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(5, 5), "EAR TO EAR", 540, 300, 170, RED), lambda: tg(img, t, t0 + 1.6, "THE LEGEND'S CLAIM", 1500, WHITE)]

def s_run(t, arr, img, t0):
    lt = t - t0; night(arr, t); street(arr)
    def lines(d, s, c):
        for j in range(26): y = 300 + (j * 53) % 1200; x = (j * 197 + lt * 2600) % (W + 600) - 300; d.line(PP([(x, y), (x - 380, y)], s), fill=c, width=4)
    paint(arr, lines, (120, 110, 130), 0.6)
    lady(arr, 820 - 420 * ease(lt / 3), 1560, 0.8, True)
    fin(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(6, 5), "100 M", 540, 380, 200, AMBER), lambda: big(img, t, wt(6, 8), "IN 6 SECONDS", 540, 600, 130, WHITE)]

PTS = [(540 + 380 * math.cos(a) * r, 1000 + 640 * math.sin(a) * r) for a, r in zip(np.linspace(0, 40, 90), np.random.default_rng(3).uniform(0.05, 1, 90))]
def s_spread(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((4, 6, 14), (10, 8, 16))
    n = int(4 + 86 * ease(lt / 2.6))
    def net(d, s, c):
        for j in range(1, n): d.line(PP([PTS[j], PTS[j // 2]], s), fill=c, width=3)
    paint(arr, net, (110, 30, 34))
    arr[:] = screen(arr, glow_img(lambda d, s: [d.ellipse(PP((x - 14, y - 14, x + 14, y + 14), s), fill=(255, 60, 50)) for x, y in PTS[:n]], 16))
    fin(arr, t)
    return [lambda: hud(img, t), lambda: tg(img, t, t0 + 0.1, "PHONE CALLS · CRAM SCHOOLS · TV"), lambda: big(img, t, wt(7, 7), "WHOLE COUNTRY", 540, 380, 150, WHITE)]

def s_patrol(t, arr, img, t0):
    lt = t - t0; night(arr, t); street(arr, 1450)
    for x in (160, 920):
        arr[:] = screen(arr, glow_img(lambda d, s, x=x: d.polygon(PP([(x, 1050), (x + (540 - x) * 0.6 - 160 + 60 * math.sin(lt * 2 + x), 1900), (x + (540 - x) * 0.6 + 160 + 60 * math.sin(lt * 2 + x), 1900)], s), fill=(200, 190, 140)), 40))
        paint(arr, lambda d, s, c, x=x: woman(d, s, x, 1850, 0.85, c), BLK)
    for j in range(4): kid(arr, 360 + j * 120, 1800 - 15 * math.sin(lt * 6 + j), 0.7)
    fin(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(8, 1), "PATROLS", 540, 380, 170, AMBER, t1=wt(8, 4) - 0.1), lambda: big(img, t, wt(8, 4), "SENT HOME IN GROUPS", 540, 380, 110, WHITE)]

def s_question(t, arr, img, t0):
    lt = t - t0; night(arr, t); street(arr)
    lamp(arr, 760, 480, 1.0); lady(arr, 540, 1520, 0.95, True)
    fin(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(9, 0), "RUMOR", 270, 420, 170, WHITE), lambda: big(img, t, wt(9, 2), "REAL?", 810, 420, 170, RED),
            lambda: big(img, t, wt(9, 3), "COMMENT ONE WORD", 540, 1700, 100, AMBER)]

def s_candy(t, arr, img, t0):
    lt = t - t0; night(arr, t, 0.8); street(arr, 1600)
    def candies(d, s, c):
        for j in range(9):
            x = 160 + j * 95; y = 500 + ((lt * 700 + j * 170) % 1150); d.ellipse(PP((x - 34, y - 34, x + 34, y + 34), s), fill=c)
    arr[:] = screen(arr, glow_img(lambda d, s: candies(d, s, (255, 170, 60)), 12) * 0.7); paint(arr, candies, (230, 150, 40))
    kid(arr, 540, 1900, 1.4)
    fin(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(10, 2), "HARD CANDY", 540, 380, 170, AMBER)]

def s_summer(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((90, 120, 150), (200, 180, 150)); street(arr)
    arr *= 0.75; fin(arr, t)
    return [lambda: hud(img, t, "CASE FILE · SUMMER 1979"), lambda: big(img, t, wt(11, 3), "PANIC FADES", 540, 420, 160, WHITE)]

def s_never(t, arr, img, t0):
    lt = t - t0; night(arr, t, 0.6); street(arr); lamp(arr, 760, 520, 0.6 + 0.4 * (math.sin(lt * 31) > 0))
    fin(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(12, 3), "NEVER DIED", 540, 420, 190, RED)]

def s_loop(t, arr, img, t0):
    u = t - TOTAL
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
    punch = 0.12 if int(lt / 1.5) % 2 else 0.0   # hard punch-in cut every 1.5 s
    return 1.005 + punch + 0.04 * ease(lt / max(1, b - a))

LOOP0 = ps(13) - 0.1
_B = [0.0, ps(2) - 0.15, ps(3) - 0.1, ps(4) - 0.1, ps(5) - 0.1, ps(6) - 0.15, ps(7) - 0.1, ps(8) - 0.1, ps(9) - 0.1, ps(10) - 0.15, ps(11) - 0.1, ps(12) - 0.1, LOOP0, TOTAL]
_F = [lambda t, a, i: s_hook(t, a, i, t), s_date, s_kids, s_yes, s_mouth, s_run, s_spread, s_patrol, s_question, s_candy, s_summer, s_never, s_loop]
SC = [(_B[j], _B[j + 1], (_F[0] if j == 0 else (lambda f, t0: (lambda t, a, i: f(t, a, i, t0)))(_F[j], _B[j]))) for j in range(len(_F))]
IMPACTS = [wt(1, 4), wt(4, 4), wt(5, 5), wt(9, 2), wt(12, 4)]
