# ---------------- Ep 035 scenes: Juliane Koepcke, LANSA 508 (1971) - "Amazon storm" style: teal-green jungle, storm clouds, white lightning, survival day counter ----------------
WJ = json.load(open("words.json"))
def wt(i, k): return WJ[str(i)][k][0]
HL = set("falls 3 kilometres sky strapped seat alive peru christmas eve 1971 juliane koepcke 17 mother lightning plane breaks apart amazon broken collarbone deep cut alone parents jungle scientists follows water day 9 worms wound luck skill comment one word hut gasoline next forest workers find 91 died only lived began moment".split())
REDW = {"lightning", "breaks", "alone", "worms", "died", "skill"}
TEAL0 = (6, 20, 22); TEAL1 = (14, 40, 34); LEAF = (10, 34, 24); LEAF2 = (20, 60, 40); SIL = (4, 8, 8); RIV = (120, 170, 160)
def PP(pts, s):
    if isinstance(pts[0], (int, float, np.floating)): return [v * s for v in pts]
    return [(x * s, y * s) for x, y in pts]
def paint(arr, fn, col, a=1.0):
    m = sharp_img(lambda d, s: fn(d, s, (255, 255, 255)))[..., :1] / 255 * a
    arr[:] = arr * (1 - m) + m * np.array(col, np.float32)
_r = np.random.default_rng(35)
CL = [(_r.uniform(-200, W + 200), _r.uniform(0, H), _r.uniform(120, 320)) for _ in range(26)]
def clouds(arr, t, vy=0.0, col=(60, 70, 80), a=0.7):
    def f(d, s, c):
        for x, y, r in CL:
            yy_ = (y - vy * t) % (H + 600) - 300; d.ellipse(PP((x - r * 1.6, yy_ - r * 0.6, x + r * 1.6, yy_ + r * 0.6), s), fill=c)
    arr[:] = screen(arr, glow_img(lambda d, s: f(d, s, col), 50) * a)
def storm(arr, t, k=1.0):
    arr[:] = grad((10 * k, 14 * k, 22 * k), (30 * k, 36 * k, 44 * k), 1.0)
def jungle(arr, t, lt=0.0, floor=True):
    arr[:] = grad(TEAL0, TEAL1, 0.8)
    arr[:] = screen(arr, glow_img(lambda d, s: [d.polygon(PP([(x, -10), (x + 60, -10), (x + 260, 1920), (x + 140, 1920)], s), fill=(40, 70, 50)) for x in (160, 520, 820)], 60) * 0.8)
    def trunks(d, s, c):
        for j, x in enumerate((60, 300, 760, 990)): d.rectangle(PP((x - 40 - j * 5, 0, x + 40 + j * 5, 1920), s), fill=c)
    paint(arr, trunks, (8, 18, 14))
    def leaves(d, s, c):
        for j in range(40):
            x = (j * 173) % 1180 - 50; y = 60 + (j * 97) % 420 + 10 * math.sin(lt * 1.5 + j); r = 90 + (j * 13) % 70
            d.ellipse(PP((x - r, y - r * 0.5, x + r, y + r * 0.5), s), fill=c)
    paint(arr, leaves, LEAF)
    if floor:
        def ferns(d, s, c):
            for j in range(22):
                x = (j * 131) % 1180 - 40; d.polygon(PP([(x, 1920), (x + 40 - 120, 1560 + (j * 37) % 120), (x + 40, 1680), (x + 160, 1560 + (j * 53) % 120), (x + 80, 1920)], s), fill=c)
        paint(arr, ferns, LEAF2)
