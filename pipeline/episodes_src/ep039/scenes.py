# ---------------- Ep 039 scenes: Island of the Dolls (Xochimilco) - dark cinematic fog over canals, candle-orange rim light, hanging dolls in silhouette trees ----------------
WJ = json.load(open("words.json"))
def wt(i, k): return WJ[str(i)][k][0]
HL = set("hundreds rotting dolls hang trees island mexico city dark canals xochimilco hermit don julián alone story girl drowned canal next day doll floated hung tree her another decades claimed hear night grief ghost comment one word 2001 nephew face down same spot proved real".split())
REDW = {"rotting", "drowned", "ghost", "face", "down", "night"}
SIL = (8, 7, 9); ORG = (255, 140, 40); SKIN = (205, 190, 168); DRESS = (120, 70, 80)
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
def fog(arr, t, top=(12, 16, 22), bot=(30, 26, 24), y0=1250, n=3):
    arr[:] = grad(top, bot)
    for j in range(n):
        x = ((t * (25 + j * 12) + j * 400) % 1600) - 260
        glow(arr, lambda d, s, c, x=x, j=j: d.ellipse(PP((x, y0 + j * 160, x + 760, y0 + 260 + j * 160), s), fill=c), (70, 72, 78), 90, 0.5)
    snow(arr, t, speed=0.25, drift=(0.1, 0.3), bright=0.3, color=(170, 170, 180))
# trees: fixed branch sets; returns hanging points
def tree_pts(x0, base, h, seed):
    r = np.random.default_rng(seed); br = []; hang = []
    for j in range(6):
        y = base - h * (0.35 + 0.1 * j); sgn = 1 if j % 2 else -1; L = r.uniform(140, 300)
        ex, ey = x0 + sgn * L, y - r.uniform(40, 120); br.append(((x0, y), (ex, ey)))
        for q in (0.45, 0.8): hang.append((x0 + sgn * L * q, y - (y - ey) * q))
    return br, hang
def trees(arr, specs, col=SIL, rim=0.6):
    def fn(d, s, c):
        for x0, base, h, seed in specs:
            br, _ = tree_pts(x0, base, h, seed)
            d.polygon(PP([(x0 - 34, base), (x0 - 14, base - h), (x0 + 14, base - h), (x0 + 34, base)], s), fill=c)
            for a, b in br: d.line(PP([a, b], s), fill=c, width=max(1, int(16 * s)))
    if rim: glow(arr, fn, ORG, 40, rim)
    paint(arr, fn, col)
def dolls(arr, t, pts, sc=1.0, L=110, rim=0.8, eyes=0.0):
    D = []
    for j, (x, y) in enumerate(pts):
        a = 0.12 * math.sin(t * 1.3 + j * 1.7); hx, hy = x + L * math.sin(a), y + L * math.cos(a)
        D.append((x, y, hx, hy, sc * (0.8 + 0.4 * ((j * 37) % 10) / 10)))
    def string(d, s, c):
        for x, y, hx, hy, k in D: d.line(PP([(x, y), (hx, hy - 30 * k)], s), fill=c, width=max(1, int(2 * s)))
    def body(d, s, c):
        for x, y, hx, hy, k in D: d.polygon(PP([(hx - 22 * k, hy + 24 * k), (hx + 22 * k, hy + 24 * k), (hx + 40 * k, hy + 100 * k), (hx - 40 * k, hy + 100 * k)], s), fill=c)
    def headf(d, s, c):
        for x, y, hx, hy, k in D: d.ellipse(PP((hx - 30 * k, hy - 32 * k, hx + 30 * k, hy + 28 * k), s), fill=c)
    def eyef(d, s, c):
        for x, y, hx, hy, k in D:
            d.ellipse(PP((hx - 18 * k, hy - 10 * k, hx - 6 * k, hy + 2 * k), s), fill=c); d.ellipse(PP((hx + 6 * k, hy - 10 * k, hx + 18 * k, hy + 2 * k), s), fill=c)
    paint(arr, string, (150, 140, 120), 0.8)
    if rim: glow(arr, headf, ORG, 24, rim)
    paint(arr, body, DRESS, 0.85); paint(arr, headf, SKIN, 0.95); paint(arr, eyef, (12, 8, 8))
    if eyes: glow(arr, eyef, (255, 90, 30), 10, eyes)
