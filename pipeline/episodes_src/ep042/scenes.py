# ---------------- Ep 042 scenes: Hessdalen lights - night valley in Norway, glowing orbs, radar scope, CCTV camera ----------------
WJ = json.load(open("words.json"))
def wt(i, k): return WJ[str(i)][k][0]
HL = set("radar clocked light 30000 kilometres hour hessdalen 12kilometre valley norway 1930s glowing lights white yellow red hour vanish seconds 15 20 sightings week 1984 researchers cameras radar caught lights eyes nothing burning mining dust natural battery rock dust unknown comment one word 1998 camera watched every second winter".split())
REDW = {"nothing", "vanish", "unknown", "red", "30000"}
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
PALE = (255, 246, 214); YEL = (255, 214, 90); ORB_R = (255, 80, 60); GRN = (90, 255, 140)
_r = np.random.default_rng(42)
STARS = [(_r.uniform(0, 1080), _r.uniform(0, 900), _r.uniform(1, 3)) for _ in range(70)]
def ridge(arr, base, amp, f1, ph, col, pan=0.0, rim=0.0, snowcap=0.0):
    pts = [(-100, H)] + [(x, base - amp * (0.6 * math.sin((x + pan) * f1 + ph) + 0.4 * math.sin((x + pan) * f1 * 2.7 + ph * 2))) for x in range(-100, 1201, 30)] + [(1200, H)]
    fn = lambda d, s, c: d.polygon(PP(pts, s), fill=c)
    if rim: glow(arr, lambda d, s, c: d.line(PP(pts[1:-1], s), fill=c, width=max(1, int(6 * s))), ORG, 18, rim)
    paint(arr, fn, col)
    if snowcap: paint(arr, lambda d, s, c: d.line(PP(pts[1:-1], s), fill=c, width=max(1, int(8 * s))), (150, 160, 180), snowcap)
def night_bg(arr, t, hz=1100, pan=0.0, fog=0.5, sky=((6, 9, 18), (24, 30, 46)), houses=True):
    vgrad(arr, 0, H, *sky)
    paint(arr, lambda d, s, c: [d.ellipse(PP((x, y, x + r_, y + r_), s), fill=c) for x, y, r_ in STARS], (200, 210, 230), 0.5)
    def cl(d, s, c):
        for j in range(5):
            x = (j * 330 + t * 25 + pan * 0.2) % 1600 - 400; y = 150 + j * 95
            d.ellipse(PP((x, y, x + 700, y + 160), s), fill=c)
    paint(arr, cl, (30, 36, 52), 0.55)
    ridge(arr, hz - 330, 120, 0.004, 1.0, (18, 22, 34), pan * 0.3, snowcap=0.25)
    ridge(arr, hz - 150, 90, 0.006, 2.3, (12, 15, 24), pan * 0.6, snowcap=0.2)
    ridge(arr, hz, 50, 0.009, 4.1, (8, 10, 16), pan, rim=0.15)
    if houses:
        for x in (180, 640, 900):
            xx = (x + pan) % 1300 - 100; y = hz + 120 + (x % 3) * 40
            paint(arr, lambda d, s, c: d.polygon(PP([(xx, y), (xx + 90, y), (xx + 90, y - 50), (xx + 45, y - 90), (xx, y - 50)], s), fill=c), (6, 7, 12))
            glow(arr, lambda d, s, c: d.rectangle(PP((xx + 30, y - 40, xx + 52, y - 20), s), fill=c), ORG, 8, 1.2)
    if fog: glow(arr, lambda d, s, c: [d.ellipse(PP(((j * 400 + t * 40) % 1700 - 500, hz - 120 + j * 70, (j * 400 + t * 40) % 1700 - 500 + 900, hz + j * 70), s), fill=c) for j in range(3)], (90, 100, 120), 60, fog)
    snow(arr, t, speed=0.12, drift=(0.1, 0.25), bright=0.35, color=(220, 225, 240))
def orb(arr, x, y, r, col=PALE, k=1.0, t=0.0):
    fl = 1 + 0.06 * math.sin(t * 23) + 0.04 * math.sin(t * 7.3)
    if k <= 0.01: return
    glow(arr, lambda d, s, c: d.ellipse(PP((x - r * 4, y - r * 4, x + r * 4, y + r * 4), s), fill=c), col, int(max(30, r * 2)), 0.55 * k * fl)
    glow(arr, lambda d, s, c: d.ellipse(PP((x - r * 1.5, y - r * 1.5, x + r * 1.5, y + r * 1.5), s), fill=c), col, int(max(10, r * 0.6)), 1.0 * k * fl)
    glow(arr, lambda d, s, c: d.ellipse(PP((x - r * 0.6, y - r * 0.6, x + r * 0.6, y + r * 0.6), s), fill=c), (255, 255, 255), 6, 1.6 * k)