def seatrow(d, s, x, y, sc, c, ang=0.0, girl=True):
    ca, sa = math.cos(ang), math.sin(ang)
    def P(px, py): return ((x + (px * ca - py * sa) * sc) * s, (y + (px * sa + py * ca) * sc) * s)
    for j in range(3):
        ox = -260 + j * 180
        d.polygon([P(ox, 0), P(ox + 150, 0), P(ox + 150, -60), P(ox, -60)], fill=c)
        d.polygon([P(ox + 10, -60), P(ox + 150, -60), P(ox + 150, -330), P(ox + 25, -330)], fill=c)
    if girl:
        gx = -10
        d.ellipse([*P(gx + 20, -420), *P(gx + 110, -320)], fill=c)
        d.polygon([P(gx + 25, -320), P(gx + 110, -320), P(gx + 120, -60), P(gx + 20, -60)], fill=c)
        for k in (0, 1): d.polygon([P(gx + 60, -80), P(gx + 200, -60 + 20 * k), P(gx + 200, 0 + 20 * k), P(gx + 60, -20)], fill=c)
        d.polygon([P(gx + 50, -300), P(gx - 60, -480), P(gx - 40, -495), P(gx + 70, -310)], fill=c)  # arm up
        d.polygon([P(gx + 90, -300), P(gx + 200, -470), P(gx + 220, -455), P(gx + 110, -290)], fill=c)
def girl(d, s, x, y, sc, c, walk=0.0):
    def P(px, py): return ((x + px * sc) * s, (y + py * sc) * s)
    d.ellipse([*P(-40, -560), *P(40, -470)], fill=c); d.polygon([P(-50, -470), P(50, -470), P(65, -230), P(-65, -230)], fill=c)
    for k in (-1, 1): d.polygon([P(k * 20 - 14, -240), P(k * 20 + 14, -240), P(k * 20 + 14 + k * 30 * walk, 0), P(k * 20 - 14 + k * 30 * walk, 0)], fill=c)
    d.polygon([P(45, -460), P(70, -450), P(90 - 30 * walk, -260), P(65 - 30 * walk, -255)], fill=c)
def fin(arr, t):
    fr = int(t * 30); r = np.random.default_rng(fr); arr += r.normal(0, 2.5, (1, 1, 1))
def big(img, t, t0, text, x, y, size, col, t1=None, stroke=(0, 0, 0)):
    if t < t0 or (t1 is not None and t > t1): return
    k = eout((t - t0) / 0.15); sc = 1.4 - 0.4 * k
    f = font(FONT_BIG, size); b = f.getbbox(text); lay = Image.new("RGBA", (b[2] + 40, b[3] + 40), (0, 0, 0, 0))
    ImageDraw.Draw(lay).text((20, 10), text, font=f, fill=col + (255,), stroke_width=7, stroke_fill=stroke + (230,))
    lay = lay.resize((int(lay.width * sc), int(lay.height * sc)))
    lay.putalpha(lay.split()[3].point(lambda v: int(v * min(1, k * 1.4))))
    img.alpha_composite(lay, (int(x - lay.width / 2), int(y - lay.height / 2)))
def hud(img, t, day=None):
    d = ImageDraw.Draw(img); f = font(FONT_SMB, 32)
    if int(t * 2) % 2 == 0: d.ellipse((92, 112, 116, 136), fill=RED + (255,))
    d.text((130, 106), "CASE FILE · LANSA FLIGHT 508 · RECREATION", font=f, fill=WHITE + (230,), stroke_width=3, stroke_fill=(0, 0, 0, 200))
    if day is not None:
        d.rounded_rectangle((800, 160, 990, 230), radius=12, fill=(0, 0, 0, 170)); d.text((822, 168), f"DAY {day:02d}", font=font(FONT_BIG, 50), fill=AMBER + (255,))
def tg(img, t, t0, text, y=170, col=AMBER):
    if t < t0: return
    n = int(len(text) * min(1, (t - t0) / 0.45)); ImageDraw.Draw(img).text((96, y), text[:n], font=font(FONT_SMB, 36), fill=col + (255,), stroke_width=3, stroke_fill=(0, 0, 0, 220))
def bolt(arr, x0, k):
    if k <= 0: return
    pts = [(x0, 0)]; r = np.random.default_rng(int(x0))
    for j in range(1, 12): pts.append((pts[-1][0] + r.uniform(-70, 70), j * 95))
    arr[:] = screen(arr, glow_img(lambda d, s: d.line(PP(pts, s), fill=(220, 230, 255), width=int(14 * s) + 1), 30) * k)
    paint(arr, lambda d, s, c: d.line(PP(pts, s), fill=c, width=max(1, int(6 * s))), (255, 255, 255), k)