def face(arr, t, x=540, y=1050, sc=3.2, eyes=0.6):
    def P(px, py): return (x + px * sc, y + py * sc)
    def hd(d, s, c): d.ellipse(PP((*P(-120, -140), *P(120, 120)), s), fill=c)
    glow(arr, hd, ORG, 60, 0.9); paint(arr, hd, SKIN)
    paint(arr, lambda d, s, c: [d.line(PP([P(-110 + j * 14, -120), P(-130 + j * 10, -10 + (j % 3) * 40)], s), fill=c, width=max(1, int(5 * sc * s))) for j in range(8)], (40, 30, 26))
    paint(arr, lambda d, s, c: (d.line(PP([P(40, -130), P(20, -70), P(55, -40), P(30, 10)], s), fill=c, width=max(1, int(3 * sc * s))), d.line(PP([P(-60, 40), P(-30, 70), P(-50, 100)], s), fill=c, width=max(1, int(3 * sc * s)))), (90, 70, 60))
    def ey(d, s, c): d.ellipse(PP((*P(-70, -40), *P(-20, 5)), s), fill=c); d.ellipse(PP((*P(20, -40), *P(70, 5)), s), fill=c)
    paint(arr, ey, (6, 4, 4)); glow(arr, lambda d, s, c: (d.ellipse(PP((*P(-52, -26), *P(-38, -12)), s), fill=c), d.ellipse(PP((*P(38, -26), *P(52, -12)), s), fill=c)), (255, 120, 40), 12, eyes)
    paint(arr, lambda d, s, c: d.line(PP([P(-28, 66), P(28, 62)], s), fill=c, width=max(1, int(5 * sc * s))), (40, 14, 14))
    paint(arr, lambda d, s, c: [d.ellipse(PP((*P(ox - 16, oy - 12), *P(ox + 16, oy + 12)), s), fill=c) for ox, oy in ((-80, 50), (60, -90), (85, 60), (-20, -110))], (120, 100, 80), 0.6)
    paint(arr, lambda d, s, c: d.chord(PP((*P(-125, -150), *P(125, 60)), s), 190, 350, fill=c), (30, 22, 18))
    paint(arr, lambda d, s, c: d.line(PP([P(0, -400), P(0, -140)], s), fill=c, width=max(1, int(3 * sc * s))), (150, 140, 120), 0.8)
def water(arr, t, y0=1200, col=(10, 14, 18)):
    paint(arr, lambda d, s, c: d.rectangle(PP((0, y0, W, H), s), fill=c), col)
    for j in range(10):
        y = y0 + 30 + j * 70; x = (t * 40 * (1 + j % 3) + j * 170) % 1300 - 200
        paint(arr, lambda d, s, c, x=x, y=y: d.line(PP([(x, y), (x + 160 + 20 * j, y)], s), fill=c, width=max(1, int(4 * s))), (120, 90, 60), 0.35)
def ripples(arr, t, cx, cy, k=1.0):
    for j in range(3):
        r_ = 40 + ((t * 120 + j * 70) % 210)
        paint(arr, lambda d, s, c, r_=r_: d.ellipse(PP((cx - r_, cy - r_ * 0.3, cx + r_, cy + r_ * 0.3), s), outline=c, width=max(1, int(4 * s))), (200, 160, 110), k * max(0, 1 - r_ / 260))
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
    d.text((130, 106), "CASE FILE · XOCHIMILCO · RECREATION", font=f, fill=WHITE + (230,), stroke_width=3, stroke_fill=(0, 0, 0, 200))
def tg(img, t, t0, text, y=170, col=AMBER):
    if t < t0: return
    n = int(len(text) * min(1, (t - t0) / 0.45)); ImageDraw.Draw(img).text((96, y), text[:n], font=font(FONT_SMB, 36), fill=col + (255,), stroke_width=3, stroke_fill=(0, 0, 0, 220))
TREES = [(130, 1500, 900, 1), (540, 1560, 1000, 2), (950, 1500, 880, 3)]
ALLH = sum([tree_pts(*s)[1] for s in TREES], [])