def sweep(arr, cx, cy, R, t, col=GRN, a=0.8):
    ang = t * 3.0
    glow(arr, lambda d, s, c: [d.ellipse(PP((cx - R * q, cy - R * q, cx + R * q, cy + R * q), s), outline=c, width=max(1, int(3 * s))) for q in (0.33, 0.66, 1.0)], col, 4, 0.5 * a)
    glow(arr, lambda d, s, c: d.pieslice(PP((cx - R, cy - R, cx + R, cy + R), s), math.degrees(ang) - 35, math.degrees(ang), fill=c), col, 10, 0.35 * a)
    glow(arr, lambda d, s, c: d.line(PP([(cx, cy), (cx + R * math.cos(ang), cy + R * math.sin(ang))], s), fill=c, width=max(1, int(4 * s))), col, 4, a)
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
    d.text((130, 106), "CASE FILE · HESSDALEN · RECREATION", font=f, fill=WHITE + (230,), stroke_width=3, stroke_fill=(0, 0, 0, 200))
def tg(img, t, t0, text, y=170, col=AMBER):
    if t < t0: return
    n = int(len(text) * min(1, (t - t0) / 0.45)); ImageDraw.Draw(img).text((96, y), text[:n], font=font(FONT_SMB, 36), fill=col + (255,), stroke_width=3, stroke_fill=(0, 0, 0, 220))


# ---------------- hook / loop target: close-up of the glowing orb, radar ring ----------------
def hook_bg(arr, t, u):
    night_bg(arr, t, 1500, pan=-10 * max(u, 0), fog=0.4, houses=False)
    orb(arr, 540, 1080, 95 + 3 * max(u, 0), PALE, 1.0, t); sweep(arr, 540, 1080, 420, t, ORG, 0.55)
def s_hook(t, arr, img, u):
    hook_bg(arr, t, u); fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, -1, "RADAR CLOCKED", 540, 300, 170, WHITE), lambda: big(img, t, -1, "30,000 KM/H", 540, 500, 200, RED)]

def s_place(t, arr, img, t0):
    lt = t - t0; night_bg(arr, t, 1250, pan=-60 * lt)
    orb(arr, 760 - 20 * lt, 820, 30, YEL, min(1, lt / 0.8), t); fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(1, 0), "HESSDALEN", 540, 330, 200, WHITE), lambda: tg(img, t, wt(1, 2), "CENTRAL NORWAY · 12 KM VALLEY", 470, AMBER)]

def s_since(t, arr, img, t0):
    lt = t - t0; night_bg(arr, t, 1300, pan=-40 * lt)
    orb(arr, 300 + 60 * lt, 900 - 20 * lt, 45, PALE, 1.0, t); orb(arr, 820, 1000, 22, YEL, min(1, lt / 1.5), t); fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(2, 2), "SINCE THE 1930s", 540, 330, 180, AMBER), lambda: tg(img, t, wt(2, 6), "EYEWITNESS REPORTS · RECREATION", 480, WHITE)]

def s_colors(t, arr, img, t0):
    lt = t - t0; night_bg(arr, t, 1550, pan=-30 * lt, houses=False)
    for j, (col, nm) in enumerate(((PALE, 0), (YEL, 1), (ORB_R, 2))):
        if t >= wt(3, nm) - 0.05: orb(arr, 220 + j * 320, 1000 + 40 * math.sin(lt * 2 + j), 60, col, eout((t - wt(3, nm)) / 0.2), t)
    fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(3, 0), "WHITE", 540, 300, 150, WHITE), lambda: big(img, t, wt(3, 1), "YELLOW", 540, 450, 150, YEL), lambda: big(img, t, wt(3, 2), "RED", 540, 600, 150, RED)]

def s_time(t, arr, img, t0):
    lt = t - t0; gone = t >= wt(4, 8)
    night_bg(arr, t, 1400, pan=-30 * lt, houses=False)
    if not gone: orb(arr, 540, 980, 70, YEL, 1.0, t)
    else:
        k = (t - wt(4, 8)) / 0.25; orb(arr, 540, 980, 70 * (1 + 2 * k), PALE, max(0, 1 - k), t)
    fin_(arr, t)
    secs = int(3600 * ease(lt / max(0.1, wt(4, 6) - t0))) if not gone else 0
    return [lambda: hud(img, t), lambda: big(img, t, wt(4, 1), "OVER AN HOUR", 540, 330, 180, WHITE, t1=wt(4, 8) - 0.05),
            lambda: (None if gone else big(img, t, -1, f"{secs // 3600:01d}:{secs % 3600 // 60:02d}:{secs % 60:02d}", 540, 1560, 130, AMBER)),
            lambda: big(img, t, wt(4, 8), "GONE IN SECONDS", 540, 330, 170, RED)]

