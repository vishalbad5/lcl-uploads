# ---------------- Ep 037 scenes: the 1987 Chicago broadcast hijacking - "VHS signal intrusion" style: CRT scanlines, RGB split, static, cyan/magenta glitch, masked figure as a featureless silhouette ----------------
WJ = json.load(open("words.json"))
def wt(i, k): return WJ[str(i)][k][0]
HL = set("man rubber mask takes over tv stop chicago november 22 1987 9:14 sports news this masked figure swaying loud endless buzz engineers frequency gone two hours later back different channel doctor who sound prankster genius comment one word 90 seconds rants hums cartoon swatted flyswatter fcc hunts year prison never find nobody day knows behind".split())
REDW = {"mask", "stop", "buzz", "gone", "back", "prison", "never", "nobody", "prankster"}
SIL = (4, 4, 8); MAG = (255, 60, 200)
def PP(pts, s):
    if isinstance(pts[0], (int, float, np.floating)): return [v * s for v in pts]
    return [(x * s, y * s) for x, y in pts]
def paint(arr, fn, col, a=1.0):
    m = sharp_img(lambda d, s: fn(d, s, (255, 255, 255)))[..., :1] / 255 * a
    arr[:] = arr * (1 - m) + m * np.array(col, np.float32)
def crt(arr, t, g=1.0):
    fr = int(t * 30); r = np.random.default_rng(abs(fr))
    arr[:] += r.normal(0, 7 * g, (H // 4, W // 4, 1)).repeat(4, 0).repeat(4, 1)
    sh = int(5 * g) + 1; arr[..., 0] = np.roll(arr[..., 0], sh, axis=1); arr[..., 2] = np.roll(arr[..., 2], -sh, axis=1)
    for _ in range(int(3 * g)):
        y = int(r.uniform(0, H - 60)); h = int(r.uniform(8, 50)); arr[y:y + h] = np.roll(arr[y:y + h], int(r.uniform(-60, 60) * g), axis=1)
    arr[::4] *= 0.72; arr[1::4] *= 0.86
    roll = int((t * 260) % H); arr[roll:roll + 40] *= 1.25
def static(arr, t, a=1.0):
    r = np.random.default_rng(abs(int(t * 30)) + 999); n = r.uniform(0, 255, (H // 6, W // 6, 1)).repeat(6, 0).repeat(6, 1)
    arr[:] = arr * (1 - a) + n * a
def bars(arr, t):
    arr[:] = grad((10, 10, 18), (4, 4, 10))
    for j in range(9):
        x = j * 130 + 20; v = 30 + 20 * math.sin(t * 2 + j)
        paint(arr, lambda d, s, c, x=x: d.rectangle(PP((x, 0, x + 70, H), s), fill=c), (v + 20, v, v + 50), 0.9)
def masked(arr, t, x=540, y=1150, sc=1.0, sway=1.0):
    ang = 0.12 * math.sin(t * 2.3) * sway; ca, sa = math.cos(ang), math.sin(ang)
    def P(px, py): return (x + (px * ca - py * sa) * sc, y + (px * sa + py * ca) * sc)
    def body(d, s, c):
        d.polygon(PP([P(-420, 900), P(-330, 330), P(-120, 230), P(120, 230), P(330, 330), P(420, 900)], s), fill=c)
        d.rectangle(PP((*P(-80, 120), *P(80, 260)), s), fill=c)
    paint(arr, body, (16, 16, 24))
    paint(arr, lambda d, s, c: d.ellipse(PP((*P(-210, -330), *P(210, 190)), s), fill=c), (210, 205, 200))
    paint(arr, lambda d, s, c: d.polygon(PP([P(-215, -150), P(-230, -380), P(0, -470), P(230, -380), P(215, -150), P(0, -300)], s), fill=c), (40, 34, 30))
    def facefx(d, s, c):
        for j in range(16):
            yy = -260 + j * 28; w_ = 190 * math.sqrt(max(0, 1 - ((yy + 70) / 260) ** 2)); off = 30 * math.sin(t * 13 + j * 1.7)
            if j % 3 == 0: d.line(PP([P(-w_ + off, yy), P(w_ + off, yy)], s), fill=c, width=max(1, int(9 * s)))
    paint(arr, facefx, (120, 120, 140), 0.8)
    paint(arr, lambda d, s, c: [d.ellipse(PP((*P(sx - 55, -120), *P(sx + 55, -60)), s), fill=c) for sx in (-85, 85)], (8, 8, 12))
    paint(arr, lambda d, s, c: d.line(PP([P(-110, 70), P(0, 110), P(110, 70)], s), fill=c, width=max(1, int(10 * s))), (60, 40, 40))
def tv(arr, t, inner, x0=140, y0=560, x1=940, y1=1180):
    arr[:] = grad((8, 8, 14), (2, 2, 6))
    sub = np.zeros((H, W, 3), np.float32); inner(sub); crt(sub, t)
    ys, xs = slice(y0, y1), slice(x0, x1)
    small = np.array(Image.fromarray(np.clip(sub[700:1537], 0, 255).astype(np.uint8)).resize((x1 - x0, y1 - y0))).astype(np.float32)
    arr[ys, xs] = small
    arr[:] = screen(arr, glow_img(lambda d, s: d.rectangle(PP((x0, y0, x1, y1), s), fill=(80, 110, 160)), 90) * 0.6)
    paint(arr, lambda d, s, c: d.rounded_rectangle(PP((x0 - 60, y0 - 60, x1 + 60, y1 + 140), s), radius=int(40 * s) + 1, outline=c, width=int(50 * s) + 1), (24, 22, 26))
    paint(arr, lambda d, s, c: d.rectangle(PP((0, 1500, W, H), s), fill=c), (10, 8, 10))
    paint(arr, lambda d, s, c: d.rounded_rectangle(PP((100, 1560, 980, 1920), s), radius=int(60 * s), fill=c), SIL)
def fin_(arr, t):
    fr = int(t * 30); r = np.random.default_rng(fr); arr += r.normal(0, 2.5, (1, 1, 1))
def big(img, t, t0, text, x, y, size, col, t1=None, stroke=(0, 0, 0)):
    if t < t0 or (t1 is not None and t > t1): return
    k = eout((t - t0) / 0.15); sc = 1.4 - 0.4 * k
    f = font(FONT_BIG, size); b = f.getbbox(text); lay = Image.new("RGBA", (b[2] + 40, b[3] + 40), (0, 0, 0, 0))
    ImageDraw.Draw(lay).text((20, 10), text, font=f, fill=col + (255,), stroke_width=7, stroke_fill=stroke + (230,))
    lay = lay.resize((int(lay.width * sc), int(lay.height * sc)))
    lay.putalpha(lay.split()[3].point(lambda v: int(v * min(1, k * 1.4))))
    img.alpha_composite(lay, (int(x - lay.width / 2), int(y - lay.height / 2)))
def hud(img, t, ch=None):
    d = ImageDraw.Draw(img); f = font(FONT_SMB, 32)
    if int(t * 2) % 2 == 0: d.ellipse((92, 112, 116, 136), fill=RED + (255,))
    d.text((130, 106), "CASE FILE · SIGNAL HIJACK 1987 · RECREATION", font=f, fill=WHITE + (230,), stroke_width=3, stroke_fill=(0, 0, 0, 200))
    if ch is not None: d.text((860, 170), f"CH {ch}", font=font(FONT_BIG, 64), fill=(120, 255, 140, 255), stroke_width=4, stroke_fill=(0, 0, 0, 220))
def tg(img, t, t0, text, y=170, col=AMBER):
    if t < t0: return
    n = int(len(text) * min(1, (t - t0) / 0.45)); ImageDraw.Draw(img).text((96, y), text[:n], font=font(FONT_SMB, 36), fill=col + (255,), stroke_width=3, stroke_fill=(0, 0, 0, 220))

# ---------------- hook / loop target ----------------
CUT1 = wt(0, 10) - 0.1
def shot_mask(t, arr, u):
    bars(arr, u); masked(arr, u, 540, 1150, 1.25); crt(arr, u)
def s_hook(t, arr, img, u):
    if u < CUT1: shot_mask(t, arr, u)
    else: tv(arr, t, lambda a: (bars(a, t), masked(a, t, 540, 1150, 1.25)))
    fin_(arr, t)
    out = [lambda: hud(img, t, 9)]
    if 0 <= u < CUT1: out.append(lambda: big(img, t, wt(0, 6), "HIJACKED", 540, 360, 220, RED))
    elif u >= CUT1: out.append(lambda: big(img, t, wt(0, 11), "NO ONE CAN STOP HIM", 540, 380, 110, WHITE))
    return out

def s_date(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((6, 10, 28), (30, 20, 40))
    def city(d, s, c):
        r = np.random.default_rng(3)
        for j in range(16):
            x = j * 72; h = r.uniform(250, 650); d.rectangle(PP((x, 1500 - h, x + 66, 1920), s), fill=c)
        d.polygon(PP([(470, 1500), (530, 520), (610, 520), (670, 1500)], s), fill=c)
        for x in (545, 595): d.rectangle(PP((x - 5, 340, x + 5, 520), s), fill=c)
    for k in range(3):
        rr_ = ((lt * 300 + k * 200) % 600) + 40
        paint(arr, lambda d, s, c, rr_=rr_: d.arc(PP((570 - rr_, 340 - rr_, 570 + rr_, 340 + rr_), s), 200, 340, fill=c, width=max(1, int(6 * s))), (120, 255, 200), max(0, 1 - rr_ / 640))
    paint(arr, city, SIL); crt(arr, t, 0.5); fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(1, 0), "CHICAGO", 540, 640, 220, WHITE), lambda: big(img, t, wt(1, 1), "22 NOV 1987", 540, 880, 150, AMBER)]

def s_news(t, arr, img, t0):
    lt = t - t0; ts = wt(2, 7)
    if t < ts - 0.05:
        arr[:] = grad((20, 40, 90), (10, 16, 40))
        paint(arr, lambda d, s, c: d.rectangle(PP((0, 1250, W, 1600), s), fill=c), (60, 60, 80))
        paint(arr, lambda d, s, c: (d.ellipse(PP((440, 760, 640, 980), s), fill=c), d.polygon(PP([(330, 1250), (380, 1010), (700, 1010), (750, 1250)], s), fill=c)), (20, 20, 30))
        paint(arr, lambda d, s, c: d.rectangle(PP((60, 1330, 700, 1440), s), fill=c), (200, 30, 40))
        crt(arr, t, 0.6)
        out = [lambda: big(img, t, t0 + 0.05, "SPORTS", 380, 1385, 100, WHITE)]
    else:
        static(arr, t, 1.0 - 0.6 * ease((t - ts) / 0.5)); masked(arr, t, 540, 1150, 1.1); crt(arr, t, 1.5); out = []
    fin_(arr, t)
    return [lambda: hud(img, t, 9), lambda: big(img, t, wt(2, 0), "9:14 PM", 540, 400, 200, AMBER)] + out

def s_figure(t, arr, img, t0):
    lt = t - t0; bars(arr, t); masked(arr, t, 540, 1050 + 20 * lt, 1.45, 1.4)
    wav = [(x, 1650 + 70 * math.sin(x * 0.5 + t * 40) * (0.5 + 0.5 * math.sin(x * 0.05))) for x in range(80, 1000, 6)]
    if t > wt(3, 4): paint(arr, lambda d, s, c: d.line(PP(wav, s), fill=c, width=max(1, int(5 * s))), (255, 80, 80))
    crt(arr, t, 1.2); fin_(arr, t)
    return [lambda: hud(img, t, 9), lambda: big(img, t, wt(3, 8), "BZZZZZZ", 540, 380, 200, RED)]

def s_engineer(t, arr, img, t0):
    lt = t - t0; ts = wt(4, 5); arr[:] = grad((8, 20, 24), (4, 8, 12))
    ang = lt * 3.0
    paint(arr, lambda d, s, c: d.ellipse(PP((240, 640, 840, 1240), s), outline=c, width=int(14 * s) + 1), (120, 255, 200))
    for j in range(24):
        a_ = j / 24 * 2 * math.pi; paint(arr, lambda d, s, c, a_=a_: d.line(PP([(540 + 260 * math.cos(a_), 940 + 260 * math.sin(a_)), (540 + 300 * math.cos(a_), 940 + 300 * math.sin(a_))], s), fill=c, width=max(1, int(5 * s))), (120, 255, 200), 0.7)
    paint(arr, lambda d, s, c: d.line(PP([(540, 940), (540 + 240 * math.cos(ang), 940 + 240 * math.sin(ang))], s), fill=c, width=max(1, int(16 * s))), AMBER)
    if t > ts:
        k = ease((t - ts) / 0.4); arr[:] *= (1 - 0.6 * k)
    crt(arr, t, 0.5); fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(4, 3), "FREQUENCY", 540, 400, 170, CYAN, t1=ts - 0.1), lambda: big(img, t, ts, "GONE", 540, 400, 240, RED),
            lambda: tg(img, t, t0 + 0.05, "STUDIO-TO-TRANSMITTER LINK", 1500, WHITE)]

def s_back(t, arr, img, t0):
    lt = t - t0; ts = wt(5, 3)
    if t < ts: tv(arr, t, lambda a: (static(a, t, 1.0)))
    else: tv(arr, t, lambda a: (bars(a, t), masked(a, t, 540, 1150, 1.25)))
    fin_(arr, t)
    ch = 9 if t < wt(5, 7) else 11
    return [lambda: hud(img, t, ch), lambda: big(img, t, wt(5, 0), "2 HOURS LATER", 540, 330, 150, WHITE, t1=ts - 0.1), lambda: big(img, t, ts, "HE'S BACK", 540, 330, 200, RED)]

def s_doctor(t, arr, img, t0):
    lt = t - t0; ts = wt(6, 4)
    def lighthouse(a):
        a[:] = grad((14, 20, 40), (4, 6, 14))
        bx = 540 + 600 * math.cos(t * 1.5); a[:] = screen(a, glow_img(lambda d, s: d.polygon(PP([(540, 640), (bx, 360), (bx + 200, 460)], s), fill=(255, 240, 180)), 40) * 0.7)
        paint(a, lambda d, s, c: d.polygon(PP([(470, 1500), (500, 700), (580, 700), (610, 1500)], s), fill=c), (30, 30, 40))
        paint(a, lambda d, s, c: d.rectangle(PP((480, 600, 600, 700), s), fill=c), (255, 230, 160))
        paint(a, lambda d, s, c: d.rectangle(PP((0, 1450, W, H), s), fill=c), (10, 14, 24))
    if t < ts: tv(arr, t, lighthouse)
    else: tv(arr, t, lambda a: (bars(a, t), masked(a, t, 540, 1150, 1.25)))
    fin_(arr, t)
    return [lambda: hud(img, t, 11), lambda: tg(img, t, t0 + 0.05, "WTTW · DOCTOR WHO · ABOUT 11:20 PM"), lambda: big(img, t, wt(6, 8), "SOUND ON", 540, 360, 200, AMBER)]

def s_question(t, arr, img, t0):
    lt = t - t0; bars(arr, t); masked(arr, t, 540, 1150, 1.25)
    arr[:, :W // 2] *= np.array([1.3, 0.6, 1.2], np.float32); arr[:, W // 2:] *= np.array([1.2, 1.0, 0.5], np.float32)
    crt(arr, t, 0.8); fin_(arr, t)
    return [lambda: hud(img, t, 11), lambda: big(img, t, wt(7, 0), "PRANKSTER", 540, 330, 180, MAG), lambda: big(img, t, wt(7, 2), "GENIUS?", 540, 540, 180, AMBER),
            lambda: big(img, t, wt(7, 3), "COMMENT ONE WORD", 540, 1760, 100, AMBER)]

def s_rant(t, arr, img, t0):
    lt = t - t0; bars(arr, t); masked(arr, t, 540 + 60 * math.sin(lt * 3), 1150, 1.2, 2.0)
    if t > wt(8, 5):
        for j in range(4):
            x = 200 + j * 220; y = 700 - ((lt * 200 + j * 90) % 400)
            paint(arr, lambda d, s, c, x=x, y=y: (d.ellipse(PP((x, y, x + 50, y + 40), s), fill=c), d.line(PP([(x + 48, y + 20), (x + 48, y - 90)], s), fill=c, width=max(1, int(8 * s)))), (120, 255, 200))
    if t > wt(8, 11):
        sw = math.sin((t - wt(8, 11)) * 14) * 0.6
        paint(arr, lambda d, s, c: (d.line(PP([(900, 1500), (900 - 300 * math.sin(sw), 1500 - 300 * math.cos(sw))], s), fill=c, width=max(1, int(14 * s))), d.rectangle(PP((900 - 300 * math.sin(sw) - 70, 1500 - 300 * math.cos(sw) - 120, 900 - 300 * math.sin(sw) + 70, 1500 - 300 * math.cos(sw)), s), fill=c)), (255, 120, 60))
    crt(arr, t, 1.0); fin_(arr, t)
    sec = min(90, int(90 * (t - wt(8, 1)) / max(0.1, (wt(8, 14) + 0.5 - wt(8, 1))))) if t > wt(8, 1) else 0
    return [lambda: hud(img, t, 11), lambda: big(img, t, wt(8, 1), "90 SECONDS", 540, 360, 180, WHITE, t1=wt(8, 5) - 0.1), lambda: big(img, t, wt(8, 5), f"00:{sec:02d}" if sec < 60 else f"01:{sec-60:02d}", 540, 360, 200, AMBER)]

def s_fcc(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((40, 36, 30), (20, 18, 14))
    paint(arr, lambda d, s, c: d.rectangle(PP((140, 420, 940, 1560), s), fill=c), (220, 210, 185))
    paint(arr, lambda d, s, c: [d.rectangle(PP((200, 620 + j * 70, 200 + 560 - (j * 97) % 200, 640 + j * 70), s), fill=c) for j in range(12)], (120, 110, 95))
    paint(arr, lambda d, s, c: d.rectangle(PP((620, 480, 880, 820), s), fill=c), SIL)
    paint(arr, lambda d, s, c: d.ellipse(PP((690, 520, 810, 660), s), fill=c), (210, 205, 200))
    fin_(arr, t)
    out = [lambda: hud(img, t), lambda: big(img, t, wt(9, 4), "FCC", 380, 520, 160, (40, 40, 60)), lambda: big(img, t, wt(9, 10), "1 YEAR IN PRISON", 540, 1700, 130, RED)]
    if t > wt(9, 5): out.append(lambda: big(img, t, wt(9, 5), "UNKNOWN", 540, 1460, 150, RED, stroke=(255, 255, 255)))
    return out

def s_never(t, arr, img, t0):
    lt = t - t0; bars(arr, t); masked(arr, t, 540, 1150, 1.25)
    static(arr, t, min(0.9, ease(lt / 2.5))); crt(arr, t, 1.2); fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(10, 1), "NEVER FOUND", 540, 400, 190, RED)]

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

LOOP0 = ps(11) - 0.1
_B = [0.0, ps(1) - 0.15, ps(2) - 0.1, ps(3) - 0.1, ps(4) - 0.1, ps(5) - 0.15, ps(6) - 0.1, ps(7) - 0.1, ps(8) - 0.1, ps(9) - 0.15, ps(10) - 0.1, LOOP0, TOTAL]
_F = [lambda t, a, i: s_hook(t, a, i, t), s_date, s_news, s_figure, s_engineer, s_back, s_doctor, s_question, s_rant, s_fcc, s_never, s_loop]
SC = [(_B[j], _B[j + 1], (_F[0] if j == 0 else (lambda f, t0: (lambda t, a, i: f(t, a, i, t0)))(_F[j], _B[j]))) for j in range(len(_F))]
IMPACTS = [wt(0, 6), wt(2, 7), wt(3, 8), wt(4, 5), wt(5, 3), wt(7, 2), wt(10, 1)]