# ---------------- hook / loop target ----------------
CUT1 = wt(0, 7) - 0.1
def s_hook(t, arr, img, u):
    if u < CUT1:
        fog(arr, t, (14, 14, 20), (34, 24, 20)); trees(arr, [(160, 1900, 1500, 7), (930, 1900, 1400, 8)], rim=0.4)
        face(arr, t, 540, 1080, 3.1 + 0.05 * max(u, 0))
    else:
        fog(arr, t); trees(arr, TREES); dolls(arr, t, ALLH, 1.0)
    fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, -1, "ISLAND OF", 540, 280, 180, WHITE), lambda: big(img, t, -1, "THE DOLLS", 540, 480, 200, RED)]

def s_place(t, arr, img, t0):
    lt = t - t0; fog(arr, t, (16, 20, 30), (40, 30, 24), 1000)
    paint(arr, lambda d, s, c: d.polygon(PP([(0, 1100), (300, 1040), (700, 1080), (1080, 1030), (1080, 1180), (0, 1180)], s), fill=c), (14, 16, 14))
    water(arr, t, 1180)
    x = -120 + 200 * lt
    def boat(d, s, c):
        d.polygon(PP([(x, 1250), (x + 520, 1250), (x + 470, 1310), (x + 50, 1310)], s), fill=c)
        d.rectangle(PP((x + 60, 1110, x + 460, 1135), s), fill=c)
        for q in (70, 450): d.rectangle(PP((x + q, 1130, x + q + 14, 1252), s), fill=c)
        d.ellipse(PP((x + 480, 1060, x + 520, 1100), s), fill=c); d.line(PP([(x + 500, 1100), (x + 500, 1250)], s), fill=c, width=int(18 * s) + 1); d.line(PP([(x + 520, 1120), (x + 620, 1330)], s), fill=c, width=int(6 * s) + 1)
    glow(arr, boat, ORG, 30, 0.6); paint(arr, boat, SIL)
    fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(1, 0), "MEXICO CITY", 540, 360, 170, WHITE, t1=wt(1, 4) - 0.05), lambda: big(img, t, wt(1, 4), "XOCHIMILCO", 540, 380, 170, AMBER),
            lambda: tg(img, t, wt(1, 4), "CANALS SOUTH OF THE CITY", 560, WHITE)]

def s_hermit(t, arr, img, t0):
    lt = t - t0; fog(arr, t, (12, 14, 20), (32, 26, 22))
    trees(arr, [(150, 1400, 900, 4), (950, 1400, 850, 5)], rim=0.3)
    paint(arr, lambda d, s, c: d.rectangle(PP((0, 1400, W, H), s), fill=c), (14, 12, 12))
    def hut(d, s, c): d.polygon(PP([(560, 1400), (560, 1150), (700, 1040), (860, 1150), (860, 1400)], s), fill=c)
    glow(arr, hut, ORG, 30, 0.5); paint(arr, hut, SIL)
    paint(arr, lambda d, s, c: d.rectangle(PP((660, 1250, 720, 1310), s), fill=c), (255, 170, 70))
    x = 360 + 20 * lt
    def man(d, s, c):
        d.ellipse(PP((x - 40, 1080, x + 40, 1165), s), fill=c); d.polygon(PP([(x - 80, 1060), (x + 80, 1060), (x + 40, 1090), (x - 40, 1090)], s), fill=c)
        d.polygon(PP([(x - 60, 1165), (x + 60, 1165), (x + 80, 1400), (x - 80, 1400)], s), fill=c)
    glow(arr, man, ORG, 30, 0.8); paint(arr, man, SIL)
    glow(arr, lambda d, s, c: d.ellipse(PP((x + 80, 1240, x + 130, 1290), s), fill=c), (255, 180, 70), 50, 1.4 + 0.2 * math.sin(lt * 9))
    fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(2, 3), "DON JULIÁN", 540, 380, 180, AMBER), lambda: big(img, t, wt(2, 7), "ALONE", 540, 580, 200, WHITE),
            lambda: tg(img, t, wt(2, 3), "JULIÁN SANTANA BARRERA", 700, WHITE)]