def s_week(t, arr, img, t0):
    lt = t - t0; night_bg(arr, t, 1700, pan=-20 * lt, houses=False)
    k = ease((t - wt(5, 4)) / 1.8); n = int(20 * k)
    for j in range(20):
        x = 190 + (j % 5) * 175; y = 760 + (j // 5) * 190
        orb(arr, x, y, 22 if j < n else 8, YEL if j < n else (80, 80, 90), 1.0 if j < n else 0.4, t + j)
    fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(5, 4), "15-20 A WEEK", 540, 330, 190, AMBER), lambda: tg(img, t, wt(5, 1), "PEAK: DEC 1981 - MID 1984", 480, WHITE)]

def s_gear(t, arr, img, t0):
    lt = t - t0; night_bg(arr, t, 1350, pan=-50 * lt, houses=False)
    def tri(d, s, c):
        x, y = 300, 1500
        d.line(PP([(x, y - 180), (x - 90, y + 80)], s), fill=c, width=int(10 * s) + 1); d.line(PP([(x, y - 180), (x + 90, y + 80)], s), fill=c, width=int(10 * s) + 1)
        d.rectangle(PP((x - 80, y - 260, x + 70, y - 170), s), fill=c); d.rectangle(PP((x + 70, y - 240, x + 130, y - 190), s), fill=c)
    glow(arr, tri, ORG, 16, 0.6); paint(arr, tri, (8, 8, 12))
    ang = lt * 2.5
    def dish(d, s, c):
        x, y = 790, 1440
        d.line(PP([(x, y), (x, y - 200)], s), fill=c, width=int(14 * s) + 1); w_ = 160 * abs(math.cos(ang)) + 20
        d.ellipse(PP((x - w_, y - 330, x + w_, y - 190), s), fill=c)
    glow(arr, dish, GRN if t >= wt(6, 7) else ORG, 22, 1.2); paint(arr, dish, (8, 8, 12))
    fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(6, 2), "1984", 540, 330, 230, AMBER, t1=wt(6, 7) - 0.05), lambda: big(img, t, wt(6, 7), "RADAR", 540, 330, 230, GRN),
            lambda: tg(img, t, wt(6, 3), "PROJECT HESSDALEN FIELD WORK", 500, WHITE)]

def s_radar(t, arr, img, t0):
    lt = t - t0; vgrad(arr, 0, H, (2, 10, 6), (4, 22, 12))
    sweep(arr, 540, 1050, 430, t, GRN, 1.0)
    bx, by = 540 + 260 * math.cos(1.0 + lt * 0.6), 1050 + 260 * math.sin(1.0 + lt * 0.6)
    glow(arr, lambda d, s, c: d.ellipse(PP((bx - 16, by - 16, bx + 16, by + 16), s), fill=c), GRN, 10, 1.6 * (0.6 + 0.4 * math.sin(t * 8)))
    snow(arr, t, speed=0.05, bright=0.15, color=(90, 255, 140)); fin_(arr, t)
    return [lambda: hud(img, t), lambda: tg(img, t, t0 + 0.1, "RADAR CONTACT · VISUAL: NONE", 300, GRN),
            lambda: big(img, t, wt(7, 8), "EYES SAW", 540, 1580, 150, WHITE), lambda: big(img, t, wt(7, 10), "NOTHING", 540, 1740, 170, RED)]