# ---------------- hook / loop target ----------------
CUT1 = ps(1) - 0.1
def shot_fall(t, arr, u):
    storm(arr, t, 1.3); clouds(arr, t, 900, (90, 100, 110), 0.8)
    ang = 0.25 * math.sin(u * 0.9) - 0.15
    paint(arr, lambda d, s, c: seatrow(d, s, 560, 1150, 1.25, c, ang), SIL)
def s_hook(t, arr, img, u):
    if u < CUT1: shot_fall(t, arr, u)
    else:
        jungle(arr, t, u); paint(arr, lambda d, s, c: seatrow(d, s, 520, 1800, 1.3, c, 0.08), SIL)
    fin(arr, t)
    out = [lambda: hud(img, t)]
    if 0 <= u < CUT1: out.append(lambda: big(img, t, wt(0, 2), "3 KM FALL", 540, 360, 190, WHITE))
    elif u >= CUT1: out.append(lambda: big(img, t, wt(1, 4), "ALIVE", 540, 380, 230, AMBER))
    return out

def s_date(t, arr, img, t0):
    lt = t - t0; storm(arr, t); clouds(arr, t, 60, (70, 80, 90), 0.8)
    bolt(arr, 760, 1 - (t - wt(2, 0)) / 0.4 if t > wt(2, 0) else 0)
    fin(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(2, 0), "PERU", 540, 640, 220, WHITE), lambda: big(img, t, wt(2, 1), "24 DEC 1971", 540, 880, 150, AMBER)]

def s_cabin(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((20, 22, 26), (40, 40, 44))
    def wins(d, s, c):
        for j in range(3): d.rounded_rectangle(PP((120 + j * 300, 600, 300 + j * 300, 880), s), radius=int(70 * s), fill=c)
    paint(arr, wins, (60, 70, 90)); clouds(arr, t, 0, (40, 50, 60), 0.3)
    paint(arr, lambda d, s, c: seatrow(d, s, 560, 1750, 1.4, c, 0.0, False), (14, 14, 16))
    paint(arr, lambda d, s, c: [d.ellipse(PP((x - 60, 1100, x + 60, 1230), s), fill=c) for x in (400, 640)], (14, 14, 16))
    paint(arr, lambda d, s, c: [d.polygon(PP([(x - 80, 1230), (x + 80, 1230), (x + 100, 1500), (x - 100, 1500)], s), fill=c) for x in (400, 640)], (14, 14, 16))
    fin(arr, t)
    return [lambda: hud(img, t), lambda: tg(img, t, t0 + 0.1, "JULIANE KOEPCKE, 17 · HER MOTHER MARIA"), lambda: big(img, t, wt(3, 3), "AGE 17", 540, 420, 170, AMBER)]

def plane(d, s, x, y, sc, c, split=0.0):
    def P(px, py, side): return ((x + (px + side * split * 160) * sc) * s, (y + (py + (split * 120 if side > 0 else -split * 60)) * sc) * s)
    d.polygon([P(-420, -30, -1), P(0, -40, -1), P(0, 40, -1), P(-400, 30, -1)], fill=c); d.polygon([P(-380, -20, -1), P(-450, -130, -1), P(-400, -130, -1), P(-320, -20, -1)], fill=c)
    d.polygon([P(0, -40, 1), P(380, -30, 1), P(440, 0, 1), P(380, 30, 1), P(0, 40, 1)], fill=c)
    d.polygon([P(-60, 0, -1), P(-260, 200, -1), P(-180, 200, -1), P(20, 0, -1)], fill=c); d.polygon([P(-60, 0, -1), P(-260, -200, -1), P(-180, -200, -1), P(20, 0, -1)], fill=c)
def s_strike(t, arr, img, t0):
    lt = t - t0; storm(arr, t, 0.9); clouds(arr, t, 200, (60, 70, 80), 0.7)
    ts = wt(4, 0); sp = ease((t - wt(4, 5)) / 1.2) if t > wt(4, 5) else 0
    bolt(arr, 520, 1 - (t - ts) / 0.5 if t > ts else 0)
    paint(arr, lambda d, s, c: plane(d, s, 540, 1050 + 300 * sp, 1.1, c, sp), SIL)
    if sp > 0: arr[:] = screen(arr, glow_img(lambda d, s: d.ellipse(PP((440, 950 + 300 * sp, 640, 1150 + 300 * sp), s), fill=(255, 140, 60)), 60) * (1 - sp * 0.5))
    fin(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(4, 0), "LIGHTNING", 540, 400, 180, WHITE, t1=wt(4, 5) - 0.1), lambda: big(img, t, wt(4, 5), "BREAKS APART", 540, 400, 150, RED)]

