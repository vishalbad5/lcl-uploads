# ---------------- Ep 040 scenes: Lake Natron - blood-red alkaline lake, calcified birds posed on branches, candle-orange rim light ----------------
WJ = json.load(open("words.json"))
def wt(i, k): return WJ[str(i)][k][0]
HL = set("bird stone lake natron tanzania water blood red caustic ammonia sun 60 degrees celsius photographer shore dead birds bats stiff white salt branches alive egyptians mummies curse chemistry comment one word twist millions flamingos born deadly predators never leave keeps".split())
REDW = {"dead", "blood", "red", "caustic", "deadly", "curse", "never"}
ORG = (255, 140, 40); STONE = (206, 199, 186); PINK = (238, 118, 132)
def PP(pts, s):
    if isinstance(pts[0], (int, float, np.floating)): return [v * s for v in pts]
    return [(x * s, y * s) for x, y in pts]
def BB(a, b): return (min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1]))
def paint(arr, fn, col, a=1.0):
    m = sharp_img(lambda d, s: fn(d, s, (255, 255, 255)))[..., :1] / 255 * a
    arr[:] = arr * (1 - m) + m * np.array(col, np.float32)
def glow(arr, fn, col, blur=40, k=1.0):
    g = glow_img(lambda d, s: fn(d, s, (255, 255, 255)), blur)[..., :1] / 255
    arr[:] = screen(arr, g * np.array(col, np.float32) * k)
def fin_(arr, t):
    r = np.random.default_rng(int(t * 30)); arr += r.normal(0, 2.0, (1, 1, 1))
def vgrad(arr, y0, y1, top, bot):
    k = np.linspace(0, 1, y1 - y0)[:, None, None]
    arr[y0:y1] = np.array(top, np.float32) * (1 - k) + np.array(bot, np.float32) * k
_r = np.random.default_rng(40)
SALT = [(_r.uniform(-200, 1280), _r.uniform(0, 1), _r.uniform(60, 260), _r.uniform(10, 40)) for _ in range(26)]
def scene_bg(arr, t, hz=900, volc=True, sky=(26, 16, 20), haze=(110, 52, 38), lake=((150, 34, 28), (70, 12, 14)), salt=0.7, pan=0.0):
    vgrad(arr, 0, hz, sky, haze); vgrad(arr, hz, H, *lake)
    glow(arr, lambda d, s, c: d.ellipse(PP((300, hz - 260, 780, hz + 60), s), fill=c), ORG, 120, 0.55)
    if volc:
        paint(arr, lambda d, s, c: d.polygon(PP([(-60 + pan, hz), (380 + pan, hz - 430), (470 + pan, hz - 445), (930 + pan, hz)], s), fill=c), (34, 22, 24))
    def sl(d, s, c):
        for x, f, w_, h_ in SALT:
            y = hz + 30 + f ** 1.7 * (H - hz); sc_ = 0.4 + f * 1.4; xx = (x + pan * (0.5 + f)) % 1500 - 200
            d.ellipse(PP((xx, y, xx + w_ * sc_, y + h_ * sc_), s), fill=c)
    if salt: paint(arr, sl, (228, 196, 186), salt)
    def shim(d, s, c):
        for j in range(9):
            y = hz + 20 + j * 34 * (1 + j * 0.3); x = (t * 40 + j * 170) % 900 - 100
            d.line(PP([(x, y), (x + 260, y)], s), fill=c, width=max(1, int(3 * s)))
    glow(arr, shim, (255, 150, 90), 6, 0.5)
    snow(arr, t, speed=0.15, drift=(0.15, -0.1), bright=0.25, color=(240, 180, 140))