def s_theory(t, arr, img, t0):
    lt = t - t0; vgrad(arr, 0, H, (16, 12, 10), (40, 26, 18))
    paint(arr, lambda d, s, c: [d.polygon(PP([(0, 900 + j * 180), (1080, 860 + j * 180 + 30 * math.sin(j)), (1080, 1040 + j * 180), (0, 1080 + j * 180)], s), fill=c) for j in range(0, 6, 2)], (60, 44, 34), 0.8)
    dust = t < wt(8, 3) - 0.05
    if dust:
        rr = np.random.default_rng(3)
        for j in range(40):
            x = rr.uniform(80, 1000); y = (rr.uniform(600, 1700) - lt * 120 * rr.uniform(0.5, 1.5)) % 1200 + 500
            glow(arr, lambda d, s, c: d.ellipse(PP((x - 6, y - 6, x + 6, y + 6), s), fill=c), ORG, 6, 1.0)
    else:
        def bat_(d, s, c):
            d.rounded_rectangle(PP((380, 900, 700, 1500), s), radius=int(30 * s), outline=c, width=int(14 * s) + 1); d.rectangle(PP((480, 850, 600, 900), s), fill=c)
        glow(arr, bat_, YEL, 20, 1.0); paint(arr, bat_, (255, 240, 200))
        glow(arr, lambda d, s, c: d.polygon(PP([(560, 960), (460, 1220), (550, 1220), (500, 1440), (640, 1140), (550, 1140), (610, 960)], s), fill=c), YEL, 14, 1.2 * (0.7 + 0.3 * math.sin(t * 20)))
    fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(8, 0), "MINING DUST?", 540, 330, 180, AMBER, t1=wt(8, 3) - 0.05), lambda: big(img, t, wt(8, 3), "ROCK BATTERY?", 540, 330, 170, YEL),
            lambda: tg(img, t, wt(8, 0), "PROPOSED THEORIES · UNPROVEN", 500, WHITE)]

def s_question(t, arr, img, t0):
    lt = t - t0; hook_bg(arr, t, lt)
    arr[:, :W // 2] *= np.array([1.35, 0.8, 0.55], np.float32); arr[:, W // 2:] *= np.array([0.6, 0.85, 1.4], np.float32)
    fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(9, 0), "DUST", 540, 300, 210, AMBER), lambda: big(img, t, wt(9, 1), "OR UNKNOWN?", 540, 500, 170, CYAN),
            lambda: big(img, t, wt(9, 3), "COMMENT ONE WORD", 540, 1750, 110, AMBER)]

def s_camera(t, arr, img, t0):
    lt = t - t0; night_bg(arr, t, 1350, pan=-8 * lt, fog=0.6)
    if t >= wt(10, 7): orb(arr, 700, 900, 40, PALE, eout((t - wt(10, 7)) / 0.3), t)
    arr[:] = arr.mean(2, keepdims=True) * 0.9 + arr * 0.1; fin_(arr, t)
    def osd():
        d = ImageDraw.Draw(img); f = font(FONT_SMB, 38)
        for (x, y), (dx, dy) in zip(((80, 260), (1000, 260), (80, 1660), (1000, 1660)), ((1, 1), (-1, 1), (1, -1), (-1, -1))):
            d.line((x, y, x + 80 * dx, y), fill=WHITE + (220,), width=6); d.line((x, y, x, y + 80 * dy), fill=WHITE + (220,), width=6)
        if int(t * 2) % 2 == 0: d.ellipse((110, 1690, 140, 1720), fill=RED + (255,))
        d.text((160, 1684), "REC  AUTO STATION", font=f, fill=WHITE + (230,), stroke_width=3, stroke_fill=(0, 0, 0, 200))
        ss = int(lt * 30) % 60; d.text((600, 1684), f"23:41:{ss:02d}", font=f, fill=WHITE + (230,), stroke_width=3, stroke_fill=(0, 0, 0, 200))
    return [osd, lambda: hud(img, t), lambda: big(img, t, wt(10, 1), "SINCE 1998", 540, 400, 190, AMBER), lambda: tg(img, t, wt(10, 3), "AUTOMATIC CAMERA · CHECKS EVERY SECOND", 560, WHITE)]

LOOPCUT = 1.6
def s_loop(t, arr, img, t0):
    u = t - TOTAL
    if t < TOTAL - LOOPCUT:
        lt = t - t0; night_bg(arr, t, 1500, fog=0.4, houses=False)
        orb(arr, 540, 1080, 50 + 45 * ease(lt / 3), PALE, 0.6 + 0.4 * min(1, lt / 2), t); sweep(arr, 540, 1080, 420, t, ORG, 0.55 * min(1, lt / 2))
        fin_(arr, t)
        return [lambda: hud(img, t), lambda: big(img, t, wt(11, 3), "WINTER 1984", 540, 330, 200, WHITE)]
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

_B = [0.0] + [ps(i) - 0.12 for i in range(1, 12)] + [TOTAL]
_F = [lambda t, a, i: s_hook(t, a, i, t), s_place, s_since, s_colors, s_time, s_week, s_gear, s_radar, s_theory, s_question, s_camera, s_loop]
SC = [(_B[j], _B[j + 1], (_F[0] if j == 0 else (lambda f, t0: (lambda t, a, i: f(t, a, i, t0)))(_F[j], _B[j]))) for j in range(len(_F))]
IMPACTS = [wt(0, 6), wt(3, 2), wt(4, 8), wt(6, 7), wt(7, 10), wt(9, 2)]