def s_land(t, arr, img, t0):
    lt = t - t0; jungle(arr, t, lt)
    paint(arr, lambda d, s, c: girl(d, s, 540, 1780, 1.6, c, 0.0), SIL)
    fin(arr, t)
    return [lambda: hud(img, t, 1), lambda: big(img, t, wt(5, 4), "THE AMAZON", 540, 380, 170, AMBER, t1=wt(5, 5) - 0.1),
            lambda: big(img, t, wt(5, 5), "BROKEN COLLARBONE", 540, 380, 110, WHITE, t1=wt(5, 7) - 0.1), lambda: big(img, t, wt(5, 7), "DEEP CUT", 540, 380, 170, WHITE, t1=wt(5, 13) - 0.1),
            lambda: big(img, t, wt(5, 13), "ALONE", 540, 380, 230, RED)]

RIVER = [(540 + 300 * math.sin(j * 0.55) + 80 * math.sin(j * 1.7), 1950 - j * 90) for j in range(25)]
def s_water(t, arr, img, t0):
    lt = t - t0
    if t < wt(6, 10) - 0.1:
        jungle(arr, t, lt); paint(arr, lambda d, s, c: girl(d, s, 700, 1760, 1.4, c, math.sin(lt * 4)), SIL)
    else:
        arr[:] = grad((8, 26, 18), (14, 44, 28))
        def canopy(d, s, c):
            for j in range(70): x = (j * 157) % 1150; y = (j * 263) % 1950; r = 60 + (j * 7) % 60; d.ellipse(PP((x - r, y - r, x + r, y + r), s), fill=c)
        paint(arr, canopy, (16, 54, 32))
        paint(arr, lambda d, s, c: d.line(PP(RIVER, s), fill=c, width=int(60 * s) + 1), RIV)
        k = ease((t - wt(6, 11)) / 2.5) if t > wt(6, 11) else 0; px, py = RIVER[int(k * 20) + 1]
        arr[:] = screen(arr, glow_img(lambda d, s: d.ellipse(PP((px - 40, py - 40, px + 40, py + 40), s), fill=(255, 200, 80)), 30))
    fin(arr, t)
    return [lambda: hud(img, t, 4), lambda: tg(img, t, t0 + 0.1, "PARENTS: RAINFOREST ZOOLOGISTS"),
            lambda: big(img, t, wt(6, 11), "FOLLOW THE WATER", 540, 400, 130, AMBER)]

def s_day9(t, arr, img, t0):
    lt = t - t0; jungle(arr, t, lt); arr *= 0.55
    paint(arr, lambda d, s, c: girl(d, s, 540, 1800, 1.5, c, 0.3 * math.sin(lt * 2)), SIL)
    fin(arr, t)
    return [lambda: hud(img, t, 9), lambda: big(img, t, wt(7, 0), "DAY 9", 540, 640, 260, AMBER), lambda: big(img, t, wt(7, 2), "WORMS IN THE WOUND", 540, 880, 110, RED)]

def s_question(t, arr, img, t0):
    lt = t - t0; jungle(arr, t, lt)
    paint(arr, lambda d, s, c: d.polygon(PP([(0, 1500), (W, 1420), (W, 1700), (0, 1760)], s), fill=c), (60, 100, 96))
    paint(arr, lambda d, s, c: girl(d, s, 540, 1560, 1.2, c, 0.0), SIL)
    fin(arr, t)
    return [lambda: hud(img, t, 9), lambda: big(img, t, wt(8, 0), "LUCK", 270, 420, 190, WHITE), lambda: big(img, t, wt(8, 2), "SKILL?", 790, 420, 190, AMBER),
            lambda: big(img, t, wt(8, 3), "COMMENT ONE WORD", 540, 1760, 100, AMBER)]