def bird(arr, x, y, sc, col=STONE, rim=0.8, flip=1, bow=1.0, cracks=True):
    def P(px, py): return (x + px * sc * flip, y + py * sc)
    neck = [(80, -20), (112, -90), (98, -160), (64, -205 + 30 * (1 - bow)), (70, -250 + 60 * (1 - bow))]
    hx, hy = 80, -255 + 60 * (1 - bow)
    def shape(d, s, c):
        d.ellipse(PP(BB(P(-115, -62), P(115, 62)), s), fill=c)
        d.polygon(PP([P(-100, -15), P(-180, 15), P(-100, 35)], s), fill=c)
        d.line(PP([P(*q) for q in neck], s), fill=c, width=max(1, int(30 * sc * s)), joint="curve")
        d.ellipse(PP(BB(P(hx - 32, hy - 22), P(hx + 32, hy + 22)), s), fill=c)
        d.polygon(PP([P(hx + 22, hy - 12), P(hx + 70, hy), P(hx + 60, hy + 42), P(hx + 40, hy + 30)], s), fill=c)
        d.line(PP([P(10, 50), P(16, 235)], s), fill=c, width=max(1, int(11 * sc * s))); d.line(PP([P(-20, 50), P(-34, 235)], s), fill=c, width=max(1, int(11 * sc * s)))
    if rim: glow(arr, shape, ORG, 30, rim)
    paint(arr, shape, col)
    if cracks:
        paint(arr, lambda d, s, c: [d.line(PP([P(*q) for q in L], s), fill=c, width=max(1, int(3 * sc * s))) for L in
              [[(-60, -30), (-20, 0), (-35, 40)], [(20, -45), (50, -10), (40, 30)], [(100, -120), (88, -150)], [(-130, 10), (-100, 20)]]], (120, 110, 100), 0.8)
        paint(arr, lambda d, s, c: d.ellipse(PP(BB(P(hx - 4, hy - 8), P(hx + 8, hy + 4)), s), fill=c), (40, 34, 30))
    else:
        paint(arr, lambda d, s, c: d.polygon(PP([P(hx + 55, hy + 5), P(hx + 70, hy), P(hx + 60, hy + 42), P(hx + 50, hy + 32)], s), fill=c), (20, 16, 16))
def branch(arr, x, y, sc, L=420, rim=0.4):
    def fn(d, s, c):
        d.line(PP([(x - L * sc, y + 30 * sc), (x, y), (x + L * sc, y - 25 * sc)], s), fill=c, width=max(1, int(26 * sc * s)), joint="curve")
        for dx, dy in ((-0.6, -1), (0.5, -1.1), (0.8, 0.9)): d.line(PP([(x + dx * L * sc * 0.7, y), (x + dx * L * sc * 0.9, y + dy * 120 * sc)], s), fill=c, width=max(1, int(10 * sc * s)))
    if rim: glow(arr, fn, ORG, 30, rim)
    paint(arr, fn, (20, 13, 12))
def bat(arr, x, y, sc, rim=0.6):
    def fn(d, s, c):
        d.ellipse(PP((x - 26 * sc, y - 60 * sc, x + 26 * sc, y + 60 * sc), s), fill=c)
        for sg in (-1, 1):
            d.polygon(PP([(x, y - 40 * sc), (x + sg * 250 * sc, y - 90 * sc), (x + sg * 210 * sc, y - 10 * sc), (x + sg * 160 * sc, y + 10 * sc), (x + sg * 110 * sc, y + 5 * sc), (x + sg * 60 * sc, y + 30 * sc), (x, y + 20 * sc)], s), fill=c)
        d.polygon(PP([(x - 22 * sc, y - 55 * sc), (x - 14 * sc, y - 95 * sc), (x - 4 * sc, y - 60 * sc)], s), fill=c); d.polygon(PP([(x + 22 * sc, y - 55 * sc), (x + 14 * sc, y - 95 * sc), (x + 4 * sc, y - 60 * sc)], s), fill=c)
    if rim: glow(arr, fn, ORG, 25, rim)
    paint(arr, fn, (196, 188, 176))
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
    d.text((130, 106), "CASE FILE · LAKE NATRON · RECREATION", font=f, fill=WHITE + (230,), stroke_width=3, stroke_fill=(0, 0, 0, 200))
def tg(img, t, t0, text, y=170, col=AMBER):
    if t < t0: return
    n = int(len(text) * min(1, (t - t0) / 0.45)); ImageDraw.Draw(img).text((96, y), text[:n], font=font(FONT_SMB, 36), fill=col + (255,), stroke_width=3, stroke_fill=(0, 0, 0, 220))

# ---------------- hook / loop target: close-up of the calcified flamingo ----------------
def hook_bg(arr, t, u):
    scene_bg(arr, t, 1250, volc=False, salt=0.5); branch(arr, 520, 1560, 1.6, 520)
    bird(arr, 560, 1180, 2.25 + 0.03 * max(u, 0), rim=1.0, bow=0.85)