def s_girl(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((8, 10, 16), (16, 20, 26)); water(arr, t, 700, (8, 12, 16))
    ripples(arr, t, 540, 1150, 1.0)
    paint(arr, lambda d, s, c: [d.ellipse(PP((540 + 40 * math.cos(a) - 26, 1150 + 14 * math.sin(a) - 12, 540 + 40 * math.cos(a) + 26, 1150 + 14 * math.sin(a) + 12), s), fill=c) for a in np.linspace(0, 6.28, 6)], (230, 225, 215), 0.9)
    glow(arr, lambda d, s, c: d.ellipse(PP((515, 1135, 565, 1165), s), fill=c), (255, 190, 80), 20, 1.2)
    fin_(arr, t)
    return [lambda: hud(img, t), lambda: tg(img, t, wt(3, 0), "THE LEGEND (NEVER CONFIRMED)", 300, AMBER), lambda: big(img, t, wt(3, 6), "A LITTLE GIRL", 540, 480, 160, WHITE, t1=wt(3, 8) - 0.05),
            lambda: big(img, t, wt(3, 8), "DROWNED", 540, 480, 220, RED)]

def s_float(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((10, 12, 18), (18, 22, 28)); water(arr, t, 800, (8, 12, 16))
    x = 860 - 220 * lt; y = 1200 + 10 * math.sin(lt * 2)
    ripples(arr, t, x, y + 40, 0.8); dolls(arr, t, [(x, y - 110)], 2.0, 110, rim=0.8, eyes=0.4)
    paint(arr, lambda d, s, c: d.rectangle(PP((0, y + 50, W, H), s), fill=c), (8, 12, 16), 0.75)
    fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(4, 1), "NEXT DAY", 540, 380, 190, WHITE), lambda: big(img, t, wt(4, 4), "A DOLL", 540, 580, 210, AMBER)]

def s_hang(t, arr, img, t0):
    lt = t - t0; fog(arr, t, (14, 14, 20), (32, 24, 20)); trees(arr, [(260, 1900, 1500, 9)], rim=0.6)
    L = 60 + 250 * ease(lt / 0.8)
    dolls(arr, t, [(640, 620)], 2.4, L, rim=1.0)
    fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(5, 1), "HUNG IT", 540, 1500, 200, WHITE, t1=wt(5, 6) - 0.05), lambda: big(img, t, wt(5, 6), "FOR HER", 540, 1500, 220, AMBER)]

def s_more(t, arr, img, t0):
    lt = t - t0; fog(arr, t); sp = [(130 - 40 * lt, 1500, 900, 1), (540, 1560, 1000, 2), (950 + 40 * lt, 1500, 880, 3)]; trees(arr, sp)
    pts = sum([tree_pts(*s)[1] for s in sp], [])
    n = int(1 + len(pts) * min(1, lt / 1.8)); dolls(arr, t, pts[:n], 1.0)
    fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(6, 0), "ANOTHER", 540, 330, 200, WHITE, t1=wt(6, 4) - 0.05), lambda: big(img, t, wt(6, 4), "FOR DECADES", 540, 330, 180, AMBER),
            lambda: tg(img, t, wt(6, 4), "HUNDREDS OF DOLLS, MANY FOUND IN TRASH", 1750, WHITE)]

def s_night(t, arr, img, t0):
    lt = t - t0; fog(arr, t, (6, 8, 16), (14, 16, 26)); trees(arr, TREES, (4, 4, 8), 0.2)
    dolls(arr, t, ALLH[::2], 1.0, rim=0.2, eyes=0.5)
    a = 0.35 + 0.25 * math.sin(lt * 3)
    glow(arr, lambda d, s, c: (d.ellipse(PP((500, 1180, 580, 1260), s), fill=c), d.polygon(PP([(490, 1260), (590, 1260), (620, 1480), (460, 1480)], s), fill=c)), (150, 190, 230), 40, a)
    arr[:] *= np.array([0.8, 0.9, 1.15], np.float32)
    fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(7, 3), "HEAR HER", 540, 360, 200, WHITE), lambda: big(img, t, wt(7, 6), "AT NIGHT", 540, 560, 200, RED),
            lambda: tg(img, t, wt(7, 1), "HIS CLAIM · RECREATION", 1650, CYAN)]

def s_question(t, arr, img, t0):
    lt = t - t0; fog(arr, t, (14, 14, 20), (34, 24, 20)); face(arr, t, 540, 1020, 2.7 + 0.05 * lt, 0.8)
    arr[:, :W // 2] *= np.array([1.35, 0.8, 0.55], np.float32); arr[:, W // 2:] *= np.array([0.6, 0.85, 1.4], np.float32)
    fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(8, 0), "GRIEF", 540, 280, 200, AMBER), lambda: big(img, t, wt(8, 2), "OR GHOST?", 540, 480, 190, CYAN),
            lambda: big(img, t, wt(8, 4), "COMMENT ONE WORD", 540, 1750, 110, AMBER)]