def s_hut(t, arr, img, t0):
    lt = t - t0; jungle(arr, t, lt)
    def hut(d, s, c):
        d.polygon(PP([(160, 1150), (540, 900), (920, 1150)], s), fill=c)
        for x in (220, 860): d.rectangle(PP((x - 18, 1140, x + 18, 1700), s), fill=c)
    paint(arr, hut, (30, 24, 14))
    gk = ease((t - wt(9, 5)) / 0.4) if t > wt(9, 5) else 0
    paint(arr, lambda d, s, c: d.rounded_rectangle(PP((620, 1460, 760, 1660), s), radius=int(14 * s) + 1, fill=c), (150, 30, 24), 1.0)
    paint(arr, lambda d, s, c: girl(d, s, 440, 1700, 1.15, c, 0.0), SIL)
    fin(arr, t)
    return [lambda: hud(img, t, 9), lambda: big(img, t, wt(9, 3), "A HUT", 540, 420, 190, WHITE, t1=wt(9, 6) - 0.1), lambda: big(img, t, wt(9, 6), "GASOLINE", 540, 420, 190, AMBER)]

def s_found(t, arr, img, t0):
    lt = t - t0; jungle(arr, t, lt, False)
    paint(arr, lambda d, s, c: d.rectangle(PP((0, 1400, W, H), s), fill=c), (40, 70, 66))
    cx = 1100 - 500 * ease(lt / 2.4)
    paint(arr, lambda d, s, c: d.chord(PP((cx - 300, 1320, cx + 300, 1480), s), 0, 180, fill=c), SIL)
    for j, ox in enumerate((-180, 0, 180)): paint(arr, lambda d, s, c, ox=ox: girl(d, s, cx + ox, 1400, 0.6, c), SIL)
    fin(arr, t)
    return [lambda: hud(img, t, 10), lambda: big(img, t, wt(10, 3), "FOUND", 540, 420, 230, AMBER)]

def s_toll(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((6, 10, 12), (12, 18, 20))
    fade = ease((t - wt(11, 2)) / 1.0) if t > wt(11, 2) else 0
    def seats(d, s, c, skip):
        for j in range(92):
            if (j == 45) == skip: continue
            x = 130 + (j % 8) * 118; y = 520 + (j // 8) * 100; d.rounded_rectangle(PP((x - 40, y - 34, x + 40, y + 34), s), radius=int(12 * s) + 1, fill=c)
    paint(arr, lambda d, s, c: seats(d, s, c, True), (90, 100, 100), 1 - 0.75 * fade)
    paint(arr, lambda d, s, c: seats(d, s, c, False), AMBER)
    fin(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(11, 0), "91 DIED", 540, 320, 180, RED), lambda: big(img, t, wt(11, 6), "1 LIVED", 540, 1750, 180, AMBER)]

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
    punch = 0.12 if int(lt / 1.5) % 2 else 0.0
    return 1.005 + punch + 0.04 * ease(lt / max(1, b - a))

LOOP0 = ps(12) - 0.1
_B = [0.0, ps(2) - 0.15, ps(3) - 0.1, ps(4) - 0.1, ps(5) - 0.1, ps(6) - 0.15, ps(7) - 0.1, ps(8) - 0.1, ps(9) - 0.1, ps(10) - 0.15, ps(11) - 0.1, LOOP0, TOTAL]
_F = [lambda t, a, i: s_hook(t, a, i, t), s_date, s_cabin, s_strike, s_land, s_water, s_day9, s_question, s_hut, s_found, s_toll, s_loop]
SC = [(_B[j], _B[j + 1], (_F[0] if j == 0 else (lambda f, t0: (lambda t, a, i: f(t, a, i, t0)))(_F[j], _B[j]))) for j in range(len(_F))]
IMPACTS = [wt(1, 4), wt(4, 0), wt(4, 5), wt(5, 13), wt(8, 2), wt(11, 2)]