def s_hook(t, arr, img, u):
    hook_bg(arr, t, u); fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, -1, "TURNED", 540, 300, 210, WHITE), lambda: big(img, t, -1, "TO STONE?", 540, 510, 200, RED)]

def s_place(t, arr, img, t0):
    lt = t - t0; scene_bg(arr, t, 1000, pan=-40 * lt)
    paint(arr, lambda d, s, c: [d.line(PP([(150 + j * 60 + 30 * lt, 760 + 12 * math.sin(j)), (180 + j * 60 + 30 * lt, 750)], s), fill=c, width=int(5 * s) + 1) for j in range(8)], (30, 20, 22), 0.6)
    fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(1, 0), "LAKE NATRON", 540, 330, 190, WHITE), lambda: tg(img, t, wt(1, 2), "NORTHERN TANZANIA · EAST AFRICA", 470, AMBER)]

def s_red(t, arr, img, t0):
    lt = t - t0; scene_bg(arr, t, 520, volc=False, lake=((175, 36, 30), (90, 14, 16)), salt=0.4, pan=-60 * lt)
    def rip(d, s, c):
        for j in range(5):
            r_ = ((lt * 120 + j * 90) % 450); d.ellipse(PP((540 - r_ * 1.6, 1250 - r_ * 0.4, 540 + r_ * 1.6, 1250 + r_ * 0.4), s), outline=c, width=int(4 * s) + 1)
    glow(arr, rip, (255, 120, 90), 8, 0.6)
    fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(2, 3), "BLOOD RED", 540, 330, 220, RED)]

def gauge(arr, val, lo, hi, k):
    cx, cy, R = 540, 1640, 300
    paint(arr, lambda d, s, c: d.ellipse(PP((cx - R, cy - R, cx + R, cy + R), s), fill=c), (14, 10, 12), 0.85)
    glow(arr, lambda d, s, c: d.arc(PP((cx - R, cy - R, cx + R, cy + R), s), 180, 360, fill=c, width=int(18 * s) + 1), ORG, 20, 1.0)
    v = lo + (val - lo) * eout(k); ang = math.pi * (1 - (v - lo) / (hi - lo))
    paint(arr, lambda d, s, c: d.line(PP([(cx, cy), (cx + R * 0.85 * math.cos(ang), cy - R * 0.85 * math.sin(ang))], s), fill=c, width=int(14 * s) + 1), (255, 70, 50))
    return v
def s_caustic(t, arr, img, t0):
    lt = t - t0; scene_bg(arr, t, 700, salt=0.5, pan=-30 * lt); v = gauge(arr, 10.5, 7, 12, lt / 1.2); fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(3, 2), "CAUSTIC", 540, 330, 210, RED), lambda: big(img, t, -1, f"pH {v:.1f}", 540, 1560, 110, WHITE),
            lambda: tg(img, t, wt(3, 3), "pH 10.5+ · STRONGLY ALKALINE", 480, AMBER)]

def s_heat(t, arr, img, t0):
    lt = t - t0; scene_bg(arr, t, 760, haze=(170, 70, 40), pan=-30 * lt)
    arr[:] = arr * (1 + 0.04 * np.sin(np.arange(H)[:, None, None] / 9 + lt * 12))
    k = ease((t - ps(4)) / 2.2); top = 1500 - 700 * k
    paint(arr, lambda d, s, c: d.rounded_rectangle(PP((500, 780, 580, 1520), s), radius=int(40 * s), fill=c), (30, 22, 22), 0.9)
    glow(arr, lambda d, s, c: (d.rectangle(PP((520, top, 560, 1500), s), fill=c), d.ellipse(PP((480, 1460, 600, 1580), s), fill=c)), (255, 60, 40), 16, 1.4)
    fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(4, 7), "60°C", 540, 360, 260, AMBER), lambda: tg(img, t, wt(4, 8), "≈ 140°F IN THE SHALLOWS", 520, WHITE)]