def s_2001(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((10, 12, 18), (20, 22, 28)); water(arr, t, 760, (8, 12, 16))
    hx = 540 + 30 * math.sin(lt)
    def hat(d, s, c): d.ellipse(PP((hx - 190, 1500, hx + 190, 1580), s), fill=c); d.ellipse(PP((hx - 80, 1450, hx + 80, 1535), s), fill=c)
    ripples(arr, t, hx, 1545, 1.0); glow(arr, hat, ORG, 40, 1.1); paint(arr, hat, (170, 135, 80))
    if t > ps(10) - 0.05: arr[:] *= np.array([1.3, 0.75, 0.7], np.float32)
    fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(9, 1), "2001", 540, 380, 240, AMBER, t1=ps(10) - 0.05), lambda: tg(img, t, wt(9, 3), "FOUND BY HIS NEPHEW", 560, WHITE),
            lambda: big(img, t, ps(10), "FACE DOWN", 540, 380, 200, RED)]

def s_same(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((14, 18, 22), (22, 26, 30))
    paint(arr, lambda d, s, c: d.polygon(PP([(0, 900), (380, 860), (700, 980), (1080, 900), (1080, 1300), (700, 1220), (380, 1340), (0, 1280)], s), fill=c), (10, 16, 22))
    paint(arr, lambda d, s, c: [d.rectangle(PP((x, 600, x + 180, 860), s), fill=c) for x in (60, 320, 640, 900)], (24, 30, 22))
    paint(arr, lambda d, s, c: [d.rectangle(PP((x, 1340, x + 200, 1600), s), fill=c) for x in (120, 420, 760)], (24, 30, 22))
    k = ease((t - wt(11, 2)) / 0.4)
    for cx, cy in ((520, 1100),):
        r_ = 60 + 30 * math.sin(lt * 5)
        glow(arr, lambda d, s, c: d.ellipse(PP((cx - r_, cy - r_, cx + r_, cy + r_), s), outline=c, width=int(10 * s) + 1), (255, 60, 40), 20, 1.2 * k)
        paint(arr, lambda d, s, c: (d.line(PP([(cx - 40, cy - 40), (cx + 40, cy + 40)], s), fill=c, width=int(12 * s) + 1), d.line(PP([(cx + 40, cy - 40), (cx - 40, cy + 40)], s), fill=c, width=int(12 * s) + 1)), (255, 80, 50), k)
    fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(11, 1), "SAME SPOT", 540, 360, 210, RED), lambda: tg(img, t, wt(11, 3), "ACCORDING TO LOCAL ACCOUNTS", 1700, WHITE)]

LOOPCUT = 1.6
def s_loop(t, arr, img, t0):
    u = t - TOTAL
    if t < TOTAL - LOOPCUT:
        lt = t - t0; fog(arr, t, (10, 10, 16), (24, 18, 16)); trees(arr, TREES, rim=0.4); dolls(arr, t, ALLH, 1.0, rim=0.5, eyes=0.3 + 0.3 * min(1, lt / 2))
        fin_(arr, t)
        return [lambda: hud(img, t), lambda: big(img, t, wt(12, 2), "NO PROOF", 540, 330, 220, WHITE), lambda: tg(img, t, wt(12, 2), "NO RECORD OF THE GIRL WAS EVER FOUND", 520, AMBER)]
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

_B = [0.0, ps(1) - 0.15, ps(2) - 0.1, ps(3) - 0.1, ps(4) - 0.1, ps(5) - 0.1, ps(6) - 0.15, ps(7) - 0.1, ps(8) - 0.1, ps(9) - 0.15, ps(11) - 0.1, ps(12) - 0.1, TOTAL]
_F = [lambda t, a, i: s_hook(t, a, i, t), s_place, s_hermit, s_girl, s_float, s_hang, s_more, s_night, s_question, s_2001, s_same, s_loop]
SC = [(_B[j], _B[j + 1], (_F[0] if j == 0 else (lambda f, t0: (lambda t, a, i: f(t, a, i, t0)))(_F[j], _B[j]))) for j in range(len(_F))]
IMPACTS = [wt(0, 3), wt(3, 8), wt(5, 6), wt(7, 6), wt(8, 2), ps(10), wt(11, 1)]