def s_shore(t, arr, img, t0):
    lt = t - t0; scene_bg(arr, t, 820, lake=((210, 175, 160), (150, 120, 110)), salt=0, pan=-80 * lt)
    paint(arr, lambda d, s, c: d.polygon(PP([(0, 1000), (1080, 930), (1080, 1080), (0, 1150)], s), fill=c), (150, 34, 28))
    def steps(d, s, c):
        for j in range(8):
            x = 1180 - j * 150 - 90 * lt; y = 1650 - j * 70 + (j % 2) * 40
            d.ellipse(PP((x, y, x + 60, y + 26), s), fill=c)
    paint(arr, steps, (110, 90, 84), 0.9)
    bird(arr, 300 - 60 * lt, 1420, 0.6, rim=0.5, bow=0.2); bat(arr, 820 - 60 * lt, 1300, 0.45)
    fin_(arr, t)
    return [lambda: hud(img, t), lambda: tg(img, t, wt(5, 1), "PHOTOGRAPHER NICK BRANDT", 300, AMBER), lambda: big(img, t, wt(5, 8), "THE DEAD", 540, 480, 200, RED)]

def s_dead(t, arr, img, t0):
    lt = t - t0; vgrad(arr, 0, H, (200, 170, 160), (120, 92, 86))
    paint(arr, lambda d, s, c: [d.ellipse(PP((x, y, x + 300, y + 60), s), fill=c) for x, y in ((80, 600), (500, 900), (120, 1500), (620, 1700))], (236, 220, 210), 0.8)
    if t < wt(6, 1) - 0.05: bird(arr, 520, 1500, 1.5 + 0.05 * lt, rim=0.6, bow=0.0)
    else: bat(arr, 540, 1560, 1.5 + 0.05 * lt, rim=0.7)
    arr *= 0.78; fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(6, 0), "BIRDS", 540, 330, 210, WHITE, t1=wt(6, 1) - 0.05), lambda: big(img, t, wt(6, 1), "BATS", 540, 330, 210, WHITE, t1=wt(6, 2) - 0.05),
            lambda: big(img, t, wt(6, 2), "STIFF AS STONE", 540, 330, 170, RED)]

def s_branch(t, arr, img, t0):
    lt = t - t0; scene_bg(arr, t, 1100, pan=-50 * lt)
    branch(arr, 540, 1460, 1.0, 560)
    bird(arr, 330, 1230, 0.9, rim=0.7, bow=0.9); bird(arr, 760, 1210, 0.85, rim=0.7, bow=0.6, flip=-1)
    bat(arr, 560, 1560, 0.5, rim=0.4)
    fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(7, 8), "STILL ALIVE?", 540, 340, 200, WHITE), lambda: tg(img, t, wt(7, 1), "POSED BY THE PHOTOGRAPHER", 500, AMBER)]

def s_natron(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((20, 14, 10), (52, 34, 18))
    def sar(d, s, c):
        d.ellipse(PP((390, 560, 690, 860), s), fill=c); d.polygon(PP([(380, 720), (700, 720), (660, 1600), (420, 1600)], s), fill=c)
    glow(arr, sar, ORG, 50, 1.0); paint(arr, sar, (176, 128, 52))
    paint(arr, lambda d, s, c: d.ellipse(PP((450, 620, 630, 830), s), fill=c), (120, 84, 34))
    paint(arr, lambda d, s, c: [d.line(PP([(420 + j * 6, 900 + j * 80), (660 - j * 6, 900 + j * 80)], s), fill=c, width=int(6 * s) + 1) for j in range(9)], (90, 62, 24))
    snow(arr, t, speed=0.1, bright=0.3, color=(255, 200, 140)); fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(8, 3), "NATRON", 540, 330, 230, AMBER), lambda: tg(img, t, wt(8, 6), "USED IN ANCIENT EGYPTIAN MUMMIFICATION", 1700, WHITE)]

def s_question(t, arr, img, t0):
    lt = t - t0; hook_bg(arr, t, lt)
    arr[:, :W // 2] *= np.array([1.35, 0.8, 0.55], np.float32); arr[:, W // 2:] *= np.array([0.6, 0.85, 1.4], np.float32)
    fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(9, 0), "CURSE", 540, 300, 210, AMBER), lambda: big(img, t, wt(9, 1), "OR CHEMISTRY?", 540, 500, 170, CYAN),
            lambda: big(img, t, wt(9, 3), "COMMENT ONE WORD", 540, 1750, 110, AMBER)]

FLOCK = [(_r.uniform(-100, 1180), _r.uniform(0, 1)) for _ in range(46)]
def flock(arr, t, lt, hz):
    for x, f in sorted(FLOCK, key=lambda q: q[1]):
        y = hz + 60 + f ** 1.5 * 700; sc = 0.12 + 0.35 * f; xx = x + 20 * math.sin(lt + x)
        bird(arr, xx, y, sc, col=PINK, rim=0.0, bow=0.0, cracks=False, flip=1 if int(x) % 2 else -1)
def s_twist(t, arr, img, t0):
    lt = t - t0; scene_bg(arr, t, 1000, sky=(40, 24, 30), haze=(190, 90, 70), pan=-20 * lt)
    bird(arr, 560, 1560, 1.3 + 0.1 * lt, col=PINK, rim=0.9, bow=0.0, cracks=False); arr *= 1 + 0.6 * max(0, 1 - lt / 0.25); fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(10, 2), "THE TWIST", 540, 360, 230, AMBER)]
def s_flock(t, arr, img, t0):
    lt = t - t0; scene_bg(arr, t, 900, sky=(40, 24, 30), haze=(190, 90, 70), salt=0.5, pan=-40 * lt); flock(arr, t, lt, 900); fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(11, 0), "MILLIONS", 540, 330, 230, PINK), lambda: tg(img, t, wt(11, 3), "~75% OF ALL LESSER FLAMINGOS HATCH HERE", 480, WHITE)]
def s_safe(t, arr, img, t0):
    lt = t - t0; scene_bg(arr, t, 820, salt=0.3, pan=-30 * lt)
    paint(arr, lambda d, s, c: d.ellipse(PP((420, 1040, 1180, 1260), s), fill=c), (196, 170, 156))
    paint(arr, lambda d, s, c: [d.ellipse(PP((x, 1100 + (x % 3) * 20, x + 70, 1140 + (x % 3) * 20), s), fill=c) for x in range(520, 1080, 110)], (120, 90, 80))
    for x in range(560, 1080, 130): bird(arr, x, 1060, 0.28, col=PINK, rim=0, bow=0, cracks=False)
    def hy(d, s, c):
        x, y = 150, 1620
        d.ellipse(PP((x - 120, y - 60, x + 120, y + 40), s), fill=c); d.ellipse(PP((x + 90, y - 100, x + 190, y - 20), s), fill=c)
        for dx in (-90, -40, 50, 100): d.line(PP([(x + dx, y), (x + dx, y + 130)], s), fill=c, width=int(16 * s) + 1)
    glow(arr, hy, ORG, 20, 0.5); paint(arr, hy, (16, 10, 10))
    fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(12, 4), "NO PREDATORS", 540, 340, 190, WHITE), lambda: tg(img, t, wt(12, 5), "PREDATORS AVOID THE CAUSTIC WATER", 480, AMBER)]

LOOPCUT = 1.6
def s_loop(t, arr, img, t0):
    u = t - TOTAL
    if t < TOTAL - LOOPCUT:
        lt = t - t0; scene_bg(arr, t, 1250, volc=False, salt=0.5); branch(arr, 520, 1560, 1.6, 520)
        bird(arr, 560, 1180, 1.6 + 0.4 * ease(lt / 3), rim=0.6 + 0.4 * min(1, lt / 2), bow=0.85)
        fin_(arr, t)
        return [lambda: hud(img, t), lambda: big(img, t, wt(13, 2), "NEVER LEAVE", 540, 330, 200, RED)]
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

_B = [0.0] + [ps(i) - 0.12 for i in range(1, 14)] + [TOTAL]
_F = [lambda t, a, i: s_hook(t, a, i, t), s_place, s_red, s_caustic, s_heat, s_shore, s_dead, s_branch, s_natron, s_question, s_twist, s_flock, s_safe, s_loop]
SC = [(_B[j], _B[j + 1], (_F[0] if j == 0 else (lambda f, t0: (lambda t, a, i: f(t, a, i, t0)))(_F[j], _B[j]))) for j in range(len(_F))]
IMPACTS = [wt(0, 8), wt(4, 7), wt(6, 4), wt(8, 3), wt(9, 2), ps(11)]
